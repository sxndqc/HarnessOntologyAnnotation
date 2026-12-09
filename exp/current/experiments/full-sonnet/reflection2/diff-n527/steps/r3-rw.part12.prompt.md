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
  - news: the Manchester Arena bombing (爆炸, 袭击者, 警方, 演唱会, reactions of clubs, politicians and the singer), the 2024 花莲 earthquake, the Pope allowing blessings of same-sex couples, schools forcing uniforms during a cold wave, the launch of Apple Vision Pro, the 香港/深圳 rainstorm (黑雨, 极端情况), a Wikinews feature on 彩礼 bride prices, a Wikinews interview with a student retaking the DSE exam, the Israeli drone strike on the 世界 中央 厨房 convoy in 加沙;
  - wiki entries: a tabloid newspaper and the rumours other media copied from it (世界 新闻 周报, 引用 报导, 外星人), a video game, the US 3 美元 金币 coin, the 缅甸 civil war, 贞孝 节烈 牌坊 (memorial archways for chaste widows), a Canadian Chinese pay-TV station (城市 电视: licences, CRTC, takeovers, channels, programmes);
  - a TV episode article (异世 奇人 / Doctor Who, 《 戴 立克 的 进化 》): plot, production, filming, ratings, reviews;
  - biographies (the military conductor 于海: career posts, 政协, the 国歌法), TV shows and stations, reality-show season summaries (天桥 骄子 第十一季), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add structure the words do not express, and do not put in a verb that is not written.
- **Words the runs drop again and again: keep them as nodes.** In every practice document both runs left out the adverbs 已经/已, 也, 亦, 仍/仍然, 都, 甚至, 还, 竟然, 依然, 就, 才, 早, 只能, 相当, 事实上 and 同时.
  - The episode article lost 12 of them: 也 有 很重 的 戏份, 已 死, 已 完成, 同时 ， 他们 还 制伏, 也 赶到, 已 被 改造, 就 有 此 计划, 早 … 就 到 过, 才 交由, 才 发现, 只能 要求.
  - The Manchester news lost 他 已 引起 … 注意 → `(引起-01 :mod (已))`; 警方 还 … 展开 → `:mod (还)`; 我们 都 没见 过 他 → `(见-01 :mod (都))`; 亦 与其 联手 捐出 → `:mod (亦)`; 也 对外 声明 → `:mod (也)`; 相当 震惊 → `:mod (相当)`; 正好 也 参与 → `:mod (正好) :mod (也)`.
  - Write each one as `:mod (word)`. `同时` → `:temporal (同时)`; `正在`/`正` → `:temporal (正在)`/`(正)` also occurred.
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
      - Example: 《 T 》 是 … 系列 3 的 第 5 集 ， 于 date 在 BBC One 播放 → `(and (identity-91 :ARG1 (show "T") :ARG2 (集 :ord 5 :part (系列 :ord 3 :part (show …)))) (播放-01 :ARG0 (company "BBC" "One") :ARG1 show :temporal date))`. Both runs hung 播放 under 集 with the channel as `:place`. That is wrong.
  - **Define each variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`/`:poss-of`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:result`, `:end-state` on nouns, `:time` outside a date-entity, `:participant`, `:range` outside an ordinal-entity. One exception for `:range`: the season-summary gold wrote `:range (内 :op1 duration)` for 在 四个月内.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `have-org-role-92`, `have-rel-role-92`, `or-91`, `range-entity`, `degree-entity`, `有-03` for possession.
    - Run 2 of the Manchester news again wrote have-org-role-92 four times, and both runs wrote have-rel-role-92. The gold writes **have-org-role-91 and have-rel-role-91**, never -92, even though the guidelines say -92.
    - Do not write `between` either, except in these cases:
      - the `range` concept for 介乎 (see the senses);
      - a year-to-month span in a biography: 1990 年 至 2003 年 3 月间 → `:duration (between :op1 d1 :op2 d2)` (`(间 :op1 :op2)` also occurred);
      - 小学 三 、 四年级 → `(between :op1 (年级 :ord (ordinal-entity :value 3)) :op2 (年级 …))`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村, 胡佛 村) → `human-settlement` or `city-district`. A hospital → `facility`. A street → `road`. A statue (自由 神像) → `work-of-art`. A named square (阿尔伯特 广场) → `park`.
    - Exceptions in the gold:
      - Coordinates (北纬 31.4118 ° 东经 34.3231 °) → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`.
      - An elided repeated head ("第二次 是 …", "离 第一次 相隔") → `(implicit-predicate :ord …)` for an event, or `(implicit-argument :ord …)` for an entity.
      - A verbless clause also uses implicit-predicate: 设计师 须 以 两人 一队 → `(须-01 :ARG1 (implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1)))`. Episode gold: 其余 的 镜头 则 在 英国 取景 → `(and (取景-01 :ARG1 (country "英国")) (implicit-predicate :ARG1 (其余 :part (镜头))))`.
      - A possessive "X 的 Y" where X is the performer or user of Y (格兰德 的 “危险 女人” 巡回 演唱会; 亚莉安娜 当晚 的 演唱会) → `(show … :ARG1-of (implicit-predicate :ARG0 X))` in the Manchester gold; `:possessor` is the fallback.
      - "本集 为 第十一季 回顾" → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`. A later 第十一季 in the same sentence re-uses that implicit-argument.
      - An object the text leaves unsaid: 引用 (报导) → `(引用-01 :ARG1 (implicit-argument))` occurred.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - A bare number is never a numbered argument: 多达 21000 人 → `(达-01 :ARG1 (人 :quant 21000))`, not `:ARG1 21000`.
    - Write Arabic numbers in digits: 697 万 → `6970000`; 1,155 → `1155`.
      - 万元 has two forms in the gold: 5.6 万元 → `:quant 5.6 :unit (万元)`, and 380 万元 → `:quant 3800000` with no unit.
      - Multiply out amounts with 万美元: 五万美元 → `(monetary-quantity :quant 50000 :unit (美元))`; 一 万美元 → `:quant 10000 :unit (美元)`; 二万五千美元 → `:quant 25000`; 250 万美元 → `2500000`; 一百万 英镑 → `1000000`. Never write `:quant 1 :unit (万美元)`.
      - **Numerals written in Chinese characters stay word nodes:**
        - 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`; 一种 → `:quant (一) :unit (种)`; 一座 → `:quant (一) :unit (座)`;
        - 四 大 字 → `:quant (四)`; 明清 二代 → `(明清 :quant (二) :unit (代))`;
        - 每个 → `:quant (每) :unit (个)`; 另 一条 → `:mod (另一条)`; 几次 变动 → `(变动 :quant (几) :unit (次))`; 数 小时 → `:quant (数) :unit (小时)`;
        - 十余所 大学 → `(大学 :quant (十余) :unit (所))`; 数百篇 新闻 → `(新闻 :quant (数 :op1 100) :unit (篇))`.
      - But these classifier phrases before a noun became digits:
        - 一份/一间/一个/一辆/一位/一款/一部/一篇/一张/一条/一枚/一场/一台/一家 → `:quant 1` (一个 家庭 → `:quant 1 :unit (个)`);
        - 两条/两项/两间/两款/两位/两个 → `:quant 2`;
        - 三名 → `:quant 3 :unit (名)`;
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
      - not 出租车公司/唱片公司/社交网络/父母们 from 出租车 公司, 唱片 公司, 社交 网络, 父母 们 (the runs did this in the Manchester news) → `(公司 :mod (出租车))`, `(公司 :mod (唱片))`, `(网络 :mod (社交))`, `(父母 :refer-number plural)`;
      - never paste a whole phrase into one concept (`危险尤物世界巡回欧洲场次演出` was wrong: `(演出-01 :ARG1 (场次 :part (event "危险" "尤物" "世界" "巡回") :place (continent "欧洲")))`);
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
        - from the Manchester gold: 打从心底 (from 打 从 心底);
        - 近年 来 → `(近年来)` in the biography gold (an older gold split it; the Manchester gold wrote `(来 :op1 (近年))`);
        - 营养 不 良 → 营养不良-01; 每 一 辆 → (每一辆);
        - a quoted coined term with a gloss: “ 去 冲突 地带 （ deconflicted zone ） ” → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`;
        - **a quoted inscription, slogan or verdict becomes one joined word node**: “ 钦 旌 节 孝 ” → `(钦旌节孝)`; 「 不过 不失 」 → `(不过不失)`. Not a string-entity, and not one node per character or word.
    - **A long untokenized chunk is still analyzed into words**: “为了确保交通路线安全” → `:purpose (确保-01 :ARG1 (安全-01 :ARG0 (路线 :mod (交通))))`. Never write it as one concept.
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者, 节孝祠, 贞节牌坊, 时尚之都, 创业金, 侍应服, 球童服, 生死战, 节目组, 优胜者, 双方, 网络版, 头版, 右下角, 剧中, 影评人, 罹难者, 目击者, 情报部门 (written 情报部门). 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold:
        - 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :mod (多))`; 全世界 → `(世界 :mod (全))`;
        - 反恐 → `(反-01 :ARG1 (恐))`;
        - 惊现 → `(现-01 :manner (惊))`;
        - 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`; 伤者 → `(者 :ARG0-of (伤-01))`; 伤员 者 → `(员 :ARG0-of (伤-01))`; 受害者 → `(者 :ARG1-of (受害-01))`; 袭击者 → `(者 :ARG0-of (袭击-01))`; 死者 → `(者 :ARG0-of (死-01))`;
        - 死伤 → `(and (死-01) (伤-01))`; 足球比赛 → `(比赛 :mod (足球))`; 事故 发生地 → `(地 :place-of (发生-01 :ARG0 (事故)))`;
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
  - **A noun with the plural suffix 们 (评审们, 学生们, 科学家 们, 配角 们, 父母 们, 人们) → the bare noun with `:refer-number plural`** (人们 → `(人 :refer-number plural)`). Never write a `(们)` node or a `人们` concept.
  - A named person is `individual-person` or `person`; both are accepted.
    - Bare `person` is used for 我们/我/你/您/他们, and for counted 人 in a list (1 人 来自 波兰 → `(person :quant 1 …)`).
    - Named fictional characters are named individual-persons, with the descriptive word inside the name: 蝙蝠 男孩 → `(individual-person :name (name :op1 "蝙蝠" :op2 "男孩"))`; 外星人 P ' Lod → `:op1 "外星人" :op2 "P" :op3 "'" :op4 "Lod"`.
    - **But a character called by a common title stays a plain noun: 博士 (the Doctor) → `(博士)`, never a named individual-person.** Both runs named him in every sentence of the episode text. 饰演 博士 → `(博士 :ARG1-of (饰演-01 :ARG0 actor))`.
    - An alien species or race with a name (戴 立克) → `(ethnic-group :name (name :op1 "戴" :op2 "立克"))`. 戴 立克 人 → `(人 :mod (ethnic-group …))`.
    - A pronoun 他 stays a pronoun `(person :refer-person 3rd :refer-number singular)`. Do not add the name it refers to; link it by coref.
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
    - future events announced (宣布 将 于 第二天 举行 …, 宣布 会 重返 … 举行, 宣布 … 照常 举行) → full-affirmative in the Manchester gold, not partial;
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
    - 不能 接受 (cannot accept) → neutral-negative in the Manchester gold.
  - Future 将/将会 + verb → `partial-affirmative` (but not when announced by 宣布; see above).
  - **Rumours and tabloid stories → `partial-affirmative`** for every reported event, including relative clauses, purposes and nested content. The reporting verbs themselves (引用, 报导, 称, 表示) stay `full-affirmative`.
    - This applies with an explicit rumour word (据传, 传), with X 引用 报导, and with a dubious tabloid source.
    - **Follow-up sentences that continue such a story without a new source stay partial-affirmative too**: 这个 消息 是 科学家 从 照片 得知 的; 据 照片 显示 …; 然而 这架 飞机 消失 了; 柯林顿 仍 要求 ….
    - A plain newspaper report is not a rumour, and neither is a 消息 指 … in news (full-affirmative). A fictional plot told by the author is not a rumour either: full-affirmative.
  - The content of 看起来 有 这么 一回事 and an imperative inside a quoted notice (请 读者 抛开 …) → `partial-affirmative` in the tabloid gold.
  - `neutral-affirmative`, with no 可能 node:
    - epistemic 可能 (其下 可能 记载 … 或 两侧 附 … → neutral-affirmative on both events; 幕后 的 操作者 可能 是 X; 他 最近 可能 回过 叙利亚; 可能 藏于 背包 中, together with what follows it in the same clause; 三名 可能 是 支援 … 的 人士 → the 支援 event);
    - 疑似 (疑似 手动 引爆器 → 疑似-01 neutral-affirmative);
    - 似乎 (partial-affirmative also occurred);
    - the content of 怀疑 (弟弟 怀疑 在 叙利亚 策划 … → each content event neutral-affirmative);
    - 可 算是;
    - the content of 有 X 的 嫌疑 (煽动, 发动).
  - 不太 + verb → `partial-negative`, with no polarity. 不太可能 成为 → `neutral-negative`. 无法 解释 → partial-negative.
  - 无法/难以 + verb: two golds wrote `:polarity -` with `full-negative`. The TV-station gold wrote 难以 支持 as `partial-negative` with no `:polarity`. Never combine `:polarity -` with partial-negative.
- **`:quote` depends on the genre.**
  - **News about an incident (the Manchester gold): put `:quote <reporting verb>` on every event inside the reported content**, including the content of 宣布 (宣布 将 举行 仪式 → `(举行-01 … :quote 宣布-01)`; 宣布 暂停 → `:quote 宣布-01`), 表达 (同情-01 :quote 表达-01), 称-01 X 是 "Y" (Y :quote 称-01), 声明 and 告诉. In BBC 报道 称 … the content events quote the 报道-01 node.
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
  - **Heavy linking applies only to long documents built around one referent that is not a person**: a TV station, a tabloid newspaper, an archway topic, a season summary, a plot summary or TV episode, a video game, and the Manchester news (about 100 links: the explosion/事件/事发/袭击 mentions, the attacker and his pronouns, the singer, the concert, the arena, the police, the clubs, 曼彻斯特).
    - There, link every repeated entity, including repeated proper names (the station, its owner company, its sister station, CRTC, 卑诗省, 温哥华 …), and repeated events (申请 … 申请 获批; 改组 … 改组 后).
    - Each later mention may link to the first mention (star) or to the previous mention (chain). The TV-station gold chained s1→s2→s3…
    - A group links its members with `:subset-of`: 两项 交易 ← each 收购; 两台 ← each station; 木乃伊 怀孕 新闻 `:subset-of` the earlier 新闻; 父母 `:subset-of` 父亲; 弟兄 `:subset-of` 弟弟.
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
    - 为此 that refers to the previous sentence → `(thing :refer-person 3rd :refer-number singular)`, coreferent with that event. It is `:reason` (`:purpose (此)` in the episode and Manchester golds). Always give this thing both refer- attributes. 在此 之前 → `(之前 :op1 (thing :refer-number singular :refer-person 3rd))`.
    - A sentence-initial 这 是 … referring to the event of the previous sentences → `(thing :refer-number singular)`.
    - 见 此 (sees this) → `(见-01 :ARG1 (此))`; keep 见.
- **Omitted subjects:**
  - An omitted subject inside a sentence that has the subject elsewhere → re-use that variable.
  - **When a whole sentence has no subject (biography lines like 1990 年 … 任 …, 2004 年 自办 …, 翌年 举办 …) → `:ARG0 (implicit-argument)`**, linked into the coref chain of the person. Both runs left some of these out. (In the Manchester gold the subjectless 5 月 30 日 宣布 … had no ARG0; both are accepted.)
- **Times and dates:**
  - **Clock times go inside a date-entity, on the 24-hour clock.** The gold wrote two forms:
    - `h7m58s9`, `h11m45`, `h23m30`, `h10m00`, `h01m30`, `h22m33`, `h13m32` (wiki, the Manchester news and earlier news);
    - `23h44m`, `00h15m`, `05h30m` (the HK rain news).
    - 当晚 11 : 30 → `(date-entity :time h23m30)`. Drop 当晚 there. Never write `:day (当晚)` (the Manchester gold did once; avoid it).
    - Weekday and time in the same date-entity: `(date-entity :weekday (星期六) :time …)`.
    - 每晚 7 : 30 播放 → `:frequency (rate-entity-91 :ARG2 (date-entity :time h19m30))`.
    - Without a clock time: 当晚 alone → `:temporal (当晚)`; 第二天 早上 → `:temporal (第二天 :temporal (早上))`. 事发 当晚 → `(当晚 :op1 (事发-01))`.
    - 上午/清晨/早上 with a clock time → `:dayperiod`. 七时 许 → `:time (许 :op1 07h00m)`.
  - Decades and centuries: 1980 年代 → `(date-entity :era 1980)`; 1930 年代 → `(date-entity :era 1930)`; 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
  - Two times → one event with both dates, never one event per date:
    - after 分别 为 → `:temporal (and (date-entity …) (date-entity …))` on the event;
    - 分别 于 1993 年 10 月 和 12 月 获 批准 → one `批准-01` with `:temporal (and d1 d2) :mod (分别)`.
    - The Manchester gold split A 和 B 于 23 日 和 24 日 分别 被 逮捕 into two 逮捕-01 under `and`, each with its own date. Use two events when each date belongs to a different participant.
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
  - **事发 → 事发-01, in the Manchester gold with `:ARG0 (implicit-argument)`**, linked to the incident. 事发 时 → `:temporal (事发-01)`. 事发 后 → `(后 :op1 (事发-01))`. 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌日, 翌年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 从小, 幼年, 事先, 事后, 早前, 原本, 原先, 起初, 现在, 不久, 最后, 最终, 同时, 工作日, 周末, 后来, 以往, 旧时, 甫.
    - 以往 各季 → `(各季 :temporal (以往))`; 旧时 的 电影 → `(电影 :temporal (旧时))`.
    - 原本/原先 → `:mod` in the episode and Manchester golds (`:temporal` also accepted). 原本 预定 → `(预定-01 :mod (原本))`.
    - 曾/曾经 → `:temporal (曾)` in the tabloid gold; `:mod (曾)` in earlier golds and the Manchester gold.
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
    - 在 暴雨 中 → `:temporal (暴雨)`. 过程 中 → `:temporal (中 :op1 (过程))`. 比赛 中 → `:temporal (比赛-01)`.
    - 在 X 历史 上 → `:temporal (上 :op1 (历史 …))`.
    - 在 《 某集 》 中 (an episode in which something happens) → `:temporal (show …)` or `:place (show …)`.
    - 在 爆炸 中 身亡 (died in the explosion) → `:reason (爆炸-01)`, not `:place`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - Durations → temporal-quantity. N 次 on one event → `:frequency N`. 救 了 X 一把 → `:frequency (rate-entity-91 :ARG1 1)`.
  - **Ages: N 岁 → `:age N`, a bare number, on the noun the age describes** (22 岁 的 … 移民 → `(移民 :age 22)`; 23 岁 的 哥哥 → `(哥哥 :age 23)`). 16 岁 以下 的 儿童 → `(儿童 :age (以下 :op1 16))`. Do not build a temporal-quantity with 岁 (the runs did; the gold did not).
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
    - 自 X 以来 的 首起 袭击 → `(袭击-01 :ord (ordinal-entity :value 1 :range (以来 :op1 X)))`;
    - 第十一届 、 十二届 全国 政协 → `(political-organization "全国" "政协" :ord (and (ordinal-entity :value 11 :unit (届)) (ordinal-entity :value 12 :unit (届))))`;
    - 首次/首个/首名 → value 1;
    - 首批 → `:unit (批 :ord (首))`; 首任 主席 → `(主席 :mod (首任))`;
    - 主 频道 （ 1 台 ） → `(频道 :mod (主) :ARG1-of (identity-91 :ARG2 (台 :ord (ordinal-entity :value 1))))`;
    - 名列 第 7 → `(名列-01 :ARG1 (ordinal-entity :value 7))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - **A location or destination that the frame numbers is a numbered argument, not `:place`.** Check the frame:
    - 聚集 在 大堂 → `(聚集-01 :ARG0 people :ARG1 (大堂))`;
    - 滞留 在 演唱会 的 民众 → `(民众 :ARG0-of (滞留-01 :ARG1 (演唱会)))`;
    - 遗留 在 现场 → `(遗留-01 :ARG2 (现场))`;
    - 就读 于 X 大学 → `(就读-01 :ARG1 (school …))`;
    - 抵 佛州 → `(抵-02 :ARG0 X :ARG1 (state "佛州"))`.
    - Both runs wrote `:place` for all of these.
  - **发生 + an event noun, also as the one token 发生爆炸 → the event itself: `爆炸-01`.** Never write 发生爆炸-00. 事故 发生地 → `(地 :place-of (发生-01 :ARG0 (事故)))`.
  - **Never replace or drop the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`.
    - 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01 (拍-01 also occurred); 购自 → 购自-01 (ARG1 the goods, ARG2 the source), not 购-01; 募得 → 募得-01; 原订 → 原订-01.
    - 见 此 令 X … → `(consecutive (见-01 :ARG0 A :ARG1 (此)) (令-01 :ARG0 A :ARG1 X :ARG2 verb))`. Both runs dropped 见 and wrote 让-02 for 令.
    - **成 → 成-01: ARG0 the thing that becomes, ARG1 the result.** 黑白 印刷 也 成 了 该刊 的 特色 → `(成-01 :ARG0 (印刷-01 :manner (黑白)) :ARG1 (特色 …) :mod (也))`.
    - **成为-01 has ARG0 the one who becomes and ARG1 the result** (住处 成为 调查 的 重点 → `(成为-01 :ARG0 (住处) :ARG1 (重点 :topic-of (调查-01)))`; X 在 社交 网络 成为 大 话题 → `:ARG0 X :ARG1 (话题)`). Never ARG1/ARG2. **变成-01: ARG0 the one, ARG2 the result.**
    - **存在 → 存在-01 (ARG0 the place or holder, ARG1 the theme), not exist-91**: 意识 也 存在 问题 → `(存在-01 :ARG0 (意识 …) :ARG1 (问题) :mod (也))`. But 他 与 X 存在 关联 → `(关联-01 :ARG1 X)` (the relation noun with an entry is the predicate). Not exist-91 and not 有-03.
    - **理应 受到 法律 的 保护 → `(理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 (法律) :ARG1 X)))`**: keep 受到.
    - **凭借 X → `:reason (凭借-01 :ARG0 person :ARG1 X)`**; never a bare `:reason (and …)`. Both runs dropped 凭借.
    - **表决 通过 X → `(表决-01 :ARG0 会议 :ARG1 (通过-01 :ARG1 X))`**, with 表决 as the head.
    - 获得 以军 批准 的 路线 → `(路线 :ARG0-of (获得-01 :ARG1 (批准-01) :ARG2 以军))`. 按照 X → `:manner (按照-01 :ARG1 X)`.
    - 照常 举行 → `(照常-01 :ARG0 (举行-01 …))`, with 照常 as the head.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). This includes 表示 震惊, 表示 无意 … and a news item that 表示 something. 表示 愤怒 about X (对 X 表示 愤怒) → `(表示-01 :ARG1 (愤怒-01) :ARG3 X)` in the Manchester gold. The episode gold wrote 表示-02 for 对 X 表示 不解; both are accepted for a feeling. Never use 表示-02 for speech.
    - **认为:**
      - 认为 + a clause → 认为-01, with ARG1 the whole clause (当局 认为 照片 不具 任何 意义 → `(认为-01 :ARG1 (具-01 :polarity - …))`). Both runs wrote 认为-02 for every clause in the episode text; the gold wrote 认为-01 every time.
      - 认为 X 是 Y, 认为 X 有 Y, and 被 认为 (是) Y → 认为-02 (ARG1 X, ARG2 Y): 认为 加入 X 是 一件 有趣 的 事 → `(认为-02 :ARG1 (加入-02 …) :ARG2 (事 :ARG0-of (有趣-01)))`; X 被 认为 对 Y 不利 → `(认为-02 :ARG1 X :ARG2 (不利-01 :ARG1 Y))`; 认为 这条 推特 有 … 嫌疑 → `(认为-02 :ARG1 (推特) :ARG2 (exist-91 …))`.
      - The biography gold also wrote 认为-02 for "于海 认为 ， 国歌 是 …". 普遍 认为 → `:mod (普遍)`.
    - **认定 X 为/是 Y → 认定-02 (ARG0 the agent, ARG1 X, ARG2 Y)**, with no identity-91 under it.
    - 同意 (agree, with no object) → 同意-01, not 同意-02.
    - 当 a post (当 总统) → 当-02 (ARG0 the holder, ARG1 the post).
    - 跟进 报导 → `(跟进-02 :ARG0 媒体 :ARG1 (报导-01) :mod (也))`.
    - **通过 a test or exam (体检, 政审) → 通过-03**; 通过 a law → 通过-01. 全部 通过 → `:mod (全部)`.
    - **称其 “ … ” and 称 事件 是 “ … ” (call him or it X) → `(称-01 :ARG0 speaker :ARG1 person-or-thing :ARG2 description)`.** 称-02 is only for claims.
    - 评选 X 为 Y → `(评选-01 :ARG0 elector :ARG1 Y-title :ARG2 X-person)`.
    - 获评 为 / 被 评为 → 评为-01 (ARG1 the person or thing, ARG2 the title). 被 评为 "十大 假 新闻" 之一 → `:ARG2 (thing :ARG1-of (include-91 :ARG2 (新闻 :quant 10 …)))`.
    - 分配 X 做 Y → `(分配-01 :ARG0 老师 :ARG1 (Y-event :ARG0 X) :ARG2 X)`.
    - 提案 (a proposal for X) → `(提案-01 :ARG0 proposer :ARG1 X)`, an event. 提出 … 的 提案 → `(提出-01 :ARG1 (提案-01 …))`.
    - **提供 X 给 Y → 提供-01 (ARG0, ARG1 the thing, ARG2 the receiver). 向 Y 提供 庇护 (an action as what is provided) → `(提供-02 :ARG0 酒店 :ARG2 Y :ARG3 (庇护-01 :ARG0 酒店 :ARG1 Y))`.**
    - 报称 A ， B (a report with two content clauses) → `(报-01 :ARG1 (称-02 :ARG0 speaker :ARG1 A :ARG2 B))`.
    - 反映 出来 (bring out, reflect) → 反映-02. 反映-01 is reporting.
    - 接触 (come into contact with) → 接触-00 or 接触-01.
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
    - Manchester news:
      - 掀翻/穿透 → 掀翻-00 (ARG0 the force, ARG1 the thing overturned), 穿透-00;
      - 走失/走散 → `-00` with ARG0 the one lost;
      - 爆炸 装置 → `(装置 :ARG0-of (爆炸-01))`;
      - 可疑 物品 → `(物品 :ARG0-of (可疑-01))`;
      - 自杀 攻击 → `(攻击-01 :manner (自杀-01))`;
      - 爆炸 控制 小组 → `(小组 :ARG0-of (控制-01 :ARG1 (爆炸-01)))`;
      - 是 网络 的 成员 → `(have-role-91 :ARG1 X :ARG2 (成员 :part-of (网络 …)))`.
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
      - 批评 道 ， … → `(and (批评-01 :ARG0 X) (道-01 :ARG0 X :ARG1 content))`. 补充 道 ： … → `(道-01 :ARG0 X :ARG1 content :mod (补充-01))`.
      - 靠 X 背书 当选 → `(当选-01 :reason (背书-00 :ARG0 X))`.
      - 坚称 一切 纯属 巧合 → `(纯属-01 :ARG1 (一切) :ARG2 (巧合))`.
      - 据 X 报导 inside a citation → `(据-02 :ARG1 (报导-01 :ARG0 X))`.
      - 双方 握手 的 合成 照片 → `(照片 :ARG1-of (合成-01) :mod (握手-01 :ARG0 (双方)))`.
      - 怀疑 X 的 真实性 → `(真实性 :possessor X)`; keep the noun.
    - Other recorded senses: 致力于-01, 不治身亡-01, 长达-01, 印有-01, 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01, 惨死-01, 常用-01, 倡议-01, 考查-00, 自办-01, 参政-01, 空缺-01, 体检-01, 受到-02 (受到 欢迎), 现任-01, 出任-01, 不再-01, 写下-01, 誉为-01, 具-01, 为主-01, 有别-01, 首播-01, 来到-01, 选出-01, 点出-01, 拜访-01, 协助-02 (ARG2 the task), 留-01 (留在 → 留-01 :ARG1 place), 称为-01, 创刊-01, 停刊-01, 综合-01, 拥有-01, 历经-01, 流传-01, 得知-01, 发回-01, 公布-01, 声称-01, 宣称-01, 下令-01, 勾引-01, 引诱-01, 开除-01, 植入-00, 注销-00, 领养-00, 摄-00, 走到-01, 乘坐-01, 侧重-01, 负责-01, 继承-01, 讲述-01, 余下-01, 幸免于难-01, 全军覆没-01, 硕果仅存-01, 格格不入-01, 退而求其次-01, 住-01 (住在 X → 住-01 :ARG1 X), 指定-02, 投入-02, 献给-01, 捐出-01, 预定-01, 背叛-01, 防护-01, 游行-01, 游街-01, 开幕-01, 联手-01, 救助-01, 赈灾-01, 衍伸-01, 相关-01, 共同-01.
    - TV-station text:
      - 在 牌照 上 加入 条款 → `(加入-02 :ARG0 当局 :ARG1 (条款) :ARG2 (牌照))`; 加入 节目 → 加入-02 too. 加入-01 means joining an organization (加入 梦之队 → 加入-01 :ARG1 team; 加入 黑帮 → 加入-01).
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
      - as a main clause → `(have-place-91 :ARG1 entity :ARG2 place)`, or `(位于-01 :ARG0 :ARG1)` (archway gold). The Manchester gold wrote 就 在 X 周围 as `(have-location-91 :ARG0 entity :ARG1 place)`; either is accepted.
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
    - 需要 + an action → 需要-01 :ARG1 action (Manchester gold) or 需要-02 :ARG2 verb. 所需 → `(X :ARG1-of (需-01 :ARG0 …))`.
    - 原居 于 X → `(居-02 :ARG1 X :mod (原))`. 来自 X → `(来自-01 :ARG1 X)`. 具有 X 国籍 → `have-91`.
    - Tabloid: 指-02/称-02 for claims; 称-01 for naming.
    - Biography: 满-02 (未满 年龄 要求 → `(满-02 :polarity - :ARG0 (年龄) :ARG1 (要求))`), 了解-02, 评价-02, 呼吁-01 (ARG2 the action), 不再-01 (ARG0 the event that stops).
    - Video game: 看似-01, 所谓-01, 废弃-01; 含税 → include-91.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 動手脚, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 告吹, 考查, 失联, 一心, 建坊, 接触.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 政变-01, 服务-01 (暂停 服务 → `(暂停-01 :ARG1 (服务-01 :ARG0 station))`), 空袭, 袭击 (as the subject or main act), 行动-01 (调查 行动 → `(行动-01 :mod (调查-01))`), 裁决, 调查, 改革, 声明-01 (as a verb, and 透过 声明 → `:medium (声明-01)`), 哀悼, 庇护, 提案-01, 倡议-01, 解放-01 (女性 解放 → `(解放-01 :ARG1 (女性))`), 平等-01 (男女 平等 → `(平等-01 :ARG1 (男女))`), 报导-01, 发现-01 (他 的 惊人 发现 → `(thing :ARG1-of (发现-01 :ARG0 他) :ARG0-of (惊人-01))`), 呼唤-01, 计划-01 (熟知 爆炸案 计划 → `(计划-01 :ARG2 (案 :mod (爆炸-01)))`), 自信-01, 警觉-01, 清洗-01.
    - **设计 meaning "someone's design" is an event with the designer as ARG0**:
      - 展示 其 设计 → `(展示-01 :ARG1 (设计-01 :ARG0 设计师))`;
      - 其 优胜 设计 → `(设计-01 :ARG0 优胜者 :mod (优胜))`;
      - 自己 设计 风格 → `(风格 :manner-of (设计-01 :ARG0 X))`.
      - A counted 6 款 设计 in a 系列 stays the noun `(设计 :quant 6 :unit (款))`.
    - These stayed plain nouns:
      - 人道 援助, 体检, 政审, 评价, 指令, 指引, 证词, 授权, 考究, 关注, 言论, 反攻, 攻势, 变动 (经历 了 几次 变动), 欢迎 (受到 热烈 欢迎), 感慨, 努力, 天赋, 真实性, 活动 (also 活动-01), 竞选 (竞选 活动 → `(活动 :ARG1-of (identity-91 :ARG2 (竞选 …)))`), 袭击 under 宣布 … 为 (宣布 事件 为 恐怖 袭击 → `:ARG2 (袭击 :mod (恐怖))`);
      - 通知 (下达 通知; 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 决定 (做出 决定), 声明 (新 声明), 发言 (其 发言), 冲突 (爆发 冲突), 命令 (下达 命令);
      - 报道 after 的, 旌表, 保证, 记载, 奖励, 限制 (此 限制 于 1992 年 取消), 广播 in 广播 范围, 挑战 (a challenge of the show), 作品;
      - 计划 as an object or with a determiner (其 合成 计划 → `(计划 :mod (合成-01) :possessor X)`; 此 计划; 计划 as the subject of 告吹); 袭击 as an object (发动 一场 袭击);
      - **申请 as the subject of 获批** (申请 于 2001 年 获批 → `(批-01 :ARG1 (申请))`).
    - **A verb with an entry used as a noun modifier is an event, with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员 → `(成员 :mod (武装-01 :aspect performance))` (but 武装 警察 → `(警察 :mod (武装))` in the Manchester gold);
      - 竞赛 节目 → `(节目 :mod (竞赛-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`; 国歌 演奏 指挥 → `(指挥 :mod (演奏-01 :ARG1 (国歌)))`;
      - 入侵 和 杀戮 的 惯性 → `(惯性 :mod (入侵-01) :mod (杀戮-01))`; 反抗 意识 → `(意识 :mod (反抗-01))`;
      - 默哀 仪式 → `(仪式 :manner (默哀-01))`; 直播 活动 → `(活动 :manner (直播-01))`; 庆祝 游行 仪式 → `(仪式 :mod (游行-01 :purpose (庆祝-01)))`;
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
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01, 脱颖而出-01, 大惑不解-01, 大打折扣-01 …). Idioms used as attributes → `:mod` (德艺双馨, 荒诞不经, 龇牙裂嘴, 前所未有, 骇人听闻, 我行我素). As a manner → `:manner (不约而同)`. 博君一笑 as a goal → a word node. 安然无恙 as a predicate → `(have-mod-91 :ARG1 person :ARG2 (安然无恙))`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01, 放到-01, 考入-01, 贴到-01, 看成-01, 写成-01, 带到-01, 逃到-01, 赶到-01, 赶往-01, 推向-01.
- **开始/继续 + verb**: two forms are accepted.
  - The verb is the head and the aspectual verb hangs under it: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))`.
  - The aspectual verb is the head: the TV-station, biography, tabloid, episode and Manchester golds wrote `(继续-01 :ARG1 (限于-02 …))`, `(开始-01 :ARG0 X :ARG1 (播放-01 …))`, `(开始-01 :ARG0 该刊 :ARG1 (加注-00 …))`, `(继续-01 :ARG0 X :ARG1 (游说-01 …))` and `(继续-01 :ARG0 X :ARG1 (展现-01 …))`.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`.
  - 报名 参加 X → `(报名-01 :purpose (参加-01 …))`.
  - 赴 国外 担任 评委 → `(赴-01 :purpose (担任-01 …))`.
  - 有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`.
  - 上报 礼部 奏请 旌表 → `(上报-01 :ARG2 礼部 :purpose (奏请-00 :ARG1 (旌表)))`.
  - 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and (汲取-01) (设计-01)))`.
  - 运用 X 做 Y → `(运用-01 :ARG1 X :purpose Y)`: 运用 一万美元 的 预算 设计 系列; 运用 剩下 的 时间 完成 工作.
  - 系上 黑丝带 ， 表达 哀悼 → `(系上-01 … :purpose (表达-01 …))`. 聚集 在 大堂 购买 纪念品 → `(聚集-01 … :purpose (购买-01))`.
  - 乘坐 TARDIS 离开 → two ops of the sequence: `(乘坐-01 :ARG1 (ship "TARDIS"))` and `(离开-01)`. Likewise 搭乘 私人 飞机 抵 佛州 → `(and (搭乘-01 …) (抵-02 …))`, and 让 X 先 返回 家 休息 → `(让-02 :ARG2 (and (返回-01) (休息-01)) :mod (先))`; 重返 X 举行 Y → `(and (重返-01) (举行-01))`.
  - 有 N 美元 的 预算 和 N 天 的 时间 完成 作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 :ARG1-of (identity-91 :ARG2 duration))) :purpose (完成-01 :aspect performance))`. When each item has its own purpose (预算 购买 其他 布料 和 时间 完成 作品) → two have-91 under `and`, each with its own `:purpose`.
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument` (以 卫星 技术 引入 → `:instrument (技术 :mod (卫星))`; 通过 哈伯 望远镜 摄得 → `:instrument (product "哈伯" "望远镜")`; 利用 遥控 炸药 破门 → `(破-02 :instrument (炸药 :mod (遥控-01)))`).
    - But 利用 别人 休息 的 时间 练习 X ， 学习 Y → `(利用-01 :ARG1 (时间 :duration-of (休息-01)) :purpose (练习-01) :purpose (学习-01) :mod (也))`: one 利用 with two purposes.
    - 通过 帝国大厦 改造 X → `:medium (building "帝国大厦")`.
  - 透过 X ， 并 Y (by doing X, Y) → `(Y :purpose-of X)`: 评审们 透过 点出 优缺点 ， 并 选出 冠军 → `(选出-01 :purpose-of (点出-01 …))`.
  - 发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`. 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - 面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`.
  - "X 是 … Y ， 致力 于 Z" → `(and (identity-91 …) (致力于-01 :ARG0 X …))`.
  - A purpose 以 … at the end of the sentence attaches to the main verb: 计划 将 X 售予 Y ， 以 集中 发展 Z → `(计划-01 … :purpose (发展-05 :ARG1 Z :manner (集中)))`, not on 售.
  - **A sentence-initial purpose clause 为/为了 X ， Y → `(have-purpose-91 :ARG1 Y :ARG2 X)`**; the tabloid gold also wrote `(have-reason-91 :ARG1 Y :ARG2 X)` for 为了 讽刺 X ， 他们 也 报导 了 …; the episode gold wrote `(Y :purpose X)` (为 壮大 势力 ， 他们 掳走 …; 为 解决 这 问题 ， 剧组 只能 要求 …). A purpose after the verb stays `:purpose`.
  - A noun "used for / tool of" an event: 用于 表扬 … 的 奖励 → `(奖励 :purpose (表扬-01 …))`; 炫耀 地位 的 工具 → `(工具 :instrument-of (炫耀-01 …))`.
- **以 + a language, a signal, a channel or a TV system → `:medium`** (以 普通话 广播, 以 同一 讯号 播放, 以 粤语 … 等 语言 服务, 在 宽带 电视 系统 播放; 中文 媒体 → `(媒体 :medium (中文))`; 网络 媒体 → `:medium (网络)`; 透过 Twitter → `:medium (cultural-artifact "Twitter")`). Never `:manner` or `:instrument` for these.
  - Choices joined by 、/和 (以 有线 电视 、 宽带 电视 和 卫星 电视 接收) → `or`.
  - 通过 立法 (by means of legislation) → `:medium (立法-01)`.
- **以 X 形式/方式 → `:manner (形式 :mod X)` or `:manner X-event`.** Never identity-91 for these.
  - 以 投票 方式 投选 → `:manner (投票-01 :ARG0 voters)`; 以 大篇幅 刊载 → `:manner (篇幅 :mod (大))`.
  - The negated form (不会 以 队制 形式 进行) was `(进行-04 :ARG1-of (have-manner-91 :ARG2 (队制) :polarity -))`.
- **在 X 的 指令/帮助 下, 在 X 出手 相救 下 (under X's order or help) → `:cause` or `:reason` X**, never `:manner`. 在 X 和 Y 的 合作 下 → `:reason (合作-01 :ARG0 (and X Y))`. 在 X 出手 相救 下 → `:reason (and (出手-01 :ARG0 X) (相救-00 :ARG0 X))`.
- **在 X 方面 → `:topic X`, with no 方面 node** (在 演员 方面 → `:topic (演员)`; 在 欣赏 指数 方面 → `:topic (指数 …)`).
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站, Lexus GS 汽车, 哈伯 望远镜, 中央 电视台 网站, 布特 公园, 胡佛 村, 百老汇 剧院, 阿尔伯特 广场).
  - **A facility with the places before it is one name in the Manchester gold**: 在 英国 曼彻斯特 竞技场 → `(sports-facility :name (name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))`, not a country `:place`. But 曼彻斯特 维多利亚站 → `(station "维多利亚站" :place (city "曼彻斯特"))`. A modifier phrase before the name (同城 劲旅 曼彻斯特城 足球 俱乐部) was also put inside the name in that gold; a separate identity-91 is the fallback.
  - A company name includes 游戏/集团/有限 公司. A named war or operation → `(war :name "1027" "行动")`. A named election with its year, or a named match with its year → `(event :name "2000" "年" "总统大选")`, `(event :name "2017" "年" "欧洲" "冠军" "联赛" "决赛")`.
  - A long committee title with a bracket is one name, brackets included: 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 → `(执委 :ARG3-of (have-org-role-91 :ARG2 (association :name "解放军" "艺术" "系列" "（" "音乐" "专业" "）" "资格" "评审")))`.
  - A descriptive committee name made of common words (民事 紧急 情况 委员会) → `(委员会 :topic (情况 :manner (紧急) :mod (民事)))` in the Manchester gold; not a named organization, and never one glued name string.
  - An abbreviation in brackets goes into the same name: 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`. In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - Quotation marks are not ops.
    - Book-title marks 《 》 are kept as ops in the tabloid newspaper text, in news, in game titles and in TV programme titles (`:op1 "《" :op2 "都市" :op3 "有约" :op4 "》"`).
    - Drop them elsewhere, including biographies (《 国歌法 》 → `(law :name "国歌法")`) and the episode article (《 戴 立克 的 进化 》 → `(show :name (name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))`). Episode and series titles are `show`; a film is `work-of-art`.
    - The 「 」 of a quoted headline used as an article title are kept: `(publication :name "「" "苏联" "复制" "一万个" "希特勒" "」")`.
  - The middle dot of a person's name as a separate token is kept as an op in this gold (`"希拉里" "·" "克林顿"`, `"戴维" "·" "田纳特"`, `"萨尔曼" "·" "拉马丹" "·" "阿比迪"`); the season-summary gold dropped it (海蒂 · 克隆 → `:op1 "海蒂" :op2 "克隆"`).
  - 以 「 X 」 的 名义 → `:mod (名义 :name (name :op1 (x-word) …))`. Not identity-91 and not a broadcast-program.
  - A brand in 「 」 after its head (香水品牌 「 Surprise 」) → `(company "Surprise" :ARG1-of (identity-91 :ARG2 (品牌 :topic (香水) :possessor owner)))`.
  - A title after a surname is part of the name (三井 镇长, 葛培理 牧师, 克芬德 · 路丁 博士).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局, 美国 媒体 公司, 俄罗斯 科学院, 法国 内政 部, 荷兰 阿贾克斯). But:
    - a country + its army splits: 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country "以色列"))`;
    - a region + a TV station splits: 中国 中央 电视台 → `(company "中央" "电视台" :place (country "中国"))`; 台湾 TVBS → `(company "TVBS" :place (country-region "台湾"))`; 中国 新浪网 → `(newspaper "新浪网" :place (country "中国"))`;
    - a building + a group inside it: 美国 参议院 记者团 → `(记者团 :place (building "美国" "参议院"))`.
  - A city + a street splits: 温哥华 市甘比街 → `(road "甘比街" :place (city "温哥华" "市"))`. 列治文 时代坊 → `(building "时代坊" :place (city "列治文"))`.
  - **Places inside places: the smaller place is the parent.** The link to the larger place has three forms in the golds:
    - `:part` (`(各区 :part (city "香港"))`, `(city "代尔拜莱赫" :part (中部 :part (local-region "加沙" "地带")))`);
    - `:part-of` (`(city "列治文" :part-of (local-region "大" "温哥华" "地区" :part-of (province "卑诗省")))`, `(南部 :part-of (city "曼彻斯特"))`);
    - `:place` (`(city "温哥华" :place (country-region "加西"))`, `(city "日照" :place (province "山东"))`, `(天台 :place (building "帝国大厦"))`, `(state "佛罗里达" "州" :place (country "美国"))`).
    - Never make the larger place the parent. Writing a run of place tokens as one name is also accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`. 林氏 贞孝坊 → `(贞孝坊 :mod (individual-person "林氏"))`. 医院 → `(医院)`. 英国 政府 → `(政府 :place (country "英国"))`, not a named government-organization "政府".
  - **A named thing that is the subject of the first line (天桥 骄子 第十一季 是 … 节目 ， 在 … 由 美国 首播) carries the later predicates itself**: `(identity-91 :ARG1 (show … :ARG0-of (首播-01 …)) :ARG2 (节目 …))`. Do not hang 首播 under 节目.
- **Entity types:**
  - Languages (普通话, 粤语, 韩语) → language (but 中文 under `:medium` stayed a word node).
  - Companies and TV stations (BBC, BBC One, IGN) → company. Channels and programs → broadcast-program. Shows, series, episodes, exhibitions (展演) and tours → show (a named benefit concert → event). Festivals and summer camps (管乐 节, 夏令营) → festival. Named titles of honour → award.
  - News media, news websites and TV news (凤凰网, 新华网, 环球网, 新唐人 电视, 影音 俱乐部, 纽约时报) → newspaper.
    - 周报 → magazine in one gold, newspaper in the tabloid gold. 美丽佳人 → magazine or publication. DVD Talk → magazine.
    - Facebook/Twitter/推特 → cultural-artifact. 维基百科 → organization. NASA → government-organization. 天文台 → `(organization :name "天文台")`. A team in a show (梦之队) → organization.
  - Football clubs → sports-organization; a named league (英格兰 超级 联赛) and named cup matches (欧霸杯, 足总杯 总决赛) → game; stadiums → sports-facility. Bands (酷玩 乐团, 黑眼 豆豆) → social-group; a solo singer → individual-person. 伊斯兰国 → country in the Manchester gold.
  - 联合国 agencies and international NGOs → international-organization. Universities → university or school (the biography and Manchester golds wrote school). Societies and 学会 → association or academic-organization. 美术馆 → museum. A shopping mall → building. 白宫, 帝国大厦 → building. A named park or square → park. A named spaceship (TARDIS) → ship. A mosque as a place → religious-organization.
  - 梵蒂冈 → country. 天主教 → religious-organization. 台湾, 中国 大陆, 加东/加西, 前 苏联 → country-region. 加沙 → local-region. 欧洲, 亚洲 → continent. 中东 → world-region. 地球/火星/月球 → planet. 犹太 → ethnic-group. 艾滋 → disease.
  - Armed forces and army units (解放军 军乐团, 美国 空军, 美军, 临时派 爱尔兰 共和军) → military or armed-organization. 纳粹 → political-party. A named earthquake → earthquake. Elections, exams, named operations, named bombings (伦敦 七七 爆炸案) and named historical movements (文化 大革命) → event.
  - Government bodies (国会, 参议院, 铸币局, 气象署, 港府, 礼部, CRTC, 国务院, 全国 人大 常委会, 官方 in the archway gold, 白厅, 法国 内政 部) → government-organization. 全国 政协 → political-organization or government-organization. A plain 当局, 政府, 警方, 教育局 or 教育部 usually stays a word node.
  - X 籍 (party membership) → `(political-party …)` as a modifier. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`. 英国 籍 移民 → `:mod (籍 :mod (country "英国"))`.
  - **A country or region that modifies a noun → `:place`**:
    - 美国 超市 小报 → `(小报 :place (country "美国"))`; 英国 科幻 电视剧 → `(电视剧 :place (country "英国"))`;
    - 法国 科学家, 前 苏联 科学家, 美国 轰炸机, 美国 大兵, 美国 天文学家, 美国 报纸, 美国 歌手, 英国人 (→ `(人 :refer-number plural :place (country "英国"))`) → `:place`; 美国 历史 → `(历史 :place (country "美国"))`.
    - 美国 演员 → `:mod` occurred.
    - But 美国 的 外交 政策 and 美国 国债 → `:possessor`.
  - **Local place words before a noun → `:place`, not `:mod`**: 现场 观众 → `(观众 :place (现场))`; 当地 医院 → `(医院 :place (当地))`; 附近 一家 酒店 → `(酒店 :place (附近))`; 当地 球会 → `(球会 :place (当地))`; 瑞典 当地 乐团 → `(乐团 :place (当地 :op1 (country "瑞典")))`. Both runs wrote `:mod`.
- **Persons, roles, pronouns:**
  - **Write have-org-role-91 in both forms; never have-org-role-92. Give have-org-role-91 and have-rel-role-91 no `:aspect`** (both runs added `:aspect state`; the gold had none):
    - an office with the title as the parent: `(title :ARG3-of (have-org-role-91 :ARG2 org))`, with no modal triple. Examples:
      - 美丽 佳人 杂志 时尚 专栏 总监 → `(总监 :mod (专栏 :mod (时尚)) :ARG3-of (have-org-role-91 :ARG2 (magazine …)))`;
      - 该刊 编辑 → `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`;
      - 驻 英国 大使 → `(大使 :ARG0-of (驻-01 :ARG1 (country "英国")))`;
    - a named person who holds the post: `(individual-person … :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod (前))))`. 教宗/首相/女王/内政 大臣 → `:ARG3 (title)` with no ARG2. 总教练 → `:ARG3 (教练 :mod (总))`. 创始人 X → `:ARG1-of (have-org-role-91 :ARG3 (人 :ARG0-of (创始-00)))`.
      - A critic of a medium (《 IGN 》 的 X) → `(X :ARG1-of (have-org-role-91 :ARG2 (company "IGN")))`; the episode gold also wrote `:ARG0-of (have-org-role-91 :ARG1 org)`.
    - 该台 的 最大 股东 → `(股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod (该))) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)))`.
    - 其 编辑 → `(编辑 :possessor X)` also occurred.
    - 剧集 的 执行 制作 人 及 总 编剧 X → `(X :ARG0-of (identity-91 :ARG1 (and (制作人 :mod (执行-01) :place (剧集)) (编剧 :mod (总)))))`. 出任 《 眨眼 》 的 编剧 → `(出任-01 :ARG1 (编剧-00 :ARG1 (show "眨眼")))`.
  - **"他 (也) 是 A 委员 ， B 委员 ， C 主席" → one `(identity-91 :ARG1 person :ARG2 (and (委员 :ARG3-of (have-org-role-91 :ARG2 A)) (委员 :ARG3-of …) (主席 …)))`.** Do not write one have-org-role per post with the person as ARG1.
    - "X 是 A、B 等 大学 的 兼职 教授" → `(identity-91 :ARG1 X :ARG2 (教授 :mod (兼职) :place (大学 :example (and A B (等)))))`.
  - 任/先后 任 A、B、C (a series of posts) → `(任-01 :ARG1 (consecutive A B C) :mod (先后))`, each post with `:ARG3-of` the shared have-org-role-91.
  - **Kinship → have-rel-role-91** (the Manchester and tabloid golds; never -92):
    - X 的 父亲/弟弟 → `(父亲 :ARG3-of (have-rel-role-91 :ARG2 X))`;
    - a named relative: 阿贝迪 23 岁 的 哥哥 伊斯梅尔 → `(individual-person "伊斯梅尔" :ARG1-of (identity-91 :ARG2 (哥哥 :age 23 :ARG4-of (have-rel-role-91 :ARG1 (person "阿贝迪")))))`;
    - 他 的 妻儿 → `(person :refer-number plural :ARG1-of (have-rel-role-91 :ARG2 他 :ARG3 (妻儿)))`; 章小蕙 之父 → `:ARG3 (父)`;
    - the tabloid gold wrote `have-rel-role-91 :ARG3 (第一夫人 :mod (前) :place (country "美国"))`.
    - 袭击者 共犯 → `(共犯 :ARG3-of (have-rel-role-91 :ARG2 (者 :ARG0-of (袭击-01))))`.
  - Appositions:
    - 姊妹台 → `(identity-91 :ARG2 (姊妹台 :possessor other-station))`;
    - professional apposition → `have-role-91 :ARG3`;
    - other appositions → identity-91 (超级 名模 海蒂·克隆 → `(individual-person … :ARG1-of (identity-91 :ARG2 (名模 :mod (超级))))`; 美国 歌手 亚莉安娜 → `(individual-person … :ARG1-of (identity-91 :ARG2 (歌手 :place (country "美国"))))`; 恐怖 首脑 宾拉登 → identity-91; 导演 占士 · 史唐 → `(person … :ARG1-of (identity-91 :ARG2 (导演)))`; 首名 人类 — 富商 格拉斯 → `(人类 :ord 1 :ARG1-of (identity-91 :ARG2 (person "格拉斯" :ARG1-of (identity-91 :ARG2 (富商)))))`, with 人类 as the head);
    - 保安 父亲 → `(父亲 :ARG1-of (identity-91 :ARG2 (保安)))`;
    - 守节 寡妇 廖黄氏 → `(person "廖黄氏" :mod (寡妇 :mod (守节)))` also occurred;
    - a biography opening "X ， 山东 日照 人 ， … 指挥家 ， … 指挥 ， …" → a top `and` of one identity-91 per apposition.
  - **"X 的 自制 新闻 节目 《 Y 》" → the named entity is the head**: `(show "晚间" "新闻" :ARG1-of (identity-91 :ARG2 (节目 …)))`, and later mentions refer to the show.
  - X 旗下 的 公司 → `(company :mod (旗下) :possessor X)`. 旗下 的 八卦 小报 《 Y 》 → `(newspaper "《" … "》" :ARG1-of (identity-91 :ARG2 (小报 :mod (旗下) :mod (八卦))))`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`; `individual-person` with the same attributes also occurred. 他们 → plural. 我们 → 1st plural. 咱/咱们 → `:refer-person incl`.
    - 幼年 的 他 → `(person :mod (幼年) …)`.
    - Non-human 它/此/这/之 → thing, or the clause variable. A pronoun whose referent is in the same sentence is that referent's variable. 其 系列 in a sentence whose owner is not named → `(系列 :mod (其))`.
    - 一个人 (someone, in a story) → `(individual-person :refer-person 3rd :refer-number singular)`.
  - 两人/二人 → `(人 :quant 2)`. X 等 人 → `(人 :example (and X (等)))`. "X 之一" → include-91 (决赛 球队 之一 → `(X :ARG1-of (include-91 :ARG2 (球队 :refer-number plural …)))`).
  - "遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) …) :ARG2 (遇难者))`. 伤者 中 有 12 人 是 儿童 → `(identity-91 :ARG1 (人 :quant 12 :ARG1-of (include-91 :ARG2 (者 :ARG0-of (伤-01) :refer-number plural))) :ARG2 (儿童 …))`.
  - An indefinite 多少/什么/任何 that is not a question stays a word node. Use `umr-unknown` only in real or embedded questions (问 她 如何 认识 博士 → `:manner (umr-unknown)`; 为何 → `(umr-unknown :reason-of event)`; 不 知道 他 是 谁 → `(知道-01 :ARG1 (umr-unknown :ARG1-of (identity-91 :ARG2 他)))`; 不知 说 什么 → `(说-01 :ARG1 (umr-unknown))`).
  - **是否 A ， 还是 B → `(umr-choice :op1 A-event :op2 B-event)`**, with no truth-value under umr-choice. 是否 X alone → truth-value.
  - Agent nouns:
    - Keep these single tokens whole: 工作者, 考生, 网民, 幸存者, 遇难者, 优胜者, 记者, 作者, 科学家, 影评人, 罹难者.
    - The tabloid gold decomposed role nouns built on a plain action verb (读者, 看守人, 操作者, 观测员; see the tokenization exceptions).
    - Split two-token phrases: 同性恋 者 → `(者 :mod (同性恋))`. 工作 人员 → `(人员 :ARG0-of (工作-01))` (穆斯林 社区 工作 人员 → `(人员 :ARG0-of (工作-01 :place (社区 :mod (穆斯林))))`). 调查 人员 → `(人员 :ARG0-of (调查-01))`. 主要 建议 人 → `(人 :ARG0-of (建议-01 …) :mod (主要))`. 负责人 → `(人 :ARG0-of (负责-01))`.
    - 优胜 的 两位 设计师 → `(优胜者 :quant 2 :unit (位))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 本集, 每队, 时装周, 坏事, 首款, 邻国, 剧中, 俯视图, 陋习, 省内, 旧址, 视唱练耳.
  - A shared attributive before coordinated nouns is re-entrant on each noun: 各式各样 奇怪 的 新闻 与 专栏 → both 新闻 and 专栏 get `:mod 各式各样` and `:mod 奇怪`; 许多 父母 和 孩子 → `:quant 许多` on each (not on the `and`).
  - Subject-field modifiers → `:mod` in most golds.
    - The season-summary gold wrote `:topic` for the field of a person or institution: 缝纫 助手 → `(助手 :topic (缝纫))`, 时尚 编辑 → `:topic`, 乒乓 社交 俱乐部 → `(俱乐部 :topic (社交 :mod (乒乓)))`, 毕业 晚会 → `(晚会 :topic (毕业))`, 秋装 系列 → `:topic`, 八卦 小报 → `:topic`/`:mod`, 外交 政策 → `:topic`, 科幻 电视剧 → `:topic`, 政治 专栏 → `(专栏 :topic (政治))`, 安全 因素 → `(因素 :topic (安全))`.
    - Subject matter (庆典 活动, 有关 X 的 记载 → `(记载 :topic X)`) → `:topic`.
    - 历史 of X / 温哥华 的 世界 电视 → `:mod` also occurred. 收视 排行榜, 怪兽 电影 → `:mod`.
  - Stative adjectives with an entry are events: 奇怪-01, 严重-01, 大-01, 著名-01, 知名-01, 众多-01, 异常-01, 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01, 有限-01, 朴实-01, 大方-01, 荒唐-01, 荒谬-01, 可笑-01, 庞大-01, 完好-01, 有趣-01, 惨重-01, 可疑-01.
    - Words with no entry as predicates → have-mod-91:
      - 乐谱 版本 不 统一 → `(have-mod-91 :ARG0 (版本 …) :ARG1 (统一) :polarity -)`;
      - 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 …) :ARG2 (不均))`;
      - 报导 都是 真实 的 → `(have-mod-91 :ARG1 (报导-01) :ARG2 (真实) :mod (都))`;
      - 态度 偏软 → `(have-mod-91 :ARG0 (态度) :ARG1 (软 :mod (偏)))`;
      - 神情 憔悴 ， 眼睛 浮肿 → two have-mod-91.
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 有名, 显赫, 富有, 知名 演员, 高级, 怪异, 邪恶, 神秘, 特别, 特制, 强劲, 简易, 小型, 激进).
      - The tabloid gold made a few attributives into events (显著 位置 → `(位置 :ARG0-of (显著-01))`, 真实 新闻 → `(新闻 :ARG0-of (真实-01))`, 常见 用语 → `:ARG0-of (常见-01)`, 人造 卫星 → `:ARG0-of (人造-01)`). Both forms are accepted.
      - 不合理 的 地方 → `(地方 :mod (合理 :polarity -))`.
    - Adjectives joined by 、 and 甚至 (不尊重 、 亵渎 甚至 侮辱 的 行为) → `or`, with `:mod (甚至)` on the last.
  - **Degree words: write the word as a node.**
    - 非常 看重 → `:degree (非常)`; 极为 普遍 → `(普遍-01 :degree (极为))`; 很 低 → `:mod (很)`; 整整 覆盖 → `:mod (整整)`; 完全 是 虚构 的 → `:mod (完全)`; 相当 有限 → `:mod (相当)`; 过于 侧重 → `:mod (过于)`; 绝对 不能 接受 → `:mod (绝对)`.
    - Do not write `:degree intensifier/downtoner` for these.
    - Exceptions: 太 不 应该 → `(have-mod-91 :ARG1 (应该 :degree intensifier))`, 流传 甚广 → `:degree intensifier`, 十分 惊人 → `(惊人 :degree intensifier)`, 很重 的 戏份 → `(重-02 :degree intensifier)`, 最 活跃 → `(活跃-01 :degree intensifier)`, 极其 不利 → `(不利-01 :degree intensifier)`, 深感 愤怒 → `:degree intensifier`, 多达 → `(达-01 :degree intensifier)`, 最 深切 → `(深切 :degree intensifier)`, 相当 震惊 → `(震惊-01 :degree intensifier :mod (相当))`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`. 最 早 的 记载 → `(记载 :mod (早 :degree (最)))` also occurred. 太 饿 → `(饿-01 :ARG2-of (have-degree-91 :ARG3 (太)))`. 十大 → `(新闻 :quant 10 :ARG1-of (have-degree-91 :ARG2 (大)))`.
  - 超过/不到 + a quantity:
    - `(超过-01 :ARG1 (temporal-quantity …))`; `:mod (超过)` also occurred; 资金 已 超过 250 万美元 → `(超过-01 :ARG0 (资金) :ARG1 (monetary-quantity …))`;
    - 不到 → `(到-01 :polarity -)`;
    - 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`;
    - 至少/总共/共 N → `:mod (至少/共)`.
  - 本地 节目 → `(节目 :place (本地))`. 主要 → `:mod (主要)`.
  - 节目 长度 为 一 小时 → `(identity-91 :ARG1 (长度 :duration-of (节目)) :ARG2 (temporal-quantity …) :temporal (工作日))`. The time word goes on the identity-91, not on 长度.
- **Reported speech:**
  - The content is the ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`. 在 会上 表示 → `:place (会上)`, or `(上 :op1 (会))`. 向 受 影响 的 人们 表达 同情 → `(表达-01 :ARG1 (同情-01) :affectee (人 :refer-number plural …))`.
  - X 引用 报导 ， P → `(引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 P))`, with no ARG0 on 报导-01. `(and/consecutive (引用-01 :ARG0 X :ARG1 (implicit-argument)) (报导-01 :ARG0 X :ARG1 P))` also occurred.
  - BBC 报道 称 ： “ … ” → `(称-02 :ARG0 (报道-01 :ARG0 (company "BBC")) :ARG1 (and …))`.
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
    - the biography, tabloid, episode and Manchester golds wrote `have-reason-91` for a person's situation or act explained by his acts, beliefs or circumstances:
      - 因 曾 担任 … 而 知名;
      - 因为 咳嗽 … 而 没能 入选;
      - 因为 旗下 小报 改为 彩色 ， 于是 创立 …;
      - 深信 X ， 于是 诱使 …;
      - 认为 X ， 故 提倡/故此 认为 …;
      - 后来 他 出任 … ， 这集 的 剧本 才 交由 X 负责;
      - X 相当 震惊 ， 因为 他 的 妻儿 也 参与 了 … → `(have-reason-91 :ARG1 (震惊-01 …) :ARG2 (参与-01 …))`.
    - Use have-reason-91 when the cause explains a person's act, status or outcome, and have-cause-91 for physical or historical causation. Never write `:reason` on Y for these; both runs did again.
    - A 由于 B 而 C ，所以 D → `(have-cause-91 :ARG1 D :ARG2 (consecutive B C))`.
    - X 是 因为 A 而 衍生 的 产物 → `(identity-91 :ARG1 X :ARG2 (产物) :cause A)`.
    - X 是 Y ， 理应 Z ， 所以 W → `(have-reason-91 :ARG1 W :ARG2 (have-reason-91 :ARG1 Z :ARG2 (and identity identity)))`.
    - A reason-clause, purpose and result all in one sentence (因为 A ， 为 B ， 于是 C) → `(have-reason-91 :ARG1 (have-purpose-91 :ARG1 C :ARG2 B) :ARG2 A)`.
    - **鉴于 X (的 关系) ， Y → `(Y … :ARG1-of (have-reason-91 :ARG2 X))`** in the season-summary gold (鉴于 只有 3 人 晋身 时装周 关系, 鉴于 本季 为 团体 赛季); `:reason X` also occurred once. Drop 关系.
    - A short 因为/因应/基于 + a noun phrase (因为 此一 事件, 基于 安全 因素, 因应 此一 突发事件) → `:reason (noun)` on the main verb. 非 因 X 而 封闭 → `(封闭-01 :ARG1-of (have-reason-91 :ARG2 X :polarity -))`.
  - **原来 ， X (it turned out that X, explaining the previous sentence) → `(have-reason-91 :ARG1 (implicit-predicate) :ARG2 X)`** (both runs got this right; keep it).
  - A 致使 B → `(have-cause-91 :ARG1 B :ARG2 A)`, or `(A :cause-of B)` (爆炸 ， 致使 23 人 死亡 → `(爆炸-01 :cause-of (and (死亡-01) (伤-01)))`). A ， 使得/令 B (a result) → `(A :cause-of B)`.
  - 因/因为 X with no 所以 or 而, inside a clause → `(Y :cause X)` or `:reason X` (因为 咳嗽 导致 … → `(exist-91 … :reason (咳嗽-01))`). A clause that ends in 因为 X (开除 了 实习生 ， 因为 她 …) → `(have-reason-91 :ARG1 main :ARG2 X)`.
  - Keep 导致/造成 as the root verb (ARG1 cause, ARG2 result). As a relative: 因 X 而 导致 的 意外 → `(意外 :ARG1-of (导致-01 :ARG0 X))`; 事件 造成 的 伤亡 → `(伤亡-01 :ARG1-of (造成-01 :ARG0 事件))`.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`.
  - Consequences listed right after an event → `(event :cause-of (and …))`. Facts followed by 于是 引起 轩然大波 → `(have-reason-91 :ARG1 (引起-01 :ARG1 (轩然大波)) :ARG2 (and facts…))`. 令 X 大惑不解 after an event → `(event :cause-of (大惑不解-01 :ARG0 X))`.
  - **因此 / 有见于 / 见 X → `have-reason-91`**: ARG1 the result clause(s), ARG2 the reason clause(s).
    - A ， 并 B ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 …) :ARG2 (and A B))`. Never write `:reason (thing)` when the cause is in the same sentence.
    - Use `:reason (thing)` only when the cause is in the previous sentence (为此).
  - **but-91: the clause after 但/然而/不过/可是/还是 is `:ARG2`.**
    - **"A ， 但 B" contrasting a plan or a first state with what happened next (原本 A ， 但 后来 B; 起初 打算 A ， 但 …; 原先 打算 A ， 但 只能 B; 欣赏 A ， 但 认为 B) → `(but-91 :ARG1 A :ARG2 B)` as the root.**
    - In a list of a critic's statements where 但 (也/同时) adds a criticism after praise (他 给 了 X 分 ， 欣赏 A ， 但 同时 直言 B; 喜欢 A ， 但 也 指 B) and in a narrated sequence (A ， B ， 然而 C), the gold wrote `(and A … (but-91 :ARG2 B))` or `(consecutive A B (but-91 :ARG2 C))`.
    - 虽然 X ，但/不过/可是 Y → `(but-91 :ARG1 X :ARG2 Y)`. 虽然 X ， (考虑 到 …) Y with no 但 → the same `(but-91 :ARG1 X :ARG2 Y)`. 尽管 X ， Y (仍) … → `(but-91 :ARG1 Y :ARG2 X)`. 即使 X ， (还是) Y → `(but-91 :ARG1 X :ARG2 Y)`. Both runs wrote `:concession` for sentence-initial 虽然/尽管; the gold did not.
    - A long sentence with A ， 因为 B ， 虽然 C ， 不过 D ， 但 E → the Manchester gold wrote a top `and` of but-91 nodes: `(and (but-91 :ARG1 (have-reason-91 A B) :ARG2 C) (but-91 :ARG1 D) (but-91 :ARG1 E))`.
    - 不但 没有 X ， 反 (而) Y; 非但 未能 X ， 反而 Y → `(Y :substitute (X :polarity -))`, or flat ops of an `and` with X negated.
    - When both sides of the 虽然 … 但 contrast each contain an `and` of clauses, put the `and` inside each side.
    - A sentence-initial 不过/但/然而 that contrasts with the previous sentence:
      - `(but-91 :ARG2 whole-sentence)`, with no ARG1;
      - the tabloid gold wrote `(but-91 :ARG1 whole-sentence)`;
      - the season-summary gold dropped 但 and wrote a plain `and`;
      - when the sentence itself has a 虽然 … 但 contrast, use that contrast only (不过 内容 虽然 荒诞不经 ， … 仍然 遵循 … → one but-91 with ARG1 the 虽然 clause).
    - A ， 而 事实上 B (the story says A, but in fact B) → `(and A (but-91 :ARG2 (B :mod (事实上))))`.
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - **Parallel clauses with 而 / 则 / 而 … 则 → `and`.** This holds even when the clauses describe different things: 原属 A 的 牌照 改组 为 X ， 而 原属 B 的 … 则 改组 为 Y; 工作日 … 一 小时 ， 周末 则 为 半小时; 韩语 节目 … ， 越南语 节目 则 …; 他 被 杀害 ， 而 博士 则 被 带到 …; 作家 发表 推特 … ， 而 部分 人 认为 ….
    - Do not use `contrast-91` for these; both runs did again in the episode text, and the gold did not.
    - The archway gold wrote `and-contrast` for "一般 为 X ， 少数 则 为 Y".
    - A general clause followed by its specifics (两台 随后 亦 进行 改组 ： A ， 而 B) → a flat `and` of the general event and each specific.
    - Drop 则. 却 was kept as `:mod (却)` in the season-summary gold. 而是/而非 → `and-but`. 不仅 A ， (而且/并) B → `(and (A :mod (不仅)) B)`.
    - A sentence-initial adverb (不料, 另一边 厢) that covers both clauses goes on the top node: `(and … :manner (不料))`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`. X 要 Y 就 应 Z (to achieve Y one should Z) → `(Z :purpose Y)` in the episode gold. 若 顺利 夺冠 → `:ARG2 (顺利-01 :ARG0 (夺冠-01 …))`.
  - Purpose 为/为了/以/用以 X after the verb → `:purpose` (for a sentence-initial purpose, see the serial verbs).
  - **除了 X 外 ， Y → `(subtract-91 :ARG1 Y :ARG2 X)` as the root**, or `:subtraction X` on the entity of Y that X is set against (除了 固有 的 A 饰演 博士 和 B 扮演 的 C 外 ， 出演 D 的 也 有 戏份 → `(D-person :subtraction (and (博士 :ARG1-of (饰演-01 :ARG0 A)) (C :ARG1-of (扮演-01 :ARG0 B))))`; X 和 其他 Y → `(Y :subtraction X)`). Never put `:subtraction` on have-91 or another predicate.
  - **Examples at the start of a sentence (例如/如/比如):**
    - the archway gold wrote `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)`, with the implicit-predicate coreferent with the previous sentence's event; earlier golds left out ARG1;
    - the episode gold wrote `(implicit-argument :example clause)` (比如 雷娜 起初 打算 …; 比如 在 剧中 …);
    - both forms are accepted.
    - A ， 如 B 、 C 、 D (inside a sentence) → `(A :example (and B C D))`.
  - **此外/另外/然后/还有/首先 at the start of a sentence**: usually dropped. The episode gold wrote `(and :op1 (implicit-predicate) :op2 whole-sentence)` (此外 … 情节 也 被 删除; 然后 是 道具 问题; 首先 是 经费 的 问题), with the implicit-predicate coreferent with the previous item. Either form is accepted. "首先/然后 是 X 问题 ， …" → `(exist-91 :ARG1 (问题 :topic X :ARG1-of (identity-91 :ARG2 the clauses)))`.
  - Examples and lists:
    - …，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`, `(whole :example …)` or `(whole :ARG0-of (包括-01 :ARG1 (and A B …)))` (TV-station and episode golds). A sentence-initial "其他 有名 的 X 包括 A 和 B" kept 包括-01 inside have-example-91. In a clause "…表达 了 慰问 ， 包括 A 、 B …" the Manchester gold wrote `(and (表达-01 …) (包括-01 :ARG1 (and A B …)))` with no ARG0.
    - 镜头 都 在 纽约 取景 ， 其中 包括 A 、 B 、 C → 包括 hangs on 镜头 (what the 其中 refers to), not on 纽约.
    - X ： A 、 B 、 C (a list after a colon) → `(X :ARG1-of (include-91 :ARG2 (and A B C)))`.
    - X 当中 包含 A 、 B → `(X :ARG0-of (包含-01 :ARG1 (and A B)))`.
    - 其 系列 当中 的 3 款 设计 → `(设计 … :ARG1-of (include-91 :ARG2 (系列 …)))`.
    - X 等 Y → `(Y :example (and X … (等)))`, not include-91. 题材 有 A 、 B … 等 → `(题材 :example (and A B … (等)))`.
    - Inside an identity: 为 “钦旌节孝” 等 → `:ARG2 (have-example-91 :ARG1 subject :ARG2 (钦旌节孝))`.
    - 以 A、B 和 C 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and A B C (等))))`.
  - **`consecutive`** is for these:
    - plot and incident narration. In plot text, a sentence of successive acts (回到 X ， 告诉 Y …， 然而 …; 发现 … 后 试图 杀死 …， X 舍身 取命 救 了 …; 问 …， 指 …), and the content of 讲述 (试图 A ， 众人 阻止 A), are `consecutive`. Both runs wrote `and` for many of these;
    - **news of an incident, in the Manchester gold**: 警方 发现 可疑 物品 ， 出动 爆炸 控制 小组; 车站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭; 首相 称 … ， 并 在 第二天 早上 主持 …; 伯纳姆 称 … ， 向 … 致敬; 清真寺 布告 … ， 抱怨 震惊 了 负责人 ， 他 在 布告 后 继续 …; 武装 警察 破门 进入 房屋. Both runs wrote `and` for most of these;
    - explicit procedures (查访 后 报告 ， 然后 上报);
    - "A ， 结果 B" (梦之队 可 选择 … ， 结果 选择 了 X → `(consecutive (选择-01 …) (选择-01 … :mod (结果)))`; 进行 检查 ， 结果 发现 …);
    - **the life events of a biography**:
      - 当选 … ， 从此 进入 政界 ， 并于 2013 年 连任;
      - 自办 学会 ， 并 被 推举 为 主席;
      - 通过 体检 ， 并 … 考入;
      - 考入 … 之后 ， 才 开始 学习;
      - 先后 任 … ， 出任 … ， 至 … 不再 担任;
      - 提出 提案 ， 成为 建议 人;
      - 加入 黑帮 ， 近年 来 变成 激进 分子.
      - Both runs wrote `and` for these;
    - events of a told story in order (响应 … ， 甚至 怀 了 孩子).
    - Use `and` instead in these cases:
      - in encyclopedia and history text about an institution, a chain of events with 并/再/随后/遂 (申请 … ， 并于 … 获批 ， 再 于 … 启播);
      - background facts of a life told together (出生 … ， 长大 … ， 住在 … ， 常 去 … ; 就读 … ， 学习 … ， 后 被 开除);
      - the steps of one challenge in a season summary (运用 X 设计 A ， 并 运用 A 设计 B; 为 模特儿 试衣 ， 与 造型师 讨论 …);
      - a character's agreement plus action (博士 同意 ， 并 协助 …) and the parallel attempts of one scene (赶到 …， 试图 …， 未能 成功 ， 被 击 …).
  - Between nouns: 和/及/、/与 → `and`; 或 → `or`. A list of alternative places for one recurring act (在 婚丧 、 商业 活动 中 播放) → `or`.
  - "A 和 B 的 Y" with different owners (中央 电视台 和 TVBS 的 新闻节目; 文汇报 与 新浪网 的 报导; 美国 和 法国 情报部门) → one Y per owner: `(and (Y :possessor A) (Y :possessor B))`, `(and (部门 :place A) (部门 :place B))`, or `(and (报导-01 :ARG0 A) (报导-01 :ARG0 B))`.
- **Adverbs:**
  - Usually drop 并, 则, 便, 终于 (终于 立法 → `:temporal (终于)` occurred). The season-summary gold kept 并 as `:mod (并)` on a few clauses (节目组 并 事先 分为 两队); dropping it is acceptable.
  - **Keep these as `:mod (word)`**: 亦, 也, 遂, 都, 又, 已/已经, 曾, 才, 就, 早, 同样, 甚至, 却, 还, 竟然, 依然, 只/只能/只有/仅, 均, 仍然/仍, 一度, 全面, 全员, 原本, 原, 本人, 其实, 事实上, 并未, 分别, 重点, 先后, 成功, 连续, 不仅, 险 (险 被 淘汰), 结果, 据传, 亲眼, 大致, 极力, 好好, 几乎, 正好, 相当, 先, 绝对, and the repetition words 重新, 再次, 再度.
    - 只有/只 → `(exist-91 … :mod (只))` (整个 高密 只有 8 个 名额); `(人 :quant 3 :mod (只有))` (只有 3 人); 只有 《 X 》 仍 坚持 … → `(newspaper … :mod (只有))`. 只用 了 3 天 → `:duration (temporal-quantity :quant 3 :unit (天) :mod (只))`.
    - **成功 + verb → `(verb :mod (成功))`, never 成功-01** (成功 考入, 已 成功 将 X 改造 成 Y, 成功 阻止). Both runs wrote `:ARG0-of (成功-01)` in the episode text. 未能 成功 alone → `(成功-01 :polarity -)`. 取得 成功 → `(成功-01 :ARG0 X)` (the Manchester gold dropped 取得).
    - 一直 in a negated clause (一直 未能 启播) → `:mod`.
    - Do not write `:frequency` or `:manner` for 重新/再次/再度 in general (再次 体检 → `:frequency (再次)` occurred in the biography gold).
  - Time words → `:temporal` (最终, 后来, 当时, 随后, 后续, 近期, 事先, 过去, 立刻, 最后, 不久, 同时, 即将, 暂时, 此时, 这时, 刚, 甫, 最近, 曾/曾经 in the tabloid gold).
  - Manner words → `:manner` (亲自, 亲, 公开, 逐步, 逐渐, 直接, 及时, 适度, 强制, 一并, 一同, 正面, 稳定, 精确, 清楚, 大肆, 轮流, 随意, 顺利, 特意, 秘密, 神秘, 意外, 严格, 充分, 纯粹, 一致, 纷纷, 忽然, 悄悄地, 明显, 不约而同, 单独 (`:mod` in the Manchester gold)).
  - Frequency words (经常, 通常, 每天, 多次, 有时, 重复, 频繁) → `:frequency` (`:mod` also occurred).
  - 所有/每 → `:quant (所有)` in the season-summary gold (所有 挑战赛, 所有 设计师); `:mod (所有)` in the Manchester gold. 每位 设计师 → `:mod (每位)`. 某些/许多/一些/有些/大量/大批/大多数 → `:quant`.
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)` (在 拿破仑 头骨 中/上 → `(中 :op1 (头骨 …))`; 改 在 自由 神像 之下 → `(下 :op1 (work-of-art …))`; 藏于 容器 中 → `:place (中 :op1 (容器))`; 藏 在 夹克衫 或 背包 中 → `:place (or (中 :op1 A) (中 :op1 B))`). 竞技场 下方 → `(下方 :op1 (竞技场))`.
  - With an event noun or an abstract thing, drop the 中/上: 在 牌照 上 加入 → `:ARG2 (牌照)`; 于 听证会 上 → `:place (听证会)`; 在 本次 挑战 中 → `:place (挑战 :mod (本次))`; 在 标题 点出 → `:place (标题)`; 在 事件 中 受伤 → `:place (事件)`; 在 演唱会 中 走散 → `:place (演唱会)`; 在 新闻 中 出现 → `(中 :op1 (新闻))` also occurred.
  - 牌坊 上 → `:place (牌坊 :direction (上))` also occurred.
  - A sentence-initial 本次 挑战 (topic: in this challenge) → `:place (挑战 :mod (本次))` on the main event (the season-summary gold put it on the designed act or the have-91, not on 须). 本次 挑战 的 材料 → `(材料 :place (挑战 …))`.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A place where something appears (中央公园 出现 失踪人口) → `(出现-01 :ARG0 place :ARG1 thing)`.
  - A part of a place or object → `(part :part whole)`, e.g. `(港口 :part (北部 :part (加沙)))`, `(右下角 :part (文))`, `(头版 :part newspaper)`.
    - 车队 的 7 名 工作者 → `(工作者 :part (车队))`. 杂志 内页 → `(内页 :part (杂志))`; 杂志 封面 → `(封面 :part (杂志))`.
    - `:part-of` also occurred (纸本/网络版/内容 :part-of the newspaper, 机身 :part-of 飞机, 底部/屋顶/正面 :part-of the building, 剧本 :part-of the show, 炸弹 的 炸药 → `(炸药 :part-of (炸弹))`, 球场 周边 → `(周边 :part-of (球场))`). Either direction is accepted for these.
  - X 被 Y 的 位置 → `(位置 :place-of (Y-event …))`.
  - Moving to a place → `:goal` or the verb's ARG1 (回到/来到/走到/赶到/赶往/返回/重返 X → `:ARG1 X`). 从 叙利亚 回来 → `(回来-01 :ARG1 (country "叙利亚"))` in the Manchester gold. 从 X 迁至 Y → `(迁至-01 :ARG1 … :ARG2 Y :source X)`. 联同 X 迁至 → `:companion X`. 从 海外 购入 → `:place (海外)`. 联同 X 担任/前往/胜出 → `:companion X`. A 与 B 走到 X → `(走到-01 :ARG0 (and A B))`. A 亦 与 B 联手 捐出 → `(捐出-01 :ARG0 (and A B) :manner (联手-01) :mod (亦))`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是/并非 → identity-91 with `:polarity -`.
    - "A 为 B 的 一种 ， 是 C" (two predications on one subject) → identity-91 nested: `(identity-91 :ARG1 (identity-91 :ARG1 A :ARG2 B) :ARG2 C)`; `and` is the fallback. "国歌 是 A 、 是 B" and "这 是 A ， 也 是 B" → `(and (identity-91 :ARG1 X :ARG2 A) (identity-91 :ARG1 X :ARG2 B))`.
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
    - 跟 X 有 联系 → `(联系-02 :ARG1 X)`; the relation noun is the predicate.
  - exist-91 for:
    - a place with something in it: 台金 地区 内 有 至少 10 座 X; 湖南省 至少 有 1 座; 国歌 中 有 中国 故事 → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 (故事 …))`; 机身 和 机翼 上 有 标志; 在 … 方面 没有 统一 标准;
    - "A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`;
    - X 有 … 的 嫌疑 → `(exist-91 :ARG0 X :ARG1 (嫌疑 :mod (煽动-01 …)))`.
  - 有 学校/有 学生/有 学者 (some) → `(学校 :quant (有))` or no node, with no have/exist node. 本季 有 16 位 设计师 争取 … → `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :temporal (本季))`.
  - Passives:
    - 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)`. 获 X 批准/发放 → the agent goes on that verb. 后 被 开除 (by the school named earlier) → `(开除-01 :ARG0 school :ARG1 person)`.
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
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`; 23 人 死亡 → `(死亡-01 :ARG1 (人 :quant 23))`. 身亡-01 / 不治身亡-01 / 惨死-01 / 受伤-01 take `:ARG0`.
- **Demonstratives and possession:**
  - 此/这/该/这种/这场/这次/本次 X → `(X :mod (word))`. With a classifier, split it: 这座 牌坊 → `(牌坊 :mod (这) :unit (座))`; 这张 照 → `(照 :mod (这) :unit (张))`; 这架 飞机 → `(飞机 :mod (这) :unit (架))`; 这场 危机 → `(危机 :mod (这) :unit (场))`; 这条 推特 → `(推特 :mod (这) :unit (条))`. 这起/此一 as one token → `:mod (这起)`/`:mod (此)`. 这些 现象 → `:mod`/`:quant (这些)`.
  - X 的 Y → `(Y :possessor-of X)`. This inverted form is in four golds. `(Y :possessor X)` occurred in older golds, throughout the TV-station gold, in the biography gold (他 的 努力, 我们 的 国歌), in the season-summary gold (其 系列), in the tabloid gold (其 内容, 看守人 的 孩子), in the episode gold (这集 的 背景, 格拉斯 的 指令, 博士 的 踪影) and in the Manchester gold (阿贝迪 的 住处, 她 的 神情). Never write `:poss` or `:poss-of`.
  - Members → `:part`. Body parts → `:part-of` or `:part` (头骨 :part 拿破仑; 脸庞 :part 撒旦魔; 遗骸 :part-of 拿破仑; 眼睛 :part-of person; 袭击者 身躯 → `(身躯 :part (者 …))`).
  - A station's channels → `(频道 :part-of station)` or `:possessor`.
  - A team and its members: 梦之队 的 设计师 → `(设计师 :part (organization "梦之队"))`; 保持真我队 的 两名 队员 → `(队员 … :part-of (organization …))`; 两队 人数 → `(人数 :part (队 :quant 2))`; 两队 球员 → `(球员 :part-of (队 :quant 2))`. 其余 的 戴 立克 → `(其余 :part (ethnic-group …))`. 多国 领导人 和 政府 → `(领导人 :mod (国 :quant (多)))`, `(政府 :mod 国)`. 袭击者 “ 网络 ” → `(网络 :part-of (者 …))`.
- **Aspect:** never use `achievement`.
  - A single completed event, including a purpose or a historical event (表扬, 兴建, 执政 in history, 设 总部/分部 when founded) → `performance`.
    - **Biography, season summary, plot summary, incident news and tabloid stories: almost every event is `performance`.** This covers:
      - purposes (招生, 参加, 推广, 普及, 体检, 完成 作品, 购买 布料, 汲取 灵感, 找寻 灵感, 讽刺, 见证, 认领);
      - the act required by 须 (设计 a garment);
      - the examples in a list of misdeeds (改变, 嬉笑, 打闹, 播放, 演唱, 使用);
      - posts and tasks done once: 担任 评委 and 担任 评审 in one season, 带队, 演出, 举办 讲座, 学习 音乐 in childhood, 加入 a team, 竞赛 节目, 有关 时装 设计 → 设计-01 performance, 晋身 时装周, 协助 完成, 指导;
      - single acts of a told story: 引用, 报导, 拍, 公布, 引起, 刊登, 收看, 逃走, 合作, and announced future single events (举行 守夜 仪式, 举行 演唱会, 重返).
    - Both runs wrote `process`, `activity` or `habitual` for these; avoid those three unless the text marks repetition explicitly (连续 十年 都 提出 → habitual or performance). 立法-01 → process.
    - Exceptions in the season-summary gold: 淘汰-01 and 豁免-01 inside 豁免权 → `process`; 宣传-01, 拍摄-01, 出席-01 under 用作 → `process`.
    - Filming a show (拍摄, 取景) → `habitual` in the episode gold.
    - In the Manchester gold: 临近 尾声 → `state`; 爆炸-01 as a modifier (爆炸 装置) → `process`; 救治 on site → `endeavor`; 继续 泄露 → 继续-01 `activity` with 泄露 `process`.
  - Ongoing → `activity`.
  - States → `state`. This covers:
    - identity, have-91/exist-91, 须-01, 必须-01, 认为, 见, 言 (据 X 所言), 坚持 (a stance), 拥有, 打算, 考虑 到;
    - holding a post (任, 现任, 出任, 担任 a post, 不再, 连任), and a finished stop described as a property (已经 停止 发行 → 停止-01 state);
    - 知名, 掌控 (a procedure), 用作, 包含, 价值, 剩下;
    - scene descriptions with 着/著, 降 暴雨, 维持, 被 困, 限于, and statements of results.
  - Customary acts, policies, rules and regular broadcasting or publishing (播放 节目, 广播, 回放, 轮流 担任, 发行, 报导 as the paper's habit, 加注 警语, someone's job: 工作 的 剧院, 常 去 清真寺 礼拜) → `habitual`.
  - Attempts and plans (计划), self-study (自学), joining a team (参加 宣传队) → `endeavor`. Unfinished movement (追 侏儒, 跑) → `endeavor`. The 让 under 呼吁 → endeavor.
  - 水浸, 倾泻, 增加, and the planned content of 计划/打算 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`. An era word node does not need one.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :overlap X)` or `(date :contained X)`.
  - Generic or permanent states → `(present-reference :overlap X)` or `(document-creation-time :overlap X)`. States still true now → `(document-creation-time :overlap X)` (天桥 骄子 第十一季 是 … 节目 → `(document-creation-time :overlap identity-91)`). 目前 … 已经 停刊 → `(document-creation-time :depends-on 停刊-01)`.
  - **Encyclopedia and history text: give almost every event its own triple with document-creation-time** (`:before` for past events, `:overlap` for present states). Add only a few intra-sentence links (X 后 Y, a purpose). Do not chain every event of the sentence with `:overlap`; the runs did, the gold did not.
    - A sentence with no date may be linked to the main event of the previous sentence (`(s14 计划 :overlap s15 计划)`).
  - Biography: a dated event gets only `(date :overlap event)`; the other clauses link to the main clause of their sentence; undated sentences get `(document-creation-time :before main)`.
  - News: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. The Manchester gold also linked some sentences' main events to the previous sentence's event (`(s4 事发 :after s5 宣布)`).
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

The practice material is given to you in 12 parts; this is part 12. The current notes already hold what you wrote from the earlier parts.

## Practice document 18 (zh-t0007)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年 2 月 5 日 在 日本 发布 。
2	此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。
3	江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。
4	他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。
5	可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。
6	他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事件 等 。
7	柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。
8	金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。
9	但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。
10	他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。
11	之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。
12	经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。
13	但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。
14	在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。
15	轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。
16	在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。
17	而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。
18	之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。
19	柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。
20	柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。
21	金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的 死者 是 另 一个 掌权者 双叶 要 。
22	透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。
23	柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。
24	在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。
25	柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。
26	浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。
27	金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。
28	可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。
29	金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。
30	他们 亦 发现 了 土田 文子 。
31	金田一 最后 揭露 真凶 为 日冲 龙平 。
32	日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。
33	鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。
34	此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。
35	在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。
36	他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。
37	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。
38	他们 还 在 地下 矿坑 发现 大量 炸弹 。
39	二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
40	柯南 之后 亦 击败 浅见 京太郎 。
41	在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。
42	他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。
43	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。
44	他们 还 遇到 鸟羽 美悠 。
45	二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
46	但 日冲 龙平 却 带走 了 日冲 龙一 。
47	金田一 最终 成功 击败 日冲 龙平 。
48	二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿 抢 到手 ， 并 把 岛屿 名称 更 改为 夕闇岛 。
49	而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。
50	此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。
51	大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。
52	在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。
53	「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。
54	「 移动 」 指令 能 让玩家 移动 至 不同 地点 。
55	「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。
56	「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。
57	而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。
58	此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 的 关键词 。
59	除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。
60	俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。
61	3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。
62	笔记 调查 即 检查 物品 并 填写 答案 。
63	当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。
64	「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。
65	在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。
66	在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。
67	当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。
68	若 生命 条 下跌 至 零 ， 游戏 将会 结束 。
69	此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。
70	足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。
71	滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。
72	定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。
73	锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。
74	于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒险 解谜 任天堂 DS 游戏 ， 并且 表示 此 游戏 将会于 2009 年 2 月 5 日 发布 ， 其 价格 为 5040 円 （ 含税 ） 。
75	此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。
76	此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。
77	此 游戏 的 销量 不错 。
78	在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
79	在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。
80	在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
81	截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。
82	截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / identity-91
    :ARG1 (s1b / game
        :name (s1c / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》"))
    :ARG2 (s1d / 游戏
        :quant 1
        :unit (s1e / 款)
        :medium (s1f / product
            :name (s1g / name :op1 "任天堂" :op2 "DS"))
        :ARG1-of (s1h / 开发-01
            :ARG0 (s1i / company
                :name (s1j / name :op1 "南梦宫" :op2 "万代" :op3 "游戏"))
            :aspect performance)
        :ARG1-of (s1k / 发布-01
            :temporal (s1l / date-entity :year 2009 :month 2 :day 5)
            :place (s1m / country
                :name (s1n / name :op1 "日本"))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / 作为-02
    :ARG0 (s2b / and
        :op1 (s2c / individual-person
            :name (s2d / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2e / individual-person
            :name (s2f / name :op1 "金田一一")))
    :ARG1 (s2g / 主角)
    :manner (s2h / 交替-01
        :ARG0 s2b
        :aspect habitual)
    :temporal (s2i / 章节
        :mod (s2j / 每个)
        :part (s2k / 游戏
            :mod (s2l / 此)))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / 来到-01
    :ARG0 (s3b / 一行人
        :example (s3c / and
            :op1 (s3d / individual-person
                :name (s3e / name :op1 "江户川" :op2 "柯南"))
            :op2 (s3f / individual-person
                :name (s3g / name :op1 "毛利" :op2 "兰"))
            :op3 (s3h / individual-person
                :name (s3i / name :op1 "毛利" :op2 "小五郎"))
            :op4 (s3j / individual-person
                :name (s3k / name :op1 "阿笠" :op2 "博士"))
            :op5 (s3l / 等)))
    :ARG1 (s3m / island
        :name (s3n / name :op1 "夕闇岛")
        :ARG1-of (s3o / identity-91
            :ARG2 (s3p / 旅游胜地)))
    :purpose (s3q / 调查-01
        :ARG0 s3b
        :ARG1 (s3r / 现象
            :mod (s3s / 思义
                :mod (s3t / 不可))
            :ARG1-of (s3u / identity-91
                :ARG2 (s3v / 神隐)))
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / consecutive
    :op1 (s4b / 遇上-01
        :ARG0 (s4c / person :refer-person 3rd :refer-number plural)
        :ARG1 (s4d / individual-person
            :name (s4e / name :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4f / 决定-01
        :ARG0 s4c
        :ARG1 (s4g / 协助-02
            :ARG0 s4c
            :ARG1 s4d
            :ARG2 (s4h / 寻找-01
                :ARG0 s4d
                :ARG1 (s4i / and
                    :op1 (s4j / individual-person
                        :name (s4k / name :op1 "金田一一"))
                    :op2 (s4l / individual-person
                        :name (s4m / name :op1 "剑持勇")
                        :ARG1-of (s4n / identity-91
                            :ARG2 (s4o / 刑事)))
                    :ARG1-of (s4p / 神隐-00
                        :aspect performance))
                :aspect process)
            :aspect endeavor)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG2 (s5b / 杀-01
        :ARG1 (s5c / individual-person
            :name (s5d / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (s5e / have-rel-role-92
                :ARG2 (s5f / individual-person
                    :name (s5g / name :op1 "金田一"))
                :ARG3 (s5h / 同学
                    :mod (s5i / 中学))
                :aspect state))
        :temporal (s5j / 寻找-01
            :ARG0 (s5k / implicit-argument)
            :ARG1 s5f
            :aspect activity)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 发现-01
    :ARG0 (s6b / person :refer-person 3rd :refer-number plural)
    :ARG1 (s6c / 事件
        :quant (s6d / 很多)
        :ARG0-of (s6e / 奇怪-01
            :aspect state)
        :ARG0-of (s6f / 包括-01
            :ARG1 (s6g / and
                :op1 (s6h / island
                    :name (s6i / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                    :ARG1-of (s6j / 描述-01
                        :ARG0 (s6k / individual-person
                            :name (s6l / name :op1 "金田一"))
                        :aspect performance))
                :op2 (s6m / 惨剧
                    :temporal (s6n / 前
                        :op1 (s6o / temporal-quantity :quant 25
                            :unit (s6p / 年))))
                :op3 (s6q / 事件
                    :topic (s6r / 自杀-01
                        :ARG0 (s6s / individual-person
                            :name (s6t / name :op1 "一之濑" :op2 "惠一"))
                        :aspect performance))
                :op4 (s6u / 等))
            :aspect state))
    :temporal (s6v / 调查-01
        :ARG0 s6b
        :aspect activity)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 找出-01
        :ARG0 (s7c / individual-person
            :name (s7d / name :op1 "柯南"))
        :ARG1 (s7e / individual-person
            :name (s7f / name :op1 "滨田" :op2 "凉子")
            :ARG1-of (s7g / identity-91
                :ARG2 (s7h / 真凶)))
        :temporal (s7i / 最终)
        :ARG0-of (s7j / 成功-01
            :aspect state)
        :aspect performance)
    :op2 (s7k / identity-91
        :ARG1 (s7l / 身份
            :mod (s7m / 真实)
            :possessor s7e)
        :ARG2 (s7n / individual-person
            :name (s7o / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7p / have-rel-role-92
                :ARG2 (s7q / individual-person
                    :name (s7r / name :op1 "惠一"))
                :ARG3 (s7s / 女儿)
                :aspect state))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / identity-91
    :ARG1 (s8b / 原因
        :reason-of (s8c / 来到-01
            :ARG0 (s8d / individual-person
                :name (s8e / name :op1 "金田一"))
            :ARG1 (s8f / island
                :name (s8g / name :op1 "夕闇岛"))
            :aspect performance))
    :ARG2 (s8h / 邀请-01
        :ARG0 (s8i / individual-person
            :name (s8j / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8d
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG2 (s9b / 发现-01
        :ARG0 (s9c / and
            :op1 (s9d / individual-person
                :name (s9e / name :op1 "金田一"))
            :op2 (s9f / individual-person
                :name (s9g / name :op1 "剑持"))
            :ARG1-of (s9h / 神隐-00
                :aspect performance))
        :ARG1 (s9i / have-location-91
            :ARG1 s9c
            :ARG2 (s9j / 岛屿
                :quant 1
                :unit (s9k / 个)
                :ARG0-of (s9l / 看似-01
                    :ARG1 (s9m / island
                        :name (s9n / name :op1 "夕闇岛")
                        :temporal (s9o / 前
                            :op1 (s9p / temporal-quantity :quant 25
                                :unit (s9q / 年))))
                    :aspect state)
                :ARG1-of (s9r / identity-91
                    :ARG2 (s9s / island
                        :name (s9t / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))))
            :aspect state)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 通信-00
    :ARG0 (s10b / person :refer-person 3rd :refer-number plural)
    :ARG2 (s10c / individual-person
        :name (s10d / name :op1 "柯南"))
    :instrument (s10e / 徽章
        :mod (s10f / 通信-01
            :aspect state)
        :mod (s10g / 侦探)
        :ARG1-of (s10h / 捡回-01
            :aspect performance))
    :aspect activity)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 杀-01
        :ARG1 (s11c / 男子
            :quant 1
            :unit (s11d / 名))
        :place (s11e / 图书馆)
        :aspect performance)
    :op2 (s11f / 声称-01
        :ARG0 (s11g / 人
            :mod (s11h / 岛上))
        :ARG1 (s11j / identity-91
            :ARG1 (s11k / 人
                :mod (s11l / 那个))
            :ARG2 (s11m / individual-person
                :name (s11n / name :op1 "一之濑" :op2 "惠一")
                :ARG1-of (s11o / identity-91
                    :ARG2 (s11p / 者
                        :ARG0-of (s11q / 掌权-01
                            :place (s11r / 岛上)
                            :aspect state))))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 发现-01
    :ARG0 (s12b / individual-person
        :name (s12c / name :op1 "金田一"))
    :ARG1 (s12d / identity-91
        :ARG1 (s12e / 真凶)
        :ARG2 (s12f / individual-person
            :ARG0-of (s12g / 声称-01
                :ARG1 (s12h / individual-person
                    :name (s12i / name :op1 "鸟羽" :op2 "美鹤")
                    :ARG1-of (s12j / have-rel-role-92
                        :ARG2 (s12k / individual-person
                            :name (s12l / name :op1 "鸟羽" :op2 "美佐"))
                        :ARG3 (s12m / 母亲)
                        :aspect state))
                :aspect state))
        :aspect state)
    :manner (s12n / 调查-01
        :ARG0 s12b
        :aspect activity)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG2 (s13b / 带走-01
        :ARG0 (s13c / individual-person
            :name (s13d / name :op1 "日冲" :op2 "龙平")
            :ARG1-of (s13e / identity-91
                :ARG2 (s13f / 领袖
                    :mod (s13g / 矿工))))
        :ARG1 (s13h / individual-person
            :name (s13i / name :op1 "美鹤"))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 袭击-01
    :ARG1 (s14b / island
        :name (s14c / name :op1 "夕闇岛")
        :ARG1-of (s14d / 所在-01
            :ARG0 (s14e / individual-person
                :name (s14f / name :op1 "柯南"))
            :aspect state))
    :instrument (s14g / 炸弹)
    :manner (s14h / 接连)
    :temporal (s14i / 解破-01
        :ARG0 (s14j / individual-person
            :name (s14k / name :op1 "金田一"))
        :ARG1 (s14l / 案件)
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 炸毁-01
    :ARG1 (s15b / and
        :op1 (s15c / 轮船)
        :op2 (s15d / 餐厅
            :mod (s15e / 海上))
        :op3 (s15f / 馆
            :mod (s15g / 乡土)
            :mod (s15h / 数据)))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / 发现-01
    :ARG0 (s16b / individual-person
        :name (s16c / name :op1 "柯南"))
    :ARG1 (s16d / 矿坑
        :quant 1
        :unit (s16e / 个)
        :ARG1-of (s16f / 废弃-01
            :aspect state))
    :place (s16g / 下
        :op1 (s16h / 资料馆
            :mod (s16i / 乡土)
            :ARG1-of (s16j / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / 神隐-00
    :ARG1 (s17b / 侦探团
        :mod (s17c / 少年))
    :temporal (s17d / 调查-01
        :ARG0 s17b
        :ARG1 (s17e / 矿坑
            :ARG1-of (s17f / 废弃-01
                :aspect state))
        :aspect activity)
    :temporal (s17g / 当晚)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 发现-01
        :ARG0 (s18c / individual-person
            :name (s18d / name :op1 "柯南"))
        :ARG1 (s18e / 尸体
            :possessor (s18f / and
                :op1 (s18g / individual-person
                    :name (s18h / name :op1 "箍" :op2 "山彻")
                    :ARG1-of (s18i / identity-91
                        :ARG2 (s18j / 记者
                            :ARG0-of (s18k / 调查-01
                                :ARG1 (s18l / 惨剧
                                    :temporal (s18m / 前
                                        :op1 (s18n / temporal-quantity :quant 25
                                            :unit (s18o / 年))))
                                :aspect activity))))
                :op2 (s18p / individual-person
                    :name (s18q / name :op1 "宫濑")
                    :ARG1-of (s18r / have-rel-role-92
                        :ARG2 s18g
                        :ARG3 (s18s / 导师)
                        :aspect state))))
        :manner (s18t / 接连)
        :aspect performance)
    :op2 (s18u / exist-91
        :ARG1 (s18v / 附近
            :op1 s18e)
        :ARG2 (s18w / 炸弹)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19a / 发现-01
    :ARG0 (s19b / individual-person
        :name (s19c / name :op1 "柯南"))
    :ARG1 (s19d / exist-91
        :ARG1 (s19e / 事件
            :topic (s19f / 袭击-01
                :instrument (s19g / 炸弹)
                :aspect performance))
        :ARG2 (s19h / 犯人
            :quant 2
            :unit (s19i / 个)
            :ARG1-of (s19j / identity-91
                :ARG2 (s19k / and
                    :op1 (s19l / 真凶)
                    :op2 (s19m / 者
                        :ARG0-of (s19n / 抄袭-01
                            :aspect performance)))))
        :aspect state)
    :mode expressive
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 找出-01
        :ARG0 (s20c / individual-person
            :name (s20d / name :op1 "柯南"))
        :ARG1 (s20e / individual-person
            :name (s20f / name :op1 "仓本" :op2 "高史")
            :ARG1-of (s20g / identity-91
                :ARG2 (s20h / 者
                    :ARG0-of (s20i / 抄袭-01
                        :aspect performance)))
            :ARG1-of (s20j / have-rel-role-92
                :ARG2 (s20k / individual-person
                    :name (s20l / name :op1 "木本" :op2 "阳司")
                    :ARG1-of (s20m / identity-91
                        :ARG2 (s20n / 者
                            :ARG0-of (s20o / 掌权-01
                                :place (s20p / 岛屿)
                                :aspect state))))
                :ARG3 (s20q / 秘书)
                :aspect state))
        :temporal (s20r / 最终)
        :aspect performance)
    :op2 (s20s / but-91
        :ARG2 (s20t / 掳走-01
            :ARG0 (s20u / 真凶
                :mod (s20v / 袭击-01
                    :instrument (s20w / 炸弹)
                    :aspect performance))
            :ARG1 s20k
            :aspect performance)))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 发现-01
        :ARG0 (s21c / individual-person
            :name (s21d / name :op1 "金田一"))
        :ARG1 (s21e / 女孩
            :quant 1
            :unit (s21f / 个)
            :ARG0-of (s21g / 失忆-00
                :reason (s21h / 目睹-01
                    :ARG0 s21e
                    :ARG1 (s21i / 事件
                        :topic (s21j / 杀-01
                            :aspect performance))
                    :aspect performance)
                :aspect state))
        :place (s21q / 上
            :op1 (s21r / 海滩))
        :temporal (s21k / 后
            :op1 (s21l / 解决-01
                :ARG0 s21c
                :ARG1 (s21m / 事件
                    :topic (s21n / 杀-01
                        :ARG1 (s21o / individual-person
                            :name (s21p / name :op1 "一之濑" :op2 "惠一"))
                        :aspect performance))
                :aspect performance))
        :aspect performance)
    :op2 (s21s / 声称-01
        :ARG0 (s21t / 岛民)
        :ARG1 (s21u / identity-91
            :ARG1 (s21v / 者
                :ARG0-of (s21w / 死-01
                    :aspect state)
                :place s21m)
            :ARG2 (s21x / individual-person
                :name (s21y / name :op1 "双叶" :op2 "要")
                :ARG1-of (s21z / identity-91
                    :ARG2 (s21aa / 者
                        :mod (s21ab / 另)
                        :quant 1
                        :unit (s21ac / 个)
                        :ARG0-of (s21ad / 掌权-01
                            :aspect state))))
            :aspect state)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 找出-01
        :ARG0 (s22c / individual-person
            :name (s22d / name :op1 "金田一"))
        :ARG1 (s22e / individual-person
            :name (s22f / name :op1 "须永" :op2 "秀雄")
            :ARG1-of (s22g / identity-91
                :ARG2 (s22h / 真凶)))
        :medium (s22i / 证词
            :possessor (s22j / 女孩
                :ARG0-of (s22k / 失忆-00
                    :aspect state)))
        :aspect performance)
    :op2 (s22l / but-91
        :ARG2 (s22m / 逃走-01
            :ARG0 s22e
            :aspect performance)))

# ::snt 23
# sentence level graph:
(s23a / 参加-01
    :ARG0 (s23b / individual-person
        :name (s23c / name :op1 "柯南"))
    :ARG1 (s23d / 宴会
        :ARG1-of (s23e / 举办-01
            :ARG0 (s23f / 者
                :ARG0-of (s23g / 掌权-01
                    :place (s23h / island
                        :name (s23i / name :op1 "夕闇岛"))
                    :aspect state))
            :aspect performance))
    :purpose (s23j / 调查-01
        :ARG0 s23b
        :ARG1 (s23k / 惨剧
            :temporal (s23l / 前
                :op1 (s23m / temporal-quantity :quant 25
                    :unit (s23n / 年))))
        :aspect process)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 杀-01
        :ARG1 (s24c / individual-person
            :name (s24d / name :op1 "土田" :op2 "幸惠")
            :ARG1-of (s24e / have-rel-role-92
                :ARG2 (s24f / individual-person
                    :name (s24g / name :op1 "土田" :op2 "文子")
                    :ARG1-of (s24h / identity-91
                        :ARG2 (s24i / 者
                            :ARG0-of (s24j / 掌权-01
                                :aspect state))))
                :ARG3 (s24k / 女儿)
                :aspect state))
        :place (s24l / 宴会)
        :aspect performance)
    :op2 (s24m / 杀-01
        :ARG1 (s24n / individual-person
            :name (s24o / name :op1 "水川" :op2 "英二")
            :ARG1-of (s24p / have-rel-role-92
                :ARG2 (s24q / individual-person
                    :name (s24r / name :op1 "水川" :op2 "助吉")
                    :ARG1-of (s24s / identity-91
                        :ARG2 (s24t / 者
                            :ARG0-of (s24u / 掌权-01
                                :aspect state))))
                :ARG3 (s24v / 儿子)
                :aspect state))
        :place s24l
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 发现-01
        :ARG0 (s25c / individual-person
            :name (s25d / name :op1 "柯南"))
        :ARG1 (s25e / identity-91
            :ARG1 (s25f / 真凶)
            :ARG2 (s25g / individual-person
                :name (s25h / name :op1 "土田" :op2 "明美")
                :ARG1-of (s25i / have-rel-role-92
                    :ARG2 (s25j / individual-person
                        :name (s25k / name :op1 "土田" :op2 "文子"))
                    :ARG3 (s25l / 女儿)
                    :aspect state))
            :aspect state)
        :temporal (s25m / 最终)
        :aspect performance)
    :op2 (s25n / but-91
        :ARG2 (s25o / identity-91
            :ARG1 (s25p / 使者
                :mod (s25q / 指)
                :possessor s25g)
            :ARG2 (s25r / individual-person
                :name (s25s / name :op1 "浅见" :op2 "京太郎")
                :ARG1-of (s25t / identity-91
                    :ARG2 (s25u / 真凶
                        :mod (s25v / 袭击-01
                            :instrument (s25w / 炸弹)
                            :aspect performance))))
            :aspect state)))

# ::snt 26
# sentence level graph:
(s26a / 掳走-01
    :ARG0 (s26b / individual-person
        :name (s26c / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26d / and
        :op1 (s26e / individual-person
            :name (s26f / name :op1 "土田" :op2 "文子"))
        :op2 (s26g / individual-person
            :name (s26h / name :op1 "水川" :op2 "助吉")))
    :temporal (s26i / 逃走-01
        :ARG0 s26b
        :aspect activity)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27a / 带到-01
    :ARG0 (s27b / individual-person
        :name (s27c / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27d / individual-person
        :name (s27e / name :op1 "金田一"))
    :ARG2 (s27f / 公馆
        :possessor (s27g / individual-person
            :name (s27h / name :op1 "三井" :op2 "镇长")))
    :temporal (s27i / 后
        :op1 (s27j / 侦破-01
            :ARG0 s27d
            :ARG1 (s27k / 案件)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28a / but-91
    :ARG2 (s28b / 包围-01
        :ARG0 (s28c / 矿工)
        :ARG1 (s28d / 公馆)
        :temporal (s28e / 后
            :op1 (s28f / 进入-01
                :ARG0 (s28g / individual-person
                    :name (s28h / name :op1 "金田一"))
                :ARG1 s28d
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 发现-01
        :ARG0 (s29c / individual-person
            :name (s29d / name :op1 "金田一"))
        :ARG1 (s29e / 尸体
            :quant 1
            :unit (s29f / 具))
        :aspect performance)
    :op2 (s29g / 声称-01
        :ARG0 (s29h / 人
            :example (s29i / and
                :op1 (s29j / individual-person
                    :name (s29k / name :op1 "日冲" :op2 "龙平"))
                :op2 (s29l / 等)))
        :ARG1 (s29m / identity-91
            :ARG1 (s29n / 者
                :ARG0-of (s29o / 死-01
                    :aspect state))
            :ARG2 (s29p / individual-person
                :name (s29q / name :op1 "三井" :op2 "镇长"))
            :aspect state)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30a / 发现-01
    :ARG0 (s30b / person :refer-person 3rd :refer-number plural)
    :ARG1 (s30c / individual-person
        :name (s30d / name :op1 "土田" :op2 "文子"))
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31a / 揭露-01
    :ARG0 (s31b / individual-person
        :name (s31c / name :op1 "金田一"))
    :ARG1 (s31d / identity-91
        :ARG1 (s31e / 真凶)
        :ARG2 (s31f / individual-person
            :name (s31g / name :op1 "日冲" :op2 "龙平"))
        :aspect state)
    :temporal (s31h / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32a / consecutive
    :op1 (s32b / 困-01
        :ARG0 (s32c / individual-person
            :name (s32d / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32e / 人
            :example (s32f / and
                :op1 (s32g / individual-person
                    :name (s32h / name :op1 "金田一"))
                :op2 (s32i / 等)))
        :place (s32j / 中
            :op1 (s32k / 小屋
                :mod (s32l / 炸弹)))
        :aspect performance)
    :op2 (s32m / 救出-01
        :ARG0 (s32n / individual-person
            :name (s32o / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 s32e
        :mod (s32p / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / 表明-01
    :ARG0 (s33b / individual-person
        :name (s33c / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33d / identity-91
        :ARG1 s33b
        :ARG2 (s33e / individual-person
            :name (s33f / name :op1 "鸟羽" :op2 "美悠")
            :ARG1-of (s33g / have-rel-role-92
                :ARG2 (s33h / individual-person
                    :name (s33i / name :op1 "鸟羽" :op2 "美佐"))
                :ARG3 (s33j / 姊姊)
                :aspect state))
        :aspect state)
    :temporal (s33k / 之后)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / exist-91
    :ARG1 (s34b / 游戏
        :mod (s34c / 此))
    :ARG2 (s34d / 结局
        :quant 2
        :unit (s34e / 个)
        :ARG1-of (s34f / identity-91
            :ARG2 (s34g / and
                :op1 (s34h / 结局
                    :topic (s34i / individual-person
                        :name (s34j / name :op1 "柯南")))
                :op2 (s34k / 结局
                    :topic (s34l / individual-person
                        :name (s34m / name :op1 "金田一"))))
            :mod (s34n / 分别)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35a / 知道-01
    :ARG0 (s35b / individual-person
        :name (s35c / name :op1 "柯南"))
    :ARG1 (s35d / identity-91
        :ARG1 (s35e / island
            :name (s35f / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
            :ARG1-of (s35g / 所谓-01
                :aspect state))
        :ARG2 (s35h / island
            :name (s35i / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :place (s35j / 结局
        :topic s35b)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 来到-01
        :ARG0 (s36c / person :refer-person 3rd :refer-number plural)
        :ARG1 (s36d / island
            :name (s36e / name :op1 "日暮" :op2 "岛"))
        :reason (s36f / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s36g / 破案-00
        :ARG0 s36c
        :companion (s36h / individual-person
            :name (s36i / name :op1 "金田一"))
        :manner (s36j / 连手)
        :aspect activity))

# ::snt 37
# sentence level graph:
(s37a / but-91
    :ARG2 (s37b / 杀掉-01
        :ARG1 (s37c / individual-person
            :name (s37d / name :op1 "熊田" :op2 "巡警"))
        :instrument (s37e / 炸弹)
        :temporal (s37f / 说出-01
            :ARG0 s37c
            :ARG1 (s37g / 惨剧
                :temporal (s37h / 前
                    :op1 (s37i / temporal-quantity :quant 25
                        :unit (s37j / 年))))
            :aspect process)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / 发现-01
    :ARG0 (s38b / person :refer-person 3rd :refer-number plural)
    :ARG1 (s38c / 炸弹
        :quant (s38d / 大量))
    :place (s38e / 矿坑
        :mod (s38f / 地下))
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39b / 合作-01
        :ARG0 (s39c / 人
            :quant 2)
        :purpose (s39d / 侦破-01
            :ARG0 s39c
            :ARG1 (s39e / 案件)
            :aspect process)
        :aspect activity)
    :op2 (s39f / 发现-01
        :ARG0 s39c
        :ARG1 (s39g / identity-91
            :ARG1 (s39h / 真凶)
            :ARG2 (s39i / individual-person
                :name (s39j / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39k / identity-91
        :ARG1 s39i
        :ARG2 (s39l / individual-person
            :name (s39m / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s39n / identity-91
                :ARG2 (s39o / 者
                    :mod (s39p / 最高)
                    :ARG0-of (s39q / 掌权-01
                        :place (s39r / island
                            :name (s39s / name :op1 "夕闇岛"))
                        :aspect state))))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40a / 击败-01
    :ARG0 (s40b / individual-person
        :name (s40c / name :op1 "柯南"))
    :ARG1 (s40d / individual-person
        :name (s40e / name :op1 "浅见" :op2 "京太郎"))
    :temporal (s40f / 之后)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41a / 知道-01
    :ARG0 (s41b / individual-person
        :name (s41c / name :op1 "金田一"))
    :ARG1 (s41d / identity-91
        :ARG1 (s41e / 岛屿
            :ARG2-of (s41f / have-location-91
                :ARG1 (s41g / person :refer-person 3rd :refer-number plural)
                :aspect state))
        :ARG2 (s41h / island
            :name (s41i / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :place (s41j / 结局
        :topic s41b)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42b / 回到-01
        :ARG0 (s42c / person :refer-person 3rd :refer-number plural)
        :ARG1 (s42d / island
            :name (s42e / name :op1 "夕闇岛"))
        :reason (s42f / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s42g / 破案-00
        :ARG0 s42c
        :companion (s42h / individual-person
            :name (s42i / name :op1 "柯南"))
        :manner (s42j / 连手)
        :aspect activity))

# ::snt 43
# sentence level graph:
(s43a / but-91
    :ARG2 (s43b / 杀掉-01
        :ARG1 (s43c / individual-person
            :name (s43d / name :op1 "熊田" :op2 "巡警"))
        :temporal (s43e / 说出-01
            :ARG0 s43c
            :ARG1 (s43f / 惨剧
                :temporal (s43g / 前
                    :op1 (s43h / temporal-quantity :quant 25
                        :unit (s43i / 年))))
            :aspect process)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44a / 遇到-01
    :ARG0 (s44b / person :refer-person 3rd :refer-number plural)
    :ARG1 (s44c / individual-person
        :name (s44d / name :op1 "鸟羽" :op2 "美悠"))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 合作-01
        :ARG0 (s45c / 人
            :quant 2)
        :purpose (s45d / 侦破-01
            :ARG0 s45c
            :ARG1 (s45e / 案件)
            :aspect process)
        :aspect activity)
    :op2 (s45f / 发现-01
        :ARG0 s45c
        :ARG1 (s45g / identity-91
            :ARG1 (s45h / 真凶)
            :ARG2 (s45i / individual-person
                :name (s45j / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45k / identity-91
        :ARG1 s45i
        :ARG2 (s45l / individual-person
            :name (s45m / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s45n / identity-91
                :ARG2 (s45o / 者
                    :mod (s45p / 最高)
                    :ARG0-of (s45q / 掌权-01
                        :place (s45r / island
                            :name (s45s / name :op1 "夕闇岛"))
                        :aspect state))))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46a / but-91
    :ARG2 (s46b / 带走-01
        :ARG0 (s46c / individual-person
            :name (s46d / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46e / individual-person
            :name (s46f / name :op1 "日冲" :op2 "龙一"))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / 击败-01
    :ARG0 (s47b / individual-person
        :name (s47c / name :op1 "金田一"))
    :ARG1 (s47d / individual-person
        :name (s47e / name :op1 "日冲" :op2 "龙平"))
    :ARG0-of (s47f / 成功-01
        :aspect state)
    :temporal (s47g / 最终)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48a / 知道-01
    :ARG0 (s48b / 人
        :quant 2)
    :ARG1 (s48c / identity-91
        :ARG1 (s48d / 惨剧
            :temporal (s48e / 前
                :op1 (s48f / temporal-quantity :quant 25
                    :unit (s48g / 年))))
        :ARG2 (s48h / and
            :op1 (s48i / 找到-01
                :ARG0 (s48j / island
                    :name (s48k / name :op1 "夕闇岛"))
                :ARG1 (s48l / 金矿)
                :aspect performance)
            :op2 (s48m / consecutive
                :op1 (s48n / 杀掉-01
                    :ARG0 (s48o / island
                        :name (s48p / name :op1 "日暮" :op2 "岛")
                        :ARG1-of (s48q / 领导-01
                            :ARG0 (s48r / individual-person
                                :name (s48s / name :op1 "日冲" :op2 "龙一"))
                            :aspect state))
                    :ARG1 (s48t / and
                        :op1 (s48u / 者
                            :ARG0-of (s48v / 掌权-01
                                :place s48j
                                :aspect state))
                        :op2 (s48w / 居民))
                    :quant (s48x / 全部)
                    :aspect performance)
                :op2 (s48y / 抢-01
                    :ARG0 s48o
                    :ARG1 s48l
                    :result (s48z / 到手)
                    :aspect performance)
                :op3 (s48aa / 更改-01
                    :ARG0 s48o
                    :ARG1 (s48ab / 名称
                        :mod (s48ac / 岛屿))
                    :end-state s48j
                    :aspect performance)))
        :aspect state)
    :temporal (s48ad / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / identity-91
        :ARG1 (s49c / 人
            :example (s49d / and
                :op1 (s49e / individual-person
                    :name (s49f / name :op1 "日冲" :op2 "龙平"))
                :op2 (s49g / 等)))
        :ARG2 (s49h / 者
            :ARG0-of (s49i / 生还-01
                :place (s49j / island
                    :name (s49k / name :op1 "夕闇岛"))
                :aspect performance))
        :aspect state)
    :op2 (s49l / 报复-01
        :ARG0 s49c
        :ARG2 (s49m / 人
            :example (s49n / and
                :op1 (s49o / individual-person
                    :name (s49p / name :op1 "日冲" :op2 "龙一"))
                :op2 (s49q / 等))
            :ARG1-of (s49r / identity-91
                :ARG2 (s49s / 者
                    :ARG0-of (s49t / 掌权-01
                        :place (s49u / island
                            :name (s49v / name :op1 "日暮" :op2 "岛"))
                        :aspect state))))
        :manner (s49w / 方式
            :ARG1-of (s49x / identity-91
                :ARG2 (s49y / 重现-01
                    :ARG0 s49c
                    :ARG1 (s49z / 惨剧
                        :temporal (s49aa / 前
                            :op1 (s49ab / temporal-quantity :quant 25
                                :unit (s49ac / 年))))
                    :aspect performance)))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50a / have-reason-91
    :ARG1 (s50b / 发展-05
        :ARG1 (s50c / 主线
            :part (s50d / 故事
                :part s50g))
        :manner (s50e / 形式
            :ARG1-of (s50f / identity-91
                :ARG2 (s50h / 单线)))
        :aspect performance)
    :ARG2 (s50i / 进行-04
        :ARG0 (s50g / 游戏
            :mod (s50j / 此))
        :manner (s50k / 形式
            :ARG1-of (s50l / identity-91
                :ARG2 (s50m / 小说
                    :mod (s50n / 视觉))))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 进行-04
    :ARG0 (s51b / 游戏
        :quant (s51c / 大部分))
    :manner (s51d / 形式
        :ARG1-of (s51e / identity-91
            :ARG2 (s51f / 侦查)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52b / 需要-02
        :ARG0 (s52c / 玩家)
        :ARG2 (s52d / 触-01
            :ARG0 s52c
            :ARG1 (s52e / 荧幕)
            :manner (s52f / 轻)
            :purpose (s52g / 选择-01
                :ARG0 s52c
                :ARG1 (s52h / 指令)
                :aspect performance)
            :aspect performance)
        :topic (s52i / 侦查-01
            :aspect process)
        :aspect state)
    :op2 (s52j / identity-91
        :ARG1 s52h
        :ARG2 (s52k / and
            :op1 (s52l / 指令
                :purpose (s52m / 对话-01
                    :aspect process))
            :op2 (s52n / 指令
                :purpose (s52o / 移动-01
                    :aspect process))
            :op3 (s52p / 指令
                :purpose (s52q / 调查-01
                    :aspect process))
            :op4 (s52r / 指令
                :purpose (s52s / 检查-01
                    :ARG1 (s52t / 关键词)
                    :aspect process))
            :op5 (s52u / 指令
                :mod (s52v / 特别)))
        :mod (s52w / 分别)
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53b / 让-02
        :ARG0 (s53c / 指令
            :purpose (s53d / 对话-01
                :aspect process))
        :ARG1 (s53e / 玩家)
        :ARG2 (s53f / 沟通-01
            :ARG0 s53e
            :ARG2 (s53g / 角色
                :mod (s53h / 不同))
            :aspect performance)
        :aspect state)
    :op2 (s53i / 获取-01
        :ARG0 s53e
        :ARG1 (s53j / and
            :op1 (s53k / 信息)
            :op2 (s53l / 意见)
            :mod (s53m / 一定))
        :aspect performance))

# ::snt 54
# sentence level graph:
(s54a / 让-02
    :ARG0 (s54b / 指令
        :purpose (s54c / 移动-01
            :aspect process))
    :ARG1 (s54d / 玩家)
    :ARG2 (s54e / 移动-01
        :ARG0 s54d
        :goal (s54f / 地点
            :mod (s54g / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55a / 让-02
    :ARG0 (s55b / 指令
        :purpose (s55c / 调查-01
            :aspect process))
    :ARG1 (s55d / 玩家)
    :ARG2 (s55e / 调查-01
        :ARG0 s55d
        :ARG1 (s55f / 事物
            :ARG0-of (s55g / 可疑-01
                :aspect state)
            :place (s55h / 地
                :ARG1-of (s55i / 所在-01
                    :ARG0 s55d
                    :aspect state)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56a / 让-02
    :ARG0 (s56b / 指令
        :purpose (s56c / 检查-01
            :ARG1 (s56d / 关键词)
            :aspect process))
    :ARG1 (s56e / 玩家)
    :ARG2 (s56f / 检查-01
        :ARG0 s56e
        :ARG1 (s56g / 关键词
            :ARG1-of (s56h / 得-01
                :aspect performance)
            :ARG1-of (s56i / identity-91
                :ARG2 (s56j / and
                    :op1 (s56k / 证据)
                    :op2 (s56l / 证言)
                    :op3 (s56m / 证人))))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57a / identity-91
    :ARG1 (s57b / 指令
        :mod (s57c / 特别))
    :ARG2 (s57d / or
        :op1 (s57e / 指令
            :purpose (s57f / 启动-01
                :ARG1 (s57g / 对决-01
                    :ARG0 (s57h / and
                        :op1 (s57i / 主角)
                        :op2 (s57j / 真凶))
                    :aspect performance)
                :aspect performance))
        :op2 (s57k / 使用-01
            :ARG1 (s57l / 徽章
                :mod (s57m / 通信-01
                    :aspect state))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58b / 使用-01
        :ARG0 (s58c / 游戏
            :mod (s58d / 此))
        :ARG1 (s58e / 系统
            :mod (s58f / 关键词))
        :aspect state)
    :op2 (s58g / 让-02
        :ARG0 s58c
        :ARG1 (s58h / 玩家)
        :ARG2 (s58i / 检查-01
            :ARG0 s58h
            :ARG1 (s58j / 关键词
                :ARG1-of (s58k / 得-01
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op3 (s58l / 让-02
        :ARG0 s58c
        :ARG1 s58h
        :ARG2 (s58m / 结合-01
            :ARG0 s58h
            :ARG1 (s58n / 关键词
                :mod (s58o / 相关))
            :purpose (s58p / 得出-01
                :ARG0 s58h
                :ARG1 (s58q / 关键词
                    :mod (s58r / 新)
                    :quant 1
                    :unit (s58s / 个))
                :aspect process)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59a / 包含-01
    :ARG0 (s59b / 游戏
        :mod (s59c / 此))
    :ARG1 (s59d / 调查
        :manner (s59e / 形式
            :quant 3
            :unit (s59f / 种))
        :ARG0-of (s59g / 特殊-01
            :aspect state)
        :ARG1-of (s59h / identity-91
            :ARG2 (s59i / and
                :op1 (s59j / 调查
                    :instrument (s59k / 俯视图))
                :op2 (s59l / 调查
                    :mod (s59m / 3d))
                :op3 (s59n / 调查
                    :instrument (s59o / 笔记)))
            :mod (s59p / 分别)))
    :aspect state)

# ::snt 60
# sentence level graph:
(s60a / identity-91
    :ARG1 (s60b / 调查
        :instrument (s60c / 俯视图))
    :ARG2 (s60d / 调查-01
        :ARG1 (s60e / 地
            :ARG1-of (s60f / 所在-01
                :ARG0 (s60g / 人和物
                    :mod (s60h / 不同))
                :aspect state))
        :instrument (s60i / 俯视图)
        :temporal (s60j / 发生-01
            :ARG1 (s60k / 凶案)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61a / identity-91
    :ARG1 (s61b / 调查
        :mod (s61c / 3d))
    :ARG2 (s61d / and
        :op1 (s61e / 显示-01
            :ARG1 (s61f / 证物)
            :manner (s61g / 形式
                :mod (s61h / 立体))
            :aspect performance)
        :op2 (s61i / 让-02
            :ARG1 (s61j / 玩家)
            :ARG2 (s61k / 检查-01
                :ARG0 s61j
                :ARG1 (s61l / 部分
                    :mod (s61m / 每个)
                    :part s61f)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62a / identity-91
    :ARG1 (s62b / 调查
        :instrument (s62c / 笔记))
    :ARG2 (s62d / and
        :op1 (s62e / 检查-01
            :ARG1 (s62f / 物品)
            :aspect performance)
        :op2 (s62g / 填写-01
            :ARG1 (s62h / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63a / 进入-01
    :ARG0 (s63b / 游戏)
    :ARG1 (s63c / 阶段
        :temporal-of (s63d / 解决-01
            :aspect process))
    :temporal (s63e / 后
        :op1 (s63f / 使用-01
            :ARG0 (s63g / 玩家)
            :ARG1 (s63h / 指令
                :mod (s63i / 特别))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64a / 分为-01
    :ARG1 (s64b / 阶段
        :temporal-of (s64c / 解决-01
            :aspect process))
    :ARG2 (s64d / 部分
        :quant 2
        :ARG1-of (s64e / identity-91
            :ARG2 (s64f / and
                :op1 (s64g / 组织-02
                    :ARG1 (s64h / 概念图)
                    :aspect process)
                :op2 (s64i / 对峙-01
                    :ARG1 (s64j / 犯人)
                    :aspect process))))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65a / 需要-02
    :ARG0 (s65b / 玩家)
    :ARG2 (s65c / 放置-01
        :ARG0 s65b
        :ARG1 (s65d / 关键词
            :mod (s65e / 不同))
        :place (s65f / 位置
            :mod (s65g / 不同)
            :part (s65h / 概念图))
        :aspect performance)
    :temporal (s65i / 组织-02
        :ARG1 s65h
        :aspect process)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66a / 需要-02
    :ARG0 (s66b / 玩家)
    :ARG2 (s66c / 出示-01
        :ARG0 s66b
        :ARG1 (s66d / 证物
            :mod (s66e / 不同))
        :purpose (s66f / 反驳-01
            :ARG0 s66b
            :ARG1 (s66g / 自辩
                :possessor (s66h / 犯人))
            :aspect process)
        :aspect performance)
    :temporal (s66i / 对峙-01
        :ARG1 s66h
        :aspect process)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67a / 扣减-00
    :ARG1 (s67b / 生命条
        :possessor (s67c / 玩家))
    :temporal (s67d / 出示-01
        :ARG0 s67c
        :ARG1 (s67e / 关键词
            :mod (s67f / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68a / have-condition-91
    :ARG1 (s68b / 结束-01
        :ARG1 (s68c / 游戏)
        :aspect performance)
    :ARG2 (s68d / 下跌-02
        :ARG0 (s68e / 生命条)
        :ARG1 (s68f / energy-quantity :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69a / 附设-01
    :ARG0 (s69b / 游戏
        :mod (s69c / 此))
    :ARG1 (s69d / 游戏
        :mod (s69e / 小)
        :quant (s69f / 不少)
        :ARG0-of (s69g / 包括-01
            :ARG1 (s69h / and
                :op1 (s69i / 游戏
                    :topic (s69j / 足球))
                :op2 (s69k / 游戏
                    :topic (s69l / 滑板))
                :op3 (s69m / 游戏
                    :topic (s69n / 拆除-01
                        :ARG1 (s69o / 定时炸弹)
                        :aspect process))
                :op4 (s69p / 游戏
                    :topic (s69q / 解除-01
                        :ARG1 (s69r / 锁)
                        :aspect process)))
            :aspect state))
    :aspect state)

# ::snt 70
# sentence level graph:
(s70a / identity-91
    :ARG1 (s70b / 游戏
        :topic (s70c / 足球))
    :ARG2 (s70d / 控制-01
        :ARG1 (s70e / individual-person
            :name (s70f / name :op1 "柯南")
            :ARG0-of (s70g / 踢-01
                :ARG1 (s70h / 足球)
                :goal (s70i / 上
                    :op1 (s70j / 标靶))
                :aspect performance))
        :purpose (s70k / 得分-00
            :ARG0 s70e
            :aspect performance)
        :temporal (s70l / 内
            :op1 (s70m / 时间
                :mod (s70n / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71a / identity-91
    :ARG1 (s71b / 游戏
        :topic (s71c / 滑板))
    :ARG2 (s71d / 控制-01
        :ARG1 (s71e / individual-person
            :name (s71f / name :op1 "柯南")
            :ARG0-of (s71g / 避过-01
                :ARG1 (s71h / 障碍物)
                :aspect performance)
            :ARG0-of (s71i / 到达-01
                :ARG1 (s71j / 终点)
                :manner (s71k / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72a / identity-91
    :ARG1 (s72b / 游戏
        :topic (s72c / 拆除-01
            :ARG1 (s72d / 定时炸弹)
            :aspect process))
    :ARG2 (s72e / 拆除-01
        :ARG1 (s72f / 炸弹)
        :temporal (s72g / 内
            :op1 (s72h / 时间
                :mod (s72i / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73a / identity-91
    :ARG1 (s73b / 游戏
        :topic (s73c / 解除-01
            :ARG1 (s73d / 锁)
            :aspect process))
    :ARG2 (s73e / 重组-01
        :ARG1 (s73f / 轨道)
        :cause-of (s73g / 让-02
            :ARG1 (s73h / 球)
            :ARG2 (s73i / consecutive
                :op1 (s73j / 通过-02
                    :ARG0 s73h
                    :ARG1 s73f
                    :aspect performance)
                :op2 (s73k / 到达-01
                    :ARG1 s73h
                    :ARG2 (s73l / 终点)
                    :aspect performance))
            :aspect state)
        :purpose (s73m / 解除-01
            :ARG1 (s73n / 锁)
            :aspect process)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74b / 宣布-01
        :ARG0 (s74c / company
            :name (s74d / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74e / identity-91
            :ARG1 (s74f / 游戏
                :mod (s74g / 此))
            :ARG2 (s74h / 游戏
                :quant 1
                :unit (s74i / 个)
                :topic (s74j / 冒险)
                :topic (s74k / 解谜)
                :medium (s74l / product
                    :name (s74m / name :op1 "任天堂" :op2 "DS")))
            :aspect state)
        :temporal (s74n / date-entity :year 2008 :month 11 :day 28)
        :place (s74o / 招待会
            :topic (s74p / 新闻
                :mod (s74q / 游戏))
            :quant 1
            :unit (s74r / 个))
        :aspect performance)
    :op2 (s74s / 表示-02
        :ARG0 s74c
        :ARG1 (s74t / and
            :op1 (s74u / 发布-01
                :ARG1 s74f
                :temporal (s74v / date-entity :year 2009 :month 2 :day 5)
                :aspect performance)
            :op2 (s74w / identity-91
                :ARG1 (s74x / 价格
                    :possessor s74f)
                :ARG2 (s74y / monetary-quantity :quant 5040
                    :unit (s74z / 円)
                    :ARG2-of (s74aa / include-91
                        :ARG1 (s74ab / 税)))
                :aspect state))
        :aspect performance))

# ::snt 75
# sentence level graph:
(s75a / identity-91
    :ARG1 (s75b / 游戏
        :mod (s75c / 此))
    :ARG2 (s75d / 游戏
        :place-of (s75e / 合作-01
            :ARG0 (s75f / and
                :op1 (s75g / individual-person
                    :name (s75h / name :op1 "江户川" :op2 "柯南"))
                :op2 (s75i / individual-person
                    :name (s75j / name :op1 "金田一一"))
                :ARG1-of (s75k / identity-91
                    :ARG2 (s75l / 名侦探
                        :mod (s75m / 两大)
                        :place (s75n / 界
                            :topic (s75o / 漫画
                                :mod (s75p / 推理-01
                                    :aspect state))))))
            :manner (s75q / 携手)
            :ord (s75r / ordinal-entity :value 1 :unit (s75s / 次))
            :place (s75t / 游戏
                :medium (s75u / product
                    :name (s75v / name :op1 "NDS")))
            :aspect performance))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76a / identity-91
    :ARG1 (s76b / 游戏
        :mod (s76c / 此))
    :ARG2 (s76d / 游戏
        :topic (s76e / 周年纪念
            :quant 50
            :topic (s76f / 创刊-01
                :ARG0 (s76g / and
                    :op1 (s76h / magazine
                        :name (s76i / name :op1 "周刊" :op2 "少年" :op3 "Sunday"))
                    :op2 (s76j / magazine
                        :name (s76k / name :op1 "周刊" :op2 "少年" :op3 "Magazine")))
                :aspect performance)))
    :aspect state)

# ::snt 77
# sentence level graph:
(s77a / 不错-01
    :ARG0 (s77b / 销量
        :mod (s77c / 游戏
            :mod (s77d / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78b / 售出-01
        :ARG1 (s78c / 游戏
            :quant 24470
            :unit (s78d / 套))
        :mod (s78e / 共)
        :temporal (s78f / 星期
            :quant 1
            :unit (s78g / 个)
            :temporal (s78h / 后
                :op1 (s78i / 发布-01
                    :ARG1 (s78j / 游戏
                        :mod (s78k / 此))
                    :aspect performance)))
        :aspect performance)
    :op2 (s78l / identity-91
        :ARG1 s78j
        :ARG2 (s78m / 游戏
            :mod (s78n / 销量
                :ARG1-of (s78o / have-degree-91
                    :ARG2 (s78p / 高)
                    :ARG3 (s78q / ordinal-entity :value 6)))
            :temporal (s78r / 星期
                :mod (s78s / 那个)))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79b / 下降-01
        :ARG1 (s79c / 销量
            :mod (s79d / 游戏
                :mod (s79e / 此)))
        :goal (s79f / 游戏
            :quant 13753
            :unit (s79g / 套))
        :temporal (s79h / 星期
            :quant 1
            :unit (s79i / 个)
            :mod (s79j / 接着))
        :aspect performance)
    :op2 (s79k / 排行-01
        :ARG0 s79c
        :ARG1 (s79l / ordinal-entity :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80b / 售出-01
        :ARG1 (s80c / 游戏
            :quant 19973
            :unit (s80d / 套))
        :mod (s80e / 共)
        :temporal (s80f / 星期
            :ord (s80g / ordinal-entity :value 2)
            :temporal (s80h / date-entity :year 2009 :month 2))
        :aspect performance)
    :op2 (s80i / identity-91
        :ARG1 (s80j / 游戏
            :mod (s80k / 此))
        :ARG2 (s80l / 游戏
            :mod (s80m / 销量
                :ARG1-of (s80n / have-degree-91
                    :ARG2 (s80o / 高)
                    :ARG3 (s80p / ordinal-entity :value 6)))
            :temporal (s80q / 星期
                :mod (s80r / 那个)))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81a / 售出-01
    :ARG1 (s81b / 游戏
        :quant 73929
        :unit (s81c / 套))
    :place (s81d / country
        :name (s81e / name :op1 "日本"))
    :temporal (s81f / 截至
        :op1 (s81g / date-entity :year 2009 :month 12 :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82a / 售出-01
    :ARG1 (s82b / 逾-01
        :ARG1 (s82c / 游戏
            :quant 80000
            :unit (s82d / 套))
        :aspect state)
    :place (s82e / country
        :name (s82f / name :op1 "日本"))
    :temporal (s82g / 截至
        :op1 (s82h / date-entity :year 2013 :month 7 :day 6))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1l)
               (s1l :overlap s1k)
               (s1k :after s1h)
               (document-creation-time :overlap s1a)
               (document-creation-time :overlap s2a)
               (s2a :overlap s2h)
               (document-creation-time :before s3a)
               (s3a :overlap s3q)
               (s3a :after s4b)
               (s4b :before s4f)
               (s4f :overlap s4g)
               (s4g :overlap s4h)
               (s4b :after s5b)
               (s5b :overlap s5j)
               (s5b :after s6a)
               (s6a :overlap s6v)
               (s6a :overlap s6f)
               (s6a :after s7b)
               (s7b :overlap s7k)
               (s7b :after s8c)
               (s8c :after s8h)
               (s8c :after s9b)
               (s9b :overlap s9i)
               (s9b :after s10a)
               (s10a :after s11b)
               (s11b :before s11f)
               (s11f :overlap s11j)
               (s11b :after s12a)
               (s12a :overlap s12n)
               (s12a :overlap s12g)
               (s12a :after s13b)
               (s13b :after s14a)
               (s14a :overlap s14i)
               (s14a :after s15a)
               (s15a :after s16a)
               (s16a :overlap s16f)
               (s16a :after s17a)
               (s17a :overlap s17d)
               (s17a :after s18b)
               (s18b :overlap s18u)
               (s18b :after s19a)
               (s19a :overlap s19d)
               (s19a :after s20b)
               (s20b :before s20t)
               (s20b :after s21b)
               (s21b :after s21l)
               (s21b :before s21s)
               (s21b :after s22b)
               (s22b :before s22m)
               (s22b :after s23a)
               (s23a :overlap s23j)
               (s23a :after s24b)
               (s24b :overlap s24m)
               (s24b :after s25b)
               (s25b :before s25o)
               (s25b :after s26a)
               (s26a :overlap s26i)
               (s26a :after s27a)
               (s27a :after s27j)
               (s27a :after s28b)
               (s28b :after s28f)
               (s28b :after s29b)
               (s29b :overlap s29g)
               (s29b :after s30a)
               (s30a :after s31a)
               (s31a :after s32b)
               (s32b :before s32m)
               (s32b :after s33a)
               (document-creation-time :overlap s34a)
               (s34a :overlap s34f)
               (document-creation-time :before s35a)
               (s35a :after s36b)
               (s36b :overlap s36g)
               (s36b :after s37b)
               (s37b :overlap s37f)
               (s37b :after s38a)
               (s38a :after s39b)
               (s39b :overlap s39d)
               (s39b :before s39f)
               (s39f :overlap s39k)
               (s39b :after s40a)
               (document-creation-time :before s41a)
               (s41a :after s42b)
               (s42b :overlap s42g)
               (s42b :after s43b)
               (s43b :overlap s43e)
               (s43b :after s44a)
               (s44a :after s45b)
               (s45b :overlap s45d)
               (s45b :before s45f)
               (s45f :overlap s45k)
               (s45b :after s46b)
               (s46b :after s47a)
               (s47a :after s48a)
               (s48a :overlap s48c)
               (s48i :before s48n)
               (s48n :before s48y)
               (s48y :before s48aa)
               (s48a :after s49l)
               (s49l :after s49y)
               (document-creation-time :overlap s50a)
               (s50a :overlap s50b)
               (s50a :overlap s50i)
               (document-creation-time :overlap s51a)
               (document-creation-time :overlap s52b)
               (s52b :overlap s52d)
               (s52d :overlap s52g)
               (s52b :overlap s52j)
               (s52b :overlap s52i)
               (document-creation-time :overlap s53b)
               (s53b :overlap s53f)
               (s53b :overlap s53i)
               (document-creation-time :overlap s54a)
               (s54a :overlap s54e)
               (document-creation-time :overlap s55a)
               (s55a :overlap s55e)
               (document-creation-time :overlap s56a)
               (s56a :overlap s56f)
               (document-creation-time :overlap s57a)
               (s57a :overlap s57f)
               (s57a :overlap s57k)
               (document-creation-time :overlap s58b)
               (s58b :overlap s58g)
               (s58b :overlap s58l)
               (s58l :overlap s58m)
               (s58m :overlap s58p)
               (document-creation-time :overlap s59a)
               (document-creation-time :overlap s60a)
               (s60a :overlap s60d)
               (s60d :overlap s60j)
               (document-creation-time :overlap s61a)
               (s61a :overlap s61e)
               (s61a :overlap s61i)
               (document-creation-time :overlap s62a)
               (s62a :overlap s62e)
               (s62e :before s62g)
               (document-creation-time :overlap s63a)
               (s63a :after s63f)
               (document-creation-time :overlap s64a)
               (s64a :overlap s64g)
               (s64a :overlap s64i)
               (document-creation-time :overlap s65a)
               (s65a :overlap s65c)
               (s65a :overlap s65i)
               (document-creation-time :overlap s66a)
               (s66a :overlap s66c)
               (s66c :overlap s66f)
               (s66a :overlap s66i)
               (document-creation-time :overlap s67a)
               (s67a :after s67d)
               (document-creation-time :overlap s68a)
               (s68a :after s68d)
               (s68a :before s68b)
               (document-creation-time :overlap s69a)
               (s69a :overlap s69g)
               (s69g :overlap s69n)
               (s69g :overlap s69q)
               (document-creation-time :overlap s70a)
               (s70a :overlap s70d)
               (s70d :overlap s70g)
               (s70d :overlap s70k)
               (document-creation-time :overlap s71a)
               (s71a :overlap s71d)
               (s71d :overlap s71g)
               (s71g :before s71i)
               (document-creation-time :overlap s72a)
               (s72a :overlap s72e)
               (document-creation-time :overlap s73a)
               (s73a :overlap s73e)
               (s73e :before s73g)
               (s73g :overlap s73i)
               (s73j :before s73k)
               (s73e :overlap s73m)
               (document-creation-time :before s74n)
               (s74n :overlap s74b)
               (s74b :before s74s)
               (s74s :before s74u)
               (document-creation-time :before s74v)
               (s74v :overlap s74u)
               (s74s :overlap s74w)
               (document-creation-time :overlap s75a)
               (s75a :overlap s75e)
               (document-creation-time :overlap s76a)
               (s76a :overlap s76f)
               (document-creation-time :overlap s77a)
               (document-creation-time :before s78b)
               (s78b :after s78i)
               (s78b :overlap s78l)
               (document-creation-time :before s79b)
               (s79b :overlap s79k)
               (s78b :before s79b)
               (document-creation-time :before s80h)
               (s80h :overlap s80b)
               (s80b :overlap s80i)
               (document-creation-time :before s81g)
               (s81g :overlap s81a)
               (document-creation-time :before s82h)
               (s82h :overlap s82a))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1h)
            (author :full-affirmative s1k)
            (author :full-affirmative s2a)
            (author :full-affirmative s2h)
            (author :full-affirmative s3a)
            (author :full-affirmative s3q)
            (author :full-affirmative s4b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4g)
            (author :full-affirmative s4h)
            (author :full-affirmative s4p)
            (author :full-affirmative s5b)
            (author :full-affirmative s5j)
            (author :full-affirmative s5e)
            (author :full-affirmative s6a)
            (author :full-affirmative s6e)
            (author :full-affirmative s6f)
            (author :full-affirmative s6j)
            (author :full-affirmative s6r)
            (author :full-affirmative s6v)
            (author :full-affirmative s7b)
            (author :full-affirmative s7j)
            (author :full-affirmative s7k)
            (author :full-affirmative s7p)
            (author :full-affirmative s8a)
            (author :full-affirmative s8c)
            (author :full-affirmative s8h)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s9i)
            (author :full-affirmative s9l)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s10h)
            (author :full-affirmative s11b)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11q)
            (author :full-affirmative s12a)
            (author :full-affirmative s12d)
            (author :full-affirmative s12g)
            (author :full-affirmative s12j)
            (author :full-affirmative s12n)
            (author :full-affirmative s13b)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14i)
            (author :full-affirmative s15a)
            (author :full-affirmative s16a)
            (author :full-affirmative s16f)
            (author :full-affirmative s16j)
            (author :full-affirmative s17a)
            (author :full-affirmative s17d)
            (author :full-affirmative s17f)
            (author :full-affirmative s18b)
            (author :full-affirmative s18k)
            (author :full-affirmative s18r)
            (author :full-affirmative s18u)
            (author :full-affirmative s19a)
            (author :full-affirmative s19d)
            (author :full-affirmative s19f)
            (author :full-affirmative s19n)
            (author :full-affirmative s20b)
            (author :full-affirmative s20i)
            (author :full-affirmative s20j)
            (author :full-affirmative s20o)
            (author :full-affirmative s20t)
            (author :full-affirmative s20v)
            (author :full-affirmative s21b)
            (author :full-affirmative s21g)
            (author :full-affirmative s21h)
            (author :full-affirmative s21j)
            (author :full-affirmative s21l)
            (author :full-affirmative s21n)
            (author :full-affirmative s21s)
            (author :full-affirmative s21u)
            (author :full-affirmative s21w)
            (author :full-affirmative s21ad)
            (author :full-affirmative s22b)
            (author :full-affirmative s22k)
            (author :full-affirmative s22m)
            (author :full-affirmative s23a)
            (author :full-affirmative s23e)
            (author :full-affirmative s23g)
            (author :full-affirmative s23j)
            (author :full-affirmative s24b)
            (author :full-affirmative s24e)
            (author :full-affirmative s24j)
            (author :full-affirmative s24m)
            (author :full-affirmative s24p)
            (author :full-affirmative s24u)
            (author :full-affirmative s25b)
            (author :full-affirmative s25e)
            (author :full-affirmative s25i)
            (author :full-affirmative s25o)
            (author :full-affirmative s25v)
            (author :full-affirmative s26a)
            (author :full-affirmative s26i)
            (author :full-affirmative s27a)
            (author :full-affirmative s27j)
            (author :full-affirmative s28b)
            (author :full-affirmative s28f)
            (author :full-affirmative s29b)
            (author :full-affirmative s29g)
            (author :full-affirmative s29m)
            (author :full-affirmative s29o)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (author :full-affirmative s31d)
            (author :full-affirmative s32b)
            (author :full-affirmative s32m)
            (author :full-affirmative s33a)
            (author :full-affirmative s33d)
            (author :full-affirmative s33g)
            (author :full-affirmative s34a)
            (author :full-affirmative s34f)
            (author :full-affirmative s35a)
            (author :full-affirmative s35d)
            (author :full-affirmative s35g)
            (author :full-affirmative s36b)
            (author :full-affirmative s36g)
            (author :full-affirmative s37b)
            (author :full-affirmative s37f)
            (author :full-affirmative s38a)
            (author :full-affirmative s39b)
            (author :full-affirmative s39d)
            (author :full-affirmative s39f)
            (author :full-affirmative s39g)
            (author :full-affirmative s39k)
            (author :full-affirmative s39q)
            (author :full-affirmative s40a)
            (author :full-affirmative s41a)
            (author :full-affirmative s41d)
            (author :full-affirmative s41f)
            (author :full-affirmative s42b)
            (author :full-affirmative s42g)
            (author :full-affirmative s43b)
            (author :full-affirmative s43e)
            (author :full-affirmative s44a)
            (author :full-affirmative s45b)
            (author :full-affirmative s45d)
            (author :full-affirmative s45f)
            (author :full-affirmative s45g)
            (author :full-affirmative s45k)
            (author :full-affirmative s45q)
            (author :full-affirmative s46b)
            (author :full-affirmative s47a)
            (author :full-affirmative s47f)
            (author :full-affirmative s48a)
            (author :full-affirmative s48c)
            (author :full-affirmative s48i)
            (author :full-affirmative s48n)
            (author :full-affirmative s48v)
            (author :full-affirmative s48y)
            (author :full-affirmative s48aa)
            (author :full-affirmative s48q)
            (author :full-affirmative s49b)
            (author :full-affirmative s49i)
            (author :full-affirmative s49l)
            (author :full-affirmative s49t)
            (author :full-affirmative s49x)
            (author :full-affirmative s49y)
            (author :full-affirmative s50a)
            (author :full-affirmative s50b)
            (author :full-affirmative s50i)
            (author :full-affirmative s51a)
            (author :full-affirmative s52b)
            (author :full-affirmative s52d)
            (author :full-affirmative s52g)
            (author :full-affirmative s52j)
            (author :full-affirmative s52i)
            (author :full-affirmative s52m)
            (author :full-affirmative s52o)
            (author :full-affirmative s52q)
            (author :full-affirmative s52s)
            (author :neutral-affirmative s53b)
            (author :full-affirmative s53d)
            (author :full-affirmative s53f)
            (author :neutral-affirmative s53i)
            (author :neutral-affirmative s54a)
            (author :full-affirmative s54c)
            (author :full-affirmative s54e)
            (author :neutral-affirmative s55a)
            (author :full-affirmative s55c)
            (author :full-affirmative s55e)
            (author :full-affirmative s55g)
            (author :full-affirmative s55i)
            (author :neutral-affirmative s56a)
            (author :full-affirmative s56c)
            (author :full-affirmative s56f)
            (author :full-affirmative s56h)
            (author :full-affirmative s57a)
            (author :full-affirmative s57f)
            (author :full-affirmative s57g)
            (author :full-affirmative s57k)
            (author :full-affirmative s57m)
            (author :full-affirmative s58b)
            (author :neutral-affirmative s58g)
            (author :full-affirmative s58i)
            (author :neutral-affirmative s58l)
            (author :full-affirmative s58m)
            (author :full-affirmative s58p)
            (author :full-affirmative s58k)
            (author :full-affirmative s59a)
            (author :full-affirmative s59g)
            (author :full-affirmative s60a)
            (author :full-affirmative s60d)
            (author :full-affirmative s60f)
            (author :full-affirmative s60j)
            (author :full-affirmative s61a)
            (author :full-affirmative s61e)
            (author :full-affirmative s61i)
            (author :full-affirmative s61k)
            (author :full-affirmative s62a)
            (author :full-affirmative s62e)
            (author :full-affirmative s62g)
            (author :full-affirmative s63a)
            (author :full-affirmative s63d)
            (author :full-affirmative s63f)
            (author :full-affirmative s64a)
            (author :full-affirmative s64c)
            (author :full-affirmative s64g)
            (author :full-affirmative s64i)
            (author :full-affirmative s65a)
            (author :full-affirmative s65c)
            (author :full-affirmative s65i)
            (author :full-affirmative s66a)
            (author :full-affirmative s66c)
            (author :full-affirmative s66f)
            (author :full-affirmative s66i)
            (author :full-affirmative s67a)
            (author :full-affirmative s67d)
            (author :full-affirmative s68a)
            (author :full-affirmative s68b)
            (author :full-affirmative s68d)
            (author :full-affirmative s69a)
            (author :full-affirmative s69g)
            (author :full-affirmative s69n)
            (author :full-affirmative s69q)
            (author :full-affirmative s70a)
            (author :full-affirmative s70d)
            (author :full-affirmative s70g)
            (author :full-affirmative s70k)
            (author :full-affirmative s71a)
            (author :full-affirmative s71d)
            (author :full-affirmative s71g)
            (author :full-affirmative s71i)
            (author :full-affirmative s72a)
            (author :full-affirmative s72c)
            (author :full-affirmative s72e)
            (author :full-affirmative s73a)
            (author :full-affirmative s73c)
            (author :full-affirmative s73e)
            (author :neutral-affirmative s73g)
            (author :full-affirmative s73j)
            (author :full-affirmative s73k)
            (author :full-affirmative s73m)
            (author :full-affirmative s74b)
            (author :full-affirmative s74e)
            (author :full-affirmative s74s)
            (author :full-affirmative s74u)
            (author :full-affirmative s74w)
            (author :full-affirmative s75a)
            (author :full-affirmative s75e)
            (author :full-affirmative s75p)
            (author :full-affirmative s76a)
            (author :full-affirmative s76f)
            (author :full-affirmative s77a)
            (author :full-affirmative s78b)
            (author :full-affirmative s78i)
            (author :full-affirmative s78l)
            (author :full-affirmative s79b)
            (author :full-affirmative s79k)
            (author :full-affirmative s80b)
            (author :full-affirmative s80i)
            (author :full-affirmative s81a)
            (author :full-affirmative s82a)
            (author :full-affirmative s82b))
    :coref ((s1d :same-entity s2k)
            (s2k :same-entity s34b)
            (s34b :same-entity s50g)
            (s50g :same-entity s58c)
            (s58c :same-entity s59b)
            (s59b :same-entity s69b)
            (s69b :same-entity s74f)
            (s74f :same-entity s75b)
            (s75b :same-entity s76b)
            (s76b :same-entity s78j)
            (s78j :same-entity s80j)
            (s2c :same-entity s3d)
            (s3d :same-entity s7c)
            (s7c :same-entity s10c)
            (s10c :same-entity s14e)
            (s14e :same-entity s16b)
            (s16b :same-entity s18c)
            (s18c :same-entity s19b)
            (s19b :same-entity s20c)
            (s20c :same-entity s23b)
            (s23b :same-entity s25c)
            (s25c :same-entity s34i)
            (s34i :same-entity s35b)
            (s35b :same-entity s40b)
            (s40b :same-entity s42h)
            (s2e :same-entity s4j)
            (s4j :same-entity s5f)
            (s5f :same-entity s6k)
            (s6k :same-entity s8d)
            (s8d :same-entity s9d)
            (s9d :same-entity s12b)
            (s12b :same-entity s14j)
            (s14j :same-entity s21c)
            (s21c :same-entity s22c)
            (s22c :same-entity s27d)
            (s27d :same-entity s28g)
            (s28g :same-entity s29c)
            (s29c :same-entity s31b)
            (s31b :same-entity s34l)
            (s34l :same-entity s36h)
            (s36h :same-entity s41b)
            (s41b :same-entity s47b)
            (s3m :same-entity s8f)
            (s8f :same-entity s9m)
            (s9m :same-entity s14b)
            (s14b :same-entity s23h)
            (s23h :same-entity s39r)
            (s39r :same-entity s42d)
            (s4d :same-entity s5c)
            (s5c :same-entity s8i)
            (s8i :same-entity s12k)
            (s12k :same-entity s33h)
            (s4c :same-entity s6b)
            (s6b :same-entity s10b)
            (s6h :same-entity s9s)
            (s9s :same-entity s35e)
            (s6m :same-entity s18l)
            (s18l :same-entity s23k)
            (s23k :same-entity s37g)
            (s37g :same-entity s43f)
            (s43f :same-entity s48d)
            (s48d :same-entity s49z)
            (s6s :same-entity s11m)
            (s11m :same-entity s21o)
            (s7e :same-entity s7e2)
            (s7q :same-entity s11m)
            (s12h :same-entity s13h)
            (s13h :same-entity s32n)
            (s32n :same-entity s33b)
            (s13c :same-entity s27b)
            (s27b :same-entity s29j)
            (s29j :same-entity s31f)
            (s31f :same-entity s32c)
            (s32c :same-entity s46c)
            (s46c :same-entity s47d)
            (s47d :same-entity s49e)
            (s20e :same-entity s20e)
            (s24f :same-entity s25j)
            (s25j :same-entity s26e)
            (s26e :same-entity s30c)
            (s24q :same-entity s26g)
            (s25r :same-entity s26b)
            (s26b :same-entity s40d)
            (s35h :same-entity s36d)
            (s36d :same-entity s41h)
            (s37c :same-entity s43c)
            (s39i :same-entity s45i)
            (s39l :same-entity s45l)
            (s45l :same-entity s46e)
            (s46e :same-entity s48r)
            (s48r :same-entity s49o)
            (s33e :same-entity s44c)
            (s3v :same-entity s4p)
            (s16d :same-entity s17e)
            (s14g :same-entity s15a)
            (s18e :same-entity s18e)
            (s39b :same-event s45b)
            (s37b :same-event s43b)
            (s37e :same-event s43e)
            (s52h :same-entity s53c)
            (s52m :same-event s53d)
            (s53d :same-event s53c)
            (s52o :same-event s54c)
            (s52q :same-event s55c)
            (s52s :same-event s56c)
            (s52u :same-entity s57b)
            (s57b :same-entity s63h)
            (s63c :same-entity s64b)
            (s52c :same-entity s53e)
            (s53e :same-entity s54d)
            (s54d :same-entity s55d)
            (s55d :same-entity s56e)
            (s56e :same-entity s58h)
            (s58h :same-entity s61j)
            (s61j :same-entity s63g)
            (s63g :same-entity s65b)
            (s65b :same-entity s66b)
            (s66b :same-entity s67c)
            (s66h :same-entity s64j)
            (s70e :same-entity s71e)
            (s52t :same-entity s56d)
            (s56d :same-entity s58j)
            (s74k :same-entity s74k)
            (s1k :same-event s74u)
            (s1l :same-entity s74v)
            (s1m :same-entity s81d)
            (s81d :same-entity s82e)
            (s50g :same-entity s51b)
            (s78c :same-entity s80c)
            (s78n :same-entity s80m)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1g / game
        :name (s1n / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》"))
    :ARG2 (s1k / 游戏
        :quant 1
        :unit (s1u / 款)
        :medium (s1p / product
            :name (s1n2 / name :op1 "任天堂" :op2 "DS"))
        :ARG1-of (s1d / 开发-01
            :ARG0 (s1c / company
                :name (s1n3 / name :op1 "南梦宫" :op2 "万代" :op3 "游戏"))
            :aspect performance)
        :ARG1-of (s1f / 发布-01
            :temporal (s1t / date-entity :year 2009 :month 2 :day 5)
            :place (s1y / country
                :name (s1n4 / name :op1 "日本"))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2z / 作为-02
    :ARG0 (s2a / and
        :op1 (s2c / individual-person
            :name (s2n / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2k / individual-person
            :name (s2n2 / name :op1 "金田一一")))
    :ARG1 (s2j / 主角)
    :manner (s2e / 交替-01
        :ARG0 s2a
        :aspect habitual)
    :place (s2s / 章节
        :mod (s2m / 每个)
        :part (s2g / 游戏
            :mod (s2t / 此)))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3d / 来到-01
    :ARG0 (s3r / 一行人
        :ARG2-of (s3i / include-91
            :ARG1 (s3a / and
                :op1 (s3c / individual-person
                    :name (s3n / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3l / individual-person
                    :name (s3n2 / name :op1 "毛利" :op2 "兰"))
                :op3 (s3x / individual-person
                    :name (s3n3 / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3h / individual-person
                    :name (s3n4 / name :op1 "阿笠" :op2 "博士"))
                :op5 (s3e / 等))))
    :ARG1 (s3y / island
        :name (s3n5 / name :op1 "夕闇岛")
        :ARG1-of (s3b / identity-91
            :ARG2 (s3v / 旅游胜地)))
    :purpose (s3w / 调查-01
        :ARG0 s3r
        :ARG1 (s3p / 现象
            :mod (s3q / 思义
                :mod (s3o / 不可))
            :mod (s3s / 神隐))
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4y / 遇上-01
        :ARG0 (s4t / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4m / individual-person
            :name (s4n / name :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4d / 决定-01
        :ARG0 s4t
        :ARG1 (s4h / 协助-02
            :ARG0 s4t
            :ARG1 s4m
            :ARG2 (s4x / 寻找-01
                :ARG0 s4m
                :ARG1 (s4a / and
                    :op1 (s4k / individual-person
                        :name (s4n2 / name :op1 "金田一一")
                        :ARG1-of (s4s / 神隐-00
                            :aspect performance))
                    :op2 (s4j / individual-person
                        :name (s4n3 / name :op1 "剑持勇")
                        :ARG1-of (s4i / identity-91
                            :ARG2 (s4q / 刑事))
                        :ARG1-of s4s))
                :aspect process)
            :aspect endeavor)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG2 (s5k / 杀-01
        :ARG1 (s5p / individual-person
            :name (s5n / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (s5r / have-rel-role-92
                :ARG2 (s5j / individual-person
                    :name (s5n2 / name :op1 "金田一"))
                :ARG3 (s5t / 同学
                    :mod (s5m / 中学))))
        :temporal (s5x / 寻找-01
            :ARG1 s5j
            :aspect activity)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 发现-01
    :ARG0 (s6t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6e / 事件
        :quant (s6q / 很多)
        :ARG0-of (s6g / 奇怪-01
            :aspect state)
        :ARG0-of (s6i / 包括-01
            :ARG1 (s6a / and
                :op1 (s6d / island
                    :name (s6n / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                    :ARG1-of (s6s / 描述-01
                        :ARG0 (s6j / individual-person
                            :name (s6n2 / name :op1 "金田一"))
                        :aspect performance))
                :op2 (s6c / 惨剧
                    :temporal (s6b / 前
                        :op1 (s6u / temporal-quantity :quant 25 :unit (s6y / 年))))
                :op3 (s6z / 自杀-01
                    :ARG0 (s6k / individual-person
                        :name (s6n3 / name :op1 "一之濑" :op2 "惠一"))
                    :aspect performance)
                :op4 (s6w / 等))
            :aspect state))
    :temporal (s6x / 调查-01
        :ARG0 s6t
        :aspect activity)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 找出-01
        :ARG0 (s7c / individual-person
            :name (s7n / name :op1 "柯南"))
        :ARG1 (s7z / identity-91
            :ARG1 (s7r / 真凶)
            :ARG2 (s7h / individual-person
                :name (s7n2 / name :op1 "滨田" :op2 "凉子")))
        :ARG0-of (s7s / 成功-01
            :aspect state)
        :temporal (s7t / 最终)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e / 身份
            :mod (s7m / 真实)
            :possessor s7h)
        :ARG2 (s7k / individual-person
            :name (s7n3 / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7q / have-rel-role-92
                :ARG2 (s7j / individual-person
                    :name (s7n4 / name :op1 "惠一"))
                :ARG3 (s7d / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8i / identity-91
    :ARG1 (s8r / 原因
        :reason-of (s8c / 来到-01
            :ARG0 (s8j / individual-person
                :name (s8n / name :op1 "金田一"))
            :ARG1 (s8d / island
                :name (s8n2 / name :op1 "夕闇岛"))
            :aspect performance))
    :ARG2 (s8l / 来-01
        :ARG0 s8j
        :reason (s8y / 邀请-01
            :ARG0 (s8m / individual-person
                :name (s8n3 / name :op1 "鸟羽" :op2 "美佐"))
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG2 (s9f / 发现-01
        :ARG0 (s9a / and
            :op1 (s9j / individual-person
                :name (s9n / name :op1 "金田一")
                :ARG1-of (s9s / 神隐-00
                    :aspect performance))
            :op2 (s9k / individual-person
                :name (s9n2 / name :op1 "剑持")
                :ARG1-of s9s))
        :ARG1 (s9h / have-place-91
            :ARG1 s9a
            :ARG2 (s9i / 岛屿
                :quant 1
                :unit (s9u / 个)
                :ARG0-of (s9l / 看似-01
                    :ARG1 (s9d / island
                        :name (s9n3 / name :op1 "夕闇岛")
                        :temporal (s9q / 前
                            :op1 (s9t / temporal-quantity :quant 25 :unit (s9y / 年)))))
                :ARG1-of (s9e / identity-91
                    :ARG2 (s9o / island
                        :name (s9n4 / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))))
            :aspect state)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / 通信-00
    :ARG0 (s10t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG2 (s10k / individual-person
        :name (s10n / name :op1 "柯南"))
    :instrument (s10b / 徽章
        :mod (s10d / 侦探)
        :mod (s10e / 通信-01
            :aspect state)
        :ARG1-of (s10h / 捡回-01
            :aspect performance))
    :aspect activity)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11k / 杀-01
        :ARG1 (s11m / 男子
            :quant 1
            :unit (s11u / 名))
        :place (s11t / 图书馆)
        :aspect performance)
    :op2 (s11s / 声称-01
        :ARG0 (s11p / 人
            :place (s11d / 岛上))
        :ARG1 (s11i / identity-91
            :ARG1 (s11r / 人
                :mod (s11n / 那个))
            :ARG2 (s11j / individual-person
                :name (s11n2 / name :op1 "一之濑" :op2 "惠一")
                :ARG1-of (s11z / identity-91
                    :ARG2 (s11q / 者
                        :ARG0-of (s11g / 掌权-01
                            :place s11d
                            :aspect state))))
            :aspect state)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12j / individual-person
        :name (s12n / name :op1 "金田一"))
    :ARG1 (s12i / identity-91
        :ARG1 (s12z / 真凶)
        :ARG2 (s12p / individual-person
            :ARG0-of (s12s / 声称-01
                :ARG1 (s12m / individual-person
                    :name (s12n2 / name :op1 "鸟羽" :op2 "美鹤")
                    :ARG1-of (s12r / have-rel-role-92
                        :ARG2 (s12a / individual-person
                            :name (s12n3 / name :op1 "鸟羽" :op2 "美佐"))
                        :ARG3 (s12d / 母亲)))
                :aspect state)))
    :manner (s12e / 调查-01
        :ARG0 s12j
        :aspect activity)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG2 (s13t / 带走-01
        :ARG0 (s13r / individual-person
            :name (s13n / name :op1 "日冲" :op2 "龙平")
            :ARG1-of (s13i / identity-91
                :ARG2 (s13l / 领袖
                    :mod (s13k / 矿工))))
        :ARG1 (s13m / individual-person
            :name (s13n2 / name :op1 "美鹤"))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14s / 袭击-01
    :ARG1 (s14i / island
        :name (s14n / name :op1 "夕闇岛")
        :ARG1-of (s14w / 所在-01
            :ARG0 (s14c / individual-person
                :name (s14n2 / name :op1 "柯南"))))
    :instrument (s14b / 炸弹)
    :manner (s14j / 接连)
    :temporal (s14p / 解破-01
        :ARG0 (s14k / individual-person
            :name (s14n3 / name :op1 "金田一"))
        :ARG1 (s14a / 案件)
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15z / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15l / 轮船)
        :op2 (s15c / 餐厅
            :mod (s15h / 海上))
        :op3 (s15g / 馆
            :mod (s15m / 乡土)
            :mod (s15d / 数据)))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 发现-01
    :ARG0 (s16c / individual-person
        :name (s16n / name :op1 "柯南"))
    :ARG1 (s16k / 矿坑
        :quant 1
        :unit (s16u / 个)
        :ARG1-of (s16w / 废弃-01
            :aspect state))
    :place (s16x / 下
        :op1 (s16z / 资料馆
            :mod (s16m / 乡土)
            :ARG1-of (s16b / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / 神隐-00
    :ARG1 (s17t / 侦探团
        :mod (s17s / 少年))
    :temporal (s17d / 当晚)
    :temporal (s17c / 调查-01
        :ARG0 s17t
        :ARG1 (s17k / 矿坑
            :ARG1-of (s17w / 废弃-01
                :aspect state))
        :aspect activity)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18f / 发现-01
        :ARG0 (s18c / individual-person
            :name (s18n / name :op1 "柯南"))
        :ARG1 (s18b / 尸体
            :part-of (s18d / and
                :op1 (s18j / individual-person
                    :name (s18n2 / name :op1 "箍" :op2 "山彻")
                    :ARG1-of (s18i / identity-91
                        :ARG2 (s18k / 记者
                            :ARG0-of (s18l / 调查-01
                                :ARG1 (s18m / 惨剧
                                    :temporal (s18q / 前
                                        :op1 (s18t / temporal-quantity :quant 25 :unit (s18u / 年))))
                                :aspect activity))))
                :op2 (s18y / individual-person
                    :name (s18n3 / name :op1 "宫濑")
                    :ARG1-of (s18r / have-rel-role-92
                        :ARG2 s18j
                        :ARG3 (s18x / 导师)))))
        :manner (s18o / 接连)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18v / 附近
            :op1 s18b)
        :ARG2 (s18g / 炸弹)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19f / 发现-01
    :ARG0 (s19c / individual-person
        :name (s19n / name :op1 "柯南"))
    :ARG1 (s19h / have-91
        :ARG1 (s19e / 事件
            :topic (s19b / 袭击-01
                :instrument (s19z / 炸弹)
                :aspect performance))
        :ARG2 (s19d / 犯人
            :quant 2
            :unit (s19u / 个)
            :ARG1-of (s19i / identity-91
                :ARG2 (s19a / and
                    :op1 (s19r / 真凶)
                    :op2 (s19s / 者
                        :ARG0-of (s19t / 抄袭-01
                            :aspect performance)))))
        :aspect state)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20f / 找出-01
        :ARG0 (s20c / individual-person
            :name (s20n / name :op1 "柯南"))
        :ARG1 (s20i / identity-91
            :ARG1 (s20s / 者
                :ARG0-of (s20t / 抄袭-01
                    :aspect performance))
            :ARG2 (s20q / individual-person
                :name (s20n2 / name :op1 "仓本" :op2 "高史")
                :ARG1-of (s20r / have-rel-role-92
                    :ARG2 (s20m / individual-person
                        :name (s20n3 / name :op1 "木本" :op2 "阳司")
                        :ARG1-of (s20z / identity-91
                            :ARG2 (s20g / 者
                                :ARG0-of (s20h / 掌权-01
                                    :place (s20d / 岛屿)
                                    :aspect state))))
                    :ARG3 (s20e / 秘书)))
            :aspect state)
        :temporal (s20u / 最终)
        :aspect performance)
    :op2 (s20b / but-91
        :ARG2 (s20k / 掳走-01
            :ARG0 (s20y / 真凶
                :ARG0-of (s20x / 袭击-01
                    :instrument (s20w / 炸弹)
                    :aspect performance))
            :ARG1 s20m
            :aspect performance)))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 发现-01
        :ARG0 (s21j / individual-person
            :name (s21n / name :op1 "金田一"))
        :ARG1 (s21g / 女孩
            :quant 1
            :unit (s21u / 个)
            :ARG0-of (s21l / 失忆-00
                :reason (s21m / 目睹-01
                    :ARG0 s21g
                    :ARG1 (s21e / 事件
                        :mod (s21k / 杀人))
                    :aspect performance)
                :aspect state))
        :place (s21p / 上
            :op1 (s21h / 海滩))
        :temporal (s21q / 后
            :op1 (s21r / 解决-01
                :ARG0 s21j
                :ARG1 (s21b / 事件
                    :mod (s21c / 杀人)
                    :ARG1-of (s21d / 杀-01
                        :ARG1 (s21i / individual-person
                            :name (s21n2 / name :op1 "一之濑" :op2 "惠一"))
                        :aspect performance))
                :aspect performance))
        :aspect performance)
    :op2 (s21s / 声称-01
        :ARG0 (s21w / 岛民)
        :ARG1 (s21z / identity-91
            :ARG1 (s21x / 者
                :ARG0-of (s21y / 死-01
                    :aspect state)
                :part-of (s21v / 事件
                    :mod (s21t / 该)
                    :mod (s21o / 杀人)))
            :ARG2 (s21ab / individual-person
                :name (s21n3 / name :op1 "双叶" :op2 "要")
                :ARG1-of (s21ac / identity-91
                    :ARG2 (s21ad / 者
                        :mod (s21ae / 另)
                        :quant 1
                        :unit (s21af / 个)
                        :ARG0-of (s21ag / 掌权-01
                            :aspect state))))
            :aspect state)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22f / 找出-01
        :ARG0 (s22j / individual-person
            :name (s22n / name :op1 "金田一"))
        :ARG1 (s22i / identity-91
            :ARG1 (s22r / 真凶)
            :ARG2 (s22h / individual-person
                :name (s22n2 / name :op1 "须永" :op2 "秀雄")))
        :medium (s22z / 证词
            :possessor (s22g / 女孩
                :ARG0-of (s22l / 失忆-00
                    :aspect state)))
        :aspect performance)
    :op2 (s22b / but-91
        :ARG2 (s22t / 逃走-01
            :ARG0 s22h
            :aspect performance)))

# ::snt 23
# sentence level graph:
(s23f / 参加-01
    :ARG0 (s23c / individual-person
        :name (s23n / name :op1 "柯南"))
    :ARG1 (s23b / 宴会
        :ARG1-of (s23j / 举办-01
            :ARG0 (s23z / 者
                :ARG0-of (s23g / 掌权-01
                    :place (s23i / island
                        :name (s23n2 / name :op1 "夕闇岛"))
                    :aspect state))
            :aspect performance))
    :purpose (s23d / 调查-01
        :ARG0 s23c
        :ARG1 (s23k / 惨剧
            :temporal (s23q / 前
                :op1 (s23t / temporal-quantity :quant 25 :unit (s23u / 年))))
        :aspect process)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24k / 杀-01
        :ARG1 (s24p / individual-person
            :name (s24n / name :op1 "土田" :op2 "幸惠")
            :ARG1-of (s24r / have-rel-role-92
                :ARG2 (s24m / individual-person
                    :name (s24n2 / name :op1 "土田" :op2 "文子")
                    :ARG1-of (s24i / identity-91
                        :ARG2 (s24g / 者
                            :ARG0-of (s24h / 掌权-01
                                :aspect state))))
                :ARG3 (s24d / 女儿)))
        :place (s24e / 宴会)
        :aspect performance)
    :op2 (s24l / 杀-01
        :ARG1 (s24q / individual-person
            :name (s24n3 / name :op1 "水川" :op2 "英二")
            :ARG1-of (s24s / have-rel-role-92
                :ARG2 (s24t / individual-person
                    :name (s24n4 / name :op1 "水川" :op2 "助吉")
                    :ARG1-of (s24u / identity-91
                        :ARG2 (s24v / 者
                            :ARG0-of (s24w / 掌权-01
                                :aspect state))))
                :ARG3 (s24x / 儿子)))
        :place s24e
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25f / 发现-01
        :ARG0 (s25c / individual-person
            :name (s25n / name :op1 "柯南"))
        :ARG1 (s25i / identity-91
            :ARG1 (s25r / 真凶)
            :ARG2 (s25m / individual-person
                :name (s25n2 / name :op1 "土田" :op2 "明美")
                :ARG1-of (s25q / have-rel-role-92
                    :ARG2 (s25p / individual-person
                        :name (s25n3 / name :op1 "土田" :op2 "文子"))
                    :ARG3 (s25d / 女儿))))
        :temporal (s25t / 最终)
        :aspect performance)
    :op2 (s25b / but-91
        :ARG2 (s25j / identity-91
            :ARG1 (s25u / 使者
                :mod (s25v / 指)
                :possessor s25m)
            :ARG2 (s25k / individual-person
                :name (s25n4 / name :op1 "浅见" :op2 "京太郎")
                :ARG1-of (s25z / identity-91
                    :ARG2 (s25y / 真凶
                        :ARG0-of (s25x / 袭击-01
                            :instrument (s25w / 炸弹)
                            :aspect performance))))
            :aspect state)))

# ::snt 26
# sentence level graph:
(s26t / 掳走-01
    :ARG0 (s26k / individual-person
        :name (s26n / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26p / individual-person
            :name (s26n2 / name :op1 "土田" :op2 "文子"))
        :op2 (s26q / individual-person
            :name (s26n3 / name :op1 "水川" :op2 "助吉")))
    :temporal (s26e / 逃走-01
        :ARG0 s26k
        :aspect activity)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27d / 带到-01
    :ARG0 (s27r / individual-person
        :name (s27n / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27j / individual-person
        :name (s27n2 / name :op1 "金田一"))
    :ARG2 (s27g / 公馆
        :possessor (s27m / individual-person
            :name (s27n3 / name :op1 "三井" :op2 "镇长")))
    :temporal (s27h / 后
        :op1 (s27f / 侦破案件
            :ARG0 s27j
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG2 (s28w / 包围-01
        :ARG0 (s28k / 矿工)
        :ARG1 (s28g / 公馆)
        :temporal (s28h / 后
            :op1 (s28j / 进入-01
                :ARG0 (s28c / individual-person
                    :name (s28n / name :op1 "金田一"))
                :ARG1 s28g
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29f / 发现-01
        :ARG0 (s29j / individual-person
            :name (s29n / name :op1 "金田一"))
        :ARG1 (s29t / 尸体
            :quant 1
            :unit (s29u / 具))
        :aspect performance)
    :op2 (s29s / 声称-01
        :ARG0 (s29p / 人
            :ARG2-of (s29i / include-91
                :ARG1 (s29b / and
                    :op1 (s29r / individual-person
                        :name (s29n2 / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s29e / 等))))
        :ARG1 (s29z / identity-91
            :ARG1 (s29x / 者
                :ARG0-of (s29y / 死-01
                    :aspect state))
            :ARG2 (s29m / individual-person
                :name (s29n3 / name :op1 "三井" :op2 "镇长"))
            :aspect state)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30f / 发现-01
    :ARG0 (s30t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30m / individual-person
        :name (s30n / name :op1 "土田" :op2 "文子"))
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31f / 揭露-01
    :ARG0 (s31j / individual-person
        :name (s31n / name :op1 "金田一"))
    :ARG1 (s31i / identity-91
        :ARG1 (s31z / 真凶)
        :ARG2 (s31r / individual-person
            :name (s31n2 / name :op1 "日冲" :op2 "龙平"))
        :aspect state)
    :temporal (s31t / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32k / 困-01
        :ARG0 (s32r / individual-person
            :name (s32n / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32p / 人
            :ARG2-of (s32i / include-91
                :ARG1 (s32b / and
                    :op1 (s32j / individual-person
                        :name (s32n2 / name :op1 "金田一"))
                    :op2 (s32e / 等))))
        :place (s32z / 中
            :op1 (s32w / 小屋
                :mod (s32x / 炸弹)))
        :aspect performance)
    :op2 (s32c / 救出-01
        :ARG0 (s32m / individual-person
            :name (s32n3 / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 s32p
        :mod (s32h / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33b / 表明-01
    :ARG0 (s33m / individual-person
        :name (s33n / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33i / identity-91
        :ARG1 s33m
        :ARG2 (s33y / individual-person
            :name (s33n2 / name :op1 "鸟羽" :op2 "美悠")
            :ARG1-of (s33r / have-rel-role-92
                :ARG2 (s33s / individual-person
                    :name (s33n3 / name :op1 "鸟羽" :op2 "美佐"))
                :ARG3 (s33d / 姊姊)))
        :aspect state)
    :temporal (s33t / 之后)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34g / 游戏
        :mod (s34t / 此))
    :ARG2 (s34j / 结局
        :quant 2
        :unit (s34u / 个)
        :ARG1-of (s34i / identity-91
            :ARG2 (s34a / and
                :op1 (s34c / 结局
                    :topic (s34k / individual-person
                        :name (s34n / name :op1 "柯南")))
                :op2 (s34d / 结局
                    :topic (s34l / individual-person
                        :name (s34n2 / name :op1 "金田一")))))
        :mod (s34m / 分别))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35k / 知道-01
    :ARG0 (s35c / individual-person
        :name (s35n / name :op1 "柯南"))
    :ARG1 (s35i / identity-91
        :ARG1 (s35d / island
            :name (s35n2 / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
            :ARG1-of (s35s / 所谓-01
                :aspect state))
        :ARG2 (s35h / island
            :name (s35n3 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s35e / 结局
        :topic s35c)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36c / 来到-01
        :ARG0 (s36t / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36h / island
            :name (s36n / name :op1 "日暮" :op2 "岛"))
        :reason (s36r / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op2 (s36p / 破案-00
        :ARG0 s36t
        :companion (s36j / individual-person
            :name (s36n2 / name :op1 "金田一"))
        :manner (s36m / 连手)
        :aspect activity))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG2 (s37k / 杀掉-01
        :ARG1 (s37x / individual-person
            :name (s37n / name :op1 "熊田" :op2 "巡警"))
        :instrument (s37z / 炸弹)
        :temporal (s37s / 说出-01
            :ARG0 s37x
            :ARG1 (s37c / 惨剧
                :temporal (s37q / 前
                    :op1 (s37t / temporal-quantity :quant 25 :unit (s37u / 年))))
            :aspect process)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38f / 发现-01
    :ARG0 (s38t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38b / 炸弹
        :quant (s38q / 大量))
    :place (s38k / 矿坑
        :mod (s38d / 地下))
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39h / 侦破-01
        :ARG0 (s39r / 人
            :quant 2)
        :ARG1 (s39c / 案件)
        :manner (s39g / 合作-01
            :ARG0 s39r
            :aspect activity)
        :aspect performance)
    :op2 (s39f / 发现-01
        :ARG0 s39r
        :ARG1 (s39i / identity-91
            :ARG1 (s39z / 真凶)
            :ARG2 (s39k / individual-person
                :name (s39n / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39j / identity-91
        :ARG1 s39k
        :ARG2 (s39l / individual-person
            :name (s39n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s39y / identity-91
                :ARG2 (s39x / 者
                    :mod (s39m / 最高)
                    :ARG0-of (s39w / 掌权-01
                        :place (s39d / island
                            :name (s39n3 / name :op1 "夕闇岛"))
                        :aspect state))))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40f / 击败-01
    :ARG0 (s40c / individual-person
        :name (s40n / name :op1 "柯南"))
    :ARG1 (s40k / individual-person
        :name (s40n2 / name :op1 "浅见" :op2 "京太郎"))
    :temporal (s40t / 之后)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41k / 知道-01
    :ARG0 (s41j / individual-person
        :name (s41n / name :op1 "金田一"))
    :ARG1 (s41i / identity-91
        :ARG1 (s41d / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41t / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41r / island
            :name (s41n2 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s41e / 结局
        :topic s41j)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42c / 回到-01
        :ARG0 (s42t / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42h / island
            :name (s42n / name :op1 "夕闇岛"))
        :reason (s42r / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op2 (s42p / 破案-00
        :ARG0 s42t
        :companion (s42j / individual-person
            :name (s42n2 / name :op1 "柯南"))
        :manner (s42m / 连手)
        :aspect activity))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG2 (s43k / 杀掉-01
        :ARG1 (s43x / individual-person
            :name (s43n / name :op1 "熊田" :op2 "巡警"))
        :temporal (s43s / 说出-01
            :ARG0 s43x
            :ARG1 (s43c / 惨剧
                :temporal (s43q / 前
                    :op1 (s43t / temporal-quantity :quant 25 :unit (s43u / 年))))
            :aspect process)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44f / 遇到-01
    :ARG0 (s44t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44m / individual-person
        :name (s44n / name :op1 "鸟羽" :op2 "美悠"))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45h / 侦破-01
        :ARG0 (s45r / 人
            :quant 2)
        :ARG1 (s45c / 案件)
        :manner (s45g / 合作-01
            :ARG0 s45r
            :aspect activity)
        :aspect performance)
    :op2 (s45f / 发现-01
        :ARG0 s45r
        :ARG1 (s45i / identity-91
            :ARG1 (s45z / 真凶)
            :ARG2 (s45k / individual-person
                :name (s45n / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45j / identity-91
        :ARG1 s45k
        :ARG2 (s45l / individual-person
            :name (s45n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s45y / identity-91
                :ARG2 (s45x / 者
                    :mod (s45m / 最高)
                    :ARG0-of (s45w / 掌权-01
                        :place (s45d / island
                            :name (s45n3 / name :op1 "夕闇岛"))
                        :aspect state))))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG2 (s46t / 带走-01
        :ARG0 (s46r / individual-person
            :name (s46n / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46k / individual-person
            :name (s46n2 / name :op1 "日冲" :op2 "龙一"))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47f / 击败-01
    :ARG0 (s47j / individual-person
        :name (s47n / name :op1 "金田一"))
    :ARG1 (s47r / individual-person
        :name (s47n2 / name :op1 "日冲" :op2 "龙平"))
    :ARG0-of (s47s / 成功-01
        :aspect state)
    :temporal (s47t / 最终)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48k / 知道-01
    :ARG0 (s48r / 人
        :quant 2)
    :ARG1 (s48i / identity-91
        :ARG1 (s48c / 惨剧
            :temporal (s48q / 前
                :op1 (s48t / temporal-quantity :quant 25 :unit (s48u / 年))))
        :ARG2 (s48a / and
            :op1 (s48f / 找到-01
                :ARG0 (s48d / island
                    :name (s48n / name :op1 "夕闇岛"))
                :ARG1 (s48g / 金矿)
                :aspect performance)
            :op2 (s48z / consecutive
                :op1 (s48y / 杀掉-01
                    :ARG0 (s48h / island
                        :name (s48n2 / name :op1 "日暮" :op2 "岛")
                        :ARG1-of (s48l / 领导-01
                            :ARG0 (s48j / individual-person
                                :name (s48n3 / name :op1 "日冲" :op2 "龙一"))
                            :aspect state))
                    :ARG1 (s48x / and
                        :op1 (s48w / 者
                            :ARG0-of (s48v / 掌权-01
                                :place s48d
                                :aspect state))
                        :op2 (s48m / 居民)
                        :quant (s48p / 全部))
                    :aspect performance)
                :op2 (s48b / 抢-01
                    :ARG0 s48h
                    :ARG1 s48g
                    :aspect performance)
                :op3 (s48e / 更改-01
                    :ARG0 s48h
                    :ARG1 (s48o / 名称
                        :possessor (s48s / 岛屿))
                    :end-state s48d
                    :aspect performance)))
        :aspect state)
    :temporal (s48t2 / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i / identity-91
        :ARG1 (s49p / 人
            :ARG2-of (s49h / include-91
                :ARG1 (s49b / and
                    :op1 (s49r / individual-person
                        :name (s49n / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s49e / 等))))
        :ARG2 (s49z / 者
            :ARG0-of (s49y / 生还-01
                :aspect state)
            :part (s49d / island
                :name (s49n2 / name :op1 "夕闇岛")))
        :aspect state)
    :op2 (s49k / 报复-01
        :ARG0 s49p
        :ARG1 (s49m / 人
            :ARG2-of (s49l / include-91
                :ARG1 (s49c / and
                    :op1 (s49j / individual-person
                        :name (s49n3 / name :op1 "日冲" :op2 "龙一"))
                    :op2 (s49g / 等)))
            :ARG1-of (s49x / identity-91
                :ARG2 (s49w / 者
                    :ARG0-of (s49v / 掌权-01
                        :place (s49q / island
                            :name (s49n4 / name :op1 "日暮" :op2 "岛"))
                        :aspect state))))
        :manner (s49f / 方式
            :ARG1-of (s49o / identity-91
                :ARG2 (s49u / 重现-01
                    :ARG1 (s49t / 惨剧
                        :temporal (s49s / 前
                            :op1 (s49aa / temporal-quantity :quant 25 :unit (s49ab / 年))))
                    :aspect performance)))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50r / have-reason-91
    :ARG1 (s50f / 发展-05
        :ARG1 (s50l / 主线
            :part (s50s / 故事
                :part (s50g / 游戏
                    :mod (s50t / 此))))
        :manner (s50m / 形式
            :ARG1-of (s50i / identity-91
                :ARG2 (s50d / 单线)))
        :aspect performance)
    :ARG2 (s50j / 进行-04
        :ARG0 s50g
        :manner (s50n / 形式
            :ARG1-of (s50h / identity-91
                :ARG2 (s50x / 小说
                    :mod (s50y / 视觉))))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51j / 进行-04
    :ARG0 (s51g / 游戏
        :quant (s51q / 大部分))
    :manner (s51n / 形式
        :ARG1-of (s51h / identity-91
            :ARG2 (s51d / 侦查)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52n / 需要-02
        :ARG0 (s52p / 玩家)
        :ARG2 (s52s / 选择-01
            :ARG0 s52p
            :ARG1 (s52z / 指令)
            :manner (s52t / 触-01
                :ARG0 s52p
                :ARG1 (s52r / 荧幕)
                :manner (s52q / 轻)
                :aspect performance)
            :aspect process)
        :temporal (s52d / 侦查)
        :aspect state)
    :op2 (s52i / identity-91
        :ARG1 s52z
        :ARG2 (s52b / and
            :op1 (s52c / 对话)
            :op2 (s52e / 移动)
            :op3 (s52f / 调查)
            :op4 (s52g / 检查-01
                :ARG1 (s52h / 关键词)
                :aspect process)
            :op5 (s52j / 指令
                :mod (s52k / 特别)))
        :mod (s52m / 分别)
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53l / 让-02
        :ARG0 (s53z / 指令
            :purpose (s53d / 对话-01
                :aspect process))
        :ARG1 (s53p / 玩家)
        :ARG2 (s53g / 沟通-01
            :ARG0 s53p
            :ARG2 (s53j / 角色
                :mod (s53k / 不同))
            :aspect activity)
        :aspect state)
    :op2 (s53h / 获取-01
        :ARG0 s53p
        :ARG1 (s53o / and
            :op1 (s53i / 信息)
            :op2 (s53q / 意见)
            :mod (s53m / 一定))
        :aspect performance))

# ::snt 54
# sentence level graph:
(s54l / 让-02
    :ARG0 (s54z / 指令
        :purpose (s54d / 移动-01
            :aspect process))
    :ARG1 (s54p / 玩家)
    :ARG2 (s54g / 移动-01
        :ARG0 s54p
        :goal (s54j / 地点
            :mod (s54k / 不同))
        :aspect process)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55l / 让-02
    :ARG0 (s55z / 指令
        :purpose (s55d / 调查-01
            :aspect process))
    :ARG1 (s55p / 玩家)
    :ARG2 (s55g / 调查-01
        :ARG0 s55p
        :ARG1 (s55j / 事物
            :ARG0-of (s55k / 可疑-01
                :aspect state)
            :place (s55m / 地
                :ARG1-of (s55n / 所在-01
                    :ARG0 (s55o / thing
                        :refer-person 3rd
                        :refer-number singular))))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56l / 让-02
    :ARG0 (s56z / 指令
        :purpose (s56d / 检查-01
            :ARG1 (s56e / 关键词)
            :aspect process))
    :ARG1 (s56p / 玩家)
    :ARG2 (s56g / 检查-01
        :ARG0 s56p
        :ARG1 (s56h / 关键词
            :ARG1-of (s56i / 所得-01?)
            :ARG1-of (s56j / identity-91
                :ARG2 (s56a / and
                    :op1 (s56b / 证据)
                    :op2 (s56c / 证言)
                    :op3 (s56f / 证人))))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i / identity-91
    :ARG1 (s57a / 指令
        :mod (s57t / 特别))
    :ARG2 (s57o / or
        :op1 (s57b / 指令
            :purpose (s57s / 启动-01
                :ARG1 (s57d / 对决-01
                    :ARG0 (s57z / 主角)
                    :ARG2 (s57r / 真凶)
                    :aspect performance)
                :aspect performance))
        :op2 (s57u / 使用-01
            :ARG1 (s57x / 徽章
                :mod (s57y / 通信-01
                    :aspect state))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58u / 使用-01
        :ARG0 (s58g / 游戏
            :mod (s58t / 此))
        :ARG1 (s58s / 系统
            :mod (s58k / 关键词))
        :aspect state)
    :op2 (s58l / 让-02
        :ARG0 s58g
        :ARG1 (s58p / 玩家)
        :ARG2 (s58b / and
            :op1 (s58c / 检查-01
                :ARG0 s58p
                :ARG1 (s58h / 关键词)
                :aspect performance)
            :op2 (s58d / 结合-01
                :ARG0 s58p
                :ARG1 (s58i / 关键词
                    :ARG0-of (s58j / 相关-01
                        :aspect state))
                :purpose (s58e / 得出-01
                    :ARG0 s58p
                    :ARG1 (s58f / 关键词
                        :mod (s58m / 新)
                        :quant 1
                        :unit (s58n / 个))
                    :aspect performance)
                :aspect performance))
        :aspect state))

# ::snt 59
# sentence level graph:
(s59b / 包含-01
    :ARG0 (s59g / 游戏
        :mod (s59t / 此))
    :ARG1 (s59c / 调查
        :quant 3
        :unit (s59u / 种)
        :ARG0-of (s59s / 特殊-01
            :aspect state)
        :ARG1-of (s59i / identity-91
            :ARG2 (s59a / and
                :op1 (s59d / 调查
                    :instrument (s59e / 俯视图))
                :op2 (s59f / 调查
                    :mod (s59h / 3d))
                :op3 (s59j / 调查
                    :instrument (s59k / 笔记)))
            :mod (s59m / 分别)))
    :ARG1-of (s59x / subtract-91
        :ARG2 (s59y / thing
            :refer-person 3rd
            :refer-number singular))
    :aspect state)

# ::snt 60
# sentence level graph:
(s60i / identity-91
    :ARG1 (s60d / 调查
        :instrument (s60e / 俯视图))
    :ARG2 (s60f / 调查-01
        :instrument s60e
        :ARG1 (s60g / 地
            :ARG1-of (s60h / 所在-01
                :ARG0 (s60j / 人和物
                    :mod (s60k / 不同))))
        :temporal (s60l / 发生-01
            :ARG1 (s60m / 凶案)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i / identity-91
    :ARG1 (s61d / 调查
        :mod (s61e / 3d))
    :ARG2 (s61a / and
        :op1 (s61f / 显示-01
            :ARG1 (s61g / 证物)
            :manner (s61h / 形式
                :mod (s61j / 立体))
            :aspect performance)
        :op2 (s61k / 让-02
            :ARG1 (s61p / 玩家)
            :ARG2 (s61l / 检查-01
                :ARG0 s61p
                :ARG1 (s61m / 部分
                    :mod (s61n / 每个)
                    :part s61g)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i / identity-91
    :ARG1 (s62d / 调查
        :instrument (s62e / 笔记))
    :ARG2 (s62a / and
        :op1 (s62f / 检查-01
            :ARG1 (s62g / 物品)
            :aspect performance)
        :op2 (s62h / 填写-01
            :ARG1 (s62j / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63j / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63h / 阶段
        :temporal-of (s63i / 解决-01
            :aspect process))
    :temporal (s63t / 后
        :op1 (s63u / 使用-01
            :ARG0 (s63p / 玩家)
            :ARG1 (s63z / 指令
                :mod (s63y / 特别))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64f / 分-01
    :ARG1 (s64h / 阶段
        :temporal-of (s64i / 解决-01
            :aspect process))
    :ARG2 (s64p / 部分
        :quant 2
        :ARG1-of (s64j / identity-91
            :ARG2 (s64a / and
                :op1 (s64b / 组织-02
                    :ARG1 (s64c / 概念图)
                    :aspect process)
                :op2 (s64d / 对峙-01
                    :ARG0 (s64e / 玩家)
                    :ARG2 (s64g / 犯人)
                    :aspect process))))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65n / 需要-02
    :ARG0 (s65p / 玩家)
    :ARG2 (s65f / 放置-01
        :ARG0 s65p
        :ARG1 (s65k / 关键词
            :mod (s65m / 不同))
        :place (s65l / 位置
            :mod (s65j / 不同)
            :part (s65g / 概念图))
        :aspect performance)
    :temporal (s65t / 组织-02
        :ARG1 s65g
        :aspect process)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66n / 需要-02
    :ARG0 (s66p / 玩家)
    :ARG2 (s66f / 出示-01
        :ARG0 s66p
        :ARG1 (s66k / 证物
            :mod (s66m / 不同))
        :purpose (s66r / 反驳-01
            :ARG0 s66p
            :ARG1 (s66z / 自辩
                :possessor (s66y / 犯人))
            :aspect performance)
        :aspect performance)
    :temporal (s66t / 对峙-01
        :ARG0 s66p
        :ARG2 s66y
        :aspect process)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67k / 扣减-00
    :ARG1 (s67s / 生命条
        :possessor (s67p / 玩家))
    :temporal (s67f / 出示-01
        :ARG0 s67p
        :ARG1 (s67g / 关键词
            :mod (s67m / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68c / have-condition-91
    :ARG1 (s68e / 结束-01
        :ARG1 (s68g / 游戏)
        :aspect performance)
    :ARG2 (s68f / 下跌-02
        :ARG0 (s68s / 生命条)
        :ARG1 (s68q / energy-quantity :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69f / 附设-01
    :ARG0 (s69g / 游戏
        :mod (s69t / 此))
    :ARG1 (s69y / 游戏
        :mod (s69x / 小)
        :quant (s69q / 不少)
        :ARG0-of (s69i / 包括-01
            :ARG1 (s69a / and
                :op1 (s69b / 游戏
                    :topic (s69c / 足球))
                :op2 (s69d / 游戏
                    :topic (s69e / 滑板))
                :op3 (s69h / 游戏
                    :topic (s69j / 拆除-01
                        :ARG1 (s69k / 定时炸弹)
                        :aspect process))
                :op4 (s69l / 游戏
                    :topic (s69m / 解除-01
                        :ARG1 (s69n / 锁)
                        :aspect process)))
            :aspect state))
    :aspect state)

# ::snt 70
# sentence level graph:
(s70i / identity-91
    :ARG1 (s70g / 游戏
        :topic (s70z / 足球))
    :ARG2 (s70c / 控制-01
        :ARG1 (s70k / individual-person
            :name (s70n / name :op1 "柯南")
            :ARG0-of (s70t / 踢-01
                :ARG1 (s70b / 足球)
                :goal (s70u / 上
                    :op1 (s70d / 标靶))
                :aspect performance))
        :purpose (s70s / 得分-00
            :ARG0 s70k
            :aspect performance)
        :temporal (s70x / 内
            :op1 (s70w / 时间
                :mod (s70y / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i / identity-91
    :ARG1 (s71g / 游戏
        :topic (s71z / 滑板))
    :ARG2 (s71c / 控制-01
        :ARG1 (s71k / individual-person
            :name (s71n / name :op1 "柯南")
            :ARG0-of (s71t / 避过-01
                :ARG1 (s71b / 障碍物)
                :aspect performance))
        :purpose (s71d / 到达-01
            :ARG0 s71k
            :ARG1 (s71e / 终点)
            :manner (s71f / 尽快)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i / identity-91
    :ARG1 (s72g / 游戏
        :topic (s72z / 拆除-01
            :ARG1 (s72y / 定时炸弹)
            :aspect process))
    :ARG2 (s72c / 拆除-01
        :ARG1 (s72b / 炸弹)
        :temporal (s72x / 内
            :op1 (s72w / 时间
                :mod (s72v / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i / identity-91
    :ARG1 (s73g / 游戏
        :topic (s73z / 解除-01
            :ARG1 (s73y / 锁)
            :aspect process))
    :ARG2 (s73c / 重组-01
        :ARG1 (s73b / 轨道)
        :cause-of (s73d / consecutive
            :op1 (s73e / 通过-02
                :ARG0 (s73f / 球)
                :ARG1 s73b
                :aspect performance)
            :op2 (s73h / 到达-01
                :ARG0 s73f
                :ARG1 (s73j / 终点)
                :aspect performance))
        :purpose (s73k / 解除-01
            :ARG1 (s73l / 锁)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74f / 宣布-01
        :ARG0 (s74c / company
            :name (s74n / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74i / identity-91
            :ARG1 (s74g / 游戏
                :mod (s74t / 此))
            :ARG2 (s74h / 游戏
                :quant 1
                :unit (s74u / 个)
                :topic (s74j / 冒险)
                :topic (s74k / 解谜)
                :medium (s74p / product
                    :name (s74n2 / name :op1 "任天堂" :op2 "DS")))
            :aspect state)
        :place (s74m / 招待会
            :mod (s74l / 新闻)
            :topic (s74q / 游戏)
            :quant 1
            :unit (s74r / 个))
        :temporal (s74d / date-entity :year 2008 :month 11 :day 28)
        :aspect performance)
    :op2 (s74e / 表示-02
        :ARG0 s74c
        :ARG1 (s74b / and
            :op1 (s74s / 发布-01
                :ARG1 s74g
                :temporal (s74v / date-entity :year 2009 :month 2 :day 5)
                :aspect performance)
            :op2 (s74w / identity-91
                :ARG1 (s74x / 价格
                    :possessor s74g)
                :ARG2 (s74y / monetary-quantity
                    :quant 5040
                    :unit (s74z / 円)
                    :ARG2-of (s74aa / include-91
                        :ARG1 (s74ab / 税)))
                :aspect state))
        :aspect performance))

# ::snt 75
# sentence level graph:
(s75i / identity-91
    :ARG1 (s75g / 游戏
        :mod (s75t / 此))
    :ARG2 (s75h / 游戏
        :place-of (s75c / 合作-01
            :ARG0 (s75a / and
                :op1 (s75j / individual-person
                    :name (s75n / name :op1 "江户川" :op2 "柯南"))
                :op2 (s75k / individual-person
                    :name (s75n2 / name :op1 "金田一一"))
                :ARG1-of (s75x / identity-91
                    :ARG2 (s75y / 侦探
                        :mod (s75z / 名)
                        :mod (s75m / 两大)
                        :topic (s75d / 漫画
                            :mod (s75e / 推理-01
                                :aspect state)))))
            :manner (s75f / 携手)
            :ord (s75o / ordinal-entity :value 1 :unit (s75p / 次))
            :place (s75q / 游戏
                :medium (s75r / product
                    :name (s75n3 / name :op1 "NDS")))
            :aspect performance))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i / identity-91
    :ARG1 (s76g / 游戏
        :mod (s76t / 此))
    :ARG2 (s76h / 游戏
        :mod (s76p / 周年纪念
            :quant 50
            :topic (s76c / 创刊-01
                :ARG1 (s76a / and
                    :op1 (s76j / magazine
                        :name (s76n / name :op1 "周刊" :op2 "少年" :op3 "Sunday"))
                    :op2 (s76k / magazine
                        :name (s76n2 / name :op1 "周刊" :op2 "少年" :op3 "Magazine")))
                :aspect performance)))
    :aspect state)

# ::snt 77
# sentence level graph:
(s77b / 不错-01
    :ARG0 (s77s / 销量
        :mod (s77g / 游戏
            :mod (s77t / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78s / 售出-01
        :ARG1 (s78g / 游戏
            :quant 24470
            :unit (s78u / 套))
        :temporal (s78x / 星期
            :quant 1
            :temporal (s78h / 后
                :op1 (s78f / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i / identity-91
        :ARG1 (s78t / 游戏
            :mod (s78m / 此))
        :ARG2 (s78j / 游戏
            :mod (s78k / 销量
                :ARG1-of (s78l / have-degree-91
                    :ARG2 (s78o / 高)
                    :ARG3 (s78p / ordinal-entity :value 6)))
            :temporal (s78q / 星期
                :mod (s78r / 那个)))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79d / 下降-01
        :ARG1 (s79s / 销量
            :possessor (s79t / 游戏))
        :ARG2 (s79g / 游戏
            :quant 13753
            :unit (s79u / 套))
        :temporal (s79x / 星期
            :quant 1
            :mod (s79y / 接着))
        :aspect performance)
    :op2 (s79p / 排行-01
        :ARG0 s79s
        :ARG1 (s79o / ordinal-entity :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80s / 售出-01
        :ARG1 (s80g / 游戏
            :quant 19973
            :unit (s80u / 套))
        :temporal (s80x / 星期
            :ord (s80o / ordinal-entity :value 2)
            :temporal (s80d / date-entity :year 2009 :month 2))
        :aspect performance)
    :op2 (s80i / identity-91
        :ARG1 (s80t / 游戏
            :mod (s80m / 此))
        :ARG2 (s80j / 游戏
            :mod (s80k / 销量
                :ARG1-of (s80l / have-degree-91
                    :ARG2 (s80q / 高)
                    :ARG3 (s80p / ordinal-entity :value 6)))
            :temporal (s80y / 星期
                :mod (s80r / 那个)))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81s / 售出-01
    :ARG1 (s81g / 游戏
        :quant 73929
        :unit (s81u / 套))
    :place (s81j / country
        :name (s81n / name :op1 "日本"))
    :temporal (s81c / 截至
        :op1 (s81d / date-entity :year 2009 :month 12 :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82s / 售出-01
    :ARG1 (s82q / 逾-01
        :ARG1 (s82g / 游戏
            :quant 80000
            :unit (s82u / 套)))
    :place (s82j / country
        :name (s82n / name :op1 "日本"))
    :temporal (s82c / 截至
        :op1 (s82d / date-entity :year 2013 :month 7 :day 6))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1f)
               (s1t :after s1d)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2z)
               (s2z :overlap s2e)
               (document-creation-time :before s3d)
               (s3d :overlap s3w)
               (s3d :after s4y)
               (s4y :after s4d)
               (s4d :overlap s4h)
               (s4h :overlap s4x)
               (s4x :after s5k)
               (s5k :overlap s5x)
               (s5k :after s6f)
               (s6f :overlap s6x)
               (s6f :before s6s)
               (s6f :before s6z)
               (s6f :after s7f)
               (s7f :overlap s7i)
               (s7f :after s8c)
               (s8c :overlap s8l)
               (s8l :before s8y)
               (s8c :after s9f)
               (s9f :before s9s)
               (s9f :after s10c)
               (s10c :before s10h)
               (s10c :after s11k)
               (s11k :after s11s)
               (s11s :overlap s11i)
               (s11s :after s12f)
               (s12f :overlap s12e)
               (s12f :before s12s)
               (s12f :after s13t)
               (s13t :after s14s)
               (s14s :overlap s14p)
               (s14s :after s15z)
               (s15z :after s16f)
               (s16f :before s16b)
               (s16f :before s16w)
               (s16f :after s17a)
               (s17a :overlap s17c)
               (s17a :before s17w)
               (s17a :after s18f)
               (s18f :overlap s18e)
               (s18f :before s18l)
               (s18f :after s19f)
               (s19f :overlap s19h)
               (s19f :before s19b)
               (s19f :after s20f)
               (s20f :overlap s20i)
               (s20f :before s20t)
               (s20f :before s20k)
               (s20k :after s21f)
               (s21f :after s21r)
               (s21r :after s21d)
               (s21f :before s21m)
               (s21f :after s21s)
               (s21s :overlap s21z)
               (s21s :after s22f)
               (s22f :before s22t)
               (s22t :after s23f)
               (s23f :overlap s23d)
               (s23f :overlap s23j)
               (s23f :after s24k)
               (s24k :overlap s24l)
               (s24k :after s25f)
               (s25f :before s25x)
               (s25f :after s26t)
               (s26t :overlap s26e)
               (s26t :after s27d)
               (s27d :after s27f)
               (s27d :after s28w)
               (s28w :after s28j)
               (s28w :after s29f)
               (s29f :overlap s29s)
               (s29s :overlap s29z)
               (s29s :after s30f)
               (s30f :after s31f)
               (s31f :after s32k)
               (s32k :overlap s32c)
               (s32k :after s33b)
               (document-creation-time :overlap s34e)
               (s34e :overlap s34i)
               (document-creation-time :overlap s35k)
               (s35k :overlap s35i)
               (s35k :after s36c)
               (s36c :overlap s36p)
               (s36p :after s37k)
               (s37k :overlap s37s)
               (s37k :after s38f)
               (s38f :after s39h)
               (s39h :overlap s39g)
               (s39h :overlap s39f)
               (s39f :overlap s39j)
               (s39f :after s40f)
               (document-creation-time :overlap s41k)
               (s41k :overlap s41i)
               (s41k :after s42c)
               (s42c :overlap s42p)
               (s42p :after s43k)
               (s43k :overlap s43s)
               (s43k :after s44f)
               (s44f :after s45h)
               (s45h :overlap s45g)
               (s45h :overlap s45f)
               (s45f :overlap s45j)
               (s45f :after s46t)
               (s46t :after s47f)
               (s47f :after s48k)
               (s48k :before s48f)
               (s48f :before s48y)
               (s48y :before s48b)
               (s48b :before s48e)
               (s48k :after s49k)
               (s49k :after s49u)
               (s49k :before s49y)
               (document-creation-time :overlap s50r)
               (s50r :overlap s50f)
               (s50r :overlap s50j)
               (document-creation-time :overlap s51j)
               (document-creation-time :overlap s52n)
               (s52n :overlap s52s)
               (s52n :overlap s52t)
               (s52n :overlap s52i)
               (document-creation-time :overlap s53l)
               (s53l :overlap s53g)
               (s53l :overlap s53h)
               (s53l :overlap s53d)
               (document-creation-time :overlap s54l)
               (s54l :overlap s54g)
               (s54l :overlap s54d)
               (document-creation-time :overlap s55l)
               (s55l :overlap s55g)
               (s55l :overlap s55d)
               (document-creation-time :overlap s56l)
               (s56l :overlap s56g)
               (s56l :overlap s56d)
               (document-creation-time :overlap s57i)
               (s57i :overlap s57s)
               (s57i :overlap s57u)
               (document-creation-time :overlap s58u)
               (s58u :overlap s58l)
               (s58l :overlap s58c)
               (s58l :overlap s58d)
               (s58d :overlap s58e)
               (document-creation-time :overlap s59b)
               (document-creation-time :overlap s60i)
               (s60i :overlap s60f)
               (s60f :overlap s60l)
               (document-creation-time :overlap s61i)
               (s61i :overlap s61f)
               (s61i :overlap s61k)
               (s61k :overlap s61l)
               (document-creation-time :overlap s62i)
               (s62i :overlap s62f)
               (s62f :before s62h)
               (document-creation-time :overlap s63j)
               (s63t :before s63j)
               (document-creation-time :overlap s63u)
               (s63j :overlap s63i)
               (document-creation-time :overlap s64f)
               (s64f :overlap s64i)
               (s64f :overlap s64b)
               (s64f :overlap s64d)
               (document-creation-time :overlap s65n)
               (s65n :overlap s65f)
               (s65n :overlap s65t)
               (document-creation-time :overlap s66n)
               (s66n :overlap s66f)
               (s66f :overlap s66r)
               (s66n :overlap s66t)
               (document-creation-time :overlap s67k)
               (s67k :after s67f)
               (document-creation-time :overlap s68c)
               (s68c :overlap s68e)
               (s68e :after s68f)
               (document-creation-time :overlap s69f)
               (s69f :overlap s69i)
               (s69f :overlap s69j)
               (s69f :overlap s69m)
               (document-creation-time :overlap s70i)
               (s70i :overlap s70c)
               (s70c :overlap s70t)
               (s70c :overlap s70s)
               (document-creation-time :overlap s71i)
               (s71i :overlap s71c)
               (s71c :overlap s71t)
               (s71c :overlap s71d)
               (document-creation-time :overlap s72i)
               (s72i :overlap s72c)
               (s72i :overlap s72z)
               (document-creation-time :overlap s73i)
               (s73i :overlap s73c)
               (s73c :overlap s73e)
               (s73e :before s73h)
               (s73c :overlap s73k)
               (document-creation-time :before s74d)
               (s74d :overlap s74f)
               (s74f :overlap s74e)
               (s74f :before s74i)
               (s74e :before s74s)
               (s74e :before s74w)
               (s74v :overlap s74s)
               (document-creation-time :overlap s75i)
               (s75i :overlap s75c)
               (document-creation-time :overlap s76i)
               (s76i :after s76c)
               (document-creation-time :overlap s77b)
               (document-creation-time :before s78s)
               (s78s :after s78f)
               (s78s :overlap s78i)
               (document-creation-time :before s79d)
               (s79d :overlap s79p)
               (s78s :before s79d)
               (document-creation-time :before s80s)
               (s80d :overlap s80s)
               (s80s :overlap s80i)
               (document-creation-time :before s81s)
               (s81d :overlap s81s)
               (document-creation-time :before s82s)
               (s82d :overlap s82s))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1f)
            (author :full-affirmative s2z)
            (author :full-affirmative s2e)
            (author :full-affirmative s3d)
            (author :full-affirmative s3w)
            (author :full-affirmative s4y)
            (author :full-affirmative s4d)
            (author :full-affirmative s4h)
            (author :full-affirmative s4x)
            (author :full-affirmative s4s)
            (author :full-affirmative s5k)
            (author :full-affirmative s5x)
            (author :full-affirmative s6f)
            (author :full-affirmative s6x)
            (author :full-affirmative s6g)
            (author :full-affirmative s6i)
            (author :full-affirmative s6s)
            (author :full-affirmative s6z)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s7z)
            (author :full-affirmative s8i)
            (author :full-affirmative s8c)
            (author :full-affirmative s8l)
            (author :full-affirmative s8y)
            (author :full-affirmative s9f)
            (author :full-affirmative s9h)
            (author :full-affirmative s9l)
            (author :full-affirmative s9s)
            (author :full-affirmative s10c)
            (author :full-affirmative s10e)
            (author :full-affirmative s10h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11s)
            (author :full-affirmative s11i)
            (author :full-affirmative s11g)
            (author :full-affirmative s12f)
            (author :full-affirmative s12i)
            (author :full-affirmative s12s)
            (author :full-affirmative s12e)
            (author :full-affirmative s13t)
            (author :full-affirmative s14s)
            (author :full-affirmative s14p)
            (author :full-affirmative s15z)
            (author :full-affirmative s16f)
            (author :full-affirmative s16w)
            (author :full-affirmative s16b)
            (author :full-affirmative s17a)
            (author :full-affirmative s17c)
            (author :full-affirmative s17w)
            (author :full-affirmative s18f)
            (author :full-affirmative s18e)
            (author :full-affirmative s18l)
            (author :full-affirmative s19f)
            (author :full-affirmative s19h)
            (author :full-affirmative s19b)
            (author :full-affirmative s19t)
            (author :full-affirmative s20f)
            (author :full-affirmative s20i)
            (author :full-affirmative s20t)
            (author :full-affirmative s20h)
            (author :full-affirmative s20k)
            (author :full-affirmative s20x)
            (author :full-affirmative s21f)
            (author :full-affirmative s21l)
            (author :full-affirmative s21m)
            (author :full-affirmative s21r)
            (author :full-affirmative s21d)
            (author :full-affirmative s21s)
            (author :full-affirmative s21z)
            (author :full-affirmative s21y)
            (author :full-affirmative s21ag)
            (author :full-affirmative s22f)
            (author :full-affirmative s22i)
            (author :full-affirmative s22l)
            (author :full-affirmative s22t)
            (author :full-affirmative s23f)
            (author :full-affirmative s23d)
            (author :full-affirmative s23j)
            (author :full-affirmative s23g)
            (author :full-affirmative s24k)
            (author :full-affirmative s24l)
            (author :full-affirmative s24h)
            (author :full-affirmative s24w)
            (author :full-affirmative s25f)
            (author :full-affirmative s25i)
            (author :full-affirmative s25j)
            (author :full-affirmative s25x)
            (author :full-affirmative s26t)
            (author :full-affirmative s26e)
            (author :full-affirmative s27d)
            (author :full-affirmative s27f)
            (author :full-affirmative s28w)
            (author :full-affirmative s28j)
            (author :full-affirmative s29f)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29y)
            (author :full-affirmative s30f)
            (author :full-affirmative s31f)
            (author :full-affirmative s31i)
            (author :full-affirmative s32k)
            (author :full-affirmative s32c)
            (author :full-affirmative s33b)
            (author :full-affirmative s33i)
            (author :full-affirmative s34e)
            (author :full-affirmative s35k)
            (author :full-affirmative s35i)
            (author :full-affirmative s35s)
            (author :full-affirmative s36c)
            (author :full-affirmative s36p)
            (author :full-affirmative s37k)
            (author :full-affirmative s37s)
            (author :full-affirmative s38f)
            (author :full-affirmative s39h)
            (author :full-affirmative s39g)
            (author :full-affirmative s39f)
            (author :full-affirmative s39i)
            (author :full-affirmative s39j)
            (author :full-affirmative s39w)
            (author :full-affirmative s40f)
            (author :full-affirmative s41k)
            (author :full-affirmative s41i)
            (author :full-affirmative s41h)
            (author :full-affirmative s42c)
            (author :full-affirmative s42p)
            (author :full-affirmative s43k)
            (author :full-affirmative s43s)
            (author :full-affirmative s44f)
            (author :full-affirmative s45h)
            (author :full-affirmative s45g)
            (author :full-affirmative s45f)
            (author :full-affirmative s45i)
            (author :full-affirmative s45j)
            (author :full-affirmative s45w)
            (author :full-affirmative s46t)
            (author :full-affirmative s47f)
            (author :full-affirmative s47s)
            (author :full-affirmative s48k)
            (author :full-affirmative s48i)
            (author :full-affirmative s48f)
            (author :full-affirmative s48y)
            (author :full-affirmative s48b)
            (author :full-affirmative s48e)
            (author :full-affirmative s48l)
            (author :full-affirmative s48v)
            (author :full-affirmative s49i)
            (author :full-affirmative s49k)
            (author :full-affirmative s49u)
            (author :full-affirmative s49y)
            (author :full-affirmative s49v)
            (author :full-affirmative s50r)
            (author :full-affirmative s50f)
            (author :full-affirmative s50j)
            (author :full-affirmative s51j)
            (author :full-affirmative s52n)
            (author :full-affirmative s52s)
            (author :full-affirmative s52t)
            (author :full-affirmative s52i)
            (author :full-affirmative s52g)
            (author :neutral-affirmative s53l)
            (author :neutral-affirmative s53g)
            (author :neutral-affirmative s53h)
            (author :full-affirmative s53d)
            (author :neutral-affirmative s54l)
            (author :neutral-affirmative s54g)
            (author :full-affirmative s54d)
            (author :neutral-affirmative s55l)
            (author :neutral-affirmative s55g)
            (author :full-affirmative s55k)
            (author :full-affirmative s55d)
            (author :neutral-affirmative s56l)
            (author :neutral-affirmative s56g)
            (author :full-affirmative s56d)
            (author :full-affirmative s57i)
            (author :full-affirmative s57s)
            (author :full-affirmative s57u)
            (author :full-affirmative s57d)
            (author :full-affirmative s58u)
            (author :neutral-affirmative s58l)
            (author :neutral-affirmative s58c)
            (author :neutral-affirmative s58d)
            (author :neutral-affirmative s58e)
            (author :full-affirmative s58j)
            (author :full-affirmative s59b)
            (author :full-affirmative s59s)
            (author :full-affirmative s60i)
            (author :full-affirmative s60f)
            (author :full-affirmative s60l)
            (author :full-affirmative s61i)
            (author :full-affirmative s61f)
            (author :neutral-affirmative s61k)
            (author :neutral-affirmative s61l)
            (author :full-affirmative s62i)
            (author :full-affirmative s62f)
            (author :full-affirmative s62h)
            (author :full-affirmative s63j)
            (author :full-affirmative s63u)
            (author :full-affirmative s63i)
            (author :full-affirmative s64f)
            (author :full-affirmative s64b)
            (author :full-affirmative s64d)
            (author :full-affirmative s64i)
            (author :full-affirmative s65n)
            (author :full-affirmative s65f)
            (author :full-affirmative s65t)
            (author :full-affirmative s66n)
            (author :full-affirmative s66f)
            (author :full-affirmative s66r)
            (author :full-affirmative s66t)
            (author :full-affirmative s67k)
            (author :full-affirmative s67f)
            (author :full-affirmative s68c)
            (author :full-affirmative s68e)
            (author :full-affirmative s68f)
            (author :full-affirmative s69f)
            (author :full-affirmative s69i)
            (author :full-affirmative s69j)
            (author :full-affirmative s69m)
            (author :full-affirmative s70i)
            (author :full-affirmative s70c)
            (author :full-affirmative s70t)
            (author :full-affirmative s70s)
            (author :full-affirmative s71i)
            (author :full-affirmative s71c)
            (author :full-affirmative s71t)
            (author :full-affirmative s71d)
            (author :full-affirmative s72i)
            (author :full-affirmative s72c)
            (author :full-affirmative s72z)
            (author :full-affirmative s73i)
            (author :full-affirmative s73c)
            (author :full-affirmative s73e)
            (author :full-affirmative s73h)
            (author :full-affirmative s73k)
            (author :full-affirmative s73z)
            (author :full-affirmative s74f)
            (author :partial-affirmative s74i)
            (author :full-affirmative s74e)
            (author :partial-affirmative s74s)
            (author :partial-affirmative s74w)
            (author :full-affirmative s75i)
            (author :full-affirmative s75c)
            (author :full-affirmative s75e)
            (author :full-affirmative s76i)
            (author :full-affirmative s76c)
            (author :full-affirmative s77b)
            (author :full-affirmative s78s)
            (author :full-affirmative s78f)
            (author :full-affirmative s78i)
            (author :full-affirmative s79d)
            (author :full-affirmative s79p)
            (author :full-affirmative s80s)
            (author :full-affirmative s80i)
            (author :full-affirmative s81s)
            (author :full-affirmative s82s)
            (author :full-affirmative s82q))
    :coref ((s2g :same-entity s34g)
            (s2g :same-entity s50g)
            (s2g :same-entity s58g)
            (s2g :same-entity s59g)
            (s2g :same-entity s69g)
            (s1g :same-entity s2g)
            (s1k :same-entity s74g)
            (s74g :same-entity s75g)
            (s75g :same-entity s76g)
            (s76g :same-entity s77g)
            (s77g :same-entity s78t)
            (s78t :same-entity s79t)
            (s79t :same-entity s80t)
            (s80t :same-entity s81g)
            (s2c :same-entity s3c)
            (s3c :same-entity s7c)
            (s7c :same-entity s10k)
            (s10k :same-entity s14c)
            (s14c :same-entity s16c)
            (s16c :same-entity s18c)
            (s18c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s23c)
            (s23c :same-entity s34k)
            (s34k :same-entity s35c)
            (s35c :same-entity s40c)
            (s2k :same-entity s5j)
            (s5j :same-entity s6j)
            (s6j :same-entity s8j)
            (s8j :same-entity s12j)
            (s12j :same-entity s14k)
            (s14k :same-entity s21j)
            (s21j :same-entity s22j)
            (s22j :same-entity s27j)
            (s27j :same-entity s28c)
            (s28c :same-entity s29j)
            (s29j :same-entity s31j)
            (s31j :same-entity s34l)
            (s34l :same-entity s41j)
            (s41j :same-entity s47j)
            (s3a :subset-of s3r)
            (s4t :same-entity s6t)
            (s6t :same-entity s10t)
            (s10t :same-entity s30t)
            (s30t :same-entity s36t)
            (s36t :same-entity s38t)
            (s3r :same-entity s4t)
            (s41t :same-entity s42t)
            (s42t :same-entity s44t)
            (s3y :same-entity s8d)
            (s8d :same-entity s14i)
            (s14i :same-entity s23i)
            (s23i :same-entity s39d)
            (s39d :same-entity s42h)
            (s42h :same-entity s45d)
            (s45d :same-entity s49d)
            (s4m :same-entity s5p)
            (s6d :same-entity s9o)
            (s9o :same-entity s35d)
            (s35h :same-entity s36h)
            (s36h :same-entity s41r)
            (s5p :same-entity s8m)
            (s8m :same-entity s12a)
            (s12m :same-entity s13m)
            (s13m :same-entity s32m)
            (s32m :same-entity s33m)
            (s33s :same-entity s12a)
            (s6k :same-entity s11j)
            (s11j :same-entity s21i)
            (s7h :same-entity s7k)
            (s13r :same-entity s27r)
            (s27r :same-entity s29r)
            (s29r :same-entity s31r)
            (s31r :same-entity s32r)
            (s32r :same-entity s46r)
            (s46r :same-entity s47r)
            (s47r :same-entity s49r)
            (s20m :same-entity s26k)
            (s25k :same-entity s26k)
            (s26k :same-entity s40k)
            (s24m :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s30m)
            (s24t :same-entity s26q)
            (s27m :same-entity s29m)
            (s37x :same-entity s43x)
            (s39k :same-entity s45k)
            (s39l :same-entity s45l)
            (s45l :same-entity s46k)
            (s46k :same-entity s48j)
            (s48j :same-entity s49j)
            (s6c :same-event s18m)
            (s18m :same-event s23k)
            (s23k :same-event s37c)
            (s37c :same-event s43c)
            (s43c :same-event s48c)
            (s48c :same-event s49t)
            (s6x :same-event s23d)
            (s6s :same-event s17a)
            (s3s :same-event s4s)
            (s3w :same-event s6x)
            (s4x :same-event s5x)
            (s16k :same-entity s17k)
            (s52z :same-entity s53z)
            (s52b :subset-of s52z)
            (s52c :same-entity s53z)
            (s52e :same-entity s54z)
            (s52f :same-entity s55z)
            (s52g :same-entity s56z)
            (s52j :same-entity s57a)
            (s52h :same-entity s56e)
            (s58h :same-entity s56h)
            (s59a :same-entity s59c)
            (s59d :same-entity s60d)
            (s59f :same-entity s61d)
            (s59j :same-entity s62d)
            (s63h :same-entity s64h)
            (s52p :same-entity s53p)
            (s53p :same-entity s54p)
            (s54p :same-entity s55p)
            (s55p :same-entity s56p)
            (s56p :same-entity s58p)
            (s58p :same-entity s61p)
            (s63p :same-entity s65p)
            (s65p :same-entity s66p)
            (s66p :same-entity s67p)
            (s69b :same-entity s70g)
            (s69d :same-entity s71g)
            (s69h :same-entity s72g)
            (s69l :same-entity s73g)
            (s74f :same-event s74s)
            (s1f :same-event s74s)
            (s1t :same-entity s74v)
            (s78s :same-event s79d)
            (s79s :same-entity s77s)
            (s78g :same-entity s79g)
            (s21s :same-event s11s)
            (s11p :same-entity s21w)
            (s9s :same-event s4s)
            (s64h :same-entity s63h)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1g / game
        :name (s1n / name
            :op1 "《"
            :op2 "名"
            :op3 "侦探"
            :op4 "柯南"
            :op5 "&"
            :op6 "金田一"
            :op7 "少年"
            :op8 "之"
            :op9 "事件簿"
            :op10 "两"
            :op11 "大名"
            :op12 "侦探"
            :op13 "的"
            :op14 "相逢"
            :op15 "》"))
    :ARG2 (s1x / 游戏
        :quant 1
        :unit (s1x2 / 款)
        :ARG1-of (s1x3 / 开发-01
            :ARG0 (s1c2 / company
                :name (s1n3 / name
                    :op1 "南梦宫"
                    :op2 "万代"
                    :op3 "游戏"))
            :aspect performance)
        :ARG1-of (s1x4 / 发布-01
            :temporal (s1d2 / date-entity
                :year 2009
                :month 2
                :day 5)
            :place (s1c3 / country
                :name (s1n4 / name
                    :op1 "日本"))
            :aspect performance)
        :medium (s1p / product
            :name (s1n2 / name
                :op1 "任天堂"
                :op2 "DS")))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2x / 作为-02
    :ARG0 (s2a / and
        :op1 (s2i2 / individual-person
            :name (s2n / name
                :op1 "江户川"
                :op2 "柯南"))
        :op2 (s2i3 / individual-person
            :name (s2n2 / name
                :op1 "金田一")))
    :ARG1 (s2x2 / 主角)
    :ARG2 (s2x3 / 章节
        :mod (s2x4 / 每个)
        :part (s2x5 / 游戏
            :mod (s2x6 / 此)))
    :manner (s2x7 / 交替-01
        :ARG0 s2a
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x / 来到-01
    :ARG0 (s3x8 / 一行人
        :ARG2-of (s3i5 / include-91
            :ARG1 (s3a / and
                :op1 (s3i6 / individual-person
                    :name (s3n2 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s3i7 / individual-person
                    :name (s3n3 / name
                        :op1 "毛利"
                        :op2 "兰"))
                :op3 (s3i8 / individual-person
                    :name (s3n4 / name
                        :op1 "毛利"
                        :op2 "小五郎"))
                :op4 (s3i9 / individual-person
                    :name (s3n5 / name
                        :op1 "阿笠"
                        :op2 "博士"))
                :op5 (s3x9 / 等))
            :aspect state))
    :ARG1 (s3i2 / island
        :name (s3n / name
            :op1 "夕闇岛")
        :ARG1-of (s3i3 / identity-91
            :ARG2 (s3x3 / 胜地
                :place-of (s3x4 / 旅游-01
                    :aspect process))
            :aspect state))
    :purpose (s3x2 / 调查-01
        :ARG0 s3x8
        :ARG1 (s3x5 / 神隐
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3x6 / 现象
                    :mod (s3x7 / 不可思义))))
        :aspect performance)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4x / 遇上-01
        :ARG0 (s4p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4i5 / individual-person
            :name (s4n3 / name
                :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4x2 / 决定-01
        :ARG0 s4p
        :ARG1 (s4x3 / 协助-02
            :ARG0 s4p
            :ARG1 s4i5
            :ARG2 (s4x4 / 寻找-01
                :ARG1 (s4a / and
                    :op1 (s4i2 / individual-person
                        :name (s4n / name
                            :op1 "金田一"))
                    :op2 (s4i3 / individual-person
                        :name (s4n2 / name
                            :op1 "剑持勇")
                        :ARG1-of (s4i4 / identity-91
                            :ARG2 (s4x5 / 刑事)))
                    :ARG0-of (s4x6 / 神隐-00
                        :aspect performance))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 杀-01
        :ARG1 (s5i2 / individual-person
            :name (s5n / name
                :op1 "鸟羽"
                :op2 "美佐")
            :ARG1-of (s5h / have-rel-role-91
                :ARG2 (s5i5 / individual-person
                    :name (s5n2 / name
                        :op1 "金田一"))
                :ARG3 (s5x2 / 同学
                    :temporal (s5x3 / 中学))))
        :temporal (s5x4 / 期间
            :op1 (s5x5 / 寻找-01
                :ARG1 s5i5
                :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 发现-01
    :ARG0 (s6p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6x2 / 事件
        :quant (s6x4 / 很多)
        :ARG0-of (s6x5 / 奇怪-01
            :aspect state)
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6e / event
                :name (s6n / name
                    :op1 "另"
                    :op2 "一个"
                    :op3 "夕闇岛")
                :ARG1-of (s6x9 / 描述-01
                    :ARG0 (s6i3 / individual-person
                        :name (s6n2 / name
                            :op1 "金田一"))
                    :aspect state))
            :ARG2 (s6x6 / 惨剧
                :temporal (s6x10 / 前
                    :op1 (s6t / temporal-quantity
                        :quant 25
                        :unit (s6x11 / 年))))
            :ARG3 (s6x7 / 事件
                :ARG1-of (s6i4 / identity-91
                    :ARG2 (s6x12 / 自杀-01
                        :ARG0 (s6i5 / individual-person
                            :name (s6n3 / name
                                :op1 "一之濑"
                                :op2 "惠一"))
                        :aspect performance)))
            :ARG4 (s6x8 / 等)
            :aspect state))
    :temporal (s6x3 / 调查-01
        :ARG0 s6p
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 找出-01
        :ARG0 (s7i3 / individual-person
            :name (s7n / name
                :op1 "柯南"))
        :ARG1 (s7x2 / 真凶
            :ARG1-of (s7i4 / identity-91
                :ARG2 (s7i5 / individual-person
                    :name (s7n2 / name
                        :op1 "滨田"
                        :op2 "凉子"))
                :aspect state))
        :temporal (s7x3 / 最终)
        :mod (s7x4 / 成功)
        :aspect performance)
    :op2 (s7i2 / identity-91
        :ARG1 (s7x5 / 身份
            :possessor s7i4
            :ARG0-of (s7x6 / 真实-01
                :aspect state))
        :ARG2 (s7i6 / individual-person
            :name (s7n3 / name
                :op1 "一之濑"
                :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7i7 / individual-person
                    :name (s7n4 / name
                        :op1 "惠一"))
                :ARG3 (s7x7 / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8x / 来到-01
    :ARG0 (s8i2 / individual-person
        :name (s8n / name
            :op1 "金田一"))
    :ARG1 (s8i3 / island
        :name (s8n2 / name
            :op1 "夕闇岛"))
    :reason (s8x2 / 邀请-01
        :ARG0 (s8i4 / individual-person
            :name (s8n3 / name
                :op1 "鸟羽"
                :op2 "美佐"))
        :ARG1 s8i2
        :ARG2 (s8x3 / 来-01
            :ARG0 s8i2
            :ARG1 s8i3
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 发现-01
        :ARG0 (s9a / and
            :op1 (s9i2 / individual-person
                :name (s9n / name
                    :op1 "金田一"))
            :op2 (s9i3 / individual-person
                :name (s9n2 / name
                    :op1 "剑持"))
            :ARG0-of (s9x8 / 神隐-00
                :aspect performance))
        :ARG1 (s9h / have-location-91
            :ARG1 s9a
            :ARG2 (s9x2 / 岛屿
                :quant 1
                :unit (s9x3 / 个)
                :ARG0-of (s9x4 / 看似-01
                    :ARG1 (s9i4 / island
                        :name (s9n3 / name
                            :op1 "夕闇岛")
                        :temporal (s9x5 / 前
                            :op1 (s9t / temporal-quantity
                                :quant 25
                                :unit (s9x6 / 年)))
                        :ARG0-of (s9x7 / 即-02
                            :ARG2 (s9i6 / island
                                :name (s9n5 / name
                                    :op1 "另"
                                    :op2 "一个"
                                    :op3 "夕闇岛"))
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s9x9 / 却)))

# ::snt 10
# sentence level graph:
(s10x / 通信-00
    :ARG0 (s10p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG2 (s10i2 / individual-person
        :name (s10n / name
            :op1 "柯南"))
    :instrument (s10x4 / 徽章
        :mod (s10x5 / 通信-01
            :aspect process)
        :mod (s10x6 / 侦探)
        :ARG1-of (s10x7 / 捡回-01
            :ARG0 s10p
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11x / 杀-01
        :ARG1 (s11x3 / 男子
            :quant 1
            :unit (s11x4 / 名))
        :place (s11x5 / 图书馆)
        :temporal (s11x6 / 之后)
        :aspect performance)
    :op2 (s11x2 / 声称-01
        :ARG0 (s11x7 / 人
            :place (s11x8 / 岛上))
        :ARG1 (s11i2 / identity-91
            :ARG1 (s11x10 / 人
                :mod (s11x11 / 那)
                :unit (s11x12 / 个))
            :ARG2 (s11i3 / individual-person
                :name (s11n / name
                    :op1 "一之濑"
                    :op2 "惠一")
                :ARG1-of (s11i4 / identity-91
                    :ARG2 (s11x13 / 者
                        :ARG0-of (s11x14 / 掌权-01
                            :place (s11x15 / 岛上)
                            :aspect state))
                    :aspect state))
            :aspect state)
        :mod (s11x9 / 都)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12x / 发现-01
    :ARG0 (s12i2 / individual-person
        :name (s12n / name
            :op1 "金田一"))
    :ARG1 (s12i3 / identity-91
        :ARG1 (s12x2 / 真凶)
        :ARG2 (s12i4 / individual-person
            :ARG0-of (s12x3 / 声称-01
                :ARG1 (s12i5 / individual-person
                    :name (s12n2 / name
                        :op1 "鸟羽"
                        :op2 "美鹤")
                    :ARG1-of (s12i6 / identity-91
                        :ARG2 (s12x4 / 母亲
                            :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12i7 / individual-person
                                    :name (s12n3 / name
                                        :op1 "鸟羽"
                                        :op2 "美佐"))))
                        :aspect state))
                :aspect state))
        :aspect state)
    :manner (s12x5 / 调查-01
        :ARG0 s12i2
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13x / 带走-01
        :ARG0 (s13i2 / individual-person
            :name (s13n / name
                :op1 "日冲龙平")
            :ARG1-of (s13i4 / identity-91
                :ARG2 (s13x3 / 领袖
                    :mod (s13x4 / 矿工))
                :aspect state))
        :ARG1 (s13i3 / individual-person
            :name (s13n2 / name
                :op1 "美鹤"))
        :temporal (s13x2 / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 袭击-01
    :ARG1 (s14i2 / island
        :name (s14n / name
            :op1 "夕闇岛")
        :ARG1-of (s14x6 / 所在-01
            :ARG0 (s14i4 / individual-person
                :name (s14n3 / name
                    :op1 "柯南"))
            :aspect state))
    :instrument (s14x2 / 炸弹)
    :manner (s14x3 / 接连-01)
    :temporal (s14x5 / 破解-01
        :ARG0 (s14i3 / individual-person
            :name (s14n2 / name
                :op1 "金田一"))
        :ARG1 (s14x4 / 案件)
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15x / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15x2 / 轮船)
        :op2 (s15x3 / 餐厅
            :place (s15x5 / 海上))
        :op3 (s15x4 / 馆
            :topic (s15x7 / 数据
                :mod (s15x8 / 乡土))))
    :quant (s15x9 / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16x / 发现-01
    :ARG0 (s16i2 / individual-person
        :name (s16n / name
            :op1 "柯南"))
    :ARG1 (s16x2 / 矿坑
        :quant 1
        :unit (s16x3 / 个)
        :ARG1-of (s16x4 / 废弃-01
            :aspect state))
    :place (s16x5 / 下
        :op1 (s16x6 / 馆
            :topic (s16x7 / 资料
                :mod (s16x8 / 乡土))
            :ARG1-of (s16x9 / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 神隐-00
    :ARG0 (s17x2 / 团
        :part (s17x3 / 侦探
            :mod (s17x4 / 少年)))
    :temporal (s17x5 / 当晚)
    :temporal (s17x6 / 调查-01
        :ARG0 s17x2
        :ARG1 (s17x8 / 矿坑
            :ARG1-of (s17x9 / 废弃-01
                :aspect performance))
        :aspect activity)
    :mod (s17x7 / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "柯南"))
        :ARG1 (s18x4 / 尸体
            :possessor (s18a2 / and
                :op1 (s18i3 / individual-person
                    :name (s18n2 / name
                        :op1 "箍"
                        :op2 "山彻")
                    :ARG1-of (s18i5 / identity-91
                        :ARG2 (s18x5 / 记者
                            :ARG0-of (s18x6 / 调查-01
                                :ARG1 (s18x7 / 惨剧
                                    :temporal (s18x8 / 前
                                        :op1 (s18t / temporal-quantity
                                            :unit (s18x9 / 年)
                                            :quant 25)))
                                :aspect activity))))
                :op2 (s18i4 / individual-person
                    :name (s18n3 / name
                        :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91
                        :ARG2 s18i3
                        :ARG3 (s18x10 / 导师)))))
        :mod (s18x2 / 接连)
        :temporal (s18x3 / 之后)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18x11 / 附近
            :op1 s18x4)
        :ARG2 (s18x12 / 炸弹)
        :mod (s18x13 / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19x / 发现-01
    :ARG0 (s19i2 / individual-person
        :name (s19n / name
            :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19x4 / 事件
            :ARG1-of (s19i3 / identity-91
                :ARG2 (s19x6 / 袭击-01
                    :instrument (s19x7 / 炸弹)
                    :aspect performance)
                :aspect state))
        :ARG2 (s19x5 / 犯人
            :quant 2
            :unit (s19x8 / 个)
            :ARG1-of (s19i4 / identity-91
                :ARG2 (s19a / and
                    :op1 (s19x9 / 真凶)
                    :op2 (s19x10 / 者
                        :ARG0-of (s19x11 / 抄袭-01
                            :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19x2 / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20x / 找出-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "柯南"))
        :ARG1 (s20x4 / 者
            :ARG0-of (s20x5 / 抄袭-01
                :aspect performance)
            :ARG1-of (s20i3 / identity-91
                :ARG2 (s20i4 / individual-person
                    :name (s20n2 / name
                        :op1 "仓本"
                        :op2 "高史")
                    :ARG1-of (s20h2 / have-rel-role-91
                        :ARG2 (s20i7 / individual-person
                            :name (s20n3 / name
                                :op1 "木本"
                                :op2 "阳司")
                            :ARG1-of (s20x7 / 者
                                :ARG0-of (s20x8 / 掌权-01
                                    :aspect state
                                    :place (s20x9 / 上
                                        :op1 (s20x10 / 岛屿)))))
                        :ARG3 (s20x6 / 秘书)))
                :aspect state))
        :temporal (s20x3 / 最终)
        :aspect performance)
    :ARG2 (s20x2 / 掳走-01
        :ARG0 (s20x12 / 真凶
            :mod (s20x13 / 袭击-01
                :instrument (s20x14 / 炸弹)
                :aspect performance))
        :ARG1 s20i7
        :temporal (s20x11 / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 发现-01
        :ARG0 (s21i2 / individual-person
            :name (s21n / name
                :op1 "金田一"))
        :ARG1 (s21x3 / 女孩
            :ARG0-of (s21x4 / 失忆-00
                :reason (s21x5 / 目睹-01
                    :ARG0 s21x3
                    :ARG1 (s21x9 / 事件
                        :ARG1-of (s21i3 / identity-91
                            :ARG2 (s21x10 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect state)
                :aspect state)
            :quant 1
            :unit (s21x6 / 个))
        :place (s21x7 / 上
            :op1 (s21x8 / 海滩))
        :temporal (s21x11 / 后
            :op1 (s21x12 / 解决-01
                :ARG0 s21i2
                :ARG1 (s21x13 / 事件
                    :ARG1-of (s21i4 / identity-91
                        :ARG2 (s21x14 / 杀-01
                            :ARG1 (s21i5 / individual-person
                                :name (s21n2 / name
                                    :op1 "一之濑"
                                    :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op2 (s21x2 / 声称-01
        :ARG0 (s21x15 / 岛民)
        :ARG1 (s21i6 / identity-91
            :ARG1 (s21x16 / 者
                :ARG0-of (s21x17 / 死-01
                    :place (s21x18 / 事件
                        :mod (s21x19 / 该)
                        :ARG1-of (s21i7 / identity-91
                            :ARG2 (s21x20 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect performance))
            :ARG2 (s21x21 / 者
                :ARG0-of (s21x22 / 掌权-01
                    :aspect state)
                :mod (s21x23 / 另)
                :quant 1
                :unit (s21x24 / 个)
                :ARG1-of (s21i8 / identity-91
                    :ARG2 (s21i9 / individual-person
                        :name (s21n3 / name
                            :op1 "双叶"
                            :op2 "要"))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s21x25 / 都)))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22x / 找出-01
        :ARG0 (s22i2 / individual-person
            :name (s22n / name
                :op1 "金田一"))
        :ARG1 (s22i3 / individual-person
            :name (s22n2 / name
                :op1 "须永"
                :op2 "秀雄")
            :ARG1-of (s22i5 / identity-91
                :ARG2 (s22x6 / 真凶)
                :aspect state))
        :medium (s22x3 / 证词
            :ARG1 (s22i4 / implicit-predicate
                :ARG0 (s22x4 / 女孩
                    :ARG0-of (s22x5 / 失忆-00
                        :aspect state))))
        :aspect performance)
    :ARG2 (s22x2 / 逃走-01
        :ARG0 s22i3
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 参加-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "柯南"))
    :ARG1 (s23x2 / 宴会
        :ARG1-of (s23x3 / 举办-01
            :ARG0 (s23x4 / 者
                :ARG0-of (s23x5 / 掌权-01
                    :aspect state
                    :place (s23i3 / island
                        :name (s23n2 / name
                            :op1 "夕闇岛"))))
            :aspect performance))
    :purpose (s23x6 / 调查-01
        :ARG0 s23i2
        :ARG1 (s23x7 / 惨剧
            :temporal (s23x8 / 前
                :op1 (s23t / temporal-quantity
                    :quant 25
                    :unit (s23x9 / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 杀-01
    :ARG1 (s24a / and
        :op1 (s24i2 / individual-person
            :name (s24n / name
                :op1 "土田"
                :op2 "幸惠")
            :ARG1-of (s24h / have-rel-role-91
                :ARG2 (s24i4 / individual-person
                    :name (s24n3 / name
                        :op1 "土田"
                        :op2 "文子")
                    :ARG1-of (s24i5 / identity-91
                        :ARG2 (s24x4 / 者
                            :ARG0-of (s24x5 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x3 / 女儿)
                :aspect state))
        :op2 (s24i3 / individual-person
            :name (s24n2 / name
                :op1 "水川"
                :op2 "英二")
            :ARG1-of (s24h2 / have-rel-role-91
                :ARG2 (s24i6 / individual-person
                    :name (s24n4 / name
                        :op1 "水川"
                        :op2 "助吉")
                    :ARG1-of (s24i7 / identity-91
                        :ARG2 (s24x7 / 者
                            :ARG0-of (s24x8 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x6 / 儿子)
                :aspect state)))
    :place (s24x2 / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25x / 发现-01
        :ARG0 (s25i3 / individual-person
            :name (s25n / name
                :op1 "柯南"))
        :ARG1 (s25i4 / identity-91
            :ARG1 (s25x2 / 真凶)
            :ARG2 (s25i5 / individual-person
                :name (s25n2 / name
                    :op1 "土田"
                    :op2 "明美")
                :ARG1-of (s25h / have-rel-role-91
                    :ARG2 (s25i6 / individual-person
                        :name (s25n3 / name
                            :op1 "土田"
                            :op2 "文子"))
                    :ARG3 (s25x3 / 女儿)))
            :aspect state)
        :temporal (s25x4 / 最终)
        :aspect performance)
    :ARG2 (s25i2 / identity-91
        :ARG1 (s25x5 / 者
            :ARG0-of (s25x6 / 指使-01
                :ARG1 s25i5
                :aspect performance))
        :ARG2 (s25i7 / individual-person
            :name (s25n4 / name
                :op1 "浅见"
                :op2 "京太郎")
            :ARG1-of (s25i8 / identity-91
                :ARG2 (s25x8 / 真凶
                    :mod (s25x9 / 袭击-01
                        :instrument (s25x10 / 炸弹)
                        :aspect performance))
                :aspect state))
        :mod (s25x7 / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26x / 掳走-01
    :ARG0 (s26i2 / individual-person
        :name (s26n / name
            :op1 "浅见"
            :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26i3 / individual-person
            :name (s26n2 / name
                :op1 "土田"
                :op2 "文子"))
        :op2 (s26i4 / individual-person
            :name (s26n3 / name
                :op1 "水川"
                :op2 "助吉")))
    :temporal (s26x2 / 逃走-01
        :ARG0 s26i2
        :aspect activity)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27x / 带到-01
    :ARG0 (s27i2 / individual-person
        :name (s27n / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG1 (s27i3 / individual-person
        :name (s27n2 / name
            :op1 "金田一"))
    :ARG2 (s27x2 / 公馆
        :possessor (s27i4 / individual-person
            :name (s27n3 / name
                :op1 "三井"
                :op2 "镇长")))
    :temporal (s27x3 / 后
        :op1 (s27x4 / 侦破-01
            :ARG0 s27i3
            :ARG1 (s27x5 / 案件)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG2 (s28x / 包围-01
        :ARG0 (s28x2 / 矿工)
        :ARG1 (s28x3 / 公馆)
        :mod (s28x4 / 便)
        :temporal (s28x5 / 后
            :op1 (s28x6 / 进入-01
                :ARG0 (s28i2 / individual-person
                    :name (s28n / name
                        :op1 "金田一"))
                :ARG1 s28x3
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 发现-01
        :ARG0 (s29i2 / individual-person
            :name (s29n / name
                :op1 "金田一"))
        :ARG1 (s29x4 / 尸体
            :quant 1
            :unit (s29x5 / 具))
        :mod (s29x3 / 还)
        :aspect performance)
    :op2 (s29x2 / 声称-01
        :ARG0 (s29x6 / 人
            :ARG2-of (s29i6 / include-91
                :ARG1 (s29a / and
                    :op1 (s29i3 / individual-person
                        :name (s29n2 / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s29x7 / 等))))
        :ARG1 (s29i4 / identity-91
            :ARG1 (s29x8 / 者
                :ARG0-of (s29x9 / 死-01
                    :aspect performance))
            :ARG2 (s29i5 / individual-person
                :name (s29n3 / name
                    :op1 "三井"
                    :op2 "镇长")))
        :mod (s29x10 / 则)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30x / 发现-01
    :ARG0 (s30p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30i2 / individual-person
        :name (s30n / name
            :op1 "土田"
            :op2 "文子"))
    :mod (s30x2 / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 揭露-01
    :ARG0 (s31i2 / individual-person
        :name (s31n / name
            :op1 "金田一"))
    :ARG1 (s31i3 / identity-91
        :ARG1 (s31x3 / 真凶)
        :ARG2 (s31i4 / individual-person
            :name (s31n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :aspect state)
    :temporal (s31x2 / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32x / 困-01
        :ARG0 (s32i3 / individual-person
            :name (s32n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s32x4 / 人
            :ARG2-of (s32i5 / include-91
                :ARG1 (s32a / and
                    :op1 (s32i4 / individual-person
                        :name (s32n3 / name
                            :op1 "金田一"))
                    :op2 (s32x5 / 等))))
        :ARG2 (s32x6 / 中
            :op1 (s32x7 / 小屋
                :mod (s32x8 / 炸弹)))
        :aspect state
        :temporal (s32x9 / 随即))
    :op2 (s32x2 / 救出-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "鸟羽"
                :op2 "美鹤"))
        :ARG1 s32x4
        :mod (s32x3 / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 表明-01
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "鸟羽"
            :op2 "美鹤"))
    :ARG1 (s33i3 / identity-91
        :ARG1 s33i2
        :ARG2 (s33i4 / individual-person
            :name (s33n2 / name
                :op1 "鸟羽"
                :op2 "美悠")
            :ARG1-of (s33h / have-rel-role-91
                :ARG2 (s33i5 / individual-person
                    :name (s33n3 / name
                        :op1 "鸟羽"
                        :op2 "美佐"))
                :ARG3 (s33x3 / 姊姊)))
        :aspect state)
    :temporal (s33x2 / 之后)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34x2 / 游戏
        :mod (s34x4 / 此))
    :ARG2 (s34x3 / 结局
        :quant 2
        :unit (s34x5 / 个)
        :ARG1-of (s34i2 / identity-91
            :ARG2 (s34a / and
                :op1 (s34x6 / 结局
                    :topic (s34i3 / individual-person
                        :name (s34n / name
                            :op1 "柯南")))
                :op2 (s34x7 / 结局
                    :topic (s34i4 / individual-person
                        :name (s34n2 / name
                            :op1 "金田一"))))
            :mod (s34x8 / 分别-01)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 知道-01
    :ARG0 (s35i2 / individual-person
        :name (s35n / name
            :op1 "柯南"))
    :ARG1 (s35i3 / identity-91
        :ARG1 (s35i6 / island
            :name (s35n4 / name
                :op1 "另"
                :op2 "一个"
                :op3 "夕闇岛")
            :ARG1-of (s35x5 / 所谓-01
                :aspect state))
        :ARG2 (s35i5 / island
            :name (s35n3 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s35x2 / 结局
        :topic s35i2)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 来到-01
        :ARG0 (s36p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36i2 / island
            :name (s36n / name
                :op1 "日暮"
                :op2 "岛"))
        :reason (s36t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s36x2 / 破案-01
        :ARG0 (s36a2 / and
            :op1 s36p
            :op2 (s36i3 / individual-person
                :name (s36n2 / name
                    :op1 "金田一")))
        :manner (s36x3 / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37x / 杀掉-01
        :ARG1 (s37i2 / individual-person
            :name (s37n / name
                :op1 "熊田"
                :op2 "巡警"))
        :instrument (s37x2 / 炸弹)
        :temporal (s37x3 / 说出-01
            :ARG0 s37i2
            :ARG1 (s37x4 / 惨剧
                :temporal (s37x5 / 前
                    :op1 (s37t / temporal-quantity
                        :quant 25
                        :unit (s37x6 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38x / 发现-01
    :ARG0 (s38p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38x2 / 炸弹
        :quant (s38x6 / 大量))
    :mod (s38x3 / 还)
    :place (s38x4 / 矿坑
        :place (s38x5 / 地下))
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39x / 合作-01
        :ARG0 (s39x2 / 人
            :quant 2)
        :ARG1 (s39x3 / 侦破-01
            :ARG0 s39x2
            :ARG1 (s39x4 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s39x5 / 发现-01
        :ARG0 s39x2
        :ARG1 (s39i3 / identity-91
            :ARG1 (s39x6 / 真凶)
            :ARG2 (s39i4 / individual-person
                :name (s39n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39i2 / identity-91
        :ARG1 s39i4
        :ARG2 (s39i5 / individual-person
            :name (s39n2 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s39i6 / identity-91
                :ARG2 (s39x7 / 者
                    :ARG0-of (s39x8 / 掌权-01
                        :aspect state
                        :place (s39i7 / island
                            :name (s39n3 / name
                                :op1 "夕闇岛")))
                    :ARG1-of (s39h / have-degree-91
                        :ARG2 (s39x9 / 高)
                        :ARG3 (s39x10 / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40x / 击败-01
    :ARG0 (s40i2 / individual-person
        :name (s40n / name
            :op1 "柯南"))
    :ARG1 (s40i3 / individual-person
        :name (s40n2 / name
            :op1 "浅见"
            :op2 "京太郎"))
    :mod (s40x2 / 亦)
    :temporal (s40x3 / 之后)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41x / 知道-01
    :ARG0 (s41i2 / individual-person
        :name (s41n / name
            :op1 "金田一"))
    :ARG1 (s41i3 / identity-91
        :ARG1 (s41x3 / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41p / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41i4 / island
            :name (s41n2 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s41x2 / 结局
        :topic s41i2)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42x / 回到-01
        :ARG0 (s42p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42i2 / island
            :name (s42n / name
                :op1 "夕闇岛"))
        :reason (s42t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s42x2 / 破案-01
        :ARG0 (s42a2 / and
            :op1 s42p
            :op2 (s42i3 / individual-person
                :name (s42n2 / name
                    :op1 "柯南")))
        :manner (s42x3 / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43x / 杀掉-01
        :ARG1 (s43i2 / individual-person
            :name (s43n / name
                :op1 "熊田"
                :op2 "巡警"))
        :temporal (s43x2 / 说出-01
            :ARG0 s43i2
            :ARG1 (s43x3 / 惨剧
                :temporal (s43x4 / 前
                    :op1 (s43t / temporal-quantity
                        :quant 25
                        :unit (s43x5 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44x / 遇到-01
    :ARG0 (s44p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44i2 / individual-person
        :name (s44n / name
            :op1 "鸟羽"
            :op2 "美悠"))
    :mod (s44x2 / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 合作-01
        :ARG0 (s45x4 / 人
            :quant 2)
        :ARG1 (s45x2 / 侦破-01
            :ARG0 s45x4
            :ARG1 (s45x3 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s45x5 / 发现-01
        :ARG0 s45x4
        :ARG1 (s45i2 / identity-91
            :ARG1 (s45x6 / 真凶)
            :ARG2 (s45i3 / individual-person
                :name (s45n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45i4 / identity-91
        :ARG1 s45i3
        :ARG2 (s45i5 / individual-person
            :name (s45n3 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s45i6 / identity-91
                :ARG2 (s45x7 / 者
                    :ARG1-of (s45h / have-degree-91
                        :ARG2 (s45x9 / 高)
                        :ARG3 (s45x8 / 最))
                    :ARG0-of (s45x10 / 掌权-01
                        :aspect state
                        :place (s45i7 / island
                            :name (s45n2 / name
                                :op1 "夕闇岛"))))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46x / 带走-01
        :ARG0 (s46i2 / individual-person
            :name (s46n / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s46i3 / individual-person
            :name (s46n2 / name
                :op1 "日冲"
                :op2 "龙一"))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47x / 击败-01
    :ARG0 (s47i2 / individual-person
        :name (s47n / name
            :op1 "金田一"))
    :ARG1 (s47i3 / individual-person
        :name (s47n2 / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG0-of (s47x2 / 成功-01
        :aspect state)
    :temporal (s47x3 / 最终)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48x / 知道-01
    :ARG0 (s48x2 / 人
        :quant 2)
    :ARG1 (s48i2 / identity-91
        :ARG1 (s48x8 / 惨剧
            :temporal (s48x9 / 前
                :op1 (s48t / temporal-quantity
                    :quant 25
                    :unit (s48x10 / 年))))
        :ARG2 (s48c / consecutive
            :op1 (s48x7 / 找到-01
                :ARG1 (s48x11 / 金矿)
                :place (s48i3 / island
                    :name (s48n / name
                        :op1 "夕闇岛"))
                :aspect performance)
            :op2 (s48x5 / 杀掉-01
                :ARG0 (s48i4 / island
                    :name (s48n2 / name
                        :op1 "日暮"
                        :op2 "岛")
                    :ARG1-of (s48x16 / 领导-01
                        :ARG0 (s48i7 / individual-person
                            :name (s48n4 / name
                                :op1 "日冲"
                                :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48a2 / and
                    :op1 (s48x13 / 者
                        :ARG0-of (s48x15 / 掌权-01
                            :aspect state
                            :place s48i3))
                    :op2 (s48x14 / 居民
                        :ARG0-of (s48i6 / implicit-predicate
                            :ARG1 s48i3)))
                :quant (s48x12 / 全部)
                :aspect performance)
            :op3 (s48x4 / 抢-04
                :ARG0 s48i4
                :ARG1 s48x11
                :aspect performance)
            :op4 (s48x19 / 更改-01
                :ARG0 s48i4
                :ARG1 (s48x17 / 名称
                    :possessor s48n2)
                :aspect performance
                :end-state (s48i9 / island
                    :name (s48n5 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :temporal (s48x6 / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / identity-91
        :ARG1 (s49x2 / 人
            :ARG2-of (s49i8 / include-91
                :ARG1 (s49a2 / and
                    :op1 (s49i3 / individual-person
                        :name (s49n / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s49x3 / 等))))
        :ARG2 (s49x4 / 者
            :ARG0-of (s49x5 / 生还-01
                :aspect performance
                :place (s49i4 / island
                    :name (s49n2 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :op2 (s49x / 报复-01
        :ARG0 s49x2
        :ARG2 (s49x6 / 者
            :ARG0-of (s49x7 / 掌权-01
                :aspect state
                :place (s49i5 / island
                    :name (s49n3 / name
                        :op1 "日暮"
                        :op2 "岛")))
            :example (s49a3 / and
                :op1 (s49i6 / individual-person
                    :name (s49n4 / name
                        :op1 "日冲"
                        :op2 "龙一"))
                :op2 (s49x8 / 等)))
        :manner (s49x9 / 方式
            :ARG1-of (s49i7 / identity-91
                :ARG2 (s49x10 / 重现-01
                    :ARG1 (s49x11 / 惨剧
                        :temporal (s49x12 / 前
                            :op1 (s49t / temporal-quantity
                                :quant 25
                                :unit (s49x13 / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50h / have-reason-91
    :ARG1 (s50x / 发展-05
        :ARG0 (s50x9 / 主线
            :part (s50x8 / 故事
                :part s50x3))
        :manner (s50x10 / 形式
            :mod (s50x11 / 单线))
        :aspect performance)
    :ARG2 (s50x2 / 进行-04
        :ARG0 (s50x3 / 游戏
            :mod (s50x4 / 此))
        :manner (s50x5 / 形式
            :ARG1-of (s50i2 / identity-91
                :ARG2 (s50x6 / 小说
                    :mod (s50x7 / 视觉))
                :aspect state))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 进行-04
    :ARG0 (s51x2 / 游戏
        :quant (s51x3 / 大部分))
    :manner (s51x4 / 形式
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x5 / 侦查-01
                :aspect process)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x4 / 选择-01
        :ARG0 (s52x2 / 玩家)
        :ARG1 (s52x22 / 指令)
        :aspect performance
        :manner (s52x / 需要-02
            :ARG0 s52x2
            :ARG2 (s52x3 / 触-01
                :ARG0 s52x2
                :ARG1 (s52x5 / 荧幕)
                :manner (s52x6 / 轻)
                :aspect performance)
            :aspect state))
    :op2 (s52i2 / identity-91
        :ARG1 (s52x7 / 指令)
        :ARG2 (s52a3 / and
            :op1 (s52x8 / 指令
                :purpose (s52x9 / 对话-01
                    :aspect process))
            :op2 (s52x10 / 指令
                :purpose (s52x14 / 移动-01
                    :aspect process))
            :op3 (s52x11 / 指令
                :purpose (s52x15 / 调查-01
                    :aspect process))
            :op4 (s52x12 / 指令
                :purpose (s52x16 / 检查-01
                    :ARG1 (s52x18 / 词
                        :mod (s52x19 / 关键))
                    :aspect process))
            :op5 (s52x13 / 指令
                :mod (s52x17 / 特别)))
        :aspect state
        :mod (s52x21 / 分别))
    :topic (s52x20 / 侦查-01
        :aspect performance))

# ::snt 53
# sentence level graph:
(s53x / 让-02
    :ARG0 (s53x2 / 指令
        :purpose (s53x3 / 对话-01
            :aspect process))
    :ARG1 (s53x4 / 玩家)
    :ARG2 (s53a / and
        :op1 (s53x5 / 沟通-01
            :ARG0 s53x4
            :ARG1 (s53x7 / 角色
                :mod (s53x8 / 不同)
                :refer-number plural)
            :aspect performance)
        :op2 (s53x6 / 获取-01
            :ARG0 s53x4
            :ARG1 (s53a2 / and
                :op1 (s53x9 / 信息)
                :op2 (s53x10 / 意见)
                :mod (s53x12 / 一定))
            :aspect performance))
    :aspect state)

# ::snt 54
# sentence level graph:
(s54x / 让-02
    :ARG0 (s54x2 / 指令
        :purpose (s54x3 / 移动-01
            :aspect process))
    :ARG1 (s54x4 / 玩家)
    :ARG2 (s54x5 / 移动-01
        :ARG0 s54x4
        :goal (s54x6 / 地点
            :mod (s54x7 / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55x / 让-02
    :ARG0 (s55x2 / 指令
        :purpose (s55x5 / 调查-01
            :aspect process))
    :ARG1 (s55x3 / 玩家)
    :ARG2 (s55x4 / 调查-01
        :ARG0 s55x3
        :ARG1 (s55x6 / 事物
            :ARG0-of (s55x7 / 可疑-01
                :aspect state)
            :place (s55x8 / 地
                :ARG1-of (s55x9 / 所在-01
                    :ARG0 s55x3
                    :aspect state)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56x / 让-02
    :ARG0 (s56x2 / 指令
        :purpose (s56x5 / 检查-01
            :ARG1 (s56x6 / 词
                :mod (s56x7 / 关键))
            :aspect process))
    :ARG1 (s56x3 / 玩家)
    :ARG2 (s56x4 / 检查-01
        :ARG1 (s56x8 / 词
            :mod (s56x9 / 关键)
            :ARG1-of (s56x10 / 得-01
                :ARG0 s56x3
                :aspect performance)
            :ARG1-of (s56i2 / identity-91
                :ARG2 (s56a / and
                    :op1 (s56x11 / 证据)
                    :op2 (s56x12 / 证言)
                    :op3 (s56x13 / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i2 / identity-91
    :ARG1 (s57x / 指令
        :mod (s57x2 / 特别))
    :ARG2 (s57a / and
        :op1 (s57x3 / 指令
            :ARG0-of (s57x5 / 启动-01
                :ARG1 (s57x6 / 对决-01
                    :ARG0 (s57a2 / and
                        :op1 (s57x7 / 主角)
                        :op2 (s57x8 / 真凶))
                    :aspect performance)
                :aspect performance))
        :op2 (s57x4 / 使用-01
            :ARG1 (s57x9 / 徽章
                :purpose (s57x10 / 通信-00
                    :aspect process))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58x / 让-02
    :ARG0 (s58x2 / 系统
        :part (s58x3 / 词
            :mod (s58x4 / 关键))
        :ARG1-of (s58x5 / 使用-01
            :ARG0 (s58x6 / 游戏
                :mod (s58x7 / 此))
            :aspect state))
    :ARG1 (s58a / and
        :op1 (s58x8 / 结合-02
            :ARG0 (s58x12 / 玩家)
            :ARG1 (s58x9 / 词
                :mod (s58x10 / 关键)
                :mod (s58x11 / 相关))
            :ARG2 (s58x13 / 词
                :mod (s58x14 / 关键)
                :mod (s58x15 / 新)
                :quant 1
                :unit (s58x16 / 个))
            :aspect performance
            :modal-predicate s58x)
        :op2 (s58x18 / 检查-01
            :ARG0 s58x12
            :ARG1 (s58x19 / 词
                :mod (s58x20 / 关键)
                :ARG1-of (s58x22 / 得-01
                    :ARG0 s58x12
                    :aspect performance))
            :aspect performance))
    :aspect state)

# ::snt 59
# sentence level graph:
(s59x / 包含-01
    :ARG0 (s59x15 / 游戏
        :mod (s59x16 / 此))
    :ARG1 (s59x4 / 调查
        :ARG1-of (s59i2 / identity-91
            :ARG2 (s59a2 / and
                :op1 (s59x5 / 调查
                    :instrument (s59x6 / 俯视图))
                :op2 (s59x7 / 调查
                    :mod (s59x8 / 3d))
                :op3 (s59x9 / 调查
                    :instrument (s59x10 / 笔记)))
            :mod (s59x11 / 分别)
            :aspect state)
        :manner (s59x12 / 形式
            :unit (s59x13 / 种)
            :quant 3)
        :ARG0-of (s59x14 / 特殊-01
            :aspect state))
    :aspect state
    :mod (s59x3 / 还)
    :ARG1-of (s59s / subtract-91
        :ARG2 (s59t / thing
            :refer-number singular
            :refer-person 3rd)))

# ::snt 60
# sentence level graph:
(s60i2 / identity-91
    :ARG1 (s60x / 调查
        :instrument (s60x2 / 俯视图))
    :ARG2 (s60x3 / 调查-01
        :ARG1 (s60x5 / 地
            :ARG1-of (s60x6 / 所在-01
                :ARG0 (s60a / and
                    :op1 (s60x7 / 人
                        :ARG0-of (s60x9 / 不同-01
                            :aspect state))
                    :op2 (s60x8 / 物
                        :ARG0-of s60x9))
                :temporal (s60x10 / 发生-01
                    :ARG0 (s60x11 / 凶案)
                    :aspect performance)
                :aspect state))
        :instrument (s60x4 / 俯视图)
        :aspect endeavor)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i2 / identity-91
    :ARG1 (s61x / 调查
        :mod (s61x2 / 3d))
    :ARG2 (s61h / have-reason-91
        :ARG1 (s61x3 / 让-02
            :ARG1 (s61x8 / 检查-01
                :ARG0 (s61x9 / 玩家)
                :ARG1 (s61x10 / 部分
                    :mod (s61x11 / 每个)
                    :part (s61x12 / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61x4 / 显示-01
            :ARG1 (s61x7 / 证物)
            :manner (s61x5 / 形式
                :mod (s61x6 / 立体))
            :aspect performance))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i2 / identity-91
    :ARG1 (s62x / 调查
        :instrument (s62x2 / 笔记))
    :ARG2 (s62a / and
        :op1 (s62x3 / 检查-01
            :ARG1 (s62x5 / 物品)
            :aspect performance)
        :op2 (s62x4 / 填写-01
            :ARG1 (s62x6 / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63x / 进入-01
    :ARG0 (s63x2 / 游戏)
    :ARG1 (s63x3 / 阶段
        :temporal-of (s63x4 / 解决-01
            :aspect process))
    :temporal (s63x5 / 后
        :op1 (s63x6 / 使用-01
            :ARG0 (s63x7 / 玩家)
            :ARG1 (s63x8 / 指令
                :ARG0-of (s63x9 / 特别-01
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64x / 分为-01
    :ARG1 (s64x2 / 阶段
        :temporal-of (s64x4 / 解决-01
            :aspect process))
    :ARG2 (s64x3 / 部分
        :quant 2
        :ARG1-of (s64i2 / identity-91
            :ARG2 (s64a / and
                :op1 (s64x9 / 组织-01
                    :ARG1 (s64x10 / 概念图)
                    :aspect performance)
                :op2 (s64x6 / 对峙-01
                    :ARG0 (s64a2 / and
                        :op1 (s64i3 / implicit-argument)
                        :op2 (s64x5 / 犯人))
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65x / 需要-02
    :ARG0 (s65x2 / 玩家)
    :ARG1 (s65x3 / 放置-01
        :ARG1 (s65x6 / 词
            :mod (s65x7 / 关键)
            :mod (s65x8 / 不同))
        :place (s65x9 / 位置
            :mod (s65x10 / 不同)
            :part (s65x11 / 概念图))
        :aspect performance)
    :temporal (s65x4 / 组织-02
        :ARG0 s65x2
        :ARG1 (s65x5 / 概念图)
        :aspect performance)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66x / 需要-02
    :ARG0 (s66x2 / 玩家)
    :ARG2 (s66x3 / 出示-01
        :ARG0 s66x2
        :ARG1 (s66x6 / 证物
            :mod (s66x7 / 不同))
        :purpose (s66x8 / 反驳-01
            :ARG0 s66x2
            :ARG1 (s66x9 / 自辩
                :ARG1-of (s66i2 / implicit-argument))
            :aspect performance)
        :aspect performance)
    :topic (s66x4 / 对峙-01
        :ARG0 (s66a / and
            :op1 s66x2
            :op2 (s66x10 / 玩家))
        :aspect performance)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67x / 扣减-00
    :ARG1 (s67x2 / 生命条
        :possessor s67x4)
    :temporal (s67x3 / 出示-01
        :ARG0 (s67x4 / 玩家)
        :ARG1 (s67x5 / 关键词
            :mod (s67x6 / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68x / 结束-01
        :ARG1 (s68x2 / 游戏)
        :aspect performance)
    :ARG2 (s68x3 / 下跌-02
        :ARG0 (s68x4 / 生命条)
        :ARG1 (s68e / energy-quantity
            :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69x / 附设-01
    :ARG0 (s69x2 / 游戏
        :mod (s69x4 / 此))
    :ARG1 (s69x3 / 游戏
        :quant (s69x6 / 不少)
        :mod (s69x7 / 小)
        :ARG0-of (s69x8 / 包括-01
            :ARG1 (s69a / and
                :op1 (s69x9 / 游戏
                    :topic (s69x13 / 足球))
                :op2 (s69x10 / 游戏
                    :topic (s69x14 / 滑板))
                :op3 (s69x11 / 游戏
                    :topic (s69x15 / 拆除-01
                        :ARG1 (s69x16 / 炸弹
                            :mod (s69x17 / 定时))
                        :aspect process))
                :op4 (s69x12 / 游戏
                    :topic (s69x18 / 解除-01
                        :ARG1 (s69x19 / 锁)
                        :aspect process)))
            :aspect state))
    :mod (s69x5 / 亦)
    :aspect state)

# ::snt 70
# sentence level graph:
(s70i2 / identity-91
    :ARG1 (s70x / 游戏
        :topic (s70x3 / 足球))
    :ARG2 (s70x2 / 控制-01
        :ARG1 (s70i3 / individual-person
            :name (s70n / name
                :op1 "柯南")
            :ARG0-of (s70x4 / 踢-01
                :ARG1 (s70x5 / 足球)
                :goal (s70x6 / 上
                    :op1 (s70x7 / 标靶))
                :aspect performance))
        :purpose (s70x8 / 得分-00
            :ARG0 s70i3
            :aspect performance)
        :temporal (s70x9 / 内
            :op1 (s70x10 / 时间
                :mod (s70x11 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i2 / identity-91
    :ARG1 (s71x / 游戏
        :topic (s71x2 / 滑板))
    :ARG2 (s71x3 / 控制-01
        :ARG1 (s71i3 / individual-person
            :name (s71n / name
                :op1 "柯南")
            :ARG0-of (s71x4 / 避过-01
                :ARG1 (s71x6 / 障碍物)
                :aspect performance)
            :ARG0-of (s71x5 / 到达-01
                :ARG0 s71i3
                :ARG1 (s71x8 / 终点)
                :temporal (s71x7 / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i2 / identity-91
    :ARG1 (s72x6 / 游戏
        :topic (s72x7 / 拆除-01
            :ARG1 (s72x8 / 炸弹
                :mod (s72x9 / 定时))
            :aspect process))
    :ARG2 (s72x / 拆除-01
        :ARG1 (s72x2 / 炸弹)
        :temporal (s72x3 / 内
            :op1 (s72x4 / 时间
                :mod (s72x5 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i2 / identity-91
    :ARG1 (s73x / 游戏
        :topic (s73x2 / 解除-01
            :ARG1 (s73x3 / 锁)
            :aspect process))
    :ARG2 (s73x4 / 重组-01
        :ARG1 (s73x9 / 轨道)
        :cause-of (s73c / consecutive
            :op1 (s73x5 / 通过-02
                :ARG0 (s73x10 / 球)
                :ARG1 (s73x11 / 轨道)
                :aspect performance)
            :op2 (s73x6 / 到达-01
                :ARG0 s73x10
                :ARG1 (s73x12 / 终点)
                :aspect performance))
        :purpose (s73x7 / 解除-01
            :ARG1 (s73x8 / 锁)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74x / 宣布-01
        :ARG0 (s74c / company
            :name (s74n / name
                :op1 "NAMCO"
                :op2 "BANDAI"
                :op3 "Games"
                :op4 "Inc"
                :op5 "."))
        :ARG1 (s74i2 / identity-91
            :ARG1 (s74x7 / 游戏
                :mod (s74x8 / 此))
            :ARG2 (s74x9 / 游戏
                :topic (s74x10 / 解谜)
                :topic (s74x11 / 冒险)
                :quant 1
                :unit (s74x12 / 个)
                :medium (s74p / product
                    :name (s74n3 / name
                        :op1 "任天堂"
                        :op2 "DS")))
            :aspect state)
        :aspect performance
        :temporal (s74d / date-entity
            :year 2008
            :month 11
            :day 28))
    :op2 (s74x2 / 表示-01
        :ARG0 s74c
        :ARG1 (s74a2 / and
            :op1 (s74x13 / 发布-01
                :ARG1 (s74s / s74i2)
                :temporal (s74d2 / date-entity
                    :year 2009
                    :month 2
                    :day 5)
                :aspect performance)
            :op2 (s74i3 / identity-91
                :ARG1 (s74x14 / 价格
                    :possessor s74s)
                :ARG2 (s74m / monetary-quantity
                    :value 5040
                    :unit (s74x15 / 円)
                    :ARG2-of (s74i4 / include-91
                        :ARG1 (s74x16 / 税)))
                :aspect state))
        :aspect performance)
    :place (s74x3 / 招待会
        :unit (s74x4 / 个)
        :quant 1
        :mod (s74x5 / 新闻
            :mod (s74x6 / 游戏))))

# ::snt 75
# sentence level graph:
(s75i2 / identity-91
    :ARG1 (s75x / 游戏
        :mod (s75x3 / 此))
    :ARG2 (s75x2 / 游戏
        :place-of (s75x4 / 合作-01
            :ARG0 (s75a / and
                :op1 (s75i6 / individual-person
                    :name (s75n3 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s75i5 / individual-person
                    :name (s75n2 / name
                        :op1 "金田一"))
                :ARG1-of (s75i4 / identity-91
                    :ARG2 (s75x6 / 名侦探
                        :part (s75x7 / 界
                            :mod (s75x8 / 漫画
                                :mod (s75x9 / 推理-01
                                    :aspect process)))
                        :mod (s75x10 / 大)
                        :quant 2)
                    :aspect state))
            :aspect performance
            :ord (s75o / ordinal-entity
                :value 1)
            :place (s75x5 / 游戏
                :medium (s75p / product
                    :name (s75n / name
                        :op1 "NDS")))))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i2 / identity-91
    :ARG1 (s76x / 游戏
        :mod (s76x2 / 此))
    :ARG2 (s76x3 / 游戏
        :mod (s76x4 / 纪念-01
            :ARG1 (s76x5 / 周年
                :age 50
                :duration-of (s76b / before
                    :op1 (s76x6 / 创刊-01
                        :ARG0 (s76a / and
                            :op1 (s76m / magazine
                                :name (s76n / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Sunday"))
                            :op2 (s76m2 / magazine
                                :name (s76n2 / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Magazine")))
                        :aspect performance)))
            :aspect process))
    :aspect state
    :mod (s76x7 / 亦))

# ::snt 77
# sentence level graph:
(s77x / 不错-01
    :ARG0 (s77x2 / 销量
        :mod (s77x3 / 游戏
            :mod (s77x4 / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78x / 售出-01
        :ARG1 (s78x2 / 游戏
            :unit (s78x3 / 套)
            :quant 24470)
        :mod (s78x4 / 共)
        :temporal (s78x12 / 星期
            :quant 1
            :unit (s78x13 / 个)
            :duration-of (s78x14 / 后
                :op1 (s78x15 / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i2 / identity-91
        :ARG1 (s78x5 / 游戏
            :mod (s78x6 / 此))
        :ARG2 (s78x7 / 游戏
            :mod-of (s78x8 / 销量
                :ARG1-of (s78h2 / have-degree-91
                    :ARG2 (s78x9 / 高)
                    :ARG3 (s78o / ordinal-entity
                        :value 6))
                :temporal s78x12))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79x / 下降-02
        :ARG0 (s79x2 / 销量
            :mod (s79t / thing
                :refer-number singular
                :refer-person 3rd))
        :ARG1 (s79x3 / 游戏
            :quant 13753
            :unit (s79x4 / 套))
        :temporal (s79x6 / 星期
            :quant 1
            :unit (s79x7 / 个)
            :ARG1-of (s79x8 / 接着-01
                :aspect state))
        :aspect state)
    :op2 (s79x5 / 排行-01
        :ARG0 s79x2
        :ARG1 (s79o / ordinal-entity
            :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80x / 售出-01
        :ARG1 (s80x2 / 游戏
            :quant 19973
            :unit (s80x3 / 套))
        :mod (s80x4 / 共)
        :temporal (s80x8 / 星期
            :ord (s80o2 / ordinal-entity
                :value 2)
            :temporal (s80d / date-entity
                :year 2009
                :month 2))
        :aspect performance)
    :op2 (s80i2 / identity-91
        :ARG1 (s80x5 / 游戏
            :mod (s80x6 / 此))
        :ARG2 (s80x7 / 游戏
            :mod-of (s80x9 / 销量
                :ARG1-of (s80h / have-degree-91
                    :ARG2 (s80x10 / 高)
                    :ARG3 (s80o / ordinal-entity
                        :value 6))))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81x / 售出-01
    :ARG1 (s81x2 / 游戏
        :quant 73939
        :unit (s81x3 / 套))
    :place (s81c / country
        :name (s81n / name
            :op1 "日本"))
    :mod (s81x4 / 已)
    :temporal (s81x5 / 截至
        :op1 (s81d / date-entity
            :year 2009
            :month 12
            :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82x / 售出-01
    :ARG1 (s82x2 / 逾-01
        :ARG1 (s82x3 / 游戏
            :quant 80000
            :unit (s82x4 / 套))
        :aspect state)
    :place (s82c / country
        :name (s82n / name
            :op1 "日本"))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1d2 :overlap s1x4)
        (s1x4 :overlap s1i2)
        (s1x4 :before s1x3)
        (document-creation-time :before s1d2)
        (document-creation-time :overlap s2x)
        (s2x :overlap s2x7)
        (document-creation-time :before s3x)
        (s3x :overlap s3x2)
        (s3x :after s4x)
        (s4x :after s4x2)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x4)
        (s4x4 :before s4x6)
        (s4x4 :overlap s5x5)
        (s5x5 :contained s5x)
        (s3x2 :overlap s6x3)
        (s6x3 :contained s6x)
        (s6x :overlap s6x5)
        (s6x5 :overlap s6i2)
        (s6i2 :overlap s6x9)
        (s6i2 :before s6x12)
        (s6x :after s7x)
        (s7x :overlap s7i2)
        (s7i2 :overlap s7x6)
        (document-creation-time :before s8x)
        (s8x :before s8x2)
        (s8x :overlap s8x3)
        (s8x :after s9x)
        (s9x :overlap s9h)
        (s9h :overlap s9x4)
        (s9x4 :overlap s9x7)
        (s9x :overlap s9x8)
        (s9x :after s10x)
        (s10x :before s10x7)
        (s10x :after s11x)
        (s11x :after s11x2)
        (s11x2 :overlap s11i2)
        (s11x2 :after s12x)
        (s12x :overlap s12i3)
        (s12i3 :overlap s12x3)
        (s12x :before s12x5)
        (s12x :after s13x)
        (s12x :overlap s14x5)
        (s14x :overlap s14x5)
        (s14x :overlap s14x6)
        (s14x :after s15x)
        (s15x :after s16x)
        (s16x :after s16x4)
        (s16x :before s16x9)
        (s16x :after s17x)
        (s17x6 :contained s17x)
        (s17x6 :overlap s17x9)
        (s17x :after s18x)
        (s18x :overlap s18e)
        (s18x :before s18x6)
        (s18x :after s19x)
        (s19x :overlap s19e)
        (s19e :overlap s19i3)
        (s19i3 :before s19x6)
        (s19i3 :overlap s19i4)
        (s19i4 :before s19x11)
        (s19x :after s20x)
        (s20x :before s20x5)
        (s20x :overlap s20i3)
        (s20i3 :overlap s20x8)
        (s20x :after s20x2)
        (s20x2 :before s20x13)
        (s14x5 :overlap s21x12)
        (s21x :overlap s21x4)
        (s21x4 :overlap s21x5)
        (s21x5 :before s21x10)
        (s21x :before s21x12)
        (s21x :overlap s21x2)
        (s21x2 :before s21x17)
        (s21x17 :overlap s21x20)
        (s21x2 :overlap s21x22)
        (s21x2 :after s22x)
        (s22x :overlap s22i5)
        (s22x :overlap s22x5)
        (s22x :after s22x2)
        (document-creation-time :before s23x)
        (s23x :overlap s23x3)
        (s23x3 :overlap s23x5)
        (s23x :overlap s23x6)
        (s23x :after s24x)
        (s24x :overlap s24x5)
        (s24x :overlap s24x8)
        (s24x :after s25x)
        (s25x :overlap s25i4)
        (s25x :overlap s25i2)
        (s25i2 :before s25x6)
        (s25i2 :before s25x9)
        (s25x :after s26x)
        (s26x :overlap s26x2)
        (s22x :after s27x)
        (s27x :before s27x4)
        (s27x :after s28x)
        (s28x :before s28x6)
        (s28x6 :after s29x)
        (s29x :after s29x2)
        (s29x2 :before s29x9)
        (s29x :after s30x)
        (s30x :after s31x)
        (s31x :after s32x)
        (s32x :after s32x2)
        (s32x2 :after s33x)
        (document-creation-time :overlap s34e)
        (document-creation-time :before s35x)
        (s35x :overlap s35i3)
        (s35x :overlap s35x5)
        (s35x :after s36x)
        (s36x :after s36x2)
        (s36x :after s37x)
        (s37x :before s37x3)
        (s37x :after s38x)
        (s38x :overlap s39x)
        (s39x :overlap s39x3)
        (s39x :overlap s39x5)
        (s39x5 :overlap s39i3)
        (s39x5 :overlap s39i2)
        (s39x5 :overlap s39x8)
        (s39x5 :after s40x)
        (document-creation-time :before s41x)
        (s41x :overlap s41i3)
        (s41x :after s42x)
        (s42x :after s42x2)
        (s42x :after s43x)
        (s43x :before s43x2)
        (s43x :after s44x)
        (s44x :overlap s45x)
        (s45x :overlap s45x2)
        (s45x :overlap s45x5)
        (s45x5 :overlap s45i2)
        (s45x5 :overlap s45i4)
        (s45i4 :overlap s45x10)
        (s45x5 :after s46x)
        (s46x :after s47x)
        (s47x :overlap s47x2)
        (document-creation-time :before s48x)
        (s48x :before s48x7)
        (s48x7 :after s48x5)
        (s48x5 :overlap s48x16)
        (s48x5 :overlap s48x15)
        (s48x5 :after s48x4)
        (s48x4 :after s48x19)
        (document-creation-time :before s49x5)
        (s49x5 :after s49x)
        (s49x :overlap s49x7)
        (s49x :overlap s49x10)
        (document-creation-time :overlap s50x)
        (s50x :overlap s50x2)
        (s50x2 :overlap s51x)
        (document-creation-time :overlap s52x)
        (s52x :overlap s52x3)
        (s52x :overlap s52x4)
        (s52x :overlap s52x20)
        (document-creation-time :overlap s53x)
        (s53x :overlap s53x5)
        (s53x :overlap s53x6)
        (document-creation-time :overlap s54x)
        (s54x :overlap s54x5)
        (document-creation-time :overlap s55x)
        (s55x :overlap s55x4)
        (s55x4 :overlap s55x7)
        (s55x4 :overlap s55x9)
        (document-creation-time :overlap s56x)
        (s56x :overlap s56x4)
        (s56x4 :before s56x10)
        (s57i2 :overlap s57x5)
        (s57x5 :overlap s57x7)
        (s57i2 :overlap s57x4)
        (s57x4 :overlap s57x10)
        (document-creation-time :overlap s57i2)
        (document-creation-time :overlap s58x)
        (s58x :overlap s58x5)
        (s58x :overlap s58x8)
        (s58x18 :before s58x22)
        (document-creation-time :overlap s59x)
        (s59x :overlap s59x14)
        (document-creation-time :overlap s60x3)
        (s60x3 :overlap s60x6)
        (s60x6 :overlap s60x9)
        (s60x3 :before s60x10)
        (document-creation-time :overlap s61x3)
        (s61x8 :overlap s61x4)
        (document-creation-time :overlap s62x3)
        (s62x3 :overlap s62x4)
        (document-creation-time :overlap s63x)
        (s63x :before s63x6)
        (s63x6 :overlap s63x9)
        (document-creation-time :overlap s64x)
        (s64x :overlap s64x9)
        (s64x :overlap s64x6)
        (document-creation-time :overlap s65x)
        (s65x :overlap s65x3)
        (s65x :overlap s65x4)
        (document-creation-time :overlap s66x)
        (s66x :overlap s66x3)
        (s66x3 :overlap s66x8)
        (s66x :overlap s66x4)
        (document-creation-time :overlap s67x)
        (s67x :before s67x3)
        (document-creation-time :overlap s68x3)
        (s68x :before s68x3)
        (document-creation-time :overlap s69x)
        (s69x :overlap s69x8)
        (document-creation-time :overlap s70i2)
        (s70i2 :overlap s70x4)
        (s70x4 :after s70x8)
        (document-creation-time :overlap s71i2)
        (s71i2 :overlap s71x3)
        (s71x3 :overlap s71x4)
        (s71x4 :overlap s71x5)
        (document-creation-time :overlap s72i2)
        (s72i2 :overlap s72x)
        (document-creation-time :overlap s73i2)
        (s73i2 :overlap s73x4)
        (s73x4 :overlap s73x5)
        (s73x4 :overlap s73x6)
        (s73x4 :after s73x7)
        (s74d :overlap s74x)
        (s74x2 :overlap s74x)
        (s74d2 :overlap s74x13)
        (s74x13 :overlap s74i3)
        (document-creation-time :before s74d)
        (document-creation-time :before s74d2)
        (document-creation-time :overlap s75i2)
        (s75i2 :overlap s75x4)
        (document-creation-time :overlap s76i2)
        (s76i2 :overlap s76x4)
        (s76x4 :before s76x6)
        (document-creation-time :overlap s77x)
        (s74x13 :after s78x)
        (s78x :before s78x15)
        (s78x :overlap s78i2)
        (s79x :before s78x15)
        (s79x :overlap s79x8)
        (s79x :overlap s79x5)
        (s80x8 :overlap s80x)
        (s80x :overlap s80i2)
        (s81x :overlap s81x5))
    :modal ((root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (s3x8 :full-affirmative s3x)
        (s3x :unspecified s3x2)
        (author :full-affirmative s3x8)
        (root :modal author)
        (author :full-affirmative s4p)
        (author :full-affirmative s4p)
        (s4p :full-affirmative s4x3)
        (s4x3 :unspecified s4x4)
        (s4p :full-affirmative s4x2)
        (s4x2 :unspecified s4x3)
        (author :full-affirmative s4p)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9h)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x8)
        (root :modal author)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11i4)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12i6)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x)
        (root :modal author)
        (author :full-affirmative s13i4)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x9)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18e)
        (root :modal author)
        (author :full-affirmative s19x6)
        (author :full-affirmative s19i3)
        (author :full-affirmative s19x11)
        (author :full-affirmative s19i4)
        (author :full-affirmative s19x)
        (author :full-affirmative s19e)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x8)
        (author :full-affirmative s20i3)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x13)
        (author :full-affirmative s20x2)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21i3)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x14)
        (author :full-affirmative s21i4)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x20)
        (author :full-affirmative s21i7)
        (author :full-affirmative s21x17)
        (author :full-affirmative s21x22)
        (author :full-affirmative s21i8)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22i5)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i5)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24i7)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25i4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x6)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25i8)
        (author :full-affirmative s25i2)
        (root :modal author)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x2)
        (root :modal author)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31i3)
        (author :full-affirmative s31x)
        (root :modal author)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34i2)
        (author :full-affirmative s34e)
        (root :modal author)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35i3)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x2)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x)
        (root :modal author)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39x)
        (author :full-affirmative s39i3)
        (author :full-affirmative s39x5)
        (author :full-affirmative s39x8)
        (author :full-affirmative s39i6)
        (author :full-affirmative s39i2)
        (root :modal author)
        (author :full-affirmative s40x)
        (root :modal author)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x)
        (author :full-affirmative s42x2)
        (root :modal author)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (root :modal author)
        (author :full-affirmative s44x)
        (root :modal author)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x)
        (author :full-affirmative s45i2)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45i6)
        (author :full-affirmative s45i4)
        (root :modal author)
        (author :full-affirmative s46x)
        (root :modal author)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x16)
        (author :full-affirmative s48x15)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x19)
        (author :full-affirmative s48i2)
        (author :full-affirmative s48x)
        (root :modal author)
        (author :full-affirmative s49x5)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x10)
        (author :full-affirmative s49i7)
        (author :full-affirmative s49x)
        (root :modal author)
        (author :full-affirmative s50x)
        (author :full-affirmative s50i2)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x)
        (root :modal author)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x3)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x4)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (root :modal author)
        (author :full-affirmative s53x2)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x5)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x6)
        (author :neutral-affirmative s53x2)
        (root :modal author)
        (author :full-affirmative s54x2)
        (s54x2 :full-affirmative s54x)
        (s54x :unspecified s54x5)
        (author :neutral-affirmative s54x2)
        (root :modal author)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (s55x2 :full-affirmative s55x)
        (s55x :unspecified s55x4)
        (author :neutral-affirmative s55x2)
        (root :modal author)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (s56x2 :full-affirmative s56x)
        (s56x :unspecified s56x4)
        (author :neutral-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57a2)
        (s57a2 :full-affirmative s57x5)
        (s57x5 :unspecified s57x6)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (root :modal author)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58x2)
        (author :neutral-affirmative s58x2)
        (s58x2 :full-affirmative s58x)
        (s58x :unspecified s58x8)
        (author :neutral-affirmative s58x2)
        (root :modal author)
        (author :full-affirmative s59i2)
        (author :full-affirmative s59x12)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x14)
        (root :modal author)
        (author :full-affirmative s60x9)
        (author :full-affirmative s60x10)
        (author :full-affirmative s60x6)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60i2)
        (root :modal author)
        (s61x9 :full-affirmative s61x3)
        (s61x3 :unspecified s61x8)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (root :modal author)
        (author :full-affirmative s62x3)
        (author :full-affirmative s62x4)
        (author :full-affirmative s62i2)
        (root :modal author)
        (author :full-affirmative s63x4)
        (author :full-affirmative s63x9)
        (author :full-affirmative s63x6)
        (author :full-affirmative s63x)
        (root :modal author)
        (author :full-affirmative s64x4)
        (author :full-affirmative s64x9)
        (author :full-affirmative s64x6)
        (author :full-affirmative s64i2)
        (author :full-affirmative s64x)
        (root :modal author)
        (s65x2 :full-affirmative s65x)
        (s65x :unspecified s65x3)
        (author :full-affirmative s65x2)
        (author :full-affirmative s65x2)
        (root :modal author)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x8)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x3)
        (author :full-affirmative s66x2)
        (author :full-affirmative s66x2)
        (root :modal author)
        (author :full-affirmative s67x3)
        (author :full-affirmative s67x)
        (root :modal author)
        (s68x4 :full-affirmative s68h)
        (s68h :unspecified s68x)
        (author :full-affirmative s68x4)
        (root :modal author)
        (author :full-affirmative s69x15)
        (author :full-affirmative s69x18)
        (author :full-affirmative s69x8)
        (author :full-affirmative s69x)
        (root :modal author)
        (s70i3 :full-affirmative s70x2)
        (s70x2 :unspecified s70x4)
        (s70i3 :full-affirmative s70x4)
        (s70x4 :unspecified s70x8)
        (author :full-affirmative s70i3)
        (author :full-affirmative s70i3)
        (root :modal author)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x4)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x5)
        (author :full-affirmative s71i3)
        (author :full-affirmative s71i3)
        (root :modal author)
        (author :full-affirmative s72x7)
        (author :full-affirmative s72x)
        (author :full-affirmative s72i2)
        (root :modal author)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (s73x10 :full-affirmative s73x4)
        (s73x4 :unspecified s73x7)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (root :modal author)
        (author :full-affirmative s74i2)
        (author :full-affirmative s74x)
        (author :full-affirmative s74x13)
        (author :full-affirmative s74i3)
        (author :full-affirmative s74x2)
        (root :modal author)
        (author :full-affirmative s75x9)
        (author :full-affirmative s75i6)
        (author :full-affirmative s75x4)
        (author :full-affirmative s75i2)
        (root :modal author)
        (author :full-affirmative s76x6)
        (author :full-affirmative s76x4)
        (author :full-affirmative s76i2)
        (root :modal author)
        (author :full-affirmative s77x)
        (root :modal author)
        (author :full-affirmative s78x15)
        (author :full-affirmative s78x)
        (author :full-affirmative s78i2)
        (root :modal author)
        (author :full-affirmative s79x8)
        (author :full-affirmative s79x)
        (author :full-affirmative s79x5)
        (root :modal author)
        (author :full-affirmative s80x)
        (author :full-affirmative s80i2)
        (root :modal author)
        (author :full-affirmative s81x)
        (root :modal author)
        (author :full-affirmative s82x2)
        (author :full-affirmative s82x))
    :coref ((s1g :same-entity s2x5)
        (s2i2 :same-entity s3i6)
        (s3x8 :same-entity s4p)
        (s2i3 :same-entity s4i2)
        (s4i2 :same-entity s5i5)
        (s4x4 :same-event s5x5)
        (s5i5 :same-entity s6i3)
        (s4p :same-entity s6p)
        (s3x2 :same-event s6x3)
        (s3i6 :same-entity s7i3)
        (s6i5 :same-entity s7i7)
        (s6i3 :same-entity s8i2)
        (s3i2 :same-entity s8i3)
        (s5i2 :same-entity s8i4)
        (s8x :same-event s8x3)
        (s8i2 :same-entity s9i2)
        (s8i3 :same-entity s9i4)
        (s4i3 :same-entity s9i3)
        (s9a :same-entity s10p)
        (s7i3 :same-entity s10i2)
        (s7i7 :same-entity s11i3)
        (s9i2 :same-entity s12i2)
        (s8i4 :same-entity s12i7)
        (s12i5 :same-entity s13i3)
        (s9i6 :same-entity s14i2)
        (s10i2 :same-entity s14i4)
        (s12i2 :same-entity s14i3)
        (s14i4 :same-entity s16i2)
        (s16x2 :same-entity s17x8)
        (s16i2 :same-entity s18i2)
        (s18i2 :same-entity s19i2)
        (s14x :same-event s19x6)
        (s19i2 :same-entity s20i2)
        (s19x10 :same-entity s20x4)
        (s19x9 :same-entity s20x12)
        (s14i3 :same-entity s21i2)
        (s11i3 :same-entity s21i5)
        (s14x5 :same-event s21x12)
        (s21x3 :same-entity s22x4)
        (s21i2 :same-entity s22i2)
        (s20i2 :same-entity s23i2)
        (s14i2 :same-entity s23i3)
        (s18x7 :same-event s23x7)
        (s23i2 :same-entity s25i3)
        (s24i4 :same-entity s25i6)
        (s25i7 :same-entity s26i2)
        (s25i6 :same-entity s26i3)
        (s24i6 :same-entity s26i4)
        (s22i2 :same-entity s27i3)
        (s13i2 :same-entity s27i2)
        (s22x :same-event s27x4)
        (s27i3 :same-entity s28i2)
        (s27x2 :same-entity s28x3)
        (s28i2 :same-entity s29i2)
        (s27i2 :same-entity s29i3)
        (s27i4 :same-entity s29i5)
        (s30p :subset-of s29x6)
        (s30p :subset-of s29i2)
        (s26i3 :same-entity s30i2)
        (s29i2 :same-entity s31i2)
        (s29i3 :same-entity s31i4)
        (s31i4 :same-entity s32i3)
        (s31i2 :same-entity s32i4)
        (s13i3 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s12i7 :same-entity s33i5)
        (s2x5 :same-entity s34x2)
        (s25i3 :same-entity s34i3)
        (s32i4 :same-entity s34i4)
        (s34x6 :same-entity s35x2)
        (s34i3 :same-entity s35i2)
        (s9i6 :same-entity s35i6)
        (s36p :subset-of s35i2)
        (s35i5 :same-entity s36i2)
        (s35x :same-event s36t)
        (s34i4 :same-entity s36i3)
        (s23x7 :same-entity s37x4)
        (s36p :same-entity s38p)
        (s39x2 :subset-of s36i3)
        (s39x2 :subset-of s35i2)
        (s32i3 :same-entity s39i5)
        (s35i2 :same-entity s40i2)
        (s26i2 :same-entity s40i3)
        (s36i3 :same-entity s41i2)
        (s34x7 :same-entity s41x2)
        (s36i2 :same-entity s41i4)
        (s41p :subset-of s41i2)
        (s41p :same-entity s42p)
        (s40i2 :same-entity s42i3)
        (s41x :same-event s42t)
        (s37i2 :same-entity s43i2)
        (s37x4 :same-event s43x3)
        (s42p :same-entity s44p)
        (s33i4 :same-entity s44i2)
        (s45x4 :subset-of s42i3)
        (s45x4 :subset-of s41i2)
        (s39i4 :same-entity s45i3)
        (s39i5 :same-entity s45i5)
        (s42i2 :same-entity s45i7)
        (s45i5 :same-entity s46i3)
        (s32i3 :same-entity s46i2)
        (s41i2 :same-entity s47i2)
        (s46i2 :same-entity s47i3)
        (s45x4 :same-entity s48x2)
        (s43x3 :same-event s48x8)
        (s45i7 :same-entity s48i3)
        (s36i2 :same-entity s48i4)
        (s46i3 :same-entity s48i7)
        (s47i3 :same-entity s49i3)
        (s48i3 :same-entity s49i4)
        (s48i7 :same-entity s49i6)
        (s48i4 :same-entity s49i5)
        (s48x8 :same-event s49x11)
        (s34x2 :same-entity s50x3)
        (s52x8 :same-entity s53x2)
        (s52x10 :same-entity s54x2)
        (s52x11 :same-entity s55x2)
        (s52x12 :same-entity s56x2)
        (s52x13 :same-entity s57x)
        (s50x3 :same-entity s58x6)
        (s58x6 :same-entity s59x15)
        (s58x2 :same-entity s59t)
        (s59x5 :same-entity s60x)
        (s59x7 :same-entity s61x)
        (s59x9 :same-entity s62x)
        (s57x :same-entity s63x8)
        (s63x3 :same-entity s64x2)
        (s64x9 :same-event s65x4)
        (s64x6 :same-event s66x4)
        (s59x15 :same-entity s69x2)
        (s69x9 :same-entity s70x)
        (s42i3 :same-entity s70i3)
        (s69x10 :same-entity s71x)
        (s70i3 :same-entity s71i3)
        (s69x11 :same-entity s72x6)
        (s69x12 :same-entity s73x)
        (s69x2 :same-entity s74x7)
        (s74x7 :same-entity s75x)
        (s71i3 :same-entity s75i4)
        (s47i2 :same-entity s75i5)
        (s75x :same-entity s76x)
        (s76x :same-entity s77x3)
        (s74x13 :same-event s78x15)
        (s76x :same-entity s78x5)
        (s78x5 :same-entity s79t)
        (s78x5 :same-entity s80x5)
        (s1c3 :same-entity s81c)
        (s81c :same-entity s82c)))

### Differences between run 1 and the gold

Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: name :op1 "金田一"; 作为-02 :ARG2 章节; 交替-01 :aspect performance
  you have, the gold does not: name :op1 "金田一一"; 交替-01 :aspect habitual; 作为-02 :temporal 章节
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: include-91 :ARG2 一行人; include-91; include-91 :ARG1 and; include-91 :aspect state; identity-91 :ARG2 胜地; 胜地; 旅游-01 :place 胜地; 旅游-01; 旅游-01 :aspect process; identity-91 :aspect state; 调查-01 :ARG1 神隐; identity-91 :ARG1 神隐; identity-91 :ARG2 现象; 现象 :mod 不可思义 ... (3 more)
  you have, the gold does not: 一行人 :example and; identity-91 :ARG2 旅游胜地; 旅游胜地; 调查-01 :ARG1 现象; 现象 :mod 思义; 思义; 思义 :mod 不可; 不可; identity-91 :ARG1 现象; identity-91 :ARG2 神隐; 调查-01 :aspect process; 来到-01 :aspect performance
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: name :op1 "金田一"; 神隐-00 :ARG0 and; 协助-02 :aspect process
  you have, the gold does not: 寻找-01 :ARG0 individual-person; name :op1 "金田一一"; 神隐-00 :ARG1 and; 协助-02 :aspect endeavor
Sentence 5 (可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。)
  the gold has, you do not: but-91 :ARG1 杀-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 同学; 同学 :temporal 中学; 杀-01 :temporal 期间; 期间; 期间 :op1 寻找-01
  you have, the gold does not: but-91 :ARG2 杀-01; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 同学; 同学 :mod 中学; have-rel-role-92 :aspect state; 杀-01 :temporal 寻找-01; 寻找-01 :ARG0 implicit-argument; implicit-argument
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; include-91 :ARG3 事件; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 自杀-01; include-91 :ARG4 等; include-91 :aspect state ... (1 more)
  you have, the gold does not: 包括-01 :ARG0 事件; 包括-01; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name; 描述-01 :ARG1 island; 描述-01 :aspect performance; and :op2 惨剧; and :op3 事件; 事件 :topic 自杀-01; and :op4 等; 包括-01 :aspect state ... (1 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 找出-01 :ARG1 真凶; identity-91 :ARG1 真凶; 找出-01 :mod 成功; 成功; 身份 :possessor identity-91; 真实-01 :ARG0 身份; 真实-01; 真实-01 :aspect state; identity-91 :ARG2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 女儿; identity-91 :aspect state
  you have, the gold does not: 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; 成功-01 :ARG0 找出-01; 成功-01; 成功-01 :aspect state; 身份 :mod 真实; 真实; 身份 :possessor individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿; have-rel-role-92 :aspect state
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 来到-01 :reason 邀请-01; 邀请-01 :ARG2 来-01; 来-01; 来-01 :ARG0 individual-person; 来-01 :ARG1 island; 来-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: identity-91; identity-91 :ARG1 原因; 原因; 来到-01 :reason 原因; 来到-01 :aspect performance; identity-91 :ARG2 邀请-01; identity-91 :aspect state
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: but-91 :ARG1 发现-01; 神隐-00 :ARG0 and; 即-02 :ARG0 island; 即-02; 即-02 :ARG2 island; 即-02 :aspect state; 发现-01 :aspect state; 发现-01 :mod 却; 却
  you have, the gold does not: but-91 :ARG2 发现-01; 神隐-00 :ARG1 and; identity-91 :ARG1 岛屿; identity-91; identity-91 :ARG2 island; 发现-01 :aspect performance
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-01 :aspect process; 捡回-01 :ARG0 person; 通信-00 :aspect performance
  you have, the gold does not: 通信-01 :aspect state; 通信-00 :aspect activity
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: consecutive; consecutive :op1 杀-01; 杀-01 :temporal 之后; 之后; consecutive :op2 声称-01; 人 :place 岛上; 人 :mod 那; 那; 人 :unit 个; 个; identity-91 :aspect state; 声称-01 :mod 都; 都; 声称-01 :aspect state
  you have, the gold does not: and; and :op1 杀-01; and :op2 声称-01; 人 :mod 岛上; 人 :mod 那个; 那个; 声称-01 :aspect performance
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 母亲; have-rel-role-91 :ARG3 母亲; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :aspect state; 调查-01 :aspect performance
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 母亲; have-rel-role-92 :aspect state; 调查-01 :aspect activity
Sentence 13 (但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。)
  the gold has, you do not: but-91 :ARG1 带走-01; name :op1 "日冲龙平"; identity-91 :aspect state; 带走-01 :temporal 随即; 随即
  you have, the gold does not: but-91 :ARG2 带走-01; name :op1 "日冲"; name :op2 "龙平"
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; 破解-01 :ARG1 案件; 破解-01 :aspect activity
  you have, the gold does not: 袭击-01 :manner 接连; 接连; 袭击-01 :temporal 解破-01; 解破-01; 解破-01 :ARG0 individual-person; 解破-01 :ARG1 案件; 解破-01 :aspect activity
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 餐厅 :place 海上; 馆 :topic 数据; 数据 :mod 乡土; 炸毁-01 :quant 均; 均
  you have, the gold does not: 餐厅 :mod 海上; 馆 :mod 乡土; 馆 :mod 数据
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 下 :op1 馆; 馆; 馆 :topic 资料; 资料; 资料 :mod 乡土; 炸毁-01 :ARG1 馆
  you have, the gold does not: 下 :op1 资料馆; 资料馆; 资料馆 :mod 乡土; 炸毁-01 :ARG1 资料馆
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 调查-01 :ARG0 团; 废弃-01 :aspect performance; 神隐-00 :mod 亦; 亦
  you have, the gold does not: 神隐-00 :ARG1 侦探团; 侦探团; 侦探团 :mod 少年; 调查-01 :ARG0 侦探团; 废弃-01 :aspect state
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 导师; 发现-01 :mod 接连; 发现-01 :temporal 之后; 之后; exist-91 :mod 均; 均
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 导师; have-rel-role-92 :aspect state; 发现-01 :manner 接连
Sentence 19 (柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。)
  the gold has, you do not: identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; identity-91 :aspect state; identity-91; identity-91 :aspect state; 发现-01 :mod 更; 更
  you have, the gold does not: 事件 :topic 袭击-01; 发现-01 :mode expressive
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: but-91 :ARG1 找出-01; 找出-01 :ARG1 者; identity-91 :ARG1 者; identity-91 :ARG2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; 者 :ARG1 individual-person; 掌权-01 :place 上; 上; 上 :op1 岛屿; have-rel-role-91 :ARG3 秘书; identity-91 :aspect state; 掳走-01 :temporal 随即 ... (1 more)
  you have, the gold does not: and; and :op1 找出-01; 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 者; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 掌权-01 :place 岛屿; have-rel-role-92 :ARG3 秘书; have-rel-role-92 :aspect state ... (1 more)
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: identity-91 :ARG1 事件; identity-91 :ARG2 杀人-01; 杀人-01; 杀人-01 :aspect performance; 目睹-01 :aspect state; identity-91 :ARG1 事件; identity-91 :ARG2 杀-01; identity-91 :aspect state; identity-91; 死-01 :place 事件; 事件; 事件 :mod 该; 该; identity-91 :ARG1 事件 ... (13 more)
  you have, the gold does not: 事件 :topic 杀-01; 目睹-01 :aspect performance; 事件 :topic 杀-01; 杀-01; 杀-01 :aspect performance; 死-01 :aspect state; 者 :place 事件; identity-91 :ARG1 individual-person; 声称-01 :aspect performance
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: but-91 :ARG1 找出-01; identity-91 :aspect state; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩
  you have, the gold does not: and; and :op1 找出-01; 证词 :possessor 女孩; and :op2 but-91
Sentence 23 (柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。)
  the gold has, you do not: 调查-01 :aspect activity
  you have, the gold does not: 调查-01 :aspect process
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: 杀-01 :ARG1 and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :aspect state; have-rel-role-91 :ARG3 女儿; have-rel-role-91 :aspect state; and :op2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :aspect state; have-rel-role-91 :ARG3 儿子 ... (1 more)
  you have, the gold does not: and :op1 杀-01; 杀-01 :ARG1 individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿; have-rel-role-92 :aspect state; and :op2 杀-01; 杀-01; 杀-01 :ARG1 individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 儿子 ... (3 more)
Sentence 25 (柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。)
  the gold has, you do not: but-91 :ARG1 发现-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 女儿; identity-91 :ARG1 者; 者; 指使-01 :ARG0 者; 指使-01; 指使-01 :ARG1 individual-person; 指使-01 :aspect performance; identity-91 :mod 却; 却; identity-91 :aspect state
  you have, the gold does not: and; and :op1 发现-01; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿; have-rel-role-92 :aspect state; and :op2 but-91; identity-91 :ARG1 使者; 使者; 使者 :mod 指; 指; 使者 :possessor individual-person
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: 包围-01 :mod 便; 便
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 发现-01 :mod 还; 还; consecutive :op2 声称-01; include-91 :ARG2 人; include-91; include-91 :ARG1 and; 死-01 :aspect performance; 声称-01 :mod 则; 则
  you have, the gold does not: and :op1 发现-01; and :op2 声称-01; 人 :example and; and; 死-01 :aspect state; identity-91 :aspect state
Sentence 30 (他们 亦 发现 了 土田 文子 。)
  the gold has, you do not: 发现-01 :mod 亦; 亦
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: include-91 :ARG2 人; include-91; include-91 :ARG1 and; 困-01 :ARG2 中; 困-01 :aspect state; 困-01 :temporal 随即; 随即
  you have, the gold does not: 人 :example and; 困-01 :place 中; 困-01 :aspect performance
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 姊姊
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 姊姊; have-rel-role-92 :aspect state
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: identity-91 :mod 分别-01; 分别-01
  you have, the gold does not: identity-91 :mod 分别; 分别
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  the gold has, you do not: 知道-01 :topic 结局
  you have, the gold does not: 知道-01 :place 结局
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; 破案-01 :manner 连手; 破案-01 :aspect performance
  you have, the gold does not: and :op2 破案-00; 破案-00; 破案-00 :ARG0 person; 破案-00 :companion individual-person; 破案-00 :manner 连手; 破案-00 :aspect activity
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: but-91 :ARG1 杀掉-01
  you have, the gold does not: but-91 :ARG2 杀掉-01
Sentence 38 (他们 还 在 地下 矿坑 发现 大量 炸弹 。)
  the gold has, you do not: 发现-01 :mod 还; 还; 矿坑 :place 地下
  you have, the gold does not: 矿坑 :mod 地下
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :ARG1 侦破-01; 侦破-01 :aspect performance; 合作-01 :aspect state; have-degree-91 :ARG1 者; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; identity-91 :aspect state
  you have, the gold does not: 合作-01 :purpose 侦破-01; 侦破-01 :aspect process; 合作-01 :aspect activity; 者 :mod 最高; 最高
Sentence 40 (柯南 之后 亦 击败 浅见 京太郎 。)
  the gold has, you do not: 击败-01 :mod 亦; 亦
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: 知道-01 :topic 结局
  you have, the gold does not: have-location-91 :aspect state; 知道-01 :place 结局
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; 破案-01 :manner 连手; 破案-01 :aspect performance
  you have, the gold does not: and :op2 破案-00; 破案-00; 破案-00 :ARG0 person; 破案-00 :companion individual-person; 破案-00 :manner 连手; 破案-00 :aspect activity
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: but-91 :ARG1 杀掉-01
  you have, the gold does not: but-91 :ARG2 杀掉-01
Sentence 44 (他们 还 遇到 鸟羽 美悠 。)
  the gold has, you do not: 遇到-01 :mod 还; 还
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :ARG1 侦破-01; 侦破-01 :aspect performance; 合作-01 :aspect state; have-degree-91 :ARG1 者; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; identity-91 :aspect state
  you have, the gold does not: 合作-01 :purpose 侦破-01; 侦破-01 :aspect process; 合作-01 :aspect activity; 者 :mod 最高; 最高
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  the gold has, you do not: but-91 :ARG1 带走-01
  you have, the gold does not: but-91 :ARG2 带走-01
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: identity-91 :ARG2 consecutive; consecutive :op1 找到-01; 找到-01 :place island; consecutive :op2 杀掉-01; implicit-predicate :ARG0 居民; implicit-predicate; implicit-predicate :ARG1 island; consecutive :op3 抢-04; 抢-04; 抢-04 :ARG0 island; 抢-04 :ARG1 金矿; 抢-04 :aspect performance; consecutive :op4 更改-01; 名称 :possessor name ... (4 more)
  you have, the gold does not: identity-91 :ARG2 and; and :op1 找到-01; 找到-01 :ARG0 island; and :op2 consecutive; consecutive :op1 杀掉-01; and; consecutive :op2 抢-01; 抢-01; 抢-01 :ARG0 island; 抢-01 :ARG1 金矿; 抢-01 :result 到手; 到手; 抢-01 :aspect performance; consecutive :op3 更改-01 ... (2 more)
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: include-91 :ARG2 人; include-91; include-91 :ARG1 and; 报复-01 :ARG2 者; 者 :example and; identity-91 :aspect state
  you have, the gold does not: 人 :example and; 报复-01 :ARG2 人; 人; 人 :example and; identity-91 :ARG1 人; identity-91 :ARG2 者; identity-91; 重现-01 :ARG0 人
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: 发展-05 :ARG0 主线; 形式 :mod 单线; identity-91 :aspect state
  you have, the gold does not: 发展-05 :ARG1 主线; identity-91 :ARG2 单线; identity-91 :ARG1 形式; identity-91
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: identity-91 :ARG2 侦查-01; 侦查-01; 侦查-01 :aspect process
  you have, the gold does not: identity-91 :ARG2 侦查; 侦查
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and :op1 选择-01; 选择-01 :manner 需要-02; 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 指令; and :topic 侦查-01; 侦查-01 :aspect performance
  you have, the gold does not: and :op1 需要-02; 触-01 :purpose 选择-01; 需要-02 :topic 侦查-01; 侦查-01 :aspect process; 检查-01 :ARG1 关键词; 关键词
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 让-02 :ARG2 and; and :op1 沟通-01; 沟通-01 :ARG1 角色; 角色 :refer-number plural
  you have, the gold does not: and :op1 让-02; 让-02 :ARG2 沟通-01; 沟通-01 :ARG2 角色
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 得-01 :ARG1 词; 得-01 :ARG0 玩家; identity-91 :ARG1 词; identity-91 :aspect state
  you have, the gold does not: 检查-01 :ARG1 关键词; 关键词; 检查-01 :ARG0 玩家; 检查-01 :ARG1 关键词; 关键词; 得-01 :ARG1 关键词; identity-91 :ARG1 关键词
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 指令; 启动-01 :ARG0 指令; and; and :op2 使用-01; 徽章 :purpose 通信-00; 通信-00; 通信-00 :aspect process
  you have, the gold does not: identity-91 :ARG2 or; or; or :op1 指令; 指令 :purpose 启动-01; or :op2 使用-01; 徽章 :mod 通信-01; 通信-01; 通信-01 :aspect state
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02 :ARG0 系统; 系统 :part 词; 词; 词 :mod 关键; 关键; 让-02 :ARG1 and; and :op1 结合-02; 结合-02; 结合-02 :ARG0 玩家; 结合-02 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 相关 ... (16 more)
  you have, the gold does not: and :op1 使用-01; 系统 :mod 关键词; 关键词; and :op2 让-02; 让-02 :ARG0 游戏; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01; 检查-01 :ARG1 关键词; 关键词; 得-01 :ARG1 关键词; and :op3 让-02; 让-02; 让-02 :ARG0 游戏; 让-02 :ARG1 玩家 ... (17 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: identity-91 :aspect state; 包含-01 :mod 还; 还; subtract-91 :ARG1 包含-01; subtract-91; subtract-91 :ARG2 thing; thing; thing :refer-number singular; thing :refer-person 3rd
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: 所在-01 :ARG0 and; and; and :op1 人; 人; 不同-01 :ARG0 人; 不同-01; 不同-01 :aspect state; and :op2 物; 物; 不同-01 :ARG0 物; 所在-01 :temporal 发生-01; 发生-01 :ARG0 凶案; 调查-01 :aspect endeavor
  you have, the gold does not: 所在-01 :ARG0 人和物; 人和物; 人和物 :mod 不同; 不同; 调查-01 :temporal 发生-01; 发生-01 :ARG1 凶案; 调查-01 :aspect performance
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 让-02; 让-02 :ARG1 检查-01; have-reason-91 :ARG2 显示-01; 证物
  you have, the gold does not: identity-91 :ARG2 and; and; and :op1 显示-01; and :op2 让-02; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state
  you have, the gold does not: 指令 :mod 特别; 特别
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 组织-01 :aspect performance; 对峙-01 :ARG0 and; and; and :op1 implicit-argument; implicit-argument; and :op2 犯人; 对峙-01 :aspect performance; identity-91 :aspect state
  you have, the gold does not: and :op1 组织-02; 组织-02; 组织-02 :ARG1 概念图; 组织-02 :aspect process; 对峙-01 :ARG1 犯人; 对峙-01 :aspect process
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02 :ARG1 放置-01; 放置-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 不同; 组织-02 :ARG0 玩家; 概念图; 组织-02 :aspect performance
  you have, the gold does not: 需要-02 :ARG2 放置-01; 放置-01 :ARG0 玩家; 放置-01 :ARG1 关键词; 关键词; 关键词 :mod 不同; 组织-02 :aspect process
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: implicit-argument :ARG1 自辩; implicit-argument; 反驳-01 :aspect performance; 需要-02 :topic 对峙-01; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家; 玩家; 对峙-01 :aspect performance
  you have, the gold does not: 自辩 :possessor 犯人; 犯人; 反驳-01 :aspect process; 需要-02 :temporal 对峙-01; 对峙-01 :ARG1 犯人; 对峙-01 :aspect process
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 拆除-01 :ARG1 炸弹; 炸弹; 炸弹 :mod 定时; 定时; 附设-01 :mod 亦; 亦
  you have, the gold does not: 拆除-01 :ARG1 定时炸弹; 定时炸弹
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: 到达-01 :ARG0 individual-person; 到达-01 :temporal 尽快
  you have, the gold does not: 到达-01 :manner 尽快
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: 炸弹 :mod 定时; 定时; 拆除-01 :ARG1 炸弹; 炸弹
  you have, the gold does not: 拆除-01 :ARG1 定时炸弹; 定时炸弹
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: consecutive :cause 重组-01; 轨道; 到达-01 :ARG0 球; 到达-01 :ARG1 终点; 解除-01 :aspect performance
  you have, the gold does not: 让-02 :cause 重组-01; 让-02; 让-02 :ARG1 球; 让-02 :ARG2 consecutive; 到达-01 :ARG1 球; 到达-01 :ARG2 终点; 让-02 :aspect state; 解除-01 :aspect process
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: and :op2 表示-01; 表示-01; 表示-01 :ARG0 company; 表示-01 :ARG1 and; 发布-01 :ARG1 s74i2; s74i2; 价格 :possessor s74i2; monetary-quantity :value 5040; 表示-01 :aspect performance; and :place 招待会; 招待会 :mod 新闻
  you have, the gold does not: 宣布-01 :place 招待会; 招待会 :topic 新闻; and :op2 表示-02; 表示-02; 表示-02 :ARG0 company; 表示-02 :ARG1 and; 发布-01 :ARG1 游戏; 价格 :possessor 游戏; monetary-quantity :quant 5040; 表示-02 :aspect performance
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: name :op1 "金田一"; 名侦探 :part 界; 界 :mod 漫画; 推理-01 :aspect process; 名侦探 :mod 大; 大; 名侦探 :quant 2; identity-91 :aspect state
  you have, the gold does not: name :op1 "金田一一"; 名侦探 :mod 两大; 两大; 名侦探 :place 界; 界 :topic 漫画; 推理-01 :aspect state; 合作-01 :manner 携手; 携手; ordinal-entity :unit 次; 次
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: 游戏 :mod 纪念-01; 纪念-01; 纪念-01 :ARG1 周年; 周年; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; 纪念-01 :aspect process; identity-91 :mod 亦; 亦
  you have, the gold does not: 游戏 :topic 周年纪念; 周年纪念; 周年纪念 :quant 50; 周年纪念 :topic 创刊-01
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 后 :duration 星期; 销量 :mod 游戏; 销量 :temporal 星期
  you have, the gold does not: 星期 :temporal 后; 发布-01 :ARG1 游戏; 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: and :op1 下降-02; 下降-02; 下降-02 :ARG0 销量; 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 下降-02 :ARG1 游戏; 下降-02 :temporal 星期; 接着-01 :ARG1 星期; 接着-01; 接着-01 :aspect state; 下降-02 :aspect state
  you have, the gold does not: and :op1 下降-01; 下降-01; 下降-01 :ARG1 销量; 销量 :mod 游戏; 游戏 :mod 此; 此; 下降-01 :goal 游戏; 游戏; 下降-01 :temporal 星期; 星期 :mod 接着; 接着; 下降-01 :aspect performance
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 销量 :mod 游戏
  you have, the gold does not: 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939; 售出-01 :mod 已; 已
  you have, the gold does not: 游戏 :quant 73929
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  you have, the gold does not: 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity; date-entity :year 2013; date-entity :month 7; date-entity :day 6
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (game(s1) :same-entity 游戏(s2)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (遇上-01(s4) :after 决定-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (协助-02(s4) :unspecified 寻找-01(s4)); (person(s4) :full-affirmative 决定-01(s4)); (决定-01(s4) :unspecified 协助-02(s4)); (author :full-affirmative person(s4)); (一行人(s3) :same-entity person(s4)); (寻找-01(s4) :overlap 寻找-01(s5)); (寻找-01(s5) :contained 杀-01(s5)); (寻找-01(s4) :same-event 寻找-01(s5)); (调查-01(s3) :overlap 调查-01(s6)); (调查-01(s6) :contained 发现-01(s6)); (发现-01(s6) :overlap 奇怪-01(s6)); (奇怪-01(s6) :overlap include-91(s6)); (include-91(s6) :overlap 描述-01(s6)); (include-91(s6) :before 自杀-01(s6)) ... (320 more)
  you have, the gold does not: (发布-01(s1) :after 开发-01(s1)); (document-creation-time :overlap identity-91(s1)); (游戏(s1) :same-entity 游戏(s2)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 调查-01(s3)); (遇上-01(s4) :before 决定-01(s4)); (author :full-affirmative 遇上-01(s4)); (author :full-affirmative 决定-01(s4)); (author :full-affirmative 协助-02(s4)); (author :full-affirmative 寻找-01(s4)); (author :full-affirmative 神隐-00(s4)); (神隐(s3) :same-entity 神隐-00(s4)); (遇上-01(s4) :after 杀-01(s5)); (杀-01(s5) :overlap 寻找-01(s5)); (author :full-affirmative have-rel-role-92(s5)); (individual-person(s4) :same-entity individual-person(s5)); (杀-01(s5) :after 发现-01(s6)); (发现-01(s6) :overlap 调查-01(s6)); (发现-01(s6) :overlap 包括-01(s6)); (author :full-affirmative 包括-01(s6)); (author :full-affirmative 成功-01(s7)); (author :full-affirmative have-rel-role-92(s7)); (找出-01(s7) :after 来到-01(s8)); (来到-01(s8) :after 邀请-01(s8)); (author :full-affirmative identity-91(s8)); (island(s6) :same-entity island(s9)); (person(s6) :same-entity person(s10)); (杀-01(s11) :before 声称-01(s11)) ... (216 more)

### Differences between run 2 and the gold

Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: name :op1 "金田一"; 作为-02 :ARG2 章节; 交替-01 :aspect performance
  you have, the gold does not: name :op1 "金田一一"; 交替-01 :aspect habitual; 作为-02 :place 章节
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: include-91 :aspect state; identity-91 :ARG2 胜地; 胜地; 旅游-01 :place 胜地; 旅游-01; 旅游-01 :aspect process; identity-91 :aspect state; 调查-01 :ARG1 神隐; identity-91 :ARG1 神隐; identity-91; identity-91 :ARG2 现象; 现象 :mod 不可思义; 不可思义; 调查-01 :aspect performance ... (1 more)
  you have, the gold does not: identity-91 :ARG2 旅游胜地; 旅游胜地; 调查-01 :ARG1 现象; 现象 :mod 思义; 思义; 思义 :mod 不可; 不可; 现象 :mod 神隐; 调查-01 :aspect process; 来到-01 :aspect performance
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: name :op1 "金田一"; 神隐-00 :ARG0 and; 协助-02 :aspect process
  you have, the gold does not: 寻找-01 :ARG0 individual-person; name :op1 "金田一一"; 神隐-00 :ARG1 individual-person; 神隐-00 :ARG1 individual-person; 协助-02 :aspect endeavor
Sentence 5 (可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。)
  the gold has, you do not: but-91 :ARG1 杀-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 同学; 同学 :temporal 中学; 杀-01 :temporal 期间; 期间; 期间 :op1 寻找-01
  you have, the gold does not: but-91 :ARG2 杀-01; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 同学; 同学 :mod 中学; 杀-01 :temporal 寻找-01
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; include-91 :ARG3 事件; 事件; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 自杀-01; include-91 :ARG4 等 ... (2 more)
  you have, the gold does not: 包括-01 :ARG0 事件; 包括-01; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name; 描述-01 :ARG1 island; 描述-01 :aspect performance; and :op2 惨剧; and :op3 自杀-01; and :op4 等; 包括-01 :aspect state; 调查-01 :aspect activity
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 找出-01 :ARG1 真凶; 找出-01 :mod 成功; 成功; 身份 :possessor identity-91; 真实-01 :ARG0 身份; 真实-01; 真实-01 :aspect state; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 女儿; identity-91 :aspect state
  you have, the gold does not: 找出-01 :ARG1 identity-91; 成功-01 :ARG0 找出-01; 成功-01; 成功-01 :aspect state; 身份 :mod 真实; 真实; 身份 :possessor individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 来到-01 :reason 邀请-01; 邀请-01 :ARG1 individual-person; 邀请-01 :ARG2 来-01; 来-01 :ARG1 island; 来到-01 :aspect state
  you have, the gold does not: identity-91; identity-91 :ARG1 原因; 原因; 来到-01 :reason 原因; 来到-01 :aspect performance; identity-91 :ARG2 来-01; 来-01 :reason 邀请-01; identity-91 :aspect state
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: but-91 :ARG1 发现-01; 神隐-00 :ARG0 and; 发现-01 :ARG1 have-location-91; have-location-91; have-location-91 :ARG1 and; have-location-91 :ARG2 岛屿; 即-02 :ARG0 island; 即-02; 即-02 :ARG2 island; 即-02 :aspect state; 看似-01 :aspect state; have-location-91 :aspect state; 发现-01 :aspect state; 发现-01 :mod 却 ... (1 more)
  you have, the gold does not: but-91 :ARG2 发现-01; 神隐-00 :ARG1 individual-person; 神隐-00 :ARG1 individual-person; 发现-01 :ARG1 have-place-91; have-place-91; have-place-91 :ARG1 and; have-place-91 :ARG2 岛屿; identity-91 :ARG1 岛屿; identity-91; identity-91 :ARG2 island; have-place-91 :aspect state; 发现-01 :aspect performance
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-01 :aspect process; 捡回-01 :ARG0 person; 通信-00 :aspect performance
  you have, the gold does not: 通信-01 :aspect state; 通信-00 :aspect activity
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: 杀-01 :temporal 之后; 之后; 人 :mod 那; 那; 人 :unit 个; 个; 岛上; identity-91 :aspect state; 声称-01 :mod 都; 都
  you have, the gold does not: 人 :mod 那个; 那个
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 母亲; have-rel-role-91 :ARG3 母亲; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :aspect state; identity-91 :aspect state; 调查-01 :aspect performance
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 母亲; 调查-01 :aspect activity
Sentence 13 (但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。)
  the gold has, you do not: but-91 :ARG1 带走-01; name :op1 "日冲龙平"; identity-91 :aspect state; 带走-01 :temporal 随即; 随即
  you have, the gold does not: but-91 :ARG2 带走-01; name :op1 "日冲"; name :op2 "龙平"
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 所在-01 :aspect state; 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; 破解-01 :ARG1 案件; 破解-01 :aspect activity
  you have, the gold does not: 袭击-01 :manner 接连; 接连; 袭击-01 :temporal 解破-01; 解破-01; 解破-01 :ARG0 individual-person; 解破-01 :ARG1 案件; 解破-01 :aspect activity
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 餐厅 :place 海上; 馆 :topic 数据; 数据 :mod 乡土; 炸毁-01 :quant 均; 均
  you have, the gold does not: 餐厅 :mod 海上; 馆 :mod 乡土; 馆 :mod 数据
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 下 :op1 馆; 馆; 馆 :topic 资料; 资料; 资料 :mod 乡土; 炸毁-01 :ARG1 馆
  you have, the gold does not: 下 :op1 资料馆; 资料馆; 资料馆 :mod 乡土; 炸毁-01 :ARG1 资料馆
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 调查-01 :ARG0 团; 废弃-01 :aspect performance; 神隐-00 :mod 亦; 亦
  you have, the gold does not: 神隐-00 :ARG1 侦探团; 侦探团; 侦探团 :mod 少年; 调查-01 :ARG0 侦探团; 废弃-01 :aspect state
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: 尸体 :possessor and; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 导师; 发现-01 :mod 接连; 发现-01 :temporal 之后; 之后; exist-91 :mod 均; 均
  you have, the gold does not: and :part 尸体; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 导师; 发现-01 :manner 接连
Sentence 19 (柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。)
  the gold has, you do not: 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 事件; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; identity-91 :aspect state; exist-91 :ARG2 犯人; identity-91; identity-91 :aspect state; exist-91 :aspect state; 发现-01 :mod 更; 更
  you have, the gold does not: 发现-01 :ARG1 have-91; have-91; have-91 :ARG1 事件; 事件 :topic 袭击-01; have-91 :ARG2 犯人; have-91 :aspect state
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: but-91 :ARG1 找出-01; 找出-01 :ARG1 者; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; 者 :ARG1 individual-person; 掌权-01 :place 上; 上; 上 :op1 岛屿; have-rel-role-91 :ARG3 秘书; 真凶 :mod 袭击-01; 掳走-01 :temporal 随即; 随即
  you have, the gold does not: and; and :op1 找出-01; 找出-01 :ARG1 identity-91; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 掌权-01 :place 岛屿; have-rel-role-92 :ARG3 秘书; and :op2 but-91; 袭击-01 :ARG0 真凶
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: identity-91 :ARG1 事件; identity-91 :ARG2 杀人-01; 杀人-01; 杀人-01 :aspect performance; 目睹-01 :aspect state; identity-91 :ARG1 事件; identity-91 :ARG2 杀-01; identity-91 :aspect state; identity-91; 死-01 :place 事件; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 杀人-01; 杀人-01 ... (9 more)
  you have, the gold does not: 事件 :mod 杀人; 杀人; 目睹-01 :aspect performance; 事件 :mod 杀人; 杀人; 杀-01 :ARG1 事件; 死-01 :aspect state; 事件 :part 者; 事件 :mod 杀人; 杀人; identity-91 :ARG1 individual-person
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: but-91 :ARG1 找出-01; 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; identity-91 :aspect state; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩
  you have, the gold does not: and; and :op1 找出-01; 找出-01 :ARG1 identity-91; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; 证词 :possessor 女孩; and :op2 but-91
Sentence 23 (柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。)
  the gold has, you do not: 调查-01 :aspect activity
  you have, the gold does not: 调查-01 :aspect process
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: 杀-01 :ARG1 and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :aspect state; have-rel-role-91 :ARG3 女儿; have-rel-role-91 :aspect state; and :op2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :aspect state; have-rel-role-91 :ARG3 儿子 ... (1 more)
  you have, the gold does not: and :op1 杀-01; 杀-01 :ARG1 individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿; and :op2 杀-01; 杀-01; 杀-01 :ARG1 individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 儿子; 杀-01 :place 宴会 ... (1 more)
Sentence 25 (柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。)
  the gold has, you do not: but-91 :ARG1 发现-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 女儿; identity-91 :ARG1 者; 者; 指使-01 :ARG0 者; 指使-01; 指使-01 :ARG1 individual-person; 指使-01 :aspect performance; 真凶 :mod 袭击-01; identity-91 :aspect state; identity-91 :mod 却 ... (2 more)
  you have, the gold does not: and; and :op1 发现-01; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 女儿; and :op2 but-91; identity-91 :ARG1 使者; 使者; 使者 :mod 指; 指; 使者 :possessor individual-person; 袭击-01 :ARG0 真凶
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  the gold has, you do not: 后 :op1 侦破-01; 侦破-01; 侦破-01 :ARG0 individual-person; 侦破-01 :ARG1 案件; 案件; 侦破-01 :aspect performance
  you have, the gold does not: 后 :op1 侦破案件; 侦破案件; 侦破案件 :ARG0 individual-person; 侦破案件 :aspect performance
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: 包围-01 :mod 便; 便
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 发现-01 :mod 还; 还; consecutive :op2 声称-01; 死-01 :aspect performance; 声称-01 :mod 则; 则
  you have, the gold does not: and :op1 发现-01; and :op2 声称-01; and; 死-01 :aspect state; identity-91 :aspect state
Sentence 30 (他们 亦 发现 了 土田 文子 。)
  the gold has, you do not: 发现-01 :mod 亦; 亦
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: consecutive; consecutive :op1 困-01; 困-01 :ARG2 中; 困-01 :aspect state; 困-01 :temporal 随即; 随即; consecutive :op2 救出-01
  you have, the gold does not: and :op1 困-01; and; 困-01 :place 中; 困-01 :aspect performance; and :op2 救出-01
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 姊姊
  you have, the gold does not: have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 姊姊
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: identity-91 :mod 分别-01; 分别-01; identity-91 :aspect state
  you have, the gold does not: 结局 :mod 分别; 分别
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; 破案-01 :manner 连手; 破案-01 :aspect performance
  you have, the gold does not: and :op2 破案-00; 破案-00; 破案-00 :ARG0 person; 破案-00 :companion individual-person; 破案-00 :manner 连手; 破案-00 :aspect activity
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: but-91 :ARG1 杀掉-01
  you have, the gold does not: but-91 :ARG2 杀掉-01
Sentence 38 (他们 还 在 地下 矿坑 发现 大量 炸弹 。)
  the gold has, you do not: 发现-01 :mod 还; 还; 矿坑 :place 地下
  you have, the gold does not: 矿坑 :mod 地下
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and :op1 合作-01; 合作-01 :ARG1 侦破-01; 合作-01 :aspect state; have-degree-91 :ARG1 者; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; identity-91 :aspect state
  you have, the gold does not: and :op1 侦破-01; 侦破-01 :manner 合作-01; 合作-01 :aspect activity; 者 :mod 最高; 最高
Sentence 40 (柯南 之后 亦 击败 浅见 京太郎 。)
  the gold has, you do not: 击败-01 :mod 亦; 亦
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; 破案-01 :manner 连手; 破案-01 :aspect performance
  you have, the gold does not: and :op2 破案-00; 破案-00; 破案-00 :ARG0 person; 破案-00 :companion individual-person; 破案-00 :manner 连手; 破案-00 :aspect activity
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: but-91 :ARG1 杀掉-01
  you have, the gold does not: but-91 :ARG2 杀掉-01
Sentence 44 (他们 还 遇到 鸟羽 美悠 。)
  the gold has, you do not: 遇到-01 :mod 还; 还
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and :op1 合作-01; 合作-01 :ARG1 侦破-01; 合作-01 :aspect state; have-degree-91 :ARG1 者; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; identity-91 :aspect state
  you have, the gold does not: and :op1 侦破-01; 侦破-01 :manner 合作-01; 合作-01 :aspect activity; 者 :mod 最高; 最高
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  the gold has, you do not: but-91 :ARG1 带走-01
  you have, the gold does not: but-91 :ARG2 带走-01
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: identity-91 :ARG2 consecutive; consecutive :op1 找到-01; 找到-01 :place island; consecutive :op2 杀掉-01; implicit-predicate :ARG0 居民; implicit-predicate; implicit-predicate :ARG1 island; 杀掉-01 :quant 全部; consecutive :op3 抢-04; 抢-04; 抢-04 :ARG0 island; 抢-04 :ARG1 金矿; 抢-04 :aspect performance; consecutive :op4 更改-01 ... (5 more)
  you have, the gold does not: identity-91 :ARG2 and; and :op1 找到-01; 找到-01 :ARG0 island; and :op2 consecutive; consecutive :op1 杀掉-01; and; and :quant 全部; consecutive :op2 抢-01; 抢-01; 抢-01 :ARG0 island; 抢-01 :ARG1 金矿; 抢-01 :aspect performance; consecutive :op3 更改-01; 名称 :possessor 岛屿 ... (1 more)
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: 生还-01 :aspect performance; 生还-01 :place island; 报复-01 :ARG2 者; 者 :example and; identity-91 :aspect state
  you have, the gold does not: 生还-01 :aspect state; 者 :part island; 报复-01 :ARG1 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; identity-91 :ARG1 人; identity-91 :ARG2 者; identity-91
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: 发展-05 :ARG0 主线; 形式 :mod 单线; identity-91 :aspect state
  you have, the gold does not: 发展-05 :ARG1 主线; identity-91 :ARG2 单线; identity-91 :ARG1 形式; identity-91
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: identity-91 :ARG2 侦查-01; 侦查-01; 侦查-01 :aspect process
  you have, the gold does not: identity-91 :ARG2 侦查; 侦查
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and :op1 选择-01; 选择-01 :aspect performance; 选择-01 :manner 需要-02; 需要-02 :ARG2 触-01; and :op1 指令; 指令; 指令 :purpose 对话-01; 对话-01; 对话-01 :aspect process; and :op2 指令; 指令; 指令 :purpose 移动-01; 移动-01; 移动-01 :aspect process ... (16 more)
  you have, the gold does not: and :op1 需要-02; 需要-02 :ARG2 选择-01; 选择-01 :manner 触-01; 选择-01 :aspect process; 需要-02 :temporal 侦查; 侦查; and :op1 对话; 对话; and :op2 移动; 移动; and :op3 调查; 调查; and :op4 检查-01; 检查-01 :ARG1 关键词 ... (1 more)
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 让-02 :ARG2 and; and :op1 沟通-01; 沟通-01 :ARG1 角色; 角色 :refer-number plural; 沟通-01 :aspect performance
  you have, the gold does not: and :op1 让-02; 让-02 :ARG2 沟通-01; 沟通-01 :ARG2 角色; 沟通-01 :aspect activity
Sentence 54 (「 移动 」 指令 能 让玩家 移动 至 不同 地点 。)
  the gold has, you do not: 移动-01 :aspect performance
  you have, the gold does not: 移动-01 :aspect process
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 所在-01 :ARG0 玩家; 所在-01 :aspect state
  you have, the gold does not: 所在-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 得-01 :ARG1 词; 得-01; 得-01 :ARG0 玩家; 得-01 :aspect performance; identity-91 :ARG1 词; identity-91 :aspect state
  you have, the gold does not: 检查-01 :ARG1 关键词; 关键词; 检查-01 :ARG0 玩家; 检查-01 :ARG1 关键词; 关键词; 所得-01? :ARG1 关键词; 所得-01?; identity-91 :ARG1 关键词
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91 :ARG2 and; and; and :op1 指令; 启动-01 :ARG0 指令; 对决-01 :ARG0 and; and; and :op1 主角; and :op2 真凶; and :op2 使用-01; 徽章 :purpose 通信-00; 通信-00; 通信-00 :aspect process
  you have, the gold does not: identity-91 :ARG2 or; or; or :op1 指令; 指令 :purpose 启动-01; 对决-01 :ARG0 主角; 对决-01 :ARG2 真凶; or :op2 使用-01; 徽章 :mod 通信-01; 通信-01; 通信-01 :aspect state
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02 :ARG0 系统; 系统 :part 词; 词; 词 :mod 关键; 关键; 让-02 :ARG1 and; and :op1 结合-02; 结合-02; 结合-02 :ARG0 玩家; 结合-02 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 相关 ... (19 more)
  you have, the gold does not: and :op1 使用-01; 系统 :mod 关键词; 关键词; and :op2 让-02; 让-02 :ARG0 游戏; 让-02 :ARG1 玩家; 让-02 :ARG2 and; and; and :op1 检查-01; 检查-01 :ARG1 关键词; 关键词; and :op2 结合-01; 结合-01; 结合-01 :ARG0 玩家 ... (15 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: identity-91 :aspect state; 调查 :manner 形式; 形式; 形式 :unit 种; 形式 :quant 3; 包含-01 :mod 还; 还
  you have, the gold does not: 调查 :quant 3; 调查 :unit 种
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: 所在-01 :ARG0 and; and; and :op1 人; 人; 不同-01 :ARG0 人; 不同-01; 不同-01 :aspect state; and :op2 物; 物; 不同-01 :ARG0 物; 所在-01 :temporal 发生-01; 发生-01 :ARG0 凶案; 所在-01 :aspect state; 俯视图 ... (1 more)
  you have, the gold does not: 所在-01 :ARG0 人和物; 人和物; 人和物 :mod 不同; 不同; 调查-01 :temporal 发生-01; 发生-01 :ARG1 凶案; 调查-01 :aspect performance
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 让-02; 让-02 :ARG1 检查-01; have-reason-91 :ARG2 显示-01; 证物
  you have, the gold does not: identity-91 :ARG2 and; and; and :op1 显示-01; and :op2 让-02; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state
  you have, the gold does not: 指令 :mod 特别; 特别
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: 分为-01; 分为-01 :ARG1 阶段; 分为-01 :ARG2 部分; and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 组织-01 :aspect performance; 对峙-01 :ARG0 and; and; and :op1 implicit-argument; implicit-argument; and :op2 犯人; 对峙-01 :aspect performance; identity-91 :aspect state ... (1 more)
  you have, the gold does not: 分-01; 分-01 :ARG1 阶段; 分-01 :ARG2 部分; and :op1 组织-02; 组织-02; 组织-02 :ARG1 概念图; 组织-02 :aspect process; 对峙-01 :ARG0 玩家; 玩家; 对峙-01 :ARG2 犯人; 对峙-01 :aspect process; 分-01 :aspect state
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02 :ARG1 放置-01; 放置-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 不同; 组织-02 :ARG0 玩家; 概念图; 组织-02 :aspect performance
  you have, the gold does not: 需要-02 :ARG2 放置-01; 放置-01 :ARG0 玩家; 放置-01 :ARG1 关键词; 关键词; 关键词 :mod 不同; 组织-02 :aspect process
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: implicit-argument :ARG1 自辩; implicit-argument; 需要-02 :topic 对峙-01; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家; 玩家; 对峙-01 :aspect performance
  you have, the gold does not: 自辩 :possessor 犯人; 犯人; 需要-02 :temporal 对峙-01; 对峙-01 :ARG0 玩家; 对峙-01 :ARG2 犯人; 对峙-01 :aspect process
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 拆除-01 :ARG1 炸弹; 炸弹; 炸弹 :mod 定时; 定时; 附设-01 :mod 亦; 亦
  you have, the gold does not: 拆除-01 :ARG1 定时炸弹; 定时炸弹
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: 到达-01 :ARG0 individual-person; 到达-01 :temporal 尽快
  you have, the gold does not: 控制-01 :purpose 到达-01; 到达-01 :manner 尽快
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: 炸弹 :mod 定时; 定时; 拆除-01 :ARG1 炸弹; 炸弹
  you have, the gold does not: 拆除-01 :ARG1 定时炸弹; 定时炸弹
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: 轨道
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: and :op2 表示-01; 表示-01; 表示-01 :ARG0 company; 表示-01 :ARG1 and; 发布-01 :ARG1 s74i2; s74i2; 价格 :possessor s74i2; monetary-quantity :value 5040; 表示-01 :aspect performance; and :place 招待会; 新闻 :mod 游戏
  you have, the gold does not: 宣布-01 :place 招待会; 招待会 :topic 游戏; and :op2 表示-02; 表示-02; 表示-02 :ARG0 company; 表示-02 :ARG1 and; 发布-01 :ARG1 游戏; 价格 :possessor 游戏; monetary-quantity :quant 5040; 表示-02 :aspect performance
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: name :op1 "金田一"; identity-91 :ARG2 名侦探; 名侦探; 名侦探 :part 界; 界; 界 :mod 漫画; 推理-01 :aspect process; 名侦探 :mod 大; 大; 名侦探 :quant 2; identity-91 :aspect state
  you have, the gold does not: name :op1 "金田一一"; identity-91 :ARG2 侦探; 侦探; 侦探 :mod 名; 名; 侦探 :mod 两大; 两大; 侦探 :topic 漫画; 推理-01 :aspect state; 合作-01 :manner 携手; 携手; ordinal-entity :unit 次; 次
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: 游戏 :mod 纪念-01; 纪念-01; 纪念-01 :ARG1 周年; 周年; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; 创刊-01 :ARG0 and; 纪念-01 :aspect process; identity-91 :mod 亦; 亦
  you have, the gold does not: 游戏 :mod 周年纪念; 周年纪念; 周年纪念 :quant 50; 周年纪念 :topic 创刊-01; 创刊-01 :ARG1 and
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 售出-01 :mod 共; 共; 星期 :unit 个; 个; 后 :duration 星期; 销量 :mod 游戏; 销量 :temporal 星期
  you have, the gold does not: 星期 :temporal 后; 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: and :op1 下降-02; 下降-02; 下降-02 :ARG0 销量; 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 下降-02 :ARG1 游戏; 下降-02 :temporal 星期; 星期 :unit 个; 个; 接着-01 :ARG1 星期; 接着-01; 接着-01 :aspect state ... (1 more)
  you have, the gold does not: and :op1 下降-01; 下降-01; 下降-01 :ARG1 销量; 销量 :possessor 游戏; 下降-01 :ARG2 游戏; 游戏; 下降-01 :temporal 星期; 星期 :mod 接着; 接着; 下降-01 :aspect performance
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 售出-01 :mod 共; 共; 销量 :mod 游戏
  you have, the gold does not: 游戏 :mod 销量; 游戏 :temporal 星期; 星期; 星期 :mod 那个; 那个
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939; 售出-01 :mod 已; 已
  you have, the gold does not: 游戏 :quant 73929
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  the gold has, you do not: 逾-01 :aspect state
  you have, the gold does not: 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity; date-entity :year 2013; date-entity :month 7; date-entity :day 6
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (协助-02(s4) :unspecified 寻找-01(s4)); (person(s4) :full-affirmative 决定-01(s4)); (决定-01(s4) :unspecified 协助-02(s4)); (author :full-affirmative person(s4)); (individual-person(s2) :same-entity individual-person(s4)); (寻找-01(s4) :overlap 寻找-01(s5)); (寻找-01(s5) :contained 杀-01(s5)); (调查-01(s3) :overlap 调查-01(s6)); (调查-01(s6) :contained 发现-01(s6)); (发现-01(s6) :overlap 奇怪-01(s6)); (奇怪-01(s6) :overlap include-91(s6)); (include-91(s6) :overlap 描述-01(s6)); (include-91(s6) :before 自杀-01(s6)); (author :full-affirmative include-91(s6)); (identity-91(s7) :overlap 真实-01(s7)); (author :full-affirmative 真实-01(s7)) ... (326 more)
  you have, the gold does not: (date-entity(s1) :after 开发-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 调查-01(s3)); (and(s3) :subset-of 一行人(s3)); (author :full-affirmative 遇上-01(s4)); (author :full-affirmative 决定-01(s4)); (author :full-affirmative 协助-02(s4)); (author :full-affirmative 寻找-01(s4)); (author :full-affirmative 神隐-00(s4)); (神隐(s3) :same-event 神隐-00(s4)); (寻找-01(s4) :after 杀-01(s5)); (杀-01(s5) :overlap 寻找-01(s5)); (individual-person(s2) :same-entity individual-person(s5)); (杀-01(s5) :after 发现-01(s6)); (发现-01(s6) :overlap 调查-01(s6)); (发现-01(s6) :before 描述-01(s6)); (发现-01(s6) :before 自杀-01(s6)); (author :full-affirmative 包括-01(s6)); (individual-person(s7) :same-entity individual-person(s7)); (找出-01(s7) :after 来到-01(s8)); (来-01(s8) :before 邀请-01(s8)); (author :full-affirmative identity-91(s8)); (发现-01(s9) :before 神隐-00(s9)); (author :full-affirmative have-place-91(s9)); (island(s6) :same-entity island(s9)); (神隐-00(s9) :same-event 神隐-00(s4)); (person(s6) :same-entity person(s10)) ... (237 more)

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
