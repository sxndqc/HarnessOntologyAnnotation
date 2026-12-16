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
  - Write exactly ONE graph per `# ::snt N` line, numbered as in the input. Never write `# ::snt 15b`, a second top-level graph under one sentence, `#` comments, `...`, or `?` in a role. If a sentence holds several clauses, put them all under one `and`, `but-91`, `have-reason-91` and so on.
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
  - 设于 / 设 在 X → (设-01 :ARG1 总部 :ARG3 X).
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
  - Present or generic states: `(document-creation-time :overlap e)`.
  - Explicit date: `(document-creation-time :before date)`, then `(date :overlap e)` or `(date :contained e)`.
  - Within a sentence, chain events from the main event: `(main :overlap e2)`, `(main :after earlier)`, `(main :before later)`.
  - NEVER use `past-reference`, `present-reference` or `future-reference` as a parent, and never write `root :depends-on`. Run 1 used `past-reference :contained` and run 2 used `root :depends-on` for almost every event: both were wrong.
- Coreference: link clear repeated mentions of the same entity or event (the topic company, 该台, the same application 申请 → 申请, CRTC).
  - Each later mention links to an earlier mention: the first mention or the previous one.
  - Do not link entities that are only related (a parent company and its subsidiary).
  - Use `:subset-of` for "两项 交易" covering two earlier deals.
  - Never corefer `name` nodes, and never link a node to itself. Within a sentence, reuse the variable.
- Predicates: look up Chinese predicates before writing `-00`. Recorded senses:
- Event verbs: 贴出-01, 捐出-01, 刻有-01, 下达-01, 批准-01/02, 视-01, 困难-01, 降-01 (降 暴雨 → 降-01 :ARG1 暴雨), 下-05 (下 暴雨 → 下-05 :ARG0 暴雨), 形容-03, 升级-02, 暂停-01, 隔-01, 浸-01 (ARG2 the water; 水浸 → (浸-01 :ARG2 (水))), 运-02 (ARG1 the thing moved, ARG2 the destination), 运回-01.
  - 离-02 (ARG0 the thing, ARG1 the reference point, ARG2 the distance), 居-02, 作为-02, 混-03, 予以-01 (ARG1 the action).
  - 有限-01, 包括-01 (ARG0 the whole, ARG1 the parts), 致力于-01, 放上-01.
  - 追溯-02 (ARG0 the thing, ARG1 what it goes back to). 限于-01 (ARG0 the theme, ARG1 the range). 设-01 (ARG1 the thing set up, ARG3 the location). 设有-01. 获-01. 发展-05. 转移-01. 顶替-01. 讲-01 / 操-01 (ARG0 the speaker, ARG1 the language). 无意-01 (ARG1 the event not intended). 告吹-00.
- 要求 X 做 Y (the person asked is named) → (要求-02 :ARG0 asker :ARG1 X :ARG2 (Y-event)). 要求 Y with no person asked (要求 调查 事件) → (要求-01 :ARG0 asker :ARG1 Y). 授权 发行 X → (授权-01 :ARG0 authorizer :ARG1 (发行-01 :ARG1 X)). Do not use 授权-02.
- Keep light verbs as written (发动-01, 进行-01, 遭到-01). Action nouns with a participant or as a cause are predicates: 军政府 的 袭击 → (袭击-01 :ARG0 军政府), 政变 → 政变-01, 进攻 → 进攻-01, 巴士 服务 → 服务-01, 人道 援助 → (援助-01 :mod 人道), 援助 行动 → 行动-01, 救援 物资 → (物资 :mod (救援-01)), 临时 裁决 → 裁决-01, 遇袭 → 遇袭-00 (not 袭击-01), 事发 前 → (前 :op1 (事发-01)), not 发生-01 + 事件. Never use :possessor for the agent. Only bare documents and messages stay nouns (通知, 申请 as "the application", 观测).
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
- Cause: 因为/由于 X，所以 Y, 因此, 令, 致使 and 导致 → (have-cause-91 :ARG1 Y the result :ARG2 X the cause). Gold used have-cause-91 in every such sentence of the last two documents; both runs wrongly wrote have-reason-91. 由于 X 等 缘故，Y → (Y :cause (缘故 :ARG2-of (include-91 :ARG1 X))). Keep have-reason-91 only for 有见于 X, Y: the whole sentence is have-reason-91, and do not write 有见于-00.
  - 除了 X 外, 亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 受 X 影响, Y → (Y :cause (影响-01 :ARG0 X)).
  - 于是, 然后, 随即 → consecutive. 并 and lists → `and`.
- Examples and lists: 例如, 包括 and X 等 Y as modifiers → (Y :ARG2-of (include-91 :ARG1 (and :op1 X ... :op4 (等)))) or :example. When 包括 is a verb, write 包括-01 (ARG0 the whole, ARG1 the parts): 其它 种类 的 节目, 包括 A、B → (节目 :ARG0-of (包括-01 :ARG1 (and ...))).
- Time words stay as Chinese concepts with `:op1`, attached by `:temporal`:
  - 截至 date → (截至 :op1 date). X 后 / 改组 后 → (后 :op1 (改组-01)). X 时 → (时 :op1 X). 初期 of an event → (初期 :op1 event).
  - Event 前 N 天 → (temporal-quantity :quant N :unit 天 :mod (前 :op1 event)). 两年 内 → (内 :op1 (temporal-quantity :quant 2 :unit (年))).
  - 现时, 当时, 当年, 后来, 随后 and 同时 → `:temporal (现时)` and so on.
  - Dynasties and eras are plain Chinese concepts. 民国 十三 年 → (民国 :year 十三).
  - Use date-entity only for Gregorian dates, and never invent a year the text lacks. 同年 秋季 → (date-entity :year 2001 :season (秋季)).
- Quantities: put `:quant` and `:unit` directly on the noun, with the classifier as written. Never drop the classifier. Money words used as units go the same way: 3 美元 金币 → (金币 :quant 3 :unit (美元)), 3 美分 邮票 → (邮票 :quant 3 :unit (美分)). Never write `:mod (monetary-quantity ...)` on a noun.
  - 一间 电视台 → (电视台 :quant 1 :unit (间)). 两条 频道 → :quant 2 :unit (条). 两项 交易 → :unit (项). 三套 电视剧 → :unit (套). 7 名 工作者 → :unit (名).
  - 3 次 空袭 → (空袭-01 :frequency 3 :unit 次).
- NEVER convert numbers written in Chinese. Both runs again wrote 17600000 and 40000: wrong. 一亿五千万 港元 → (monetary-quantity :quant "一亿五千万" :unit 港元). 5.6 万元 → (monetary-quantity :quant 5.6 :unit (万元)). Large counts of people as an argument: 1760 万 人 → (have-quant-91 :ARG2 (s4q / 1760万) :unit (s4u / 人)). Also 160 万 人, 4 万 多 人 → ARG2 (4万多) and 数万 人 → ARG2 (数万).
  - Money spent: 斥资 X 收购 Y → (斥资-01 :ARG1 (收购-01 ...) :ARG2 monetary-quantity).
- Ordinals: 第一 辆 → (汽车 :ord (ordinal-entity :value 1 :unit 辆)). 首次 → :ord (ordinal-entity :value 1 :unit 次). （1 台） → (台 :ord (ordinal-entity :value 1)).
- Approximators stay as Chinese words: 约 100 → :quant (约 :op1 100). 至少 10 座 → :mod 至少. 超过 16 小时 → (超过-01 :ARG1 temporal-quantity). 不到 40 % → (不到-01 :ARG0 percentage-entity).
- Named entities: write one `:opN` per token as segmented. 加拿大 中文 电视 有限 公司 → five ops. 新 时代 电视 → "新" "时代" "电视". 中国 大陆 → "中国" "大陆". Do not invent a country or province that the text does not mention.
- NE type choices:
  - TV stations, media groups and TV companies (城市 电视, 新 时代 集团, 亚洲 电视, TVBS) → company. A regulator (CRTC) → government-organization.
  - A named individual → individual-person.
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
- EVERY node is `(variable / concept)`, including the root `and` and every abstract roleset. The last runs lost a root `(and :op1 ...`, `(have-reason-91`, `(have-degree-91`, `(have-org-role-91`, `:mod (全)`, `:unit (度)` and `:mod (也)`, all written without a variable. Write `(s5a / and ...)`, `(s5r / have-reason-91 ...)` and `:unit (s2u / 度)`. Before you finish each graph, check that every `(` is followed by a variable and ` / `. Define each variable in its own sentence before you reuse it, never invent concepts (such as `城大-time-ref`), and check that the parentheses balance.
- Prices of a product: X ， 定价 N 美元 and X ... 价格 为 N 美元 → (X :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant N :unit (美元)))). Do not write a separate `and`-clause with 定价-01 or 为-01.
- Positional nouns (正面, 背面, 周围, 中间, 下方) give the place, not the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 (硬币) :ARG2 Y :place (正面)). X 的 正面 有 Y and 周围 有 Y → (have-91 :ARG1 X :ARG2 Y :place (正面)).
- Never write the separator · or other punctuation as a name op: 詹姆斯 · 巴顿 · 朗埃克 → (name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克"). A model name with its head noun is a product: M2 处理器 → (product :name (name :op1 "M2" :op2 "处理器")), Mac 电脑 → (product :name (name :op1 "Mac" :op2 "电脑")).
- Legislatures and state bodies are named: 国会 → (government-organization :name (name :op1 "国会")), 联邦 国会 → name ops "联邦" "国会", 美国 铸币局 → (government-organization :name (name :op1 "铸币局")) with the country as `:possessor`.
- X 是 为了 Y → (identity-91 :ARG1 X :purpose Y).
- Existential 有 meaning 'some': 有 学校 强制…, 有 学生 发 视频, 有 家长 投诉 → put (有) as :quant on the noun, (学校 :quant (s2q / 有)), and make the following verb the event. Never wrap the clause in 有-03.
- 随着 X, Y → Y :temporal (随着 :op1 X). 面对 X, Y → Y :condition (面对-01 :ARG1 X). Never make them `:cause`, `:topic` or a sibling `and` op.
- Earthquake magnitudes → (seismic-quantity :quant 7.2 :unit (级)). A named event keeps its head noun in the name: 恒春 地震 → (earthquake :name (name :op1 "恒春" :op2 "地震")).
- Write have-org-role-91 (ARG1 holder, ARG2 organization, ARG3 title) and have-rel-role-91 for kinship, as the gold does, even though the specification lists -92. Run 1 wrote -92 throughout.
- HARD RULE, broken again in BOTH documents: EVERY node is `(variable / concept)`, including the root `and`, every abstract roleset, every clock time, every `ordinal-entity`, `temporal-quantity` and `distance-quantity`, and every modifier word. Last runs wrote `(have-cause-91`, `(and`, `:mod (人道)`, `:unit (名)`, `:ord (ordinal-entity :value 1)`, `:duration (temporal-quantity ...` and bare `:mod 贞孝` / `:mod 文化`: all were lost. Write `(s5a / and ...)`, `:ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆))`, `:mod (s1w / 文化)`. Variables are `s` + sentence number + letters/digits only (never `and20`), and each variable is defined only ONCE in the document: run 1 used `s17r` twice in one sentence and lost the whole sentence. Before you finish each graph, check that every `(` is followed by a new variable and ` / `, and that the parentheses balance.
- Possession and existence: 拥有 / 有 meaning 'own' → (have-91 :ARG1 possessor :ARG2 possessum). Existential 有 (在 X 有 Y, 有 纪录) → (exist-91 :ARG1 X :ARG2 Y). X 有 N 人 需要 Z → (需要-01 :ARG0 people :ARG1 Z :place X), with no 有 node. Do not write 拥有-01 or 有-03 for these.
- Document-level triples point only to EVENT nodes (predicates and abstract rolesets) and, in :temporal, to date or time nodes. Never put a temporal or modal triple on an entity (人员, 狙击手, 地带, an organization or a person): run 2 did this throughout one document and left the real events with no parent. List every event variable of the sentence, including the embedded ones.

## Edits so far (most recent last)

- applied add: gold uses -91 for both role predicates; run 1 followed the specification's -92
- applied modify: both runs still wrote many nodes without variables, especially the root and and the -91 rolesets
- rejected modify: the line did not match exactly before; restate it with this part's new failures
- applied add: nodes without variables are still the main loss in both docs
- applied modify: gold writes 停驶-00, 送院-00, 开小差-00 and 不战而降-01; the runs split them
- applied delete: gold uses -00 for compounds missing from PropBank
- applied modify: gold splits 水浸 into 浸-01 + 水; runs wrote 降-03 for rain
- applied add: gold uses have-91 and exist-91; runs used 拥有-01 and 有-03
- applied modify: runs converted the numbers; gold uses have-quant-91 for counted people
- applied modify: gold and guidelines (Part 3-3-5) use person + refer attributes
- applied modify: three gold cases (UN, UNOCHA, PDF) put the abbreviation in the name
- applied modify: runs wrote 行动 :name, event, and bare 国防军/政府 nodes; gold uses war/military/government-organization
- applied modify: gold makes 政变, 袭击, 进攻 and 服务 -01 predicates; runs kept nouns with :possessor
- applied modify: PropBank 要求-02 = askee + predicate; gold doc 10 uses 要求-02 with the person asked
- applied modify: gold uses have-cause-91 for 由于/所以/致使 in docs 10-11; runs used have-reason-91
- applied add: run 2 doc 10 attached temporal/modal triples to entity variables
- applied modify: bare nodes, unvariabled ordinal-entity and a duplicate variable lost whole sentences again
- applied modify: gold doc 10 makes 援助/行动/救援/裁决/遇袭/事发 predicates; runs kept nouns
- applied modify: gold doc 10: name "国防军" with the country attached; 以军 = 军队 + country
- applied modify: both runs split 各地 into 各 + 地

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

I ran the PropBank lookups and guideline searches first. Some predicates had no PropBank entry, so I used `-00` for those, and I kept the notes' conventions where the spec was silent. The annotation is a best-effort pass, not a verified gold standard.

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (间)
            :mod (收费)
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1t
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :temporal (s1sh / 时段
            :quant (s1m / 大部分))
        :aspect habitual)
    :op3 (s1x / 设-01
        :ARG0 s1t
        :ARG1 (s1sh2 / 时段
            :mod (s1j / 节目
                :medium (s1and / and
                    :op1 (s1k2 / language :name (s1n4 / name :op1 "韩语"))
                    :op2 (s1k3 / language :name (s1n5 / name :op1 "越南语")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :ARG2-of (s2h / have-org-role-92
                :ARG1 (s2t / 台 :mod (该)))
            :ARG1-of (s2d / have-degree-91
                :ARG2 (s2da / 大)
                :ARG3 (s2db / 最)))
        :ARG2 (s2c2 / company
            :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2gs / 公司 :mod (子) :part-of (s2c1 / company
                    :name (s2n1 / name :op1 "新" :op2 "时代" :op3 "集团")))
                :aspect state))
        :aspect state)
    :op2 (s2y / 设-01
        :ARG1 (s2z / 总部)
        :ARG3 (s2ci / city
            :name (s2n4 / name :op1 "列治文")
            :part-of (s2rg / local-region
                :name (s2n5 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2pv / province
                    :name (s2n6 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2sy / 设有-01
        :ARG0 s2t
        :ARG1 (s2fb / 分部)
        :ARG2 (s2lz / city
            :name (s2n7 / name :op1 "列治文山")
            :part-of (s2rg2 / local-region
                :name (s2n8 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2pv2 / province
                    :name (s2n9 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3sy / 设有-01
        :ARG0 (s3t / 台 :mod (该))
        :ARG1 (s3ch / 频道 :quant 2 :unit (条))
        :temporal (s3xs / 现时)
        :aspect state)
    :op2 (s3id / identity-91
        :mod (分别)
        :ARG1 s3ch
        :ARG2 (and
            :op1 (s3c1 / 频道
                :mod (主)
                :ARG1-of (s3pb / 播放-01 :manner (标清) :aspect habitual)
                :ARG1-of (identity-91
                    :ARG2 (s3bc / broadcast-program
                        :name (name :op1 "1" :op2 "台"))))
            :op2 (s3c2 / broadcast-program
                :name (s3nn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3pb2 / 播放-01 :manner (高清) :aspect habitual)))
        :aspect state)
    :op3 (s3rc / 接收-01
        :ARG1 s3c1
        :place (s3qq / 全国)
        :medium (and
            :op1 (电视 :mod (有线))
            :op2 (电视 :mod (宽带))
            :op3 (电视 :mod (卫星)))
        :aspect habitual)
    :op4 (s3pb3 / 播放-01
        :ARG0 (s3xt / 系统
            :mod (电视 :mod (宽带))
            :possessor (s3gb / company :name (s3gn / name :op1 "贝尔" :op2 "公司")))
        :ARG1 s3c2
        :temporal (s3cq / 初期
            :op1 (s3qi / 启-01
                :ARG1 (s3bo / 播-01)
                :aspect performance))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4x / and
            :op1 (s4f / 频道
                :mod (主)
                :part-of (s4sis / company
                    :name (s4n1 / name :op1 "新" :op2 "时代" :op3 "电视")
                    :mod (姊妹)))
            :op2 (s4g / 频道
                :quant 2
                :unit (条)
                :part-of (s4c / company
                    :name (s4n / name :op1 "城市" :op2 "电视"))))
        :aspect state)
    :op2 (s4b / 播放-01
        :ARG1 s4g
        :place (s4q / 全国)
        :medium (s4m / 讯号 :mod (同一))
        :manner (s4z / 各自)
        :aspect habitual)
    :op3 (s4e / 设-01
        :ARG0 s4c
        :polarity -
        :ARG1 (s4v / and
            :op1 (版 :mod (s4r / country-region :name (s4n3 / name :op1 "加东")))
            :op2 (版 :mod (s4r2 / country-region :name (s4n4 / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5ci / city :name (s5n3 / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 台 :mod (该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod (地区性)
            :mod (电视 :mod (收费))
            :ARG1-of (s6fa / 发放-01
                :ARG0 (s6crtc / government-organization
                    :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (identity-91
                        :ARG2 (government-organization :name (s6n3 / name :op1 "CRTC"))))
                :ARG2 s6t
                :aspect performance))
        :temporal (s6y / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6b / 播-01)
        :temporal (s6tn / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod (广播)
            :possessor (s7c / company :name (s7n / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7f / 服务-01
        :ARG0 s7c
        :ARG1 (s7soc / 社群
            :mod (族裔 :mod (少数))
            :place (s7pl / 省内))
        :medium (and
            :op1 (s7la / language :name (s7n3 / name :op1 "粤语"))
            :op2 (s7lb / language :name (s7n4 / name :op1 "国语"))
            :op3 (s7lc / language :name (s7n5 / name :op1 "旁遮普语"))
            :op4 (s7d / 等))
        :aspect habitual)
    :op3 (s7sh / 设-01
        :ARG1 (s7hq / 总部)
        :ARG3 (s7rd / road
            :name (s7n6 / name :op1 "甘比街")
            :part-of (s7cy / city :name (s7n7 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :ARG1 (s8t / 台 :mod (该))
        :ARG2 (s8b / 播放-01 :ARG1 (s8g / 广告) :aspect habitual)
        :temporal (s8dy / 当年)
        :polarity -
        :aspect state)
    :op2 (s8in / 收入
        :source (s8c / 收费-00 :ARG1 (s8h / 户 :mod (定义))))
    :op3 (s8q / 取消-01
        :ARG1 (s8x / 限制 :mod (此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9ap / 申请-01
        :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lic / 牌照
            :mod (全国性)
            :mod (电视 :mod (收费) :medium (language :name (s9zn / name :op1 "中文"))))
        :ARG2 (s9crtc / government-organization :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9bp / 批-01
        :ARG0 (s9ju / 当局)
        :ARG1 (s9yu / 予-01
            :ARG1 (s9lic2 / 牌照 :mod (此))
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cr / 创办-01
                    :ARG0 (s9zj / individual-person
                        :name (s9zn2 / name :op1 "章建国")
                        :ARG1-of (have-rel-role-92
                            :ARG2 (s9xx / individual-person :name (s9xn / name :op1 "章小蕙"))
                            :ARG3 (父)))
                    :place (s9dt / city :name (s9dtn / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9jj / 简称-01
                    :ARG2 (company :name (s9jn / name :op1 "中文" :op2 "电视")))))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10jj / 见-01
        :ARG1 (s10y / 处于-00
            :ARG0 (s10gb / 广播业
                :mod (电视 :medium (language :name (s10zn / name :op1 "中文")))
                :place (s10ca / country :name (s10cn / name :op1 "加拿大"))
                :temporal (s10tn / 当年))
            :ARG1 (s10st / 阶段 :mod (起步))
            :aspect state)
        :mod (又)
        :aspect state)
    :op2 (s10ren / 认为-01
        :ARG0 (s10dq / 当局)
        :ARG1 (s10y2 / 支持-01
            :ARG0 (s10lr / local-region :name (s10lrn / name :op1 "温哥华" :op2 "地区"))
            :ARG1 (s10tv / 电视台
                :quant 2
                :unit (间)
                :ARG0-of (s10jz / 竞争-01 :mod (相互))
                :medium (language :name (s10zn2 / name :op1 "中文"))))
        :aspect state)
    :op3 (have-reason-91
        :ARG1 (s10jr / 加入-02
            :ARG1 (s10tk / 条款)
            :ARG2 (s10pl / 牌照
                :possessor (s10zh / company :name (s10zhn / name :op1 "中文" :op2 "电视"))))
        :ARG2 s10ren)
    :op4 (have-cause-91
        :ARG1 (s10wy / 维持-01
            :ARG0 (s10wt / company :name (s10wtn / name :op1 "世界" :op2 "电视"))
            :ARG1 (s10dz / 地位
                :possessor s10wt
                :mod (唯一)
                :ARG1-of (have-rel-role-92 :ARG2 (s10ch / 电视台 :place (s10sh / 省内)))))
        :ARG2 (s10xz / 限制-01
            :ARG1 (s10tw / 台 :mod (该))
            :ARG2 (s10lx / 落地-00
                :ARG1 s10tw
                :place (s10bc / province :name (s10bcn / name :op1 "卑诗省"))
                :polarity -
                :aspect state)
            :temporal (s10nei / 内
                :op1 (s10tq / temporal-quantity :quant 2 :unit (年)))
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11xx / 宣布-01
        :ARG0 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11p / individual-person
                :name (s11pn / name :op1 "冯永发")
                :mod (商人)
                :mod (华裔)
                :place (s11v / city :name (s11vn / name :op1 "温哥华"))))
        :companion (s11q / company
            :name (s11qn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司"))
        :ARG1 (s11s / 斥资-01
            :ARG1 (s11acq / 收购-01
                :ARG0 s11g
                :ARG1 (s11zc / 资产
                    :possessor (s11zj / company :name (s11zjn / name :op1 "中文" :op2 "电视")))
                :aspect performance)
            :ARG2 (s11m / monetary-quantity :quant 9250000 :unit (加元))
            :aspect performance)
        :temporal (s11d / date-entity :year 1992)
        :aspect performance)
    :op2 (s11acq2 / 收购-01
        :ARG0 s11g
        :ARG1 (s11gt / company :name (s11gtn / name :op1 "国泰" :op2 "电视"))
        :instrument (s11m2 / monetary-quantity :quant 3800000 :unit (元))
        :temporal (s11ts / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12ap / 批准-01
        :ARG0 (s12crtc / government-organization :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12jy / 交易 :quant 2 :unit (项))
        :temporal (and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12jx / 进行-01
        :ARG0 (s12ls / 台 :quant 2)
        :ARG1 (s12gz / 改组-01 :ARG1 s12ls :aspect performance)
        :mod (亦)
        :temporal (s12sh / 随后)
        :aspect performance)
    :op3 (s12gb / 改组-01
        :ARG1 (s12pl / 牌照
            :mod (地区性)
            :mod (电视)
            :ARG0-of (属-02
                :ARG1 (s12gt / company :name (s12gtn / name :op1 "国泰" :op2 "电视"))
                :mod (原)))
        :other-role (s12cy / company :name (s12cyn / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12gb2 / 改组-01
        :ARG1 (s12pl2 / 牌照
            :mod (全国性)
            :mod (电视)
            :ARG0-of (属-02
                :ARG1 (s12zj / company :name (s12zjn / name :op1 "中文" :op2 "电视"))
                :mod (原)))
        :other-role (s12nw / company :name (s12nwn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (and
        :op1 (s13lm / 限于-01
            :ARG0 (s13c / company :name (s13cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13g / 广播-01
                :ARG0 s13c
                :place (s13in / 内 :op1 (s13pv / province :name (s13pvn / name :op1 "卑诗省")))
                :aspect habitual)
            :temporal (s13h / 后 :op1 (s13gg / 改组-01 :aspect performance))
            :aspect state)
        :op2 (s13fw / 服务-01
            :ARG0 s13c
            :medium (and
                :op1 (s13l1 / language :name (s13l1n / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13l2n / name :op1 "普通话")))
            :mod (主要)
            :aspect habitual)
        :op3 (s13kc / 开始-01
            :ARG1 (s13bo / 播放-01
                :ARG0 s13c
                :ARG1 (s13jm / 节目
                    :possessor (s13at / company :name (s13atn / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13c
        :ARG1 (s13yy / 节目 :quant (s13yq / 一些) :mod (本地))
        :mod (也)
        :mod (会)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14g / company :name (s14gn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14g
        :ARG1 (s14c / company :name (s14cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14l / company :name (s14ln / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14f / 发展-05
            :manner (s14j / 集中)
            :ARG1 (s14n / company :name (s14nn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :aspect process)
    :temporal (s14d / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / 计划-01
    :ARG0 (s15l / company :name (s15ln / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
    :ARG1 (s15and / and
        :op1 (s15t / 转型-03
            :ARG1 (s15zh / thing :refer-person 3rd :refer-number singular)
            :ARG2 (s15cn / 频道 :mod (地面) :mod (广播))
            :ARG3 (s15tai / 台 :mod (电视 :mod (有线)))
            :aspect process)
        :op2 (s15j / 加入-02
            :ARG0 s15l
            :ARG1 (s15dsp / 电视节目
                :medium (s15y / 语言 :quant 11 :unit (种)))
            :aspect process))
    :temporal (s15ds / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG1 (s16ch / 改变-01
        :ARG0 (s16x / company :name (s16xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16cz / 初衷)
        :temporal (s16hh / 后来)
        :aspect performance)
    :ARG2 (have-reason-91
        :ARG1 (s16gt / 告吹-00 :ARG1 (s16j / 计划) :aspect performance)
        :ARG2 (s16bs / 表示-01
            :ARG0 s16x
            :ARG1 (s16wy / 无意-01
                :ARG0 s16x
                :ARG1 (s16fq / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16pl / 牌照
                        :possessor (s16cc / company :name (s16ccn / name :op1 "城市" :op2 "电视")))
                    :polarity -
                    :aspect performance)
                :aspect state)
            :place (s16hz / 听证会 :mod (s16cr / government-organization :name (s16crn / name :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17r1 / 进行-01
            :ARG0 (s17c / company :name (s17cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17g / 改革-01 :ARG1 s17c :aspect performance)
            :mod (再度)
            :aspect performance)
        :op2 (s17t / 转型-03
            :ARG1 s17c
            :ARG2 (s17ch / 频道 :quant 1 :unit (个) :mod (全)
                :medium (s17lg / language :name (s17lgn / name :op1 "普通话")))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17m / 转移-01
            :ARG1 (s17dx / 对象)
            :source (s17hk / 移民
                :mod (city :name (s17hkn / name :op1 "香港"))
                :ARG0-of (s17jj / 讲-01 :ARG1 (s17lg2 / language :name (s17lg2n / name :op1 "粤语"))))
            :goal (and
                :op1 (s17zg / 移民
                    :mod (country :name (s17zgn / name :op1 "中国"))
                    :ARG0-of (s17jj2 / 讲-01 :ARG1 (s17pt / language :name (s17ptn / name :op1 "普通话"))))
                :op2 (s17tw / 移民 :mod (country-region :name (s17twn / name :op1 "台湾"))))
            :aspect performance)
        :op4 (s17gb / 改变-01
            :ARG0 s17c
            :ARG2 (s17bo / 播放-01
                :ARG0 s17c
                :ARG1 (s17jk / 节目
                    :ARG1-of (制作-01
                        :ARG0 (and
                            :op1 (s17c1 / country-region :name (s17c1n / name :op1 "中国" :op2 "大陆"))
                            :op2 (s17t1 / country-region :name (s17t1n / name :op1 "台湾")))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17z / 增加-01
        :ARG1 (s17mi / 移民
            :source (and
                :op1 (country :name (s17mg / name :op1 "中国"))
                :op2 (country-region :name (s17mt / name :op1 "台湾")))
            :ARG0-of (s17cz / 操-01 :ARG1 (language :name (s17cn2 / name :op1 "普通话"))))
        :manner (s17lz / 逐渐)
        :aspect process)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18r / 顶替-01
        :ARG1 (s18ny / company :name (s18nyn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (电视)
            :possessor (s18mg / 移民
                :mod (city :name (s18mgn / name :op1 "香港"))
                :mod (language :name (s18mgl / name :op1 "粤语"))))
        :aspect performance)
    :op2 (s18d / 掉-01
        :ARG1 (s18j / 节目
            :quant (s18x / 小部分)
            :mod (city :name (s18hn / name :op1 "香港"))
            :possessor (s18at / company :name (s18atn / name :op1 "亚洲" :op2 "电视")))
        :goal (s18ny2 / company :name (s18ny2n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :purpose (s18b / 播放-01
            :ARG0 s18ny2
            :ARG1 s18j
            :aspect habitual)
        :mod (亦)
        :aspect process))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG2 (s19k / government-organization :name (s19kn / name :op1 "CRTC"))
    :ARG1 (s19g / 改变-01
        :ARG1 (s19l / 牌照 :possessor s19c)
        :source (s19d / 电视 :mod (地区性) :mod (收费))
        :goal (s19e / 电视 :mod (全国性) :mod (收费))
        :aspect process)
    :temporal (s19y / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 批-01
        :ARG1 (s20a2 / 申请)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG1 (s20p / 播放-01
            :ARG0 (s20c / company :name (s20cn / name :op1 "城市" :op2 "电视"))
            :place (s20q / 全国)
            :aspect habitual)
        :mod (亦)
        :temporal (s20z / date-entity :year 2001 :season (秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG0 (s21t / 台 :mod (该))
        :ARG1 (s21h / 总部
            :possessor s21t
            :mod (country-region :name (s21xi / name :op1 "加西"))
            :mod (city :name (s21xw / name :op1 "温哥华")))
        :ARG2 (s21b / building
            :name (s21bn / name :op1 "列治文" :op2 "时代坊")
            :mod (商场)
            :ARG0-of (属-02
                :ARG1 (s21g / company :name (s21gn / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (同)))
        :source (s21o / 旧址
            :place (s21r / road
                :name (s21rn / name :op1 "百老汇" :op2 "西街")
                :part-of (s21cy / city :name (s21cyn / name :op1 "温哥华"))))
        :companion (s21c / company :name (s21cn2 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21u / 采用-01
        :ARG0 s21t
        :ARG1 (s21yq / 用具 :mod (摄影) :mod (数码制式))
        :mod (全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22ap / 申请-01
        :ARG0 (s22c / company :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22cr / 创办-01
            :ARG0 s22c
            :ARG1 (s22f / 频道 :quant 1 :unit (条) :mod (另) :mod (全国性)
                :mod (电视 :mod (收费)))
            :aspect process)
        :ARG2 (s22g / government-organization :name (s22gn / name :op1 "CRTC"))
        :mod (s22m / 名义 :name (s22nn / name :op1 "Talentvision" :op2 "II"))
        :temporal (s22d / date-entity :year 2008)
        :aspect performance)
    :op2 (s22pb / 播放-01
        :ARG0 s22f
        :ARG1 (s22j / 节目 :medium (language :name (s22jn / name :op1 "普通话")))
        :mod (主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23a / 申请)
        :temporal (s23d / date-entity :year 2009)
        :mod (曾)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :ARG0 (s23t / 台 :mod (该))
        :ARG1 (s23br / 播-01)
        :mod (一直)
        :polarity -
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24ap / 申请-01
        :ARG0 (s24n / company :name (s24nn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cr / 创办-01
            :ARG0 s24n
            :ARG1 (s24bp / broadcast-program
                :name (s24bpn / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (遂)
        :mod (重新)
        :temporal (s24d1 / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24bt / 批-01
        :ARG1 s24ap
        :mod (再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24qi / 启-01
        :ARG1 (s24bo / 播-01)
        :mod (再)
        :mod (名义 :name (s24mn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25f / 频道
            :mod (主)
            :possessor (s25c / company :name (s25cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25t / 电视剧 :quant 3 :unit (套))
        :mod (重点)
        :frequency (每天)
        :temporal (s25xs / 现时)
        :aspect habitual)
    :op2 (s25b / 购-01
        :ARG1 s25t
        :ARG2 (and
            :op1 (country-region :name (s25rn / name :op1 "中国" :op2 "大陆"))
            :op2 (country-region :name (s25tn / name :op1 "台湾")))
        :mod (主要)
        :aspect habitual))

# ::snt 26
# sentence level graph:
(s26a / 播放-01
    :ARG1 (s26tv / 电视剧 :mod (该) :quant 3 :unit (文件))
    :mod (亦)
    :frequency (rate-entity-91
        :ARG1 2
        :ARG2 (temporal-quantity :quant 1 :unit (天)))
    :purpose (s26b / 配合-01
        :ARG1 (s26c / 覆盖-01
            :ARG0 (s26d / 讯号 :mod (单一))
            :ARG1 (s26e / 岸 :mod (东西) :quant 2)
            :ARG2 (s26t / 台 :mod (该))
            :aspect state))
    :purpose (s26g / 迎合-00
        :ARG1 (s26h / 观众 :mod (时区 :mod (不同))))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27y / 有-03
        :ARG0 (s27c / company :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27n / 节目 :mod (自制) :mod (电视))
        :purpose (s27s / 满足-01
            :ARG0 s27c
            :ARG1 (s27t / 条款
                :mod (本地)
                :mod (制作)
                :ARG1-of (s27d / 定下-00
                    :ARG0 (s27k / government-organization :name (s27kn / name :op1 "CRTC"))))
            :aspect performance)
        :mod (亦)
        :aspect state)
    :ARG2 (s27q / 购-01
        :ARG1 (s27e / 节目 :mod (电视))
        :source (s27o / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG0 (s28c / company :name (s28cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s28g / broadcast-program
            :name (s28gn / name :op1 "晚间" :op2 "新闻")
            :mod (自制)
            :mod (新闻))
        :frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30)))
        :temporal (s28xs / 现时)
        :aspect habitual)
    :op2 (s28i / identity-91
        :ARG1 (s28l / 长度 :possessor (s28n / 节目 :mod (工作日)))
        :ARG2 (s28t / temporal-quantity :quant 1 :unit (小时))
        :aspect state)
    :op3 (s28j / identity-91
        :ARG1 (s28l2 / 长度 :possessor (s28n2 / 节目 :mod (周末)))
        :ARG2 (s28t2 / temporal-quantity :quant 0.5 :unit (小时))
        :aspect state)
    :op4 (s28r / 回放-01
        :ARG0 s28c
        :ARG1 s28g
        :temporal (and
            :op1 (date-entity :time (h23m30))
            :op2 (date-entity :weekday (星期六) :time (h23m40))
            :op3 (date-entity :weekday (星期日) :time (h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29n / 节目)
        :place (s29s / 直播室
            :place (s29b / building :name (s29bn / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29t / 担任-01
        :ARG0 (and
            :op1 (individual-person :name (s29n1 / name :op1 "邱荣"))
            :op2 (individual-person :name (s29n2 / name :op1 "叶一滔"))
            :op3 (individual-person :name (s29n3 / name :op1 "成松子")))
        :ARG1 (s29m / 主播)
        :manner (s29lu / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30y / 引入-01
        :ARG0 (s30c / company :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30n / 节目
            :mod (新闻)
            :source (and
                :op1 (company :name (s30n1 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (company :name (s30n2 / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30t / 技术 :mod (卫星))
        :mod (亦)
        :aspect performance)
    :op2 (s30b / 播出-01
        :ARG1 s30n
        :temporal (s30sh / 时间 :mod (下列))
        :aspect habitual)
    :op3 (s30z / 自制-00
        :ARG0 (s30c2 / company :name (s30c2n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30k / 节目
            :mod (种类 :mod (其它))
            :ARG0-of (包括-01
                :ARG1 (and
                    :op1 (broadcast-program :name (s30p1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (broadcast-program :name (s30p2 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (broadcast-program :name (s30p3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (broadcast-program :name (s30p4 / name :op1 "枫华" :op2 "博览"))
                    :op5 (broadcast-program :name (s30p5 / name :op1 "都市" :op2 "有约"))
                    :op6 (broadcast-program :name (s30p6 / name :op1 "新" :op2 "枫采"))
                    :op7 (broadcast-program :name (s30p7 / name :op1 "家国" :op2 "纵横"))
                    :op8 (broadcast-program :name (s30p8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31p / 介乎-01
        :ARG0 (s31sl / 时段
            :mod (节目 :medium (language :name (s31kn / name :op1 "韩语")))
            :possessor (s31c / company :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31r1 / range
            :op1 (date-entity :time (h10m00))
            :op2 (date-entity :time (h12m00)))
        :aspect state)
    :op2 (s31b / 播放-01
        :ARG1 (s31y / 节目 :medium (language :name (s31vn / name :op1 "越南语")))
        :temporal (s31j / 介乎-01
            :ARG0 s31y
            :ARG1 (s31r2 / range
                :op1 (date-entity :time (h01m30))
                :op2 (date-entity :time (h04m00)))
            :aspect state)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1b)
        (document-creation-time :overlap s1x)
        (document-creation-time :overlap s2i)
        (document-creation-time :overlap s2y)
        (document-creation-time :overlap s2sy)
        (document-creation-time :overlap s3sy)
        (document-creation-time :overlap s3id)
        (document-creation-time :overlap s3rc)
        (document-creation-time :overlap s3pb3)
        (document-creation-time :before s3qi)
        (document-creation-time :overlap s4d)
        (document-creation-time :overlap s4b)
        (document-creation-time :overlap s4e)
        (document-creation-time :overlap s5t)
        (document-creation-time :before s6c)
        (document-creation-time :before s6g)
        (document-creation-time :before s6y)
        (s6y :overlap s6g)
        (s6y :overlap s6q)
        (document-creation-time :overlap s7l)
        (document-creation-time :overlap s7f)
        (document-creation-time :overlap s7sh)
        (document-creation-time :before s8y)
        (document-creation-time :before s8q)
        (document-creation-time :before s8d)
        (s8d :overlap s8q)
        (document-creation-time :before s9ap)
        (document-creation-time :before s9bp)
        (document-creation-time :before s9d1)
        (document-creation-time :before s9d2)
        (s9d1 :overlap s9ap)
        (s9d2 :overlap s9bp)
        (s9ap :before s9cr)
        (document-creation-time :before s10jj)
        (document-creation-time :overlap s10y2)
        (document-creation-time :overlap s10ren)
        (document-creation-time :before s10jr)
        (document-creation-time :overlap s10wy)
        (document-creation-time :overlap s10xz)
        (document-creation-time :overlap s10lx)
        (document-creation-time :overlap s10jz)
        (document-creation-time :before s11xx)
        (document-creation-time :before s11s)
        (document-creation-time :before s11acq)
        (document-creation-time :before s11acq2)
        (s11d :overlap s11xx)
        (s11acq2 :overlap s11ts)
        (document-creation-time :before s12ap)
        (document-creation-time :before s12jx)
        (document-creation-time :before s12gb)
        (document-creation-time :before s12gb2)
        (s12ap :overlap s12d1)
        (document-creation-time :overlap s13lm)
        (document-creation-time :overlap s13g)
        (document-creation-time :before s13gg)
        (document-creation-time :overlap s13fw)
        (document-creation-time :before s13kc)
        (document-creation-time :overlap s13bo)
        (document-creation-time :overlap s13zz)
        (document-creation-time :before s14a)
        (s14d :overlap s14a)
        (s14a :before s14s)
        (s14s :overlap s14f)
        (document-creation-time :before s15ds)
        (s15ds :overlap s15a)
        (s15a :before s15t)
        (s15a :before s15j)
        (document-creation-time :before s16ch)
        (s16ch :before s16gt)
        (s16gt :before s16bs)
        (document-creation-time :overlap s16wy)
        (document-creation-time :overlap s16fq)
        (document-creation-time :before s17r1)
        (document-creation-time :before s17t)
        (s17d :overlap s17t)
        (document-creation-time :before s17m)
        (document-creation-time :before s17gb)
        (document-creation-time :overlap s17z)
        (document-creation-time :overlap s17g)
        (document-creation-time :overlap s17bo)
        (document-creation-time :before s18r)
        (document-creation-time :before s18d)
        (s18d :overlap s18b)
        (document-creation-time :before s19a)
        (s19a :before s19g)
        (s19y :overlap s19a)
        (document-creation-time :before s20x)
        (document-creation-time :before s20k)
        (document-creation-time :overlap s20p)
        (document-creation-time :before s20z)
        (s20z :overlap s20k)
        (document-creation-time :before s21m)
        (document-creation-time :before s21u)
        (s21d :overlap s21m)
        (document-creation-time :before s22ap)
        (s22ap :before s22cr)
        (document-creation-time :overlap s22pb)
        (s22d :overlap s22ap)
        (document-creation-time :before s23p)
        (document-creation-time :before s23q)
        (s23d :overlap s23p)
        (document-creation-time :before s24ap)
        (s24ap :before s24cr)
        (document-creation-time :before s24bt)
        (document-creation-time :before s24qi)
        (s24d1 :overlap s24ap)
        (s24d2 :overlap s24bt)
        (s24d3 :overlap s24qi)
        (document-creation-time :overlap s25p)
        (document-creation-time :overlap s25b)
        (document-creation-time :overlap s26a)
        (document-creation-time :overlap s26b)
        (document-creation-time :overlap s26c)
        (document-creation-time :overlap s26g)
        (document-creation-time :overlap s27y)
        (document-creation-time :overlap s27s)
        (document-creation-time :before s27q)
        (document-creation-time :overlap s28p)
        (document-creation-time :overlap s28r)
        (document-creation-time :overlap s28i)
        (document-creation-time :overlap s28j)
        (document-creation-time :overlap s29p)
        (document-creation-time :overlap s29t)
        (document-creation-time :before s30y)
        (document-creation-time :overlap s30b)
        (document-creation-time :overlap s30z)
        (document-creation-time :overlap s31p)
        (s31p :overlap s31j)
        (document-creation-time :overlap s31b))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1b)
        (author :full-affirmative s1x)
        (author :full-affirmative s2i)
        (author :full-affirmative s2y)
        (author :full-affirmative s2sy)
        (author :full-affirmative s3sy)
        (author :full-affirmative s3id)
        (author :neutral-affirmative s3rc)
        (author :full-affirmative s3pb3)
        (author :full-affirmative s3qi)
        (author :full-negative s4e)
        (author :full-affirmative s4d)
        (author :full-affirmative s4b)
        (author :neutral-affirmative s5t)
        (author :full-affirmative s6c)
        (author :full-affirmative s6g)
        (author :full-affirmative s6q)
        (author :full-affirmative s7l)
        (author :full-affirmative s7f)
        (author :full-affirmative s7sh)
        (author :full-negative s8y)
        (author :full-affirmative s8q)
        (author :full-affirmative s9ap)
        (author :full-affirmative s9bp)
        (author :full-affirmative s9cr)
        (author :full-affirmative s10jj)
        (author :partial-negative s10y2)
        (author :full-affirmative s10ren)
        (author :full-affirmative s10jr)
        (author :full-affirmative s10wy)
        (author :full-affirmative s10xz)
        (author :full-negative s10lx)
        (author :full-affirmative s10jz)
        (author :full-affirmative s11xx)
        (author :full-affirmative s11s)
        (author :full-affirmative s11acq)
        (author :full-affirmative s11acq2)
        (author :full-affirmative s12ap)
        (author :full-affirmative s12jx)
        (author :full-affirmative s12gb)
        (author :full-affirmative s12gb2)
        (author :full-affirmative s13lm)
        (author :full-affirmative s13g)
        (author :full-affirmative s13gg)
        (author :full-affirmative s13fw)
        (author :full-affirmative s13kc)
        (author :full-affirmative s13bo)
        (author :full-affirmative s13zz)
        (author :full-affirmative s14a)
        (author :full-affirmative s14s)
        (author :full-affirmative s14f)
        (author :full-affirmative s15a)
        (author :full-affirmative s15t)
        (author :full-affirmative s15j)
        (author :full-affirmative s16ch)
        (author :full-affirmative s16gt)
        (author :full-affirmative s16bs)
        (author :full-negative s16wy)
        (author :full-negative s16fq)
        (author :full-affirmative s17r1)
        (author :full-affirmative s17t)
        (author :full-affirmative s17m)
        (author :full-affirmative s17gb)
        (author :full-affirmative s17z)
        (author :full-affirmative s17g)
        (author :full-affirmative s17bo)
        (author :full-affirmative s18r)
        (author :full-affirmative s18d)
        (author :full-affirmative s18b)
        (author :full-affirmative s19a)
        (author :full-affirmative s19g)
        (author :full-affirmative s20x)
        (author :full-affirmative s20k)
        (author :full-affirmative s20p)
        (author :full-affirmative s21m)
        (author :full-affirmative s21u)
        (author :full-affirmative s22ap)
        (author :full-affirmative s22cr)
        (author :full-affirmative s22pb)
        (author :full-affirmative s23p)
        (author :full-negative s23q)
        (author :full-affirmative s24ap)
        (author :full-affirmative s24cr)
        (author :full-affirmative s24bt)
        (author :full-affirmative s24qi)
        (author :full-affirmative s25p)
        (author :full-affirmative s25b)
        (author :full-affirmative s26a)
        (author :full-affirmative s26b)
        (author :full-affirmative s26c)
        (author :full-affirmative s26g)
        (author :full-affirmative s27y)
        (author :full-affirmative s27s)
        (author :full-affirmative s27q)
        (author :full-affirmative s28p)
        (author :full-affirmative s28r)
        (author :full-affirmative s28i)
        (author :full-affirmative s28j)
        (author :full-affirmative s29p)
        (author :full-affirmative s29t)
        (author :full-affirmative s30y)
        (author :full-affirmative s30b)
        (author :full-affirmative s30z)
        (author :full-affirmative s31p)
        (author :full-affirmative s31j)
        (author :full-affirmative s31b))
    :coref ((s1t :same-entity s2t)
        (s2t :same-entity s3t)
        (s3t :same-entity s4c)
        (s4c :same-entity s5c)
        (s5c :same-entity s6t)
        (s6t :same-entity s8t)
        (s8t :same-entity s10tw)
        (s7c :same-entity s9w)
        (s7c :same-entity s10wt)
        (s9co :same-entity s10tw)
        (s9co :same-entity s11zj)
        (s9co :same-entity s12zj)
        (s9lic :same-entity s9lic2)
        (s11gt :same-entity s12gt)
        (s6crtc :same-entity s9crtc)
        (s9crtc :same-entity s12crtc)
        (s12crtc :same-entity s19k)
        (s19k :same-entity s22g)
        (s14c :same-entity s15zh)
        (s14l :same-entity s15l)
        (s14c :same-entity s16x)
        (s16cc :same-entity s19c)
        (s19c :same-entity s20c)
        (s20c :same-entity s22c)
        (s22c :same-entity s25c)
        (s25c :same-entity s26t)
        (s26t :same-entity s27c)
        (s12cy :same-entity s13c)
        (s13c :same-entity s14c)
        (s19a :same-event s20a2)
        (s22ap :same-event s23a)
        (s12gb :same-event s13gg)
        (s25t :same-entity s26tv)
        (s24ap :same-event s24ap)
        (s21c :same-entity s24n)
        (s21g :same-entity s11g)
        (s2c1 :same-entity s11g)
        (s11acq :subset-of s12ap)
        (s11acq2 :subset-of s12ap)
        (s9ap :same-event s19a)
        (s16pl :same-entity s9lic))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1co / company
            :name (s1cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1j / 间)
            :mod (s1sf / 收费)
            :place (s1k / country
                :name (s1kn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1co
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :temporal (s1sd / 时段
            :quant (s1da / 大部分))
        :aspect habitual)
    :op3 (s1se / 设-01
        :ARG1 (s1sj / 时段
            :mod (s1yy / 节目
                :medium (s1and / and
                    :op1 (s1lk / language :name (s1lkn / name :op1 "韩语"))
                    :op2 (s1lv / language :name (s1lvn / name :op1 "越南语")))))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :possessor (s2t / 台 :mod (s2ge / 该))
            :ARG1-of (s2dg / have-degree-91
                :ARG2 (s2da / 大)
                :ARG3 (s2zu / 最)))
        :ARG2 (s2m / company
            :name (s2mn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2id / identity-91
                :ARG2 (s2zs / 子公司
                    :possessor (s2g / company
                        :name (s2gn / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2sh2 / 设-01
        :ARG1 (s2hq / 总部 :possessor s2m)
        :ARG3 (s2c / city
            :name (s2cn / name :op1 "列治文")
            :part-of (s2l / local-region
                :name (s2ln / name :op1 "大" :op2 "温哥华" :op3 "地区"))
            :part-of (s2p / province
                :name (s2pn / name :op1 "卑诗省")))
        :aspect state)
    :op3 (s2sy / 设有-01
        :ARG0 s2m
        :ARG1 (s2bu / 分部)
        :ARG2 (s2rh / city
            :name (s2rhn / name :op1 "列治文山")
            :part-of (s2ld / local-region
                :name (s2ldn / name :op1 "大" :op2 "多伦多" :op3 "地区"))
            :part-of (s2pp / province
                :name (s2ppn / name :op1 "安大略省")))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设有-01
        :ARG0 (s3t / 台 :mod (s3ge / 该))
        :ARG1 (s3f / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 (s3m / 频道
            :mod (s3zh / 主)
            :ARG1-of (s3id / identity-91
                :ARG2 (s3tt / 台
                    :ord (s3or / ordinal-entity :value 1)))
            :ARG0-of (s3b / 播放-01
                :manner (s3bq / 标清)
                :aspect habitual))
        :ARG2 (s3h / broadcast-program
            :name (s3hn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
            :ARG0-of (s3bb / 播放-01
                :manner (s3hd / 高清)
                :aspect habitual))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :place (s3qq / 全国)
        :medium (s3and / and
            :op1 (s3d1 / 电视 :mod (s3yx / 有线))
            :op2 (s3d2 / 电视 :mod (s3kd / 宽带))
            :op3 (s3d3 / 电视 :mod (s3wx / 卫星)))
        :aspect habitual)
    :op4 (s3bp / 播放-01
        :ARG0 s3h
        :place (s3sy / 系统
            :mod (s3dv / 电视 :mod (s3kd2 / 宽带))
            :possessor (s3bl / company
                :name (s3bln / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3ch / 初期
            :op1 (s3qi / 启-01
                :ARG1 (s3bb3 / 播-01
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4d / 不同-01
        :ARG0 (and
            :op1 (s4m / 频道
                :mod (s4zh / 主)
                :possessor (s4ca / company
                    :name (s4can / name :op1 "新" :op2 "时代" :op3 "电视")))
            :op2 (s4cc / 频道
                :quant 2
                :unit (s4tt / 条)
                :possessor (s4c / company
                    :name (s4cn / name :op1 "城市" :op2 "电视"))))
        :aspect state)
    :op2 (s4b / 播放-01
        :ARG0 s4cc
        :place (s4qq / 全国)
        :manner (s4gz / 各自)
        :medium (s4tx / 讯号 :mod (s4ty / 同一))
        :aspect habitual)
    :op3 (s4set / 设-01
        :polarity -
        :ARG1 (s4ban / and
            :op1 (s4bq / 版
                :mod (s4e / country-region
                    :name (s4en / name :op1 "加东")))
            :op2 (s4bw / 版
                :mod (s4w / country-region
                    :name (s4wn / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :mod (s5wc / city
            :name (s5wcn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6l / individual-person
            :name (s6ln / name :op1 "刘天均"))
        :ARG1 (s6t / 台 :mod (s6ge / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6li / 牌照
            :mod (s6dq / 地区性)
            :mod (s6sf / 电视 :mod (s6sd / 收费))
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6crtc / government-organization
                    :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6ab / identity-91
                        :ARG2 (s6abx / government-organization
                            :name (s6abn / name :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6bo / 播-01 :ARG0 s6t)
        :temporal (s6ny / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7f / 范围
            :mod (s7bb / 广播)
            :possessor (s7w / company
                :name (s7wn / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7w
        :ARG1 (s7sc / 社群
            :mod (s7z / 族裔 :mod (s7ss / 少数))
            :place (s7sn / 省内))
        :medium (s7lg / and
            :op1 (s7l1 / language :name (s7l1n / name :op1 "粤语"))
            :op2 (s7l2 / language :name (s7l2n / name :op1 "国语"))
            :op3 (s7l3 / language :name (s7l3n / name :op1 "旁遮普语"))
            :mod (s7dd / 等))
        :aspect habitual)
    :op3 (s7sd / 设-01
        :ARG1 (s7zd / 总部 :possessor s7w)
        :ARG3 (s7rd / road
            :name (s7rdn / name :op1 "市甘比街")
            :part-of (s7ct / city
                :name (s7ctn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 允许-01
        :polarity -
        :ARG1 (s8t / 台 :mod (s8ge / 该))
        :ARG2 (s8p / 播放-01
            :ARG0 s8t
            :ARG1 (s8ad / 广告)
            :aspect habitual)
        :temporal (s8dy / 当年)
        :aspect state)
    :op2 (s8s / 收入
        :source (s8sf / 收费
            :mod (s8dy2 / 定义户))
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8xz / 限制 :mod (s8cc / 此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9qq / 全国性)
            :mod (s9zh / 电视 :mod (s9zz / 中文) :mod (s9sf / 收费)))
        :ARG2 (s9c / government-organization
            :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批-01
        :ARG0 (s9dj / 当局)
        :ARG1 (s9y / 予-01
            :ARG1 s9l
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cz / 创办-01
                    :ARG0 (s9zj / individual-person
                        :name (s9zjn / name :op1 "章建国")
                        :ARG1-of (s9kr / have-rel-role-92
                            :ARG2 (s9xx / individual-person
                                :name (s9xxn / name :op1 "章小蕙"))
                            :ARG3 (s9fa / 父)))
                    :place (s9dl / city
                        :name (s9dln / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9jc / 简称-01
                    :ARG2 (s9ab / company
                        :name (s9abn / name :op1 "中文" :op2 "电视"))))
            :aspect performance)
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10j / 处于-01
        :ARG1 (s10ye / 业
            :mod (s10c / country :name (s10cn / name :op1 "加拿大"))
            :mod (s10tv / 电视 :mod (s10zw / 中文))
            :mod (s10gb / 广播))
        :ARG2 (s10jd / 阶段 :mod (s10qb / 起步))
        :temporal (s10yr / 当年)
        :mod (s10yo / 又)
        :aspect state)
    :op2 (s10h / have-reason-91
        :ARG1 (s10and / and
            :op1 (s10jr / 加入-02
                :ARG0 (s10dj / 当局)
                :ARG1 (s10tk / 条款)
                :ARG2 (s10pl / 牌照
                    :possessor (s10zw2 / company
                        :name (s10zwn / name :op1 "中文" :op2 "电视")))
                :aspect performance)
            :op2 (s10xz / 限制-02
                :ARG0 s10dj
                :ARG1 (s10gt / 台 :mod (s10ge / 该))
                :ARG2 (s10lu / 落地-01
                    :polarity -
                    :ARG0 s10gt
                    :place (s10bc / province
                        :name (s10bcn / name :op1 "卑诗省"))
                    :temporal (s10nei / 内
                        :op1 (s10tq / temporal-quantity
                            :quant 2
                            :unit (s10nian / 年)))
                    :aspect performance)
                :aspect performance))
        :ARG2 (s10cr / 认为-01
            :ARG0 s10dj
            :ARG1 (s10zc / 支持-01
                :ARG0 (s10dq / local-region
                    :name (s10dqn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10dt / 电视台
                    :quant 2
                    :unit (s10jj / 间)
                    :mod (s10zz2 / 中文)
                    :ARG0-of (s10jz / 竞争-01
                        :aspect activity))
                :aspect state)
            :aspect state)
        :aspect state)
    :op3 (s10wei / 维持-01
        :ARG1 (s10dd / 地位
            :possessor (s10wq / company
                :name (s10wqn / name :op1 "世界" :op2 "电视"))
            :mod (s10tw / 电视台
                :mod (s10yiw / 唯一)
                :mod (s10zw3 / 中文)
                :mod (s10sn / 省内)))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 宣布-01
        :ARG0 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11ip / individual-person
                :name (s11ipn / name :op1 "冯永发")
                :mod (s11sh / 商人
                    :mod (s11hy / 华裔)
                    :mod (s11vc / 温哥华)))
            :companion (s11zz / company
                :name (s11zzn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11zs / 斥资-01
            :ARG0 s11g
            :ARG1 (s11sg / 收购-01
                :ARG0 s11g
                :ARG1 (s11zc / 资产
                    :possessor (s11zw / company
                        :name (s11zwn / name :op1 "中文" :op2 "电视")))
                :aspect performance)
            :ARG2 (s11mq / monetary-quantity
                :quant 9250000
                :unit (s11jy / 加元))
            :aspect performance)
        :temporal (s11d / date-entity :year 1992)
        :aspect performance)
    :op2 (s11gt / 收购-01
        :ARG0 s11g
        :ARG1 (s11gc / company
            :name (s11gcn / name :op1 "国泰" :op2 "电视"))
        :instrument (s11mq2 / monetary-quantity
            :quant 3800000
            :unit (s11y / 元))
        :temporal (s11ts / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12pz / 批准-01
        :ARG0 (s12crtc / government-organization
            :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12jy / 交易
            :quant 2
            :unit (s12xx / 项))
        :temporal (s12dt / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12fb / 分别)
        :aspect performance)
    :op2 (s12jx / 进行-01
        :ARG1 (s12gz / 改组-01
            :ARG1 (s12tw / 台 :quant 2)
            :aspect performance)
        :mod (s12yi / 亦)
        :temporal (s12sh / 随后)
        :aspect performance)
    :op3 (s12gz1 / 改组-01
        :ARG1 (s12lc / 牌照
            :mod (s12dq / 地区性)
            :ARG0-of (s12ss / 属-02
                :ARG1 (s12gt / company
                    :name (s12gtn / name :op1 "国泰" :op2 "电视"))
                :mod (s12ym / 原)))
        :ARG2 (s12cs / company
            :name (s12csn / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12gz2 / 改组-01
        :ARG1 (s12lp / 牌照
            :mod (s12qz / 全国性)
            :ARG0-of (s12sp / 属-02
                :ARG1 (s12zw / company
                    :name (s12zwn / name :op1 "中文" :op2 "电视"))
                :mod (s12yx / 原)))
        :ARG2 (s12xs / company
            :name (s12xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :mod (s12ze / 则)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13and / and
        :op1 (s13j / 继续-01
            :ARG1 (s13x / 限于-01
                :ARG0 (s13c / company
                    :name (s13cn / name :op1 "城市" :op2 "电视"))
                :ARG1 (s13g / 广播-01
                    :ARG0 s13c
                    :place (s13yn / 以内
                        :op1 (s13p / province
                            :name (s13pn / name :op1 "卑诗省")))
                    :aspect habitual)
                :aspect state)
            :aspect state)
        :op2 (s13fw / 服务-01
            :ARG0 s13c
            :medium (s13lg / and
                :op1 (s13l1 / language :name (s13l1n / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13l2n / name :op1 "普通话")))
            :mod (s13zy / 主要)
            :aspect habitual)
        :op3 (s13kz / 开始-01
            :ARG1 (s13bo / 播放-01
                :ARG0 s13c
                :ARG1 (s13js / 节目
                    :possessor (s13yt / company
                        :name (s13ytn / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13c
        :ARG1 (s13jj / 节目
            :mod (s13bd / 本地)
            :quant (s13yx / 一些))
        :mod (s13ye / 也)
        :mod (s13hh / 会)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14jh / 计划-01
        :ARG0 (s14g / company
            :name (s14gn / name :op1 "新" :op2 "时代" :op3 "集团"))
        :ARG1 (s14sh / 售-01
            :ARG0 s14g
            :ARG1 (s14c / company
                :name (s14cn / name :op1 "城市" :op2 "电视"))
            :ARG2 (s14lz / company
                :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
            :purpose (s14fz / 发展-05
                :ARG0 s14g
                :ARG1 (s14tv / company
                    :name (s14tvn / name :op1 "新" :op2 "时代" :op3 "电视"))
                :manner (s14jz / 集中)
                :aspect activity)
            :aspect process)
        :temporal (s14d / date-entity :year 1995)
        :aspect endeavor))

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15lz / company
        :name (s15lzn / name :op1 "罗渣士"))
    :ARG1 (s15and / and
        :op1 (s15zh / 转型-03
            :ARG1 (s15th / thing :refer-person 3rd :refer-number singular)
            :ARG2 (s15pd / 频道
                :mod (s15dx / 地面)
                :mod (s15gb / 广播))
            :ARG3 (s15tb / 台
                :mod (s15dsj / 电视 :mod (s15yx / 有线)))
            :aspect process)
        :op2 (s15jr / 加入-02
            :ARG0 s15lz
            :ARG1 (s15ds / 电视节目
                :medium (s15yy / 语言
                    :quant 11
                    :unit (s15zz / 种)))
            :aspect performance))
    :temporal (s15dd / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG1 (s16gb / 改变-01
        :ARG0 (s16g / company
            :name (s16gn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16cc / 初衷)
        :temporal (s16hl / 后来)
        :aspect performance)
    :ARG2 (s16hr / have-reason-91
        :ARG1 (s16ta / 告吹-00
            :ARG1 (s16jh / 计划)
            :aspect performance)
        :ARG2 (s16bb / 表示-01
            :ARG0 s16g
            :ARG1 (s16wy / 无意-01
                :ARG1 (s16fq / 放弃-01
                    :ARG0 s16g
                    :ARG1 (s16pl / 牌照
                        :possessor (s16cc2 / company
                            :name (s16ccn / name :op1 "城市" :op2 "电视")))
                    :aspect performance)
                :aspect state)
            :place (s16ting / 听证会
                :mod (s16crtc / government-organization
                    :name (s16crtcn / name :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17and / and
        :op1 (s17gg / 进行-01
            :ARG1 (s17gx / 改革-01
                :ARG0 (s17c / company
                    :name (s17cn / name :op1 "城市" :op2 "电视"))
                :mod (s17zy / 再度)
                :aspect performance)
            :aspect performance)
        :op2 (s17zh / 转型-03
            :ARG1 s17c
            :ARG2 (s17pt / 频道
                :mod (s17qb / 全)
                :medium (s17pt2 / language
                    :name (s17pn / name :op1 "普通话")))
            :temporal (s17dt / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17zy2 / 转移-01
            :ARG1 (s17dx / 对象)
            :ARG2 (s17mm2 / 移民
                :ARG0-of (s17j2 / 讲-01
                    :ARG1 (s17y2 / language
                        :name (s17y2n / name :op1 "普通话")))
                :mod (s17cnn / country
                    :name (s17cnn2 / name :op1 "中国"))
                :mod (s17tw / country-region
                    :name (s17twn / name :op1 "台湾")))
            :ARG3 (s17mm1 / 移民
                :ARG0-of (s17j1 / 讲-01
                    :ARG1 (s17y1 / language
                        :name (s17y1n / name :op1 "粤语")))
                :mod (s17xg / 香港))
            :aspect performance)
        :op4 (s17gb / 改变-01
            :ARG0 s17c
            :ARG1 (s17bf / 播放-01
                :ARG0 s17c
                :ARG1 (s17jm / 节目
                    :ARG1-of (s17zb / 制作-01
                        :ARG0 (s17ao / and
                            :op1 (s17ttv / 电视台
                                :mod (s17zg / country-region
                                    :name (s17zgn / name :op1 "中国" :op2 "大陆")))
                            :op2 (s17tv2 / 电视台
                                :mod (s17tw2 / country-region
                                    :name (s17tw2n / name :op1 "台湾")))))
                    :aspect habitual)
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17zz / 增加-01
        :ARG1 (s17yy / 移民
            :source (s17so / and
                :op1 (s17cn3 / country
                    :name (s17cn3n / name :op1 "中国"))
                :op2 (s17tw3 / country-region
                    :name (s17tw3n / name :op1 "台湾")))
            :ARG0-of (s17cz / 操-01
                :ARG1 (s17pth / language
                    :name (s17pthn / name :op1 "普通话"))))
        :manner (s17lj / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18c / company
            :name (s18cn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :possessor (s18y / 移民
                :mod (s18xg / 香港)
                :mod (s18yy / 粤语))
            :mod (s18dsj / 电视))
        :aspect performance)
    :op2 (s18tr / 转移-01
        :ARG1 (s18js / 节目
            :quant (s18bf / 部分
                :mod (s18xx / 小))
            :possessor (s18ya / company
                :name (s18yan / name :op1 "亚洲" :op2 "电视")))
        :goal s18c
        :mod (s18yi / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19sq / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG2 (s19crtc / government-organization
        :name (s19crtcn / name :op1 "CRTC"))
    :ARG1 (s19gg / 改-01
        :ARG1 (s19pl / 牌照 :possessor s19c)
        :source (s19sd / 电视
            :mod (s19sd1 / 地区性)
            :mod (s19sd2 / 收费))
        :goal (s19gd / 电视
            :mod (s19gd1 / 全国性)
            :mod (s19gd2 / 收费))
        :aspect process)
    :temporal (s19dd / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20pz / 批-01
        :ARG1 (s20sq / 申请)
        :temporal (s20dd / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20kk / 开始-01
        :ARG1 (s20bo / 播放-01
            :ARG0 (s20c / company
                :name (s20cn / name :op1 "城市" :op2 "电视"))
            :place (s20qg / 全国)
            :aspect performance)
        :temporal (s20ss / date-entity
            :year 2001
            :season (s20sea / 秋季))
        :mod (s20yi / 亦)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21qy / 迁至-01
        :ARG0 (s21t / 台 :mod (s21ge / 该))
        :companion (s21tv / company
            :name (s21tvn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s21zb / 总部
            :possessor s21t
            :mod (s21xg / country-region
                :name (s21xgn / name :op1 "加西"))
            :mod (s21wh / city
                :name (s21whn / name :op1 "温哥华")))
        :source (s21jz / 旧址
            :place (s21bl / road
                :name (s21bln / name :op1 "百老汇" :op2 "西街")
                :part-of (s21wc / city
                    :name (s21wcn / name :op1 "温哥华" :op2 "市"))))
        :ARG2 (s21sc / market
            :name (s21scn / name :op1 "列治文" :op2 "时代坊")
            :possessor (s21g / company
                :name (s21gn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :temporal (s21dd / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21cy / 采用-01
        :ARG0 s21t
        :ARG1 (s21yy / 用具
            :mod (s21sy / 摄影)
            :mod (s21zs / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22sh / 申请-01
        :ARG0 (s22c / company
            :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22cr / 创办-01
            :ARG0 s22c
            :ARG1 (s22pd / 频道
                :quant 1
                :unit (s22ui / 条)
                :mod (s22lw / 另)
                :mod (s22qq / 全国性)
                :mod (s22tv / 电视 :mod (s22sf / 收费)))
            :aspect process)
        :ARG2 (s22crtc / government-organization
            :name (s22crtcn / name :op1 "CRTC"))
        :mod (s22mn / 名义
            :name (s22mnn / name :op1 "Talentvision" :op2 "II"))
        :temporal (s22dd / date-entity :year 2008)
        :aspect performance)
    :op2 (s22bo / 播放-01
        :ARG0 s22pd
        :ARG1 (s22jm / 节目
            :medium (s22lg / language
                :name (s22lgn / name :op1 "普通话")))
        :mod (s22zy / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23pz / 批-01
        :ARG1 (s23sq / 申请)
        :mod (s23zc / 曾)
        :temporal (s23dd / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23kk / 启-01
        :ARG1 (s23bo / 播-01
            :ARG0 (s23t / 台 :mod (s23ge / 该))
            :aspect performance)
        :polarity -
        :mod (s23yz / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24app / 申请-01
        :ARG0 (s24g / company
            :name (s24gn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cr / 创办-01
            :ARG0 s24g
            :ARG1 (s24bp / broadcast-program
                :name (s24bpn / name :op1 "Talentvision" :op2 "II"))
            :aspect performance)
        :mod (s24sy / 遂)
        :mod (s24cx / 重新)
        :temporal (s24dd / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24pz / 批-01
        :ARG1 s24app
        :mod (s24zc / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24qz / 启-01
        :ARG0 s24g
        :ARG1 (s24bo / 播-01
            :ARG0 (s24xc / broadcast-program
                :name (s24xcn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
            :aspect performance)
        :mod (s24zl / 再)
        :mod (s24mm / 名义
            :name (s24mmn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25ch / 频道
            :mod (s25zh / 主)
            :possessor (s25c / company
                :name (s25cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25ds / 电视剧
            :quant 3
            :unit (s25tz / 套))
        :frequency (s25mt / 每天)
        :mod (s25zy / 重点)
        :temporal (s25xs / 现时)
        :aspect habitual)
    :op2 (s25bz / 购自-01
        :ARG0 s25ch
        :ARG1 s25ds
        :ARG2 (s25and / and
            :op1 (s25zc / country-region
                :name (s25zcn / name :op1 "中国" :op2 "大陆"))
            :op2 (s25tw / country-region
                :name (s25twn / name :op1 "台湾")))
        :mod (s25zy2 / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26p / 播放-01
        :ARG1 (s26d / 电视剧
            :mod (s26dd / 该)
            :quant 3
            :unit (s26wj / 文件))
        :mod (s26yi / 亦)
        :frequency (s26r / rate-entity-91
            :ARG1 2
            :ARG2 (s26tq / temporal-quantity
                :quant 1
                :unit (s26tt / 天)))
        :purpose (s26and / and
            :op1 (s26pe / 配合-01
                :ARG1 (s26cv / 覆盖-01
                    :ARG0 (s26sg / 讯号 :mod (s26dan / 单一))
                    :ARG1 (s26lb / 两岸 :mod (s26dx / 东西))
                    :aspect state)
                :aspect performance)
            :op2 (s26yh / 迎合-01
                :ARG1 (s26cl / 观众
                    :mod (s26tz / 时区
                        :ARG1-of (s26bt / 不同-01
                            :aspect state)))
                :aspect state))
        :aspect habitual))

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27yy / 有-03
        :ARG0 (s27c / company
            :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27zz / 节目
            :mod (s27zh / 电视)
            :ARG1-of (s27zb / 自制-01
                :ARG0 s27c))
        :purpose (s27mn / 满足-01
            :ARG1 (s27tk / 条款
                :mod (s27bd / 本地)
                :mod (s27zz2 / 制作)
                :ARG1-of (s27dx / 定下-01
                    :ARG0 (s27cr / government-organization
                        :name (s27crn / name :op1 "CRTC"))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :ARG2 (s27gr / 购入-01
        :ARG1 (s27tv / 节目 :mod (s27tv2 / 电视))
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG0 (s28c / company
            :name (s28cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s28pg / broadcast-program
            :name (s28pgn / name :op1 "晚间" :op2 "新闻")
            :mod (s28xw / 新闻)
            :ARG1-of (s28zb / 自制-01
                :ARG0 s28c))
        :frequency (s28fr / rate-entity-91
            :ARG2 (s28tm / date-entity
                :time (s28h / h19m30)))
        :temporal (s28xs / 现时)
        :aspect habitual)
    :op2 (s28ls / identity-91
        :ARG1 (s28cz / 长度
            :possessor (s28gc / 节目
                :mod (s28rz / 工作日)))
        :ARG2 (s28tq / temporal-quantity
            :quant 1
            :unit (s28xs2 / 小时))
        :aspect state)
    :op3 (s28ws / identity-91
        :ARG1 (s28cz2 / 长度
            :possessor (s28gc2 / 节目
                :mod (s28zm / 周末)))
        :ARG2 (s28tq2 / temporal-quantity
            :quant (s28ban / 半)
            :unit (s28xs3 / 小时))
        :aspect state)
    :op4 (s28hf / 回放-00
        :ARG0 s28c
        :ARG1 s28pg
        :temporal (s28an / and
            :op1 (s28dn / 当晚
                :op1 (s28td / date-entity :time (s28h2 / h23m30)))
            :op2 (s28sa / 星期六
                :op1 (s28tb / date-entity :time (s28h3 / h23m40)))
            :op3 (s28sb / 星期日
                :op1 (s28tc / date-entity :time (s28h4 / h23m50))))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29zz / 制作-01
        :ARG1 (s29pg / broadcast-program)
        :place (s29zs / 直播室
            :part-of (s29mk / market
                :name (s29mkn / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29dr / 担任-01
        :ARG0 (s29and / and
            :op1 (s29yr / individual-person
                :name (s29yrn / name :op1 "邱荣"))
            :op2 (s29ye / individual-person
                :name (s29yen / name :op1 "叶一滔"))
            :op3 (s29cs / individual-person
                :name (s29csn / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :manner (s29lt / 轮流)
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
                :op1 (s30zy / company
                    :name (s30zyn / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30tv / company
                    :name (s30tvn / name :op1 "TVBS"))))
        :instrument (s30jx / 技术 :mod (s30wx / 卫星))
        :aspect performance)
    :op2 (s30bc / 播出-01
        :ARG0 s30c
        :ARG1 s30xw
        :temporal (s30sh / 时间 :mod (s30xl / 下列))
        :aspect habitual)
    :op3 (s30zz / 自制-01
        :ARG0 s30c
        :ARG1 (s30jm / 节目
            :mod (s30zh / 种类 :mod (s30qt / 其它))
            :ARG0-of (s30bh / 包括-01
                :ARG1 (s30hr / and
                    :op1 (s30p1 / broadcast-program
                        :name (s30p1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30p2 / broadcast-program
                        :name (s30p2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30p3 / broadcast-program
                        :name (s30p3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30p4 / broadcast-program
                        :name (s30p4n / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30p5 / broadcast-program
                        :name (s30p5n / name :op1 "都市" :op2 "有约"))
                    :op6 (s30p6 / broadcast-program
                        :name (s30p6n / name :op1 "新" :op2 "枫采"))
                    :op7 (s30p7 / broadcast-program
                        :name (s30p7n / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30p8 / broadcast-program
                        :name (s30p8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情"))))
                :aspect state))
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31jh / 介乎-01
        :ARG0 (s31sd / 时段
            :mod (s31jm / 节目
                :medium (s31hy / language
                    :name (s31hyn / name :op1 "韩语")))
            :possessor (s31c / company
                :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31rg / range
            :op1 (s31t1 / date-entity :time (s31h1 / h10m00))
            :op2 (s31t2 / date-entity :time (s31h2b / h12m00)))
        :aspect state)
    :op2 (s31bf / 播放-01
        :ARG1 (s31vn / 节目
            :medium (s31vy / language
                :name (s31vyn / name :op1 "越南语")))
        :temporal (s31jz / 介乎-01
            :ARG0 (s31sv / 时段)
            :ARG1 (s31rg2 / range
                :op1 (s31t3 / date-entity :time (s31h3 / h01m30))
                :op2 (s31t4 / date-entity :time (s31h4 / h04m00)))
            :aspect state)
        :mod (s31zz / 则)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1b)
        (document-creation-time :overlap s1se)
        (document-creation-time :overlap s2i)
        (document-creation-time :overlap s2sh2)
        (document-creation-time :overlap s2sy)
        (document-creation-time :overlap s2id)
        (document-creation-time :overlap s3s)
        (document-creation-time :overlap s3i)
        (document-creation-time :overlap s3r)
        (document-creation-time :overlap s3b)
        (document-creation-time :overlap s3bb)
        (document-creation-time :before s3bp)
        (document-creation-time :before s3qi)
        (document-creation-time :before s3bb3)
        (document-creation-time :overlap s4d)
        (document-creation-time :overlap s4b)
        (document-creation-time :overlap s4set)
        (document-creation-time :overlap s5t)
        (document-creation-time :before s6d)
        (s6d :overlap s6g)
        (document-creation-time :before s6c)
        (document-creation-time :before s6g)
        (document-creation-time :before s6q)
        (document-creation-time :before s6bo)
        (document-creation-time :overlap s6ab)
        (document-creation-time :overlap s7x)
        (document-creation-time :overlap s7sv)
        (document-creation-time :overlap s7sd)
        (document-creation-time :before s8d)
        (s8d :overlap s8q)
        (document-creation-time :before s8x)
        (document-creation-time :overlap s8p)
        (document-creation-time :before s9d1)
        (s9d1 :overlap s9s)
        (document-creation-time :before s9d2)
        (s9d2 :overlap s9p)
        (document-creation-time :before s9y)
        (document-creation-time :overlap s9cz)
        (document-creation-time :overlap s9jc)
        (document-creation-time :overlap s10j)
        (document-creation-time :overlap s10h)
        (document-creation-time :before s10jr)
        (document-creation-time :before s10xz)
        (document-creation-time :before s10lu)
        (document-creation-time :overlap s10cr)
        (document-creation-time :overlap s10zc)
        (document-creation-time :overlap s10wei)
        (document-creation-time :before s11x)
        (document-creation-time :before s11zs)
        (document-creation-time :before s11sg)
        (document-creation-time :before s11gt)
        (document-creation-time :before s12pz)
        (document-creation-time :before s12jx)
        (document-creation-time :before s12gz1)
        (document-creation-time :before s12gz2)
        (document-creation-time :overlap s13j)
        (document-creation-time :overlap s13x)
        (document-creation-time :overlap s13g)
        (document-creation-time :overlap s13fw)
        (document-creation-time :before s13kz)
        (document-creation-time :before s13bo)
        (document-creation-time :overlap s13zz)
        (document-creation-time :before s14d)
        (s14d :overlap s14jh)
        (document-creation-time :before s14sh)
        (document-creation-time :before s15p)
        (document-creation-time :before s15zh)
        (document-creation-time :before s15jr)
        (document-creation-time :before s16gb)
        (document-creation-time :before s16ta)
        (document-creation-time :before s16bb)
        (document-creation-time :before s16wy)
        (document-creation-time :before s16fq)
        (document-creation-time :before s17gg)
        (document-creation-time :before s17zh)
        (document-creation-time :before s17zy2)
        (document-creation-time :before s17gb)
        (document-creation-time :before s17zz)
        (document-creation-time :before s18d)
        (document-creation-time :before s18tr)
        (document-creation-time :before s19sq)
        (document-creation-time :before s19gg)
        (document-creation-time :before s20pz)
        (document-creation-time :before s20kk)
        (document-creation-time :before s20bo)
        (document-creation-time :before s21qy)
        (document-creation-time :before s21cy)
        (document-creation-time :before s22sh)
        (document-creation-time :before s22cr)
        (document-creation-time :overlap s22bo)
        (document-creation-time :before s23pz)
        (document-creation-time :before s23kk)
        (document-creation-time :before s23bo)
        (document-creation-time :before s24app)
        (document-creation-time :before s24cr)
        (document-creation-time :before s24pz)
        (document-creation-time :before s24qz)
        (document-creation-time :before s24bo)
        (document-creation-time :overlap s25p)
        (document-creation-time :before s25bz)
        (document-creation-time :overlap s26p)
        (document-creation-time :overlap s26pe)
        (document-creation-time :overlap s26cv)
        (document-creation-time :overlap s26yh)
        (document-creation-time :overlap s27yy)
        (document-creation-time :before s27mn)
        (document-creation-time :before s27gr)
        (document-creation-time :overlap s28p)
        (document-creation-time :before s28hf)
        (document-creation-time :overlap s29zz)
        (document-creation-time :overlap s29dr)
        (document-creation-time :before s30yr)
        (document-creation-time :overlap s30bc)
        (document-creation-time :overlap s30zz)
        (document-creation-time :overlap s30bh)
        (document-creation-time :overlap s31jh)
        (document-creation-time :overlap s31bf)
        (document-creation-time :overlap s31jz))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1b)
        (author :full-affirmative s1se)
        (author :full-affirmative s2i)
        (author :full-affirmative s2sh2)
        (author :full-affirmative s2sy)
        (author :full-affirmative s2id)
        (author :full-affirmative s3s)
        (author :full-affirmative s3i)
        (author :neutral-affirmative s3r)
        (author :full-affirmative s3b)
        (author :full-affirmative s3bb)
        (author :full-affirmative s3bp)
        (author :full-affirmative s3qi)
        (author :full-affirmative s3bb3)
        (author :full-affirmative s4d)
        (author :full-affirmative s4b)
        (author :full-negative s4set)
        (author :neutral-affirmative s5t)
        (author :full-affirmative s6c)
        (author :full-affirmative s6g)
        (author :full-affirmative s6f)
        (author :full-affirmative s6ab)
        (author :full-affirmative s6q)
        (author :full-affirmative s6bo)
        (author :full-affirmative s7x)
        (author :full-affirmative s7sv)
        (author :full-affirmative s7sd)
        (author :full-negative s8x)
        (author :full-affirmative s8p)
        (author :full-affirmative s8q)
        (author :full-affirmative s9s)
        (author :full-affirmative s9p)
        (author :full-affirmative s9y)
        (author :full-affirmative s9cz)
        (author :full-affirmative s9jc)
        (author :full-affirmative s10j)
        (author :full-affirmative s10jr)
        (author :full-affirmative s10xz)
        (author :full-negative s10lu)
        (author :full-affirmative s10cr)
        (author :partial-negative s10zc)
        (author :full-affirmative s10wei)
        (author :full-affirmative s11x)
        (author :full-affirmative s11zs)
        (author :full-affirmative s11sg)
        (author :full-affirmative s11gt)
        (author :full-affirmative s12pz)
        (author :full-affirmative s12jx)
        (author :full-affirmative s12gz1)
        (author :full-affirmative s12gz2)
        (author :full-affirmative s13j)
        (author :full-affirmative s13x)
        (author :full-affirmative s13g)
        (author :full-affirmative s13fw)
        (author :full-affirmative s13kz)
        (author :full-affirmative s13bo)
        (author :full-affirmative s13zz)
        (author :full-affirmative s14jh)
        (author :full-affirmative s14sh)
        (author :full-affirmative s14fz)
        (author :full-affirmative s15p)
        (author :full-affirmative s15zh)
        (author :full-affirmative s15jr)
        (author :full-affirmative s16gb)
        (author :full-affirmative s16ta)
        (author :full-affirmative s16bb)
        (author :full-affirmative s16wy)
        (author :full-negative s16fq)
        (author :full-affirmative s17gg)
        (author :full-affirmative s17gx)
        (author :full-affirmative s17zh)
        (author :full-affirmative s17zy2)
        (author :full-affirmative s17gb)
        (author :full-affirmative s17bf)
        (author :full-affirmative s17zz)
        (author :full-affirmative s18d)
        (author :full-affirmative s18tr)
        (author :full-affirmative s19sq)
        (author :full-affirmative s19gg)
        (author :full-affirmative s20pz)
        (author :full-affirmative s20kk)
        (author :full-affirmative s20bo)
        (author :full-affirmative s21qy)
        (author :full-affirmative s21cy)
        (author :full-affirmative s22sh)
        (author :full-affirmative s22cr)
        (author :full-affirmative s22bo)
        (author :full-negative s23kk)
        (author :full-affirmative s23pz)
        (author :full-affirmative s23bo)
        (author :full-affirmative s24app)
        (author :full-affirmative s24cr)
        (author :full-affirmative s24pz)
        (author :full-affirmative s24qz)
        (author :full-affirmative s24bo)
        (author :full-affirmative s25p)
        (author :full-affirmative s25bz)
        (author :full-affirmative s26p)
        (author :full-affirmative s26pe)
        (author :full-affirmative s26cv)
        (author :full-affirmative s26yh)
        (author :full-affirmative s27yy)
        (author :full-affirmative s27mn)
        (author :full-affirmative s27gr)
        (author :full-affirmative s28p)
        (author :full-affirmative s28hf)
        (author :full-affirmative s29zz)
        (author :full-affirmative s29dr)
        (author :full-affirmative s30yr)
        (author :full-affirmative s30bc)
        (author :full-affirmative s30zz)
        (author :full-affirmative s30bh)
        (author :full-affirmative s31jh)
        (author :full-affirmative s31bf)
        (author :full-affirmative s31jz))
    :coref ((s1co :same-entity s2t)
        (s1co :same-entity s3t)
        (s1co :same-entity s4c)
        (s1co :same-entity s5c)
        (s1co :same-entity s6t)
        (s1co :same-entity s8t)
        (s1co :same-entity s12cs)
        (s1co :same-entity s13c)
        (s1co :same-entity s14c)
        (s1co :same-entity s15th)
        (s1co :same-entity s16cc2)
        (s1co :same-entity s17c)
        (s1co :same-entity s19c)
        (s1co :same-entity s20c)
        (s1co :same-entity s21t)
        (s1co :same-entity s22c)
        (s1co :same-entity s23t)
        (s1co :same-entity s25c)
        (s1co :same-entity s27c)
        (s1co :same-entity s28c)
        (s1co :same-entity s30c)
        (s1co :same-entity s31c)
        (s2g :same-entity s11g)
        (s2g :same-entity s14g)
        (s2g :same-entity s16g)
        (s2g :same-entity s21g)
        (s2g :same-entity s24g)
        (s5w :same-entity s7w)
        (s5w :same-entity s9w)
        (s5w :same-entity s10wq)
        (s4ca :same-entity s12xs)
        (s4ca :same-entity s14tv)
        (s4ca :same-entity s18c)
        (s4ca :same-entity s21tv)
        (s6crtc :same-entity s9c)
        (s6crtc :same-entity s12crtc)
        (s6crtc :same-entity s19crtc)
        (s6crtc :same-entity s22crtc)
        (s6crtc :same-entity s27crtc)
        (s9dj :same-entity s10dj)
        (s9ab :same-entity s10zw2)
        (s9ab :same-entity s11zw)
        (s9ab :same-entity s12zw)
        (s11gc :same-entity s12gt)
        (s14lz :same-entity s15lz)
        (s14jh :same-event s16jh)
        (s19sq :same-event s20sq)
        (s22sh :same-event s23sq)
        (s3h :same-entity s24xc)
        (s28pg :same-entity s29pg)
        (s11sg :subset-of s12jy)
        (s11gt :subset-of s12jy)))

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
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视台 :unit 间; 间; 广播-01 :ARG0 company; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目 ... (1 more)
  you have, the gold does not: 电视台 :unit None; None; 电视台 :mod None; None; 广播-01 :ARG0 电视台; 时段 :quant 大部分; 设-01 :ARG0 电视台; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台 :mod 该; 该; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city; 设-01 :aspect performance
  you have, the gold does not: have-org-role-92 :ARG2 股东; have-org-role-92; have-org-role-92 :ARG1 台; 台 :mod None; None; 公司 :mod None; None; company :part 公司; identity-91 :aspect state; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 分部 ... (2 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and; and :op1 设有-01; 台 :mod 该; 该; 频道 :unit 条; 条; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 and; and; and :op1 频道; 频道 :mod 主; 主; identity-91 :ARG1 频道 ... (47 more)
  you have, the gold does not: s3and; s3and :op1 设有-01; 台 :mod None; None; 频道 :unit None; None; s3and :op2 s3identity-91; s3identity-91; s3identity-91 :mod None; None; s3identity-91 :ARG1 频道; s3identity-91 :ARG2 None; None; None :op1 频道 ... (46 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; 频道 :mod 主; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; 频道 :unit 条; 条; 播放-01 :ARG0 频道; 讯号 :mod 同一; 同一; 设-01 :ARG0 频道 ... (6 more)
  you have, the gold does not: 频道 :mod None; None; company :mod None; None; 频道 :unit None; None; company :part 频道; 播放-01 :ARG1 频道; 讯号 :mod None; None; 播放-01 :manner 各自; 各自; 设-01 :ARG0 company; and :op1 None ... (4 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 台 :mod 该; 该; 牌照 :mod 电视; 电视; 电视 :mod 收费; 收费; 牌照 :mod 地区性; 地区性; 发放-01 :ARG0 government-organization; government-organization; government-organization :name name; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization ... (9 more)
  you have, the gold does not: 台 :mod None; None; 牌照 :mod None; None; 牌照 :mod None; None; None :mod None; None; 发放-01 :ARG0 s6government-organization; s6government-organization; s6government-organization :name name; None :ARG1 s6government-organization; None; None :ARG2 None ... (9 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and; and :op1 限于-01; 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; and :op2 服务-01; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言 ... (10 more)
  you have, the gold does not: s7and; s7and :op1 限于-01; 限于-01 :ARG0 范围; 范围; 范围 :mod None; None; 范围 :possessor company; s7and :op2 服务-01; 社群 :mod None; None; None :mod None; None; 服务-01 :medium None; None ... (6 more)
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :aspect process; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户; 来自-01 :aspect state; 限制 :mod 此; 此
  you have, the gold does not: 台 :mod None; None; 播放-01 :aspect habitual; and :op2 收入; 收入 :source 收费-00; 收费-00; 收费-00 :ARG1 户; 户; 户 :mod None; None; 限制 :mod None; None
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 申请-01 :ARG0 company; company; company :name name; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; 牌照 :mod 全国性; 全国性; 予-01 :ARG0 当局; 牌照 :mod 此 ... (23 more)
  you have, the gold does not: 申请-01 :ARG0 s9company; s9company; s9company :name name; 牌照 :mod None; None; 牌照 :mod None; None; None :mod None; None; None :medium None; None; None :name name; 牌照 :mod None; None ... (19 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; 加入-02 :aspect performance; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company ... (45 more)
  you have, the gold does not: 见-01 :ARG1 处于-00; 处于-00; 处于-00 :ARG0 广播业; 广播业; 广播业 :mod None; None; None :medium None; None; None :name name; None :name name; 广播业 :place country; country; country :name name; 广播业 :temporal 当年 ... (44 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔; 商人 :place city; and :op2 company; 宣布-01 :ARG1 and; and ... (4 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; individual-person :mod None; None; individual-person :mod None; None; individual-person :place city; 宣布-01 :companion company; 宣布-01 :ARG1 斥资-01; 收购-01 :ARG0 company; monetary-quantity :unit None; None; 宣布-01 :temporal date-entity; date-entity ... (5 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and; and :op1 批准-01; 交易 :unit 项; 项; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; and :op2 改组-01; 改组-01 :ARG0 台; 改组-01 :temporal 随后; 改组-01 :mod 亦 ... (25 more)
  you have, the gold does not: s12and; s12and :op1 批准-01; 交易 :unit None; None; 批准-01 :temporal None; None; None :op1 date-entity; None :op2 date-entity; s12and :op2 进行-01; 进行-01; 进行-01 :ARG0 台; 进行-01 :ARG1 改组-01; 改组-01 :ARG1 台; 进行-01 :mod None ... (22 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and; and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; and :op2 identity-91 ... (22 more)
  you have, the gold does not: but-91 :ARG1 None; None; None :op1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 广播-01; 广播-01 :place 内; 内; 内 :op1 province; 限于-01 :temporal 后; 限于-01 :aspect state; None :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :medium None ... (14 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :purpose 发展-05; 发展-05 :ARG0 company; 发展-05 :aspect process
  you have, the gold does not: 售-01 :purpose 发展-05
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 有线; 转型-01 :end-state 频道; 频道 :mod 广播; 广播; 广播 :mod 地面; 地面 ... (8 more)
  you have, the gold does not: name :op2 "通讯"; name :op3 "集团"; and :op1 转型-03; 转型-03; 转型-03 :ARG1 thing; 转型-03 :ARG2 频道; 频道 :mod None; None; 频道 :mod None; None; 转型-03 :ARG3 台; 台; 台 :mod None; None ... (8 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; and :op2 表示-01; 放弃-01 :aspect process; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG1 改变-01; but-91 :ARG2 None; None; None :ARG1 告吹-00; 告吹-00 :ARG1 计划; 告吹-00 :aspect performance; None :ARG2 表示-01; 放弃-01 :polarity -; 放弃-01 :aspect performance; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91 :ARG1 and; and; and :op1 改革-01; 改革-01 :mod 再度; 再度; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :unit 个; 个; 频道 :mod 全; 全 ... (66 more)
  you have, the gold does not: have-reason-91 :ARG1 s17and; s17and; s17and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革-01; 进行-01 :mod None; None; 进行-01 :aspect performance; s17and :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 频道 :unit None ... (56 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 电视; 电视; 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; language; language :name name; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分 ... (8 more)
  you have, the gold does not: 市场 :mod None; None; 市场 :possessor 移民; 移民 :mod None; None; None :name name; None :name name; 移民 :mod None; None; None :name name; and :op2 掉-01; 掉-01; 掉-01 :ARG1 节目; 节目 :quant 小部分 ... (10 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 全国性; 电视 :mod 收费; 收费; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; 地区性 ... (4 more)
  you have, the gold does not: 申请-01 :ARG1 改变-01; 改变-01; 改变-01 :ARG1 牌照; 改变-01 :source 电视; 电视 :mod None; None; 电视 :mod None; None; 改变-01 :goal 电视; 电视 :mod None; None; 电视 :mod None; 改变-01 :aspect process
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 开始-01 :ARG0 company; 开始-01 :mod 亦; 亦; date-entity :season 秋季; 秋季
  you have, the gold does not: 开始-01 :mod None; None; date-entity :season None; None
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city; city :name name; city :place country-region; country-region; country-region :name name; 总部 :possessor 该台; 该台; name :op3 "商场"; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同 ... (11 more)
  you have, the gold does not: 迁至-01 :ARG0 台; 台; 台 :mod None; None; 总部 :possessor 台; 总部 :mod None; None; None :name name; 总部 :mod None; None; None :name name; building :mod None; None; None :ARG0 building ... (14 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 全国性; 全国性; 频道 :mod 另一条; 另一条; 节目 :medium language; language; language :name name; 播放-01 :mod 主要; 主要; name :op1 talentvision-ii ... (1 more)
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit None; None; 频道 :mod None; None; 频道 :mod None; None; 频道 :mod None; None; None :mod None; None ... (8 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :mod 曾; 曾; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :mod 一直; 一直
  you have, the gold does not: 批-01 :mod None; None; 启-01 :ARG0 台; 台; 台 :mod None; None; 启-01 :mod None; None
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 申请-01 :mod 重新; 重新; 申请-01 :mod 遂; 遂; 批-01 :mod 再次; 再次; 播-01 :aspect habitual; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 申请-01 :mod None; None; 申请-01 :mod None; None; 批-01 :ARG1 申请-01; 批-01 :mod None; None; 启-01 :mod None; None; 启-01 :mod None; None; None :name name; name :op1 "城市"; name :op2 "2" ... (2 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 频道 :mod 主; 主; 电视剧 :unit 套; 套; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; and; and :op1 country-region; country-region; country-region :name name; and :op2 country-region; country-region; country-region :name name ... (7 more)
  you have, the gold does not: s25and; s25and :op1 播放-01; 频道 :mod None; None; 电视剧 :unit None; None; 播放-01 :mod None; None; 播放-01 :frequency None; None; s25and :op2 购-01; 购-01; 购-01 :ARG1 电视剧; 购-01 :ARG2 None ... (9 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台 ... (20 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod None; None; 电视剧 :unit None; None; 播放-01 :mod None; None; 播放-01 :frequency None; None; None :ARG1 2; None :ARG2 None; None; None :quant 1; None :unit None ... (17 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01 ... (13 more)
  you have, the gold does not: subtract-91 :ARG1 有-03; 有-03; 有-03 :ARG0 company; 有-03 :ARG1 节目; 节目 :mod None; None; 节目 :mod None; None; 有-03 :purpose 满足-01; 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod None; None; 条款 :mod None ... (13 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: and; and :op1 播放-01; 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91 ... (39 more)
  you have, the gold does not: s28and; s28and :op1 播放-01; 播放-01 :ARG0 company; 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod None; None; broadcast-program :mod None; None; 播放-01 :frequency None; None; None :ARG2 None; None ... (34 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: and; and :op1 制作-01; 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; and :op2 担任-01; 担任-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name ... (7 more)
  you have, the gold does not: s29and; s29and :op1 制作-01; 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual; s29and :op2 担任-01; 担任-01 :ARG0 None; None; None :op1 None; None; None :name name; None :name name; None :name name; None :op2 None ... (1 more)
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: and; and :op1 引入-01; 引入-01 :ARG0 company; company; company :name name; 引入-01 :ARG1 and; and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; company; company :name name; name :op1 "中央" ... (98 more)
  you have, the gold does not: s30and; s30and :op1 引入-01; 引入-01 :ARG0 s30company; s30company; s30company :name name; 引入-01 :ARG1 节目; 节目 :mod None; None; 节目 :source None; None; None :op1 None; None; None :name name; name :op2 "中央" ... (72 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目; 节目 :medium language; language; language :name name; 节目 :possessor company; range :op1 date-entity; date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity; date-entity :time h12m00; h12m00 ... (16 more)
  you have, the gold does not: 时段 :mod None; None; None :medium None; None; None :name name; None :name name; 时段 :possessor company; range :op1 None; None; None :time None; None; None :time None; None; None :time None ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)) ... (205 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (电视台(s1) :same-entity 台(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap s3identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :before 启-01(s3)); (author :full-affirmative s3identity-91(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (document-creation-time :before 获-01(s6)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 启-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (document-creation-time :overlap 服务-01(s7)); (document-creation-time :overlap 设-01(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 取消-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (document-creation-time :before 批-01(s9)); (document-creation-time :before date-entity(s9)); (申请-01(s9) :before 创办-01(s9)) ... (136 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设-01 :aspect performance
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; province :part local-region; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city ... (2 more)
  you have, the gold does not: 股东 :possessor 台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; 总部 :possessor company; province :part city; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; province :part city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 频道; and :op2 broadcast-program; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; or :op2 电视; or :op3 电视; and :op3 播放-01; 播放-01 :ARG1 broadcast-program; 播-01 :aspect habitual; 播放-01 :medium 系统; 系统 :possessor 公司 ... (3 more)
  you have, the gold does not: and :op2 identity-91; identity-91 :ARG2 broadcast-program; and :op3 接收-01; 接收-01 :medium and; and :op1 电视; and :op2 电视; and :op3 电视; and :op4 播放-01; 播放-01 :ARG0 broadcast-program; 播放-01 :place 系统; 系统 :possessor company; company; company :name name; name :op2 "公司" ... (2 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: and; and :op1 不同-01; 不同-01 :ARG0 and; and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; and :op2 播放-01 ... (6 more)
  you have, the gold does not: s4and; s4and :op1 不同-01; 不同-01 :ARG0 None; None; None :op1 频道; 频道 :possessor company; None :op2 频道; 频道 :possessor company; s4and :op2 播放-01; 播放-01 :manner 各自; 各自; s4and :op3 设-01; 设-01 :ARG1 s4and; s4and ... (2 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company
  you have, the gold does not: 历史 :possessor company
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: identity-91 :ARG2 organization; organization; organization :name name; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: identity-91 :ARG2 government-organization; government-organization; government-organization :name name; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; name :op1 "甘比街"; road :place city; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 社群 :mod 族裔; 服务-01 :medium and; and :mod 等; 总部 :possessor company; name :op1 "市甘比街"; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 来自-01 :aspect state
  you have, the gold does not: 播放-01 :aspect habitual; and :op2 收入; 收入 :source 收费; 收费; 收费 :mod 定义户; 收入 :aspect state
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province ... (10 more)
  you have, the gold does not: 电视 :mod 中文; 电视 :mod 收费; 收费; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 company; company; company :name name; name :op2 "电视" ... (1 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; language; language :name name; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :range 内; 限制-02 :aspect state; have-reason-91 :ARG2 and; have-reason-91; have-reason-91 :ARG1 维持-01; 维持-01 :ARG1 company; 维持-01 :ARG2 地位; 电视台 :medium language ... (30 more)
  you have, the gold does not: and :op1 处于-01; 处于-01 :ARG1 业; 业; 业 :mod country; country; country :name name; 业 :mod 电视; 电视 :mod 中文; 中文; 业 :mod 广播; 广播; 处于-01 :ARG2 阶段; 阶段 :mod 起步; 起步 ... (26 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人 :place city; city; city :name name; name :op1 "温哥华"; and :op2 company; 宣布-01 :ARG1 and; and ... (3 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; individual-person :mod 商人; 商人 :mod 温哥华; 温哥华; company :companion company; 宣布-01 :ARG1 斥资-01; 斥资-01 :ARG0 company; 收购-01 :ARG0 company; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; monetary-quantity :unit 元 ... (2 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op2 改组-01; 改组-01 :ARG0 台; 改组-01 :temporal 随后; 改组-01 :mod 亦; 牌照 :mod 电视; 电视; 属-02 :aspect state; 改组-01 :end-state company; 牌照 :mod 电视; 电视; 属-02 :aspect state; 改组-01 :end-state company
  you have, the gold does not: and :op2 进行-01; 进行-01; 进行-01 :ARG1 改组-01; 改组-01 :ARG1 台; 进行-01 :mod 亦; 进行-01 :temporal 随后; 进行-01 :aspect performance; 改组-01 :ARG2 company; 改组-01 :ARG2 company; 改组-01 :mod 则; 则
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :temporal 后; 后; 后 :op1 改组-01; 改组-01; 改组-01 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 语言 ... (12 more)
  you have, the gold does not: but-91 :ARG1 and; 继续-01 :ARG1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 广播-01; 广播-01 :place 以内; 限于-01 :aspect state; and :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :medium and; 服务-01 :mod 主要; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地 ... (3 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :purpose 发展-05; 发展-05 :aspect process
  you have, the gold does not: and; and :op1 计划-01; name :op3 "集团"; 售-01 :purpose 发展-05; name :op2 "时代"; 发展-05 :aspect activity
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 转型-01 :end-state 频道; 广播 :mod 地面; 转型-01 :aspect process; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言 ... (2 more)
  you have, the gold does not: and :op1 转型-03; 转型-03; 转型-03 :ARG1 thing; 转型-03 :ARG2 频道; 频道 :mod 地面; 转型-03 :ARG3 台; 台; 台 :mod 电视; 电视 :mod 有线; 转型-03 :aspect process; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :medium 语言; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; and :op2 表示-01; 无意-01 :ARG0 company; 放弃-01 :aspect process; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG1 改变-01; but-91 :ARG2 have-reason-91; 告吹-00 :ARG1 计划; 告吹-00 :aspect performance; have-reason-91 :ARG2 表示-01; 放弃-01 :aspect performance; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01 :ARG1 company; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :quant 1; 频道 :unit 个; 个; 转型-01 :aspect performance; name :op1 "香港"; 讲-01 :aspect state; 转移-01 :ARG3 and ... (26 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG1 改革-01; 改革-01 :ARG0 company; 进行-01 :aspect performance; and :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 转型-03 :temporal date-entity; 转型-03 :aspect performance; 转移-01 :ARG3 移民; 讲-01 :ARG0 移民; 移民 :mod 香港 ... (12 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; language; language :name name; name; name :op1 "粤语"; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; name ... (16 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; 移民 :mod 粤语; 粤语; and :op2 转移-01; 转移-01; 转移-01 :ARG1 节目; name :op1 "亚洲"; name :op2 "电视"; 转移-01 :goal company; 转移-01 :mod 亦; 转移-01 :aspect performance
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 申请-01 :ARG1 改-01; 改-01; 改-01 :ARG1 牌照; 改-01 :source 电视; 电视 :mod 地区性; 改-01 :goal 电视; 电视 :mod 全国性; 改-01 :aspect process
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 开始-01 :ARG0 company; 播放-01 :aspect habitual
  you have, the gold does not: 播放-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; name :op3 "商场"; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同 ... (2 more)
  you have, the gold does not: 迁至-01 :ARG0 台; 台; 台 :mod 该; 该; 总部 :possessor 台; 总部 :mod country-region; 总部 :mod city; city :part road; 迁至-01 :ARG2 market; market; market :name name; market :possessor company; 采用-01 :ARG0 台; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 另一条; 另一条; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; name :op1 "Talentvision"; name :op2 "II"; and :op2 播放-01
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 启-01 :ARG0 该台; 该台; 播-01 :aspect process
  you have, the gold does not: 播-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :aspect performance
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :aspect process; 播-01 :aspect habitual; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 创办-01 :aspect performance; 批-01 :ARG1 申请-01; 启-01 :ARG0 company; 播-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 播-01 :aspect performance; 启-01 :mod 再; 再; name ... (4 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  you have, the gold does not: and :op1 播放-01; and :op2 购自-01; 购自-01 :ARG0 频道; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西 ... (7 more)
  you have, the gold does not: and :op1 播放-01; 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 讯号; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西 ... (7 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 自制-01 :mod 亦; 亦; 自制-01 :aspect performance; 购入-01 :place 海外
  you have, the gold does not: subtract-91 :ARG1 有-03; 有-03; 有-03 :ARG0 company; 有-03 :ARG1 节目; 有-03 :purpose 满足-01; 满足-01 :ARG1 条款; 条款 :mod 本地; 条款 :mod 制作; 制作; 有-03 :aspect state; 购入-01 :source 海外
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 自制-01 :ARG1 节目; 自制-01 :aspect performance; 节目 :duration 长度; identity-91 :temporal 工作日; identity-91; temporal-quantity :quant 0.5; identity-91 :temporal 周末; 回放-00 :ARG1 show ... (5 more)
  you have, the gold does not: 播放-01 :ARG0 company; 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 新闻; 自制-01 :ARG1 broadcast-program; 长度 :possessor 节目; 节目 :mod 工作日; 长度; 长度 :possessor 节目; 节目 :mod 周末; temporal-quantity :quant 半; 半; 回放-00 :ARG0 company ... (8 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :ARG1 节目; 节目; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :ARG1 broadcast-program; broadcast-program; 制作-01 :place 直播室; market :part 直播室; market; market :name name; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; company :place country-region; country-region ... (50 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; and :op2 播出-01; 播出-01; 播出-01 :ARG0 company; 播出-01 :ARG1 节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列 ... (26 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; and :op2 介乎-01; 介乎-01 :ARG0 节目; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 时段 :possessor company; and :op2 播放-01; 播放-01 :temporal 介乎-01; 介乎-01 :ARG0 时段; 时段; 介乎-01 :aspect state; 播放-01 :mod 则; 则
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (台(s2) :same-entity 台(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (company(s4) :same-entity company(s5)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)) ... (211 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 设有-01(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :before 播放-01(s3)); (document-creation-time :before 启-01(s3)); (document-creation-time :before 播-01(s3)); (company(s1) :same-entity 台(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (company(s1) :same-entity company(s4)); (company(s1) :same-entity company(s5)); (document-creation-time :before date-entity(s6)); (document-creation-time :before 获-01(s6)); (document-creation-time :before 启-01(s6)); (document-creation-time :before 播-01(s6)); (document-creation-time :overlap identity-91(s6)); (author :full-affirmative identity-91(s6)); (author :full-affirmative 启-01(s6)); (company(s1) :same-entity 台(s6)) ... (150 more)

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
