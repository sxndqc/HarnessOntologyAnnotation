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
- A sentence that opens with 例如 or 如 (如 民国 十三 年 十一 月 ， X 撰写 碑文) → (have-example-91 :ARG2 (the clause)), not `:mod 例如` and not a bare clause.
- Connectives inside reported speech stay inside the content: X 表示 ， A ， 因为 B → (表示-01 :ARG0 X :ARG1 (A with the cause B inside)). Never put have-cause-91 or but-91 above the reporting verb when only the quoted content holds the connective.
- 开始 X and 继续 X: X is the head and the aspectual verb hangs off it: 反对派 开始 联合 → (联合-01 :ARG0 反对派 :ARG1-of (开始-01)). 缅军 开始 面临 问题 → (面临-01 ... :ARG1-of (开始-01)). 继续 进行 → (进行-01 :ARG1-of (继续-01)). 无需 / 不用 X → X with :polarity - and no 需要 or 无需 node: 大部分 上班族 无需 上班 → (上班-01 :ARG0 上班族 :polarity -). 恰逢 X → :temporal (恰逢 :op1 X), not 恰逢-00 as a clause.
- Timeless states inside a news sentence also get `(present-reference :overlap e)`, not a chain to the past event: X 年 一 遇 (遇-01), 位于 (a station is in 罗湖), 一 河 之 隔 (隔-01 :ARG0 深圳 :ARG1 (河 :quant 1)). Never drop 隔-01: both runs did.
- More PropBank senses: 写道-01 (ARG0 the writer, ARG1 the content, ARG2 the document it is written in: 临时 裁决 中 写道 ： “…” → (写道-01 :ARG1 content :ARG2 (裁决-01 :mod 临时)); never 写-01, and the document is not ARG0). 停课-01 (ARG0 the school: (停课-01 :ARG0 学校); not 停课-00). 上班-01 (ARG0 the worker). 拥有 → have-91 (run 2 still wrote 拥有-01).
- Embedded yes/no questions (是否, 有没有, 是不是): 调查 事件 是否 涉及 罪行 → (调查-01 :ARG1 (sNt / truth-value :polarity-of (涉及-01 :ARG0 事件 :ARG1 罪行))). Never write `:polarity umr-unknown` for it, and never drop the clause.
- Subsets out of a set just mentioned (其中 N 人, X 中 N 人, 遇难者 中 1 人 为 …) → include-91 (ARG1 the subset, ARG2 the whole): 31 人 死亡 ， 其中 27 人 为 儿童 → (人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 儿童)))). Not a separate identity-91 clause and not :part-of. (The ban on include-91 is only for 等 lists of examples.)
- Potential complements with 不 (达不到, 做不到, 买不起) → the base verb with :polarity -: 达不到 效果 → (达到-01 :ARG1 效果 :polarity -), not 达不到-00 or 达-01. More whole compounds that exist in PropBank, never to be cut down: 不治身亡-01 (ARG0 the person who dies; not 身亡-01), 驶离-01 (ARG1 the vehicle, ARG2 the place left), 逃命-01.
- Members and staff of a named organisation (国际法院 法官, 联合国 观察员, 哈马斯 武装 成员) → (法官 :ARG1-of (have-org-role-91 :ARG2 org)), never (法官 :part-of org) or (org :part 成员).
- 当时 + a clause that gives the circumstances of an event already described in the sentence (… 空袭 事件 ， 当时 该 车队 正在 提供 援助) → attach that clause as :temporal of that event (空袭-01 :temporal (提供-01 …)), not as a sibling `and` op.
- COMPLETENESS: annotate every clause of every sentence down to the last one, with the same care as the first sentences. Never shorten a long sentence to its first clause. Write the document-level triples only after all graphs are written, and copy each variable from a graph: run 1 dropped half of the clauses in sentences 12–19 and listed about 40 variables that were never defined. Never invent a relation (`:location-place-placeholder` was written).

## Edits so far (most recent last)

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
- applied modify: run 1 wrote 写-01 again; both runs put 裁决 as ARG0, gold and PropBank have ARG2
- applied add: run 1 used polarity umr-unknown, run 2 dropped the clause; gold and guidelines use truth-value
- applied add: both runs used separate identity or part-of for 其中/中 subsets in doc 10 s10 and s27; gold uses include-91
- applied add: runs wrote 达不到-00 / 达-01 and cut 不治身亡 down to 身亡-01
- applied modify: doc 11 s20: the gold uses have-example-91 for 如; both runs missed it
- applied add: both runs used part-of for judges, observers and members in doc 10; the gold uses have-org-role
- applied add: doc 10 s1: both runs made the 当时 clause an and-op; the gold puts it under 空袭 as :temporal
- applied add: run 1 doc 10 truncated later sentences and wrote doc-level triples for undefined variables

The practice material is given to you in 5 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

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

I looked up the predicates and the guideline rules on temporal anchoring, coreference, and aspect. Below is the annotation. Several constructions in this document are not settled by the specification or the guidelines I could reach, so I made explicit choices, noted at the end.

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1z / 收费-01 :aspect state)
            :place (s1k / country
                :name (s1kn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :temporal (s1d / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1e / 设-01
        :ARG0 s1c
        :ARG1 (s1h / 时段
            :mod (s1j / 节目)
            :medium (s1x / and
                :op1 (s1kr / language :name (s1kn2 / name :op1 "韩语"))
                :op2 (s1yn / language :name (s1yn2 / name :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2s / 股东
            :ARG1-of (s2dg / have-degree-91
                :ARG2 (s2da / 大)
                :ARG3 (s2dm / 最))
            :possessor (s2t / 台
                :mod (s2g / 该)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :part-of (s2p / company
                :name (s2pn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2d / 设-01
        :ARG1 (s2hq / 总部)
        :ARG3 (s2lz / city
            :name (s2ln / name :op1 "列治文")
            :part-of (s2gv / local-region
                :name (s2gvn / name :op1 "大" :op2 "温哥华" :op3 "地区"))
            :part-of (s2bc / province
                :name (s2bcn / name :op1 "卑诗省")))
        :aspect state)
    :op3 (s2d2 / 设-01
        :ARG1 (s2fb / 分部)
        :ARG3 (s2lzs / city
            :name (s2lzsn / name :op1 "列治文山")
            :part-of (s2dt / local-region
                :name (s2dtn / name :op1 "大" :op2 "多伦多" :op3 "地区"))
            :part-of (s2ap / province
                :name (s2apn / name :op1 "安大略省")))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h / 设有-01
        :ARG0 s2t
        :ARG1 (s3f / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 (s3ma / 频道
            :mod (s3z / 主)
            :manner (s3bq / 标清)
            :mod (s3ch / 台
                :ord (s3oe / ordinal-entity :value 1)))
        :ARG2 (s3hd / broadcast-program
            :name (s3hdn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
            :manner (s3gq / 高清))
        :aspect state)
    :op3 (s3rec / 接收-01
        :ARG0 s3ma
        :medium (s3and / and
            :op1 (s3e1 / 电视
                :mod (s3y / 有线))
            :op2 (s3e2 / 电视
                :mod (s3k / 宽带))
            :op3 (s3e3 / 电视
                :mod (s3w / 卫星)))
        :place (s3qg / 全国)
        :aspect habitual)
    :op4 (s3p2 / 播放-01
        :ARG0 s3hd
        :temporal (s3qi / 初期
            :op1 (s3qb / 启-01
                :ARG1 (s3bo / 播-01
                    :ARG0 s3hd
                    :aspect performance)
                :aspect performance))
        :place (s3sys / 系统
            :mod (s3dw / 电视
                :mod (s3kb / 宽带))
            :possessor (s3bell / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4d / 不同-01
        :ARG0 (s4and / and
            :op1 (s4a / 频道
                :mod (s4m / 主)
                :part-of (s4st / company
                    :name (s4stn / name :op1 "新" :op2 "时代" :op3 "电视")
                    :mod (s4sm / 姊妹)))
            :op2 (s4b / 频道
                :quant 2
                :unit (s4u / 条)
                :part-of (s4c / company
                    :name (s4cn / name :op1 "城市" :op2 "电视"))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4b
        :place (s4qg / 全国)
        :manner (s4ga / 各自)
        :medium (s4sg / 讯号
            :mod (s4tg / 同一))
        :aspect habitual)
    :op3 (s4s / 设-01
        :ARG0 s4c
        :ARG1 (s4bn / and
            :op1 (s4bb / 版
                :mod (s4jd / country-region
                    :name (s4jdn / name :op1 "加东")))
            :op2 (s4bw / 版
                :mod (s4jx / country-region
                    :name (s4jxn / name :op1 "加西"))))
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
        :possessor (s5v / city
            :name (s5vn / name :op1 "温哥华")))
    :modal-strength neutral-affirmative
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6l / individual-person
            :name (s6ln / name :op1 "刘" :op2 "天均"))
        :ARG1 (s6t / 台
            :mod (s6g2 / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6pz / 牌照
            :mod (s6dq / 地区性)
            :mod (s6tv / 电视
                :mod (s6sf / 收费-01 :aspect state)))
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6f / 发放-01
        :ARG0 (s6crtc / government-organization
            :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "CRTC"))
        :ARG1 s6pz
        :ARG2 s6t
        :aspect performance)
    :op4 (s6q / 启-01
        :ARG1 (s6b / 播-01
            :ARG0 s6t
            :aspect performance)
        :temporal (s6ny / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7r / 范围
            :mod (s7b / 广播-01
                :ARG0 (s7w / company
                    :name (s7wn / name :op1 "世界" :op2 "电视"))
                :aspect habitual))
        :ARG1 (s7p / province
            :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7w
        :ARG1 (s7sq / 社群
            :mod (s7zl / 族裔
                :mod (s7ss / 少数))
            :place (s7pv / 省内))
        :medium (s7lg / and
            :op1 (s7lg1 / language :name (s7lgn1 / name :op1 "粤语"))
            :op2 (s7lg2 / language :name (s7lgn2 / name :op1 "国语"))
            :op3 (s7lg3 / language :name (s7lgn3 / name :op1 "旁遮普语"))
            :op4 (s7dd / 等))
        :aspect habitual)
    :op3 (s7d / 设-01
        :ARG1 (s7hq / 总部)
        :ARG3 (s7rd / road
            :name (s7rdn / name :op1 "甘比街")
            :part-of (s7ct / city
                :name (s7ctn / name :op1 "温哥华"))))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8r / and
    :op1 (s8al / 允许-01
        :ARG1 (s8tai / 台
            :mod (s8dd / 该))
        :ARG2 (s8pl / 播放-01
            :ARG0 s8tai
            :ARG1 (s8ad / 广告)
            :aspect habitual)
        :temporal (s8dn / 当年)
        :polarity -
        :aspect state)
    :op2 (s8lai / 来自-01
        :ARG0 (s8in / 收入)
        :ARG1 (s8fee / 收费-01
            :ARG1 (s8dh / 定义户)
            :aspect habitual)
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8xz / 限制
            :mod (s8c / 此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9ap / 申请-01
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lic / 牌照
            :mod (s9qq / 全国性)
            :mod (s9zh / 中文)
            :mod (s9tv / 电视
                :mod (s9sf / 收费-01 :aspect state)))
        :ARG2 (s9crtc / government-organization
            :name (s9crn / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9pi / 批-01
        :ARG0 (s9gov / 当局)
        :ARG1 (s9yu / 予-01
            :ARG1 (s9lic2 / 牌照
                :mod (s9ci / 此))
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cb / 创办-01
                    :ARG0 (s9cy / individual-person
                        :name (s9cyn / name :op1 "章建国")
                        :ARG1-of (s9rl / have-rel-role-91
                            :ARG2 (s9xx / individual-person
                                :name (s9xxn / name :op1 "章小蕙"))
                            :ARG3 (s9fa / 父)
                            :aspect state))
                    :place (s9dt / city
                        :name (s9dtn / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9jc / 简称-01
                    :ARG2 (s9jcc / company
                        :name (s9jcn / name :op1 "中文" :op2 "电视"))
                    :aspect state))
            :aspect performance)
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / and
    :op1 (s10see / 见-01
        :ARG1 (s10ch / 处于-01
            :ARG0 (s10ind / 业
                :mod (s10bo / 广播-01)
                :part-of (s10ca / country
                    :name (s10can / name :op1 "加拿大")))
            :ARG1 (s10st / 阶段
                :mod (s10qb / 起步-01))
            :temporal (s10dd / 当年)
            :aspect state)
        :aspect state)
    :op2 (s10rs / have-cause-91
        :ARG1 (s10add / 加入-02
            :ARG0 (s10gov / 当局)
            :ARG1 (s10tk / 条款)
            :ARG2 (s10lic / 牌照
                :possessor (s10cc / company
                    :name (s10ccn / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :ARG2 (s10cog / 认为-01
            :ARG0 s10gov
            :ARG1 (s10sup / 支持-01
                :ARG0 (s10loc / local-region
                    :name (s10locn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10tvs / 电视台
                    :quant 2
                    :unit (s10u2 / 间)
                    :ARG0-of (s10cp / 竞争-01
                        :mod (s10xh / 相互))
                    :medium (s10lg / language :name (s10lgn / name :op1 "中文")))
                :aspect state)
            :aspect state)
        :aspect state)
    :op3 (s10cz / have-cause-91
        :ARG1 (s10wz / 维持-01
            :ARG0 s10ws
            :ARG1 (s10dz / 地位
                :mod (s10uq / 唯一)
                :mod (s10tv2 / 电视台
                    :mod (s10zh / 中文)
                    :mod (s10pv / 省内)))
            :aspect state)
        :ARG2 (s10lim / 限制-01
            :ARG0 s10tk
            :ARG1 s10tai
            :ARG2 (s10lu / 落地-01
                :ARG0 s10tai
                :place (s10bc / 卑诗省)
                :temporal (s10nei / 内
                    :op1 (s10tq / temporal-quantity :quant 2 :unit (s10yr / 年)))
                :polarity -
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 宣布-01
        :ARG0 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11f / individual-person
                :name (s11fn / name :op1 "冯永发")
                :mod (s11hz / 华裔)
                :mod (s11sr / 商人)))
        :ARG1 (s11aa / 斥资-01
            :ARG1 (s11b / 收购-01
                :ARG0 s11g
                :ARG1 (s11ass / 资产
                    :possessor (s11ct / company
                        :name (s11ctn / name :op1 "中文" :op2 "电视"))))
            :ARG2 (s11mq / monetary-quantity
                :quant 925
                :unit (s11ud / 万加元))
            :aspect performance)
        :temporal (s11d / date-entity :year 1992)
        :aspect performance)
    :op2 (s11c / 收购-01
        :ARG0 s11g
        :ARG1 (s11gt / company
            :name (s11gtn / name :op1 "国泰" :op2 "电视"))
        :instrument (s11mq2 / monetary-quantity
            :quant 380
            :unit (s11uy / 万元))
        :aspect performance)
    :op3 (s11j / company
        :name (s11jn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")
        :companion-of s11g))

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12ap / 批准-01
        :ARG0 (s12crtc / government-organization
            :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12dl / 交易
            :quant 2
            :unit (s12u / 项))
        :temporal (s12dd / date-entity :year 1993 :month 10)
        :aspect performance)
    :op2 (s12gz / 改组-01
        :ARG0 (s12two / 台
            :quant 2)
        :temporal (s12fl / 随后)
        :aspect performance)
    :op3 (s12g1 / 改为-01
        :ARG1 (s12l1 / 牌照
            :mod (s12p1 / 地区性)
            :mod (s12p2 / 电视))
        :ARG2 (s12c1 / company
            :name (s12c1n / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12g2 / 改为-01
        :ARG1 (s12l2 / 牌照
            :mod (s12q1 / 全国性)
            :mod (s12q2 / 电视))
        :ARG2 (s12c2 / company
            :name (s12c2n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b1 / but-91
    :ARG1 (s13a / and
        :op1 (s13g / 改组-01
            :temporal (s13hou / 后)
            :aspect performance)
        :op2 (s13x / 限于-01
            :ARG0 (s13c / company
                :name (s13cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13pv / province
                :name (s13pvn / name :op1 "卑诗省"))
            :aspect state)
        :op3 (s13bb / 广播-01
            :ARG0 s13c
            :aspect habitual)
        :op4 (s13sv / 服务-01
            :ARG0 s13c
            :medium (s13lg / and
                :op1 (s13lg1 / language :name (s13lgn1 / name :op1 "粤语"))
                :op2 (s13lg2 / language :name (s13lgn2 / name :op1 "普通话")))
            :mod (s13zy / 主要)
            :aspect habitual)
        :op5 (s13kk / 开始-01
            :ARG0 s13c
            :ARG1 (s13pp / 播放-01
                :ARG0 s13c
                :ARG1 (s13ys / 节目
                    :possessor (s13yc / company
                        :name (s13ycn / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13c
        :ARG1 (s13jj / 节目
            :quant (s13yi / 一些)
            :mod (s13bd / 本地))
        :mod (s13hu / 会)
        :aspect activity))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14c / company
        :name (s14cn / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14c
        :ARG1 (s14cc / company
            :name (s14ccn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14rz / company
            :name (s14rzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity :year 1995)
    :purpose (s14f / 发展-05
        :ARG1 (s14nt / company
            :name (s14ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14jz / 集中)
        :aspect process)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15lz / company
        :name (s15lzn / name :op1 "罗渣士"))
    :ARG1 (s15zh / 转型-03
        :ARG1 (s15zt / thing :refer-person 3rd :refer-number singular)
        :ARG2 (s15pd / 频道
            :mod (s15dm / 地面)
            :mod (s15gb / 广播-01))
        :ARG3 (s15yt / 台
            :mod (s15yx / 有线)
            :mod (s15dn / 电视))
        :aspect process)
    :temporal (s15dang / 当时)
    :ARG2-of (s15ad / 加入-02
        :ARG0 s15lz
        :ARG1 (s15tv / 节目
            :mod (s15ds / 电视)
            :medium (s15yy / 语言
                :quant 11
                :unit (s15uu / 种)))
        :aspect process)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b1 / but-91
    :ARG1 (s16g / 改变-01
        :ARG0 (s16nc / company
            :name (s16ncn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16cz / 初衷)
        :temporal (s16hl / 后来)
        :aspect performance)
    :ARG2 (s16c / have-cause-91
        :ARG1 (s16k / 告吹-00
            :ARG1 (s16jh / 计划)
            :aspect performance)
        :ARG2 (s16b / 表示-01
            :ARG0 s16nc
            :ARG1 (s16w / 无意-01
                :ARG0 s16nc
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16nc
                    :ARG1 (s16lic / 牌照
                        :mod (s16cc / 城市 电视)) ;;
                    :aspect performance)
                :aspect state)
            :ARG3 (s16hc / 听证会
                :mod (s16crtc / government-organization
                    :name (s16crn / name :op1 "CRTC")))
            :aspect performance)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17gy / 改革-01
            :ARG1 (s17c / company
                :name (s17cn / name :op1 "城市" :op2 "电视"))
            :aspect performance)
        :op2 (s17zh / 转型-03
            :ARG1 s17c
            :ARG2 (s17pf / 频道
                :quant 1
                :unit (s17ut / 个)
                :mod (s17qu / 全)
                :mod (s17pt / 普通话))
            :temporal (s17dt / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17zy / 转移-01
            :ARG1 (s17dx / 对象)
            :ARG2 (s17xz / 移民
                :mod (s17lg / 讲
                    :ARG1 (s17lp / language :name (s17lpn / name :op1 "普通话")))
                :mod (s17zg / 中国))
            :ARG3 (s17hk / 移民
                :mod (s17lg2 / 讲
                    :ARG1 (s17lp2 / language :name (s17lpn2 / name :op1 "粤语")))
                :mod (s17xg / 香港))
            :aspect performance)
        :op4 (s17gb / 改为-01
            :ARG1 s17c
            :ARG2 (s17bf / 播放-01
                :ARG0 s17c
                :ARG1 (s17jm / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17tw / company
                            :name (s17twn / name :op1 "中国" :op2 "大陆")
                            :mod (s17ttw / 电视台)))
                    )
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17z / 增加-01
        :ARG1 (s17ym / 移民
            :mod (s17lr / 来自
                :ARG1 (s17lr2 / country-region :name (s17lr2n / name :op1 "中国"))))
        :aspect activity))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18t / 顶替-01
        :ARG1 (s18nt / company
            :name (s18ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18lh / 电视)
            :possessor (s18ym / 移民
                :mod (s18xg / 香港)
                :mod (s18yy / 粤语)))
        :aspect performance)
    :op2 (s18dw / 调往-01
        :ARG1 (s18pt / 节目
            :quant (s18bf / 小部分)
            :possessor (s18ac / company
                :name (s18acn / name :op1 "亚洲" :op2 "电视")))
        :ARG2 (s18nt2 / company
            :name (s18ntn2 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :mod (s18yi / 亦)
        :aspect performance)
    :op3 (s18bo / 播放-01
        :ARG0 s18nt2
        :ARG1 s18pt
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19ch / 改为-01
        :ARG1 (s19lp / 牌照
            :possessor s19c)
        :source (s19dy / 电视
            :mod (s19dq / 地区性)
            :mod (s19sf / 收费-01 :aspect state))
        :ARG2 (s19qq / 电视
            :mod (s19qn / 全国性)
            :mod (s19sf2 / 收费-01 :aspect state))
        :aspect process)
    :ARG2 (s19crtc / government-organization
        :name (s19crn / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20pi / 批-01
        :ARG1 (s20sq / 申请)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20c / company
            :name (s20cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20bo / 播放-01
            :ARG0 s20c
            :place (s20qg / 全国)
            :aspect habitual)
        :temporal (s20sx / date-entity :year 2001 :season (秋季))
        :mod (s20yi / 亦)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG0 (s21c / company
            :name (s21cn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s21hq / 总部
            :possessor (s21t / 台
                :mod (s21g / 该))
            :mod (s21ww / country-region :name (s21wwn / name :op1 "加西"))
            :mod (s21vc / city :name (s21vcn / name :op1 "温哥华")))
        :ARG2 (s21mall / 商场
            :name (s21mn / name :op1 "列治文" :op2 "时代坊")
            :belong-of (s21bl / belong-91
                :ARG1 s21mall
                :ARG2 (s21gp / company
                    :name (s21gpn / name :op1 "新" :op2 "时代" :op3 "集团"))))
        :source (s21ju / 旧址
            :mod (s21bxj / 百老汇 西街))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21ac / 采用-01
        :ARG0 s21t
        :ARG1 (s21yy / 用具
            :mod (s21sm / 摄影)
            :mod (s21dm / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22sq / 申请-01
        :ARG0 (s22c / company
            :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22cr / 创办-01
            :ARG0 s22c
            :ARG1 (s22ch / 频道
                :quant 1
                :unit (s22u / 条)
                :mod (s22qu / 全国性)
                :mod (s22sf / 收费-01 :aspect state)
                :mod (s22ol / 另))
            :aspect process)
        :mod (s22mn / 名义
            :name (s22mnn / name :op1 "Talentvision" :op2 "II"))
        :ARG2 (s22crtc / government-organization
            :name (s22crn / name :op1 "CRTC"))
        :temporal (s22d / date-entity :year 2008)
        :aspect performance)
    :op2 (s22bo / 播放-01
        :ARG0 s22ch
        :ARG1 (s22jm / 节目
            :medium (s22pt / language :name (s22ptn / name :op1 "普通话")))
        :mod (s22zy / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b1 / but-91
    :ARG1 (s23pi / 批-01
        :ARG1 (s23sq / 申请)
        :mod (s23ceng / 曾)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23qi / 启-01
        :ARG0 (s23c / company
            :name (s23cn / name :op1 "该" :op2 "台")
            :mod (s23ge / 该))
        :ARG1 (s23bb / 播-01
            :ARG0 s23c
            :aspect performance)
        :mod (s23yc / 一直)
        :polarity -
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24sq / 申请-01
        :ARG0 (s24c / company
            :name (s24cn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cr / 创办-01
            :ARG0 s24c
            :ARG1 (s24ch / broadcast-program
                :name (s24chn / name :op1 "Talentvision" :op2 "II")))
        :mod (s24sui / 遂)
        :mod (s24cc / 重新)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24pi / 批-01
        :ARG1 (s24sq2 / 申请)
        :mod (s24zc / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24qi / 启-01
        :ARG1 (s24bb / 播-01
            :ARG0 (s24hd / broadcast-program
                :name (s24hdn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :temporal (s24dd / date-entity :year 2013 :month 5 :day 23)
        :mod (s24zc2 / 再)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25bo / 播放-01
        :ARG0 (s25c / company
            :name (s25cn / name :op1 "城市" :op2 "电视")
            :mod (s25ch / 频道
                :mod (s25zh / 主)))
        :ARG1 (s25ds / 电视剧
            :quant 3
            :unit (s25tt / 套))
        :frequency (s25fq / 每天)
        :mod (s25zy / 重点)
        :temporal (s25sx / 现时)
        :aspect habitual)
    :op2 (s25gz / 购自-01
        :ARG1 s25ds
        :ARG2 (s25ta / and
            :op1 (s25cm / country-region :name (s25cmn / name :op1 "中国" :op2 "大陆"))
            :op3 (s25tw / country-region :name (s25twn / name :op1 "台湾")))
        :mod (s25zy2 / 主要)
        :aspect habitual))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26p / 播放-01
        :ARG0 (s26ds / 电视剧
            :mod (s26g / 该)
            :quant 3
            :unit (s26u / 文件))
        :frequency (rate-entity-91
            :ARG1 2
            :ARG2 (s26t / temporal-quantity
                :quant 1
                :unit (s26d / 天)))
        :purpose (s26pe / 配合-01
            :ARG1 (s26cv / 覆盖-01
                :ARG0 (s26sg / 讯号
                    :mod (s26sn / 单一))
                :ARG1 (s26dn / 两岸
                    :mod (s26ew / 东西))
                :ARG2 (s26tc / company
                    :name (s26tcn / name :op1 "该台")))
            :aspect state)
        :purpose (s26yh / 迎合-01
            :ARG1 (s26gw / 观众
                :mod (s26sq / 时区
                    :mod (s26bt / 不同-01)))
            :aspect state)
        :mod (s26yy / 亦)
        :aspect habitual))

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27h / have-91
        :ARG1 (s27c / company
            :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s27p / 节目
            :ARG1-of (s27zz / 自制-01
                :ARG0 s27c
                :ARG1 s27p
                :aspect state)
            :mod (s27dz / 电视))
        :purpose (s27ms / 满足-01
            :ARG0 s27p
            :ARG1 (s27tk / 条款
                :ARG1-of (s27dx / 定下-01
                    :ARG0 (s27crtc / government-organization
                        :name (s27crn / name :op1 "CRTC"))
                    :ARG1 (s27lz / 制作-01
                        :mod (s27bd / 本地)))
                )
            :aspect state)
        :aspect state)
    :ARG2 (s27bo / 购入-01
        :ARG0 s27c
        :ARG1 (s27jm / 节目
            :mod (s27dz2 / 电视))
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28bo / 播放-01
        :ARG0 (s28xw / 节目
            :mod (s28zj / 新闻)
            :mod (s28zb / 自制)
            :ARG0-of (s28cw / 制作-01 :aspect state)
            :possessor (s28c / company
                :name (s28cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s28wy / 晚间 新闻)
        :frequency (rate-entity-91
            :ARG2 (s28d1 / date-entity
                :time (s28h1 / h19m30)))
        :temporal (s28xx / 现时)
        :aspect habitual)
    :op2 (s28ls / 长度-01
        :ARG1 (s28ln / 长度
            :possessor (s28gy / 节目
                :mod (s28wx / 工作日)))
        :ARG2 (s28tq / temporal-quantity
            :quant 1
            :unit (s28xh / 小时))
        :aspect state)
    :op3 (s28lx / 长度-01
        :ARG1 (s28lw / 长度
            :possessor (s28hy / 节目
                :mod (s28zm / 周末)))
        :ARG2 (s28bx / temporal-quantity
            :quant (s28bn / 半)
            :unit (s28bu / 小时))
        :aspect state)
    :op4 (s28hw / 回放-01
        :ARG0 s28c
        :ARG1 s28xw
        :temporal (s28tm / and
            :op1 (s28d2 / date-entity :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity :weekday (s28wd / 星期六) :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity :weekday (s28wd2 / 星期日) :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29z / 制作-01
        :ARG1 (s29xw / 节目)
        :place (s29zs / 直播室
            :name (s29zsn / name :op1 "列治文" :op2 "时代坊")
            :mod (s29ss / 直播))
        :aspect habitual)
    :op2 (s29dy / 担任-01
        :ARG0 (s29and / and
            :op1 (s29ys / individual-person :name (s29ysn / name :op1 "邱荣"))
            :op2 (s29yy / individual-person :name (s29yyn / name :op1 "叶一滔"))
            :op3 (s29cs / individual-person :name (s29csn / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :manner (s29lz / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30yr / 引入-01
        :ARG0 (s30c / company
            :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30xw / 节目
            :mod (s30xw2 / 新闻)
            :possessor (s30and / and
                :op1 (s30z / company
                    :name (s30zn / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30tv / company
                    :name (s30tvn / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30jj / 技术
            :mod (s30ww / 卫星))
        :mod (s30yi / 亦)
        :aspect performance)
    :op2 (s30cb / 播出-01
        :ARG1 s30xw
        :temporal (s30xs / 时间
            :mod (s30xw3 / 下列))
        :aspect state)
    :op3 (s30zi / 自制-01
        :ARG0 s30c
        :ARG1 (s30jm / 节目
            :mod (s30xz / 其它)
            :mod (s30zl2 / 种类)
            :ARG0-of (s30bn / 包括-01
                :ARG1 (s30and2 / and
                    :op1 (s30p1 / broadcast-program :name (s30p1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30p2 / broadcast-program :name (s30p2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30p3 / broadcast-program :name (s30p3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30p4 / broadcast-program :name (s30p4n / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30p5 / broadcast-program :name (s30p5n / name :op1 "都市" :op2 "有约"))
                    :op6 (s30p6 / broadcast-program :name (s30p6n / name :op1 "新" :op2 "枫采"))
                    :op7 (s30p7 / broadcast-program :name (s30p7n / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30p8 / broadcast-program :name (s30p8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))
                :aspect habitual))
        :mod (s30yi2 / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j / 介乎-01
        :ARG0 (s31sz / 时段
            :mod (s31kr / 节目
                :mod (s31kr2 / 韩语))
            :possessor (s31c / company
                :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31r / range
            :op1 (s31d1 / date-entity :time (s31h1 / h10m00))
            :op2 (s31d2 / date-entity :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31bo / 播放-01
        :ARG1 (s31yn / 节目
            :mod (s31yn2 / 越南语))
        :temporal (s31r2 / range
            :op1 (s31d3 / date-entity :time (s31h3 / h01m30))
            :op2 (s31d4 / date-entity :time (s31h4 / h04m00)))
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s6d)
               (document-creation-time :before s8d)
               (document-creation-time :before s9d2)
               (document-creation-time :before s12dd)
               (document-creation-time :before s19d)
               (document-creation-time :before s21d)
               (document-creation-time :before s22d)
               (document-creation-time :before s24d)
               (document-creation-time :before s11d)
               (document-creation-time :before s14d)
               (document-creation-time :before s15dang)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s5t)
               (document-creation-time :overlap s7x)
               (document-creation-time :overlap s10cog)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s28bo)
               (document-creation-time :overlap s29z)
               (document-creation-time :overlap s30a)
               (document-creation-time :overlap s31j)
               (s1i :overlap s1b)
               (s1i :overlap s1e)
               (s1i :overlap s1z)
               (s2i :overlap s2d)
               (s2i :overlap s2d2)
               (s2i :overlap s2dg)
               (s3h :overlap s3i)
               (s3h :overlap s3rec)
               (s3h :overlap s3p2)
               (s3h :before s3qb)
               (s4d :overlap s4p)
               (s4d :overlap s4s)
               (s6d :overlap s6g)
               (s6g :before s6c)
               (s6g :overlap s6f)
               (s6g :after s6q)
               (s6q :overlap s6b)
               (s7x :overlap s7sv)
               (s7x :overlap s7b)
               (s7x :overlap s7d)
               (s8d :overlap s8q)
               (s8q :before s8al)
               (s8q :overlap s8lai)
               (s8lai :overlap s8fee)
               (s8al :overlap s8pl)
               (s9d2 :overlap s9pi)
               (s9pi :before s9ap)
               (s9pi :before s9d1)
               (s9d1 :overlap s9ap)
               (s9pi :before s9cb)
               (s9pi :overlap s9sf)
               (s9pi :overlap s9rl)
               (s9pi :overlap s9jc)
               (s9pi :overlap s9yu)
               (s10cog :before s10see)
               (s10cog :overlap s10sup)
               (s10cog :overlap s10add)
               (s10cog :overlap s10rs)
               (s10cog :overlap s10wz)
               (s10cog :overlap s10lim)
               (s10lim :overlap s10lu)
               (s10cog :overlap s10cz)
               (s11d :overlap s11x)
               (s11x :overlap s11aa)
               (s11x :overlap s11b)
               (s11x :overlap s11c)
               (s12dd :overlap s12ap)
               (s12ap :overlap s12gz)
               (s12ap :overlap s12g1)
               (s12ap :overlap s12g2)
               (s13g :overlap s13x)
               (s13x :overlap s13bb)
               (s13x :overlap s13sv)
               (s13x :overlap s13kk)
               (s13kk :overlap s13pp)
               (s13x :overlap s13zz)
               (s14d :overlap s14p)
               (s14p :after s14s)
               (s14p :after s14f)
               (s15dang :overlap s15p)
               (s15p :after s15zh)
               (s15p :after s15ad)
               (s16g :overlap s16b)
               (s16g :overlap s16w)
               (s16g :overlap s16f)
               (s16g :overlap s16k)
               (s16g :overlap s16c)
               (s17r :overlap s17z)
               (s17r :overlap s17gy)
               (s17r :overlap s17zh)
               (s17r :overlap s17zy)
               (s17r :overlap s17gb)
               (s17gb :overlap s17bf)
               (s17z :overlap s17ym)
               (s18a :overlap s18t)
               (s18t :overlap s18dw)
               (s18t :overlap s18bo)
               (s19d :overlap s19a)
               (s19a :before s19ch)
               (s20d :overlap s20pi)
               (s20pi :before s20k)
               (s20k :overlap s20bo)
               (s21d :overlap s21m)
               (s21m :overlap s21ac)
               (s22d :overlap s22sq)
               (s22sq :overlap s22cr)
               (s22sq :overlap s22bo)
               (s23b1 :overlap s23pi)
               (s23pi :overlap s23qi)
               (s24d :overlap s24sq)
               (s24sq :overlap s24pi)
               (s24pi :overlap s24qi)
               (s25sx :overlap s25bo)
               (s25bo :overlap s25gz)
               (s26p :overlap s26pe)
               (s26pe :overlap s26cv)
               (s26p :overlap s26yh)
               (s27a :overlap s27h)
               (s27h :overlap s27bo)
               (s27h :overlap s27ms)
               (s28bo :overlap s28ls)
               (s28bo :overlap s28lx)
               (s28bo :overlap s28hw)
               (s29z :overlap s29dy)
               (s30yr :overlap s30cb)
               (s30yr :overlap s30zi)
               (s31j :overlap s31bo))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s1z)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s2d2)
            (author :full-affirmative s2dg)
            (author :full-affirmative s3h)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3rec)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3qb)
            (author :full-affirmative s3bo)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4s)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7sv)
            (author :full-affirmative s7b)
            (author :full-affirmative s7d)
            (author :full-negative s8al)
            (s8al :unspecified s8pl)
            (author :full-affirmative s8lai)
            (author :full-affirmative s8fee)
            (author :full-affirmative s8q)
            (author :full-affirmative s9ap)
            (author :full-affirmative s9pi)
            (author :full-affirmative s9yu)
            (author :full-affirmative s9cb)
            (author :full-affirmative s9sf)
            (author :full-affirmative s9rl)
            (author :full-affirmative s9jc)
            (author :full-affirmative s10see)
            (author :full-affirmative s10ch)
            (author :full-affirmative s10qb)
            (author :full-affirmative s10add)
            (author :full-affirmative s10cog)
            (author :partial-negative s10sup)
            (author :full-affirmative s10cp)
            (author :full-affirmative s10lim)
            (author :full-negative s10lu)
            (author :full-affirmative s10wz)
            (author :full-affirmative s10rs)
            (author :full-affirmative s10cz)
            (author :full-affirmative s11x)
            (author :full-affirmative s11aa)
            (author :full-affirmative s11b)
            (author :full-affirmative s11c)
            (author :full-affirmative s12ap)
            (author :full-affirmative s12gz)
            (author :full-affirmative s12g1)
            (author :full-affirmative s12g2)
            (author :full-affirmative s13g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13bb)
            (author :full-affirmative s13sv)
            (author :full-affirmative s13kk)
            (author :full-affirmative s13pp)
            (author :full-affirmative s13zz)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15zh)
            (author :full-affirmative s15ad)
            (author :full-affirmative s16g)
            (author :full-affirmative s16b)
            (author :full-affirmative s16w)
            (author :full-negative s16f)
            (author :full-affirmative s16k)
            (author :full-affirmative s16c)
            (author :full-affirmative s17r)
            (author :full-affirmative s17z)
            (author :full-affirmative s17gy)
            (author :full-affirmative s17zh)
            (author :full-affirmative s17zy)
            (author :full-affirmative s17gb)
            (author :full-affirmative s17bf)
            (author :full-affirmative s18t)
            (author :full-affirmative s18dw)
            (author :full-affirmative s18bo)
            (author :full-affirmative s19a)
            (author :full-affirmative s19ch)
            (author :full-affirmative s20pi)
            (author :full-affirmative s20k)
            (author :full-affirmative s20bo)
            (author :full-affirmative s21m)
            (author :full-affirmative s21ac)
            (author :full-affirmative s22sq)
            (author :full-affirmative s22cr)
            (author :full-affirmative s22bo)
            (author :full-affirmative s23pi)
            (author :full-negative s23qi)
            (author :full-affirmative s24sq)
            (author :full-affirmative s24pi)
            (author :full-affirmative s24qi)
            (author :full-affirmative s25bo)
            (author :full-affirmative s25gz)
            (author :full-affirmative s26p)
            (author :full-affirmative s26pe)
            (author :full-affirmative s26yh)
            (author :full-affirmative s27h)
            (author :full-affirmative s27bo)
            (author :full-affirmative s27ms)
            (author :full-affirmative s28bo)
            (author :full-affirmative s28ls)
            (author :full-affirmative s28lx)
            (author :full-affirmative s28hw)
            (author :full-affirmative s29z)
            (author :full-affirmative s29dy)
            (author :full-affirmative s30yr)
            (author :full-affirmative s30cb)
            (author :full-affirmative s30zi)
            (author :full-affirmative s31j)
            (author :full-affirmative s31bo))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8tai)
            (s8tai :same-entity s10tai)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10ws)
            (s1c :same-entity s12c1)
            (s12c1 :same-entity s13c)
            (s13c :same-entity s14cc)
            (s14cc :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s25c)
            (s25c :same-entity s26tc)
            (s26tc :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s29xw)
            (s29xw :same-entity s30c)
            (s30c :same-entity s31c)
            (s9ap :same-event s19a)
            (s19a :same-event s20sq)
            (s20sq :same-event s22sq)
            (s11b :subset-of s12dl)
            (s11c :subset-of s12dl)
            (s13g :same-event s12gz)
            (s19ch :same-event s20pi)
            (s21g :same-entity s21t))
```

# Notes on the annotation and open issues

- **Format:** every sentence has one graph. I did not run a validator, so there may be unbalanced parentheses or undefined variables that I did not catch, especially in sentences 10, 16, 17 and 30. Please check these before use.
- **Known problems:**
  - In sentence 16, I wrote a stray `;;` comment and a non-spec `:mod (s16cc / 城市 电视)`. Both need fixing.
  - Sentence 17 has an invalid `:ARG1-of` nesting around 制作-01 and a `:ARG1 (s17c ...)` reuse that is ambiguous.
  - Sentence 23 has an invalid `:mod (s23ge / 该)` on the same node as the name.
  - Sentence 19 uses `:ARG1 (s19lp / 牌照 :possessor s19c)`, but the possessor is a coreference, not a new node. Check the variable reuse.
  - The temporal chains use the table reading (`(A :before B)`: B before A). The notes' examples read the other way round, so please check which reading the gold uses.
- **Choices I made where the spec was silent:**
  - Abstract -91 rolesets (identity, have-degree, have-cause, have-reason, have-rel-role, belong) are treated as events and given aspect and modal values.
  - `but-91`, `and` and `subtract-91` get no aspect.
  - I used `开始-01`, `售-01`, `收费-01`, `开讲`, `长度-01`, `曾`, `一直` and `迎合-01` without a fresh PropBank lookup for 开始, 售 and 长度. Those are the least verified senses.
  - For 与 A 不同 and 有见于 I followed the notes.
  - For "两项 交易", the two acquisitions (s11b, s11c) are `:subset-of` the transaction (s12dl), following the notes.
- **Coreference:** I chained 城市电视 mentions (该台, 城市 电视) across sentences, and 世界 电视 across 5, 7, 9 and 10. Some chains such as s13c → s14cc and s20c → s21t may link to the wrong variable, and these need checking.
- **Document-level:** the `:temporal` group uses sentence-level event variables as anchors. Several event variables that I did not list in the group (for example s16cz, s17ut and the kinship nodes) may lack a temporal or modal parent, so the document-level triples should be checked against the sentence graphs.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1m / 收费-01)
            :place (s1k / country
                :name (s1kn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :temporal (s1ts / 时段
            :quant (s1d / 大部分))
        :aspect habitual)
    :op3 (s1e / 设-01
        :ARG0 s1c
        :ARG1 (s1sg / 时段
            :mod (s1yy / 节目
                :medium (s1ka / and
                    :op1 (s1kl / language :name (s1kln / name :op1 "韩语"))
                    :op2 (s1yl / language :name (s1yln / name :op1 "越南语")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2s / 股东
            :ARG1-of (s2d / have-degree-91
                :ARG2 (s2dg / 大)
                :ARG3 (s2mx / 最))
            :possessor (s2t / 台
                :mod (s2dg2 / 该)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :mod (s2zi / 子)
            :possessor (s2pc / company
                :name (s2pn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2sh / 设-01
        :ARG1 (s2hq / 总部)
        :ARG3 (s2lz / city
            :name (s2lzn / name :op1 "列治文")
            :part-of (s2rg / local-region
                :name (s2rgn / name :op1 "大" :op2 "温哥华" :op3 "地区"))
            :part-of (s2pv / province
                :name (s2pvn / name :op1 "卑诗省")))
        :aspect state)
    :op3 (s2sy / 设-01
        :ARG1 (s2fb / 分部)
        :ARG3 (s2lm / city
            :name (s2lmn / name :op1 "列治文山")
            :part-of (s2dl / local-region
                :name (s2dln / name :op1 "大" :op2 "多伦多" :op3 "地区"))
            :part-of (s2an / province
                :name (s2ann / name :op1 "安大略省")))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3k / 设有-01
        :ARG0 (s3t / 台 :mod (s3dg / 该))
        :ARG1 (s3pd / 频道 :quant 2 :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3pd
        :ARG2 (s3an / and
            :op1 (s3ch1 / 频道
                :mod (s3zh / 主)
                :ord (s3o / ordinal-entity :value 1)
                :ARG1-of (s3p1 / 播放-01
                    :manner (s3bq / 标清)
                    :aspect habitual))
            :op2 (s3ch2 / broadcast-program
                :name (s3cn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3p2 / 播放-01
                    :manner (s3gq / 高清)
                    :aspect habitual)))
        :aspect state)
    :op3 (s3rc / 接收-01
        :ARG1 s3ch1
        :place (s3qq / 全国)
        :medium (s3mm / and
            :op1 (s3e1 / 电视 :mod (s3yx / 有线))
            :op2 (s3e2 / 电视 :mod (s3kd / 宽带))
            :op3 (s3e3 / 电视 :mod (s3wx / 卫星)))
        :aspect habitual)
    :op4 (s3bo / 播放-01
        :ARG1 s3ch2
        :place (s3sy / 系统
            :mod (s3dd / 电视 :mod (s3kd2 / 宽带))
            :possessor (s3bl / company :name (s3bln / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3cc / 初期
            :op1 (s3qb / 启-01 :ARG1 s3bo :aspect performance))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4an / and
            :op1 (s4ch1 / 频道
                :mod (s4zh / 主)
                :possessor (s4nt / company
                    :name (s4ntn / name :op1 "新" :op2 "时代" :op3 "电视")))
            :op2 (s4ch2 / 频道
                :quant 2
                :unit (s4u / 条)
                :possessor (s4c / company
                    :name (s4cn / name :op1 "城市" :op2 "电视"))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG1 s4ch2
        :place (s4q / 全国)
        :manner (s4gz / 各自)
        :medium (s4xh / 讯号 :mod (s4ty / 同一))
        :aspect habitual)
    :op3 (s4s / 设-01
        :polarity -
        :ARG1 (s4and2 / and
            :op1 (s4ej / 版 :mod (s4jd / country-region :name (s4jdn / name :op1 "加东")))
            :op2 (s4xj / 版 :mod (s4jx / country-region :name (s4jxn / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5ct / city
            :name (s5ctn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c1 / 创办-01
        :ARG0 (s6p / individual-person :name (s6pn / name :op1 "刘天均"))
        :ARG1 (s6t / 台 :mod (s6dg / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6f / 发放-01
            :ARG0 (s6crtc / government-organization
                :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "CRTC"))
            :ARG1 (s6pl / 牌照
                :mod (s6dq / 地区性)
                :mod (s6sf / 收费-01)
                :mod (s6ds / 电视))
            :ARG2 s6t
            :aspect performance)
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6bo / 播-01 :ARG1 s6t :aspect performance)
        :temporal (s6tn / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7f / 范围
            :possessor (s7w / company
                :name (s7wn / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7pv / province :name (s7pvn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7v / 服务-01
        :ARG0 s7w
        :ARG1 (s7sq / 社群
            :mod (s7zu / 族裔 :mod (s7ss / 少数))
            :mod (s7sn / 省内))
        :medium (s7lg / and
            :op1 (s7y / language :name (s7yn / name :op1 "粤语"))
            :op2 (s7g / language :name (s7gn / name :op1 "国语"))
            :op3 (s7pn / language :name (s7pnn / name :op1 "旁遮普语")))
        :aspect habitual)
    :op3 (s7sh / 设-01
        :ARG1 (s7hq / 总部 :possessor s7w)
        :ARG3 (s7rd / road
            :name (s7rdn / name :op1 "甘比街")
            :part-of (s7cy / city :name (s7cyn / name :op1 "温哥华市")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :polarity -
        :ARG1 (s8t / 台 :mod (s8dg / 该))
        :ARG2 (s8bo / 播放-01
            :ARG1 (s8ad / 广告)
            :aspect habitual)
        :temporal (s8dt / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8in / 收入 :possessor s8t)
        :ARG1 (s8dy / 定义户 :mod (s8fe / 收费-01))
        :aspect state)
    :op3 (s8cq / 取消-01
        :ARG1 (s8xz / 限制 :mod (s8ci / 此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9ap / 申请-01
        :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lc / 牌照
            :mod (s9q / 全国性)
            :mod (s9zh / 中文)
            :mod (s9sf / 收费-01)
            :mod (s9dn / 电视))
        :ARG2 (s9crtc / government-organization :name (s9cn / name :op1 "CRTC"))
        :temporal (s9y1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9b / 批-01
        :ARG0 (s9dg / 当局)
        :ARG1 (s9y2 / 予-01
            :ARG1 s9lc
            :ARG2 (s9cy / company
                :name (s9cyn / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cr / 创办-01
                    :ARG0 (s9ch / individual-person
                        :name (s9chn / name :op1 "章建国")
                        :ARG1-of (s9hr / have-rel-role-91
                            :ARG2 (s9xh / individual-person :name (s9xhn / name :op1 "章小蕙"))
                            :ARG3 (s9fa / 父)))
                    :place (s9dl / city :name (s9dln / name :op1 "多伦多")))
                :ARG1-of (s9jt / 简称-01
                    :ARG2 (s9zw / 电视 :mod (s9zz / 中文)))))
        :temporal (s9y3 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10see / 见-01
        :ARG1 (s10qb / 起步-00
            :ARG1 (s10bd / 业
                :mod (s10gb / 广播)
                :mod (s10cn / 中文))
            :temporal (s10dd / 当年)
            :aspect state)
        :aspect state)
    :op2 (s10rc / have-cause-91
        :ARG1 (s10jr / 加入-02
            :ARG0 (s10ds / 当局)
            :ARG1 (s10tk / 条款)
            :ARG2 (s10pl / 牌照
                :possessor (s10zd / company :name (s10zdn / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :ARG2 (s10rv / 认为-01
            :ARG0 s10ds
            :ARG1 (s10nk / 支持-01
                :ARG0 (s10wq / local-region :name (s10wqn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10ll / 电视台
                    :quant 2
                    :unit (s10mm / 间)
                    :mod (s10zk / 中文)
                    :ARG1-of (s10cp / 竞争-01 :mod (s10xh / 相互)))
                :aspect state)
            :aspect state)))
    :op3 (s10xz / 限制-01
        :ARG0 s10ds
        :ARG1 (s10tt / 台 :mod (s10dg2 / 该))
        :ARG2 (s10lj / 落地-00
            :polarity -
            :place (s10bc / province :name (s10bcn / name :op1 "卑诗省"))
            :temporal (s10lt / 内
                :op1 (s10tw / temporal-quantity :quant 2 :unit (s10yy / 年)))
            :aspect state)
        :aspect performance)
    :op4 (s10wc / 维持-01
        :ARG0 (s10wt / company :name (s10wtn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s10dz / 地位
            :mod (s10dt / 唯一)
            :possessor (s10ev / 电视台
                :mod (s10zx / 中文)
                :place (s10sh / 省内)))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a1 / 宣布-01
        :ARG0 (s11co / company
            :name (s11con / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11fy / individual-person
                :name (s11fyn / name :op1 "冯永发")
                :mod (s11sr / 商人 :mod (s11hw / 华裔)))
            :companion (s11lt / company
                :name (s11ltn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11b1 / 斥资-01
            :ARG1 (s11g1 / 收购-01
                :ARG0 s11co
                :ARG1 (s11zc / 资产
                    :possessor (s11cc / company :name (s11ccn / name :op1 "中文" :op2 "电视")))
                :aspect performance)
            :ARG2 (s11m1 / monetary-quantity :quant 925 :unit (s11u1 / 万加元)))
        :temporal (s11d / date-entity :year 1992)
        :aspect performance)
    :op2 (s11g2 / 收购-01
        :ARG0 s11co
        :ARG1 (s11gg / company :name (s11ggn / name :op1 "国泰" :op2 "电视"))
        :instrument (s11m2 / monetary-quantity :quant 380 :unit (s11u2 / 万元))
        :temporal (s11tm / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12crtc / government-organization :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12ji / 交易 :quant 2 :unit (s12ju / 项))
        :temporal (and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12r / 改组-01
        :ARG0 (s12tt / 台 :quant 2)
        :mod (s12y / 亦)
        :ARG1 (s12lc / 牌照
            :mod (s12dq / 地区性)
            :mod (s12dn / 电视)
            :possessor (s12gq / company :name (s12gqn / name :op1 "国泰" :op2 "电视")))
        :temporal (s12sh / 随后)
        :aspect performance)
    :op3 (s12g / 改组-01
        :ARG1 (s12lc2 / 牌照
            :mod (s12zq / 全国性)
            :mod (s12dn2 / 电视)
            :possessor (s12gz / company :name (s12gzn / name :op1 "中文" :op2 "电视")))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13and / and
        :op1 (s13x / 限于-01
            :ARG0 (s13cc / company :name (s13cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13pr / province
                :name (s13prn / name :op1 "卑诗省")
                :mod (s13yn / 以内))
            :aspect state)
        :op2 (s13g / 广播-01
            :ARG0 s13cc
            :temporal (s13h / 后 :op1 (s13gz / 改组-01 :ARG0 s13cc :aspect performance))
            :aspect habitual)
        :op3 (s13f / 服务-01
            :ARG0 s13cc
            :ARG1 (s13yl / 语言)
            :medium (s13ylg / and
                :op1 (s13y1 / language :name (s13y1n / name :op1 "粤语"))
                :op2 (s13y2 / language :name (s13y2n / name :op1 "普通话")))
            :aspect habitual)
        :op4 (s13k / 开始-01
            :ARG1 (s13b / 播放-01
                :ARG0 s13cc
                :ARG1 (s13jm / 节目
                    :possessor (s13ad / broadcast-program :name (s13adn / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13z / 制作-01
        :ARG0 s13cc
        :ARG1 (s13bj / 节目
            :mod (s13yb / 本地)
            :quant (s13yi / 一些))
        :mod (s13ye / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14x / company :name (s14xn / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14sel / 售-01
        :ARG1 (s14c / company :name (s14cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14bu / company :name (s14bun / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :purpose (s14j / 集中-01
        :ARG0 s14x
        :ARG1 (s14fz / 发展-05
            :ARG1 (s14xs / company :name (s14xsn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :aspect state)
    :temporal (s14d / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15lz / company :name (s15lzn / name :op1 "罗渣士"))
        :temporal (s15dd / 当时)
        :ARG1 (s15t / 转型-03
            :ARG1 (s15z / thing :refer-person 3rd :refer-number singular)
            :ARG2 (s15ch / 频道
                :mod (s15dm / 地面)
                :mod (s15gb / 广播-01))
            :ARG3 (s15tv / 台
                :mod (s15yx / 有线)
                :mod (s15dh / 电视))
            :aspect performance)
        :aspect endeavor)
    :op2 (s15j / 加入-02
        :ARG0 s15lz
        :ARG1 (s15dy / 电视节目
            :medium (s15yy / 语言
                :quant 11
                :unit (s15zh / 种)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG1 (s16c / 改变-01
        :ARG0 (s16x / company :name (s16xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16cz / 初衷)
        :temporal (s16h / 后来)
        :aspect performance)
    :ARG2 (s16hc / have-cause-91
        :ARG1 (s16ko / 告吹-00
            :ARG1 (s16pl / 计划-01)
            :aspect performance)
        :ARG2 (s16b / 表示-01
            :ARG0 s16x
            :ARG1 (s16wy / 无意-01
                :ARG1 (s16fq / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16pe / 牌照
                        :possessor (s16cs / company :name (s16csn / name :op1 "城市" :op2 "电视")))
                    :aspect performance)
                :aspect state)
            :place (s16dl / 听证会
                :mod (s16crtc / government-organization :name (s16crn / name :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17g / 改革-01
            :ARG1 (s17cs / company :name (s17csn / name :op1 "城市" :op2 "电视"))
            :mod (s17zc / 再度)
            :aspect performance)
        :op2 (s17y / 转型-03
            :ARG1 s17cs
            :ARG2 (s17ft / 频道
                :mod (s17qp / 全)
                :medium (s17pt / language :name (s17ptn / name :op1 "普通话")))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17t / 转移-01
            :ARG1 (s17dx / 对象)
            :ARG2 (s17hm / 移民
                :mod (s17zg / 中国)
                :ARG0-of (s17jy / 讲-01
                    :ARG1 (s17pt2 / language :name (s17ptn2 / name :op1 "普通话"))))
            :ARG3 (s17hk / 移民
                :mod (s17xg / 香港)
                :ARG0-of (s17jy2 / 讲-01
                    :ARG1 (s17gy / language :name (s17gyn / name :op1 "粤语"))))
            :aspect performance)
        :op4 (s17gb / 改为-01
            :ARG1 s17cs
            :ARG2 (s17bo / 播放-01
                :ARG1 (s17jm / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17tv / and
                            :op1 (s17ctl / country-region :name (s17ctln / name :op1 "中国大陆"))
                            :op2 (s17tw / country-region :name (s17twn / name :op1 "台湾")))))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17x / 增加-01
        :ARG1 (s17mx / 移民
            :ARG1-of (s17lk / 来自-01
                :ARG1 (s17lo / and
                    :op1 (s17zg2 / country :name (s17zgn / name :op1 "中国"))
                    :op2 (s17tw2 / country-region :name (s17twn2 / name :op1 "台湾"))))
            :ARG0-of (s17cz / 操-01
                :ARG1 (s17pc / language :name (s17pcn / name :op1 "普通话"))))
        :manner (s17lj / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18cs / company :name (s18csn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18mk / 市场
            :mod (s18tv / 电视)
            :possessor (s18hk / 移民
                :mod (s18xg / 香港)
                :ARG0-of (s18jy / 讲-01
                    :ARG1 (s18gy / language :name (s18gyn / name :op1 "粤语")))))
        :aspect performance)
    :op2 (s18k / 掉往-01
        :ARG1 (s18jm / 节目
            :quant (s18xb / 小部分)
            :possessor (s18ya / company
                :name (s18yan / name :op1 "亚洲" :op2 "电视")
                :mod (s18xg2 / 香港)))
        :ARG2 s18cs
        :mod (s18yy / 亦)
        :aspect performance)
    :op3 (s18b / 播放-01
        :ARG0 s18cs
        :ARG1 s18jm
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19ap / 申请-01
    :ARG0 (s19cs / company :name (s19csn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19gb / 改为-01
        :ARG1 (s19pl / 牌照 :possessor s19cs)
        :source (s19s / 电视
            :mod (s19dq / 地区性)
            :mod (s19sf / 收费-01))
        :ARG2 (s19t / 电视
            :mod (s19qg / 全国性)
            :mod (s19sf2 / 收费-01))
        :aspect process)
    :ARG2 (s19cr / government-organization :name (s19crn / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20pb / 批-01
        :ARG1 (s20app / 申请)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG1 (s20b / 播放-01
            :ARG0 (s20cs / company :name (s20csn / name :op1 "城市" :op2 "电视"))
            :place (s20q / 全国)
            :aspect performance)
        :mod (s20y / 亦)
        :temporal (s20d2 / date-entity
            :year 2001
            :season (s20sea / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG0 (s21x2 / company :name (s21x2n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s21hq / 总部
            :mod (s21jx / 加西)
            :mod (s21wh / 温哥华)
            :possessor (s21t / 台 :mod (s21x / 该)))
        :ARG2 (s21ss / building
            :name (s21ssn / name :op1 "列治文" :op2 "时代坊" :op3 "商场"))
        :source (s21jz / 旧址
            :place (s21rd / road
                :name (s21rdn / name :op1 "百老汇" :op2 "西街")
                :part-of (s21ct / city :name (s21ctn / name :op1 "温哥华市"))))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21c / 采用-01
        :ARG0 s21t
        :ARG1 (s21sy / 用具
            :mod (s21sx / 摄影)
            :mod (s21sz / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22ap / 申请-01
        :ARG0 (s22cs / company :name (s22csn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22ct / 创办-01
            :ARG1 (s22ch / 频道
                :quant 1
                :unit (s22un / 条)
                :mod (s22ling / 另)
                :mod (s22qg / 全国性)
                :mod (s22sf / 收费-01)
                :mod (s22dn / 电视))
            :aspect process)
        :ARG2 (s22crtc / government-organization :name (s22crn / name :op1 "CRTC"))
        :mod (s22m / 名义 :name (s22mn / name :op1 "Talentvision" :op2 "II"))
        :temporal (s22d / date-entity :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22ch
        :ARG1 (s22pg / 节目
            :medium (s22ly / language :name (s22lyn / name :op1 "普通话")))
        :mod (s22zu / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23ap / 申请)
        :mod (s23ze / 曾)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :polarity -
        :ARG1 (s23b / 播-01 :ARG0 (s23t / 台 :mod (s23dg / 该)))
        :mod (s23yz / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24ap / 申请-01
        :ARG0 (s24xc / company :name (s24xcn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cr / 创办-01
            :ARG1 (s24tv / broadcast-program
                :name (s24tvn / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (s24sui / 遂)
        :mod (s24cc / 重新)
        :temporal (s24d1 / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 s24tv
        :mod (s24zz / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG1 (s24bb / 播-01
            :ARG1 s24tv)
        :mod (s24zz2 / 再)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :mod (s24mm / 名义
            :name (s24mmn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25ch / 频道
            :mod (s25zh / 主)
            :possessor (s25cs / company :name (s25csn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25dr / 电视剧 :quant 3 :unit (s25tz / 套))
        :frequency (s25mt / 每天)
        :mod (s25zd / 重点)
        :temporal (s25xs / 现时)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25dr
        :ARG2 (s25and / and
            :op1 (s25cn / country-region :name (s25cnn / name :op1 "中国大陆"))
            :op2 (s25tw / country-region :name (s25twn / name :op1 "台湾")))
        :mod (s25zy / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26tv / 电视剧
        :mod (s26gai / 该)
        :quant 3
        :unit (s26wj / 文件))
    :mod (s26y / 亦)
    :frequency (s26rt / rate-entity-91
        :ARG1 2
        :ARG2 (s26tq / temporal-quantity :quant 1 :unit (s26tn / 天)))
    :purpose (s26pe / 配合-01
        :ARG1 (s26gv / 覆盖-01
            :ARG0 (s26gt / 台 :mod (s26dg / 该))
            :ARG1 (s26dx / 两岸 :mod (s26dz / 东西))
            :instrument (s26sg / 讯号 :mod (s26dy / 单一))
            :aspect state))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27h / have-91
        :ARG1 (s27cs / company :name (s27csn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s27zz / 节目
            :mod (s27zs / 自制)
            :mod (s27dz / 电视))
        :mod (s27ye / 亦)
        :purpose (s27mz / 满足-01
            :ARG0 s27zz
            :ARG1 (s27tk / 条款
                :mod (s27bd / 本地)
                :mod (s27zb / 制作-01)
                :ARG1-of (s27dx / 定下-00
                    :ARG0 (s27crtc / government-organization :name (s27crn / name :op1 "CRTC"))))
            :aspect performance)
        :aspect state)
    :ARG2 (s27gm / 购入-01
        :ARG0 s27cs
        :ARG1 (s27nj / 节目 :mod (s27dz2 / 电视))
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28pr / broadcast-program
            :name (s28prn / name :op1 "晚间" :op2 "新闻")
            :mod (s28zs / 自制)
            :possessor (s28cs / company :name (s28csn / name :op1 "城市" :op2 "电视")))
        :frequency (s28rr / rate-entity-91
            :ARG2 (s28d / date-entity :time (s28h / h19m30)))
        :temporal (s28now / 现时)
        :aspect habitual)
    :op2 (s28t1 / identity-91
        :ARG1 (s28ln / 长度 :possessor (s28wd / 节目 :mod (s28wk / 工作日)))
        :ARG2 (s28tq / temporal-quantity :quant 1 :unit (s28uh / 小时))
        :aspect state)
    :op3 (s28t2 / identity-91
        :ARG1 (s28ln2 / 长度 :possessor (s28wd2 / 节目 :mod (s28wk2 / 周末)))
        :ARG2 (s28hf / 半小时)
        :aspect state)
    :op4 (s28hw / 回放-00
        :ARG1 s28pr
        :temporal (s28an / and
            :op1 (s28td / date-entity :time (s28h1 / h23m30))
            :op2 (s28td2 / date-entity :weekday (s28wdy / 星期六) :time (s28h2 / h23m40))
            :op3 (s28td3 / date-entity :weekday (s28wdy2 / 星期日) :time (s28h3 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29z / 制作-01
        :ARG1 (s29n / 节目)
        :place (s29sc / 直播室
            :place (s29bl / building :name (s29bln / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29pg / and
            :op1 (s29p1 / individual-person :name (s29pn1 / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person :name (s29pn2 / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person :name (s29pn3 / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :manner (s29lt / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30cs / company :name (s30csn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30ns / and
            :op1 (s30zy / 节目
                :mod (s30xw / 新闻)
                :possessor (s30cc / company :name (s30cc2 / name :op1 "中国" :op2 "中央" :op3 "电视台")))
            :op2 (s30nb / 节目
                :mod (s30xw2 / 新闻)
                :possessor (s30tv / company :name (s30tvn / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30ts / 技术 :mod (s30sat / 卫星))
        :mod (s30yy / 亦)
        :aspect performance)
    :op2 (s30b / 播出-01
        :ARG1 s30ns
        :temporal (s30sj / 时间 :mod (s30xl / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-00
        :ARG0 s30cs
        :ARG1 (s30ot / 节目
            :mod (s30zl / 种类 :mod (s30qt / 其它))
            :ARG0-of (s30bc / 包括-01
                :ARG1 (s30lst / and
                    :op1 (s30p1 / broadcast-program :name (s30p1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30p2 / broadcast-program :name (s30p2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30p3 / broadcast-program :name (s30p3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30p4 / broadcast-program :name (s30p4n / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30p5 / broadcast-program :name (s30p5n / name :op1 "都市" :op2 "有约"))
                    :op6 (s30p6 / broadcast-program :name (s30p6n / name :op1 "新" :op2 "枫采"))
                    :op7 (s30p7 / broadcast-program :name (s30p7n / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30p8 / broadcast-program :name (s30p8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情"))))))
        :mod (s30yy2 / 亦)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / 介乎-01
        :ARG0 (s31sh / 时段
            :mod (s31jm / 节目
                :medium (s31hy / language :name (s31hyn / name :op1 "韩语")))
            :possessor (s31c / company :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31r / range
            :op1 (s31t1 / date-entity :time (s31h1 / h10m00))
            :op2 (s31t2 / date-entity :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31p / 播放-01
        :ARG1 (s31y / 节目
            :medium (s31vy / language :name (s31vyn / name :op1 "越南语")))
        :temporal (s31j / 介乎-01
            :ARG0 s31y
            :ARG1 (s31r2 / range
                :op1 (s31t3 / date-entity :time (s31h3 / h01m30))
                :op2 (s31t4 / date-entity :time (s31h4 / h04m00)))
            :aspect state)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1e)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2sh)
               (s2i :overlap s2sy)
               (document-creation-time :overlap s3k)
               (s3k :overlap s3i)
               (s3i :overlap s3p1)
               (s3i :overlap s3p2)
               (s3i :overlap s3rc)
               (s3i :overlap s3bo)
               (s3bo :overlap s3qb)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4p)
               (s4d :overlap s4s)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6d)
               (s6d :overlap s6g)
               (s6g :before s6c1)
               (s6g :overlap s6f)
               (s6g :overlap s6q)
               (s6q :overlap s6bo)
               (s6d :overlap s6tn)
               (document-creation-time :overlap s7l)
               (s7l :overlap s7v)
               (s7l :overlap s7sh)
               (document-creation-time :before s8d)
               (s8d :overlap s8cq)
               (s8cq :before s8y)
               (s8y :overlap s8bo)
               (s8y :overlap s8dt)
               (s8y :overlap s8l)
               (s8l :overlap s8fe)
               (document-creation-time :before s9y1)
               (s9y1 :overlap s9ap)
               (s9ap :after s9b)
               (s9y1 :after s9y3)
               (s9y3 :overlap s9b)
               (s9b :overlap s9w)
               (s9b :overlap s9c)
               (document-creation-time :before s10dd)
               (s10dd :overlap s10see)
               (s10see :overlap s10qb)
               (s10see :overlap s10jr)
               (s10jr :overlap s10rv)
               (s10rv :overlap s10nk)
               (s10rv :overlap s10xz)
               (s10xz :overlap s10lj)
               (s10xz :overlap s10wc)
               (document-creation-time :before s11d)
               (s11d :overlap s11a1)
               (s11a1 :overlap s11b1)
               (s11b1 :overlap s11g1)
               (s11a1 :overlap s11g2)
               (document-creation-time :before s12d1)
               (s12d1 :overlap s12p)
               (s12p :overlap s12r)
               (s12p :overlap s12g)
               (document-creation-time :overlap s13x)
               (s13x :overlap s13g)
               (s13x :overlap s13f)
               (s13x :overlap s13k)
               (s13k :overlap s13b)
               (s13x :overlap s13z)
               (document-creation-time :before s14d)
               (s14d :overlap s14p)
               (s14p :overlap s14sel)
               (s14p :overlap s14j)
               (s14j :overlap s14fz)
               (document-creation-time :overlap s15p)
               (s15p :overlap s15t)
               (s15p :overlap s15j)
               (document-creation-time :before s16h)
               (s16h :overlap s16c)
               (s16c :overlap s16ko)
               (s16ko :overlap s16b)
               (s16b :overlap s16wy)
               (s16wy :overlap s16fq)
               (document-creation-time :before s17d)
               (s17d :overlap s17g)
               (s17g :overlap s17y)
               (s17g :overlap s17t)
               (s17g :overlap s17gb)
               (s17d :overlap s17x)
               (document-creation-time :overlap s18d)
               (s18d :overlap s18k)
               (s18k :overlap s18b)
               (document-creation-time :before s19d)
               (s19d :overlap s19ap)
               (s19ap :overlap s19gb)
               (document-creation-time :before s20d)
               (s20d :overlap s20pb)
               (s20pb :overlap s20k)
               (s20d2 :overlap s20k)
               (s20k :overlap s20b)
               (document-creation-time :before s21d)
               (s21d :overlap s21m)
               (s21m :overlap s21c)
               (document-creation-time :before s22d)
               (s22d :overlap s22ap)
               (s22ap :overlap s22ct)
               (s22ct :overlap s22b)
               (document-creation-time :before s23d)
               (s23d :overlap s23p)
               (s23p :overlap s23q)
               (document-creation-time :before s24d1)
               (s24d1 :overlap s24ap)
               (s24ap :overlap s24p)
               (s24p :overlap s24q)
               (s24ap :overlap s24cr)
               (document-creation-time :overlap s25p)
               (s25p :overlap s25g)
               (document-creation-time :overlap s26p)
               (s26p :overlap s26pe)
               (s26p :overlap s26gv)
               (s26p :overlap s26y)
               (document-creation-time :overlap s27h)
               (s27h :overlap s27gm)
               (s27h :overlap s27mz)
               (document-creation-time :overlap s28b)
               (s28b :overlap s28t1)
               (s28b :overlap s28t2)
               (s28b :overlap s28hw)
               (document-creation-time :overlap s29z)
               (s29z :overlap s29d)
               (document-creation-time :overlap s30i)
               (s30i :overlap s30b)
               (s30i :overlap s30z)
               (s30z :overlap s30bc)
               (document-creation-time :overlap s31i)
               (s31i :overlap s31j)
               (s31i :overlap s31p))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2sh)
            (author :full-affirmative s2sy)
            (author :full-affirmative s3k)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p1)
            (author :full-affirmative s3p2)
            (author :neutral-affirmative s3rc)
            (author :full-affirmative s3bo)
            (author :full-affirmative s3qb)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4s)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c1)
            (author :full-affirmative s6g)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6bo)
            (author :full-affirmative s7l)
            (author :full-affirmative s7v)
            (author :full-affirmative s7sh)
            (author :full-negative s8y)
            (author :full-negative s8bo)
            (author :full-affirmative s8l)
            (author :full-affirmative s8fe)
            (author :full-affirmative s8cq)
            (author :full-affirmative s9ap)
            (author :full-affirmative s9b)
            (author :full-affirmative s9w)
            (author :full-affirmative s9c)
            (author :full-affirmative s10see)
            (author :full-affirmative s10qb)
            (author :full-affirmative s10jr)
            (author :full-affirmative s10rv)
            (author :partial-negative s10nk)
            (author :full-affirmative s10xz)
            (author :full-negative s10lj)
            (author :full-affirmative s10wc)
            (author :full-affirmative s11a1)
            (author :full-affirmative s11b1)
            (author :full-affirmative s11g1)
            (author :full-affirmative s11g2)
            (author :full-affirmative s12p)
            (author :full-affirmative s12r)
            (author :full-affirmative s12g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13g)
            (author :full-affirmative s13f)
            (author :full-affirmative s13k)
            (author :full-affirmative s13b)
            (author :full-affirmative s13z)
            (author :full-affirmative s14p)
            (author :full-affirmative s14sel)
            (author :full-affirmative s14j)
            (author :full-affirmative s14fz)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16ko)
            (author :full-affirmative s16b)
            (author :full-affirmative s16wy)
            (author :full-negative s16fq)
            (author :full-affirmative s17g)
            (author :full-affirmative s17y)
            (author :full-affirmative s17t)
            (author :full-affirmative s17gb)
            (author :full-affirmative s17b)
            (author :full-affirmative s17x)
            (author :full-affirmative s18d)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s19ap)
            (author :full-affirmative s19gb)
            (author :full-affirmative s20pb)
            (author :full-affirmative s20k)
            (author :full-affirmative s20b)
            (author :full-affirmative s21m)
            (author :full-affirmative s21c)
            (author :full-affirmative s22ap)
            (author :full-affirmative s22ct)
            (author :full-affirmative s22b)
            (author :full-affirmative s23p)
            (author :full-negative s23q)
            (author :full-affirmative s24ap)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s24cr)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26pe)
            (author :full-affirmative s26gv)
            (author :full-affirmative s26y)
            (author :full-affirmative s27h)
            (author :full-affirmative s27gm)
            (author :full-affirmative s27mz)
            (author :full-affirmative s28b)
            (author :full-affirmative s28t1)
            (author :full-affirmative s28t2)
            (author :full-affirmative s28hw)
            (author :full-affirmative s29z)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s30bc)
            (author :full-affirmative s31i)
            (author :full-affirmative s31j)
            (author :full-affirmative s31p))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s13cc)
            (s13cc :same-entity s14c)
            (s14c :same-entity s15z)
            (s15z :same-entity s16cs)
            (s16cs :same-entity s19cs)
            (s19cs :same-entity s20cs)
            (s20cs :same-entity s21t)
            (s21t :same-entity s22cs)
            (s22cs :same-entity s23t)
            (s23t :same-entity s25cs)
            (s25cs :same-entity s27cs)
            (s27cs :same-entity s28cs)
            (s28cs :same-entity s30cs)
            (s30cs :same-entity s31c)
            (s5w :same-entity s6t)
            (s6t :same-entity s7w)
            (s7w :same-entity s8t)
            (s8t :same-entity s9w)
            (s11g1 :subset-of s12ji)
            (s11g2 :subset-of s12ji)))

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
  the gold has, you do not: 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; province :part local-region; 设-01 :aspect performance; province :part local-region; 设-01 :aspect performance
  you have, the gold does not: 股东 :possessor 台; company :part company; province :part city; 设-01 :aspect state; province :part city; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台 :mod 该; 该; identity-91 :ARG2 and; and :op1 频道; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 播放-01 :ARG0 频道; 播放-01 :manner 标清; and :op2 broadcast-program; 播放-01; 播放-01 :aspect habitual ... (17 more)
  you have, the gold does not: 设有-01 :ARG0 s2t; and :op2 identity-91; 频道 :manner 标清; 频道 :mod 台; identity-91 :ARG2 broadcast-program; broadcast-program :manner 高清; and :op3 接收-01; 接收-01 :ARG0 频道; 接收-01 :medium and; and :op1 电视; and :op2 电视; and :op3 电视; and :op4 播放-01; 播-01 :ARG0 broadcast-program ... (6 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; 设-01 :ARG0 频道
  you have, the gold does not: company :mod 姊妹; 姊妹; company :part 频道; 播放-01 :manner 各自; 各自; 设-01 :ARG0 company
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :possessor city; 追溯-02 :modal-strength neutral-affirmative
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: name :op1 "刘天均"; 电视 :mod 收费; 收费; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01 ... (3 more)
  you have, the gold does not: name :op1 "刘"; name :op2 "天均"; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; and :op3 发放-01; name :op4 "CRTC"; 发放-01 :ARG2 台; and :op4 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 播-01 :aspect performance; 启-01 :temporal 同年 ... (2 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 社群 :part 族裔; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; road :place city; name :op2 "市"; 设-01 :aspect state
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播-01; 社群 :mod 族裔; 服务-01 :medium and; city :part road; and :aspect state
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 收费-01 :ARG3 定义户
  you have, the gold does not: 播放-01 :aspect habitual; 收费-01 :ARG1 定义户; 收费-01 :aspect habitual
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 予-01 :ARG0 当局; 创办-01 :place province; province; province :name name; 简称-01 :ARG2 name; name; name :op1 中文; name :op2 电视; 电视; 予-01 :temporal date-entity ... (1 more)
  you have, the gold does not: 牌照 :mod 中文; 电视 :mod 收费-01; 收费-01 :aspect state; have-rel-role-91 :aspect state; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 company; company; company :name name; name :op2 "电视"; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 加入-02; 牌照 :mod 电视; 电视; 电视 :medium language; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 :ARG0 company; 落地-01 :place province; province ... (37 more)
  you have, the gold does not: 处于-01 :ARG0 业; 业; 业 :mod 广播-01; 广播-01; country :part 业; country; country :name name; 阶段 :mod 起步-01; 处于-01 :temporal 当年; 当年; and :op2 have-cause-91; have-cause-91; have-cause-91 :ARG1 加入-02; 牌照 :possessor company ... (24 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人 :mod 华裔; 商人 :place city; city; city :name name; name :op1 "温哥华"; and :op2 company; 宣布-01 :ARG1 and ... (10 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; individual-person :mod 华裔; individual-person :mod 商人; company :companion company; 宣布-01 :ARG1 斥资-01; 收购-01 :ARG0 company; monetary-quantity :quant 925; monetary-quantity :unit 万加元; 万加元; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company ... (4 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; date-entity; date-entity :month 12; date-entity :year 1993; 改组-01 :mod 亦; 亦; and :op3 改组-01; 改组-01; 改组-01 :ARG1 牌照 ... (29 more)
  you have, the gold does not: 批准-01 :temporal date-entity; and :op3 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 company; 改为-01 :aspect performance; and :op4 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 company; 改为-01 :aspect performance
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 后 :op1 改组-01; and :op2 identity-91 ... (16 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 改组-01; 改组-01 :temporal 后; and :op2 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 province; 限于-01 :aspect state; and :op3 广播-01; and :op4 服务-01; 服务-01 :ARG0 company; 服务-01 :medium and; 服务-01 :mod 主要; and :op5 开始-01 ... (6 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 发展-05 :ARG0 company
  you have, the gold does not: name :op3 "集团"; name :op2 "时代"
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and; and :op1 计划-01; 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 转型-01 :end-state 频道; 频道 :mod 广播; 广播; 广播 :mod 地面 ... (3 more)
  you have, the gold does not: 计划-01 :ARG1 转型-03; 转型-03; 转型-03 :ARG1 thing; 转型-03 :ARG2 频道; 频道 :mod 地面; 频道 :mod 广播-01; 广播-01; 转型-03 :ARG3 台; 台; 台 :mod 有线; 台 :mod 电视; 转型-03 :aspect process; 加入-02 :ARG2 计划-01; 加入-02 :ARG1 节目 ... (1 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; 改变-01; 改变-01 :ARG0 company; company; company :name name; name ... (34 more)
  you have, the gold does not: empty
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :mod 再度; 再度; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :medium language; 转型-01 :aspect performance; 移民 :mod country-region; name :op1 "香港"; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language ... (66 more)
  you have, the gold does not: and :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 频道 :mod 普通话; 普通话; 转型-03 :temporal date-entity; 转型-03 :aspect performance; 移民 :mod 讲; 讲; 讲 :ARG1 language; 移民 :mod 中国; 中国; 转移-01 :ARG3 移民 ... (15 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; language; language :name name; name :op1 "粤语"; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name ... (4 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; 移民 :mod 粤语; 粤语; 节目 :quant 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视"; and :op3 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 电视 :place 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: date-entity :season 秋季; 秋季
  you have, the gold does not: date-entity :season None; None
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: and; and :op1 迁至-01; 迁至-01; 迁至-01 :ARG1 总部; 总部; 总部 :place city; city; city :name name; name; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name ... (59 more)
  you have, the gold does not: empty
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 收费-01; 收费-01; 收费-01 :aspect state; 频道 :mod 另; 另; name :op1 "Talentvision"; name :op2 "II"; and :op2 播放-01
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 启-01 :ARG0 该台; 该台; 播-01 :aspect process
  you have, the gold does not: 启-01 :ARG0 company; company; company :name name; name; name :op1 "该"; name :op2 "台"; company :mod 该; 该; 播-01 :ARG0 company; 播-01 :aspect performance
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :aspect process; 播-01 :aspect habitual; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 批-01 :ARG1 申请; 申请; 播-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 启-01 :mod 再; 再
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 播放-01 :ARG0 频道; 频道 :possessor company; and :op2 country-region; 购自-01 :aspect performance
  you have, the gold does not: and :op1 播放-01; 播放-01 :ARG0 company; company :mod 频道; and :op2 购自-01; and; and :op3 country-region; 购自-01 :aspect habitual
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and ... (11 more)
  you have, the gold does not: and :op1 播放-01; 播放-01 :ARG0 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :frequency None; None; None :ARG1 2; None :ARG2 temporal-quantity; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 讯号; 覆盖-01 :ARG1 两岸; 两岸 ... (12 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :mod 亦; 亦; 自制-01 :aspect performance; 购入-01 :place 海外
  you have, the gold does not: subtract-91 :ARG1 have-91; have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01 :aspect state; have-91 :purpose 满足-01; 满足-01 :ARG0 节目; 满足-01 :ARG1 条款; 定下-01 :ARG1 制作-01; 制作-01 :mod 本地; 满足-01 :aspect state; have-91 :aspect state; 购入-01 :ARG0 company ... (1 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: and; and :op1 播放-01; 播放-01; 播放-01 :ARG1 show; show; show :name name; name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 节目; 节目 :mod 新闻 ... (66 more)
  you have, the gold does not: empty
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; 直播室 :name name; name :op2 "时代坊"; 直播室 :mod 直播; 直播; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "TVBS"; company :place country-region ... (47 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; and :op2 播出-01; 播出-01; 播出-01 :ARG1 节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列 ... (27 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; language; language :name name; name :op1 "韩语"; 节目 :possessor company; name; and :op2 介乎-01; 介乎-01; 介乎-01 :ARG0 节目; 节目 :medium language; language; language :name name; name ... (3 more)
  you have, the gold does not: 时段 :mod 节目; 节目 :mod 韩语; 韩语; 时段 :possessor company; and :op2 播放-01; 节目 :mod 越南语; 越南语; 播放-01 :temporal range
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (台(s2) :same-entity 台(s3)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (document-creation-time :before 限于-01(s7)); (服务-01(s7) :overlap 设-01(s7)); (author :full-affirmative 总部(s7)); (author :full-affirmative 社群(s7)); (台(s6) :same-entity company(s7)) ... (190 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (A :before B); (identity-91(s2) :overlap 设-01(s2)); (identity-91(s2) :overlap have-degree-91(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap identity-91(s3)); (设有-01(s3) :before 启-01(s3)); (不同-01(s4) :overlap 设-01(s4)); (document-creation-time :before date-entity(s6)); (获-01(s6) :before 创办-01(s6)); (获-01(s6) :overlap 发放-01(s6)); (获-01(s6) :after 启-01(s6)); (启-01(s6) :overlap 播-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (取消-01(s8) :before 允许-01(s8)); (取消-01(s8) :overlap 来自-01(s8)); (来自-01(s8) :overlap 收费-01(s8)); (author :full-affirmative 收费-01(s8)); (台(s6) :same-entity 台(s8)); (批-01(s9) :before 申请-01(s9)); (批-01(s9) :before date-entity(s9)); (批-01(s9) :before 创办-01(s9)); (批-01(s9) :overlap 收费-01(s9)); (批-01(s9) :overlap have-rel-role-91(s9)) ... (93 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 公司 :part company; province :part local-region; 设-01 :aspect performance; province :part local-region; 设-01 :aspect performance
  you have, the gold does not: 股东 :possessor 台; company :mod 子; company :possessor company; province :part city; 设-01 :aspect state; province :part city; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; 播放-01 :ARG0 频道; 播放-01 :ARG0 broadcast-program; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; or :op2 电视; or :op3 电视; and :op3 播放-01 ... (7 more)
  you have, the gold does not: and :op2 identity-91; 频道 :ord ordinal-entity; 播放-01 :ARG1 频道; and :op3 接收-01; 接收-01 :medium and; and; and :op1 电视; and :op2 电视; and :op3 电视; and :op4 播放-01; 播放-01 :ARG1 broadcast-program; 播放-01 :place 系统; 系统 :possessor company; company ... (3 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; company :part 频道; 播放-01 :ARG0 频道; 设-01 :ARG0 频道
  you have, the gold does not: 频道 :possessor company; 频道 :possessor company; 播放-01 :ARG1 频道; 播放-01 :manner 各自; 各自
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 获-01 :ARG1 牌照; 电视 :mod 收费; 收费; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01 ... (3 more)
  you have, the gold does not: 获-01 :ARG1 发放-01; name :op4 "CRTC"; 牌照 :mod 收费-01; 收费-01; 发放-01 :ARG2 台; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG1 台; 播-01 :aspect performance; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 社群 :place 省内; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; 等; road :place city ... (2 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :possessor company; 社群 :mod 族裔; 社群 :mod 省内; 服务-01 :medium and; 总部 :possessor company; city :part road; name :op1 "温哥华市"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :ARG0 台; 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01 :ARG3 定义户
  you have, the gold does not: 播放-01 :aspect habitual; 收入 :possessor 台; 来自-01 :ARG1 定义户; 定义户 :mod 收费-01
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此; 创办-01 :place province; province; province :name name; name; 创办-01 :aspect performance ... (8 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费-01; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 电视; 电视 :mod 中文; 中文; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 加入-02; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 ... (65 more)
  you have, the gold does not: 见-01 :ARG1 起步-00; 起步-00; 起步-00 :ARG1 业; 业; 业 :mod 广播; 广播; 业 :mod 中文; 中文; 起步-00 :temporal 当年; 当年; 起步-00 :aspect state; and :op2 have-cause-91; have-cause-91; have-cause-91 :ARG1 加入-02 ... (5 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人 :place city; city; city :name name; name :op1 "温哥华"; and :op2 company; 宣布-01 :ARG1 and; and ... (8 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; individual-person :mod 商人; company :companion company; 宣布-01 :ARG1 斥资-01; 收购-01 :ARG0 company; monetary-quantity :quant 925; monetary-quantity :unit 万加元; 万加元; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; monetary-quantity :quant 380 ... (3 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and; and :op1 批准-01; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; and :op2 改组-01; and :op3 改组-01; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company; 属-02 :mod 原 ... (24 more)
  you have, the gold does not: s12and; s12and :op1 批准-01; 批准-01 :temporal None; None; None :op1 date-entity; None :op2 date-entity; s12and :op2 改组-01; 牌照 :possessor company; s12and :op3 改组-01; 牌照 :possessor company
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 以内 :op1 province; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; and :op2 identity-91; identity-91; identity-91 :ARG1 语言 ... (16 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 province; province :mod 以内; 限于-01 :aspect state; and :op2 广播-01; 广播-01 :temporal 后; 改组-01 :ARG0 company; and :op3 服务-01; 服务-01 :ARG0 company; 服务-01 :ARG1 语言; 服务-01 :medium and ... (8 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 售-01 :ARG0 company; 计划-01 :purpose 发展-05; 发展-05 :ARG0 company; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: name :op3 "集团"; 计划-01 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG1 发展-05; name :op2 "时代"; 集中-01 :aspect state
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 转型-01 :end-state 频道; 频道 :mod 广播; 广播; 广播 :mod 地面; 转型-01 :aspect process; 加入-02 :ARG2 节目 ... (4 more)
  you have, the gold does not: 计划-01 :ARG1 转型-03; 转型-03; 转型-03 :ARG1 thing; 转型-03 :ARG2 频道; 频道 :mod 地面; 频道 :mod 广播-01; 广播-01; 转型-03 :ARG3 台; 台; 台 :mod 有线; 台 :mod 电视; 转型-03 :aspect performance; 加入-02 :ARG1 电视节目; 电视节目 ... (2 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; and :op2 表示-01; 无意-01 :ARG0 company; 放弃-01 :aspect process; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG1 改变-01; but-91 :ARG2 have-cause-91; have-cause-91; have-cause-91 :ARG1 告吹-00; 告吹-00 :ARG1 计划-01; 计划-01; 告吹-00 :aspect performance; have-cause-91 :ARG2 表示-01; 放弃-01 :aspect performance; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :quant 1; 频道 :unit 个; 个; 转型-01 :aspect performance; 移民 :mod country-region; name :op1 "香港"; 讲-01 :aspect state; 转移-01 :ARG3 and; and :op1 移民 ... (34 more)
  you have, the gold does not: and :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 转型-03 :temporal date-entity; 转型-03 :aspect performance; 移民 :mod 中国; 中国; 转移-01 :ARG3 移民; 移民 :mod 香港; 香港; 讲-01 :ARG0 移民; 改为-01 :ARG1 company; and :op1 country-region ... (4 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name ... (12 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; and :op2 掉往-01; 掉往-01; 掉往-01 :ARG1 节目; 节目 :quant 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视"; company :mod 香港 ... (5 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 电视 :place 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 电视 :mod 收费-01; 收费-01; 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 收费-01; 收费-01
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 开始-01 :ARG0 company; 播放-01 :aspect habitual
  you have, the gold does not: 播放-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :companion company; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; company; company :name name ... (15 more)
  you have, the gold does not: 迁至-01 :ARG0 company; 总部 :mod 加西; 加西; 总部 :mod 温哥华; 温哥华; 总部 :possessor 台; 台; 台 :mod 该; 该; city :part road; name :op1 "温哥华市"; 采用-01 :ARG0 台; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 频道 :mod 收费-01; 收费-01; name :op1 "Talentvision"; name :op2 "II"; and :op2 播放-01
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 启-01 :ARG0 该台; 该台; 播-01 :aspect process
  you have, the gold does not: 播-01 :ARG0 台; 台; 台 :mod 该; 该
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG0 company; 播-01 :aspect habitual; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 批-01 :ARG1 broadcast-program; 播-01 :ARG1 broadcast-program; 启-01 :mod 再; 再; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: name :op1 "中国"; name :op2 "大陆"
  you have, the gold does not: and :op1 播放-01; and :op2 购自-01; and; name :op1 "中国大陆"
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东; and :op2 西 ... (12 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西; 东西 ... (1 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization; 定下-01 :aspect performance; 制作-01 :place 本地; 制作-01 :aspect performance; 自制-01 :mod 亦; 自制-01 :aspect performance ... (1 more)
  you have, the gold does not: subtract-91 :ARG1 have-91; have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 节目 :mod 自制; 自制; have-91 :mod 亦; have-91 :purpose 满足-01; 满足-01 :ARG0 节目; 满足-01 :ARG1 条款; 条款 :mod 本地; 定下-00 :ARG1 条款; 定下-00; 定下-00 :ARG0 government-organization ... (3 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 节目 :duration 长度; identity-91 :temporal 工作日; identity-91 ... (7 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 自制; 自制; broadcast-program :possessor company; 长度 :possessor 节目; 节目 :mod 工作日; 长度; 长度 :possessor 节目; 节目 :mod 周末; identity-91 :ARG2 半小时; 半小时; 回放-00 :ARG1 broadcast-program
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; name :op1 "TVBS"; company :place country-region; country-region; country-region :name name; and :op2 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; name :op1 "《" ... (42 more)
  you have, the gold does not: name :op2 "中央"; name :op3 "电视台"; name :op2 "TVBS"; and :op2 播出-01; 播出-01; 播出-01 :ARG1 and; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect habitual; and :op3 自制-00; 自制-00; 自制-00 :ARG0 company ... (25 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; and :op2 介乎-01; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 时段 :possessor company; and :op2 播放-01; 播放-01 :temporal 介乎-01; 介乎-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (播放-01(s4) :overlap 设-01(s4)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (document-creation-time :before 限于-01(s7)); (限于-01(s7) :overlap 广播-01(s7)); (服务-01(s7) :overlap 设-01(s7)); (author :full-affirmative 广播-01(s7)) ... (172 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (identity-91(s2) :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 播放-01(s3)); (identity-91(s3) :overlap 播放-01(s3)); (identity-91(s3) :overlap 接收-01(s3)); (identity-91(s3) :overlap 播放-01(s3)); (不同-01(s4) :overlap 设-01(s4)); (document-creation-time :before date-entity(s6)); (获-01(s6) :before 创办-01(s6)); (获-01(s6) :overlap 发放-01(s6)); (获-01(s6) :overlap 启-01(s6)); (启-01(s6) :overlap 播-01(s6)); (date-entity(s6) :overlap 同年(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (限于-01(s7) :overlap 设-01(s7)); (取消-01(s8) :before 允许-01(s8)); (允许-01(s8) :overlap 当年(s8)); (来自-01(s8) :overlap 收费-01(s8)); (author :full-negative 播放-01(s8)); (author :full-affirmative 收费-01(s8)); (申请-01(s9) :after 批-01(s9)); (date-entity(s9) :after date-entity(s9)); (批-01(s9) :overlap company(s9)); (author :full-affirmative company(s9)) ... (87 more)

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
