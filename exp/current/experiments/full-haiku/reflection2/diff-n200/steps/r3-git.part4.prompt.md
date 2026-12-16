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

- HARD FORMAT RULES. Breaking any of these loses whole sentences or the whole document, and earlier runs broke them again:
- Write exactly ONE graph per `# ::snt N` line, numbered as in the input. Never write `# ::snt 15b`, a second top-level graph under one sentence, `#` comments, `...`, or `?` in a role. If a sentence holds several clauses, put them all under one `and`, `but-91`, `have-reason-91` and so on. A line holding two sentences (two 。) also gets `and`, never `multi-sentence`.
  - NEVER put a space inside a concept: `(x / 自然 灾害)` is wrong. One token makes one concept.
  - Never write `:modal-strength` inside a graph.
  - NEVER write a bare value: `:manner 标清`, `:medium 普通话`, `:place 全国`, `:mod 收费`, `:op1 粤语` and `:quant 大部分` were all wrong in the last runs. Every concept gets its own variable: `:place (s4x9 / 全国)`. Only numbers, `-` and quoted name strings are bare. Never use an undefined variable or a variable of another sentence.
  - Clock times: never write a value with a colon, not even inside quotes. 7 : 30 → `:time (x / h19m30)`. 23 : 30 → `(x / h23m30)`. 01 : 30 → `(x / h01m30)`.
  - Use only the relations of the specification. NEVER write `:poss` (write `:possessor`), `:location` (write `:place`), `:quote` inside a graph, `:op-list`, `:conj` or `:domain`. The last runs still wrote `:poss` and `:location` many times.
- Segmentation: each space-separated token is its own concept, and modifier tokens hang off their head with `:mod`.
  - 头戴 显示器 → (显示器 :mod 头戴). 政府 当局 → (政府 :mod 当局). 有线 电视 → (电视 :mod 有线). 少数 族裔 → (族裔 :mod 少数).
  - Never glue tokens that the input separates (有线电视, 大温哥华地区, 中国中央电视台 and 新时代电视 were wrong).
- A single token stays one concept (贞孝节烈, 营养不良, 数码制式, 定义户, 电视节目, 各地, 原居国). Never split it: 各地 → (s6x / 各地), not 地 :mod 各. The same words written as two tokens become two concepts: 贞孝 节烈 牌坊 → (牌坊 :mod (贞孝) :mod (节烈)).
- Compound verbs and idioms: look up the whole word first (one batch call for all predicates of the document). Only the recorded cases below are split. Any other compound stays WHOLE: 停驶-00, 送院-00, 开小差-00 (not in PropBank), 不战而降-01, 行之有效-01. NEVER cut it down to one morpheme (停-01 :mod 要, 降-01 :manner 战-01 for 不战而降, 开-01 小差, 倒-01 :mod 半 were wrong). These exist in PropBank: 半倒-01, 保暖-01, 做好-01, 异常-01, 离谱-01, 至上-01, 行之有效-01, 宜-01 (ARG1 the recommended action). The recorded splits:
  - 启播 → (启-01 :ARG1 (播-01)).
  - 获批 → 批-01 with ARG1 the application.
  - 批予 → (批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient)).
  - 售予 → 售-01 (ARG2 the buyer).
- 设于 / 设 在 X, and 于 X 设有 分部 → (设-01 :ARG1 总部/分部 :ARG3 X), not 设有-01. 设有-01 only for 'has' with no place (该台 设有 两条 频道).
- Keep words in Chinese, exactly as written. Never use English concepts. The last runs still wrote different, history, father, child, year, hour, day, Saturday, Sunday and night. Write 不同-01, 历史, 父, 年, 小时, 天 and 星期六 instead. Other examples of the rule: 分钟, 秒钟, 米, 公里, 车, 医院, 家属, 社会, 学者, 以为-01, 约, 几乎, 多, 所有, 大部分, 数, 同样, 另 and 只.
  - Quantity concepts take Chinese units: (temporal-quantity :quant 16 :unit (小时)).
- Personal pronouns become person with attributes: 我 → (person :refer-person 1st :refer-number singular). 我们 → (person :refer-person 1st :refer-number plural). 他们 → (person :refer-person 3rd :refer-number plural). 之 / 其 / 它 as "it" → (thing :refer-person 3rd :refer-number singular).
  - Only the NE types of the specification stay in English.
- Demonstrative noun phrases keep their words, never a bare `organization` or `company` without a name: 该台 → (台 :mod (该)), 此 牌照 → (牌照 :mod (此)), 该 三 件 电视剧 → keep 该. Link them by coreference to the named entity.
- Modality (document level only): the conceiver is ALWAYS `author`, also inside reported speech and under 计划, 申请, 认为 and 要求. Never use an event, a person or an organization as the conceiver. Planned or applied-for events also get `(author :full-affirmative e)`.
  - Write one `(author :full-affirmative e)` triple for every event node.
  - Negated events (不, 没, 未, 未能, 不设, 无法) get `:polarity -` in the graph and `(author :full-negative e)`.
  - 可能 and 可 → `(author :neutral-affirmative e)`.
  - 难以 X → `(author :partial-negative X)`.
- The auxiliaries 应, 应该, 要 (as 'should' or 'must'), 会, 必须 and 可以 get NO node in the graph. Keep 已, 仍, 仍然, 亦, 也 and 都 as `:mod` words. 宜 X → (宜-01 :ARG1 X).
- Temporal group: give EVERY event a temporal parent.
  - Past events: `(document-creation-time :before e)`.
- Present states tied to the moment of writing: `(document-creation-time :overlap e)`. Timeless or generic present descriptions get `(present-reference :overlap e)` instead: what a coin bears, product features, how many versions exist, customs that still hold. Gold used this in docs on coins, Apple's headset and bride prices.
- Explicit date: `(document-creation-time :before date)`, then `(date :contained e)` for an event that happens on that day, at that hour or in that month (7 日, 星期五 下午, 23 时 44 分, 2023 年 10 月). The gold used :contained in every such sentence of the heavy-rain document, where both runs wrote :overlap. Use `(date :overlap e)` only for a state that holds through the date.
- Only ONE node per sentence is anchored to document-creation-time: the date if there is one (`(document-creation-time :before date)` then `(date :overlap main)`), else the main event. Every other event of the sentence is chained from the main event, never from document-creation-time: `(main :overlap e2)`, `(e2 :overlap e3)`, `(main :after earlier)`, `(main :before later)`. Both runs wrote a document-creation-time triple for nearly every event, and these all missed the gold.
- Never use `past-reference` or `future-reference` as a parent, and never write `root :depends-on`: earlier runs that used them for almost every event were wrong. `present-reference :overlap` is allowed only for the generic present states above.
- Coreference: link clear repeated mentions of the same entity or event (the topic company, 该台, the same application 申请 → 申请, CRTC).
- Each later mention links to the PREVIOUS mention (a chain: s1c→s2x, s2x→s3x, s3x→s4c), not to the first. In `X 是 Y`, link the named entity X, not Y.
  - Do not link entities that are only related (a parent company and its subsidiary).
  - Use `:subset-of` for "两项 交易" covering two earlier deals.
  - Never corefer `name` nodes, and never link a node to itself. Within a sentence, reuse the variable.
- Predicates: look up Chinese predicates before writing `-00`. Recorded senses:
- Event verbs: 贴出-01, 捐出-01, 刻有-01, 下达-01, 批准-01/02, 视-01 (also for 视 X 为 Y: ARG0, ARG1 X, ARG2 Y. The gold writes 视-01 in every document, although PropBank puts ARG2 under 视-02: do NOT follow the lookup here), 困难-01, 罹难-01, 受伤-01, 留置-01, 争议-01, 着-01 (to wear), 至-02, 降-01 (降 暴雨 → 降-01 :ARG1 暴雨), 下-05 (下 暴雨 → 下-05 :ARG0 暴雨), 形容-03, 升级-02, 暂停-01, 隔-01, 浸-01 (ARG2 the water; 水浸 → (浸-01 :ARG2 (水))), 运-02 (ARG1 the thing moved, ARG2 the destination), 运回-01.
  - 离-02 (ARG0 the thing, ARG1 the reference point, ARG2 the distance), 居-02, 作为-02, 混-03, 予以-01 (ARG1 the action).
  - 有限-01, 包括-01 (ARG0 the whole, ARG1 the parts), 致力于-01, 放上-01.
  - 追溯-02 (ARG0 the thing, ARG1 what it goes back to). 限于-01 (ARG0 the theme, ARG1 the range). 设-01 (ARG1 the thing set up, ARG3 the location). 设有-01. 获-01. 发展-05. 转移-01. 顶替-01. 讲-01 / 操-01 (ARG0 the speaker, ARG1 the language). 无意-01 (ARG1 the event not intended). 告吹-00.
- 要求 X 做 Y (the person asked is named) → (要求-02 :ARG0 asker :ARG1 X :ARG2 (Y-event)). 要求 Y with no person asked (要求 调查 事件) → (要求-01 :ARG0 asker :ARG1 Y). 授权 发行 X → (授权-01 :ARG0 authorizer :ARG1 (发行-01 :ARG1 X)). Do not use 授权-02.
- Keep light verbs as written (发动-01, 遭到-01), but 进行 + the subject's own change drops 进行: 两台 进行 改组 → (改组-01 :ARG0 台), 进行 改革 → (改革-01 :ARG1 company). Action nouns with a participant or as a cause are predicates: 军政府 的 袭击 → (袭击-01 :ARG0 军政府), 政变 → 政变-01, 进攻 → 进攻-01, 巴士 服务 → 服务-01, 人道 援助 → (援助-01 :mod 人道), 援助 行动 → 行动-01, 救援 物资 → (物资 :mod (救援-01)), 临时 裁决 → 裁决-01, 遇袭 → 遇袭-00 (not 袭击-01), 事发 前 → (前 :op1 (事发-01)), not 发生-01 + 事件. Never use :possessor for the agent. Only bare documents and messages stay nouns (通知, 申请 as "the application", 观测).
- Property predication: an adjective or stative predicate is itself the event, never have-mod-91.
  - 与 A 不同 → (不同-01 :ARG0 (and :op1 A :op2 B)).
  - 雨势 大 → (大-01 :ARG0 雨势). 数目 有限 → 有限-01. 不 一样 → 一样-01 with `:polarity -`.
  - Length or measure 长度 为 一 小时 → identity-91 (ARG1 长度, ARG2 temporal-quantity).
- Superlatives: 最X → (have-degree-91 :ARG1 thing :ARG2 (X) :ARG3 (最)). 最大 股东 → (股东 :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最))). Never `:mod 最大`. 新高 → (have-degree-91 :ARG2 高 :ARG3 新).
- Frequencies:
  - X 年 一 遇 → (遇-01 :aspect habitual :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年)))).
  - 每天 播放 两次 → `:frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
  - 每晚 7 : 30 播放 → `:frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30)))`.
  - Plain 每天 → `:frequency (每天)`.
- Time spans:
  - 介乎 A 和 B → (介乎-01 :ARG0 thing :ARG1 (range :op1 (date-entity :time (h10m00)) :op2 (date-entity :time (h12m00)))).
  - Several times in one sentence → `:temporal (and :op1 date-entity :op2 ...)`. Never write several `:temporal` children on one node.
- Copulas:
  - 是, 为 and 即 → identity-91 (ARG1 X, ARG2 Y). NEVER have-role-91, 是-01 or have-mod-91. The last runs used have-role-91 for 城市 电视 是 加拿大 一间 收费 电视台, which is wrong: write (identity-91 :ARG1 company :ARG2 (电视台 :quant 1 :unit (间) :place (country 加拿大))).
  - Appositions and descriptions of a named entity: (org :name ... :ARG1-of (identity-91 :ARG2 (公司 :mod 子))).
- Abbreviations in parentheses go into the same name as a last op: 联合国 （ UN ） → (international-organization :name (name :op1 "联合国" :op2 "UN")). 人民 防卫军 （ PDF ） → (military :name (name :op1 "人民" :op2 "防卫军" :op3 "PDF")). （简称 X） → :ARG1-of (简称-01 :ARG2 ...).
  - X 位于 Y → (位于-01 :ARG0 X :ARG1 Y). Existence → exist-91 or 有-03. 原 属 X 的 牌照 → (牌照 :ARG0-of (属-02 :ARG1 X :mod (原))).
- Discourse connectives:
  - 但, 但是, 不过, 然而 and 虽然…但 → but-91 (ARG1 the first clause, ARG2 the contrasting clause). NEVER `and` or `and-contrast` for 但. Both runs got this wrong again.
  - 而 / 则 between parallel clauses → `and`.
  - 尽管 X → `:concession`.
  - 不是 X 而是 Y → and-but.
- Cause: 因为/由于 X，所以 Y, 因此, 令 and 致使 → (have-cause-91 :ARG1 Y the result :ARG2 X the cause). But 导致 written as the main verb stays a verb: X 导致 Y → (导致-01 :ARG1 X the cause :ARG2 Y the result), as in the gold of the Myanmar document. A bare 所以 Y giving a justification inside quoted speech (所以 我们 无法 提早 预告, 所以 没有 必要 …) and an explanatory 即 clause → (Y :ARG1-of (have-reason-91 :ARG2 X)). 由于 X 等 缘故，Y → (Y :cause (缘故 :ARG2-of (include-91 :ARG1 X))). For 有见于 X, Y the whole sentence is have-reason-91; do not write 有见于-00.
  - 除了 X 外, 亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 受 X 影响, Y → (Y :cause (影响-01 :ARG0 X)).
  - 于是, 然后, 随即 → consecutive. 并 and lists → `and`.
- Examples and lists: 例如 and X 等 Y → (Y :example (and :op1 X :op2 ...)), with no op for 等 and NEVER include-91: 微软 、 Google 等 科技 巨擎 → (巨擎 :mod (科技) :example (and :op1 company :op2 company)); 孟加拉 、 印度 和 泰国 等 邻国 → (邻国 :example (and :op1 country :op2 country :op3 country)); 谬杭 等 地区 → (地区 :example (county :name ...)). Both runs wrote include-91 with an 等 op again: wrong. Write 包括-01 (ARG0 the whole, ARG1 the parts) only when 包括 has its own subject: 这些 镇区 包括 所有 中心. When ，包括 X follows a noun or clause to add examples or members, there is no 包括-01: 一系列 反攻 ，包括 A 以及 B → (反攻 :ARG1-of (have-example-91 :ARG2 (and :op1 A :op2 B))). 数千 名 士兵 不战而降 ，包括 六 名 将军 → (不战而降-01 :ARG0 (and :op1 士兵 :op2 将军 :mod (包括))).
- Time words stay as Chinese concepts with `:op1`, attached by `:temporal`:
- 截至 date → (截至 :op1 date). 直至 下午 → (直至 :op1 (下午)). 7 日 起 → (起 :op1 (date-entity :day 7)). X 后 / 改组 后 → (后 :op1 (改组-01)). X 时 → (时 :op1 X). 初期 of an event → (初期 :op1 event).
  - Event 前 N 天 → (temporal-quantity :quant N :unit 天 :mod (前 :op1 event)). 两年 内 → (内 :op1 (temporal-quantity :quant 2 :unit (年))).
  - 现时, 当时, 当年, 后来, 随后 and 同时 → `:temporal (现时)` and so on.
  - Dynasties and eras are plain Chinese concepts. 民国 十三 年 → (民国 :year 十三).
  - Use date-entity only for Gregorian dates, and never invent a year the text lacks. 同年 秋季 → (date-entity :year 2001 :season (秋季)).
- Quantities: put `:quant` and `:unit` directly on the noun, with the classifier as written. Never drop the classifier. Money words used as units go the same way: 3 美元 金币 → (金币 :quant 3 :unit (美元)), 3 美分 邮票 → (邮票 :quant 3 :unit (美分)). Never write `:mod (monetary-quantity ...)` on a noun.
  - 一间 电视台 → (电视台 :quant 1 :unit (间)). 两条 频道 → :quant 2 :unit (条). 两项 交易 → :unit (项). 三套 电视剧 → :unit (套). 7 名 工作者 → :unit (名).
  - 3 次 空袭 → (空袭-01 :frequency 3 :unit 次).
- Large numbers with 万/亿, and fractions, are NEVER converted: 一亿五千万 港元 → (monetary-quantity :quant "一亿五千万" :unit 港元), 5.6 万元 → :quant 5.6 :unit (万元), 三分之一 and 千分之二 stay as written. Small plain numbers DO become digits: 五百 → 500, 两 → 2, 六 → 6, 一 → 1, 三 → 3, 一百 → 100 (run 2 wrote :quant "五百", "两", "六": wrong). Large counts of people REPLACE the 人 node with have-quant-91: 1760 万 人 需要 援助 → (需要-01 :ARG0 (s4h / have-quant-91 :ARG2 (s4q / 1760万) :unit (s4u / 人)) ...). Also 160 万 人, 4 万 多 人 → ARG2 (4万多) and 数万 人 → ARG2 (数万). Never write (人 :quant 1760万): both runs did, again.
  - Money spent: 斥资 X 收购 Y → (斥资-01 :ARG1 (收购-01 ...) :ARG2 monetary-quantity).
- Ordinals: 第一 辆 → (汽车 :ord (ordinal-entity :value 1 :unit 辆)). 首次 → :ord (ordinal-entity :value 1 :unit 次). （1 台） → (台 :ord (ordinal-entity :value 1)).
- Approximators stay as Chinese words: 约 100 → :quant (约 :op1 100). 至少 10 座 → :mod 至少. 超过 16 小时 → (超过-01 :ARG1 temporal-quantity). 不到 40 % → (不到-01 :ARG0 percentage-entity).
- Named entities: write one `:opN` per space-separated token, no more and no fewer. 加拿大 中文 电视 有限 公司 → five ops. 新 时代 电视 → "新" "时代" "电视". A single token stays one op even if it looks like two words: 中横公路 → (road :name (name :op1 "中横公路")), 苏花公路 → :op1 "苏花公路" ("中横" "公路" was wrong in both runs). Do not invent a country or province that the text does not mention.
- NE type choices:
  - TV stations, media groups and TV companies (城市 电视, 新 时代 集团, 亚洲 电视, TVBS) → company. A regulator (CRTC) → government-organization.
- A named individual → person, NOT individual-person: `(person :name (name :op1 "阿耀"))`. The gold used person in the docs on coins, on the DSE candidate and on the Pope; the runs still wrote individual-person. 维基 新闻 and other news outlets → newspaper.
  - Languages (普通话, 粤语, 国语, 中文, 韩语, 越南语) → `language` with a name, attached by `:medium`: 中文 电视台 → (电视台 :medium (language :name "中文")). 普通话 节目 → (节目 :medium language). 以 普通话 广播 → (广播-01 :medium language).
  - 台湾, 中国 大陆, 加东 and 加西 → country-region. 中国 → country. 香港 and 深圳 → city. 港府 → government-organization.
  - Programme and channel names → broadcast-program. Shopping centres and buildings → building. Streets → road. 天文台 → organization. 世界 中央 厨房 → international-organization. 加沙 → local-region. 大 温哥华 地区 → local-region, nested with :part-of (city :part-of local-region :part-of province).
- 缅军 and named armed groups (钦兰 国防军, 缅甸 国防军, 三兄弟 联盟, 若开 军部队) → military, with the head noun in the name. 以色列 国防军 → (armed-organization :name (name :op1 "国防军") :possessor (country :name (name :op1 "以色列"))): the country is not a name op. 以军 → (军队 :possessor (country :name (name :op1 "以色列"))). 哈马斯 → armed-organization. Named operations and wars → war, keeping the head noun: 1027 行动 → (war :name (name :op1 "1027" :op2 "行动")), 缅甸 内战 → (war :name (name :op1 "缅甸" :op2 "内战")). 联合国 and its agencies → international-organization. 民族 团结 政府 → (government-organization :name (name :op1 "民族" :op2 "团结" :op3 "政府")). 黑雨 and 台风 → natural-disaster. Nationality adjectives → nationality.
  - 以 「X」 的 名义 → `:mod (名义 :name (name :op1 ...))`.
- Office holders and relations:
  - (individual-person :name ... :ARG1-of (have-org-role-91 :ARG2 org :ARG3 title)). A bare role noun of an organization: (股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod 该))).
  - Kinship: 章建国 （即 章小蕙 之父） → (individual-person :ARG1-of (have-rel-role-91 :ARG2 (individual-person ...) :ARG3 (父))).
  - Never write `:mod (have-org-role ...)`.
- Purpose and adverbs:
  - 以便, 为了, 为, 以 and 用以 → `:purpose`.
  - Adverbs → `:mod` words on the event: 均, 一度, 又, 都, 也, 亦, 仍, 曾, 一直, 遂, 再次, 再度, 重新, 主要, 重点, 分别, 全面, 只, 已.
  - 大幅 → `:extent`. 相继, 逐渐, 轮流 and 集中 → `:manner`. 以 X 技术 / 以 卫星 技术 → `:instrument`. 以 有线 电视 接收, 以 同一 讯号 播放 → `:medium`.
- Possession: X 的 Y → (Y :possessor X). Membership → (工作者 :part-of 车队). A channel of a company → (频道 :part-of company) or :possessor.
- Aspect:
  - `habitual`: what a station or institution regularly does, as in 播放, 广播, 服务, 接收, 担任 主播 and 回放. Both runs wrongly used `activity` or `performance` for these. Customs and rules are also habitual.
  - `state`: descriptions and properties, identity-91, 设 as "has", 限于, 位于, 认为, 需要, 起步 and 有.
  - `performance`: single past actions (创办, 获, 申请, 宣布, 收购, 批, 迁至, 启, 改组).
  - `endeavor`: 计划 (the plan itself). The planned or applied-for event under 计划 or 申请 → `process`.
  - `activity`: ongoing undirected processes. `process`: 浸 and 倾泻 as happenings.
- Prices of a product: X ， 定价 N 美元 and X ... 价格 为 N 美元 → (X :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant N :unit (美元)))). Do not write a separate `and`-clause with 定价-01 or 为-01.
- Positional nouns (正面, 背面, 周围, 中间, 下方) give the place, not the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 (硬币) :ARG2 Y :place (正面)). X 的 正面 有 Y and 周围 有 Y → (have-91 :ARG1 X :ARG2 Y :place (正面)).
- Never write the separator · or other punctuation as a name op: 詹姆斯 · 巴顿 · 朗埃克 → (name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克"). A model name with its head noun is a product: M2 处理器 → (product :name (name :op1 "M2" :op2 "处理器")), Mac 电脑 → (product :name (name :op1 "Mac" :op2 "电脑")).
- Legislatures and state bodies are named: 国会 → (government-organization :name (name :op1 "国会")), 联邦 国会 → name ops "联邦" "国会", 美国 铸币局 → (government-organization :name (name :op1 "铸币局")) with the country as `:possessor`.
- X 是 为了 Y → (identity-91 :ARG1 X :purpose Y).
- Existential 有 meaning 'some': 有 学校 强制…, 有 学生 发 视频, 有 家长 投诉 → put (有) as :quant on the noun, (学校 :quant (s2q / 有)), and make the following verb the event. Never wrap the clause in 有-03.
- 随着 X, Y → Y :temporal (随着 :op1 X). 面对 X, Y → Y :condition (面对-01 :ARG1 X). Never make them `:cause`, `:topic` or a sibling `and` op.
- Earthquake magnitudes → (seismic-quantity :quant 7.2 :unit (级)). A named event keeps its head noun in the name: 恒春 地震 → (earthquake :name (name :op1 "恒春" :op2 "地震")).
- ALWAYS write have-org-role-91 (ARG1 holder, ARG2 organization, ARG3 title) and have-rel-role-91 (kinship), as the gold does, even though the specification lists -92. Never write -92: both runs did so again in the last document.
- HARD RULE, the biggest loss in EVERY document so far: EVERY node is `(variable / concept)`. That includes the root `and`, every abstract roleset (identity-91, have-reason-91, have-org-role-91, have-rel-role-91, have-degree-91, rate-entity-91), every date-entity, clock time, `ordinal-entity` and `temporal-quantity`, every unit and every modifier word. The last runs still wrote `:ARG1-of (have-org-role-91 :ARG2`, `:ARG1-of (have-degree-91 :ARG2`, `:unit (万元)`, `:mod (台铁)`, `:unit (间)`, `(and :op1` and `(date-entity :time (h23m30))`: all were lost. Write `:ARG1-of (s9r / have-org-role-91 ...)`, `:unit (s1u / 间)`, `(s28d / date-entity :time (s28h / h23m30))`. Never invent a concept, and never write `?` or other symbols in a role (`:ARG0-of?` is wrong). Variables are `s` + sentence number + letters/digits only (never `and20` or `地震-s12`). Define each variable ONCE in the document, in its own sentence, before you reuse it. After each graph, scan it: every `(` must be followed by a new variable and ` / `, and the parentheses must balance.
- Possession and existence: 拥有 / 有 meaning 'own' → (have-91 :ARG1 possessor :ARG2 possessum). Existential 有 (在 X 有 Y, 有 纪录) → (exist-91 :ARG1 X :ARG2 Y). X 有 N 人 需要 Z → (需要-01 :ARG0 people :ARG1 Z :place X), with no 有 node. Do not write 拥有-01 or 有-03 for these.
- Document-level triples point only to EVENT nodes (predicates and abstract rolesets) and, in :temporal, to date or time nodes. Never put a temporal or modal triple on an entity (人员, 狙击手, 地带, an organization or a person): run 2 did this throughout one document and left the real events with no parent. List every event variable of the sentence, including the embedded ones.
- More recorded predicates (PropBank): 改为-01 (ARG1 the thing changed, ARG2 what it becomes): 将 牌照 从 A 改为 B → (改为-01 :ARG1 牌照 :ARG2 B :source A). 收入 来自 X → (来自-01 :ARG0 收入 :ARG1 X), not :source. 购自-01 (ARG1 the goods, ARG2 the place bought from). 调往-01 / 掉 往 (ARG1 the thing moved, ARG2 the destination). 收费 as a modifier (收费 电视台) → :mod (x / 收费-01).
- Holidays → festival with a name: 圣诞 → (festival :name (name :op1 "圣诞")), 元旦 → festival, not a date-entity. A named facility keeps its head noun in the name: 竹篙湾 检疫 中心 → one name with three ops.
- Material words (银质, 铜质, 金质) → `:material`: (硬币 :material (s3x / 银质)), not :mod.
- Two clauses with no connective that report events in time order (X 于 1889 年 停产 ， 国会 在 次年 中止…; 染疫 ， 不得不 … 渡过 圣诞; 反对派 开始 联合 起来 ， 向 军政府 发起 进攻; 行动 停火 后 继续 进行 ， 谬杭 … 落入 若开 军部队 之 手; 受伤 送院) → `consecutive`, not `and`.
- Cleft 是…的: X 是 由 Y 设计 、 … 生产 的 一种 Z → the verb is the root, with no identity-91 or `and`: (设计-01 :ARG0 Y :ARG1 X …), and the other relative-clause verbs go on X via :ARG1-of.
- A description noun followed by a quoted or abbreviated name (首款 增强 现实 装置 “Apple Vision Pro”, 虚拟 现实 VR) → the description noun is the head, and the name hangs off it: (装置 :mod (首款) :ARG1-of (identity-91 :ARG2 (product :name ...))). 首款 stays one :mod concept, not an ordinal-entity.
- 中国 政府 → (government-organization :name (name :op1 "政府") :possessor (country :name (name :op1 "中国"))). 部分 地方 政府 → (government-organization :name (name :op1 "政府") :mod (地方) :quant (部分)).
- Use the verb that is written, never a synonym or an inferred predicate: 外 着 → 着-01 (not 穿-01). 气温 急骤 至 3.3 度 → 急骤-01 and 至-02 (not 降-01 or 降温-02, which the text does not contain).
- 根据 X ， Y and 据 X 显示 … → X attaches to the main event Y (根据 这份 声明 ， Y → Y :place (声明 :mod (这份))). Never write a separate `and` clause with 根据-00.
- 婚姻 是 一 男 一 女 之间, and 视 婚姻 为 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant (一)) :op2 (女 :quant (一)))) :ARG2 (婚姻)), not identity-91. Keep 一 as a word.
- A local bureau named with its city (广州 市 教育局, 泉州 教育局) → (教育局 :place (city :name (name :op1 "广州" ...))). Do not make the bureau a named government-organization, and do not use :possessor for the city.
- A sentence that opens with 例如 → (have-example-91 :ARG2 (the clause)), not `:mod 例如`.
- Connectives inside reported speech stay inside the content: X 表示 ， A ， 因为 B → (表示-01 :ARG0 X :ARG1 (A with the cause B inside)). Never put have-cause-91 or but-91 above the reporting verb when only the quoted content holds the connective.
- 开始 X and 继续 X: X is the head and the aspectual verb hangs off it: 反对派 开始 联合 → (联合-01 :ARG0 反对派 :ARG1-of (开始-01)). 缅军 开始 面临 问题 → (面临-01 ... :ARG1-of (开始-01)). 继续 进行 → (进行-01 :ARG1-of (继续-01)). 无需 / 不用 X → X with :polarity - and no 需要 or 无需 node: 大部分 上班族 无需 上班 → (上班-01 :ARG0 上班族 :polarity -). 恰逢 X → :temporal (恰逢 :op1 X), not 恰逢-00 as a clause.
- Timeless states inside a news sentence also get `(present-reference :overlap e)`, not a chain to the past event: X 年 一 遇 (遇-01), 位于 (a station is in 罗湖), 一 河 之 隔 (隔-01 :ARG0 深圳 :ARG1 (河 :quant 1)). Never drop 隔-01: both runs did.
- More PropBank senses: 写道-01 (ARG0 the writer, ARG1 the content; not 写-01). 停课-01 (ARG0 the school: (停课-01 :ARG0 学校); not 停课-00). 上班-01 (ARG0 the worker). 拥有 → have-91 (run 2 still wrote 拥有-01).

## Edits so far (most recent last)

- applied modify: run 2 used multi-sentence for a two-sentence line; gold used and
- applied modify: runs again left have-org-role-91, have-degree-91 and units without variables
- applied modify: both runs split one-token road names into two ops
- applied modify: runs used 视-02 despite the note; run 1 wrote 罹难-00 and 受伤-00 where PropBank senses exist
- applied add: runs replaced 着 with 穿 and invented 降-01 / 降温-02
- applied add: run 1 made 根据-00 a sibling clause; the gold attaches 声明 to the main event
- applied add: the gold uses exist-91 in doc 6 s2 and s7; the runs used identity-91 and the digit 1
- applied add: the gold has 教育局 :place city in four sentences; the runs used a name or :possessor
- applied add: doc 6 s13: the gold uses have-example-91; both runs wrote :mod 例如
- applied add: run 2 put have-cause-91 above 表示 in doc 6 s10
- applied modify: runs still wrote individual-person in doc 6, where the gold has person throughout
- applied modify: gold uses :contained for date→event throughout doc 8; runs wrote :overlap
- applied modify: run 2 kept small numbers as strings; both runs ignored have-quant-91 in doc 9
- applied modify: doc 9 gold keeps 导致-01; doc 8 gold uses have-reason-91 for 所以 in speech
- applied modify: doc 9 gold uses :example and have-example-91; runs used include-91 and 包括-01
- applied add: doc 9 and doc 8 gold; both runs made 开始, 继续, 无需 and 恰逢 the heads
- applied modify: runs dropped 直至 and 起 in doc 8
- applied modify: doc 9 s6, s16 and doc 8 s6 gold use consecutive; runs wrote and
- applied add: doc 8 gold puts 遇-01, 位于-01 and 隔-01 under present-reference
- applied add: runs wrote 写-01, 停课-00, 上班-00 and 拥有-01

The practice material is given to you in 5 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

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
(s1r / and
    :op1 (s1i / identity-91
        :ARG1 (s1a / 案
            :mod (s1y / 遇袭-00
                :ARG1 (s1c / 车队
                    :possessor (s1o / international-organization
                        :name (s1on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :aspect performance))
        :ARG2 (s1e / 事件
            :mod (s1k / 空袭-01
                :ARG0 (s1m / armed-organization
                    :name (s1mn / name :op1 "国防军")
                    :possessor (s1cn / country
                        :name (s1cnn / name :op1 "以色列")))
                :ARG1 s1c
                :instrument (s1d2 / 无人机)
                :quant 3
                :unit (s1u / 次)
                :mod (s1l / 连续)
                :temporal (s1dt / date-entity
                    :year 2024
                    :month 4
                    :day 1
                    :dayperiod (s1dp / 晚))
                :aspect performance))
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1c
        :ARG1 (s1ac / 援助-01
            :mod (s1h / 人道主义)
            :ARG1 (s1g / 粮食))
        :place (s1pl / city
            :name (s1pn / name :op1 "代尔拜莱赫")
            :mod (s1mid / 中部)
            :part-of (s1gz / local-region
                :name (s1gzn / name :op1 "加沙" :op2 "地带")))
        :temporal (s1t / 当时)
        :mod (s1z / 正在)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2c / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2r / 人道)
            :part-of (s2tr / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2x / 袭击-01
        :mod (s2z / 这场)
        :ARG1 s2tr
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3act / 行动-01
                :mod (s3ai / 援助-01
                    :mod (s3rn / 人道))
                :place (s3gz / local-region
                    :name (s3gn / name :op1 "加沙" :op2 "地带"))
                :possessor s3o
                :aspect performance)
            :aspect performance)
        :temporal (s3h / 后
            :op1 (s3f / 发生-01
                :ARG1 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3o
        :ARG1 (s3q / 饶恕-00
            :polarity -
            :ARG1 (s3and / and
                :op1 (s3ga / 作为-02
                    :ARG1 (s3gl / 粮食)
                    :ARG2 (s3wp / 武器
                        :mod (s3zz / 战争))
                    :aspect state)
                :op2 (s3jk / 袭击-01
                    :ARG1 (s3rx / 援助者
                        :mod (s3ren / 人道))
                    :aspect performance))
            :aspect state))
    :op3 (s3t / 表示-01
        :ARG0 (s3w / 领袖
            :mod (s3wr / 世界)
            :mod (s3gu / 各国))
        :ARG1 (s3ad / and
            :op1 (s3sh / 震惊-01
                :ARG0 (s3ka / 空袭-01
                    :aspect performance)
                :ARG1 s3w
                :aspect state)
            :op2 (s3cz / 谴责-01
                :ARG0 s3w
                :ARG1 (s3ke / 事件
                    :mod s3ka)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4r / but-91
    :ARG1 (s4and / and
        :op1 (s4cg / 承认-01
            :ARG0 (s4il / country
                :name (s4iln / name :op1 "以色列"))
            :ARG1 (s4zr / 责任)
            :mod (s4lk / 立刻)
            :aspect performance)
        :op2 (s4dao / 道歉-01
            :ARG0 s4il
            :aspect performance))
    :ARG2 (s4jc / 坚持-01
        :ARG0 s4il
        :ARG1 (s4i / identity-91
            :ARG1 (s4k / 空袭-01
                :mod (s4z / 这次)
                :aspect performance)
            :ARG2 (s4hc / have-cause-91
                :ARG1 (s4yi / 意外
                    :mod (s4bx / 不幸))
                :ARG2 (s4m / 以为-01
                    :ARG0 s4il
                    :ARG1 (s4mr / 混入-01
                        :ARG0 (s4cm / 成员
                            :mod (s4wz / 武装)
                            :part-of (s4hm / armed-organization
                                :name (s4hmn / name :op1 "哈马斯")))
                        :ARG1 (s4c2 / 车队)
                        :aspect performance)
                    :mod (s4wu / 误)
                    :aspect performance)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5a / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5w / war
            :name (s5wn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5y / 予以-01
        :ARG0 (s5is / country
            :name (s5isn / name :op1 "以色列"))
        :ARG1 (s5fa / 反击-01
            :ARG0 s5is
            :ARG1 s5w
            :aspect performance)
        :mod (s5sj / 随即)
        :aspect performance)
    :op3 (s5z / 宣战-01
        :ARG0 s5is
        :ARG1 s5h
        :aspect performance)
    :op4 (s5bf / 爆发-01
        :ARG1 (s5wr / war
            :name (s5wrn / name :op1 "以色列" :op2 "哈马斯" :op3 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6gz / local-region
        :name (s6gzn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒
        :mod (s6rw / 人为)
        :mod (s6d / 大))
    :temporal (s6h / 此后)
    :cause (s6r / 缘故
        :ARG2-of (s6in / include-91
            :ARG1 (s6bs / 封锁-01
                :ARG0 (s6is / country
                    :name (s6isn / name :op1 "以色列"))
                :ARG1 s6gz
                :aspect performance)
            :aspect state))
    :mod (s6z / 正)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7sd / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7u / 名)
        :mod (s7w / 工作)
        :part-of (s7org / international-organization
            :name (s7on / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处" :op9 "UNRWA")
            :ARG0-of (s7tp / 提供-01
                :ARG1 (s7ah / 援助-01
                    :mod (s7rh / 人道主义))
                :purpose (s7pm / 平民
                    :mod (s7gz / local-region
                        :name (s7gzn / name :op1 "加沙")))
                :aspect performance)))
    :place (s7act / 行动-01
        :aspect performance)
    :mod (s7yi / 已)
    :temporal (s7z / 截至
        :op1 (s7d / date-entity :year 2024 :month 4 :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / and
    :op1 (s8t / 通过-01
        :ARG0 (s8j / 法官
            :part-of (s8ic / international-organization
                :name (s8icn / name :op1 "联合国" :op2 "国际法院"))
            :ARG0-of (s8pc / 参与-01
                :ARG1 (s8sl / 审理-01
                    :ARG1 (s8ca / 案
                        :mod (s8sa / 南非)
                        :topic (s8fz / 犯下-01
                            :ARG0 (s8is / country
                                :name (s8isn / name :op1 "以色列"))
                            :ARG1 (s8zz / 罪
                                :mod (s8zc / 种族)
                                :mod (s8mj / 灭绝)))
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8rj / 裁决-01
            :mod (s8ln / 临时)
            :aspect performance)
        :mod (s8yz / 一致)
        :temporal (s8ts / temporal-quantity
            :quant 3
            :unit (s8tu / 天)
            :mod (s8ps / 前
                :op1 (s8sj / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s8yq / 要求-02
        :ARG0 s8j
        :ARG1 s8is
        :ARG2 (s8bz / 保证-01
            :ARG0 s8is
            :ARG1 (s8jr / 进入-01
                :ARG0 (s8wz / 物资
                    :mod (s8jz / 救援-01))
                :ARG1 (s8gz2 / local-region
                    :name (s8gz2n / name :op1 "加沙"))
                :manner (s8zj / 阻碍-01
                    :polarity -)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s8bz2 / 保证-01
        :ARG0 s8is
        :ARG1 (s8gy / 供应-01
            :ARG1 (s8sd / 水电)
            :affectee (s8sh / 生活
                :mod (s8jb / 基本))
            :place s8gz2
            :aspect performance)
        :aspect performance)
    :op4 (s8zk / 展开-01
        :ARG0 s8is
        :ARG1 (s8jy / 救援-01
            :mod (s8rh2 / 人道主义))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写-01
    :ARG0 (s9j / 裁决-01
        :mod (s9lt / 临时)
        :aspect performance)
    :ARG1 (s9ab / and-but
        :op1 (s9id / identity-91
            :polarity -
            :ARG1 (s9gz / local-region
                :name (s9gzn / name :op1 "加沙"))
            :ARG2 (s9cr / 危机
                :ARG1-of (s9mf / 面临-01
                    :ARG1 (s9dh / 饥荒
                        :mod (s9d / 大))
                    :aspect activity))
            :aspect state)
        :op2 (s9fa / 发生-01
            :ARG1 (s9dh2 / 饥荒
                :mod (s9d2 / 大))
            :mod (s9zz / 正在)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10o / 观察员
        :part-of (s10un / international-organization
            :name (s10unn / name :op1 "联合国")))
    :ARG1 (s10and / and
        :op1 (s10hc / have-cause-91
            :ARG1 (s10d / 死亡-01
                :ARG1 (s10p / 人
                    :quant 31)
                :mod (s10jj / 已经)
                :aspect performance)
            :ARG2 (s10or / or
                :op1 (s10y / 营养不良-00
                    :aspect state)
                :op2 (s10z / 脱水-00
                    :aspect state))
            :aspect state)
        :op2 (s10i / identity-91
            :ARG1 (s10q / 人
                :quant 27
                :mod (s10qz / 其中))
            :ARG2 (s10c / 儿童)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11id / identity-91
    :ARG1 (s11o / international-organization
        :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11org / 组织
        :mod (s11hm / 人道主义)
        :ARG1-of (s11c / 创办-01
            :ARG0 (s11j / individual-person
                :name (s11jn / name :op1 "何塞" :op2 "安德烈斯"))
            :ARG1 s11o
            :aspect performance))
    :aspect state)

# ::snt 12
# sentence level graph:
(s12k / 开火-01
    :ARG0 (s12sn / 狙击手
        :possessor (s12m / armed-organization
            :name (s12mn / name :op1 "国防军")
            :possessor (s12c / country
                :name (s12cn / name :op1 "以色列"))))
    :ARG1 (s12car / 汽车
        :possessor (s12o / international-organization
            :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
    :mod (s12e / 曾)
    :temporal (s12t / temporal-quantity
        :quant 2
        :unit (s12u / 天)
        :mod (s12b / 前
            :op1 (s12ev / 事发-01
                :aspect performance)))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 s13o
    :ARG1 (s13g / 粮食
        :quant (s13q / 约
            :op1 100)
        :unit (s13un / 公吨)
        :purpose (s13jz / 救援-01
            :mod (s13rj / 人道主义)))
    :source (s13ship / 货船
        :place (s13port / 港口
            :mod (s13bei / 北部)
            :part-of (s13gz / local-region
                :name (s13gzn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13b / 前
        :op1 (s13f / 发生-01
            :ARG1 (s13k / 空袭-01
                :aspect performance)
            :aspect performance)
        :quant 1
        :unit (s13h / 小时))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14y / 运送-01
    :ARG0 (s14lk / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14org / 组织
            :mod (s14gai / 该)))
    :ARG1 (s14wz / 物资
        :mod (s14jz / 救援-01))
    :temporal (s14ex / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15m / 命中-01
    :ARG0 (s15jun / 军队
        :possessor (s15ic / country
            :name (s15icn / name :op1 "以色列")))
    :ARG1 (s15car1 / 车
        :ord (s15or / ordinal-entity :value 1 :unit (s15u / 辆)))
    :instrument (s15dd / 导弹
        :mod (s15wr2 / 无人机)
        :mod (s15xx / 小型)
        :mod (s15jq / 精确)
        :mod (s15zz / 制导))
    :temporal (s15hou / 后
        :op1 (s15and / and
            :op1 (s15x / 卸下-01
                :ARG0 (s15cd / 车队)
                :ARG1 (s15lq / 粮食)
                :aspect performance)
            :op2 (s15l / 离-02
                :ARG0 s15cd
                :ARG1 (s15cw / 仓库)
                :aspect performance)))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16m / 命中-01
    :ARG0 (s16dd / 导弹)
    :ARG1 (s16car / 车
        :ord (s16or / ordinal-entity :value 2 :unit (s16u / 辆)))
    :temporal (s16h / 后
        :op1 (s16dr / 行驶-01
            :ARG0 s16car
            :duration (s16tq / temporal-quantity
                :quant (s16n / 数十)
                :unit (s16u2 / 秒钟)))
        :mod (s16ye / 也))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17q / 遭到-01
    :ARG0 (s17w / 工作者
        :quant 7
        :unit (s17un / 名)
        :mod (s17r / 人道)
        :part-of (s17tr / 车队))
    :ARG1 (s17k / 袭击-01
        :instrument (s17wr / 无人机)
        :ord (s17or / ordinal-entity :value 3 :unit (s17uu / 次))
        :aspect performance)
    :temporal (s17h / 后
        :op1 (s17j / 驶离-01
            :ARG1 (s17pl / 地点
                :mod (s17bf / 袭击)
                :ARG1-of (s17sa / 袭击-01)))
        :quant (s17dq / distance-quantity
            :quant 1.6
            :unit (s17kg / 公里)))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18c / 长达-00
    :ARG1 (s18d / 距离
        :mod (s18e / 逃离-00)
        :mod (s18k / 追杀-00))
    :ARG2 (s18q / distance-quantity
        :quant 2.43
        :unit (s18u / 公里))
    :temporal (s18g / 过程
        :mod (s18z / 中))
    :mod (s18jj / 几乎)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19xd / 下达-01
    :ARG0 (s19bm / 部门
        :ARG0-of (s19fz / 负责-00
            :ARG1 (s19bz / 保证-01
                :ARG1 (s19lu / 路线
                    :mod (s19jt / 交通)
                    :mod (s19an / 安全)))))
    :ARG1 (s19gj / 攻击-01
        :ARG1 (s19cz / 车队))
    :ARG2 (s19ca / 操作员
        :mod (s19wr3 / 无人机))
    :mod (s19hai / 还是)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / international-organization
        :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20f / 发动-01
        :ARG0 (s20ic / country
            :name (s20icn / name :op1 "以军"))
        :ARG1 (s20k / 袭击-01
            :ARG1 (s20cz / 车队))
        :concession (s20y / 印有-00
            :ARG0 (s20cm / 车顶
                :part-of (s20cz2 / 汽车))
            :ARG1 (s20bz / 标志
                :possessor (s20tt / 团体
                    :mod (s20gai / 该)))
            :mod (s20qk / 清楚)
            :aspect state)
        :place (s20dz / 地带
            :mod (s20qc / 去)
            :mod (s20cj / 冲突)
            :ARG1-of (s20kz / 控制-01
                :ARG0 s20ic)
            :aspect state)
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21and / and
    :op1 (s21f / 分析-01
        :ARG1 (s21im / 影像)
        :ARG0 (s21o / organization
            :name (s21on / name :op1 "啤令猫")
            :mod (s21dc / 调查)
            :mod (s21bd / 报导))
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21j / 具有-01
            :ARG0 (s21kk / 空袭-01
                :mod (s21zh / 这次))
            :ARG1 (s21tz / 特征
                :mod (s21is / 以色列)
                :mod (s21jz / 精准))
            :aspect state)
        :aspect performance)
    :op3 (s21i1 / identity-91
        :ARG1 (s21c1 / 坐标
            :mod (s21gp / 全球定位)
            :possessor (s21e1 / 空袭-01
                :ord (s21o1 / ordinal-entity :value 1 :unit (s21u1 / 次))))
        :ARG2 (s21co1 / and
            :op1 (angle-quantity
                :quant 31.4118
                :unit (s21d1 / 度)
                :mod (s21n1 / 北纬))
            :op2 (angle-quantity
                :quant 34.3231
                :unit (s21d2 / 度)
                :mod (s21e2 / 东经)))
        :aspect state)
    :op4 (s21i2 / identity-91
        :ARG1 (s21c2 / 坐标
            :possessor (s21e3 / 空袭-01
                :ord (s21o2 / ordinal-entity :value 2 :unit (s21u2 / 次))))
        :ARG2 (s21co2 / and
            :op1 (angle-quantity
                :quant 31.4168
                :unit (s21d3 / 度)
                :mod (s21n2 / 北纬))
            :op2 (angle-quantity
                :quant 34.3290
                :unit (s21d4 / 度)
                :mod (s21e4 / 东经)))
        :aspect state)
    :op5 (s21i3 / identity-91
        :ARG1 (s21c3 / 坐标
            :possessor (s21e5 / 空袭-01
                :ord (s21o3 / ordinal-entity :value 3 :unit (s21u3 / 次))))
        :ARG2 (s21co3 / and
            :op1 (angle-quantity
                :quant 31.4005
                :unit (s21d5 / 度)
                :mod (s21n3 / 北纬))
            :op2 (angle-quantity
                :quant 34.3115
                :unit (s21d6 / 度)
                :mod (s21e6 / 东经)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22f / 发生-01
    :ARG1 (s22e / 空袭-01
        :ord (s22o / ordinal-entity :value 2 :unit (s22u / 次))
        :aspect performance)
    :location-place-placeholder (s22p / 位置)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23z / 指定-01
    :ARG0 (s23is / country
        :name (s23isn / name :op1 "以色列"))
    :ARG1 (s23dl / 道路
        :quant 2
        :mod (s23tou / 头)
        :ARG1-of (s23yy / 遇袭-00
            :aspect performance))
    :ARG2 (s23ky / 道路
        :mod (s23rj / 人道主义)
        :mod (s23ky2 / 援助)
        :mod (s23kx / 可用))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24y / 移送-01
    :ARG0 (s24o2 / organization
        :name (s24on2 / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
    :ARG1 (s24w / 工作者
        :quant 7
        :unit (s24un / 名)
        :mod (s24rd / 人道)
        :ARG1-of (s24cz / 穿着-00
            :ARG1 (s24bz2 / 装备
                :mod (s24bh / 保护))
            :aspect state)
        :possessor (s24o / international-organization
            :name (s24on3 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
    :ARG2 (s24cit / city
        :name (s24cn / name :op1 "代尔" :op2 "拜莱赫")
        :mod (s24sh / 市))
    :ARG3 (s24hos / 医院
        :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院"))
    :purpose (s24jz / 抢救-01
        :ARG0 s24hos
        :ARG1 s24w
        :aspect performance)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25yt / 遗体)
    :ARG2 (s25yy / 医院
        :place (s25gz / local-region
            :name (s25gzn / name :op1 "加沙")
            :mod (s25nb / 南部)))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26y / 运回-01
    :ARG1 (s26yt / 遗体
        :possessor (s26p / 人员
            :quant 6
            :unit (s26u / 名)
            :mod (s26wz / 外籍)
            :mod (s26gz / 工作)))
    :ARG2 (s26gb / 原居国)
    :path (s26eg / country
        :name (s26egn / name :op1 "埃及"))
    :temporal (s26d / date-entity :month 4 :day 3)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27r / and
    :op1 (s27i1 / identity-91
        :ARG1 (s27p1 / person
            :quant 1
            :part-of (s27v / 遇难者
                :ARG0-of (s27y / 遇难-00
                    :aspect performance)))
        :ARG2 (s27p11 / person
            :mod (s27bl / 巴勒斯坦)
            :ARG1-of (s27j / 居-02
                :ARG1 (s27cit2 / city
                    :name (s27cn2 / name :op1 "拉法")
                    :part-of (s27gz / local-region
                        :name (s27gzn / name :op1 "加沙"))
                    :mod (s27nb / 南部))
                :aspect state))
        :aspect state)
    :op2 (s27p2 / person
        :quant 1
        :source (s27pl / country
            :name (s27pln / name :op1 "波兰")))
    :op3 (s27p3 / person
        :quant 1
        :source (s27au / country
            :name (s27aun / name :op1 "澳大利亚")))
    :op4 (s27f / have-91
        :ARG1 (s27p4 / person
            :quant 1)
        :ARG2 (s27gj / 国籍
            :mod (s27sc / 双重)
            :mod (s27us2 / and
                :op1 (country :name (name :op1 "美国"))
                :op2 (country :name (name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27p5 / person
        :quant 3
        :mod (s27lw / 另外)
        :source (s27uk / country
            :name (s27ukn / name :op1 "英国")))
    :op6 (s27s / 服役-00
        :ARG0 (s27gg / 工作者
            :quant 2
            :mod (s27ukk / 英国)
            :mod (s27rd2 / 人道))
        :place (s27mil / military
            :name (s27mn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27zc / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28y / 要求-01
    :ARG0 (s28jz / 家属
        :possessor (s28gg / 工作者
            :mod (s28rd / 人道)
            :source (s28au / country
                :name (s28aun / name :op1 "澳大利亚"))))
    :ARG1 (s28d / 调查-01
        :ARG1 (s28k / 涉及-01
            :ARG1 (s28sj / 事件)
            :ARG2 (s28zk / 罪行
                :mod (s28zz / 战争))
            :polarity umr-unknown
            :aspect state))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29j / 计划-01
    :ARG0 (s29o / international-organization
        :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s29x / 协调-01
        :ARG0 s29o
        :ARG1 (s29g / 供应-01
            :ARG0 s29o
            :ARG1 (s29lf / 粮食
                :quant 340
                :unit (s29un / 公吨))
            :ARG2 (s29pm / 平民
                :mod (s29gz2 / local-region
                    :name (s29gzn2 / name :op1 "加沙")))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1k)
               (s1k :overlap s1y)
               (s1k :overlap s1p)
               (s1k :overlap s1ac)
               (s1k :overlap s1i)
               (document-creation-time :before s2c)
               (s2c :before s2x)
               (s2c :overlap s2d)
               (document-creation-time :before s3a)
               (s3a :before s3f)
               (s3a :before s3ka)
               (s3a :overlap s3p)
               (s3a :overlap s3i)
               (s3a :overlap s3t)
               (s3a :overlap s3jk)
               (s3a :overlap s3q)
               (s3a :overlap s3ga)
               (s3a :overlap s3sh)
               (s3a :overlap s3cz)
               (s3a :overlap s3ai)
               (s3a :overlap s3act)
               (document-creation-time :before s4jc)
               (s4jc :before s4cg)
               (s4jc :before s4dao)
               (s4jc :before s4k)
               (s4jc :overlap s4i)
               (s4jc :overlap s4hc)
               (s4jc :overlap s4m)
               (s4jc :before s4mr)
               (document-creation-time :before s5d)
               (s5d :overlap s5a)
               (s5a :overlap s5y)
               (s5a :overlap s5z)
               (s5a :overlap s5bf)
               (s5a :overlap s5fa)
               (document-creation-time :overlap s6m)
               (s6m :before s6bs)
               (s6m :overlap s6in)
               (document-creation-time :before s7d)
               (s7d :overlap s7sd)
               (s7sd :overlap s7tp)
               (s7sd :overlap s7ah)
               (s7sd :overlap s7act)
               (document-creation-time :before s8t)
               (s8t :before s8sj)
               (s8t :overlap s8pc)
               (s8t :overlap s8sl)
               (s8t :overlap s8fz)
               (s8t :overlap s8yq)
               (s8t :overlap s8bz)
               (s8t :overlap s8bz2)
               (s8t :overlap s8gy)
               (s8t :overlap s8zk)
               (s8t :overlap s8jr)
               (document-creation-time :before s9w)
               (s9w :overlap s9j)
               (s9w :overlap s9id)
               (s9w :overlap s9mf)
               (s9w :overlap s9fa)
               (document-creation-time :before s10r)
               (s10r :before s10d)
               (s10r :overlap s10hc)
               (s10r :overlap s10i)
               (s10r :overlap s10y)
               (s10r :overlap s10z)
               (document-creation-time :overlap s11id)
               (s11id :before s11c)
               (s11id :overlap s11zl)
               (s11id :overlap s11tg)
               (s11id :overlap s11yx)
               (document-creation-time :before s12k)
               (s12k :after s12ev)
               (s12k :after s12tk)
               (s12k :overlap s12yq)
               (s12k :overlap s12bz)
               (document-creation-time :before s13x)
               (s13x :after s13f)
               (s13x :overlap s13jz)
               (document-creation-time :before s14y)
               (s14y :overlap s14q)
               (s14y :overlap s14w)
               (s14y :overlap s14c)
               (s14y :overlap s14hs)
               (s14y :overlap s14zu)
               (document-creation-time :before s15m)
               (s15m :before s15x)
               (s15m :overlap s15l)
               (s15m :overlap s15c)
               (s15m :overlap s15yd)
               (s15m :overlap s15tp)
               (s15m :overlap s15hj)
               (document-creation-time :before s16m)
               (s16m :before s16dr)
               (document-creation-time :before s17q)
               (s17q :overlap s17k)
               (s17q :overlap s17sd)
               (s17q :before s17j)
               (s17q :before s17y)
               (s17q :overlap s17t)
               (document-creation-time :overlap s18c)
               (s18c :overlap s18l)
               (s18c :overlap s18z)
               (s18c :overlap s18m1)
               (s18c :overlap s18m2)
               (document-creation-time :before s19xd)
               (s19xd :overlap s19d)
               (s19xd :overlap s19f)
               (s19xd :overlap s19h)
               (s19xd :overlap s19s)
               (s19xd :overlap s19l)
               (s19xd :overlap s19a)
               (s19xd :overlap s19p)
               (s19xd :overlap s19x)
               (s19xd :overlap s19bz)
               (s19xd :overlap s19gj)
               (document-creation-time :before s20z)
               (s20z :overlap s20f)
               (s20z :overlap s20k)
               (s20z :overlap s20y)
               (s20z :overlap s20c)
               (document-creation-time :before s21b)
               (s21b :overlap s21f)
               (s21b :overlap s21j)
               (s21b :overlap s21i1)
               (s21b :overlap s21i2)
               (s21b :overlap s21i3)
               (document-creation-time :before s22f)
               (s22f :overlap s22e)
               (document-creation-time :overlap s23z)
               (s23z :overlap s23yy)
               (document-creation-time :before s24y)
               (s24y :overlap s24cz)
               (s24y :overlap s24jz)
               (document-creation-time :before s25y)
               (document-creation-time :before s26d)
               (s26d :overlap s26y)
               (document-creation-time :before s27y)
               (s27y :overlap s27j)
               (s27y :overlap s27f)
               (s27y :overlap s27s)
               (document-creation-time :overlap s28y)
               (s28y :overlap s28d)
               (s28y :overlap s28k)
               (document-creation-time :before s29j)
               (s29j :overlap s29x)
               (s29x :overlap s29g))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1y)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s1ac)
            (author :full-affirmative s2c)
            (author :full-affirmative s2d)
            (author :full-affirmative s2x)
            (author :full-affirmative s3a)
            (author :full-affirmative s3p)
            (author :full-affirmative s3act)
            (author :full-affirmative s3ai)
            (author :full-affirmative s3f)
            (author :full-affirmative s3i)
            (author :full-negative s3q)
            (author :full-affirmative s3ga)
            (author :full-affirmative s3jk)
            (author :full-affirmative s3t)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3ka)
            (author :full-affirmative s3cz)
            (author :full-affirmative s4cg)
            (author :full-affirmative s4dao)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4i)
            (author :full-affirmative s4k)
            (author :full-affirmative s4hc)
            (author :full-affirmative s4m)
            (author :full-negative s4mr)
            (author :full-affirmative s5a)
            (author :full-affirmative s5y)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5z)
            (author :full-affirmative s5bf)
            (author :full-affirmative s6m)
            (author :full-affirmative s6bs)
            (author :full-affirmative s6in)
            (author :full-affirmative s7sd)
            (author :full-affirmative s7tp)
            (author :full-affirmative s7ah)
            (author :full-affirmative s7act)
            (author :full-affirmative s8t)
            (author :full-affirmative s8pc)
            (author :full-affirmative s8sl)
            (author :full-affirmative s8fz)
            (author :full-affirmative s8rj)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8bz2)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8jr)
            (author :full-affirmative s9w)
            (author :full-affirmative s9j)
            (author :full-negative s9id)
            (author :full-affirmative s9mf)
            (author :full-affirmative s9fa)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s10hc)
            (author :full-affirmative s10i)
            (author :full-affirmative s10y)
            (author :full-affirmative s10z)
            (author :full-affirmative s11id)
            (author :full-affirmative s11c)
            (author :full-affirmative s11zl)
            (author :full-affirmative s11tg)
            (author :full-affirmative s11yx)
            (author :full-affirmative s12k)
            (author :full-affirmative s12ev)
            (author :full-affirmative s12tk)
            (author :full-affirmative s12yq)
            (author :full-affirmative s12bz)
            (author :full-affirmative s13x)
            (author :full-affirmative s13f)
            (author :full-affirmative s13k)
            (author :full-affirmative s13jz)
            (author :full-affirmative s14y)
            (author :full-affirmative s14q)
            (author :full-affirmative s14w)
            (author :full-affirmative s14c)
            (author :full-affirmative s14hs)
            (author :full-affirmative s14zu)
            (author :full-affirmative s15m)
            (author :full-affirmative s15x)
            (author :full-affirmative s15l)
            (author :full-affirmative s15c)
            (author :full-affirmative s15yd)
            (author :full-affirmative s15tp)
            (author :full-affirmative s15hj)
            (author :full-affirmative s16m)
            (author :full-affirmative s16dr)
            (author :full-affirmative s17q)
            (author :full-affirmative s17k)
            (author :full-affirmative s17sd)
            (author :full-affirmative s17j)
            (author :full-affirmative s17y)
            (author :full-affirmative s17t)
            (author :full-affirmative s18c)
            (author :full-affirmative s18l)
            (author :full-affirmative s18z)
            (author :full-affirmative s18m1)
            (author :full-affirmative s18m2)
            (author :full-affirmative s19xd)
            (author :full-affirmative s19gj)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s20k)
            (author :full-affirmative s20y)
            (author :full-affirmative s20c)
            (author :full-affirmative s21f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s22f)
            (author :full-affirmative s22e)
            (author :full-affirmative s23z)
            (author :full-affirmative s24y)
            (author :full-affirmative s24cz)
            (author :full-affirmative s24jz)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26z)
            (author :full-affirmative s27y)
            (author :full-affirmative s27j)
            (author :full-affirmative s27f)
            (author :full-affirmative s27s)
            (author :full-affirmative s28y)
            (author :unspecified s28k)
            (author :full-affirmative s28d)
            (author :full-affirmative s29j)
            (author :full-affirmative s29x)
            (author :full-affirmative s29g))
    :coref ((s1c :same-entity s2tr)
            (s2tr :same-entity s4c2)
            (s4c2 :same-entity s19c)
            (s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s14org)
            (s14org :same-entity s20o)
            (s20o :same-entity s24o)
            (s24o :same-entity s29o)
            (s1cn :same-entity s4il)
            (s4il :same-entity s5is)
            (s5is :same-entity s6is)
            (s6is :same-entity s8is)
            (s8is :same-entity s12c)
            (s12c :same-entity s15ic)
            (s15ic :same-entity s20ic)
            (s1gz :same-entity s3gz)
            (s3gz :same-entity s6gz)
            (s6gz :same-entity s13gz)
            (s1k :same-event s2x)
            (s2x :same-event s3ka)
            (s3ka :same-event s4k)
            (s4k :same-event s8sj)
            (s8sj :same-event s12ev)
            (s12ev :same-event s13k)
            (s2d :same-event s17sd)
            (s2w :same-entity s17w)
            (s17w :same-entity s24w)
            (s1pl :same-entity s24cit)
            (s8rj :same-event s9j)
            (s27us2 :same-entity s28au))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1r / and
    :op1 (s1i / identity-91
        :ARG1 (s1a / 案
            :mod (s1x / 遇袭-00
                :ARG1 (s1c / 车队
                    :possessor (s1o / international-organization
                        :name (s1on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :place (s1g / local-region
                    :name (s1gn / name :op1 "加沙" :op2 "地带"))
                :aspect performance))
        :ARG2 (s1k / 空袭-01
            :ARG0 (s1m / armed-organization
                :name (s1mn / name :op1 "国防军")
                :possessor (s1ct / country
                    :name (s1ctn / name :op1 "以色列")))
            :ARG1 s1c
            :frequency 3
            :unit (s1u / 次)
            :instrument (s1d3 / 无人机)
            :manner (s1cx / 连续)
            :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1dp / 晚))
            :aspect performance)
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1c
        :ARG1 (s1f / 援助-01
            :mod (s1h / 人道)
            :ARG1 (s1fd / 粮食)
            :aspect performance)
        :place (s1z / city
            :name (s1zn / name :op1 "代尔拜莱赫")
            :mod (s1zm / 中部)
            :part-of s1g)
        :temporal (s1t / 当时)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG1 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2p / 人道)
            :part-of (s2c / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :mod (s2z / 这)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3s / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3zt / 暂停-01
            :ARG0 s3o
            :ARG1 (s3a / 行动-01
                :ARG1 (s3y / 援助-01 :mod (s3h / 人道) :aspect performance)
                :possessor s3o
                :place (s3l / local-region
                    :name (s3ln / name :op1 "加沙" :op2 "地带"))
                :aspect performance)
            :aspect performance)
        :temporal (s3hou / 后
            :op1 (s3f / 发生-01
                :ARG0 (s3ev / 事件
                    :mod (s3kn / 空袭-01 :aspect performance))
                :aspect performance))
        :aspect performance)
    :op2 (s3sh / 指出-01
        :ARG0 s3o
        :ARG1 (s3rs / 饶恕-01
            :polarity -
            :ARG1 (s3an / and
                :op1 (s3zw / 作为-01
                    :ARG1 (s3fd / 粮食)
                    :ARG2 (s3wq / 武器 :mod (s3wz / 战争))
                    :aspect performance)
                :op2 (s3ak / 袭击-01
                    :ARG1 (s3yz / 援助者 :mod (s3rh / 人道))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s3bm / 表示-01
        :ARG0 (s3lead / 领袖
            :mod (s3gg / 各国)
            :mod (s3sj / 世界))
        :ARG1 (s3an2 / and
            :op1 (s3sh2 / 震惊-01 :ARG1 s3lead :aspect state)
            :op2 (s3cz / 谴责-01 :ARG0 s3lead :ARG1 s3ev :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4and / and
        :op1 (s4a1 / 承认-01
            :ARG0 (s4i / country :name (s4in / name :op1 "以色列"))
            :ARG1 (s4bz / 责任)
            :aspect performance)
        :op2 (s4a2 / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 s4i
        :ARG1 (s4id / identity-91
            :ARG1 (s4air / 空袭-01
                :mod (s4zz / 这次)
                :aspect performance)
            :ARG2 (s4yc / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4d / 导致-01
                    :ARG0 (s4y / 以为-01
                        :ARG0 s4i
                        :ARG1 (s4h / 混-03
                            :ARG1 (s4m / 成员
                                :mod (s4wz / 武装)
                                :part-of (s4hm / armed-organization
                                    :name (s4hmn / name :op1 "哈马斯")))
                            :place (s4cc / 车队)
                            :aspect performance)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5w / war :name (s5wn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5and / and
        :op1 (s5yy / 予以-01
            :ARG0 (s5is / country :name (s5isn / name :op1 "以色列"))
            :ARG1 (s5fg / 反击-01
                :ARG0 s5is
                :aspect performance)
            :aspect performance)
        :op2 (s5zz / 宣战-01
            :ARG0 s5is
            :ARG1 s5h
            :aspect performance))
    :op3 (s5e / 爆发-01
        :ARG1 (s5w2 / war :name (s5w2n / name :op1 "以色列" :op2 "哈马斯" :op3 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6l / local-region :name (s6ln / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒
        :mod (s6rw / 人为)
        :mod (s6da / 大))
    :cause (s6z / 缘故
        :ARG2-of (s6inc / include-91
            :ARG1 (s6b / 封锁-01
                :ARG0 (s6is / country :name (s6isn / name :op1 "以色列"))
                :ARG1 s6l
                :aspect performance)))
    :temporal (s6t / 此后)
    :mod (s6zc / 正)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7d2 / 身亡-01
    :ARG1 (s7p / 人员
        :mod (s7gm / 工作)
        :quant 173
        :unit (s7u / 名)
        :part-of (s7org / international-organization
            :name (s7orn / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7jc / 简称-01
                :ARG2 (s7abbr / string-entity :value "UNRWA"))
            :ARG0-of (s7pt / 提供-01
                :ARG1 (s7yj / 援助-01
                    :mod (s7hm / 人道主义)
                    :aspect performance)
                :purpose (s7pl / 平民
                    :mod (s7g / local-region :name (s7gn / name :op1 "加沙")))
                :aspect performance)))
    :place (s7ac / 行动-01 :aspect performance)
    :temporal (s7z / 至
        :op1 (s7dd / date-entity :year 2024 :month 4 :day 2))
    :mod (s7yi / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / 通过-01
    :ARG0 (s8j / 法官
        :part-of (s8ic / international-organization
            :name (s8icn / name :op1 "联合国" :op2 "国际法院"))
        :ARG0-of (s8c / 参与-01
            :ARG1 (s8t / 审理-01
                :ARG1 (s8ca / 案
                    :ARG1-of (s8su / 诉-01
                        :ARG0 (s8sa / country :name (s8san / name :op1 "南非"))
                        :ARG1 (s8isr / country :name (s8isrn / name :op1 "以色列"))
                        :ARG2 (s8ch / 犯下-01
                            :ARG0 s8isr
                            :ARG1 (s8zz / 罪 :mod (s8gen / 种族灭绝))
                            :aspect performance)
                        :aspect performance))
                :aspect performance)
            :aspect performance))
    :ARG1 (s8lj / 裁决-01
        :mod (s8lin / 临时)
        :ARG1 (s8yq / 要求-02
            :ARG0 s8j
            :ARG1 s8isr
            :ARG2 (s8an / and
                :op1 (s8bz / 保证-01
                    :ARG0 s8isr
                    :ARG1 (s8jr / 进入-01
                        :ARG0 (s8wz / 物资 :mod (s8jy / 救援-01))
                        :ARG1 (s8gz / local-region :name (s8gzn / name :op1 "加沙"))
                        :manner (s8zh / 阻碍-01
                            :polarity -
                            :ARG1 (s8rn / 任何))
                        :aspect performance)
                    :aspect performance)
                :op2 (s8bz2 / 保证-01
                    :ARG0 s8isr
                    :ARG1 (s8gy / 供应-01
                        :ARG1 (s8sd / 水电)
                        :ARG2 s8gz
                        :mod (s8ji / 基本)
                        :aspect performance)
                    :aspect performance)
                :op3 (s8zk / 展开-01
                    :ARG0 s8isr
                    :ARG1 (s8rj / 救援 :mod (s8rj2 / 人道主义))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :manner (s8yy / 一致)
    :temporal (s8tq / temporal-quantity
        :quant 3
        :unit (s8day / 天)
        :mod (s8qf / 前
            :op1 (s8sf / 事发-01 :aspect performance)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9r / 裁决-01 :mod (s9ln / 临时))
    :ARG1 (s9an / and-but
        :op1 (s9id / identity-91
            :polarity -
            :ARG1 (s9g / local-region :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9cr / 危机
                :ARG1-of (s9m / 面临-01
                    :ARG0 s9g
                    :ARG1 (s9f / 饥荒 :mod (s9da / 大))
                    :aspect state))
            :aspect state)
        :op2 (s9fa / 发生-01
            :ARG0 (s9f2 / 饥荒 :mod (s9da2 / 大))
            :mod (s9zz / 正在)
            :aspect performance))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / and
    :op1 (s10b / 报告-01
        :ARG0 (s10ob / 观察员
            :part-of (s10un / international-organization
                :name (s10unn / name :op1 "联合国")))
        :ARG1 (s10ds / 死亡-01
            :ARG1 (s10p / person :quant 31 :unit (s10u / 人))
            :place (s10gz / local-region :name (s10gzn / name :op1 "加沙"))
            :cause (s10or / or
                :op1 (s10yy / 营养不良)
                :op2 (s10tl / 脱水-00))
            :mod (s10yj / 已经)
            :aspect performance)
        :aspect performance)
    :op2 (s10id / identity-91
        :ARG1 (s10c / person
            :quant 27
            :unit (s10u2 / 人)
            :part-of s10p)
        :ARG2 (s10k / 儿童)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11r / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / international-organization
            :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11org / 组织
            :mod (s11rj / 人道主义)
            :ARG1-of (s11cb / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11pnn / name :op1 "何塞" :op2 "安德烈斯")
                    :mod (s11zm / 著名)
                    :mod (s11cs / 厨师))
                :aspect performance))
        :aspect state)
    :op2 (s11zl / 致力于-01
        :ARG0 s11o
        :ARG1 (s11ty / 提供-01
            :ARG0 s11o
            :ARG1 (s11ff / 援助-01
                :mod (s11sw / 食品)
                :aspect performance)
            :purpose (s11gm / 灾民
                :ARG1-of (s11ys / 影响-01
                    :ARG0 (s11hz / or
                        :op1 (s11zr / 灾害 :mod (s11zrn / 自然))
                        :op2 (s11cc / 冲突 :mod (s11wz / 武装)))
                    :aspect performance))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12f / 开火-01
        :ARG0 (s12s / 狙击手
            :part-of (s12m / armed-organization
                :name (s12mn / name :op1 "国防军")
                :possessor (s12c / country :name (s12cn / name :op1 "以色列"))))
        :ARG1 (s12ca / 汽车
            :possessor (s12o / international-organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / temporal-quantity
            :quant 2
            :unit (s12ud / 天)
            :mod (s12e / 前
                :op1 (s12ev / 事发-01 :aspect performance)))
        :mod (s12zc / 曾)
        :aspect performance)
    :op2 (s12tk / 投诉-01
        :ARG0 s12o
        :ARG2 s12c
        :mod (s12lk / 立刻)
        :aspect performance)
    :op3 (s12yq / 要求-01
        :ARG0 s12o
        :ARG1 (s12bz / 保障-01
            :ARG1 (s12an / 安全
                :possessor (s12pw / 人员
                    :mod (s12gz / 工作)
                    :mod (s12rd / 人道)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13l / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13a / 约 :op1 100)
        :unit (s13uu / 公吨)
        :purpose (s13r / 救援-01
            :mod (s13h / 人道主义)
            :aspect performance))
    :source (s13b / 货船
        :source (s13p / 港口
            :mod (s13n / 北部)
            :part-of (s13lc / local-region
                :name (s13lcn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13t / temporal-quantity
        :quant 1
        :unit (s13u2 / 小时)
        :mod (s13pf / 前
            :op1 (s13f / 发生-01
                :ARG0 (s13k / 空袭-01 :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14f / 前往-01
    :ARG0 (s14t / 货车
        :quant 1
        :unit (s14ub / 辆)
        :possessor (s14o / 组织 :mod (s14gai / 该))
        :ARG0-of (s14yn / 运送-01
            :ARG1 (s14w / 物资 :mod (s14jy / 救援-01))
            :aspect performance))
    :ARG1 (s14wh / 仓库
        :place (s14dz / city :name (s14dzn / name :op1 "代尔拜莱赫"))
        :purpose (s14cc / 存放-01
            :ARG1 (s14gr / 粮食 :mod (s14jy2 / 救援-01))
            :aspect performance))
    :manner (s14hs / 护送-01
        :ARG1 (s14cw / 车队
            :ARG1-of (s14zc / 组成-01
                :ARG1 (s14ca / 汽车 :quant 3 :unit (s14ub2 / 辆))))
        :aspect performance)
    :temporal (s14er / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15h / 命中-01
        :ARG0 (s15dd / 导弹 :mod (s15xx / 小型) :mod (s15jq / 精确) :mod (s15zd / 制导))
        :instrument (s15wr / 无人机
            :possessor (s15jd / 军队
                :possessor (s15ct / country :name (s15ctn / name :op1 "以色列"))))
        :ARG1 (s15c1 / 汽车 :ord (s15o1 / ordinal-entity :value 1 :unit (s15ub / 辆)))
        :mod (s15sx / 首先)
        :temporal (s15hou / 后
            :op1 (s15xa / 卸下-01
                :ARG0 (s15cd / 车队)
                :ARG1 (s15lg / 粮食)
                :aspect performance))
        :aspect performance)
    :op2 (s15mv / 移动-01
        :ARG1 (s15sv / 人员 :ARG1-of (s15cz / 存活-01))
        :goal (s15c2 / 车 :ord (s15o2 / ordinal-entity :value 2 :unit (s15ub2 / 辆)))
        :aspect performance)
    :op3 (s15tp / 逃跑-01 :ARG0 s15sv :aspect performance)
    :op4 (s15hj / 呼救-01
        :ARG0 s15sv
        :ARG1 (s15sup / 上级)
        :medium (s15wx / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16h / 命中-01
        :ARG0 (s16dd / 导弹)
        :ARG1 (s16c2 / 车 :ord (s16o2 / ordinal-entity :value 2 :unit (s16ub / 辆)))
        :mod (s16al / 也)
        :temporal (s16hou / 后
            :op1 (s16xz / 行驶-01
                :ARG0 s16c2
                :duration (s16tq / temporal-quantity
                    :quant (s16sh / 数十)
                    :unit (s16mi / 秒钟))
                :aspect performance))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 (s16wz / 位置
            :ARG1-of (s16jd / 击毁-01
                :ARG1 (s16c1 / 汽车 :ord (s16o1 / ordinal-entity :value 1 :unit (s16ub2 / 辆)))
                :aspect performance))
        :ARG1 s16c1
        :ARG2 (s16dq / distance-quantity
            :quant (s16ap / 约 :op1 900)
            :unit (s16mm / 米))
        :mod (s16jn / 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17r / and
    :op1 (s17b / but-91
        :ARG1 (s17m / 移动-01
            :ARG1 (s17sv / 幸存者)
            :goal (s17c3 / 汽车 :ord (s17o3 / ordinal-entity :value 3 :unit (s17u3 / 辆)))
            :mod (s17jx / 继续)
            :aspect performance)
        :ARG2 (s17e / 遭到-01
            :ARG0 s17sv
            :ARG1 (s17ak / 袭击-01
                :ARG0 (s17wr / 无人机)
                :ord (s17o4 / ordinal-entity :value 3 :unit (s17cc / 次))
                :aspect performance)
            :temporal (s17hou / 后
                :op1 (s17dv / 驶离-01
                    :ARG0 s17sv
                    :ARG1 (s17c2 / 车 :ord (s17o2b / ordinal-entity :value 2 :unit (s17u2 / 辆)))
                    :extent (s17dq / distance-quantity
                        :quant (s17ap2 / 约 :op1 1.6)
                        :unit (s17mi2 / 公里))
                    :aspect performance))
            :aspect performance)
        :aspect performance)
    :op2 (s17sy / 身亡-01
        :ARG1 (s17w / 工作者
            :quant 7
            :unit (s17u4 / 名)
            :mod (s17p / 人道)
            :mod (s17qq / 全员)
            :part-of (s17cz / 车队))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18l / 长-01
        :ARG1 (s18jl / 距离
            :mod (s18zz / 整个)
            :mod (s18tq / 逃离-01))
        :extent (s18dq / distance-quantity :quant 2.43 :unit (s18mi / 公里))
        :aspect state)
    :op2 (s18m / 命中-01
        :ARG1 (s18cars / 车 :mod (s18jh / 几乎) :mod (s18mei / 每) :unit (s18ub3 / 辆))
        :manner (s18ac / 精确)
        :aspect performance)
    :op3 (s18n / 命中-01
        :ARG1 (s18c2 / 车 :ord (s18o2 / ordinal-entity :value 2 :unit (s18ub2 / 辆)))
        :mod (s18gg / 更)
        :manner (s18zj / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / but-91
    :ARG1 (s19a / and
        :op1 (s19d / 得到-01
            :ARG0 (s19m / 军队
                :possessor (s19c / country :name (s19cn / name :op1 "以色列")))
            :ARG1 (s19i / 情报)
            :aspect performance)
        :op2 (s19f / 发现-01
            :ARG0 s19m
            :ARG1 (s19ar / 人员
                :quant 1
                :unit (s19ua / 名)
                :mod (s19wz / 武装)
                :ARG1-of (s19cz / 持有-01
                    :ARG1 (s19gun / 枪械)
                    :aspect state))
            :temporal (s19ds / 当时)
            :aspect performance)
        :op3 (s19st / 停留-01
            :ARG0 s19ar
            :ARG1 (s19wh / 仓库)
            :aspect state))
    :ARG2 (s19b / and
        :op1 (s19l / 离开-01
            :ARG0 (s19cy / 车队
                :possessor (s19o / international-organization
                    :name (s19on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19wh
            :manner (s19ax / 按照-01
                :ARG1 (s19rt / 路线
                    :ARG1-of (s19ap / 批准-01
                        :ARG0 s19c
                        :aspect performance)))
            :aspect performance)
        :op2 (s19q / 下达-01
            :ARG0 (s19bm / 部门
                :ARG0-of (s19fz / 负责-01
                    :ARG1 (s19qa / 确保-01
                        :ARG1 (s19rz / 安全
                            :possessor (s19tr / 路线)))))
            :ARG1 (s19mm / 命令 :mod (s19atk / 攻击-01 :aspect performance))
            :ARG2 (s19op / 操作员 :mod (s19wj / 无人机))
            :mod (s19hv2 / 还是)
            :aspect performance))
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20r / 指出-01
    :ARG0 (s20o / international-organization
        :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20c / have-concession-91
        :ARG1 (s20fire / 发动-01
            :ARG0 (s20jm / 军队
                :possessor (s20ism / country :name (s20isn / name :op1 "以色列")))
            :ARG1 (s20xx / 袭击-01
                :ARG1 (s20cz / 车队))
            :place (s20zd / 地带
                :mod (s20qu / 去)
                :mod (s20ct2 / 冲突)
                :ARG1-of (s20kz / 控制-01
                    :ARG0 s20jm
                    :aspect state))
            :aspect performance)
        :concession (s20yn / 印有-01
            :ARG0 (s20bl / 标志
                :possessor (s20tt / 团体 :mod (s20gai / 该)))
            :ARG1 (s20vb / and
                :op1 (s20ct / 车顶
                    :part-of (s20cx / 汽车 :part-of s20cz))
                :op2 (s20sd / 侧面 :part-of s20cx))
            :manner (s20qc / 清楚)
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21r / and
    :op1 (s21b / 报导-01
        :ARG0 (s21org / organization
            :name (s21orn / name :op1 "啤令猫")
            :mod (s21dc / 调查)
            :ARG0-of (s21ana / 分析-01
                :ARG1 (s21img / 影像)
                :aspect performance))
        :ARG1 (s21hx / 具有-01
            :ARG0 (s21k / 空袭-01 :mod (s21zh / 这次) :aspect performance)
            :ARG1 (s21tz / 特征
                :possessor (s21ks / 空袭-01
                    :ARG0 (s21ch / country :name (s21chn / name :op1 "以色列"))
                    :mod (s21jz / 精准)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op2 (s21i1 / identity-91
        :ARG1 (s21c1 / 坐标
            :mod (s21x1 / 全球)
            :mod (s21x2 / 定位)
            :possessor (s21a1 / 空袭-01
                :ord (s21oa1 / ordinal-entity :value 1)
                :aspect performance))
        :ARG2 (s21cc1 / 坐标
            :mod (s21bw1 / 北纬 :quant 31.4118)
            :mod (s21dy1 / 东经 :quant 34.3231))
        :aspect state)
    :op3 (s21i2 / identity-91
        :ARG1 (s21c2 / 坐标
            :possessor (s21a2 / 空袭-01
                :ord (s21oa2 / ordinal-entity :value 2)
                :aspect performance))
        :ARG2 (s21cc2 / 坐标
            :mod (s21bw2 / 北纬 :quant 31.4168)
            :mod (s21dy2 / 东经 :quant 34.3290))
        :aspect state)
    :op4 (s21i3 / identity-91
        :ARG1 (s21c3 / 坐标
            :possessor (s21a3 / 空袭-01
                :ord (s21oa3 / ordinal-entity :value 3)
                :aspect performance))
        :ARG2 (s21cc3 / 坐标
            :mod (s21bw3 / 北纬 :quant 31.4005)
            :mod (s21dy3 / 东经 :quant 34.3115))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22r / and
    :op1 (s22a / 相隔-01
        :ARG0 (s22p2 / 位置
            :possessor (s22k / 空袭-01
                :ord (s22o2 / ordinal-entity :value 2)
                :aspect performance))
        :ARG1 (s22p1 / 位置
            :possessor (s22k1 / 空袭-01
                :ord (s22o1 / ordinal-entity :value 1)
                :aspect performance))
        :extent (s22dq / distance-quantity :quant 800 :unit (s22mi / 米))
        :aspect state)
    :op2 (s22g / 隔-01
        :ARG0 (s22p3 / 位置
            :possessor (s22k3 / 空袭-01
                :ord (s22o3 / ordinal-entity :value 3)
                :aspect performance))
        :ARG1 (s22p4 / 位置 :possessor s22k)
        :extent (s22dq2 / distance-quantity :quant 1.6 :unit (s22mi2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23r / and
    :op1 (s23h / 获-01
        :ARG0 (s23rd / 道路
            :part-of (s23p1 / 地点
                :ARG1-of (s23yx / 遇袭-00
                    :ord (s23ov / ordinal-entity :value 2))))
        :ARG1 (s23zd / 指定-01
            :ARG0 (s23il / country :name (s23iln / name :op1 "以色列"))
            :ARG1 s23rd
            :ARG2 (s23ac / 道路
                :purpose (s23ae / 援助-01
                    :mod (s23rh / 人道主义)
                    :aspect performance))
            :aspect performance)
        :source (s23oc / organization
            :name (s23ocn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "OCHA"))
        :aspect performance)
    :op2 (s23wz / 位于-01
        :ARG0 (s23dd / 地点
            :ARG1-of (s23ee / 遇袭-00
                :ord (s23o3 / ordinal-entity :value 3)))
        :ARG1 (s23ff / 旁边
            :part-of (s23gg / 公路 :mod (s23tt / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24r / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24red / organization
            :name (s24rn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24zb / 人道)
            :possessor (s24o / international-organization
                :name (s24on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1-of (s24cz / 穿着-01
                :ARG1 (s24bz / 装备 :mod (s24bh / 保护))))
        :ARG2 (s24hs / 医院
            :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :part-of (s24c / city
                :name (s24cn / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (s24rs / 抢救-01
            :ARG1 s24w
            :aspect performance)
        :aspect performance)
    :ARG2 (s24d / 身亡-01
        :ARG1 s24w
        :mod (s24zz / 全员)
        :mod (s24ff / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25r / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25h / 医院
        :part-of (s25r2 / local-region
            :name (s25rn / name :op1 "加沙")
            :mod (s25n / 南部)))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26r / and
    :op1 (s26a / 运回-01
        :ARG1 (s26b / 遗体
            :part-of (s26w / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26f / 外籍)
                :mod (s26g / 工作)))
        :ARG2 (s26c / 原居国)
        :path (s26e / country :name (s26en / name :op1 "埃及"))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (s26h / 葬-00
        :ARG1 (s26i / 雇员
            :mod (s26j / nationality :name (s26jn / name :op1 "巴勒斯坦")))
        :place (s26k / local-region :name (s26kn / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27r / and
    :op1 (s27a / identity-91
        :ARG1 (s27p / person :quant 1 :unit (s27u1 / 人) :part-of (s27w / 遇难者))
        :ARG2 (s27q / person
            :mod (s27n / nationality :name (s27nn / name :op1 "巴勒斯坦"))
            :ARG1-of (s27j / 居-02
                :ARG1 (s27lf / city
                    :name (s27lfn / name :op1 "拉法")
                    :part-of (s27ss / local-region
                        :name (s27sn / name :op1 "加沙")
                        :mod (s27nn2 / 南部)))
                :aspect state))
        :aspect state)
    :op2 (s27b / 来自-01
        :ARG0 (s27pp / person :quant 1 :unit (s27u2 / 人))
        :ARG1 (s27pl / country :name (s27pln / name :op1 "波兰"))
        :aspect state)
    :op3 (s27c / 来自-01
        :ARG0 (s27pa / person :quant 1 :unit (s27u3 / 人))
        :ARG1 (s27au / country :name (s27aun / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27d / 具有-01
        :ARG0 (s27pu / person :quant 1 :unit (s27u4 / 人))
        :ARG1 (s27nat / 国籍
            :mod (s27sh / 双重)
            :mod (s27us / nationality :name (s27usn / name :op1 "美国"))
            :mod (s27ca / nationality :name (s27can / name :op1 "加拿大")))
        :aspect state)
    :op5 (s27e / 来自-01
        :ARG0 (s27pe / person :quant 3 :unit (s27u5 / 人))
        :ARG1 (s27uk / country :name (s27ukn / name :op1 "英国"))
        :aspect state)
    :op6 (s27f / 服役-01
        :ARG0 (s27pw / person
            :quant 2
            :unit (s27u6 / 名)
            :mod (s27ev / 遇难)
            :mod (s27ukb / nationality :name (s27ukbn / name :op1 "英国"))
            :mod (s27zc / 曾))
        :place (s27mil / military
            :name (s27milnm / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28r / and
    :op1 (s28a / 要求-01
        :ARG0 (s28f / 家属
            :part-of (s28w / 工作者
                :mod (s28ps / 人道)
                :mod (s28au / nationality :name (s28aun / name :op1 "澳大利亚"))))
        :ARG1 (s28iv / 调查-01
            :ARG1 (s28ev / 事件)
            :aspect performance)
        :aspect performance)
    :op2 (s28b / 拒绝-01
        :ARG0 (s28f2 / 家属
            :part-of (s28w2 / 工作者
                :mod (s28ps2 / 人道)
                :mod (s28us / nationality :name (s28usn / name :op1 "美国"))
                :mod (s28ca / nationality :name (s28can / name :op1 "加拿大"))))
        :ARG1 (s28jx / 接受-01
            :ARG0 s28f2
            :ARG1 (s28dy / 道歉-01
                :ARG0 (s28il / country :name (s28iln / name :op1 "以色列")))
            :aspect performance)
        :aspect performance)
    :op3 (s28c / 要求-02
        :ARG0 s28f2
        :ARG1 (s28usa / country :name (s28usan / name :op1 "美国"))
        :ARG2 (s28stop / 停止-01
            :ARG1 (s28gv / 提供-01
                :ARG0 s28usa
                :ARG1 (s28wq / 武器)
                :ARG2 s28il
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29r / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29o / international-organization
            :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29gg / 供应-01
            :ARG0 s29o
            :ARG1 (s29fd / 粮食 :quant 340 :unit (s29u1 / 公吨))
            :ARG2 (s29pz / 平民
                :mod (s29gz / local-region :name (s29gzn / name :op1 "加沙")))
            :aspect performance)
        :aspect endeavor)
    :ARG2 (s29rr / and
        :op1 (s29xc / 折返-01
            :ARG0 (s29q / 船队
                :mod (s29hz / 货船)
                :ord (s29q2 / ordinal-entity :value 2 :unit (s29q3 / 队)))
            :ARG1 (s29cy / country :name (s29cyn / name :op1 "塞浦路斯"))
            :temporal (s29dd / date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (s29id / identity-91
            :ARG1 (s29ad / 粮食
                :quant (s29ap / 约 :op1 240)
                :unit (s29u2 / 公吨)
                :ARG1-of (s29yz / 运载-01
                    :ARG0 s29q
                    :aspect performance))
            :ARG2 (s29bt / 批
                :ord (s29o2 / ordinal-entity :value 2 :unit (s29u3 / 批))
                :part-of (s29aid / 援助-01
                    :ARG1 (s29fw / 粮)
                    :aspect performance))
            :aspect state)
        :op3 (s29ii / identity-91
            :ARG1 (s29fc / 粮食
                :quant 100
                :unit (s29u4 / 公吨)
                :ARG1-of (s29xj / 卸下-01
                    :source (s29pt / 港口
                        :mod (s29nb / 北部)
                        :part-of (s29gz2 / local-region
                            :name (s29gn / name :op1 "加沙")))
                    :temporal (s29tf / 前
                        :op1 (s29kk / 空袭-01
                            :mod (s29bc / 本次)
                            :aspect performance))
                    :aspect performance))
            :ARG2 (s29ba / 批
                :ord (s29o1 / ordinal-entity :value 1 :unit (s29u5 / 批)))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1k)
               (s1k :overlap s1i)
               (s1k :overlap s1x)
               (s1k :overlap s1p)
               (s1p :overlap s1f)
               (s1dt :overlap s1t)
               (document-creation-time :before s2d)
               (s2d :before s2a)
               (s2d :overlap s2h)
               (document-creation-time :before s3s)
               (s3s :before s3f)
               (s3s :overlap s3zt)
               (s3zt :overlap s3a)
               (s3a :overlap s3y)
               (s3f :overlap s3kn)
               (s3s :overlap s3sh)
               (s3sh :overlap s3rs)
               (s3sh :overlap s3zw)
               (s3sh :overlap s3ak)
               (s3s :overlap s3bm)
               (s3bm :overlap s3sh2)
               (s3bm :overlap s3cz)
               (document-creation-time :overlap s4k)
               (s4k :before s4a1)
               (s4k :before s4a2)
               (s4k :overlap s4id)
               (s4id :overlap s4air)
               (s4air :before s4y)
               (s4y :overlap s4h)
               (s4y :overlap s4d)
               (document-creation-time :before s5d)
               (s5d :overlap s5f)
               (s5f :after s5yy)
               (s5yy :overlap s5fg)
               (s5f :after s5zz)
               (s5f :after s5e)
               (s5f :after s6t)
               (document-creation-time :overlap s6m)
               (s6m :before s6b)
               (document-creation-time :before s7dd)
               (s7dd :overlap s7d2)
               (s7dd :overlap s7z)
               (s7d2 :overlap s7ac)
               (s7d2 :overlap s7pt)
               (s7pt :overlap s7yj)
               (document-creation-time :before s8r)
               (s8r :before s8t)
               (s8r :before s8c)
               (s8r :before s8su)
               (s8r :before s8ch)
               (s8r :overlap s8lj)
               (s8lj :overlap s8yq)
               (s8yq :overlap s8bz)
               (s8yq :overlap s8jr)
               (s8jr :overlap s8zh)
               (s8yq :overlap s8bz2)
               (s8yq :overlap s8gy)
               (s8yq :overlap s8zk)
               (s8r :before s8sf)
               (s8sf :before s8tq)
               (document-creation-time :overlap s9w)
               (s9w :overlap s9id)
               (s9id :overlap s9fa)
               (s9fa :overlap s9m)
               (document-creation-time :before s10b)
               (s10b :before s10ds)
               (s10b :overlap s10id)
               (document-creation-time :overlap s11zl)
               (s11zl :before s11cb)
               (s11zl :overlap s11ty)
               (s11ty :overlap s11ff)
               (s11zl :overlap s11ys)
               (s11zl :overlap s11i)
               (document-creation-time :before s12tk)
               (s12tk :before s12f)
               (s12tk :overlap s12yq)
               (s12tk :overlap s12bz)
               (s12tk :before s12ev)
               (document-creation-time :before s13l)
               (s13l :before s13f)
               (s13f :before s13t)
               (s13f :overlap s13k)
               (document-creation-time :before s14f)
               (s14f :after s14yn)
               (s14f :overlap s14hs)
               (s14f :after s14er)
               (document-creation-time :before s15h)
               (s15h :after s15xa)
               (s15h :overlap s15mv)
               (s15mv :overlap s15tp)
               (s15mv :overlap s15hj)
               (document-creation-time :before s16h)
               (s16h :overlap s16xz)
               (s16h :before s16jd)
               (s16h :overlap s16l)
               (document-creation-time :before s17m)
               (s17m :overlap s17e)
               (s17e :after s17dv)
               (s17m :before s17sy)
               (document-creation-time :before s18l)
               (s18l :overlap s18m)
               (s18m :overlap s18n)
               (document-creation-time :before s19d)
               (s19d :overlap s19f)
               (s19f :overlap s19st)
               (s19d :before s19l)
               (s19l :overlap s19q)
               (s19q :overlap s19atk)
               (document-creation-time :overlap s20fire)
               (s20fire :overlap s20xx)
               (s20fire :after s20yn)
               (s20fire :overlap s20kz)
               (document-creation-time :before s21b)
               (s21b :overlap s21hx)
               (s21b :overlap s21ana)
               (s21b :overlap s21i1)
               (s21i1 :overlap s21a1)
               (s21i2 :overlap s21a2)
               (s21i3 :overlap s21a3)
               (document-creation-time :before s22k)
               (s22k :before s22k1)
               (s22a :overlap s22g)
               (document-creation-time :before s23h)
               (s23h :overlap s23zd)
               (s23h :overlap s23wz)
               (document-creation-time :before s24m)
               (s24m :before s24rs)
               (s24m :overlap s24d)
               (s24cz :before s24m)
               (document-creation-time :before s25r)
               (document-creation-time :before s26a)
               (s26a :overlap s26h)
               (s26d :overlap s26a)
               (document-creation-time :before s27a)
               (s27a :overlap s27b)
               (s27a :overlap s27c)
               (s27a :overlap s27d)
               (s27a :overlap s27e)
               (s27a :overlap s27f)
               (document-creation-time :before s28a)
               (s28a :overlap s28b)
               (s28b :overlap s28jx)
               (s28a :overlap s28c)
               (s28c :overlap s28stop)
               (document-creation-time :overlap s29p)
               (s29p :overlap s29gg)
               (s29p :after s29xc)
               (s29xc :overlap s29id)
               (s29id :overlap s29ii)
               (s29ii :before s29xj))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1k)
            (author :full-affirmative s1x)
            (author :full-affirmative s1p)
            (author :full-affirmative s1f)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3s)
            (author :full-affirmative s3f)
            (author :full-affirmative s3zt)
            (author :full-affirmative s3a)
            (author :full-affirmative s3y)
            (author :full-affirmative s3kn)
            (author :full-affirmative s3sh)
            (author :full-negative s3rs)
            (author :full-affirmative s3zw)
            (author :full-affirmative s3ak)
            (author :full-affirmative s3bm)
            (author :full-affirmative s3sh2)
            (author :full-affirmative s3cz)
            (author :full-affirmative s4a1)
            (author :full-affirmative s4a2)
            (author :full-affirmative s4k)
            (author :full-affirmative s4id)
            (author :full-affirmative s4air)
            (author :full-affirmative s4y)
            (author :full-affirmative s4h)
            (author :full-affirmative s4d)
            (author :full-affirmative s5f)
            (author :full-affirmative s5yy)
            (author :full-affirmative s5fg)
            (author :full-affirmative s5zz)
            (author :full-affirmative s5e)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d2)
            (author :full-affirmative s7ac)
            (author :full-affirmative s7pt)
            (author :full-affirmative s7yj)
            (author :full-affirmative s8r)
            (author :full-affirmative s8c)
            (author :full-affirmative s8t)
            (author :full-affirmative s8su)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8lj)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8jr)
            (author :full-negative s8zh)
            (author :full-affirmative s8bz2)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8sf)
            (author :full-affirmative s9w)
            (author :full-negative s9id)
            (author :full-affirmative s9fa)
            (author :full-affirmative s9m)
            (author :full-affirmative s10b)
            (author :full-affirmative s10ds)
            (author :full-affirmative s10id)
            (author :full-affirmative s11zl)
            (author :full-affirmative s11cb)
            (author :full-affirmative s11ty)
            (author :full-affirmative s11ff)
            (author :full-affirmative s11ys)
            (author :full-affirmative s11i)
            (author :full-affirmative s12f)
            (author :full-affirmative s12tk)
            (author :full-affirmative s12yq)
            (author :full-affirmative s12bz)
            (author :full-affirmative s12ev)
            (author :full-affirmative s13l)
            (author :full-affirmative s13r)
            (author :full-affirmative s13f)
            (author :full-affirmative s13k)
            (author :full-affirmative s14f)
            (author :full-affirmative s14yn)
            (author :full-affirmative s14hs)
            (author :full-affirmative s14cc)
            (author :full-affirmative s15h)
            (author :full-affirmative s15xa)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15tp)
            (author :full-affirmative s15hj)
            (author :full-affirmative s16h)
            (author :full-affirmative s16xz)
            (author :full-affirmative s16jd)
            (author :full-affirmative s16l)
            (author :full-affirmative s17m)
            (author :full-affirmative s17e)
            (author :full-affirmative s17ak)
            (author :full-affirmative s17dv)
            (author :full-affirmative s17sy)
            (author :full-affirmative s18l)
            (author :full-affirmative s18m)
            (author :full-affirmative s18n)
            (author :full-affirmative s19d)
            (author :full-affirmative s19f)
            (author :full-affirmative s19st)
            (author :full-affirmative s19l)
            (author :full-affirmative s19q)
            (author :full-affirmative s19atk)
            (author :full-affirmative s20fire)
            (author :full-affirmative s20xx)
            (author :full-affirmative s20yn)
            (author :full-affirmative s20kz)
            (author :full-affirmative s21b)
            (author :full-affirmative s21hx)
            (author :full-affirmative s21ana)
            (author :full-affirmative s21i1)
            (author :full-affirmative s21a1)
            (author :full-affirmative s21i2)
            (author :full-affirmative s21a2)
            (author :full-affirmative s21i3)
            (author :full-affirmative s21a3)
            (author :full-affirmative s22a)
            (author :full-affirmative s22g)
            (author :full-affirmative s23h)
            (author :full-affirmative s23zd)
            (author :full-affirmative s23wz)
            (author :full-affirmative s24m)
            (author :full-affirmative s24rs)
            (author :full-affirmative s24d)
            (author :full-affirmative s24cz)
            (author :full-affirmative s25r)
            (author :full-affirmative s26a)
            (author :full-affirmative s26h)
            (author :full-affirmative s27a)
            (author :full-affirmative s27b)
            (author :full-affirmative s27c)
            (author :full-affirmative s27d)
            (author :full-affirmative s27e)
            (author :full-affirmative s27f)
            (author :full-affirmative s28a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28jx)
            (author :full-affirmative s28c)
            (author :full-affirmative s28stop)
            (author :full-affirmative s28gv)
            (author :full-affirmative s28dy)
            (author :full-affirmative s28iv)
            (author :full-affirmative s29p)
            (author :full-affirmative s29gg)
            (author :full-affirmative s29xc)
            (author :full-affirmative s29id)
            (author :full-affirmative s29ii)
            (author :full-affirmative s29xj))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s19o)
            (s19o :same-entity s20o)
            (s20o :same-entity s24o)
            (s24o :same-entity s29o)
            (s1c :same-entity s2c)
            (s2c :same-entity s4cc)
            (s4cc :same-entity s15cd)
            (s15cd :same-entity s17cz)
            (s1g :same-entity s3l)
            (s3l :same-entity s6l)
            (s6l :same-entity s9g)
            (s9g :same-entity s13lc)
            (s2w :same-entity s17w)
            (s17w :same-entity s24w)
            (s1z :same-entity s14dz)
            (s14dz :same-entity s24c)
            (s4i :same-entity s5is)
            (s5is :same-entity s6is)
            (s6is :same-entity s8isr)
            (s8isr :same-entity s12c)
            (s4hm :same-entity s5h)
            (s1k :same-event s3kn)
            (s3kn :same-event s4air)
            (s4air :same-event s13k)
            (s1k :same-event s8sf)
            (s16c2 :same-entity s18c2)
            (s16c2 :same-entity s17c2)
            (s15c1 :same-entity s16c1))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :place local-region; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房" ... (25 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; armed-organization :possessor country; 空袭-01 :quant 3; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚 ... (9 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队
  you have, the gold does not: 工作者 :unit 名; 名; 车队 :part 工作者; 身亡-01 :mod 全员; 全员; 袭击-01 :ARG1 车队; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 指出-01 :ARG1 饶恕-01; 饶恕-01; 饶恕-01 :ARG1 行为; 行为; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 饶恕-01 :aspect state; 饶恕-01 :polarity -; 指出-01 :aspect performance ... (12 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 援助-01 :mod 人道; 行动-01 :aspect performance; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 指出-01 :ARG1 饶恕-00; 饶恕-00; 饶恕-00 :polarity -; 饶恕-00 :ARG1 and; 作为-02 :ARG1 粮食; 作为-02 :ARG2 武器; 饶恕-00 :aspect state; and :op3 表示-01; 领袖 :mod 世界 ... (10 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; identity-91 :ARG2 意外; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯 ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; identity-91 :ARG2 have-cause-91; have-cause-91; have-cause-91 :ARG1 意外; have-cause-91 :ARG2 以为-01; 成员 :mod 武装; 武装; armed-organization :part 成员; armed-organization; armed-organization :name name; name ... (5 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01 :ARG1 event; event; event :name name; consecutive :op2 and; and :op1 予以-01; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: and :op1 发动-01; 发动-01 :ARG1 war; and :op2 予以-01; 反击-01 :ARG0 country; 反击-01 :ARG1 war; 予以-01 :mod 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG1 armed-organization; and :op4 爆发-01; war; war :name name; name :op2 "哈马斯"; name :op3 "战争"
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: 面临-01 :temporal 此后; 此后; include-91 :aspect state; 面临-01 :mod 正; 正; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG2 平民; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :temporal 至; 至 ... (3 more)
  you have, the gold does not: 人员 :mod 工作; 工作; international-organization :part 人员; name :op9 "UNRWA"; 提供-01 :purpose 平民; 平民 :mod local-region; 提供-01 :aspect performance; 身亡-01 :place 行动-01; 行动-01 :aspect performance; 身亡-01 :temporal 截至; 截至; 截至 :op1 date-entity
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; name :op1 "南非"; 诉-00 :ARG1 country; country; country :name name; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族 ... (30 more)
  you have, the gold does not: international-organization :part 法官; 审理-01 :ARG1 案; 案; 案 :mod 南非; 南非; 案 :topic 犯下-01; 罪 :mod 种族; 罪 :mod 灭绝; 灭绝; 案 :aspect performance; 法官 :ARG1 裁决-01; 裁决-01 :mod 临时; 临时; 法官 :mod 一致 ... (17 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01; 写道-01 :ARG1 and-but; and-but :op1 面临-01; 面临-01 :ARG0 local-region; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 写道-01 :aspect state
  you have, the gold does not: 写-01; 写-01 :ARG0 裁决-01; 写-01 :ARG1 and-but; and-but :op1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; identity-91 :aspect state; 发生-01 :ARG1 饥荒; 饥荒 ... (5 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; include-91 :ARG2 人; include-91; include-91 :ARG1 人; 死亡-01 :place local-region; local-region ... (3 more)
  you have, the gold does not: international-organization :part 观察员; 报告-01 :ARG1 and; and; and :op1 have-cause-91; have-cause-91; have-cause-91 :ARG1 死亡-01; 死亡-01 :mod 已经; 已经; have-cause-91 :ARG2 or; or :op1 营养不良-00; 营养不良-00; 营养不良-00 :aspect state; or :op2 脱水-00; 脱水-00 ... (5 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and; and :op1 identity-91; 创办-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; and :op1 厨师; 厨师; and :op2 老板 ... (40 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "安德烈斯"; 创办-01 :ARG1 international-organization
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; 投诉-01; 投诉-01 :ARG0 international-organization; 投诉-01 :ARG2 country; country ... (21 more)
  you have, the gold does not: 狙击手 :possessor armed-organization; armed-organization :possessor country; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; temporal-quantity :quant 2
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道 ... (13 more)
  you have, the gold does not: 卸下-01 :ARG0 s13o; 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 港口 :mod 北部; local-region :part 港口; local-region; local-region :name name; 卸下-01 :temporal 前; 发生-01 :ARG1 空袭-01; 前 :quant 1; 前 :unit 小时
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 前往-01; 前往-01 :ARG0 货车; 组织 :possessor 货车; 救援-01 :aspect process; 运送-01 :aspect activity; 前往-01 :ARG1 仓库; 仓库; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; city; city :name name ... (31 more)
  you have, the gold does not: 货车 :possessor 组织; 运送-01 :temporal 尔后; 尔后; 运送-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and :op2 离开-01; 离开-01; 离开-01 :ARG0 车队; 离开-01 :ARG1 仓库; 离开-01 :aspect performance; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 制导 :mod 精确; 军队 :possessor 导弹; country :possessor 军队; 命中-01 :ARG1 汽车; 汽车 ... (29 more)
  you have, the gold does not: 命中-01 :ARG0 军队; 军队 :possessor country; 命中-01 :ARG1 车; 命中-01 :instrument 导弹; 导弹 :mod 精确; 命中-01 :temporal 后; 后; 后 :op1 and; and :op2 离-02; 离-02; 离-02 :ARG0 车队; 离-02 :ARG1 仓库; 离-02 :aspect performance
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: and; and :op1 命中-01; 行驶-01 :aspect endeavor; and :op2 离-02; 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置; 位置; 击毁-01 :place 位置; 击毁-01; 击毁-01 :ARG1 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity ... (12 more)
  you have, the gold does not: 行驶-01 :ARG0 车; 后 :mod 也; 也
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01; 移动-01 :ARG0 幸存者; 幸存者; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 ... (30 more)
  you have, the gold does not: 遭到-01 :ARG0 工作者; 车队 :part 工作者; 袭击-01 :instrument 无人机; 驶离-01 :ARG1 地点; 地点 :mod 袭击; 袭击; 袭击-01 :ARG1 地点; 后 :quant distance-quantity; distance-quantity :quant 1.6
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and; and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state ... (25 more)
  you have, the gold does not: 长达-00; 长达-00 :ARG1 距离; 距离 :mod 逃离-00; 逃离-00; 距离 :mod 追杀-00; 追杀-00; 长达-00 :ARG2 distance-quantity; 长达-00 :temporal 过程; 过程 :mod 中; 长达-00 :mod 几乎; 长达-00 :aspect state
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name; name :op1 "以色列"; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91 ... (100 more)
  you have, the gold does not: 负责-00 :ARG0 部门; 负责-00; 负责-00 :ARG1 保证-01; 保证-01; 保证-01 :ARG1 路线; 路线 :mod 安全; 安全; 下达-01 :ARG1 攻击-01; 攻击-01 :ARG1 车队; 下达-01 :mod 还是; 还是
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; and; and :op1 车顶; and :op2 侧面; 侧面; 汽车 :possessor and; 车队 :part 汽车; 印有-01 :manner 清楚 ... (17 more)
  you have, the gold does not: 指出-01 :ARG1 发动-01; 发动-01 :ARG0 country; name :op1 "以军"; 发动-01 :concession 印有-00; 印有-00; 印有-00 :ARG0 车顶; 汽车 :part 车顶; 印有-00 :ARG1 标志; 标志 :possessor 团体; 印有-00 :mod 清楚; 印有-00 :aspect state; 发动-01 :place 地带; 地带; 地带 :mod 去 ... (6 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01 ... (35 more)
  you have, the gold does not: organization :mod 调查; 调查; organization :mod 报导; 报导; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :mod 以色列; 以色列; 特征 :mod 精准; 具有-01 :aspect state; and :op3 identity-91; identity-91 :ARG1 坐标 ... (66 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and; and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity; distance-quantity :quant 800; distance-quantity :unit "米" ... (18 more)
  you have, the gold does not: 发生-01; 发生-01 :ARG1 空袭-01; ordinal-entity :unit 次; 次; 发生-01 :location-place-placeholder 位置; 发生-01 :aspect performance
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 地点; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01 ... (43 more)
  you have, the gold does not: 道路 :quant 2; 道路 :mod 头; 头; 遇袭-00 :ARG1 道路; 道路 :mod 人道主义; 道路 :mod 援助; 援助; 道路 :mod 可用; 可用
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91; but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility; facility :name name; facility :part city; name :op1 "代尔拜莱赫"; but-91 :op2 不治身亡-01 ... (7 more)
  you have, the gold does not: 穿着-00 :ARG1 工作者; 装备 :mod 保护; 保护; 穿着-00 :aspect state; 工作者 :possessor international-organization; 移送-01 :ARG2 city; name :op1 "代尔"; name :op2 "拜莱赫"; city :mod 市; 市; 移送-01 :ARG3 医院; 医院; 医院 :name name; 抢救-01 :ARG0 医院 ... (1 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 医院 :place local-region; local-region :mod 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00; 葬-00 :ARG0 雇员; 雇员; 雇员 :mod country; country; country :name name ... (9 more)
  you have, the gold does not: 遗体 :possessor 人员; 人员 :mod 工作; 工作; 运回-01 :temporal date-entity
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and :op1 person; person :mod country; country; country :name name; name; name :op1 "巴勒斯坦"; 居-02 :ARG0 person; city :name name; name; name :op1 "拉法"; city :part 南部; 南部 :part local-region ... (58 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 person; 遇难者 :part person; 遇难-00 :ARG0 遇难者; 遇难-00; 遇难-00 :aspect performance; identity-91 :ARG2 person; person :mod 巴勒斯坦; 巴勒斯坦; 居-02 :ARG1 person; city :name s27name; s27name; s27name :op1 "拉法" ... (48 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and; and :op1 要求-01; 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :ARG0 事件; 涉及-01 :ARG1 罪行; 调查-01 :aspect performance; and :op2 and; and ... (66 more)
  you have, the gold does not: 家属 :possessor 工作者; 工作者 :source country; 调查-01 :ARG1 涉及-01; 涉及-01 :ARG1 事件; 涉及-01 :ARG2 罪行; 涉及-01 :polarity umr-unknown
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 计划-01; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor ... (111 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :mod local-region; 供应-01 :aspect performance; 协调-01 :aspect performance
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-negative 饶恕-01(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)) ... (298 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (空袭-01(s1) :overlap 援助-01(s1)); (空袭-01(s1) :overlap identity-91(s1)); (document-creation-time :before have-cause-91(s2)); (have-cause-91(s2) :before 袭击-01(s2)); (have-cause-91(s2) :overlap 身亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (宣布-01(s3) :before 空袭-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (宣布-01(s3) :overlap 袭击-01(s3)); (宣布-01(s3) :overlap 饶恕-00(s3)); (宣布-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 震惊-01(s3)); (宣布-01(s3) :overlap 谴责-01(s3)); (宣布-01(s3) :overlap 援助-01(s3)); (宣布-01(s3) :overlap 行动-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-negative 饶恕-00(s3)); (author :full-affirmative 震惊-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (local-region(s1) :same-entity local-region(s3)) ... (129 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界" ... (25 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; local-region :part city; identity-91 :ARG2 空袭-01; armed-organization :possessor country; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚 ... (7 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 身亡-01 :ARG0 工作者; 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 身亡-01 :ARG1 工作者; 工作者 :unit 名; 名; 车队 :part 工作者; 身亡-01 :mod 全员; 全员; 袭击-01 :mod 这; 这; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 饶恕-01 :ARG1 行为; 行为; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 作为-02 :aspect state; and :op3 and ... (10 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 行动-01 :ARG1 援助-01; 援助-01 :mod 人道; 援助-01 :aspect performance; 行动-01 :aspect performance; 宣布-01 :temporal 后; 事件 :mod 空袭-01; 饶恕-01 :ARG1 and; and :op1 作为-01; 作为-01; 作为-01 :ARG1 粮食; 作为-01 :ARG2 武器; 作为-01 :aspect performance; and :op3 表示-01 ... (8 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; 立刻; contrast-01 :op2 坚持-01; 以为-01 :ARG1 混入-01; 混入-01; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯 ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 以为-01 :ARG1 混-03; 混-03; 混-03 :ARG1 成员; 成员 :mod 武装; 武装; armed-organization :part 成员; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 混-03 :place 车队 ... (2 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG1 event; event; event :name name; 宣战-01 :ARG1 and; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: 发动-01 :ARG1 war; 反击-01 :ARG0 country; 宣战-01 :ARG1 armed-organization; war; war :name name; name :op2 "哈马斯"; name :op3 "战争"
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: 面临-01 :temporal 此后; 此后; 面临-01 :mod 正; 正
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01 :ARG0 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG2 平民; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 身亡-01 :ARG1 人员; 人员 :mod 工作; 工作; international-organization :part 人员; 简称-01 :ARG2 string-entity; string-entity; string-entity :value "UNRWA"; 援助-01 :aspect performance; 提供-01 :purpose 平民; 平民 :mod local-region; 提供-01 :aspect performance; 身亡-01 :place 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 种族; 灭绝-01 :aspect performance ... (23 more)
  you have, the gold does not: international-organization :part 法官; 审理-01 :ARG1 案; 案; 诉-01 :ARG1 案; 诉-01; 诉-01 :ARG0 country; 诉-01 :ARG1 country; 诉-01 :ARG2 犯下-01; 罪 :mod 种族灭绝; 种族灭绝; 诉-01 :aspect performance; 裁决-01 :mod 临时; 临时; 裁决-01 :ARG1 要求-02 ... (17 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; 发生-01 :aspect activity; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决-01; and-but :op1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 面临-01 :aspect state; identity-91 :aspect state; 发生-01 :ARG0 饥荒; 饥荒; 饥荒 :mod 大 ... (5 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; 死亡-01 :ARG1 人; 人 :quant 31; include-91 :ARG2 人; include-91; include-91 :ARG1 人; 人 :quant 27 ... (1 more)
  you have, the gold does not: and; and :op1 报告-01; international-organization :part 观察员; 死亡-01 :ARG1 person; person; person :quant 31; person :unit 人; person :part person; 死亡-01 :cause or; or :op1 营养不良; 营养不良; or :op2 脱水-00; 脱水-00; 死亡-01 :mod 已经 ... (6 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; and :op1 厨师; and :op2 老板; 老板; 老板 :possessor 餐馆; 餐馆 ... (18 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "安德烈斯"; individual-person :mod 著名; individual-person :mod 厨师; 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; 提供-01 :purpose 灾民; 影响-01 :ARG1 灾民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突 ... (2 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01 :ARG1 country ... (7 more)
  you have, the gold does not: armed-organization :part 狙击手; armed-organization :possessor country; 汽车 :possessor international-organization; temporal-quantity :quant 2; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :mod 立刻; 立刻; and :op3 要求-01; 要求-01 :ARG1 保障-01; 安全 :possessor 人员; 人员 :mod 工作; 工作 ... (2 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 货船 :place 港口; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; temporal-quantity :quant 一 ... (1 more)
  you have, the gold does not: 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 货船 :source 港口; 港口 :mod 北部; local-region :part 港口; local-region; local-region :name name; temporal-quantity :quant 1
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 救援-01 :aspect process; 存放-01 :aspect activity ... (8 more)
  you have, the gold does not: 货车 :possessor 组织; 运送-01 :aspect performance; 仓库 :place city; 仓库 :purpose 存放-01; 存放-01 :aspect performance; 护送-01 :ARG1 车队; 组成-01 :ARG1 车队; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and :op1 卸下-01; and :op2 离开-01; 离开-01; 离开-01 :ARG0 车队; 离开-01 :ARG1 仓库; 仓库; 离开-01 :aspect performance; consecutive :op2 命中-01; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; country :possessor 军队 ... (12 more)
  you have, the gold does not: and :op1 命中-01; 导弹 :mod 精确; 命中-01 :instrument 无人机; 无人机 :possessor 军队; 军队 :possessor country; 命中-01 :mod 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 卸下-01; and :op2 移动-01; 移动-01 :ARG1 人员; 存活-01 :ARG1 人员; and :op3 逃跑-01 ... (4 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor; 离-02 :ARG0 车; 离-02 :ARG1 位置; 击毁-01 :place 位置
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :aspect performance; 离-02 :ARG0 位置; 击毁-01 :ARG1 位置; 离-02 :ARG1 汽车; 离-02 :mod 仅有; 仅有
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车 ... (9 more)
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 汽车; 移动-01 :mod 继续; 继续; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 车; but-91 :aspect performance; and :op2 身亡-01 ... (4 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中 ... (4 more)
  you have, the gold does not: and :op1 长-01; 长-01; 长-01 :ARG1 距离; 距离 :mod 逃离-01; 长-01 :extent distance-quantity; 长-01 :aspect state; 车 :mod 几乎; 车 :mod 每; 每; 车 :unit 辆; 辆; 命中-01 :mod 更; 更
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; country :possessor 军队; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 持有-01 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance ... (49 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 军队 :possessor country; and :op2 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 人员; 人员 :mod 武装; 武装; 持有-01 :ARG1 人员; and :op3 停留-01; 停留-01 :ARG0 人员; but-91 :ARG2 and; and :op1 离开-01; 车队 :possessor international-organization ... (9 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 汽车 :possessor and; but-91 :ARG2 发动-01; country :possessor 军队; 车队; 袭击-01 :aspect performance; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; identity-91 :ARG1 去冲突地带; identity-91 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 have-concession-91; have-concession-91; have-concession-91 :ARG1 发动-01; 军队 :possessor country; 发动-01 :place 地带; 地带; 地带 :mod 去; 去; 地带 :mod 冲突; 冲突; 控制-01 :ARG1 地带; have-concession-91 :concession 印有-01; 标志 :possessor 团体; 汽车 :part 车顶 ... (2 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; and :op2 报导-01; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91 ... (33 more)
  you have, the gold does not: and :op1 报导-01; organization :mod 调查; 调查; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :possessor 空袭-01; 空袭-01 :ARG0 country; 空袭-01 :mod 精准; 具有-01 :aspect state; and :op2 identity-91; identity-91 :ARG1 坐标; 坐标 ... (48 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument ... (4 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 位置 :possessor 空袭-01; 相隔-01 :ARG1 位置; 位置; 位置 :possessor 空袭-01; 相隔-01 :extent distance-quantity; distance-quantity :unit 米; 米; 相隔-01 :aspect state; and :op2 隔-01; 隔-01; 隔-01 :ARG0 位置 ... (10 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 遇袭-00 :aspect performance; 道路; identity-91 :ARG1 道路; identity-91; identity-91 :ARG2 accessible-road-for-humanitarian-aid; accessible-road-for-humanitarian-aid; 可用-01 :ARG0 道路 ... (21 more)
  you have, the gold does not: 地点 :part 道路; 遇袭-00 :ARG1 地点; ordinal-entity :value 2; 道路 :purpose 援助-01; 获-01 :source organization; organization; organization :name name; name :op6 "OCHA"; and :op2 位于-01; 位于-01; 位于-01 :ARG0 地点; 遇袭-00 :ARG1 地点; 遇袭-00 :ord ordinal-entity; 位于-01 :ARG1 旁边 ... (5 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility; facility :name name; facility :part city; name :op1 "代尔拜莱赫" ... (6 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 工作者 :possessor international-organization; 穿着-01 :ARG1 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 移送-01 :ARG2 医院; 医院; 医院 :name name; city :part 医院; name :op1 "代尔"; name :op2 "拜莱赫"; 抢救-01 :ARG1 工作者 ... (6 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: local-region :part 医院; local-region :mod 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country; country; country :name name
  you have, the gold does not: and; and :op1 运回-01; 人员 :part 遗体; 人员 :mod 工作; 工作; 运回-01 :temporal date-entity; and :op2 葬-00; 葬-00 :ARG1 雇员; 雇员 :mod nationality; nationality; nationality :name name
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and :op1 person; person :mod country; 居-02 :ARG0 person; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 原; and :op2 person; and :op3 person; and :op4 person; have-91 :ARG1 person; have-91 ... (25 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 person; person :unit 人; 人; 遇难者 :part person; identity-91 :ARG2 person; person :mod nationality; 居-02 :ARG1 person; local-region :part city; local-region :mod 南部; identity-91 :aspect state; and :op2 来自-01; person :unit 人 ... (37 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: 工作者 :possessor 家属; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01; 涉及-01 :ARG0 事件; 涉及-01 :ARG1 罪行; 罪行; 罪行 :mod 战争; 战争; 涉及-01 :aspect state; and :op2 and; and; and :op1 拒绝-01 ... (27 more)
  you have, the gold does not: 工作者 :part 家属; 调查-01 :ARG1 事件; and :op2 拒绝-01; 工作者 :part 家属; 工作者 :mod nationality; 工作者 :mod nationality; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op3 要求-02; 提供-01 :ARG0 country; 提供-01 :aspect performance
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本; 原本 ... (58 more)
  you have, the gold does not: 计划-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :mod local-region; 供应-01 :aspect performance; 计划-01 :aspect endeavor; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; and :op2 identity-91; 粮食 :unit 公吨; 公吨 ... (22 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 混入-01(s4)); (author :full-affirmative 空袭-01(s4)) ... (246 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap identity-91(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (date-entity(s1) :overlap 当时(s1)); (document-creation-time :before 身亡-01(s2)); (身亡-01(s2) :before 袭击-01(s2)); (身亡-01(s2) :overlap have-cause-91(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (行动-01(s3) :overlap 援助-01(s3)); (发生-01(s3) :overlap 空袭-01(s3)); (指出-01(s3) :overlap 作为-01(s3)); (指出-01(s3) :overlap 袭击-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (表示-01(s3) :overlap 震惊-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 震惊-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (local-region(s1) :same-entity local-region(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (document-creation-time :overlap 坚持-01(s4)); (坚持-01(s4) :before 承认-01(s4)) ... (153 more)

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
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1b / 牌坊
            :mod (s1x / 贞孝)
            :mod (s1y / 节烈))
        :ARG2 (s1o / 一种
            :part-of s1b)
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1b
        :ARG2 (s1p / 产物
            :mod (s1q / 文化
                :mod (s1g / 古代)
                :mod (s1c / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / identity-91
    :ARG1 (s2b / 牌坊
        :mod (s2x / 贞孝)
        :mod (s2y / 节烈))
    :ARG2 (s2p / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2t / 贞节)
                :mod (s2u / 旌表)
                :possessor (s2so / 社会
                    :mod (s2c / country
                        :name (s2n / name :op1 "中国"))
                    :mod (s2f / 封建)))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3b / 牌坊
            :mod (s3x1 / 贞孝)
            :mod (s3x2 / 节烈))
        :ARG2 (s3o / 奖励
            :purpose (s3p / 表扬-01
                :ARG1 (s3y / 行为
                    :mod (s3w / 女性)
                    :mod (s3k / 守节)
                    :mod (s3j / 守孝))
                :aspect habitual))
        :aspect state)
    :ARG2 (s3v / 看重-01
        :ARG0 (s3so / 社会
            :mod (s3c / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3q / and
            :op1 (s3z / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3yi / 孝义))
        :temporal (s3t / 时代
            :mod (s3ff / 封建))
        :mod (s3ad / 非常)
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4a / have-cause-91
    :ARG1 (s4f / 区分-01
        :ARG1 (s4b / 牌坊
            :mod (s4x / 贞孝节烈))
        :ARG2 (s4q / and
            :op1 (s4c1 / 贞节)
            :op2 (s4c2 / 贞寿)
            :op3 (s4c3 / 贞烈)
            :op4 (s4c4 / 节孝)
            :op5 (s4c5 / 节烈)
            :op6 (s4c6 / 等))
        :mod (s4y / 亦)
        :aspect habitual)
    :ARG2 (s4d / 不同-01
        :ARG0 (s4j / 事迹
            :mod (s4sh / 生平)
            :possessor (s4r / 人士
                :quant (s4e / 每个)
                :ARG1-of (s4bb / 表扬-01
                    :aspect performance)))
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5b1 / but-91
    :ARG1 (s5p / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5zz / 旌表)
            :mod (s5zy / 贞节))
        :temporal (s5e / 早于
            :op1 (s5f / 秦代))
        :mod (s5g / 已)
        :aspect state)
    :ARG2 (s5and / and
        :op1 (s5t / 追溯-02
            :ARG0 (s5rec / 记载-01
                :ARG1 (s5b / 牌坊
                    :mod (s5x / 贞孝)
                    :mod (s5y / 节烈))
                :ARG1-of (s5hd / have-degree-91
                    :ARG2 (s5w / 早)
                    :ARG3 (s5v / 最)
                    :aspect state)
                :aspect state)
            :ARG1 (s5d / 明代)
            :aspect performance)
        :op2 (s5h / 得到-01
            :ARG0 s5b
            :ARG1 (s5ba / 保证-01
                :mod (s5fz / 法制))
            :temporal (s5n / 年间
                :op1 (s5mi / 明代))
            :mod (s5yi / 亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / 兴建-01
    :ARG1 (s6b / 牌坊
        :mod (s6x / 贞孝节烈))
    :temporal (s6t / 代
        :mod (s6mq / 明清)
        :quant 2)
    :place (s6l / 各地
        :mod (s6c / country
            :name (s6n / name :op1 "中国")))
    :mod (s6d / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7z / 牌坊
                :mod (s7p / 贞孝)
                :mod (s7q / 节烈))
            :aspect performance)
        :temporal (s7c / 清代)
        :aspect performance)
    :ARG2 (s7o / 一种
        :part-of (s7m / 方法
            :quant 3
            :unit (s7mu / 种)
            :mod (s7r / 旌表)
            :purpose (s7bb / 表扬-01
                :ARG0 (s7cc / 朝廷)
                :ARG1 (s7dd / 贞节)
                :aspect habitual)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG1 (s8j / 节孝祠)
        :place (s8l2 / 各地
            :mod (s8c / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8d / 达不到-00
        :ARG0 (s8dd / 当局
            :mod (s8qd / 清代))
        :ARG1 (s8x / 效果
            :ARG1-of (s8zh / 彰显-01
                :ARG1 (s8sj / 守节)
                :mod (s8sx / 守孝)
                :aspect performance))
        :cause (s8l / 有限-01
            :ARG0 (s8sh2 / 数目
                :mod (s8yi / 银两
                    :ARG1-of (s8pp / 拨发-01
                        :purpose (s8jj / 建-01
                            :ARG1 (s8pt / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9t / 旌表
        :mod (s9q / 贞节))
    :temporal (s9h / 后
        :op1 (s9e / 建立-01
            :ARG1 (s9c / country
                :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :mod (s9m / 仍)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10p / 要求-02
        :ARG1 (s10q / 女性)
        :ARG2 (s10r / 恪守-01
            :ARG0 s10q
            :ARG1 (s10d / 习惯
                :mod (s10e / 风俗)
                :topic (s10f / 贞节)))
        :aspect process)
    :ARG2 (s10b / 遭到-01
        :ARG1 (s10c / 冲击-01
            :ARG1 s10d
            :aspect performance)
        :cause (s10g / 引发-01
            :ARG0 (s10h / 运动
                :mod (s10i / 新文化))
            :ARG1 (s10j / and
                :op1 (s10k / 解放
                    :mod (s10l / 女性))
                :op2 (s10m / 倡议
                    :mod (s10n / 平等)))
            :aspect performance)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :ARG1 (s11b / 旌表
        :mod (s11c / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-00
            :ARG0 (s11g / government-organization
                :name (s11n / name :op1 "国民" :op2 "政府"))
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12x / 考查-01
    :ARG0 (s12f / government-organization
        :name (s12fn / name :op1 "文物局")
        :possessor (s12cy / county
            :name (s12cn / name :op1 "衡阳县")
            :part-of (s12pr / province
                :name (s12pn / name :op1 "湖南省")
                :part-of (s12cnt / country
                    :name (s12cnn / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12z / 发现-01
        :ARG0 s12f
        :ARG1 (s12b / 牌坊
            :quant 1
            :unit (s12u / 座)
            :mod (s12ex / 现存)
            :mod (s12last / 最后)
            :mod (s12x1 / 贞孝)
            :mod (s12x2 / 节烈))
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13p / 位于-01
        :ARG0 (s13b / 牌坊
            :mod (s13d / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / 村
            :mod (s13vz / 柳树)
            :part-of (s13t / 镇
                :mod (s13tz / 台源)
                :part-of (s13c / 县
                    :mod (s13cd / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13k / 村民
            :mod (s13kz / 当地))
        :ARG1 s13b
        :purpose (s13w / individual-person
            :name (s13n / name :op1 "廖黄氏")
            :mod (s13sh / 寡妇)
            :mod (s13g / 守节))
        :temporal (s13y / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14p / 放上-01
        :ARG1 (s14sb / 石匾)
        :place (s14b / 牌坊)
        :aspect performance)
    :op2 (s14c / 刻有-01
        :ARG1 s14sb
        :ARG2 (s14s / string-entity
            :value "节励松筠"
            :quant 4
            :unit (s14un / 字)
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-91
                        :ARG2 (s14cn / country
                            :name (s14cnn / name :op1 "中华民国"))
                        :ARG3 (s14zz / 总统
                            :mod (s14dd / 大)
                            :ord (s14o / ordinal-entity
                                :value 2
                                :unit (s14ut / 任)))
                        :aspect state))
                :aspect performance))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15bt / 不同-01
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :mod (s15lue / 略)
        :cause (s15k / 因应-01
            :ARG0 s15f
            :ARG1 (s15d / 地区
                :mod (s15e / 各)))
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15p / 形式
                :mod (s15pm / 牌楼)
                :mod (s15yb / 一般))
            :aspect state)
        :op2 (s15q / identity-91
            :ARG1 (s15sh / 少数)
            :ARG2 (s15m / 形式
                :mod (s15mb / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16dd / 大)
            :ARG1-of (s16cy / 常用-01
                :aspect habitual))
        :ARG2 (s16s / string-entity
            :value "钦旌节孝"
            :mod (s16d / 等))
        :place (s16up / 上面)
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :ARG1 (s16sj / 事迹
                :mod (s16jf / 节妇)
                :mod (s16zl / 资料))
            :place (s16xx / 下)
            :aspect performance)
        :op2 (s16p / 附-01
            :ARG1 (s16ps / 诗句
                :mod (s16dl / 对联)
                :mod (s16xg / 相关))
            :place (s16lf / 两侧)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17a / 兴建-01
    :ARG1 (s17b / 牌坊
        :mod (s17x / 贞孝节烈))
    :condition (s17c / 得到-01
        :ARG0 s17b
        :ARG1 (s17d / 准许-01
            :ARG0 (s17e / 官方)
            :aspect performance)
        :aspect performance)
    :aspect habitual)

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 掌控-01
        :ARG0 (s18c / 官
            :mod (s18d / 地方))
        :ARG1 (s18e / 程序
            :mod (s18f / 建造-01
                :aspect state))
        :aspect state)
    :op2 (s18i / 报告-01
        :ARG0 s18c
        :ARG2 (s18j / 督抚
            :mod (s18k / 直省))
        :temporal (s18l / 后
            :op1 (s18m / 查访-00
                :aspect performance))
        :aspect performance)
    :op3 (s18n / 奏请-00
        :ARG0 s18c
        :ARG1 (s18o / 旌表-00
            :aspect performance)
        :place (s18p / 上报-00
            :ARG2 (s18q / government-organization
                :name (s18qn / name :op1 "礼部"))
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / and
    :op1 (s19a / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19b / 旌表-00
            :mod (s19j / 贞节)
            :aspect performance)
        :ARG2 (s19c / 建-01
            :ARG0 (s19and / and
                :op1 (s19p / 人
                    :ARG1-of (s19q / 褒扬-01
                        :aspect performance))
                :op2 (s19f / 家属)
                :op3 (s19l / 同乡))
            :ARG1 (s19d / 坊)
            :purpose (s19k / 立碑-01
                :ARG1 (s19e / 碑)
                :aspect performance)
            :aspect performance)
        :temporal (s19t / 时期
            :mod (s19bp / 政府
                :mod (s19bj / 北洋)))
        :aspect performance)
    :op2 (s19x / 撰写-01
        :ARG0 (s19o / 官员
            :mod (s19dd / 地方))
        :ARG1 (s19me / 碑文)
        :mod (s19xx / 亲)
        :mod (s19yy / 亦)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 撰写-01
    :ARG0 (s20o / individual-person
        :name (s20on / name :op1 "黄绶")
        :ARG1-of (s20h / have-org-role-91
            :ARG2 (s20g / government-organization
                :name (s20gn / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20j / 检察长)
            :aspect state))
    :ARG1 (s20c / 碑文)
    :purpose (s20w / individual-person
        :name (s20wn / name :op1 "牛萧福贞")
        :mod (s20wm / 寡妇)
        :ARG1-of (s20v / 惨死-01
            :place (s20ch / city
                :name (s20cn / name :op1 "成都"))
            :aspect performance))
    :temporal (s20t / 民国
        :year (s20y / 十三)
        :month (s20m / 十一))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21d / 地区
            :mod (s21ta / 台金))
        :ARG2 (s21b / 牌坊
            :quant (s21q / 至少
                :op1 10)
            :unit (s21u / 座)
            :mod (s21x1 / 贞孝)
            :mod (s21x2 / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21n / 节孝坊
            :mod (s21m / 母)
            :possessor (s21p / individual-person
                :name (s21pn / name :op1 "邱良功"))
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21cn / name :op1 "金门"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21gd / 国定))
        :mod (s21h / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22w / 牌坊
        :mod (s22ot / 其他)
        :mod (s22yo / 有名)
        :mod (s22zk / 贞孝)
        :mod (s22jl / 节烈))
    :ARG1 (s22q / and
        :op1 (s22h1 / 坊
            :mod (s22zk1 / 贞孝)
            :possessor (s22f1 / family
                :name (s22fn1 / name :op1 "林氏"))
            :ARG0-of (s22lx / 位于-01
                :ARG1 (s22c1 / city-district
                    :name (s22cdn / name :op1 "大甲区")
                    :part-of (s22c2 / city
                        :name (s22cn2 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22h2 / 节孝坊
            :possessor (s22f2 / family
                :name (s22fn2 / name :op1 "黄氏"))
            :ARG0-of (s22ly / 位于-01
                :ARG1 (s22pk / park
                    :name (s22pkn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22c3 / city
                        :name (s22cn3 / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e1 / exist-91
        :ARG1 (s23c1 / city
            :name (s23cn1 / name :op1 "厦门市")
            :part-of (s23p1 / province
                :name (s23pn1 / name :op1 "福建省")))
        :ARG2 (s23b1 / 牌坊
            :quant (s23qq / 总共
                :op1 11)
            :unit (s23u1 / 座)
            :mod (s23x1 / 贞孝)
            :mod (s23x2 / 节烈))
        :temporal (s23now / 现在)
        :mod (s23hai / 还)
        :source (s23p / 报道-01
            :ARG0 (s23n / newspaper
                :name (s23nn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity
                :year 2013)
            :aspect performance)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23pr / province
            :name (s23pr2 / name :op1 "湖南省"))
        :ARG2 (s23b2 / 牌坊
            :quant (s23ql / 至少
                :op1 1)
            :unit (s23ul / 座))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24x / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24m / 现代))
    :mod (s24p / 普遍)
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24c / 牌坊
                :mod (s24d / 贞节))
            :ARG1 (s24e / 自由
                :possessor (s24f / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24c
            :ARG2 (s24g / 糟粕
                :possessor (s24h / 社会
                    :mod (s24hf / 封建)))
            :aspect state))
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 认为-01
        :ARG0 (s25l / 学者
            :quant (s25q / 有)
            :mod (s25m / 现代))
        :mod (s25n / 亦)
        :ARG1 (s25i / identity-91
            :ARG1 (s25bd / 牌坊
                :mod (s25bdx / 贞节))
            :ARG2 (s25t / 工具
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25r / 人家
                        :mod (s25u / 大户)
                        :mod (s25v / 富有))
                    :ARG1 (s25w / 地位
                        :mod (s25x / 显赫)
                        :possessor s25r)
                    :aspect performance))
            :aspect state)
        :aspect state)
    :op2 (s25z / 进行-01
        :polarity -
        :ARG1 (s25aa / 关怀-01
            :ARG1 (s25ab / 妇女
                :mod (s25ac / 守节))
            :mod (s25ad / 真正)
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1j)
               (document-creation-time :overlap s2a)
               (s2a :before s2d)
               (document-creation-time :overlap s3i)
               (s3i :overlap s3a)
               (s3i :before s3v)
               (s3i :overlap s3p)
               (document-creation-time :overlap s4f)
               (s4f :overlap s4a)
               (s4f :overlap s4d)
               (s4f :overlap s4bb)
               (document-creation-time :before s5t)
               (s5t :before s5p)
               (s5t :overlap s5rec)
               (s5t :overlap s5h)
               (s5t :overlap s5ba)
               (document-creation-time :before s6a)
               (document-creation-time :before s7b)
               (s7b :overlap s7x)
               (s7b :overlap s7i)
               (document-creation-time :before s8s)
               (s8s :overlap s8d)
               (s8d :overlap s8zh)
               (s8d :overlap s8l)
               (s8l :overlap s8pp)
               (s8pp :overlap s8jj)
               (s8s :overlap s8a)
               (document-creation-time :before s9a)
               (s9a :before s9e)
               (document-creation-time :before s10b)
               (s10b :overlap s10p)
               (s10p :overlap s10r)
               (s10b :overlap s10c)
               (s10b :before s10g)
               (document-creation-time :before s11a)
               (s11a :before s11e)
               (document-creation-time :before s12d)
               (s12d :overlap s12x)
               (s12x :overlap s12z)
               (document-creation-time :before s13y)
               (s13y :overlap s13j)
               (s13j :overlap s13p)
               (document-creation-time :overlap s14c)
               (s14c :overlap s14p)
               (s14c :before s14t)
               (document-creation-time :overlap s15bt)
               (s15bt :overlap s15k)
               (s15bt :overlap s15i)
               (s15bt :overlap s15q)
               (document-creation-time :overlap s16i)
               (s16i :overlap s16cy)
               (s16i :overlap s16r)
               (s16i :overlap s16p)
               (document-creation-time :overlap s17a)
               (s17a :before s17c)
               (s17c :overlap s17d)
               (document-creation-time :overlap s18b)
               (s18b :after s18i)
               (s18i :after s18n)
               (s18i :after s18m)
               (s18n :overlap s18p)
               (document-creation-time :before s19a)
               (s19a :overlap s19b)
               (s19a :overlap s19c)
               (s19c :overlap s19k)
               (s19a :overlap s19x)
               (document-creation-time :before s20a)
               (s20a :before s20v)
               (document-creation-time :overlap s21e)
               (s21e :overlap s21l)
               (s21e :overlap s21w)
               (document-creation-time :overlap s22b)
               (s22b :overlap s22lx)
               (s22b :overlap s22ly)
               (document-creation-time :before s23d)
               (s23d :overlap s23p)
               (s23p :overlap s23e1)
               (s23p :overlap s23e2)
               (document-creation-time :overlap s24x)
               (s24x :overlap s24b)
               (s24x :overlap s24i)
               (document-creation-time :overlap s25b)
               (s25b :overlap s25i)
               (s25b :overlap s25y)
               (s25b :overlap s25z)
               (s25z :overlap s25aa))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2a)
            (author :full-affirmative s2d)
            (author :full-affirmative s3a)
            (author :full-affirmative s3i)
            (author :full-affirmative s3v)
            (author :full-affirmative s3p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s4d)
            (author :full-affirmative s4bb)
            (author :full-affirmative s5p)
            (author :full-affirmative s5rec)
            (author :full-affirmative s5t)
            (author :full-affirmative s5h)
            (author :full-affirmative s5ba)
            (author :full-affirmative s6a)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s8a)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8zh)
            (author :full-affirmative s8l)
            (author :full-affirmative s8pp)
            (author :full-affirmative s8jj)
            (author :full-affirmative s9a)
            (author :full-affirmative s9e)
            (author :full-affirmative s10p)
            (author :full-affirmative s10r)
            (author :full-affirmative s10b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10g)
            (author :full-affirmative s11a)
            (author :full-affirmative s11e)
            (author :full-affirmative s12x)
            (author :full-affirmative s12z)
            (author :full-affirmative s13j)
            (author :full-affirmative s13p)
            (author :full-affirmative s14p)
            (author :full-affirmative s14c)
            (author :full-affirmative s14t)
            (author :full-affirmative s15bt)
            (author :full-affirmative s15k)
            (author :full-affirmative s15i)
            (author :full-affirmative s15q)
            (author :full-affirmative s16i)
            (author :full-affirmative s16cy)
            (author :full-affirmative s16p)
            (author :neutral-affirmative s16r)
            (author :full-affirmative s17a)
            (author :full-affirmative s17c)
            (author :full-affirmative s17d)
            (author :full-affirmative s18b)
            (author :full-affirmative s18i)
            (author :full-affirmative s18m)
            (author :full-affirmative s18n)
            (author :full-affirmative s18p)
            (author :full-affirmative s19a)
            (author :full-affirmative s19b)
            (author :full-affirmative s19c)
            (author :full-affirmative s19k)
            (author :full-affirmative s19x)
            (author :full-affirmative s20a)
            (author :full-affirmative s20v)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s21w)
            (author :full-affirmative s22b)
            (author :full-affirmative s22lx)
            (author :full-affirmative s22ly)
            (author :full-affirmative s23p)
            (author :full-affirmative s23e1)
            (author :full-affirmative s23e2)
            (author :full-affirmative s24x)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25b)
            (author :full-affirmative s25i)
            (author :full-affirmative s25y)
            (author :full-negative s25z)
            (author :full-negative s25aa))
    :coref ((s1b :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s4b)
            (s4b :same-entity s5b)
            (s5b :same-entity s6b)
            (s6b :same-entity s7z)
            (s7d :same-entity s8dd)
            (s12b :same-entity s13b)
            (s13b :same-entity s14b)
            (s14b :same-entity s17b)
            (s24c :same-entity s25bd)
            (s21n :subset-of s21b)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊 :mod (s1q / 贞孝) :mod (s1r / 节烈))
        :ARG2 (s1b / 牌坊 :part (s1k / 种 :quant 1))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1f / 文化)
            :mod (s1g / 古代)
            :possessor (s1h / country :name (s1n / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / identity-91
    :ARG1 (s2p / 牌坊 :mod (s2q / 贞孝) :mod (s2r / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :cause (s2f / 制度
                :mod (s2g / 贞节)
                :mod (s2k / 旌表)
                :possessor (s2h / 社会
                    :mod (s2i / 封建)
                    :possessor (s2j / country :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊 :mod (s3q / 贞孝) :mod (s3r / 节烈))
        :ARG2 (s3b / 奖励
            :ARG1-of (s3u / 用于-01
                :ARG2 (s3v / 表扬-01
                    :ARG1 (s3f / 女性)
                    :ARG2 (s3w / 行为
                        :mod (s3x / 守节-01 :ARG0 s3f :aspect state)
                        :mod (s3y / 守孝-00 :ARG0 s3f :aspect state))
                    :aspect performance)
                :aspect state))
        :aspect state)
    :ARG2 (s3z / 看重-01
        :ARG0 (s3s / 社会 :possessor (s3k / country :name (s3n / name :op1 "中国")))
        :ARG1 (s3t / and
            :op1 (s3e / 贞操 :possessor (s3g / 妇女))
            :op2 (s3h / 孝义))
        :mod (s3m / 非常)
        :temporal (s3j / 时代 :mod (s3o / 封建))
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4c / have-cause-91
    :ARG1 (s4r / 区分-02
        :ARG1 (s4p / 牌坊 :mod (s4q / 贞孝节烈))
        :ARG2 (s4t / and
            :op1 (s4a / 牌坊 :mod (s4a1 / 贞节))
            :op2 (s4b / 牌坊 :mod (s4b1 / 贞寿))
            :op3 (s4c2 / 牌坊 :mod (s4c1 / 贞烈))
            :op4 (s4d / 牌坊 :mod (s4d1 / 节孝))
            :op5 (s4e / 牌坊 :mod (s4e1 / 节烈))
            :op6 (s4f / 等))
        :mod (s4m / 亦)
        :aspect state)
    :ARG2 (s4x / 不同-01
        :ARG0 (s4y / 事迹
            :mod (s4g / 生平)
            :possessor (s4h / 人士
                :mod (s4i / 每个)
                :ARG1-of (s4j / 表扬-01 :aspect performance)))
        :mod (s4k / 均)
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 存在-01
        :ARG1 (s5a / 制度 :mod (s5c / 旌表) :mod (s5d / 贞节))
        :temporal (s5q / 早于 :op1 (s5r / 秦代))
        :mod (s5j / 已经)
        :aspect state)
    :ARG2 (s5n / and
        :op1 (s5f / 追溯-02
            :ARG0 (s5g / 记载-01
                :ARG1 (s5h / 牌坊 :mod (s5k / 贞孝) :mod (s5l / 节烈))
                :ARG1-of (s5o / have-degree-91 :ARG2 (s5p / 早) :ARG3 (s5i / 最)))
            :ARG1 (s5m / 明代)
            :aspect performance)
        :op2 (s5e / 得到-01
            :ARG0 s5h
            :ARG1 (s5y / 保证 :mod (s5z / 法制))
            :mod (s5u / 亦)
            :temporal (s5w / 年间 :mod (s5v / 明代))
            :aspect performance))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊 :mod (s6q / 贞孝节烈))
    :temporal (s6t / 代 :quant 2 :mod (s6m / 明清))
    :place (s6x / 各地 :part-of (s6c / country :name (s6n / name :op1 "中国")))
    :mod (s6y / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7p / 拨发-01
        :ARG0 (s7q / 当局 :mod (s7r / 政府))
        :ARG1 (s7s / 银两)
        :purpose (s7b / 兴建-01
            :ARG1 (s7w / 牌坊 :mod (s7x / 贞孝) :mod (s7y / 节烈))
            :aspect performance)
        :temporal (s7t / 清代)
        :aspect performance)
    :ARG2 (s7k / 种
        :quant 1
        :part-of (s7m / 方法
            :quant 3
            :unit (s7u / 种)
            :purpose (s7v / 表扬-01
                :ARG0 (s7j / 朝廷)
                :ARG1 (s7n / 贞节)
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8q / 当局 :mod (s8r / 清代))
        :ARG1 (s8t / 节孝祠)
        :place (s8x / 各地 :part-of (s8z / country :name (s8n / name :op1 "中国")))
        :mod (s8o / 最后)
        :aspect performance)
    :ARG2 (s8d / 达-01
        :polarity -
        :ARG1 (s8y / 效果
            :mod (s8w / 彰显-01
                :ARG1 (s8g / 守节-01 :aspect state)
                :ARG2 (s8h / 守孝-00 :aspect state)
                :aspect state))
        :cause (s8e / 有限-01
            :ARG0 (s8v / 数目
                :possessor (s8y2 / 银两
                    :ARG1-of (s8k / 拨发-01
                        :purpose (s8j / 建-01 :ARG1 (s8l / 牌坊) :aspect performance)
                        :aspect performance)))
            :aspect state)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9i / 实行-01
    :ARG0 (s9g / 政府 :mod (s9p / 北洋))
    :ARG1 (s9t / 旌表 :mod (s9u / 贞节))
    :mod (s9m / 仍)
    :temporal (s9h / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9c / country :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10c / 要求-01
        :ARG1 (s10d / 恪守-01
            :ARG0 (s10e / 女性)
            :ARG1 (s10f / 习惯 :mod (s10g / 风俗) :mod (s10h / 贞节))
            :aspect state)
        :aspect state)
    :ARG2 (s10i / 遭到-01
        :ARG0 s10f
        :ARG1 (s10j / 冲击-01 :aspect performance)
        :cause (s10q / 倡议-01
            :ARG1 (s10r / and
                :op1 (s10r1 / 解放-01 :ARG1 s10e :aspect performance)
                :op2 (s10r3 / 平等 :mod (s10r4 / 男女)))
            :ARG1-of (s10s / 引发-01
                :ARG0 (s10t / 运动 :mod (s10u / 新文化))
                :aspect performance)
            :aspect performance)
        :temporal (s10v / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :ARG0 (s11g / government-organization :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11t / 旌表 :mod (s11u / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01 :ARG0 s11g :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12e / 发现-01
    :ARG0 (s12g / 文物局
        :possessor (s12h / county
            :name (s12hn / name :op1 "衡阳县")
            :part-of (s12p2 / province
                :name (s12pn / name :op1 "湖南省")
                :part-of (s12c / country
                    :name (s12cn / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12x / 牌坊
        :mod (s12q / 贞孝)
        :mod (s12r / 节烈)
        :quant 1
        :unit (s12u / 座)
        :mod (s12v / 最后)
        :ARG1-of (s12w / 考证-01
            :ARG1 (s12y / 时间)
            :aspect activity))
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13r / and
    :op1 (s13a / 位于-01
        :ARG0 (s13p / 牌坊 :mod (s13z / 这) :quant 1 :unit (s13u / 座))
        :ARG1 (s13c / 村
            :mod (s13d / 柳树)
            :part-of (s13e / 镇
                :mod (s13f / 台源)
                :part-of (s13g / 县 :mod (s13h / 该))))
        :aspect state)
    :op2 (s13i / identity-91
        :ARG1 s13p
        :ARG2 (s13b / 建-01
            :ARG0 (s13v / 村民 :mod (s13w / 当地))
            :ARG1 s13p
            :purpose (s13q / individual-person
                :name (s13n / name :op1 "廖黄氏")
                :mod (s13x / 寡妇)
                :ARG0-of (s13y / 守节-01 :aspect state))
            :temporal (s13dt / date-entity :year 1921)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14r / and
    :op1 (s14a / 放上-01
        :ARG1 (s14s / 石匾)
        :place (s14b / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻有-01
        :ARG1 s14s
        :ARG2 (s14w / 字
            :quant 4
            :mod (s14x / string-entity :value "节励松筠")
            :ARG1-of (s14p / 题写-01
                :ARG0 (s14q / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-91
                        :ARG2 (s14c / country :name (s14cn / name :op1 "中华民国"))
                        :ARG3 (s14t / 总统
                            :mod (s14g / 大)
                            :ord (s14h / ordinal-entity :value 2 :unit (s14j / 任)))))
                :aspect performance))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15c / 不同-01
        :ARG0 (s15d / 形式 :mod (s15e / 建筑))
        :mod (s15g / 略)
        :cause (s15h / 因应-01
            :ARG0 s15d
            :ARG1 (s15f / 地区 :mod (s15k / 各))
            :aspect state)
        :aspect state)
    :ARG2 (and
        :op1 (s15i / identity-91
            :ARG1 s15d
            :ARG2 (s15l / 形式 :mod (s15m / 牌楼))
            :mod (s15n / 一般)
            :aspect state)
        :op2 (s15j / identity-91
            :ARG1 (s15o / 少数)
            :ARG2 (s15p / 形式 :mod (s15q / 墓碑))
            :aspect state))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16i / identity-91
        :ARG1 (s16w / 字 :quant 4 :mod (s16v / 大) :mod (s16u / 常用) :mod (s16t / 上面))
        :ARG2 (s16s / string-entity :value "钦旌节孝")
        :mod (s16d / 等)
        :aspect state)
    :op2 (s16x / or
        :op1 (s16j / 记载-01
            :ARG1 (s16y / 事迹 :mod (s16z / 资料 :mod (s16e / 节妇) :mod (s16f / 相)))
            :place (s16p / 其下)
            :aspect state)
        :op2 (s16k / 附-01
            :ARG1 (s16l / 诗句 :mod (s16m / 对联) :mod (s16n / 相关))
            :place (s16o / 两侧)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17b / 兴建-01
        :ARG1 (s17p / 牌坊 :mod (s17q / 贞孝节烈))
        :aspect performance)
    :ARG2 (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17k / 准许 :mod (s17j / 官方))
        :aspect performance)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 掌控-01
        :ARG0 (s18c / 官 :mod (s18d / 地方))
        :ARG1 (s18q / 程序 :mod (s18r / 建造-01))
        :aspect habitual)
    :op2 (s18s / consecutive
        :op1 (s18e / 报告-01
            :ARG0 s18c
            :ARG2 (s18g / 督抚 :mod (s18h / 直省))
            :temporal (s18j / 后 :op1 (s18f / 查访-00 :aspect habitual))
            :aspect habitual)
        :op2 (s18i / 上报-01
            :ARG2 (s18k / 礼部)
            :ARG1 (s18l / 奏请-00 :ARG1 (s18m / 旌表) :aspect habitual)
            :aspect habitual)))

# ::snt 19
# sentence level graph:
(s19r / and
    :op1 (s19a / 允许-01
        :ARG0 (s19b / 政府 :mod (s19c / 北洋))
        :ARG1 (s19e / and
            :op1 (s19f / 人 :ARG1-of (s19g / 褒扬-00 :ARG0 (s19h / 旌表 :mod (s19i / 贞节)) :aspect performance))
            :op2 (s19j / 家属)
            :op3 (s19k / 同乡))
        :ARG2 (s19l / and
            :op1 (s19m / 建-01 :ARG1 (s19n / 坊) :aspect performance)
            :op2 (s19o / 立碑-00 :ARG1 (s19p / 碑) :aspect performance))
        :temporal (s19t / 时期 :mod s19b)
        :aspect performance)
    :op2 (s19x / 撰-00
        :ARG0 (s19y / 官员 :mod (s19z / 地方))
        :ARG1 (s19q / 碑文)
        :mod (s19u / 亦)
        :mod (s19v / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20a / 撰写-01
    :ARG0 (s20b / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20h / have-org-role-91
            :ARG2 (s20o / 检察厅 :mod (s20p / 高等) :possessor (s20q / province :name (s20r / name :op1 "四川")))
            :ARG3 (s20s / 检察长)))
    :ARG1 (s20t / 碑文)
    :purpose (s20u / individual-person
        :name (s20v / name :op1 "牛萧福贞")
        :mod (s20w / 寡妇)
        :ARG0-of (s20z / 惨死-01
            :place (s20x / city :name (s20y / name :op1 "成都"))
            :aspect performance))
    :temporal (s20d / 民国 :year 十三 :mod (s20m / 十一月))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21k / and
    :op1 (s21e / exist-91
        :ARG1 (s21a / 地区 :mod (s21b / 台金))
        :ARG2 (s21c / 牌坊 :quant 10 :unit (s21h / 座) :mod (s21d / 至少) :mod (s21f / 贞孝) :mod (s21g / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21r / 节孝坊
            :possessor (s21q / 母 :possessor (s21p / individual-person :name (s21n / name :op1 "邱良功")))
            :part-of s21c
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21x / county :name (s21y / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21z / 古迹 :mod (s21v / 国定))
        :mod (s21t / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22i / 包括-01
    :ARG0 (s22a / 牌坊 :mod (s22b / 其他) :mod (s22c / 有名) :mod (s22d / 贞孝) :mod (s22e / 节烈))
    :ARG1 (s22f / and
        :op1 (s22g / 贞孝坊
            :mod (s22h / 林氏)
            :ARG0-of (s22i2 / 位于-01
                :ARG1 (s22j / city-district
                    :name (s22k / name :op1 "大甲区")
                    :part-of (s22l / city :name (s22m / name :op1 "台中市")))
                :aspect state))
        :op2 (s22n / 节孝坊
            :mod (s22o / 黄氏)
            :ARG0-of (s22p / 位于-01
                :ARG1 (s22q / park
                    :name (s22r / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22s / city :name (s22t / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / and
    :op1 (s23e1 / exist-91
        :ARG1 (s23a / city
            :name (s23an / name :op1 "厦门市")
            :part-of (s23b / province :name (s23bn / name :op1 "福建省")))
        :ARG2 (s23c / 牌坊 :quant 11 :unit (s23u / 座) :mod (s23m / 总共) :mod (s23d / 贞孝) :mod (s23e / 节烈))
        :temporal (s23f / 现时)
        :mod (s23g / 还)
        :source (s23p / 报道-01
            :ARG0 (s23q / newspaper :name (s23qn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d2 / date-entity :year 2013)
            :aspect performance)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23h / province :name (s23hn / name :op1 "湖南省"))
        :ARG2 (s23x / 牌坊 :quant 1 :unit (s23y / 座) :mod (s23z / 至少))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24b / 社会 :mod (s24x / 现代))
    :mod (s24y / 普遍)
    :ARG1 (s24c / identity-91
        :ARG1 (s24d / 束缚-01
            :ARG0 (s24e / 牌坊 :mod (s24e1 / 贞节))
            :ARG1 (s24f / 自由 :possessor (s24g / 女子))
            :aspect state)
        :ARG2 (s24h / 糟粕 :possessor (s24i / 社会 :mod (s24j / 封建)))
        :aspect state)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / and
    :op1 (s25a / 认为-01
        :ARG0 (s25b / 学者 :quant (s25q / 有) :mod (s25c / 现代))
        :mod (s25d / 亦)
        :ARG1 (s25i / identity-91
            :ARG1 (s25e / 牌坊 :mod (s25f / 贞节))
            :ARG2 (s25g / 工具
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25h / 人家 :mod (s25n / 大户) :mod (s25o / 富有))
                    :ARG1 (s25p / 地位 :mod (s25q2 / 显赫) :possessor s25h)
                    :aspect activity))
            :mod (s25r2 / 其实)
            :aspect state)
        :aspect state)
    :op2 (s25k / 关怀-01
        :polarity -
        :ARG0 s25h
        :ARG1 (s25t / 妇女 :mod (s25u / 守节))
        :mod (s25v / 真正)
        :aspect activity))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1j)
               (document-creation-time :overlap s2a)
               (s2a :overlap s2d)
               (document-creation-time :overlap s3c)
               (s3c :overlap s3i)
               (s3c :overlap s3z)
               (s3c :overlap s3u)
               (s3c :overlap s3v)
               (s3c :overlap s3x)
               (s3c :overlap s3y)
               (document-creation-time :overlap s4c)
               (s4c :overlap s4r)
               (s4c :overlap s4x)
               (s4c :overlap s4j)
               (document-creation-time :before s5f)
               (s5f :before s5x)
               (s5f :overlap s5g)
               (s5f :overlap s5e)
               (s5f :overlap s5b)
               (document-creation-time :before s6b)
               (document-creation-time :before s7t)
               (s7t :contained s7i)
               (s7t :contained s7p)
               (s7t :contained s7b)
               (s7t :contained s7v)
               (document-creation-time :before s8s)
               (s8s :overlap s8c)
               (s8s :overlap s8d)
               (s8s :overlap s8e)
               (s8s :overlap s8w)
               (s8s :overlap s8g)
               (s8s :overlap s8h)
               (s8s :overlap s8j)
               (s8s :overlap s8k)
               (document-creation-time :before s9i)
               (s9i :before s9b)
               (document-creation-time :before s10i)
               (s10i :overlap s10b)
               (s10i :overlap s10c)
               (s10i :overlap s10d)
               (s10i :overlap s10j)
               (s10i :before s10q)
               (s10i :before s10s)
               (s10i :before s10r1)
               (document-creation-time :before s11a)
               (s11a :before s11e)
               (document-creation-time :before s12d)
               (s12d :overlap s12e)
               (s12e :overlap s12w)
               (document-creation-time :before s13dt)
               (s13dt :overlap s13b)
               (s13b :overlap s13a)
               (s13b :overlap s13i)
               (s13b :overlap s13y)
               (document-creation-time :overlap s14k)
               (s14k :overlap s14a)
               (s14k :before s14p)
               (document-creation-time :overlap s15b)
               (s15b :overlap s15c)
               (s15b :overlap s15h)
               (s15b :overlap s15i)
               (s15b :overlap s15j)
               (document-creation-time :overlap s16i)
               (s16i :overlap s16j)
               (s16i :overlap s16k)
               (document-creation-time :overlap s17h)
               (s17h :overlap s17b)
               (s17h :overlap s17d)
               (document-creation-time :overlap s18b)
               (s18b :overlap s18e)
               (s18b :overlap s18f)
               (s18b :overlap s18i)
               (s18b :overlap s18l)
               (document-creation-time :before s19t)
               (s19t :contained s19a)
               (s19t :contained s19x)
               (s19a :overlap s19m)
               (s19a :overlap s19o)
               (document-creation-time :before s20d)
               (s20d :overlap s20a)
               (s20a :before s20z)
               (document-creation-time :overlap s21e)
               (s21e :overlap s21w)
               (s21e :overlap s21l)
               (document-creation-time :overlap s22i)
               (s22i :overlap s22i2)
               (s22i :overlap s22p)
               (document-creation-time :before s23d2)
               (s23d2 :overlap s23p)
               (s23p :overlap s23e1)
               (s23p :overlap s23e2)
               (document-creation-time :overlap s24a)
               (s24a :overlap s24c)
               (s24a :overlap s24d)
               (document-creation-time :overlap s25a)
               (s25a :overlap s25i)
               (s25i :overlap s25y)
               (s25a :overlap s25k))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2a)
            (author :full-affirmative s2d)
            (author :full-affirmative s3c)
            (author :full-affirmative s3i)
            (author :full-affirmative s3z)
            (author :full-affirmative s3u)
            (author :full-affirmative s3v)
            (author :full-affirmative s3x)
            (author :full-affirmative s3y)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r)
            (author :full-affirmative s4x)
            (author :full-affirmative s4j)
            (author :full-affirmative s5b)
            (author :full-affirmative s5x)
            (author :full-affirmative s5f)
            (author :full-affirmative s5g)
            (author :full-affirmative s5e)
            (author :full-affirmative s6b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7p)
            (author :full-affirmative s7b)
            (author :full-affirmative s7v)
            (author :full-affirmative s8c)
            (author :full-affirmative s8s)
            (author :full-negative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8w)
            (author :full-affirmative s8g)
            (author :full-affirmative s8h)
            (author :full-affirmative s8j)
            (author :full-affirmative s8k)
            (author :full-affirmative s9i)
            (author :full-affirmative s9b)
            (author :full-affirmative s10b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10d)
            (author :full-affirmative s10i)
            (author :full-affirmative s10q)
            (author :full-affirmative s10s)
            (author :full-affirmative s10j)
            (author :full-affirmative s10r1)
            (author :full-affirmative s11a)
            (author :full-affirmative s11e)
            (author :neutral-affirmative s12w)
            (author :full-affirmative s12e)
            (author :full-affirmative s13i)
            (author :full-affirmative s13a)
            (author :full-affirmative s13b)
            (author :full-affirmative s13y)
            (author :full-affirmative s14a)
            (author :full-affirmative s14k)
            (author :full-affirmative s14p)
            (author :full-affirmative s15b)
            (author :full-affirmative s15c)
            (author :full-affirmative s15h)
            (author :full-affirmative s15i)
            (author :full-affirmative s15j)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16k)
            (author :full-affirmative s17h)
            (author :full-affirmative s17b)
            (author :full-affirmative s17d)
            (author :full-affirmative s18b)
            (author :full-affirmative s18e)
            (author :full-affirmative s18f)
            (author :full-affirmative s18i)
            (author :full-affirmative s18l)
            (author :full-affirmative s19a)
            (author :full-affirmative s19m)
            (author :full-affirmative s19o)
            (author :full-affirmative s19x)
            (author :full-affirmative s20a)
            (author :full-affirmative s20z)
            (author :full-affirmative s21e)
            (author :full-affirmative s21w)
            (author :full-affirmative s21l)
            (author :full-affirmative s22i)
            (author :full-affirmative s22i2)
            (author :full-affirmative s22p)
            (author :full-affirmative s23e1)
            (author :full-affirmative s23e2)
            (author :full-affirmative s23p)
            (author :full-affirmative s24a)
            (author :full-affirmative s24c)
            (author :full-affirmative s24d)
            (author :full-affirmative s25a)
            (author :full-affirmative s25i)
            (author :full-affirmative s25y)
            (author :full-negative s25k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5h)
            (s5h :same-entity s6p)
            (s6p :same-entity s7w)
            (s7w :same-entity s8l)
            (s1h :same-entity s2j)
            (s2j :same-entity s3k)
            (s3k :same-entity s6c)
            (s6c :same-entity s8z)
            (s7q :same-entity s8q)
            (s3f :same-entity s10e)
            (s9g :same-entity s19b)
            (s9c :same-entity s14c)
            (s12x :same-entity s13p)
            (s13p :same-entity s14b)
            (s12h :same-entity s13g)
            (s12p2 :same-entity s23h)
            (s24e :same-entity s25e)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 一种; 一种; 牌坊 :part 一种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 文化 :mod 古代; 文化 :mod country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :mod country; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 女性; 行为 :mod 守节; 行为 :mod 守孝; 表扬-01 :aspect habitual; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 社会 :mod country; 贞操 :possessor 妇女; 看重-01 :temporal 时代 ... (2 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: 区分-01 :ARG0 牌坊; 牌坊; 牌坊 :mod and; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个; 个; 同-00 :polarity -; 同-00 :mod 均 ... (2 more)
  you have, the gold does not: 区分-01 :ARG2 and; and :op6 等; 等; 区分-01 :aspect habitual; have-cause-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :quant 每个; 每个; 不同-01 :aspect state; have-cause-91 :aspect state
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈 ... (12 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 已; 已; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊 ... (20 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 各地 :part country; 兴建-01 :manner 大肆
  you have, the gold does not: 兴建-01 :temporal 代; 代 :mod 明清; 代 :quant 2; 各地 :mod country; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"; 表扬-01 :ARG1 旌表 ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; 方法 :part 一种; 方法 :quant 3; 方法 :unit 种; 种; 方法 :mod 旌表 ... (3 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :ARG0 当局; 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 建-01 :aspect process; 有限-01 :temporal 最后; 最后; consecutive :ARG2 达到-01 ... (9 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :mod country; have-cause-91 :ARG2 达不到-00; 达不到-00; 达不到-00 :ARG0 当局; 当局 :mod 清代; 达不到-00 :ARG1 效果; 彰显-01 :ARG1 效果; 彰显-01 :ARG1 守节; 彰显-01 :mod 守孝; 达不到-00 :cause 有限-01; 建-01 :aspect performance; 达不到-00 :aspect performance ... (1 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and ... (9 more)
  you have, the gold does not: but-91 :ARG1 要求-02; 恪守-01 :ARG0 女性; 恪守-01 :ARG1 习惯; 习惯 :topic 贞节; 要求-02 :aspect process; 遭到-01 :cause 引发-01; 引发-01 :ARG1 and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 倡议; 倡议; 倡议 :mod 平等; 平等
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :temporal 后; 后 :op1 执政-00; 执政-00; 执政-00 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民"; name :op2 "政府"; 执政-00 :aspect performance
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod and; and ... (13 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 government-organization; name :op1 "文物局"; government-organization :possessor county; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province ... (16 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person; name; 寡妇 :mod 守节 ... (1 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊; 建-01 :purpose individual-person; individual-person :mod 守节; 建-01 :temporal date-entity; date-entity; date-entity :year 1921
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state; 刻-01 :ARG1 四字 ... (6 more)
  you have, the gold does not: and :op2 刻有-01; 刻有-01; 刻有-01 :ARG1 石匾; 刻有-01 :ARG2 string-entity; string-entity; string-entity :value "节励松筠"; string-entity :quant 4; string-entity :unit 字; 字; 题写-01 :ARG1 string-entity; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统 ... (8 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :mod 略; 略; 不同-01 :cause 因应-01; 因应-01 :ARG0 形式; 地区 :mod 各; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式 ... (1 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01; 记载-01 :ARG1 and ... (15 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; identity-91 :place 上面; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 节妇; 事迹 :mod 资料; 记载-01 :place 下 ... (5 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :condition 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 兴建-01 :aspect habitual
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 ... (7 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect state; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :aspect performance; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG1 旌表-00; 旌表-00; 旌表-00 :aspect performance ... (4 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡 ... (24 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :mod 贞节; 旌表-00 :aspect performance; 允许-01 :ARG2 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :purpose 立碑-01; 立碑-01; 立碑-01 :ARG1 碑; 碑 ... (16 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; 惨死-01 :ARG0 name; individual-person :place city ... (2 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; have-org-role-91 :aspect state; 撰写-01 :purpose individual-person; 惨死-01 :ARG1 individual-person; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal 民国
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant 至少; 至少 :op1 10; and :op2 列为-01; 列为-01 :ARG1 节孝坊; 节孝坊; 节孝坊 :mod 母; 母; 节孝坊 :possessor individual-person; individual-person; individual-person :name name; 位于-01 :ARG0 节孝坊 ... (2 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; 节孝坊 :mod individual-person ... (6 more)
  you have, the gold does not: and :op1 坊; 坊; 坊 :mod 贞孝; 贞孝; 坊 :possessor family; family; family :name name; 位于-01 :ARG0 坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state ... (11 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :quant 11; 牌坊 :mod 总共; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state ... (12 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; 牌坊 :quant 总共; 总共 :op1 11; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity ... (11 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; identity-91 :mod 其实; 其实; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 关怀-01 :aspect process; 关怀-01 :polarity -; and-contrast :topic 贞节牌坊; 贞节牌坊
  you have, the gold does not: and; and :op1 认为-01; 学者 :quant 有; 有; 认为-01 :ARG1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; identity-91 :aspect state; and :op2 进行-01; 进行-01 :polarity - ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (110 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s2) :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap have-cause-91(s3)); (identity-91(s3) :before 看重-01(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (author :full-affirmative have-cause-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (区分-01(s4) :overlap have-cause-91(s4)); (区分-01(s4) :overlap 不同-01(s4)); (区分-01(s4) :overlap 表扬-01(s4)); (author :full-affirmative have-cause-91(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :before 存在-01(s5)); (追溯-02(s5) :overlap 记载-01(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (追溯-02(s5) :overlap 保证-01(s5)); (author :full-affirmative 记载-01(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (拨发-01(s7) :overlap 兴建-01(s7)) ... (91 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :part 种; 种 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :mod 古代; 产物 :possessor country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :possessor country; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 表扬-01 :ARG1 行为; 行为 :mod and; and; and :op1 守节; 守节 ... (3 more)
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 表扬-01 :ARG1 女性; 表扬-01 :ARG2 行为; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect state ... (12 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00 ... (9 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈; and :op4 牌坊; 牌坊 ... (17 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (7 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝 ... (14 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 各地 :part country; 兴建-01 :manner 大肆
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 2; 代 :mod 明清; country :part 各地; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (5 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种; 方法 :quant 3 ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 ... (11 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 各地; 各地; country :part 各地; 设立-01 :mod 最后; have-cause-91 :ARG2 达-01; 达-01; 达-01 :polarity -; 达-01 :ARG1 效果; 效果 :mod 彰显-01; 彰显-01 :ARG1 守节-01; 守节-01; 守节-01 :aspect state; 彰显-01 :ARG2 守孝-00 ... (8 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01 :ARG1 贞节; 要求-02 :aspect performance; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; 女性; 引发-01 :ARG1 解放-01; and :op2 倡议-01; and; and :op1 平等-01; 平等-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 恪守-01 :ARG1 习惯; 习惯 :mod 贞节; 要求-01 :aspect state; 遭到-01 :cause 倡议-01; and :op2 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议-01; 遭到-01 :temporal 不久
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (13 more)
  you have, the gold does not: 发现-01 :ARG0 文物局; 文物局; 文物局 :possessor county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country; country :name name ... (12 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person; name; 寡妇 :mod 守节 ... (2 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :quant 1; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01; 建-01 :ARG1 牌坊; 建-01 :purpose individual-person ... (7 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state; 刻-01 :ARG1 四字 ... (6 more)
  you have, the gold does not: and :op2 刻有-01; 刻有-01; 刻有-01 :ARG1 石匾; 刻有-01 :ARG2 字; 字; 字 :quant 4; 字 :mod string-entity; string-entity; string-entity :value "节励松筠"; 题写-01 :ARG1 字; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统 ... (7 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 地区 :quant 各; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :mod 略; 略; 不同-01 :cause 因应-01; 因应-01 :ARG0 形式; 地区 :mod 各; 不同-01 :aspect state; but-91 :ARG2 None; None; None :op1 identity-91; identity-91 :ARG1 形式 ... (3 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (18 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :mod 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; identity-91 :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 资料 ... (9 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01 :mod 必须; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 得到-01 :ARG1 准许; 准许; 准许 :mod 官方; 官方; have-condition-91 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance ... (11 more)
  you have, the gold does not: and; and :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 掌控-01 :aspect habitual; and :op2 consecutive; consecutive :op1 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :aspect habitual; 报告-01 :aspect habitual; consecutive :op2 上报-01; 上报-01 :ARG2 礼部 ... (4 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (20 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 北洋; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :ARG0 旌表; 褒扬-00 :aspect performance; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG1 坊; 坊; 建-01 :aspect performance; and :op2 立碑-00 ... (12 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person ... (7 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 检察厅; 检察厅; 检察厅 :mod 高等; 高等; 检察厅 :possessor province; province; province :name name; have-org-role-91 :ARG3 检察长; 撰写-01 :purpose individual-person; 惨死-01 :ARG0 individual-person; 惨死-01 :place city; 惨死-01 :aspect performance ... (3 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :part 节孝坊; and :op2 列为-01; 列为-01 :ARG1 节孝坊; 节孝坊; 节孝坊 :possessor 母; 母; 母 :possessor individual-person; individual-person; individual-person :name name; 位于-01 :ARG0 节孝坊; name :op2 "县" ... (2 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏"; 贞孝坊 :place district; district; district :name name; city :part district; 节孝坊 :mod individual-person; individual-person ... (8 more)
  you have, the gold does not: 贞孝坊 :mod 林氏; 林氏; 位于-01 :ARG0 贞孝坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; 节孝坊 :mod 黄氏; 黄氏; 位于-01 :ARG0 节孝坊; 位于-01; 位于-01 :ARG1 park ... (5 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03 ... (9 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现时; 现时; exist-91 :mod 还; exist-91 :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity ... (8 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊; 贞节牌坊
  you have, the gold does not: and; and :op1 认为-01; 学者 :quant 有; 有; 认为-01 :ARG1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect activity; identity-91 :aspect state; and :op2 关怀-01 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)) ... (113 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s2) :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap have-cause-91(s3)); (have-cause-91(s3) :overlap identity-91(s3)); (have-cause-91(s3) :overlap 看重-01(s3)); (have-cause-91(s3) :overlap 用于-01(s3)); (have-cause-91(s3) :overlap 表扬-01(s3)); (have-cause-91(s3) :overlap 守节-01(s3)); (have-cause-91(s3) :overlap 守孝-00(s3)); (author :full-affirmative have-cause-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (document-creation-time :overlap have-cause-91(s4)); (have-cause-91(s4) :overlap 区分-02(s4)); (have-cause-91(s4) :overlap 不同-01(s4)); (have-cause-91(s4) :overlap 表扬-01(s4)); (author :full-affirmative have-cause-91(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)) ... (123 more)

In the lists of differences, relations are written with concepts in place of variables: `parent :role child`; a concept alone is a node.

## Tools

You have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated by them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets (senses and numbered roles) of a lemma; language is "zh".

## How to work

1. Go through the differences and summarize the annotator's errors: which mistakes it makes in both runs and in several documents, which are one-off, and, if there are notes, which come from a point of the notes that is wrong or misleading.
2. Call `search_guidelines` for the points you found, one search per point, and `propbank_lookup` where a point is about a sense or its roles. Do this before you write: do not skip this step.
3. Decide what to change in the notes as they stand: what to **modify** (a point that is wrong, unclear or too narrow), what to **add** (a point that is missing), what to **delete** (a point that the gold contradicts, that repeats the specification or another point, or that did not help).

- The notes are a list of bullet points: every line starts with `- ` and makes one point.
- Decide for yourself, point by point, whether a point is best written as a general rule or as a recorded case (particular words or a construction with the correct annotation): whichever will help most on other documents.
- The notes are never rewritten as a whole: whatever your edits do not touch stays exactly as it is. Make the edits the errors call for, each for an error you found.
- The notes come after the specification; do not repeat what the specification already says.
- The annotator reads the notes in full before every annotation. Notes that grow too long may become hard to follow.

## Your answer

First a section `## Errors`: the errors you found, one bullet each. Then a section `## Edits` holding one JSON list in a ```json block and nothing after it. Each edit is an object:

- `{"op": "modify", "old": "<a whole line of the notes, copied exactly>", "new": "- <the line as it should read>", "why": "<one line, like a commit message>"}`
- `{"op": "add", "new": "- <the new line>", "why": "..."}`
- `{"op": "delete", "old": "<a whole line of the notes, copied exactly>", "why": "..."}`

An edit whose `old` is not exactly one line of the notes is not applied. An empty list is a valid answer.
