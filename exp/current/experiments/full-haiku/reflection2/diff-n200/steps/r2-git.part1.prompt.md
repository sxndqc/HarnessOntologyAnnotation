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
- Compound verbs with no PropBank entry: look up the whole word first. If it is missing, the gold splits it into its verb morphemes:
  - 启播 → (启-01 :ARG1 (播-01)).
  - 获批 → 批-01 with ARG1 the application.
  - 批予 → (批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient)).
  - 售予 → 售-01 (ARG2 the buyer).
  - 设于 / 设 在 X → (设-01 :ARG1 总部 :ARG3 X).
  - Do not write `-00` for such words.
- Keep words in Chinese, exactly as written. Never use English concepts. The last runs still wrote different, history, father, child, year, hour, day, Saturday, Sunday and night. Write 不同-01, 历史, 父, 年, 小时, 天 and 星期六 instead. Other examples of the rule: 分钟, 秒钟, 米, 公里, 车, 医院, 家属, 社会, 学者, 以为-01, 约, 几乎, 多, 所有, 大部分, 数, 同样, 另 and 只.
  - Quantity concepts take Chinese units: (temporal-quantity :quant 16 :unit (小时)).
  - Pronouns stay as the word, with attributes: (他 :refer-person 3rd :refer-number singular). 之 / 其 as "it" → (thing :refer-person 3rd :refer-number singular).
  - Only the NE types of the specification stay in English.
- Demonstrative noun phrases keep their words, never a bare `organization` or `company` without a name: 该台 → (台 :mod (该)), 此 牌照 → (牌照 :mod (此)), 该 三 件 电视剧 → keep 该. Link them by coreference to the named entity.
- Modality (document level only): the conceiver is ALWAYS `author`, also inside reported speech and under 计划, 申请, 认为 and 要求. Never use an event, a person or an organization as the conceiver. Planned or applied-for events also get `(author :full-affirmative e)`.
  - Write one `(author :full-affirmative e)` triple for every event node.
  - Negated events (不, 没, 未, 未能, 不设, 无法) get `:polarity -` in the graph and `(author :full-negative e)`.
  - 可能 and 可 → `(author :neutral-affirmative e)`.
  - 难以 X → `(author :partial-negative X)`.
  - 应, 要, 会, 必须, 已, 仍 and 亦 stay as `:mod` words.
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
  - Event verbs: 贴出-01, 捐出-01, 刻有-01, 下达-01, 批准-01/02, 视-01, 有-03, 困难-01, 降-01, 形容-03, 升级-02, 暂停-01, 隔-01, 浸-01 (ARG2 the water), 运-02 (ARG1 the thing moved, ARG2 the destination), 运回-01.
  - 离-02 (ARG0 the thing, ARG1 the reference point, ARG2 the distance), 居-02, 作为-02, 混-03, 予以-01 (ARG1 the action).
  - 有限-01, 包括-01 (ARG0 the whole, ARG1 the parts), 致力于-01, 放上-01.
  - 追溯-02 (ARG0 the thing, ARG1 what it goes back to). 限于-01 (ARG0 the theme, ARG1 the range). 设-01 (ARG1 the thing set up, ARG3 the location). 设有-01. 获-01. 发展-05. 转移-01. 顶替-01. 讲-01 / 操-01 (ARG0 the speaker, ARG1 the language). 无意-01 (ARG1 the event not intended). 告吹-00.
  - 要求-01 has ARG1 the thing asked for. 要求-02 has ARG1 the askee and ARG2 the predicate.
  - Keep light verbs as written (发动-01, 进行-01, 遭到-01). A noun used as an event noun stays bare (观测, 通知, 申请 as "the application").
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
  - Abbreviations in parentheses: 加拿大 视讯 委员会 （ CRTC ） → (government-organization :name (name ...) :ARG1-of (identity-91 :ARG2 (organization :name (name :op1 "CRTC")))). （简称 X） → :ARG1-of (简称-01 :ARG2 ...).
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
- Quantities: put `:quant` and `:unit` directly on the noun, with the classifier as written. Never drop the classifier.
  - 一间 电视台 → (电视台 :quant 1 :unit (间)). 两条 频道 → :quant 2 :unit (条). 两项 交易 → :unit (项). 三套 电视剧 → :unit (套). 7 名 工作者 → :unit (名).
  - 3 次 空袭 → (空袭-01 :frequency 3 :unit 次).
  - NEVER convert numbers written in Chinese: 1760 万 → 1760万. 一亿五千万 港元 → (monetary-quantity :quant "一亿五千万" :unit 港元). Arabic 925 万 加元 → :quant 9250000 is accepted.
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
  - 缅军 → military. 以色列 国防军 → armed-organization tied to country. 哈马斯 → armed-organization. Named operations and wars → war or event. 黑雨 and 台风 → natural-disaster. Nationality adjectives → nationality.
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

The practice material is given to you in 5 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0008)

The document, one sentence per line: the sentence number, a tab, its words.

1	3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 1853 年 2 月 21 日 获得 授权 ， 于 1854 至 1889 年 间 生产 的 一种 金币 。
2	硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草 组成 的 花环 。
3	1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 分币 。
4	两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。
5	部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。
6	朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 是 别具一格 。
7	金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。
8	虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷入 动荡 后 ， 3 美元 金币 基本上 在 东部 的 商品 交易 中 难得 一见 ， 并且 此后 再也 没有 出现 过 大范围 流通 。
9	3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。
10	这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1870-S 版 ， 确认 存在 的 仅有 一枚 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :mod (s1m / monetary-quantity :quant 3 :unit (美元))
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                :ARG1-of (s1h / have-org-role-92
                    :ARG2 (s1o / government-organization
                        :name (s1on / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1x / 雕刻师
                        :mod (s1xs / 首席))))
            :aspect performance)
        :ARG1-of (s1a / 授权-01
            :temporal (s1d2 / date-entity :year 1853 :month 2 :day 21)
            :aspect performance))
    :ARG2 (s1k / 金币
        :quant 1 :unit (种)
        :ARG1-of (s1pr / 生产-02
            :temporal (s1r / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect activity))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / 刻有-01
        :ARG1 (s2f / 正面 :part-of (s2h / 硬币))
        :ARG2 (s2t / 头像
            :mod (s2n / 女神
                :mod (s2zy / 自由)
                :ARG0-of (s2w / 头戴-01
                    :ARG1 (s2hd / 头饰
                        :mod (s2gc / 公主
                            :mod (s2yz / 原住民
                                :mod (s2mz / continent :name (s2mzn / name :op1 "美洲")))))
                    :aspect state))))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2m / 中间 :part-of (s2b / 背面 :part-of s2h))
        :ARG2 (s2and / and :op1 (s2mv / 面值) :op2 (s2nf / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2z / 周围 :part-of s2h)
        :ARG2 (s2hw / 花环
            :ARG0-of (s2zc / 组成-01
                :ARG1 (s2and2 / and :op1 (s2yu / 玉米) :op2 (s2xm / 小麦) :op3 (s2mh / 棉花) :op4 (s2yc / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-02
    :ARG0 (s3g / 国会 :mod (s3l / 联邦))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3s / 银质)
            :quant 3 :unit (美分))
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n / 需要-04
        :polarity -
        :ARG0 (s3r / 人们 :refer-number plural)
        :mod (s3z / 再)
        :ARG1 (s3u / 使用-01
            :ARG0 s3r
            :ARG1 (s3f2 / 分币
                :mod (s3tc / 铜质)
                :ARG1-of (s3bu / 不得人心-01 :mod (s3hen / 很)))
            :aspect performance)
        :temporal (s3and / and
            :op1 (s3ji / 今后)
            :op2 (s3shi / 时
                :op1 (s3b / 购买-01
                    :ARG0 s3r
                    :ARG1 (s3st / 邮票 :quant 3 :unit (美分))
                    :aspect activity)))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-02
            :ARG2 (s4h / 发行-01
                :ARG1 (s4c / 金币
                    :mod (s4m / monetary-quantity :quant 3 :unit (美元)))
                :aspect performance)
            :aspect performance))
    :temporal (s4hou / 后 :op1 (s4q / temporal-quantity :quant 2 :unit (年)))
    :mod (s4y / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 认为-01
    :ARG0 (s5l / 来源 :quant (s5bf / 部分))
    :ARG1 (s5c / 方便-01
        :ARG0 (s5g / 金币 :mod (s5zh / 这种))
        :ARG1 (s5r / 人们 :refer-number plural)
        :ARG2 (s5b / 购买-01
            :ARG0 s5r
            :ARG1 (s5st / 邮票)
            :extent (s5dl / 大量)
            :aspect activity)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6t / 想-04
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6m / 办法
            :quant (s6d / 多种)
            :purpose (s6a / 确保-01
                :ARG0 s6p
                :ARG1 (s6q / 区别-01
                    :ARG0 (s6and / and
                        :op1 (s6xb / 新币)
                        :op2 (s6g / 金币 :mod (s6dg / monetary-quantity :quant 2.5 :unit (美元))))
                    :mod (s6xs / 显著)
                    :aspect state)
                :aspect performance))
        :temporal (s6sh / 时
            :op1 (s6sj / 设计-01
                :ARG0 s6p
                :ARG1 (s6jd / 金币)
                :aspect performance))
        :aspect performance)
    :op2 (s6ad / additive
        :op1 (s6cy / 采用-01
            :ARG0 s6p
            :ARG1 (s6pb / 坯饼
                :ARG0-of (s6bo / 薄-01 :mod (s6ge / 更) :aspect state))
            :aspect performance)
        :op2 (s6dt / 设计-01
            :ARG0 s6p
            :ARG1 (s6tu / 图案
                :ARG0-of (s6bj / 别具一格-01 :mod (s6ye / 也) :aspect state))
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :ARG0 (s7c / 金币)
        :ARG1 (s7x / 超过-01
            :ARG1 (s7k / 金币 :quant 100000 :unit (枚))
            :aspect state)
        :temporal (s7y / 年
            :ord (s7ord / ordinal-entity :value 1 :unit (年))
            :mod (s7h / 后
                :op1 (s7tp / 投产-01 :ARG1 s7c :aspect performance)))
        :aspect performance)
    :ARG2 (s7ii / 有限-01
        :ARG0 (s7d / 程度
            :possessor (s7th / thing :refer-person 3rd :refer-number singular)
            :mod (s7lt / 流通-01 :ARG0 s7th :aspect activity))
        :mod (s7f / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8and / and
        :op1 (s8jsh / 接受-01
            :polarity -
            :ARG0 (s8d / 地区
                :mod (s8w / 西岸 :mod (s8us / country :name (s8usn / name :op1 "美国")))
                :quant (s8bf / 部分))
            :ARG1 (s8zp / 纸币)
            :aspect performance)
        :op2 (s8syy / 使用-01
            :ARG0 s8d
            :ARG1 (s8and2 / and :op1 (s8jb / 金币) :op2 (s8yb / 银币))
            :mod (s8zh / 只)
            :aspect performance))
    :ARG2 (s8and3 / and
        :op1 (s8bt / 不同-01
            :ARG0 (s8qk / 情况 :mod (s8dby / 东部))
            :mod (s8jd / 截然)
            :aspect state)
        :op2 (s8nd / 难得一见-01
            :ARG0 (s8jg / 金币 :mod (s8mm / monetary-quantity :quant 3 :unit (美元)))
            :mod (s8jy / 基本上)
            :place (s8sc / 交易
                :mod (s8sp / 商品)
                :place (s8db / 东部))
            :temporal (s8hou2 / 后
                :op1 (s8ch / 陷入-01
                    :ARG0 (s8jj / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bf2 / 爆发-01 :ARG1 (s8nz / 内战) :aspect performance)
                    :aspect performance))
            :aspect state)
        :op3 (s8cx / 出现-01
            :polarity -
            :ARG1 (s8lt / 流通-01
                :ARG0 s8jg
                :mod (s8dd2 / 大范围)
                :aspect activity)
            :mod (s8zai / 再也)
            :temporal (s8hd / 此后)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9tc / 停产-01
        :ARG0 (s9jg / 金币 :mod (s9mm / monetary-quantity :quant 3 :unit (美元)))
        :temporal (s9y / date-entity :year 1889)
        :aspect performance)
    :op2 (s9zz / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9au / 授权-02
            :ARG2 (s9f / 发行-01
                :ARG1 (s9it / thing :refer-person 3rd :refer-number singular)
                :aspect performance)
            :aspect performance)
        :temporal (s9ny / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10and1 / and
        :op1 (s10cz / 存在-01
            :ARG0 (s10h / 硬币 :mod (s10zh / 这种))
            :ARG1 (s10v / 版本 :quant (s10duo / 多种) :mod (s10nf / 年份))
            :aspect state)
        :op2 (s10sn / 少-01
            :ARG1 (s10lx / 铸造量 :possessor (s10xu / 版本 :quant (s10xu2 / 许多)))
            :mod (s10du / 都)
            :mod (s10hen2 / 很)
            :aspect state))
    :ARG2 (s10and2 / and
        :op1 (s10id / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (s10dg2 / have-degree-91
                    :ARG2 (s10lm / 罕见-01 :aspect state)
                    :ARG3 (s10zu / 最为)))
            :ARG2 (s10ban / 版
                :mod (s10str / string-entity :value "1870-S")
                :ARG1-of (s10dz / 打造-01
                    :ARG0 (s10gw / 铸币局
                        :mod (s10sj / city :name (s10sjn / name :op1 "旧金山")))
                    :temporal (s10yr / date-entity :year 1870)
                    :aspect performance))
            :aspect state)
        :op2 (s10qr / 确认-01
            :ARG1 (s10cz2 / 存在-01
                :ARG0 s10ban
                :ARG1 (s10y / 枚 :quant 1)
                :mod (s10jj / 仅)
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d2)
               (s1d2 :overlap s1a)
               (s1a :before s1d)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s1r)
               (s1r :contained s1pr)
               (document-creation-time :overlap s2c)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2w)
               (s2c :overlap s2zc)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3d :overlap s3f)
               (s3d :overlap s3n)
               (s3n :overlap s3u)
               (s3n :overlap s3b)
               (s3d :after s4hou)
               (s4hou :overlap s4t)
               (s4t :overlap s4a)
               (s4a :overlap s4h)
               (document-creation-time :overlap s5a)
               (s5a :overlap s5c)
               (s5c :overlap s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6a)
               (s6a :overlap s6q)
               (s6t :overlap s6sj)
               (document-creation-time :before s6cy)
               (s6cy :overlap s6bo)
               (document-creation-time :before s6dt)
               (s6dt :overlap s6bj)
               (document-creation-time :before s7o)
               (s7o :before s7tp)
               (s7o :overlap s7ii)
               (s7ii :overlap s7lt)
               (s7o :overlap s7x)
               (s7tp :before s7y)
               (document-creation-time :before s8jsh)
               (s8jsh :overlap s8syy)
               (document-creation-time :before s8bt)
               (s8ch :before s8bf2)
               (s8nd :after s8ch)
               (s8nd :after s8cx)
               (s8cx :overlap s8lt)
               (document-creation-time :before s9y)
               (s9y :overlap s9tc)
               (s9tc :after s9zz)
               (document-creation-time :before s9ny)
               (s9ny :overlap s9zz)
               (s9zz :overlap s9au)
               (s9au :overlap s9f)
               (document-creation-time :overlap s10cz)
               (s10cz :overlap s10sn)
               (document-creation-time :overlap s10id)
               (document-creation-time :overlap s10lm)
               (document-creation-time :before s10yr)
               (s10yr :contained s10dz)
               (document-creation-time :before s10qr)
               (s10qr :overlap s10cz2))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1a)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2c)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2zc)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-affirmative s3u)
            (author :full-affirmative s3b)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4h)
            (author :full-affirmative s5a)
            (author :full-affirmative s5c)
            (author :full-affirmative s5b)
            (author :full-affirmative s6t)
            (author :full-affirmative s6a)
            (author :full-affirmative s6q)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6bo)
            (author :full-affirmative s6dt)
            (author :full-affirmative s6bj)
            (author :full-affirmative s7o)
            (author :full-affirmative s7tp)
            (author :full-affirmative s7ii)
            (author :full-affirmative s7lt)
            (author :full-affirmative s7x)
            (author :full-negative s8jsh)
            (author :full-affirmative s8syy)
            (author :full-affirmative s8bt)
            (author :full-affirmative s8nd)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8bf2)
            (author :full-negative s8cx)
            (author :full-affirmative s8lt)
            (author :full-affirmative s9tc)
            (author :full-affirmative s9zz)
            (author :full-affirmative s9au)
            (author :full-affirmative s9f)
            (author :full-affirmative s10cz)
            (author :full-affirmative s10sn)
            (author :full-affirmative s10id)
            (author :full-affirmative s10lm)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10qr)
            (author :full-affirmative s10cz2))
    :coref ((s1p :same-entity s6p)
            (s1c :same-entity s2h)
            (s1c :same-entity s4c)
            (s1c :same-entity s5g)
            (s1c :same-entity s6jd)
            (s1c :same-entity s7c)
            (s1c :same-entity s8jg)
            (s1c :same-entity s9jg)
            (s1c :same-entity s10h)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s1d :same-event s6sj)
            (s3f :same-event s9f)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / 金币
            :mod (s1mq / monetary-quantity
                :quant 3
                :unit (s1u / 美元))
            :ARG1-of (s1d / 设计-01
                :ARG0 (s1p / individual-person
                    :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                    :ARG1-of (s1ro / have-org-role-92
                        :ARG2 (s1m / 铸币局
                            :mod (s1us / country
                                :name (s1nn / name :op1 "美国")))
                        :ARG3 (s1r / 雕刻师
                            :mod (s1x / 首席))))
                :aspect performance))
        :ARG2 (s1k / 金币
            :quant 1
            :unit (s1kk / 种))
        :aspect state)
    :op2 (s1g / 获得-01
        :ARG0 s1c
        :ARG1 (s1q / 授权-01
            :ARG1 s1c
            :aspect performance)
        :temporal (s1d2 / date-entity :year 1853 :month 2 :day 21)
        :aspect performance)
    :op3 (s1pr / 生产-01
        :ARG0 s1m
        :ARG1 s1c
        :temporal (s1b / 间
            :op1 (s1in / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / 刻有-01
        :ARG1 (s2o / 正面
            :mod (s2h / 硬币))
        :ARG2 (s2f / 头像
            :mod (s2nv / 女神
                :mod (s2zy / 自由)
                :ARG0-of (s2tt / 头戴-01
                    :ARG1 (s2tf / 头饰
                        :mod (s2gc / 公主
                            :mod (s2yz / 原住民
                                :mod (s2mz / 美洲)))))))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2zh / 中间
            :possessor (s2bm / 背面))
        :ARG2 (s2and / and
            :op1 (s2mz2 / 面值)
            :op2 (s2nf / 年份))
        :aspect state)
    :op3 (s2yj / 有-03
        :ARG0 (s2zw / 周围)
        :ARG1 (s2hh / 花环
            :ARG0-of (s2zc / 组成-01
                :ARG1 (s2and2 / and
                    :op1 (s2m1 / 玉米)
                    :op2 (s2m2 / 小麦)
                    :op3 (s2m3 / 棉花)
                    :op4 (s2m4 / 烟草))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / 国会
        :mod (s3l / 联邦))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3y / 银质)
            :mod (s3mq / monetary-quantity
                :quant 3
                :unit (s3mu / 美分))))
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3x / 需要-01
        :polarity -
        :ARG0 (s3p / 人们)
        :ARG1 (s3u / 使用-01
            :ARG0 s3p
            :ARG1 (s3fc / 分币
                :mod (s3t / 铜质)
                :ARG1-of (s3bu / 不得人心-00
                    :degree intensifier
                    :aspect state)))
        :temporal (s3sh / 时
            :op1 (s3bg / 购买-01
                :ARG0 s3p
                :ARG1 (s3yp / 邮票
                    :mod (s3mq2 / monetary-quantity
                        :quant 3
                        :unit (s3mu2 / 美分))))
            :mod (s3jh / 今后))
        :mod (s3zai / 再)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4s / 授权-01
            :ARG1 (s4h / 发行-01
                :ARG1 (s4c / 金币
                    :mod (s4mq / monetary-quantity
                        :quant 3
                        :unit (s4u / 美元))))))
    :temporal (s4t / 后
        :op1 (s4tq / temporal-quantity
            :quant 2
            :unit (s4un / 年)))
    :mod (s4y / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 认为-01
    :ARG0 (s5x / 来源
        :mod (s5bf / 部分))
    :ARG1 (s5c / 金币
        :mod (s5zh / 这种)
        :purpose (s5fa / 方便-01
            :ARG1 (s5p / 人们)
            :ARG2 (s5g / 购买-01
                :ARG0 s5p
                :ARG1 (s5yp / 邮票)
                :mod (s5dl / 大量)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / 想-04
    :ARG0 (s6p / individual-person
        :name (s6n / name :op1 "朗埃克"))
    :temporal (s6sh / 时
        :op1 (s6sd / 设计-01
            :ARG0 s6p
            :ARG1 (s6c / 金币)
            :aspect performance))
    :ARG1 (s6b / 办法
        :quant (s6duo / 多)
        :unit (s6z / 种)
        :purpose (s6e / 确保-01
            :ARG1 (s6y / 有-03
                :ARG0 (s6and / and
                    :op1 s6c
                    :op2 (s6c2 / 金币
                        :mod (s6m / monetary-quantity
                            :quant 2.5
                            :unit (s6mu / 美元))))
                :ARG1 (s6q / 区别
                    :mod (s6x / 显著))
                :aspect state)
            :aspect performance)
        :example (s6ad / additive
            :op1 (s6cy / 采用-01
                :ARG0 s6p
                :ARG1 (s6bp / 坯饼
                    :ARG1-of (s6hd / have-degree-91
                        :ARG2 (s6bo / 薄)
                        :ARG3 (s6geng / 更)))
                :aspect performance)
            :op2 (s6i / identity-91
                :ARG1 (s6tu / 图案
                    :ARG1-of (s6sj / 设计-01
                        :ARG0 s6p
                        :aspect performance))
                :ARG2 (s6ye / 别具一格-00
                    :aspect state)
                :mod (s6ye2 / 也)
                :aspect state)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7k / 金币
            :quant (s7cc / 超过-01
                :ARG1 100000)
            :unit (s7u / 枚))
        :temporal (s7y / 年
            :ord (s7ord / ordinal-entity :value 1)
            :mod (s7h / 后
                :op1 (s7tf / 投产-01
                    :ARG1 s7k
                    :aspect performance)))
        :mod (s7jiu / 就)
        :aspect performance)
    :ARG2 (s7yx / 有限-01
        :ARG1 (s7cd / 程度
            :mod (s7lt / 流通)
            :possessor s7k)
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8r / 接受-01
            :ARG0 (s8d / 地区
                :mod (s8bu / 部分)
                :mod (s8xa / 西岸
                    :mod (s8us / country
                        :name (s8nm / name :op1 "美国"))))
            :ARG1 (s8p / 纸币)
            :polarity -
            :aspect state)
        :op2 (s8u / 使用-01
            :ARG0 s8d
            :ARG1 (s8and / and
                :op1 (s8j / 金币)
                :op2 (s8y / 银币))
            :mod (s8zh / 只)
            :aspect habitual))
    :ARG2 (s8bt / 不同-01
        :ARG0 (s8q / 情况
            :possessor (s8e / 东部))
        :degree intensifier
        :aspect state
        :example (s8ex / and
            :op1 (s8ee / 难得一见-01
                :ARG0 (s8c / 金币
                    :mod (s8m / monetary-quantity
                        :quant 3
                        :unit (s8mu / 美元)))
                :mod (s8jb / 基本上)
                :place (s8jy / 交易
                    :mod (s8sp / 商品)
                    :possessor s8e)
                :temporal (s8hou / 后
                    :op1 (s8ch / 陷入-01
                        :ARG0 (s8ej / 经济)
                        :ARG1 (s8dl / 动荡)
                        :cause (s8bp2 / 爆发-01
                            :ARG1 (s8nw / 内战)
                            :aspect performance)
                        :aspect performance))
                :aspect state)
            :op2 (s8fl / 出现-01
                :polarity -
                :ARG1 (s8lt / 流通-01
                    :ARG0 s8c
                    :mod (s8da / 大范围)
                    :aspect state)
                :mod (s8zai / 再也)
                :temporal (s8hh / 此后)
                :aspect performance))))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :mod (s9m / monetary-quantity
                :quant 3
                :unit (s9u / 美元)))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9s / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9y / 次年
            :op1 s9d)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 有-03
            :ARG0 (s10h / 硬币
                :mod (s10zh / 这种))
            :ARG1 (s10v / 版本
                :quant (s10duo / 多)
                :mod (s10nf / 年份))
            :aspect state)
        :op2 (s10sh / 少-00
            :ARG1 (s10zj / 铸造量
                :possessor (s10v2 / 版本
                    :quant (s10xu / 许多)
                    :part-of s10v))
            :mod (s10dou / 都)
            :degree intensifier
            :aspect state))
    :ARG2 (s10and / and
        :op1 (s10id / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (s10hd / have-degree-91
                    :ARG2 (s10rr / 罕见)
                    :ARG3 (s10zu / 最)))
            :ARG2 (s10bb / 版
                :mod (s10str / string-entity :value "1870-S")
                :ARG1-of (s10dz / 打造-01
                    :ARG0 (s10jg / 铸币局
                        :mod (s10sf / city
                            :name (s10n2 / name :op1 "旧金山")))
                    :temporal (s10yr / date-entity :year 1870)
                    :aspect performance))
            :mod (s10hai / 还)
            :aspect state)
        :op2 (s10cf / 确认-01
            :ARG1 (s10cz / 存在-01
                :ARG1 s10bb
                :quant 1
                :unit (s10ge / 枚)
                :mod (s10jn / 仅)
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d2)
               (s1d2 :contained s1g)
               (s1d2 :contained s1q)
               (s1g :before s1d)
               (document-creation-time :before s1in)
               (s1in :contained s1pr)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2c)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2yj)
               (document-creation-time :overlap s2tt)
               (document-creation-time :overlap s2zc)
               (document-creation-time :before s3d)
               (s3d :contained s3a)
               (s3d :contained s3f)
               (s3a :after s3x)
               (s3x :overlap s3u)
               (s3x :overlap s3bg)
               (document-creation-time :overlap s3bu)
               (s3d :depends-on s4t)
               (document-creation-time :before s4t)
               (s4t :contained s4a)
               (s4a :overlap s4s)
               (s4s :overlap s4h)
               (document-creation-time :overlap s5a)
               (document-creation-time :overlap s5fa)
               (s5fa :overlap s5g)
               (document-creation-time :before s6a)
               (s6a :overlap s6sd)
               (s6a :overlap s6e)
               (s6a :overlap s6y)
               (s6a :overlap s6cy)
               (s6a :overlap s6sj)
               (s6a :overlap s6i)
               (s6a :overlap s6ye)
               (document-creation-time :before s7o)
               (s7o :before s7tf)
               (document-creation-time :before s7y)
               (document-creation-time :overlap s7yx)
               (document-creation-time :before s8r)
               (s8r :overlap s8u)
               (s8r :overlap s8bt)
               (s8ee :before s8ch)
               (s8ch :before s8bp2)
               (s8fl :before s8ee)
               (document-creation-time :before s8fl)
               (document-creation-time :before s9d)
               (s9d :contained s9t)
               (s9d :depends-on s9y)
               (document-creation-time :before s9y)
               (s9y :contained s9z)
               (s9z :overlap s9s)
               (s9s :overlap s9f)
               (document-creation-time :overlap s10e)
               (s10e :overlap s10sh)
               (document-creation-time :overlap s10id)
               (document-creation-time :before s10yr)
               (s10yr :contained s10dz)
               (document-creation-time :overlap s10cf)
               (s10cf :overlap s10cz))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s1q)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2c)
            (author :full-affirmative s2i)
            (author :full-affirmative s2yj)
            (author :full-affirmative s2tt)
            (author :full-affirmative s2zc)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3x)
            (author :full-affirmative s3u)
            (author :full-affirmative s3bg)
            (author :full-affirmative s3bu)
            (author :full-affirmative s4a)
            (author :full-affirmative s4s)
            (author :full-affirmative s4h)
            (author :full-affirmative s5a)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5g)
            (author :full-affirmative s6a)
            (author :full-affirmative s6sd)
            (author :full-affirmative s6e)
            (author :full-affirmative s6y)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6i)
            (author :full-affirmative s6ye)
            (author :full-affirmative s7o)
            (author :full-affirmative s7tf)
            (author :full-affirmative s7yx)
            (author :full-negative s8r)
            (author :neutral-affirmative s8u)
            (author :full-affirmative s8bt)
            (author :full-affirmative s8ee)
            (author :full-negative s8fl)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8bp2)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10id)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10cf)
            (author :full-affirmative s10cz))
    :coref ((s1p :same-entity s6p)
            (s1c :same-entity s2h)
            (s2h :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7k)
            (s7k :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10h)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s1us :same-entity s8us)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 设计-01
    :ARG0 (s1x2 / 雕刻师
        :name (s1n / name
            :op1 "詹姆斯"
            :op2 "巴顿"
            :op3 "朗埃克")
        :ARG1-of (s1h / have-rel-role-91
            :ARG2 (s1x7 / 首席
                :possessor (s1g / government-organization
                    :name (s1n3 / name
                        :op1 "铸币局")
                    :possessor (s1c / country
                        :name (s1n2 / name
                            :op1 "美国"))))))
    :ARG1 (s1x4 / 金币
        :name (s1t / three-dollar-piece)
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1x3 / 美元))
        :ARG0-of (s1x8 / 获得-01
            :ARG1 (s1x9 / 授权)
            :time (s1d / date-entity
                :year 1853
                :month 2
                :day 21)
            :aspect performance)
        :ARG1-of (s1x6 / 生产-01
            :year2 (s1d2 / date-interval
                :op1 1853
                :op2 1889)
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2x2 / 头像
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2x3 / 女神
                    :mod (s2x4 / 自由)
                    :ARG0-of (s2x13 / 头戴-01
                        :ARG1 (s2x14 / 头饰
                            :possessor (s2x6 / 公主
                                :ARG1-of (s2h / have-rel-role-91
                                    :ARG2 (s2x8 / 原住民
                                        :place (s2x5 / 美洲)))))))))
        :aspect state
        :place (s2x7 / 正面))
    :op2 (s2i4 / identity-91
        :ARG1 s2c
        :ARG2 (s2a3 / and
            :op1 (s2x12 / 年份)
            :op2 (s2x9 / 面值))
        :place (s2x10 / 背面
            :part (s2x11 / 中间))
        :aspect state)
    :op3 (s2x15 / 有-03
        :ARG1 (s2s2 / s2c)
        :ARG2 (s2w / 花环
            :ARG0-of (s2x17 / 组成-01
                :ARG1 (s2a2 / and
                    :op1 (s2x21 / 玉米)
                    :op2 (s2x20 / 小麦)
                    :op3 (s2x19 / 棉花)
                    :op4 (s2x18 / 烟草))))
        :aspect state
        :place (s2x16 / 周围)))

# ::snt 3
# sentence level graph:
(s3x / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name
            :op1 "联邦"
            :op2 "国会"))
    :ARG1 (s3x2 / 发行-01
        :ARG1 (s3x3 / 硬币
            :unit (s3x4 / 美分)
            :quant 3
            :material (s3x15 / 银质))
        :aspect performance)
    :aspect performance
    :time (s3d / date-entity
        :year 1851)
    :purpose (s3x10 / 需要-01
        :ARG0 (s3x5 / 人们)
        :ARG1 (s3x14 / 使用-01
            :ARG1 (s3x7 / 分币
                :material (s3x12 / 铜质)
                :mod (s3x13 / 不得人心))
            :aspect endeavor
            :temporal (s3x6 / 时
                :op1 (s3x9 / 购买-01
                    :ARG0 s3x5
                    :ARG1 (s3x19 / 邮票
                        :quant 3
                        :unit (s3x20 / 美分))
                    :temporal (s3x16 / 今后)
                    :aspect activity)))))

# ::snt 4
# sentence level graph:
(s4x / 发行-01
    :ARG0 (s4g / government-organization
        :name (s4n / name
            :op1 "国会"))
    :ARG1 (s4x7 / 金币
        :quant 3
        :unit (s4x8 / 美元))
    :temporal (s4x2 / 后
        :op1 (s4x3 / 两年))
    :aspect performance
    :manner (s4x5 / 授权-01
        :ARG0 (s4x6 / 法案)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5x / 认为-01
    :ARG0 (s5x2 / 来源
        :mod (s5x3 / 部分))
    :ARG1 (s5i2 / identity-91
        :ARG1 (s5x4 / 金币
            :mod (s5x5 / 这)
            :unit (s5x11 / 种))
        :purpose (s5x6 / 方便-01
            :ARG0 (s5x7 / 人们)
            :ARG1 (s5x8 / 购买-01
                :ARG1 (s5x9 / 邮票)
                :mod (s5x10 / 大量)
                :aspect process)
            :aspect habitual))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-01
    :ARG0 (s6p / person
        :name (s6n / name
            :op1 "朗埃克"))
    :ARG1 (s6x11 / 办法
        :purpose (s6e / 确保-01
            :ARG1 (s6e2 / exist-91
                :ARG1 (s6a2 / and
                    :op1 (s6x8 / 新币)
                    :op2 (s6x9 / 金币
                        :quant 2.5
                        :unit (s6x10 / 美元)))
                :ARG2 (s6x6 / 区别
                    :mod (s6x7 / 显著)))
            :aspect state)
        :quant (s6x3 / 多)
        :unit (s6x4 / 种)
        :ARG1-of (s6i2 / identity-91
            :ARG2 (s6a / and
                :op1 (s6x12 / 薄-01
                    :ARG0 (s6x13 / 坯饼)
                    :aspect state)
                :op2 (s6x14 / 别具一格-01
                    :ARG0 (s6x15 / 图案
                        :part-of (s6x16 / 设计))
                    :aspect state))))
    :aspect performance
    :temporal (s6t / 时
        :op1 (s6d2 / 设计-01
            :ARG0 s6p
            :ARG1 (s6x2 / 金币))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7x / 出产-01
        :ARG1 (s7x1 / 金币
            :ARG1-of (s7x9 / 超过
                :unit (s7x10 / 枚)
                :quant "10万"
                :aspect performance))
        :aspect performance
        :temporal (s7x3 / 后
            :op1 (s7x4 / 投产-01
                :ARG1 s7x1
                :temporal (s7t2 / temporal-quantity
                    :unit (s7x6 / 年)
                    :ord (s7o / ordinal-entity
                        :value (s7x5 / 1)))
                :aspect performance)))
    :op2 (s7x7 / 有限-01
        :ARG0 (s7x11 / 流通-01
            :part (s7x2 / 程度))
        :degree (s7x8 / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b2 / but-91
    :op1 (s8a / and
        :op1 (s8x4 / 接受-01
            :ARG0 (s8x3 / 地区
                :mod (s8x8 / 部分)
                :place (s8x5 / 西岸
                    :part-of (s8c / country
                        :name (s8n / name
                            :op1 "美国"))))
            :ARG1 (s8x10 / 纸币)
            :aspect state)
        :op2 (s8x2 / 使用-01
            :ARG1 (s8a2 / and
                :op1 (s8x11 / 金币)
                :op2 (s8x12 / 银币))
            :mod (s8x6 / 只能)
            :aspect state))
    :op2 (s8j / 不同
        :ARG0 (s8k / 情况
            :place (s8c2 / country-region
                :name (s8n4 / name
                    :op1 "东部")))
        :aspect state
        :example (s8a3 / and
            :op1 (s8x17 / 一见
                :ARG1 (s8x18 / 金币
                    :quant 3
                    :unit (s8x19 / 美元))
                :place (s8c3 / country-region
                    :name (s8n3 / name
                        :op1 "东部")
                    :part-of (s8s / s8c))
                :aspect habitual
                :mod (s8x23 / 难得))
            :op2 (s8x24 / 出现-01
                :ARG1 (s8x15 / 流通
                    :ARG0 s8x18
                    :mod (s8x16 / 大范围))
                :aspect performance
                :mod (s8x14 / 再也))
            :temporal (s8x9 / 后
                :op1 (s8x13 / 陷入-01
                    :ARG0 (s8x21 / 经济)
                    :ARG1 (s8x7 / 动荡)
                    :reason (s8x20 / 爆发-01
                        :ARG0 (s8x22 / 内战))
                    :aspect performance)
                :mod (s8x / 特别)))))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 停产-01
        :ARG0 (s9x2 / 金币
            :quant 3
            :unit (s9x3 / 美元))
        :temporal (s9x4 / date-entity
            :year 1889)
        :aspect performance)
    :op2 (s9x5 / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name
                :op1 "国会"))
        :ARG1 (s9x9 / 授权-01
            :ARG1-of (s9x10 / 发行-01
                :ARG1 s9x2)
            :aspect performance)
        :aspect performance
        :temporal (s9x8 / 次年)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10x8 / 硬币
                :unit (s10x9 / 种)
                :mod (s10x10 / 这))
            :ARG2 (s10x2 / 版本
                :mod (s10x3 / 年份
                    :mod (s10x4 / 多种)))
            :aspect state)
        :op2 (s10x5 / 少-01
            :ARG1 (s10x6 / 铸造量
                :possessor (s10x7 / 版本
                    :quant (s10x16 / 许多)
                    :mod (s10x17 / 其中)))
            :aspect state))
    :op2 (s10a2 / and
        :op1 (s10i3 / identity-91
            :ARG1 (s10x11 / 品种
                :mod (s10x12 / 罕见
                    :degree intensifier))
            :ARG2 (s10p / product
                :name (s10n2 / name
                    :op1 "1870-S"
                    :op2 "版")
                :ARG1-of (s10x13 / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n / name
                            :op1 "铸币局")
                        :possessor (s10x14 / 旧金山))
                    :aspect performance)
                :ARG1-of (s10x18 / 存在-01
                    :aspect activity)))
        :op2 (s10h3 / have-quant-91
            :ARG1 s10p
            :ARG2 (s10x15 / 一枚
                :quant 1
                :unit (s10x / 枚))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1x)
        (s1x :after s1x6)
        (document-creation-time :before s2x)
        (document-creation-time :before s2i4)
        (present-reference :overlap s2x)
        (present-reference :overlap s2i4)
        (present-reference :overlap s2x15)
        (s3x :after s3x14)
        (document-creation-time :after s3x)
        (s3x6 :overlap s3x14)
        (s3x :after s3x2)
        (s3x :after s3x9)
        (s3x9 :overlap s3x14)
        (s3d :after s4x3)
        (s4x :after s4x2)
        (s4x :after s4x5)
        (document-creation-time :before s5x)
        (s5x6 :overlap s5x8)
        (s5x :after s5x6)
        (document-creation-time :before s6x)
        (s6x :after s6i2)
        (s6x :after s6e)
        (s6d2 :overlap s6x)
        (s6x12 :overlap s6x14)
        (document-creation-time :before s7x)
        (s7x :after s7x7)
        (s8x4 :contained s8x2)
        (s8x20 :after s8x13)
        (s8x13 :overlap s8x23)
        (s8x13 :after s8x24)
        (document-creation-time :before s8x4)
        (s8x20 :after s8x15)
        (s8x13 :after s8x17)
        (s9x :after s9x5)
        (document-creation-time :before s9x)
        (s9x5 :after s9x9)
        (s9x9 :after s9x10)
        (s10h :contained s10i3)
        (s10h :contained s10x13)
        (s10x13 :overlap s10x18)
        (present-reference :overlap s10x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x15)
        (author :full-affirmative s2i4)
        (author :full-affirmative s3x)
        (author :full-negative s3x14)
        (root :modal author)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x9)
        (author :partial-affirmative s3x9)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x)
        (root :partial-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x)
        (root :partial-affirmative s5x8)
        (author :full-affirmative s6x)
        (author :full-affirmative s6e2)
        (root :modal author)
        (author :full-affirmative s6e)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6x14)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x12)
        (root :modal author)
        (author :full-affirmative s7x9)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-negative s8x4)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8j)
        (author :partial-negative s8x17)
        (author :full-negative s8x24)
        (author :full-affirmative s8x13)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x9)
        (author :full-affirmative s9x5)
        (root :modal author)
        (author :full-affirmative s10a)
        (root :modal author)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h3)
        (author :full-affirmative s10x16))
    :coref ((s1x4 :same-entity s2c)
        (s4x7 :same-entity s5x4)
        (s9x2 :same-entity s10x8)))

### Differences between run 1 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece; three-dollar-piece; monetary-quantity :unit 美元 ... (13 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; monetary-quantity :unit None; None; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; name :op2 "铸币局"; have-org-role-92 :ARG3 雕刻师; 雕刻师 :mod 首席; 授权-01 :ARG1 金币 ... (19 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 美洲; 刻有-01 :aspect state; 刻有-01 :place 正面; and :op2 identity-91; identity-91 ... (33 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod continent; continent; continent :name name; name; name :op1 "美洲"; 头戴-01 :aspect state; and :aspect state
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 授权-01 :ARG1 发行-01; 硬币 :unit 美分; 美分; 硬币 :material 银质; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01 ... (11 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 授权-02 :ARG2 发行-01; 硬币 :mod 银质; 硬币 :unit None; None; 授权-02 :temporal date-entity; 授权-02 :purpose 需要-04; 需要-04; 需要-04 :polarity -; 需要-04 :ARG0 人们 ... (18 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :quant 3; 金币 :unit 美元; 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案 ... (1 more)
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-02 :ARG0 法案; 授权-02; 授权-02 :ARG2 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit None; None; 授权-02 :aspect performance; 通过-01 :temporal 后 ... (8 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-01; 方便-01 :ARG0 金币; 金币 :mod 这种; 这种; 方便-01 :ARG1 人们; 人们 :refer-number plural; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :extent 大量; 购买-01 :aspect activity; 方便-01 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :quant 2.5; 金币 :unit 美元; 美元; exist-91 :ARG2 区别; 区别; 区别 :mod 显著 ... (15 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :ARG0 individual-person; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG0 and; 金币 :mod monetary-quantity; monetary-quantity ... (26 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; 年; temporal-quantity :ord ordinal-entity ... (5 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG0 金币; 出产-01 :ARG1 超过-01; 超过-01; 超过-01 :ARG1 金币; 金币; 金币 :quant 100000; 金币 :unit None; None; 超过-01 :aspect state; 出产-01 :temporal s7x年; s7x年; s7x年 :ord ordinal-entity; ordinal-entity :unit None ... (12 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; country :part 西岸; 接受-01 :aspect state; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name ... (30 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :mod 西岸; 西岸 :mod country; 地区 :quant 部分; 接受-01 :aspect performance; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; 使用-01 :aspect performance; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况 ... (35 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; 美元; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 中止-01 :ARG1 授权-01; 授权-01; 发行-01 :ARG1 授权-01 ... (2 more)
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit None; None; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 中止-01 :ARG1 授权-02; 授权-02; 授权-02 :ARG2 发行-01; 发行-01 :ARG1 thing ... (5 more)
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; 版本 :mod 其中; 其中; but-91 :op2 and ... (26 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; 存在-01 :aspect state; 少-01 :mod 都; 都; 少-01 :mod 很; 很; but-91 :ARG2 and; have-degree-91 :ARG1 品种 ... (33 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 获得-01(s1)); (author :full-affirmative 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative identity-91(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 授权-01(s4)) ... (40 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 授权-01(s1)); (授权-01(s1) :before 设计-01(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :before date-interval(s1)); (date-interval(s1) :contained 生产-02(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (author :full-affirmative 生产-02(s1)); (document-creation-time :overlap 刻有-01(s2)); (document-creation-time :overlap 头戴-01(s2)); (author :full-affirmative 头戴-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-02(s3)); (date-entity(s3) :overlap 发行-01(s3)); (date-entity(s3) :overlap 需要-04(s3)); (需要-04(s3) :overlap 使用-01(s3)); (需要-04(s3) :overlap 购买-01(s3)); (author :full-affirmative 授权-02(s3)); (author :full-negative 需要-04(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (date-entity(s3) :after 后(s4)); (后(s4) :overlap 通过-01(s4)); (通过-01(s4) :overlap 授权-02(s4)); (授权-02(s4) :overlap 发行-01(s4)); (author :full-affirmative 通过-01(s4)); (author :full-affirmative 授权-02(s4)) ... (64 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name :op1 "铸币局"; government-organization :possessor country; name; 金币 :name three-dollar-piece ... (7 more)
  you have, the gold does not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 金币; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 铸币局 ... (27 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面 ... (5 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 正面 :mod 硬币; 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; identity-91 :ARG1 中间; 中间 :possessor 背面; and :op1 面值; and :op2 年份; 有-03 :ARG0 周围; 有-03 :ARG1 花环
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 硬币 :unit 美分; 硬币 :quant 3; 硬币 :material 银质; 发行-01 :aspect performance; 授权-01 :time date-entity; 分币 :material 铜质; 分币 :mod 不得人心; 不得人心 ... (6 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 硬币 :mod 银质; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 授权-01 :temporal date-entity; 需要-01 :polarity -; 使用-01 :ARG0 人们; 分币 :mod 铜质; 不得人心-00 :ARG1 分币 ... (12 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年 ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 认为-01 :ARG1 金币; 金币 :mod 这种; 这种; 金币 :purpose 方便-01; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :aspect performance; 方便-01 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 确保-01 :aspect state ... (16 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :temporal 时; 设计-01 :ARG0 individual-person; 设计-01 :aspect performance; 想-04 :ARG1 办法; 确保-01 :ARG1 有-03; 有-03; 有-03 :ARG0 and; and :op1 金币; 金币 :mod monetary-quantity; monetary-quantity ... (31 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01 ... (4 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 超过-01; 超过-01; 超过-01 :ARG1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :mod 后; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG1 程度; 程度 :mod 流通; 流通 ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; country :part 西岸; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部" ... (26 more)
  you have, the gold does not: but-91 :ARG1 and; 地区 :mod 西岸; 西岸 :mod country; 接受-01 :polarity -; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; 使用-01 :aspect habitual; but-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :possessor 东部; 东部; 不同-01 :degree intensifier ... (29 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance; 次年 :op1 date-entity
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; and :op2 少-01; 少-01 ... (30 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 有-03; 有-03; 有-03 :ARG0 硬币; 硬币 :mod 这种; 这种; 有-03 :ARG1 版本; 版本 :quant 多; 多; 版本 :part 版本; 有-03 :aspect state; and :op2 少-00; 少-00; 少-00 :ARG1 铸造量 ... (38 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (root :partial-affirmative 购买-01(s5)); (document-creation-time :before 想-01(s6)) ... (37 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 获得-01(s1)); (date-entity(s1) :contained 授权-01(s1)); (获得-01(s1) :before 设计-01(s1)); (document-creation-time :before date-interval(s1)); (date-interval(s1) :contained 生产-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :overlap 有-03(s2)); (document-creation-time :overlap 头戴-01(s2)); (document-creation-time :overlap 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-01(s3)); (date-entity(s3) :contained 发行-01(s3)); (授权-01(s3) :after 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (需要-01(s3) :overlap 购买-01(s3)); (document-creation-time :overlap 不得人心-00(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative 不得人心-00(s3)); (date-entity(s3) :depends-on 后(s4)) ... (64 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1p / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1d / 装置
            :possessor s1p
            :mod (s1x / 现实
                :mod (s1y / 增强))
            :ord (s1o / ordinal-entity :value 1 :unit (s1ku / 款))
            :ARG1-of (s1i / identity-91
                :ARG2 (s1q / product
                    :name (s1qn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))))
        :aspect performance)
    :op2 (s1m / 定价-01
        :ARG0 s1d
        :ARG1 (s1mq / monetary-quantity :quant 3499 :unit (s1u / 美元))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2p / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2q / product
        :name (s2qn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2a / 活动
        :temporal (s2m / 星期一
            :mod (s2t / 时间
                :mod (s2w / 西岸
                    :mod (s2co / country
                        :name (s2cn / name :op1 "美国")))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3h1 / 头戴))
        :ARG1 (s3and / and
            :op1 (s3s / 传感器 :quant 5 :unit (s3g / 个))
            :op2 (s3l / 镜头 :quant 12 :unit (s3g2 / 个)))
        :aspect state)
    :op2 (s3c / 配置-01
        :ARG0 s3d
        :ARG1 (s3y / 荧幕 :quant 1 :unit (s3mi / 面) :mod (s3k / 4K))
        :ARG2 (s3ey / 眼睛 :quant 2 :mod (s3ge / 各))
        :aspect state)
    :op3 (s3h / 有-03
        :ARG0 (s3f / 正面 :part-of s3d)
        :ARG1 (s3sc / 荧幕 :quant 1 :unit (s3mm / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3eye / 眼部
                    :possessor (s3u / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / 相同-01
        :ARG0 (s4ad / and
            :op1 (s4r / 传闻
                :mod (s4ea / 早前))
            :op2 (s4c / 控制-01
                :ARG1 (s4h / 头盔)
                :medium (s4and / and
                    :op1 (s4eyeb / 眼球)
                    :op2 (s4hand / 手部)
                    :op3 (s4voice / 语音))
                :aspect state))
        :aspect state)
    :op2 (s4l / 连线-01
        :ARG0 s4h
        :other-role (s4m / 电脑
            :mod (s4mac / Mac)
            :possessor (s4ap / company
                :name (s4an / name :op1 "苹果")))
        :aspect state)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 s4m
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5pr / 处理器
            :mod (s5m2 / M2)
            :possessor (s5ap / company
                :name (s5an / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 s5ap
        :ARG1 (s5x / 减少-01
            :ARG0 (s5r / 处理器
                :mod (s5r1 / R1)
                :ARG1-of (s5y / 研发-01
                    :ARG0 s5ap
                    :mod (s5zh / 专门)
                    :mod (s5xin / 新)
                    :aspect performance))
            :ARG1 (s5bu / 不适
                :temporal (s5sh / 时
                    :op1 (s5o / 操作-01
                        :ARG0 (s5us / 用家)
                        :aspect activity)))
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 指-02
        :ARG0 (s6p / company
            :name (s6n / name :op1 "苹果"))
        :ARG1 (s6u / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6h / 头戴))
            :mod (s6hui / 会)
            :temporal (s6c / 初
                :op1 (s6my / 明年))
            :place (s6co / country
                :name (s6cn / name :op1 "美国"))
            :aspect performance)
        :aspect performance)
    :op2 (s6w / 为-01
        :ARG0 (s6pr / 价格)
        :ARG1 (s6mq / monetary-quantity :quant 3499 :unit (s6u2 / 美元))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :ARG0 (s7m / company
            :name (s7mn / name :op1 "Meta")
            :ARG0-of (s7c / 收购-01
                :ARG1 (s7o / company
                    :name (s7on / name :op1 "Oculus"))
                :temporal (s7y / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7mk / 市场
            :mod (s7tr / 头盔
                :mod (s7and / and
                    :op1 (s7r1 / 现实
                        :mod (s7xu / 虚拟)
                        :mod (s7vr / VR))
                    :op2 (s7r2 / 现实
                        :mod (s7zq / 增强)
                        :mod (s7ar / AR)))))
        :temporal (s7cur / 目前)
        :aspect state)
    :op2 (s7s / 售卖-01
        :ARG1 (s7h / 头盔
            :possessor s7m
            :mod (s7lv / 级
                :mod (s7gd / 高端))
            :ARG1-of (s7i / identity-91
                :ARG2 (s7q / product
                    :name (s7qn / name :op1 "Quest" :op2 "Pro"))))
        :other-role (s7mq1 / monetary-quantity :quant 1500 :unit (s7u / 美元))
        :temporal (s7sh / 时
            :op1 (s7tu / 推出-01
                :ARG1 s7h
                :place (s7us / country
                    :name (s7usn / name :op1 "美国"))
                :mod (s7g / 刚)
                :aspect performance))
        :aspect performance)
    :op3 (s7j / 降价-01
        :ARG1 s7h
        :goal (s7mq2 / monetary-quantity :quant 999 :unit (s7u2 / 美元))
        :temporal (s7qi / 其后)
        :aspect performance)
    :op4 (s7dj / 定价-01
        :ARG0 (s7p3 / 产品
            :mod (s7ln / 款
                :mod (s7new / 最新))
            :ARG1-of (s7i2 / identity-91
                :ARG2 (s7q3 / product
                    :name (s7q3n / name :op1 "Quest" :op2 "3"))))
        :ARG1 (s7mq3 / monetary-quantity :quant 500 :unit (s7u3 / 美元))
        :purpose (s7mk2 / 市场
            :mod (s7pu / 普及))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 下跌-01
        :ARG0 (s8stock / 股价
            :possessor (s8ap / company
                :name (s8apn / name :op1 "苹果")))
        :source (s8hi / 高位
            :temporal (s8dd / 当日)
            :mod (s8mq / monetary-quantity :quant 184 :unit (s8u / 美元)))
        :temporal (s8hou / 后
            :op1 (s8tu / 推出-01
                :ARG1 (s8q / product
                    :name (s8qn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG1 (s8mq2 / monetary-quantity :quant 179.58 :unit (s8u2 / 元))
        :temporal (s8mon / 星期一)
        :mod (s8cl / 收市)
        :aspect performance)
    :op3 (s8f / 跌-01
        :ARG0 s8stock
        :ARG1 (s8pc / percentage-entity :value 0.8)
        :ARG2 (s8pd / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :ARG0 (s9and / and
            :op1 (s9mi / company
                :name (s9mn / name :op1 "微软"))
            :op2 (s9go / company
                :name (s9gn / name :op1 "Google"))
            :op3 (s9jt / 巨擎
                :mod (s9ke / 科技)
                :mod (s9deng / 等)))
        :ARG1 (s9c / 竞逐
            :ARG1 (s9pl / 平台
                :mod (s9dh / 对话
                    :mod (s9zn / 智能
                        :mod (s9rg / 人工)))))
        :manner (s9lx / 陆续)
        :aspect performance)
    :op2 (s9h / 有-03
        :polarity -
        :ARG0 (s9ap / company
            :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9prd / 产品
            :mod (s9xin / 新)
            :mod (s9xg / 相关)
            :ARG1-of (s9fb / 发布-01
                :ARG0 s9ap
                :aspect performance))
        :place (s9dh2 / 大会
            :mod (s9kf / 开发商))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10sub / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10ap / company
                :name (s10apn / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10ch2 / 吋)
                :mod (s10dn / 电脑
                    :mod (s10bi / 笔记本)
                    :mod (s10gr / 个人)
                    :mod (s10xg / 型
                        :mod (s10lb / 轻薄))
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10mb / product
                            :name (s10mbn / name :op1 "MacBook" :op2 "Air")))))
            :mod (s10hai / 还)
            :ord (s10ord / ordinal-entity :value 1 :unit (s10ci / 次))
            :aspect performance)
        :ARG2 (s10ch / 更新-01
            :ARG1 (s10os / 操作系统
                :mod (s10pf / 平台)
                :mod (s10ge / 各个))
            :mod (s10nd / 年度)
            :aspect habitual))
    :op2 (s10yy / 一样-01
        :ARG0 (s10and / and
            :op1 s10v
            :op2 (s10pr / 产品
                :mod (s10ot / 其他)
                :mod (s10mac / Mac)
                :ARG1-of (s10fb2 / 发布-01
                    :mod (s10xin2 / 新)
                    :temporal (s10mo / 星期一)
                    :aspect performance))))
    :op3 (s10and2 / and-but
        :op1 (s10yf / 研发-01
            :ARG0 s10ap
            :ARG1 (s10pc / 处理器
                :mod (s10qb / 全部))
            :mod (s10zz / 自主)
            :aspect performance)
        :op2 (s10tg / 提供-01
            :polarity -
            :ARG0 (s10i / company
                :name (s10in / name :op1 "英特尔")
                :mod (s10mk / 制造商
                    :mod (s10cl / 处理器)))
            :ARG1 s10pc
            :aspect performance))
    :op4 (s10xia / 下挫-01
        :ARG0 (s10sk / 股价
            :possessor s10i
            :temporal (s10dr / 当日))
        :ARG1 (s10pct / percentage-entity :value 4.6)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :overlap s1m)
        (document-creation-time :before s2m)
        (s2m :overlap s2f)
        (document-creation-time :overlap s3e)
        (document-creation-time :overlap s3c)
        (document-creation-time :overlap s3h)
        (document-creation-time :overlap s3z)
        (document-creation-time :overlap s4e)
        (document-creation-time :overlap s4c)
        (document-creation-time :overlap s4l)
        (document-creation-time :overlap s4o)
        (document-creation-time :before s5b)
        (document-creation-time :overlap s5p)
        (document-creation-time :before s5y)
        (document-creation-time :overlap s5x)
        (document-creation-time :overlap s5o)
        (document-creation-time :before s6t)
        (s6t :after s6u)
        (document-creation-time :after s6c)
        (document-creation-time :overlap s6w)
        (document-creation-time :before s7y)
        (s7y :overlap s7c)
        (document-creation-time :overlap s7z)
        (document-creation-time :overlap s7cur)
        (document-creation-time :before s7s)
        (s7s :overlap s7tu)
        (s7s :after s7j)
        (document-creation-time :before s7dj)
        (document-creation-time :before s8tu)
        (s8x :before s8tu)
        (document-creation-time :before s8mon)
        (s8mon :overlap s8b)
        (s8b :overlap s8f)
        (document-creation-time :before s8dd)
        (document-creation-time :before s9t)
        (document-creation-time :before s9h)
        (s9h :overlap s9fb)
        (document-creation-time :before s10t)
        (s10t :overlap s10ch)
        (document-creation-time :overlap s10yy)
        (document-creation-time :before s10mo)
        (s10mo :overlap s10fb2)
        (document-creation-time :before s10yf)
        (s10yf :overlap s10tg)
        (document-creation-time :before s10xia)
        (document-creation-time :before s10dr)
        (s10dr :overlap s10xia))
    :modal ((root :modal author)
        (author :full-affirmative s1t)
        (author :full-affirmative s1m)
        (author :full-affirmative s2f)
        (author :full-affirmative s3e)
        (author :full-affirmative s3c)
        (author :full-affirmative s3h)
        (author :neutral-affirmative s3z)
        (author :full-affirmative s4e)
        (author :neutral-affirmative s4c)
        (author :neutral-affirmative s4l)
        (author :neutral-affirmative s4o)
        (author :full-affirmative s5p)
        (author :full-affirmative s5b)
        (author :full-affirmative s5y)
        (author :full-affirmative s5o)
        (author :neutral-affirmative s5x)
        (author :full-affirmative s6t)
        (author :full-affirmative s6u)
        (author :full-affirmative s6w)
        (author :full-affirmative s7c)
        (author :full-affirmative s7z)
        (author :full-affirmative s7s)
        (author :full-affirmative s7tu)
        (author :full-affirmative s7j)
        (author :full-affirmative s7dj)
        (author :full-affirmative s8x)
        (author :full-affirmative s8b)
        (author :full-affirmative s8f)
        (author :full-affirmative s8tu)
        (author :full-affirmative s9t)
        (author :full-negative s9h)
        (author :full-negative s9fb)
        (author :full-affirmative s10t)
        (author :full-affirmative s10ch)
        (author :full-affirmative s10yy)
        (author :full-affirmative s10yf)
        (author :full-negative s10tg)
        (author :full-affirmative s10xia))
    :coref ((s1t :same-event s2f)
        (s2f :same-event s8tu)
        (s1d :same-entity s2q)
        (s2q :same-entity s8q)
        (s1d :same-entity s3d)
        (s3d :same-entity s4h)
        (s4h :same-entity s5h)
        (s5h :same-entity s6d)
        (s1p :same-entity s2p)
        (s2p :same-entity s4ap)
        (s4ap :same-entity s5ap)
        (s5ap :same-entity s6p)
        (s6p :same-entity s8ap)
        (s8ap :same-entity s9ap)
        (s9ap :same-entity s10ap)
        (s1mq :same-entity s6mq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果")
            :mod (s1g / 公司))
        :ARG1 (s1d / 装置
            :name (s1nn / name :op1 "Apple" :op2 "Vision" :op3 "Pro")
            :mod (s1x / 现实
                :mod (s1y / 增强))
            :ord (s1o / ordinal-entity
                :value 1
                :unit (s1u / 款)))
        :aspect performance)
    :op2 (s1p / 定价-01
        :ARG0 s1d
        :ARG1 (s1m / monetary-quantity
            :quant 3499
            :unit (s1mu / 美元))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2t / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2d / product
        :name (s2nn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2h / 活动
        :aspect process
        :temporal (s2w / 星期一
            :mod (s2tm / 时间
                :mod (s2x / 西岸
                    :mod (s2y / country
                        :name (s2yn / name :op1 "美国"))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3a / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3h / 头戴))
        :ARG1 (s3and2 / and
            :op1 (s3f / 传感器
                :quant 5
                :unit (s3fu / 个))
            :op2 (s3g / 镜头
                :quant 12
                :unit (s3gu / 个)))
        :aspect state)
    :op2 (s3b / 配置-01
        :ARG1 (s3sc / 荧幕
            :quant 1
            :unit (s3su / 面)
            :mod (s3k / 4K))
        :ARG2 (s3e / 眼睛
            :quant 2
            :unit (s3eu / 个)
            :mod (s3ge / 各))
        :aspect performance)
    :op3 (s3c / 有-03
        :ARG0 (s3p / 正面
            :part-of (s3t / 头盔))
        :ARG1 (s3r / 荧幕
            :quant 1
            :unit (s3ru / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3e2 / 眼部
                    :possessor (s3u / 用家))
                :aspect activity))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4x / 相同-01
        :ARG0 (s4h / 头盔)
        :ARG1 (s4r / 传闻
            :mod (s4e / 早前))
        :aspect state)
    :op2 (s4k / 控制-01
        :ARG1 s4h
        :instrument (s4and2 / and
            :op1 (s4eye / 眼球)
            :op2 (s4hand / 手部)
            :op3 (s4v / 语音))
        :aspect activity)
    :op3 (s4l / 连线-01
        :ARG0 s4h
        :aspect performance)
    :op4 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4m / 电脑
            :name (s4mn / name :op1 "Mac")
            :possessor (s4c2 / company
                :name (s4n2 / name :op1 "苹果")))
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5h / 配有-01
        :ARG0 (s5hd / 头盔)
        :ARG1 (s5p / 处理器
            :name (s5n / name :op1 "M2")
            :possessor (s5c / company
                :name (s5cn / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 s5c
        :ARG1 (s5ds / 减少-01
            :ARG0 (s5r / 处理器
                :name (s5rn / name :op1 "R1")
                :ARG1-of (s5dv / 研发-01
                    :ARG0 s5c
                    :mod (s5xn / 新)
                    :mod (s5zh / 专门)
                    :aspect performance))
            :ARG1 (s5bt / 不适
                :temporal (s5sh / 时
                    :op1 (s5op / 操作-01
                        :ARG0 (s5u / 用家)
                        :aspect activity)))
            :aspect activity)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6a / 指-02
        :ARG0 (s6c / company
            :name (s6n / name :op1 "苹果"))
        :ARG1 (s6b / 上市-01
            :ARG0 (s6hd / 显示器
                :mod (s6h / 头戴))
            :mod (s6m / 会)
            :place (s6us / country
                :name (s6un / name :op1 "美国"))
            :temporal (s6t / 初
                :op1 (s6y / 明年))
            :aspect performance)
        :aspect performance)
    :op2 (s6p / 为-01
        :ARG0 (s6pr / 价格)
        :ARG1 (s6mq / monetary-quantity
            :quant 3499
            :unit (s6mu / 美元))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7l / 主导-01
        :ARG0 (s7m / company
            :name (s7mn / name :op1 "Meta")
            :ARG0-of (s7ac / 收购-01
                :ARG1 (s7oc / company
                    :name (s7on / name :op1 "Oculus"))
                :temporal (s7d / date-entity
                    :year 2014)
                :aspect performance))
        :ARG1 (s7mk / 市场
            :mod (s7ht / 头盔
                :mod (s7and2 / and
                    :op1 (s7r1 / 现实
                        :mod (s7v1 / 虚拟)
                        :name (s7n1 / name :op1 "VR"))
                    :op2 (s7r2 / 现实
                        :mod (s7v2 / 增强)
                        :name (s7n2 / name :op1 "AR")))))
        :temporal (s7now / 目前)
        :aspect state)
    :op2 (s7sell / 售卖-01
        :ARG1 (s7q / 头盔
            :name (s7qn / name :op1 "Quest" :op2 "Pro")
            :possessor s7m
            :mod (s7ji / 级
                :mod (s7gd / 高端)))
        :other-role (s7pr / monetary-quantity
            :quant 1500
            :unit (s7pu / 美元))
        :temporal (s7tm / 时
            :op1 (s7push / 推出-01
                :ARG1 s7q
                :place (s7us / country
                    :name (s7usn / name :op1 "美国"))
                :mod (s7g / 刚)
                :aspect performance))
        :aspect performance)
    :op3 (s7dn / 降价-01
        :ARG1 s7q
        :goal (s7pr2 / monetary-quantity
            :quant 999
            :unit (s7pu2 / 美元))
        :temporal (s7qi / 其后)
        :aspect performance)
    :op4 (s7pz / 定价-01
        :ARG0 (s7pr3 / product
            :name (s7qn3 / name :op1 "Quest" :op2 "3")
            :mod (s7k / 款
                :mod (s7zn / 最新))
            :topic (s7pu3 / 市场
                :mod (s7pb / 普及)))
        :ARG1 (s7mq / monetary-quantity
            :quant 500
            :unit (s7pu4 / 美元))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8and / and
    :op1 (s8d / 下跌-01
        :ARG0 (s8s / 股价
            :possessor (s8c / company
                :name (s8cn / name :op1 "苹果")))
        :source (s8hi / 高位
            :quant (s8mq / monetary-quantity
                :quant 184
                :unit (s8mu / 美元))
            :mod (s8dy / 当日))
        :temporal (s8hou / 后
            :op1 (s8push / 推出-01
                :ARG1 (s8ap / product
                    :name (s8apn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8cl / 收-01
        :ARG1 (s8sh / 市)
        :temporal (s8mon / 星期一)
        :aspect performance)
    :op3 (s8rep / 报-01
        :ARG1 (s8q2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :aspect performance)
    :op4 (s8f / 跌-01
        :ARG0 s8s
        :ARG1 (s8pc / percentage-entity
            :value 0.8)
        :ARG2 (s8pd / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9and / and
    :op1 (s9inv / 投入-01
        :ARG0 (s9g / 巨擎
            :mod (s9k / 科技)
            :ARG2-of (include-91
                :ARG1 (s9ands / and
                    :op1 (s9mi / company
                        :name (s9mn / name :op1 "微软"))
                    :op2 (s9go / company
                        :name (s9gn / name :op1 "Google"))
                    :op3 (s9dn / 等))))
        :ARG1 (s9comp / 竞逐-01
            :ARG1 (s9pl / 平台
                :mod (s9ai / 对话)
                :mod (s9zn2 / 智能
                    :mod (s9rg / 人工)))
            :aspect activity)
        :manner (s9lx / 陆续)
        :aspect performance)
    :op2 (s9has / 有-03
        :polarity -
        :ARG0 (s9dv / 大会
            :mod (s9dev / 开发商))
        :ARG1 (s9newp / 产品
            :mod (s9xin / 新)
            :mod (s9xg / 相关)
            :possessor (s9ap3 / company
                :name (s9ap3n / name :op1 "苹果"))
            :ARG1-of (s9rel / 发布-01
                :aspect performance))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10sub / subtract-91
    :ARG1 (s10and / and
        :op1 (s10push / 推出-01
            :ARG0 (s10c / company
                :name (s10cn / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10in / 吋)
                :part-of (s10lap / 电脑
                    :name (s10ln / name :op1 "MacBook" :op2 "Air")
                    :mod (s10lt / 型
                        :mod (s10lg / 轻薄))
                    :mod (s10ind / 个人)
                    :mod (s10nb / 笔记本)))
            :mod (s10h / 还)
            :ord (s10o / ordinal-entity
                :value 1
                :unit (s10ci / 次))
            :aspect performance)
        :op2 (s10yi / 一样-01
            :ARG0 (s10and2 / and
                :op1 (s10new / 版本
                    :mod (s10xn / 新)
                    :name (s10nb2 / name :op1 "MacBook" :op2 "Air"))
                :op2 (s10oth / 产品
                    :name (s10mn / name :op1 "Mac")
                    :mod (s10qi / 其他)
                    :ARG1-of (s10rel2 / 发布-01
                        :mod (s10xin2 / 新)
                        :temporal (s10mo / 星期一)
                        :aspect performance)))
            :aspect state)
        :op3 (s10rd / 研发-01
            :ARG0 s10c
            :ARG1 (s10p / 处理器
                :mod (s10quan / 全部)
                :mod (s10zy / 自主))
            :aspect performance)
        :op4 (s10ins / instead-of-91
            :ARG1 s10rd
            :ARG2 (s10tp / 提供-01
                :ARG0 (s10ic / company
                    :name (s10in2 / name :op1 "英特尔")
                    :mod (s10mf / 制造商
                        :mod (s10pc / 处理器)))
                :ARG1 s10p
                :aspect performance))
        :op5 (s10ds / 下挫-01
            :ARG0 (s10sh / 股价
                :possessor s10ic
                :temporal (s10dd / 当日))
            :ARG1 (s10pct / percentage-entity
                :value 4.6)
            :aspect performance))
    :ARG2 (s10upd / 更新-01
        :ARG1 (s10sys / 操作系统
            :mod (s10pl / 平台)
            :mod (s10ge / 各个))
        :mod (s10yr / 年度)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1p)
               (document-creation-time :before s2w)
               (s2w :contained s2t)
               (s2w :contained s2h)
               (document-creation-time :overlap s3a)
               (s3a :overlap s3b)
               (s3a :overlap s3c)
               (s3a :overlap s3z)
               (document-creation-time :overlap s4x)
               (s4x :overlap s4k)
               (s4x :overlap s4l)
               (s4x :overlap s4o)
               (document-creation-time :overlap s5h)
               (document-creation-time :before s5b)
               (s5b :before s5dv)
               (s5b :overlap s5ds)
               (document-creation-time :before s6a)
               (s6a :after s6b)
               (document-creation-time :after s6t)
               (s6t :contained s6b)
               (document-creation-time :overlap s6p)
               (document-creation-time :overlap s7now)
               (s7now :overlap s7l)
               (document-creation-time :before s7d)
               (s7d :overlap s7ac)
               (document-creation-time :before s7push)
               (s7push :overlap s7sell)
               (s7sell :after s7dn)
               (document-creation-time :overlap s7pz)
               (document-creation-time :before s8d)
               (document-creation-time :before s8push)
               (s8d :before s8push)
               (s8d :overlap s8f)
               (document-creation-time :before s8mon)
               (s8mon :contained s8cl)
               (s8cl :overlap s8rep)
               (document-creation-time :before s9inv)
               (s9inv :overlap s9comp)
               (document-creation-time :overlap s9has)
               (s9has :overlap s9rel)
               (document-creation-time :before s10push)
               (s10push :overlap s10rd)
               (s10rd :overlap s10tp)
               (document-creation-time :overlap s10yi)
               (document-creation-time :before s10ds)
               (document-creation-time :before s10dd)
               (s10dd :contained s10ds)
               (document-creation-time :overlap s10upd)
               (document-creation-time :before s10mo)
               (s10mo :contained s10rel2))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1p)
            (author :full-affirmative s2t)
            (author :full-affirmative s2h)
            (author :full-affirmative s3a)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :neutral-affirmative s3z)
            (author :full-affirmative s4x)
            (author :neutral-affirmative s4k)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5h)
            (author :full-affirmative s5b)
            (author :full-affirmative s5dv)
            (author :neutral-affirmative s5ds)
            (author :full-affirmative s6a)
            (author :full-affirmative s6b)
            (author :full-affirmative s6p)
            (author :full-affirmative s7l)
            (author :full-affirmative s7ac)
            (author :full-affirmative s7push)
            (author :full-affirmative s7sell)
            (author :full-affirmative s7dn)
            (author :full-affirmative s7pz)
            (author :full-affirmative s8push)
            (author :full-affirmative s8d)
            (author :full-affirmative s8cl)
            (author :full-affirmative s8rep)
            (author :full-affirmative s8f)
            (author :full-affirmative s9inv)
            (author :full-affirmative s9comp)
            (author :full-negative s9has)
            (author :full-negative s9rel)
            (author :full-affirmative s10push)
            (author :full-affirmative s10yi)
            (author :full-affirmative s10rd)
            (author :full-affirmative s10tp)
            (author :full-affirmative s10ds)
            (author :full-affirmative s10upd)
            (author :full-affirmative s10rel2))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c2)
            (s4c2 :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9ap3)
            (s9ap3 :same-entity s10c)
            (s1d :same-entity s2d)
            (s2d :same-entity s3d)
            (s3d :same-entity s4h)
            (s4h :same-entity s5hd)
            (s5hd :same-entity s6hd)
            (s6hd :same-entity s8ap)
            (s1t :same-event s2t)
            (s2t :same-event s8push)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :possessor company; 装置 :mod 现实; 现实 :mod 增强; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 款; 款; and :op2 定价-01; 定价-01; 定价-01 :ARG0 装置; 定价-01 :ARG1 monetary-quantity ... (1 more)
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :temporal date-entity; date-entity; date-entity :weekday 星期一; 活动 :timezone 西岸; 美国 :part 西岸; 美国; 发布-01 :aspect performance
  you have, the gold does not: 活动 :temporal 星期一; 星期一 :mod 时间; 时间; 时间 :mod 西岸; 西岸 :mod country; country; country :name name; name; name :op1 "美国"; 活动 :aspect performance
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 眼睛 :unit 个; 个; 配置-01 :mod 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部 ... (1 more)
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; and :op3 有-03; 有-03; 有-03 :ARG0 正面; 显示器 :part 正面; 有-03 :ARG1 荧幕; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect state; 有-03 :aspect state
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and :op1 连线-01; 连线-01 :ARG1 product; product; product :name name; name :op1 "Mac"; name :op2 "电脑"; product :possessor company; name; and :op2 操作-01 ... (4 more)
  you have, the gold does not: 相同-01 :ARG0 and; and :op1 传闻; 控制-01 :medium and; and :op2 连线-01; 连线-01 :ARG0 头盔; 连线-01 :other-role 电脑; 电脑; 电脑 :mod Mac; Mac; 电脑 :possessor company; and :op3 操作-01; 操作-01 :ARG0 头盔; 操作-01 :ARG1 电脑; 操作-01 :aspect activity
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product; product; product :name name; name ... (9 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :mod M2; M2; 处理器 :possessor company; 表示-01 :ARG0 company; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod R1; R1; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :ARG0 company ... (5 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 指-02 :aspect state
  you have, the gold does not: and; and :op1 指-02; 上市-01 :mod 会; 会; 指-02 :aspect performance; and :op2 为-01; 为-01; 为-01 :ARG0 价格; 价格; 为-01 :ARG1 monetary-quantity; 为-01 :aspect state
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; 售卖-01 :ARG0 company; 头盔 :mod name; 头盔 :mod 高端; 售卖-01 :place country; name; 售卖-01 :value money-quantity ... (26 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 主导-01 :aspect state; 头盔 :possessor company; 级 :mod 高端; identity-91 :ARG1 头盔; 售卖-01 :other-role monetary-quantity; monetary-quantity; monetary-quantity :quant 1500 ... (24 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元; 报-01 :temporal 收市 ... (3 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; 高位 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :quant 179.58 ... (7 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :ARG0 巨擎; 巨擎 :example and; 投入-01 :ARG1 竞逐-01; 竞逐-01; 竞逐-01 :ARG1 平台; 平台 :mod 智能; 投入-01 :mod 陆续; contrast-91 :ARG2 发布-01; 发布-01 :place 大会; 发布-01 :temporal 就; 就; 发布-01 :polarity -
  you have, the gold does not: and :op1 投入-01; 投入-01 :ARG0 and; and; and :op3 巨擎; 巨擎 :mod 等; 等; 投入-01 :ARG1 竞逐; 竞逐; 竞逐 :ARG1 平台; 对话 :mod 智能; 投入-01 :manner 陆续; and :op2 有-03; 有-03; 有-03 :polarity - ... (4 more)
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统 ... (27 more)
  you have, the gold does not: and :op1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 版本 :mod 电脑; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄; identity-91 :ARG1 电脑; identity-91; identity-91 :ARG2 product; 推出-01 :mod 还 ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap 配置-01(s3)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)) ... (24 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (author :full-affirmative 定价-01(s1)); (document-creation-time :before 星期一(s2)); (星期一(s2) :overlap 发布-01(s2)); (推出-01(s1) :same-event 发布-01(s2)); (装置(s1) :same-entity product(s2)); (company(s1) :same-entity company(s2)); (document-creation-time :overlap 搭载-01(s3)); (document-creation-time :overlap 配置-01(s3)); (document-creation-time :overlap 有-03(s3)); (document-creation-time :overlap 展示-01(s3)); (author :full-affirmative 有-03(s3)); (author :neutral-affirmative 展示-01(s3)); (装置(s1) :same-entity 显示器(s3)); (document-creation-time :overlap 相同-01(s4)); (document-creation-time :overlap 控制-01(s4)); (document-creation-time :overlap 连线-01(s4)); (document-creation-time :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (显示器(s3) :same-entity 头盔(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before 表示-01(s5)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 研发-01(s5)); (document-creation-time :overlap 减少-01(s5)); (document-creation-time :overlap 操作-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)) ... (42 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; identity-91 :ARG1 装置; identity-91; identity-91 :ARG2 product; product; product :name name; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; company :mod 公司; 公司; 装置 :name name; 装置 :mod 现实; 现实 :mod 增强; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 款; 款; and :op2 定价-01; 定价-01 ... (3 more)
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :temporal date-entity; date-entity; date-entity :weekday 星期一; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 活动 :aspect process; 活动 :temporal 星期一; 星期一 :mod 时间; 时间; 时间 :mod 西岸; 西岸 :mod country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :aspect state; 配置-01 :mod 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; 配置-01 :aspect performance; and :op3 有-03; 有-03; 有-03 :ARG0 正面; 头盔 :part 正面; 有-03 :ARG1 荧幕; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect activity; 有-03 :aspect state
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 透过 :manner 控制-01; 透过; 透过 :ARG1 and; 控制-01 :aspect state; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; product; product :name name; name :op2 "电脑"; product :possessor company; 连线-01 :aspect state; and :op2 操作-01 ... (4 more)
  you have, the gold does not: 相同-01 :ARG0 头盔; 控制-01 :instrument and; 控制-01 :aspect activity; and :op3 连线-01; 连线-01 :ARG0 头盔; 连线-01 :aspect performance; and :op4 操作-01; 操作-01 :ARG0 头盔; 操作-01 :ARG1 电脑; 电脑; 电脑 :name name; 电脑 :possessor company; 操作-01 :aspect activity
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op2 "处理器"; company :possessor product; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product; product; product :name name; name :op2 "处理器"; 研发 :ARG1 product; 研发 ... (6 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :name name; 处理器 :possessor company; 表示-01 :ARG0 company; 减少-01 :ARG0 处理器; 处理器; 处理器 :name name; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :ARG0 company; 研发-01 :mod 新; 研发-01 :mod 专门 ... (4 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 指-02 :aspect state
  you have, the gold does not: and; and :op1 指-02; 上市-01 :mod 会; 会; 指-02 :aspect performance; and :op2 为-01; 为-01; 为-01 :ARG0 价格; 价格; 为-01 :ARG1 monetary-quantity; 为-01 :aspect state
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; product; product :name name; 主导-01 :aspect performance; 售卖-01 :ARG0 company; 头盔 :mod name ... (30 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :name name; 现实 :name name; 主导-01 :aspect state; 头盔 :name name; 头盔 :possessor company; 级 :mod 高端; 售卖-01 :other-role monetary-quantity; monetary-quantity; monetary-quantity :quant 1500; monetary-quantity :unit 美元; 美元 ... (22 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 高位 :temporal 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (5 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; 高位 :quant monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 高位 :mod 当日; 推出-01 :aspect performance; and :op2 收-01; 收-01; 收-01 :ARG1 市 ... (12 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; 投入-01 :mod 陆续; contrast-91 :ARG2 发布-01; 发布-01 :ARG0 company; 发布-01 :place 大会; 发布-01 :temporal 就; 就; 发布-01 :polarity -
  you have, the gold does not: and :op1 投入-01; None :ARG2 巨擎; None; None :ARG1 and; and; and :op3 等; 等; 竞逐-01 :aspect activity; 投入-01 :manner 陆续; and :op2 有-03; 有-03; 有-03 :polarity -; 有-03 :ARG0 大会; 有-03 :ARG1 产品 ... (2 more)
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: 推出-01 :ARG1 电脑; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统; 系统 :mod 操作; 操作 ... (25 more)
  you have, the gold does not: subtract-91; subtract-91 :ARG1 and; 推出-01 :ARG1 版本; 电脑 :part 版本; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄; 电脑 :mod 个人; 推出-01 :mod 还; 还; 推出-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (33 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)) ... (23 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (author :full-affirmative 定价-01(s1)); (document-creation-time :before 星期一(s2)); (星期一(s2) :contained 发布-01(s2)); (星期一(s2) :contained 活动(s2)); (author :full-affirmative 活动(s2)); (company(s1) :same-entity company(s2)); (装置(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap 有-03(s3)); (搭载-01(s3) :overlap 展示-01(s3)); (author :full-affirmative 有-03(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 相同-01(s4)); (相同-01(s4) :overlap 控制-01(s4)); (相同-01(s4) :overlap 连线-01(s4)); (相同-01(s4) :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :before 研发-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :neutral-affirmative 减少-01(s5)) ... (46 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1f / 发布-01
        :ARG0 (s1g / 政府
            :mod (s1c / country
                :name (s1n / name :op1 "中国")))
        :ARG1 (s1w / 文件
            :mod (s1z / 中央)
            :ord (s1o / ordinal-entity :value 1)
            :mod (s1y / date-entity :year 2023))
        :temporal (s1d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op2 (s1q / 强调-01
        :ARG0 s1w
        :ARG1 (s1r / 任务
            :mod (s1v / 乡村)
            :mod (s1u / 振兴))
        :aspect performance)
    :op3 (s1t / 提及-01
        :ARG0 s1w
        :ARG1 (s1x / 整治-01
            :mod (s1m / 要)
            :ARG1 (s1p / 问题
                :mod (s1k / 农村)
                :mod (s1j / 彩礼
                    :mod (s1h / 天价)))
            :aspect performance)
        :mod (s1u2 / 其中)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有-03
        :ARG1 (s2g / 政府
            :mod (s2d / 地方)
            :quant (s2p / 部分)
            :ARG0-of (s2f / 发布-01
                :ARG1 (s2w / 文件)))
        :mod (s2t / 也)
        :temporal (s2c / 此前)
        :aspect state)
    :op2 (s2b / 禁止-01
        :ARG0 s2g
        :ARG1 (s2e / 收取-01
            :ARG0 s2g
            :ARG1 (s2q / 彩礼
                :mod (s2r / 天价))
            :aspect performance)
        :aspect performance)
    :op3 (s2h / 要求-02
        :ARG0 s2g
        :ARG2 (s2m / 摒弃-01
            :ARG1 (s2x / 习俗
                :mod (s2z / 这种)
                :ARG0-of (s2v / 落后-01 :aspect state))
            :aspect performance)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3p / 带-03
    :ARG0 (s3j / 记者
        :mod (s3n / newspaper
            :name (s3nn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3y / 您 :refer-person 2nd)
    :ARG2 (s3l / 了解-01
        :ARG0 s3y
        :ARG1 (s3q / 情况
            :mod (s3r / 实际)
            :topic (s3c / 彩礼
                :mod (s3g / country
                    :name (s3gn / name :op1 "中国"))))
        :aspect performance)
    :mod (s3v / 将)
    :topic (s3z / 专题
        :mod (s3x / 新闻)
        :mod (s3w / 本期))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4y / 有-03
        :place (s4m / 民间
            :mod (s4c / country
                :name (s4n / name :op1 "中国")))
        :ARG1 (s4x / 习俗
            :quant 1
            :unit (s4u / 种)
            :topic (s4g / 给予-01
                :ARG0 (s4h / 新郎)
                :ARG1 (s4o / or
                    :op1 (s4f / 财产
                        :quant (s4r / 一部分))
                    :op2 (s4i / 首饰))
                :ARG2 (s4w / 新娘)
                :mod (s4v / 将)
                :temporal (s4t / 时
                    :op1 (s4j / 结婚-01
                        :ARG0 (s4b / 男女 :refer-number plural)
                        :aspect performance))
                :purpose (s4z / 作为-02
                    :ARG2 (s4p / 聘礼
                        :mod s4j)
                    :aspect state)
                :aspect habitual))
        :aspect state)
    :op2 (s4k / 称为-01
        :ARG1 s4x
        :ARG2 (s4q / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5f / 夫妻
        :quant 2
        :unit (s5g / 人))
    :mod (s5t / 通常)
    :temporal (s5h / 后
        :op1 (s5j / 结婚-01
            :aspect performance))
    :purpose (s5u / 用于-01
        :ARG1 s5c
        :ARG2 (s5v / 购置-01
            :ARG1 (s5o / or
                :op1 (s5w / 家具)
                :op2 (s5k / 用品
                    :mod (s5l / 生活)))
            :aspect performance)
        :aspect performance)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6w / 一样-01
        :ARG1 (s6c / 彩礼
            :possessor (s6d / 地区
                :ARG0-of (s6e / 不同-01)))
        :mod (s6r / 通常)
        :polarity -
        :aspect state)
    :op2 (s6k / 决定-01
        :ARG0 (s6n / 女方)
        :ARG1 (s6m / 金额)
        :manner (s6v / 视-01
            :ARG1 (s6b / 条件
                :possessor (s6f / 男方)))
        :temporal (s6q / 前
            :op1 (s6j / 结婚-01
                :aspect performance))
        :mod (s6p / 也)
        :mod (s6g / 会)
        :aspect performance)
    :op3 (s6h / 出现-01
        :ARG0 (s6z / 地区
            :quant (s6x / 大部分)
            :mod (s6y / country
                :name (s6yn / name :op1 "中国")))
        :ARG1 (s6t / 习俗
            :mod (s6zz / 这种))
        :mod (s6u / 均)
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7l / 导致-01
    :ARG0 (s7a / and
        :op1 (s7i / 出现-01
            :ARG0 (s7c / country
                :name (s7n / name :op1 "中国"))
            :ARG1 (s7x / 现象
                :topic (s7y / 萎缩-02
                    :ARG0 (s7p / 人口)
                    :aspect process))
            :aspect performance)
        :op2 (s7j / 均匀-01
            :ARG1 (s7k / 比例
                :possessor (s7q / 男女))
            :polarity -
            :aspect state))
    :ARG1 (s7h / 困难-01
        :ARG1 (s7e / 结婚-01
            :place s7c
            :aspect performance)
        :mod (s7f / 极为)
        :aspect state)
    :temporal (s7t / 近年)
    :mod (s7g / 但)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 促使-01
        :ARG0 (s8c / 情况
            :mod (s8d / 这些))
        :ARG1 (s8f / 费用
            :mod (s8f2 / 彩礼))
        :ARG2 (s8g / 飙升-01
            :ARG0 s8f
            :aspect performance)
        :aspect performance)
    :op2 (s8e / 达到-01
        :ARG0 (s8h / 彩礼
            :mod (s8i / 平均)
            :possessor (s8j / 地区
                :quant (s8k / 部分)))
        :ARG1 (s8l / monetary-quantity
            :quant 140000
            :unit (s8m / 元)
            :mod (s8n / 惊人))
        :aspect performance)
    :op3 (s8o / 出现-01
        :mod (s8p / 甚至)
        :ARG1 (s8q / 情况
            :topic (s8r / and
                :op1 (s8s / 要求-02
                    :ARG0 (s8t / 家属
                        :mod (s8u / 女方))
                    :ARG1 (s8v / 男方)
                    :ARG2 (s8w / 给予-01
                        :ARG0 s8v
                        :ARG1 (s8x / 钱
                            :mod (s8y / 彩礼)
                            :mod (s8z / 至少)
                            :quant 500000
                            :unit (s8aa / 元))
                        :aspect performance)
                    :aspect performance)
                :op2 (s8ab / 拒绝-01
                    :ARG0 s8t
                    :ARG1 (s8ac / 结婚-01
                        :ARG0 (s8ad / 双方
                            :mod (s8ae / 男女))
                        :aspect performance)
                    :mod (s8af / 否则)
                    :aspect performance)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 视-02
        :ARG0 (s9c / 政府
            :mod (s9c2 / country
                :name (s9n / name :op1 "中国")))
        :ARG1 (s9d / 彩礼)
        :ARG2 (s9e / 陋习)
        :aspect state)
    :op2 (s9f / 开始-01
        :ARG1 (s9u / 治理-02
            :ARG0 s9c
            :ARG1 s9d
            :mod (s9v / 逐步)
            :aspect performance)
        :mod (s9w / 便)
        :temporal (s9x / 后
            :op1 (s9q / 进入-01
                :ARG1 (s9y / date-entity :year 2000)
                :aspect performance))
        :aspect performance)
    :op3 (s9g / 发布-01
        :ARG0 s9c
        :ARG1 (s9h / 文件
            :mod (s9z / 中央)
            :ord (s9o / ordinal-entity :value 1)
            :mod (s9p / date-entity :year 2023))
        :temporal (s9d2 / date-entity :year 2023 :month 2)
        :aspect performance)
    :op4 (s9i / 提及-01
        :ARG0 s9h
        :ARG1 (s9j / 整治-01
            :mod (s9l / 要)
            :ARG1 (s9k / 问题
                :mod (s9t / 农村)
                :mod (s9m / 彩礼
                    :mod (s9r / 天价)))
            :aspect performance)
        :mod (s9aa / 其中)
        :mod (s9ab / 就)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 健全-01
        :ARG1 (s10c / 体系
            :mod (s10d / 治理
                :mod (s10e / 乡村))
            :ARG1-of (s10f / 领导-01
                :ARG0 (s10g / 党组织)
                :aspect state))
        :aspect performance)
    :op2 (s10h / 加强-01
        :ARG1 (s10i / 建设-01
            :ARG1 (s10j / 文明
                :mod (s10k / 精神)
                :mod (s10l / 农村))
            :aspect performance)
        :aspect performance)
    :op3 (s10m / 开展-01
        :ARG0 (s10n / and
            :op1 (s10o / 党员)
            :op2 (s10p / 干部))
        :ARG1 (s10q / 治理-02
            :ARG1 (s10r / 问题
                :mod (s10s / 突出)
                :mod (s10t / 领域
                    :mod (s10u / 重点))
                :topic (s10v / and
                    :op1 (s10w / 彩礼
                        :mod (s10x / 高价))
                    :op2 (s10y2 / 大操大办)
                    :op3 (s10z / 等))))
        :aspect performance)
    :op4 (s10aa / 示范-01
        :ARG0 s10n
        :mod (s10ab / 带头)
        :aspect performance)
    :op5 (s10ac / 推进-01
        :ARG1 (s10ad / 改革-01
            :ARG1 (s10ae / 习俗
                :mod (s10af / 丧葬)
                :mod (s10ag / 农村))
            :aspect performance)
        :aspect performance)
    :op6 (s10ah / 意见
        :ARG0 (s10ai / government-organization
            :name (s10aj / name
                :op1 "中共"
                :op2 "中央"
                :op3 "国务院"))
        :topic (s10ak / 做好-01
            :ARG1 (s10al / 工作
                :mod (s10am / 重点)
                :mod (s10an / 推进-01
                    :ARG1 (s10ao / 振兴
                        :mod (s10ap / 乡村))
                    :mod (s10aq / 全面)
                    :aspect performance)
                :temporal (s10ar / date-entity :year 2023))
            :aspect performance)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 有-03
        :ARG1 (s11g / 政府
            :mod (s11h2 / 地方)
            :ARG0-of (s11f / 发布-01
                :ARG1 (s11w / 文件)))
        :mod (s11t / 也)
        :temporal (s11c / 此前)
        :aspect state)
    :op2 (s11j / 举行-01
        :ARG0 s11g
        :ARG1 (s11k / 活动
            :mod (s11m / 相关))
        :aspect performance)
    :op3 (s11b / 禁止-01
        :ARG0 s11g
        :ARG1 (s11n / 收取-01
            :ARG0 (s11d / 女方)
            :ARG1 (s11p / 彩礼
                :mod (s11q / 天价))
            :aspect performance)
        :aspect performance)
    :op4 (s11r / 举办-01
        :ARG1 (s11s / 婚礼
            :mod (s11v / 集体))
        :place (s11u / 体育馆)
        :aspect performance)
    :op5 (s11x / 要求-02
        :ARG0 s11g
        :ARG1 s11d
        :ARG2 (s11z / 签署-01
            :ARG0 s11d
            :ARG1 (s11aa / 承诺书
                :mod (s11ab / 公开))
            :aspect performance)
        :purpose (s11ac / 抵制-01
            :ARG1 s11p
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12g / 得到-01
        :ARG1 (s12j / 肯定-01
            :ARG1 (s12k / 举措
                :mod (s12l / 这))
            :aspect performance)
        :polarity -
        :mod (s12n / 并)
        :aspect performance)
    :ARG2 (s12o / and
        :op1 (s12r / 回复-03
            :ARG0 (s12p / 网民
                :quant (s12q / 大部分))
            :ARG1 (s12s / 留言
                :mod (s12t / 相关))
            :place (s12u / 下方)
            :aspect performance)
        :op2 (s12c / 认为-01
            :ARG0 s12p
            :ARG1 (s12w / identity-91
                :ARG1 s12k
                :ARG2 (s12x / 本末倒置))
            :aspect state)
        :op3 (s12m / 管理-01
            :ARG1 (s12y / 思想
                :mod (s12z / 重男轻女)
                :ARG1-of (s12e / 存在-01
                    :ARG0 (s12aa / 民众)
                    :aspect state))
            :mod (s12ab / 应当)
            :mod (s12ac / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1t)
               (s1f :after s1x)
               (s1f :before s2c)
               (s2c :overlap s2y)
               (s2y :overlap s2f)
               (s2y :overlap s2b)
               (s2b :overlap s2e)
               (s2y :overlap s2h)
               (s2h :after s2m)
               (s2m :overlap s2v)
               (document-creation-time :overlap s3p)
               (s3p :overlap s3l)
               (document-creation-time :overlap s4y)
               (s4y :overlap s4t)
               (s4t :overlap s4g)
               (s4y :overlap s4k)
               (s4y :overlap s4j)
               (document-creation-time :overlap s5x)
               (s5x :before s5j)
               (s5x :overlap s5h)
               (s5x :overlap s5u)
               (s5u :overlap s5v)
               (document-creation-time :overlap s6w)
               (s6k :after s6j)
               (s6k :overlap s6q)
               (s6k :overlap s6v)
               (document-creation-time :overlap s6h)
               (document-creation-time :before s7t)
               (s7t :overlap s7l)
               (s7l :overlap s7i)
               (s7i :overlap s7y)
               (s7l :overlap s7j)
               (s7l :overlap s7h)
               (s7h :overlap s7e)
               (document-creation-time :before s8b)
               (s8b :overlap s8g)
               (document-creation-time :before s8e)
               (document-creation-time :before s8o)
               (s8o :overlap s8s)
               (s8s :after s8w)
               (s8o :overlap s8ab)
               (s8ab :after s8ac)
               (document-creation-time :overlap s9b)
               (document-creation-time :before s9f)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9g)
               (s9g :overlap s9i)
               (s9i :after s9j)
               (s9f :overlap s9u)
               (s9f :before s9q)
               (s9f :overlap s9x)
               (document-creation-time :before s9y)
               (s9y :overlap s9q)
               (document-creation-time :before s10ak)
               (s10ak :overlap s10b)
               (s10ak :overlap s10h)
               (s10ak :overlap s10i)
               (s10ak :overlap s10f)
               (s10ak :overlap s10m)
               (s10m :overlap s10q)
               (s10ak :overlap s10aa)
               (s10ak :overlap s10ac)
               (s10ac :overlap s10ad)
               (s10ak :overlap s10an)
               (document-creation-time :before s10ar)
               (s10ar :overlap s10ak)
               (s1f :before s11c)
               (s11c :overlap s11y)
               (s11y :overlap s11f)
               (s11y :overlap s11j)
               (s11y :overlap s11b)
               (s11b :overlap s11n)
               (s11y :overlap s11r)
               (s11y :overlap s11x)
               (s11x :after s11z)
               (s11x :after s11ac)
               (document-creation-time :before s12g)
               (s12g :overlap s12j)
               (document-creation-time :before s12r)
               (s12r :overlap s12c)
               (s12c :after s12m)
               (document-creation-time :overlap s12e))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1x)
            (author :full-affirmative s2y)
            (author :full-affirmative s2b)
            (author :full-affirmative s2e)
            (author :full-affirmative s2h)
            (author :full-affirmative s2f)
            (author :full-affirmative s2m)
            (author :full-affirmative s2v)
            (author :full-affirmative s3p)
            (author :full-affirmative s3l)
            (author :full-affirmative s4y)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4k)
            (author :full-affirmative s4z)
            (author :full-affirmative s5x)
            (author :full-affirmative s5j)
            (author :full-affirmative s5u)
            (author :full-affirmative s5v)
            (author :full-affirmative s6k)
            (author :full-affirmative s6v)
            (author :full-affirmative s6j)
            (author :full-affirmative s6h)
            (author :full-negative s6w)
            (author :full-affirmative s7l)
            (author :full-affirmative s7i)
            (author :full-affirmative s7y)
            (author :full-negative s7j)
            (author :full-affirmative s7h)
            (author :full-affirmative s7e)
            (author :full-affirmative s8b)
            (author :full-affirmative s8g)
            (author :full-affirmative s8e)
            (author :full-affirmative s8o)
            (author :full-affirmative s8s)
            (author :full-affirmative s8w)
            (author :full-affirmative s8ab)
            (author :full-affirmative s8ac)
            (author :full-affirmative s9b)
            (author :full-affirmative s9f)
            (author :full-affirmative s9q)
            (author :full-affirmative s9g)
            (author :full-affirmative s9i)
            (author :full-affirmative s9j)
            (author :full-affirmative s9u)
            (author :full-affirmative s10b)
            (author :full-affirmative s10h)
            (author :full-affirmative s10i)
            (author :full-affirmative s10f)
            (author :full-affirmative s10m)
            (author :full-affirmative s10q)
            (author :full-affirmative s10aa)
            (author :full-affirmative s10ac)
            (author :full-affirmative s10ad)
            (author :full-affirmative s10ak)
            (author :full-affirmative s10an)
            (author :full-affirmative s11y)
            (author :full-affirmative s11j)
            (author :full-affirmative s11b)
            (author :full-affirmative s11n)
            (author :full-affirmative s11r)
            (author :full-affirmative s11x)
            (author :full-affirmative s11z)
            (author :full-affirmative s11ac)
            (author :full-affirmative s11f)
            (author :full-negative s12g)
            (author :full-affirmative s12j)
            (author :full-affirmative s12r)
            (author :full-affirmative s12c)
            (author :full-affirmative s12m))
    :coref ((s1g :same-entity s9c)
            (s1w :same-entity s9h)
            (s2g :subset-of s11g)
            (s1j :same-entity s2q)
            (s2q :same-entity s9m)
            (s9m :same-entity s11p)
            (s2x :same-entity s4x)
            (s4x :same-entity s6t)
            (s6n :same-entity s11d)
            (s6f :same-entity s8v)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1d / 发布-01
    :ARG0 (s1g / 政府 :mod (s1c / country :name (s1n / name :op1 "中国")))
    :ARG1 (s1w / 文件 :mod (s1m / 中央) :ord (s1o / ordinal-entity :value 1)
        :ARG0-of (s1e / 强调-01
            :ARG1 (s1r / 任务 :mod (s1v / 乡村) :mod (s1x / 振兴))
            :aspect performance)
        :ARG0-of (s1p / 提及-01
            :mod (s1y / 其中)
            :ARG1 (s1z / 整治-01
                :mod (s1yao / 要)
                :ARG1 (s1q / 问题 :mod (s1u / 农村) :topic (s1pr / 彩礼 :mod (s1tj / 天价)))
                :aspect performance)
            :aspect performance))
    :temporal (s1t / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2y / 有-03
    :mod (也)
    :temporal (s2b / 此前)
    :ARG1 (s2d / 发布-01
        :ARG0 (s2g / 政府 :mod (s2l / 地方) :quant (部分))
        :ARG1 (s2w / 文件
            :ARG0-of (s2j / 禁止-01
                :ARG1 (s2k / 收取-01 :ARG1 (s2c / 彩礼 :mod (s2t / 天价)) :aspect activity)
                :aspect state)
            :ARG0-of (s2yq / 要求-02
                :ARG2 (s2m / 摒弃-01
                    :ARG1 (s2h / 习俗 :mod (s2z / 这种) :ARG1-of (s2ls / 落后-01 :aspect state))
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3j / 记者 :mod (s3w / 维基) :mod (s3xw / 新闻))
    :ARG1 (s3you / 您 :refer-person 2nd :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG0 s3you
        :ARG1 (s3q / 情况 :mod (s3sj / 实际) :mod (s3cl / 彩礼 :mod (s3c / country :name (s3cn / name :op1 "中国"))))
        :aspect state)
    :topic (s3t / 专题 :mod (s3b / 本期) :mod (s3n / 新闻))
    :mod (将)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4y / 有-03
    :aspect state
    :place (s4m / 民间 :mod (s4c / country :name (s4cn / name :op1 "中国")))
    :ARG1 (s4xi / 习俗 :quant 1 :unit (种)
        :ARG1-of (s4ch / 称为-01 :ARG2 (s4cl / 彩礼) :aspect state))
    :topic (s4g / 给予-01
        :ARG0 (s4xl / 新郎)
        :ARG1 (s4cc / and :op1 (s4fc / 财产 :quant (s4yb / 一部分)) :op2 (s4sx / 首饰))
        :ARG2 (s4xn / 新娘)
        :mod (将)
        :temporal (s4sh / 时 :mod (当) :op1 (s4jh / 结婚-01 :ARG0 (s4nv / 男女 :refer-number plural) :aspect habitual))
        :purpose (s4zz / 作为-02 :ARG1 (s4pl / 聘礼 :mod (s4jh2 / 结婚-01)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5f / 夫妻 :quant 2 :unit (人))
    :mod (通常)
    :temporal (s5h / 后 :op1 (s5m / 结婚-01))
    :purpose (s5y / 用于-01
        :ARG1 s5c
        :ARG2 (s5g / 购置-01 :ARG1 (s5a / and :op1 (s5b / 家具) :op2 (s5u / 用品 :mod (s5v / 生活))) :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6yy / 一样-01
        :polarity -
        :ARG1 (s6c / 彩礼 :possessor (s6d / 地区 :ARG1-of (s6e / 不同-01 :aspect state)))
        :mod (通常)
        :aspect state)
    :op2 (s6jd / 决定-01
        :ARG0 (s6nv / 女方)
        :ARG1 (s6jm / 金额)
        :mod (也)
        :mod (会)
        :temporal (s6qi / 前 :op1 (s6jh / 结婚-01))
        :manner (s6sh / 视-01 :ARG0 s6nv :ARG1 (s6tj / 条件 :possessor (s6nm / 男方)))
        :aspect performance)
    :op3 (s6cx / 出现-01
        :mod (均)
        :ARG1 (s6xi / 习俗 :mod (这种))
        :place (s6cc / 地区 :quant (s6dx / 大部分) :mod (s6cy / country :name (s6cy2 / name :op1 "中国")))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7r / have-reason-91
    :mod (但)
    :temporal (s7n / 近年)
    :ARG1 (s7k / 困难-01
        :ARG1 (s7h / 结婚-01 :place (s7zg / country :name (s7zn / name :op1 "中国")))
        :mod (极为)
        :aspect state)
    :ARG2 (s7a / and
        :op1 (s7c / 出现-01
            :ARG0 s7zg
            :ARG1 (s7x / 现象 :mod (s7w / 萎缩-02 :ARG1 (s7p / 人口))))
        :op2 (s7j / 均匀-01
            :ARG1 (s7b / 比例 :possessor (s7bn / 男女 :refer-number plural))
            :polarity -
            :aspect state)))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 促使-01
        :ARG0 (s8q / 情况 :mod (这些))
        :ARG1 (s8f / 费用 :mod (彩礼))
        :ARG2 (s8s / 飙升-01 :ARG0 s8f :aspect performance)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8pj / 彩礼 :mod (平均) :possessor (s8dq / 地区 :quant (部分)))
        :ARG1 (monetary-quantity :quant 140000 :unit (元) :mod (惊人))
        :aspect performance)
    :op3 (s8c / 出现-01
        :mod (甚至)
        :ARG1 (s8q2 / 要求-02
            :ARG0 (s8jt / 家属 :mod (女方))
            :ARG1 (s8nf / 男方)
            :ARG2 (s8g2 / 给予-01
                :ARG0 s8nf
                :ARG1 (s8qq / 钱 :mod (彩礼) :quant (monetary-quantity :quant 500000 :unit (元) :mod (至少)))
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op4 (s8j / 拒绝-01
        :ARG0 s8nf
        :mod (否则)
        :ARG1 (s8jh / 结婚-01 :ARG0 (s8sf / 双方 :mod (男女)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府 :mod (s9c / country :name (s9n / name :op1 "中国")))
        :ARG1 (s9p / 彩礼)
        :ARG2 (s9pl / 陋习)
        :aspect state)
    :op2 (s9kk / 开始-01
        :ARG1 (s9k / 治理-01
            :ARG0 s9g
            :ARG1 s9p
            :manner (逐步)
            :temporal (s9h / 后 :op1 (s9j / 进入-01 :ARG1 (s9y / date-entity :year 2000)))
            :aspect activity)
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件 :mod (s9zh / 中央) :ord (s9o / ordinal-entity :value 1)
            :ARG0-of (s9t / 提及-01
                :mod (s9ju / 其中)
                :mod (就)
                :ARG1 (s9z / 整治-01
                    :mod (s9yao / 要)
                    :ARG1 (s9q / 问题 :mod (s9u / 农村) :topic (s9x / 彩礼 :mod (s9tj / 天价)))
                    :aspect performance)
                :aspect performance))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10o / 意见
    :ARG0 (s10g / government-organization :name (s10gn / name :op1 "中共" :op2 "中央" :op3 "国务院"))
    :topic (s10zb / 做好-00
        :ARG1 (s10w / 工作 :mod (重点) :mod (全面) :temporal (s10y / date-entity :year 2023))
        :aspect performance)
    :topic (s10a / and
        :op1 (s10h / 健全-00 :ARG1 (s10tx / 体系 :mod (乡村) :mod (治理)) :aspect state)
        :op2 (s10j / 加强-00 :ARG1 (s10jj / 建设 :mod (农村) :mod (精神) :mod (文明)) :aspect performance)
        :op3 (s10kk / 开展-01
            :ARG0 (s10dy / 党员)
            :ARG1 (s10zh / 治理-01
                :mod (专项)
                :ARG1 (s10wt / 问题 :mod (突出) :topic (彩礼 :mod (高价))))
            :aspect performance)
        :op4 (s10tj / 推进-01 :ARG1 (s10gg / 改革 :mod (习俗 :mod (丧葬)) :mod (农村)) :aspect performance)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :mod (也)
        :temporal (此前)
        :ARG0 (s11g / 政府 :mod (地方))
        :ARG1 (s11w / 文件)
        :aspect performance)
    :op2 (s11j / 举行-01
        :ARG0 s11g
        :ARG1 (s11hd / 活动 :mod (相关))
        :aspect performance)
    :op3 (s11jj / 禁止-01
        :ARG0 s11g
        :ARG1 (s11k / 收取-01 :ARG0 (s11nv / 女方) :ARG1 (s11pc / 彩礼 :mod (天价)))
        :aspect state)
    :op4 (s11b / 举办-01
        :mod (并)
        :ARG0 s11g
        :ARG1 (s11wd / 婚礼 :mod (集体))
        :place (s11ty / 体育馆)
        :aspect performance)
    :op5 (s11q / 要求-02
        :ARG0 s11g
        :ARG1 s11nv
        :ARG2 (s11sign / 签署-01 :ARG0 s11nv :ARG1 (s11cn / 承诺书 :mod (公开)) :aspect performance)
        :purpose (s11d / 抵制-01 :ARG1 (s11pd / 彩礼 :mod (天价)) :aspect state)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12d / 得到-01
        :ARG0 (s12j / 举措 :mod (这))
        :ARG1 (s12jd / 肯定)
        :polarity -
        :mod (并)
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12h / 回复-03
            :ARG0 (s12w / 网民 :quant (大部分))
            :ARG1 (s12lw / 留言 :mod (相关))
            :place (s12xf / 下方)
            :aspect performance)
        :op2 (s12r / 认为-01
            :ARG0 s12w
            :ARG1 (s12x / and
                :op1 (s12bm / 本末倒置-00 :ARG1 s12j :aspect state)
                :op2 (s12gl / 管理-01
                    :mod (应当)
                    :mod (先)
                    :ARG1 (s12si / 思想 :mod (重男轻女) :ARG1-of (s12c / 存在-01 :ARG0 (s12mz / 民众) :aspect state)))))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1d)
               (s1t :overlap s1e)
               (s1t :overlap s1p)
               (s1t :overlap s1z)
               (document-creation-time :before s2b)
               (s2b :overlap s2y)
               (s2y :overlap s2d)
               (s2d :overlap s2j)
               (s2d :overlap s2k)
               (s2d :overlap s2yq)
               (s2d :overlap s2m)
               (document-creation-time :before s3d)
               (s3d :overlap s3l)
               (document-creation-time :overlap s4y)
               (s4y :overlap s4g)
               (s4g :overlap s4jh)
               (s4g :overlap s4jh2)
               (s4g :overlap s4zz)
               (document-creation-time :overlap s5j)
               (s5j :overlap s5y)
               (s5j :overlap s5g)
               (s5j :overlap s5m)
               (document-creation-time :overlap s6a)
               (s6a :overlap s6yy)
               (s6a :overlap s6jd)
               (s6a :overlap s6cx)
               (document-creation-time :overlap s7r)
               (s7r :overlap s7k)
               (s7r :overlap s7c)
               (s7r :overlap s7j)
               (document-creation-time :before s8a)
               (s8a :overlap s8p)
               (s8a :overlap s8d)
               (s8a :overlap s8c)
               (s8a :overlap s8j)
               (document-creation-time :before s9d)
               (s9d :overlap s9f)
               (s9f :overlap s9v)
               (s9f :overlap s9kk)
               (s9f :overlap s9t)
               (s9kk :overlap s9k)
               (s9k :overlap s9j)
               (document-creation-time :overlap s10o)
               (document-creation-time :before s11f)
               (s11f :overlap s11j)
               (s11f :overlap s11jj)
               (s11f :overlap s11b)
               (s11f :overlap s11q)
               (s11f :overlap s11k)
               (s11f :overlap s11sign)
               (s11f :overlap s11d)
               (document-creation-time :before s12d)
               (s12d :overlap s12h)
               (s12d :overlap s12r)
               (s12d :overlap s12gl)
               (s12d :overlap s12c))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s1z)
            (author :full-affirmative s2y)
            (author :full-affirmative s2d)
            (author :full-affirmative s2j)
            (author :full-affirmative s2k)
            (author :full-affirmative s2yq)
            (author :full-affirmative s2m)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4y)
            (author :full-affirmative s4g)
            (author :full-affirmative s4jh)
            (author :full-affirmative s4zz)
            (author :full-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-affirmative s5m)
            (author :full-negative s6yy)
            (author :full-affirmative s6jd)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6cx)
            (author :full-affirmative s7k)
            (author :full-affirmative s7c)
            (author :full-negative s7j)
            (author :full-affirmative s8p)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8c)
            (author :full-affirmative s8g2)
            (author :full-affirmative s8j)
            (author :full-affirmative s9v)
            (author :full-affirmative s9kk)
            (author :full-affirmative s9k)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s10o)
            (author :full-affirmative s10h)
            (author :full-affirmative s10j)
            (author :full-affirmative s10kk)
            (author :full-affirmative s10zh)
            (author :full-affirmative s10tj)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11jj)
            (author :full-affirmative s11b)
            (author :full-affirmative s11q)
            (author :full-affirmative s11sign)
            (author :full-affirmative s11d)
            (author :full-negative s12d)
            (author :full-affirmative s12h)
            (author :full-affirmative s12r)
            (author :full-affirmative s12gl)
            (author :full-affirmative s12bm)
            (author :full-affirmative s12c))
    :coref ((s1d :same-event s9f)
            (s1z :same-event s9z)
            (s1g :same-entity s9g)
            (s1w :same-entity s9w)
            (s1c :same-entity s7zg)
            (s2c :same-entity s4cl)
            (s4cl :same-entity s5c)
            (s5c :same-entity s6c)
            (s4xi :same-entity s6xi)
            (s4cl :same-entity s9p)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 提及-01 :aspect state; 发布-01 :time date-entity; 发布-01 :purpose 强调-01; 任务 :mod 振兴-01 ... (4 more)
  you have, the gold does not: and; and :op1 发布-01; 发布-01 :ARG0 政府; 政府; 政府 :mod country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 发布-01 :temporal date-entity; and :op2 强调-01; 强调-01 :ARG0 文件; 任务 :mod 乡村; 任务 :mod 振兴; 振兴 ... (7 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 发布-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01 ... (7 more)
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG1 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 发布-01 :ARG0 政府; 有-03 :mod 也; 也; 有-03 :temporal 此前; 有-03 :aspect state; 禁止-01 :ARG0 政府; 收取-01 :ARG0 政府; 禁止-01 :aspect performance ... (8 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 了解-01 :aspect process; 带-01 :ARG2 person; person; person :name name; name; name :op1 "您"; person :refer-person "2nd" ... (4 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod newspaper; name :op2 "新闻"; 带-03 :ARG1 您; 您; 您 :refer-person 2nd; 带-03 :ARG2 了解-01; 了解-01 :ARG0 您; 了解-01 :aspect performance; 带-03 :mod 将; 带-03 :topic 专题; 专题 :mod 本期; 带-03 :aspect performance
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; name; and :op2 给予-01; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and ... (5 more)
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :place 民间; 有-03 :ARG1 习俗; 习俗 :topic 给予-01; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; 给予-01 :ARG2 新娘; 给予-01 :mod 将; 将; 男女 :refer-number plural; 结婚-01 :aspect performance ... (9 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品 ... (1 more)
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :mod 通常; 通常; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 or ... (5 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 视-01 :ARG0 女方; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01 ... (2 more)
  you have, the gold does not: and; and :op1 一样-01; 彩礼 :possessor 地区; 不同-01 :ARG0 地区; 不同-01; 一样-01 :mod 通常; 一样-01 :polarity -; 一样-01 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 决定-01 :mod 会 ... (6 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; 比例 :mod 男女; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country ... (8 more)
  you have, the gold does not: 导致-01 :ARG0 and; 出现-01 :ARG0 country; 现象 :topic 萎缩-02; 萎缩-02; 萎缩-02 :ARG0 人口; 萎缩-02 :aspect process; 比例 :possessor 男女; 均匀-01 :polarity -; 导致-01 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect performance; 困难-01 :mod 极为 ... (5 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01; 给予-01 :ARG1 monetary-quantity ... (14 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :mod 甚至; 甚至; 出现-01 :ARG1 情况; 情况 :topic and; and ... (24 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后 ... (14 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :mod country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG1 治理-02; 治理-02 :ARG0 政府; 治理-02 :ARG1 彩礼; 治理-02 :mod 逐步 ... (30 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; 加强-01 :aspect process; and :op3 and; and :op1 带头-01; 带头-01; 带头-01 :ARG0 and; 带头-01 :ARG1 示范; 示范; 带头-01 :aspect process ... (36 more)
  you have, the gold does not: 治理 :mod 乡村; 领导-01 :ARG1 体系; 健全-01 :aspect performance; 建设-01 :ARG1 文明; 文明 :mod 农村; 建设-01 :aspect performance; 加强-01 :aspect performance; and :op3 开展-01; 开展-01 :ARG0 and; 开展-01 :ARG1 治理-02; 治理-02; 治理-02 :ARG1 问题; 问题 :mod 领域; 问题 :topic and ... (20 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; and :op1 发布-01; 发布-01 :aspect performance; 收取-01 :ARG0 person; person; person :mod 女方; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01 ... (9 more)
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG1 政府; 有-03 :mod 也; 也; 有-03 :temporal 此前; 有-03 :aspect state; 收取-01 :ARG0 女方; 禁止-01 :aspect performance; and :op4 举办-01; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方 ... (5 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: 得到-01 :ARG0 举措; 举措 :quant 1; 得到-01 :ARG1 肯定; 肯定; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance ... (12 more)
  you have, the gold does not: 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :ARG1 举措; 肯定-01 :aspect performance; 得到-01 :mod 并; 并; and :op1 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :ARG1 留言; 回复-03 :place 下方; 回复-03 :aspect performance; and :op2 认为-01; 认为-01 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)) ... (64 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (发布-01(s1) :before 此前(s2)); (此前(s2) :overlap 有-03(s2)); (有-03(s2) :overlap 发布-01(s2)); (有-03(s2) :overlap 禁止-01(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (有-03(s2) :overlap 要求-02(s2)); (要求-02(s2) :after 摒弃-01(s2)); (摒弃-01(s2) :overlap 落后-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative 要求-02(s2)); (author :full-affirmative 落后-01(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (document-creation-time :overlap 有-03(s4)); (有-03(s4) :overlap 时(s4)); (时(s4) :overlap 给予-01(s4)); (有-03(s4) :overlap 称为-01(s4)); (有-03(s4) :overlap 结婚-01(s4)); (author :full-affirmative 有-03(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (习俗(s2) :same-entity 习俗(s4)); (document-creation-time :overlap 交还-01(s5)) ... (89 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 彩礼; 提及-01 :aspect state; 发布-01 :time date-entity ... (8 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 强调-01 :ARG0 文件; 任务 :mod 乡村; 任务 :mod 振兴; 振兴; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :mod 其中; 其中 ... (4 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d ... (9 more)
  you have, the gold does not: 有-03; 有-03 :mod None; None; 有-03 :temporal 此前; 有-03 :ARG1 发布-01; 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant None; None; 禁止-01 :ARG0 文件; 收取-01 :aspect activity; 要求-02 :ARG0 文件; 要求-02 ... (6 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; name :op1 "维基"; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 情况 :topic 彩礼; name; 了解-01 :aspect process; 带-01 :ARG2 person ... (10 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod 维基; 维基; 记者 :mod 新闻; 带-03 :ARG1 您; 您; 您 :refer-person 2nd; 您 :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 您; 情况 :mod 彩礼; 了解-01 :aspect state; 带-03 :topic 专题 ... (5 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 习俗 :unit 种; 种; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; name; and :op2 给予-01; 给予-01 :ARG1 新娘 ... (5 more)
  you have, the gold does not: 有-03; 有-03 :aspect state; 有-03 :place 民间; 有-03 :ARG1 习俗; 习俗 :unit None; None; 称为-01 :ARG2 彩礼; 称为-01 :aspect state; 有-03 :topic 给予-01; 给予-01 :ARG1 and; 给予-01 :ARG2 新娘; 给予-01 :mod None; None; 时 :mod None ... (8 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; 购置-01 :aspect habitual; 交还-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit None; None; 交还-01 :mod None; None; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 and; 购置-01 :aspect performance ... (2 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :mod 也; 也; 男方 :possessor 条件 ... (6 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 彩礼 :possessor 地区; 不同-01 :ARG1 地区; 不同-01; 不同-01 :aspect state; 一样-01 :mod None; None; 一样-01 :aspect state; and :op2 决定-01; 决定-01 :mod None; None; 决定-01 :mod None ... (11 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; 出现-01 :aspect performance; 比例 :mod 男女; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚 ... (11 more)
  you have, the gold does not: have-reason-91; have-reason-91 :mod None; None; have-reason-91 :temporal 近年; have-reason-91 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 困难-01 :mod None; None; 困难-01 :aspect state; have-reason-91 :ARG2 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-02 ... (5 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 情况 :mod 这些; 这些; 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 彩礼; 达到-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 彩礼 ... (32 more)
  you have, the gold does not: 情况 :mod None; None; 促使-01 :ARG1 费用; 费用 :mod None; None; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 s8x彩礼; s8x彩礼; s8x彩礼 :mod None; None; s8x彩礼 :possessor 地区; 地区 :quant None; None ... (36 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01 ... (19 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :mod country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG1 治理-01; 治理-01; 治理-01 :ARG0 政府; 治理-01 :ARG1 彩礼 ... (28 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and :op1 健全-01; 健全-01; 健全-01 :ARG1 体系; 体系 :mod 领导-01; 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 乡村; 治理 :aspect process; 健全-01 :aspect process ... (84 more)
  you have, the gold does not: 意见 :ARG0 government-organization; 意见 :topic 做好-00; 做好-00; 做好-00 :ARG1 工作; 工作 :mod None; None; 工作 :mod None; None; 工作 :temporal date-entity; 做好-00 :aspect performance; 意见 :topic and; and :op1 健全-00; 健全-00; 健全-00 :ARG1 体系 ... (35 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 政府 :mod 地方; 地方; 活动 :mod 相关; 相关; 收取-01 :ARG0 person; person; person :mod 女方; 彩礼 :mod 天价; 天价; 收取-01 :aspect performance; and :temporal 此前; 此前 ... (18 more)
  you have, the gold does not: 发布-01 :mod None; None; 发布-01 :temporal None; None; 政府 :mod None; None; 活动 :mod None; None; 收取-01 :ARG0 女方; 彩礼 :mod None; None; and :op4 举办-01; 举办-01 :mod None; None ... (16 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: 举措 :mod 这; 这; 举措 :quant 1; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 网民 :quant 大部分; 大部分; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措 ... (19 more)
  you have, the gold does not: 举措 :mod None; None; 得到-01 :mod None; None; and :op1 回复-03; 回复-03; 回复-03 :ARG0 网民; 网民 :quant None; None; 回复-03 :ARG1 留言; 留言 :mod None; None; 回复-03 :place 下方; 回复-03 :aspect performance ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (发布-01(s1) :overlap 提及-01(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative 称为-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)) ... (75 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (date-entity(s1) :overlap 强调-01(s1)); (date-entity(s1) :overlap 提及-01(s1)); (date-entity(s1) :overlap 整治-01(s1)); (document-creation-time :before 此前(s2)); (此前(s2) :overlap 有-03(s2)); (有-03(s2) :overlap 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (发布-01(s2) :overlap 收取-01(s2)); (发布-01(s2) :overlap 要求-02(s2)); (发布-01(s2) :overlap 摒弃-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative 要求-02(s2)); (document-creation-time :before 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (document-creation-time :overlap 有-03(s4)); (有-03(s4) :overlap 给予-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-02(s4)); (author :full-affirmative 有-03(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (彩礼(s2) :same-entity 彩礼(s4)); (document-creation-time :overlap 交还-01(s5)); (交还-01(s5) :overlap 用于-01(s5)) ... (58 more)

## Practice document 4 (zh-t0012)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 直言 重考 DSE 对 其 压力 很 大 ， 但 其 考入 香港 中文 大学 的 目标 随着 时间 的 推移 只会 愈发 坚定 。
2	阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一个 他 并 不 感兴趣 的 专业 ， 他 对此 感到 十分 痛苦 ， 最后 在 入学 一个 月 后 下定 决心 退学 重考 DSE 。
3	阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ， 他 重新 加入 了 DSE 考生 的 队伍 。
4	提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ， 但 一些 中学 时代 的 老师 听闻 此事 时 感到 错愕 和 不解 ， 对此 阿耀 表示 ： “ 人生 这场 游戏 要 有 大起大落 才 好玩 。”
5	在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊 的 情况 下 仍然 坚持 温书 ， 并 于 元旦 前 康复 。
6	同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。
7	到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE 分卷 、 2012 至 2022 年 的 所有 英文 DSE 分卷 ， 还 做 了 大量 的 模拟 试题 。
8	阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开-08 :aspect performance
        :ARG1 (s1x / 考试
            :mod (s1hk / city :name (s1hkn / name :op1 "香港"))
            :mod (s1zx / 中学)
            :mod (s1wp / 文凭)
            :ARG1-of (identity-91 :ARG2 (s1dse / 考试 :name (s1dn / name :op1 "DSE"))))
        :temporal (s1jr / 今日 :op1 (s1d / date-entity :month 4 :day 21)))
    :op2 (s1f / 访问-01 :aspect performance
        :ARG0 (s1w / newspaper :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1e / person
            :ARG0-of (s1c / 参加-01 :aspect performance
                :ARG1 (s1x2 / 考试 :name (s1dn2 / name :op1 "DSE"))
                :ord (s1o / ordinal-entity :value 2 :unit 次))
            :ARG1-of (identity-91 :ARG2 (s1wr / 维基人))))
    :op3 (s1z / 直言-01 :aspect performance
        :ARG0 s1e
        :ARG1 (s1b / but-91
            :ARG1 (s1dd / 大-01 :aspect state :degree intensifier
                :ARG0 (s1p / 压力 :experiencer s1e
                    :cause (s1cx / 考-02 :aspect performance :mod (s1zhong / 重) :ARG1 s1e :ARG2 s1x2)))
            :ARG2 (s1jian / 坚定-01 :aspect state :mod (只会) :mod (愈发)
                :temporal (s1sh / 随着 :op1 (s1tm / 推移 :mod (时间)))
                :ARG1 (s1g / 目标
                    :ARG1-of (考入-01 :aspect performance :ARG0 s1e
                        :ARG1 (s1uni / university :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))))))))

# ::snt 2
# sentence level graph:
(s2b / 表示-01 :aspect performance
    :ARG0 (s2a / person :name (s2n / name :op1 "阿耀") :ARG1-of (s2hm / 化名))
    :ARG2 (s2nw / newspaper :name (s2nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2f / 发挥-01 :aspect performance :ARG0 s2a
            :temporal (s2y / 去年)
            :ARG1 (s2sk / 失常-00 :aspect state
                :ARG1 (s2k / 科 :quant 1 :unit (科) :part-of (s2ex / 考试 :name (s2dn / name :op1 "DSE")))))
        :op2 (s2ru / 入读-01 :polarity - :aspect performance :ARG0 s2a
            :ARG1 (s2uz / university :name (s2un / name :op1 "中大") :ARG1-of (希望-01 :ARG0 s2a)))
        :op3 (s2ro / 入读-01 :aspect performance :ARG0 s2a
            :ARG1 (s2cu / university :name (s2cn / name :op1 "城大"))
            :theme (s2pro / 专业 :quant 1 :unit (个) :ARG1-of (感兴趣-01 :polarity - :ARG0 s2a :mod (并))))
        :op4 (s2fe / 感到-01 :aspect state :ARG0 s2a
            :ARG1 (s2tk / 痛苦-01 :aspect state :degree intensifier
                :ARG1 (s2ci / thing :refer-person 3rd :refer-number singular)))
        :op5 (s2dj / 下定决心-01 :aspect performance :ARG0 s2a :mod (最后)
            :temporal (s2hou / 后 :op1 (s2rx / 入学-01 :aspect performance :ARG0 s2a
                :temporal (s2mo / temporal-quantity :quant 1 :unit (月))))
            :ARG1 (s2tq / 退学-01 :aspect performance :ARG0 s2a))
        :op6 (s2cx / 考-02 :aspect performance :ARG1 s2a
            :ARG2 (s2dsx / 考试 :name (s2dn2 / name :op1 "DSE"))
            :mod (重))))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01 :aspect performance
        :ARG0 (s3p / person :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3id / identity-91 :aspect state
                :ARG1 (s3th / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s3dec / 决定 :quant 1 :unit (个) :ARG1-of (痛苦-01 :aspect state)))
            :ARG2 (s3tg / 让-01 :aspect state :mod (更)
                :ARG0 (s3r / 读-01 :aspect activity :ARG0 s3p
                    :ARG1 (s3pr / 专业 :ARG1-of (喜欢-01 :polarity - :ARG0 s3p))
                    :place (s3sc / 学校 :ARG1-of (喜欢-01 :polarity - :ARG0 s3p)))
                :ARG1 s3p
                :ARG2 (s3tk / 痛苦-01 :aspect state :ARG1 s3p))))
    :op2 (s3j / 加入-01 :aspect performance :ARG0 s3p :mod (重新)
        :ARG1 (s3q / 队伍 :part-of (s3ks / 考生 :mod (s3ds / 考试 :name (s3dn3 / name :op1 "DSE"))))
        :temporal (s3oct / 十月 :ARG1-of (s3ht / 退-01 :polarity - :aspect performance :ARG1 (s3hot / 暑气)))))

# ::snt 4
# sentence level graph:
(s4b / 表示-01 :aspect performance
    :ARG0 (s4p / person :name (s4n / name :op1 "阿耀"))
    :ARG1 (s4and / and
        :op1 (s4t / 提到-01 :aspect performance :ARG0 s4p
            :ARG1 (s4r / 原因 :ARG1-of (坚持-01 :aspect state :ARG0 s4p)))
        :op2 (s4g / 给-01 :aspect performance
            :ARG0 (s4m / 人 :quant (许多)
                :mod (s4xt / 同学 :temporal (s4sh / 时 :op1 (s4cz / 城大-time-ref)))
                :mod (s4ff / 朋友 :temporal (s4zd / 中大)))
            :ARG1 (s4e / 鼓励 :ARG1-of (大-01 :degree intensifier) :mod (莫大))
            :ARG2 s4p)
        :op3 (s4sup / 支持-01 :aspect performance :ARG0 (s4m2 / 人 :quant (许多)) :ARG1 s4p)
        :op4 (s4ls / 听闻-01 :aspect performance :ARG0 (s4lz / 老师 :mod (中学) :mod (一些))
            :ARG1 (s4cs / 此事))
        :op5 (s4cc / 错愕-01 :aspect state :ARG0 s4lz)
        :op6 (s4bh / 不解-01 :aspect state :ARG0 s4lz)
        :op7 (s4gm / 游戏 :mod (人生 :mod (这场)) :ARG1-of (好玩-01 :aspect state
            :ARG1 (s4dk / 大起大落 :mod (要)))))
    )

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5g / 染-01 :aspect performance :ARG1 s5p
        :temporal (s5ny / 年底 :op1 (s5y / date-entity :year 2022))
        :temporal (s5qy / 疫情 :mod (COVID-19) :ARG1-of (反复-01 :aspect state)))
    :op2 (s5ui / 渡过-01 :aspect performance :ARG0 s5p :mod (不得不)
        :ARG1 (s5sd / 圣诞 :temporal (s5rj / 检疫 :ARG1 (s5cc / 中心 :mod (竹篙湾)))))
    :op3 (s5cg / 坚持-01 :aspect performance :ARG0 s5p :mod (仍然)
        :ARG1 (s5wen / 温书-01 :aspect activity :ARG0 s5p)
        :condition (s5yo / 有-03 :aspect state :ARG0 s5p
            :ARG1 (s5lh / 胶囊 :mod (连花清瘟) :mod (只))))
    :op4 (s5kf / 康复-01 :aspect performance :ARG0 s5p
        :temporal (s5qian / 前 :op1 (s5yd / 元旦))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6o / 缓解-01 :aspect performance :ARG0 s6p :ARG1 (s6yl / 压力))
    :op2 (s6z / 作为-02 :aspect state :ARG1 s6p :ARG2 (s6bk / 编者 :ARG1-of (have-role-91 :ARG2 (s6wk / 维基百科))))
    :op3 (s6lh / 落下-03 :polarity - :aspect performance :ARG0 s6p :mod (一点 :mod (也)) :ARG1 (s6gz / 工作 :mod (维基百科) :mod (于)))
    :op4 (s6wc / 完成-01 :aspect performance :ARG0 s6p :mod (成功)
        :ARG1 (s6mb / 目标 :ARG1-of (s6pj / 计划 :aspect endeavor :ARG0 s6p :ARG1 (s6mz / 专题 :topic (s6us / 美国 :mod (在 :op1 s6p))))))
    )

# ::snt 7
# sentence level graph:
(s7f / 完成-01 :aspect performance
    :ARG0 (s7p / person :name (s7n / name :op1 "阿耀"))
    :mod (已经)
    :temporal (s7q / 四月初 :op1 (s7d / date-entity :month 4))
    :ARG1 (s7and / and
        :op1 (s7a1 / 分卷 :mod (数学) :mod (DSE)
            :temporal (between :op1 (date-entity :year 1980) :op2 (date-entity :year 2022)) :quant (所有))
        :op2 (s7a2 / 分卷 :mod (化学) :mod (DSE)
            :temporal (between :op1 (date-entity :year 1984) :op2 (date-entity :year 2022)) :quant (所有))
        :op3 (s7a3 / 分卷 :mod (英文) :mod (DSE)
            :temporal (between :op1 (date-entity :year 2012) :op2 (date-entity :year 2022)) :quant (所有)))
    :ARG2 s7p)
    )

# ::snt 8
# sentence level graph:
(s8b / 表示-01 :aspect performance
    :ARG0 (s8p / person :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8nw / newspaper :name (s8nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91 :aspect state
        :ARG1 (s8id / identity-91 :polarity -
            :ARG1 (s8yl / 压力 :mod (有时))
            :ARG2 (s8bs / 坏事 :quant 1 :unit (件)))
        :ARG2 (s8tw / 推动-01 :aspect performance :mod (只有)
            :ARG0 (s8yl2 / 压力)
            :ARG1 (s8ren / 人 :quant 1 :unit (个)
                :ARG0-of (s8fh / 发挥-01 :aspect performance :ARG0 s8ren
                    :ARG1 (s8li / 力 :mod (他) :mod (所有)))
                :ARG1-of (s8bl / 爆发-01 :aspect performance :ARG0 s8ren
                    :ARG1 (s8xy / 小宇宙 :possessor s8ren)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1k)
               (s1d :overlap s1jr)
               (document-creation-time :before s1f)
               (document-creation-time :before s1c)
               (s1d :overlap s1z)
               (document-creation-time :before s1cx)
               (document-creation-time :overlap s1jian)
               (document-creation-time :before s2b)
               (document-creation-time :before s2f)
               (document-creation-time :before s2ru)
               (document-creation-time :before s2ro)
               (document-creation-time :before s2fe)
               (document-creation-time :before s2dj)
               (document-creation-time :before s2rx)
               (document-creation-time :before s2tq)
               (document-creation-time :before s2cx)
               (document-creation-time :before s3z)
               (document-creation-time :before s3tg)
               (document-creation-time :before s3j)
               (document-creation-time :before s4b)
               (document-creation-time :before s4t)
               (document-creation-time :before s4g)
               (document-creation-time :before s5g)
               (document-creation-time :before s5ui)
               (document-creation-time :before s5cg)
               (document-creation-time :before s5kf)
               (document-creation-time :before s6o)
               (document-creation-time :before s6wc)
               (document-creation-time :before s7f)
               (document-creation-time :before s8b)
               (s8r :overlap s8tw))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1f)
            (author :full-affirmative s1c)
            (author :full-affirmative s1z)
            (author :partial-affirmative s1jian)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2ru)
            (author :full-affirmative s2ro)
            (author :full-affirmative s2fe)
            (author :full-affirmative s2dj)
            (author :full-affirmative s2rx)
            (author :full-affirmative s2tq)
            (author :full-affirmative s2cx)
            (author :full-affirmative s3z)
            (author :full-affirmative s3tg)
            (author :full-affirmative s3j)
            (author :full-affirmative s4b)
            (author :full-affirmative s4t)
            (author :full-affirmative s4g)
            (author :full-affirmative s5g)
            (author :full-affirmative s5ui)
            (author :full-affirmative s5cg)
            (author :full-affirmative s5kf)
            (author :full-affirmative s6o)
            (author :full-affirmative s6wc)
            (author :full-affirmative s7f)
            (author :full-affirmative s8b)
            (author :full-affirmative s8tw))
    :coref ((s1e :same-entity s2a)
            (s1w :same-entity s2nw)
            (s1x2 :same-entity s2ex)
            (s2a :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开-01
        :ARG1 (s1e / 考试
            :mod (s1wen / 文凭
                :mod (s1zx / 中学
                    :mod (s1hk / 香港)))
            :name (s1dn / name :op1 "DSE"))
        :temporal (s1d / 今日
            :op1 (s1dt / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 考生 :quant 1 :unit (s1ju / 位)
            :mod (s1j / 兼)
            :mod (s1wk / 维基人)
            :ARG0-of (s1pa / 参加-01
                :ARG1 s1e
                :frequency (s1er / 二度)))
        :aspect performance)
    :op3 (s1z / 直言-00
        :ARG0 s1p
        :ARG1 (s1b / but-91
            :ARG1 (s1y / 大-01
                :ARG0 (s1pr / 压力
                    :possessor s1p
                    :cause (s1x / 考-02
                        :mod (s1cz / 重)
                        :ARG1 s1e))
                :degree intensifier
                :aspect state)
            :ARG2 (s1g / 坚定-01
                :ARG0 (s1gg / 目标
                    :possessor s1p
                    :topic (s1ru / 考入-00
                        :ARG0 s1p
                        :ARG1 (s1uni / university
                            :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))))
                :mod (s1zh / 只)
                :mod (s1hui / 会)
                :mod (s1yf / 愈发)
                :manner (s1sui / 随着
                    :op1 (s1tui / 推移
                        :mod (s1sj / 时间)))
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2an / name :op1 "阿耀")
        :mod (s2hm / 化名))
    :ARG2 (s2w / newspaper
        :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2f / 发挥-01
            :ARG0 s2a
            :ARG1 (s2k / 科 :quant 1 :unit (s2kj / 科))
            :manner (s2sc / 失常)
            :temporal (s2qn / 去年)
            :aspect performance)
        :op2 (s2r / 入读-01
            :polarity -
            :ARG0 s2a
            :ARG1 (s2uni / university
                :name (s2un / name :op1 "中大")
                :ARG1-of (s2xw / 希望-01 :ARG0 s2a))
            :aspect performance)
        :op3 (s2in / 入读-01
            :ARG0 s2a
            :ARG1 (s2pr / 专业 :quant 1 :unit (s2gj / 个)
                :ARG1-of (s2gan / 感兴趣-01 :ARG0 s2a :polarity -))
            :place (s2cu / university
                :name (s2cn / name :op1 "城大"))
            :mod (s2zn / 只)
            :mod (s2nng / 能)
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2a
            :ARG1 (s2pain / 痛苦-01
                :ARG0 s2a
                :degree intensifier)
            :aspect state)
        :op5 (s2xd / 下-01
            :ARG0 s2a
            :ARG1 (s2jue / 决心
                :topic (and
                    :op1 (s2tq / 退学-01 :ARG0 s2a :aspect performance)
                    :op2 (s2cz2 / 考-02
                        :ARG0 s2a
                        :mod (s2cz / 重)
                        :ARG1 (s2dse / 考试 :name (s2dn / name :op1 "DSE")))))
            :temporal (s2tqq / temporal-quantity
                :quant 1
                :unit (s2yue / 月)
                :mod (s2hou / 后
                    :op1 (s2ruxue / 入学-00 :ARG0 s2a)))
            :mod (s2zh / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-00
        :ARG0 (s3a / individual-person :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / 这 :refer-person 3rd :refer-number singular)
                :ARG2 (s3d / 决定 :quant 1 :unit (s3ge / 个) :mod (s3tk / 痛苦)))
            :ARG2 (s3rr / 让-00
                :ARG0 (s3r / 读-01
                    :ARG0 s3a
                    :ARG1 (s3zy / 专业 :ARG1-of (s3x1 / 喜欢-01 :polarity -))
                    :place (s3xx / 学校 :ARG1-of (s3x2 / 喜欢-01 :polarity -))
                    :aspect state)
                :ARG1 s3a
                :ARG2 (s3pk / 痛苦-01 :ARG0 s3a)
                :mod (s3gg / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3a
        :ARG1 (s3dy / 队伍
            :possessor (s3ks / 考生
                :mod (s3ds / 考试 :name (s3dn / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3yy / 十月
            :mod (s3tt / 退-00
                :ARG0 (s3qi / 暑气)
                :polarity -))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4tp / 提到-01
        :ARG1 (s4y / 原因
            :ARG1-of (s4ci / 坚持-01
                :ARG0 (s4a / individual-person :name (s4an / name :op1 "阿耀"))))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4a
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4pp / 人
                    :quant (s4xu / 许多)
                    :mod (s4or / or
                        :op1 (s4tx / 同学
                            :temporal (s4shi / 时
                                :op1 (s4cu / university
                                    :name (s4cn / name :op1 "城大"))))
                        :op2 (s4pyo / 朋友
                            :place (s4zd / university
                                :name (s4zn / name :op1 "中大")))))
                :ARG1 (s4he / and
                    :op1 (s4en / 鼓励)
                    :op2 (s4zc / 支持))
                :ARG2 s4a
                :aspect performance)
            :ARG2 (s4g2 / 感到-01
                :ARG0 (s4lw / 老师
                    :quant (s4yx / 一些)
                    :mod (s4sd / 时代
                        :mod (s4zh / 中学)))
                :ARG1 (s4and / and
                    :op1 (s4cuo / 错愕-01 :ARG0 s4lw)
                    :op2 (s4bj / 不解-01 :ARG0 s4lw))
                :temporal (s4sh / 时
                    :op1 (s4tw / 听闻-00
                        :ARG0 s4lw
                        :ARG1 (s4cs / 此事)))
                :aspect state))
        :aspect performance)
    :op3 (s4c / 表示-01
        :ARG0 s4a
        :ARG1 (s4hw / 好玩-01
            :ARG0 (s4yx2 / 游戏
                :mod (s4zz / 这场)
                :mod (s4rs / 人生))
            :condition (s4yo / 有-03
                :ARG0 s4yx2
                :ARG1 (s4dq / 大起大落)
                :mod (s4yy / 要)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5y / 染疫-00
        :ARG1 (s5a / individual-person :name (s5an / name :op1 "阿耀"))
        :temporal (and
            :op1 (s5n / 年底
                :op1 (s5yr / date-entity :year 2022))
            :op2 (s5xi / 下
                :op1 (s5zd / 震荡-01
                    :ARG0 (s5yq / 疫情
                        :mod (s5cv / COVID-19)
                        :mod (s5fu / 反复)))))
        :aspect performance)
    :op2 (s5q / 渡过-01
        :ARG0 s5a
        :ARG1 (s5sd / 圣诞)
        :place (s5zt / 中心
            :mod (s5jy / 检疫)
            :mod (s5zw / 竹篙湾))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5kc / 坚持-01
        :ARG0 s5a
        :ARG1 (s5wb / 温书-01 :ARG0 s5a)
        :condition (s5qk / 情况
            :mod (s5zy / 只有)
            :mod (s5lh / 胶囊
                :mod (s5lhb / 连花清瘟)))
        :mod (s5rr / 仍然)
        :aspect performance)
    :op4 (s5kj / 康复-01
        :ARG0 s5a
        :temporal (s5qian / 前
            :op1 (s5yd / 元旦))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6z / 作为-02
        :ARG1 (s6h / 他 :refer-person 3rd :refer-number singular)
        :ARG2 (s6bj / 编者
            :mod (s6wk / 维基百科))
        :purpose (s6hl / 缓解-01
            :ARG1 (s6ya / 压力))
        :temporal (s6tg / 同时)
        :aspect state)
    :op2 (s6l / 落下-03
        :ARG0 s6h
        :ARG1 (s6gz / 工作
            :mod (s6wk2 / 维基百科)
            :possessor s6h)
        :mod (s6yr / 也)
        :polarity -
        :aspect performance)
    :op3 (s6c / 完成-01
        :ARG0 s6h
        :ARG1 (s6jh / 计划
            :mod (s6mb / 目标)
            :topic (s6zt2 / 专题
                :mod (s6my / 美国)
                :possessor s6h))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7c / 完成-01
        :ARG0 (s7a / individual-person :name (s7an / name :op1 "阿耀"))
        :ARG1 (and
            :op1 (s7f1 / 分卷
                :mod (s7sm / 所有)
                :mod (s7mt / 数学)
                :temporal (s7d1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7sm2 / 所有)
                :mod (s7hx / 化学)
                :temporal (s7d2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7sm3 / 所有)
                :mod (s7yw / 英文)
                :temporal (s7d3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :mod (s7yi / 已经)
        :temporal (s7chu / 初
            :op1 (s7m4 / date-entity :month 4))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7a
        :ARG1 (s7sl / 试题
            :mod (s7mn / 模拟)
            :quant (s7dl / 大量))
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8rr / have-reason-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8ya / 压力)
            :ARG2 (s8gs / 坏事 :quant 1 :unit (s8ge / 件))
            :polarity -
            :temporal (s8yh / 有时))
        :ARG2 (s8ev / 推动-01
            :ARG0 s8ya
            :ARG1 (s8p / 人 :quant 1 :unit (s8gi / 个))
            :mod (s8zi / 只有)
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :purpose (and
                :op1 (s8fa / 发挥-01
                    :ARG0 s8p
                    :ARG1 (s8li / 力
                        :mod (s8suo / 所有)
                        :possessor s8p)
                    :aspect habitual)
                :op2 (s8bo / 爆发-01
                    :ARG0 s8p
                    :ARG1 (s8xy / 小宇宙 :possessor s8p)
                    :aspect habitual))
            :aspect habitual))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1k)
               (document-creation-time :before s1v)
               (s1v :overlap s1z)
               (document-creation-time :overlap s1y)
               (document-creation-time :overlap s1g)
               (document-creation-time :overlap s1ru)
               (document-creation-time :before s1pa)
               (document-creation-time :overlap s1x)
               (document-creation-time :before s2b)
               (document-creation-time :before s2qn)
               (s2qn :overlap s2f)
               (document-creation-time :before s2r)
               (document-creation-time :before s2in)
               (document-creation-time :overlap s2gan)
               (document-creation-time :overlap s2pain)
               (document-creation-time :before s2g)
               (document-creation-time :before s2xd)
               (s2xd :before s2ruxue)
               (s2tq :before s2xd)
               (document-creation-time :before s2cz2)
               (document-creation-time :before s3z)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3rr)
               (document-creation-time :overlap s3pk)
               (document-creation-time :before s3j)
               (document-creation-time :before s3tt)
               (document-creation-time :before s4ci)
               (document-creation-time :before s4tp)
               (document-creation-time :before s4b)
               (document-creation-time :before s4g)
               (document-creation-time :overlap s4g2)
               (document-creation-time :overlap s4cuo)
               (document-creation-time :overlap s4bj)
               (document-creation-time :before s4tw)
               (document-creation-time :before s4c)
               (document-creation-time :overlap s4hw)
               (document-creation-time :overlap s4yo)
               (document-creation-time :before s5y)
               (document-creation-time :overlap s5zd)
               (document-creation-time :before s5q)
               (document-creation-time :before s5kc)
               (document-creation-time :before s5wb)
               (document-creation-time :before s5kj)
               (document-creation-time :overlap s6z)
               (document-creation-time :before s6l)
               (document-creation-time :before s6c)
               (document-creation-time :before s6hl)
               (document-creation-time :before s7c)
               (document-creation-time :before s7z)
               (document-creation-time :before s8b)
               (document-creation-time :overlap s8ev)
               (document-creation-time :overlap s8fa)
               (document-creation-time :overlap s8bo))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1pa)
            (author :full-affirmative s1z)
            (author :full-affirmative s1y)
            (author :full-affirmative s1g)
            (author :full-affirmative s1ru)
            (author :full-affirmative s1x)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2in)
            (author :full-negative s2gan)
            (author :full-affirmative s2g)
            (author :full-affirmative s2pain)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2tq)
            (author :full-affirmative s2cz2)
            (author :full-affirmative s2ruxue)
            (author :full-affirmative s3z)
            (author :full-affirmative s3r)
            (author :full-affirmative s3rr)
            (author :full-affirmative s3pk)
            (author :full-affirmative s3j)
            (author :full-negative s3tt)
            (author :full-affirmative s4ci)
            (author :full-affirmative s4tp)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4g2)
            (author :full-affirmative s4cuo)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4c)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4yo)
            (author :full-affirmative s5y)
            (author :full-affirmative s5zd)
            (author :full-affirmative s5q)
            (author :full-affirmative s5kc)
            (author :full-affirmative s5wb)
            (author :full-affirmative s5kj)
            (author :full-affirmative s6z)
            (author :full-negative s6l)
            (author :full-affirmative s6c)
            (author :full-affirmative s6hl)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-affirmative s8ev)
            (author :full-affirmative s8fa)
            (author :full-affirmative s8bo))
    :coref ((s1p :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7a)
            (s7a :same-entity s8a)
            (s1w :same-entity s2w)
            (s1w :same-entity s8w)
            (s1e :same-entity s2dse)
            (s1uni :same-entity s2uni)
            (s1uni :same-entity s4zd)
            (s2cu :same-entity s4cu)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and-91
    :op1 (s1x / 开考-01
        :ARG1 (s1x2 / 考试
            :name (s1n / name
                :op1 "香港"
                :op2 "中学"
                :op3 "文凭"
                :op4 "考试"
                :op5 "（DSE）"))
        :temporal (s1x22 / 今日
            :time (s1d / date-entity
                :month 4
                :day 21))
        :aspect performance)
    :op2 (s1x3 / 访问-01
        :ARG0 (s1n3 / newspaper
            :name (s1n4 / name
                :op1 "维基"
                :op2 "新闻"))
        :ARG1 (s1x6 / 人
            :ARG0-of (s1x7 / 参加-01
                :ARG1 s1x2
                :frequency 2
                :aspect performance)
            :mod (s1x12 / 维基人)
            :quant (s1x4 / 一)
            :unit (s1x5 / 位))
        :aspect performance)
    :op3 (s1x24 / 直言-01
        :ARG0 (s1x25 / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :op1 (s1x8 / 重考-01
                :ARG1 (s1t / test
                    :name (s1n2 / name
                        :op1 "DSE"))
                :cause-of (s1x9 / 压力
                    :degree (s1x10 / 大)
                    :affectee (s1x21 / 其
                        :refer-person 3rd
                        :refer-number singular))
                :aspect habitual)
            :op2 (s1x11 / 坚定-01
                :ARG1 (s1x13 / 目标
                    :temporal (s1x14 / 推移-01
                        :ARG1 (s1x15 / 时间)
                        :aspect process)
                    :mod (s1x17 / 考入-01
                        :ARG1 (s1u / university
                            :name (s1n5 / name
                                :op1 "香港"
                                :op2 "中文"
                                :op3 "大学"))
                        :aspect state)
                    :possessor s1x21)
                :aspect state
                :mod (s1x16 / 只)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / 表示-01
    :ARG0 (s2p / person
        :name (s2n / name
            :op1 "阿耀")
        :mod (s2a / 化名))
    :ARG1 (s2a2 / and
        :op1 (s2x2 / 发挥-01
            :ARG0 s2p
            :manner (s2x5 / 失常)
            :aspect performance
            :place (s2t2 / test
                :name (s2n4 / name
                    :op1 "DSE")
                :temporal (s2x20 / 去年)
                :part-of (s2x3 / 科
                    :quant 1)))
        :op2 (s2x6 / 入读-01
            :op1 (s2h / have-cause-91)
            :ARG0 s2p
            :ARG2 (s2u / university
                :name (s2n5 / name
                    :op1 "中大"))
            :aspect performance
            :mod (s2x11 / 无法))
        :op3 (s2x21 / 入读-01
            :ARG1 (s2x7 / 专业
                :ARG1-of (s2x8 / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :degree (s2f / full-affirmative)
                    :aspect state)
                :part (s2u2 / university
                    :name (s2n6 / name
                        :op1 "城大"))
                :unit (s2x22 / 个)
                :quant (s2x23 / 一))
            :mod (s2x18 / 只能)
            :aspect performance)
        :op4 (s2x12 / 痛苦-01
            :ARG0 s2p
            :ARG1 (s2x9 / 此)
            :degree (s2x13 / 十分)
            :aspect state)
        :op5 (s2x14 / 退学-01
            :ARG0 s2p
            :temporal (s2x15 / 后
                :op1 (s2x16 / 入学-01
                    :ARG0 s2p
                    :temporal (s2x10 / 月
                        :quant 1
                        :unit (s2x17 / 个))
                    :aspect performance))
            :purpose (s2x19 / 重考-01
                :ARG1 (s2x4 / DSE)
                :aspect process)
            :aspect performance
            :temporal (s2x24 / 最后)
            :mod (s2x25 / 下定决心)))
    :ARG2 (s2n2 / newspaper
        :name (s2n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b2 / but-91
        :ARG1 (s3x16 / 直言-01
            :ARG0 (s3p / person
                :name (s3n / name
                    :op1 "阿耀"))
            :ARG1 (s3i2 / identity-91
                :ARG1 (s3x20 / 这
                    :refer-number singular)
                :ARG2 (s3x21 / 决定
                    :quant (s3x23 / 一)
                    :unit (s3x24 / 个)
                    :cause-of (s3x17 / 痛苦-01)))
            :aspect performance)
        :ARG2 (s3x18 / 痛苦-01
            :ARG0 (s3x19 / 他
                :refer-person 3rd
                :refer-number singular)
            :cause (s3x22 / 读-01
                :ARG1 (s3x25 / 专业
                    :ARG1-of (s3x26 / 喜欢-01
                        :polarity -
                        :aspect state))
                :place (s3x27 / 学校
                    :ARG1-of (s3x28 / 喜欢-01
                        :polarity -
                        :aspect state))
                :aspect state)
            :aspect state
            :degree (s3x9 / 更)))
    :op2 (s3x / 加入-01
        :ARG0 s3x19
        :ARG1 (s3x3 / 队伍
            :mod (s3x4 / 考生
                :mod (s3d / DSE)))
        :ARG0-of (s3x2 / 重新-01)
        :aspect performance
        :temporal (s3m / month
            :time (s3x6 / 十月)
            :mod (s3x5 / 暑气
                :ARG1-of (s3x8 / 退-01
                    :aspect performance)))))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 表示-01
        :ARG0 (s4p / person
            :name (s4n3 / name
                :op1 "阿耀"))
        :ARG1 (s4x22 / 给-01
            :ARG0 (s4a3 / and
                :op1 (s4x28 / 同学
                    :place (s4u2 / university
                        :name (s4n2 / name
                            :op1 "城大")))
                :op2 (s4x27 / 朋友
                    :place (s4u / university
                        :name (s4n / name
                            :op1 "中大"))))
            :ARG1 (s4a2 / and
                :op1 (s4x25 / 鼓励
                    :mod (s4x26 / 莫大))
                :op2 (s4x24 / 支持))
            :ARG2 (s4x23 / 他
                :refer-number singular
                :refer-person 3rd))
        :topic (s4x2 / 原因
            :mod (s4x3 / 坚持)
            :ARG1-of (s4x4 / 提到-01
                :aspect performance))
        :aspect performance)
    :ARG2 (s4x5 / 感到-01
        :ARG0 (s4x6 / 中学老师
            :quant "一些")
        :ARG1 (s4a / and
            :op1 (s4x7 / 错愕)
            :op2 (s4x8 / 不解))
        :temporal (s4x9 / 听闻-01
            :ARG1 (s4x10 / 事
                :quant (s4x11 / 此
                    :refer-number singular))
            :aspect performance)
        :aspect performance
        :topic-of (s4x12 / 表示-01
            :ARG0 (s4x13 / 阿耀)
            :ARG1 (s4q / quote
                :content (s4x14 / 好玩-01
                    :ARG0 (s4x15 / 人生
                        :ARG1-of (s4i2 / identity-91
                            :ARG2 (s4x16 / 游戏
                                :quant (s4x17 / 这)
                                :unit (s4x18 / 场))))
                    :aspect performance
                    :condition (s4x19 / 大起大落)))
            :aspect performance)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / consecutive
        :op1 (s5x / 染疫-00
            :ARG0 (s5i2 / individual-person
                :name (s5n / name
                    :op1 "阿耀"))
            :year (s5x2 / 2022
                :part-of (s5x3 / 年底))
            :aspect performance)
        :op2 (s5x7 / 渡过-01
            :ARG1 (s5f / festival
                :name (s5n2 / name
                    :op1 "圣诞"))
            :place (s5g / government-organization
                :name (s5n3 / name
                    :op1 "竹篙湾"
                    :op2 "检疫"
                    :op3 "中心"))
            :aspect performance)
        :temporal (s5x4 / 震荡-01
            :ARG0 (s5x6 / 疫情
                :mod (s5c2 / covid-19))
            :mod (s5x5 / 反复)
            :aspect performance)
        :mod (s5x8 / 不得不))
    :op2 (s5a2 / and
        :op1 (s5h / have-condition-91
            :op1 (s5x9 / 温书-00
                :ARG1-of (s5x12 / 坚持-01
                    :mod (s5x13 / 仍然)
                    :aspect state)
                :aspect performance)
            :op2 (s5h2 / have-91
                :ARG2 (s5p / product
                    :name (s5n5 / name
                        :op1 "连花清瘟"
                        :op2 "胶囊"))
                :mod (s5x14 / 只)))
        :op2 (s5x10 / 康复-01
            :temporal (s5x11 / 前
                :op1 (s5f2 / festival
                    :name (s5n4 / name
                        :op1 "元旦")))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 落下-01
        :ARG0 (s6x6 / 他
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6x7 / 编者
                :mod (s6x8 / 维基百科)))
        :ARG1 (s6w2 / 工作
            :mod (s6w3 / 维基百科))
        :degree (s6x2 / 一点)
        :aspect performance)
    :op2 (s6x3 / 完成-01
        :ARG0 s6x6
        :ARG1 (s6g / 计划
            :mod (s6g2 / 目标)
            :topic (s6t / 专题
                :mod (s6c / country
                    :name (s6n / name
                        :op1 "美国"))))
        :manner (s6x4 / 成功)
        :aspect performance)
    :temporal (s6t2 / 同时)
    :purpose (s6x5 / 缓解-01
        :ARG1 (s6y / 压力)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :ARG1 (s7x / 完成-01
        :ARG0 (s7p / person
            :name (s7n / name
                :op1 "阿耀"))
        :ARG1 (s7a2 / and
            :op1 (s7x2 / 分卷
                :ARG1 (s7d3 / date-interval)
                :mod (s7x3 / 数学)
                :mod (s7x4 / DSE)
                :mod (s7x9 / 至-01
                    :ARG1 (s7x10 / 2022年)
                    :ARG2 (s7x16 / 1980年)
                    :quant (s7x17 / 所有)))
            :op2 (s7x5 / 分卷
                :mod (s7d / DSE)
                :mod (s7x6 / 化学)
                :mod (s7x18 / 至-01
                    :ARG1 (s7x19 / 2022年)
                    :ARG2 1984
                    :quant (s7x20 / 所有)))
            :op3 (s7x7 / 分卷
                :mod (s7d2 / DSE)
                :mod (s7x8 / 英文)
                :mod (s7x21 / 至-01
                    :ARG1 (s7x22 / 2022年)
                    :ARG2 (s7x23 / 2012))))
        :aspect performance)
    :ARG2 (s7x12 / 做-01
        :ARG0 s7p
        :ARG1 (s7x13 / 试题
            :mod (s7x14 / 模拟)
            :quant (s7x15 / 大量)))
    :temporal (s7m / month
        :part (s7x11 / 初)
        :quant 4))

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :quote (s8i3 / identity-91
        :ARG1 (s8x18 / 压力)
        :ARG2 (s8x15 / 坏事
            :unit (s8x16 / 件)
            :quant (s8x17 / 一))
        :cause (s8h / have-condition-91
            :ARG1 (s8x2 / 推动-01
                :ARG0 (s8x3 / 压力)
                :ARG1 (s8x4 / 人
                    :quant (s8x5 / 一)
                    :unit (s8x6 / 个))
                :ARG2 (s8a / and
                    :op1 (s8x7 / 发挥-01
                        :ARG1 (s8x8 / 力
                            :mod (s8x9 / 所有)
                            :possessor-of (s8x10 / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8x11 / 爆发-01
                        :ARG0 (s8x12 / 小宇宙
                            :possessor-of (s8s / s8x16))
                        :aspect performance))
                :aspect process)
            :ARG2 (s8x13 / 压力))
        :temporal (s8x14 / 有时)
        :aspect state
        :degree downtoner)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1x11)
        (document-creation-time :before s1x)
        (present-reference :depends-on s1x17)
        (s2x14 :before s2x16)
        (s2x14 :after s2x19)
        (s2x6 :after s2x12)
        (s2x12 :after s2x14)
        (document-creation-time :before s2x)
        (s2x :before s2x2)
        (document-creation-time :overlap s3x18)
        (document-creation-time :depends-on s3x16)
        (document-creation-time :overlap s3x28)
        (document-creation-time :before s3x)
        (document-creation-time :depends-on s3x8)
        (document-creation-time :depends-on s4x14)
        (s3x16 :depends-on s4x4)
        (s4x4 :depends-on s4x)
        (s4x :before s4x22)
        (s4x22 :overlap s4x5)
        (s4x5 :after s4x12)
        (document-creation-time :overlap s5x2)
        (document-creation-time :overlap s5x)
        (s5x :after s5x3)
        (s5x3 :depends-on s5x6)
        (s5x3 :after s5x8)
        (s5x3 :depends-on s6t2)
        (s6t2 :depends-on s6x)
        (s6t2 :depends-on s6x3)
        (s5x8 :after s7x)
        (s7x :overlap s7x12)
        (s2x :depends-on s8x))
    :modal ((root :modal author)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x14)
        (author :full-affirmative s1x17)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x11)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :partial-negative s2x2)
        (author :full-negative s2x6)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x12)
        (author :full-affirmative s2x16)
        (author :full-affirmative s2x19)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x12)
        (root :modal author)
        (author :full-affirmative s3x16)
        (author :full-affirmative s3x18)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x26)
        (author :full-affirmative s3x28)
        (author :full-affirmative s3x22)
        (author :full-negative s3x8)
        (author :full-negative s3x8)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x9)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x8)
        (root :modal author)
        (author :full-negative s6x)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x5)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x12)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8p)
        (author :full-negative s8i3)
        (author :full-negative s8p)
        (s8p :full-affirmative s8x))
    :coref ((s1x6 :same-entity s1x25)
        (s1x6 :same-entity s2p)
        (s1x6 :same-entity s6x6)
        (s8x4 :same-entity s8x10)))

### Differences between run 1 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人 ... (38 more)
  you have, the gold does not: and; and :op1 开-08; 开-08; 开-08 :aspect performance; 开-08 :ARG1 考试; 考试 :mod city; city; city :name name; 考试 :mod 中学; 中学; 考试 :mod 文凭; 文凭; None :ARG1 考试; None ... (49 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: person :mod 化名; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university; 入读-01 :mod 无法 ... (39 more)
  you have, the gold does not: 表示-01 :aspect performance; 化名 :ARG1 person; 发挥-01 :temporal 去年; 发挥-01 :ARG1 失常-00; 失常-00; 失常-00 :aspect state; 失常-00 :ARG1 s2x科; s2x科; s2x科 :quant 1; s2x科 :unit None; None; 考试 :part s2x科; 考试; 考试 :name name ... (51 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定; 痛苦-01; but-91 :ARG2 痛苦-01; 痛苦-01 ... (27 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :aspect state; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 决定 :quant 1; 决定 :unit None; None; None :ARG1 决定; None; None :aspect state ... (32 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91; but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; university; university :name name; name; name :op1 "城大"; and :op2 朋友; 朋友 :place university; university; university :name name ... (54 more)
  you have, the gold does not: 表示-01 :ARG1 and; and :op1 提到-01; 提到-01 :ARG0 person; None :ARG1 原因; None; None :aspect state; None :ARG0 person; and :op2 给-01; 给-01 :aspect performance; 给-01 :ARG0 人; 人; 人 :quant None; None; 人 :mod 同学 ... (49 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "阿耀"; 染疫-00 :year 2022; 2022; 年底 :part 2022; 染疫-00 :aspect performance; consecutive :op2 渡过-01 ... (49 more)
  you have, the gold does not: and :op1 染-01; 染-01; 染-01 :aspect performance; 染-01 :ARG1 s5p; 染-01 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; 染-01 :temporal 疫情; 疫情 :mod None; None; None :ARG1 疫情; None; None :aspect state ... (35 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点 ... (16 more)
  you have, the gold does not: and :op1 缓解-01; 缓解-01 :ARG0 s6p; and :op2 作为-02; 作为-02; 作为-02 :aspect state; 作为-02 :ARG1 s6p; 作为-02 :ARG2 编者; None :ARG1 编者; None; None :ARG2 s6x维基百科; s6x维基百科; and :op3 落下-03; 落下-03; 落下-03 :polarity - ... (25 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; and; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 数学; 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年 ... (37 more)
  you have, the gold does not: 完成-01 :mod None; None; 完成-01 :temporal 四月初; 四月初; 四月初 :op1 s7date-entity; s7date-entity; s7date-entity :month 4; 分卷 :mod None; None; 分卷 :mod None; None; 分卷 :temporal None; None; None :op1 None ... (25 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; 坏事 :unit 件; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 人 :quant 一; 一; 人 :unit 个; 个; 推动-01 :ARG2 and; and ... (18 more)
  you have, the gold does not: 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :aspect state; have-reason-91 :ARG1 identity-91; identity-91 :polarity -; 压力 :mod None; None; 坏事 :quant 1; 坏事 :unit None; None; have-reason-91 :ARG2 推动-01; 推动-01 :aspect performance; 推动-01 :mod None; None ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 痛苦-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)) ... (37 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开-08(s1)); (date-entity(s1) :overlap 今日(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 参加-01(s1)); (date-entity(s1) :overlap 直言-01(s1)); (document-creation-time :before 考-02(s1)); (author :full-affirmative 开-08(s1)); (author :partial-affirmative 坚定-01(s1)); (document-creation-time :before 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 下定决心-01(s2)); (document-creation-time :before 入学-01(s2)); (document-creation-time :before 退学-01(s2)); (document-creation-time :before 考-02(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)); (author :full-affirmative 考-02(s2)); (person(s1) :same-entity person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (考试(s1) :same-entity 考试(s2)); (document-creation-time :before 直言-01(s3)); (document-creation-time :before 让-01(s3)); (author :full-affirmative 让-01(s3)); (person(s2) :same-entity person(s3)) ... (20 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人 ... (41 more)
  you have, the gold does not: and; and :op1 开-01; 开-01; 开-01 :ARG1 考试; 考试 :mod 文凭; 文凭; 文凭 :mod 中学; 中学; 中学 :mod 香港; 香港; 开-01 :temporal 今日; 今日 :op1 date-entity; 开-01 :aspect performance; and :op2 访问-01 ... (42 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; and :op2 入读-01 ... (43 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 表示-01 :ARG1 s2andx; s2andx; s2andx :op1 发挥-01; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 科; 科 :unit 科; 科; 发挥-01 :temporal 去年; s2andx :op2 入读-01; 入读-01 :polarity - ... (49 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 决定 :quant 一; 一; 痛苦-01 :cause 决定; 直言-01 :aspect performance; but-91 :ARG2 痛苦-01; 痛苦-01; 痛苦-01 :ARG0 他 ... (21 more)
  you have, the gold does not: consecutive :op1 直言-00; 直言-00; 直言-00 :ARG0 individual-person; individual-person; individual-person :name name; 直言-00 :ARG1 but-91; but-91 :ARG1 identity-91; 这 :refer-person 3rd; 决定 :quant 1; 决定 :mod 痛苦; 痛苦; but-91 :ARG2 让-00; 让-00; 让-00 :ARG0 读-01 ... (21 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; and :op2 朋友; 鼓励 :mod 莫大; 莫大; 给-01 :ARG2 他; 他; 他 :refer-number singular ... (36 more)
  you have, the gold does not: and :op1 提到-01; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; individual-person; individual-person :name name; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 许多 ... (46 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name; name :op1 "圣诞" ... (38 more)
  you have, the gold does not: s5and; s5and :op1 染疫-00; 染疫-00 :ARG1 individual-person; 染疫-00 :temporal None; None; None :op1 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; None :op2 下; 下; 下 :op1 震荡-01; 疫情 :mod COVID-19; COVID-19 ... (30 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 落下-01 :ARG1 工作; 落下-01 :degree 一点; 一点; 落下-01 :aspect performance; and :op2 完成-01; 专题 :mod country; country; country :name name; name; name :op1 "美国" ... (4 more)
  you have, the gold does not: and :op1 作为-02; 作为-02; 作为-02 :ARG1 他; 作为-02 :ARG2 编者; 作为-02 :purpose 缓解-01; 作为-02 :temporal 同时; 作为-02 :aspect state; and :op2 落下-03; 落下-03; 落下-03 :ARG0 他; 落下-03 :ARG1 工作; 工作 :possessor 他; 落下-03 :mod 也; 也 ... (7 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and; and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 完成-01 :ARG1 and; and; and :op1 分卷; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年 ... (28 more)
  you have, the gold does not: s7and; s7and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 完成-01 :ARG1 None; None; None :op1 分卷; 分卷 :mod 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity ... (34 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一; 一; 推动-01 :ARG2 and; and ... (16 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; 坏事 :quant 1; identity-91 :polarity -; have-reason-91 :ARG2 推动-01; 人 :quant 1; 推动-01 :mod 只有; 只有; 推动-01 :mod 才; 才 ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 直言-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 直言-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)) ... (30 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开-01(s1)); (document-creation-time :before 访问-01(s1)); (访问-01(s1) :overlap 直言-00(s1)); (document-creation-time :overlap 大-01(s1)); (document-creation-time :overlap 考入-00(s1)); (document-creation-time :before 参加-01(s1)); (document-creation-time :overlap 考-02(s1)); (author :full-affirmative 开-01(s1)); (author :full-affirmative 直言-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 考入-00(s1)); (author :full-affirmative 考-02(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :overlap 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :overlap 感兴趣-01(s2)); (document-creation-time :overlap 痛苦-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 下-01(s2)); (下-01(s2) :before 入学-00(s2)); (退学-01(s2) :before 下-01(s2)); (document-creation-time :before 考-02(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下-01(s2)) ... (65 more)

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
