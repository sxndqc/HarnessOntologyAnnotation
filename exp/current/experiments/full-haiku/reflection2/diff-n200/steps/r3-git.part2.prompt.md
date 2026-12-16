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
  - Explicit date: `(document-creation-time :before date)`, then `(date :overlap e)` or `(date :contained e)`.
- Only ONE node per sentence is anchored to document-creation-time: the date if there is one (`(document-creation-time :before date)` then `(date :overlap main)`), else the main event. Every other event of the sentence is chained from the main event, never from document-creation-time: `(main :overlap e2)`, `(e2 :overlap e3)`, `(main :after earlier)`, `(main :before later)`. Both runs wrote a document-creation-time triple for nearly every event, and these all missed the gold.
- Never use `past-reference` or `future-reference` as a parent, and never write `root :depends-on`: earlier runs that used them for almost every event were wrong. `present-reference :overlap` is allowed only for the generic present states above.
- Coreference: link clear repeated mentions of the same entity or event (the topic company, 该台, the same application 申请 → 申请, CRTC).
- Each later mention links to the PREVIOUS mention (a chain: s1c→s2x, s2x→s3x, s3x→s4c), not to the first. In `X 是 Y`, link the named entity X, not Y.
  - Do not link entities that are only related (a parent company and its subsidiary).
  - Use `:subset-of` for "两项 交易" covering two earlier deals.
  - Never corefer `name` nodes, and never link a node to itself. Within a sentence, reuse the variable.
- Predicates: look up Chinese predicates before writing `-00`. Recorded senses:
- Event verbs: 贴出-01, 捐出-01, 刻有-01, 下达-01, 批准-01/02, 视-01 (also for 视 X 为 Y: ARG0, ARG1 X, ARG2 Y; not 视-02), 困难-01, 降-01 (降 暴雨 → 降-01 :ARG1 暴雨), 下-05 (下 暴雨 → 下-05 :ARG0 暴雨), 形容-03, 升级-02, 暂停-01, 隔-01, 浸-01 (ARG2 the water; 水浸 → (浸-01 :ARG2 (水))), 运-02 (ARG1 the thing moved, ARG2 the destination), 运回-01.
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
- Cause: 因为/由于 X，所以 Y, 因此, 令, 致使 and 导致 → (have-cause-91 :ARG1 Y the result :ARG2 X the cause). Gold used have-cause-91 in every such sentence of the last two documents; both runs wrongly wrote have-reason-91. 由于 X 等 缘故，Y → (Y :cause (缘故 :ARG2-of (include-91 :ARG1 X))). Keep have-reason-91 only for 有见于 X, Y: the whole sentence is have-reason-91, and do not write 有见于-00.
  - 除了 X 外, 亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 受 X 影响, Y → (Y :cause (影响-01 :ARG0 X)).
  - 于是, 然后, 随即 → consecutive. 并 and lists → `and`.
- Examples and lists: 例如 and X 等 Y → (Y :example (and :op1 X :op2 ...)), with no op for 等: 微软 、 Google 等 科技 巨擎 → (巨擎 :mod (科技) :example (and :op1 company :op2 company)). When 包括 is a verb, write 包括-01 (ARG0 the whole, ARG1 the parts): 其它 种类 的 节目, 包括 A、B → (节目 :ARG0-of (包括-01 :ARG1 (and ...))).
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
- A named individual → person: `(person :name (name :op1 "阿耀"))`. Gold docs on coins and the DSE candidate used person almost everywhere. 维基 新闻 and other news outlets → newspaper.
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
- HARD RULE, the biggest loss in EVERY document so far: EVERY node is `(variable / concept)`. That includes the root `and`, every abstract roleset (identity-91, have-reason-91, have-rel-role-91, rate-entity-91), every date-entity, clock time, `ordinal-entity` and `temporal-quantity`, every unit and every modifier word. The last run still wrote `:unit (间)`, `:mod (收费)`, `:frequency (每天)`, `(and :op1`, `(identity-91 :ARG2`, `(date-entity :time (h23m30))`: all were lost. Write `:unit (s1u / 间)`, `:mod (s1m / 收费-01)`, `(s28d / date-entity :time (s28h / h23m30))`, `(s3a2 / and ...)`. Never invent a concept (such as `城大-time-ref`). Variables are `s` + sentence number + letters/digits only (never `and20`). Define each variable ONCE in the document, in its own sentence, before you reuse it. After each graph, scan it: every `(` must be followed by a new variable and ` / `, and the parentheses must balance.
- Possession and existence: 拥有 / 有 meaning 'own' → (have-91 :ARG1 possessor :ARG2 possessum). Existential 有 (在 X 有 Y, 有 纪录) → (exist-91 :ARG1 X :ARG2 Y). X 有 N 人 需要 Z → (需要-01 :ARG0 people :ARG1 Z :place X), with no 有 node. Do not write 拥有-01 or 有-03 for these.
- Document-level triples point only to EVENT nodes (predicates and abstract rolesets) and, in :temporal, to date or time nodes. Never put a temporal or modal triple on an entity (人员, 狙击手, 地带, an organization or a person): run 2 did this throughout one document and left the real events with no parent. List every event variable of the sentence, including the embedded ones.
- More recorded predicates (PropBank): 改为-01 (ARG1 the thing changed, ARG2 what it becomes): 将 牌照 从 A 改为 B → (改为-01 :ARG1 牌照 :ARG2 B :source A). 收入 来自 X → (来自-01 :ARG0 收入 :ARG1 X), not :source. 购自-01 (ARG1 the goods, ARG2 the place bought from). 调往-01 / 掉 往 (ARG1 the thing moved, ARG2 the destination). 收费 as a modifier (收费 电视台) → :mod (x / 收费-01).
- Holidays → festival with a name: 圣诞 → (festival :name (name :op1 "圣诞")), 元旦 → festival, not a date-entity. A named facility keeps its head noun in the name: 竹篙湾 检疫 中心 → one name with three ops.
- Material words (银质, 铜质, 金质) → `:material`: (硬币 :material (s3x / 银质)), not :mod.
- Two clauses with no connective that report events in time order (X 于 1889 年 停产 ， 国会 在 次年 中止…; 染疫 ， 不得不 … 渡过 圣诞) → `consecutive`, not `and`.
- Cleft 是…的: X 是 由 Y 设计 、 … 生产 的 一种 Z → the verb is the root, with no identity-91 or `and`: (设计-01 :ARG0 Y :ARG1 X …), and the other relative-clause verbs go on X via :ARG1-of.
- A description noun followed by a quoted or abbreviated name (首款 增强 现实 装置 “Apple Vision Pro”, 虚拟 现实 VR) → the description noun is the head, and the name hangs off it: (装置 :mod (首款) :ARG1-of (identity-91 :ARG2 (product :name ...))). 首款 stays one :mod concept, not an ordinal-entity.
- 中国 政府 → (government-organization :name (name :op1 "政府") :possessor (country :name (name :op1 "中国"))). 部分 地方 政府 → (government-organization :name (name :op1 "政府") :mod (地方) :quant (部分)).

## Edits so far (most recent last)

- applied modify: gold chains events within the sentence; runs anchored all events to DCT
- applied modify: gold chains coref to the previous mention; run 2 linked everything to the first
- applied modify: gold doc 12 writes 改组-01 / 改革-01 with no 进行-01 node
- applied modify: gold s2 uses 设-01 for both the headquarters and the branch; runs wrote 设有-01
- applied add: runs wrote 改变-01, 购-01, 掉-01, :source and a bare 收费 where gold has these predicates
- applied delete: duplicates the HARD RULE bullet; merged there to shorten the notes
- applied modify: run 1 again left dozens of nodes without variables; merges the two duplicate bullets
- applied modify: both runs still wrote -92 despite the note
- applied modify: gold uses present-reference :overlap for generic present states in 4 docs; runs used DCT
- applied modify: the blanket ban contradicted gold's present-reference for generic states
- applied modify: gold uses person, not individual-person, and newspaper for 维基新闻; runs used individual-person/publication
- applied add: runs made 圣诞 a plain noun, 元旦 a date-entity and split the facility name
- applied add: gold uses :material twice in doc on coins; runs wrote :mod
- applied add: gold uses consecutive in two docs where runs wrote and
- applied add: gold s1 of coin doc roots at 设计-01; runs used identity-91
- applied add: gold keeps 装置 as the head with identity-91 to the product; runs made the product the head
- applied modify: gold uses :example without 等; both runs used include-91
- applied add: gold names 政府 as government-organization; run 2 left it bare
- applied modify: gold wrote 视-01 for 视 彩礼 为 陋习; runs used 视-02
- applied modify: run 2 used multi-sentence for a two-sentence line; gold used and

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
        :mod (s1r / 逆冲-00))
    :place (s1l / 近海
        :part-of (s1c / county
            :name (s1cn / name :op1 "花莲" :op2 "县")
            :part-of (s1k / country-region
                :name (s1kn / name :op1 "台湾"))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :time (s1h / h07m58m09s))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2show / 显示-01
    :ARG0 (s2data / 资料
        :mod (s2obs0 / 观测-01
            :ARG0 (s2cwa / government-organization
                :name (s2cwan / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2and / and
        :op1 (s2loc / 位于-01
            :ARG0 (s2zh / 震中)
            :ARG1 (s2lat / and
                :op1 (s2n / 北纬 :quant 23.77 :unit (s2du / 度))
                :op2 (s2e / 东经 :quant 121.66 :unit (s2du2 / 度)))
            :aspect state)
        :op2 (s2mag / 达到-01
            :ARG0 (s2ms / 震级
                :mod (s2li / 里氏)
                :part-of (s2q2 / 地震))
            :ARG1 (s2sq / seismic-quantity :quant 7.2 :unit (s2gr / 级))
            :aspect performance)
        :op3 (s2id / identity-91
            :ARG1 (s2dep / 深度
                :part-of (s2sr / 震源))
            :ARG2 (s2dk / distance-quantity :quant 15.5 :unit (s2km / 千米))
            :aspect state)
        :op4 (s2obs / 观测-01
            :ARG0 s2cwa
            :place (s2vil / human-settlement
                :name (s2vn / name :op1 "和平" :op2 "村")
                :part-of (s2xl / human-settlement
                    :name (s2xn / name :op1 "秀林" :op2 "乡")))
            :ARG1 (s2eq / 地震
                :mod (s2int / 烈度
                    :quant 6
                    :mod (s2qiang / 强)))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3pub / 发布-01
        :ARG0 (s3tw / 台
            :mod (s3qq / 全))
        :ARG1 (s3w / 警报
            :quant 2
            :unit (s3ze / 则)
            :mod (s3gj / 级
                :mod (s3nat / 国家)))
        :temporal (s3qi / 期间
            :op1 (s3eq / 地震))
        :aspect performance)
    :op2 (s3id / identity-91
        :ARG1 s3w
        :ARG2 (s3tt / and
            :op1 (s3t1 / date-entity :time (s3h1 / h07m58m18s))
            :op2 (s3t2 / date-entity :time (s3h2 / h07m58m24s)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4cz / 造成-01
    :ARG0 (s4q / 地震
        :mod (s4ge / 该))
    :ARG1 (s4a / and
        :op1 (s4d1 / 罹难-00
            :ARG1 (s4p1 / person :quant 17 :unit (s4u1 / 人))
            :aspect performance)
        :op2 (s4d2 / 受伤-00
            :ARG1 (s4p2 / person :quant 1155 :unit (s4u2 / 人))
            :aspect performance)
        :op3 (s4d3 / 留置-01
            :ARG1 (s4p3 / person :quant 37 :unit (s4u3 / 人))
            :aspect performance)
        :op4 (s4d4 / 失联-00
            :ARG1 (s4p4 / person :quant 2 :unit (s4u4 / 人))
            :aspect state)
        :op5 (s4d5 / 倒塌-01
            :ARG1 (s4h / 房屋
                :quant (s4duo / 多)
                :unit (s4ld / 栋))
            :aspect performance)
        :op6 (s4d6 / 半倒-01
            :ARG1 s4h
            :aspect performance)
        :op7 (s4d7 / 损毁-01
            :ARG1 (s4inf / and
                :op1 (s4ro / 道路)
                :op2 (s4br / 桥梁)
                :op3 (s4ws / 流水线 :mod (s4wsm / 维生))
                :op4 (s4sc / 学校)
                :op5 (s4deng / 等))
            :aspect state)
        :op8 (s4sev / have-degree-91
            :ARG1 (s4dis / 灾情
                :place (s4east / 东部
                    :part-of (s4tw / country-region
                        :name (s4twn / name :op1 "台湾"))))
            :ARG2 (s4yz / 严重)
            :ARG3 (s4zui / 最)
            :mod (s4you / 又)
            :aspect state))
    :temporal (s4jz / 截至
        :op1 (s4dt / date-entity :year 2024 :month 4 :day 13 :time (s4tm / h11m45)))
    :place (s4tai / 台
        :mod (s4qq / 全))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5top / and
    :op1 (s5stop / 停驶-00
        :ARG1 (s5and / and
            :op1 (s5rail / 北回线 :mod (台铁))
            :op2 (s5hsr / 高铁)
            :op3 (s5mrt / 系统 :mod (捷运) :mod (s5ge / 各)))
        :mod (s5once / 一度)
        :mod (s5full / 全面)
        :cause (s5ev / 适逢-01
            :ARG0 (s5shi / 时
                :op1 (s5fa / 发生-01
                    :ARG0 (s5eq / 地震)
                    :aspect performance))
            :ARG1 (s5tp / 时段 :mod (高峰) :mod (通勤))
            :aspect performance)
        :aspect performance)
    :op2 (s5start / 启动-01
        :ARG0 (s5biz / 业者
            :mod (客运)
            :quant (s5duo / 多)
            :unit (s5jia / 家))
        :ARG1 (s5and2 / and
            :op1 (s5jb / 接驳-00
                :mod (临时)
                :ARG1 (s5ppl / 人潮 :mod (通勤))
                :aspect performance)
            :op2 (s5sy / 疏运-00
                :ARG1 s5ppl
                :aspect performance))
        :temporal (s5hou / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6close / 封闭-01
    :ARG1 (s6and / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横" :op2 "公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花" :op2 "公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6jun / 均)
    :cause (s6inf / 影响-01
        :ARG0 (s6eq / 地震))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7top / and
    :op1 (s7e / 发生-01
        :ARG0 (s7q / 地震
            :quant 7
            :unit (s7ci / 次)
            :mod (s7gm / 规模
                :ARG0-of (s7da / 达到-01
                    :ARG1 (s7ge / at-least
                        :op1 (s7sq / seismic-quantity :quant 7.0 :unit (s7gr / 级)))
                    :aspect state)))
        :temporal (s7jian / 间
            :op1 (s7tq / temporal-quantity :quant 50 :unit (s7y / 年) :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7last / 地震
            :mod (s7zj / 最近)
            :quant 1
            :unit (s7ci2 / 次))
        :ARG2 (s7hc / earthquake
            :name (s7hcn / name :op1 "恒春" :op2 "地震")
            :temporal (s7dt / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议-00
    :aspect state)

# ::snt 9
# sentence level graph:
(s9top / and
    :op1 (s9post / 贴出-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :part-of (s9party / political-party
                :name (s9pn / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9ro / have-org-role-91
                :ARG2 (s9county / government-organization
                    :name (s9cn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9lw / 立法委员)
                :aspect state))
        :ARG1 (s9st / 状况 :mod (s9disaster / 灾情) :mod (s9self / 自家))
        :medium (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9dt / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sc / 散落-00
        :ARG1 (s9wu / 物品 :place (s9room / 屋中))
        :extent (s9yd / 地 :quant 1)
        :aspect state)
    :op3 (s9out / 外宿-00
        :ARG0 s9p
        :companion (s9wife / individual-person
            :name (s9wn / name :op1 "徐榛蔚")
            :ARG1-of (s9ro2 / have-org-role-91
                :ARG2 s9county
                :ARG3 (s9head / 县长)
                :aspect state)
            :ARG1-of (s9rel / have-rel-role-91
                :ARG2 s9p
                :ARG3 (s9ww / 妻子)
                :aspect state))
        :mod (s9zhi / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10top / and
    :op1 (s10acc / 接受-01
        :ARG0 (s10p / individual-person :name (s10pn / name :op1 "傅崐萁"))
        :ARG1 (s10visit / 访问-01
            :ARG0 (s10media / 媒体)
            :ARG1 s10p
            :aspect performance)
        :temporal (s10dt / date-entity :day 6)
        :aspect performance)
    :op2 (s10rem / 移除-00
        :ARG0 s10p
        :ARG1 (s10v / 视频)
        :temporal (s10later / 随后)
        :aspect performance)
    :op3 (s10pub / 发布-01
        :ARG1 s10v
        :aspect performance)
    :op4 (s10crit / 批评-01
        :ARG0 (s10net / 网友 :quant (s10da / 大批))
        :ARG1 (s10and / and
            :op1 (s10gift / 收礼-01
                :ARG0 s10p
                :manner (s10sf / 收到手软-00)
                :aspect performance)
            :op2 (s10ident / identity-91
                :ARG1 (s10th / thing)
                :ARG2 (s10mj / 民脂民膏-00)
                :aspect state))
        :aspect performance)
    :op5 (s10expr / 表示-01
        :ARG0 s10p
        :ARG1 (s10cont / and
            :op1 (s10bl / 惜福-00
                :ARG0 (s10we / person :refer-person 1st :refer-number plural)
                :aspect state)
            :op2 (s10xi / 息灾-00
                :aspect performance)
            :op3 (s10zao / 造-00
                :ARG1 (s10kou / 口业)
                :aspect performance)
            :op4 (s10hy / 祸延-00
                :ARG1 (s10zi / 子孙)
                :aspect process))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11top / 宣布-01
    :ARG0 (s11grp / and
        :op1 (s11zw / individual-person
            :name (s11zwn / name :op1 "张维倩")
            :ARG1-of (s11ro / have-org-role-91
                :ARG2 (s11org / political-party
                    :name (s11on / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                :ARG3 (s11zj / 总召)
                :aspect state))
        :op2 (s11yy / 议员 :quant 28 :unit (s11wei / 位) :mod (s11deng / 等)))
    :ARG1 (s11and / and
        :op1 (s11juan / 捐出-01
            :ARG0 s11grp
            :ARG1 (s11sal / 薪资 :quant 2000 :unit (s11yuan / 元))
            :mod (s11mei / 每人)
            :aspect performance)
        :op2 (s11total / monetary-quantity :quant 5.6 :unit (s11wan / 万元)))
    :temporal (s11dt / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12top / and
    :op1 (s12jin / 进行-01
        :ARG0 (s12wang / individual-person
            :name (s12wn / name :op1 "王如意")
            :ARG1-of (s12ro1 / have-org-role-91
                :ARG2 (s12bg / 办公室
                    :possessor (s12zqh / individual-person
                        :name (s12zqn / name :op1 "张启楷"))
                    :part-of (s12gh / government-organization
                        :name (s12ghn / name :op1 "国会")))
                :ARG3 (s12zr / 主任)
                :aspect state))
        :ARG1 (s12dui / 对比-01
            :ARG0 s12wang
            :ARG1 (s12juan / 捐出-01
                :ARG0 (s12zy / 职员
                    :mod (s12qt / 全体)
                    :part-of (s12jy / 议会 :mod (s12jm / 金门县)))
                :ARG1 (s12sal / 所得 :mod (薪资) :quant 1 :unit (s12ri / 日))
                :mod (s12deng / 等)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s12cheng / 称-02
        :ARG0 s12wang
        :ARG1 (s12li / 离谱-01
            :ARG0 (s12jine / 金额 :quant 5.6 :unit (s12wan / 万元))
            :mod (s12tai / 太)
            :aspect state)
        :aspect performance)
    :op3 (s12zhi / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言 :possessor s12wang)
        :ARG2 (s12dz / 勒索-00 :mod (s12dd / 道德))
        :mod (s12guang / 广)
        :aspect performance)
    :op4 (s12yin / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yan / 言论
            :possessor (s12ke / individual-person
                :name (s12kn / name :op1 "柯文哲")
                :ARG1-of (s12ro2b / have-org-role-91
                    :ARG2 (s12dp / political-party
                        :name (s12dpn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (s12zx / 主席)
                    :aspect state)
                :ARG1-of (s12ro3 / have-org-role-91
                    :ARG2 (s12tp / city :name (s12tpn / name :op1 "台北市"))
                    :ARG3 (s12mayor / 市长)
                    :aspect state))
            :temporal (s12rn / 任内))
        :aspect performance)
    :op5 (s12pi / 批评-01
        :ARG0 s12wm
        :ARG1 (s12and / and
            :op1 (s12tao / 讨厌-01
                :ARG0 s12ke
                :ARG1 (s12yu / 遇到-01
                    :ARG0 s12ke
                    :ARG1 (s12zh / 灾难
                        :mod (地震-s12 / 地震)
                        :mod (s12deng2 / 等))
                    :aspect performance)
                :mod (s12zui / 最)
                :aspect state)
            :op2 (s12juan2 / 捐出-01
                :ARG0 s12ke
                :ARG1 (s12sal2 / 薪水 :quant 1 :unit (s12yue / 月))
                :aspect performance)
            :op3 (s12mao / 贪污-00
                :ARG0 s12ke
                :polarity -
                :aspect state)
            :op4 (s12have / have-91
                :ARG1 (s12wo / person :refer-person 1st :refer-number singular)
                :ARG2 (s12qian / 钱
                    :quant (s12duo / 多)
                    :mod (s12na / 那么))
                :aspect state))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13top / 称-02
    :ARG0 (s13zq / individual-person
        :name (s13zn / name :op1 "张启楷")
        :mod (s13self / 本人))
    :ARG1 (s13and / and
        :op1 (s13juan / 捐出-01
            :ARG0 (s13ge / 人 :mod (s13each / 每个))
            :ARG1 (s13q / umr-unknown)
            :temporal (s13jg / 节骨眼
                :mod (s13this / 这)
                :mod (s13jiu / 救灾-01
                    :aspect performance))
            :aspect performance)
        :op2 (s13id / identity-91
            :ARG1 (s13dd / thing :mod (s13du / 都))
            :ARG2 (s13xin / 心意 :quant 1 :unit (s13fen / 份))
            :aspect state)
        :op3 (s13wt / 问题 :quant (s13duo / 多) :polarity -)
        :op4 (s13yi / 一心-00
            :ARG1 (s13pe / person
                :refer-person incl
                :refer-number plural
                :mod (s13tw / country-region :name (s13twn / name :op1 "台湾")))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1e)
        (document-creation-time :overlap s2show)
        (s2show :overlap s2loc)
        (s2show :overlap s2id)
        (s2show :before s2mag)
        (s2show :before s2obs)
        (s2show :before s2obs0)
        (s1d :overlap s3t1)
        (s1d :overlap s3t2)
        (s1d :overlap s3qi)
        (s3qi :overlap s3pub)
        (s3t1 :overlap s3pub)
        (s3pub :overlap s3id)
        (document-creation-time :before s4dt)
        (s4dt :overlap s4cz)
        (s4cz :overlap s4d1)
        (s4cz :overlap s4d2)
        (s4cz :overlap s4d3)
        (s4cz :overlap s4d4)
        (s4cz :overlap s4d5)
        (s4cz :overlap s4d6)
        (s4cz :overlap s4d7)
        (s4cz :overlap s4sev)
        (document-creation-time :before s5stop)
        (s5stop :before s5fa)
        (s5stop :overlap s5ev)
        (s5stop :after s5start)
        (s5start :overlap s5sy)
        (s5start :overlap s5jb)
        (document-creation-time :overlap s6close)
        (s6close :before s6inf)
        (document-creation-time :before s7jian)
        (s7jian :contained s7e)
        (s7jian :contained s7dt)
        (s7e :overlap s7da)
        (s7dt :overlap s7id)
        (document-creation-time :overlap s8a)
        (document-creation-time :before s9dt)
        (s9dt :overlap s9post)
        (s9post :overlap s9sc)
        (s9post :overlap s9out)
        (s9post :overlap s9ro)
        (s9post :overlap s9ro2)
        (s9post :overlap s9rel)
        (document-creation-time :before s10dt)
        (s10dt :overlap s10acc)
        (s10acc :before s10pub)
        (s10acc :before s10crit)
        (s10acc :before s10rem)
        (s10acc :before s10later)
        (s10later :overlap s10rem)
        (s10acc :overlap s10visit)
        (s10acc :overlap s10expr)
        (s10crit :overlap s10gift)
        (s10crit :overlap s10ident)
        (s10crit :overlap s10sf)
        (s10crit :overlap s10mj)
        (s10expr :overlap s10bl)
        (s10expr :overlap s10xi)
        (s10expr :overlap s10zao)
        (s10expr :overlap s10hy)
        (document-creation-time :before s11dt)
        (s11dt :overlap s11top)
        (s11top :overlap s11juan)
        (s11top :overlap s11ro)
        (document-creation-time :before s12jin)
        (s12jin :overlap s12dui)
        (s12jin :overlap s12juan)
        (s12jin :overlap s12cheng)
        (s12jin :overlap s12li)
        (s12jin :overlap s12zhi)
        (s12jin :overlap s12yin)
        (s12jin :overlap s12pi)
        (s12jin :overlap s12tao)
        (s12jin :overlap s12yu)
        (s12jin :overlap s12juan2)
        (s12jin :overlap s12mao)
        (s12jin :overlap s12have)
        (s12jin :overlap s12ro1)
        (s12jin :overlap s12ro2b)
        (s12jin :overlap s12ro3)
        (document-creation-time :before s12rn)
        (document-creation-time :before s13top)
        (s13top :overlap s13juan)
        (s13top :overlap s13id)
        (s13top :overlap s13yi)
        (s13top :overlap s13jiu))
    :modal ((root :modal author)
        (author :full-affirmative s1e)
        (author :full-affirmative s2show)
        (author :full-affirmative s2loc)
        (author :full-affirmative s2mag)
        (author :full-affirmative s2id)
        (author :full-affirmative s2obs)
        (author :full-affirmative s2obs0)
        (author :full-affirmative s3pub)
        (author :full-affirmative s3id)
        (author :full-affirmative s4cz)
        (author :full-affirmative s4d1)
        (author :full-affirmative s4d2)
        (author :full-affirmative s4d3)
        (author :full-affirmative s4d4)
        (author :full-affirmative s4d5)
        (author :full-affirmative s4d6)
        (author :full-affirmative s4d7)
        (author :full-affirmative s4sev)
        (author :full-affirmative s5stop)
        (author :full-affirmative s5ev)
        (author :full-affirmative s5fa)
        (author :full-affirmative s5start)
        (author :full-affirmative s5jb)
        (author :full-affirmative s5sy)
        (author :full-affirmative s6close)
        (author :full-affirmative s6inf)
        (author :full-affirmative s7e)
        (author :full-affirmative s7da)
        (author :full-affirmative s7id)
        (author :full-affirmative s8a)
        (author :full-affirmative s9post)
        (author :full-affirmative s9sc)
        (author :full-affirmative s9out)
        (author :full-affirmative s9ro)
        (author :full-affirmative s9ro2)
        (author :full-affirmative s9rel)
        (author :full-affirmative s10acc)
        (author :full-affirmative s10rem)
        (author :full-affirmative s10pub)
        (author :full-affirmative s10crit)
        (author :full-affirmative s10expr)
        (author :full-affirmative s10visit)
        (author :full-affirmative s10gift)
        (author :full-affirmative s10ident)
        (author :full-affirmative s10sf)
        (author :full-affirmative s10mj)
        (author :full-affirmative s10bl)
        (author :full-affirmative s10xi)
        (author :full-affirmative s10zao)
        (author :full-affirmative s10hy)
        (author :full-affirmative s11top)
        (author :full-affirmative s11juan)
        (author :full-affirmative s11ro)
        (author :full-affirmative s12jin)
        (author :full-affirmative s12dui)
        (author :full-affirmative s12juan)
        (author :full-affirmative s12cheng)
        (author :full-affirmative s12li)
        (author :full-affirmative s12zhi)
        (author :full-affirmative s12yin)
        (author :full-affirmative s12pi)
        (author :full-affirmative s12tao)
        (author :full-affirmative s12yu)
        (author :full-affirmative s12juan2)
        (author :full-affirmative s12ro1)
        (author :full-affirmative s12ro2b)
        (author :full-affirmative s12ro3)
        (author :full-affirmative s12have)
        (author :full-negative s12mao)
        (author :full-affirmative s13top)
        (author :full-affirmative s13juan)
        (author :full-affirmative s13id)
        (author :full-affirmative s13yi)
        (author :full-affirmative s13jiu))
    :coref ((s1q :same-event s2q2)
        (s2q2 :same-event s4q)
        (s4q :same-event s5eq)
        (s5eq :same-event s6eq)
        (s9p :same-entity s10p)
        (s12zqh :same-entity s13zq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1e / 发生-01
    :ARG1 (s1q / 地震
        :mod (s1l / 逆冲))
    :place (s1c / county
        :name (s1n / name :op1 "花莲")
        :part-of (s1t / country-region
            :name (s1tn / name :op1 "台湾"))
        :mod (s1o / 近海))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1dp / 上午) :time (s1h / h07m58))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2src / 资料
        :mod (s2ob / 观测-01
            :ARG0 (s2gov / government-organization
                :name (s2gn / name :op1 "中央" :op2 "气象署"))))
    :ARG1 (s2a / and
        :op1 (s2loc / 位于-01
            :ARG0 (s2ep / 震中)
            :ARG1 (s2ab / and
                :op1 (s2lat / 北纬 :quant 23.77 :unit (s2u1 / 度))
                :op2 (s2lon / 东经 :quant 121.66 :unit (s2u2 / 度))))
        :op2 (s2mag / 达到-01
            :ARG0 (s2mg / 震级
                :mod (s2ml / 里氏)
                :possessor (s2eq1 / 地震))
            :ARG1 (s2sq / seismic-quantity :quant 7.2 :unit (s2su / 级) :scale (s2ms / ML)))
        :op3 (s2dep / identity-91
            :ARG1 (s2dp / 深度 :mod (s2sc / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2du / 千米)))
        :op4 (s2obs / 观测-01
            :ARG0 s2gov
            :ARG1 (s2and2 / and
                :op1 (s2eqo / 地震
                    :mod (s2int / 烈度 :quant 6 :mod (s2qi / 强)))
                :op2 (s2eqm / 烈度表
                    :name (s2mcn / name :op1 "麦加利")
                    :quant 8 :unit (s2u8 / 度)))
            :place (s2vl / 村
                :name (s2vn / name :op1 "和平")
                :part-of (s2tw / 乡
                    :name (s2tn / name :op1 "秀林")
                    :part-of (s2cty / county
                        :name (s2cn / name :op1 "花莲"))))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3p / 发布-01
    :ARG0 (s3g / 台 :mod (s3q / 全))
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3n / 国家)
        :mod (s3j / 级))
    :mod (s3c / 共)
    :temporal (s3t / date-entity :dayperiod (s3dp / 上午) :time (s3h / h07m58))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4q / 地震 :mod (s4g / 该))
        :ARG1 (s4and / and
            :op1 (s4p1 / 人 :quant 17 :ARG0-of (s4r1 / 罹难-01))
            :op2 (s4p2 / 人 :quant 1155 :ARG0-of (s4r2 / 受伤-01))
            :op3 (s4p3 / 人 :quant 37 :ARG1-of (s4r3 / 留置-01))
            :op4 (s4p4 / 人 :quant 2 :ARG0-of (s4r4 / 失联-00)))
        :temporal (s4z / 截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4or / or
        :op1 (s4cl / 倒塌-01 :ARG0 (s4hs / 房屋 :quant (s4mm / 多)))
        :op2 (s4bd / 半倒-01 :ARG0 s4hs))
    :op3 (s4dam / 损毁-01
        :ARG1 (s4inf / and
            :op1 (s4rd / 道路)
            :op2 (s4br / 桥梁)
            :op3 (s4ws / 流水线 :mod (s4wsm / 维生))
            :op4 (s4sch / 学校)
            :op5 (s4jf / 基建))
        :extent (s4dg / 程度 :mod (s4bt / 不同-01))
        :aspect performance)
    :op4 (s4hd / have-degree-91
        :ARG1 (s4dis / 灾情 :possessor (s4eas / 东部 :part-of (s4tw / country-region :name (s4twn / name :op1 "台湾"))))
        :ARG2 (s4sv / 严重)
        :ARG3 (s4mx / 最)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5s / 停驶-00
        :ARG1 (s5r / and
            :op1 (s5tl / 北回线 :mod (s5tr / 台铁))
            :op2 (s5hr / 高铁)
            :op3 (s5mrt / 系统 :mod (s5ea / 各) :mod (s5mr / 捷运)))
        :mod (s5yd / 一度)
        :mod (s5fp / 全面)
        :temporal (s5sh / 适逢-01
            :ARG0 (s5ev / 地震)
            :ARG1 (s5pk / 时段 :mod (s5tg / 通勤 :mod (s5gf / 高峰))))
        :aspect performance)
    :op2 (s5j / 启动-01
        :ARG0 (s5ds / 业者 :quant (s5dj / 多家) :mod (s5ke / 客运))
        :ARG1 (s5jp / 接驳-01 :mod (s5lm / 临时) :ARG1 (s5rp / 人潮 :mod (s5tg2 / 通勤)))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (s6l / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横" :op2 "公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花" :op2 "公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6jun / 均)
    :cause (s6in / 影响-01
        :ARG0 (s6eq / 地震)
        :ARG1 s6l)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7tw / country-region :name (s7twn / name :op1 "台湾"))
        :ARG1 (s7eq / 地震
            :quant 7
            :unit (s7u / 次)
            :ARG1-of (s7mag / 达到-01
                :ARG2 (s7sq / seismic-quantity :quant 7.0 :unit (s7su / 级) :mod (s7ab / 以上))))
        :temporal (s7tq / temporal-quantity :quant 50 :unit (s7tu / 年) :mod (s7pa / 过去))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7ev / 地震 :mod (s7rc / 最近) :quant 1 :unit (s7ou / 次))
        :ARG2 (s7en / earthquake
            :name (s7enn / name :op1 "恒春" :op2 "地震")
            :temporal (s7y / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8c / 争议-01
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / 贴出-01
    :ARG0 (s9f / individual-person
        :name (s9fn / name :op1 "傅崐萁")
        :ARG1-of (have-org-role-91
            :ARG2 (s9pp / political-party :name (s9ppn / name :op1 "中国" :op2 "国民党"))
            :ARG3 (s9lw / 委员 :mod (s9li / 立法))))
    :ARG1 (s9st / 状况 :mod (s9zj / 自家) :mod (s9zh / 灾情))
    :ARG2 (s9fb / product :name (s9fbn / name :op1 "Facebook"))
    :temporal (s9d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 发布-01 :ARG1 (s10v / 视频) :temporal (s10h / 后))
    :op2 (s10c / 批评-01
        :ARG0 (s10w / 网友 :mod (s10dp / 大批))
        :ARG1 (s10q / and
            :op1 (s10x / 收礼-01 :mod (s10y / 手软))
            :op2 (s10z / 民脂民膏))
        :ARG2 (s10f / person :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op3 (s10d / 移除-00
        :ARG0 s10f
        :ARG1 (s10v2 / 视频)
        :aspect performance)
    :op4 (s10e / 接受-01
        :ARG0 s10f
        :ARG1 (s10g / 访问-01
            :ARG0 (s10m / 媒体)
            :ARG1 s10f
            :temporal (s10dd / date-entity :day 6))
        :aspect performance)
    :op5 (s10t / 表示-01
        :ARG0 s10f
        :ARG1 (s10u / and
            :op1 (s10j / 惜福-00 :ARG0 (s10wu / person :refer-person 1st :refer-number plural))
            :op2 (s10k / 息灾-00)
            :op3 (s10kx / 造-01 :ARG1 (s10kou / 口业))
            :op4 (s10l / 祸延-00 :ARG1 (s10sz / 子孙)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11e / 宣布-01
    :ARG0 (s11a / and
        :op1 (s11zh / individual-person :name (s11zn / name :op1 "张维倩")
            :ARG1-of (have-org-role-91
                :ARG2 (s11dp / political-party :name (s11dpn / name :op1 "民主" :op2 "进步" :op3 "党"))
                :ARG3 (s11zr / 总召)))
        :op2 (s11yy / 议员 :quant 28))
    :ARG1 (s11j / 捐出-01
        :ARG0 s11a
        :ARG1 (s11sal / 薪资 :quant 2000 :unit (s11yuan / 元) :mod (s11em / 每人))
        :ARG2 (s11tot / monetary-quantity :quant 5.6 :unit (万元)))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 对比-01
        :ARG0 (s12w / individual-person :name (s12wn / name :op1 "王如意"))
        :ARG1 (s12c / 捐-01
            :ARG0 (s12z / 职员 :mod (s12jm / 金门县) :mod (s12qt / 全体))
            :ARG1 (s12sal / 薪资 :mod (s12ri / 一日))
            :aspect performance)
        :aspect performance)
    :op2 (s12d / 称-02
        :ARG0 s12w
        :ARG1 (s12e / 离谱-01
            :ARG1 (s12am / 金额 :quant 5.6 :unit (万元)))
        :aspect performance)
    :op3 (s12f / 质疑-01
        :ARG0 (s12pub / 公众)
        :ARG1 (s12mo / 道德 :mod (s12le / 勒索))
        :aspect performance)
    :op4 (s12g / 引用-01
        :ARG0 (s12net / 网民)
        :ARG1 (s12yl / 言论 :ARG0-of? (s12ky / 批评-01)
            :possessor (s12kwz / individual-person :name (s12kwn / name :op1 "柯文哲"))
            :temporal (s12tp / 任内 :op1 (s12tpc / 市长 :mod (s12tpm / 台北市))))
        :aspect performance)
    :op5 (s12h / 贪污-01 :polarity - :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 称-02
    :ARG0 (s13z / individual-person :name (s13zn / name :op1 "张启楷"))
    :ARG1 (s13and / and
        :op1 (s13c / 捐-01
            :ARG0 (s13p / person :refer-number singular)
            :ARG1 (s13q / 多少)
            :aspect performance)
        :op2 (s13i / identity-91
            :ARG1 (s13x / 心意 :quant 1)
            :aspect state)
        :op3 (s13m / identity-91
            :ARG1 (s13wt / 问题 :mod (s13ms / 没有))
            :ARG2 (s13ml / 多少)
            :polarity -
            :aspect state)
        :op4 (s13n / 一心-01
            :ARG0 (s13tw / person :refer-number plural :mod (s13tai / 台湾))
            :ARG1 (s13wu / 大家)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1e)
               (document-creation-time :overlap s2x)
               (s2x :overlap s2loc)
               (s2x :overlap s2mag)
               (s2x :overlap s2dep)
               (s2x :overlap s2obs)
               (document-creation-time :before s3p)
               (s3p :overlap s3t)
               (document-creation-time :before s4d)
               (s4d :overlap s4c)
               (s4c :overlap s4r1)
               (s4c :overlap s4r2)
               (s4c :overlap s4r3)
               (s4c :overlap s4r4)
               (s4c :overlap s4cl)
               (s4c :overlap s4bd)
               (s4c :overlap s4dam)
               (s4c :overlap s4hd)
               (document-creation-time :before s5s)
               (s5s :overlap s5sh)
               (document-creation-time :before s5j)
               (document-creation-time :before s6c)
               (document-creation-time :before s7f)
               (s7f :overlap s7i)
               (document-creation-time :overlap s8c)
               (document-creation-time :before s9d)
               (s9d :overlap s9a)
               (document-creation-time :before s10b)
               (s10b :after s10c)
               (s10b :before s10d)
               (s10d :before s10e)
               (s10e :overlap s10t)
               (document-creation-time :before s11d)
               (s11d :overlap s11e)
               (s11e :overlap s11j)
               (document-creation-time :before s12b)
               (s12b :overlap s12c)
               (s12b :overlap s12d)
               (s12b :overlap s12f)
               (s12b :overlap s12g)
               (s12b :overlap s12h)
               (document-creation-time :overlap s13a)
               (s13a :overlap s13c)
               (s13a :overlap s13i)
               (s13a :overlap s13m)
               (s13a :overlap s13n))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s2x)
            (author :full-affirmative s2loc)
            (author :full-affirmative s2mag)
            (author :full-affirmative s2dep)
            (author :full-affirmative s2obs)
            (author :full-affirmative s3p)
            (author :full-affirmative s4c)
            (author :full-affirmative s4cl)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4dam)
            (author :full-affirmative s4hd)
            (author :full-affirmative s5s)
            (author :full-affirmative s5j)
            (author :full-affirmative s5sh)
            (author :full-affirmative s6c)
            (author :full-affirmative s6in)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s8c)
            (author :full-affirmative s9a)
            (author :full-affirmative s10b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10d)
            (author :full-affirmative s10e)
            (author :full-affirmative s10t)
            (author :full-affirmative s11e)
            (author :full-affirmative s11j)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12d)
            (author :full-affirmative s12f)
            (author :full-affirmative s12g)
            (author :full-negative s12h)
            (author :full-affirmative s13a)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :partial-negative s13m)
            (author :full-affirmative s13n))
    :coref ((s1c :same-entity s2cty)
            (s1q :same-event s2eq1)
            (s1q :same-event s4q)
            (s1q :same-event s5ev)
            (s1q :same-event s6eq)
            (s9f :same-entity s10f)
            (s12z :same-entity s13z)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲-00; 逆冲-00; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :time h07m58m09s; h07m58m09s
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and; and :op1 location; location; location :direction 北; 北; location :unit 度 ... (54 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect performance; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经 ... (26 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: and :op1 发布-01; 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 警报 :mod 级; 级; 级 :mod 国家; 国家; and :op2 identity-91; identity-91; identity-91 :ARG1 警报; identity-91 :ARG2 and; and ... (5 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; and :op1 罹难-01; 罹难-01; 罹难-01 :ARG1 人; 人 :quant 17; 罹难-01 :aspect performance; and :op2 受伤-01; 受伤-01; 受伤-01 :ARG1 人; 人 :quant 1155 ... (32 more)
  you have, the gold does not: 地震 :mod 该; 该; and :op1 罹难-00; 罹难-00; 罹难-00 :ARG1 person; person; person :quant 17; person :unit 人; 罹难-00 :aspect performance; and :op2 受伤-00; 受伤-00; 受伤-00 :ARG1 person; person; person :quant 1155 ... (42 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; 系统 :mod 捷运; 捷运; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度 ... (25 more)
  you have, the gold does not: and :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; and :op1 北回线; 北回线; 北回线 :mod None; None; 系统 :mod None; None; 停驶-00 :mod 一度; 停驶-00 :mod 全面; 停驶-00 :cause 适逢-01; 适逢-01 :ARG0 时; 发生-01 :aspect performance ... (24 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: name :op1 "中横公路"; name :op1 "苏花公路"; 影响-01 :aspect performance
  you have, the gold does not: name :op1 "中横"; name :op2 "公路"; name :op1 "苏花"; name :op2 "公路"
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; name :op1 "台湾"; 发生-01 :temporal 过去50年间; 过去50年间 ... (7 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :mod 规模; 规模; 达到-01 :ARG0 规模; 达到-01; 达到-01 :ARG1 at-least; at-least; at-least :op1 seismic-quantity; seismic-quantity :unit 级; 级; 达到-01 :aspect state; 发生-01 :temporal 间; 间 ... (8 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-00; 争议-00 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; county; county :name name; 委员 :mod 立法; 立法; 贴出-01 :place platform; platform; platform :name name ... (20 more)
  you have, the gold does not: political-party :part individual-person; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "县"; have-org-role-91 :ARG3 立法委员; 立法委员; 状况 :mod 自家; 自家; 贴出-01 :medium product; product; product :name name ... (23 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; identity-91 :ARG2 民脂民膏; 民脂民膏; identity-91 :mod 都; 都; 批评-01 :temporal 后 ... (53 more)
  you have, the gold does not: and :op1 接受-01; 访问-01 :ARG1 individual-person; 访问-01 :aspect performance; 接受-01 :temporal date-entity; 接受-01 :aspect performance; and :op2 移除-00; 移除-00; 移除-00 :ARG0 individual-person; 移除-00 :ARG1 视频; 移除-00 :temporal 随后; 随后; 移除-00 :aspect performance; and :op3 发布-01; and :op4 批评-01 ... (26 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party ... (14 more)
  you have, the gold does not: 宣布-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-party; name :op2 "议会"; name :op3 "民主"; name :op4 "进步"; name :op5 "党"; name :op6 "党团"; have-org-role-91 :ARG3 总召 ... (17 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op2 "办公室"; name :op3 "主任" ... (80 more)
  you have, the gold does not: and :op1 进行-01; 进行-01 :ARG0 individual-person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :possessor individual-person; government-organization :part 办公室; have-org-role-91 :ARG3 主任; 主任; have-org-role-91 :aspect state; 进行-01 :ARG1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; 对比-01 :ARG1 捐出-01; 捐出-01 ... (83 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 多少 ... (16 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 捐出-01; 捐出-01; 捐出-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐出-01 :ARG1 umr-unknown; umr-unknown; 捐出-01 :temporal 节骨眼; 节骨眼 :mod 这 ... (24 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)) ... (61 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :overlap 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :before 观测-01(s2)); (显示-01(s2) :before 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (date-entity(s1) :overlap date-entity(s3)); (date-entity(s1) :overlap date-entity(s3)); (date-entity(s1) :overlap 期间(s3)); (期间(s3) :overlap 发布-01(s3)); (date-entity(s3) :overlap 发布-01(s3)); (发布-01(s3) :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-00(s4)); (造成-01(s4) :overlap 受伤-00(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap have-degree-91(s4)) ... (102 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 发生-01 :place county; name :op1 "花莲"; country-region :part county; country-region; country-region :name name; name; county :mod 近海; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58; h07m58
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (47 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66 ... (29 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :temporal 期间; 期间; 期间 :op1 地震; 地震; 发布-01 :time and; and ... (7 more)
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 警报 :mod 国家; 国家; 警报 :mod 级; 级; 发布-01 :mod 共; 共; 发布-01 :temporal date-entity; date-entity :dayperiod 上午; 上午; date-entity :time h07m58 ... (1 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; and :op1 罹难-01; 罹难-01 :ARG1 人; 罹难-01 :aspect performance; and :op2 受伤-01; 受伤-01 :ARG1 人; 受伤-01 :aspect performance; and :op3 留置-01; 留置-01 :aspect performance; and :op4 失联-01 ... (27 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; and :op1 人; 罹难-01 :ARG0 人; and :op2 人; 受伤-01 :ARG0 人; and :op3 人; and :op4 人; 失联-00 :ARG0 人; 失联-00; date-entity :time h11m45; h11m45; and :op2 or ... (22 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 启动-01 :ARG1 and; and ... (19 more)
  you have, the gold does not: and :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; and :op1 北回线; 北回线; 北回线 :mod 台铁; 台铁; 停驶-00 :mod 一度; 停驶-00 :mod 全面; 停驶-00 :temporal 适逢-01; 适逢-01 :ARG0 地震; 时段 :mod 通勤; 通勤 :mod 高峰; 停驶-00 :aspect performance ... (2 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: name :op1 "中横公路"; name :op1 "苏花公路"; 影响-01 :aspect performance
  you have, the gold does not: name :op1 "中横"; name :op2 "公路"; name :op1 "苏花"; name :op2 "公路"; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; 1; 地震 :mod seismic-quantity; seismic-quantity ... (3 more)
  you have, the gold does not: 发生-01 :ARG0 country-region; country-region; country-region :name name; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG2 seismic-quantity; seismic-quantity :unit 级; 级; seismic-quantity :mod 以上; 发生-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 年 ... (4 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; county; county :name name; name :op1 "花莲"; have-org-role-91 :aspect state ... (35 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; None :ARG3 委员; 状况 :mod 自家; 自家; 贴出-01 :ARG2 product; product; product :name name; 贴出-01 :temporal date-entity
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 收礼-01 :aspect performance; and :op2 identity-91 ... (58 more)
  you have, the gold does not: and :op1 发布-01; 发布-01 :temporal 后; and :op2 批评-01; 网友 :mod 大批; 大批; 收礼-01 :mod 手软; and :op2 民脂民膏; 批评-01 :ARG2 person; person :refer-person 3rd; person :refer-number singular; and :op3 移除-00; 移除-00; 移除-00 :ARG0 person; 移除-00 :ARG1 视频 ... (19 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name ... (13 more)
  you have, the gold does not: 宣布-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; None :ARG1 individual-person; None; None :ARG2 political-party; None :ARG3 总召; and :op2 议员; 捐出-01 :ARG0 and; 薪资 :mod 每人; 捐出-01 :ARG2 monetary-quantity; monetary-quantity :unit None ... (5 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "台湾"; name :op2 "民众"; name :op3 "党"; name :op4 "立法" ... (112 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; 对比-01 :ARG1 捐-01; 捐-01 :ARG0 职员; 职员; 职员 :mod 金门县; 金门县; 职员 :mod 全体; 全体; 薪资 :mod 一日; 一日; 对比-01 :aspect performance; and :op2 称-02 ... (18 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼; 节骨眼 :op1 救灾; 救灾 ... (15 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; and :op1 捐-01; person :refer-number singular; 捐-01 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 心意; identity-91 :aspect state; and :op3 identity-91; identity-91; identity-91 :ARG1 问题; 问题 :mod 没有 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)) ... (69 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :overlap 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (county(s1) :same-entity county(s2)); (地震(s1) :same-event 地震(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :overlap date-entity(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap have-degree-91(s4)); (author :full-affirmative have-degree-91(s4)); (地震(s1) :same-event 地震(s4)); (document-creation-time :before 停驶-00(s5)); (停驶-00(s5) :overlap 适逢-01(s5)); (document-creation-time :before 启动-01(s5)) ... (35 more)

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
(s1r / and
    :op1 (s1a / 批准-02
        :ARG0 (s1f / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1o / religious-organization
                    :name (s1on / name :op1 "天主教"))
                :ARG3 (s1t / 教宗)))
        :ARG1 (s1p / 神父)
        :ARG2 (s1b / 祝福-01
            :ARG0 s1p
            :ARG1 (s1c / 伴侣
                :mod (s1d0 / 同性)
                :ARG1-of (s1x / 结合-00 :aspect state))
            :aspect activity)
        :aspect performance)
    :op2 (s1g / 认为-01
        :ARG0 s1f
        :ARG1 (s1e / 受到-01
            :ARG0 (s1q / person :refer-person 3rd :refer-number plural)
            :ARG1 (s1k / 考究-00 :mod (s1m / 道德))
            :temporal (s1sh / 时 :op1 (s1d1 / 获得-01
                :ARG0 s1q
                :ARG1 (s1an / and
                    :op1 (s1en / 恩典 :mod (s1sh3 / 上帝))
                    :op2 (s1ci / 慈爱))
                :aspect performance))
            :polarity -
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG1 (s2a / 重申-01
        :ARG0 (s2f / individual-person :name (s2n / name :op1 "方济各"))
        :ARG1 (s2i / identity-91
            :ARG1 (s2m / 婚姻)
            :ARG2 (s2c0 / 之间
                :op1 (s2c1 / 男 :quant 1)
                :op2 (s2c2 / 女 :quant 1))
            :aspect state)
        :aspect performance)
    :ARG2 (s2and / and
        :op1 (s2j / 进行-01
            :polarity -
            :ARG1 (s2ce / 仪式 :mod (s2bl / 祝福-01 :aspect activity))
            :companion (s2cu / 结合-00 :mod (s2mi / 民事) :aspect state)
            :mod (s2tg / 同时)
            :aspect activity)
        :op2 (s2o / 出现-01
            :polarity -
            :ARG1 (s2fs / and
                :op1 (s2fs2 / 服饰 :mod (s2wed / 婚礼))
                :op2 (s2sx / 手势))
            :mod (s2ya / 亦)
            :aspect state)))

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3f / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG2 (s3o / religious-organization :name (s3on / name :op1 "天主教"))
                :ARG3 (s3t / 教宗)))
        :ARG1 (s3b / 允许-01
            :ARG1 (s3p / 神父)
            :ARG2 (s3c / 祝福-01
                :ARG0 s3p
                :ARG1 (s3pc / 伴侣 :mod (s3d0 / 同性))
                :aspect activity)
            :mod (s3q / 情况 :mod (s3m / 某些))
            :aspect performance)
        :aspect performance)
    :op2 (s3d / 具有-01
        :ARG0 (s3th / thing :mod (s3zh / 这))
        :ARG1 (s3yi / 意义 :mod (s3zy / 重要))
        :experiencer (s3sh / 社区
            :mod (s3xa / 同性恋)
            :part-of (s3tc / religious-organization
                :name (s3tcn / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4v / country :name (s4vn / name :op1 "梵蒂冈"))
    :ARG1 (s4r / but-91
        :ARG1 (s4b / 允许-01
            :ARG1 (s4p / 神父)
            :ARG2 (s4c / 祝福-01
                :ARG0 s4p
                :ARG1 (s4pc / and
                    :op1 (s4pc1 / 伴侣 :mod (s4d / 同性))
                    :op2 (s4pc2 / 伴侣 :mod (s4nt / 传统 :polarity -)))
                :aspect activity)
            :mod (s4q / 情况 :mod (s4m / 某些))
            :aspect performance)
        :ARG2 (s4and / and
            :op1 (s4e / 成为-00
                :polarity -
                :ARG1 (s4th / thing :mod (s4zh / 这))
                :ARG2 (s4pt / 一部分
                    :part-of (s4rt / 仪式 :mod (s4jt / 教堂) :mod (s4zs / 正式)))
                :mod (s4ye / 也)
                :aspect state)
            :op2 (s4lx / 联系-01
                :polarity -
                :ARG0 s4th
                :ARG1 (s4or / or
                    :op1 (s4jj / 结合-00 :mod (s4mi / 民事) :aspect state)
                    :op2 (s4hl / 婚礼))
                :mod (s4ye2 / 也)
                :aspect state))))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5a / 批准-01
        :ARG0 (s5f / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG2 (s5o / religious-organization :name (s5on / name :op1 "天主教"))
                :ARG3 (s5t / 教宗)))
        :ARG1 (s5w / 文件
            :ARG1-of (s5e / 发布-01
                :ARG0 (s5v / country :name (s5vn / name :op1 "梵蒂冈"))))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5ann / 宣布-01
        :ARG0 s5f
        :ARG1 (s5ch / 变化 :mod (s5zh / 这) :quant 1)
        :aspect performance)
    :op3 (s5zq / or
        :op1 (s5zz / 阻止-01
            :polarity -
            :ARG0 (s5pp / person :refer-number plural)
            :ARG1 (s5jc / 接触-01
                :ARG0 (s5jh / 教会)
                :ARG1 (s5pl / 人
                    :ARG0-of (s5xq / 寻求-01
                        :ARG1 (s5bh / 帮助-01 :ARG0 (s5ss / 上帝))
                        :instrument (s5bl / 祝福-01 :mod (s5jd / 简单) :aspect activity)
                        :mod (s5gc / 情况 :mod (s5gz / 各种))
                        :aspect performance))
                :aspect activity)
            :aspect state)
        :op2 (s5jj / 禁止-01
            :polarity -
            :ARG0 s5pp
            :ARG1 s5jc
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6v / country :name (s6vn / name :op1 "梵蒂冈"))
    :ARG1 (s6r / but-91
        :ARG1 (s6c / 成为-00
            :ARG1 (s6th / thing :mod (s6zh / 这))
            :ARG2 (s6bz / 标志
                :mod (s6and / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6sh / 上帝)
                        :ARG1 (s6all / 人 :mod (s6suo / 所有))
                        :aspect habitual)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 (s6all2 / 人 :mod (s6suo2 / 所有))
                        :aspect habitual)))
            :aspect state)
        :ARG2 (s6zz2 / 指出-01
            :ARG0 (s6wd / 文件 :mod (s6gw / 该))
            :ARG1 (s6bd / 做出-01
                :ARG0 (s6p / 神父)
                :ARG1 (s6jd / 决定)
                :manner (s6jz / 基础 :mod (s6zu / 逐案))
                :aspect performance)
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7v / country :name (s7vn / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG0 s7v
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7c / 之间
            :op1 (s7c1 / 男 :quant 1)
            :op2 (s7c2 / 女 :quant 1))
        :mod (s7r / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8f / individual-person
        :name (s8n / name :op1 "费尔南德斯" :op2 "Víctor" :op3 "Manuel" :op4 "Fernández")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / government-organization :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 (s8t / 部长))
        :ARG1-of (s8h2 / have-org-role-91
            :ARG2 (s8c / religious-organization :name (s8cn / name :op1 "天主教"))
            :ARG3 (s8zj / 主教 :mod (s8zz3 / 总))))
    :ARG1 (s8b / 坚定-01
        :ARG1 (s8s / 声明 :mod (s8x / 新))
        :topic (s8j / 教义 :mod (s8k / 传统))
        :mod (s8r / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9a / 根据-00
        :ARG1 (s9sn / 声明 :mod (s9zh / 这))
        :aspect state)
    :op2 (s9d / 要求-02
        :polarity -
        :ARG1 (s9p / 人 :mod (s9nx / 那些)
            :ARG0-of (s9j / 接受-01
                :ARG1 (s9cf / 祝福-01 :aspect activity)
                :aspect performance))
        :ARG2 (s9e / 达到-01
            :ARG0 s9p
            :mod (s9sx / 事先)
            :ARG1 (s9and2 / and
                :op1 (s9wd / 完美 :mod (s9dz / 道德))
                :op2 (s9fx / 分析-00 :mod (s9q / 彻底) :mod (s9dz2 / 道德)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10v / country :name (s10vn / name :op1 "梵蒂冈"))
    :ARG1 (s10h / have-cause-91
        :ARG1 (s10b / 祝福-01
            :ARG0 (s10p / 神父)
            :ARG1 (s10sm / 婚姻 :mod (s10tx / 同性))
            :polarity -
            :aspect activity)
        :ARG2 (s10c / 祝福-01
            :ARG0 (s10gs / 上帝)
            :ARG1 (s10zh / 罪恶)
            :polarity -
            :aspect activity))
    :temporal (s10d / date-entity :year 2021)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11rt / and
    :op1 (s11i / identity-91
        :ARG1 (s11bl / 祝福-01 :aspect state)
        :ARG2 (s11lb / 仪式
            :mod (s11lb2 / 礼拜)
            :mod (s11or / or
                :op1 (s11qd / 祈祷-00 :aspect activity)
                :op2 (s11qq / 祈求-00 :aspect activity)))
        :place (s11tj / 天主教堂)
        :aspect state)
    :op2 (s11e / 执行-01
        :ARG0 (s11p / 神父)
        :ARG1 s11bl
        :mod (s11tt / 通常)
        :aspect habitual)
    :op3 (s11r2 / 请求-01
        :ARG1 (s11gd / 上帝)
        :ARG2 (s11bh / 表示-02
            :ARG0 s11gd
            :ARG1 (s11rc / 仁慈)
            :ARG2 (s11bp / or
                :op1 (s11bp1 / 人 :ARG1-of (s11bp2 / 祝福-01 :aspect activity))
                :op2 (s11rm / 人民)))
        :aspect performance)
    :op4 (s11but / but-91
        :ARG1 (s11g / 改变-01
            :polarity -
            :ARG0 s11tj
            :ARG1 (s11fl / 立场 :mod (s11jb / 基本) :possessor s11tj)
            :aspect performance)
        :ARG2 (s11th / 表明-01
            :ARG2 (s11dd / thing :mod (s11zh / 这))
            :ARG1 (s11zz / 缓和-01
                :ARG1 (s11lz / 立场
                    :possessor s11tj
                    :topic (s11wt / 问题 :mod (s11zh2 / 这个)))
                :mod (s11yd / 一定)
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12a / 当选-01
        :ARG0 (s12f / individual-person :name (s12n / name :op1 "方济各"))
        :ARG1 (s12t / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12b / 试图-01
        :ARG0 s12f
        :ARG1 (s12e / 吸引-02
            :ARG0 (s12c / 改变-01
                :ARG0 s12f
                :ARG1 (s12dy / 教义 :mod (s12mr / 道德) :mod (s12mo / 某些))
                :aspect performance)
            :ARG1 (s12g / 群体 :mod (s12xb / 性) :mod (s12sh / 少数))
            :ARG2 (s12j / 进入-01
                :ARG0 s12g
                :ARG1 (s12jh / 教会)
                :aspect performance)
            :aspect performance)
        :mod (s12yz / 一直)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13r / but-91
    :ARG1 (s13a / 教导-01
        :ARG0 (s13c0 / 教会)
        :ARG1 (s13z / 者 :mod (s13yx / 同性恋))
        :ARG2 (s13e / identity-91
            :polarity -
            :ARG1 (s13g / 吸引-00 :ARG0 (s13h / 同性) :aspect state)
            :ARG2 (s13w / 罪)
            :aspect state)
        :mod (s13lu / 例如)
        :aspect habitual)
    :ARG2 (s13x / identity-91
        :ARG1 (s13y / 性行为 :mod (s13h2 / 同性))
        :ARG2 (s13w2 / 罪)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1a :overlap s1b)
               (s1a :overlap s1g)
               (s1a :overlap s1x)
               (s1g :overlap s1e)
               (s1e :overlap s1d1)
               (document-creation-time :before s2a)
               (s2a :overlap s2i)
               (s2a :overlap s2bl)
               (s2a :overlap s2j)
               (s2a :overlap s2o)
               (s2a :overlap s2cu)
               (document-creation-time :before s3a)
               (s3a :overlap s3b)
               (s3b :overlap s3c)
               (s3a :overlap s3d)
               (document-creation-time :before s4a)
               (s4a :overlap s4b)
               (s4b :overlap s4c)
               (s4a :overlap s4e)
               (s4a :overlap s4lx)
               (document-creation-time :before s5d)
               (s5d :overlap s5a)
               (s5a :overlap s5ann)
               (s5a :before s5e)
               (s5ann :overlap s5zz)
               (s5zz :overlap s5jj)
               (s5zz :overlap s5jc)
               (s5jc :overlap s5xq)
               (s5xq :overlap s5bh)
               (s5xq :overlap s5bl)
               (document-creation-time :before s6a)
               (s6a :overlap s6c)
               (s6c :overlap s6hy)
               (s6c :overlap s6jn)
               (s6a :overlap s6zz2)
               (s6zz2 :overlap s6bd)
               (document-creation-time :before s7a)
               (s7a :overlap s7b)
               (document-creation-time :before s8a)
               (s8a :overlap s8b)
               (document-creation-time :overlap s9d)
               (s9d :overlap s9a)
               (s9d :overlap s9j)
               (s9j :overlap s9cf)
               (s9d :overlap s9e)
               (s9e :overlap s9fx)
               (document-creation-time :before s10d)
               (s10d :overlap s10a)
               (s10a :overlap s10b)
               (s10a :overlap s10c)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11bl)
               (s11i :overlap s11e)
               (s11i :overlap s11r2)
               (s11i :overlap s11bh)
               (s11i :overlap s11qd)
               (s11i :overlap s11qq)
               (s11th :before s11g)
               (s11th :overlap s11zz)
               (document-creation-time :before s12d)
               (s12d :overlap s12a)
               (s12a :overlap s12b)
               (s12b :overlap s12c)
               (s12b :overlap s12e)
               (s12e :overlap s12j)
               (document-creation-time :overlap s13a)
               (s13a :overlap s13e)
               (s13a :overlap s13g)
               (s13a :overlap s13x))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1b)
            (author :full-affirmative s1g)
            (author :full-negative s1e)
            (author :full-affirmative s1d1)
            (author :full-affirmative s1x)
            (author :full-affirmative s2a)
            (author :full-affirmative s2i)
            (author :full-affirmative s2bl)
            (author :full-negative s2j)
            (author :full-negative s2o)
            (author :full-affirmative s2cu)
            (author :full-affirmative s3a)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3d)
            (author :full-affirmative s4a)
            (author :full-affirmative s4b)
            (author :full-affirmative s4c)
            (author :full-negative s4e)
            (author :full-negative s4lx)
            (author :full-affirmative s5a)
            (author :full-affirmative s5e)
            (author :full-affirmative s5ann)
            (author :full-negative s5zz)
            (author :full-negative s5jj)
            (author :full-affirmative s5jc)
            (author :neutral-affirmative s5xq)
            (author :full-affirmative s5bh)
            (author :full-affirmative s5bl)
            (author :full-affirmative s6a)
            (author :full-affirmative s6c)
            (author :full-affirmative s6hy)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6zz2)
            (author :full-affirmative s6bd)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8b)
            (author :full-affirmative s9a)
            (author :full-negative s9d)
            (author :full-affirmative s9j)
            (author :full-affirmative s9cf)
            (author :full-affirmative s9e)
            (author :full-affirmative s9fx)
            (author :full-affirmative s10a)
            (author :full-negative s10b)
            (author :full-negative s10c)
            (author :full-affirmative s11i)
            (author :full-affirmative s11bl)
            (author :full-affirmative s11e)
            (author :full-affirmative s11r2)
            (author :full-affirmative s11bh)
            (author :full-affirmative s11qd)
            (author :full-affirmative s11qq)
            (author :full-negative s11g)
            (author :full-affirmative s11th)
            (author :full-affirmative s11zz)
            (author :full-affirmative s12a)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-affirmative s12j)
            (author :full-affirmative s13a)
            (author :full-negative s13e)
            (author :full-affirmative s13g)
            (author :full-affirmative s13x))
    :coref ((s1f :same-entity s2f)
            (s2f :same-entity s3f)
            (s3f :same-entity s5f)
            (s5f :same-entity s12f)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s6p)
            (s6p :same-entity s10p)
            (s10p :same-entity s11p)
            (s1c :same-entity s3pc)
            (s3pc :same-entity s4pc1)
            (s5w :same-entity s6wd)
            (s8s :same-entity s9sn)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1r / have-org-role-91
                :ARG2 (s1o / religious-organization :name (s1on / name :op1 "天主教"))
                :ARG3 (s1t / 教宗)))
        :ARG1 (s1g / 祝福-01
            :ARG0 (s1sh / 神父)
            :ARG1 (s1c / 伴侣
                :mod (s1x / 同性)
                :ARG1-of (s1j / 结合-02 :aspect performance))
            :aspect performance)
        :aspect performance)
    :op2 (s1k / 认为-01
        :ARG0 s1p
        :ARG1 (s1bt / 受到-01
            :polarity -
            :ARG0 s1c
            :ARG1 (s1kk / 考究 :mod (s1dd / 道德))
            :temporal (s1sh2 / 时 :op1 (s1h / 获得-01
                :ARG0 s1c
                :ARG1 (s1en / and
                    :op1 (s1en2 / 恩典 :mod (s1sg / 上帝))
                    :op2 (s1ci / 慈爱))
                :aspect performance))
            :aspect performance)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG1 (s2r / 重申-01
        :ARG0 (s2p / person :name (s2n / name :op1 "方济各"))
        :ARG1 (s2e / identity-91
            :ARG1 (s2m / 婚姻 :mod (s2o / 只))
            :ARG2 (s2z / 之间 :op1 (s2nan / 男 :quant 1) :op2 (s2nv / 女 :quant 1))
            :aspect state)
        :aspect performance)
    :ARG2 (s2a / and
        :op1 (s2j / 进行-01
            :polarity -
            :ARG1 (s2jh / 仪式 :mod (s2zf / 祝福-01 :aspect performance))
            :companion (s2mx / 结合-02 :mod (s2ms / 民事) :aspect performance)
            :mod (s2tt / 同时)
            :aspect performance)
        :op2 (s2cz / 出现-01
            :polarity -
            :mod (s2yi / 亦)
            :ARG1 (s2fs / and
                :op1 (s2fu / 服饰 :mod (s2hl / 婚礼))
                :op2 (s2sh / 手势))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3p / person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3r / have-org-role-91
                :ARG2 (s3o / religious-organization :name (s3on / name :op1 "天主教"))
                :ARG3 (s3t / 教宗)))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3sh / 神父)
            :ARG2 (s3bl / 祝福-01
                :ARG0 s3sh
                :ARG1 (s3c / 伴侣 :mod (s3x / 同性))
                :place (s3q / 情况 :mod (s3qq / 某些))
                :aspect process)
            :aspect state)
        :aspect performance)
    :op2 (s3dz / 具有-01
        :ARG0 s3y
        :ARG1 (s3yi / 意义 :mod (s3zy / 重要))
        :affectee (s3sq / 社区
            :mod (s3tq / 同性恋)
            :part-of (s3tc / religious-organization
                :name (s3tc2 / name :op1 "天主教会")
                :mod (s3lm / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4b / 表示-01
    :ARG0 (s4v / country :name (s4vn / name :op1 "梵蒂冈"))
    :ARG1 (s4bu / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4sh / 神父)
            :ARG2 (s4z / 祝福-01
                :ARG0 s4sh
                :ARG1 (s4and / and
                    :op1 (s4pt / 伴侣 :mod (s4tg / 同性))
                    :op2 (s4ft / 伴侣 :mod (s4ftr / 传统 :polarity -)))
                :place (s4q / 情况 :mod (s4qq / 某些))
                :aspect process)
            :aspect state)
        :ARG2 (s4f / and
            :op1 (s4bf / 成为-01
                :polarity -
                :ARG0 (s4zh / thing :refer-number singular)
                :ARG1 (s4bf2 / 部分 :part-of (s4ys / 仪式 :mod (s4jt / 教堂) :mod (s4zs / 正式)))
                :aspect state)
            :op2 (s4lx / 联系-01
                :polarity -
                :mod (s4ye / 也)
                :ARG0 s4zh
                :ARG1 (s4or / or
                    :op1 (s4mj / 结合-02 :mod (s4ms / 民事) :aspect state)
                    :op2 (s4hl / 婚礼))
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5r / have-org-role-91
                :ARG2 (s5o / religious-organization :name (s5on / name :op1 "天主教"))
                :ARG3 (s5t / 教宗)))
        :ARG1 (s5f / 发布-01
            :ARG0 (s5vat / country :name (s5vn / name :op1 "梵蒂冈"))
            :ARG1 (s5wj / 文件 :quant 1 :unit (s5u / 份))
            :aspect performance)
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5c / 宣布-01
        :ARG0 s5p
        :ARG1 (s5ch / 变化 :mod (s5zh / 这))
        :aspect performance)
    :op3 (s5or / or
        :op1 (s5zz / 阻止-01
            :polarity -
            :ARG0 (s5pp / person :refer-number plural)
            :ARG1 (s5jc / 接触-01
                :ARG0 (s5jh / 教会)
                :ARG1 (s5ren / 人
                    :ARG0-of (s5xq / 寻求-01
                        :ARG1 (s5bz / 帮助 :mod (s5sd / 上帝))
                        :manner (s5jb / 祝福-01 :mod (s5jd / 简单) :aspect performance)
                        :place (s5cq / 情况 :mod (s5gg / 各种))
                        :aspect performance))
                :aspect performance)
            :aspect performance)
        :op2 (s5jj / 禁止-01 :polarity - :ARG0 s5pp :ARG1 s5jc :aspect performance)))

# ::snt 6
# sentence level graph:
(s6b / 表示-01
    :ARG0 (s6v / country :name (s6vn / name :op1 "梵蒂冈"))
    :ARG1 (s6bu / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6zh / thing :refer-number singular)
            :ARG1 (s6bz / 标志
                :mod (s6a / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6sd / 上帝)
                        :ARG1 (s6rn / 人 :mod (s6sy / 所有))
                        :aspect performance)
                    :op2 (s6jn / 接纳-00
                        :ARG0 (s6td / 天主)
                        :ARG1 (s6rn2 / 人 :mod (s6sy2 / 所有))
                        :aspect performance)))
            :aspect state)
        :ARG2 (s6zi / 指出-01
            :ARG0 (s6wj / 文件 :mod (s6gw / 该))
            :ARG1 (s6mu / 做出-01
                :ARG0 (s6sh / 神父)
                :ARG1 (s6jd / 决定)
                :place (s6jt / 基础 :mod (s6zi2 / 逐案))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7v / country :name (s7vn / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视-02
        :ARG0 s7v
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7z / 之间 :op1 (s7nan / 男 :quant 1) :op2 (s7nv / 女 :quant 1))
        :mod (s7rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯" :op2 "Víctor" :op3 "Manuel" :op4 "Fernández")
        :ARG1-of (s8r / have-org-role-91
            :ARG2 (s8o / government-organization :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 (s8t / 部长))
        :ARG1-of (s8r2 / have-org-role-91
            :ARG3 (s8t2 / 主教 :mod (s8t3 / 总))))
    :ARG1 (s8jd / 坚定-01
        :ARG0 (s8sm / 声明 :mod (s8nw / 新))
        :mod (s8rs / 仍然)
        :topic (s8jiao / 教义
            :mod (s8cc / 传统)
            :topic (s8hn / 婚姻)
            :possessor (s8jh / 教会))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 要求-02
    :polarity -
    :ARG1 (s9p / person
        :refer-number plural
        :mod (s9n / 那些)
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9b / 祝福-01 :aspect performance)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (s9and / and
            :op1 (s9w / 完美 :mod (s9dw / 道德))
            :op2 (s9fx / 分析 :mod (s9cc / 彻底) :mod (s9dw2 / 道德)))
        :mod (s9xs / 事先)
        :aspect performance)
    :source (s9sm / 声明 :mod (s9zf / 这))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / have-cause-91
    :ARG1 (s10b / 表示-01
        :ARG0 (s10v / country :name (s10vn / name :op1 "梵蒂冈"))
        :ARG1 (s10c / 祝福-01
            :polarity -
            :ARG0 (s10sh / 神父)
            :ARG1 (s10m / 婚姻 :mod (s10ts / 同性))
            :aspect performance)
        :temporal (s10d / date-entity :year 2021)
        :aspect performance)
    :ARG2 (s10e / 祝福-01
        :polarity -
        :ARG0 (s10g / 上帝)
        :ARG1 (s10z / 罪恶)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11r / and
    :op1 (s11b / identity-91
        :ARG1 (s11bl / 祝福-01
            :place (s11pl / 教堂 :mod (s11tj / 天主教))
            :aspect state)
        :ARG2 (s11yi / 仪式
            :quant 1
            :unit (s11u / 种)
            :mod (s11lb / 礼拜)
            :purpose (s11o / or
                :op1 (s11pd / 祈祷-01 :aspect activity)
                :op2 (s11qq / 祈求-01 :aspect activity)))
        :aspect state)
    :op2 (s11ex / 执行-01
        :ARG0 (s11sh / 神父)
        :ARG1 s11bl
        :mod (s11tt / 通常)
        :aspect habitual)
    :op3 (s11q / 请求-01
        :ARG0 s11sh
        :ARG1 (s11sd / 上帝)
        :ARG2 (s11bx / 表示-01
            :ARG0 s11sd
            :ARG1 (s11ren / 仁慈)
            :ARG2 (s11or / or
                :op1 (s11rr / 人 :ARG1-of (s11bl2 / 祝福-01 :aspect performance))
                :op2 (s11rn / 人民))
            :aspect state)
        :aspect performance)
    :op4 (s11bu / but-91
        :ARG1 (s11gb / 改变-01
            :polarity -
            :ARG0 s11pl
            :ARG1 (s11lz / 立场 :mod (s11jb / 基本) :possessor s11pl)
            :aspect performance)
        :ARG2 (s11bm / 表明-01
            :ARG2 (s11zh / thing :refer-number singular)
            :ARG1 (s11hn / 缓和-01
                :ARG1 (s11lz2 / 立场
                    :topic (s11wt / 问题 :mod (s11zz / 这个))
                    :possessor s11pl
                    :mod (s11yd / 一定))
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / person :name (s12n / name :op1 "方济各"))
        :ARG1 (s12jz / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12sh / 试图-01
        :ARG0 s12p
        :ARG1 (s12x / 吸引-02
            :ARG0 s12p
            :ARG1 (s12qs / 群体 :mod (s12sg / 少数 :mod (s12xb / 性)))
            :ARG2 (s12jr / 进入-01
                :ARG1 s12qs
                :ARG2 (s12jh / 教会))
            :manner (s12cg / 改变-01
                :ARG0 s12p
                :ARG1 (s12jy / 教义 :mod (s12mo / 道德) :mod (s12mm / 某些)))
            :aspect performance)
        :mod (s12yz / 一直)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13jd / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG1 (s13zz / 者 :mod (s13tq / 同性恋))
        :ARG2 (s13ii / identity-91
            :ARG1 (s13xy / 吸引-01 :mod (s13tw / 同性) :aspect state)
            :ARG2 (s13zb / 罪)
            :polarity -
            :aspect state)
        :aspect habitual)
    :ARG2 (s13ww / identity-91
        :ARG1 (s13xz / 性行为 :mod (s13tw2 / 同性))
        :ARG2 (s13zb2 / 罪)
        :mod (s13qu / 却)
        :aspect state)
    :mod (s13ex / 例如))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1g)
               (s1b :overlap s1j)
               (s1b :overlap s1k)
               (s1k :overlap s1bt)
               (s1bt :overlap s1h)
               (document-creation-time :overlap s2r)
               (s2r :overlap s2e)
               (s2r :overlap s2j)
               (s2j :overlap s2cz)
               (s2j :overlap s2mx)
               (s2j :overlap s2zf)
               (document-creation-time :before s3b)
               (s3b :overlap s3y)
               (s3y :overlap s3bl)
               (s3b :overlap s3dz)
               (document-creation-time :before s4b)
               (s4b :overlap s4y)
               (s4y :overlap s4z)
               (s4b :overlap s4bf)
               (s4b :overlap s4lx)
               (s4lx :overlap s4mj)
               (document-creation-time :before s5d)
               (s5d :overlap s5b)
               (s5b :before s5f)
               (s5b :overlap s5c)
               (s5b :overlap s5zz)
               (s5zz :overlap s5jj)
               (s5zz :overlap s5jc)
               (s5jc :overlap s5xq)
               (s5xq :overlap s5jb)
               (document-creation-time :before s6b)
               (s6b :overlap s6c)
               (s6b :overlap s6zi)
               (s6c :overlap s6hy)
               (s6c :overlap s6jn)
               (s6zi :overlap s6mu)
               (document-creation-time :before s7b)
               (s7b :overlap s7sh)
               (document-creation-time :before s8b)
               (s8b :overlap s8jd)
               (document-creation-time :overlap s9r)
               (s9r :overlap s9d)
               (s9r :overlap s9a)
               (s9a :overlap s9b)
               (document-creation-time :before s10d)
               (s10d :overlap s10b)
               (s10b :overlap s10c)
               (s10b :overlap s10e)
               (document-creation-time :overlap s11b)
               (s11b :overlap s11bl)
               (s11b :overlap s11ex)
               (s11b :overlap s11q)
               (s11b :overlap s11pd)
               (s11b :overlap s11qq)
               (s11b :overlap s11gb)
               (s11q :overlap s11bx)
               (s11bx :overlap s11bl2)
               (s11gb :overlap s11bm)
               (s11bm :overlap s11hn)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (s12b :overlap s12sh)
               (s12sh :overlap s12x)
               (s12x :overlap s12cg)
               (s12x :overlap s12jr)
               (document-creation-time :overlap s13jd)
               (s13jd :overlap s13ii)
               (s13jd :overlap s13ww)
               (s13ii :overlap s13xy))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1g)
            (author :full-affirmative s1j)
            (author :full-affirmative s1k)
            (author :full-negative s1bt)
            (author :full-affirmative s1h)
            (author :full-affirmative s2r)
            (author :full-affirmative s2e)
            (author :full-negative s2j)
            (author :full-affirmative s2zf)
            (author :full-affirmative s2mx)
            (author :full-negative s2cz)
            (author :full-affirmative s3b)
            (author :full-affirmative s3y)
            (author :full-affirmative s3bl)
            (author :full-affirmative s3dz)
            (author :full-affirmative s4b)
            (author :full-affirmative s4y)
            (author :full-affirmative s4z)
            (author :full-negative s4bf)
            (author :full-negative s4lx)
            (author :full-negative s4mj)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s5c)
            (author :full-negative s5zz)
            (author :full-negative s5jj)
            (author :full-negative s5jc)
            (author :neutral-affirmative s5xq)
            (author :neutral-affirmative s5jb)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6hy)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6zi)
            (author :full-affirmative s6mu)
            (author :full-affirmative s7b)
            (author :full-affirmative s7sh)
            (author :full-affirmative s8b)
            (author :full-affirmative s8jd)
            (author :full-negative s9r)
            (author :full-negative s9d)
            (author :full-affirmative s9a)
            (author :full-affirmative s9b)
            (author :full-affirmative s10b)
            (author :full-negative s10c)
            (author :full-negative s10e)
            (author :full-affirmative s11b)
            (author :full-affirmative s11bl)
            (author :full-affirmative s11ex)
            (author :full-affirmative s11q)
            (author :full-affirmative s11pd)
            (author :full-affirmative s11qq)
            (author :full-negative s11gb)
            (author :full-affirmative s11bx)
            (author :full-affirmative s11bl2)
            (author :full-affirmative s11bm)
            (author :full-affirmative s11hn)
            (author :full-affirmative s12b)
            (author :full-affirmative s12sh)
            (author :full-affirmative s12x)
            (author :full-affirmative s12cg)
            (author :full-affirmative s12jr)
            (author :full-affirmative s13jd)
            (author :full-negative s13ii)
            (author :full-affirmative s13ww)
            (author :full-affirmative s13xy))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4v :same-entity s5vat)
            (s5vat :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s5wj :same-entity s6wj)
            (s2m :same-entity s7m)
            (s3y :same-event s4y)))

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
  the gold has, you do not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 批准-01 :ARG1 祝福-01; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; 批准-01 :aspect performance; 认为-01 :ARG0 person ... (7 more)
  you have, the gold does not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 批准-02 :ARG1 神父; 批准-02 :ARG2 祝福-01; 祝福-01 :ARG1 伴侣; 结合-00 :ARG1 伴侣; 结合-00; 结合-00 :aspect state; 祝福-01 :aspect activity ... (13 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and :op1 男; 男 :quant 一; 一; and :op2 女 ... (18 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 之间 :op1 男; 男 :quant 1; 之间 :op2 女; 女 :quant 1; identity-91 :aspect state; but-91 :ARG2 and ... (12 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教"; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect activity ... (14 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 成为-01 ... (16 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect activity; 允许-01 :mod 情况; 允许-01 :aspect performance; but-91 :ARG2 and; and :op1 成为-00; 成为-00; 成为-00 :polarity - ... (25 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; 批准-02 :ARG1 文件; 文件 :unit 份; 份; 文件 :quant 1; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and ... (34 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name :op1 "天主教"; 批准-01 :ARG1 文件; name; 批准-01 :temporal date-entity; 批准-01 :aspect performance ... (22 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01; 成为-01 :ARG0 这; 成为-01 :ARG1 标志; 人 :quant 所有; 成为-01 :aspect state; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础 ... (3 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-00; 成为-00; 成为-00 :ARG1 thing; thing; thing :mod 这; 成为-00 :ARG2 标志; 人 :mod 所有; 欢迎-01 :aspect habitual; 人; 人 :mod 所有; 所有; 接纳-01 :aspect habitual ... (9 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一; 一 ... (6 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 之间 :op1 男; 男 :quant 1; 之间 :op2 女; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教 ... (15 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "Víctor"; name :op3 "Manuel"; name :op4 "Fernández"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 individual-person ... (10 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :temporal 事先; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 分析 :mod 彻底; implicit-predicate :aspect performance ... (3 more)
  you have, the gold does not: and :op1 根据-00; 根据-00; 根据-00 :ARG1 声明; 声明 :mod 这; 这; 根据-00 :aspect state; and :op2 要求-02; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect activity; 要求-02 :ARG2 达到-01; 达到-01 :mod 事先; 达到-01 :ARG1 and; and ... (6 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 祝福-01; 祝福-01 :aspect activity; have-cause-91 :ARG2 祝福-01; 祝福-01 :aspect activity; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; 执行-01 :ARG1 祝福; 请求-01 :ARG0 s11x8 ... (27 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect state; or :op1 祈祷-00; 祈祷-00; 祈祷-00 :aspect activity; or :op2 祈求-00; 祈求-00; 祈求-00 :aspect activity; identity-91 :place 天主教堂; 天主教堂; 执行-01 :ARG1 祝福-01; 执行-01 :aspect habitual; 请求-01 :ARG2 表示-02; 表示-02 ... (22 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 吸引-01 :manner 改变-01; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 改变-01; 改变-01 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 吸引-02 :aspect performance; 试图-01 :mod 一直 ... (1 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; and :op2 吸引; 吸引; 吸引 :mod 同性; contrast-91 :ARG2 identity-91; 教导-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引-00; 吸引-00; 吸引-00 :ARG0 同性; 吸引-00 :aspect state; 教导-01 :mod 例如; 例如; 教导-01 :aspect habitual; but-91 :ARG2 identity-91
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 批准-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-02(s1)); (批准-02(s1) :overlap 祝福-01(s1)); (批准-02(s1) :overlap 认为-01(s1)); (批准-02(s1) :overlap 结合-00(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :full-affirmative 批准-02(s1)); (author :full-affirmative 结合-00(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 祝福-01(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (重申-01(s2) :overlap 结合-00(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (author :full-affirmative 结合-00(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)) ... (135 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 考究 :topic 道德; 受到-01 :aspect state; 受到-01 :temporal 获得-01; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16
  you have, the gold does not: name :op1 "天主教"; 祝福-01 :ARG1 伴侣; 结合-02 :ARG1 伴侣; 结合-02; 结合-02 :aspect performance; 受到-01 :ARG0 伴侣; 考究 :mod 道德; 受到-01 :temporal 时; 时; 时 :op1 获得-01; 获得-01 :ARG0 伴侣; 恩典 :mod 上帝; 受到-01 :aspect performance
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91 :ARG2 重申-01; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and :op1 男; 男 :quant 一; 一; and :op2 女; 女 :quant 一; 一; exist-91 :ARG2 婚姻 ... (16 more)
  you have, the gold does not: but-91 :ARG1 重申-01; 重申-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; 婚姻 :mod 只; 只; identity-91 :ARG2 之间; 之间 :op1 男; 男 :quant 1; 之间 :op2 女; 女 :quant 1; identity-91 :aspect state; but-91 :ARG2 and; 进行-01 :ARG1 仪式 ... (12 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马
  you have, the gold does not: and; and :op1 宣布-01; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教"; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 情况; 祝福-01 :aspect process; and :op2 具有-01; religious-organization :part 社区; religious-organization ... (4 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1 ... (13 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 情况; 祝福-01 :aspect process; 允许-01 :aspect state; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :polarity -; 成为-01 :ARG0 thing ... (20 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG1 and; and; and :op1 变化; 变化 :quant 1; and :op3 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 person; implicit-predicate :ARG1 or ... (33 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name :op1 "天主教"; 批准-01 :ARG1 发布-01; name; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG1 变化; and :op3 or ... (24 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 人 :quant 所有; and :op2 接纳-01; 接纳-01; 接纳-01 :ARG0 天主; 接纳-01 :ARG1 人; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01 ... (5 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG0 thing; thing; thing :refer-number singular; 人 :mod 所有; 欢迎-01 :aspect performance; and :op2 接纳-00; 接纳-00; 接纳-00 :ARG0 天主; 接纳-00 :ARG1 人; 人; 人 :mod 所有 ... (11 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一; 一 ... (6 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 之间 :op1 男; 男 :quant 1; 之间 :op2 女; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教 ... (14 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "Víctor"; name :op3 "Manuel"; name :op4 "Fernández"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 individual-person ... (8 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02 :ARG1 人; 人; 接受-01 :ARG0 人; 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG0 人; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :temporal 事先; and :op2 implicit-predicate; implicit-predicate ... (5 more)
  you have, the gold does not: 要求-02 :ARG1 person; person; person :refer-number plural; person :mod 那些; 接受-01 :ARG0 person; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :ARG0 person; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析 ... (4 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :cause 祝福-01; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 表示-01; name :op1 "梵蒂冈"; 表示-01 :aspect performance; have-cause-91 :ARG2 祝福-01
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂 :mod 天主; 天主; 仪式 :mod or; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; 执行-01 :ARG1 祝福; 请求-01 :ARG0 s11x8 ... (22 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :place 教堂; 教堂 :mod 天主教; 天主教; 祝福-01 :aspect state; 仪式 :quant 1; 仪式 :unit 种; 种; 仪式 :purpose or; or :op1 祈祷-01; 祈祷-01; 祈祷-01 :aspect activity; or :op2 祈求-01; 祈求-01 ... (23 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :temporal date-entity; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01; 进入-01 :ARG1 群体; 进入-01 :ARG2 教会; 吸引-02 :manner 改变-01; 改变-01 :ARG0 person; 吸引-02 :aspect performance; 试图-01 :mod 一直 ... (1 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; and :op2 吸引; 吸引; 吸引 :mod 同性; contrast-91 :ARG2 identity-91; 教导-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引-01; 吸引-01; 吸引-01 :mod 同性; 吸引-01 :aspect state; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :mod 却; 却; but-91 :mod 例如; 例如
Document-level relations (a node is written concept(sentence))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 结合-02(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :full-affirmative 结合-02(s1)); (document-creation-time :overlap 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (进行-01(s2) :overlap 出现-01(s2)); (进行-01(s2) :overlap 结合-02(s2)); (进行-01(s2) :overlap 祝福-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-affirmative 结合-02(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)) ... (127 more)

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
(s1b / 打破-01
    :ARG0 (s1q / 降-01
        :ARG1 (s1t / 气温
            :possessor (s1c / city
                :name (s1n / name :op1 "广州" :op2 "市")))
        :manner (s1j / 急骤)
        :ARG4 (s1d / temperature-quantity :quant 3.3 :unit (s1u / 度))
        :aspect process)
    :ARG1 (s1r / 纪录
        :mod (s1jn / 近年))
    :temporal (s1sz / 随着
        :op1 (s1x / 袭击-01
            :ARG0 (s1cp / 寒潮
                :mod (s1rr / 罕见)
                :ARG1-of (s1ds / 带来-01
                    :ARG0 (s1dd / 当日
                        :mod (s1wi / 冬至))
                    :aspect performance))
            :ARG1 (s1gd / province
                :name (s1gn / name :op1 "广东"))
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2yd / 引发-01
    :ARG0 (s2sc / 强制-01
        :ARG0 (s2sx / 学校
            :quant (s2q / 有))
        :ARG1 (s2st / 学生)
        :ARG2 (s2cw / 穿-01
            :ARG0 s2st
            :ARG1 (s2xf / 校服)
            :place (s2xia / 下
                :mod (s2cp / 寒潮))
            :aspect performance)
        :aspect performance)
    :ARG1 (s2gz / 关注-01
        :mod (s2gf / 广泛))
    :condition (s2mz / 面对-01
        :ARG1 (s2r / 返校-01
            :ARG0 s2st
            :ord (s2o / ordinal-entity :value 1 :unit (s2uc / 次))
            :place (s2hj / 环境
                :mod (s2yj / 严寒))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3yl / 迎来-01
    :ARG0 (s3d / 地
        :ARG2-of (s3in / include-91
            :ARG1 (s3a / and
                :op1 (s3gd / province :name (s3gn / name :op1 "广东"))
                :op2 (s3gz / city :name (s3gzn / name :op1 "广州"))
                :op3 (s3dn / 等))))
    :ARG1 (s3w / 温
        :mod (s3jn / 今年)
        :ARG1-of (s3dg / have-degree-91
            :ARG2 (s3dl / 低)
            :ARG3 (s3zz / 最)))
    :temporal (s3sz / 随着
        :op1 (s3dr / 带来-01
            :ARG0 (s3jx / 积雪)
            :ARG1 (s3nc / 寒潮
                :mod (s3nf / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4fy / 发出-01
        :ARG0 (s4bm / 部门
            :mod (s4md / 多地)
            :mod (s4jy / 教育))
        :ARG1 (s4tx / 提醒)
        :condition (s4mz / 面对-01
            :ARG1 (s4r / 返校-01
                :ARG0 (s4st / 学生)
                :ord (s4o / ordinal-entity :value 1 :unit (s4uc / 次))
                :place (s4tq / 天气
                    :mod (s4hl / 寒冷))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s4yq / 要求-02
        :ARG0 s4bm
        :ARG1 (s4xx / 学校)
        :ARG2 (s4qz / 强迫-01
            :ARG0 s4xx
            :ARG1 s4st
            :ARG2 (s4cy / 穿-01
                :ARG0 s4st
                :ARG1 (s4xf / 校服)
                :aspect performance)
            :polarity -
            :aspect performance)
        :aspect performance)
    :op3 (s4zs / 重视-01
        :ARG0 s4bm
        :ARG1 (s4an / 安全
            :mod s4st)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5bu / but-91
    :ARG1 (s5a / and
        :op1 (s5q / 强制-01
            :polarity -
            :ARG0 (s5xx / 小学
                :mod (s5bf / 部分))
            :ARG2 (s5o / 穿-01
                :ARG1 (s5xf / 校服)
                :manner (s5w / 外)
                :aspect state)
            :aspect state)
        :op2 (s5tg / 提供-01
            :ARG0 (s5xy / 学校
                :quant (s5yy / 有))
            :ARG1 (s5bn / 保暖服)
            :aspect performance))
    :ARG2 (s5tsu / 投诉-01
        :ARG0 (s5jz / 家长
            :mod (s5zx / 中学生)
            :quant (s5yyy / 有))
        :mod (s5ye / 也)
        :ARG1 (s5ax / and
            :op1 (s5qq / 强制-01
                :ARG0 (s5cz / 初中)
                :ARG1 (s5wt / 外套)
                :ARG2 (s5chz / 穿-01
                    :ARG1 (s5xf2 / 校服)
                    :aspect performance)
                :aspect performance)
            :op2 (s5nan / 难-01
                :ARG0 s5wt
                :ARG1 (s5bn2 / 保暖-01
                    :ARG0 s5wt
                    :aspect state)
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6bb / 表示-01
        :ARG0 (s6xs / 学生
            :quant (s6yy / 有)
            :ARG0-of (s6fv / 发-02
                :ARG1 (s6sp / 视频)
                :aspect performance))
        :ARG1 (s6qy / 要求-01
            :ARG0 (s6xx / 学校)
            :ARG1 (s6cy / 穿-01
                :ARG1 (s6wt / 外套
                    :mod (s6xf / 校服))
                :manner (s6w / 外)
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s6sg / 酷似-01
        :ARG0 (s6ss / 学生
            :mod (s6xd / 许多))
        :ARG1 (s6lt / 人
            :mod (s6lt2 / 轮胎))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7w / 温
    :mod (s7c / city
        :name (s7n / name :op1 "广州"))
    :temporal (s7dz / 冬至)
    :quant (s7vi / value-interval
        :op1 (s7t1 / temperature-quantity :quant 3.3 :unit (s7u1 / °C))
        :op2 (s7t2 / temperature-quantity :quant 12 :unit (s7u2 / °C))))

# ::snt 8
# sentence level graph:
(s8q / 强调-01
    :ARG0 (s8gv / government-organization
        :name (s8n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8yq / 要求-01
        :polarity -
        :ARG0 s8gv
        :ARG1 (s8qz / 强制-01
            :ARG0 s8gv
            :ARG1 (s8xs / 学生)
            :ARG2 (s8cy / 穿-01
                :ARG0 s8xs
                :ARG1 (s8xf / 校服)
                :manner (s8tt / 统一)
                :temporal (s8fx / 返校-01
                    :ARG0 s8xs
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9ab / and-but
    :op1 (s9an / and
        :op1 (s9hy / 回应-01
            :ARG0 (s9gov / government-organization
                :name (s9n / name :op1 "广州" :op2 "市" :op3 "教育局"))
            :ARG1 (s9ti / 提醒-01
                :ARG0 s9gov
                :ARG1 (s9xx / 学校)
                :ARG2 (s9zs / 重视-01
                    :ARG0 s9xx
                    :ARG1 (s9as / 安全)
                    :aspect state)
                :mod (s9yi / 已)
                :aspect performance)
            :condition (s9mz / 面对-01
                :ARG1 (s9qq / 情况
                    :mod (s9ci / 此))
                :aspect performance)
            :aspect performance)
        :op2 (s9yq / 要求-01
            :polarity -
            :ARG0 s9gov
            :ARG1 (s9cy / 穿-01
                :ARG1 (s9xf / 校服)
                :aspect performance)
            :aspect performance))
    :op2 (s9cf / 促进-01
        :ARG0 s9gov
        :ARG1 (s9zb / 做好-01
            :ARG0 (s9xs / 学生)
            :ARG1 (s9bn / 保暖-01
                :mod (s9fh / 防寒)
                :ARG0 s9xs
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10zc / 指出-01
    :ARG0 (s10zj / 专家
        :mod (s10jy / 教育))
    :ARG1 (s10a / and
        :op1 (s10xd / 下跌-01
            :ARG0 (s10qw / 气温
                :mod (s10jn / 今年)
                :possessor (s10dq / 地区
                    :mod (s10nf / 南方)))
            :ARG1 (s10fd / 幅度
                :mod (s10zg / 壮观))
            :aspect process)
        :op2 (s10gm / 感冒-01
            :ARG0 (s10rx / 返校生
                :ord (s10o / ordinal-entity :value 1 :unit (s10pi / 批)))
            :mod (s10yi / 易)
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11or / or
        :op1 (s11qz / 强制-01
            :ARG1 (s11xf / 校服)
            :aspect state)
        :op2 (s11yx / 影响-01
            :ARG0 s11qz
            :ARG1 (s11an / 安全)
            :aspect state))
    :op2 (s11zd / 指引-01
        :ARG0 (s11bm / 部门
            :mod (s11jy / 教育))
        :ARG1 (s11xx / 学校)
        :ARG2 (s11ad / and
            :op1 (s11zs / 至上-01
                :ARG1 (s11sm / 生命)
                :aspect state)
            :op2 (s11ty / 体验-01
                :ARG0 (s11xs / 学生)
                :ARG1 (s11an2 / 安全)
                :mod (s11zz / 着重)
                :aspect performance))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12add / additive
    :op1 (s12bb / 表示-01
        :ARG0 (s12gov / government-organization
            :name (s12n / name :op1 "广州" :op2 "教育局"))
        :ARG1 (s12a / and
            :op1 (s12ti / 提醒-01
                :ARG0 s12gov
                :ARG1 (s12xx / 学校
                    :mod (s12ge / 各))
                :temporal (s12sh / 时
                    :op1 (s12tz / 通知-01
                        :ARG0 s12xx
                        :ARG1 (s12fx / 返校-01
                            :aspect performance)
                        :aspect performance))
                :aspect performance)
            :op2 (s12ab / and-but
                :op1 (s12ti2 / 提醒-01
                    :ARG0 s12xx
                    :ARG1 (s12xs / 学生)
                    :ARG2 (s12zy / 注意-01
                        :ARG0 s12xs
                        :ARG1 (s12bn / 保暖-01
                            :ARG0 s12xs
                            :aspect state)
                        :aspect performance)
                    :aspect performance)
                :op2 (s12qy / 要求-01
                    :polarity -
                    :ARG0 s12gov
                    :ARG1 (s12cy / 穿-01
                        :ARG1 (s12xf / 校服)
                        :aspect performance)
                    :aspect performance)))
        :temporal (s12d / date-entity :day 22)
        :aspect performance)
    :op2 (s12yi / 宜-01
        :ARG1 (s12tg / 提供-01
            :ARG0 s12xx
            :ARG1 (s12rh / 热饮)
            :ARG2 (s12xs2 / 学生)
            :purpose (s12bh / 避寒-01
                :ARG0 s12xs2)
            :aspect performance)
        :mod (s12ye / 也)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13hy / 呼吁-01
    :ARG0 (s13xx / 学校
        :quant (s13ds / 多所)
        :place (s13cy / city
            :name (s13cn / name :op1 "宁波")))
    :mod (s13tg / 同样)
    :ARG2 (s13ch / 穿-01
        :polarity -
        :ARG0 (s13st / 学生)
        :ARG1 (s13xf / 校服)
        :mod (s13jq / 近期)
        :temporal (s13sk / 上下课-00
            :ARG0 s13st)
        :aspect performance)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14zc / 指出-01
    :ARG0 (s14zj / 专家)
    :ARG1 (s14a / and
        :op1 (s14yc / 异常-01
            :ARG0 (s14sp / 速度
                :possessor (s14dq / 地区
                    :mod (s14nf / 南方))
                :mod (s14jy / 今年)
                :mod (s14jw / 降温-01
                    :aspect process))
            :aspect state)
        :op2 (s14gm2 / 感冒-01
            :ARG0 (s14xs / 学生
                :ord (s14o / ordinal-entity :value 1 :unit (s14pi / 批))
                :ARG0-of (s14ty / 体验-01
                    :ARG1 (s14hd / 寒冬)
                    :aspect performance))
            :mod (s14rg / 容易)
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15hc / have-cause-91
    :ARG1 (s15bn / 保暖-01
        :ARG0 (s15xs / 学生)
        :place (s15tq / 天气
            :mod (s15yh / 严寒))
        :aspect state)
    :ARG2 (s15xg / 习惯-01
        :ARG0 (s15zx / 中学
            :mod (s15bf / 部分))
        :ARG1 (s15qz / 强制-01
            :ARG2 (s15cy / 穿-01
                :ARG1 (s15xf / 校服)
                :aspect state)
            :aspect state)
        :temporal (s15gq / 过去)
        :aspect state)
    :mod (s15hu / 或)
    :aspect state)

# ::snt 16
# sentence level graph:
(s16tx / 提醒-01
    :ARG0 (s16bm / 部门
        :mod (s16jy / 教育))
    :ARG1 (s16xx / 学校)
    :ARG2 (s16wy / 为-01
        :ARG0 (s16an / 安全
            :mod (s16xs / 学生))
        :ARG1 (s16rw / 任务
            :mod (s16sy / 首要))
        :condition (s16ap / 安排-01
            :ARG0 s16xx
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17xd / 下达-01
        :ARG0 (s17gov / government-organization
            :name (s17n / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17tz / 通知)
        :aspect performance)
    :op2 (s17jz / 禁止-01
        :ARG0 s17gov
        :ARG1 (s17qp / 强迫-01
            :ARG0 (s17xf / 校方)
            :ARG1 (s17xs / 学生)
            :ARG2 (s17cy / 穿-01
                :ARG1 (s17xf2 / 校服)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s17bz / 保障-01
        :ARG0 (s17zh / thing
            :mod (s17zhe / 这))
        :ARG1 s17xs
        :condition (s17qk / 情况
            :ARG1-of (s17jl / 经历-01
                :ARG0 s17xs
                :ARG1 (s17hc / 寒潮)
                :mod (s17jw / 久未)
                :aspect state))
        :aspect performance)
    :op4 (s17zj / 做足-00
        :ARG0 s17xs
        :ARG1 (s17fh / 防护)
        :mod (s17jsh / 及时)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18jy / 建议-01
        :ARG0 (s18zj / 专家)
        :ARG1 (s18or / or
            :op1 (s18yh / 延后-01
                :ARG0 (s18xx / 学校)
                :ARG1 (s18rd / 日期
                    :mod (s18fx / 返校-01
                        :aspect performance))
                :mod (s18sd / 适度)
                :aspect performance)
            :op2 (s18ap / 安排-01
                :ARG0 s18xx
                :ARG1 (s18fb / 返校-01
                    :manner (s18fb2 / 分批)
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op2 (s18yy / 有利于-01
        :ARG0 s18or
        :ARG1 (s18sy / 适应-01
            :ARG0 (s18xs / 学生)
            :aspect state)
        :mod (s18jun / 均)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1q)
               (s1b :overlap s1x)
               (s1x :overlap s1ds)
               (s1dd :overlap s1x)
               (document-creation-time :before s2yd)
               (s2yd :overlap s2sc)
               (s2sc :overlap s2cw)
               (s2yd :overlap s2gz)
               (s2yd :overlap s2mz)
               (s2mz :overlap s2r)
               (document-creation-time :before s3yl)
               (s3yl :overlap s3dr)
               (s3yl :overlap s3dg)
               (s3dg :overlap s3in)
               (s3jn :overlap s3yl)
               (document-creation-time :before s4fy)
               (s4fy :overlap s4mz)
               (s4mz :overlap s4r)
               (s4fy :overlap s4yq)
               (s4yq :overlap s4qz)
               (s4qz :overlap s4cy)
               (s4fy :overlap s4zs)
               (document-creation-time :before s5tsu)
               (s5tsu :overlap s5q)
               (s5q :overlap s5o)
               (s5tsu :overlap s5tg)
               (s5tsu :overlap s5qq)
               (s5qq :overlap s5chz)
               (s5tsu :overlap s5nan)
               (s5nan :overlap s5bn2)
               (document-creation-time :before s6bb)
               (s6bb :overlap s6fv)
               (s6bb :overlap s6qy)
               (s6qy :overlap s6cy)
               (s6bb :overlap s6sg)
               (document-creation-time :before s7dz)
               (document-creation-time :before s8q)
               (s8q :overlap s8yq)
               (s8yq :overlap s8qz)
               (s8qz :overlap s8cy)
               (s8cy :overlap s8fx)
               (document-creation-time :before s9hy)
               (s9hy :overlap s9ti)
               (s9ti :overlap s9zs)
               (s9hy :overlap s9mz)
               (s9hy :overlap s9yq)
               (s9yq :overlap s9cy)
               (s9hy :overlap s9cf)
               (s9cf :overlap s9zb)
               (s9zb :overlap s9bn)
               (document-creation-time :before s10zc)
               (s10zc :overlap s10xd)
               (s10zc :overlap s10gm)
               (s10jn :overlap s10xd)
               (document-creation-time :before s11zd)
               (s11zd :overlap s11qz)
               (s11qz :overlap s11yx)
               (s11zd :overlap s11zs)
               (s11zd :overlap s11ty)
               (document-creation-time :before s12d)
               (s12d :overlap s12bb)
               (s12bb :overlap s12ti)
               (s12ti :overlap s12tz)
               (s12tz :overlap s12fx)
               (s12bb :overlap s12ti2)
               (s12ti2 :overlap s12zy)
               (s12zy :overlap s12bn)
               (s12ti2 :overlap s12qy)
               (s12qy :overlap s12cy)
               (s12bb :overlap s12yi)
               (s12yi :overlap s12tg)
               (s12tg :overlap s12bh)
               (document-creation-time :before s13hy)
               (s13hy :overlap s13ch)
               (s13jq :overlap s13ch)
               (s13ch :overlap s13sk)
               (document-creation-time :before s14zc)
               (s14zc :overlap s14yc)
               (s14yc :overlap s14jw)
               (s14zc :overlap s14gm2)
               (s14gm2 :overlap s14ty)
               (document-creation-time :overlap s15hc)
               (s15hc :before s15xg)
               (s15hc :overlap s15bn)
               (s15xg :overlap s15qz)
               (s15qz :overlap s15cy)
               (s15gq :overlap s15xg)
               (document-creation-time :before s16tx)
               (s16tx :overlap s16wy)
               (s16tx :overlap s16ap)
               (document-creation-time :before s17xd)
               (s17xd :overlap s17jz)
               (s17jz :overlap s17qp)
               (s17qp :overlap s17cy)
               (s17xd :overlap s17bz)
               (s17bz :overlap s17jl)
               (s17xd :overlap s17zj)
               (document-creation-time :before s18jy)
               (s18jy :overlap s18yh)
               (s18yh :overlap s18fx)
               (s18jy :overlap s18ap)
               (s18ap :overlap s18fb)
               (s18jy :overlap s18yy)
               (s18yy :overlap s18sy))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1q)
            (author :full-affirmative s1x)
            (author :full-affirmative s1ds)
            (author :full-affirmative s2yd)
            (author :full-affirmative s2sc)
            (author :full-affirmative s2cw)
            (author :full-affirmative s2gz)
            (author :full-affirmative s2mz)
            (author :full-affirmative s2r)
            (author :full-affirmative s3yl)
            (author :full-affirmative s3dr)
            (author :full-affirmative s3dg)
            (author :full-affirmative s3in)
            (author :full-affirmative s4fy)
            (author :full-affirmative s4mz)
            (author :full-affirmative s4r)
            (author :full-affirmative s4yq)
            (author :full-affirmative s4cy)
            (author :full-affirmative s4zs)
            (author :full-negative s4qz)
            (author :full-affirmative s5tsu)
            (author :full-affirmative s5o)
            (author :full-affirmative s5tg)
            (author :full-affirmative s5qq)
            (author :full-affirmative s5chz)
            (author :full-affirmative s5nan)
            (author :full-negative s5q)
            (author :partial-negative s5bn2)
            (author :full-affirmative s6bb)
            (author :full-affirmative s6fv)
            (author :full-affirmative s6qy)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6sg)
            (author :full-affirmative s8q)
            (author :full-affirmative s8qz)
            (author :full-affirmative s8cy)
            (author :full-affirmative s8fx)
            (author :full-negative s8yq)
            (author :full-affirmative s9hy)
            (author :full-affirmative s9ti)
            (author :full-affirmative s9zs)
            (author :full-affirmative s9mz)
            (author :full-affirmative s9cy)
            (author :full-affirmative s9cf)
            (author :full-affirmative s9zb)
            (author :full-affirmative s9bn)
            (author :full-negative s9yq)
            (author :full-affirmative s10zc)
            (author :full-affirmative s10xd)
            (author :full-affirmative s10gm)
            (author :full-affirmative s11qz)
            (author :full-affirmative s11yx)
            (author :full-affirmative s11zd)
            (author :full-affirmative s11zs)
            (author :full-affirmative s11ty)
            (author :full-affirmative s12bb)
            (author :full-affirmative s12ti)
            (author :full-affirmative s12tz)
            (author :full-affirmative s12fx)
            (author :full-affirmative s12ti2)
            (author :full-affirmative s12zy)
            (author :full-affirmative s12bn)
            (author :full-affirmative s12cy)
            (author :full-affirmative s12yi)
            (author :full-affirmative s12tg)
            (author :full-affirmative s12bh)
            (author :full-negative s12qy)
            (author :full-affirmative s13hy)
            (author :full-affirmative s13sk)
            (author :full-negative s13ch)
            (author :full-affirmative s14zc)
            (author :full-affirmative s14yc)
            (author :full-affirmative s14jw)
            (author :full-affirmative s14gm2)
            (author :full-affirmative s14ty)
            (author :full-affirmative s15hc)
            (author :full-affirmative s15xg)
            (author :full-affirmative s15qz)
            (author :full-affirmative s15cy)
            (author :partial-negative s15bn)
            (author :full-affirmative s16tx)
            (author :full-affirmative s16wy)
            (author :full-affirmative s16ap)
            (author :full-affirmative s17xd)
            (author :full-affirmative s17jz)
            (author :full-affirmative s17qp)
            (author :full-affirmative s17cy)
            (author :full-affirmative s17bz)
            (author :full-affirmative s17zj)
            (author :full-affirmative s17jl)
            (author :full-affirmative s18jy)
            (author :full-affirmative s18yh)
            (author :full-affirmative s18fx)
            (author :full-affirmative s18ap)
            (author :full-affirmative s18fb)
            (author :full-affirmative s18yy)
            (author :full-affirmative s18sy))
    :coref ((s1gd :same-entity s3gd)
            (s1c :same-entity s3gz)
            (s3gz :same-entity s7c)
            (s8gv :same-entity s9gov)
            (s9gov :same-entity s12gov)
            (s4bm :same-entity s11bm)
            (s11bm :same-entity s16bm)
            (s10zj :same-entity s14zj)
            (s14zj :same-entity s18zj)
            (s10dq :same-entity s14dq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1x / 袭击-01
        :ARG0 (s1c / 寒潮
            :mod (s1r / 罕见)
            :ARG1-of (s1b / 带来-01
                :ARG0 (s1d / 当日
                    :mod (s1dd / 冬至))))
        :ARG1 (s1p / province
            :name (s1pn / name :op1 "广东"))
        :temporal (s1w / 随着
            :op1 s1d)
        :aspect performance)
    :op2 (s1z / 打破-01
        :ARG0 (s1g / 降温-02
            :ARG1 (s1t / 气温
                :possessor (s1ct / city
                    :name (s1cn / name :op1 "广州" :op2 "市")))
            :ARG2 (s1v / temperature-quantity
                :quant 3.3
                :unit (s1u / 度))
            :manner (s1j / 急骤)
            :aspect performance)
        :ARG1 (s1n / 纪录
            :mod (s1jn / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 引发-01
    :ARG0 (s2m / 强制-01
        :ARG0 (s2xq / 学校
            :quant (s2yq / 有))
        :ARG1 (s2xs / 学生)
        :ARG2 (s2p / 穿-01
            :ARG0 s2xs
            :ARG1 (s2cf / 校服)
            :condition (s2h / 下
                :op1 (s2c / 寒潮)))
        :aspect performance)
    :ARG1 (s2g / 关注-01
        :mod (s2bg / 广泛)
        :aspect performance)
    :condition (s2f / 面对-01
        :ARG1 (s2xs2 / 学生
            :ARG1-of (s2r / 返校-01
                :ARG0 s2xs2
                :place (s2hj / 环境
                    :mod (s2y2 / 严寒))
                :ord (s2o / ordinal-entity
                    :value 1
                    :unit (s2u / 次))
                :aspect performance)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3d / 地
        :mod (s3gd / province
            :name (s3gn / name :op1 "广东"))
        :mod (s3gz / city
            :name (s3gzn / name :op1 "广州"))
        :mod (s3dd / 等))
    :ARG1 (s3t / 温
        :mod (s3jn / 今年)
        :ARG1-of (have-degree-91
            :ARG2 (s3lo / 低)
            :ARG3 (s3zu / 最)))
    :temporal (s3sui / 随着
        :op1 (s3x / 寒潮
            :mod (s3xp / 南方)
            :ARG1-of (s3b / 带来-01
                :ARG0 (s3jx / 积雪))))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4f / 发出-01
        :ARG0 (s4bm / 部门
            :mod (s4dl / 多地)
            :mod (s4jy / 教育))
        :ARG1 (s4t / 提醒-01)
        :condition (s4mx / 面对-01
            :ARG1 (s4xs / 学生
                :ARG1-of (s4r / 返校-01
                    :ARG0 s4xs
                    :ord (s4o / ordinal-entity
                        :value 1
                        :unit (s4u / 次))
                    :place (s4hj / 天气
                        :mod (s4ln / 寒冷)))))
        :aspect performance)
    :op2 (s4q / 要求-02
        :ARG0 s4bm
        :ARG1 (s4xs2 / 学校)
        :ARG2 (s4j / 强迫-01
            :polarity -
            :ARG0 s4xs2
            :ARG1 (s4xs3 / 学生)
            :ARG2 (s4cs / 穿-01
                :ARG0 s4xs3
                :ARG1 (s4cf / 校服)))
        :aspect performance)
    :op3 (s4z / 重视-01
        :ARG0 s4bm
        :ARG1 (s4an / 安全
            :possessor (s4xs4 / 学生))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5u / and
        :op1 (s5q / 强制-01
            :polarity -
            :ARG0 (s5xs / 小学
                :mod (s5bf / 部分))
            :ARG2 (s5c / 穿-01
                :ARG1 (s5cf / 校服)
                :manner (s5wi / 外))
            :aspect state)
        :op2 (s5p / 提供-01
            :ARG0 (s5xx / 校
                :quant (s5yy / 有))
            :ARG1 (s5bn / 保暖服)
            :aspect performance))
    :ARG2 (s5v / and
        :op1 (s5t / 投诉-01
            :ARG0 (s5jz / 家长
                :mod (s5zs / 中学生)
                :quant (s5yo / 有))
            :mod (s5ye / 也)
            :aspect performance)
        :op2 (s5f / 强制-01
            :ARG0 (s5cu / 初中)
            :ARG1 (s5wt / 外套)
            :ARG2 (s5c2 / 穿-01
                :ARG1 s5cf)
            :aspect state)
        :op3 (s5bo / 保暖-01
            :ARG0 s5wt
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6f / 发-01
        :ARG0 (s6xs / 学生
            :quant (s6yo / 有))
        :ARG1 (s6v / 视频)
        :aspect performance)
    :op2 (s6b / 表示-01
        :ARG0 s6xs
        :ARG1 (s6q / 要求-01
            :ARG0 (s6xx / 学校)
            :ARG1 (s6cw / 穿-01
                :ARG1 (s6wt / 外套
                    :mod (s6cf / 校服))
                :manner (s6w / 外))
            :aspect performance)
        :aspect performance)
    :op3 (s6k / resemble-91
        :ARG1 (s6ss / 学生
            :quant (s6xu / 许多))
        :ARG2 (s6rn / 人
            :mod (s6lt / 轮胎))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / 气温
    :possessor (s7n / city
        :name (s7nn / name :op1 "广州"))
    :quant (s7vi / value-interval
        :op1 (s7t1 / temperature-quantity
            :quant 3.3
            :unit (s7c1 / °C))
        :op2 (s7t2 / temperature-quantity
            :quant 12
            :unit (s7c2 / °C)))
    :temporal (s7d / 冬至))

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8ed / 教育局
        :possessor (s8ct / city
            :name (s8cn / name :op1 "广州" :op2 "市")))
    :ARG1 (s8q / 要求-02
        :polarity -
        :ARG0 s8ed
        :ARG1 (s8xs / 学生)
        :ARG2 (s8c / 穿-01
            :ARG0 s8xs
            :ARG1 (s8cf / 校服)
            :mod (s8t / 统一)
            :temporal (s8r / 返校-01
                :ARG0 s8xs))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 回应-01
    :ARG0 (s9bo / 教育局
        :possessor (s9ct / city
            :name (s9cn / name :op1 "广州" :op2 "市")))
    :condition (s9f / 面对-01
        :ARG1 (s9ci / 情况
            :mod (s9ci2 / 此)))
    :ARG1 (s9and / and
        :op1 (s9t / 提醒-01
            :ARG0 s9bo
            :ARG1 (s9xs / 学校)
            :ARG2 (s9zh / 重视-01
                :ARG0 s9xs
                :ARG1 (s9an / 安全))
            :mod (s9yi / 已)
            :aspect performance)
        :op2 (s9ab / and-but
            :op1 (s9yq / 要求-01
                :polarity -
                :ARG0 s9bo
                :ARG1 (s9cf / 校服)
                :aspect performance)
            :op2 (s9cu / 促进-01
                :ARG0 s9bo
                :ARG1 (s9z / 做好-01
                    :ARG0 (s9xs3 / 学生)
                    :ARG1 (s9bw / 保暖-01
                        :mod (s9fh / 防寒)
                        :aspect state))
                :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10x / 专家
        :mod (s10jy / 教育))
    :ARG1 (s10and / and
        :op1 (s10d / 下跌-01
            :ARG0 (s10q / 气温
                :mod (s10jn / 今年)
                :possessor (s10dq / 地区
                    :mod (s10n / 南方)))
            :ARG1 (s10fu / 幅度
                :ARG1-of (s10z / 壮观-00))
            :aspect performance)
        :op2 (s10f / 感冒-01
            :ARG0 (s10r / 返校生
                :mod (s10b / 首批))
            :mod (s10y / 易)
            :aspect habitual))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG1 (s11cf / 校服))
        :ARG1 (s11an / 安全)
        :aspect performance)
    :op2 (s11b / 指引-01
        :ARG0 (s11d / 部门
            :mod (s11jy / 教育))
        :ARG1 (s11x / 学校)
        :ARG2 (s11zi / 至上-01
            :ARG1 (s11sm / 生命))
        :aspect performance)
    :op3 (s11e / 强调-01
        :ARG0 s11d
        :ARG1 (s11tt / 体验-01
            :ARG0 (s11xs / 学生)
            :ARG1 s11an)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12bu / 教育局
        :possessor (s12ct / city
            :name (s12cn / name :op1 "广州")))
    :temporal (s12dt / date-entity
        :day 22)
    :ARG1 (s12and / and
        :op1 (s12t / 提醒-01
            :ARG0 s12bu
            :ARG1 (s12xx / 学校
                :mod (s12g / 各))
            :ARG2 (s12ff / 注意-01
                :ARG0 (s12xs / 学生)
                :ARG1 (s12bw / 保暖-01
                    :ARG0 s12xs
                    :aspect state))
            :temporal (s12ti / 时
                :op1 (s12tg / 通知))
            :aspect performance)
        :op2 (s12ab / and-but
            :op1 (s12r / 要求-01
                :polarity -
                :ARG0 s12bu
                :ARG1 (s12cf2 / 穿-01
                    :ARG1 (s12cf / 校服)
                    :aspect performance)
                :aspect performance)
            :op2 (s12yi2 / 宜-01
                :ARG1 (s12tp / 提供-01
                    :ARG0 s12bu
                    :ARG1 (s12rd / 热饮)
                    :ARG2 (s12xs2 / 学生)
                    :purpose (s12bi / 避寒-00)
                    :aspect performance)
                :mod (s12ye / 也)
                :aspect state)))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-01
    :ARG0 (s13x / 学校
        :quant (s13q / 多)
        :mod (s13n / city
            :name (s13nn / name :op1 "宁波")))
    :mod (s13s / 同样)
    :temporal (s13jq / 近期)
    :ARG1 (s13b / 穿-01
        :polarity -
        :ARG0 (s13xs / 学生)
        :ARG1 (s13cf / 校服)
        :temporal (s13sh / 上下课-00)
        :aspect habitual)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14x / 专家)
    :ARG1 (s14and / and
        :op1 (s14e / 异常-01
            :ARG1 (s14sp / 速度
                :mod (s14d / 降温-01
                    :ARG1 (s14dq / 地区
                        :mod (s14n / 南方))
                    :temporal (s14jn / 今年))))
        :op2 (s14f / 感冒-01
            :ARG0 (s14xs / 学生
                :ord (s14o / ordinal-entity
                    :value 1
                    :unit (s14u / 批))
                :ARG1-of (s14t / 体验-01
                    :ARG0 s14xs
                    :ARG1 (s14cw / 寒冬)))
            :mod (s14rr / 容易)
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / 习惯-01
        :ARG0 (s15bf / 中学
            :mod (s15bfb / 部分))
        :ARG1 (s15q / 强制-01
            :ARG0 s15bf
            :ARG1 (s15cf / 校服))
        :temporal (s15g / 过去)
        :aspect habitual)
    :op2 (s15hc / have-cause-91
        :ARG1 (s15bw / 保暖-01
            :ARG0 (s15xs / 学生)
            :place (s15tq / 天气
                :mod (s15yj / 严寒))
            :aspect state)
        :ARG2 s15q
        :aspect state))

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16bm / 部门
        :mod (s16jy / 教育))
    :ARG1 (s16xx / 学校)
    :ARG2 (s16i / identity-91
        :ARG1 (s16sa / 安全
            :possessor (s16xs / 学生))
        :ARG2 (s16rj / 任务
            :mod (s16sh / 首要)))
    :condition (s16an / 安排-01
        :ARG0 s16xx)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17r / and
    :op1 (s17a / 下达-01
        :ARG0 (s17ed / 教育局
            :possessor (s17ct / city
                :name (s17cn / name :op1 "泉州")))
        :ARG1 (s17tz / 通知)
        :mod (s17ye / 也)
        :aspect performance)
    :op2 (s17p / 禁止-01
        :ARG0 s17tz
        :ARG1 (s17q / 强迫-01
            :ARG0 (s17xx / 校方)
            :ARG1 (s17xs / 学生)
            :ARG2 (s17cw / 穿-01
                :ARG0 s17xs
                :ARG1 (s17cf / 校服))
            :aspect performance)
        :aspect performance)
    :op3 (s17g / 保障-01
        :ARG0 s17p
        :ARG1 s17xs
        :condition (s17kq / 下
            :op1 (s17qk / 情况
                :mod (s17jw / 经历-01
                    :ARG0 s17xs
                    :ARG1 (s17c / 寒潮)
                    :mod (s17j / 久未))))
        :ARG2 (s17zz / 做好-01
            :ARG0 s17xs
            :ARG1 (s17fh / 防护)
            :mod (s17ji / 及时))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18a / 建议-01
        :ARG0 (s18e / 专家)
        :ARG1 (s18or / or
            :op1 (s18d / 延后-01
                :ARG0 (s18xx / 学校)
                :ARG1 (s18rd / 日期
                    :mod (s18rr / 返校-01
                        :ARG0 (s18xs / 学生)))
                :mod (s18st / 适度)
                :aspect performance)
            :op2 (s18an / 安排-01
                :ARG0 s18xx
                :ARG1 (s18fb / 返校-01
                    :ARG0 s18xs
                    :mod (s18fp / 分批))
                :aspect performance))
        :aspect performance)
    :op2 (s18y / 有利于-00
        :mod (s18jn / 均)
        :ARG1 (s18fk / 适应-01
            :ARG0 s18xs
            :aspect performance)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :before s1b)
               (s1x :overlap s1z)
               (s1x :overlap s1g)
               (s1x :overlap s1d)
               (document-creation-time :before s2a)
               (s2a :overlap s2m)
               (s2m :overlap s2p)
               (s2a :overlap s2g)
               (s2a :before s2f)
               (s2f :overlap s2r)
               (document-creation-time :before s3a)
               (s3a :before s3b)
               (document-creation-time :before s4f)
               (s4f :overlap s4t)
               (s4f :before s4mx)
               (s4mx :overlap s4r)
               (s4f :overlap s4q)
               (s4q :overlap s4j)
               (s4j :overlap s4cs)
               (s4f :overlap s4z)
               (document-creation-time :before s5t)
               (s5t :overlap s5q)
               (s5q :overlap s5c)
               (s5t :overlap s5p)
               (s5t :overlap s5f)
               (s5f :overlap s5c2)
               (s5t :overlap s5bo)
               (document-creation-time :before s6f)
               (s6f :overlap s6b)
               (s6b :overlap s6q)
               (s6q :overlap s6cw)
               (s6f :overlap s6k)
               (document-creation-time :overlap s7d)
               (document-creation-time :before s8a)
               (s8a :overlap s8q)
               (s8q :overlap s8c)
               (s8c :overlap s8r)
               (document-creation-time :before s9r)
               (s9r :overlap s9f)
               (s9r :overlap s9t)
               (s9t :overlap s9zh)
               (s9r :overlap s9yq)
               (s9r :overlap s9cu)
               (s9cu :overlap s9z)
               (s9z :overlap s9bw)
               (document-creation-time :overlap s10a)
               (s10a :overlap s10d)
               (s10d :overlap s10z)
               (s10a :overlap s10f)
               (document-creation-time :overlap s11b)
               (s11b :overlap s11i)
               (s11i :overlap s11c)
               (s11b :overlap s11zi)
               (s11b :overlap s11e)
               (s11e :overlap s11tt)
               (document-creation-time :before s12dt)
               (s12dt :overlap s12a)
               (s12a :overlap s12t)
               (s12t :overlap s12ff)
               (s12ff :overlap s12bw)
               (s12a :overlap s12r)
               (s12r :overlap s12cf2)
               (s12a :overlap s12yi2)
               (s12yi2 :overlap s12tp)
               (s12tp :overlap s12bi)
               (document-creation-time :overlap s13jq)
               (s13jq :overlap s13a)
               (s13a :overlap s13b)
               (document-creation-time :overlap s14a)
               (s14a :overlap s14e)
               (s14e :overlap s14d)
               (s14a :overlap s14f)
               (s14f :overlap s14t)
               (s14a :overlap s14jn)
               (document-creation-time :before s15g)
               (s15g :overlap s15h)
               (s15h :overlap s15q)
               (s15h :overlap s15hc)
               (s15hc :overlap s15bw)
               (document-creation-time :overlap s16a)
               (s16a :overlap s16an)
               (s16a :overlap s16i)
               (document-creation-time :before s17a)
               (s17a :overlap s17p)
               (s17p :overlap s17q)
               (s17p :overlap s17g)
               (s17g :overlap s17jw)
               (s17g :overlap s17zz)
               (document-creation-time :overlap s18a)
               (s18a :overlap s18d)
               (s18d :overlap s18rr)
               (s18a :overlap s18an)
               (s18an :overlap s18fb)
               (s18a :overlap s18y)
               (s18y :overlap s18fk))
        :modal ((root :modal author)
                (author :full-affirmative s1x)
                (author :full-affirmative s1b)
                (author :full-affirmative s1z)
                (author :full-affirmative s1g)
                (author :full-affirmative s2a)
                (author :full-affirmative s2m)
                (author :full-affirmative s2p)
                (author :full-affirmative s2g)
                (author :full-affirmative s2f)
                (author :full-affirmative s2r)
                (author :full-affirmative s3a)
                (author :full-affirmative s3b)
                (author :full-affirmative s4f)
                (author :full-affirmative s4t)
                (author :full-affirmative s4mx)
                (author :full-affirmative s4r)
                (author :full-affirmative s4q)
                (author :full-affirmative s4z)
                (author :full-affirmative s4cs)
                (author :full-negative s4j)
                (author :full-affirmative s5c)
                (author :full-affirmative s5p)
                (author :full-affirmative s5t)
                (author :full-affirmative s5f)
                (author :full-affirmative s5c2)
                (author :full-negative s5q)
                (author :partial-negative s5bo)
                (author :full-affirmative s6f)
                (author :full-affirmative s6b)
                (author :full-affirmative s6q)
                (author :full-affirmative s6cw)
                (author :full-affirmative s6k)
                (author :full-affirmative s8a)
                (author :full-affirmative s8c)
                (author :full-affirmative s8r)
                (author :full-negative s8q)
                (author :full-affirmative s9r)
                (author :full-affirmative s9f)
                (author :full-affirmative s9t)
                (author :full-affirmative s9zh)
                (author :full-affirmative s9cu)
                (author :full-affirmative s9z)
                (author :full-affirmative s9bw)
                (author :full-negative s9yq)
                (author :full-affirmative s10a)
                (author :full-affirmative s10d)
                (author :full-affirmative s10z)
                (author :full-affirmative s10f)
                (author :neutral-affirmative s11i)
                (author :full-affirmative s11c)
                (author :full-affirmative s11b)
                (author :full-affirmative s11zi)
                (author :full-affirmative s11e)
                (author :full-affirmative s11tt)
                (author :full-affirmative s12a)
                (author :full-affirmative s12t)
                (author :full-affirmative s12ff)
                (author :full-affirmative s12bw)
                (author :full-negative s12r)
                (author :full-affirmative s12cf2)
                (author :full-affirmative s12yi2)
                (author :full-affirmative s12tp)
                (author :full-affirmative s12bi)
                (author :full-affirmative s13a)
                (author :full-negative s13b)
                (author :full-affirmative s14a)
                (author :full-affirmative s14e)
                (author :full-affirmative s14d)
                (author :full-affirmative s14f)
                (author :full-affirmative s14t)
                (author :full-affirmative s15h)
                (author :full-affirmative s15q)
                (author :full-affirmative s15hc)
                (author :partial-negative s15bw)
                (author :full-affirmative s16a)
                (author :full-affirmative s16an)
                (author :full-affirmative s16i)
                (author :full-affirmative s17a)
                (author :full-affirmative s17p)
                (author :full-affirmative s17q)
                (author :full-affirmative s17g)
                (author :full-affirmative s17jw)
                (author :full-affirmative s17zz)
                (author :full-affirmative s18a)
                (author :full-affirmative s18d)
                (author :full-affirmative s18rr)
                (author :full-affirmative s18an)
                (author :full-affirmative s18fb)
                (author :full-affirmative s18y)
                (author :full-affirmative s18fk))
        :coref ((s1c :same-entity s2c)
                (s1p :same-entity s3gd)
                (s1ct :same-entity s3gz)
                (s3gz :same-entity s7n)
                (s7n :same-entity s8ct)
                (s8ct :same-entity s9ct)
                (s9ct :same-entity s12ct)
                (s8ed :same-entity s9bo)
                (s9bo :same-entity s12bu)
                (s2xq :same-entity s4xs2)
                (s4xs2 :same-entity s9xs)
                (s4cf :same-entity s5cf)
                (s5cf :same-entity s6cf)
                (s6cf :same-entity s8cf)
                (s8cf :same-entity s9cf)
                (s11d :same-entity s16bm)))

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
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 袭击-01 :ARG1 寒潮; 带来-01 :ARG0 冬至 ... (2 more)
  you have, the gold does not: 打破-01 :ARG0 降-01; 降-01; 降-01 :ARG1 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市"; 降-01 :manner 急骤; 急骤; 降-01 :ARG4 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 降-01 :aspect process; 打破-01 :temporal 随着 ... (4 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 面对-01 :ARG1 学生; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 学生 :unit 次 ... (3 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :mod 寒潮; 穿-01 :aspect performance; 关注-01 :mod 广泛; 引发-01 :condition 面对-01; 面对-01 :ARG1 返校-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 环境 :mod 严寒 ... (1 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :temporal 今年; 温 :mod 低; 低 :degree 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :ARG1 and; and; and :op1 province; and :op2 city; and :op3 等; 等; 温 :mod 今年; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低 ... (2 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :temporal 面对-01; 面对-01 :ARG1 学生; 返校-01 :mod 天气; 返校-01 :unit 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and ... (6 more)
  you have, the gold does not: and :op1 发出-01; 部门 :mod 多地; 多地; 发出-01 :condition 面对-01; 面对-01 :ARG1 返校-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-01 :aspect performance; and :op2 要求-02; 要求-02 :ARG0 部门 ... (10 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01; 穿-01 :ARG1 外套; 保暖-01 :polarity -; identity-91 :ARG0 外套; identity-91; identity-91 :ARG1 校服 ... (1 more)
  you have, the gold does not: 强制-01 :ARG2 穿-01; 穿-01 :manner 外; 外; 穿-01 :aspect state; 强制-01 :aspect state; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance; 投诉-01 :mod 也; 也; 投诉-01 :ARG1 and; and; and :op1 强制-01; 强制-01 :ARG1 外套 ... (10 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01; 发-01 :ARG0 学生; 发-01 :ARG1 视频; 发-01 :purpose 表示-01; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 学生 :quant 许多; 要求-01 :aspect process; 表示-01 :aspect process; 发-01 :aspect performance
  you have, the gold does not: and; and :op1 表示-01; 表示-01 :ARG0 学生; 发-02 :ARG0 学生; 发-02; 发-02 :ARG1 视频; 发-02 :aspect performance; 要求-01 :ARG1 穿-01; 穿-01; 穿-01 :ARG1 外套; 穿-01 :manner 外; 穿-01 :aspect state; 要求-01 :aspect performance; 表示-01 :aspect performance ... (2 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: 温 :mod city; 温 :quant value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; name; name :op1 "广州市" ... (1 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 要求-01 :polarity -; 要求-01 :ARG0 government-organization; 要求-01 :ARG1 强制-01; 强制-01; 强制-01 :ARG0 government-organization; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :manner 统一; 穿-01 :temporal 返校-01; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect performance ... (2 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服 ... (12 more)
  you have, the gold does not: and-but :op1 and; and :op1 回应-01; 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :ARG1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; 情况 :mod 此; 面对-01 :aspect performance; and :op2 要求-01; 要求-01 ... (15 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 下跌-01 :ARG0 气温; 气温 :mod 今年; 气温 :possessor 地区; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 幅度 :mod 壮观; 下跌-01 :aspect process; and :op2 感冒-01; 返校生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (4 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: 强制-01 :aspect habitual; 影响-01 :aspect process; or :mode interrogative; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; and :op2 着重-01; 着重-01; 着重-01 :ARG0 implicit-argument; implicit-argument; 着重-01 :ARG2 安全; 安全 :mod 体验-01 ... (2 more)
  you have, the gold does not: 强制-01 :aspect state; 影响-01 :ARG0 强制-01; 影响-01 :aspect state; and :op1 至上-01; 至上-01; 至上-01 :ARG1 生命; 生命; 至上-01 :aspect state; and :op2 体验-01; 体验-01 :ARG1 安全; 体验-01 :mod 着重; 着重; 体验-01 :aspect performance
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 返校-01 :ARG0 implicit-argument ... (24 more)
  you have, the gold does not: additive; additive :op1 表示-01; 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :temporal 时; 时; 时 :op1 通知-01; 返校-01 :aspect performance; 通知-01 :aspect performance; and :op2 and-but ... (19 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 学校 :unit 所; 所; 学校 :quant 多; 多; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity - ... (1 more)
  you have, the gold does not: 学校 :quant 多所; 多所; 呼吁-01 :ARG2 穿-01; 穿-01 :polarity -; 穿-01 :mod 近期; 穿-01 :temporal 上下课-00; 上下课-00; 上下课-00 :ARG0 学生; 穿-01 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual ... (4 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 异常-01 :ARG0 速度; 速度 :possessor 地区; 速度 :mod 今年; 今年; 降温-01 :aspect process; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 批 ... (6 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 天气 :mod 寒 ... (6 more)
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 保暖-01; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; have-cause-91 :ARG2 习惯-01; 中学 :mod 部分; 强制-01 :ARG2 穿-01; 穿-01; 穿-01 :ARG1 校服; 穿-01 :aspect state; 强制-01 :aspect state; 习惯-01 :aspect state ... (3 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 为-01; 为-01; 为-01 :ARG0 安全; 安全; 安全 :mod 学生; 为-01 :ARG1 任务; 任务 :mod 首要; 为-01 :condition 安排-01; 安排-01 :aspect performance; 为-01 :aspect state
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :ARG0 学生; 穿-01 :aspect state; 下达-01 :mod 也; 也
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; and :op3 保障-01; 保障-01 ... (24 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :manner 适度; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; 延后-01 :mod 适度; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect performance; and :op2 有利于-01 ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)); (投诉-01(s5) :before 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (穿-01(s5) :contained 保暖-01(s5)) ... (85 more)
  you have, the gold does not: (document-creation-time :before 打破-01(s1)); (打破-01(s1) :overlap 降-01(s1)); (打破-01(s1) :overlap 袭击-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (当日(s1) :overlap 袭击-01(s1)); (author :full-affirmative 降-01(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :overlap 强制-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (引发-01(s2) :overlap 关注-01(s2)); (引发-01(s2) :overlap 面对-01(s2)); (面对-01(s2) :overlap 返校-01(s2)); (document-creation-time :before 迎来-01(s3)); (迎来-01(s3) :overlap have-degree-91(s3)); (have-degree-91(s3) :overlap include-91(s3)); (今年(s3) :overlap 迎来-01(s3)); (author :full-affirmative have-degree-91(s3)); (author :full-affirmative include-91(s3)); (province(s1) :same-entity province(s3)); (city(s1) :same-entity city(s3)); (面对-01(s4) :overlap 返校-01(s4)); (发出-01(s4) :overlap 要求-02(s4)); (要求-02(s4) :overlap 强迫-01(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (发出-01(s4) :overlap 重视-01(s4)); (author :full-affirmative 穿-01(s4)); (document-creation-time :before 投诉-01(s5)); (投诉-01(s5) :overlap 强制-01(s5)) ... (109 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 :op1 袭击-01; 袭击-01 :ARG1 寒潮 ... (4 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :ARG0 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; 袭击-01 :temporal 随着; 随着 :op1 当日; and :op2 打破-01; 打破-01 :ARG0 降温-02; 降温-02; 降温-02 :ARG1 气温; 气温 :possessor city; name :op1 "广州" ... (8 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 学生 :unit 次; 次 :ord 首; 首 ... (1 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :condition 下; 下; 下 :op1 寒潮; 关注-01 :mod 广泛; 引发-01 :condition 面对-01; 学生; 返校-01 :ARG1 学生; 环境 :mod 严寒; 严寒; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (1 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :temporal 今年; 温 :mod 低; 低 :degree 最; 随着 :op1 带来-01; 寒潮 :source 南方; 带来-01 :aspect performance
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :mod province; 地 :mod city; 地 :mod 等; 等; 温 :mod 今年; None :ARG1 温; None; None :ARG2 低; None :ARG3 最; 随着 :op1 寒潮; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02 ... (6 more)
  you have, the gold does not: and :op1 发出-01; 部门 :mod 多地; 多地; 发出-01 :ARG1 提醒-01; 提醒-01; 发出-01 :condition 面对-01; 返校-01 :ARG1 学生; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 返校-01 :place 天气; and :op2 要求-02; 要求-02 :ARG0 部门 ... (9 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; but-91 :ARG2 投诉-01; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01; 穿-01 :ARG1 外套 ... (6 more)
  you have, the gold does not: 强制-01 :ARG2 穿-01; 穿-01 :manner 外; 外; 强制-01 :aspect state; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance; but-91 :ARG2 and; and; and :op1 投诉-01; 投诉-01 :mod 也 ... (7 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 酷似-01; 酷似-01 :ARG0 学生; 酷似-01 :ARG1 人; 酷似-01 :aspect state; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: and; and :op1 发-01; and :op2 表示-01; 表示-01 :ARG0 学生; 要求-01 :ARG1 穿-01; 穿-01; 穿-01 :ARG1 外套; 穿-01 :manner 外; 要求-01 :aspect performance; 表示-01 :aspect performance; and :op3 resemble-91; resemble-91; resemble-91 :ARG1 学生; resemble-91 :ARG2 人 ... (1 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温; 温 :place city; 温 :temporal 冬至; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C" ... (2 more)
  you have, the gold does not: 气温; 气温 :possessor city; 气温 :quant value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C ... (1 more)
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; 强调-01 :ARG0 government-organization; government-organization; government-organization :name name ... (3 more)
  you have, the gold does not: 教育局 :possessor city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :ARG0 教育局; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :temporal 返校-01; 返校-01 :ARG0 学生; 要求-02 :aspect performance
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 教育局 :place city; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制; 要求-02 :polarity -; 做好-01 :ARG1 and; and ... (5 more)
  you have, the gold does not: 教育局 :possessor city; 情况 :mod 此; 回应-01 :ARG1 and; and :op1 提醒-01; 提醒-01 :ARG2 重视-01; and-but :op1 要求-01; 要求-01; 要求-01 :polarity -; 要求-01 :ARG0 教育局; 要求-01 :ARG1 校服; 要求-01 :aspect performance; 做好-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :mod 防寒 ... (2 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 下跌-01 :ARG0 气温; 气温 :mod 今年; 气温 :possessor 地区; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 壮观-00 :ARG1 幅度; 壮观-00; and :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :mod 易 ... (2 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (9 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 影响-01 :aspect performance; 指引-01 :ARG2 至上-01; 至上-01; 至上-01 :ARG1 生命; 生命; and :op3 强调-01; 强调-01; 强调-01 :ARG0 部门; 强调-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 强调-01 :aspect performance
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 教育局 :place city; and; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG1 学生; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 通知-01; 通知-01 :ARG0 学校; 通知-01 :ARG1 返校-01; 返校-01 ... (26 more)
  you have, the gold does not: 教育局 :possessor city; 学校 :mod 各; 提醒-01 :ARG2 注意-01; 保暖-01 :ARG0 学生; 提醒-01 :temporal 时; 时; 时 :op1 通知; 通知; and :op2 and-but; and-but; and-but :op1 要求-01; 穿-01 :aspect performance; 要求-01 :aspect performance; and-but :op2 宜-01 ... (8 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 学校 :unit 所; 所; 学校 :place city; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期
  you have, the gold does not: 学校 :mod city; 呼吁-01 :temporal 近期; 呼吁-01 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :temporal 上下课-00; 上下课-00
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual; 异常-01 :temporal 年 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 降温-01 :ARG1 地区; 降温-01 :temporal 今年; 今年; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 批; 体验-01 :ARG0 学生; 感冒-01 :mod 容易 ... (3 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 天气 :mod 寒; 寒 ... (5 more)
  you have, the gold does not: and; and :op1 习惯-01; 中学 :mod 部分; 强制-01 :ARG0 中学; 强制-01 :ARG1 校服; and :op2 have-cause-91; have-cause-91; have-cause-91 :ARG1 保暖-01; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; have-cause-91 :ARG2 强制-01; have-cause-91 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; 提醒-01 :condition 安排-01
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state
  you have, the gold does not: and; and :op1 下达-01; 教育局 :possessor city; city; city :name name; name; name :op1 "泉州"; and :op2 禁止-01; 禁止-01 :ARG0 通知; 强迫-01 :ARG2 穿-01; and :op3 保障-01; 保障-01; 保障-01 :ARG0 禁止-01; 保障-01 :ARG1 学生 ... (19 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :manner 适度; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :ARG0 学生; 延后-01 :mod 适度; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :ARG0 学生; 返校-01 :mod 分批; and :op2 有利于-00 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)); (投诉-01(s5) :before 强制-01(s5)) ... (96 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :before 带来-01(s1)); (袭击-01(s1) :overlap 打破-01(s1)); (袭击-01(s1) :overlap 降温-02(s1)); (袭击-01(s1) :overlap 当日(s1)); (author :full-affirmative 降温-02(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :overlap 强制-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (引发-01(s2) :overlap 关注-01(s2)); (引发-01(s2) :before 面对-01(s2)); (面对-01(s2) :overlap 返校-01(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (document-creation-time :before 迎来-01(s3)); (迎来-01(s3) :before 带来-01(s3)); (province(s1) :same-entity province(s3)); (city(s1) :same-entity city(s3)); (发出-01(s4) :overlap 提醒-01(s4)); (发出-01(s4) :before 面对-01(s4)); (面对-01(s4) :overlap 返校-01(s4)); (发出-01(s4) :overlap 要求-02(s4)); (要求-02(s4) :overlap 强迫-01(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (发出-01(s4) :overlap 重视-01(s4)); (author :full-affirmative 提醒-01(s4)); (author :full-affirmative 穿-01(s4)); (学校(s2) :same-entity 学校(s4)); (document-creation-time :before 投诉-01(s5)) ... (109 more)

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
