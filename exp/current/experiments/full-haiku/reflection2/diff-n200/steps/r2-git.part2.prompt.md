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
- 要求 X 做 Y → 要求-01 :ARG0 asker :ARG1 (the requested action, with X as its ARG0). 授权 发行 X → (授权-01 :ARG0 authorizer :ARG1 (发行-01 :ARG1 X)). Do not use 要求-02 or 授权-02.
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
- Quantities: put `:quant` and `:unit` directly on the noun, with the classifier as written. Never drop the classifier. Money words used as units go the same way: 3 美元 金币 → (金币 :quant 3 :unit (美元)), 3 美分 邮票 → (邮票 :quant 3 :unit (美分)). Never write `:mod (monetary-quantity ...)` on a noun.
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
- EVERY node is `(variable / concept)`. `:mod (也)`, `:quant (部分)`, `:unit (种)`, `(include-91 :ARG1 ...)` and `(and :op1 ...)` with no variable were all lost in the last runs: write `:mod (s2y / 也)` and `(s9i / include-91 ...)`. Define each variable in its own sentence before you reuse it, never invent concepts (such as `城大-time-ref`), and check that the parentheses balance.
- Prices of a product: X ， 定价 N 美元 and X ... 价格 为 N 美元 → (X :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant N :unit (美元)))). Do not write a separate `and`-clause with 定价-01 or 为-01.
- Positional nouns (正面, 背面, 周围, 中间, 下方) give the place, not the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 (硬币) :ARG2 Y :place (正面)). X 的 正面 有 Y and 周围 有 Y → (have-91 :ARG1 X :ARG2 Y :place (正面)).
- Never write the separator · or other punctuation as a name op: 詹姆斯 · 巴顿 · 朗埃克 → (name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克"). A model name with its head noun is a product: M2 处理器 → (product :name (name :op1 "M2" :op2 "处理器")), Mac 电脑 → (product :name (name :op1 "Mac" :op2 "电脑")).
- Legislatures and state bodies are named: 国会 → (government-organization :name (name :op1 "国会")), 联邦 国会 → name ops "联邦" "国会", 美国 铸币局 → (government-organization :name (name :op1 "铸币局")) with the country as `:possessor`.
- X 是 为了 Y → (identity-91 :ARG1 X :purpose Y).

## Edits so far (most recent last)

- applied add: graphs lost to nodes without variables, undefined variables and stray parentheses
- applied modify: both runs wrapped coin denominations in a monetary-quantity modifier
- applied add: gold attaches the price with have-value-91
- applied add: runs made 正面 and 周围 the argument
- applied modify: gold uses 要求-01 and 授权-01 with ARG1 the action
- applied add: run 2 wrote · as name ops; both runs left the head noun outside product names
- applied add: gold treats 国会 and 铸币局 as named government-organizations
- applied add: gold sentence 5 of doc 1; the annotator wrote the purpose straight on the noun

The practice material is given to you in 5 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 5 (zh-t0013)

The document, one sentence per line: the sentence number, a tab, its words.

1	2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。
2	据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， 震源 深度 为 15.5 千米 ， 并 在 花莲 县 秀林 乡 和平 村 观测 到 中央 气象署 地震 分级 中 最大 烈度 6 强 的 地震 和 麦加利 地震 烈度 表 中 的 8 （VIII） 度 。
3	地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。
4	截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 2 人 失联 ， 另有 多 栋 房屋 倒塌 或 半倒 ， 许多 道路 、 桥梁 、 维生 流水线 、 学校 等 基建 受到 不同 程度 的 损毁 ， 其中 又 以 台湾 东部 的 灾情 最为 严重 。
5	另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时 接驳 疏运 通勤 人潮 。
6	中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。
7	过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。
8	争议 ：
9	中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只好 与 妻子 花莲 县长 徐榛蔚 外宿 。
10	视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 媒体 访问 时 表示 “ 自古 以来 大灾 大难 ， 我们 要 惜福 ， 才能 息灾 ， 造 任何 口业 ， 都 会 祸延 子孙 。”
11	新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。
12	台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元 的 金额 真的 是 太 离谱 了 ！” 其 发言 其后 广受 公众 质疑 为 道德 勒索 ， 更有 网民 引用 其 党 主席 柯文哲 过往 于 台北市长 任内 之 言论 批评 ： “ 最 讨厌 遇到 地震 等 灾难 就要 捐 一个月 的 薪水 ， ‘ 我 又 没 贪污 ， 我 怎么 （ 有 ） 那么 多 钱 ？ ’ ” 。
13	张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人 大家 一心 。 ”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1e / 发生-01
    :ARG0 (s1q / 地震
        :mod (s1lf / 逆冲)
        :place (s1j / 近海
            :part-of (s1c / county
                :name (s1n / name :op1 "花莲" :op2 "县")
                :part-of (s1k / country-region
                    :name (s1kn / name :op1 "台湾")))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :time (s1h / h07m58))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2s / 显示-01
    :ARG0 (s2r / 资料
        :mod (s2ob1 / 观测)
        :possessor (s2g / government-organization
            :name (s2gn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2z / 震中)
            :ARG1 (s2y / and
                :op1 (s2bl / 北纬 :quant 23.77 :unit (s2du / 度))
                :op2 (s2dl / 东经 :quant 121.66 :unit (s2du2 / 度)))
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2qk / 震级
                :mod (s2li / 里氏)
                :possessor (s2e / 地震))
            :ARG1 (s2ml / ML :quant 7.2 :unit (s2ji / 级))
            :aspect performance)
        :op3 (s2i / identity-91
            :ARG1 (s2dp / 深度 :mod (s2zy / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2qi / 千米))
            :aspect state)
        :op4 (s2o / 观测-01
            :ARG1 (s2ob / and
                :op1 (s2lv / 烈度 :quant 6 :mod (s2qg / 强)
                    :ARG1-of (s2hd / have-degree-91 :ARG2 (s2da / 大) :ARG3 (s2zu / 最) :aspect state))
                :op2 (s2lw / 烈度 :quant 8 :unit (s2du3 / 度) :mod (s2ml2 / 麦加利)))
            :place (s2v / human-settlement
                :name (s2vn / name :op1 "和平" :op2 "村")
                :part-of (s2x / human-settlement
                    :name (s2xn / name :op1 "秀林" :op2 "乡")
                    :part-of (s2c / county
                        :name (s2cn / name :op1 "花莲" :op2 "县"))))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3f / 发布-01
        :ARG0 (s3t / country-region
            :name (s3tn / name :op1 "台湾")
            :mod (s3qu / 全))
        :ARG1 (s3w / 警报
            :mod (s3gj / 国家)
            :mod (s3ji / 级)
            :quant 2
            :unit (s3ze / 则))
        :mod (s3gg / 共)
        :temporal (s3p / 期间
            :op1 (s3q / 地震))
        :aspect performance)
    :op2 (s3i / identity-91
        :ARG1 s3w
        :ARG2 (s3an / and
            :op1 (s3dt1 / date-entity :time (s3h1 / h07m58))
            :op2 (s3dt2 / date-entity :time (s3h2 / h07m58)))
        :mod (s3fb / 分别)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4q / 地震 :mod (s4gai / 该) :mod (s4ci / 次))
        :ARG1 (s4an / and
            :op1 (s4r1 / 罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4r2 / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4r3 / 留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
            :op4 (s4r4 / 失-01 :ARG1 (s4p4 / 人 :quant 2) :aspect performance))
        :place (s4c2 / country-region
            :name (s4cn / name :op1 "台")
            :mod (s4qq / 全))
        :temporal (s4jz / 截至
            :op1 (s4dt / date-entity :year 2024 :month 4 :day 13 :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4or / or
        :op1 (s4d / 倒塌-01
            :ARG0 (s4f / 房屋 :quant (s4du / 多) :unit (s4dv / 栋))
            :mod (s4lo / 另有)
            :aspect performance)
        :op2 (s4d2 / 倒-01 :ARG1 s4f :mod (s4ba / 半) :aspect performance))
    :op3 (s4l / 损毁-01
        :ARG1 (s4ln / and
            :op1 (s4dl / 道路 :quant (s4xu / 许多))
            :op2 (s4qo / 桥梁)
            :op3 (s4lw / 流水线 :mod (s4wy / 维生))
            :op4 (s4xx / 学校)
            :op5 (s4jj / 基建))
        :extent (s4cg / 程度 :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4hd / have-degree-91
        :ARG1 (s4gq / 灾情
            :possessor (s4dg / 东部
                :part-of (s4tw / country-region
                    :name (s4twn / name :op1 "台湾"))))
        :ARG2 (s4yz / 严重)
        :ARG3 (s4zm / 最)
        :mod (s4yo / 又)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (have-reason-91
        :ARG1 (s5st / 停-01
            :ARG1 (s5an / and
                :op1 (s5rl / railway-line :name (s5rn / name :op1 "台铁" :op2 "北回线"))
                :op2 (s5gt / 高铁)
                :op3 (s5xt / 系统 :mod (s5ge / 各) :mod (s5jv / 捷运)))
            :mod (s5yd / 一度)
            :mod (s5qm / 全面)
            :aspect performance)
        :ARG2 (s5ap / 适逢-01
            :ARG0 (s5sh / 时
                :op1 (s5f / 发生-01 :ARG0 (s5q / 地震) :aspect performance))
            :ARG1 (s5sd / 时段 :mod (s5tk / 通勤) :mod (s5gf / 高峰))
            :aspect state))
    :op2 (s5sy / 启动-01
        :ARG0 (s5ye / 业者 :mod (s5kz / 客运) :quant (s5dj / 多家))
        :ARG1 (s5an2 / and
            :op1 (s5jb / 接驳-01 :ARG0 s5ye :mod (s5lx / 临时) :aspect performance)
            :op2 (s5yun / 运-02
                :ARG1 (s5rc / 人潮 :mod (s5tk2 / 通勤))
                :mod (s5sh2 / 疏)
                :aspect performance))
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6jun / 均)
    :cause (s6y / 影响-01
        :ARG0 (s6q / 地震)
        :ARG1 s6a
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7q / 地震
            :quant 7
            :unit (s7ci / 次)
            :ARG1-of (s7d / 达到-01
                :ARG1 (s7yi / 以上 :op1 7.0)
                :aspect performance))
        :place (s7tw / country-region :name (s7twn / name :op1 "台湾"))
        :temporal (s7p / 间
            :op1 (s7tq / temporal-quantity :quant 50 :unit (s7nh / 年) :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7q2 / 地震
            :quant 1
            :unit (s7ci2 / 次)
            :mod (s7zj / 最近)
            :ARG1-of (s7d2 / 达到-01
                :ARG1 (s7yi2 / 以上 :op1 7.0)
                :aspect performance))
        :ARG2 (s7eq / earthquake
            :name (s7eqn / name :op1 "恒春")
            :temporal (s7yr / date-entity :year 2006)
            :aspect performance)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议-01 :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9f / individual-person
            :name (s9fn / name :op1 "傅崐萁")
            :mod (s9pa / political-party
                :name (s9pn / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9ho / have-org-role-92
                :ARG2 (s9co / county
                    :name (s9cn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9w / 委员 :mod (s9li / 立法))))
        :ARG1 (s9st / 状况 :mod (s9gz / 灾情) :possessor (s9zj / 自家))
        :ARG2 (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sc / 散落-01
        :ARG0 (s9wu / 物品 :place (s9wz / 屋 :mod (s9zh / 中)))
        :ARG1 (s9dd / 地 :quant 1)
        :aspect performance)
    :op3 (s9x / 宿-00
        :mod (s9zi / 只)
        :mod (s9wa / 外)
        :ARG0 (s9an / and
            :op1 s9f
            :op2 (s9xu / individual-person
                :name (s9xun / name :op1 "徐榛蔚")
                :ARG1-of (s9ho2 / have-org-role-92 :ARG2 s9co :ARG3 (s9ch / 县长))
                :ARG1-of (s9rr / have-rel-role-92 :ARG2 s9f :ARG3 (s9qz / 妻子))))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10z / 遭-01
        :ARG0 (s10vid / 视频)
        :ARG1 (s10p / 批评-02
            :ARG0 (s10wy / 网友 :quant (s10da / 大批))
            :ARG1 (s10qi / 其 :refer-person 3rd :refer-number singular)
            :ARG2 (s10an / and
                :op1 (s10sh / 收-01 :ARG1 (s10li / 礼) :aspect performance)
                :op2 (s10id / identity-91
                    :ARG1 (s10th / thing :refer-person 3rd :refer-number singular)
                    :ARG2 (s10mz / 民脂民膏)
                    :mod (s10du / 都)
                    :aspect state))
            :aspect performance)
        :temporal (s10hh / 后
            :op1 (s10v / 发布-01 :ARG1 s10vid :aspect performance))
        :aspect performance)
    :op2 (s10y / 移-01
        :ARG0 (s10fu / individual-person :name (s10fn / name :op1 "傅崐萁"))
        :ARG1 s10vid
        :mod (s10jj / 将)
        :temporal (s10sx / 随后)
        :aspect performance)
    :op3 (s10bb / 表示-01
        :ARG0 s10fu
        :ARG1 (s10cn / and
            :op1 (s10yl / 以来 :op1 (s10zz / 自古))
            :op2 (s10dz / 大灾)
            :op3 (s10dn / 大难)
            :op4 (s10xi / 惜-01
                :ARG0 (s10w / 我们 :refer-person 1st :refer-number plural)
                :ARG1 (s10fu2 / 福)
                :mod (s10yy / 要)
                :aspect performance)
            :op5 (s10x2 / 息灾-00
                :ARG1 (s10zi / 灾)
                :mod (s10cn2 / 才能)
                :aspect performance)
            :op6 (s10zao / 造-01
                :ARG0 s10w
                :ARG1 (s10kj / 口业 :mod (s10rn / 任何))
                :aspect performance)
            :op7 (s10huo / 祸延-00
                :ARG1 (s10zs / 子孙)
                :mod (s10dd2 / 都)
                :mod (s10hu / 会)
                :aspect performance))
        :temporal (s10sj / 时
            :op1 (s10j / 接受-01
                :ARG0 s10fu
                :ARG1 (s10fa / 访问-01
                    :ARG0 (s10mt / 媒体)
                    :ARG1 s10fu
                    :aspect performance)
                :temporal (s10dy / date-entity :day 6)
                :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 宣布-01
        :ARG0 (s11an / and
            :op1 (s11zz / individual-person
                :name (s11zn / name :op1 "张维倩")
                :ARG1-of (s11ho / have-org-role-92
                    :ARG2 (s11dt2 / 党团
                        :mod (s11pa / political-party
                            :name (s11pn / name :op1 "民主" :op2 "进步" :op3 "党")))
                    :ARG3 (s11zg / 总召)))
            :op2 (s11yy / 议员 :quant 28 :unit (s11wei / 位) :mod (s11dn / 等)
                :part-of (s11gg / government-organization
                    :name (s11gn / name :op1 "新北市" :op2 "议会"))))
        :ARG1 (s11an2 / and
            :op1 (s11j / 捐出-01
                :ARG0 s11yy
                :ARG1 (s11xz / 薪资 :quant 2000 :unit (s11yu / 元))
                :mod (s11mr / 每人)
                :aspect performance)
            :op2 (s11mq / monetary-quantity :quant 56000 :unit (s11yn / 元) :mod (s11gu / 共)))
        :temporal (s11dt / date-entity :month 4 :day 5)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12j / 进行-01
        :ARG0 (s12w / individual-person
            :name (s12wn / name :op1 "王如意")
            :ARG1-of (s12ho / have-org-role-92
                :ARG2 (s12bg / 办公室
                    :mod (s12gu / 国会)
                    :possessor (s12z / individual-person
                        :name (s12zn / name :op1 "张启楷")
                        :ARG1-of (s12ho2 / have-org-role-92
                            :ARG2 (s12pp / political-party
                                :name (s12ppn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12wz / 委员 :mod (s12li / 立法)))))
                :ARG3 (s12zh / 主任)))
        :ARG1 (s12d / 对比-01
            :ARG0 s12w
            :ARG1 (s12b / 捐-01
                :ARG0 (s12zc / 职员
                    :mod (s12qt / 全体)
                    :part-of (s12gn / government-organization
                        :name (s12gnn / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12so / 所得 :mod (s12xz / 薪资 :quant 1 :unit (s12ri / 日)))
                :mod (s12dn2 / 等)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s12c / 称-02
        :ARG0 s12w
        :ARG1 (s12l / 离谱-01
            :ARG1 (s12je / 金额
                :mod (s12mo / monetary-quantity :quant 56000 :unit (s12yo2 / 元)))
            :mod (s12ta / 太)
            :mod (s12zw / 真的)
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op3 (s12q / 质疑-01
        :ARG0 (s12gc / 公众)
        :ARG1 (s12id / identity-91
            :ARG1 (s12f / 发言-01 :ARG0 s12w :aspect performance)
            :ARG2 (s12ds / 勒索 :mod (s12dz / 道德))
            :aspect state)
        :mod (s12gx / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op4 (s12an / and
        :op1 (s12y / 引用-01
            :ARG0 (s12mz / 网民)
            :ARG1 (s12yan / 言论
                :possessor (s12kz / individual-person
                    :name (s12kzn / name :op1 "柯文哲")
                    :ARG1-of (s12ho3 / have-org-role-92
                        :ARG2 (s12tn / city :name (s12tnn / name :op1 "台北市"))
                        :ARG3 (s12sm / 市长)))
                :temporal (s12gw / 过往))
            :mod (s12gy / 更有)
            :aspect performance)
        :op2 (s12p / 批评-01 :ARG0 s12mz :ARG1 s12yan :aspect performance))
    :op5 (s12t / 讨厌-01
        :ARG0 s12kz
        :ARG1 (s12y2 / 遇到-01
            :ARG0 (s12rn / 人)
            :ARG1 (s12dq / 灾难
                :mod (s12dq2 / 地震)
                :mod (s12dn3 / 等))
            :aspect performance)
        :mod (s12zu / 最)
        :aspect state)
    :op6 (s12j3 / 捐-01
        :ARG0 (s12rn2 / 人)
        :ARG1 (s12xb / 薪水 :quant 1 :unit (s12gp / 个月))
        :mod (s12jy / 就要)
        :aspect performance)
    :op7 (s12m / 贪污-01
        :ARG0 (s12wo / 我 :refer-person 1st :refer-number singular)
        :polarity -
        :mod (s12yu2 / 又)
        :aspect performance)
    :op8 (s12y3 / 有-03
        :ARG0 s12wo
        :ARG1 (s12qb / 钱 :mod (s12na / 那么) :quant (s12dw / 多))
        :mod (s12zb / 怎么)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person
        :name (s13zn / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13a / and
        :op1 (s13id / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13rz / 人 :quant (s13mk / 每个))
                :ARG1 (s13dq2 / 多少)
                :aspect performance)
            :ARG2 (s13xf / 心意 :quant 1 :unit (s13fn / 份))
            :mod (s13dv / 都)
            :aspect state)
        :op2 (s13y / 有-03
            :polarity -
            :ARG1 (s13wt / 问题 :mod (s13dd / 多少))
            :aspect state)
        :op3 (s13kc / have-concessive-condition-91
            :ARG1 (s13yi / 一心-01
                :ARG0 (s13rr / 人
                    :refer-person 1st
                    :refer-number plural
                    :mod (s13ds / 大家)
                    :mod (s13tn2 / country-region :name (s13tnn2 / name :op1 "台湾")))
                :aspect state)
            :ARG2 (s13ww / and
                :op1 (s13wu / 物质)
                :op2 (s13jg / 精神)))
        :temporal (s13jt / 节骨眼 :mod (s13zt / 这) :mod (s13jw / 救灾)))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1e)
        (document-creation-time :before s2s)
        (document-creation-time :overlap s2w)
        (document-creation-time :before s2d)
        (document-creation-time :overlap s2i)
        (document-creation-time :before s2o)
        (s1d :overlap s3f)
        (s1d :overlap s3i)
        (s1d :overlap s3p)
        (s1d :contained s3dt1)
        (s1d :contained s3dt2)
        (document-creation-time :before s4dt)
        (s4dt :overlap s4c)
        (s4c :overlap s4r1)
        (s4c :overlap s4r2)
        (s4c :overlap s4r3)
        (s4c :overlap s4r4)
        (s4c :overlap s4d)
        (s4c :overlap s4d2)
        (s4c :overlap s4l)
        (document-creation-time :overlap s4hd)
        (s1d :overlap s5ap)
        (s5ap :overlap s5st)
        (s5ap :overlap s5f)
        (s5ap :overlap s5sy)
        (s5sy :overlap s5jb)
        (s5sy :overlap s5yun)
        (document-creation-time :before s6f)
        (s6f :overlap s6y)
        (document-creation-time :before s7p)
        (s7p :overlap s7f)
        (s7f :overlap s7d)
        (document-creation-time :before s7yr)
        (s7yr :overlap s7eq)
        (document-creation-time :overlap s7i)
        (s7i :overlap s7d2)
        (document-creation-time :overlap s8z)
        (document-creation-time :before s9d)
        (s9d :overlap s9t)
        (s9t :overlap s9sc)
        (s9t :overlap s9x)
        (document-creation-time :before s10v)
        (document-creation-time :before s10z)
        (document-creation-time :before s10p)
        (document-creation-time :before s10sh)
        (document-creation-time :overlap s10id)
        (document-creation-time :before s10y)
        (document-creation-time :before s10dy)
        (s10dy :overlap s10j)
        (document-creation-time :before s10bb)
        (document-creation-time :before s10fa)
        (document-creation-time :before s10xi)
        (document-creation-time :before s10x2)
        (document-creation-time :before s10zao)
        (document-creation-time :overlap s10huo)
        (document-creation-time :before s11dt)
        (s11dt :overlap s11x)
        (s11dt :overlap s11j)
        (document-creation-time :before s12j)
        (document-creation-time :before s12d)
        (document-creation-time :before s12b)
        (document-creation-time :before s12c)
        (document-creation-time :overlap s12l)
        (document-creation-time :before s12q)
        (document-creation-time :overlap s12id)
        (document-creation-time :before s12f)
        (document-creation-time :before s12y)
        (document-creation-time :before s12p)
        (document-creation-time :overlap s12t)
        (document-creation-time :before s12y2)
        (document-creation-time :before s12j3)
        (document-creation-time :before s12m)
        (document-creation-time :overlap s12y3)
        (document-creation-time :before s13c)
        (document-creation-time :before s13j)
        (document-creation-time :overlap s13id)
        (document-creation-time :overlap s13y)
        (document-creation-time :overlap s13yi))
    :modal ((root :modal author)
        (author :full-affirmative s1e)
        (author :full-affirmative s2s)
        (author :full-affirmative s2w)
        (author :full-affirmative s2d)
        (author :full-affirmative s2i)
        (author :full-affirmative s2o)
        (author :full-affirmative s3f)
        (author :full-affirmative s3i)
        (author :full-affirmative s4c)
        (author :full-affirmative s4r1)
        (author :full-affirmative s4r2)
        (author :full-affirmative s4r3)
        (author :full-affirmative s4r4)
        (author :full-affirmative s4d)
        (author :full-affirmative s4d2)
        (author :full-affirmative s4l)
        (author :full-affirmative s4hd)
        (author :full-affirmative s5st)
        (author :full-affirmative s5ap)
        (author :full-affirmative s5f)
        (author :full-affirmative s5sy)
        (author :full-affirmative s5jb)
        (author :full-affirmative s5yun)
        (author :full-affirmative s6f)
        (author :full-affirmative s6y)
        (author :full-affirmative s7f)
        (author :full-affirmative s7d)
        (author :full-affirmative s7i)
        (author :full-affirmative s7eq)
        (author :full-affirmative s7d2)
        (author :full-affirmative s8z)
        (author :full-affirmative s9t)
        (author :full-affirmative s9sc)
        (author :full-affirmative s9x)
        (author :full-affirmative s10z)
        (author :full-affirmative s10p)
        (author :full-affirmative s10sh)
        (author :full-affirmative s10id)
        (author :full-affirmative s10v)
        (author :full-affirmative s10y)
        (author :full-affirmative s10bb)
        (author :full-affirmative s10j)
        (author :full-affirmative s10fa)
        (author :full-affirmative s10xi)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10zao)
        (author :full-affirmative s10huo)
        (author :full-affirmative s11x)
        (author :full-affirmative s11j)
        (author :full-affirmative s12j)
        (author :full-affirmative s12d)
        (author :full-affirmative s12b)
        (author :full-affirmative s12c)
        (author :full-affirmative s12l)
        (author :full-affirmative s12id)
        (author :full-affirmative s12f)
        (author :full-affirmative s12q)
        (author :full-affirmative s12y)
        (author :full-affirmative s12p)
        (author :full-affirmative s12t)
        (author :full-affirmative s12y2)
        (author :full-affirmative s12j3)
        (author :full-negative s12m)
        (author :full-affirmative s12y3)
        (author :full-affirmative s13c)
        (author :full-affirmative s13id)
        (author :full-affirmative s13j)
        (author :full-affirmative s13yi)
        (author :full-negative s13y))
    :coref ((s1q :same-event s2e)
        (s1q :same-event s3q)
        (s1q :same-event s4q)
        (s1q :same-event s5q)
        (s1q :same-event s6q)
        (s1k :same-entity s3t)
        (s1k :same-entity s4c2)
        (s1k :same-entity s4tw)
        (s1k :same-entity s7tw)
        (s1c :same-entity s2c)
        (s1c :same-entity s9co)
        (s9f :same-entity s10fu)
        (s9f :same-entity s10qi)
        (s12z :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG1 (s1d / 地震
        :mod (s1r / 逆冲)
        :place (s1j / 近海
            :part-of (s1c / county
                :name (s1n / name :op1 "花莲" :op2 "县")
                :part-of (s1k / country-region
                    :name (s1n2 / name :op1 "台湾")))))
    :temporal (s1t / date-entity
        :year 2024 :month 4 :day 3
        :dayperiod (s1am / 上午)
        :time (s1h / h07m58))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2d / 显示-01
    :mod (s2p / 据)
    :ARG0 (s2r / 资料
        :possessor (s2o / organization
            :name (s2on / name :op1 "中央" :op2 "气象署"))
        :mod (s2gc / 观测))
    :ARG1 (and
        :op1 (s2l / 位于-01
            :ARG0 (s2z / 震中)
            :ARG1 (and
                :op1 (s2a1 / angle-quantity :quant 23.77 :unit (度) :mod (北纬))
                :op2 (s2a2 / angle-quantity :quant 121.66 :unit (度) :mod (东经))))
        :op2 (s2m / 达到-01
            :ARG0 (s2q / 震级
                :mod (里氏)
                :possessor (s2e / 地震))
            :ARG1 (s2sq / seismic-quantity :quant 7.2 :unit (级) :scale (里氏) :mod (ML)))
        :op3 (s2i / identity-91
            :ARG1 (s2sd / 深度 :mod (s2zy / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (千米)))
        :op4 (s2o2 / 观测-01
            :aspect performance
            :place (s2v / 村 :mod (和平)
                :part-of (s2x / 乡 :mod (秀林)
                    :part-of (s2cn / county
                        :name (s2cnn / name :op1 "花莲" :op2 "县")))) 
            :ARG1 (and
                :op1 (s2eq / 地震
                    :mod (s2fj / 烈度 :quant 6 :mod (强)
                        :ARG1-of (s2hd / have-degree-91 :ARG2 (大) :ARG3 (最))))
                :op2 (s2e2 / 地震
                    :mod (s2lt / 烈度 :quant 8 :unit (度) :mod (VIII)
                        :part-of (s2tb / 表 :mod (麦加利) :mod (地震)))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3t / 台 :mod (全))
    :ARG1 (s3w / 警报
        :quant 2 :unit (则)
        :mod (s3j / 级 :mod (国家))
        :ARG1-of (s3i / identity-91
            :ARG2 (and
                :op1 (s3d1 / date-entity :dayperiod (s3am / 上午) :time (s3h1 / h07m58))
                :op2 (s3d2 / date-entity :dayperiod (s3am2 / 上午) :time (s3h2 / h07m58)))))
    :temporal (s3p / 期间 :op1 (s3e / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(and
    :op1 (s4c / 造成-01
        :aspect performance
        :ARG0 (s4e / 地震 :mod (该) :mod (次))
        :place (s4tw / 台 :mod (全))
        :ARG1 (and
            :op1 (s4r / 罹难-01 :aspect performance :ARG0 (s4p1 / 人 :quant 17))
            :op2 (s4b / 受伤-01 :aspect performance :ARG0 (s4p2 / 人 :quant 1155))
            :op3 (s4l / 留置-01 :aspect performance :ARG1 (s4p3 / 人 :quant 37))
            :op4 (s4lo / 失联-00 :aspect performance :ARG1 (s4p4 / 人 :quant 2)))
        :temporal (s4t / 截至 :op1 (s4d4 / date-entity :year 2024 :month 4 :day 13 :time (s4h / h11m45))))
    :op2 (s4dt / 倒塌-01
        :aspect performance
        :ARG1 (s4hs / 房屋 :quant (多) :unit (栋))
        :mod (另有))
    :op3 (s4dm / 损毁-01
        :aspect performance
        :ARG1 (and
            :op1 (s4rd / 道路)
            :op2 (s4qb / 桥梁)
            :op3 (s4wl / 流水线 :mod (维生))
            :op4 (s4xx / 学校)
            :op5 (s4jj / 基建 :mod (等)))
        :extent (s4dg / 程度 :mod (不同)))
    :op4 (s4hd / have-degree-91
        :ARG1 (s4fz / 灾情
            :mod (s4dm2 / 东部
                :part-of (s4tw2 / country-region
                    :name (s4tn / name :op1 "台湾"))))
        :ARG2 (s4yz / 严重)
        :ARG3 (s4zu / 最)))

# ::snt 5
# sentence level graph:
(and
    :op1 (have-reason-91
        :ARG1 (s5s / 停驶-00
            :aspect performance
            :mod (s5y / 一度)
            :mod (全面)
            :ARG1 (and
                :op1 (s5tr / 北回线 :mod (台铁))
                :op2 (s5gt / 高铁)
                :op3 (s5jy / 系统 :mod (捷运) :mod (各))))
        :ARG2 (s5f / 发生-01
            :aspect performance
            :ARG1 (s5d / 地震)
            :temporal (s5sh / 时
                :op1 (s5sy / 适逢-00
                    :aspect state
                    :ARG1 (s5ss / 时段 :mod (高峰 :mod (通勤)))))))
    :op2 (s5q / 启动-01
        :aspect performance
        :mod (后续)
        :ARG0 (s5b / 业者 :quant (多家) :mod (客运))
        :ARG1 (and
            :op1 (s5jb / 接驳-01 :mod (临时) :ARG1 (s5rp / 人潮 :mod (通勤)))
            :op2 (s5sy2 / 疏运-00 :aspect activity :ARG1 s5rp))))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :aspect performance
    :mod (均)
    :ARG1 (and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :cause (s6y / 影响-01
        :ARG0 (s6e / 地震)))

# ::snt 7
# sentence level graph:
(and
    :op1 (s7f / 发生-01
        :aspect performance
        :ARG1 (s7e / 地震
            :quant 7 :unit (次)
            :ARG1-of (s7d / 达到-01
                :ARG0 (s7g / 规模)
                :ARG1 (s7a / at-least
                    :op1 (s7sq / seismic-quantity :quant 7.0 :unit (级)))))
        :temporal (s7t / 间
            :op1 (s7y / temporal-quantity :quant 50 :unit (年) :mod (过去))))
    :op2 (s7i / identity-91
        :ARG1 (s7m / 地震
            :mod (最近)
            :ARG1-of (s7n / 达到-01
                :ARG0 (s7v / 震级)
                :ARG1 (s7b / at-least
                    :op1 (s7sq2 / seismic-quantity :quant 7.0 :unit (级)))))
        :ARG2 (s7k / 地震
            :mod (恒春)
            :temporal (s7yr / date-entity :year 2006))))

# ::snt 8
# sentence level graph:
(s8a / 争议-00
    :aspect state)

# ::snt 9
# sentence level graph:
(and
    :op1 (s9q / 贴出-01
        :aspect performance
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9h / have-org-role-91
                :ARG2 (s9pp / political-party
                    :name (s9pn / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9lg / 委员
                    :mod (立法)
                    :mod (s9cc / county
                        :name (s9cn / name :op1 "花莲" :op2 "县"))))
        :ARG1 (s9st / 状况 :mod (灾情) :possessor (s9zj / 自家))
        :place (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5))
    :op2 (s9s / 散落-01
        :aspect performance
        :ARG0 (s9wp / 物品 :place (s9wu / 屋))
        :ARG1 (s9di / 地 :quant 1))
    :op3 (s9w / 外宿-00
        :aspect performance
        :mod (只好)
        :ARG0 s9p
        :companion (s9xu / individual-person
            :name (s9xn / name :op1 "徐榛蔚")
            :ARG1-of (s9xo / have-org-role-91
                :ARG2 (s9xc / county :name (s9xcn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9ch / 县长))))) 

# ::snt 10
# sentence level graph:
(and
    :op1 (s10b / 发布-01
        :aspect performance
        :ARG1 (s10v / 视频))
    :op2 (s10r / 批评-02
        :aspect performance
        :ARG0 (s10w / 网友 :mod (大批))
        :ARG1 (s10q / 其 :refer-person 3rd :refer-number singular)
        :ARG2 (s10se / string-entity :value "收礼 收到 手软")
        :temporal (s10h / 后 :op1 s10b))
    :op3 (s10m / 移除-00
        :aspect performance
        :ARG0 (s10p / individual-person :name (s10pn / name :op1 "傅崐萁"))
        :ARG1 s10v)
    :op4 (s10j / 接受-01
        :aspect performance
        :ARG0 s10p
        :ARG1 (s10fw / 访问 :ARG0 (s10mt / 媒体))
        :temporal (s10sh / 时
            :op1 (s10sb / 表示-01
                :aspect performance
                :ARG0 s10p
                :ARG1 (and
                    :op1 (s10x / 惜福-00 :aspect activity :ARG0 (s10we / 我们 :refer-person 1st :refer-number plural))
                    :op2 (s10y / 息灾-00 :aspect activity)
                    :op3 (s10z / 祸延-00 :aspect activity :ARG1 (s10kt / 子孙)))))))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :aspect performance
    :ARG0 (and
        :op1 (s11p / individual-person
            :name (s11n / name :op1 "张维倩")
            :ARG1-of (s11h / have-org-role-91
                :ARG2 (s11dt / 党团
                    :part-of (s11pp / political-party
                        :name (s11pn / name :op1 "民主" :op2 "进步" :op3 "党")))
                :ARG3 (s11zs / 总召)))
        :op2 (s11mb / 议员
            :quant 28 :unit (位) :mod (等)
            :part-of (s11yh / 议会
                :mod (s11c / city
                    :name (s11cn / name :op1 "新北市")))))
    :ARG1 (and
        :op1 (s11x / 捐出-01
            :aspect performance
            :ARG0 (s11e / 人 :mod (每))
            :ARG1 (s11sal / 薪资 :quant 2000 :unit (元)))
        :op2 (s11mq / monetary-quantity :quant 56000 :unit (元) :mod (共)))
    :temporal (s11d / date-entity :month 4 :day 5))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12c / 称-02
        :aspect performance
        :ARG0 (s12w / individual-person
            :name (s12wn / name :op1 "王如意")
            :ARG1-of (s12h / have-org-role-91
                :ARG2 (s12g / 办公室
                    :part-of (s12gc / 国会))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12am / 离谱-00
            :aspect state
            :ARG1 (s12amt / 金额 :quant 56000 :unit (元))
            :degree (s12dg / intensifier)))
    :op2 (s12jx / 进行-01
        :aspect performance
        :ARG0 s12w
        :ARG1 (s12dy / 对比-01
            :aspect performance
            :ARG0 s12w
            :ARG1 (职员
                :mod (全体)
                :part-of (s12jm / 议会
                    :mod (s12kc / county
                        :name (s12kn / name :op1 "金门县"))))))
    :op3 (s12z / 质疑-01
        :aspect performance
        :ARG0 (s12gc2 / 公众 :mod (广受))
        :ARG1 (s12fy / 发言
            :possessor (s12qq / 其 :refer-person 3rd :refer-number singular)
            :ARG1-of (s12i / identity-91
                :ARG2 (s12dl / 勒索 :mod (道德)))))
    :op4 (s12yy / 引用-01
        :aspect performance
        :ARG0 (s12wm / 网民)
        :ARG1 (s12pz / 批评-01
            :aspect performance
            :ARG0 (s12kw / individual-person
                :name (s12kwn / name :op1 "柯文哲")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12pp2 / political-party
                        :name (s12ppn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (s12zz / 主席)))
            :ARG1 (s12yl / 言论
                :possessor s12kw
                :temporal (s12tp / 任内
                    :op1 (s12tpm / 台北市长))))))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :aspect performance
    :ARG0 (s13z / individual-person
        :name (s13zn / name :op1 "张启楷")
        :mod (本人))
    :ARG1 (and
        :op1 (s13i / identity-91
            :ARG1 (s13b / 捐 :ARG0 (s13e / 人 :mod (每个)) :ARG1 (s13m / 多少 :mod (多少))
                :place (s13jx / 节骨眼 :mod (这) :mod (救灾)))
            :ARG2 (s13x / 心意 :quant 1 :unit (份)))
        :op2 (s13pr / 问题
            :mod (没有)
            :mod (多少))
        :op3 (s13y / 一心-00
            :aspect state
            :ARG0 (s13tw / 人
                :mod (咱)
                :mod (country-region-tw / 台湾)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1f)
               (s1f :overlap s2d)
               (document-creation-time :overlap s2l)
               (s2d :overlap s2m)
               (s2d :overlap s2o2)
               (s1f :overlap s3f)
               (s4t :overlap s4c)
               (s1f :overlap s5f)
               (s5s :overlap s5q)
               (document-creation-time :before s6c)
               (document-creation-time :before s7f)
               (document-creation-time :overlap s8a)
               (document-creation-time :before s9q)
               (s9q :overlap s9s)
               (s9q :overlap s9w)
               (document-creation-time :before s10b)
               (s10b :before s10r)
               (document-creation-time :before s11a)
               (s11d :overlap s11a)
               (document-creation-time :before s12c)
               (document-creation-time :before s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2d)
            (author :full-affirmative s2l)
            (author :full-affirmative s2m)
            (author :full-affirmative s2o2)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r)
            (author :full-affirmative s4b)
            (author :full-affirmative s4l)
            (author :full-affirmative s4lo)
            (author :full-affirmative s4dt)
            (author :full-affirmative s4dm)
            (author :full-affirmative s5f)
            (author :full-affirmative s5s)
            (author :full-affirmative s5q)
            (author :full-affirmative s6c)
            (author :full-affirmative s7f)
            (author :full-affirmative s8a)
            (author :full-affirmative s9q)
            (author :full-affirmative s9s)
            (author :full-affirmative s9w)
            (author :full-affirmative s10b)
            (author :full-affirmative s10r)
            (author :full-affirmative s10m)
            (author :full-affirmative s10j)
            (author :full-affirmative s10sb)
            (author :full-affirmative s11a)
            (author :full-affirmative s11x)
            (author :full-affirmative s12c)
            (author :full-affirmative s12z)
            (author :full-affirmative s12yy)
            (author :full-affirmative s13c))
    :coref ((s1d :same-event s2e)
            (s1d :same-event s3e)
            (s1d :same-event s4e)
            (s1d :same-event s5d)
            (s1d :same-event s6e)
            (s9p :same-entity s10p)
            (s9p :same-entity s10q)
            (s1c :same-entity s2cn)
            (s1c :same-entity s9cc)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发生-01
    :ARG1 (s1x2 / 地震-01
        :mod (s1x3 / 逆冲))
    :place (s1x4 / 近海
        :part-of (s1c2 / county
            :name (s1n2 / name
                :op1 "台湾"
                :op2 "花莲"
                :op3 "县")))
    :aspect performance
    :time (s1d2 / date-entity
        :year 2024
        :month 4
        :day 3
        :time "7h58m09s")
    :mod (s1x6 / 上午))

# ::snt 2
# sentence level graph:
(s2a3 / and
    :op1 (s2x17 / 显示-01
        :ARG0 (s2x2 / 资料
            :mod (s2x3 / 观测
                :possessor (s2g / government-organization
                    :name (s2n / name
                        :op1 "中央"
                        :op2 "气象署"))))
        :ARG1 (s2a / and
            :op1 (s2h / have-place-91
                :ARG1 (s2x16 / 震中)
                :ARG2 (s2a2 / and
                    :op1 (s2l2 / location
                        :direction (s2x14 / 北)
                        :unit (s2x15 / 度)
                        :quant 23.77)
                    :op2 (s2l / location
                        :direction (s2x12 / 东)
                        :unit (s2x13 / 度)
                        :quant 121.66)))
            :op2 (s2x7 / 达到-01
                :ARG0 (s2x9 / 震级
                    :mod (s2x10 / 里氏)
                    :mod (s2x11 / 地震))
                :ARG1 (s2s / seismic-quantity
                    :unit (s2x8 / 级)
                    :quant 7.2)
                :aspect state)
            :op3 (s2i2 / identity-91
                :ARG1 (s2x5 / 深度
                    :possessor (s2x6 / 震源))
                :ARG2 (s2d / distance-quantity
                    :unit (s2x4 / 千米)
                    :quant 15.5)))
        :aspect state)
    :op2 (s2x / 观测
        :ARG1 (s2a4 / and
            :op1 (s2i3 / identity-91
                :ARG1 (s2e / earthquake
                    :name (s2n2 / name
                        :op1 "地震")
                    :possessor (s2x18 / 烈度
                        :mod (s2x20 / 最大)))
                :ARG2 (s2s2 / seismic-quantity
                    :quant 6
                    :unit (s2x19 / 强)))
            :op2 (s2i4 / identity-91
                :ARG2 (s2s3 / seismic-quantity
                    :quant 8)
                :unit (s2x23 / 度)
                :place (s2x21 / 表
                    :mod (s2x22 / 烈度
                        :possessor (s2e2 / earthquake
                            :name (s2n3 / name
                                :op1 "麦加利"
                                :op2 "地震"))))))
        :aspect performance)
    :place (s2c3 / county
        :name (s2n4 / name
            :op1 "花莲"
            :op2 "县"
            :op3 "秀林"
            :op4 "乡"
            :op5 "和平"
            :op6 "村")))

# ::snt 3
# sentence level graph:
(s3x / 发布-01
    :ARG0 (s3r / region
        :name (s3n / name
            :op1 "全"
            :op2 "台"))
    :ARG1 (s3x5 / 警报
        :quant 2
        :unit (s3x6 / 则)
        :mod (s3x7 / 国家级))
    :aspect performance
    :temporal (s3x8 / 期间
        :op1 (s3x9 / 地震))
    :time (s3a / and
        :op1 (s3d2 / date-entity
            :time (s3h2 / h7m58s18))
        :op2 (s3d / date-entity
            :time (s3h / h7m58s24))))

# ::snt 4
# sentence level graph:
(s4x / 造成-01
    :ARG0 (s4x2 / 地震
        :place (s4r / region
            :name (s4n / name
                :op1 "全"
                :op2 "台")))
    :ARG1 (s4a / and
        :op1 (s4x3 / 罹难-01
            :ARG1 (s4x9 / 人
                :quant 17)
            :aspect performance)
        :op2 (s4x4 / 受伤-01
            :ARG1 (s4x10 / 人
                :quant 1155)
            :aspect performance)
        :op3 (s4x5 / 留置-01
            :ARG1 (s4x11 / 人
                :quant 37)
            :aspect performance)
        :op4 (s4x6 / 失联-01
            :ARG1 (s4x12 / 人
                :quant 2)
            :aspect performance))
    :ARG2 (s4a2 / and
        :op1 (s4x7 / 倒塌-01
            :ARG1 (s4x13 / 房屋)
            :aspect performance)
        :op2 (s4x8 / 半倒-01
            :ARG1 s4x13
            :aspect performance)
        :op3 (s4x14 / 损毁-01
            :ARG1 (s4a3 / and
                :op1 (s4x15 / 道路)
                :op2 (s4x16 / 桥梁)
                :op3 (s4x17 / 流水线
                    :mod (s4x27 / 维生))
                :op4 (s4x18 / 学校))
            :ARG3-of (s4h / have-degree-92
                :ARG1 (s4x20 / 灾情)
                :ARG2 (s4x21 / 严重
                    :mod (s4x24 / 最为))
                :aspect state
                :place (s4r2 / region
                    :name (s4n2 / name
                        :op1 "台湾")
                    :mod (s4x19 / 东部)))
            :aspect performance
            :mod (s4x25 / 程度
                :mod (s4x26 / 不同))))
    :temporal (s4x22 / 截至
        :op1 (s4d2 / date-entity
            :year 2024
            :month 4
            :day 13
            :time (s4x23 / 11h45s)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a3 / and
    :op1 (s5x7 / 停驶-01
        :ARG1 (s5a2 / and
            :op1 (s5r / railway-line
                :name (s5n / name
                    :op1 "台铁"
                    :op2 "北回线"))
            :op2 (s5x12 / 高铁)
            :op3 (s5x10 / 系统
                :mod (s5x11 / 捷运)
                :mod (s5x22 / 各)))
        :aspect performance
        :mod (s5x8 / 全面)
        :mod (s5x9 / 一度))
    :op2 (s5x14 / 启动-01
        :ARG0 (s5x15 / 业者
            :mod (s5x16 / 客运)
            :quant (s5x17 / 多家))
        :ARG1 (s5a4 / and
            :op1 (s5x24 / 接驳-01
                :ARG1 (s5x19 / 人潮
                    :mod (s5x20 / 通勤))
                :aspect performance)
            :op2 (s5x25 / 疏运
                :ARG1 s5x19
                :aspect performance))
        :mod (s5x21 / 临时)
        :aspect performance
        :mod (s5x23 / 后续))
    :cause (s5x40 / 适逢-01
        :ARG1 (s5x36 / 时段
            :mod (s5x37 / 高峰
                :mod (s5x38 / 通勤)))
        :temporal (s5x41 / 时
            :op1 (s5x34 / 发生-01
                :ARG0 (s5x35 / 地震)
                :aspect activity))
        :aspect activity))

# ::snt 6
# sentence level graph:
(s6x / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r / road
            :name (s6n / name
                :op1 "中横公路"))
        :op2 (s6r2 / road
            :name (s6n2 / name
                :op1 "苏花公路"))
        :op3 (s6r3 / road
            :name (s6n3 / name
                :op1 "苏花改")))
    :cause (s6x5 / 影响-01
        :ARG0 (s6x6 / 地震)
        :aspect performance)
    :aspect performance
    :mod (s6x2 / 均))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 发生-01
        :ARG1 (s7x2 / 地震
            :mod (s7s2 / seismic-quantity
                :quant 7.0
                :scale (s7x10 / 以上)))
        :aspect performance
        :mod (s7f / frequency-quantity
            :unit (s7x3 / 次)
            :quant 7)
        :place (s7r / region
            :name (s7n2 / name
                :op1 "台湾"))
        :temporal (s7x5 / 过去50年间))
    :op2 (s7i2 / identity-91
        :ARG1 (s7x4 / 地震
            :mod (s7x7 / 最近)
            :unit (s7x8 / 次)
            :quant (s7x9 / 1)
            :mod (s7s / seismic-quantity
                :quant 7.0
                :scale (s7x12 / 以上)))
        :ARG2 (s7e / earthquake
            :name (s7n / name
                :op1 "恒春"
                :op2 "地震")
            :temporal (s7d / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 贴出-01
        :ARG0 (s9i / individual-person
            :name (s9n / name
                :op1 "傅崐萁")
            :ARG1-of (s9h / have-org-role-91
                :ARG2 (s9x5 / 委员
                    :ARG0 (s9p / political-party
                        :name (s9n2 / name
                            :op1 "国民党")
                        :part-of (s9x3 / 中国))
                    :place (s9c / county
                        :name (s9n3 / name
                            :op1 "花莲"))
                    :mod (s9x4 / 立法))
                :aspect state))
        :ARG1 (s9s / 状况
            :mod (s9d / 灾情))
        :place (s9l / platform
            :name (s9n4 / name
                :op1 "Facebook"))
        :time (s9d2 / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9x2 / 外宿-01
        :ARG0 s9i
        :ARG1 (s9i2 / individual-person
            :name (s9n5 / name
                :op1 "徐榛蔚")
            :ARG1-of (s9h2 / have-org-role-91
                :ARG2 (s9r2 / 县长
                    :part-of s9c))
            :ARG1-of (s9h3 / have-rel-role-91
                :ARG2 s9i
                :ARG4 (s9x10 / 妻子)))
        :reason (s9e / 散落-01
            :ARG1 (s9t / thing
                :place (s9x7 / 中
                    :op1 (s9x8 / 屋)))
            :place (s9x6 / 一地)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10x / 批评-01
        :ARG0 (s10x2 / 网友)
        :ARG1 (s10a2 / and
            :op1 (s10x9 / 收礼-01
                :ARG0 (s10i2 / individual-person
                    :name (s10n2 / name
                        :op1 "其")
                    :refer-person 3rd
                    :refer-number plural)
                :mod (s10x28 / 收到
                    :mod (s10x17 / 手软))
                :aspect performance)
            :op2 (s10i3 / identity-91
                :ARG2 (s10x27 / 民脂民膏)
                :mod (s10x26 / 都)))
        :aspect performance
        :temporal (s10x6 / 后
            :op1 (s10x7 / 发布-01
                :ARG1 (s10x8 / 视频)
                :aspect performance)))
    :op2 (s10x4 / 移除-01
        :ARG0 (s10i / individual-person
            :name (s10n / name
                :op1 "傅崐萁"))
        :ARG1 (s10x3 / 视频)
        :aspect performance)
    :op3 (s10x5 / 表示-01
        :ARG0 s10i
        :ARG1 (s10a / and
            :op1 (s10x14 / 大灾-大难
                :temporal (s10x15 / 以来
                    :op1 (s10x16 / 自古)))
            :op2 (s10h / have-condition-91
                :ARG1 (s10x18 / 惜福
                    :ARG0 (s10p / person
                        :name (s10n3 / name
                            :op1 "我们")
                        :refer-number plural
                        :refer-person 1st)
                    :aspect imperfective
                    :mode imperative)
                :ARG2 (s10x19 / 息灾
                    :ARG1 s10p)
                :aspect habitual)
            :op3 (s10h2 / have-cause-91
                :ARG1 (s10x20 / 造-01
                    :ARG1 (s10x21 / 口业
                        :mod (s10x24 / 任何))
                    :aspect process)
                :ARG2 (s10x22 / 祸延
                    :ARG1 (s10x23 / 子孙)
                    :mod (s10x25 / 都)
                    :aspect process)
                :aspect habitual))
        :aspect performance
        :time (s10d / date-entity
            :day 6)
        :temporal (s10x10 / 时
            :op1 (s10x11 / 接受-01
                :ARG0 s10i
                :ARG1 (s10x12 / 访问-01
                    :ARG0 (s10x13 / 媒体)
                    :aspect activity)
                :aspect activity))))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11x2 / 议员
        :quant 28
        :example (s11p3 / person
            :name (s11n5 / name
                :op1 "张维倩")
            :ARG0-of (s11i2 / identity-91
                :ARG1 (s11x8 / 总召
                    :part-of (s11x9 / 党团))))
        :possessor (s11p4 / political-party
            :name (s11n / name
                :op1 "民主"
                :op2 "进步"
                :op3 "党")
            :part-of (s11p2 / political-organization
                :name (s11n4 / name
                    :op1 "议会")
                :possessor (s11c / city
                    :name (s11n3 / name
                        :op1 "新北市")))))
    :ARG1 (s11x3 / 捐出-01
        :ARG1 (s11x5 / 薪资
            :quant 2000
            :unit (s11u / 元))
        :manner (s11x4 / 每人)
        :aspect process
        :ARG1-of (s11i3 / identity-91
            :ARG2 (s11m / monetary-quantity
                :quant 5.6
                :unit (s11x6 / 万元))))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 称-02
        :ARG0 (s12a2 / and
            :op1 (s12i2 / individual-person
                :name (s12n6 / name
                    :op1 "张启楷")
                :ARG1-of (s12h4 / have-org-role-91
                    :ARG2 (s12p6 / political-organization
                        :name (s12n9 / name
                            :op1 "台湾"
                            :op2 "民众"
                            :op3 "党"
                            :op4 "立法"
                            :op5 "委员"))))
            :op2 (s12i3 / individual-person
                :name (s12n7 / name
                    :op1 "王如意")
                :ARG1-of (s12h7 / have-org-role-91
                    :ARG2 (s12p5 / political-organization
                        :name (s12n8 / name
                            :op1 "国会"
                            :op2 "办公室"
                            :op3 "主任"))))
            :manner (s12x25 / 捐-01
                :ARG0 (s12p3 / person
                    :name (s12n4 / name
                        :op1 "职员")
                    :possessor (s12g / government-organization
                        :name (s12n5 / name
                            :op1 "金门县"
                            :op2 "议会")))
                :ARG1 (s12x26 / 薪资
                    :quant (s12x27 / 1)
                    :unit (s12x28 / 日))
                :purpose (s12x29 / 进行-01
                    :ARG1 (s12x30 / 对比)
                    :aspect process)
                :aspect performance))
        :ARG1 (s12x4 / 离谱-01
            :ARG0 (s12x5 / 金额
                :quant 5.6
                :unit (s12x6 / 万元))
            :degree intensifier)
        :aspect performance)
    :op2 (s12x7 / 质疑-01
        :ARG0 (s12x8 / 公众)
        :ARG1 (s12i4 / identity-91
            :ARG1 (s12x9 / 发言-01
                :possessor s12a2
                :aspect performance)
            :ARG2 (s12x10 / 勒索
                :mod (s12x31 / 道德)))
        :aspect performance
        :temporal (s12x32 / 后
            :op1 s12x9))
    :op3 (s12x2 / 批评-01
        :ARG0 (s12p / person
            :name (s12n / name
                :op1 "网民")
            :ARG1-of (s12x11 / 引用-01
                :ARG1 (s12x3 / 言论
                    :possessor (s12p2 / person
                        :name (s12n2 / name
                            :op1 "柯文哲")
                        :ARG1-of (s12h / have-org-role-91
                            :ARG2 (s12x12 / 党-主席))
                        :ARG0-of (s12x14 / 任内
                            :ARG1 (s12x15 / 市长
                                :possessor (s12c / city
                                    :name (s12n10 / name
                                        :op1 "台北")))
                            :aspect performance
                            :temporal (s12x33 / 过往)))
                    :purpose (s12x13 / 批评-02
                        :ARG0 (s12s / s12p2)
                        :ARG2 (s12a3 / and
                            :op1 (s12x16 / 讨厌-01
                                :ARG1 (s12x17 / 捐-01
                                    :ARG1 (s12x18 / 薪水
                                        :quant (s12x19 / 一)
                                        :unit (s12x20 / 月))
                                    :temporal (s12x21 / 遇到-01
                                        :ARG1 (s12x22 / 地震)
                                        :aspect activity)
                                    :aspect activity)
                                :aspect state)
                            :op2 (s12x23 / 贪污-01
                                :ARG0 (s12i5 / individual-person
                                    :name (s12n3 / name
                                        :op1 "我"))
                                :polarity -
                                :cause-of (s12h3 / have-91
                                    :ARG0 s12i5
                                    :ARG1 (s12x24 / 钱)
                                    :polarity -
                                    :aspect state)
                                :aspect process))))
                :aspect performance))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 称-02
    :ARG0 (s13p / person
        :name (s13n / name
            :op1 "张启楷")
        :mod (s13m / 本人))
    :ARG1 (s13a / and
        :op1 (s13x3 / 是-01
            :ARG1 (s13x2 / 捐-01
                :ARG0 (s13p2 / person
                    :mod "每个"
                    :unit (s13x6 / 个))
                :ARG1 (s13x7 / 多少)
                :temporal (s13x12 / 节骨眼
                    :op1 (s13x13 / 救灾)))
            :ARG2 (s13x4 / 心意
                :quant 1
                :unit (s13x5 / 份))
            :aspect state)
        :op2 (s13h / have-91
            :ARG1 (s13x8 / 问题
                :mod (s13x9 / 多少))
            :aspect state)
        :op3 (s13x10 / 一心-00
            :ARG0 (s13p3 / person
                :mod (s13x11 / 台湾)
                :refer-number plural
                :refer-person incl)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1d2 :overlap s1x)
        (s2x17 :before s2x7)
        (document-creation-time :before s2x17)
        (s2x17 :overlap s2x3)
        (s2x17 :contained s2x)
        (s3x8 :contained s3x)
        (s3x :overlap s3a)
        (s4x22 :before s4x)
        (s4x7 :overlap s4x8)
        (s4x :overlap s4a2)
        (document-creation-time :before s4x)
        (s4x3 :overlap s4x4)
        (s4x4 :overlap s4x5)
        (s4x5 :overlap s4x6)
        (s4x6 :overlap s4x7)
        (s4x7 :overlap s4x14)
        (s5x40 :contained s5x7)
        (s5x7 :after s5x14)
        (document-creation-time :before s5x7)
        (s5x14 :contained s5x24)
        (s5x14 :contained s5x25)
        (s6x5 :after s6x)
        (document-creation-time :before s6x)
        (s7x5 :contained s7x)
        (document-creation-time :before s7x)
        (s9e :after s9x)
        (s9e :after s9x2)
        (document-creation-time :before s9x)
        (s9x :after s9x2)
        (s10x :after s10x4)
        (s10x11 :after s10x5)
        (s10x7 :after s10x)
        (document-creation-time :before s10x)
        (s10x :before s10x9)
        (s10x4 :after s10x12)
        (s10x12 :overlap s10x5)
        (s10x5 :after s10x18)
        (s10x20 :after s10x22)
        (s10x18 :after s10x19)
        (s11x :after s11x3)
        (document-creation-time :after s11x)
        (document-creation-time :after s12x)
        (s12x :after s12x7)
        (s12x7 :contained s12x2)
        (s12x2 :contained s12x11)
        (s12x25 :after s12x29)
        (s12x30 :after s12x)
        (s12x30 :after s12x4)
        (s12x9 :after s12x7)
        (s12x11 :overlap s12x2)
        (s12x23 :after s12h3)
        (document-creation-time :after s13x)
        (s13h :overlap s13x10)
        (s13x :overlap s13x10))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x17)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x17)
        (author :full-affirmative s2x)
        (root :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x)
        (root :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x25)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x34)
        (author :full-affirmative s5x40)
        (author :full-affirmative s5x14)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7a)
        (root :modal author)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9h)
        (author :full-affirmative s9e)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x2)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x20)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10h2)
        (author :full-affirmative s10x5)
        (author :neutral-affirmative s10x12)
        (author :full-affirmative s10x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x29)
        (author :full-affirmative s12x25)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x7)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x21)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12h3)
        (author :full-affirmative s12x23)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x3)
        (author :full-negative s13h)
        (author :full-affirmative s13h)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x)))

### Differences between run 1 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 地震 :place 近海; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :time h07m58; h07m58
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (49 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (38 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: and :op1 发布-01; 发布-01 :ARG0 country-region; country-region; country-region :name name; name :op1 "台湾"; country-region :mod 全; 全; 警报 :mod 国家; 国家; 警报 :mod 级; 级; 发布-01 :mod 共; 共; and :op2 identity-91 ... (11 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋 ... (18 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :mod 次; 次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op4 失-01; 失-01; 失-01 :ARG1 人; 失-01 :aspect performance; 造成-01 :place country-region; country-region; country-region :name name ... (39 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 接驳-01 :ARG1 人潮; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时; 启动-01 :mod 后续; and :cause 适逢-01 ... (4 more)
  you have, the gold does not: and :op1 None; None; None :ARG1 停-01; 停-01; 停-01 :ARG1 and; 停-01 :mod 一度; 停-01 :mod 全面; 停-01 :aspect performance; None :ARG2 适逢-01; 适逢-01 :ARG0 时; 发生-01 :aspect performance; 时段 :mod 通勤; 适逢-01 :aspect state; 接驳-01 :ARG0 业者 ... (8 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (6 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG1 以上; 以上 :op1 7.0; 达到-01 :aspect performance; 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :temporal 间; 间; 间 :op1 temporal-quantity; temporal-quantity ... (12 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; have-org-role-91 :aspect state; 贴出-01 :place platform; platform; platform :name name; 贴出-01 :time date-entity; and :op2 外宿-01 ... (19 more)
  you have, the gold does not: individual-person :mod political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县"; have-org-role-92 :ARG3 委员; 状况 :possessor 自家; 自家; 贴出-01 :ARG2 product; product; product :name name; 贴出-01 :temporal date-entity ... (27 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软 ... (47 more)
  you have, the gold does not: and :op1 遭-01; 遭-01; 遭-01 :ARG0 视频; 遭-01 :ARG1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 批评-02 :ARG2 and; and :op1 收-01 ... (60 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city ... (12 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 党团; 党团 :mod political-party; have-org-role-92 :ARG3 总召; and :op2 议员; 议员 :unit 位 ... (23 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization ... (76 more)
  you have, the gold does not: and :op1 进行-01; 进行-01 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name ... (99 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾 ... (15 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :quant 每个; 每个; 捐-01 :aspect performance; identity-91 :ARG2 心意; identity-91 :mod 都 ... (33 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)) ... (59 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :overlap 位于-01(s2)); (document-creation-time :before 达到-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :before 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (county(s1) :same-entity county(s2)); (date-entity(s1) :overlap 发布-01(s3)); (date-entity(s1) :overlap identity-91(s3)); (date-entity(s1) :overlap 期间(s3)); (date-entity(s1) :contained date-entity(s3)); (date-entity(s1) :contained date-entity(s3)); (author :full-affirmative identity-91(s3)); (地震(s1) :same-event 地震(s3)); (country-region(s1) :same-entity country-region(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (document-creation-time :overlap have-degree-91(s4)) ... (94 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 地震 :place 近海; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58; h07m58
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and; and :op1 显示-01; 观测 :possessor government-organization; government-organization; government-organization :name name; 显示-01 :ARG1 and; and; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and; and :op1 location; location ... (65 more)
  you have, the gold does not: 显示-01 :mod 据; 据; 资料 :possessor organization; organization; organization :name name; 显示-01 :ARG1 None; None; None :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 None; None :op1 angle-quantity; angle-quantity; angle-quantity :quant 23.77 ... (62 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :unit 则; 则; 警报 :mod 国家级; 国家级; 发布-01 :time and; and; and :op1 date-entity; date-entity :time h7m58s18 ... (4 more)
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod None; None; 警报 :unit None; None; 警报 :mod 级; 级; 级 :mod None; None; identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 None; None ... (10 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; and :op2 受伤-01; 受伤-01 :ARG1 人; and :op3 留置-01; and :op4 失联-01; 失联-01 ... (35 more)
  you have, the gold does not: None; None :op1 造成-01; 地震 :mod None; None; 地震 :mod None; None; 造成-01 :place 台; 台; 台 :mod None; None; 造成-01 :ARG1 None; date-entity :time h11m45; h11m45; None :op1 罹难-01 ... (40 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and; and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; and :op2 高铁; and :op3 系统; 系统 :mod 捷运 ... (38 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 停驶-00; 停驶-00; 停驶-00 :aspect performance; 停驶-00 :mod 一度; 停驶-00 :mod None; None; 停驶-00 :ARG1 None; None :ARG2 发生-01; 发生-01 :aspect performance; 发生-01 :ARG1 地震; 发生-01 :temporal 时 ... (34 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :ARG1 and; and; and :op1 road; and :op2 road; and :op3 road; 影响-01 :aspect performance; 封闭-01 :mod 均; 均
  you have, the gold does not: 封闭-01 :mod None; None; 封闭-01 :ARG1 None; None; None :op1 road; None :op2 road; None :op3 road
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: and; and :op1 发生-01; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; name ... (21 more)
  you have, the gold does not: None; None :op1 发生-01; 地震 :quant 7; 地震 :unit None; None; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 seismic-quantity; seismic-quantity :unit None; None ... (25 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-00; 争议-00 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state; 贴出-01 :ARG1 状况; 状况 :mod 灾情; 灾情 ... (24 more)
  you have, the gold does not: None; None :op1 贴出-01; have-org-role-91 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG3 委员; 委员 :mod None; None; 委员 :mod county; name :op2 "县"; individual-person :ARG1 状况; 状况 :mod None; None; 状况 :possessor 自家 ... (26 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到 ... (72 more)
  you have, the gold does not: None; None :op1 发布-01; None :op2 批评-02; 批评-02; 批评-02 :aspect performance; 批评-02 :ARG0 网友; 网友 :mod None; None; 批评-02 :ARG1 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 批评-02 :ARG2 string-entity; string-entity ... (29 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city ... (13 more)
  you have, the gold does not: 宣布-01 :ARG0 None; None; None :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 党团; political-party :part 党团; have-org-role-91 :ARG3 总召; None :op2 议员; 议员 :unit None; None; 议员 :mod None ... (22 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and; and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person ... (115 more)
  you have, the gold does not: None; None :op1 称-02; 称-02 :ARG0 individual-person; s12have-org-role-91 :ARG1 individual-person; s12have-org-role-91; s12have-org-role-91 :ARG2 办公室; 办公室; 国会 :part 办公室; 国会; s12have-org-role-91 :ARG3 主任; 主任; 称-02 :ARG1 离谱-00; 离谱-00; 离谱-00 :aspect state ... (51 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; 本人; 称-02 :ARG1 and; and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01; 捐-01 :ARG0 person; person; person :mod "每个" ... (23 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod None; None; 称-02 :ARG1 None; None; None :op1 identity-91; identity-91; identity-91 :ARG1 捐; 捐; 捐 :ARG0 人; 人; 人 :mod None ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)) ... (70 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (发生-01(s1) :overlap 显示-01(s2)); (document-creation-time :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event s2x地震(s2)); (county(s1) :same-entity county(s2)); (发生-01(s1) :overlap 发布-01(s3)); (地震(s1) :same-event 地震(s3)); (截至(s4) :overlap 造成-01(s4)); (author :full-affirmative 失联-00(s4)); (地震(s1) :same-event 地震(s4)); (发生-01(s1) :overlap 发生-01(s5)); (停驶-00(s5) :overlap 启动-01(s5)); (author :full-affirmative 停驶-00(s5)); (地震(s1) :same-event 地震(s5)); (地震(s1) :same-event 地震(s6)); (document-creation-time :overlap 争议-00(s8)); (author :full-affirmative 争议-00(s8)); (贴出-01(s9) :overlap 散落-01(s9)); (贴出-01(s9) :overlap 外宿-00(s9)); (author :full-affirmative 外宿-00(s9)); (county(s1) :same-entity county(s9)); (document-creation-time :before 发布-01(s10)); (发布-01(s10) :before 批评-02(s10)); (author :full-affirmative 批评-02(s10)) ... (7 more)

## Practice document 6 (zh-t0014)

The document, one sentence per line: the sentence number, a tab, its words.

1	天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。
2	不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手势 。
3	教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。
4	梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的 一部分 ， 也 不 应 与 民事 结合 或 婚礼 联系 起来 。
5	教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在 各种 情况 下 可能 通过 简单 的 祝福 寻求 上帝 帮助 的 人 。 ”
6	梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出 决定 。
7	梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。
8	教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 仍然 坚定 。
9	根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。
10	梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。
11	在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然 天主教堂 没有 改变 其 基本 立场 ， 但 这 表明 天主教堂 在 这个 问题 上 的 立场 有 了 一定 的 缓和 。
12	方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。
13	例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-92
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1ar / 祝福-01
            :ARG0 (s1sf / 神父)
            :ARG1 (s1pt / 伴侣
                :mod (s1ts / 同性))
            :ARG2 (s1jh / 结合
                :ARG1 s1pt
                :aspect process)
            :mod (s1y / 可以)
            :aspect process)
        :aspect performance)
    :op2 (s1sx / 受到-01
        :polarity -
        :mod (s1yy / 应)
        :ARG1 (s1k / 考究
            :mod (s1d / 道德))
        :temporal (s1sj / 时
            :op1 (s1rn / 认为-01
                :ARG1 (s1hd / 获得-01
                    :ARG1 (s1and / and
                        :op1 (s1en / 恩典
                            :mod (s1sd / 上帝))
                        :op2 (s1ci / 慈爱))
                    :aspect performance)
                :aspect state))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2r / 重申-01
    :ARG0 (s2p / individual-person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2a / and
        :op1 (s2id / identity-91
            :ARG1 (s2m / 婚姻)
            :ARG2 (s2zj / 之间
                :op1 (s2nn / 男 :quant 1)
                :op2 (s2nv / 女 :quant 1))
            :mod (s2o / 只能)
            :aspect state)
        :op2 (s2jx / 进行-01
            :polarity -
            :mod (s2yy / 应)
            :ARG1 (s2yi / 仪式
                :mod (s2zf / 祝福))
            :companion (s2jh / 结合
                :mod (s2mx / 民事))
            :temporal (s2tg / 同时)
            :aspect process)
        :op3 (s2ch / 出现-01
            :polarity -
            :mod (s2ya / 可)
            :mod (s2ye / 亦)
            :ARG1 (s2and / and
                :op1 (s2fs / 服饰
                    :possessor (s2hl / 婚礼))
                :op2 (s2sq / 手势
                    :possessor s2hl))
            :aspect performance))
    :mod (s2bg / 不过)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3r / 具有-01
    :ARG0 (s3b / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-92
                :ARG2 (s3o / religious-organization
                    :name (s3on / name :op1 "天主教"))
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3ys / 允许-01
            :ARG1 (s3sf / 神父)
            :ARG2 (s3zh / 祝福-01
                :ARG0 s3sf
                :ARG1 (s3pt / 伴侣
                    :mod (s3tz / 同性))
                :mod (s3qk / 情况
                    :mod (某些))
                :aspect process)
            :mod (将)
            :aspect process)
        :aspect performance)
    :ARG1 (s3yi / 意义
        :mod (s3zj / 重要))
    :affectee (s3sq / 社区
        :mod (s3xl / 同性恋)
        :part-of (s3tj / 天主教会
            :mod (s3lm / 罗马)))
    :aspect state)

# ::snt 4
# sentence level graph:
(s4b / 表示-01
    :ARG0 (s4g / country
        :name (s4gn / name :op1 "梵蒂冈"))
    :ARG1 (s4bu / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4sf / 神父)
            :ARG2 (s4zh / 祝福-01
                :ARG0 s4sf
                :ARG1 (s4and / and
                    :op1 (s4tp / 伴侣
                        :mod (s4tz / 同性))
                    :op2 (s4tp2 / 伴侣
                        :mod (s4ft / 传统
                            :polarity -)))
                :mod (s4qk / 情况
                    :mod (某些))
                :aspect process)
            :mod (s4ky / 可以)
            :aspect state)
        :ARG2 (s4and2 / and
            :op1 (s4cy / 成为-01
                :polarity -
                :mod (s4yj / 应)
                :ARG0 (s4zy / 这)
                :ARG1 (s4bf / 一部分
                    :part-of (s4lj / 仪式
                        :mod (正式)
                        :mod (教堂)))
                :aspect state)
            :op2 (s4lh / 联系-03
                :polarity -
                :mod (s4ye / 也)
                :mod (s4yj2 / 应)
                :ARG1 (s4or / or
                    :op1 (s4jh / 结合
                        :mod (s4mx / 民事))
                    :op2 (s4hl / 婚礼))
                :aspect process)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5pa / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-92
                :ARG2 (s5o / religious-organization
                    :name (s5on / name :op1 "天主教"))
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5w / 文件
            :quant 1
            :unit (份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5g / country
                    :name (s5gn / name :op1 "梵蒂冈"))))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5xj / 宣布-01
        :ARG0 s5p
        :ARG1 (s5bh / 变化
            :mod (这))
        :aspect performance)
    :op3 (s5q / or
        :op1 (s5zz / 阻止-02
            :polarity -
            :mod (应该)
            :ARG0 (s5rm / 人们)
            :ARG1 (s5jh / 教会)
            :ARG2 (s5jc / 接触-01
                :ARG0 s5jh
                :ARG1 (s5ren / 人
                    :ARG0-of (s5xq / 寻求-01
                        :ARG1 (s5bz / 帮助
                            :possessor (s5sd / 上帝))
                        :instrument (s5jb / 祝福
                            :mod (s5jj / 简单)
                            :aspect process)
                        :mod (s5ke / 可能)
                        :mod (s5cq / 情况
                            :mod (各种))
                        :aspect process))
                :aspect process)
            :aspect process)
        :op2 (s5jc2 / 禁止-01
            :ARG0 s5rm
            :ARG1 s5jc
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6b / 表示-01
    :ARG0 (s6g / country
        :name (s6gn / name :op1 "梵蒂冈"))
    :ARG1 (s6bu / but-91
        :ARG1 (s6cy / 成为-01
            :mod (应)
            :ARG0 (s6zh / 这)
            :ARG1 (s6bz / 标志
                :mod (s6and / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6sd / 上帝)
                        :ARG1 (s6ren / 人
                            :mod (所有))
                        :aspect performance)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 (s6ren2 / 人
                            :mod (所有))
                        :aspect performance)))
            :aspect state)
        :ARG2 (s6zi / 指出-01
            :ARG0 (s6wj / 文件
                :mod (该))
            :ARG1 (s6bj / 做出-01
                :ARG0 (s6sf / 神父)
                :ARG1 (s6jd / 决定)
                :mod (必须)
                :mod (s6jc / 基础
                    :mod (逐案))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7g / country
        :name (s7gn / name :op1 "梵蒂冈"))
    :ARG1 (s7v / 视-02
        :ARG0 s7g
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7zj / 之间
            :op1 (s7nn / 男 :quant 1)
            :op2 (s7nv / 女 :quant 1))
        :mod (仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández")
        :mod (总)
        :mod (主教)
        :ARG1-of (s8h / have-org-role-92
            :ARG2 (s8d / 部
                :mod (教义))
            :ARG3 (s8dz / 部长)))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8sm / 声明
            :mod (新))
        :topic (s8jy / 教义
            :mod (传统)
            :topic (s8mm / 婚姻))
        :mod (仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9y / 要求-02
    :polarity -
    :mod (应该)
    :source (s9sm / 声明
        :mod (这))
    :ARG1 (s9ren / 人
        :mod (那些)
        :ARG0-of (s9jr / 接受-01
            :ARG1 (s9zh / 祝福
                :aspect process)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9ren
        :ARG1 (s9and / and
            :op1 (s9wm / 完美
                :mod (道德))
            :op2 (s9fx / 分析
                :mod (彻底)
                :mod (道德)))
        :mod (事先)
        :aspect performance)
    :aspect state)

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10g / country
        :name (s10gn / name :op1 "梵蒂冈"))
    :temporal (s10y / date-entity
        :year 2021)
    :ARG1 (s10l / have-reason-91
        :ARG1 (s10p1 / 祝福-01
            :ARG0 (s10sf / 神父)
            :polarity -
            :mod (能)
            :ARG1 (s10hn / 婚姻
                :mod (同性))
            :aspect state)
        :ARG2 (s10p2 / 祝福-01
            :ARG0 (s10sd / 上帝)
            :polarity -
            :mod (能)
            :ARG1 (s10zz / 罪恶)
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11id / identity-91
        :ARG1 (s11zh / 祝福
            :aspect habitual)
        :ARG2 (s11yi / 仪式
            :quant 1
            :unit (种)
            :mod (礼拜)
            :mod (s11or / or
                :op1 (祈祷)
                :op2 (祈求)))
        :place (s11tj / 天主教堂)
        :aspect state)
    :op2 (s11zx / 执行-01
        :ARG0 (s11sf / 神父)
        :ARG1 s11zh
        :mod (通常)
        :aspect habitual)
    :op3 (s11qq / 请求-02
        :ARG0 s11sf
        :ARG1 (s11sd / 上帝)
        :ARG2 (s11bj / 表示-01
            :ARG0 s11sd
            :ARG1 (s11rc / 仁慈)
            :ARG2 (s11rr / and
                :op1 (s11rp / 人
                    :ARG1-of (s11bz / 祝福-01
                        :aspect process))
                :op2 (s11mm / 人民))
            :aspect performance)
        :aspect performance)
    :op4 (s11bu / but-91
        :ARG1 (s11gb / 改变-01
            :polarity -
            :ARG0 s11tj
            :ARG1 (s11lc / 立场
                :mod (基本)
                :possessor s11tj)
            :mod (虽然)
            :aspect performance)
        :ARG2 (s11bm / 表明-01
            :ARG2 (s11zh2 / 这)
            :ARG1 (s11hd / 缓和-01
                :ARG1 (s11lc2 / 立场
                    :possessor s11tj
                    :topic (s11wt / 问题
                        :mod (这个)))
                :mod (一定)
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12dx / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12y / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12sy / 试图-01
        :ARG0 s12p
        :ARG1 (s12jx / 吸引-01
            :ARG0 s12p
            :instrument (s12gb / 改变-01
                :ARG0 s12p
                :ARG1 (s12jy / 教义
                    :mod (道德)
                    :mod (某些))
                :aspect process)
            :ARG1 (s12qz / 群体
                :mod (性)
                :mod (少数))
            :goal (s12jh / 教会)
            :aspect process)
        :mod (一直)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13bu / but-91
    :ARG1 (s13jx / 教导-01
        :ARG0 (s13c / 教会)
        :ARG1 (s13a / and
            :op1 (s13g / 同性恋者)
            :op2 (s13x / 吸引
                :mod (同性)))
        :ARG2 (s13id / identity-91
            :polarity -
            :ARG1 s13x
            :ARG2 (s13sin / 罪)
            :aspect state)
        :mod (例如)
        :aspect state)
    :ARG2 (s13id2 / identity-91
        :ARG1 (s13xx / 性行为
            :mod (同性))
        :ARG2 (s13sin2 / 罪)
        :mod (却)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
        (s1b :overlap s1ar)
        (s1ar :overlap s1jh)
        (document-creation-time :overlap s1sx)
        (s1sx :overlap s1rn)
        (s1rn :before s1hd)
        (document-creation-time :before s2r)
        (s2r :overlap s2id)
        (s2r :overlap s2jx)
        (s2r :overlap s2ch)
        (document-creation-time :before s3r)
        (s3r :overlap s3b)
        (s3b :overlap s3ys)
        (s3ys :overlap s3zh)
        (document-creation-time :before s4b)
        (s4b :overlap s4y)
        (s4y :overlap s4zh)
        (s4b :overlap s4cy)
        (s4b :overlap s4lh)
        (document-creation-time :before s5d)
        (s5d :overlap s5pa)
        (s5pa :overlap s5xj)
        (s5pa :overlap s5zz)
        (s5zz :overlap s5jc)
        (s5zz :overlap s5jc2)
        (s5jc :overlap s5xq)
        (s5xq :overlap s5jb)
        (document-creation-time :before s6b)
        (s6b :overlap s6cy)
        (s6cy :overlap s6zi)
        (s6zi :overlap s6bj)
        (s6cy :overlap s6hy)
        (s6cy :overlap s6jn)
        (document-creation-time :before s7b)
        (s7b :overlap s7v)
        (document-creation-time :before s8b)
        (s8b :overlap s8j)
        (document-creation-time :overlap s9y)
        (s9y :overlap s9d)
        (s9d :overlap s9jr)
        (s9jr :overlap s9zh)
        (document-creation-time :before s10y)
        (s10y :overlap s10b)
        (s10b :overlap s10l)
        (s10l :overlap s10p1)
        (s10l :overlap s10p2)
        (document-creation-time :overlap s11id)
        (s11id :overlap s11zx)
        (s11zx :overlap s11qq)
        (s11qq :overlap s11bj)
        (s11bj :overlap s11bz)
        (s11id :overlap s11zh)
        (document-creation-time :before s11gb)
        (s11gb :before s11bm)
        (s11bm :overlap s11hd)
        (document-creation-time :before s12y)
        (s12y :overlap s12dx)
        (s12dx :overlap s12sy)
        (s12sy :overlap s12jx)
        (s12jx :overlap s12gb)
        (document-creation-time :overlap s13jx)
        (s13jx :overlap s13id)
        (s13jx :overlap s13id2))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :neutral-affirmative s1ar)
        (author :full-affirmative s1jh)
        (author :full-negative s1sx)
        (author :full-affirmative s1rn)
        (author :full-affirmative s1hd)
        (author :full-affirmative s2r)
        (author :full-affirmative s2id)
        (author :full-negative s2jx)
        (author :full-negative s2ch)
        (author :full-affirmative s3r)
        (author :full-affirmative s3b)
        (author :full-affirmative s3ys)
        (author :full-affirmative s3zh)
        (author :full-affirmative s4b)
        (author :neutral-affirmative s4y)
        (author :full-affirmative s4zh)
        (author :full-negative s4cy)
        (author :full-negative s4lh)
        (author :full-affirmative s5pa)
        (author :full-affirmative s5xj)
        (author :full-negative s5zz)
        (author :full-affirmative s5jc)
        (author :full-affirmative s5jc2)
        (author :neutral-affirmative s5xq)
        (author :full-affirmative s5jb)
        (author :full-affirmative s6b)
        (author :full-affirmative s6cy)
        (author :full-affirmative s6zi)
        (author :full-affirmative s6bj)
        (author :full-affirmative s6hy)
        (author :full-affirmative s6jn)
        (author :full-affirmative s7b)
        (author :full-affirmative s7v)
        (author :full-affirmative s8b)
        (author :full-affirmative s8j)
        (author :full-negative s9y)
        (author :full-affirmative s9d)
        (author :full-affirmative s9jr)
        (author :full-affirmative s9zh)
        (author :full-affirmative s10b)
        (author :full-affirmative s10l)
        (author :full-negative s10p1)
        (author :full-negative s10p2)
        (author :full-affirmative s11id)
        (author :full-affirmative s11zx)
        (author :full-affirmative s11qq)
        (author :full-affirmative s11bj)
        (author :full-affirmative s11bz)
        (author :full-negative s11gb)
        (author :full-affirmative s11bm)
        (author :full-affirmative s11hd)
        (author :full-affirmative s11zh)
        (author :full-affirmative s12dx)
        (author :full-affirmative s12sy)
        (author :full-affirmative s12jx)
        (author :full-affirmative s12gb)
        (author :full-affirmative s13jx)
        (author :full-negative s13id)
        (author :full-affirmative s13id2))
    :coref ((s1p :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s5p)
        (s5p :same-entity s12p)
        (s4g :same-entity s5g)
        (s5g :same-entity s6g)
        (s6g :same-entity s7g)
        (s7g :same-entity s10g)
        (s1sf :same-entity s3sf)
        (s3sf :same-entity s4sf)
        (s4sf :same-entity s6sf)
        (s6sf :same-entity s10sf)
        (s10sf :same-entity s11sf)
        (s1pt :same-entity s3pt)
        (s3pt :same-entity s4tp)
        (s5w :same-entity s6wj)
        (s8sm :same-entity s9sm)
        (s1b :same-event s5pa)
        (s3b :same-event s5xj)
        (s1ar :same-event s3zh)
        (s3zh :same-event s4zh)
        (s3tj :same-entity s5jh)
        (s5jh :same-entity s12jh)
        (s12jh :same-entity s13c)
        (s2m :same-entity s7m)
        (s7m :same-entity s8mm)
        (s2hl :same-entity s4hl)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 批准-01
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "方济各")
        :ARG1-of (s1h / have-org-role-91
            :ARG2 (s1o / religious-organization :name (s1on / name :op1 "天主教"))
            :ARG3 (s1t / 教宗)))
    :ARG1 (s1b / 祝福-01
        :ARG0 (s1sf / 神父)
        :ARG1 (s1j / 结合-01
            :ARG1 (s1pa / 伴侣 :mod (s1sx / 同性))
            :aspect process)
        :aspect process)
    :reason (s1c / 认为-01
        :ARG0 s1p
        :ARG1 (s1x / 受到-01
            :ARG0 s1pa
            :ARG1 (s1k / 考究-00 :mod (s1d / 道德))
            :mod (s1y / 应)
            :polarity -
            :temporal (s1sh / 时 :op1 (s1g / 获得-01
                :ARG0 s1pa
                :ARG1 (s1en / and
                    :op1 (s1en1 / 恩典 :mod (s1sg / 上帝))
                    :op2 (s1ci / 慈爱))
                :aspect performance))
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG1 (s2r / 重申-01
        :ARG0 (s2p / individual-person :name (s2pn / name :op1 "方济各"))
        :ARG1 (s2m / identity-91
            :ARG1 (s2mr / 婚姻)
            :ARG2 (s2bt / between
                :op1 (s2n1 / 男 :quant "一")
                :op2 (s2n2 / 女 :quant "一"))
            :aspect state)
        :mod (s2zn / 只能)
        :aspect performance)
    :ARG2 (s2a / and
        :op1 (s2j / 进行-01
            :ARG1 (s2ce / 仪式 :mod (s2bl / 祝福-01 :aspect process))
            :ARG2 (s2jh / 结合-01
                :ARG1 (s2ms / 民事)
                :aspect process)
            :temporal (s2sm / 同时)
            :mod (s2ying / 应)
            :polarity -
            :aspect performance)
        :op2 (s2ch / 出现-01
            :ARG1 (s2fs / and
                :op1 (s2fu / 服饰 :mod (s2hl / 婚礼))
                :op2 (s2sy / 手势))
            :mod (s2yi / 亦)
            :polarity -
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG2 (s3o / religious-organization :name (s3on / name :op1 "天主教"))
                :ARG3 (s3t / 教宗)))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3sf / 神父)
            :ARG2 (s3b / 祝福-01
                :ARG0 s3sf
                :ARG1 (s3pa / 伴侣 :mod (s3sx / 同性))
                :place (s3q / 情况 :mod (s3sm / 某些))
                :aspect process)
            :mod (s3j / 将)
            :aspect state)
        :aspect performance)
    :op2 (s3c / 具有-01
        :ARG0 (s3zh / 这)
        :ARG1 (s3yi / 意义 :mod (s3zk / 重要))
        :topic (s3sq / 社区
            :mod (s3xl / 同性恋)
            :part-of (s3ch / 天主教会 :mod (s3ro / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4t / 表示-01
    :ARG0 (s4v / country :name (s4vn / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4sf / 神父)
            :ARG2 (s4b2 / 祝福-01
                :ARG0 s4sf
                :ARG1 (s4and / and
                    :op1 (s4bp / 伴侣 :mod (s4sx / 同性))
                    :op2 (s4bp2 / 伴侣 :mod (s4ft / 传统 :polarity -)))
                :place (s4q / 情况 :mod (s4sm / 某些))
                :aspect process)
            :aspect state)
        :ARG2 (s4an / and
            :op1 (s4c / 成为-01
                :ARG0 (s4this / 这)
                :ARG1 (s4yi / 部分
                    :part-of (s4jx / 仪式 :mod (s4zs / 正式) :mod (s4jt / 教堂)))
                :mod (s4yg / 应)
                :polarity -
                :aspect state)
            :op2 (s4lx / 联系-02
                :ARG1 (s4an2 / and
                    :op1 (s4jh / 结合-01 :ARG1 (s4mi / 民事) :aspect process)
                    :op2 (s4hl / 婚礼))
                :mod (s4ye / 也)
                :mod (s4yg2 / 应)
                :polarity -
                :aspect state)))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5a / 批准-01
        :ARG0 (s5p / individual-person :name (s5n / name :op1 "方济各"))
        :ARG1 (s5w / 文件
            :quant "一"
            :unit (s5f / 份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5v / country :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5x / 宣布-01
        :ARG0 s5p
        :ARG1 (s5ch / 变化
            :mod (s5z / 这)
            :quant "一"
            :topic (s5rr / or
                :op1 (s5bl / 阻止-01
                    :ARG0 (s5ppl / 人们)
                    :ARG1 (s5cj / 接触-01
                        :ARG0 (s5jh / 教会)
                        :theme (s5pe / 人
                            :ARG0-of (s5xj / 寻求-01
                                :ARG1 (s5bz / 帮助-01
                                    :ARG0 (s5sg / 上帝)
                                    :aspect performance)
                                :manner (s5tg / 通过-05
                                    :ARG1 (s5jd / 祝福-01 :mod (s5jx / 简单) :aspect process)
                                    :place (s5qq / 情况 :mod (s5gg / 各种))
                                    :mod (s5kn / 可能)
                                    :aspect performance)
                                :aspect performance)))
                    :polarity -
                    :mod (s5yg / 应该)
                    :aspect performance)
                :op2 (s5jj / 禁止-01
                    :ARG0 s5ppl
                    :ARG1 s5cj
                    :polarity -
                    :aspect performance)))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6v / country :name (s6vn / name :op1 "梵蒂冈"))
    :ARG1 (s6b / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6this / 这)
            :ARG1 (s6bz / 标志
                :topic (s6and / and
                    :op1 (s6h / 欢迎-01
                        :ARG0 (s6sg / 上帝)
                        :ARG1 (s6rn / 人 :mod (s6suo / 所有))
                        :aspect state)
                    :op2 (s6j / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 (s6rn2 / 人 :mod (s6suo2 / 所有))
                        :aspect performance)))
            :mod (s6yg / 应该)
            :aspect state)
        :ARG2 (s6w / 指出-01
            :ARG0 (s6wj / 文件 :mod (s6gai / 该))
            :ARG1 (s6dc / 决定-01
                :ARG0 (s6sp / 神父)
                :mod (s6bx / 必须)
                :place (s6jc / 基础 :mod (s6zal / 逐案))
                :aspect performance)
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7v / country :name (s7vn / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视-02
        :ARG0 s7v
        :ARG1 (s7mh / 婚姻)
        :ARG2 (s7bt / between
            :op1 (s7n1 / 男 :quant "一")
            :op2 (s7n2 / 女 :quant "一"))
        :mod (s7rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8id / identity-91
            :ARG2 (s8en / individual-person
                :name (s8en2 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))
            :aspect state)
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8b / 部 :mod (s8jy / 教义))
            :ARG3 (s8bz / 部长))
        :mod (s8zj / 主教 :mod (s8zo / 总)))
    :ARG1 (s8sh / 坚定-01
        :ARG1 (s8sm / 声明 :mod (s8xn / 新))
        :topic (s8jy2 / 教义
            :mod (s8cc / 传统)
            :possessor (s8jh / 教会)
            :topic (s8hj / 婚姻))
        :mod (s8rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 根据-01
    :ARG0 (s9r / 要求-02
        :ARG1 (s9p / 人
            :mod (s9nx / 那些)
            :ARG0-of (s9jt / 接受-01
                :ARG1 (s9bl / 祝福-01 :aspect process)
                :aspect performance))
        :ARG2 (s9d / 达到-01
            :ARG0 s9p
            :ARG1 (s9and / and
                :op1 (s9wm / 完美 :mod (s9dd / 道德))
                :op2 (s9fx / 分析 :mod (s9dd2 / 道德) :mod (s9cy / 彻底)))
            :aspect performance)
        :polarity -
        :mod (s9yg / 应该)
        :aspect performance)
    :ARG1 (s9sm / 声明 :mod (s9zh / 这) :unit (s9f / 份))
    :aspect state)

# ::snt 10
# sentence level graph:
(s10t / 表示-01
    :ARG0 (s10v / country :name (s10vn / name :op1 "梵蒂冈"))
    :temporal (s10y / date-entity :year 2021)
    :ARG1 (s10r / have-reason-91
        :ARG1 (s10sf / 祝福-01
            :ARG0 (s10sf2 / 神父)
            :ARG1 (s10tb / 婚姻 :mod (s10tt / 同性))
            :polarity -
            :aspect performance)
        :ARG2 (s10sf3 / 祝福-01
            :ARG0 (s10god / 上帝)
            :ARG1 (s10sin / 罪恶)
            :polarity -
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (s11and / and
        :op1 (s11i / identity-91
            :ARG1 (s11w / 祝福-01
                :place (s11tc / 天主教堂)
                :aspect habitual)
            :ARG2 (s11rt / 仪式
                :mod (s11lb / 礼拜)
                :quant "一"
                :unit (s11zz / 种)
                :mod (s11or0 / or
                    :op1 (s11qd / 祈祷)
                    :op2 (s11qq / 祈求)))
            :aspect state)
        :op2 (s11e / 执行-01
            :ARG0 (s11sf / 神父)
            :ARG1 s11w
            :mod (s11tx / 通常)
            :aspect habitual)
        :op3 (s11q / 请求-02
            :ARG0 s11sf
            :ARG1 (s11god / 上帝)
            :ARG2 (s11b2 / 表示-01
                :ARG0 s11god
                :ARG1 (s11ren / 仁慈)
                :ARG2 (s11or / or
                    :op1 (s11rr / 人 :ARG1-of (s11zh / 祝福-01 :aspect performance))
                    :op2 (s11pm / 人民))
                :aspect habitual)
            :aspect performance))
    :snt2 (s11c / but-91
        :ARG1 (s11cc / 改变-01
            :ARG0 s11tc
            :ARG1 (s11lp / 立场 :mod (s11jb / 基本) :possessor s11tc)
            :polarity -
            :aspect performance)
        :ARG2 (s11dm / 表明-01
            :ARG2 (s11zhe / 这)
            :ARG1 (s11ej / 缓和-01
                :ARG1 (s11lz / 立场
                    :possessor s11tc
                    :topic (s11q2 / 问题 :mod (s11zg / 这个)))
                :extent (s11yd / 一定)
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12and / and
    :op1 (s12c / 当选-01
        :ARG0 (s12p / individual-person :name (s12n / name :op1 "方济各"))
        :ARG1 (s12jz / 教宗)
        :temporal (s12y / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12p
        :ARG1 (s12tg / 通过-05
            :ARG0 s12p
            :ARG1 (s12g / 改变-01
                :ARG0 s12p
                :ARG1 (s12ds / 教义 :mod (s12dd / 道德) :mod (s12mm / 某些))
                :aspect performance)
            :purpose (s12yy / 吸引-02
                :ARG0 s12p
                :ARG1 (s12qt / 群体 :mod (s12xb / 性) :mod (s12sb / 少数))
                :ARG2 (s12jr / 进入-01
                    :ARG0 s12qt
                    :ARG1 (s12jh / 教会))
                :aspect performance)
            :aspect process)
        :mod (s12yi / 一直)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13t / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG1 (s13p / 人 :mod (s13tt / 同性恋))
        :ARG2 (s13i / identity-91
            :ARG1 (s13a / 吸引 :mod (s13sx / 同性))
            :ARG2 (s13sin / 罪)
            :polarity -
            :aspect state)
        :mod (s13ex / 例如)
        :aspect habitual)
    :ARG2 (s13c / identity-91
        :ARG1 (s13x / 性行为 :mod (s13sx2 / 同性))
        :ARG2 s13sin
        :mod (s13q / 却)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
        (s1a :overlap s1b)
        (s1a :overlap s1c)
        (s1b :overlap s1j)
        (s1c :overlap s1x)
        (s1x :overlap s1k)
        (s1x :overlap s1g)
        (document-creation-time :before s2r)
        (s2r :overlap s2m)
        (s2r :overlap s2j)
        (s2j :overlap s2bl)
        (s2j :overlap s2jh)
        (s2j :overlap s2ch)
        (document-creation-time :before s3a)
        (s3a :overlap s3y)
        (s3y :overlap s3b)
        (document-creation-time :overlap s3c)
        (document-creation-time :before s4t)
        (s4t :overlap s4y)
        (s4y :overlap s4b2)
        (document-creation-time :overlap s4c)
        (document-creation-time :overlap s4lx)
        (s4lx :overlap s4jh)
        (document-creation-time :before s5d)
        (s5d :overlap s5a)
        (s5a :overlap s5fb)
        (s5a :overlap s5x)
        (s5x :overlap s5bl)
        (s5bl :overlap s5jj)
        (s5bl :overlap s5cj)
        (s5cj :overlap s5xj)
        (s5xj :overlap s5bz)
        (s5xj :overlap s5tg)
        (s5tg :overlap s5jd)
        (document-creation-time :before s6a)
        (s6a :overlap s6c)
        (s6c :overlap s6h)
        (s6h :overlap s6j)
        (s6a :overlap s6w)
        (s6w :overlap s6dc)
        (document-creation-time :before s7b)
        (s7b :overlap s7sh)
        (document-creation-time :before s8a)
        (s8a :overlap s8sh)
        (s8a :overlap s8id)
        (document-creation-time :overlap s9a)
        (s9a :overlap s9r)
        (s9r :overlap s9d)
        (s9r :overlap s9jt)
        (s9jt :overlap s9bl)
        (document-creation-time :before s10y)
        (s10y :overlap s10t)
        (s10t :overlap s10r)
        (s10r :overlap s10sf)
        (s10r :overlap s10sf3)
        (document-creation-time :overlap s11i)
        (s11i :overlap s11w)
        (s11i :overlap s11e)
        (s11i :overlap s11q)
        (s11q :overlap s11b2)
        (s11b2 :overlap s11zh)
        (document-creation-time :before s11cc)
        (document-creation-time :overlap s11dm)
        (s11dm :overlap s11ej)
        (document-creation-time :before s12y)
        (s12y :overlap s12c)
        (document-creation-time :overlap s12t)
        (s12t :overlap s12tg)
        (s12tg :overlap s12g)
        (s12tg :overlap s12yy)
        (s12yy :overlap s12jr)
        (document-creation-time :overlap s13t)
        (s13t :overlap s13i)
        (s13t :overlap s13c))
    :modal ((root :modal author)
        (author :full-affirmative s1a)
        (author :neutral-affirmative s1b)
        (author :full-affirmative s1j)
        (author :full-affirmative s1c)
        (author :full-negative s1x)
        (author :full-affirmative s1k)
        (author :full-affirmative s1g)
        (author :full-affirmative s2r)
        (author :full-affirmative s2m)
        (author :full-negative s2j)
        (author :full-affirmative s2bl)
        (author :full-affirmative s2jh)
        (author :full-negative s2ch)
        (author :full-affirmative s3a)
        (author :full-affirmative s3y)
        (author :full-affirmative s3b)
        (author :full-affirmative s3c)
        (author :full-affirmative s4t)
        (author :full-affirmative s4y)
        (author :neutral-affirmative s4b2)
        (author :full-negative s4c)
        (author :full-negative s4lx)
        (author :full-affirmative s4jh)
        (author :full-affirmative s5a)
        (author :full-affirmative s5fb)
        (author :full-affirmative s5x)
        (author :full-negative s5bl)
        (author :full-negative s5jj)
        (author :full-affirmative s5cj)
        (author :full-affirmative s5xj)
        (author :full-affirmative s5bz)
        (author :neutral-affirmative s5tg)
        (author :full-affirmative s5jd)
        (author :full-affirmative s6a)
        (author :full-affirmative s6c)
        (author :full-affirmative s6h)
        (author :full-affirmative s6j)
        (author :full-affirmative s6w)
        (author :full-affirmative s6dc)
        (author :full-affirmative s7b)
        (author :full-affirmative s7sh)
        (author :full-affirmative s8a)
        (author :full-affirmative s8sh)
        (author :full-affirmative s8id)
        (author :full-affirmative s9a)
        (author :full-negative s9r)
        (author :full-affirmative s9d)
        (author :full-affirmative s9jt)
        (author :full-affirmative s9bl)
        (author :full-affirmative s10t)
        (author :full-affirmative s10r)
        (author :full-negative s10sf)
        (author :full-negative s10sf3)
        (author :full-affirmative s11i)
        (author :full-affirmative s11w)
        (author :full-affirmative s11e)
        (author :full-affirmative s11q)
        (author :full-affirmative s11b2)
        (author :full-affirmative s11zh)
        (author :full-negative s11cc)
        (author :full-affirmative s11dm)
        (author :full-affirmative s11ej)
        (author :full-affirmative s12c)
        (author :full-affirmative s12t)
        (author :full-affirmative s12tg)
        (author :full-affirmative s12g)
        (author :full-affirmative s12yy)
        (author :full-affirmative s12jr)
        (author :full-affirmative s13t)
        (author :full-negative s13i)
        (author :full-affirmative s13c))
    :coref ((s1p :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s5p)
        (s5p :same-entity s12p)
        (s4v :same-entity s5v)
        (s5v :same-entity s6v)
        (s6v :same-entity s7v)
        (s7v :same-entity s10v)
        (s1sf :same-entity s3sf)
        (s3sf :same-entity s4sf)
        (s4sf :same-entity s10sf2)
        (s10sf2 :same-entity s11sf)
        (s1pa :same-entity s3pa)
        (s3pa :same-entity s4bp)
        (s5w :same-entity s6wj)
        (s2mr :same-entity s7mh)
        (s8sm :same-entity s9sm)
        (s3ch :same-entity s5jh)
        (s5jh :same-entity s8jh)
        (s8jh :same-entity s12jh)
        (s12jh :same-entity s13jh)
        (s1sg :same-entity s5sg)
        (s5sg :same-entity s6sg)
        (s6sg :same-entity s10god)
        (s10god :same-entity s11god)
        (s1b :same-event s3b)
        (s3b :same-event s4b2)
        (s1a :same-event s5a))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a3 / and
    :op1 (s1x / 批准-01
        :ARG0 (s1p2 / person
            :name (s1n / name
                :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name
                        :op1 (s1x17 / 天主教)))
                :ARG3 (s1x18 / 教宗)))
        :ARG1 (s1x2 / 祝福-01
            :ARG0 (s1x6 / 神父)
            :ARG1 (s1x3 / 结合-01
                :ARG1 (s1x4 / 伴侣
                    :mod (s1x5 / 同性)))
            :aspect performance)
        :aspect performance)
    :op2 (s1x7 / 认为-01
        :ARG0 s1p2
        :ARG1 (s1x9 / 受到-01
            :ARG1 (s1x10 / 考究
                :topic (s1x11 / 道德))
            :polarity -
            :aspect state
            :temporal (s1x8 / 获得-01
                :ARG1 (s1a / and
                    :op1 (s1x13 / 恩典
                        :possessor-of (s1x14 / 上帝))
                    :op2 (s1x12 / 慈爱
                        :possessor-of (s1s / s1x16)))
                :aspect performance))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2x / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name
                :op1 "方济各"))
        :ARG1 (s2c / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2x2 / 之间
                    :op1 (s2a / and
                        :op1 (s2x16 / 男
                            :quant (s2x17 / 一))
                        :op2 (s2x7 / 女
                            :quant (s2x15 / 一))))
                :ARG2 (s2x19 / 婚姻)
                :mod (s2x14 / 只能)
                :aspect state)
            :ARG2 (s2a4 / and
                :op1 (s2x3 / 进行-01
                    :ARG0 (s2x8 / 仪式
                        :mod (s2x9 / 祝福))
                    :temporal (s2x4 / 同时)
                    :ARG0 (s2x5 / 结合
                        :mod (s2x6 / 民事))
                    :polarity -
                    :aspect state)
                :op2 (s2x10 / 出现-01
                    :ARG0 s2x8
                    :ARG1 (s2a2 / and
                        :op1 (s2x12 / 服饰
                            :mod (s2x13 / 婚礼))
                        :op2 (s2x11 / 手势
                            :mod s2x13))
                    :aspect state
                    :polarity -)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name
            :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3x2 / 教宗)))
    :ARG1 (s3x3 / 允许-01
        :ARG1 (s3x4 / 祝福-01
            :ARG0 (s3x5 / 神父)
            :ARG1 (s3x6 / 伴侣
                :mod (s3x7 / 同性))
            :condition (s3x8 / 情况
                :mod (s3x9 / 某些))
            :aspect performance)
        :ARG0-of (s3x10 / 具有-01
            :ARG1 (s3x15 / 意义
                :mod (s3x16 / 重要))
            :aspect state
            :affectee (s3x11 / 社区
                :part (s3x12 / 天主教会
                    :place (s3x13 / 罗马))
                :mod (s3x14 / 同性恋)))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4c2 / country
        :name (s4n / name
            :op1 (s4x2 / 梵蒂冈)))
    :ARG1 (s4a / and
        :op1 (s4x3 / 允许-01
            :ARG1 (s4x4 / 祝福-01
                :ARG0 (s4x5 / 神父)
                :ARG1 (s4a2 / and
                    :op1 (s4x6 / 伴侣
                        :mod (s4x7 / 同性))
                    :op2 (s4x8 / 伴侣
                        :mod (s4x9 / 非
                            :mod (s4x10 / 传统))))
                :condition (s4x11 / 情况
                    :mod (s4x12 / 某些))
                :aspect habitual)
            :aspect habitual)
        :op2 (s4b / but-91
            :ARG1 (s4x13 / 成为-01
                :ARG1 (s4x14 / 部分
                    :quant 1
                    :mod (s4x15 / 教堂
                        :mod (s4x16 / 正式)
                        :ARG1-of (s4x17 / 仪式-01)))
                :aspect habitual)
            :ARG2 (s4c / contact-01
                :ARG1 (s4a3 / or
                    :op1 (s4x18 / 结合-01
                        :ARG1 (s4x19 / 民事)
                        :aspect habitual)
                    :op2 (s4x20 / 婚礼))
                :aspect habitual))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 批准-02
        :ARG0 (s5p / person
            :name (s5n2 / name
                :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5x25 / 教宗)))
        :ARG1 (s5x22 / 文件
            :ARG1-of (s5x23 / 发布-01
                :ARG0 (s5c / country
                    :name (s5n / name
                        :op1 "梵蒂冈")))
            :unit (s5x24 / 份)
            :quant 1)
        :aspect performance
        :temporal (s5d / date-entity
            :day 18
            :month 12))
    :op2 (s5x2 / 宣布-01
        :ARG0 s5p
        :ARG1 (s5a2 / and
            :op1 (s5x20 / 变化
                :mod (s5x21 / 这)
                :quant 1))
        :aspect performance)
    :op3 (s5i2 / implicit-predicate
        :ARG0 s5p
        :ARG1 (s5o / or
            :op1 (s5x4 / 阻止-02
                :ARG0 (s5x16 / 人们)
                :ARG1 (s5x15 / 教会)
                :ARG2 (s5x5 / 接触-01
                    :ARG0 (s5s3 / s5x15)
                    :ARG0 (s5x6 / 人
                        :ARG0-of (s5x7 / 寻求-01
                            :ARG1 (s5x13 / 帮助-01
                                :ARG0 (s5x14 / 上帝))
                            :mod (s5x8 / 在-下
                                :op1 (s5x18 / 情况
                                    :mod (s5x17 / 各种)))
                            :manner (s5x9 / 通过-04
                                :ARG1 (s5x11 / 祝福
                                    :mod (s5x12 / 简单-的))
                                :mod (s5x10 / 可能)))))
                :aspect state
                :polarity -
                :quote s5i2)
            :op2 (s5x3 / 禁止-01
                :ARG0 (s5s2 / s5x27)
                :ARG1 (s5s / s5x29)
                :aspect state
                :polarity -
                :quote s5i2))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6x / 表示-01
        :ARG0 (s6c / country
            :name (s6n / name
                :op1 (s6x2 / 梵蒂冈)))
        :ARG1 (s6x3 / 成为-01
            :ARG0 (s6x19 / 这)
            :ARG1 (s6x4 / 标志
                :mod (s6a / and
                    :op1 (s6x5 / 欢迎-01
                        :ARG0 (s6x6 / 上帝)
                        :ARG1 (s6x7 / 人
                            :quant (s6x8 / 所有)))
                    :op2 (s6x9 / 接纳-01
                        :ARG0 (s6x10 / 天主)
                        :ARG1 s6x7)))
            :aspect state)
        :aspect state)
    :ARG2 (s6x11 / 指出-01
        :ARG0 (s6x12 / 文件
            :mod (s6x13 / 该))
        :ARG1 (s6x14 / 决定-01
            :ARG0 (s6x15 / 神父)
            :place (s6x17 / 基础
                :mod (s6x18 / 逐案))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7c / country
        :name (s7n / name
            :op1 (s7x2 / 梵蒂冈)))
    :ARG1 (s7x3 / 视-01
        :ARG0 s7c
        :ARG1 (s7x4 / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7x5 / 之间
                :op1 (s7a / and
                    :op1 (s7x6 / 男
                        :quant (s7x9 / 一))
                    :op2 (s7x7 / 女
                        :quant (s7x10 / 一)))))
        :mod (s7x8 / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name
                    :op1 (s8x2 / 教义-部)))
            :ARG3 (s8a2 / and
                :op1 (s8x3 / 部长)
                :op2 (s8x4 / 总-主教)))
        :ARG1-of (s8i2 / identity-91
            :ARG2 (s8p2 / person
                :name (s8n3 / name
                    :op1 (s8v / víctor)
                    :op2 (s8m / manuel)
                    :op3 (s8f / fernández)))))
    :ARG1 (s8a / 坚定-01
        :ARG1 (s8d / 声明
            :mod (s8d2 / 新))
        :topic (s8y / 教义
            :mod (s8y2 / 传统)
            :topic (s8x5 / 婚姻)
            :possessor-of (s8x6 / 教会))
        :aspect state
        :mod (s8x7 / 仍然)))

# ::snt 9
# sentence level graph:
(s9x / 要求-02
    :ARG1 (s9x4 / 人
        :ARG0-of (s9x5 / 接受-01
            :ARG1 (s9x6 / 祝福)
            :aspect performance)
        :mod (s9x7 / 那些))
    :ARG2 (s9a / and
        :op1 (s9x8 / 达到-01
            :ARG0 s9x4
            :ARG1 (s9x13 / 完美
                :place (s9x14 / 道德))
            :temporal (s9x9 / 事先)
            :aspect performance)
        :op2 (s9i2 / implicit-predicate
            :ARG1 (s9x10 / 分析
                :mod (s9x11 / 道德)
                :mod (s9x12 / 彻底))
            :aspect performance))
    :place (s9x2 / 声明
        :mod (s9x3 / 这份))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c / country
        :name (s10n / name
            :op1 (s10x2 / 梵蒂冈)))
    :ARG1 (s10x3 / 祝福-01
        :ARG0 (s10x4 / 神父)
        :ARG1 (s10x5 / 婚姻
            :mod (s10x6 / 同性))
        :polarity -
        :aspect performance
        :cause (s10x7 / 祝福-01
            :ARG0 (s10x8 / 上帝)
            :ARG1 (s10x9 / 罪恶)
            :polarity -
            :aspect performance
            :quote (s10q / quote
                :content "祝福罪恶")))
    :temporal (s10d / date-entity
        :year 2021))

# ::snt 11
# sentence level graph:
(s11m / and
    :snt1 (s11a / and
        :op1 (s11i2 / identity-91
            :ARG1 (s11x15 / 祝福
                :place (s11x16 / 教堂
                    :mod (s11x17 / 天主)))
            :ARG2 (s11x / 仪式
                :mod (s11x2 / 礼拜)
                :mod (s11o2 / or
                    :op1 (s11x5 / 祈祷)
                    :op2 (s11x4 / 祈求)))
            :aspect state)
        :op2 (s11x3 / 执行-01
            :ARG0 (s11x8 / 神父)
            :ARG1 s11x15
            :mod (s11x7 / 通常))
        :op3 (s11x6 / 请求-01
            :ARG0 (s11s4 / s11x8)
            :ARG1 (s11x11 / 上帝)
            :ARG2 (s11x10 / 表示-01
                :ARG0 s11x11
                :ARG1 (s11x9 / 仁慈)
                :ARG2 (s11o / or
                    :op1 (s11x13 / 人)
                    :op2 (s11x12 / 人民)
                    :ARG1-of (s11x14 / 祝福-01
                        :ARG0 s11x11)))))
    :snt2 (s11b / but-91
        :ARG1 (s11x26 / 改变-01
            :ARG0 (s11x24 / 教堂
                :mod (s11x25 / 天主))
            :ARG1 (s11x22 / 立场
                :mod (s11x23 / 基本)
                :possessor-of (s11s3 / s11x24))
            :polarity -
            :aspect state)
        :ARG2 (s11x27 / 表明-01
            :ARG0 (s11x28 / 这)
            :ARG1 (s11e / exist-91
                :ARG1 (s11x29 / 立场
                    :topic (s11x19 / 问题
                        :mod (s11x20 / 这个))
                    :possessor-of (s11s / s11x24))
                :ARG2 (s11x30 / 缓和
                    :mod (s11x31 / 一定-的)))
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name
                :op1 "方济各"))
        :ARG1 (s12x4 / 教宗)
        :time (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12x2 / 试图-01
        :ARG0 s12p
        :ARG1 (s12x3 / 吸引-01
            :ARG1 (s12x5 / 群体
                :mod (s12s / 性
                    :mod (s12s2 / 少数))
                :ARG0-of (s12e / 进入-01
                    :ARG1 (s12x6 / 教会)
                    :aspect performance))
            :manner (s12c2 / 改变-01
                :ARG1 (s12d2 / 教义
                    :mod (s12m / 道德)
                    :mod (s12q / 某些))
                :aspect performance)
            :aspect habitual)
        :temporal (s12t / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG2 (s13x / 教导-01
        :ARG0 (s13x7 / 教会)
        :ARG2 (s13c / contrast-91
            :ARG1 (s13i2 / identity-91
                :ARG1 (s13a / and
                    :op1 (s13x5 / 者
                        :mod (s13x6 / 同性恋))
                    :op2 (s13x3 / 吸引
                        :mod (s13x4 / 同性)))
                :ARG2 (s13x2 / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i3 / identity-91
                :ARG1 (s13x8 / 性行为
                    :mod (s13x9 / 同性))
                :ARG2 (s13x10 / 罪)
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :modal ((root :modal author)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (author :full-negative s1x9)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)))

### Differences between run 1 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; and :op2 认为-01 ... (7 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 祝福-01 :ARG1 伴侣; 祝福-01 :ARG2 结合; 结合; 结合 :ARG1 伴侣; 结合 :aspect process; 祝福-01 :mod 可以 ... (11 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and :op1 男; 男 :quant 一; 一 ... (17 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 之间 :op1 男; 男 :quant 1; 之间 :op2 女; 女 :quant 1; identity-91 :mod 只能; identity-91 :aspect state ... (16 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 情况 :mod 某些; 某些; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会 :place 罗马 ... (1 more)
  you have, the gold does not: 具有-01 :ARG0 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01 ... (9 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 情况 :mod 某些; 某些; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91 ... (19 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :mod 情况; 情况 :mod None; None; 祝福-01 :aspect process; 允许-01 :mod 可以; 可以; 允许-01 :aspect state ... (29 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 文件 :unit 份; 份; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person ... (36 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; religious-organization; religious-organization :name name; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 批准-01 :ARG1 文件; 文件 :unit None ... (29 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 人 :quant 所有; 所有; 表示-01 :aspect state; 文件 :mod 该; 该; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 基础 :mod 逐案 ... (4 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :mod None; None; 人 :mod None; None; 欢迎-01 :aspect performance; 人; 人 :mod None; 接纳-01 :aspect performance; 文件 :mod None; None; 指出-01 :ARG1 做出-01 ... (12 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一; 一 ... (7 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 之间 :op1 男; 男 :quant 1; 之间 :op2 女; 女 :quant 1; 视-02 :mod None; None; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; name :op1 "费尔南德斯"; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and ... (26 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; individual-person :mod None; None; individual-person :mod None; None; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 部; 部 ... (13 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 道德; 达到-01 :temporal 事先; 事先; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析 :mod 道德; 道德 ... (7 more)
  you have, the gold does not: 要求-02 :mod None; None; 要求-02 :source 声明; 声明 :mod None; None; 人 :mod None; None; 祝福 :aspect process; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod None; None; and :op2 分析 ... (6 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 婚姻 :mod 同性; 同性; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :mod None; None; 婚姻 :mod None; None; 祝福-01 :aspect state; have-reason-91 :ARG2 祝福-01; 祝福-01 :mod None; 祝福-01 :aspect state; have-reason-91 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 仪式 :mod 礼拜; 礼拜; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; 执行-01 :mod 通常; 通常; and :op3 请求-01 ... (34 more)
  you have, the gold does not: 祝福 :aspect habitual; 仪式 :quant 1; 仪式 :unit None; None; 仪式 :mod None; None; or :op1 None; None; or :op2 None; None; identity-91 :place 天主教堂; 天主教堂; 执行-01 :mod None; None ... (32 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 群体 :mod 性; 性; 性 :mod 少数; 少数; 进入-01 :ARG0 群体; 进入-01; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 吸引-01 :manner 改变-01 ... (9 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 吸引-01 :ARG0 individual-person; 吸引-01 :instrument 改变-01; 改变-01 :ARG0 individual-person; 教义 :mod None; None; 教义 :mod None; None; 改变-01 :aspect process; 群体 :mod None ... (8 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and :op1 者; 者; 者 :mod 同性恋; 同性恋; 吸引 :mod 同性; 同性; contrast-91 :ARG2 identity-91; 性行为 :mod 同性 ... (1 more)
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 and; and :op1 同性恋者; 同性恋者; 吸引 :mod None; None; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引; 教导-01 :mod None; None; but-91 :ARG2 identity-91; 性行为 :mod None; identity-91 :mod None ... (1 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (祝福-01(s1) :overlap 结合(s1)); (document-creation-time :overlap 受到-01(s1)); (受到-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :before 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 具有-01(s3)); (具有-01(s3) :overlap 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (root :modal author); (author :full-affirmative 具有-01(s3)); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (individual-person(s2) :same-entity individual-person(s3)) ... (130 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: and :op1 批准-01; 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :aspect performance; and :op2 认为-01; 认为-01 :ARG0 person; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德; 受到-01 :aspect state ... (5 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 结合-01 :aspect process; 祝福-01 :aspect process; 批准-01 :reason 认为-01; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 伴侣; 受到-01 :ARG1 考究-00; 考究-00; 考究-00 :mod 道德; 受到-01 :mod 应 ... (7 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; and :op1 男; 男 :quant 一; 一 ... (18 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 between; between; between :op1 男; 男 :quant "一"; between :op2 女; 女 :quant "一"; identity-91 :aspect state ... (16 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会 :place 罗马
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教"; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 情况 ... (9 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1 ... (13 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 情况; 祝福-01 :aspect process; 允许-01 :aspect state; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 这; 这 ... (21 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; 批准-02 :ARG1 文件; 文件 :quant 1; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person ... (36 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; 批准-01 :ARG1 文件; 文件 :quant "一"; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化; 变化 :quant "一"; 变化 :topic or ... (25 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 标志 :mod and; 人 :quant 所有; 表示-01 :aspect state; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 标志 :topic and; 人 :mod 所有; 欢迎-01 :aspect state; 人; 人 :mod 所有; 所有; 接纳-01 :aspect performance; 成为-01 :mod 应该; 应该; 决定-01 :mod 必须; 必须 ... (1 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一 ... (7 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 between; between; between :op1 男; 男 :quant "一"; between :op2 女; 女 :quant "一"; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教 ... (12 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; identity-91 :aspect state; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 部; 部 ... (9 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :temporal 事先; 事先; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance; 要求-02 :place 声明; 声明 :mod 这份 ... (1 more)
  you have, the gold does not: 根据-01; 根据-01 :ARG0 要求-02; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect process; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 要求-02 :mod 应该; 应该; 根据-01 :ARG1 声明; 声明 :mod 这 ... (4 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :cause 祝福-01; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; have-reason-91 :ARG2 祝福-01; have-reason-91 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 执行-01 :ARG1 祝福; and :op3 请求-01; 请求-01; 请求-01 :ARG0 s11x8; s11x8; 请求-01 :ARG1 上帝 ... (21 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; identity-91 :ARG1 祝福-01; 祝福-01 :place 天主教堂; 天主教堂; 祝福-01 :aspect habitual; 仪式 :quant "一"; 仪式 :unit 种; 种; 执行-01 :ARG1 祝福-01; 执行-01 :aspect habitual; and :op3 请求-02; 请求-02; 请求-02 :ARG0 神父 ... (19 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 通过-05; 通过-05; 通过-05 :ARG0 individual-person; 通过-05 :ARG1 改变-01; 改变-01 :ARG0 individual-person; 通过-05 :purpose 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体 ... (6 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; and :op2 吸引; contrast-91 :ARG2 identity-91; 罪; 教导-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 人; 人; 人 :mod 同性恋; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引; 教导-01 :mod 例如; 例如; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 考究-00(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-affirmative 考究-00(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (进行-01(s2) :overlap 祝福-01(s2)); (进行-01(s2) :overlap 结合-01(s2)); (进行-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-affirmative 结合-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (document-creation-time :overlap 具有-01(s3)) ... (153 more)

## Practice document 7 (zh-t0015)

The document, one sentence per line: the sentence number, a tab, its words.

1	随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。
2	面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。
3	随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。
4	面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。
5	部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。
6	有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。
7	冬至 广州 温 3.3 °C 至 12 °C 。
8	广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。
9	面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。
10	教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。
11	强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。
12	广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 宜 提供 学生 热饮 以 避寒 ，
13	宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。
14	专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。
15	而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。
16	教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。
17	泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。
18	专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1x / 袭击-01
        :aspect performance
        :ARG0 (s1c / 寒潮
            :mod (s1r / 罕见)
            :ARG1-of (s1b / 带来-01
                :ARG0 (s1d / 当日
                    :mod (s1w / 冬至))
                :aspect performance))
        :ARG1 (s1g / province
            :name (s1n / name :op1 "广东")))
    :op2 (s1y / 至-01
        :aspect performance
        :ARG0 (s1q / 气温
            :possessor (s1ci / city
                :name (s1n2 / name :op1 "广州" :op2 "市")))
        :ARG1 (s1t / temperature-quantity :quant 3.3 :unit (度))
        :manner (s1j / 急骤))
    :op3 (s1z / 打破-01
        :aspect performance
        :ARG0 s1q
        :ARG1 (s1p / 纪录)
        :temporal (s1nn / 近年)))

# ::snt 2
# sentence level graph:
(s2a / 引发-01
    :aspect performance
    :ARG0 (s2f / 强制-01
        :aspect performance
        :ARG0 (s2s / 学校)
        :ARG1 (s2x / 学生
            :ARG0-of (s2r / 返校-01
                :aspect performance
                :ord (ordinal-entity :value 1 :unit (次))
                :place (s2e / 环境
                    :mod (s2h / 严寒))))
        :ARG2 (s2c2 / 穿-01
            :aspect performance
            :ARG0 s2x
            :ARG1 (s2u / 校服)
            :condition (s2t / 下
                :op1 (s2c / 寒潮)))))
    :ARG1 (s2g / 关注
        :mod (s2w / 广泛))
    :topic (s2m / 面对-01
        :aspect state
        :ARG1 s2x))

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :aspect performance
    :ARG0 (s3l / and
        :op1 (s3g / province
            :name (s3n / name :op1 "广东"))
        :op2 (s3gz / city
            :name (s3n2 / name :op1 "广州"))
        :mod (s3deng / 等))
    :ARG1 (s3t / 温
        :ARG1-of (have-degree-91 :ARG2 (s3lo / 低) :ARG3 (s3zu / 最)))
    :temporal (and
        :op1 (s3w / 随着
            :op1 (s3b / 带来-01
                :aspect performance
                :ARG0 (s3sn / 积雪)
                :ARG1 (s3c / 寒潮
                    :mod (s3nan / 南方))))
        :op2 (s3j / 今年)))

# ::snt 4
# sentence level graph:
(s4a / and
    :topic (s4m / 面对-01
        :aspect state
        :ARG1 (s4x / 学生
            :ARG0-of (s4r / 返校-01
                :aspect performance
                :ord (ordinal-entity :value 1 :unit (次))
                :place (s4tq / 天气
                    :mod (s4cold / 寒冷)))))
    :op1 (s4f / 发出-01
        :aspect performance
        :ARG0 (s4d / 部门
            :mod (s4dd / 多地)
            :mod (s4j / 教育))
        :ARG1 (s4t / 提醒))
    :op2 (s4y / 要求-02
        :aspect performance
        :ARG0 s4d
        :ARG1 (s4school / 学校)
        :ARG2 (s4q / 强迫-01
            :polarity -
            :aspect performance
            :ARG0 s4school
            :ARG1 s4x
            :ARG2 (s4c / 穿-01
                :aspect performance
                :ARG0 s4x
                :ARG1 (s4u / 校服))))
    :op3 (s4z / 重视-01
        :aspect state
        :ARG0 s4d
        :ARG1 (s4an / 安全
            :possessor s4x)))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :polarity -
            :aspect performance
            :ARG0 (s5sm / 小学
                :mod (s5bf / 部分))
            :ARG2 (s5d / 穿-01
                :aspect performance
                :ARG1 (s5e / 校服)
                :manner (s5wai / 外)))
        :op2 (s5f / 提供-01
            :aspect performance
            :ARG0 (s5x / 校)
            :ARG1 (s5g2 / 保暖服)))
    :ARG2 (s5g / 投诉-01
        :aspect performance
        :mod (s5ea / 也)
        :ARG0 (s5h / 家长
            :mod (s5zx / 中学生))
        :ARG1 (s5and / and
            :op1 (s5i / 强制-01
                :aspect performance
                :ARG0 (s5ch / 初中)
                :ARG1 (s5ou / 外套)
                :ARG2 (s5j / 穿-01
                    :aspect performance
                    :mod (s5yao / 要)
                    :ARG1 s5e))
            :op2 (s5k / 保暖-00
                :aspect state
                :mod (s5nan / 难)))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 表示-01
        :aspect performance
        :ARG0 (s6x / 学生
            :ARG0-of (s6f / 发-01
                :aspect performance
                :ARG1 (s6v / 视频)))
        :ARG1 (s6y / 要求-01
            :aspect performance
            :ARG0 (s6sc / 学校)
            :ARG1 (s6w / 穿-01
                :aspect performance
                :ARG1 (s6wt / 外套
                    :mod (s6xf / 校服))
                :manner (s6wai2 / 外))))
    :op2 (s6k / 酷似-01
        :aspect state
        :ARG0 (s6ms / 学生
            :mod (s6xu / 许多))
        :ARG1 (s6n / person
            :name (s6nn / name :op1 "轮胎" :op2 "人"))))

# ::snt 7
# sentence level graph:
(s7a / 至-01
    :aspect state
    :temporal (s7d / 冬至)
    :ARG0 (s7t / 温
        :possessor (s7c / city
            :name (s7n / name :op1 "广州")))
    :ARG1 (value-interval
        :op1 (temperature-quantity :quant 3.3 :unit (度))
        :op2 (temperature-quantity :quant 12 :unit (度))))

# ::snt 8
# sentence level graph:
(s8e / 强调-01
    :aspect performance
    :ARG0 (s8c / 教育局
        :mod (s8ci / city
            :name (s8n / name :op1 "广州" :op2 "市")))
    :ARG1 (s8f / 强制-01
        :polarity -
        :aspect performance
        :mod (s8yao / 要)
        :ARG1 (s8x / 学生)
        :ARG2 (s8w / 穿-01
            :aspect performance
            :ARG1 (s8u / 校服)
            :manner (s8tong / 统一)
            :temporal (s8r / 返校-01
                :aspect performance
                :ARG0 s8x))))

# ::snt 9
# sentence level graph:
(s9r / 回应-01
    :aspect performance
    :ARG0 (s9c / 教育局
        :mod (s9ci / city
            :name (s9n / name :op1 "广州" :op2 "市")))
    :topic (s9m / 面对-01
        :aspect state
        :ARG1 (s9q0 / 情况
            :mod (s9this / 此)))
    :ARG2 (s9and / and
        :op1 (s9t / 提醒-01
            :aspect performance
            :mod (s9yi / 已)
            :ARG0 s9c
            :ARG1 (s9xs / 学校)
            :ARG2 (s9z / 重视-01
                :aspect state
                :mod (s9yao2 / 要)
                :ARG0 s9xs
                :ARG1 (s9an / 安全)))
        :op2 (s9i / instead-of-91
            :ARG1 (s9p / 促进-01
                :aspect performance
                :ARG1 (s9d / 做好-00
                    :aspect performance
                    :ARG0 (s9st / 学生)
                    :ARG1 (s9w / 保暖-00
                        :aspect performance
                        :mod (s9fh / 防寒))))
            :ARG2 (s9qq / 强制-01
                :polarity -
                :aspect performance
                :ARG2 (s9y / 要求-01
                    :aspect performance
                    :ARG1 (s9u / 校服))))))

# ::snt 10
# sentence level graph:
(s10i / 指出-01
    :aspect performance
    :ARG0 (s10p / 专家
        :mod (s10jy / 教育))
    :ARG1 (s10and / and
        :op1 (s10d / 下跌-01
            :aspect performance
            :temporal (s10j / 今年)
            :ARG0 (s10qi / 气温
                :possessor (s10dq / 地区
                    :mod (s10nan / 南方)))
            :ARG1 (s10fu / 幅度
                :ARG1-of (s10zg / 壮观-00)))
        :op2 (s10c / 感冒-01
            :aspect state
            :ARG0 (s10bx / 返校生
                :mod (s10pi / 首批))
            :mod (s10yi2 / 易))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / 影响-01
        :aspect state
        :mod (s11huo / 或)
        :ARG0 (s11f / 强制-01
            :aspect performance
            :ARG1 (s11x / 校服))
        :ARG1 (s11an / 安全))
    :op2 (s11g / 指引-01
        :aspect performance
        :ARG0 (s11j / 部门
            :mod (s11jy / 教育))
        :ARG1 (s11xs / 学校)
        :ARG2 (s11zs / 至上-00
            :ARG1 (s11sm / 生命)))
    :op3 (s11e / 体验-01
        :aspect performance
        :mod (s11zhu / 着重)
        :ARG0 (s11xx / 学生)
        :ARG1 (s11an2 / 安全)))

# ::snt 12
# sentence level graph:
(s12b / 表示-01
    :aspect performance
    :temporal (s12day / date-entity :day 22)
    :ARG0 (s12cty / 教育局
        :mod (s12ci / city
            :name (s12n / name :op1 "广州")))
    :ARG1 (s12and / and
        :op1 (s12i / instead-of-91
            :ARG1 (s12t1 / 提醒-01
                :aspect performance
                :mod (s12ying / 应)
                :ARG0 s12cty
                :ARG1 (s12xs / 学校
                    :mod (s12ge / 各))
                :temporal (s12sh / 时
                    :op1 (s12n2 / 通知-01
                        :aspect performance
                        :ARG1 (s12fr / 返校-01
                            :aspect performance)))
                :ARG2 (s12ss / 注意-01
                    :aspect performance
                    :ARG0 (s12xs2 / 学生)
                    :ARG1 (s12bw / 保暖-00
                        :aspect performance)))
            :ARG2 (s12qq / 强制-01
                :polarity -
                :aspect performance
                :ARG2 (s12w / 穿-01
                    :aspect performance
                    :ARG1 (s12u / 校服)
                    :mod (s12bx / 必须))))
        :op2 (s12p / 提供-01
            :aspect performance
            :mod (s12ye / 也)
            :mod (s12yi3 / 宜)
            :ARG0 s12cty
            :ARG1 (s12rd / 热饮)
            :ARG2 (s12xs3 / 学生)
            :purpose (s12a / 避寒-00
                :aspect performance))))

# ::snt 13
# sentence level graph:
(s13h / 呼吁-01
    :aspect performance
    :ARG0 (s13x / 学校
        :mod (s13ni / 宁波)
        :quant (多)
        :unit (所))
    :mod (s13tong / 同样)
    :ARG1 (s13w / 穿-01
        :polarity -
        :aspect performance
        :mod (s13ke / 可以)
        :ARG0 (s13s / 学生)
        :ARG1 (s13u / 校服)
        :temporal (and
            :op1 (s13jq / 近期)
            :op2 (s13sx / 上下课-00
                :aspect performance
                :ARG0 s13s))))

# ::snt 14
# sentence level graph:
(s14i / 指出-01
    :aspect performance
    :ARG0 (s14p / 专家)
    :ARG1 (s14and / and
        :op1 (s14d / 降温-01
            :aspect performance
            :temporal (s14j / 今年)
            :ARG0 (s14dq / 地区
                :mod (s14nan / 南方))
            :ARG1 (s14sp / 速度
                :ARG1-of (s14yc / 异常-00)))
        :op2 (s14c / 感冒-01
            :aspect state
            :mod (s14rong / 容易)
            :ARG0 (s14x / 学生
                :ord (ordinal-entity :value 1 :unit (批))
                :ARG0-of (s14e / 体验-01
                    :aspect performance
                    :ARG1 (s14hd / 寒冬))))))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / 习惯-01
        :aspect state
        :temporal (s15pg / 过去)
        :ARG0 (s15z / 中学
            :mod (s15bf / 部分))
        :ARG1 (s15q / 强制-01
            :aspect performance
            :ARG0 s15z
            :ARG1 (s15xiao / 校服)))
    :op2 (s15l / 令-01
        :aspect performance
        :mod (s15huo / 或)
        :ARG0 s15q
        :ARG1 (s15x / 学生)
        :ARG2 (s15b / 保暖-00
            :aspect state
            :place (s15tq / 天气
                :mod (s15yan / 严寒)))))

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :aspect performance
    :ARG0 (s16d / 部门
        :mod (s16j / 教育))
    :ARG1 (s16x / 学校)
    :condition (s16xia / 下
        :op1 (s16ap / 安排-01
            :aspect performance
            :ARG0 s16x))
    :ARG2 (s16i / identity-91
        :aspect state
        :mod (s16yi / 应)
        :ARG1 (s16an / 安全
            :possessor (s16xs / 学生))
        :ARG2 (s16ren / 任务
            :mod (s16sh / 首要))))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17d / 下达-01
        :aspect performance
        :mod (s17ye / 也)
        :ARG0 (s17e / 教育局
            :mod (s17ci / city
                :name (s17n / name :op1 "泉州")))
        :ARG1 (s17tz / 通知))
    :op2 (s17f / 禁止-01
        :aspect performance
        :ARG1 (s17q / 强迫-01
            :aspect performance
            :ARG0 (s17xf / 校方)
            :ARG1 (s17s / 学生)
            :ARG2 (s17c / 穿-01
                :aspect performance
                :ARG1 (s17u / 校服))))
    :op3 (s17b / 保障-01
        :aspect performance
        :ARG0 (s17th / 这)
        :ARG1 (s17m / 做足-00
            :aspect performance
            :ARG0 s17s
            :ARG1 (s17fh / 防护)
            :mod (s17ji / 及时))
        :mod (s17jiang / 将)
        :condition (s17xc / 下
            :op1 (s17qq / 情况
                :ARG1-of (s17jj / 经历-01
                    :aspect performance
                    :polarity -
                    :mod (s17jiu / 久)
                    :ARG0 s17s
                    :ARG1 (s17cw / 寒潮))))))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :aspect performance
    :ARG0 (s18e / 专家)
    :ARG1 (s18h / 有利于-01
        :aspect state
        :mod (s18jun / 均)
        :ARG0 (s18ar / and
            :op1 (s18d / 延后-01
                :aspect performance
                :ARG0 (s18x / 学校)
                :ARG1 (s18rd / 日期
                    :mod (s18fan / 返校))
                :mod (s18sd / 适度))
            :op2 (s18r / 安排-01
                :aspect performance
                :ARG0 s18x
                :ARG1 (s18rt / 返校-01
                    :aspect performance
                    :mod (s18pi / 分批))))
        :ARG1 (s18j / 适应-01
            :aspect performance
            :ARG0 (s18xs / 学生))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (document-creation-time :before s1d)
        (document-creation-time :overlap s1nn)
        (s1x :before s1b)
        (s1x :overlap s1y)
        (s1x :overlap s1z)
        (document-creation-time :before s2a)
        (s2a :overlap s2f)
        (s2a :overlap s2m)
        (s2a :overlap s2r)
        (s2f :overlap s2c2)
        (document-creation-time :overlap s3j)
        (document-creation-time :before s3a)
        (s3a :before s3b)
        (document-creation-time :before s4f)
        (s4f :overlap s4m)
        (s4f :overlap s4r)
        (s4f :overlap s4y)
        (s4f :overlap s4z)
        (s4y :overlap s4q)
        (s4q :overlap s4c)
        (document-creation-time :overlap s5c)
        (s5c :overlap s5d)
        (s5c :overlap s5f)
        (document-creation-time :before s5g)
        (s5g :overlap s5i)
        (s5i :overlap s5j)
        (s5g :overlap s5k)
        (document-creation-time :before s6f)
        (s6f :overlap s6b)
        (s6b :overlap s6y)
        (s6y :overlap s6w)
        (document-creation-time :overlap s6k)
        (document-creation-time :before s7d)
        (s7d :overlap s7a)
        (document-creation-time :before s8e)
        (s8e :overlap s8f)
        (s8f :overlap s8w)
        (s8w :overlap s8r)
        (document-creation-time :before s9r)
        (s9r :overlap s9m)
        (s9r :overlap s9t)
        (s9t :overlap s9z)
        (s9r :overlap s9p)
        (s9r :overlap s9qq)
        (s9p :overlap s9d)
        (document-creation-time :before s10i)
        (document-creation-time :overlap s10j)
        (s10i :overlap s10d)
        (s10i :overlap s10c)
        (document-creation-time :overlap s11g)
        (s11g :overlap s11i)
        (s11g :overlap s11e)
        (s11i :overlap s11f)
        (document-creation-time :before s12day)
        (document-creation-time :before s12b)
        (s12b :overlap s12t1)
        (s12t1 :overlap s12n2)
        (s12n2 :overlap s12fr)
        (s12t1 :overlap s12ss)
        (s12b :overlap s12qq)
        (s12qq :overlap s12w)
        (s12b :overlap s12p)
        (s12p :overlap s12a)
        (document-creation-time :before s13h)
        (document-creation-time :overlap s13jq)
        (s13h :overlap s13w)
        (s13w :overlap s13sx)
        (document-creation-time :before s14i)
        (document-creation-time :overlap s14j)
        (s14i :overlap s14d)
        (s14i :overlap s14e)
        (s14e :overlap s14c)
        (document-creation-time :before s15pg)
        (s15pg :overlap s15h)
        (s15h :overlap s15q)
        (s15h :overlap s15l)
        (s15l :overlap s15b)
        (document-creation-time :overlap s16a)
        (s16a :overlap s16ap)
        (s16a :overlap s16i)
        (document-creation-time :before s17d)
        (s17d :overlap s17f)
        (s17f :overlap s17q)
        (s17d :overlap s17b)
        (s17b :overlap s17m)
        (s17b :overlap s17jj)
        (document-creation-time :overlap s18a)
        (s18a :overlap s18h)
        (s18h :overlap s18d)
        (s18h :overlap s18r)
        (s18h :overlap s18j))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1b)
        (author :full-affirmative s1y)
        (author :full-affirmative s1z)
        (author :full-affirmative s2a)
        (author :full-affirmative s2f)
        (author :full-affirmative s2c2)
        (author :full-affirmative s2m)
        (author :full-affirmative s2r)
        (author :full-affirmative s3a)
        (author :full-affirmative s3b)
        (author :full-affirmative s4f)
        (author :full-affirmative s4y)
        (author :full-affirmative s4z)
        (author :full-affirmative s4m)
        (author :full-affirmative s4r)
        (author :full-affirmative s4c)
        (author :full-negative s4q)
        (author :full-negative s5c)
        (author :full-affirmative s5d)
        (author :full-affirmative s5f)
        (author :full-affirmative s5g)
        (author :full-affirmative s5i)
        (author :full-affirmative s5j)
        (author :partial-negative s5k)
        (author :full-affirmative s6f)
        (author :full-affirmative s6b)
        (author :full-affirmative s6y)
        (author :full-affirmative s6w)
        (author :full-affirmative s6k)
        (author :full-affirmative s7a)
        (author :full-affirmative s8e)
        (author :full-negative s8f)
        (author :full-affirmative s8w)
        (author :full-affirmative s8r)
        (author :full-affirmative s9r)
        (author :full-affirmative s9m)
        (author :full-affirmative s9t)
        (author :full-affirmative s9z)
        (author :full-affirmative s9p)
        (author :full-affirmative s9d)
        (author :full-affirmative s9w)
        (author :full-negative s9qq)
        (author :full-affirmative s9y)
        (author :full-affirmative s10i)
        (author :full-affirmative s10d)
        (author :full-affirmative s10c)
        (author :neutral-affirmative s11i)
        (author :full-affirmative s11f)
        (author :full-affirmative s11g)
        (author :full-affirmative s11e)
        (author :full-affirmative s11zs)
        (author :full-affirmative s12b)
        (author :full-affirmative s12t1)
        (author :full-affirmative s12n2)
        (author :full-affirmative s12fr)
        (author :full-affirmative s12ss)
        (author :full-affirmative s12bw)
        (author :full-negative s12qq)
        (author :full-affirmative s12w)
        (author :full-affirmative s12p)
        (author :full-affirmative s12a)
        (author :full-affirmative s13h)
        (author :full-negative s13w)
        (author :full-affirmative s13sx)
        (author :full-affirmative s14i)
        (author :full-affirmative s14d)
        (author :full-affirmative s14e)
        (author :full-affirmative s14c)
        (author :full-affirmative s15h)
        (author :full-affirmative s15q)
        (author :full-affirmative s15l)
        (author :partial-negative s15b)
        (author :full-affirmative s16a)
        (author :full-affirmative s16ap)
        (author :full-affirmative s16i)
        (author :full-affirmative s17d)
        (author :full-affirmative s17f)
        (author :partial-negative s17q)
        (author :full-affirmative s17c)
        (author :full-affirmative s17b)
        (author :full-affirmative s17m)
        (author :full-negative s17jj)
        (author :full-affirmative s18a)
        (author :full-affirmative s18h)
        (author :full-affirmative s18d)
        (author :full-affirmative s18r)
        (author :full-affirmative s18rt)
        (author :full-affirmative s18j))
    :coref ((s1g :same-entity s3g)
        (s1ci :same-entity s3gz)
        (s3gz :same-entity s7c)
        (s7c :same-entity s8ci)
        (s8ci :same-entity s9ci)
        (s8c :same-entity s9c)
        (s9c :same-entity s12cty)
        (s1c :same-entity s2c)
        (s2c :same-entity s17cw)
        (s2x :same-entity s4x)
        (s2s :same-entity s4school)
        (s4d :same-entity s11j)
        (s11j :same-entity s16d)
        (s2u :same-entity s4u)
        (s4u :same-entity s5e)
        (s5e :same-entity s8u)
        (s8u :same-entity s9u)
        (s9u :same-entity s12u)
        (s12u :same-entity s13u)
        (s13u :same-entity s17u)
        (s10p :same-entity s14p)
        (s14p :same-entity s18e)
        (s10dq :same-entity s14dq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(and :op1 (s1a / 袭击-01 :aspect performance
    :ARG0 (s1b / 寒潮 :mod (s1c / 罕见) :ARG1-of (s1d / 带来-01 :aspect performance :temporal (s1e / 当日 :op1 (s1f / 冬至))))
    :ARG1 (s1g / province :name (s1n / name :op1 "广东")))
  :op2 (s1h / 降-01 :aspect performance
    :ARG1 (s1i / 气温 :possessor (s1j / 市 :mod (s1k / city :name (s1n2 / name :op1 "广州"))))
    :ARG4 (s1l / temperature-quantity :quant 3.3 :unit (s1m / 度))
    :manner (s1o / 急骤))
  :op3 (s1p / 打破-01 :aspect performance :ARG0 s1i :ARG1 (s1q / 纪录 :mod (s1r / 近年))))

# ::snt 2
# sentence level graph:
(and :op1 (s2a / 面对-01 :aspect performance
    :ARG1 (s2b / 学生 :ARG0-of (s2c / 返校-01 :aspect performance :place (s2d / 环境 :mod (s2e / 严寒)) :ord (s2f / ordinal-entity :value 1 :unit (s2g / 次)))))
  :op2 (s2h / 引发-01 :aspect performance
    :ARG0 (s2i / 有-03 :aspect state :ARG1 (s2j / 学校 :ARG0-of (s2k / 强制-01 :aspect performance :ARG1 (s2l / 学生) :ARG2 (s2m / 穿-01 :aspect performance :ARG0 s2l :ARG1 (s2n / 校服) :temporal (s2o / 下 :op1 (s2p / 寒潮)))))
    :ARG1 (s2q / 关注 :mod (s2r / 广泛))))

# ::snt 3
# sentence level graph:
(s3a / 迎来-01 :aspect performance
    :ARG0 (s3b / 地 :mod (s3c / and :op1 (s3d / province :name (s3e / name :op1 "广东")) :op2 (s3f / city :name (s3g / name :op1 "广州")) :op3 (s3h / 等)))
    :ARG1 (s3i / 温 :ARG1-of (s3j / have-degree-91 :ARG2 (s3k / 低) :ARG3 (s3l / 最)))
    :temporal (s3m / 今年)
    :cause (s3n / 带来-01 :aspect performance :ARG0 (s3o / 积雪) :ARG1 (s3p / 寒潮 :mod (s3q / 南方))))

# ::snt 4
# sentence level graph:
(and :op1 (s4a / 面对-01 :aspect performance
    :ARG1 (s4b / 学生 :ARG0-of (s4c / 返校-01 :aspect performance :place (s4d / 天气 :mod (s4e / 寒冷)) :ord (s4f / ordinal-entity :value 1 :unit (s4g / 次)))))
  :op2 (s4h / 发出-01 :aspect performance
    :ARG0 (s4i / 部门 :mod (s4j / 教育) :mod (s4k / 地 :quant (s4l / 多)))
    :ARG1 (s4m / 提醒))
  :op3 (s4n / 要求-02 :aspect performance :ARG0 s4i :ARG1 (s4o / 学校)
    :ARG2 (s4p / 强迫-01 :aspect performance :polarity - :ARG0 s4o :ARG1 (s4q / 学生)
      :ARG2 (s4r / 穿-01 :aspect performance :ARG0 s4q :ARG1 (s4s / 校服))))
  :op4 (s4t / 重视-01 :aspect state :ARG0 s4i :ARG1 (s4u / 安全 :possessor s4q)))

# ::snt 5
# sentence level graph:
(and :op1 (s5a / 强制-01 :aspect performance :polarity - :ARG0 (s5b / 小学 :quant (s5c / 部分))
    :ARG2 (s5d / 穿-01 :aspect habitual :ARG1 (s5e / 校服) :manner (s5f / 外)))
  :op2 (s5g / but-91
    :ARG1 (s5h / 有-03 :aspect state :ARG1 (s5i / 校 :ARG0-of (s5j / 提供-01 :aspect state :ARG1 (s5k / 保暖服))))
    :ARG2 (s5l / 有-03 :aspect state :mod (s5m / 也) :ARG1 (s5n / 家长 :mod (s5o / 中学生) :ARG0-of (s5p / 投诉-01 :aspect performance))))
  :op3 (s5q / 强制-01 :aspect performance :ARG0 (s5r / 初中) :ARG1 (s5s / 外套)
    :ARG2 (s5t / 穿-01 :aspect habitual :mod (s5u / 要) :ARG1 (s5v / 校服)))
  :op4 (s5w / 保暖-01 :aspect state :mod (s5x / 难)))

# ::snt 6
# sentence level graph:
(and :op1 (s6a / 有-03 :aspect state
    :ARG1 (s6b / 学生 :ARG0-of (s6c / 表示-01 :aspect performance
      :medium (s6d / 视频 :ARG1-of (s6e / 发-01 :aspect performance :ARG0 s6b))
      :ARG1 (s6f / 要求-01 :aspect performance :ARG0 (s6g / 学校)
        :ARG1 (s6h / 穿-01 :aspect habitual :ARG1 (s6i / 外套 :mod (s6j / 校服)) :manner (s6k / 外)))))
  :op2 (s6l / 酷似-01 :aspect state :ARG0 (s6m / 学生 :quant (s6n / 许多)) :ARG1 (s6o / 人 :mod (s6p / 轮胎))))

# ::snt 7
# sentence level graph:
(s7a / 温 :temporal (s7b / 冬至) :mod (s7c / 广州)
    :quant (s7d / range :op1 (s7e / temperature-quantity :quant 3.3 :unit (s7f / °C)) :op2 (s7g / temperature-quantity :quant 12 :unit (s7h / °C))))

# ::snt 8
# sentence level graph:
(s8a / 强调-01 :aspect performance
    :ARG0 (s8b / 教育局 :mod (s8c / 市 :mod (s8d / city :name (s8e / name :op1 "广州"))))
    :ARG1 (s8f / 要求-02 :aspect performance :polarity - :ARG0 s8b :ARG1 (s8g / 学生)
      :ARG2 (s8h / 穿-01 :aspect performance :ARG0 s8g :ARG1 (s8i / 校服) :manner (s8j / 统一)
        :temporal (s8k / 返校-01 :aspect performance :ARG0 s8g))
      :manner (s8l / 强制)))

# ::snt 9
# sentence level graph:
(and :op1 (s9a / 面对-01 :aspect performance :ARG1 (s9b / 情况 :mod (s9c / 此)))
  :op2 (s9d / 回应-01 :aspect performance
    :ARG0 (s9e / 教育局 :mod (s9f / 市 :mod (s9g / city :name (s9h / name :op1 "广州"))))
    :ARG1 (s9i / and
      :op1 (s9j / 提醒-01 :aspect performance :mod (s9k / 已) :ARG0 s9e :ARG1 (s9l / 学校)
        :ARG2 (s9m / 重视-01 :aspect state :mod (s9n / 要) :ARG0 s9l :ARG1 (s9o / 安全)))
      :op2 (s9p / and-but
        :op1 (s9q / 要求-01 :aspect performance :polarity - :ARG0 s9e :ARG1 (s9r / 校服))
        :op2 (s9s / 促进-01 :aspect performance :ARG0 s9e
          :ARG1 (s9t / 做好-01 :aspect performance :ARG0 (s9u / 学生)
            :ARG1 (s9v / 保暖-01 :aspect state :ARG0 s9u :mod (s9w / 防寒)))))))

# ::snt 10
# sentence level graph:
(s10a / 指出-01 :aspect performance :ARG0 (s10b / 专家 :mod (s10c / 教育))
    :ARG1 (and :op1 (s10d / 下跌-01 :aspect performance
        :ARG0 (s10e / 气温 :possessor (s10f / 地区 :mod (s10g / 南方)))
        :ARG1 (s10h / 幅度 :mod (s10i / 壮观))
        :temporal (s10j / 今年))
      :op2 (s10k / 感冒-01 :aspect state :ARG0 (s10l / 返校生 :mod (s10m / 首批)) :mod (s10n / 易))))

# ::snt 11
# sentence level graph:
(and :op1 (s11a / 影响-01 :aspect state :mod (s11b / 或)
    :ARG0 (s11c / 强制-01 :aspect performance :ARG1 (s11d / 学生) :ARG2 (s11e / 穿-01 :aspect performance :ARG1 (s11f / 校服)))
    :ARG1 (s11g / 安全))
  :op2 (s11h / 指引-01 :aspect performance :ARG0 (s11i / 部门 :mod (s11j / 教育)) :ARG1 (s11k / 学校)
    :ARG2 (s11l / 着重-01 :aspect performance :ARG0 s11i
      :ARG1 (s11m / 体验-01 :aspect performance :ARG0 (s11n / 学生) :ARG1 (s11o / 安全)))
    :purpose (s11p / 至上-01 :aspect state :ARG1 (s11q / 生命))))

# ::snt 12
# sentence level graph:
(s12a / 表示-01 :aspect performance
    :ARG0 (s12b / 教育局 :mod (s12c / city :name (s12d / name :op1 "广州")))
    :temporal (s12e / date-entity :day 22)
    :ARG1 (s12f / and
      :op1 (s12g / and-but
        :op1 (s12h / 提醒-01 :aspect performance :ARG0 s12b :ARG1 (s12i / 学校 :mod (s12j / 各))
          :temporal (s12k / 时 :op1 (s12l / 通知-01 :aspect performance :ARG1 (s12m / 返校-01 :aspect performance)))
          :ARG2 (s12n / 提醒-01 :aspect performance :mod (s12o / 应) :ARG1 (s12p / 学生)
            :ARG2 (s12q / 注意-01 :aspect performance :ARG0 s12p :ARG1 (s12r / 保暖-01 :aspect state :ARG0 s12p))))
        :op2 (s12s / 要求-01 :aspect performance :polarity - :ARG0 s12b
          :ARG1 (s12t / 穿-01 :aspect performance :ARG0 s12p :ARG1 (s12u / 校服) :mod (s12v / 必须))))
      :op2 (s12w / 提供-01 :aspect performance :mod (s12x / 也) :mod (s12y / 宜) :ARG0 s12b
        :ARG1 (s12z / 热饮) :ARG2 s12p
        :purpose (s12aa / 避寒-01 :aspect performance :ARG0 s12p))))

# ::snt 13
# sentence level graph:
(s13a / 呼吁-01 :aspect performance
    :ARG0 (s13b / 学校 :quant (s13c / 多) :unit (所) :mod (s13d / city :name (s13e / name :op1 "宁波")))
    :mod (s13f / 同样)
    :ARG2 (s13g / 穿-01 :aspect performance :polarity - :mod (s13h / 可以) :ARG0 (s13i / 学生) :ARG1 (s13j / 校服)
      :temporal (s13k / 近期)
      :manner (s13l / and :op1 (s13m / 上-01 :aspect habitual :ARG1 (s13n / 课)) :op2 (s13o / 下-01 :aspect habitual :ARG1 s13n))))

# ::snt 14
# sentence level graph:
(s14a / 指出-01 :aspect performance :ARG0 (s14b / 专家)
    :ARG1 (and :op1 (s14c / 异常-01 :aspect state
        :ARG1 (s14d / 速度 :ARG1-of (s14e / 降温-01 :aspect performance
          :ARG1 (s14f / 地区 :mod (s14g / 南方))
          :temporal (s14h / 今年))))
      :op2 (s14i / 感冒-01 :aspect state
        :ARG0 (s14j / 学生 :mod (s14k / 批 :ord (s14l / ordinal-entity :value 1))
          :ARG0-of (s14m / 体验-01 :aspect performance :ARG1 (s14n / 寒冬)))
        :mod (s14o / 容易))))

# ::snt 15
# sentence level graph:
(s15a / 令-01 :aspect performance :mod (s15b / 而) :mod (s15c / 或)
    :ARG0 (s15d / 习惯-01 :aspect state :ARG0 (s15e / 中学 :quant (s15f / 部分))
      :temporal (s15g / 过去)
      :ARG1 (s15h / 强制-01 :aspect performance :ARG1 (s15i / 学生)
        :ARG2 (s15j / 穿-01 :aspect performance :ARG1 (s15k / 校服))))
    :ARG1 (s15l / 学生)
    :ARG2 (s15m / 保暖-01 :aspect state :mod (s15n / 难) :place (s15o / 天气 :mod (s15p / 严寒))))

# ::snt 16
# sentence level graph:
(s16a / 提醒-01 :aspect performance :ARG0 (s16b / 部门 :mod (s16c / 教育)) :ARG1 (s16d / 学校)
    :ARG2 (s16e / identity-91 :aspect state :mod (s16f / 应)
      :ARG1 (s16g / 安全 :possessor (s16h / 学生))
      :ARG2 (s16i / 任务 :mod (s16j / 首要))
      :manner (s16k / 安排)))

# ::snt 17
# sentence level graph:
(and :op1 (s17a / 下达-01 :aspect performance :mod (s17b / 也)
    :ARG0 (s17c / 教育局 :mod (s17d / city :name (s17e / name :op1 "泉州")))
    :ARG1 (s17f / 通知))
  :op2 (s17g / 禁止-01 :aspect performance :ARG0 s17c
    :ARG1 (s17i / 强迫-01 :aspect performance :ARG0 (s17j / 校方) :ARG1 (s17k / 学生)
      :ARG2 (s17l / 穿-01 :aspect performance :ARG0 s17k :ARG1 (s17m / 校服))))
  :op3 (s17n / 保障-01 :aspect performance :mod (s17o / 将)
    :ARG0 (s17p / 这 :refer-person 3rd :refer-number singular)
    :ARG1 s17k
    :temporal (s17q / 下 :op1 (s17r / 情况 :ARG1-of (s17s / 经历-01 :aspect performance :ARG0 s17k
      :ARG1 (s17t / 寒潮) :mod (s17u / 久未)))))
  :op4 (s17v / 做-01 :aspect performance :mod (s17w / 及时) :ARG0 s17k
    :ARG1 (s17x / 防护 :mod (s17y / 足))))

# ::snt 18
# sentence level graph:
(s18a / 建议-01 :aspect performance :ARG0 (s18b / 专家)
    :ARG1 (s18c / 有利-01 :aspect state :mod (s18d / 均)
      :ARG0 (s18e / and
        :op1 (s18f / 延后-01 :aspect performance :mod (s18g / 适度) :ARG0 (s18h / 学校)
          :ARG1 (s18i / 日期 :mod (s18j / 返校)))
        :op2 (s18k / 安排-01 :aspect performance :mod (s18l / 或) :ARG0 s18h
          :ARG1 (s18m / 返校-01 :aspect performance :manner (s18n / 分批))))
      :ARG1 (s18o / 适应-01 :aspect performance :ARG0 (s18p / 学生))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
        (document-creation-time :before s1e)
        (s1e :overlap s1d)
        (s1a :overlap s1h)
        (s1a :overlap s1p)
        (document-creation-time :before s2a)
        (s2a :overlap s2c)
        (document-creation-time :before s2h)
        (document-creation-time :overlap s2i)
        (s2h :overlap s2k)
        (document-creation-time :overlap s2o)
        (s2o :overlap s2m)
        (document-creation-time :overlap s3m)
        (s3m :overlap s3a)
        (s3a :before s3n)
        (document-creation-time :before s4a)
        (s4a :overlap s4c)
        (document-creation-time :before s4h)
        (s4h :overlap s4n)
        (s4n :overlap s4p)
        (s4p :overlap s4r)
        (document-creation-time :overlap s4t)
        (document-creation-time :overlap s5a)
        (s5a :overlap s5d)
        (document-creation-time :overlap s5h)
        (s5h :overlap s5i)
        (document-creation-time :overlap s5l)
        (document-creation-time :before s5p)
        (document-creation-time :overlap s5q)
        (s5q :overlap s5t)
        (s5q :overlap s5w)
        (document-creation-time :overlap s6a)
        (document-creation-time :before s6c)
        (s6c :overlap s6e)
        (s6c :overlap s6f)
        (s6f :overlap s6h)
        (document-creation-time :overlap s6l)
        (document-creation-time :overlap s7b)
        (document-creation-time :before s8a)
        (s8a :overlap s8f)
        (s8f :overlap s8h)
        (s8h :overlap s8k)
        (document-creation-time :before s9a)
        (document-creation-time :before s9d)
        (s9d :overlap s9j)
        (s9j :overlap s9m)
        (s9d :overlap s9q)
        (s9q :overlap s9s)
        (s9s :overlap s9t)
        (s9t :overlap s9v)
        (document-creation-time :before s10a)
        (document-creation-time :overlap s10j)
        (s10j :overlap s10d)
        (document-creation-time :overlap s10k)
        (document-creation-time :overlap s11a)
        (document-creation-time :overlap s11c)
        (s11c :overlap s11e)
        (document-creation-time :overlap s11h)
        (s11h :overlap s11l)
        (s11l :overlap s11m)
        (document-creation-time :overlap s11p)
        (document-creation-time :before s12e)
        (s12e :overlap s12a)
        (s12a :overlap s12h)
        (s12h :overlap s12k)
        (s12k :overlap s12l)
        (s12l :overlap s12m)
        (s12h :overlap s12n)
        (s12h :overlap s12q)
        (s12q :overlap s12r)
        (s12h :overlap s12s)
        (s12s :overlap s12t)
        (s12e :overlap s12w)
        (s12w :overlap s12aa)
        (document-creation-time :before s13a)
        (s13a :overlap s13k)
        (s13k :overlap s13g)
        (s13g :overlap s13m)
        (s13m :overlap s13o)
        (document-creation-time :before s14a)
        (document-creation-time :overlap s14h)
        (s14h :overlap s14e)
        (s14e :overlap s14c)
        (document-creation-time :overlap s14i)
        (s14i :overlap s14m)
        (document-creation-time :before s15g)
        (s15g :overlap s15d)
        (s15d :overlap s15h)
        (s15h :overlap s15j)
        (document-creation-time :before s15a)
        (s15a :overlap s15m)
        (document-creation-time :overlap s16a)
        (s16a :overlap s16e)
        (document-creation-time :before s17a)
        (s17a :overlap s17g)
        (s17g :overlap s17i)
        (s17i :overlap s17l)
        (document-creation-time :after s17n)
        (s17n :overlap s17q)
        (s17q :overlap s17s)
        (s17n :overlap s17v)
        (document-creation-time :before s18a)
        (s18a :overlap s18c)
        (s18a :overlap s18f)
        (s18f :overlap s18k)
        (s18k :overlap s18m)
        (s18c :overlap s18o))
    :modal ((root :modal author)
        (author :full-affirmative s1a) (author :full-affirmative s1d) (author :full-affirmative s1h) (author :full-affirmative s1p)
        (author :full-affirmative s2a) (author :full-affirmative s2c) (author :full-affirmative s2h) (author :full-affirmative s2i) (author :full-affirmative s2k) (author :full-affirmative s2m)
        (author :full-affirmative s3a) (author :full-affirmative s3n)
        (author :full-affirmative s4a) (author :full-affirmative s4c) (author :full-affirmative s4h) (author :full-affirmative s4n) (author :full-negative s4p) (author :full-affirmative s4r) (author :full-affirmative s4t)
        (author :full-negative s5a) (author :full-affirmative s5d) (author :full-affirmative s5h) (author :full-affirmative s5i) (author :full-affirmative s5l) (author :full-affirmative s5p) (author :full-affirmative s5q) (author :full-affirmative s5t) (author :partial-negative s5w)
        (author :full-affirmative s6a) (author :full-affirmative s6c) (author :full-affirmative s6e) (author :full-affirmative s6f) (author :full-affirmative s6h) (author :full-affirmative s6l)
        (author :full-affirmative s8a) (author :full-negative s8f) (author :full-affirmative s8h) (author :full-affirmative s8k)
        (author :full-affirmative s9a) (author :full-affirmative s9d) (author :full-affirmative s9j) (author :full-affirmative s9m) (author :full-negative s9q) (author :full-affirmative s9s) (author :full-affirmative s9t) (author :full-affirmative s9v)
        (author :full-affirmative s10a) (author :full-affirmative s10d) (author :full-affirmative s10k)
        (author :neutral-affirmative s11a) (author :full-affirmative s11c) (author :full-affirmative s11e) (author :full-affirmative s11h) (author :full-affirmative s11l) (author :full-affirmative s11m) (author :full-affirmative s11p)
        (author :full-affirmative s12a) (author :full-affirmative s12h) (author :full-affirmative s12l) (author :full-affirmative s12m) (author :full-affirmative s12n) (author :full-affirmative s12q) (author :full-affirmative s12r) (author :full-negative s12s) (author :full-affirmative s12t) (author :full-affirmative s12w) (author :full-affirmative s12aa)
        (author :full-affirmative s13a) (author :full-negative s13g) (author :full-affirmative s13m) (author :full-affirmative s13o)
        (author :full-affirmative s14a) (author :full-affirmative s14c) (author :full-affirmative s14e) (author :full-affirmative s14i) (author :full-affirmative s14m)
        (author :full-affirmative s15a) (author :full-affirmative s15d) (author :full-affirmative s15h) (author :full-affirmative s15j) (author :partial-negative s15m)
        (author :full-affirmative s16a) (author :full-affirmative s16e)
        (author :full-affirmative s17a) (author :full-affirmative s17g) (author :partial-negative s17i) (author :full-affirmative s17l) (author :full-affirmative s17n) (author :full-affirmative s17s) (author :full-affirmative s17v)
        (author :full-affirmative s18a) (author :full-affirmative s18c) (author :full-affirmative s18f) (author :full-affirmative s18k) (author :full-affirmative s18m) (author :full-affirmative s18o))
    :coref ((s1g :same-entity s3e)
        (s1k :same-entity s3g)
        (s3g :same-entity s8e)
        (s8e :same-entity s9h)
        (s9h :same-entity s12d)
        (s1f :same-entity s7b)
        (s8b :same-entity s9e)
        (s9e :same-entity s12b)
        (s4i :same-entity s11i)
        (s11i :same-entity s16b)
        (s10f :same-entity s14f)
        (s2n :same-entity s4s)
        (s4s :same-entity s5e)
        (s5e :same-entity s5v)
        (s5v :same-entity s6i)
        (s6i :same-entity s8i)
        (s8i :same-entity s9r)
        (s9r :same-entity s11f)
        (s11f :same-entity s12u)
        (s12u :same-entity s13j)
        (s13j :same-entity s15k)
        (s15k :same-entity s17m)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 急骤-01
    :ARG1 (s1x3 / 气温
        :ARG1-of (s1x4 / 至-02
            :ARG2 (s1x5 / 度
                :quant 3.3
                :cause-of (s1x6 / 打破-01
                    :ARG1 (s1x7 / 纪录
                        :mod (s1x8 / 近年))
                    :aspect performance))
            :aspect state)
        :place (s1c / city
            :name (s1n2 / name
                :op1 "广州市")))
    :aspect performance
    :temporal (s1x2 / 随着
        :op1 (s1x10 / 袭击-01
            :ARG1 (s1x11 / 寒潮
                :ARG1-of (s1x12 / 带来-01
                    :ARG0 (s1x14 / 冬至
                        :temporal (s1x15 / 当日))
                    :aspect performance)
                :mod (s1x16 / 罕见))
            :ARG2 (s1p / province
                :name (s1n / name
                    :op1 "广东"))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x21 / 强制-01
        :ARG0 (s2x4 / 学校
            :quant (s2x2 / 有))
        :ARG1 s2x20
        :ARG2 (s2x8 / 穿-01
            :ARG1 (s2x9 / 校服)
            :aspect state)
        :aspect performance
        :force (s2x7 / 寒潮))
    :op2 (s2x15 / 引发-01
        :ARG1 (s2x10 / 关注-01
            :extent (s2x3 / 广泛)
            :aspect performance)
        :aspect performance)
    :condition (s2x / 面对-01
        :ARG1 (s2x20 / 学生
            :ARG0-of (s2x14 / 返校-01
                :place (s2x17 / 环境
                    :mod (s2x18 / 寒
                        :extent (s2x19 / 严)))
                :aspect performance)
            :unit (s2x12 / 次
                :ord (s2x13 / 首)))
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 迎来-01
    :ARG0 (s3h / have-li-91
        :op1 (s3c / city
            :name (s3n / name
                :op1 "广州")
            :part (s3p / province
                :name (s3n2 / name
                    :op1 "广东"))))
    :ARG1 (s3x2 / 温
        :temporal (s3x4 / 今年)
        :mod (s3x10 / 低
            :degree (s3x11 / 最)))
    :temporal (s3x5 / 随着
        :op1 (s3x6 / 带来-01
            :ARG0 (s3x7 / 积雪)
            :ARG1 (s3x8 / 寒潮
                :source (s3x9 / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 发出-01
    :ARG0 (s4x2 / 部门
        :unit (s4x3 / 地
            :quant (s4x4 / 多))
        :mod (s4x5 / 教育))
    :ARG1 (s4x6 / 提醒)
    :temporal (s4x16 / 面对-01
        :ARG1 (s4x8 / 学生
            :ARG0-of (s4x19 / 返校-01
                :mod (s4x10 / 天气
                    :mod (s4x11 / 寒冷))
                :unit (s4x17 / 次
                    :ord (s4x18 / 首))
                :aspect process))
        :aspect activity)
    :purpose (s4x7 / 要求-02
        :ARG1 (s4x21 / 学校)
        :ARG2 (s4a / and
            :op1 (s4x14 / 强迫-01
                :ARG1 s4x8
                :ARG2 (s4x15 / 穿-01
                    :ARG1 (s4x20 / 校服))
                :polarity -
                :aspect habitual)
            :op2 (s4x12 / 重视-01
                :ARG2 (s4x13 / 安全
                    :possessor s4x8)
                :aspect habitual))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5x18 / 强制-01
            :ARG0 (s5x4 / 小学
                :mod (s5x5 / 部分))
            :ARG1 (s5x19 / 穿-01
                :ARG1 (s5x2 / 校服))
            :polarity -
            :aspect habitual)
        :op2 (s5x6 / 提供-01
            :ARG0 (s5x7 / 学校
                :quant (s5x21 / 有))
            :ARG1 (s5x / 服
                :mod (s5x3 / 保暖))
            :aspect process))
    :ARG2 (s5x14 / 投诉-01
        :ARG0 (s5x16 / 家长
            :mod (s5x17 / 中学生)
            :quant (s5x20 / 有))
        :ARG1 (s5x9 / 强制-01
            :ARG0 (s5x8 / 初中)
            :ARG1 (s5x10 / 穿-01
                :ARG1 (s5x11 / 外套
                    :ARG0-of (s5x12 / 保暖-01
                        :aspect state
                        :polarity -)
                    :ARG0-of (s5i2 / identity-91
                        :ARG1 (s5x22 / 校服)))
                :aspect process))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x14 / 发-01
    :ARG0 (s6x2 / 学生
        :quant (s6x8 / 有))
    :ARG1 (s6x16 / 视频)
    :purpose (s6x17 / 表示-01
        :ARG1 (s6x9 / 要求-01
            :ARG0 (s6x13 / 学校)
            :ARG1 (s6x / 着-01
                :ARG1 (s6x11 / 外套
                    :mod (s6x12 / 校服))
                :manner (s6x10 / 外)
                :aspect state)
            :cause-of (s6x18 / 酷似-01
                :ARG0 (s6x6 / 学生
                    :quant (s6x7 / 许多))
                :ARG1 (s6x4 / 人
                    :mod (s6x5 / 轮胎))
                :aspect state)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 温
        :place (s7c / city
            :name (s7n / name
                :op1 "广州"))
        :temporal (s7x3 / 冬至))
    :ARG2 (s7r / range-entity
        :op1 (s7d2 / degree-entity
            :unit "°C"
            :value 3.3)
        :op2 (s7d3 / degree-entity
            :unit "°C"
            :value 12))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 强调-01
    :ARG0 (s8x2 / 教育局
        :place (s8x3 / 市
            :name (s8n / name
                :op1 "广州")))
    :ARG1 (s8x4 / 要求-01
        :ARG1 (s8x6 / 穿-01
            :ARG0 (s8x7 / 学生)
            :ARG1 (s8x8 / 校服)
            :mod (s8x5 / 统一)
            :purpose (s8x9 / 返校-01
                :aspect process)
            :aspect state)
        :mod (s8x11 / 强制))
    :aspect performance
    :ARG0 (s8g / government-organization
        :name (s8n2 / name
            :op1 "广州市"
            :op2 "教育局")))

# ::snt 9
# sentence level graph:
(s9x / 回应-01
    :ARG0 (s9x2 / 教育局
        :place (s9c2 / city
            :name (s9n2 / name
                :op1 "广州"
                :op2 "市")))
    :ARG2 (s9x19 / 提醒-01
        :ARG0 s9x2
        :ARG1 (s9x4 / 学校)
        :ARG2 (s9a3 / and
            :op1 (s9x20 / 重视-01
                :ARG0 s9x4
                :ARG1 (s9x22 / 安全)
                :aspect habitual)
            :op2 (s9a4 / and-but
                :op1 (s9x7 / 要求-02
                    :ARG1 (s9x6 / 校服)
                    :aspect habitual
                    :manner (s9x3 / 强制)
                    :polarity -)
                :op2 (s9x8 / 促进-01
                    :ARG0 s9x2
                    :ARG1 (s9x5 / 做好-01
                        :ARG0 (s9x14 / 学生)
                        :ARG1 (s9a2 / and
                            :op1 (s9x13 / 防寒)
                            :op2 (s9x12 / 保暖))
                        :aspect habitual))))
        :mod (s9x10 / 已)
        :aspect performance)
    :condition (s9x16 / 面对-01
        :ARG1 (s9x17 / 情况
            :quant (s9x18 / 此)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 专家
        :mod (s10x3 / 教育))
    :ARG1 (s10x15 / 下跌-01
        :ARG1 (s10x5 / 气温
            :place (s10x7 / 地区
                :direction (s10x8 / 南方))
            :temporal (s10x14 / 今年))
        :ARG2 (s10x9 / 幅度
            :extent (s10x10 / 壮观))
        :aspect performance
        :cause-of (s10x4 / 感冒-01
            :ARG0 (s10x12 / 返校生
                :unit (s10x6 / 批
                    :ord (s10x17 / 首)))
            :ARG0-of (s10x13 / 易-01
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a3 / and
    :op1 (s11o / or
        :op1 (s11x20 / 强制-01
            :ARG1 (s11x / 校服)
            :aspect habitual)
        :op2 (s11x21 / 影响-01
            :ARG1 (s11x23 / 安全)
            :aspect process)
        :mode interrogative)
    :op2 (s11x24 / 指引-01
        :ARG0 (s11x6 / 部门
            :mod (s11x7 / 教育))
        :ARG1 (s11x8 / 学校)
        :ARG2 (s11a2 / and
            :op1 (s11h / have-manner-91
                :ARG1 (s11x19 / 生命-至上)
                :aspect habitual)
            :op2 (s11x15 / 着重-01
                :ARG0 (s11i2 / implicit-argument)
                :ARG2 (s11x16 / 安全
                    :mod (s11x17 / 体验-01
                        :ARG0 (s11x18 / 学生)
                        :aspect process))
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 表示-01
        :ARG0 (s12x2 / 教育局
            :place (s12l / city
                :name (s12n / name
                    :op1 "广州")))
        :ARG1 (s12a1 / and
            :op1 (s12x3 / 提醒-01
                :ARG0 s12x2
                :ARG1 (s12x4 / 学校
                    :quant (s12x5 / 各))
                :ARG2 (s12x8 / 提醒-01
                    :ARG0 s12x2
                    :ARG1 (s12x9 / 学生
                        :ARG0-of (s12x10 / 注意-01
                            :ARG1 (s12x11 / 保暖-01
                                :aspect state)
                            :aspect activity))
                    :temporal (s12x17 / 通知-01
                        :ARG0 s12x4
                        :ARG1 (s12x7 / 返校-01
                            :ARG0 (s12i2 / implicit-argument))
                        :aspect activity)
                    :aspect habitual)
                :aspect performance)
            :op2 (s12x13 / 要求-01
                :ARG0 s12x2
                :ARG1 (s12x14 / 穿-01
                    :ARG0 s12x9
                    :ARG1 (s12x15 / 校服)
                    :aspect state)
                :manner (s12x16 / 强制)
                :polarity -
                :aspect habitual)
            :degree intensifier)
        :temporal (s12d / date-entity
            :day 22)
        :aspect performance)
    :op2 (s12x6 / 宜-01
        :ARG1 (s12x12 / 提供-01
            :ARG0 (s12i3 / implicit-argument)
            :ARG1 (s12x18 / 饮
                :mod (s12x20 / 热))
            :ARG2 (s12x19 / 学生)
            :purpose (s12x22 / 避寒-01
                :ARG0 (s12i4 / implicit-argument)
                :aspect state)
            :aspect habitual)
        :aspect state)
    :degree (s12e / equal))

# ::snt 13
# sentence level graph:
(s13x9 / 呼吁-01
    :ARG0 (s13x / 学校
        :unit (s13x10 / 所)
        :quant (s13x3 / 多)
        :place (s13c / city
            :name (s13n / name
                :op1 "宁波")))
    :ARG1 (s13x4 / 可以-01
        :ARG0 (s13x6 / 必-01
            :ARG1 (s13x7 / 穿-01
                :ARG0 (s13x13 / 学生)
                :ARG1 (s13x11 / 校服)
                :aspect habitual
                :temporal (s13x8 / 上下课
                    :aspect habitual))
            :polarity -)
        :temporal (s13x5 / 近期))
    :mod (s13x20 / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x / 指出-01
    :ARG0 (s14x2 / 专家)
    :ARG1 (s14x16 / 异常-01
        :ARG1 (s14x4 / 速度
            :mod (s14x5 / 降温-01
                :ARG0 (s14x7 / 地区
                    :mod (s14x8 / 南方))
                :aspect performance))
        :aspect state
        :cause-of (s14x17 / 容易-01
            :ARG0 (s14x9 / 学生
                :unit (s14x11 / 批
                    :ord (s14x12 / 第一))
                :ARG1-of (s14x13 / 体验-01
                    :ARG1 (s14x14 / 寒冬)))
            :ARG1 (s14x10 / 感冒-01
                :aspect state)
            :aspect habitual)
        :temporal (s14x3 / 年
            :quant (s14x6 / 今))))

# ::snt 15
# sentence level graph:
(s15c / or-91
    :op1 (s15x / 习惯-01
        :ARG0 (s15x2 / 中学
            :quant (s15x13 / 部分))
        :ARG1 (s15x4 / 强制-01
            :ARG1 (s15i2 / implicit-predicate
                :ARG1 (s15x3 / 校服))
            :aspect habitual)
        :temporal (s15x6 / 过去)
        :aspect habitual)
    :op2 (s15x7 / 令-01
        :ARG0 s15x2
        :ARG1 (s15x5 / 学生)
        :ARG2 (s15x8 / 保暖-01
            :place (s15x11 / 天气
                :mod (s15x12 / 寒
                    :extent (s15x9 / 严)))
            :polarity -
            :aspect performance)
        :aspect habitual))

# ::snt 16
# sentence level graph:
(s16x / 提醒-01
    :ARG0 (s16x2 / 部门
        :mod (s16x3 / 教育))
    :ARG1 (s16x12 / 安排-01
        :ARG0 (s16x5 / 学校)
        :mod (s16h / have-manner-91
            :op1 (s16i2 / identity-91
                :ARG1 (s16x9 / 安全-01
                    :ARG0-of (s16x13 / 学生)
                    :aspect state)
                :ARG2 (s16x14 / 任务
                    :extent (s16x15 / 首要))
                :aspect state)
            :aspect habitual)
        :aspect activity)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 下达-01
    :ARG0 (s17x2 / 教育局
        :place (s17l / 泉州))
    :ARG1 (s17x3 / 通知
        :content (s17x4 / 禁止-01
            :ARG1 (s17x5 / 强迫-01
                :ARG0 (s17x6 / 校方)
                :ARG1 (s17x7 / 学生
                    :ARG0-of (s17x8 / 穿-01
                        :ARG1 (s17x9 / 校服)
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :mod (s17x10 / 也)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 建议-01
    :ARG0 (s18x2 / 专家)
    :ARG1 (s18a / and
        :op1 (s18x3 / 延后-01
            :ARG0 (s18x7 / 学校)
            :ARG1 (s18x4 / 日期
                :mod (s18x5 / 返校))
            :manner (s18x6 / 适度)
            :aspect performance)
        :op2 (s18x8 / 安排-01
            :ARG0 s18x7
            :ARG1 (s18x9 / 返校
                :mod (s18x10 / 分批))
            :aspect performance))
    :purpose (s18x11 / 适应-01
        :ARG0 (s18x12 / 学生)
        :beneficiary s18x12
        :aspect habitual)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1x :before s1x10)
        (document-creation-time :before s1x)
        (s1x :overlap s1x6)
        (s2x21 :after s2x15)
        (s2x :depends-on s2x14)
        (s2x15 :depends-on s2x10)
        (s1x :depends-on s3x)
        (s3x :overlap s3x6)
        (document-creation-time :before s4x)
        (s4x :after s4x19)
        (s4x :overlap s4x16)
        (s4x7 :after s4x14)
        (s4x7 :after s4x12)
        (s4x14 :after s4x15)
        (s2a :depends-on s5b)
        (s5b :depends-on s5x18)
        (s5x18 :depends-on s5x19)
        (s5b :depends-on s5x6)
        (s5x6 :overlap s5x8)
        (s5x14 :before s5x9)
        (s5x9 :depends-on s5x10)
        (s5x10 :contained s5x12)
        (s2a :depends-on s6x14)
        (s6x14 :depends-on s6x17)
        (s6x14 :before s6x9)
        (s6x9 :depends-on s6x)
        (s6x :depends-on s6x18)
        (s2a :after s8x)
        (s8x :depends-on s8x4)
        (s8x4 :depends-on s8x6)
        (s2a :after s9x)
        (document-creation-time :before s9x)
        (s9x19 :depends-on s9x20)
        (s9x20 :overlap s9a4)
        (s9a4 :depends-on s9x7)
        (s9a4 :depends-on s9x8)
        (s1x :after s10x)
        (s10x :before s10x15)
        (s10x15 :after s10x4)
        (s10x4 :depends-on s10x13)
        (document-creation-time :before s12a)
        (s12x :depends-on s12x13)
        (s12x8 :overlap s12x17)
        (s12x :depends-on s12x3)
        (s12x3 :after s12x8)
        (s12x8 :depends-on s12x10)
        (s12x10 :depends-on s12x11)
        (s12x3 :after s12x17)
        (s12x17 :after s12x7)
        (s12a :overlap s13x9)
        (s13x9 :depends-on s13x4)
        (s13x4 :depends-on s13x6)
        (s13x6 :depends-on s13x7)
        (document-creation-time :before s14x)
        (s14x :overlap s14x16)
        (s14x16 :before s14x5)
        (s14x16 :after s14x17)
        (s14x17 :depends-on s14x10)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x7)
        (s15x7 :depends-on s15x8)
        (document-creation-time :before s16x)
        (s16x :after s16x12)
        (s16x12 :depends-on s16h)
        (document-creation-time :before s17x)
        (s17x :depends-on s17x4)
        (s17x4 :depends-on s17x5)
        (s17x5 :depends-on s17x8)
        (s16x :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :depends-on s18x3)
        (s18x :depends-on s18x8)
        (s18x :after s18x11))
    :modal ((author :full-affirmative s1x6)
        (author :full-affirmative s1x4)
        (root :modal author)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x10)
        (author :full-affirmative s2x15)
        (root :modal author)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x14)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x19)
        (author :full-affirmative s4x16)
        (author :full-negative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x21)
        (author :full-negative s5x18)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (author :full-affirmative s5x12)
        (author :full-affirmative s5x10)
        (author :full-affirmative s5x14)
        (author :full-negative s5x18)
        (root :modal author)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x14)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x18)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x9)
        (root :modal author)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-negative s8x4)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s9x19)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s9x20)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x5)
        (author :full-affirmative s9x20)
        (root :modal author)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x20)
        (author :full-affirmative s11x21)
        (author :full-affirmative s11h)
        (author :full-affirmative s11x17)
        (author :full-affirmative s11x15)
        (author :full-affirmative s11x24)
        (author :full-affirmative s11x24)
        (root :modal author)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x14)
        (author :full-negative s12x13)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x22)
        (author :full-affirmative s12x12)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x6)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (author :full-negative s13x6)
        (root :modal author)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x5)
        (author :full-negative s13x8)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x4)
        (author :full-affirmative s14x17)
        (root :modal author)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x16)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x10)
        (root :modal author)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x7)
        (root :modal author)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16i2)
        (author :full-affirmative s16h)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x8)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x))
    :coref ((s1x :same-entity s3x8)
        (s6x6 :subset-of s6x2)
        (s11x8 :same-entity s11i2)
        (s12x9 :same-entity s12x19)))

### Differences between run 1 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着 ... (6 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :ARG0 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; and :op2 至-01; 至-01; 至-01 :aspect performance; 至-01 :ARG0 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市"; 至-01 :ARG1 temperature-quantity ... (9 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 广泛; 关注-01 :aspect performance; and :condition 面对-01; 面对-01 ... (10 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 返校-01 :ord None; None; None :value 1; None :unit None; None; 环境 :mod 严寒; 严寒; 穿-01 :aspect performance; 穿-01 :ARG0 学生; 穿-01 :condition 下; 下; 下 :op1 寒潮
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :temporal 今年; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 s3and; s3and; s3and :op1 province; s3and :op2 city; s3and :mod 等; 等; None :ARG1 温; None; None :ARG2 低; None :ARG3 最; 迎来-01 :temporal None; None; None :op1 随着; 寒潮 :mod 南方 ... (1 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and ... (5 more)
  you have, the gold does not: and :topic 面对-01; 面对-01 :aspect state; 返校-01 :aspect performance; 返校-01 :ord None; None; None :value 1; None :unit None; None; 返校-01 :place 天气; and :op1 发出-01; 部门 :mod 多地; 多地; and :op2 要求-02; 要求-02 :ARG0 部门 ... (9 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有; 有; 投诉-01 :ARG1 强制-01 ... (11 more)
  you have, the gold does not: 强制-01 :aspect performance; 强制-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner 外; 外; 提供-01 :aspect performance; 提供-01 :ARG0 校; 校; 提供-01 :ARG1 保暖服; 保暖服; 投诉-01 :mod 也; 也; 投诉-01 :ARG1 and; and ... (13 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 学生 :quant 许多; 酷似-01 :ARG1 人; 人; 人 :mod 轮胎; 轮胎 ... (2 more)
  you have, the gold does not: and; and :op1 表示-01; 表示-01 :aspect performance; 表示-01 :ARG0 学生; 要求-01 :aspect performance; 要求-01 :ARG1 穿-01; 穿-01; 穿-01 :aspect performance; 穿-01 :ARG1 外套; 穿-01 :manner 外; and :op2 酷似-01; 学生 :mod 许多; 酷似-01 :ARG1 person; person ... (4 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; 温 :temporal 冬至; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12 ... (1 more)
  you have, the gold does not: 至-01; 至-01 :aspect state; 至-01 :temporal 冬至; 至-01 :ARG0 温; 温 :possessor city; 至-01 :ARG1 None; None; None :op1 None; None; None :quant 3.3; None :unit None; None; None :quant 12; None :unit None ... (1 more)
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :ARG0 学生; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; 强调-01 :ARG0 government-organization ... (5 more)
  you have, the gold does not: 教育局 :mod city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :polarity -; 强制-01 :aspect performance; 强制-01 :mod 要; 要; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner 统一 ... (3 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 教育局 :place city; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制; 要求-02 :polarity - ... (13 more)
  you have, the gold does not: 教育局 :mod city; 回应-01 :topic 面对-01; 面对-01 :aspect state; 情况 :mod 此; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; 重视-01 :mod 要; 要; and :op2 instead-of-91; instead-of-91; instead-of-91 :ARG1 促进-01; 促进-01 :aspect performance ... (16 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 下跌-01 :temporal 今年; 下跌-01 :ARG0 气温; 气温 :possessor 地区; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 壮观-00 :ARG1 幅度; 壮观-00; and :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :mod 易 ... (1 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (8 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :aspect state; 影响-01 :mod 或; 或; 影响-01 :ARG0 强制-01; 强制-01 :aspect performance; 指引-01 :ARG2 至上-00; 至上-00; 至上-00 :ARG1 生命; 生命; and :op3 体验-01; 体验-01 :aspect performance; 体验-01 :mod 着重; 着重 ... (1 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 教育局 :place city; and; and :op1 提醒-01; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG1 学生; 注意-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :aspect state; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01 ... (34 more)
  you have, the gold does not: 教育局 :mod city; and :op1 instead-of-91; instead-of-91; instead-of-91 :ARG1 提醒-01; 提醒-01 :mod 应; 应; 学校 :mod 各; 提醒-01 :temporal 时; 时; 时 :op1 通知-01; 通知-01 :aspect performance; 返校-01 :aspect performance; 提醒-01 :ARG2 注意-01; 注意-01 :aspect performance ... (23 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 学校 :unit 所; 所; 学校 :quant 多; 多; 学校 :place city; city; city :name name; name; name :op1 "宁波"; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01 ... (6 more)
  you have, the gold does not: 学校 :mod 宁波; 宁波; 学校 :quant None; None; 学校 :unit None; None; 呼吁-01 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :aspect performance; 穿-01 :mod 可以; 可以; 穿-01 :temporal None; None; None :op1 近期 ... (4 more)
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 速度 :mod 降温-01; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01 ... (5 more)
  you have, the gold does not: 指出-01 :aspect performance; 指出-01 :ARG1 and; and; and :op1 降温-01; 降温-01 :temporal 今年; 今年; 降温-01 :ARG1 速度; 异常-00 :ARG1 速度; 异常-00; and :op2 感冒-01; 感冒-01 :mod 容易; 容易; 感冒-01 :ARG0 学生; 学生 :ord None ... (6 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 令-01 :ARG2 保暖-01; 保暖-01; 保暖-01 :place 天气; 天气 :mod 寒 ... (6 more)
  you have, the gold does not: and; and :op1 习惯-01; 习惯-01 :aspect state; 中学 :mod 部分; 强制-01 :aspect performance; 强制-01 :ARG0 中学; 强制-01 :ARG1 校服; and :op2 令-01; 令-01 :aspect performance; 令-01 :mod 或; 或; 令-01 :ARG0 强制-01; 令-01 :ARG2 保暖-00; 保暖-00 ... (4 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :condition 下; 下; 下 :op1 安排-01; 安排-01 :aspect performance; 提醒-01 :ARG2 identity-91; identity-91 :mod 应; 应; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :ARG0 学生; 穿-01 :aspect state
  you have, the gold does not: and; and :op1 下达-01; 教育局 :mod city; city; city :name name; name; name :op1 "泉州"; and :op2 禁止-01; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; and :op3 保障-01; 保障-01; 保障-01 :aspect performance; 保障-01 :ARG0 这 ... (24 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; 延后-01 :manner 适度; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :aspect state; 有利于-01 :mod 均; 均; 有利于-01 :ARG0 and; 延后-01 :mod 适度; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :aspect performance; 返校-01 :mod 分批; 有利于-01 :ARG1 适应-01; 适应-01 :aspect performance
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)) ... (97 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (document-creation-time :before 当日(s1)); (document-creation-time :overlap 近年(s1)); (袭击-01(s1) :before 带来-01(s1)); (袭击-01(s1) :overlap 至-01(s1)); (袭击-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-01(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :overlap 强制-01(s2)); (引发-01(s2) :overlap 返校-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (document-creation-time :overlap 今年(s3)); (document-creation-time :before 迎来-01(s3)); (迎来-01(s3) :before 带来-01(s3)); (province(s1) :same-entity province(s3)); (city(s1) :same-entity city(s3)); (发出-01(s4) :overlap 返校-01(s4)); (发出-01(s4) :overlap 要求-02(s4)); (发出-01(s4) :overlap 重视-01(s4)); (要求-02(s4) :overlap 强迫-01(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (author :full-affirmative 穿-01(s4)); (学生(s2) :same-entity 学生(s4)); (学校(s2) :same-entity 学校(s4)); (校服(s2) :same-entity 校服(s4)); (document-creation-time :overlap 强制-01(s5)); (强制-01(s5) :overlap 穿-01(s5)) ... (111 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着; 随着 :op1 袭击-01 ... (4 more)
  you have, the gold does not: None; None :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :temporal 当日; 当日 :op1 冬至; 袭击-01 :ARG1 province; None :op2 降-01; 降-01; 降-01 :aspect performance; 降-01 :ARG1 气温; 气温 :possessor 市; 市; 市 :mod city; name :op1 "广州" ... (8 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒 ... (6 more)
  you have, the gold does not: None; None :op1 面对-01; 面对-01 :aspect performance; 环境 :mod 严寒; 严寒; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; None :op2 引发-01; 引发-01 :ARG0 有-03; 有-03; 有-03 :aspect state; 有-03 :ARG1 学校 ... (9 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :temporal 今年; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :mod and; and; and :op1 province; and :op2 city; and :op3 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 迎来-01 :temporal 今年; 迎来-01 :cause 带来-01 ... (1 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and; and; and :op1 强迫-01; 强迫-01 :aspect habitual; and :op2 重视-01 ... (2 more)
  you have, the gold does not: None; None :op1 面对-01; 面对-01 :aspect performance; 返校-01 :aspect performance; 返校-01 :place 天气; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; None :op2 发出-01; 部门 :mod 地; None :op3 要求-02; 要求-02 :ARG0 部门; 要求-02 :ARG2 强迫-01 ... (9 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91 :ARG1 and; and; and :op1 强制-01; 小学 :mod 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; and :op2 提供-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖 ... (14 more)
  you have, the gold does not: None; None :op1 强制-01; 强制-01 :aspect performance; 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :aspect habitual; 穿-01 :manner 外; 外; None :op2 but-91; but-91 :ARG1 有-03; 有-03; 有-03 :aspect state; 有-03 :ARG1 校; 校 ... (21 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: None; None :op1 有-03; 有-03; 有-03 :aspect state; 有-03 :ARG1 学生; 表示-01 :ARG0 学生; 表示-01 :aspect performance; 表示-01 :medium 视频; 要求-01 :aspect performance; 要求-01 :ARG1 穿-01; 穿-01; 穿-01 :aspect habitual; 穿-01 :ARG1 外套; 穿-01 :manner 外 ... (1 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; city; city :name name; name; name :op1 "广州"; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity ... (4 more)
  you have, the gold does not: 温 :mod 广州; 广州; 温 :quant range; range; range :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; range :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强调-01 :ARG0 government-organization; government-organization; government-organization :name name; name ... (2 more)
  you have, the gold does not: 教育局 :mod 市; 市 :mod city; city; city :name name; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :aspect performance; 要求-02 :polarity -; 要求-02 :ARG0 教育局; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner 统一; 穿-01 :temporal 返校-01 ... (3 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 教育局 :place city; name :op2 "市"; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制 ... (9 more)
  you have, the gold does not: None; None :op1 面对-01; 面对-01 :aspect performance; 情况 :mod 此; None :op2 回应-01; 教育局 :mod 市; 市; 市 :mod city; 回应-01 :ARG1 s9and; s9and; s9and :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; 重视-01 :mod 要 ... (15 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (1 more)
  you have, the gold does not: 指出-01 :ARG1 None; None; None :op1 下跌-01; 下跌-01 :ARG0 气温; 气温 :possessor 地区; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 幅度 :mod 壮观; 下跌-01 :temporal 今年; None :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :mod 易; 易
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and; and :op1 or; or; or :op1 强制-01; 强制-01 :ARG1 校服; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op2 指引-01; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91 ... (10 more)
  you have, the gold does not: None; None :op1 影响-01; 影响-01 :aspect state; 影响-01 :mod 或; 或; 影响-01 :ARG0 强制-01; 强制-01 :aspect performance; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01; 穿-01 :aspect performance; 穿-01 :ARG1 校服; None :op2 指引-01; 指引-01 :ARG2 着重-01 ... (11 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 教育局 :place city; and; and :op1 提醒-01; 学校 :quant 各; 提醒-01 :ARG0 教育局; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 通知-01 :ARG0 学校; 返校-01 :ARG0 implicit-argument; implicit-argument; 通知-01 :aspect activity; 提醒-01 :aspect habitual; and :op2 要求-01 ... (22 more)
  you have, the gold does not: 教育局 :mod city; and :op1 and-but; and-but; and-but :op1 提醒-01; 学校 :mod 各; 提醒-01 :temporal 时; 时; 时 :op1 通知-01; 通知-01 :aspect performance; 返校-01 :aspect performance; 提醒-01 :aspect performance; 提醒-01 :mod 应; 应; 提醒-01 :ARG2 注意-01 ... (18 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 学校 :unit 所; 所; 学校 :place city; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期
  you have, the gold does not: 学校 :unit None; None; 学校 :mod city; 呼吁-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :polarity -; 穿-01 :mod 可以; 可以; 穿-01 :temporal 近期; 穿-01 :manner and; and; and :op1 上-01; 上-01; 上-01 :aspect habitual ... (6 more)
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 速度 :mod 降温-01; 降温-01 :ARG0 地区; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 容易-01 :aspect habitual; 异常-01 :temporal 年; 年 ... (2 more)
  you have, the gold does not: 指出-01 :aspect performance; 指出-01 :ARG1 None; None; None :op1 异常-01; 降温-01 :ARG1 速度; 降温-01 :ARG1 地区; 降温-01 :temporal 今年; 今年; None :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :mod 批; 批 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (4 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 天气 :mod 寒; 寒; 寒 :extent 严; 严; 保暖-01 :polarity - ... (2 more)
  you have, the gold does not: 令-01 :aspect performance; 令-01 :mod 而; 而; 令-01 :mod 或; 或; 令-01 :ARG0 习惯-01; 习惯-01 :aspect state; 强制-01 :aspect performance; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01; 穿-01 :aspect performance; 穿-01 :ARG1 校服; 学生 ... (5 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :mod 应; 应; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; identity-91 :manner 安排; 安排
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state
  you have, the gold does not: None; None :op1 下达-01; 教育局 :mod city; city; city :name name; name; name :op1 "泉州"; None :op2 禁止-01; 禁止-01 :ARG0 教育局; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; None :op3 保障-01; 保障-01; 保障-01 :aspect performance ... (29 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; 延后-01 :manner 适度; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利-01; 有利-01; 有利-01 :aspect state; 有利-01 :mod 均; 均; 有利-01 :ARG0 and; 延后-01 :mod 适度; 安排-01 :mod 或; 或; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :aspect performance; 返校-01 :manner 分批; 有利-01 :ARG1 适应-01 ... (1 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)) ... (92 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (document-creation-time :before 当日(s1)); (当日(s1) :overlap 带来-01(s1)); (袭击-01(s1) :overlap 降-01(s1)); (袭击-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 降-01(s1)); (document-creation-time :before 面对-01(s2)); (面对-01(s2) :overlap 返校-01(s2)); (document-creation-time :before 引发-01(s2)); (document-creation-time :overlap 有-03(s2)); (引发-01(s2) :overlap 强制-01(s2)); (document-creation-time :overlap 下(s2)); (下(s2) :overlap 穿-01(s2)); (author :full-affirmative 有-03(s2)); (document-creation-time :overlap 今年(s3)); (今年(s3) :overlap 迎来-01(s3)); (迎来-01(s3) :before 带来-01(s3)); (province(s1) :same-entity name(s3)); (city(s1) :same-entity name(s3)); (document-creation-time :before 面对-01(s4)); (面对-01(s4) :overlap 返校-01(s4)); (发出-01(s4) :overlap 要求-02(s4)); (要求-02(s4) :overlap 强迫-01(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (document-creation-time :overlap 重视-01(s4)); (author :full-affirmative 穿-01(s4)); (校服(s2) :same-entity 校服(s4)); (document-creation-time :overlap 强制-01(s5)) ... (128 more)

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
