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
  - A single token stays one concept (贞孝节烈, 营养不良, 数码制式, 定义户, 电视节目).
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
- 要求 X 做 Y → 要求-01 :ARG0 asker :ARG1 (the requested action, with X as its ARG0). 授权 发行 X → (授权-01 :ARG0 authorizer :ARG1 (发行-01 :ARG1 X)). Do not use 要求-02 or 授权-02.
- Keep light verbs as written (发动-01, 进行-01, 遭到-01). Action nouns with a participant or as a cause are predicates: 军政府 的 袭击 → (袭击-01 :ARG0 军政府), 政变 → 政变-01, 进攻 → 进攻-01, 巴士 服务 → 服务-01. Never use :possessor for the agent. Only bare documents and messages stay nouns (通知, 申请 as "the application", 观测).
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
  - Cause and reason: 因此, 有见于, 因为, 由于, 令, 致使 and 导致 → (have-reason-91 :ARG1 the result :ARG2 the reason) or have-cause-91. With 有见于 X, Y, the whole sentence is have-reason-91: do not write 有见于-00.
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
- 缅军 and named armed groups (钦兰 国防军, 缅甸 国防军, 三兄弟 联盟, 若开 军部队) → military, with the head noun in the name. 以色列 国防军 → armed-organization tied to country. 哈马斯 → armed-organization. Named operations and wars → war, keeping the head noun: 1027 行动 → (war :name (name :op1 "1027" :op2 "行动")), 缅甸 内战 → (war :name (name :op1 "缅甸" :op2 "内战")). 联合国 and its agencies → international-organization. 民族 团结 政府 → (government-organization :name (name :op1 "民族" :op2 "团结" :op3 "政府")). 黑雨 and 台风 → natural-disaster. Nationality adjectives → nationality.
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
- HARD RULE, broken again in BOTH documents: EVERY node is `(variable / concept)`, including the root `and`, every abstract roleset and every clock time. Last runs wrote a bare root `(and :op1 ...` in 14 sentences of one document, and also `:time (h23m00)`, `:unit (场)`, `:ARG2 (and ...`, `:ARG1-of (identity-91 ...` and `(have-org-role-91 ...` without variables. Write `(s5a / and ...)`, `:time (s7t / h23m00)`, `:unit (s1u / 场)`. Before you finish each graph, check that every `(` is followed by a variable and ` / `, and that the parentheses balance.
- Possession and existence: 拥有 / 有 meaning 'own' → (have-91 :ARG1 possessor :ARG2 possessum). Existential 有 (在 X 有 Y, 有 纪录) → (exist-91 :ARG1 X :ARG2 Y). X 有 N 人 需要 Z → (需要-01 :ARG0 people :ARG1 Z :place X), with no 有 node. Do not write 拥有-01 or 有-03 for these.

## Edits so far (most recent last)

- applied add: gold sentence 5 of doc 1; the annotator wrote the purpose straight on the noun
- applied modify: runs over-split compounds or wrote -00; gold keeps the whole word with -01
- applied modify: gold in docs 5-7 drops the deontic auxiliaries; the runs kept them as :mod nodes
- applied modify: both runs turned 5.6 万元 into 56000
- applied add: run 2 wrapped three clauses in 有-03; gold uses :quant 有
- applied add: gold attaches 随着 temporally and 面对 as a condition; the runs used cause, topic or and
- applied add: the runs left the magnitude as a bare noun and dropped 地震 from the name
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
            :mod (s1x / 袭击-01
                :ARG1 (s1c / 车队
                    :possessor (s1o / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :place (s1g / 地带
                    :mod (s1l / local-region
                        :name (s1ln / name :op1 "加沙")))
                :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1w / 晚))
                :aspect performance))
        :ARG2 (s1e / 事件
            :mod (s1k / 空袭-01
                :ARG0 (s1m / armed-organization
                    :name (s1mn / name :op1 "以色列" :op2 "国防军"))
                :ARG1 s1c
                :instrument (s1u / 无人机)
                :manner (s1co / 连续)
                :frequency 3
                :unit (s1ci / 次)
                :aspect performance))
        :aspect state)
    :op2 (s1pv / 提供-01
        :ARG0 s1c
        :ARG1 (s1h / 援助
            :mod (s1q / 粮食
                :mod (s1hu / 人道)))
        :temporal (s1dd / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2mg / 名)
            :mod (s2r / 人道)
            :part-of (s2c / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2k / 袭击-01
        :mod (s2z / 场
            :mod (s2zh / 这))
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3x / 行动
                :possessor s3o
                :mod (s3y / 援助
                    :mod (s3yr / 人道))
                :place (s3g / 地带
                    :mod (s3l / local-region
                        :name (s3ln / name :op1 "加沙"))))
            :aspect performance)
        :temporal (s3f / 后
            :op1 (s3fa / 发生-01
                :ARG0 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3o
        :ARG1 (s3j / 饶恕-01
            :ARG1 (s3bd / and
                :op1 (s3gz / 作为-01
                    :ARG1 (s3lp / 粮食)
                    :ARG2 (s3wp / 武器
                        :mod (s3zz / 战争))
                    :aspect performance)
                :op2 (s3at / 袭击-01
                    :ARG1 (s3ha / 援助者
                        :mod (s3rd / 人道))
                    :aspect performance))
            :polarity -
            :aspect state)
        :aspect performance)
    :op3 (s3k / 表示-01
        :ARG0 (s3lead / 领袖
            :mod (s3gc / 各国
                :mod (s3wd / 世界)))
        :ARG1 (s3z / 震惊-01
            :ARG1 s3lead
            :aspect state)
        :aspect performance)
    :op4 (s3c / 谴责-01
        :ARG0 s3lead
        :ARG1 (s3ev / 事件
            :mod (s3kv / 空袭-01
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country
                :name (s4in / name :op1 "以色列"))
            :ARG1 (s4re / 责任)
            :mod (s4ls / 立刻)
            :aspect performance)
        :op2 (s4dao / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 (s4f / 方
            :mod s4i)
        :ARG1 (s4ac / 意外
            :mod (s4bu / 不幸)
            :ARG1-of (s4cz / 导致-01
                :ARG0 (s4y / 以为-01
                    :ARG0 s4f
                    :ARG1 (s4mix / 混入-01
                        :ARG0 (s4m / 成员
                            :mod (s4wz / 武装)
                            :part-of (s4hm / armed-organization
                                :name (s4hmn / name :op1 "哈马斯")))
                        :ARG1 (s4cd / 车队)
                        :aspect performance)
                    :mod (s4wu / 误)
                    :aspect performance)
                :aspect performance)))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5o / event
            :name (s5on / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5y / 予以-01
        :ARG0 (s5is / 方
            :mod (s5ic / country
                :name (s5in / name :op1 "以色列")))
        :ARG1 (s5fc / 反击-01
            :ARG0 s5is
            :ARG1 s5f
            :mod (s5sj / 随即)
            :aspect performance)
        :aspect performance)
    :op3 (s5w / 宣战-01
        :ARG0 s5is
        :ARG1 s5h
        :aspect performance)
    :op4 (s5bf / 爆发-01
        :ARG1 (s5wa / war
            :name (s5wn / name :op1 "以色列" :op2 "哈马斯" :op3 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6h / have-reason-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6d / 地带
            :mod (s6g / local-region
                :name (s6gn / name :op1 "加沙")))
        :ARG1 (s6f / 饥荒
            :mod (s6rw / 人为)
            :mod (s6dd / 大))
        :mod (s6zh / 正)
        :aspect state)
    :ARG2 (s6j / 进行-01
        :ARG0 (s6i / country
            :name (s6in / name :op1 "以色列"))
        :ARG1 (s6k / 封锁-01
            :ARG0 s6i
            :ARG1 s6d
            :aspect performance)
        :aspect performance)
    :temporal (s6t / 此后)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7w / 人员
        :quant 173
        :unit (s7mg / 名)
        :mod (s7gz / 工作)
        :part-of (s7o / international-organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7j / 简称-01
                :ARG2 (s7un / organization
                    :name (s7unn / name :op1 "UNRWA"))))
        :ARG0-of (s7p / 提供-01
            :ARG1 (s7h / 援助
                :mod (s7rh / 人道主义))
            :ARG2 (s7cp / 平民
                :mod (s7pl / local-region
                    :name (s7pln / name :op1 "加沙")))
            :aspect performance))
    :place (s7xa / 行动)
    :temporal (s7tc / 截至
        :op1 (s7dt / date-entity :year 2024 :month 4 :day 2))
    :mod (s7yy / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / and
    :op1 (s8a / 通过-01
        :ARG0 (s8j / 法官
            :mod (s8yc / 一致)
            :part-of (s8o / international-organization
                :name (s8on / name :op1 "联合国" :op2 "国际" :op3 "法院")))
        :ARG1 (s8rul / 裁决
            :mod (s8lp / 临时))
        :temporal (s8tq / temporal-quantity
            :quant 3
            :unit (s8dd / 天)
            :mod (s8qq / 前
                :op1 (s8fa / 发生-01
                    :ARG1 (s8ev / 事件)
                    :aspect performance)))
        :aspect performance)
    :op2 (s8q / 要求-02
        :ARG0 s8j
        :ARG1 (s8is / country
            :name (s8in / name :op1 "以色列"))
        :ARG2 (s8b / and
            :op1 (s8bz / 保证-01
                :ARG0 s8is
                :ARG1 (s8ej / 进入-01
                    :ARG0 (s8wu / 物资
                        :mod (s8jy / 救援))
                    :ARG1 (s8gx / local-region
                        :name (s8gxn / name :op1 "加沙"))
                    :aspect performance)
                :aspect performance)
            :op2 (s8bz2 / 保证-01
                :ARG0 s8is
                :ARG1 (s8sup / 供应-01
                    :ARG1 (s8sw / 水电
                        :mod (s8bsn / 生活))
                    :ARG2 s8gx
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op3 (s8zs / 展开-01
        :ARG0 s8is
        :ARG1 (s8rs / 救援
            :mod (s8rhm / 人道主义))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9r / 裁决
        :mod (s9lp / 临时))
    :ARG1 (s9ab / and-but
        :op1 (s9i / identity-91
            :polarity -
            :ARG1 (s9g / 地带
                :mod (s9l / local-region
                    :name (s9ln / name :op1 "加沙")))
            :ARG2 (s9cr / 危机
                :ARG1-of (s9mf / 面临-01
                    :ARG0 s9g
                    :ARG1 (s9f / 饥荒
                        :mod (s9dd / 大))
                    :mod (s9zh / 正)
                    :aspect state))
            :aspect state)
        :op2 (s9fa / 发生-01
            :ARG1 s9f
            :mod (s9zz / 正在)
            :aspect activity)))

# ::snt 10
# sentence level graph:
(s10r / and
    :op1 (s10rp / 报告-01
        :ARG0 (s10o / 观察员
            :mod (s10u / international-organization
                :name (s10n / name :op1 "联合国")))
        :ARG1 (s10d / 死亡-01
            :ARG1 (s10p / 人
                :quant 31)
            :place (s10g / local-region
                :name (s10gn / name :op1 "加沙"))
            :cause (s10x / or
                :op1 (s10y / 营养不良-01
                    :ARG0 s10p
                    :aspect state)
                :op2 (s10z / 脱水-01
                    :ARG0 s10p
                    :aspect performance))
            :mod (s10jj / 已经)
            :aspect performance)
        :aspect performance)
    :op2 (s10i / identity-91
        :ARG1 (s10q / 人
            :quant 27
            :part-of s10p)
        :ARG2 (s10k / 儿童)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11r / and
    :op1 (s11i / identity-91
        :ARG1 (s11w / international-organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11org / 组织
            :mod (s11hum / 人道主义)
            :ARG1-of (s11cb / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯"))
                :aspect performance))
        :aspect state)
    :op2 (s11zl / 致力于-01
        :ARG0 s11w
        :ARG1 (s11pr / 提供-01
            :ARG0 s11w
            :ARG1 (s11fa / 援助
                :mod (s11fo / 食品))
            :ARG2 (s11and / and
                :op1 (s11d / 灾民
                    :ARG1-of (s11inf / 影响-01
                        :ARG0 (s11dz / or
                            :op1 (s11dis / 灾害
                                :mod (s11zr / 自然))
                            :op2 (s11cf / 冲突
                                :mod (s11wa / 武装)))))
                :op2 (s11rf / 难民))
            :aspect habitual)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12f / 开火-01
        :ARG0 (s12sn / 狙击手
            :part-of (s12mil / armed-organization
                :name (s12mn / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12car / 汽车
            :possessor (s12o / international-organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / temporal-quantity
            :quant 2
            :unit (s12d / 天)
            :mod (s12pq / 前
                :op1 (s12fa / 发生-01
                    :ARG1 (s12ev / 事件)
                    :aspect performance)))
        :mod (s12c / 曾)
        :aspect performance)
    :op2 (s12v / 投诉-01
        :ARG0 s12o
        :ARG2 (s12ii / country
            :name (s12in / name :op1 "以色列"))
        :mod (s12ls / 立刻)
        :aspect performance)
    :op3 (s12yq / 要求-02
        :ARG0 s12o
        :ARG1 s12ii
        :ARG2 (s12bz / 保障-01
            :ARG0 s12ii
            :ARG1 (s12an / 安全
                :possessor (s12wk / 工作人员
                    :mod (s12rd / 人道)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13u / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13yue / 约
            :op1 100)
        :unit (s13gt / 公吨)
        :purpose (s13rq / 救援
            :mod (s13rj / 人道主义)))
    :source (s13sh / 货船
        :source (s13pt / 港口
            :mod (s13nb / 北部)
            :part-of (s13dd / 地带
                :mod (s13ls / local-region
                    :name (s13lsn / name :op1 "加沙")))))
    :temporal (s13tq / temporal-quantity
        :quant 1
        :unit (s13h / 小时)
        :mod (s13pf / 前
            :op1 (s13ad / 发生-01
                :ARG0 (s13ax / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14f / 前往-01
    :ARG0 (s14tr / 货车
        :ARG0-of (s14ts / 运送-01
            :ARG1 (s14wz / 物资
                :mod (s14jy / 救援)))
        :part-of (s14or / 组织
            :mod (s14gai / 该))
        :quant 1
        :unit (s14yl / 辆))
    :ARG1 (s14wh / 仓库
        :ARG0-of (s14wy / 位于-01
            :ARG1 (s14ct / city
                :name (s14cn / name :op1 "代尔拜莱赫")))
        :purpose (s14cz / 存放-01
            :ARG1 (s14gg / 粮食
                :mod (s14rj / 救援))
            :aspect performance))
    :manner (s14hs / 护送-01
        :ARG0 (s14cd / 车队
            :ARG1-of (s14zc / 组成-01
                :ARG1 (s14car / 汽车
                    :quant 3
                    :unit (s14cl / 辆))
                :aspect performance))
        :ARG1 s14tr
        :aspect performance)
    :temporal (s14ea / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15rt / and
    :op1 (s15h / 命中-01
        :ARG0 (s15dr / 导弹
            :mod (s15wd / 无人机)
            :mod (s15xs / 小型)
            :mod (s15jz / 精确)
            :mod (s15zd / 制导)
            :possessor (s15ms / military
                :name (s15msn / name :op1 "以军")))
        :ARG1 (s15c1 / 汽车
            :ord (ordinal-entity :value 1 :unit (s15lg / 辆)))
        :temporal (s15ht / 后
            :op1 (s15and / and
                :op1 (s15k / 卸下-01
                    :ARG0 (s15q / 车队)
                    :ARG1 (s15g / 粮食)
                    :aspect performance)
                :op2 (s15lv / 离开-01
                    :ARG0 s15q
                    :ARG1 (s15cw / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15mv / 移动-01
        :ARG1 (s15sv / 人员
            :ARG0-of (s15cz / 存活-01))
        :goal (s15c2 / 汽车
            :ord (ordinal-entity :value 2 :unit (s15lg2 / 辆)))
        :aspect performance)
    :op3 (s15tp / 逃跑-01
        :ARG0 s15sv
        :aspect performance)
    :op4 (s15hj / 呼救-01
        :ARG0 s15sv
        :ARG1 (s15sj / 上级)
        :instrument (s15wr / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16m / 命中-01
        :ARG0 (s16dz / 导弹)
        :ARG1 (s16c2 / 汽车
            :ord (ordinal-entity :value 2 :unit (s16lg / 辆)))
        :temporal (s16h / 后
            :op1 (s16i / 行驶-01
                :ARG0 s16c2
                :duration (temporal-quantity
                    :quant (s16sm / 数十)
                    :unit (s16sec / 秒钟))
                :aspect performance))
        :mod (s16ye / 也)
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c2
        :ARG1 (s16pl / 位置
            :mod (s16jdp / 击毁-01
                :ARG1 (s16c1 / 汽车
                    :ord (ordinal-entity :value 1 :unit (s16lg1 / 辆)))
                :aspect performance))
        :ARG2 (s16dis / distance-quantity
            :quant (s16ap / 约
                :op1 900)
            :unit (s16mi / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17r / and
    :op1 (s17m / 移动-01
        :ARG1 (s17sv / 幸存者)
        :goal (s17c3 / 汽车
            :ord (ordinal-entity :value 3 :unit (s17lg / 辆)))
        :aspect performance)
    :op2 (s17e / 逃命-01
        :ARG0 s17sv
        :aspect activity)
    :op3 (s17ex / 遭到-01
        :ARG0 s17sv
        :ARG1 (s17a / 袭击-01
            :ARG0 (s17dr / 无人机)
            :ord (ordinal-entity :value 3 :unit (s17ci / 次))
            :aspect performance)
        :temporal (s17h / 后
            :op1 (s17lv / 离开-01
                :ARG0 s17sv
                :ARG1 (s17pl / 地点
                    :mod (s17jd / 袭击-01
                        :ARG1 (s17c2 / 汽车
                            :ord (ordinal-entity :value 2 :unit (s17lg2 / 辆)))
                        :aspect performance))
                :extent (s17dq / distance-quantity
                    :quant (s17yue / 约
                        :op1 1.6)
                    :unit (s17gl / 公里))
                :aspect performance))
        :aspect performance)
    :op4 (s17dd / 身亡-01
        :ARG0 (s17w / 工作者
            :quant 7
            :unit (s17mg / 名)
            :mod (s17r / 人道)
            :part-of (s17cd / 车队))
        :mod (s17qy / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18d / distance-quantity
        :quant 2.43
        :unit (s18gl / 公里)
        :mod (s18zf / 追杀-01
            :ARG1 (s18ca / 车队)
            :aspect performance))
    :op2 (s18h / 命中-01
        :ARG1 (s18all / 车
            :quant 1
            :unit (s18yl / 辆)
            :mod (s18mei / 每))
        :mod (s18jh / 几乎)
        :manner (s18jq / 精确)
        :aspect performance)
    :op3 (s18h2 / 命中-01
        :ARG1 (s18c2 / 车
            :ord (ordinal-entity :value 2 :unit (s18lg / 辆))
            :part-of s18all)
        :mod (s18geng / 更)
        :mod (s18zj / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / but-91
    :ARG1 (s19a / and
        :op1 (s19g / 得到-01
            :ARG0 (s19mil / military
                :name (s19mn / name :op1 "以军"))
            :ARG1 (s19fd / 发现-01
                :ARG0 s19mil
                :ARG1 (s19pp / 人
                    :quant 1
                    :unit (s19mg / 名)
                    :mod (s19wz / 武装)
                    :ARG0-of (s19cy / 持有-01
                        :ARG1 (s19gun / 枪械))
                    :ARG1-of (s19hh / 混-03
                        :ARG2 (s19tk / 货车
                            :mod (s19gai / 该))))
                :temporal (s19dd / 当时)
                :aspect performance)
            :aspect performance)
        :op2 (s19st / 停留-01
            :ARG0 s19pp
            :ARG1 (s19wh / 仓库)
            :aspect state)
        :op3 (s19lv / 离开-01
            :ARG0 (s19cq / 车队
                :possessor (s19oa / international-organization
                    :name (s19on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19wh
            :manner (s19rt / 路线
                :ARG1-of (s19ap / 批准-01
                    :ARG0 s19mil
                    :temporal (s19sj / 事先)
                    :aspect performance))
            :aspect performance))
    :ARG2 (s19b / and
        :op1 (s19bu / 负责-01
            :ARG0 (s19dp / 部门)
            :ARG1 (s19aq / 确保-01
                :ARG0 s19dp
                :ARG1 (s19anq / 安全
                    :possessor (s19xl / 路线
                        :mod (s19jt / 交通)))
                :aspect performance)
            :aspect performance)
        :op2 (s19xa / 下达-01
            :ARG0 s19dp
            :ARG1 (s19cmd / 命令
                :mod (s19atk / 攻击-01
                    :ARG1 s19cq
                    :aspect performance))
            :ARG2 (s19op / 操作员
                :mod (s19uav / 无人机))
            :mod (s19hai / 还是)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20i / 指出-01
    :ARG0 (s20o / international-organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20h / have-concession-91
        :ARG1 (s20f / 发动-01
            :ARG0 (s20mil / military
                :name (s20mn / name :op1 "以军"))
            :ARG1 (s20ak / 袭击-01
                :ARG1 (s20cr / 车队
                    :possessor s20o)
                :aspect performance)
            :place (s20dz / 地带
                :mod (s20cf / 冲突
                    :mod (s20qu / 去))
                :ARG1-of (s20kz / 控制-01
                    :ARG0 s20mil
                    :aspect state))
            :aspect performance)
        :ARG2 (s20pa / 印有-01
            :ARG0 (s20lg / 标志
                :possessor (s20tt / 团体
                    :mod (s20gai / 该)))
            :ARG1 (and20 / and
                :op1 (s20ch / 车顶)
                :op2 (s20ce / 侧面))
            :mod (s20qy / 清楚)
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21r / and
    :op1 (s21b / 报导-01
        :ARG0 (s21o / organization
            :name (s21on / name :op1 "啤令猫")
            :mod (s21ds / 调查))
        :ARG1 (s21cl / 具有-01
            :ARG0 (s21k / 空袭-01
                :mod (s21zh / 这次)
                :aspect performance)
            :ARG1 (s21tz / 特征
                :possessor (s21kz / 空袭-01
                    :ARG0 (s21ii / country
                        :name (s21iin / name :op1 "以色列"))
                    :mod (s21jz / 精准)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op2 (s21ju2 / 进行-01
        :ARG0 s21o
        :ARG1 (s21an / 分析
            :mod (s21yx / 影像))
        :aspect performance)
    :op3 (s21i1 / identity-91
        :ARG1 (s21c1 / 坐标
            :possessor (s21e1 / 空袭-01
                :ord (ordinal-entity :value 1 :unit (s21ci1 / 次))
                :aspect performance))
        :ARG2 (s21q1 / string-entity :value "北纬31.4118°东经34.3231°")
        :aspect state)
    :op4 (s21i2 / identity-91
        :ARG1 (s21c2 / 坐标
            :possessor (s21e2 / 空袭-01
                :ord (ordinal-entity :value 2 :unit (s21ci2 / 次))
                :aspect performance))
        :ARG2 (s21q2 / string-entity :value "北纬31.4168°东经34.3290°")
        :aspect state)
    :op5 (s21i3 / identity-91
        :ARG1 (s21c3 / 坐标
            :possessor (s21e3 / 空袭-01
                :ord (ordinal-entity :value 3 :unit (s21ci3 / 次))
                :aspect performance))
        :ARG2 (s21q3 / string-entity :value "北纬31.4005°东经34.3115°")
        :aspect state))

# ::snt 22
# sentence level graph:
(s22r / and
    :op1 (s22xg / 相隔-01
        :ARG0 (s22pos / 位置
            :possessor (s22e2 / 空袭-01
                :ord (ordinal-entity :value 2 :unit (s22ci / 次))
                :aspect performance))
        :ARG1 (s22d1 / distance-quantity
            :quant 800
            :unit (s22mi / 米))
        :aspect state)
    :op2 (s22g / 隔-01
        :ARG0 (s22pos3 / 位置
            :possessor (s22e3 / 空袭-01
                :ord (ordinal-entity :value 3 :unit (s22ci3 / 次))
                :aspect performance))
        :ARG1 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22gl / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23r / and
    :op1 (s23huo / 获-01
        :ARG0 (s23rd / 道路
            :mod (s23t / 头两次))
        :ARG1 (s23ding / 指定-01
            :ARG0 (s23ios / country
                :name (s23in / name :op1 "以色列"))
            :ARG1 s23rd
            :ARG2 (s23acc / 道路
                :mod (s23ac / 可用)
                :mod (s23hu / 人道主义))
            :aspect performance)
        :aspect performance)
    :op2 (s23wz / 位于-01
        :ARG0 (s23dd / 地点
            :ord (ordinal-entity :value 3 :unit (s23ci / 次)))
        :ARG1 (s23gl / 公路
            :mod (s23zt / 这条))
        :mod (s23pb / 旁边)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24r / but-91
    :ARG1 (s24mv / 移送-01
        :ARG0 (s24rc / organization
            :name (s24rcn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24mg / 名)
            :mod (s24zy / 人道)
            :part-of (s24wk / international-organization
                :name (s24wkn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24cz / 穿着-00
                :ARG1 (s24bh / 装备
                    :mod (s24bao / 保护))))
        :ARG2 (s24yy / 医院
            :mod (s24sh / 舒哈达)
            :mod (s24ak / 阿克萨))
        :place (s24ct / city
            :name (s24ctn / name :op1 "代尔拜莱赫"))
        :purpose (s24jr / 进行-01
            :ARG0 s24yy
            :ARG1 (s24jj / 抢救-01
                :ARG0 s24yy
                :ARG1 s24w
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :ARG2 (s24dd / 身亡-01
        :ARG0 s24w
        :mod (s24zz / 最终)
        :mod (s24qy / 全员)
        :mod (s24bz / 不治-01
            :ARG0 s24w
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25t / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25h / 医院
        :mod (s25n / 南部)
        :place (s25gz / local-region
            :name (s25gzn / name :op1 "加沙")))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26r / and
    :op1 (s26yh / 运回-01
        :ARG1 (s26b / 遗体
            :mod (s26wz / 外籍)
            :quant 6
            :unit (s26mg / 名))
        :path (s26eg / country
            :name (s26en / name :op1 "埃及"))
        :ARG2 (s26yj / 国
            :ARG1-of (s26jc / 居-02
                :mod (s26yuan / 原)
                :aspect state))
        :temporal (s26dd / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (s26zg / 葬-00
        :ARG1 (s26pl / 雇员
            :mod (s26bl / 巴勒斯坦))
        :place (s26gz / 地带
            :mod (s26gaz / local-region
                :name (s26gzn / name :op1 "加沙")))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27r / and
    :op1 (s27a / 居-02
        :ARG0 (s27p1 / 人
            :quant 1
            :unit (s27m1 / 人)
            :mod (s27pl / 巴勒斯坦)
            :part-of (s27vv / 遇难者))
        :ARG1 (s27lp / city
            :name (s27lpn / name :op1 "拉法"))
        :mod (s27nn / 原)
        :aspect state)
    :op2 (s27b / 来自-01
        :ARG0 (s27p2 / 人
            :quant 1
            :part-of s27vv)
        :ARG1 (s27pol / country
            :name (s27pn / name :op1 "波兰"))
        :aspect state)
    :op3 (s27c / 来自-01
        :ARG0 (s27p3 / 人
            :quant 1
            :part-of s27vv)
        :ARG1 (s27au / country
            :name (s27aun / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27d / 具有-01
        :ARG0 (s27p4 / 人
            :quant 1
            :part-of s27vv)
        :ARG1 (s27gj / 国籍
            :mod (s27sh / 双重)
            :mod (s27dgj / and
                :op1 (s27us / country
                    :name (s27usn / name :op1 "美国"))
                :op2 (s27ca / country
                    :name (s27can / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27e / 来自-01
        :ARG0 (s27p5 / 人
            :quant 3
            :part-of s27vv)
        :ARG1 (s27uk / country
            :name (s27ukn / name :op1 "英国"))
        :aspect state)
    :op6 (s27f / 服役-01
        :ARG0 (s27p6 / 工作者
            :quant 2
            :mod (s27uk2 / 英国)
            :ARG0-of (s27g / 遇难-01
                :aspect performance))
        :place (s27mil / military
            :name (s27milN / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27zc / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28r / and
    :op1 (s28a / 要求-02
        :ARG0 (s28f1 / 家属
            :possessor (s28w1 / 工作者
                :mod (s28rd / 人道)
                :mod (s28au / country
                    :name (s28aun / name :op1 "澳大利亚"))))
        :ARG1 (s28ex / 调查-01
            :ARG1 (s28s / 事件
                :ARG1-of (s28se / 涉及-01
                    :ARG1 (s28zz / 罪行
                        :mod (s28wz / 战争)))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s28b / 拒绝-01
        :ARG0 (s28f2 / 家属
            :possessor (s28w2 / 工作者
                :mod (s28rd2 / 人道)
                :mod (s28mj / 美国)))
        :ARG1 (s28jd / 接受-01
            :ARG0 s28f2
            :ARG1 (s28dao / 道歉-01
                :ARG0 (s28il / country
                    :name (s28iln / name :op1 "以色列"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s28c / 要求-02
        :ARG0 s28f2
        :ARG1 (s28ex2 / 调查-01
            :mod (s28dl / 独立)
            :aspect performance)
        :aspect performance)
    :op4 (s28d / 要求-02
        :ARG0 s28f2
        :ARG1 (s28us / country
            :name (s28usn / name :op1 "美国"))
        :ARG2 (s28ts / 停止-01
            :ARG0 s28us
            :ARG1 (s28tp / 提供-01
                :ARG0 s28us
                :ARG1 (s28wp / 武器)
                :ARG2 s28il
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29r / but-91
    :ARG1 (s29pl / 计划-01
        :ARG0 (s29o / international-organization
            :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29xx / 供应-01
            :ARG0 s29o
            :ARG1 (s29lg / 粮食
                :quant 340
                :unit (s29gt / 公吨))
            :ARG2 (s29pm / 平民
                :mod (s29jz / 加沙))
            :aspect performance)
        :aspect performance)
    :ARG2 (s29z / and
        :op1 (s29fa / 折返-01
            :ARG0 (s29dt / 船队
                :ord (ordinal-entity :value 2 :unit (s29dui / 队))
                :ARG0-of (s29yy / 运送-01
                    :ARG1 (s29rz / 粮食
                        :mod (s29jj2 / 救援))
                    :ARG2 (s29jz2 / local-region
                        :name (s29jzn / name :op1 "加沙"))))
            :ARG1 (s29sl / country
                :name (s29sln / name :op1 "塞浦路斯"))
            :temporal (s29dd / date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (s29ya / 运载-01
            :ARG0 s29dt
            :ARG1 (s29gg / 粮食
                :quant (s29ya2 / 约
                    :op1 240)
                :unit (s29gt2 / 公吨)
                :part-of (s29yj / 粮 :mod (s29yj2 / 援助)))
            :aspect performance)
        :op3 (s29jd / identity-91
            :ARG1 s29gg
            :ARG2 (s29pc / 批
                :ord (ordinal-entity :value 2)
                :part-of (s29pz / 批 :mod (s29pzz / 援助)))
            :aspect state)
        :op4 (s29ye / identity-91
            :ARG1 (s29bb / 批
                :ord (ordinal-entity :value 1)
                :quant 100
                :unit (s29gt3 / 公吨))
            :ARG2 (s29bz / 批
                :ARG1-of (s29xie / 卸下-01
                    :ARG0 s29o
                    :temporal (s29qq / 前
                        :op1 (s29kf / 事件
                            :mod (s29kk / 空袭-01
                                :aspect performance)))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1x)
               (s1d :contained s1k)
               (s1d :overlap s1pv)
               (document-creation-time :before s1i)
               (document-creation-time :before s2h)
               (document-creation-time :before s2d)
               (document-creation-time :before s2k)
               (document-creation-time :before s3a)
               (document-creation-time :before s3p)
               (document-creation-time :before s3fa)
               (document-creation-time :before s3i)
               (document-creation-time :before s3j)
               (document-creation-time :before s3gz)
               (document-creation-time :before s3at)
               (document-creation-time :before s3k)
               (document-creation-time :before s3z)
               (document-creation-time :before s3c)
               (document-creation-time :before s3kv)
               (document-creation-time :before s4c)
               (document-creation-time :before s4dao)
               (document-creation-time :before s4k)
               (document-creation-time :before s4cz)
               (document-creation-time :before s4y)
               (document-creation-time :before s4mix)
               (document-creation-time :before s5d)
               (s5d :contained s5f)
               (document-creation-time :before s5y)
               (document-creation-time :before s5fc)
               (document-creation-time :before s5w)
               (document-creation-time :before s5bf)
               (document-creation-time :before s6h)
               (s6t :overlap s6m)
               (document-creation-time :before s6j)
               (document-creation-time :before s6k)
               (document-creation-time :before s7dt)
               (document-creation-time :before s7d)
               (document-creation-time :before s8a)
               (document-creation-time :before s8q)
               (document-creation-time :before s8bz)
               (document-creation-time :before s8ej)
               (document-creation-time :before s8bz2)
               (document-creation-time :before s8sup)
               (document-creation-time :before s8zs)
               (document-creation-time :before s8fa)
               (document-creation-time :before s9w)
               (document-creation-time :before s9i)
               (s9w :overlap s9mf)
               (document-creation-time :before s9fa)
               (document-creation-time :before s10rp)
               (document-creation-time :before s10d)
               (document-creation-time :before s10y)
               (document-creation-time :before s10z)
               (document-creation-time :before s10i)
               (document-creation-time :before s11i)
               (document-creation-time :before s11cb)
               (document-creation-time :before s11inf)
               (document-creation-time :overlap s11zl)
               (document-creation-time :overlap s11pr)
               (document-creation-time :before s12f)
               (document-creation-time :before s12v)
               (document-creation-time :before s12yq)
               (document-creation-time :before s12bz)
               (document-creation-time :before s12fa)
               (document-creation-time :before s13u)
               (document-creation-time :before s13ad)
               (document-creation-time :before s13ax)
               (document-creation-time :before s14f)
               (document-creation-time :before s14ts)
               (document-creation-time :before s14wy)
               (document-creation-time :before s14cz)
               (document-creation-time :before s14hs)
               (document-creation-time :before s14zc)
               (document-creation-time :before s15k)
               (document-creation-time :before s15lv)
               (document-creation-time :before s15h)
               (document-creation-time :before s15mv)
               (document-creation-time :before s15cz)
               (document-creation-time :before s15tp)
               (document-creation-time :before s15hj)
               (document-creation-time :before s16m)
               (document-creation-time :before s16i)
               (document-creation-time :before s16l)
               (document-creation-time :before s16jdp)
               (document-creation-time :before s17m)
               (document-creation-time :before s17e)
               (document-creation-time :before s17ex)
               (document-creation-time :before s17a)
               (document-creation-time :before s17lv)
               (document-creation-time :before s17jd)
               (document-creation-time :before s17dd)
               (document-creation-time :before s18zf)
               (document-creation-time :before s18h)
               (document-creation-time :before s18h2)
               (document-creation-time :before s19g)
               (document-creation-time :before s19fd)
               (document-creation-time :before s19st)
               (document-creation-time :before s19lv)
               (document-creation-time :before s19ap)
               (document-creation-time :before s19bu)
               (document-creation-time :before s19aq)
               (document-creation-time :before s19xa)
               (document-creation-time :before s20i)
               (document-creation-time :before s20f)
               (document-creation-time :before s20ak)
               (document-creation-time :before s20pa)
               (document-creation-time :before s21b)
               (document-creation-time :before s21ju2)
               (document-creation-time :overlap s21cl)
               (document-creation-time :before s21e1)
               (document-creation-time :before s21e2)
               (document-creation-time :before s21e3)
               (document-creation-time :before s22xg)
               (document-creation-time :before s22g)
               (document-creation-time :before s22e2)
               (document-creation-time :before s22e3)
               (document-creation-time :before s23huo)
               (document-creation-time :before s23ding)
               (document-creation-time :overlap s23wz)
               (document-creation-time :before s24mv)
               (document-creation-time :before s24jr)
               (document-creation-time :before s24jj)
               (document-creation-time :before s24dd)
               (document-creation-time :before s24bz)
               (document-creation-time :before s24cz)
               (document-creation-time :before s25t)
               (document-creation-time :before s26dd)
               (document-creation-time :before s26yh)
               (document-creation-time :before s26zg)
               (document-creation-time :before s27a)
               (document-creation-time :before s27b)
               (document-creation-time :before s27c)
               (document-creation-time :before s27d)
               (document-creation-time :before s27e)
               (document-creation-time :before s27f)
               (document-creation-time :before s28a)
               (document-creation-time :before s28b)
               (document-creation-time :before s28c)
               (document-creation-time :before s28d)
               (document-creation-time :before s29pl)
               (document-creation-time :before s29xx)
               (document-creation-time :before s29fa)
               (document-creation-time :before s29ya)
               (document-creation-time :before s29xie)
               (document-creation-time :before s29dd))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1x)
            (author :full-affirmative s1k)
            (author :full-affirmative s1pv)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2k)
            (author :full-affirmative s3a)
            (author :full-affirmative s3p)
            (author :full-affirmative s3fa)
            (author :full-affirmative s3i)
            (author :full-negative s3j)
            (author :full-affirmative s3gz)
            (author :full-affirmative s3at)
            (author :full-affirmative s3k)
            (author :full-affirmative s3z)
            (author :full-affirmative s3c)
            (author :full-affirmative s3kv)
            (author :full-affirmative s4c)
            (author :full-affirmative s4dao)
            (author :full-affirmative s4k)
            (author :full-affirmative s4cz)
            (author :full-affirmative s4y)
            (author :full-affirmative s4mix)
            (author :full-affirmative s5f)
            (author :full-affirmative s5y)
            (author :full-affirmative s5fc)
            (author :full-affirmative s5w)
            (author :full-affirmative s5bf)
            (author :full-affirmative s6h)
            (author :full-affirmative s6m)
            (author :full-affirmative s6j)
            (author :full-affirmative s6k)
            (author :full-affirmative s7p)
            (author :full-affirmative s7d)
            (author :full-affirmative s8a)
            (author :full-affirmative s8q)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8ej)
            (author :full-affirmative s8bz2)
            (author :full-affirmative s8sup)
            (author :full-affirmative s8zs)
            (author :full-affirmative s8fa)
            (author :full-affirmative s9w)
            (author :full-negative s9i)
            (author :full-affirmative s9mf)
            (author :full-affirmative s9fa)
            (author :full-affirmative s10rp)
            (author :full-affirmative s10d)
            (author :full-affirmative s10y)
            (author :full-affirmative s10z)
            (author :full-affirmative s10i)
            (author :full-affirmative s11i)
            (author :full-affirmative s11cb)
            (author :full-affirmative s11inf)
            (author :full-affirmative s11zl)
            (author :full-affirmative s11pr)
            (author :full-affirmative s12f)
            (author :full-affirmative s12v)
            (author :full-affirmative s12yq)
            (author :full-affirmative s12bz)
            (author :full-affirmative s12fa)
            (author :full-affirmative s13u)
            (author :full-affirmative s13ad)
            (author :full-affirmative s13ax)
            (author :full-affirmative s14f)
            (author :full-affirmative s14ts)
            (author :full-affirmative s14wy)
            (author :full-affirmative s14cz)
            (author :full-affirmative s14hs)
            (author :full-affirmative s14zc)
            (author :full-affirmative s15k)
            (author :full-affirmative s15lv)
            (author :full-affirmative s15h)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15cz)
            (author :full-affirmative s15tp)
            (author :full-affirmative s15hj)
            (author :full-affirmative s16m)
            (author :full-affirmative s16i)
            (author :full-affirmative s16l)
            (author :full-affirmative s16jdp)
            (author :full-affirmative s17m)
            (author :full-affirmative s17e)
            (author :full-affirmative s17ex)
            (author :full-affirmative s17a)
            (author :full-affirmative s17lv)
            (author :full-affirmative s17jd)
            (author :full-affirmative s17dd)
            (author :full-affirmative s18zf)
            (author :full-affirmative s18h)
            (author :full-affirmative s18h2)
            (author :full-affirmative s19g)
            (author :full-affirmative s19fd)
            (author :full-affirmative s19st)
            (author :full-affirmative s19lv)
            (author :full-affirmative s19ap)
            (author :full-affirmative s19bu)
            (author :full-affirmative s19aq)
            (author :full-affirmative s19xa)
            (author :full-affirmative s20i)
            (author :full-affirmative s20f)
            (author :full-affirmative s20ak)
            (author :full-affirmative s20pa)
            (author :full-affirmative s21b)
            (author :full-affirmative s21ju2)
            (author :full-affirmative s21cl)
            (author :full-affirmative s21e1)
            (author :full-affirmative s21e2)
            (author :full-affirmative s21e3)
            (author :full-affirmative s22xg)
            (author :full-affirmative s22g)
            (author :full-affirmative s22e2)
            (author :full-affirmative s22e3)
            (author :full-affirmative s23huo)
            (author :full-affirmative s23ding)
            (author :full-affirmative s23wz)
            (author :full-affirmative s24mv)
            (author :full-affirmative s24jr)
            (author :full-affirmative s24jj)
            (author :full-affirmative s24dd)
            (author :full-affirmative s24bz)
            (author :full-affirmative s24cz)
            (author :full-affirmative s25t)
            (author :full-affirmative s26yh)
            (author :full-affirmative s26zg)
            (author :full-affirmative s27a)
            (author :full-affirmative s27b)
            (author :full-affirmative s27c)
            (author :full-affirmative s27d)
            (author :full-affirmative s27e)
            (author :full-affirmative s27f)
            (author :full-affirmative s28a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28d)
            (author :full-affirmative s29pl)
            (author :full-affirmative s29xx)
            (author :full-affirmative s29fa)
            (author :full-affirmative s29ya)
            (author :full-affirmative s29xie)
            (author :full-affirmative s29dd))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11w)
            (s11w :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14or)
            (s14or :same-entity s19oa)
            (s19oa :same-entity s20o)
            (s20o :same-entity s29o)
            (s1c :same-entity s2c)
            (s2c :same-entity s14cd)
            (s14cd :same-entity s15q)
            (s15q :same-entity s17cd)
            (s17cd :same-entity s18ca)
            (s18ca :same-entity s19cq)
            (s2w :same-entity s17w)
            (s17w :same-entity s24w)
            (s1e :same-entity s3e)
            (s1k :same-event s3kv)
            (s1k :subset-of s21e1)
            (s21e1 :subset-of s1k)
            (s21e2 :same-event s22e2)
            (s21e3 :same-event s22e3)
            (s13u :same-event s29xie)
            (s1g :same-entity s3g)
            (s3g :same-entity s6d)
            (s6d :same-entity s9g)
            (s4i :same-entity s5ic)
            (s5ic :same-entity s6i)
            (s6i :same-entity s8is)
            (s6f :same-entity s9f)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1ca / 案
            :mod (s1x / 袭击-01
                :ARG1 (s1v / 车队
                    :possessor (s1o / international-organization :name (s1on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                    :aspect performance)
                :place (s1g / local-region :name (s1gn / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1ev / 事件
            :mod (s1k / 空袭-01
                :ARG0 (s1arm / armed-organization :name (s1an / name :op1 "国防军") :mod (s1cy / country :name (s1cyn / name :op1 "以色列")))
                :ARG1 s1v
                :instrument (s1uav / 无人机)
                :quant 3
                :unit (s1ci / 次)
                :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1ni / 晚))
                :aspect performance))
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1v
        :ARG1 (s1aid / 援助 :mod (s1rf / 粮食 :mod (s1hm / 人道)))
        :place (s1city / city :name (s1cn / name :op1 "代尔拜莱赫") :mod (s1mid / 中部))
        :temporal (s1dang / 当时)
        :aspect process))

# ::snt 2
# sentence level graph:
(have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (名)
            :mod (人道)
            :part-of (s2c / 车队))
        :mod (全员)
        :aspect performance)
    :ARG2 (s2x / 袭击-01
        :mod (这)
        :ARG1 s2c
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(and
    :op1 (s3sb / 宣布-01
        :ARG0 (s3o / international-organization :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3pa / 暂停-01
            :ARG0 s3o
            :ARG1 (s3a / 行动
                :possessor s3o
                :mod (s3h / 援助 :mod (人道))
                :place (s3dz / 地带 :mod (s3gz / local-region :name (s3gn / name :op1 "加沙"))))
            :aspect performance)
        :temporal (s3hou / 后 :op1 (s3fs / 发生-01 :ARG0 (s3ev / 事件) :aspect performance))
        :aspect performance)
    :op2 (s3zc / 指出-01
        :ARG0 s3o
        :ARG1 (and
            :op1 (s3zw / 作为-02
                :ARG1 (s3gr / 粮食)
                :ARG2 (s3wp / 武器 :mod (s3zl / 战争))
                :aspect performance)
            :op2 (s3jx / 进行-01
                :ARG1 (s3ax / 袭击-01
                    :ARG1 (s3aw / 援助者 :mod (人道))
                    :aspect performance)
                :aspect performance)
            :op3 (s3rs / 饶恕-01
                :polarity -
                :ARG1 (s3bx / 行为)
                :aspect state))
        :aspect performance)
    :op3 (s3bs / 表示-01
        :ARG0 (s3lead / 领袖 :mod (各国) :mod (世界))
        :ARG1 (s3zj / 震惊-01 :ARG1 s3lead :aspect state)
        :aspect performance)
    :op4 (s3tz / 谴责-01
        :ARG0 s3lead
        :ARG1 (s3ev2 / 事件 :mod (s3k / 空袭-01 :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s4cr / 承认-01
            :ARG0 (s4i / country :name (s4in / name :op1 "以色列"))
            :ARG1 (s4z / 责任)
            :mod (立刻)
            :aspect performance)
        :op2 (s4dy / 道歉-01 :ARG0 s4i :aspect performance))
    :ARG2 (s4jz / 坚持-01
        :ARG0 (s4f / 以方)
        :ARG1 (identity-91
            :ARG1 (s4k / 空袭-01 :mod (这次) :aspect performance)
            :ARG2 (s4yi / 意外
                :mod (不幸)
                :ARG1-of (s4dl / 导致-01
                    :ARG0 (s4yw / 以为-01
                        :ARG0 s4f
                        :ARG1 (s4hr / 混入-01
                            :ARG0 (s4m / 成员 :mod (武装) :mod (哈马斯))
                            :ARG1 (s4cd / 车队))
                        :mod (误)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5fa / 发动-01
        :ARG0 (s5h / armed-organization :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5ac / 行动 :name (s5acn / name :op1 "阿克萨" :op2 "洪水"))
        :temporal (s5dt / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5yj / 予以-01
        :ARG0 (s5is / country :name (s5isn / name :op1 "以色列"))
        :ARG1 (s5fj / 反击-01 :ARG0 s5is :ARG1 s5h :aspect performance)
        :temporal (s5sj / 随即)
        :aspect performance)
    :op3 (s5zz / 宣战-01 :ARG0 s5is :ARG1 s5h :aspect performance)
    :op4 (s5bf / 爆发-01
        :ARG1 (s5wr / 战争 :ARG1 s5is :ARG2 s5h)
        :aspect performance))

# ::snt 6
# sentence level graph:
(have-reason-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6dz / 地带 :mod (s6gz / local-region :name (s6gn / name :op1 "加沙")))
        :ARG1 (s6f / 饥荒 :mod (人为) :mod (大))
        :temporal (此后)
        :aspect state)
    :ARG2 (s6j / 进行-01
        :ARG0 (s6i / country :name (s6in / name :op1 "以色列"))
        :ARG1 (s6b / 封锁-01 :ARG0 s6i :ARG1 s6dz :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 7
# sentence level graph:
(身亡-01
    :ARG0 (s7w / 人员
        :quant 173
        :unit (名)
        :mod (工作)
        :possessor (s7u / international-organization
            :name (s7un / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (简称-01 :ARG2 (s7n / name :op1 "UNRWA"))
            :ARG0-of (s7tp / 提供-01
                :ARG1 (援助 :mod (人道主义))
                :ARG2 (平民 :place (s7g / local-region :name (s7gn / name :op1 "加沙")))
                :aspect performance)))
    :place (s7act / 行动)
    :temporal (截至 :op1 (s7dt / date-entity :year 2024 :month 4 :day 2))
    :mod (已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(and
    :op1 (s8ty / 通过-01
        :ARG0 (s8j / 法官
            :mod (国际法院)
            :mod (联合国)
            :mod (一致)
            :ARG0-of (s8sl / 审理-01 :ARG1 (诉 :ARG0 (南非) :ARG1 (以色列))))
        :ARG1 (s8r / 裁决 :mod (临时))
        :temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发)))
        :aspect performance)
    :op2 (s8yq / 要求-02
        :ARG0 s8j
        :ARG1 (s8i / country :name (s8in / name :op1 "以色列"))
        :ARG2 (s8bz / 保证-01
            :ARG0 s8i
            :ARG1 (s8jr / 进入-01
                :ARG0 (物资 :mod (救援))
                :ARG1 s8gz
                :manner (阻碍-01 :polarity - :ARG1 (任何))
                :aspect performance)
            :mod (必须)
            :aspect performance)
        :aspect performance)
    :op3 (s8bz2 / 保证-01
        :ARG0 s8i
        :ARG1 (供应-00 :ARG0 (水电) :ARG1 (生活 :mod (基本)))
        :aspect performance)
    :op4 (s8zk / 展开-01
        :ARG0 s8i
        :ARG1 (救援 :mod (人道主义))
        :aspect performance))

# ::snt 9
# sentence level graph:
(写道-01
    :ARG0 (s9r / 裁决 :mod (临时))
    :ARG1 (and-but
        :op1 (identity-91
            :polarity -
            :ARG1 (s9g / local-region :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9c / 危机
                :ARG1-of (s9m / 面临-01
                    :ARG1 (s9f / 饥荒 :mod (大))
                    :aspect state))
            :aspect state)
        :op2 (s9fs / 发生-01
            :ARG1 (s9f2 / 饥荒 :mod (大))
            :mod (正在)
            :aspect process))
    :aspect performance)

# ::snt 10
# sentence level graph:
(报告-01
    :ARG0 (观察员 :mod (联合国))
    :ARG1 (and
        :op1 (have-reason-91
            :ARG1 (死亡-01
                :ARG1 (s10p / 人
                    :quant 31
                    :place (s10g / local-region :name (s10gn / name :op1 "加沙")))
                :mod (已经)
                :aspect performance)
            :ARG2 (or :op1 (营养不良) :op2 (脱水))
            :aspect state)
        :op2 (identity-91
            :ARG1 (s10c / 人 :quant 27 :part-of s10p)
            :ARG2 (儿童)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(and
    :op1 (identity-91
        :ARG1 (s11o / international-organization :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (组织
            :mod (人道主义)
            :ARG1-of (s11cb / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11pn / name :op1 "何塞" :op2 "安德烈斯")
                    :mod (厨师 :mod (著名))
                    :mod (老板 :mod (餐馆)))
                :aspect performance))
        :aspect state)
    :op2 (s11zl / 致力于-01
        :ARG0 s11o
        :ARG1 (s11tg / 提供-01
            :ARG0 s11o
            :ARG1 (援助 :mod (食品))
            :ARG2 (and
                :op1 (灾民 :ARG1-of (受到-01 :ARG1 (影响-01 :ARG0 (or :op1 (灾害 :mod (自然)) :op2 (冲突 :mod (武装))))))
                :op2 (难民 :ARG1-of (受到-01 :ARG1 (影响-01 :ARG0 (or :op1 (灾害 :mod (自然)) :op2 (冲突 :mod (武装)))))))
            :aspect performance)
        :aspect state))

# ::snt 12
# sentence level graph:
(and
    :op1 (kf1 / 开火-01
        :ARG0 (s12ar / 狙击手 :possessor (s12arm / armed-organization :name (s12an / name :op1 "国防军") :mod (s12cy / country :name (s12cyn / name :op1 "以色列"))))
        :ARG1 (s12car / 汽车 :possessor (s12o / international-organization :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (temporal-quantity :quant 2 :unit (天) :mod (前 :op1 (事发)))
        :mod (曾)
        :aspect performance)
    :op2 (s12tsu / 投诉-01
        :ARG0 s12o
        :ARG2 s12cy
        :mod (立刻)
        :aspect performance)
    :op3 (s12yq / 要求-02
        :ARG0 s12o
        :ARG1 s12cy
        :ARG2 (s12bz / 保障-00
            :ARG1 (安全 :possessor (工作人员 :mod (人道) :mod (工作)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(卸下-01
    :ARG0 (s13o / international-organization :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (约 :op1 100)
        :unit (公吨)
        :purpose (救援 :mod (人道主义)))
    :source (s13hc / 货船
        :place (s13pt / 港口
            :mod (北部)
            :place (s13dz / 地带 :mod (s13gz / local-region :name (s13gn / name :op1 "加沙")))))
    :temporal (temporal-quantity :quant 1 :unit (小时) :mod (前 :op1 (s13k / 空袭-01 :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(前往-01
    :ARG0 (s14c / 货车
        :quant 1
        :unit (辆)
        :possessor (组织 :mod (该))
        :ARG0-of (s14yn / 运送-01 :ARG1 (物资 :mod (救援)))
        :ARG1-of (s14hu / 护送-01
            :ARG0 (车队 :ARG1-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))
            :aspect performance))
    :ARG1 (s14w / 仓库
        :ARG0-of (位于-01 :ARG1 (s14ct / city :name (s14cn / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (存放-01 :ARG1 (粮食 :mod (救援)) :aspect performance))
    :temporal (尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(and
    :op1 (命中-01
        :ARG0 (s15u / 无人机 :possessor (s15mil / military :name (s15mn / name :op1 "以军")))
        :instrument (导弹 :mod (小型) :mod (精确) :mod (制导))
        :ARG1 (s15c1 / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))
        :mod (首先)
        :aspect performance)
    :op2 (s15yd / 移动-01
        :ARG0 (s15p / 人员 :ARG0-of (存活-01 :mod (下来)))
        :goal (s15c2 / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :aspect performance)
    :op3 (s15tp / 逃跑-01 :ARG0 s15p :aspect performance)
    :op4 (s15hj / 呼救-01
        :ARG0 s15p
        :ARG1 (上级)
        :instrument (无线电)
        :aspect performance)
    :temporal (后 :op1 (s15lk / 卸下-01
        :ARG0 (车队)
        :ARG1 (粮食)
        :aspect performance)))

# ::snt 16
# sentence level graph:
(and
    :op1 (命中-01
        :ARG0 (导弹)
        :ARG1 (s16c / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :mod (也)
        :temporal (后 :op1 (s16xs / 行驶-01
            :ARG0 s16c
            :temporal (temporal-quantity :quant (数 :op1 十) :unit (秒钟))
            :aspect performance))
        :aspect performance)
    :op2 (离-02
        :ARG0 (s16p / 位置
            :ARG1-of (击毁-01
                :ARG1 (s16c1 / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))
                :aspect performance))
        :ARG1 s16c1
        :ARG2 (distance-quantity :quant (约 :op1 900) :unit (米))
        :mod (仅)
        :aspect state))

# ::snt 17
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s17yd / 移动-01
            :ARG0 (s17s / 幸存者)
            :goal (s17c / 车 :ord (ordinal-entity :value 3 :unit (辆)))
            :aspect performance)
        :op2 (s17tp / 逃命-00
            :ARG0 s17s
            :mod (继续)
            :aspect performance))
    :ARG2 (and
        :op1 (s17zd / 遭到-01
            :ARG0 s17s
            :ARG1 (s17a / 袭击-01
                :ARG0 (无人机)
                :ord (ordinal-entity :value 3 :unit (次))
                :aspect performance)
            :temporal (后 :op1 (s17li / 离-02
                :ARG0 s17s
                :ARG1 (s17dd / 地点 :ARG1-of (袭击-01 :ARG1 (车 :ord (ordinal-entity :value 2 :unit (辆)))))
                :ARG2 (distance-quantity :quant 1.6 :unit (公里))))
            :aspect performance)
        :op2 (s17sw / 身亡-01
            :ARG0 (s17w / 工作者
                :quant 7
                :unit (名)
                :mod (人道)
                :mod (全员)
                :part-of (车队))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(and
    :op1 (s18lc / 长-01
        :ARG1 (s18d / 距离 :mod (逃离) :mod (追杀))
        :ARG2 (distance-quantity :quant 2.43 :unit (公里))
        :mod (整个)
        :aspect state)
    :op2 (s18mh / 命中-01
        :ARG1 (s18c / 车 :mod (几乎) :mod (每) :quant 1 :unit (辆))
        :mod (精确)
        :aspect performance)
    :op3 (s18mh2 / 命中-01
        :ARG1 (s18c2 / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :mod (更)
        :mod (直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s19de / 得到-01
            :ARG0 (s19mil / military :name (s19mn / name :op1 "以军"))
            :ARG1 (情报 :topic (s19r / 人员
                :quant 1
                :unit (名)
                :mod (武装)
                :ARG1-of (持有-01 :ARG1 (枪械))
                :ARG0-of (s19hr / 混-01 :ARG1 (货车 :mod (该)))))
            :aspect performance)
        :op2 (s19tl / 停留-01
            :ARG0 (and :op1 s19r :op2 (货车 :mod (该)))
            :ARG1 (仓库)
            :aspect performance)
        :op3 (s19lk / 离开-01
            :ARG0 (车队 :possessor (s19o / international-organization :name (s19on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 (仓库)
            :manner (路线 :ARG1-of (批准-01 :ARG0 s19mil :mod (事先)))
            :aspect performance))
    :ARG2 (下达-01
        :ARG0 (部门 :ARG0-of (负责-01 :ARG1 (确保-01 :ARG1 (安全 :possessor (路线 :possessor s19o)))))
        :ARG1 (命令 :mod (攻击-01 :ARG1 s19o))
        :ARG2 (操作员 :mod (无人机))
        :mod (还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(指出-01
    :ARG0 (s20o / international-organization :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (have-concession-91
        :ARG1 (s20fa / 发动-01
            :ARG0 (s20mil / military :name (s20mn / name :op1 "以军"))
            :ARG1 (s20ax / 袭击-01 :ARG1 (车队 :possessor s20o))
            :mod (还是)
            :aspect performance)
        :ARG2 (s20yx / 印有-01
            :ARG0 (标志 :possessor (团体 :mod (该)))
            :ARG1 (and :op1 (车顶 :part-of (汽车 :possessor s20o)) :op2 (侧面 :part-of (汽车 :possessor s20o)))
            :mod (清楚)
            :aspect state)
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(and
    :op1 (s21jx / 进行-01
        :ARG0 (s21o / 组织 :name (s21on / name :op1 "啤令猫") :mod (调查 :mod (报导)))
        :ARG1 (分析-01 :ARG1 (影像))
        :aspect performance)
    :op2 (s21bd / 报导-01
        :ARG0 s21o
        :ARG1 (s21ac / 具有-01
            :ARG0 (空袭-01 :mod (这次))
            :ARG1 (特征 :mod (精准) :possessor (空袭-01 :possessor (以色列 :name (s21in / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (identity-91
        :ARG1 (s21zb / 坐标 :mod (全球) :mod (定位) :possessor (空袭-01 :ord (ordinal-entity :value 1)))
        :ARG2 (and
            :op1 (北纬 :quant 31.4118 :unit (度))
            :op2 (东经 :quant 34.3231 :unit (度)))
        :aspect state)
    :op4 (identity-91
        :ARG1 (s21zb2 / 坐标 :possessor (空袭-01 :ord (ordinal-entity :value 2)))
        :ARG2 (and
            :op1 (北纬 :quant 31.4168 :unit (度))
            :op2 (东经 :quant 34.3290 :unit (度)))
        :aspect state)
    :op5 (identity-91
        :ARG1 (s21zb3 / 坐标 :possessor (空袭-01 :ord (ordinal-entity :value 3)))
        :ARG2 (and
            :op1 (北纬 :quant 31.4005 :unit (度))
            :op2 (东经 :quant 34.3115 :unit (度)))
        :aspect state))

# ::snt 22
# sentence level graph:
(and
    :op1 (s22xd / 相隔-01
        :ARG0 (s22wz / 位置 :ARG1-of (发生-01 :ARG1 (空袭-01 :ord (ordinal-entity :value 2) :aspect performance)))
        :ARG1 (空袭-01 :ord (ordinal-entity :value 1) :aspect performance)
        :distance (distance-quantity :quant 800 :unit (米))
        :aspect state)
    :op2 (s22ge / 隔-01
        :ARG0 (空袭-01 :ord (ordinal-entity :value 3) :aspect performance)
        :ARG1 (位置 :ord (ordinal-entity :value 2))
        :distance (distance-quantity :quant 1.6 :unit (公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(and
    :op1 (s23hd / 获-01
        :ARG1 (s23zd / 指定-01
            :ARG0 (s23il / country :name (s23in / name :op1 "以色列"))
            :ARG1 (道路 :possessor (地点 :ord (ordinal-entity :value 2) :mod (头) :mod (两次) :ARG1-of (袭击-01 :aspect performance)))
            :ARG2 (道路 :mod (人道主义) :mod (援助) :ARG1-of (可用-01 :ARG1 (accessible-road-for-humanitarian-aid-name :op1 "accessible" :op2 "road")))
            :aspect performance)
        :aspect performance)
    :op2 (s23wz / 位于-01
        :ARG0 (地点 :ord (ordinal-entity :value 3) :ARG1-of (袭击-01 :aspect performance))
        :ARG1 (公路 :mod (这 条) :mod (旁边))
        :temporal (则)
        :aspect state))

# ::snt 24
# sentence level graph:
(but-91
    :ARG1 (移送-00
        :ARG0 (s24o / organization :name (s24on / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (名)
            :mod (人道)
            :possessor (s24wo / international-organization :name (s24wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1-of (穿-01 :ARG1 (保护 :mod (装备))))
        :ARG2 (医院 :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨") :place (s24ct / city :name (s24cn / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (进行-01 :ARG1 (抢救-00))
        :aspect performance)
    :ARG2 (身亡-01
        :ARG0 s24w
        :mod (全员)
        :mod (最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(运-02
    :ARG1 (遗体)
    :ARG2 (医院 :place (s25g / local-region :name (s25gn / name :op1 "加沙") :mod (南部)))
    :aspect performance)

# ::snt 26
# sentence level graph:
(and
    :op1 (运回-01
        :ARG1 (遗体 :quant 6 :unit (名) :mod (外籍) :mod (工作) :mod (人员))
        :path (埃及 :name (s26eg / name :op1 "埃及"))
        :ARG2 (s26yg / country :mod (原居))
        :temporal (date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (葬-00
        :ARG1 (雇员 :mod (巴勒斯坦))
        :place (s26dz / 地带 :mod (s26gz / local-region :name (s26gn / name :op1 "加沙")))
        :aspect performance))

# ::snt 27
# sentence level graph:
(and
    :op1 (identity-91
        :ARG1 (s27p / 人 :quant 1 :part-of (遇难者))
        :ARG2 (s27n / nationality :name (s27nn / name :op1 "巴勒斯坦") :ARG1-of (原居-01 :ARG2 (s27c / city :name (s27cn / name :op1 "拉法") :part-of (s27q / country :name (s27qn / name :op1 "加沙") :mod (南部)))))
        :aspect state)
    :op2 (人 :quant 1 :source (s27pl / country :name (s27pln / name :op1 "波兰")))
    :op3 (人 :quant 1 :source (s27au / country :name (s27aun / name :op1 "澳大利亚")))
    :op4 (具有-01
        :ARG0 (人 :quant 1)
        :ARG1 (国籍 :quant 2 :mod (双重) :mod (美国) :mod (加拿大))
        :aspect state)
    :op5 (人 :quant 3 :source (s27uk / country :name (s27ukn / name :op1 "英国")))
    :op6 (服役-00
        :ARG0 (人 :quant 2 :mod (英国) :mod (工作) :part-of (s27e / 人 :quant 3))
        :ARG1 (armed-organization :name (s27mn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (曾)
        :place (s27hm / 其中)
        :aspect performance))

# ::snt 28
# sentence level graph:
(and
    :op1 (要求-01
        :ARG0 (家属 :possessor (工作者 :mod (人道) :nationality (s28an / nationality :name (s28ann / name :op1 "澳大利亚"))))
        :ARG1 (调查-01 :ARG1 (涉及-00 :ARG0 (事件) :ARG1 (罪行 :mod (战争))))
        :aspect performance)
    :op2 (拒绝-01
        :ARG0 (家属 :possessor (工作者 :mod (人道) :nationality (s28mc / nationality :name (s28mn / name :op1 "美加"))))
        :ARG1 (接受-01 :ARG1 (道歉 :possessor (s28il / country :name (s28iln / name :op1 "以色列"))))
        :aspect performance)
    :op3 (要求-02
        :ARG0 (家属 :mod (美加))
        :ARG1 (s28us / country :name (s28usn / name :op1 "美国"))
        :ARG2 (停止-01
            :ARG0 s28us
            :ARG1 (提供-01 :ARG0 s28us :ARG1 (武器) :ARG2 s28il)
            :aspect performance)
        :aspect performance)
    :op4 (要求-02
        :ARG0 (家属 :mod (美加))
        :ARG1 (s28us2 / country :name (s28usn2 / name :op1 "美国"))
        :ARG2 (调查-01 :mod (独立) :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(but-91
    :ARG1 (计划-01
        :ARG0 (s29o / international-organization :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (协调-01
            :ARG0 s29o
            :ARG1 (供应-00 :ARG0 s29o :ARG1 (粮食 :quant 340 :unit (公吨)) :ARG2 (平民 :place (s29g / local-region :name (s29gn / name :op1 "加沙"))))
            :aspect process)
        :aspect endeavor)
    :ARG2 (and
        :op1 (s29zh / 折返-00
            :ARG0 (船队 :ord (ordinal-entity :value 2 :unit (队)) :ARG0-of (运送-01 :ARG1 (粮食 :mod (救援)) :ARG2 s29g))
            :ARG1 (s29ct / city :name (s29cn / name :op1 "塞浦路斯"))
            :temporal (date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (identity-91
            :ARG1 (s29yz / 粮食 :quant (约 :op1 240) :unit (公吨) :ARG1-of (运载-01 :ARG0 (船队 :mod (该))))
            :ARG2 (批 :ord (ordinal-entity :value 2) :part-of (援助 :mod (粮)))
            :aspect state)
        :op3 (identity-91
            :ARG1 (s29dy / 批次 :ord (ordinal-entity :value 1) :quant 100 :unit (公吨))
            :ARG2 (批 :mod (那) :ARG1-of (卸下-01 :ARG1 (粮食 :quant 100 :unit (公吨)) :source (港口 :mod (北部)) :temporal (前 :op1 (空袭-01 :mod (本次) :aspect performance))))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1x)
               (s1dt :overlap s1k)
               (s1dt :overlap s1p)
               (document-creation-time :before s2d)
               (document-creation-time :before s2x)
               (document-creation-time :before s3sb)
               (document-creation-time :before s3pa)
               (document-creation-time :before s3fs)
               (document-creation-time :before s3zc)
               (document-creation-time :before s3jx)
               (document-creation-time :before s3rs)
               (document-creation-time :before s3bs)
               (document-creation-time :before s3tz)
               (document-creation-time :before s4cr)
               (document-creation-time :before s4dy)
               (document-creation-time :before s4jz)
               (document-creation-time :before s4dl)
               (document-creation-time :before s5fa)
               (s5dt :overlap s5fa)
               (document-creation-time :before s5bf)
               (document-creation-time :before s6m)
               (document-creation-time :before s6j)
               (document-creation-time :before s7w)
               (document-creation-time :before s8ty)
               (document-creation-time :before s8yq)
               (document-creation-time :before s9fs)
               (document-creation-time :before s10p)
               (document-creation-time :before s11cb)
               (document-creation-time :before s11zl)
               (document-creation-time :before s12ar)
               (document-creation-time :before s13g)
               (document-creation-time :before s13k)
               (document-creation-time :before s14c)
               (document-creation-time :before s15u)
               (document-creation-time :before s16c)
               (document-creation-time :before s17zd)
               (document-creation-time :before s18lc)
               (document-creation-time :before s19de)
               (document-creation-time :before s20fa)
               (document-creation-time :before s21bd)
               (document-creation-time :before s22xd)
               (document-creation-time :before s23hd)
               (document-creation-time :before s24o)
               (document-creation-time :before s25g)
               (document-creation-time :before s26yg)
               (document-creation-time :before s27p)
               (document-creation-time :before s28us)
               (document-creation-time :before s29o))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s2x)
            (author :full-affirmative s2d)
            (author :full-affirmative s3sb)
            (author :full-affirmative s3pa)
            (author :full-affirmative s3zc)
            (author :full-affirmative s3jx)
            (author :full-negative s3rs)
            (author :full-affirmative s3tz)
            (author :full-affirmative s3k)
            (author :full-affirmative s4cr)
            (author :full-affirmative s4dy)
            (author :full-affirmative s4jz)
            (author :full-affirmative s4k)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5bf)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7tp)
            (author :full-affirmative s8ty)
            (author :full-affirmative s8yq)
            (author :full-affirmative s9fs)
            (author :full-affirmative s10p)
            (author :full-affirmative s11zl)
            (author :full-affirmative s12ar)
            (author :full-affirmative s13g)
            (author :full-affirmative s13k)
            (author :full-affirmative s14c)
            (author :full-affirmative s15yd)
            (author :full-affirmative s16c)
            (author :full-affirmative s17yd)
            (author :full-negative s18lc)
            (author :full-affirmative s19de)
            (author :full-affirmative s20fa)
            (author :full-affirmative s21jx)
            (author :full-affirmative s22xd)
            (author :full-affirmative s23hd)
            (author :full-affirmative s24o)
            (author :full-affirmative s25g)
            (author :full-affirmative s26yg)
            (author :full-affirmative s27p)
            (author :full-affirmative s28us)
            (author :full-affirmative s29o))
    :coref ((s1k :same-event s2x)
            (s1k :same-event s3k)
            (s1k :same-event s4k)
            (s1k :same-event s13k)
            (s1v :same-entity s2c)
            (s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s3o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s19o)
            (s19o :same-entity s20o)
            (s20o :same-entity s29o)
            (s2w :same-entity s17w)
            (s17w :same-entity s24w)
            (s24w :same-entity s27p)
            (s2c :same-entity s17w)
            (s7u :same-entity s8j)
            (s5h :same-entity s8j)
            (s4i :same-entity s5is)
            (s5is :same-entity s6i)
            (s6i :same-entity s8i)
            (s8i :same-entity s12cy)
            (s12cy :same-entity s28il)))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :place local-region; 遇袭-00 :aspect performance; name :op1 "国防军"; country :possessor armed-organization; country; country :name name; name; 车队 ... (39 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 袭击-01; 袭击-01; 袭击-01 :ARG1 车队; 车队 :possessor international-organization; 袭击-01 :place 地带; 地带; 地带 :mod local-region; 袭击-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1 ... (11 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :unit 名; 名; 车队 :part 工作者; 身亡-01 :mod 全员; 全员; 袭击-01 :mod 场; 场; 场 :mod 这; 这; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 援助-01; 行动-01 :place local-region; name :op2 "地带"; 行动-01 :possessor international-organization; 饶恕-01 :ARG1 行为; 行为; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and ... (18 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 暂停-01 :ARG1 行动; 行动; 行动 :possessor international-organization; 行动 :mod 援助; 援助; 援助 :mod 人道; 行动 :place 地带; 地带; 地带 :mod local-region; 宣布-01 :temporal 后; 饶恕-01 :ARG1 and; and :op1 作为-01; 作为-01 ... (14 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 坚持-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 空袭-01; 空袭-01; 空袭-01 :mod 这次; 这次; 空袭-01 :aspect performance; identity-91 :ARG2 意外; 以为-01 :ARG0 country ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 方; 方; 方 :mod country; 坚持-01 :ARG1 意外; 以为-01 :ARG0 方; 成员 :mod 武装; 武装; armed-organization :part 成员; armed-organization; armed-organization :name name ... (5 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; consecutive :op2 and; and :op1 予以-01; 予以-01 :ARG0 country; and :op2 宣战-01; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: and :op1 发动-01; and :op2 予以-01; 予以-01 :ARG0 方; 方; 方 :mod country; 反击-01 :ARG0 方; 反击-01 :ARG1 发动-01; 反击-01 :mod 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG0 方; 宣战-01 :ARG1 armed-organization; and :op4 爆发-01; name :op2 "哈马斯" ... (1 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :ARG0 local-region; name :op2 "地带"; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :ARG1 local-region; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 面临-01; 面临-01 :ARG0 地带; 地带; 地带 :mod local-region; 面临-01 :mod 正; 正; have-reason-91 :ARG2 进行-01; 进行-01; 进行-01 :ARG0 country; 进行-01 :ARG1 封锁-01; 封锁-01 :ARG1 地带; 进行-01 :aspect performance; have-reason-91 :temporal 此后 ... (2 more)
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG0 international-organization; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道主义; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :temporal 至 ... (5 more)
  you have, the gold does not: 人员 :mod 工作; 工作; international-organization :part 人员; 简称-01 :ARG2 organization; organization; organization :name name; name :op1 "UNRWA"; 提供-01 :ARG0 人员; 提供-01 :ARG1 援助; 援助; 援助 :mod 人道主义; 平民 :mod local-region; name; 提供-01 :aspect performance ... (5 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; name :op2 "国际法院"; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; name :op1 "南非"; 诉-00 :ARG1 country; country ... (46 more)
  you have, the gold does not: 法官 :mod 一致; international-organization :part 法官; name :op2 "国际"; name :op3 "法院"; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 通过-01 :temporal temporal-quantity; 前 :op1 发生-01; 发生-01; 发生-01 :ARG1 事件; 事件; 发生-01 :aspect performance ... (13 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: and-but :op1 面临-01; 面临-01 :ARG0 local-region; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时; 裁决-01 :aspect performance ... (1 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; and-but :op1 identity-91; identity-91 :polarity -; identity-91 :ARG1 地带; 地带; 地带 :mod local-region; identity-91 :ARG2 危机; 面临-01 :ARG0 地带; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大 ... (7 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 死亡-01 :ARG0 or; include-91 :ARG2 人; include-91; include-91 :ARG1 人
  you have, the gold does not: and; and :op1 报告-01; 观察员 :mod international-organization; 死亡-01 :cause or; 营养不良-01 :ARG0 人; 营养不良-01 :aspect state; 脱水-01 :ARG0 人; 脱水-01 :aspect performance; 死亡-01 :mod 已经; 已经; and :op2 identity-91; 人 :part 人
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and :op1 厨师; 厨师; and :op2 老板; 老板; 老板 :possessor 餐馆; 餐馆; and :mod 著名; 著名 ... (18 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; 提供-01 :ARG0 international-organization; 提供-01 :ARG1 援助; 援助; 援助 :mod 食品; and :op1 灾民; 影响-01 :ARG1 灾民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突; and :op2 难民 ... (1 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; 前 :op1 事发-01; 事发-01; 事发-01 :aspect performance; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name ... (14 more)
  you have, the gold does not: armed-organization :part 狙击手; name :op2 "国防军"; 汽车 :possessor international-organization; temporal-quantity :quant 2; 前 :op1 发生-01; 发生-01; 发生-01 :ARG1 事件; 事件; 发生-01 :aspect performance; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :mod 立刻; 立刻 ... (11 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 货船 :place 港口; 港口 :part 北部; 北部 :part country-region; country-region ... (4 more)
  you have, the gold does not: 粮食 :purpose 救援; 救援; 救援 :mod 人道主义; 人道主义; 货船 :source 港口; 港口 :mod 北部; 地带 :part 港口; 地带; 地带 :mod local-region; local-region; local-region :name name; temporal-quantity :quant 1
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :aspect state; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process ... (8 more)
  you have, the gold does not: 物资 :mod 救援; 救援; 组织 :part 货车; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援; 存放-01 :aspect performance; 组成-01 :ARG1 车队; 组成-01 :aspect performance; 护送-01 :ARG1 货车; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 制导 :mod 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 辆 ... (15 more)
  you have, the gold does not: and :op1 命中-01; 导弹 :mod 精确; 导弹 :possessor military; military; military :name name; name :op1 "以军"; 汽车 :ord None; None; None :value 1; None :unit 辆; None :value 2; None :unit 辆; 命中-01 :temporal 后; 后 ... (10 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 命中-01 :ARG1 车; 车; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十; temporal-quantity :unit 秒钟; 离-02 :ARG0 车; 击毁-01 :place 位置; 汽车 :ord ordinal-entity ... (3 more)
  you have, the gold does not: 命中-01 :ARG1 汽车; 汽车 :ord None; None; None :value 2; None :unit 辆; None :value 1; None :unit 辆; 行驶-01 :ARG0 汽车; 行驶-01 :duration None; None; None :quant 数十; None :unit 秒钟; 行驶-01 :aspect performance; 命中-01 :mod 也 ... (5 more)
Sentence 17: your graph is missing or cannot be read.
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state; 车 :mod 每一辆 ... (12 more)
  you have, the gold does not: and :op1 distance-quantity; distance-quantity :mod 追杀-01; 追杀-01 :ARG1 车队; 车队; 追杀-01 :aspect performance; 车 :quant 1; 车 :unit 辆; 车 :mod 每; 每; 车 :part 车; 命中-01 :mod 几乎; 车 :ord None; None; None :value 2 ... (5 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and ... (54 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG0 military; military; military :name name; name :op1 "以军"; 得到-01 :ARG1 发现-01; 发现-01 :ARG0 military; 发现-01 :ARG1 人; 人; 人 :quant 1; 人 :unit 名; 人 :mod 武装; 武装 ... (21 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 汽车 :possessor and; 汽车; 车队 :part 汽车; 印有-01 :manner 清楚; but-91 :ARG2 发动-01; 发动-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name ... (10 more)
  you have, the gold does not: 指出-01 :ARG1 have-concession-91; have-concession-91; have-concession-91 :ARG1 发动-01; 发动-01 :ARG0 military; military; military :name name; name :op1 "以军"; 车队 :possessor international-organization; 发动-01 :place 地带; 地带; 地带 :mod 冲突; 冲突; 冲突 :mod 去; 去 ... (6 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; and :op2 报导-01; 报导-01 :aspect process; 分析-01 :ARG1 影像 ... (44 more)
  you have, the gold does not: and :op1 报导-01; organization :mod 调查; 调查; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :possessor 空袭-01; 空袭-01 :ARG0 country; 空袭-01 :mod 精准; 具有-01 :aspect state; and :op2 进行-01; 进行-01; 进行-01 :ARG0 organization ... (47 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米" ... (12 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 位置 :possessor 空袭-01; 空袭-01 :ord None; None; None :value 2; None :unit 次; 次; None :value 3; None :unit 次; 次; 相隔-01 :ARG1 distance-quantity; distance-quantity :unit 米 ... (10 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 地点 :place 道路; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 遇袭-00 :aspect performance; 道路; identity-91 :ARG1 道路; identity-91; identity-91 :ARG2 accessible-road-for-humanitarian-aid ... (37 more)
  you have, the gold does not: 道路 :mod 头两次; 头两次; 道路 :mod 可用; 可用; 道路 :mod 人道主义; and :op2 位于-01; 位于-01; 位于-01 :ARG0 地点; 地点 :ord None; None; None :value 3; None :unit 次; 次; 位于-01 :ARG1 公路 ... (5 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility; facility :name name; name :op1 "舒哈达"; name :op2 "阿克萨"; name :op3 "医院"; facility :part city; name ... (7 more)
  you have, the gold does not: but-91 :ARG1 移送-01; international-organization :part 工作者; 装备 :mod 保护; 保护; 移送-01 :ARG2 医院; 医院; 医院 :mod 舒哈达; 舒哈达; 医院 :mod 阿克萨; 阿克萨; 移送-01 :place city; 移送-01 :purpose 进行-01; 进行-01; 进行-01 :ARG0 医院 ... (14 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 医院 :mod 南部; 医院 :place local-region
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00 ... (8 more)
  you have, the gold does not: and; and :op1 运回-01; 遗体 :mod 外籍; 遗体 :quant 6; 遗体 :unit 名; 运回-01 :ARG2 国; 国; 居-02 :ARG1 国; 居-02; 居-02 :mod 原; 原; 居-02 :aspect state; 运回-01 :temporal date-entity; and :op2 葬-00 ... (6 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and :op1 person; person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; city :part 南部; 南部; 南部 :part local-region; local-region; local-region :name name; name :op1 "加沙" ... (41 more)
  you have, the gold does not: and :op1 居-02; 居-02 :ARG0 人; 人; 人 :quant 1; 人 :unit 人; 人; 人 :mod 巴勒斯坦; 巴勒斯坦; 遇难者 :part 人; and :op2 来自-01; 来自-01 :ARG0 人; 人; 人 :quant 1; 遇难者 :part 人 ... (34 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :ARG0 事件; 涉及-01 :aspect state; 要求-01 :aspect performance ... (27 more)
  you have, the gold does not: 家属 :possessor 工作者; 工作者 :mod country; 要求-02 :ARG1 调查-01; 调查-01 :ARG1 事件; 涉及-01 :ARG1 事件; 事件 :aspect performance; and :op2 拒绝-01; 家属 :possessor 工作者; 工作者 :mod 美国; 美国; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op3 要求-02; 要求-02 :ARG1 调查-01 ... (7 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本; 原本 ... (69 more)
  you have, the gold does not: 计划-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :mod 加沙; 加沙; 供应-01 :aspect performance; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord None; None; None :value 2; None :unit 队; 队; None :value 2 ... (29 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)) ... (264 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 袭击-01(s1)); (date-entity(s1) :contained 空袭-01(s1)); (date-entity(s1) :overlap 提供-01(s1)); (document-creation-time :before identity-91(s1)); (author :full-affirmative 袭击-01(s1)); (document-creation-time :before have-cause-91(s2)); (document-creation-time :before 身亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (document-creation-time :before 暂停-01(s3)); (document-creation-time :before 指出-01(s3)); (document-creation-time :before 饶恕-01(s3)); (document-creation-time :before 作为-01(s3)); (document-creation-time :before 袭击-01(s3)); (document-creation-time :before 表示-01(s3)); (document-creation-time :before 震惊-01(s3)); (document-creation-time :before 谴责-01(s3)); (document-creation-time :before 空袭-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 震惊-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (事件(s1) :same-entity 事件(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (地带(s1) :same-entity 地带(s3)); (document-creation-time :before 道歉-01(s4)); (document-creation-time :before 坚持-01(s4)) ... (156 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :place local-region; 遇袭-00 :aspect performance; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界" ... (33 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 袭击-01; 袭击-01; 袭击-01 :ARG1 车队; 车队 :possessor international-organization; 车队 :aspect performance; 袭击-01 :place local-region; 袭击-01 :aspect performance; armed-organization :mod country; 空袭-01 :quant 3; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024 ... (13 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :mod 人道; 人道; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 袭击-01 :mod 这场; 这场
  you have, the gold does not: None; None :ARG1 身亡-01; 工作者 :unit None; None; 工作者 :mod None; None; 车队 :part 工作者; 身亡-01 :mod None; None; None :ARG2 袭击-01; 袭击-01 :mod None; None; 袭击-01 :ARG1 车队; None :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: and; and :op1 宣布-01; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 人道; 行动-01 :mod 援助-01; 援助-01; 行动-01 :place local-region; name :op2 "地带"; 行动-01 :possessor international-organization; and :op2 指出-01; 指出-01 :ARG1 饶恕-01 ... (25 more)
  you have, the gold does not: None; None :op1 宣布-01; 暂停-01 :ARG0 international-organization; 暂停-01 :ARG1 行动; 行动; 行动 :possessor international-organization; 行动 :mod 援助; 援助; 援助 :mod None; None; 行动 :place 地带; 地带; 地带 :mod local-region; 宣布-01 :temporal 后 ... (24 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; and; and :op1 承认-01; 承认-01 :temporal 立刻; 立刻; and :op2 道歉-01; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 坚持-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 空袭-01; 空袭-01 :mod 这次; 这次 ... (17 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 承认-01; 承认-01 :mod None; None; None :op2 道歉-01; None :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; 坚持-01 :ARG1 None; None; None :ARG1 空袭-01; 空袭-01 :mod None ... (14 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01 :ARG1 event; event; event :name name; name :op3 "行动"; consecutive :op2 and; and; and :op1 予以-01; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; 爆发-01 :ARG1 war; war ... (6 more)
  you have, the gold does not: None; None :op1 发动-01; 发动-01 :ARG1 行动; 行动; 行动 :name name; None :op2 予以-01; 反击-01 :ARG0 country; 反击-01 :ARG1 armed-organization; 予以-01 :temporal 随即; 随即; None :op3 宣战-01; 宣战-01 :ARG1 armed-organization; None :op4 爆发-01; 爆发-01 :ARG1 战争 ... (3 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :ARG0 local-region; name :op2 "地带"; 饥荒 :mod 大; 大; 饥荒 :mod 人为; 人为; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :ARG1 local-region; 面临-01 :temporal 后; 后 ... (2 more)
  you have, the gold does not: None; None :ARG1 面临-01; 面临-01 :ARG0 地带; 地带; 地带 :mod local-region; 饥荒 :mod None; None; 饥荒 :mod None; None; 面临-01 :temporal None; None; None :ARG2 进行-01; 进行-01; 进行-01 :ARG0 country ... (4 more)
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01; 身亡-01 :ARG0 人员; 人员 :unit 名; 名; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG1 援助-01 ... (16 more)
  you have, the gold does not: None; None :ARG0 人员; 人员 :unit None; None; 人员 :mod None; None; 人员 :possessor international-organization; None :ARG1 international-organization; None; None :ARG2 name; name :op1 "UNRWA"; 提供-01 :ARG1 None; None; None :mod None ... (14 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "联合国"; name :op2 "国际法院"; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01 :ARG1 诉-00; 诉-00 ... (78 more)
  you have, the gold does not: None; None :op1 通过-01; 法官 :mod None; None; 法官 :mod None; None; 法官 :mod None; None; 审理-01 :ARG0 法官; 审理-01 :ARG1 None; None; None :ARG0 None; None; None :ARG1 None ... (47 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01; 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; 面临-01 :ARG0 local-region; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region ... (8 more)
  you have, the gold does not: None; None :ARG0 裁决; 裁决; 裁决 :mod None; None; None :ARG1 None; None; None :op1 None; None; None :polarity -; None :ARG1 local-region; None :ARG2 危机; 面临-01 :ARG1 饥荒; 饥荒 ... (12 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01; 报告-01 :ARG0 观察员; 观察员; have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "联合国"; 报告-01 :ARG1 死亡-01; 死亡-01; 死亡-01 :ARG0 or; or; or :op1 营养不良-01 ... (16 more)
  you have, the gold does not: None; None :ARG0 None; None; None :mod None; None; None :ARG1 None; None; None :op1 None; None; None :ARG1 None; None; None :ARG1 人; 人 :place local-region; None :mod None ... (17 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 international-organization; identity-91 :ARG2 组织; 组织; 创办-01 :ARG1 组织; 创办-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91 ... (42 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 international-organization; None :ARG2 None; None; None :mod None; None; 创办-01 :ARG1 None; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "安德烈斯"; individual-person :mod None ... (40 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; 开火-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前; 前 :op1 事发-01; 事发-01; 事发-01 :aspect performance; temporal-quantity :unit 天; 天 ... (26 more)
  you have, the gold does not: None; None :op1 开火-01; 狙击手 :possessor armed-organization; armed-organization :mod country; 汽车 :possessor international-organization; 开火-01 :temporal None; None; None :quant 2; None :unit None; None; None :mod None; None; None :op1 None; None ... (21 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01; 卸下-01 :ARG0 international-organization; 卸下-01 :ARG1 粮食; 粮食 :quant 约; 约; 约 :op1 100; 粮食 :unit 公吨; 公吨; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义 ... (24 more)
  you have, the gold does not: None; None :ARG0 international-organization; None :ARG1 粮食; 粮食 :quant None; None; None :op1 100; 粮食 :unit None; None; 粮食 :purpose None; None; None :mod None; None; None :source 货船; 港口 :mod None ... (15 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 前往-01; 前往-01 :ARG0 货车; 货车 :unit 辆; 辆; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 运送-01 :ARG1 物资; 物资; 物资 :mod 救援-01; 救援-01 ... (34 more)
  you have, the gold does not: None; None :ARG0 货车; 货车 :unit None; None; 货车 :possessor None; None; None :mod None; None; 运送-01 :ARG1 None; None; None :mod None; None; 护送-01 :ARG1 货车; 护送-01 :ARG0 None ... (22 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and; and :op1 卸下-01; 卸下-01 :ARG0 车队; 车队; 卸下-01 :ARG1 粮食; 粮食; and :op2 离开-01; 离开-01; 离开-01 :ARG0 车队; 离开-01 :ARG1 仓库; 仓库; 离开-01 :aspect performance ... (44 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 无人机; 无人机 :possessor military; military; military :name name; name :op1 "以军"; None :instrument None; None; None :mod None; None; None :mod None; None ... (34 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: and; and :op1 命中-01; 命中-01; 命中-01 :ARG0 导弹; 导弹; 命中-01 :ARG1 车; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 命中-01 :aspect performance; 命中-01 :temporal 后; 后 ... (29 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; None :ARG1 车; 车 :ord None; None; None :value 2; None :unit None; None; None :value 1; None :unit None; None :mod None ... (33 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01; 逃命-01 :aspect endeavor ... (45 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 移动-01; 移动-01 :goal s17x车; s17x车; s17x车 :ord None; None; None :value 3; None :unit None; None; None :value 3; None :unit None; None ... (42 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and; and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; distance-quantity ... (24 more)
  you have, the gold does not: None; None :op1 长-01; 长-01; 长-01 :ARG1 距离; 距离 :mod None; None; 距离 :mod None; None; 长-01 :ARG2 None; None; None :quant 2.43; None :unit None; None; 长-01 :mod None ... (21 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 ... (99 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 得到-01; 得到-01 :ARG0 military; military; military :name name; name :op1 "以军"; 得到-01 :ARG1 None; None; None :topic 人员; 人员 :unit None; None; 人员 :mod None ... (55 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01; 指出-01 :ARG0 international-organization; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01 :ARG0 标志; 标志; 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 印有-01 :ARG1 and; and; and :op1 车顶 ... (30 more)
  you have, the gold does not: None; None :ARG0 international-organization; None :ARG1 None; None; None :ARG1 发动-01; 发动-01 :ARG0 military; military; military :name name; name :op1 "以军"; 袭击-01 :ARG1 None; None; None :possessor international-organization; 发动-01 :mod None; None ... (22 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; organization; organization :name name; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process ... (61 more)
  you have, the gold does not: None; None :op1 进行-01; 进行-01; 进行-01 :ARG0 组织; 组织 :name name; 组织 :mod None; None; None :mod None; None; 进行-01 :ARG1 None; None; None :ARG1 None; None; 进行-01 :aspect performance ... (68 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and; and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity ... (24 more)
  you have, the gold does not: None; None :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 s22x位置; s22x位置; None :ARG1 s22x位置; None; None :ARG1 None; None; None :ord None; None; None :value 2; None :value 1; None :value 3 ... (24 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 道路; 地点 :place 道路; 地点; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity ... (57 more)
  you have, the gold does not: empty
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91; but-91 :op1 移送-01; 移送-01; 移送-01 :ARG0 organization; 移送-01 :ARG1 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization ... (22 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 organization; None :ARG1 工作者; 工作者 :unit None; None; 工作者 :mod None; None; 工作者 :possessor international-organization; None :ARG1 工作者; None; None :ARG1 None; None ... (21 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 遗体; 运-02 :ARG2 医院; 医院; 医院 :part 南部; 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 None; None; None :place local-region; local-region :mod None; None; None :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 遗体; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 外籍; 人员 :quant 6; 人员 :unit 名 ... (22 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :quant 6; None :unit None; None; None :mod None; None; None :mod None; None; None :mod None; None ... (21 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部; 南部 :part local-region; local-region ... (64 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 s27x人; s27x人; s27x人 :quant 1; None :part s27x人; None; None :ARG2 nationality; None :ARG1 nationality; None; None :ARG2 city; country :part city; country :mod None ... (45 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and; and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod nationality; 要求-01 :ARG1 调查-01; 调查-01; 调查-01 :ARG1 truth-value; truth-value ... (66 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; None :possessor None; None; None :mod None; None; None :nationality nationality; None :mod None; None :nationality nationality; name :op1 "美加"; None :possessor None ... (46 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 计划-01; 计划-01; 计划-01 :ARG0 international-organization; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 供应-01; 供应-01 :ARG1 粮食 ... (119 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 international-organization; None :ARG1 None; None; None :ARG0 international-organization; None :ARG1 None; None; None :ARG0 international-organization; None :ARG1 None; None; None :quant 340; None :unit None ... (79 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-affirmative 表示-01(s3)); (author :full-affirmative 发生-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)) ... (364 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 袭击-01(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (date-entity(s1) :overlap 提供-01(s1)); (author :full-affirmative 袭击-01(s1)); (document-creation-time :before 身亡-01(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (document-creation-time :before 暂停-01(s3)); (document-creation-time :before 指出-01(s3)); (document-creation-time :before 进行-01(s3)); (document-creation-time :before 饶恕-01(s3)); (document-creation-time :before 表示-01(s3)); (document-creation-time :before 谴责-01(s3)); (author :full-affirmative 进行-01(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (document-creation-time :before 道歉-01(s4)); (document-creation-time :before 坚持-01(s4)); (document-creation-time :before 导致-01(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (document-creation-time :before 发动-01(s5)); (date-entity(s5) :overlap 发动-01(s5)); (document-creation-time :before 爆发-01(s5)); (country(s4) :same-entity country(s5)); (document-creation-time :before 面临-01(s6)); (document-creation-time :before 进行-01(s6)); (country(s5) :same-entity country(s6)) ... (53 more)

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
        :ARG1 (s1p / 牌坊
            :mod (s1q / 贞孝)
            :mod (s1r / 节烈))
        :ARG2 (s1z / 种
            :quant 1
            :part-of s1p)
        :aspect state)
    :op2 (s1y / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化
                :mod (s1g / 古代
                    :mod (s1k / country
                        :name (s1n / name
                            :op1 "中国")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2h / have-reason-91
    :ARG2 (s2z / 制度
        :mod (s2j / 旌表
            :mod (s2b / 贞节))
        :possessor (s2k / 社会
            :mod (s2f / 封建)
            :mod (s2co / country
                :name (s2n / name
                    :op1 "中国"))))
    :ARG1 (s2i / identity-91
        :ARG1 (s2p / 牌坊
            :mod (s2q / 贞孝)
            :mod (s2r / 节烈))
        :ARG2 (s2c / 产物
            :ARG1-of (s2d / 衍生-01
                :ARG0 s2z
                :aspect performance))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG2 (s3k / 看重-01
        :ARG0 (s3c / 社会
            :mod (s3ch / country
                :name (s3n / name
                    :op1 "中国")))
        :ARG1 (s3d / and
            :op1 (s3e / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3g / 孝义))
        :mod (s3m / 非常)
        :temporal (s3t / 时代
            :mod (s3ft / 封建))
        :aspect state)
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3q / 贞孝)
            :mod (s3r / 节烈))
        :ARG2 (s3w / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :ARG0 (s3y / 女性)
                    :mod (s3z / 守节)
                    :mod (s3z2 / 守孝))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG2 (s4r / 不同-01
        :ARG0 (s4e / 事迹
            :mod (s4g / 生平)
            :possessor (s4q / 人士
                :mod (s4o / 每个)
                :ARG1-of (s4t / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state)
    :ARG1 (s4d / 区分-02
        :ARG1 (s4w / 牌坊
            :mod (s4x / 贞孝节烈))
        :ARG2 (s4a / and
            :op1 (s4b1 / 牌坊
                :mod (s4c1 / 贞节))
            :op2 (s4b2 / 牌坊
                :mod (s4c2 / 贞寿))
            :op3 (s4b3 / 牌坊
                :mod (s4c3 / 贞烈))
            :op4 (s4b4 / 牌坊
                :mod (s4c4 / 节孝))
            :op5 (s4b5 / 牌坊
                :mod (s4c5 / 节烈))
            :mod (s4e2 / 等))
        :mod (s4y / 亦)
        :mod (s4z / 会)
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5f / 制度
            :mod (s5g / 旌表
                :mod (s5h / 贞节)))
        :temporal (s5i / 早于
            :op1 (s5j / 秦代))
        :mod (s5k / 已经)
        :mod (s5l / 就)
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5m / 追溯-02
            :ARG0 (s5n / 记载
                :mod (s5o / 最)
                :mod (s5p / 早)
                :topic (s5q / 牌坊
                    :mod (s5r / 贞孝)
                    :mod (s5s / 节烈)))
            :ARG1 (s5t / 明代)
            :aspect performance)
        :op2 (s5u / 得到-01
            :ARG0 (s5v / 牌坊
                :mod (s5w / 贞孝节烈))
            :ARG1 (s5x / 保证
                :mod (s5y / 法制))
            :temporal (s5z / 年间
                :mod (s5aa / 明代))
            :mod (s5ab / 亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6e / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6q / 贞孝节烈))
    :temporal (s6d / 代
        :quant 2
        :mod (s6t / 明清))
    :place (s6l / 地
        :mod (s6k / 各)
        :part-of (s6c / country
            :name (s6n / name
                :op1 "中国")))
    :manner (s6m / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 政府
            :mod (s7h / 当局))
        :ARG1 (s7j / 银两)
        :purpose (s7k / 兴建-01
            :ARG1 (s7l / 牌坊
                :mod (s7m / 贞孝)
                :mod (s7n / 节烈))
            :aspect performance)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7r / 种
        :quant 1
        :part-of (s7s / 方法
            :quant 3
            :ARG1-of (s7t / 表扬-01
                :ARG0 (s7u / 朝廷)
                :ARG1 (s7v / 旌表
                    :mod (s7w / 贞节))
                :aspect habitual)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-reason-91
    :ARG2 (s8r / 达到-01
        :polarity -
        :ARG1 (s8e / 效果
            :purpose (s8f / 彰显-01
                :ARG1 (s8g / 守节
                    :mod (s8j / 守孝))
                :aspect performance))
        :cause (s8x / 有限-01
            :ARG0 (s8d / 数目
                :possessor (s8b / 银两
                    :ARG1-of (s8p / 拨发-01
                        :ARG0 (s8q / 当局
                            :mod (s8ca / 清代))
                        :mod (s8cb / 最后)
                        :purpose (s8t / 建-01
                            :ARG1 (s8u / 牌坊)
                            :aspect process)
                        :aspect performance)))
            :aspect state)
        :aspect performance)
    :ARG1 (s8sh / 设-01
        :ARG1 (s8jz / 节孝祠)
        :ARG3 (s8l / 地
            :mod (s8m / 各)
            :part-of (s8c / country
                :name (s8n / name
                    :op1 "中国")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9i / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9h / 北洋))
    :ARG1 (s9j / 旌表
        :mod (s9k / 贞节))
    :mod (s9m / 仍)
    :temporal (s9b / 后
        :op1 (s9l / 建立-01
            :ARG1 (s9c / country
                :name (s9n / name
                    :op1 "中华民国"))
            :aspect performance))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10c / 遭到-01
        :ARG1 (s10d / 冲击-01
            :ARG0 (s10e / and
                :op1 (s10f / 解放-01
                    :ARG1 (s10w / 女性))
                :op2 (s10g / 倡议
                    :mod (s10h / 平等
                        :mod (s10i / 男女))))
            :ARG1 (s10x / 习惯
                :mod (s10y / 风俗)))
        :cause (s10q / 引发-01
            :ARG0 (s10r / 运动
                :mod (s10o / 新文化))
            :ARG1 s10e
            :aspect performance)
        :mod (s10k / 即)
        :mod (s10j2 / 不久)
        :aspect performance)
    :ARG2 (s10z / 要求-02
        :ARG1 s10w
        :ARG2 (s10v / 恪守-01
            :ARG0 s10w
            :ARG1 (s10u / 贞节))
        :aspect habitual))

# ::snt 11
# sentence level graph:
(s11d / 废除-01
    :ARG0 (s11a / 国民政府)
    :ARG1 (s11b / 旌表
        :mod (s11c / 贞节))
    :temporal (s11e / 后
        :op1 (s11f / 执政-01
            :ARG0 s11a
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12k / 考查-01
    :ARG0 (s12g / 文物局
        :mod (s12h / 衡阳县
            :part-of (s12i / province
                :name (s12nm / name
                    :op1 "湖南省"))))
    :ARG1 (s12f / 发现-01
        :ARG0 s12g
        :ARG1 (s12n / 牌坊
            :quant 1
            :unit (s12o / 座)
            :mod (s12p / 贞孝)
            :mod (s12q / 节烈)
            :mod (s12r / 最后)
            :ARG1-of (s12s / 存在-01
                :ARG0 (s12t / country
                    :name (s12y / name
                        :op1 "中国"))
                :mod (s12u / 现)
                :aspect state)
            :ARG1-of (s12v / 考证-01
                :ARG1 (s12w / 时间)
                :mod (s12x / 可)
                :aspect state)))
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13wz / 位于-01
        :ARG0 (s13p / 牌坊
            :mod (s13q / 这))
        :ARG1 (s13v / 村
            :mod (s13u / 柳树)
            :part-of (s13t / 镇
                :mod (s13s / 台源)
                :part-of (s13o / 县
                    :mod (s13n / 该))))
        :aspect state)
    :op2 (s13i / identity-91
        :ARG1 s13p
        :ARG2 (s13j / 建-01
            :ARG0 (s13k / 村民
                :mod (s13l / 当地))
            :ARG1 s13p
            :purpose (s13x / individual-person
                :name (s13y / name
                    :op1 "廖黄氏")
                :mod (s13z / 寡妇
                    :mod (s13za / 守节)))
            :temporal (s13w / date-entity
                :year 1921)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14fp / 放上-01
        :ARG1 (s14sb / 石匾)
        :place (s14p / 牌坊)
        :aspect performance)
    :op2 (s14kz / 刻有-01
        :ARG1 s14sb
        :ARG2 (s14zi / 字
            :quant 4
            :ARG1-of (s14tx / 题写-01
                :ARG0 (s14xu / individual-person
                    :name (s14n / name
                        :op1 "徐世昌")
                    :ARG1-of (s14rr / have-org-role-92
                        :ARG2 (s14cn / country
                            :name (s14nn / name
                                :op1 "中华民国"))
                        :ARG3 (s14zz / 总统
                            :mod (s14da / 大)
                            :ord (s14ord / ordinal-entity
                                :value 2
                                :unit (s14u / 任)))))
                :ARG1 (s14str / string-entity
                    :value "节励松筠")
                :aspect performance))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15bt / but-91
    :ARG1 (s15b / 不同-01
        :ARG0 (s15f / 形式
            :mod (s15g / 建筑))
        :cause (s15h / 地区
            :mod (s15i / 各))
        :mod (s15j / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15k / identity-91
            :ARG1 s15f
            :ARG2 (s15n / 形式
                :mod (s15o / 牌楼))
            :mod (s15p / 一般)
            :aspect state)
        :op2 (s15q / identity-91
            :ARG1 (s15r / 建筑
                :mod (s15s / 少数))
            :ARG2 (s15t / 形式
                :mod (s15u / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16id / identity-91
        :ARG1 (s16zi / 字
            :quant 4
            :mod (s16da / 大)
            :ARG1-of (s16cy / 常用-01
                :mod (s16sh / 上面)
                :aspect habitual))
        :ARG2 (s16st / string-entity
            :value "钦旌节孝")
        :mod (s16dn / 等)
        :aspect state)
    :op2 (s16or / or
        :op1 (s16rec / 记载-01
            :ARG0 (s16th / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s16sj / 事迹
                :mod (s16jf / 节妇)
                :mod (s16zl / 资料
                    :mod (s16xj / 相)))
            :aspect state)
        :op2 (s16fu / 附-01
            :ARG1 (s16dl / 诗句
                :mod (s16dui / 对联)
                :mod (s16xg / 相关))
            :ARG2 (s16lc / 两侧)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17hc / have-condition-91
    :ARG1 (s17xj / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17q / 贞孝节烈))
        :aspect performance)
    :ARG2 (s17de / 得到-01
        :ARG0 s17p
        :ARG1 (s17zz / 准许
            :mod (s17o / 官方))
        :mod (s17m / 必须)
        :aspect habitual))

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18kz / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18gf / 地方))
        :ARG1 (s18cx / 程序
            :mod (s18jz / 建造-01
                :aspect process))
        :aspect state)
    :op2 (s18bg / 报告-01
        :ARG0 s18g
        :ARG2 (s18dz / 督抚
            :mod (s18zs / 直省))
        :temporal (s18hz / 后
            :op1 (s18zh / 查访-01
                :ARG0 s18g
                :aspect performance))
        :aspect performance)
    :op3 (s18sh / 上报-01
        :ARG2 (s18lb / 礼部)
        :ARG1 (s18qq / 请-01
            :ARG1 (s18jb / 旌表)
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府
            :mod (s19h / 北洋))
        :ARG1 (s19ka / 旌表
            :mod (s19kb / 贞节)
            :ARG1 (s19kc / 人
                :ARG1-of (s19kd / 褒扬-01
                    :aspect performance)))
        :ARG2 (s19jb / 建-01
            :ARG1 (s19jx / 坊)
            :aspect performance)
        :temporal (s19sq / 时期
            :mod s19g)
        :aspect performance)
    :op2 (s19z2 / 撰写-01
        :ARG0 (s19o / 官员
            :mod (s19p / 地方))
        :ARG1 (s19q / 碑文)
        :mod (s19r / 亦)
        :mod (s19s / 会)
        :mod (s19t / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20z / 撰写-01
    :ARG0 (s20h / individual-person
        :name (s20n / name
            :op1 "黄绶")
        :ARG1-of (s20r / have-org-role-92
            :ARG2 (s20d / 检察厅
                :mod (s20e / 高等)
                :mod (s20f / 四川))
            :ARG3 (s20g / 检察长)))
    :ARG1 (s20c / 碑文)
    :purpose (s20y / individual-person
        :name (s20nm / name
            :op1 "牛萧福贞")
        :mod (s20w / 寡妇)
        :ARG1-of (s20v / 惨死-01
            :place (s20um / city
                :name (s20un / name
                    :op1 "成都"))
            :aspect performance))
    :temporal (s20t / 民国
        :year "十三"
        :month "十一")
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21y / 有-03
        :ARG0 (s21d / 地区
            :mod (s21e / 台金))
        :ARG1 (s21n / 牌坊
            :mod (s21o / 至少)
            :quant 10
            :unit (s21p / 座)
            :mod (s21q / 贞孝)
            :mod (s21s / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21j / 坊
            :mod (s21k / 节孝)
            :possessor (s21x / individual-person
                :name (s21xn / name
                    :op1 "邱良功"))
            :ARG1-of (s21w / 位于-01
                :ARG1 (s21z / county
                    :name (s21zn / name
                        :op1 "金门"
                        :op2 "县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21h / 国定))
        :mod (s21i / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22bh / 包括-01
    :ARG0 (s22o / 牌坊
        :mod (s22p / 其他)
        :mod (s22q / 有名)
        :mod (s22r / 贞孝)
        :mod (s22s / 节烈))
    :ARG1 (s22a / and
        :op1 (s22b / 贞孝坊
            :mod (s22c / 林氏)
            :ARG1-of (s22d / 位于-01
                :ARG1 (s22e / city-district
                    :name (s22f / name
                        :op1 "大甲区")
                    :part-of (s22g / city
                        :name (s22h / name
                            :op1 "台中市")))
                :aspect state))
        :op2 (s22i / 节孝坊
            :mod (s22j / 黄氏)
            :ARG1-of (s22k / 位于-01
                :ARG1 (s22l / park
                    :name (s22m / name
                        :op1 "二二八"
                        :op2 "和平"
                        :op3 "纪念"
                        :op4 "公园")
                    :part-of (s22n / city
                        :name (s22x / name
                            :op1 "台北市")))
                :mod (s22y / 内)
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23b / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23nm / name
            :op1 "厦门"
            :op2 "晚报"))
    :ARG1 (s23a / and
        :op1 (s23y1 / 有-03
            :ARG0 (s23c / city
                :name (s23cn / name
                    :op1 "厦门市")
                :part-of (s23p / province
                    :name (s23pn / name
                        :op1 "福建省")))
            :ARG1 (s23bq / 牌坊
                :quant 11
                :unit (s23u / 座)
                :mod (s23v / 总共)
                :mod (s23w / 贞孝)
                :mod (s23x / 节烈))
            :mod (s23z / 现在)
            :mod (s23zz / 还)
            :aspect state)
        :op2 (s23y2 / 有-03
            :ARG0 (s23q / province
                :name (s23qn / name
                    :op1 "湖南省"))
            :ARG1 (s23r / 牌坊
                :quant 1
                :unit (s23s / 座)
                :mod (s23t2 / 至少))
            :mod (s23m / 则)
            :aspect state))
    :temporal (s23t / date-entity
        :year 2013)
    :mod (s23g / 根据)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24p / 社会
        :mod (s24q / 现代))
    :ARG1 (s24i / identity-91
        :ARG1 (s24b / 束缚-01
            :ARG0 (s24c / 牌坊
                :mod (s24d / 贞节))
            :ARG1 (s24e / 自由
                :possessor (s24f / 女子))
            :aspect state)
        :ARG2 (s24h / 糟粕
            :possessor (s24j / 社会
                :mod (s24k / 封建)))
        :aspect state)
    :mod (s24m / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25a / 学者
        :mod (s25b / 现代))
    :mod (s25c / 亦)
    :ARG1 (s25d / and
        :op1 (s25e / identity-91
            :ARG1 (s25f / 牌坊
                :mod (s25g / 贞节))
            :ARG2 (s25h / 工具
                :purpose (s25j / 炫耀-01
                    :ARG0 (s25k / 人家
                        :mod (s25l / 大户)
                        :mod (s25m / 富有))
                    :ARG1 (s25n / 地位
                        :mod (s25o / 显赫)
                        :possessor s25k)
                    :aspect performance))
            :mod (s25i / 其实)
            :aspect state)
        :op2 (s25p / 进行-01
            :polarity -
            :ARG0 s25k
            :ARG1 (s25q / 关怀-01
                :ARG0 s25k
                :ARG1 (s25r2 / 妇女
                    :mod (s25s / 守节))
                :mod (s25t / 真正)
                :aspect performance)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (s1i :overlap s1y)
        (document-creation-time :overlap s2i)
        (s2i :before s2d)
        (document-creation-time :overlap s3i)
        (s3i :before s3k)
        (s3i :overlap s3b)
        (document-creation-time :overlap s4d)
        (s4d :overlap s4r)
        (s4d :overlap s4t)
        (document-creation-time :overlap s5e)
        (s5e :overlap s5m)
        (s5m :overlap s5u)
        (document-creation-time :before s5t)
        (s5t :contained s5m)
        (document-creation-time :before s5z)
        (s5z :contained s5u)
        (document-creation-time :before s5i)
        (document-creation-time :before s6e)
        (document-creation-time :before s6d)
        (s6d :contained s6e)
        (document-creation-time :overlap s7i)
        (document-creation-time :before s7q)
        (s7q :contained s7b)
        (s7b :overlap s7k)
        (s7i :overlap s7t)
        (document-creation-time :before s8sh)
        (s8sh :before s8r)
        (s8r :overlap s8x)
        (s8x :before s8p)
        (s8p :overlap s8t)
        (s8r :overlap s8f)
        (document-creation-time :before s9i)
        (s9i :before s9l)
        (document-creation-time :before s9b)
        (s9b :overlap s9i)
        (document-creation-time :before s10c)
        (s10c :overlap s10d)
        (s10c :before s10q)
        (s10c :overlap s10f)
        (s10c :overlap s10z)
        (s10z :overlap s10v)
        (document-creation-time :before s11d)
        (s11d :before s11f)
        (document-creation-time :before s11e)
        (s11e :overlap s11d)
        (document-creation-time :before s12d)
        (s12d :contained s12f)
        (s12f :overlap s12k)
        (document-creation-time :overlap s12s)
        (s12s :overlap s12v)
        (document-creation-time :overlap s13wz)
        (s13wz :overlap s13i)
        (document-creation-time :before s13w)
        (s13w :contained s13j)
        (document-creation-time :before s14fp)
        (s14fp :overlap s14kz)
        (s14kz :before s14tx)
        (document-creation-time :overlap s15b)
        (s15b :overlap s15k)
        (s15b :overlap s15q)
        (document-creation-time :overlap s16id)
        (s16id :overlap s16cy)
        (document-creation-time :overlap s16rec)
        (document-creation-time :overlap s16fu)
        (document-creation-time :overlap s17de)
        (s17de :overlap s17xj)
        (document-creation-time :overlap s18kz)
        (s18kz :overlap s18jz)
        (s18sh :before s18bg)
        (s18bg :before s18zh)
        (s18sh :overlap s18qq)
        (document-creation-time :overlap s18hz)
        (s18hz :overlap s18bg)
        (document-creation-time :before s19sq)
        (s19sq :contained s19y)
        (s19y :overlap s19kd)
        (s19y :overlap s19jb)
        (s19sq :contained s19z2)
        (document-creation-time :before s20t)
        (s20t :contained s20z)
        (s20z :before s20v)
        (document-creation-time :overlap s21y)
        (s21y :overlap s21w)
        (document-creation-time :before s21l)
        (document-creation-time :overlap s22bh)
        (s22bh :overlap s22d)
        (s22bh :overlap s22k)
        (document-creation-time :before s23t)
        (s23t :contained s23b)
        (document-creation-time :overlap s23y1)
        (s23y1 :overlap s23y2)
        (document-creation-time :overlap s24r)
        (s24r :overlap s24i)
        (s24i :overlap s24b)
        (document-creation-time :overlap s25r)
        (s25r :overlap s25e)
        (s25e :overlap s25j)
        (s25e :overlap s25p)
        (s25p :overlap s25q))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1y)
        (author :full-affirmative s2i)
        (author :full-affirmative s2d)
        (author :full-affirmative s3k)
        (author :full-affirmative s3i)
        (author :full-affirmative s3b)
        (author :full-affirmative s4r)
        (author :full-affirmative s4d)
        (author :full-affirmative s4t)
        (author :full-affirmative s5e)
        (author :full-affirmative s5m)
        (author :full-affirmative s5u)
        (author :full-affirmative s6e)
        (author :full-affirmative s7i)
        (author :full-affirmative s7b)
        (author :full-affirmative s7k)
        (author :full-affirmative s7t)
        (author :full-negative s8r)
        (author :full-affirmative s8sh)
        (author :full-affirmative s8x)
        (author :full-affirmative s8p)
        (author :full-affirmative s8t)
        (author :full-affirmative s8f)
        (author :full-affirmative s9i)
        (author :full-affirmative s9l)
        (author :full-affirmative s10c)
        (author :full-affirmative s10d)
        (author :full-affirmative s10q)
        (author :full-affirmative s10f)
        (author :full-affirmative s10z)
        (author :full-affirmative s10v)
        (author :full-affirmative s11d)
        (author :full-affirmative s11f)
        (author :full-affirmative s12k)
        (author :full-affirmative s12f)
        (author :full-affirmative s12s)
        (author :neutral-affirmative s12v)
        (author :full-affirmative s13wz)
        (author :full-affirmative s13i)
        (author :full-affirmative s13j)
        (author :full-affirmative s14fp)
        (author :full-affirmative s14kz)
        (author :full-affirmative s14tx)
        (author :full-affirmative s15b)
        (author :full-affirmative s15k)
        (author :full-affirmative s15q)
        (author :full-affirmative s16id)
        (author :full-affirmative s16cy)
        (author :neutral-affirmative s16rec)
        (author :full-affirmative s16fu)
        (author :full-affirmative s17de)
        (author :full-affirmative s17xj)
        (author :full-affirmative s18kz)
        (author :full-affirmative s18jz)
        (author :full-affirmative s18bg)
        (author :full-affirmative s18zh)
        (author :full-affirmative s18sh)
        (author :full-affirmative s18qq)
        (author :full-affirmative s19y)
        (author :full-affirmative s19kd)
        (author :full-affirmative s19jb)
        (author :full-affirmative s19z2)
        (author :full-affirmative s20z)
        (author :full-affirmative s20v)
        (author :full-affirmative s21y)
        (author :full-affirmative s21w)
        (author :full-affirmative s21l)
        (author :full-affirmative s22bh)
        (author :full-affirmative s22d)
        (author :full-affirmative s22k)
        (author :full-affirmative s23b)
        (author :full-affirmative s23y1)
        (author :full-affirmative s23y2)
        (author :full-affirmative s24r)
        (author :full-affirmative s24i)
        (author :full-affirmative s24b)
        (author :full-affirmative s25r)
        (author :full-affirmative s25e)
        (author :full-affirmative s25j)
        (author :full-negative s25p)
        (author :full-negative s25q))
    :coref ((s1p :same-entity s2p)
        (s1p :same-entity s3p)
        (s1p :same-entity s4w)
        (s1p :same-entity s5q)
        (s1p :same-entity s5v)
        (s1p :same-entity s6p)
        (s1p :same-entity s7l)
        (s1p :same-entity s8u)
        (s1p :same-entity s12n)
        (s1p :same-entity s13p)
        (s13p :same-entity s14p)
        (s1p :same-entity s17p)
        (s1p :same-entity s23bq)
        (s2k :same-entity s3c)
        (s7h :same-entity s8q))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1and / and
    :op1 (s1a / identity-91
        :ARG1 (s1p / 牌坊 :mod (s1j / 节烈 :mod 贞孝))
        :ARG2 (s1k / 种 :quant 1 :part-of (s1b / 牌坊))
        :aspect state)
    :op2 (s1c / identity-91
        :ARG1 s1p
        :ARG2 (s1d / 产物 :mod 文化 :mod (s1g / 古代 :mod (s1h / country :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2r / have-reason-91
    :ARG1 (s2i / identity-91
        :ARG1 (s2p / 牌坊 :mod (s2j / 节烈 :mod 贞孝))
        :ARG2 (s2d / 产物 :ARG1-of (s2v / 衍生-01 :aspect performance))
        :aspect state)
    :ARG2 (s2z / 制度 :mod 旌表 :mod 贞节 :possessor (s2y / 社会 :mod 封建 :mod (s2x / country :name (s2xn / name :op1 "中国")))))

# ::snt 3
# sentence level graph:
(s3r / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊 :mod (s3j / 节烈 :mod 贞孝))
        :ARG2 (s3w / 奖励 :ARG1-of (s3u / 用于-01
            :ARG2 (s3v / 表扬-01
                :ARG1 (s3x / 行为 :mod (s3y / 守节-01 :ARG0 (s3f / 女性) :aspect state) :mod (s3q / 守孝-00 :ARG0 s3f :aspect state))
                :aspect performance)
            :aspect state))
        :mod 则
        :aspect state)
    :ARG2 (s3e / 看重-01
        :ARG0 (s3k / 社会 :mod (s3l / country :name (s3m / name :op1 "中国")) :temporal (s3n / 时代 :mod 封建))
        :ARG1 (and :op1 (s3o / 贞操 :possessor (s3t / 妇女)) :op2 孝义)
        :mod 非常
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4p / 牌坊 :mod 贞孝节烈)
        :ARG2 (s4a / and :op1 贞节 :op2 贞寿 :op3 贞烈 :op4 节孝 :op5 节烈 :mod (s4e / 等))
        :mod 亦
        :mod 会
        :aspect habitual)
    :ARG2 (s4c / 不同-01
        :ARG0 (s4f / 事迹 :mod 生平 :possessor (s4k / 人士 :mod 每个 :ARG1-of (s4l / 表扬-01 :aspect performance)))
        :mod 均
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5q / 制度 :mod 旌表 :mod 贞节)
        :temporal (s5v / 早于 :op1 (s5w / 秦代))
        :mod 已经
        :mod 就
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5r / 追溯-02
            :ARG0 (s5g / 记载 :mod 最 :mod 早 :topic (s5p / 牌坊 :mod (s5j / 节烈 :mod 贞孝)))
            :ARG1 (s5ming / 明代)
            :mod 则
            :aspect performance)
        :op2 (s5h / 得到-01
            :ARG0 s5p
            :ARG1 (s5k / 保证 :mod 法制)
            :mod 亦
            :temporal (s5n / 年间 :op1 (s5m / 明代))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊 :mod 贞孝节烈)
    :temporal (s6d / 代 :quant 2 :mod 明清)
    :place (s6l / 地 :mod 各 :part-of (s6c / country :name (s6n / name :op1 "中国")))
    :mod 大肆
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-00
        :ARG0 (s7g / 政府 :mod 当局)
        :ARG1 (s7y / 银两)
        :purpose (s7z / 兴建-01 :ARG1 (s7p / 牌坊 :mod (s7j / 节烈 :mod 贞孝)) :aspect performance)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7k / 种 :quant 1 :mod 其中 :part-of (s7f / 方法 :quant 3 :unit (种) :purpose (s7m / 表扬-01 :ARG1 (s7n / 旌表 :mod 贞节) :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-reason-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8k / 当局 :mod 清代)
        :ARG1 (s8n / 节孝祠)
        :place (s8l / 地 :mod 各 :part-of (s8c / country :name (s8cn / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8r / have-cause-91
        :ARG1 (s8q / 达到-01
            :polarity -
            :ARG0 s8k
            :ARG1 (s8e / 效果 :ARG1-of (s8w / 彰显-00 :ARG1 (and :op1 (s8g2 / 守节-01 :aspect state) :op2 (s8g3 / 守孝-00 :aspect state)) :aspect state))
            :mod 最后
            :aspect performance)
        :ARG2 (s8f / 有限-01
            :ARG0 (s8g / 数目 :possessor (s8b / 银两 :ARG1-of (s8t / 拨发-00 :ARG0 s8k :purpose (s8u / 建-01 :ARG1 (s8p / 牌坊) :aspect performance) :aspect performance)))
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9e / 实行-01
    :ARG0 (s9g / 政府 :mod 北洋)
    :ARG1 (s9r / 旌表 :mod 贞节)
    :mod 仍
    :temporal (s9h / 后 :op1 (s9b / 建立-01 :ARG1 (s9c / country :name (s9cn / name :op1 "中华民国")) :aspect performance))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10r / have-cause-91
    :ARG1 (s10c / 遭到-01
        :ARG0 (s10k / 习惯 :mod 风俗 :ARG1-of (s10q / 要求-02 :ARG1 (s10w / 女性) :ARG2 (s10x / 恪守-00 :ARG0 s10w :ARG1 (s10y / 贞节) :aspect state) :aspect state))
        :ARG1 (s10z / 冲击)
        :mod 但
        :mod 即
        :temporal (s10t / 不久)
        :aspect performance)
    :ARG2 (s10p / 引发-01
        :ARG0 (s10n / 运动 :mod 新文化)
        :ARG1 (and :op1 (s10f / 解放 :mod 女性) :op2 (s10g / 倡议 :mod (s10h / 平等 :mod 男女)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11d / 废除-01
    :ARG0 (s11g / 政府 :mod 国民)
    :ARG1 (s11r / 旌表 :mod 贞节)
    :temporal (s11h / 后 :op1 (s11e / 执政-01 :ARG0 s11g :aspect state))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12c / 考查-01
    :ARG0 (s12w / 文物局 :mod (s12x / 衡阳县 :part-of (s12y / province :name (s12yn / name :op1 "湖南省")) :part-of (s12z / country :name (s12zn / name :op1 "中华" :op2 "人民" :op3 "共和国")))
    :ARG1 (s12f / 发现-01
        :ARG0 s12w
        :ARG1 (s12p / 牌坊 :mod (s12j / 节烈 :mod 贞孝) :quant 1 :unit (s12g / 座) :mod 最后 :place (s12c2 / country :name (s12cn / name :op1 "中国")) :ARG1-of (s12k / 考证-00 :mod 可 :ARG1 (s12t / 时间) :aspect state)))
        :aspect performance)
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 位于-01
        :ARG0 (s13p / 牌坊 :mod (s13x / 这) :quant 1 :unit (s13g / 座))
        :ARG1 (s13v / 村 :mod 柳树 :part-of (s13t / 镇 :mod 台源 :part-of (s13u / 县 :mod 该)))
        :aspect state)
    :op2 (s13c / identity-91
        :ARG1 s13p
        :ARG2 (s13d / 建-01
            :ARG0 (s13m / 村民 :mod 当地)
            :ARG1 s13p
            :purpose (s13f / 守节-01 :ARG0 (s13w / individual-person :name (s13wn / name :op1 "廖黄氏") :mod (s13q / 寡妇)) :aspect state)
            :temporal (s13y / date-entity :year 1921)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 放上-01 :ARG1 (s14c / 石匾) :goal (s14d / 牌坊) :aspect performance)
    :op2 (s14e / 刻有-01
        :ARG1 s14c
        :ARG2 (s14g / 字 :quant 4 :ARG1-of (s14h / 题写-01
            :ARG0 (s14i / individual-person :name (s14j / name :op1 "徐世昌") :ARG1-of (s14k / have-org-role-92 :ARG2 (s14l / country :name (s14m / name :op1 "中华民国")) :ARG3 (s14n / 总统 :mod 大 :ord (s14o / ordinal-entity :value 2 :unit 任))))
            :ARG1 (s14p / string-entity :value "节励松筠")
            :aspect performance))
        :mod 则
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15c / 不同-01
        :ARG0 (s15f / 形式 :mod 建筑)
        :cause (s15d / 因应-00 :ARG0 s15f :ARG1 (地区 :mod 各) :aspect performance)
        :mod 略
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15g / identity-91 :ARG1 s15f :ARG2 (s15h / 形式 :mod 牌楼) :mod 一般 :aspect state)
        :op2 (s15i / identity-91 :ARG1 (s15k / 建筑 :mod 少数) :ARG2 (s15j / 形式 :mod 墓碑) :mod 则 :aspect state)))

# ::snt 16
# sentence level graph:
(s16t / and
    :op1 (s16i / identity-91
        :ARG1 (s16f / 字 :quant 4 :mod 大 :place (s16g / 上面) :ARG1-of (s16h / 常用-01 :aspect habitual))
        :ARG2 (s16j / and :op1 钦 :op2 旌 :op3 节 :op4 孝 :mod (s16e / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :place (s16d / 下 :mod 其)
            :ARG1 (s16k / 事迹 :mod (s16m / 资料 :mod 相 :mod 节妇))
            :mod 可能
            :aspect performance)
        :op2 (s16p / 附-00
            :ARG1 (s16q / 诗句 :mod 对联 :mod 相关)
            :place (s16z / 侧 :quant 2)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17b / 兴建-01 :ARG1 (s17p / 牌坊 :mod 贞孝节烈) :aspect performance)
    :ARG2 (s17g / 得到-01
        :ARG0 s17p
        :ARG1 (s17k / 准许-01 :ARG0 (s17o / 官方) :ARG1 s17p :ARG2 s17b :aspect performance)
        :mod 必须
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18k / consecutive
    :op1 (s18a / 掌控-01 :ARG0 (s18b / 官 :mod 地方) :ARG1 (s18c / 程序 :mod 建造) :aspect state)
    :op2 (s18d / 报告-01
        :ARG0 s18b
        :ARG2 (s18e / 督抚 :mod 直省)
        :temporal (s18f / 后 :op1 (s18g / 查访-01 :ARG0 s18b :aspect performance))
        :aspect performance)
    :op3 (s18h / 上报-00
        :ARG0 s18b
        :ARG2 (s18j / 礼部)
        :purpose (s18i / 奏请-00 :ARG1 (s18l / 旌表) :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01
        :ARG0 (s19g / 政府 :mod 北洋)
        :ARG1 (s19n / and
            :op1 (s19p / 人 :mod (旌表 :mod 贞节) :ARG1-of (s19r / 褒扬-00 :aspect performance))
            :op2 (s19f / 家属))
        :ARG2 (s19w / and
            :op1 (s19x / 建-01 :ARG0 (s19y / 同乡) :ARG1 (s19z / 坊) :aspect performance)
            :op2 (s19u / 立-00 :ARG0 s19y :ARG1 (s19v / 碑) :aspect performance))
        :temporal (s19t / 时期 :mod s19g)
        :aspect state)
    :op2 (s19o / 撰-00
        :ARG0 (s19c / 官员 :mod 地方)
        :ARG1 (s19d / 碑文)
        :mod 亦
        :mod 会
        :mod 亲
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20w / 撰写-00
    :ARG0 (s20g / individual-person :name (s20gn / name :op1 "黄绶") :ARG1-of (s20h / have-org-role-92 :ARG2 (s20i / 检察厅 :mod 高等 :part-of (s20x / province :name (s20xn / name :op1 "四川"))) :ARG3 (s20j / 检察长)))
    :ARG1 (s20k / 碑文)
    :purpose (s20p / individual-person :name (s20pn / name :op1 "牛萧福贞") :mod 寡妇 :ARG1-of (s20q / 惨死-00 :place (s20c / city :name (s20cn / name :op1 "成都")) :aspect performance))
    :temporal (s20t / 民国 :year 十三 :mod (s20m / 月 :quant 11))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / exist-91
        :ARG1 (s21c / 内 :op1 (s21d / 地区 :mod 台金))
        :ARG2 (s21e / 牌坊 :mod 至少 :quant 10 :unit (座) :mod (节烈 :mod 贞孝))
        :aspect state)
    :op2 (s21f / 列为-01
        :ARG1 (s21g / 坊 :mod 节孝 :possessor (s21h / 母 :possessor (s21i / individual-person :name (s21in / name :op1 "邱良功"))))
        :ARG2 (s21r / 古迹 :mod 国定)
        :mod 更
        :aspect performance)
    :op3 (s21q / 位于-01 :ARG0 s21g :ARG1 (s21k / county :name (s21kn / name :op1 "金门" :op2 "县")) :aspect state))

# ::snt 22
# sentence level graph:
(s22a / 包括-01
    :ARG0 (s22b / 牌坊 :mod 其他 :mod 有名 :mod (s22n / 节烈 :mod 贞孝))
    :ARG1 (s22c / and
        :op1 (s22d / 坊 :mod 贞孝 :possessor (s22e / family :name (s22en / name :op1 "林氏")) :ARG1-of (s22f / 位于-01 :ARG1 (s22g / city-district :name (s22gn / name :op1 "大甲区") :part-of (s22h / city :name (s22hn / name :op1 "台中市"))) :aspect state))
        :op2 (s22i / 坊 :mod 节孝 :possessor (s22j / family :name (s22jn / name :op1 "黄氏")) :ARG1-of (s22k / 位于-01 :ARG1 (s22l / 内 :op1 (s22m / park :name (s22mn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园") :part-of (s22o / city :name (s22on / name :op1 "台北市"))))  :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / exist-91
        :ARG1 (s23c / 内 :op1 (s23d / city :name (s23dn / name :op1 "厦门市") :part-of (s23e / province :name (s23en / name :op1 "福建省"))))
        :ARG2 (s23f / 牌坊 :quant 11 :unit (座) :mod 总共 :mod (s23g / 节烈 :mod 贞孝))
        :source (s23r / 报道 :source (s23s / newspaper :name (s23sn / name :op1 "厦门" :op2 "晚报")) :temporal (s23t / date-entity :year 2013))
        :temporal (s23u / 现在)
        :mod 还
        :aspect state)
    :op2 (s23h / exist-91
        :ARG1 (s23i / province :name (s23in / name :op1 "湖南省"))
        :ARG2 (s23j / 牌坊 :quant 1 :unit (座))
        :mod 至少
        :mod 则
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24c / 社会 :mod 现代)
    :ARG1 (s24i / identity-91
        :ARG1 (s24b / 束缚-01 :ARG0 (s24d / 牌坊 :mod 贞节) :ARG1 (s24e / 自由 :possessor (s24f / 女子)) :aspect state)
        :ARG2 (s24g / 糟粕 :possessor (s24h / 社会 :mod 封建))
        :aspect state)
    :mod 普遍
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 认为-01
        :ARG0 (s25c / 学者 :mod 现代)
        :ARG1 (s25d / identity-91
            :ARG1 (s25e / 牌坊 :mod 贞节)
            :ARG2 (s25f / 工具 :purpose (s25g / 炫耀-01
                :ARG0 (s25h / 人家 :mod 大户 :ARG1-of (s25i / 富有-01 :aspect state))
                :ARG1 (s25j / 地位 :mod 显赫 :possessor s25h)
                :aspect state))
            :mod 其实
            :aspect state)
        :mod 亦
        :aspect state)
    :op2 (s25k / 进行-01
        :polarity -
        :ARG0 s25h
        :ARG1 (s25l / 关怀-01 :ARG0 s25h :ARG1 (s25m / 妇女 :mod (s25n / 守节-01 :aspect state)) :mod 真正 :aspect state)
        :mod 并
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1a)
        (document-creation-time :overlap s1c)
        (document-creation-time :overlap s2i)
        (document-creation-time :before s2v)
        (document-creation-time :overlap s3i)
        (document-creation-time :overlap s3u)
        (document-creation-time :before s3v)
        (document-creation-time :overlap s3y)
        (document-creation-time :overlap s3q)
        (document-creation-time :overlap s3e)
        (document-creation-time :overlap s4c)
        (document-creation-time :overlap s4d)
        (document-creation-time :before s4l)
        (document-creation-time :before s5ming)
        (document-creation-time :before s5m)
        (document-creation-time :before s5w)
        (document-creation-time :overlap s5e)
        (document-creation-time :before s5r)
        (document-creation-time :before s5h)
        (document-creation-time :before s6d)
        (document-creation-time :before s6x)
        (document-creation-time :before s7q)
        (s7q :overlap s7b)
        (document-creation-time :overlap s7i)
        (document-creation-time :before s7b)
        (document-creation-time :before s7z)
        (document-creation-time :before s7m)
        (document-creation-time :before s8s)
        (document-creation-time :before s8q)
        (document-creation-time :overlap s8f)
        (document-creation-time :before s8t)
        (document-creation-time :before s8u)
        (document-creation-time :overlap s8w)
        (document-creation-time :overlap s8g2)
        (document-creation-time :overlap s8g3)
        (document-creation-time :overlap s9e)
        (document-creation-time :before s9b)
        (document-creation-time :before s10c)
        (document-creation-time :before s10t)
        (document-creation-time :before s10q)
        (document-creation-time :before s10x)
        (document-creation-time :before s10p)
        (document-creation-time :before s11d)
        (document-creation-time :before s11e)
        (document-creation-time :before s12c)
        (s12d :overlap s12c)
        (document-creation-time :before s12d)
        (document-creation-time :before s12f)
        (document-creation-time :overlap s12k)
        (document-creation-time :overlap s13b)
        (document-creation-time :overlap s13c)
        (document-creation-time :before s13y)
        (s13y :overlap s13d)
        (document-creation-time :before s13d)
        (document-creation-time :overlap s13f)
        (document-creation-time :before s14b)
        (document-creation-time :before s14e)
        (document-creation-time :before s14h)
        (document-creation-time :overlap s15c)
        (document-creation-time :before s15d)
        (document-creation-time :overlap s15g)
        (document-creation-time :overlap s15i)
        (document-creation-time :overlap s16i)
        (document-creation-time :overlap s16h)
        (document-creation-time :before s16r)
        (document-creation-time :before s16p)
        (document-creation-time :before s17b)
        (document-creation-time :before s17g)
        (document-creation-time :before s17k)
        (document-creation-time :overlap s18a)
        (document-creation-time :before s18g)
        (document-creation-time :before s18d)
        (document-creation-time :before s18h)
        (document-creation-time :before s18i)
        (document-creation-time :before s19t)
        (document-creation-time :before s19b)
        (document-creation-time :before s19x)
        (document-creation-time :before s19u)
        (document-creation-time :before s19r)
        (document-creation-time :before s19o)
        (document-creation-time :before s20t)
        (s20t :overlap s20w)
        (document-creation-time :before s20w)
        (document-creation-time :before s20q)
        (document-creation-time :overlap s21b)
        (document-creation-time :before s21f)
        (document-creation-time :overlap s21q)
        (document-creation-time :overlap s22a)
        (document-creation-time :overlap s22f)
        (document-creation-time :overlap s22k)
        (document-creation-time :before s23t)
        (document-creation-time :overlap s23u)
        (document-creation-time :overlap s23b)
        (document-creation-time :overlap s23h)
        (document-creation-time :overlap s24a)
        (document-creation-time :overlap s24i)
        (document-creation-time :overlap s24b)
        (document-creation-time :overlap s25b)
        (document-creation-time :overlap s25d)
        (document-creation-time :overlap s25g)
        (document-creation-time :overlap s25i)
        (document-creation-time :before s25k)
        (document-creation-time :overlap s25l))
    :modal ((root :modal author)
        (author :full-affirmative s1a) (author :full-affirmative s1c)
        (author :full-affirmative s2i) (author :full-affirmative s2v)
        (author :full-affirmative s3i) (author :full-affirmative s3u) (author :full-affirmative s3v)
        (author :full-affirmative s3y) (author :full-affirmative s3q) (author :full-affirmative s3e)
        (author :full-affirmative s4c) (author :full-affirmative s4d) (author :full-affirmative s4l)
        (author :full-affirmative s5e) (author :full-affirmative s5r) (author :full-affirmative s5h)
        (author :full-affirmative s6x)
        (author :full-affirmative s7i) (author :full-affirmative s7b) (author :full-affirmative s7z) (author :full-affirmative s7m)
        (author :full-affirmative s8s) (author :full-negative s8q) (author :full-affirmative s8f) (author :full-affirmative s8t)
        (author :full-affirmative s8u) (author :full-affirmative s8w) (author :full-affirmative s8g2) (author :full-affirmative s8g3)
        (author :full-affirmative s9e) (author :full-affirmative s9b)
        (author :full-affirmative s10c) (author :full-affirmative s10q) (author :full-affirmative s10x) (author :full-affirmative s10p)
        (author :full-affirmative s11d) (author :full-affirmative s11e)
        (author :full-affirmative s12c) (author :full-affirmative s12f) (author :neutral-affirmative s12k)
        (author :full-affirmative s13b) (author :full-affirmative s13c) (author :full-affirmative s13d) (author :full-affirmative s13f)
        (author :full-affirmative s14b) (author :full-affirmative s14e) (author :full-affirmative s14h)
        (author :full-affirmative s15c) (author :full-affirmative s15d) (author :full-affirmative s15g) (author :full-affirmative s15i)
        (author :full-affirmative s16i) (author :full-affirmative s16h) (author :neutral-affirmative s16r) (author :full-affirmative s16p)
        (author :full-affirmative s17b) (author :full-affirmative s17g) (author :full-affirmative s17k)
        (author :full-affirmative s18a) (author :full-affirmative s18g) (author :full-affirmative s18d) (author :full-affirmative s18h) (author :full-affirmative s18i)
        (author :full-affirmative s19b) (author :full-affirmative s19x) (author :full-affirmative s19u) (author :full-affirmative s19r) (author :full-affirmative s19o)
        (author :full-affirmative s20w) (author :full-affirmative s20q)
        (author :full-affirmative s21b) (author :full-affirmative s21f) (author :full-affirmative s21q)
        (author :full-affirmative s22a) (author :full-affirmative s22f) (author :full-affirmative s22k)
        (author :full-affirmative s23b) (author :full-affirmative s23h)
        (author :full-affirmative s24a) (author :full-affirmative s24i) (author :full-affirmative s24b)
        (author :full-affirmative s25b) (author :full-affirmative s25d) (author :full-affirmative s25g) (author :full-affirmative s25i)
        (author :full-negative s25k) (author :full-affirmative s25l))
    :coref ((s1p :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s4p)
        (s4p :same-entity s5p)
        (s5p :same-entity s6p)
        (s6p :same-entity s7p)
        (s7p :same-entity s8p)
        (s7p :same-entity s17p)
        (s17p :same-entity s21e)
        (s21e :same-entity s23f)
        (s12p :same-entity s13p)
        (s13p :same-entity s14d)
        (s9g :same-entity s19g)
        (s9c :same-entity s14l)
        (s1h :same-entity s2x)
        (s2x :same-entity s3l)
        (s3l :same-entity s6c)
        (s6c :same-entity s8c)
        (s8c :same-entity s12c2)
        (s12y :same-entity s23i)
        (s24d :same-entity s25e)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 文化 :mod 古代; 古代 :mod country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 制度 :place 社会; 社会 :place country
  you have, the gold does not: have-reason-91; have-reason-91 :ARG2 制度; 制度 :possessor 社会; 社会 :mod country; have-reason-91 :ARG1 identity-91; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性
  you have, the gold does not: have-reason-91; have-reason-91 :ARG2 看重-01; 社会 :mod country; 贞操 :possessor 妇女; 看重-01 :mod 非常; 看重-01 :temporal 时代; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :ARG0 女性; 行为 :mod 守节; 行为 :mod 守孝 ... (1 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00 ... (10 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :mod 每个; 每个; 不同-01 :mod 均; 不同-01 :aspect state; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊 ... (19 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 早; 最 :degree 早; 追溯-02 :ARG2 明代; consecutive :ARG2 得到-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 旌表 :mod 贞节; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最 ... (12 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 2; 代 :mod 明清; 兴建-01 :place 地; 地; 地 :mod 各; 各; country :part 地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (4 more)
  you have, the gold does not: 拨发-01 :ARG0 政府; 政府; 政府 :mod 当局; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种; 方法 :quant 3 ... (3 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01; 设立-01 :ARG0 当局; 当局 :era 清代; 设立-01 :ARG1 节孝祠; 设立-01 :place country; country :quant 各; country :unit 地; 设立-01 :aspect performance; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两 ... (7 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG2 达到-01; 效果 :purpose 彰显-01; 彰显-01 :ARG1 守节; 守节 :mod 守孝; 达到-01 :cause 有限-01; 数目 :possessor 银两; 拨发-01 :ARG0 当局; 当局 :mod 清代; 拨发-01 :mod 最后; have-reason-91 :ARG1 设-01; 设-01; 设-01 :ARG1 节孝祠; 设-01 :ARG3 地 ... (3 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 冲击-01 :aspect performance; 遭到-01 :cause and; 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and ... (6 more)
  you have, the gold does not: but-91 :ARG1 遭到-01; 冲击-01 :ARG0 and; and :op2 倡议; 倡议; 倡议 :mod 平等; 平等; 平等 :mod 男女; 遭到-01 :cause 引发-01; 引发-01 :ARG1 and; 遭到-01 :mod 即; 即; 遭到-01 :mod 不久; but-91 :ARG2 要求-02; 恪守-01 :ARG0 女性 ... (1 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 国民政府; 废除-01 :temporal 后; 后 :op1 执政-01
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "中华"; name :op2 "人民"; name :op3 "共和国"; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization ... (14 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 文物局; 文物局; 文物局 :mod 衡阳县; 衡阳县; province :part 衡阳县; province; province :name name; name :op1 "湖南省"; 考查-01 :ARG1 发现-01; 发现-01 :ARG0 文物局; 牌坊 :quant 1; 牌坊 :mod 贞孝; 贞孝 ... (18 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 牌坊 :unit 座; 座; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person ... (2 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01; 建-01 :ARG1 牌坊; 建-01 :purpose individual-person; 建-01 :temporal date-entity ... (3 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state; 刻-01 :ARG1 四字 ... (6 more)
  you have, the gold does not: and :op2 刻有-01; 刻有-01; 刻有-01 :ARG1 石匾; 刻有-01 :ARG2 字; 字; 字 :quant 4; 题写-01 :ARG1 字; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统; 总统 :mod 大; 大; 总统 :ord ordinal-entity ... (7 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 地区; 地区 :mod 各; 不同-01 :mod 略; 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般 ... (4 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01; 记载-01 :ARG1 and ... (16 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 常用-01 :mod 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; identity-91 :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular ... (10 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01 :aspect performance; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 得到-01 :ARG1 准许; 准许; 准许 :mod 官方; 官方; 得到-01 :aspect habitual
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name ... (7 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect process; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 上报-01; 上报-01 :ARG2 礼部; 礼部; 上报-01 :ARG1 请-01; 请-01; 请-01 :ARG1 旌表; 请-01 :aspect performance
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and :ARG1 and; and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; and :op1 人; 褒扬-01 :source 旌表; and :op2 家属; 家属; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人 ... (28 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 北洋; 允许-01 :ARG1 旌表; 旌表 :ARG1 人; 允许-01 :ARG2 建-01; 建-01; 建-01 :ARG1 坊; 坊; 建-01 :aspect performance; 允许-01 :temporal 时期; 时期; 时期 :mod 政府; 允许-01 :aspect performance ... (9 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op1 "四川"; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state ... (10 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 检察厅; 检察厅; 检察厅 :mod 高等; 高等; 检察厅 :mod 四川; 四川; have-org-role-92 :ARG3 检察长; 撰写-01 :purpose individual-person; 惨死-01 :ARG1 individual-person; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal 民国 ... (2 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; exist-91 :aspect state; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG0 地区; 有-03 :ARG1 牌坊; 有-03 :aspect state; and :op2 列为-01; 列为-01 :ARG1 坊; 坊; 坊 :mod 节孝; 节孝; 坊 :possessor individual-person; individual-person; individual-person :name name; 位于-01 :ARG1 坊 ... (3 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏"; 贞孝坊 :place district; district; district :name name; city :part district; 节孝坊 :mod individual-person; individual-person ... (7 more)
  you have, the gold does not: 贞孝坊 :mod 林氏; 林氏; 位于-01 :ARG1 贞孝坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; 节孝坊 :mod 黄氏; 黄氏; 位于-01 :ARG1 节孝坊; 位于-01; 位于-01 :ARG1 park ... (6 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; and-contrast :op2 有-03; 有-03 :ARG1 province; 有-03 :ARG2 牌坊; and-contrast :source 报道; 报道 ... (3 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and; and; and :op1 有-03; 有-03 :ARG0 city; province :part city; 有-03 :ARG1 牌坊; 有-03 :mod 现在; and :op2 有-03; 有-03 :ARG0 province; 有-03 :ARG1 牌坊; 有-03 :mod 则; 则 ... (6 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 关怀-01 :aspect process; 关怀-01 :polarity -; and-contrast :topic 贞节牌坊; 贞节牌坊; 认为-01 :aspect state
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; identity-91 :aspect state; and :op2 进行-01; 进行-01 :polarity -; 进行-01 :ARG0 人家; 关怀-01 :ARG0 人家 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)) ... (99 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s2) :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :before 看重-01(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (author :full-affirmative identity-91(s3)); (社会(s2) :same-entity 社会(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :overlap 不同-01(s4)); (区分-02(s4) :overlap 表扬-01(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 表扬-01(s4)); (存在-01(s5) :overlap 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (document-creation-time :before 明代(s5)); (明代(s5) :contained 追溯-02(s5)); (document-creation-time :before 年间(s5)); (年间(s5) :contained 得到-01(s5)); (document-creation-time :before 早于(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (document-creation-time :before 代(s6)); (代(s6) :contained 兴建-01(s6)); (document-creation-time :before 清代(s7)); (清代(s7) :contained 拨发-01(s7)); (拨发-01(s7) :overlap 兴建-01(s7)) ... (94 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 文化; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 节烈 :mod 贞孝; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :mod 古代; 古代 :mod country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 牌坊 :mod 贞孝; 贞孝; identity-91 :cause 制度; 旌表; 旌表 :mod 贞节; 贞节; 制度 :place 社会; 封建; 社会 :place country
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 节烈 :mod 贞孝; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; identity-91 :aspect state; have-reason-91 :ARG2 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :mod country
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 看重-01 :ARG1 and; and; and :op1 贞操; and :op2 孝义; 孝义; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; 封建; have-cause-91 :ARG2 identity-91 ... (10 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 节烈; 节烈; 节烈 :mod 贞孝; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect state; 行为 :mod 守孝-00; 守孝-00 ... (14 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 贞孝节烈; 区分-01 :ARG1 牌坊; 牌坊; 牌坊 :mod and; 贞节; 贞寿; 贞烈; 节孝; 节烈; 区分-01 :mod 亦 ... (15 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :mod 等; 等; 区分-02 :mod 亦; 区分-02 :mod 会; 区分-02 :aspect habitual; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士 ... (3 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节; 贞节 :mod 旌表; 旌表; 存在-01 :temporal 秦代; 已经; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈 ... (10 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最; 牌坊 :mod 节烈; 节烈 ... (8 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 贞孝节烈; 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 大肆
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 2; 代 :mod 明清; 兴建-01 :place 地; 地; 地 :mod 各; country :part 地; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: identity-91 :ARG1 拨发-01; 拨发-01; 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 当局; 拨发-01 :ARG1 银两; 拨发-01 :purpose 兴建-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种 ... (10 more)
  you have, the gold does not: identity-91 :ARG1 拨发-00; 拨发-00; 拨发-00 :ARG0 政府; 政府; 政府 :mod 当局; 拨发-00 :ARG1 银两; 拨发-00 :purpose 兴建-01; 牌坊 :mod 节烈; 节烈; 节烈 :mod 贞孝; 拨发-00 :temporal 清代; 拨发-00 :aspect performance; identity-91 :ARG2 s7x种; s7x种 ... (7 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91 :ARG1 设立-01; 当局 :era 清代; 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01 ... (14 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :place 地; 地 :mod 各; country :part 地; have-reason-91 :ARG2 have-cause-91; have-cause-91 :ARG1 达到-01; 达到-01 :ARG0 当局; 彰显-00 :ARG1 效果; 彰显-00; 彰显-00 :ARG1 None; None; None :op1 守节-01 ... (15 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 贞节; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect habitual
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 风俗; 习惯 :mod 要求-02; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 冲击-01; 冲击-01 :ARG1 习惯; 冲击-01 :aspect performance; 遭到-01 :cause and ... (19 more)
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 遭到-01; 要求-02 :ARG1 习惯; 要求-02 :ARG2 恪守-00; 恪守-00; 恪守-00 :ARG0 女性; 恪守-00 :ARG1 贞节; 恪守-00 :aspect state; 要求-02 :aspect state; 遭到-01 :ARG1 冲击; 冲击; 遭到-01 :mod 但; 遭到-01 :mod 即; 遭到-01 :temporal 不久 ... (11 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 贞节; 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 政府; 政府; 政府 :mod 国民; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 政府; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (16 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 文物局; 文物局; 文物局 :mod 衡阳县; 衡阳县; province :part 衡阳县; province; province :name name; name :op1 "湖南省"; country :part 衡阳县; country; country :name name; name; 文物局 :ARG1 发现-01 ... (20 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 村 :name 柳树; 柳树; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; 该; and :ARG2 建-01; 当地 ... (6 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :quant 1; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01; 建-01 :ARG1 牌坊; 建-01 :purpose 守节-01 ... (7 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二; 第二 ... (8 more)
  you have, the gold does not: 放上-01 :goal 牌坊; and :op2 刻有-01; 刻有-01; 刻有-01 :ARG1 石匾; 刻有-01 :ARG2 字; 字; 字 :quant 4; 题写-01 :ARG1 字; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统; 总统 :mod 大; 总统 :ord ordinal-entity ... (8 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区; 地区 :quant 各; 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有 ... (14 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 因应-00; 因应-00; 因应-00 :ARG0 形式; 因应-00 :ARG1 None; None; None :mod 各; 因应-00 :aspect performance; 不同-01 :mod 略; 不同-01 :aspect state; but-91 :ARG2 and ... (8 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 大; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (21 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; identity-91 :ARG2 and; and :op1 钦; and :op2 旌; and :op3 节; and :op4 孝; and :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :place 下; 下 ... (14 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 必须; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 地方; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization; government-organization ... (7 more)
  you have, the gold does not: consecutive :op1 掌控-01; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 上报-00; 上报-00; 上报-00 :ARG0 官; 上报-00 :ARG2 礼部; 礼部; 上报-00 :purpose 奏请-00; 上报-00 :aspect performance
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人 ... (25 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 人 :mod None; None; None :mod 贞节; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :aspect performance; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊 ... (14 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; 撰写-01; 撰写-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长 ... (13 more)
  you have, the gold does not: 撰写-00; 撰写-00 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 检察厅; 检察厅; 检察厅 :mod 高等; province :part 检察厅; province; province :name name; have-org-role-92 :ARG3 检察长; 撰写-00 :ARG1 碑文; 撰写-00 :purpose individual-person; 惨死-00 :ARG1 individual-person ... (8 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 台金; exist-91 :ARG1 牌坊; 至少; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; 牌坊 :unit 座; 座; and :ARG2 列为-01; 列为-01 :ARG1 牌坊 ... (6 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 内; 内 :op1 地区; exist-91 :ARG2 牌坊; 牌坊 :unit None; None; 牌坊 :mod None; None; None :mod 贞孝; and :op2 列为-01; 列为-01 :ARG1 坊; 坊; 坊 :mod 节孝; 坊 :possessor 母 ... (8 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 其他; 有名; 牌坊 :mod 贞孝; 贞孝; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district ... (11 more)
  you have, the gold does not: 节烈 :mod 贞孝; and :op1 坊; 坊; 坊 :mod 贞孝; 坊 :possessor family; family; family :name name; 位于-01 :ARG1 坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state ... (15 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :unit 座; 座; 总共 ... (16 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 内; 内; 内 :op1 city; province :part city; exist-91 :ARG2 牌坊; 牌坊 :unit None; None; 节烈 :mod 贞孝; exist-91 :source 报道; 报道 :temporal date-entity; date-entity ... (12 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 贞节; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 封建 ... (1 more)
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 大户; 人家 :mod 富有; 富有; 显赫; 炫耀-01 :aspect performance; 其实; and-contrast :ARG2 关怀-01; 妇女 :mod 守节 ... (9 more)
  you have, the gold does not: and; and :op1 认为-01; 认为-01 :ARG1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 工具 :purpose 炫耀-01; 富有-01 :ARG1 人家; 富有-01; 富有-01 :aspect state; 地位 :possessor 人家; 炫耀-01 :aspect state; identity-91 :aspect state; and :op2 进行-01 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 拨发-01(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)) ... (95 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 用于-01(s3)); (document-creation-time :before 表扬-01(s3)); (document-creation-time :overlap 守节-01(s3)); (document-creation-time :overlap 守孝-00(s3)); (document-creation-time :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (document-creation-time :overlap 不同-01(s4)); (document-creation-time :overlap 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 明代(s5)); (document-creation-time :before 明代(s5)); (document-creation-time :before 秦代(s5)); (document-creation-time :before 追溯-02(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (document-creation-time :before 代(s6)) ... (104 more)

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
