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
- Two clauses with no connective that report events in time order (X 于 1889 年 停产 ， 国会 在 次年 中止…; 染疫 ， 不得不 … 渡过 圣诞) → `consecutive`, not `and`.
- Cleft 是…的: X 是 由 Y 设计 、 … 生产 的 一种 Z → the verb is the root, with no identity-91 or `and`: (设计-01 :ARG0 Y :ARG1 X …), and the other relative-clause verbs go on X via :ARG1-of.
- A description noun followed by a quoted or abbreviated name (首款 增强 现实 装置 “Apple Vision Pro”, 虚拟 现实 VR) → the description noun is the head, and the name hangs off it: (装置 :mod (首款) :ARG1-of (identity-91 :ARG2 (product :name ...))). 首款 stays one :mod concept, not an ordinal-entity.
- 中国 政府 → (government-organization :name (name :op1 "政府") :possessor (country :name (name :op1 "中国"))). 部分 地方 政府 → (government-organization :name (name :op1 "政府") :mod (地方) :quant (部分)).
- Use the verb that is written, never a synonym or an inferred predicate: 外 着 → 着-01 (not 穿-01). 气温 急骤 至 3.3 度 → 急骤-01 and 至-02 (not 降-01 or 降温-02, which the text does not contain).
- 根据 X ， Y and 据 X 显示 … → X attaches to the main event Y (根据 这份 声明 ， Y → Y :place (声明 :mod (这份))). Never write a separate `and` clause with 根据-00.
- 婚姻 是 一 男 一 女 之间, and 视 婚姻 为 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant (一)) :op2 (女 :quant (一)))) :ARG2 (婚姻)), not identity-91. Keep 一 as a word.
- A local bureau named with its city (广州 市 教育局, 泉州 教育局) → (教育局 :place (city :name (name :op1 "广州" ...))). Do not make the bureau a named government-organization, and do not use :possessor for the city.
- A sentence that opens with 例如 → (have-example-91 :ARG2 (the clause)), not `:mod 例如`.
- Connectives inside reported speech stay inside the content: X 表示 ， A ， 因为 B → (表示-01 :ARG0 X :ARG1 (A with the cause B inside)). Never put have-cause-91 or but-91 above the reporting verb when only the quoted content holds the connective.

## Edits so far (most recent last)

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

The practice material is given to you in 5 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 8 (zh-t0016)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年 一 遇 ” 。
2	受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。
3	邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 。
4	香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。
5	气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。
6	政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在 暴雨 中 受伤 送院 ， 四人 情况 严重 。
7	天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。
8	一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深圳 开往 多 地 的 列车 要 停驶 。
9	8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。
10	深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。
11	港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多区 水浸 似乎 和 排洪 没有 直接 关系 。
12	港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。
13	政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 我们 无法 如 应对 之前 的 台风 苏拉 般 大幅 提早 预告 。”
14	政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排 ， 直至 早上 七时 许 才 另发 指引 指 不 应 要求 必要 人员 外 的 雇员 返回 工作 地点 。 当局 解释 指引 是 “ 补充 资料 ” ， 又 指 机制 行之有效 ， 没有 正面 回应 为何 不 在 启动 极端 情况 时 一并 作出 要求 。
15	使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 都 知道 下 暴雨 ， 所以 没有 必要 用 紧急 短讯 系统 发信 告知 市民 如此 明显 的 情况 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 重创-01
        :ARG0 (s1r / 暴雨)
        :ARG1 (s1hs / and
            :op1 (s1hk / city :name (s1hkn / name :op1 "香港"))
            :op2 (s1sz / city :name (s1szn / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1c2 / 出现-01
        :ARG0 (s1dd / 多地)
        :ARG1 (s1ha / and
            :op1 (s1sj / 浸-01 :ARG2 (s1sw / 水) :aspect process)
            :op2 (s1qx / 倾泻-01 :ARG1 (s1sn / 山泥) :aspect process))
        :aspect performance)
    :op3 (s1q1 / 启动-01
        :ARG0 s1hk
        :ARG1 (s1ex / 情况 :mod (s1ex2 / 极端) :duration (s1dq / temporal-quantity :quant 16 :unit (s1xs / 小时)))
        :aspect performance)
    :op4 (s1xx / 形容-03
        :ARG0 (s1dz / 当局)
        :ARG1 (s1ry / 雨势)
        :ARG2 (s1yu / 遇-01 :aspect habitual :frequency (s1ra / rate-entity-91 :ARG1 1 :ARG3 (s1tq / temporal-quantity :quant 500 :unit (s1nn / 年))))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2j / 降-01
        :ARG1 (s2bl / 暴雨)
        :mod (s2pt / 普遍)
        :place (s2qu / 各区 :part-of (s2hk / city :name (s2hkn / name :op1 "香港")))
        :temporal (s2d / date-entity :day 7)
        :cause (s2yx / 影响-01
            :ARG0 (s2yd / 云带 :mod (s2cy / 残留) :mod (s2tf / natural-disaster :name (s2tfn / name :op1 "风暴" :op2 "海葵")))
            :aspect state)
        :aspect process)
    :op2 (s2ym / 涌入-01
        :ARG0 (s2hw / 洪水)
        :ARG1 (s2zd / and
            :op1 (s2dt / 大堂 :part-of (s2zm / station :name (s2zmn / name :op1 "黄大仙") :possessor (s2gt / company :name (s2gtn / name :op1 "港铁"))))
            :op2 (s2yt / 月台 :part-of s2zm))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3id / identity-91
        :ARG1 (s3zx / 中心 :mod (s3hdx / 黄大仙) :ARG0-of (s3lj / 邻近-01 :ARG1 (s3dt / 地铁站) :aspect state))
        :ARG2 (s3cz / 重灾区 :mod (s3ling / 另) :quant 1 :unit (s3ge / 个))
        :aspect state)
    :op2 (s3sm / 淹没-01
        :ARG0 (s3hs / 洪水)
        :ARG1 (s3cy / 餐厅 :part-of (s3dc / 底层 :mod (s3dx / 地下)))
        :temporal (s3d8 / date-entity :day 8)
        :aspect performance)
    :op3 (s3jp / 浸泡-01 :ARG0 s3hs :ARG1 (s3dz / 电梯 :mod (s3fs / 扶手)) :aspect performance)
    :op4 (s3pl / 漂浮-01 :ARG0 (s3la / and :op1 (s3zy / 桌椅) :op2 (s3zw / 杂物 :mod (s3dd / 等))) :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4tz / 暂停-01
        :ARG1 (s4fw / 服务-01
            :ARG0 (s4and / and :op1 (s4bs / 巴士) :op2 (s4dc / 电车))
            :quant (s4ss / 所有)
            :mod (s4jh / 几乎)
            :place (s4hk / city :name (s4hkn / name :op1 "香港"))
            :aspect habitual)
        :mod (s4du / 都)
        :duration (s4dq / temporal-quantity :quant (s4sh / 数) :unit (s4xs / 小时))
        :aspect performance)
    :op2 (s4hf / 恢复-01
        :ARG0 s4fw
        :temporal (s4pm / date-entity :dayperiod (s4xw / 下午))
        :aspect performance)
    :op3 (s4xy / 需要-01
        :ARG1 (s4gb / 关闭-01
            :ARG1 (s4zd / 站点 :quant (s4do / 多) :unit (s4ge / 个) :possessor (s4gt / company :name (s4gtn / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5fc / 发出-01
        :ARG0 (s5tw / organization :name (s5twn / name :op1 "天文台") :mod (s5jg / 机构 :mod (s5qx / 气象)))
        :ARG1 (s5xh / 信号
            :mod (s5jj / 警告 :mod (s5br / 暴雨))
            :mod (s5yl / 黄色)
            :mod (s5hs / 红色)
            :mod (s5hl / 黑色 :ARG1-of (have-degree-91 :ARG2 (s5gg / 高) :ARG3 (s5zz / 最))))
        :temporal (s5n / 内 :op1 (s5tq / temporal-quantity :quant 2 :unit (s5xs / 小时)))
        :manner (s5xj / 相继)
        :aspect performance)
    :op2 (s5wz / 维持-01
        :ARG1 (s5hy / natural-disaster :name (s5hyn / name :op1 "黑雨"))
        :mod (s5yg / 一共)
        :duration (s5cg / 超过-01 :ARG1 (s5dq / temporal-quantity :quant 16 :unit (s5xs2 / 小时)))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6qd / 启动-01
        :ARG0 (s6gv / 政府)
        :ARG1 (s6qj / 情况 :mod (s6jx / 极端))
        :mod (s6yo / 又)
        :ord (s6ord / ordinal-entity :value 1 :unit (s6ci / 次))
        :aspect performance)
    :op2 (s6tk / 停课-00
        :ARG1 (s6xx / 学校 :mod (s6q / 全) :mod (s6g / 港))
        :aspect performance)
    :op3 (s6xq / 需要-01
        :polarity -
        :ARG1 (s6sj / 上班-00 :ARG0 (s6bs / 上班族 :quant (s6dbf / 大部分)))
        :aspect state)
    :op4 (s6zj / 指-02
        :ARG0 (s6yj / government-organization :name (s6yjn / name :op1 "医管局") :mod (s6ps / 公立) :mod (s6yl / 医疗) :mod (s6jg / 机构))
        :ARG1 (s6ud / and
            :op1 (s6rr / 受伤-01
                :ARG0 (s6ren / 人 :quant 110)
                :place (s6br / 暴雨)
                :temporal (s6d / date-entity :weekday (s6wd / 星期五) :dayperiod (s6xa / 下午))
                :aspect performance)
            :op2 (s6sn / 送院-00 :ARG1 s6ren :aspect performance)
            :op3 (s6sy / 严重-01 :ARG0 (s6qk / 情况 :possessor (s6sr / 人 :quant 4)) :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7lu / 录得-01
        :ARG0 (s7tw / organization :name (s7twn / name :op1 "天文台"))
        :ARG1 (s7yl / 雨量 :quant 158.1 :unit (s7mm / 毫米) :frequency (s7rt / rate-entity-91 :ARG1 1 :ARG2 (s7xs / temporal-quantity :quant 1 :unit (s7xh / 小时))))
        :temporal (s7i / date-interval
            :op1 (s7d1 / date-entity :weekday (s7wd / 星期四) :dayperiod (s7wn / 晚) :time (s7t1 / h23m00))
            :op2 (s7d2 / date-entity :time (s7t2 / h00m00)))
        :aspect performance)
    :op2 (s7cl / 创下-01
        :ARG0 s7yl
        :ARG1 (s7jl / 纪录
            :quant (s7you / 有)
            :temporal (s7lai / 以来 :op1 (s7y / date-entity :year 1884))
            :ARG1-of (have-degree-91 :ARG2 (s7gl / 高) :ARG3 (s7zz / 最)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8yx / 影响-01
        :ARG0 (s8ry / 暴雨)
        :ARG1 (s8sz / city :name (s8szn / name :op1 "深圳"))
        :mod (s8tr / 同样)
        :aspect state)
    :op2 (s8wh / 位于-01
        :ARG0 (s8sh / station :name (s8shn / name :op1 "深圳") :mod (s8hc / 火车))
        :ARG1 (s8lh / city-district :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8ys / 遭遇-01
        :ARG0 (s8cr / 出入口)
        :ARG1 (s8sj / 浸-01 :ARG2 (s8sw / 水))
        :mod (s8tr2 / 同样)
        :aspect performance)
    :op4 (s8kr / 困-01
        :ARG1 (s8r / 人 :quant (s8yue / 约 :op1 100))
        :ARG2 (s8zn / 站内)
        :aspect performance)
    :op5 (s8kc / 开往-01
        :ARG0 (s8lc / 列车)
        :ARG1 s8sz
        :ARG2 (s8duo / 多地)
        :aspect performance)
    :op6 (s8tc / 停驶-00 :ARG1 s8lc :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9lu / 录得-01
        :ARG1 (s9jy / 降雨量 :quant 465.5 :unit (s9mm / 毫米) :duration (s9dq / temporal-quantity :quant 12 :unit (s9xs / 小时)))
        :temporal (s9d8 / date-entity :day 8)
        :aspect performance)
    :op2 (s9cx / 创下-01
        :ARG0 s9jy
        :ARG1 (s9xg / have-degree-91 :ARG2 (s9gao / 高) :ARG3 (s9xin / 新))
        :place (s9dd / 当地)
        :mod (s9tr / 同样)
        :temporal (s9lai / 以来 :op1 (s9jl / 纪录 :quant (s9you / 有)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10bd / 表示-01
        :ARG0 (s10sz / city :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10kp / 开始-01
            :ARG0 s10sz
            :ARG1 (s10px / 排洪-01 :ARG0 s10sz)
            :temporal (s10d15 / date-entity :time (s10h / h00m15))
            :aspect performance)
        :temporal (s10wf / date-entity :weekday (s10wd / 星期五) :time (s10m / h00m00))
        :aspect performance)
    :op2 (s10jd / 加大-01
        :ARG0 s10sz
        :ARG1 (s10pd2 / 排洪-01 :ARG1 (s10ll / 流量))
        :temporal (s10hou / 后 :op1 (s10tq / temporal-quantity :quant 3 :unit (s10xs / 小时)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gf / government-organization :name (s11gfn / name :op1 "港府"))
        :ARG1 (s11pz / 排洪-01 :temporal (s11h0 / h00m00))
        :temporal (s11d / date-entity :day 7 :time (s11t / h23m44))
        :aspect performance)
    :op2 (s11zm / 指-02
        :ARG0 (s11gy / 官员)
        :ARG1 (s11tz / 提早-01
            :ARG1 (s11jh / 接获-01
                :ARG0 s11gf
                :ARG1 (s11tt / 通知 :source (s11sz / city :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11mn / temporal-quantity :quant 45 :unit (s11fz / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lh / 联络-01
        :ARG0 s11gf
        :ARG1 (s11bm / 部门 :mod (s11ge / 各))
        :ARG2 (s11zb / 作准备-00 :ARG0 s11bm :aspect performance)
        :aspect performance)
    :op4 (s11bd / 表示-01
        :ARG0 s11gf
        :ARG1 (s11gx / 有关-00
            :polarity -
            :mod (s11zj / 直接)
            :ARG1 (s11sj / and
                :op1 (s11sy / 浸-01 :ARG2 (s11sw / 水) :mod (s11dz / 多区) :aspect process)
                :op2 s11pz)
            :aspect state)
        :mod (s11yo / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12xs / 形容-03
        :ARG0 (s12gf / government-organization :name (s12gfn / name :op1 "港府"))
        :ARG1 (s12ry / 雨势 :possessor (s12xg / city :name (s12xgn / name :op1 "香港")))
        :ARG2 (s12yu / 遇-01 :aspect habitual :frequency (s12ra / rate-entity-91 :ARG1 1 :ARG3 (s12tq / temporal-quantity :quant 500 :unit (s12nn / 年))))
        :aspect performance)
    :op2 (s12id / identity-91
        :ARG1 (s12jz / 记载 :mod (s12gw / 过往))
        :ARG2 (s12jj / 达到-01
            :ARG0 (s12gl / 概率 :quant (s12qq / 千分之二))
            :ARG1 (s12rv / 雨势 :mod (s12ru / 如此))
            :frequency (s12my / 每年)
            :aspect performance)
        :aspect state)
    :op3 (s12tz / 提早-01
        :ARG0 s12gf
        :ARG1 (s12yd / 应对-01 :ARG0 s12gf :aspect performance)
        :extent (s12dh / 大幅)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13cg / individual-person
        :name (s13cgn / name :op1 "陈国基")
        :ARG1-of (have-org-role-91 :ARG2 (s13zw / government-organization :name (s13zwn / name :op1 "政务司")) :ARG3 (s13sl / 司长)))
    :ARG1 (s13and / and
        :op1 (s13yr / 大-01 :ARG0 (s13yy / 雨势) :mod (s13fc / 非常) :aspect state)
        :op2 (s13id / identity-91
            :ARG1 (s13it / thing :refer-person 3rd :refer-number singular)
            :ARG2 (s13w / 遇-01 :aspect habitual :frequency (s13rt / rate-entity-91 :ARG1 1 :ARG3 (s13tq / temporal-quantity :quant 500 :unit (s13nn / 年))))
            :aspect state)
        :op3 (s13tj / 提及-01 :ARG0 (s13tt / 同事) :ARG1 s13yy :aspect performance)
        :op4 (s13dy / 大-01 :ARG0 (s13r / 雨) :mod (s13yu / 又) :aspect state)
        :op5 (s13ts / 突然-00 :ARG0 s13r :mod (s13yu2 / 又) :aspect state)
        :op6 (s13cs / have-cause-91
            :ARG1 (s13yz / 应对-01
                :polarity -
                :ARG0 (s13wm / person :refer-person 1st :refer-number plural)
                :ARG1 (s13su / natural-disaster :name (s13sun / name :op1 "苏拉"))
                :mod (s13zq / 之前)
                :aspect performance)
            :ARG2 (s13ps / 预测-01 :ARG1 (s13cd / 程度 :mod (s13lo / 低)) :aspect state))
        :op7 (s13tz / 提早-01
            :ARG1 (s13yg / 预告-01 :ARG0 s13wm :aspect performance)
            :extent (s13dh / 大幅)
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14xc / 宣布-01
        :ARG0 (s14gv / 政府)
        :ARG1 (s14qd / 启动-01 :ARG0 s14gv :ARG1 (s14qj / 状况 :mod (s14jx / 极端)) :aspect performance)
        :temporal (s14t / date-entity :time (s14h / h05m30))
        :aspect performance)
    :op2 (s14b / but-91
        :ARG1 (s14yq / 要求-02
            :ARG0 s14gv
            :ARG1 (s14xx / 学校 :mod (s14ql / 所有))
            :ARG2 (s14tk / 停课-00 :ARG1 s14xx :aspect performance)
            :aspect performance)
        :ARG2 (s14hu / 呼吁-01
            :ARG0 s14gv
            :ARG1 (s14yg / 雇主)
            :mod (s14zh / 只)
            :ARG2 (s14cj / 参考-01 :ARG0 s14yg :ARG1 (s14qk / 情况 :mod (s14tf / 台风)) :aspect performance)
            :aspect performance))
    :op3 (s14zz / 作-01
        :ARG0 s14yg
        :ARG1 (s14an / 安排 :mod (s14tx / 弹性) :mod (s14gz / 工作))
        :aspect performance)
    :op4 (s14ml / 另发-00
        :ARG1 (s14zd / 指引)
        :temporal (s14h7 / date-entity :dayperiod (s14dp / 早上) :time (s14h7t / h07m00))
        :mod (s14cai / 才)
        :aspect performance)
    :op5 (s14zi / 指-02
        :ARG0 s14zd
        :ARG1 (s14yp / 要求-02
            :polarity -
            :ARG0 s14zd
            :ARG1 (s14yw / 雇员 :mod (s14ex / 外))
            :ARG2 (s14fh / 返回-01 :ARG0 s14yw :ARG1 (s14dd / 地点 :mod (s14gz2 / 工作)) :aspect performance)
            :aspect state)
        :aspect performance)
    :op6 (s14jd / 解释-01
        :ARG0 (s14dj / 当局)
        :ARG1 (s14id / identity-91 :ARG1 s14zd :ARG2 (s14zl / 资料 :mod (s14bc / 补充)) :aspect state)
        :aspect performance)
    :op7 (s14zj / 指-02
        :ARG0 s14dj
        :ARG1 (s14xz / 行之有效-01 :ARG0 (s14jz / 机制) :aspect state)
        :mod (s14yo / 又)
        :aspect performance)
    :op8 (s14hz / 回应-01
        :polarity -
        :ARG0 s14dj
        :mod (s14zm / 正面)
        :ARG1 (s14wh / 作出-01
            :polarity -
            :ARG0 s14dj
            :ARG1 (s14yq2 / 要求-01 :ARG1 s14xx :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15sy1 / 使用-01
        :ARG1 (s15m / monetary-quantity :quant "一亿五千万" :unit (s15g / 港元))
        :ARG2 (s15dj / 搭建-01 :ARG1 (s15xt / 系统 :mod (s15jx / 紧急) :mod (s15dx / 短讯)))
        :aspect performance)
    :op2 (s15u2 / 使用-01
        :polarity -
        :ARG1 s15xt
        :place (s15br / 暴雨)
        :aspect performance)
    :op3 (s15sy2 / 说-01
        :ARG0 (s15cy / individual-person
            :name (s15cyn / name :op1 "卓永兴")
            :ARG1-of (have-org-role-91 :ARG2 (s15zw / government-organization :name (s15zwn / name :op1 "政务司")) :ARG3 (s15fz / 司长 :mod (s15fu / 副))))
        :ARG1 (s15rn / 认为-01
            :ARG0 (s15w / person :refer-person 1st :refer-number singular)
            :ARG1 (s15cs / have-cause-91
                :ARG1 (s15yj / 需要-01
                    :polarity -
                    :ARG1 (s15yy / 用-01
                        :ARG1 s15xt
                        :ARG2 (s15gc / 告知-01 :ARG1 (s15qm / 情况 :mod (s15mx / 明显)) :ARG2 (s15sm / 市民))
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15zk / 知道-01
                    :ARG0 (s15gz / 公众 :mod (s15qn / 所有) :mod (s15qq / 清醒))
                    :ARG1 (s15xy / 下-05 :ARG0 (s15rn2 / 暴雨))
                    :mod (s15du / 都)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
        (s1c :overlap s1c2)
        (s1c :overlap s1q1)
        (s1c :overlap s1xx)
        (s1c2 :overlap s1sj)
        (s1c2 :overlap s1qx)
        (s1xx :overlap s1yu)
        (document-creation-time :before s2d)
        (s2d :overlap s2j)
        (s2j :overlap s2yx)
        (s2j :overlap s2ym)
        (document-creation-time :before s3d8)
        (s3d8 :overlap s3sm)
        (s3sm :overlap s3id)
        (s3sm :overlap s3lj)
        (s3sm :overlap s3jp)
        (s3sm :overlap s3pl)
        (document-creation-time :before s4tz)
        (s4tz :overlap s4fw)
        (s4tz :overlap s4hf)
        (s4tz :overlap s4xy)
        (s4xy :overlap s4gb)
        (s4pm :overlap s4hf)
        (document-creation-time :before s5fc)
        (s5fc :overlap s5wz)
        (s5wz :overlap s5cg)
        (s5n :contained s5fc)
        (document-creation-time :before s6d)
        (s6d :overlap s6rr)
        (s6rr :overlap s6qd)
        (s6rr :overlap s6tk)
        (s6rr :overlap s6xq)
        (s6rr :overlap s6sj)
        (s6rr :overlap s6zj)
        (s6rr :overlap s6sn)
        (s6rr :overlap s6sy)
        (document-creation-time :before s7i)
        (s7i :overlap s7lu)
        (s7lu :overlap s7cl)
        (s7y :before s7lu)
        (document-creation-time :before s8yx)
        (s8yx :overlap s8wh)
        (s8yx :overlap s8ys)
        (s8ys :overlap s8sj)
        (s8yx :overlap s8kr)
        (s8yx :overlap s8kc)
        (s8yx :overlap s8tc)
        (document-creation-time :before s9d8)
        (s9d8 :overlap s9lu)
        (s9lu :overlap s9cx)
        (document-creation-time :before s10wf)
        (s10wf :overlap s10bd)
        (s10bd :overlap s10kp)
        (s10kp :before s10jd)
        (s10kp :overlap s10px)
        (s10d15 :overlap s10kp)
        (s10jd :overlap s10pd2)
        (document-creation-time :before s11d)
        (s11d :overlap s11yg)
        (s11yg :overlap s11zm)
        (s11yg :overlap s11lh)
        (s11yg :overlap s11bd)
        (s11yg :overlap s11pz)
        (s11h0 :overlap s11pz)
        (s11zm :overlap s11tz)
        (s11tz :overlap s11jh)
        (s11lh :overlap s11zb)
        (s11bd :overlap s11gx)
        (s11bd :overlap s11sy)
        (document-creation-time :before s12xs)
        (s12xs :overlap s12yu)
        (s12xs :overlap s12id)
        (s12id :overlap s12jj)
        (s12xs :overlap s12tz)
        (s12tz :overlap s12yd)
        (document-creation-time :before s13a)
        (s13a :overlap s13yr)
        (s13a :overlap s13id)
        (s13id :overlap s13w)
        (s13a :overlap s13tj)
        (s13a :overlap s13dy)
        (s13a :overlap s13ts)
        (s13a :overlap s13cs)
        (s13cs :overlap s13yz)
        (s13cs :overlap s13ps)
        (s13a :overlap s13tz)
        (s13tz :overlap s13yg)
        (document-creation-time :before s14xc)
        (s14xc :overlap s14qd)
        (s14xc :overlap s14yq)
        (s14xc :overlap s14tk)
        (s14xc :overlap s14hu)
        (s14hu :overlap s14cj)
        (s14xc :overlap s14zz)
        (s14xc :overlap s14ml)
        (s14h7 :overlap s14ml)
        (s14t :overlap s14xc)
        (s14xc :overlap s14zi)
        (s14zi :overlap s14yp)
        (s14zi :overlap s14fh)
        (s14xc :overlap s14jd)
        (s14jd :overlap s14id)
        (s14xc :overlap s14zj)
        (s14zj :overlap s14xz)
        (s14xc :overlap s14hz)
        (s14hz :overlap s14wh)
        (s14wh :overlap s14yq2)
        (document-creation-time :before s15sy1)
        (s15sy1 :overlap s15dj)
        (s15sy1 :overlap s15u2)
        (s15sy1 :overlap s15sy2)
        (s15sy2 :overlap s15rn)
        (s15rn :overlap s15cs)
        (s15cs :overlap s15yj)
        (s15yj :overlap s15yy)
        (s15yy :overlap s15gc)
        (s15cs :overlap s15zk)
        (s15zk :overlap s15xy))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1c2)
        (author :full-affirmative s1sj)
        (author :full-affirmative s1qx)
        (author :full-affirmative s1q1)
        (author :full-affirmative s1xx)
        (author :full-affirmative s1yu)
        (author :full-affirmative s2j)
        (author :full-affirmative s2yx)
        (author :full-affirmative s2ym)
        (author :full-affirmative s3id)
        (author :full-affirmative s3lj)
        (author :full-affirmative s3sm)
        (author :full-affirmative s3jp)
        (author :full-affirmative s3pl)
        (author :full-affirmative s4fw)
        (author :full-affirmative s4tz)
        (author :full-affirmative s4hf)
        (author :full-affirmative s4xy)
        (author :full-affirmative s4gb)
        (author :full-affirmative s5fc)
        (author :full-affirmative s5wz)
        (author :full-affirmative s5cg)
        (author :full-affirmative s6qd)
        (author :full-affirmative s6tk)
        (author :full-negative s6xq)
        (author :full-affirmative s6sj)
        (author :full-affirmative s6zj)
        (author :full-affirmative s6rr)
        (author :full-affirmative s6sn)
        (author :full-affirmative s6sy)
        (author :full-affirmative s7lu)
        (author :full-affirmative s7cl)
        (author :full-affirmative s8yx)
        (author :full-affirmative s8wh)
        (author :full-affirmative s8ys)
        (author :full-affirmative s8sj)
        (author :full-affirmative s8kr)
        (author :full-affirmative s8kc)
        (author :full-affirmative s8tc)
        (author :full-affirmative s9lu)
        (author :full-affirmative s9cx)
        (author :full-affirmative s10bd)
        (author :full-affirmative s10kp)
        (author :full-affirmative s10px)
        (author :full-affirmative s10jd)
        (author :full-affirmative s10pd2)
        (author :full-affirmative s11yg)
        (author :full-affirmative s11pz)
        (author :full-affirmative s11zm)
        (author :full-affirmative s11tz)
        (author :full-affirmative s11jh)
        (author :full-affirmative s11lh)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bd)
        (author :full-negative s11gx)
        (author :full-affirmative s11sy)
        (author :full-affirmative s12xs)
        (author :full-affirmative s12yu)
        (author :full-affirmative s12id)
        (author :full-affirmative s12jj)
        (author :partial-negative s12tz)
        (author :full-affirmative s12yd)
        (author :full-affirmative s13a)
        (author :full-affirmative s13yr)
        (author :full-affirmative s13id)
        (author :full-affirmative s13w)
        (author :full-affirmative s13tj)
        (author :full-affirmative s13dy)
        (author :full-affirmative s13ts)
        (author :full-affirmative s13cs)
        (author :full-negative s13yz)
        (author :neutral-affirmative s13ps)
        (author :full-affirmative s13tz)
        (author :full-affirmative s13yg)
        (author :full-affirmative s14xc)
        (author :full-affirmative s14qd)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tk)
        (author :full-affirmative s14hu)
        (author :full-affirmative s14cj)
        (author :full-affirmative s14zz)
        (author :full-affirmative s14ml)
        (author :full-affirmative s14zi)
        (author :full-negative s14yp)
        (author :full-affirmative s14fh)
        (author :full-affirmative s14jd)
        (author :full-affirmative s14id)
        (author :full-affirmative s14zj)
        (author :full-affirmative s14xz)
        (author :full-negative s14hz)
        (author :full-negative s14wh)
        (author :full-affirmative s14yq2)
        (author :full-affirmative s15sy1)
        (author :full-affirmative s15dj)
        (author :full-negative s15u2)
        (author :full-affirmative s15sy2)
        (author :full-affirmative s15rn)
        (author :full-affirmative s15cs)
        (author :full-negative s15yj)
        (author :full-affirmative s15yy)
        (author :full-affirmative s15gc)
        (author :full-affirmative s15zk)
        (author :full-affirmative s15xy))
    :coref ((s1hk :same-entity s2hk)
        (s2hk :same-entity s4hk)
        (s4hk :same-entity s12xg)
        (s1sz :same-entity s8sz)
        (s8sz :same-entity s10sz)
        (s10sz :same-entity s11sz)
        (s1r :same-entity s2bl)
        (s2bl :same-entity s5br)
        (s5br :same-entity s6br)
        (s6br :same-entity s8ry)
        (s8ry :same-entity s15br)
        (s2hw :same-entity s3hs)
        (s1dz :same-entity s14dj)
        (s1ry :same-entity s12ry)
        (s12ry :same-entity s13yy)
        (s5tw :same-entity s7tw)
        (s6gv :same-entity s14gv)
        (s6xx :same-entity s14xx)
        (s11gf :same-entity s12gf)
        (s13zw :same-entity s15zw)
        (s1sj :same-event s8sj)
        (s8sj :same-event s11sy)
        (s10px :same-event s11pz)
        (s1q1 :same-event s6qd)
        (s6qd :same-event s14qd)
        (s6tk :same-event s14tk))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 重创-01
        :ARG0 (s1r / 暴雨)
        :ARG1 (s1g / and
            :op1 (s1hk / city
                :name (s1hkn / name :op1 "香港"))
            :op2 (s1sz / city
                :name (s1szn / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1o / 出现-01
        :ARG0 (s1dd / 多地)
        :ARG1 (s1g2 / and
            :op1 (s1j / 浸-01
                :ARG2 (s1w / 水)
                :aspect process)
            :op2 (s1q2 / 倾泻-01
                :ARG1 (s1sl / 山泥)
                :aspect process))
        :aspect performance)
    :op3 (s1q / 启动-01
        :ARG0 s1hk
        :ARG1 (s1e / 情况
            :mod (s1jj / 极端)
            :duration (s1t / temporal-quantity
                :quant 16
                :unit (s1u / 小时)))
        :aspect performance)
    :op4 (s1x / 形容-03
        :ARG0 (s1dj / 当局)
        :ARG1 (s1ys / 雨势)
        :ARG2 (s1yu / 遇-01
            :aspect habitual
            :frequency (s1rf / rate-entity-91
                :ARG1 1
                :ARG3 (s1yq / temporal-quantity
                    :quant "五百"
                    :unit (s1yn / 年))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2j / 降-01
        :ARG1 (s2rain / 暴雨)
        :place (s2qu / 各区
            :part-of (s2hk / city
                :name (s2hkn / name :op1 "香港")))
        :mod (s2pb / 普遍)
        :temporal (s2qi / 起
            :op1 (s2d / date-entity :day 7))
        :cause (s2y / 影响-01
            :ARG0 (s2yd / 云带
                :mod (s2cl / 残留)
                :possessor (s2f / natural-disaster
                    :name (s2fn / name :op1 "风暴" :op2 "海葵")))
            :aspect process)
        :aspect process)
    :op2 (s2c / 涌入-01
        :ARG0 (s2hz / 洪水)
        :ARG1 (s2g / and
            :op1 (s2tt / 大堂
                :possessor (s2zx / station
                    :name (s2zxn / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2yt / 月台
                :possessor s2zx))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3is / identity-91
        :ARG1 (s3zh / 中心
            :mod (s3hd / local-region
                :name (s3hdn / name :op1 "黄大仙"))
            :mod (s3lj / 邻近
                :op1 (s3tz / 地铁站)))
        :ARG2 (s3hz / 重灾区
            :quant 1
            :unit (s3ge / 个)
            :mod (s3ling / 另))
        :aspect state)
    :op2 (s3ym / 淹没-01
        :ARG1 (s3rr / 餐厅
            :part-of (s3dc / 底层
                :mod (s3dx / 地下)))
        :temporal (s3d8 / date-entity :day 8)
        :aspect performance)
    :op3 (s3jp / 浸泡-01
        :ARG0 (s3hw / 洪水)
        :ARG1 (s3ft / 电梯
            :mod (s3fs / 扶手))
        :aspect process)
    :op4 (s3pf / 漂浮-01
        :ARG0 (s3zw / 杂物
            :ARG2-of (s3inc / include-91
                :ARG1 (s3ad / and
                    :op1 (s3zy / 桌椅)
                    :op2 (s3dd / 等))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 暂停-01
        :ARG1 (s4g / and
            :quant (s4all / 所有
                :mod (s4jh / 几乎))
            :op1 (s4bs / 服务-01
                :mod (s4bus / 巴士)
                :aspect habitual)
            :op2 (s4tm / 服务-01
                :mod (s4tr / 电车)
                :aspect habitual))
        :mod (s4du / 都)
        :duration (s4sh / temporal-quantity
            :quant (s4shu / 数)
            :unit (s4hr / 小时))
        :aspect performance)
    :op2 (s4fx / 恢复-01
        :ARG0 s4g
        :temporal (s4zz / 直至
            :op1 (s4xw / 下午))
        :aspect performance)
    :op3 (s4xy / 需要-01
        :ARG0 (s4mtr / company
            :name (s4mtrn / name :op1 "港铁"))
        :ARG1 (s4gb / 关闭-01
            :ARG1 (s4zd / 站点
                :quant (s4dn / 多)
                :unit (s4ge2 / 个)
                :part-of s4mtr)
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5fa / 发出-01
        :ARG0 (s5t / organization
            :mod (s5jg / 机构
                :mod (s5qx / 气象))
            :name (s5tn / name :op1 "天文台"))
        :ARG1 (s5and / and
            :op1 (s5sg1 / 信号
                :mod (s5c1 / 黄色))
            :op2 (s5sg2 / 信号
                :mod (s5c2 / 红色))
            :op3 (s5sg3 / 信号
                :mod (s5c3 / 黑色)
                :mod (s5rn / 暴雨)
                :mod (s5wr / 警告)
                :ARG1-of (s5hd / have-degree-91
                    :ARG2 (s5gao / 高)
                    :ARG3 (s5zui / 最)
                    :aspect state)))
        :temporal (s5n / 内
            :op1 (s5tq / temporal-quantity
                :quant "两"
                :unit (s5u / 小时)))
        :manner (s5xj / 相继)
        :aspect performance)
    :op2 (s5wc / 维持-01
        :ARG1 (s5hr / natural-disaster
            :name (s5hrn / name :op1 "黑雨"))
        :mod (s5yg / 一共)
        :duration (s5cg / 超过-01
            :ARG1 (s5tq2 / temporal-quantity
                :quant 16
                :unit (s5hh / 小时))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6qi / 启动-01
        :ARG0 (s6gov / 政府)
        :ARG1 (s6qk / 情况
            :mod (s6jx / 极端))
        :mod (s6you / 又)
        :ord (s6o / ordinal-entity
            :value 1
            :unit (s6cc / 次))
        :aspect performance)
    :op2 (s6tk / 停课-01
        :ARG0 (s6xx / 学校
            :mod (s6gw / 港
                :mod (s6q / 全)))
        :aspect performance)
    :op3 (s6wx / 无需-01
        :ARG0 (s6sj / 上班族
            :quant (s6dbf / 大部分))
        :ARG1 (s6sb / 上班-01
            :ARG0 s6sj
            :polarity -
            :aspect activity)
        :aspect state)
    :op4 (s6zh / 指-02
        :ARG0 (s6yg / organization
            :name (s6ygn / name :op1 "医管局"))
        :ARG1 (s6and / and
            :op1 (s6sh / 受伤-01
                :ARG0 (s6r / 人
                    :quant 110)
                :cause (s6rain / 暴雨)
                :temporal (s6fri / 星期五
                    :mod (s6pm / 下午))
                :aspect performance)
            :op2 (s6sy / 送院-00
                :ARG1 s6r
                :aspect performance)
            :op3 (s6yz / 严重-01
                :ARG0 (s6qg / 情况
                    :possessor (s6four / 人
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7lu / 录得-01
        :ARG0 (s7t / organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7rain / 雨量
            :quant 158.1
            :unit (s7mm / 毫米)
            :ARG1-of (s7ra / rate-entity-91
                :ARG2 (s7hh / temporal-quantity
                    :quant 1
                    :unit (s7hr / 小时))))
        :temporal (s7bt / between
            :op1 (s7a1 / date-entity
                :weekday (s7wd / 星期四)
                :dayperiod (s7wn / 晚)
                :time (s7ht / h23m00))
            :op2 (s7mn / 午夜))
        :aspect performance)
    :op2 (s7cx / 创下-01
        :ARG0 s7rain
        :ARG1 (s7hd / have-degree-91
            :ARG1 s7rain
            :ARG2 (s7gao / 高)
            :ARG3 (s7zui / 最)
            :aspect state)
        :temporal (s7lai / 以来
            :op1 (s7ex / exist-91
                :ARG1 (s7y / date-entity :year 1884)
                :ARG2 (s7rec / 纪录)
                :aspect state))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8yx / 影响-01
        :ARG0 (s8rain / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳"))
        :mod (s8tg / 同样)
        :aspect process)
    :op2 (s8wy / 位于-01
        :ARG0 (s8ts / station
            :name (s8tn / name :op1 "深圳" :op2 "火车站"))
        :ARG1 (s8lh / city-district
            :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8zy / 遭遇-00
        :ARG0 (s8cc / 出入口)
        :ARG1 (s8js / 浸-01
            :ARG2 (s8w / 水)
            :aspect process)
        :mod (s8tg2 / 同样)
        :aspect performance)
    :op4 (s8k / 困-01
        :ARG1 (s8r / 人
            :quant (s8yue / 约
                :op1 "一百"))
        :ARG2 (s8zn / 站内)
        :aspect performance)
    :op5 (s8ts2 / 停驶-00
        :ARG1 (s8lc / 列车
            :ARG0-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (s8dd / 地
                    :mod (s8duo / 多))
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9lu / 录得-01
        :ARG1 (s9rf / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米)
            :duration (s9tq / temporal-quantity
                :quant 12
                :unit (s9hr / 小时)))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9cx / 创下-01
        :ARG0 s9rf
        :ARG1 (s9hd / have-degree-91
            :ARG2 (s9gao / 高)
            :ARG3 (s9xin / 新)
            :aspect state)
        :place (s9dd / 当地)
        :mod (s9tg / 同样)
        :temporal (s9lai / 以来
            :op1 (s9ex / exist-91
                :ARG2 (s9rec / 纪录)
                :aspect state))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10bs / 表示-01
        :ARG0 (s10sz / city
            :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10ks / 开始-01
            :ARG0 s10sz
            :ARG1 (s10ph / 排洪-01
                :ARG0 s10sz
                :aspect process)
            :temporal (s10t / date-entity
                :time (s10h2 / h00m15))
            :aspect performance)
        :temporal (s10fri / 星期五
            :mod (s10mn / 午夜))
        :aspect performance)
    :op2 (s10jd / 加大-01
        :ARG0 s10sz
        :ARG1 (s10ll / 流量
            :mod (s10ph2 / 排洪-01
                :aspect process))
        :temporal (s10hh / 后
            :op1 (s10tq / temporal-quantity
                :quant "三"
                :unit (s10hx / 小时)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gw / 港府)
        :ARG1 (s11ph / 排洪-01
            :temporal (s11lin / 零时)
            :aspect process)
        :temporal (s11d / date-entity
            :day 7
            :time (s11h / h23m44))
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11gu / 官员)
        :ARG1 (s11tz / 提早-01
            :ARG1 (s11jh / 接获-01
                :ARG0 s11gw
                :ARG1 (s11tn / 通知
                    :source (s11sz / city
                        :name (s11szn / name :op1 "深圳"))))
            :ARG2 (s11mn / temporal-quantity
                :quant 45
                :unit (s11fz / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11gw
        :ARG1 (s11bm / 部门
            :mod (s11g / 各))
        :purpose (s11zu / 作-01
            :ARG1 (s11zb / 准备))
        :mod (s11bing / 并)
        :aspect performance)
    :op4 (s11bs / 表示-01
        :ARG0 s11gw
        :ARG1 (s11gx / 关系-01
            :polarity -
            :ARG0 (s11aa / and
                :op1 (s11j / 浸-01
                    :ARG2 (s11w / 水)
                    :place (s11dq / 多区)
                    :aspect process)
                :op2 s11ph)
            :mod (s11zm / 直接)
            :mod (s11xs / 似乎)
            :aspect state)
        :mod (s11you / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12gf / 港府)
        :ARG1 (s12yx / 雨势
            :possessor (s12xg / city
                :name (s12xgn / name :op1 "香港")))
        :ARG2 (s12yu / 遇-01
            :aspect habitual
            :frequency (s12rf / rate-entity-91
                :ARG1 1
                :ARG3 (s12yq / temporal-quantity
                    :quant "五百"
                    :unit (s12yn / 年))))
        :aspect state)
    :op2 (s12i / identity-91
        :ARG1 (s12jz / 雨量
            :mod (s12gz / 记载)
            :mod (s12gw / 过往))
        :ARG2 (s12d / 达到-01
            :ARG0 (s12gl / 概率
                :quant "千分之二")
            :ARG1 (s12ys / 雨势
                :mod (s12ru / 如此))
            :frequency (s12my / 每年)
            :aspect state)
        :aspect state)
    :op3 (s12t / 提早-01
        :ARG0 s12gf
        :ARG1 (s12yd / 应对-01
            :ARG0 s12gf
            :ARG1 s12yx)
        :extent (s12dx / 大幅)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13c / individual-person
        :name (s13cn / name :op1 "陈国基")
        :ARG1-of (s13hv / have-org-role-91
            :ARG2 (s13go / government-organization
                :name (s13gn / name :op1 "政务司"))
            :ARG3 (s13zs / 司长)))
    :ARG1 (s13hc / have-cause-91
        :ARG1 (s13tz / 提早-01
            :polarity -
            :ARG1 (s13yg / 预告-01
                :ARG0 (s13wm / person
                    :refer-person 1st
                    :refer-number plural))
            :extent (s13dx / 大幅)
            :manner (s13yd / 应对-01
                :ARG0 s13wm
                :ARG1 (s13tf / natural-disaster
                    :name (s13tfn / name :op1 "台风" :op2 "苏拉")))
            :aspect performance)
        :ARG2 (s13a / and
            :op1 (s13dd / 大-01
                :ARG0 (s13rs / 雨势)
                :degree intensifier
                :aspect state)
            :op2 (s13ky / 低-01
                :ARG0 (s13cd / 程度
                    :ARG1-of (s13yc / 预测-01
                        :aspect state))
                :aspect state)
            :op3 (s13id / identity-91
                :ARG1 s13rs
                :ARG2 (s13yu / 遇-01
                    :aspect habitual
                    :frequency (s13rf / rate-entity-91
                        :ARG1 1
                        :ARG3 (s13yq / temporal-quantity
                            :quant "五百"
                            :unit (s13yn / 年))))
                :aspect state))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14xj / 宣布-01
        :ARG0 (s14gov / 政府)
        :ARG1 (s14qd / 启动-01
            :ARG0 s14gov
            :ARG1 (s14zk / 状况
                :mod (s14jx / 极端))
            :aspect performance)
        :temporal (s14t / date-entity
            :dayperiod (s14cc / 清晨)
            :time (s14h / h05m30))
        :aspect performance)
    :op2 (s14yq / 要求-02
        :ARG0 s14gov
        :ARG1 (s14xx / 学校
            :quant (s14so / 所有))
        :ARG2 (s14tk / 停课-01
            :ARG0 s14xx
            :aspect performance)
        :aspect performance)
    :op3 (s14hy / 呼吁-01
        :ARG0 s14gov
        :ARG1 (s14gz / 雇主)
        :ARG2 (s14cy / 参考-01
            :ARG0 s14gz
            :ARG1 (s14tq / 情况
                :mod (s14tf / 台风))
            :purpose (s14zz / 作-01
                :ARG1 (s14fl / 安排
                    :mod (s14fx / 弹性)
                    :mod (s14gg / 工作)))
            :aspect performance)
        :mod (s14zj / 只)
        :aspect performance)
    :op4 (s14fy / 发出-01
        :ARG0 s14gov
        :ARG1 (s14zy / 指引
            :mod (s14ling / 另))
        :temporal (s14t2 / 直至
            :op1 (s14q7 / date-entity
                :dayperiod (s14zc / 早上)
                :time (s14h2 / h07m00)))
        :aspect performance)
    :op5 (s14zh / 指-02
        :ARG0 s14zy
        :ARG1 (s14yq2 / 要求-02
            :polarity -
            :ARG0 s14gov
            :ARG1 (s14yg / 雇员)
            :ARG2 (s14fh / 返回-01
                :ARG1 s14yg
                :goal (s14dd / 地点
                    :mod (s14gs / 工作))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op6 (s14jd / 解释-01
        :ARG0 (s14dj / 当局)
        :ARG1 (s14id / identity-91
            :ARG1 s14zy
            :ARG2 (s14bc / 资料
                :mod (s14bu / 补充))
            :aspect state)
        :aspect performance)
    :op7 (s14zh2 / 指-02
        :ARG0 s14dj
        :ARG1 (s14xz / 行之有效-01
            :ARG1 (s14jz / 机制)
            :aspect state)
        :aspect performance)
    :op8 (s14hy2 / 回应-01
        :polarity -
        :ARG0 s14dj
        :ARG1 (s14wh / umr-unknown)
        :temporal (s14sx / 时
            :op1 s14qd)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15sh / 使用-01
        :polarity -
        :ARG1 (s15sys / 系统
            :mod (s15jin / 紧急)
            :mod (s15dx / 短讯)
            :ARG1-of (s15bj / 搭建-01
                :ARG2 (s15m / monetary-quantity
                    :quant "一亿五千万"
                    :unit (s15gk / 港元))))
        :cause (s15r / 暴雨)
        :aspect performance)
    :op2 (s15sy / 说-01
        :ARG0 (s15zy / individual-person
            :name (s15zn / name :op1 "卓永兴")
            :ARG1-of (s15hv / have-org-role-91
                :ARG2 (s15go / government-organization
                    :name (s15gn / name :op1 "政务司"))
                :ARG3 (s15zs / 司长
                    :mod (s15fu / 副))))
        :ARG1 (s15hc / have-cause-91
            :ARG1 (s15xy / 需要-01
                :polarity -
                :ARG1 (s15fx / 发信-01
                    :instrument s15sys
                    :purpose (s15gz / 告知-01
                        :ARG1 (s15qy / 情况
                            :mod (s15ru / 如此)
                            :mod (s15mx / 明显))
                        :ARG2 (s15sm / 市民)
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :ARG2 (s15rz / 认为-01
                :ARG0 (s15wo / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15zz / 知道-01
                    :ARG0 (s15gg / 公众
                        :mod (s15qg / 清醒)
                        :quant (s15sz / 所有))
                    :mod (s15du / 都)
                    :ARG1 (s15xb / 下-05
                        :ARG0 s15r
                        :aspect performance)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
        (s1c :overlap s1o)
        (s1o :overlap s1j)
        (s1o :overlap s1q2)
        (s1c :overlap s1q)
        (s1c :overlap s1x)
        (s1x :overlap s1yu)
        (document-creation-time :before s2d)
        (s2d :overlap s2j)
        (s2j :overlap s2c)
        (s2j :before s2y)
        (document-creation-time :before s3d8)
        (s3d8 :overlap s3ym)
        (s3ym :overlap s3jp)
        (s3ym :overlap s3pf)
        (s3ym :overlap s3is)
        (document-creation-time :before s4z)
        (s4z :overlap s4bs)
        (s4z :overlap s4tm)
        (s4z :after s4fx)
        (s4fx :overlap s4zz)
        (s4z :overlap s4xy)
        (s4xy :overlap s4gb)
        (s4z :overlap s4xw)
        (document-creation-time :before s5fa)
        (s5fa :overlap s5wc)
        (s5wc :overlap s5cg)
        (s5fa :overlap s5n)
        (document-creation-time :before s6fri)
        (s6fri :overlap s6sh)
        (s6sh :overlap s6sy)
        (s6sh :overlap s6zh)
        (s6sh :overlap s6yz)
        (s6fri :overlap s6qi)
        (s6qi :overlap s6tk)
        (s6qi :overlap s6wx)
        (s6wx :overlap s6sb)
        (document-creation-time :before s7a1)
        (s7a1 :overlap s7lu)
        (s7lu :overlap s7cx)
        (s7cx :overlap s7ex)
        (s7cx :overlap s7hd)
        (document-creation-time :before s8yx)
        (s8yx :overlap s8wy)
        (s8yx :overlap s8zy)
        (s8zy :overlap s8js)
        (s8yx :overlap s8k)
        (s8yx :overlap s8kw)
        (s8kw :overlap s8ts2)
        (document-creation-time :before s9d)
        (s9d :overlap s9lu)
        (s9lu :overlap s9cx)
        (s9cx :overlap s9ex)
        (s9cx :overlap s9hd)
        (document-creation-time :before s10fri)
        (s10fri :overlap s10bs)
        (s10bs :overlap s10ks)
        (s10ks :overlap s10ph)
        (s10ks :overlap s10ph2)
        (s10ks :overlap s10t)
        (s10ks :after s10jd)
        (document-creation-time :before s11d)
        (s11d :overlap s11yg)
        (s11yg :overlap s11ph)
        (s11yg :overlap s11zh)
        (s11zh :overlap s11tz)
        (s11tz :overlap s11jh)
        (s11yg :overlap s11lk)
        (s11lk :overlap s11zu)
        (s11yg :overlap s11bs)
        (s11bs :overlap s11gx)
        (s11gx :overlap s11j)
        (s11yg :overlap s11lin)
        (document-creation-time :before s12x)
        (s12x :overlap s12i)
        (s12i :overlap s12d)
        (s12x :overlap s12t)
        (s12t :overlap s12yd)
        (s12x :overlap s12yu)
        (document-creation-time :before s13s)
        (s13s :overlap s13tz)
        (s13tz :overlap s13yg)
        (s13tz :overlap s13yd)
        (s13s :overlap s13dd)
        (s13dd :overlap s13ky)
        (s13ky :overlap s13yc)
        (s13s :overlap s13id)
        (s13id :overlap s13yu)
        (document-creation-time :before s14xj)
        (s14xj :overlap s14t)
        (s14xj :overlap s14qd)
        (s14xj :overlap s14yq)
        (s14yq :overlap s14tk)
        (s14xj :overlap s14hy)
        (s14hy :overlap s14cy)
        (s14cy :overlap s14zz)
        (s14xj :overlap s14fy)
        (s14fy :overlap s14t2)
        (s14fy :overlap s14zh)
        (s14zh :overlap s14yq2)
        (s14yq2 :overlap s14fh)
        (s14xj :overlap s14jd)
        (s14jd :overlap s14id)
        (s14xj :overlap s14zh2)
        (s14zh2 :overlap s14xz)
        (s14xj :overlap s14hy2)
        (document-creation-time :before s15sh)
        (s15sh :overlap s15bj)
        (s15sh :overlap s15sy)
        (s15sy :overlap s15rz)
        (s15rz :overlap s15zz)
        (s15zz :overlap s15xb)
        (s15sy :overlap s15xy)
        (s15xy :overlap s15fx)
        (s15fx :overlap s15gz))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1o)
        (author :full-affirmative s1j)
        (author :full-affirmative s1q2)
        (author :full-affirmative s1q)
        (author :full-affirmative s1x)
        (author :full-affirmative s1yu)
        (author :full-affirmative s2y)
        (author :full-affirmative s2j)
        (author :full-affirmative s2c)
        (author :full-affirmative s3is)
        (author :full-affirmative s3ym)
        (author :full-affirmative s3jp)
        (author :full-affirmative s3pf)
        (author :full-affirmative s4z)
        (author :full-affirmative s4bs)
        (author :full-affirmative s4tm)
        (author :full-affirmative s4fx)
        (author :full-affirmative s4xy)
        (author :full-affirmative s4gb)
        (author :full-affirmative s5fa)
        (author :full-affirmative s5wc)
        (author :full-affirmative s5cg)
        (author :full-affirmative s6qi)
        (author :full-affirmative s6tk)
        (author :full-affirmative s6wx)
        (author :full-negative s6sb)
        (author :full-affirmative s6zh)
        (author :full-affirmative s6sh)
        (author :full-affirmative s6sy)
        (author :full-affirmative s6yz)
        (author :full-affirmative s7lu)
        (author :full-affirmative s7cx)
        (author :full-affirmative s7ex)
        (author :full-affirmative s7hd)
        (author :full-affirmative s8yx)
        (author :full-affirmative s8wy)
        (author :full-affirmative s8zy)
        (author :full-affirmative s8js)
        (author :full-affirmative s8k)
        (author :full-affirmative s8kw)
        (author :full-affirmative s8ts2)
        (author :full-affirmative s9lu)
        (author :full-affirmative s9cx)
        (author :full-affirmative s9ex)
        (author :full-affirmative s9hd)
        (author :full-affirmative s10bs)
        (author :full-affirmative s10ks)
        (author :full-affirmative s10ph)
        (author :full-affirmative s10ph2)
        (author :full-affirmative s10jd)
        (author :full-affirmative s11yg)
        (author :full-affirmative s11ph)
        (author :full-affirmative s11zh)
        (author :full-affirmative s11tz)
        (author :full-affirmative s11jh)
        (author :full-affirmative s11lk)
        (author :full-affirmative s11zu)
        (author :full-affirmative s11bs)
        (author :full-negative s11gx)
        (author :full-affirmative s11j)
        (author :full-affirmative s12x)
        (author :full-affirmative s12i)
        (author :full-affirmative s12d)
        (author :partial-negative s12t)
        (author :full-affirmative s12yd)
        (author :full-affirmative s12yu)
        (author :full-affirmative s13s)
        (author :full-negative s13tz)
        (author :full-affirmative s13yg)
        (author :full-affirmative s13yd)
        (author :full-affirmative s13dd)
        (author :full-affirmative s13ky)
        (author :neutral-affirmative s13yc)
        (author :full-affirmative s13id)
        (author :full-affirmative s13yu)
        (author :full-affirmative s14xj)
        (author :full-affirmative s14qd)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tk)
        (author :full-affirmative s14hy)
        (author :full-affirmative s14cy)
        (author :full-affirmative s14zz)
        (author :full-affirmative s14fy)
        (author :full-affirmative s14zh)
        (author :full-negative s14yq2)
        (author :full-affirmative s14fh)
        (author :full-affirmative s14jd)
        (author :full-affirmative s14id)
        (author :full-affirmative s14zh2)
        (author :full-affirmative s14xz)
        (author :full-negative s14hy2)
        (author :full-negative s15sh)
        (author :full-affirmative s15bj)
        (author :full-affirmative s15sy)
        (author :full-negative s15xy)
        (author :full-affirmative s15fx)
        (author :full-affirmative s15gz)
        (author :full-affirmative s15rz)
        (author :full-affirmative s15zz)
        (author :full-affirmative s15xb))
    :coref ((s1hk :same-entity s2hk)
        (s2hk :same-entity s12xg)
        (s1sz :same-entity s8sz)
        (s8sz :same-entity s10sz)
        (s10sz :same-entity s11sz)
        (s5t :same-entity s7t)
        (s11gw :same-entity s12gf)
        (s1ys :same-entity s12yx)
        (s12yx :same-entity s13rs)
        (s13go :same-entity s15go)
        (s1dj :same-entity s14dj)
        (s6gov :same-entity s14gov)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1m2 / and
    :snt1 (s1a / and
        :op1 (s1x15 / 重创-01
            :ARG0 (s1x16 / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1c2 / city
                    :name (s1n2 / name
                        :op1 "香港"))
                :op2 (s1c / city
                    :name (s1n / name
                        :op1 "深圳")))
            :aspect performance)
        :op2 (s1x10 / 出现-01
            :ARG0 (s1x13 / 地
                :part s1a2
                :mod (s1x14 / 多))
            :ARG1 (s1a2 / and
                :op1 (s1x12 / 浸-01
                    :ARG2 (s1x18 / 水)
                    :aspect process)
                :op2 (s1x11 / 倾泻-01
                    :ARG1 (s1x17 / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a4 / and
        :op1 (s1x6 / 启动-01
            :ARG0 (s1s / s1c)
            :ARG1 (s1x7 / 情况
                :duration (s1t2 / temporal-quantity
                    :unit (s1x8 / 小时)
                    :quant 16)
                :mod (s1x9 / 极端))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1x5 / 当局)
            :ARG1 (s1x4 / 雨势)
            :ARG2 (s1x2 / 遇-01
                :aspect habitual
                :frequency (s1t / temporal-quantity
                    :unit (s1x3 / 年)
                    :quant 500))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and-91
    :op1 (s2x / 降-01
        :ARG1 (s2x2 / 暴雨)
        :place (s2x3 / 各区
            :part (s2c / city
                :name (s2n4 / name
                    :op1 "香港")))
        :manner (s2x5 / 普遍)
        :cause (s2x6 / 影响-01
            :ARG0 (s2x7 / 云带
                :ARG0-of (s2x4 / 残留-01
                    :cause (s2n2 / natural-disaster
                        :name (s2n3 / name
                            :op1 (s2x9 / 海葵))
                        :ARG1-of (s2i2 / identity-91
                            :ARG2 (s2x8 / 风暴)))))
            :aspect performance)
        :aspect state
        :temporal (s2x10 / 起
            :op1 (s2d / date-entity
                :day 7)))
    :op2 (s2x11 / 涌入-01
        :ARG0 (s2x12 / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2x13 / 大堂)
            :op2 (s2x15 / 月台)
            :part (s2s / station
                :name (s2n / name
                    :op1 "黄大仙"
                    :op2 "站")
                :part (s2x14 / 港铁)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and-91
    :op1 (s3i2 / identity-91
        :ARG1 (s3b / building
            :name (s3n / name
                :op1 "黄大仙"
                :op2 "中心")
            :ARG0-of (s3x / 邻近-01
                :ARG1 (s3x2 / 地铁站)
                :aspect state))
        :ARG2 (s3x6 / 重灾区
            :mod (s3x7 / 另)
            :quant 1
            :unit (s3x8 / 个))
        :aspect state)
    :op2 (s3x9 / 淹没-01
        :ARG1 (s3x10 / 餐厅
            :place (s3x11 / 底层
                :mod (s3x12 / 地下)))
        :aspect performance
        :temporal (s3d / date-entity
            :day 8))
    :op3 (s3x13 / 浸泡-01
        :ARG1 (s3x14 / 电梯
            :mod (s3x15 / 扶手))
        :ARG2 (s3x16 / 洪水)
        :aspect state)
    :op4 (s3x17 / 漂浮-01
        :ARG0 (s3x18 / 杂物
            :ARG2-of (s3i3 / include-91
                :ARG1 (s3a2 / and
                    :op1 (s3x3 / 桌椅)
                    :op2 (s3x4 / 等))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and-91
    :op1 (s4x / 暂停-01
        :ARG1 (s4x2 / 服务-01
            :mod (s4a2 / and
                :op1 (s4x11 / 巴士)
                :op2 (s4x10 / 电车)
                :quant (s4x3 / 所有
                    :mod (s4x4 / 几乎))
                :place (s4c / city
                    :name (s4n / name
                        :op1 "香港"))))
        :duration (s4t / temporal-quantity
            :quant "数"
            :unit (s4u / 小时))
        :mod (s4m / 都)
        :aspect performance)
    :op2 (s4x5 / 恢复-01
        :ARG1 s4x2
        :temporal (s4x6 / 直至
            :op1 (s4t2 / 下午))
        :aspect performance)
    :op3 (s4x7 / 需要-01
        :ARG1 (s4x8 / 关闭-01
            :ARG1 (s4x9 / 站点
                :quant "多"
                :unit (s4x12 / 个)
                :part (s4x13 / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name
                :op1 "天文台")
            :mod (s5x3 / 气象))
        :ARG1 (s5x5 / 信号
            :mod (s5x6 / 警告)
            :mod (s5x7 / 暴雨)
            :mod (s5a2 / and
                :op1 (s5x8 / 黄色)
                :op2 (s5x9 / 红色)
                :op3 (s5x10 / 黑色
                    :ARG1-of (s5i2 / identity-91
                        :ARG2 (s5x11 / 级别
                            :ARG1-of (s5h / have-degree-91
                                :ARG2 (s5x15 / 高)
                                :ARG3 (s5x17 / 最)))))))
        :temporal (s5x12 / 内
            :quant 2
            :unit (s5x13 / 小时))
        :aspect performance
        :manner (s5x16 / 相继))
    :op2 (s5x14 / 维持-01
        :ARG1 (s5n4 / natural-disaster
            :name (s5n5 / name
                :op1 "黑雨"))
        :duration (s5x2 / 超过-01
            :ARG1 (s5t / temporal-quantity
                :unit (s5x4 / 小时)
                :quant 16)
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6s / 情况
            :mod (s6e / 极端))
        :mod (s6a2 / 又)
        :aspect performance
        :cause-of (s6a3 / and
            :op1 (s6x2 / 停课-01
                :ARG0 (s6s2 / 学校
                    :possessor-of (s6x7 / 港
                        :mod (s6x8 / 全)))
                :aspect performance)
            :op2 (s6x3 / 上班-01
                :ARG0 (s6w / 上班族
                    :mod (s6m / 大部分))
                :polarity -
                :aspect state))
        :ord (s6o / ordinal-entity
            :unit (s6x19 / 次)
            :value 1))
    :op2 (s6x4 / 指-02
        :ARG0 (s6g3 / government-organization
            :name (s6n2 / name
                :op1 "医管局")
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x9 / 机构
                    :mod (s6x10 / 公立)
                    :mod (s6x11 / 医疗))))
        :ARG1 (s6a4 / and
            :op1 (s6c / consecutive
                :op1 (s6x5 / 受伤-01
                    :ARG0 (s6x21 / 人
                        :quant 110)
                    :aspect performance
                    :temporal (s6x13 / 暴雨))
                :op2 (s6x6 / 送院-00
                    :ARG0 (s6x14 / 人)
                    :aspect performance))
            :op2 (s6x15 / 严重-01
                :ARG0 (s6x16 / 情况
                    :possessor-of (s6x17 / 人
                        :quant 4))
                :aspect state)
            :temporal (s6d / date-entity
                :weekday (s6x12 / 星期五)
                :dayperiod (s6x20 / 下午)))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name
            :op1 "天文台"))
    :ARG1 (s7x4 / 雨量
        :quant 158.1
        :unit (s7x5 / 毫米)
        :frequency (s7x3 / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7x11 / 高)
            :ARG3 (s7x12 / 最)
            :range (s7x13 / 以来
                :op1 (s7x14 / 纪录
                    :ARG1-of (s7h2 / have-start-91
                        :ARG2 (s7d2 / date-entity
                            :year 1884))))))
    :aspect performance
    :duration (s7r / range-91
        :ARG1 (s7d3 / date-entity
            :time (s7x7 / 23h00m))
        :ARG2 (s7d4 / date-entity
            :dayperiod (s7x2 / 午夜))
        :temporal (s7d / date-entity
            :weekday (s7x6 / 星期四)
            :dayperiod (s7x16 / 晚))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 影响-01
        :ARG0 (s8x5 / 暴雨)
        :ARG1 (s8c / city
            :name (s8n / name
                :op1 "深圳")
            :ARG0-of (s8x3 / 隔-01
                :ARG1 (s8x16 / 河
                    :quant 1)
                :aspect state))
        :mod (s8x6 / 同样)
        :aspect performance)
    :op2 (s8x7 / 遭遇-01
        :ARG0 (s8x8 / 出入口
            :part (s8s / station
                :name (s8n2 / name
                    :op1 "深圳"
                    :op2 "火车站")
                :ARG0-of (s8x2 / 位于-01
                    :ARG1 (s8c2 / city-district
                        :name (s8n3 / name
                            :op1 "罗湖")))))
        :ARG1 (s8x11 / 浸-01
            :ARG2 (s8x19 / 水)
            :aspect process)
        :mod (s8x12 / 同样)
        :aspect performance
        :cause-of (s8a2 / and
            :op1 (s8x17 / 困-01
                :ARG1 (s8x20 / 人
                    :quant (s8x21 / 约
                        :quant 100))
                :ARG2 (s8x18 / 站内
                    :part s8s)
                :aspect state)
            :op2 (s8x4 / 停驶-00
                :ARG1 (s8x9 / 列车
                    :ARG0-of (s8x10 / 开往-01
                        :ARG1 (s8x15 / 深圳)
                        :ARG2 (s8x13 / 地
                            :mod (s8x14 / 多))))
                :aspect state))))

# ::snt 9
# sentence level graph:
(s9x / 录得-01
    :ARG1 (s9x2 / 降雨量
        :quant 465.5
        :unit (s9x3 / 毫米)
        :duration (s9x4 / 小时
            :quant 12)
        :ARG1-of (s9h / have-degree-91
            :ARG2 (s9x5 / 高)
            :ARG3 (s9x6 / 新)
            :range (s9x7 / 以来
                :op1 (s9x8 / 纪录
                    :ARG2-of (s9e / exist-91
                        :ARG1 (s9x9 / 当地))))))
    :temporal (s9d / date-entity
        :day 8)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c2 / city
        :name (s10n / name
            :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10x2 / 排洪-01
            :aspect activity
            :temporal (s10d2 / date-entity
                :time (s10x8 / 00h15m)))
        :op2 (s10x3 / 加大-01
            :ARG1 (s10x4 / 流量
                :mod (s10x5 / 排洪-01)
                :aspect performance)
            :aspect performance
            :temporal (s10x7 / 后
                :op1 (s10t / temporal-quantity
                    :unit (s10x9 / 小时)
                    :quant 3))))
    :temporal (s10d3 / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10x6 / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name
                :op1 "港府"))
        :ARG1 (s11x2 / 排洪-01
            :temporal (s11d / date-entity
                :time (s11x19 / 00h00m))
            :aspect activity)
        :aspect performance
        :temporal (s11d3 / date-entity
            :day 7
            :time (s11x21 / 23h44m)))
    :op2 (s11x3 / 指-02
        :ARG0 (s11x12 / 官员)
        :ARG1 (s11a3 / and
            :op1 (s11x4 / 接获-01
                :ARG0 s11g
                :ARG1 (s11x13 / 通知
                    :source (s11c / city
                        :name (s11n2 / name
                            :op1 "深圳")))
                :temporal (s11x5 / 提早-01
                    :ARG2 (s11t / temporal-quantity
                        :unit (s11x9 / 分钟)
                        :quant 45))
                :aspect performance)
            :op2 (s11x6 / 联络-01
                :ARG0 s11g
                :ARG1 (s11x14 / 部门
                    :mod (s11x15 / 各))
                :ARG2 (s11x7 / 准备-02
                    :ARG0 (s11s / s11x15)
                    :aspect process)
                :aspect performance))
        :aspect state)
    :op3 (s11x8 / 表示-01
        :ARG0 s11g
        :ARG1 (s11e / exist-91
            :ARG1 (s11a2 / and
                :op1 (s11x10 / 浸-01
                    :ARG2 (s11x16 / 水)
                    :aspect process
                    :place (s11x17 / 区
                        :mod (s11x18 / 多)))
                :op2 s11x2)
            :ARG2 (s11x20 / 关系
                :mod (s11x11 / 直接))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / 形容-01
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "港府"))
    :ARG1 (s12r / 雨势
        :possessor-of (s12l2 / city
            :name (s12n2 / name
                :op1 "香港")))
    :ARG2 (s12e / 遇-01
        :frequency (s12r3 / rate-entity-91
            :ARG1 1
            :ARG3 (s12t / temporal-quantity
                :quant 500
                :unit (s12x3 / 年)))
        :aspect habitual)
    :aspect state
    :ARG1-of (s12h2 / have-reason-91
        :ARG2 (s12h3 / have-value-91
            :ARG1 (s12x4 / 概率
                :mod (s12x6 / 达到-01
                    :ARG1 (s12x8 / 雨势
                        :mod (s12x9 / 如此))
                    :frequency (s12r5 / rate-entity-91
                        :ARG3 (s12t2 / temporal-quantity
                            :quant 1
                            :unit (s12x7 / 年)))))
            :ARG2 (s12r2 / rate-entity-91
                :ARG1 (s12x5 / 千分之二))
            :source (s12x10 / 雨量
                :ARG1-of (s12x11 / 记载-01
                    :aspect performance
                    :temporal (s12x12 / 过往)))
            :ARG2-of (s12h4 / have-reason-91
                :ARG1 (s12x2 / 应对-01
                    :aspect state
                    :ARG1-of (s12x13 / 提早-01
                        :ARG2 (s12x14 / 大幅))
                    :polarity -)))))

# ::snt 13
# sentence level graph:
(s13x / 说-01
    :ARG0 (s13i2 / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13n2 / name
                    :op1 "政务司"))
            :ARG3 (s13r / 司长)))
    :ARG1 (s13a2 / and
        :op1 (s13x2 / 大-01
            :ARG0 (s13x17 / 雨势
                :possessor-of (s13x20 / 大雨
                    :mod (s13x15 / 这场))
                :ARG1-of (s13h3 / have-degree-92
                    :ARG2 (s13x14 / 非常)))
            :aspect state)
        :op2 (s13x13 / 提及-01
            :ARG0 (s13x22 / 同事
                :ARG2-of (s13h2 / have-rel-role-91
                    :ARG1 s13i2))
            :ARG1 (s13x23 / 遇-01
                :ARG1 s13x20
                :aspect habitual
                :frequency (s13r2 / rate-entity
                    :ARG1 1
                    :ARG3 (s13t / temporal-quantity
                        :quant 500
                        :unit (s13x12 / 年))))
            :aspect performance
            :mod (s13x5 / 正如))
        :op3 (s13a3 / and
            :op1 (s13x26 / 大-01
                :ARG0 s13x20
                :aspect state)
            :op2 (s13x28 / 突然-01
                :ARG0 s13x20
                :aspect state)
            :ARG2-of (s13h4 / have-reason-91
                :ARG1 (s13x3 / 低-01
                    :ARG0 (s13x16 / 程度
                        :possessor s13x20
                        :mod (s13x18 / 可预测))
                    :aspect state
                    :mod (s13x4 / 很)
                    :ARG2-of (s13h5 / have-reason-91
                        :ARG1 (s13x6 / 预告-01
                            :ARG0 (s13p / person
                                :refer-person 2nd
                                :refer-number plural)
                            :ARG1 s13x20
                            :ARG1-of (s13x7 / 提早-01
                                :ARG2 (s13x8 / 大幅))
                            :example (s13x9 / 应对-01
                                :ARG0 (s13s / s13p)
                                :ARG1 (s13n3 / natural-disaster
                                    :name (s13n4 / name
                                        :op1 "台风"
                                        :op2 "苏拉"))
                                :aspect performance)
                            :polarity -
                            :aspect performance)))))
        :quote s13x)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / and
    :snt1 (s14a3 / and
        :op1 (s14x / 宣布-01
            :ARG0 (s14x9 / 政府)
            :ARG1 (s14x4 / 启动-01
                :ARG1 (s14x7 / 状况
                    :mod (s14x8 / 极端))
                :aspect performance)
            :temporal (s14d / date-entity
                :dayperiod (s14x2 / 清晨)
                :time (s14x3 / 05h30m))
            :aspect performance)
        :op2 (s14b / but-91
            :ARG1 (s14x5 / 要求-01
                :ARG0 s14x9
                :ARG1 (s14x6 / 停课-01
                    :ARG0 (s14x10 / 学校
                        :mod (s14x11 / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14x12 / 呼吁-01
                :ARG0 s14x9
                :ARG1 (s14x47 / 雇主)
                :ARG2 (s14x17 / 参考-01
                    :ARG0 (s14x16 / 雇主)
                    :ARG1 (s14x22 / 情况
                        :possessor-of (s14x23 / 台风))
                    :ARG2 (s14x18 / 作-01
                        :ARG0 s14x16
                        :ARG1 (s14x19 / 安排-01
                            :ARG1 (s14x20 / 工作-01
                                :aspect process)
                            :mod (s14x21 / 弹性)
                            :aspect process)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :op3 (s14x24 / 发-01
            :ARG0 s14x9
            :ARG1 (s14x25 / 指引
                :ARG1-of (s14i3 / identity-91
                    :ARG1 (s14x27 / 要求-02
                        :ARG1 (s14x31 / 雇员
                            :subtraction (s14x32 / 人员
                                :mod (s14x33 / 必要)))
                        :ARG2 (s14x28 / 返回-01
                            :ARG1 (s14x29 / 地点
                                :place-of (s14x26 / 工作-01
                                    :aspect habitual))
                            :aspect performance)
                        :polarity -
                        :aspect state)))
            :aspect performance
            :mod (s14x30 / 另)
            :temporal (s14x48 / 直至
                :op1 (s14d2 / date-entity
                    :time (s14x49 / 许
                        :op1 (s14x50 / 07h00m))
                    :dayperiod (s14x51 / 早上)))))
    :snt2 (s14a4 / and
        :op1 (s14x13 / 解释-01
            :ARG0 (s14x34 / 当局)
            :ARG3 (s14i2 / identity-91
                :ARG1 s14x25
                :ARG2 (s14x36 / 资料
                    :mod (s14x37 / 补充))
                :aspect state)
            :aspect state)
        :op2 (s14x14 / 指-02
            :ARG0 s14x34
            :ARG1 (s14x38 / 行之有效-01
                :ARG0 (s14x39 / 机制)
                :aspect state)
            :aspect state)
        :op3 (s14x15 / 回应-01
            :ARG0 s14x34
            :ARG2 (s14u / umr-unknown
                :ARG2-of (s14h / have-reason-91
                    :ARG1 (s14x35 / 作出-01
                        :ARG1 (s14x45 / 要求-02)
                        :aspect performance
                        :polarity -
                        :temporal (s14x41 / 启动-01
                            :ARG0 s14x34
                            :ARG1 (s14x42 / 情况
                                :mod (s14x43 / 极端))
                            :aspect performance)
                        :manner (s14x44 / 一并))))
            :manner (s14x40 / 正面)
            :polarity -
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a2 / and
    :op1 (s15x / 使用-01
        :ARG1 (s15x6 / 系统
            :mod (s15x8 / 短讯
                :mod (s15x7 / 紧急))
            :ARG1-of (s15x2 / 搭建-01
                :aspect performance
                :manner (s15x12 / 使用-01
                    :ARG1 (s15m / monetary-quantity
                        :unit (s15x3 / 港元)
                        :quant "一亿五千万"))))
        :temporal (s15x4 / 暴雨)
        :polarity -
        :aspect performance)
    :op2 (s15x5 / 说-01
        :ARG0 (s15i3 / individual-person
            :name (s15n2 / name
                :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15n / name
                        :op1 "政务司"))
                :ARG3 (s15x9 / 副司长)))
        :ARG1 (s15x10 / 认为-01
            :ARG0 (s15p / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15x28 / 必要-01
                :ARG0 (s15x29 / 告知-01
                    :ARG1 (s15x18 / 情况
                        :mod (s15x19 / 明显
                            :mod (s15x20 / 如此)))
                    :ARG2 (s15x21 / 市民)
                    :instrument s15x6
                    :aspect performance)
                :polarity -
                :aspect state
                :ARG1-of (s15h2 / have-reason-91
                    :ARG2 (s15x11 / 知道-01
                        :ARG0 (s15x25 / 公众
                            :mod (s15x26 / 所有)
                            :mod (s15x27 / 清醒))
                        :ARG1 (s15x23 / 下-05
                            :ARG0 (s15x24 / 暴雨)
                            :aspect performance)
                        :aspect state))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x15)
        (s1x15 :overlap s1x10)
        (s1x15 :after s1x6)
        (s1x15 :after s1x)
        (s1x10 :overlap s1x12)
        (s1x10 :overlap s1x11)
        (present-reference :overlap s1x2)
        (document-creation-time :before s2x4)
        (s2x4 :overlap s2x)
        (s2x :overlap s2x11)
        (s2x :overlap s2x10)
        (s2x4 :overlap s2x6)
        (s3d :contained s3x9)
        (s3x9 :overlap s3x13)
        (s3x13 :overlap s3x17)
        (s2x11 :after s3d)
        (s4x :after s4x5)
        (document-creation-time :overlap s4x2)
        (s4x2 :overlap s4x)
        (s4x :overlap s4x7)
        (s4x7 :overlap s4x8)
        (document-creation-time :before s5x12)
        (s5x12 :contained s5x)
        (s5x12 :overlap s5x14)
        (s5x14 :overlap s5x2)
        (document-creation-time :before s6x)
        (s6x :after s6x2)
        (s6x :after s6x3)
        (document-creation-time :before s6x4)
        (s6x4 :before s6d)
        (s6d :contained s6x5)
        (s6x5 :after s6x6)
        (s6d :contained s6x6)
        (s6d :overlap s6x15)
        (document-creation-time :before s7r)
        (s7r :contained s7x)
        (s7x :before s7h2)
        (document-creation-time :before s8x)
        (s8x :overlap s8x7)
        (s8x7 :overlap s8x17)
        (s8x7 :overlap s8x10)
        (s8x7 :overlap s8x11)
        (s8x10 :overlap s8x4)
        (present-reference :overlap s8x3)
        (present-reference :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :contained s9x)
        (s9x :before s9e)
        (document-creation-time :before s10d3)
        (s10d3 :contained s10x)
        (s10d3 :after s10d2)
        (s10d2 :overlap s10x2)
        (s10d2 :after s10x7)
        (s10x7 :contained s10x3)
        (s10x2 :overlap s10x7)
        (document-creation-time :before s11d3)
        (s11d3 :after s11d)
        (s11d :overlap s11x2)
        (s11d3 :contained s11x)
        (s11x :overlap s11x3)
        (s11d3 :before s11x5)
        (s11x5 :contained s11x4)
        (s11x4 :after s11x6)
        (s11x6 :after s11x7)
        (s11x3 :after s11x8)
        (s11x8 :after s11x10)
        (s11x8 :after s11e)
        (document-creation-time :before s12x)
        (present-reference :overlap s12e)
        (present-reference :overlap s12x6)
        (s12x :overlap s12x11)
        (s12x :before s12x13)
        (s12x13 :before s12x2)
        (document-creation-time :before s13x)
        (s13x :overlap s13x2)
        (s13x :before s13x13)
        (present-reference :overlap s13x23)
        (s13x :overlap s13x26)
        (s13x :overlap s13x28)
        (s13x :overlap s13x3)
        (s13x13 :before s13x9)
        (s13x13 :before s13x7)
        (s13x7 :overlap s13x6)
        (document-creation-time :before s14d)
        (s14d :contained s14x)
        (s14x :after s14x4)
        (s14x :overlap s14x5)
        (s14x5 :after s14x6)
        (s14x5 :overlap s14x12)
        (s14x12 :after s14x17)
        (s14x17 :after s14x18)
        (s14x18 :after s14x20)
        (s14x18 :overlap s14x19)
        (s14d :after s14d2)
        (s14d2 :contained s14x24)
        (s14x24 :overlap s14x27)
        (s14x27 :overlap s14x26)
        (s14x24 :after s14x28)
        (s14x24 :after s14x13)
        (s14x13 :overlap s14x14)
        (s14x14 :overlap s14x38)
        (s14x14 :overlap s14x15)
        (s14x15 :before s14x41)
        (s14x41 :overlap s14x35)
        (s14x35 :overlap s14x45)
        (document-creation-time :before s15x12)
        (s15x12 :overlap s15x2)
        (s15x2 :after s15x4)
        (s15x4 :contained s15x)
        (s15x :after s15x5)
        (s15x5 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (s15x10 :overlap s15x28)
        (s15x28 :overlap s15x29))
    :modal ((root :modal author)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x17)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4x7)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x14)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-negative s6x3)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x15)
        (author :full-affirmative s6x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x17)
        (author :full-affirmative s8x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x3)
        (author :full-affirmative s10x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x6)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x10)
        (author :neutral-affirmative s11e)
        (author :full-affirmative s11x8)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12e)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x11)
        (author :full-negative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x23)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x26)
        (author :full-affirmative s13x28)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x9)
        (author :full-negative s13x6)
        (author :full-affirmative s13x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x20)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x18)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x12)
        (author :full-affirmative s14x26)
        (author :full-affirmative s14x28)
        (author :full-negative s14x27)
        (author :full-affirmative s14x24)
        (author :full-affirmative s14i2)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x38)
        (author :full-affirmative s14x14)
        (author :full-affirmative s14x35)
        (author :full-negative s14x35)
        (author :full-affirmative s14x41)
        (author :full-negative s14x15)
        (root :modal author)
        (s15i3 :full-affirmative s15x11)
        (root :modal author)
        (author :full-affirmative s15x2)
        (author :full-negative s15x)
        (author :full-affirmative s15x29)
        (author :full-negative s15x28)
        (author :full-affirmative s15x23)
        (author :full-affirmative s15x11)
        (s15i3 :full-negative s15x28))
    :coref ((s8c :same-entity s9x9)
        (s8x5 :same-event s13x20)))

### Differences between run 1 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; and; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; and :op2 形容-03; 遇-01 :frequency temporal-quantity
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-03; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 各区 :part city; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴; 风暴; 影响-01 :aspect performance ... (9 more)
  you have, the gold does not: and :op1 降-01; 降-01 :mod 普遍; city :part 各区; 降-01 :temporal date-entity; 云带 :mod 残留; 残留; 云带 :mod natural-disaster; name :op1 "风暴"; name :op2 "海葵"; 影响-01 :aspect state; 降-01 :aspect process; and :op2 涌入-01; and; station :part 大堂 ... (6 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; and-91 :op2 淹没-01; 餐厅 :place 底层; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state ... (7 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod 黄大仙; 黄大仙; 邻近-01 :ARG0 中心; and :op2 淹没-01; 淹没-01 :ARG0 洪水; 底层 :part 餐厅; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; and :op4 漂浮-01; 漂浮-01 :ARG0 and ... (4 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至; 直至 :op1 下午; and-91 :op3 需要-01; 站点 :quant "多" ... (2 more)
  you have, the gold does not: and :op1 暂停-01; 服务-01 :ARG0 and; and; 服务-01 :quant 所有; 服务-01 :mod 几乎; 服务-01 :place city; 服务-01 :aspect habitual; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务-01; 恢复-01 :temporal date-entity; date-entity; date-entity :dayperiod 下午 ... (8 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 信号 :mod 暴雨; 信号 :mod and; and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高 ... (4 more)
  you have, the gold does not: organization :mod 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 信号 :mod 黄色; 信号 :mod 红色; 信号 :mod 黑色; None :ARG1 黑色; None; None :ARG2 高; None :ARG3 最; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :mod 一共 ... (3 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 停课-01; 停课-01 :ARG0 学校; 港 :possessor 学校; 港 :mod 全; 停课-01 :aspect performance; and :op2 上班-01; 上班-01; 上班-01 :ARG0 上班族; 上班族 :mod 大部分; 上班-01 :polarity -; 上班-01 :aspect state; and :op2 指-02 ... (16 more)
  you have, the gold does not: and :op2 停课-00; 停课-00; 停课-00 :ARG1 学校; 学校 :mod 全; 学校 :mod 港; 停课-00 :aspect performance; and :op3 需要-01; 需要-01; 需要-01 :polarity -; 需要-01 :ARG1 上班-00; 上班-00; 上班-00 :ARG0 上班族; 上班族 :quant 大部分; 需要-01 :aspect state ... (11 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity ... (7 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时; 录得-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-entity :time h23m00 ... (17 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :aspect performance; and :op2 遭遇-01; 出入口 :part station; name :op2 "火车站"; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01 ... (11 more)
  you have, the gold does not: 影响-01 :aspect state; and :op2 位于-01; station :mod 火车; 火车; 位于-01 :aspect state; and :op3 遭遇-01; and :op4 困-01; 约 :op1 100; 困-01 :aspect performance; and :op5 开往-01; 开往-01 :ARG1 city; 开往-01 :ARG2 多地; 多地; 开往-01 :aspect performance ... (2 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 have-degree-91; 创下-01 :place 当地; 创下-01 :mod 同样; 同样; 创下-01 :temporal 以来 ... (3 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 加大-01 :ARG1 流量; 流量 :mod 排洪-01; 流量 :aspect performance; date-entity :dayperiod 午夜; 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect performance; date-entity :time h00m00; h00m00; 加大-01 :ARG0 city; 加大-01 :ARG1 排洪-01 ... (1 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :temporal 提早-01; and :op2 联络-01; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15 ... (17 more)
  you have, the gold does not: 排洪-01 :temporal h00m00; h00m00; date-entity :time h23m44; h23m44; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG2 作准备-00; 作准备-00; 作准备-00 :ARG0 部门; 作准备-00 :aspect performance; and :op4 表示-01 ... (10 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91 ... (20 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 记载; 记载; 记载 :mod 过往; identity-91 :ARG2 达到-01 ... (12 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; and :op2 提及-01; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (42 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 government-organization; None :ARG3 司长; 大-01 :mod 非常; and :op2 identity-91; identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91 ... (34 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; date-entity :dayperiod 清晨; 清晨; date-entity :time 05h30m; 05h30m; but-91 :ARG1 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 停课-01; 停课-01 :ARG0 学校; 停课-01 :aspect performance; 雇主; 台风 :possessor 情况 ... (57 more)
  you have, the gold does not: 启动-01 :ARG0 政府; date-entity :time h05m30; h05m30; but-91 :ARG1 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 要求-02 :ARG2 停课-00; 停课-00; 停课-00 :ARG1 学校; 停课-00 :aspect performance; 要求-02 :aspect performance; 呼吁-01 :mod 只; 只; 情况 :mod 台风 ... (39 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01 :temporal 暴雨; and :op2 说-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此 ... (9 more)
  you have, the gold does not: 使用-01 :ARG2 搭建-01; 系统 :mod 紧急; and :op2 使用-01; 使用-01 :place 暴雨; 使用-01 :aspect performance; and :op3 说-01; None :ARG1 individual-person; None; None :ARG2 government-organization; None :ARG3 司长; 司长; 司长 :mod 副; 副; 认为-01 :ARG1 have-cause-91 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :overlap 维持-01(s5)); (document-creation-time :before 启动-01(s6)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (document-creation-time :before 指-02(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (author :full-affirmative 停课-01(s6)); (author :full-negative 上班-01(s6)); (document-creation-time :before range-91(s7)); (range-91(s7) :contained 录得-01(s7)) ... (100 more)
  you have, the gold does not: (重创-01(s1) :overlap 启动-01(s1)); (重创-01(s1) :overlap 形容-03(s1)); (形容-03(s1) :overlap 遇-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 影响-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (淹没-01(s3) :overlap identity-91(s3)); (淹没-01(s3) :overlap 邻近-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (洪水(s2) :same-entity 洪水(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 服务-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (date-entity(s4) :overlap 恢复-01(s4)); (author :full-affirmative 服务-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (暴雨(s2) :same-entity 暴雨(s5)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 受伤-01(s6)); (受伤-01(s6) :overlap 启动-01(s6)); (受伤-01(s6) :overlap 停课-00(s6)); (受伤-01(s6) :overlap 需要-01(s6)) ... (126 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; and; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; and :op2 形容-03; 遇-01 :frequency temporal-quantity ... (2 more)
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-03; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity :quant "五百"; 形容-03 :aspect state
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 各区 :part city; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴; 风暴; 影响-01 :aspect performance ... (7 more)
  you have, the gold does not: and :op1 降-01; city :part 各区; 降-01 :mod 普遍; 云带 :mod 残留; 残留; 云带 :possessor natural-disaster; name :op1 "风暴"; name :op2 "海葵"; 影响-01 :aspect process; 降-01 :aspect process; and :op2 涌入-01; and; 大堂 :possessor station; name :op1 "港铁" ... (3 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; and-91 :op2 淹没-01; 餐厅 :place 底层; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水 ... (2 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod local-region; local-region; local-region :name name; 中心 :mod 邻近; 邻近; 邻近 :op1 地铁站; and :op2 淹没-01; 底层 :part 餐厅; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect process ... (2 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01 :mod and; and :op1 巴士; and :op2 电车; and :place city; city; city :name name; name :op1 "香港"; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; and-91 :op3 需要-01 ... (3 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 and; and; and :op1 服务-01; 服务-01 :mod 巴士; 服务-01 :aspect habitual; and :op2 服务-01; 服务-01; 服务-01 :mod 电车; 服务-01 :aspect habitual; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 and ... (8 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 发出-01 :ARG1 信号; 信号 :mod and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; 内 :quant 2; 内 :unit 小时
  you have, the gold does not: organization :mod 机构; 机构; 机构 :mod 气象; 发出-01 :ARG1 and; and :op1 信号; 信号 :mod 黄色; and :op2 信号; 信号; 信号 :mod 红色; and :op3 信号; 信号; 信号 :mod 黑色; have-degree-91 :ARG1 信号; have-degree-91 :aspect state ... (6 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :aspect state; and :op2 指-02; 指-02 :ARG0 government-organization; government-organization; government-organization :name name; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 机构; 机构 ... (18 more)
  you have, the gold does not: and :op2 停课-01; 学校 :mod 港; and :op3 无需-01; 无需-01; 无需-01 :ARG0 上班族; 上班族 :quant 大部分; 无需-01 :ARG1 上班-01; 上班-01 :aspect activity; 无需-01 :aspect state; and :op4 指-02; 指-02 :ARG0 organization; organization; organization :name name; and :op1 受伤-01 ... (7 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; 每小时; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; date-entity :time 23h00m; 23h00m; range-91 :ARG2 date-entity; date-entity ... (3 more)
  you have, the gold does not: and; and :op1 录得-01; rate-entity-91 :ARG1 雨量; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时; 录得-01 :temporal between; between; between :op1 date-entity; date-entity :time h23m00; h23m00 ... (13 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :aspect performance; and :op2 遭遇-01; 遭遇-01; 遭遇-01 :ARG0 出入口; 出入口 :part station; 遭遇-01 :ARG1 浸-01; 遭遇-01 :mod 同样; 遭遇-01 :aspect performance ... (10 more)
  you have, the gold does not: 影响-01 :aspect process; and :op2 位于-01; 位于-01 :aspect state; and :op3 遭遇-00; 遭遇-00; 遭遇-00 :ARG0 出入口; 遭遇-00 :ARG1 浸-01; 遭遇-00 :mod 同样; 遭遇-00 :aspect performance; and :op4 困-01; 约 :op1 "一百"; 困-01 :aspect performance; and :op5 停驶-00; 开往-01 :ARG1 city ... (2 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91 :range 以来; 以来 :op1 纪录; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 have-degree-91; have-degree-91 :aspect state; 创下-01 :place 当地; 创下-01 :mod 同样; 同样 ... (4 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance; temporal-quantity :quant 3; 表示-01 :temporal date-entity; date-entity; date-entity :weekday 星期五; date-entity :dayperiod 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect process; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect performance; 表示-01 :temporal 星期五; 星期五 :mod 午夜; 加大-01 :ARG0 city ... (2 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG0 government-organization ... (26 more)
  you have, the gold does not: 预告-01 :ARG0 港府; 港府; 排洪-01 :temporal 零时; 零时; 排洪-01 :aspect process; date-entity :time h23m44; h23m44; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 港府; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 港府 ... (20 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 形容-01 :ARG1 雨势; city :possessor 雨势; name; 形容-01 :ARG2 遇-01; temporal-quantity :quant 500; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91 ... (25 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 港府; 港府; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; temporal-quantity :quant "五百"; 形容-03 :aspect state; and :op2 identity-91; identity-91; identity-91 :ARG1 雨量; 雨量 :mod 记载 ... (15 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG1 and; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; and :op2 提及-01; 提及-01; 提及-01 :ARG0 同事; 同事; have-rel-role-91 :ARG2 同事 ... (44 more)
  you have, the gold does not: 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 提早-01; 提早-01 :polarity -; person :refer-person 1st; 提早-01 :extent 大幅; 提早-01 :manner 应对-01; 应对-01 :ARG0 person; 提早-01 :aspect performance; have-cause-91 :ARG2 and; 大-01 :degree intensifier; and :op2 低-01; 预测-01 :ARG1 程度; 预测-01 ... (11 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01; 雇主 ... (63 more)
  you have, the gold does not: 启动-01 :ARG0 政府; date-entity :time h05m30; h05m30; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; and :op3 呼吁-01; 情况 :mod 台风; 参考-01 :purpose 作-01; 作-01 :ARG1 安排; 安排 ... (36 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; 使用-01 :temporal 暴雨; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统 ... (7 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :ARG2 monetary-quantity; 使用-01 :cause 暴雨; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 需要-01; 需要-01; 需要-01 :polarity -; 需要-01 :ARG1 发信-01; 发信-01 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (document-creation-time :before 启动-01(s6)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (document-creation-time :before 指-02(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (document-creation-time :before range-91(s7)); (range-91(s7) :contained 录得-01(s7)); (录得-01(s7) :before have-start-91(s7)) ... (103 more)
  you have, the gold does not: (重创-01(s1) :overlap 启动-01(s1)); (重创-01(s1) :overlap 形容-03(s1)); (形容-03(s1) :overlap 遇-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-01(s2)); (降-01(s2) :before 影响-01(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (淹没-01(s3) :overlap identity-91(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 服务-01(s4)); (暂停-01(s4) :overlap 服务-01(s4)); (恢复-01(s4) :overlap 直至(s4)); (暂停-01(s4) :overlap 下午(s4)); (author :full-affirmative 服务-01(s4)); (author :full-affirmative 服务-01(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (发出-01(s5) :overlap 内(s5)); (document-creation-time :before 星期五(s6)); (星期五(s6) :overlap 受伤-01(s6)); (受伤-01(s6) :overlap 送院-00(s6)); (受伤-01(s6) :overlap 指-02(s6)); (受伤-01(s6) :overlap 严重-01(s6)); (星期五(s6) :overlap 启动-01(s6)); (启动-01(s6) :overlap 停课-01(s6)) ... (109 more)

## Practice document 9 (zh-t0017)

The document, one sentence per line: the sentence number, a tab, its words.

1	2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 因 2021 年 军事 政变 和 随后 对 反 政变 抗议 活动 的 暴力 镇压 而 大幅 升级 。
2	截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。
3	一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。
4	截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 160 万 人 在 境内 流离失所 ， 超过 55,000 座 民用 建筑 被 摧毁 。
5	联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。
6	政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。
7	到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。
8	在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。
9	2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。
10	独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 主要 人口 中心 。
11	截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分之二 。
12	2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。
13	2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 联盟 在 该 国 西部 发动 大规模 叛军 攻势 ， 即 1027 行动 ； 在 2023 年 11 月 28 日 之前 ， 该 行动 成功 占领 了 80 个 基地 、 220 个 军政府 阵地 和 几个 城镇 。
14	2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 钦 邦 北部 重新 爆发 冲突 。
15	起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 收复 ）， 并 于 2024 年 1 月 上旬 占领 了 果敢 自治区 首府 老街 。
16	1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c1 / 称为-01
        :aspect state
        :ARG1 (s1w / war
            :name (s1wn / name :op1 "缅甸" :op2 "内战")
            :temporal (s1ts / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1and / and
            :op1 (s1rev / 革命
                :mod (s1c2 / country :name (s1cn2 / name :op1 "缅甸"))
                :mod (s1sp / 春季))
            :op2 (s1bw / 保卫战 :mod (s1rm / 人民))))
    :op2 (s1id / identity-91
        :aspect state
        :ARG1 s1w
        :ARG2 (s1ci / 内战
            :quant 1
            :unit (s1ct / 场)
            :mod (s1cx / 持续)
            :ARG0-of (s1pk / 伴随-01
                :aspect state
                :ARG1 (s1nl / 内乱
                    :mod (s1l / 长期)
                    :possessor (s1c / country :name (s1cn / name :op1 "缅甸"))))))
    :op3 (s1u / 升级-02
        :aspect performance
        :ARG1 s1nl
        :cause (s1and2 / and
            :op1 (s1v / 政变-01
                :aspect performance
                :mod (s1mil / 军事)
                :temporal s1d)
            :op2 (s1s / 镇压-01
                :aspect performance
                :ARG1 (s1act / 活动
                    :mod (s1pr / 抗议-01
                        :aspect activity
                        :mod (s1fx / 反)
                        :ARG1 (s1cp / 政变-01
                            :aspect performance)))
                :mod (s1vi / 暴力)
                :temporal (s1hou / 随后)))
        :extent (s1big / 大幅))

# ::snt 2
# sentence level graph:
(s2inc / 包括-01
    :aspect state
    :temporal (s2jz / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :ARG0 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :ARG1-of (s2f / 不战而降-01
            :aspect performance))
    :ARG1 (s2g / 将军
        :quant 6
        :unit (s2gu / 名)
        :possessor (s2mil / military
            :name (s2mn / name :op1 "缅甸" :op2 "国防军")
            :mod (s2zq / 政权 :mod (s2gai / 该))))

# ::snt 3
# sentence level graph:
(s3w / 写-01
    :aspect performance
    :ARG0 (s3o / 观察家 :quant 1 :unit (s3g / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :aspect state
            :mod (s3r / 仍然)
            :ARG0 (s3j / 军队
                :possessor (s3mil / military :name (s3mn / name :op1 "缅军"))))
        :op2 (s3z / 装备-01
            :aspect state
            :ARG1 s3j
            :mod (s3jl / 精良))
        :op3 (s3h / have-91
            :aspect state
            :ARG1 s3j
            :ARG2 (s3and / and
                :op1 (s3ally / 盟友 :mod (s3wb / 外部))
                :op2 (s3res / 资源 :mod (s3econ / 经济)))))

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :aspect performance
    :ARG0 (s4un / international-organization
        :name (s4un2 / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4nd / 需要-01
            :aspect state
            :ARG0 (s4p / 人 :quant (s4q / 1760万))
            :ARG1 (s4aid / 援助-01
                :aspect performance
                :mod (s4hum / 人道))
            :place (s4c / country :name (s4cn / name :op1 "缅甸"))
            :temporal (s4lai / 以来
                :op1 (s4zb / 政变-01
                    :aspect performance
                    :temporal (s4d2 / date-entity :year 2021 :month 2))))
        :op2 (s4ld / 流离失所-01
            :aspect state
            :ARG0 (s4p2 / 人 :quant (s4q2 / 160万))
            :place (s4bj / 境内))
        :op3 (s4dm / 摧毁-01
            :aspect performance
            :ARG1 (s4bd / 建筑
                :quant (s4cg / 超过
                    :aspect state
                    :op1 55000)
                :unit (s4zz / 座)
                :mod (s4min / 民用))))
    :temporal (s4yl / 截至
        :op1 (s4d / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :aspect performance
    :ARG0 (s5org / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "UNOCHA"))
    :ARG1 (s5f / 逃往-01
        :aspect performance
        :ARG0 (s5p / 人 :quant (s5q / 4万多))
        :ARG1 (s5ne / 邻国
            :ARG2-of (s5inc / include-91
                :aspect state
                :ARG1 (s5and / and
                    :op1 (s5bg / country :name (s5bgn / name :op1 "孟加拉"))
                    :op2 (s5in / country :name (s5inn / name :op1 "印度"))
                    :op3 (s5th / country :name (s5thn / name :op1 "泰国"))
                    :op4 (s5deng / 等))))
        :mod (s5yi / 已)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6k / 开始-01
        :aspect performance
        :ARG1 (s6l / 联合-03
            :aspect performance
            :ARG1 (s6opp / 反对派)
            :place (s6zh / 周围
                :op1 (s6gov0 / government-organization
                    :name (s6gn0 / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :temporal (s6li / 里
            :op1 (s6tq / temporal-quantity
                :quant (s6j1 / 几)
                :unit (s6m / 月)
                :mod (s6hou / 后
                    :op1 (s6zb / 政变-01
                        :aspect performance))))))
    :op2 (s6z / 发起-01
        :aspect performance
        :ARG0 s6opp
        :ARG1 (s6jin / 进攻-01
            :aspect performance
            :ARG0 s6opp
            :ARG1 (s6gov / government-organization
                :name (s6gn / name :op1 "军政府"))))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :aspect performance
    :ARG0 (s7opp / 反对派)
    :ARG1 (s7t / 领土
        :quant (s7da / 大片)
        :ARG1-of (s7xi / 稀少-01
            :aspect state
            :ARG0 (s7rk / 人口)))
    :temporal (s7dd / 到
        :op1 (s7d / date-entity :year 2022)))

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :aspect state
    :ARG1 (s8d / 驱逐-01
        :aspect performance
        :ARG1 (s8p / 人 :quant (s8q / 数万)))
    :ARG2 (s8a / 袭击-01
        :aspect performance
        :ARG0 (s8gov / government-organization
            :name (s8gn / name :op1 "军政府"))
        :place (s8and / and
            :op1 (s8v / 村庄 :mod (s8xu / 许多))
            :op2 (s8t / 城镇)))

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :aspect performance
    :ARG0 (s9p / individual-person
        :name (s9pn / name :op1 "敏昂莱")
        :ARG1-of (have-org-role-91
            :ARG2 (s9org / government-organization
                :name (s9on / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9zt / 主席)))
    :ARG1 (s9l / 失去-01
        :aspect performance
        :ARG0 s9p
        :ARG1 (s9ct / 控制-01
            :aspect state
            :mod (s9st / 稳定)
            :ARG1 (s9z / 镇区
                :quant (s9ch / 超过 :op1 三分之一))))
    :temporal (s9ta / and
        :op1 (s9d / date-entity :year 2023 :month 2)
        :op2 (s9ji / 之际
            :op1 (s9zn / 周年
                :quant 2
                :mod (s9co / 政变-01
                    :aspect performance)))))

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :aspect performance
    :ARG0 (s10o / 观察员 :mod (s10dl / 独立))
    :ARG1 (s10a / and
        :op1 (s10g / 高-01
            :aspect state
            :ARG1 (s10sh / 数字 :mod (s10sj / 实际))
            :mod (s10du / 多))
        :op2 (s10k / 控制-01
            :aspect state
            :ARG0 (s10mil / military :name (s10mn / name :op1 "缅军"))
            :ARG1 (s10tz / 镇区
                :quant 72
                :unit (s10ge / 个)
                :mod (s10zh / 只)
                :part-of (s10w / 镇区
                    :quant 330
                    :unit (s10ge2 / 个)))
            :mod (s10rr / 仍)
            :concession (s10bk / 包括-01
                :aspect state
                :ARG0 s10w
                :ARG1 (s10ctr / 中心
                    :quant (s10all / 所有)
                    :mod (s10main / 主要)
                    :mod (s10pop / 人口))))))

# ::snt 11
# sentence level graph:
(s11c / 控制-01
    :aspect performance
    :ARG0 (s11m / military :name (s11mn / name :op1 "缅军"))
    :ARG1 (s11t / 领土
        :quant (s11bd / 不到-01
            :aspect state
            :ARG0 (s11pe / percentage-entity :value 40))
        :part-of (s11g / 国 :mod (s11gai / 该)))
    :temporal (s11jz / 截至
        :op1 (s11d / date-entity :year 2023 :month 10))
    :concession (s11zc / 坚称-01
        :aspect performance
        :ARG0 s11m
        :ARG1 (s11k / 控制-01
            :aspect state
            :ARG0 s11m
            :ARG1 (s11xz / 乡镇
                :quant (s11yu / 约 :op1 三分之二)
                :part-of (s11w / 乡镇
                    :quant 330
                    :unit (s11wu / 个)
                    :part-of s11g))))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 占领-01
        :aspect performance
        :temporal (s12x / 下半年
            :op1 (s12y / date-entity :year 2023))
        :ARG0 (s12mil / military
            :name (s12mn / name :op1 "钦兰" :op2 "国防军")
            :possessor (s12st / state :name (s12sn / name :op1 "钦邦")))
        :ARG1 (s12dq / 地区
            :quant (s12da / 大部分)
            :part-of (s12bang / 邦 :mod (s12gai / 该))))
    :op2 (s12e / exist-91
        :aspect state
        :mod (s12jin / 仅)
        :ARG1 (s12ar / and
            :op1 (s12ch / 地区 :mod (s12cs / 城市))
            :op2 (s12bd / 沿线
                :mod (s12bj / 边境 :mod (s12ym / 印缅))))
        :ARG2 (s12fz / 分子
            :quant (s12sh / 少数)
            :mod (s12wg / 顽固))))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13kq / 开始-01
        :aspect performance
        :ARG1 (s13mf / 面临-01
            :aspect state
            :ARG0 (s13mil / military :name (s13mn / name :op1 "缅军"))
            :ARG1 (s13wt / 问题 :mod (s13rl / 人力)))
        :temporal (s13d / date-entity :year 2023 :month 10))
    :op2 (s13pu / 普遍-01
        :aspect state
        :degree intensifier
        :ARG1 (s13qk / 情况
            :mod (s13and / and
                :op1 (s13xc / 开小差-01 :aspect performance)
                :op2 (s13dl / 低落-01
                    :aspect state
                    :ARG0 (s13sg / 士气)))))
    :op3 (s13qa / 恰逢-00
        :aspect performance
        :ARG1 (s13fa / 发动-01
            :aspect performance
            :ARG0 (s13and2 / and
                :op1 (s13pdf / military
                    :name (s13pn / name :op1 "人民" :op2 "防卫军" :op3 "PDF"))
                :op2 (s13sb / military
                    :name (s13sbn / name :op1 "三兄弟" :op2 "联盟")))
            :ARG1 (s13atk / 攻势
                :mod (s13big / 大规模)
                :mod (s13pa / 叛军))
            :place (s13xb / 西部
                :part-of (s13gu / 国 :mod (s13gai2 / 该)))))
    :op4 (s13id / identity-91
        :aspect state
        :ARG1 s13atk
        :ARG2 (s13war / war
            :name (s13wn / name :op1 "1027" :op2 "行动")))
    :op5 (s13cz / 占领-01
        :aspect performance
        :ARG0 s13war
        :ARG1 (s13ops / and
            :op1 (s13jd / 基地 :quant 80 :unit (s13ji / 个))
            :op2 (s13ad / 阵地
                :quant 220
                :unit (s13aj / 个)
                :mod (s13gv / government-organization
                    :name (s13gvn / name :op1 "军政府")))
            :op3 (s13cs / 城镇 :quant (s13jj / 几)))
        :mod (s13cg / 成功)
        :temporal (s13ep / 之前
            :op1 (s13dd / date-entity :year 2023 :month 11 :day 28))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14fs / 发生-01
        :aspect performance
        :ARG1 (s14r / 反攻-01
            :aspect performance
            :mod (s14yx / 一系列))
        :temporal (s14ta / and
            :op1 (s14d1 / date-entity :year 2023 :month 10)
            :op2 (s14d2 / date-entity :year 2023 :month 11)))
    :op2 (s14bg / 包括-01
        :aspect state
        :ARG0 s14r
        :ARG1 (s14and / and
            :op1 (s14w / war
                :name (s14wn / name :op1 "1111" :op2 "行动")
                :mod (s14wz / 围困-01
                    :aspect performance
                    :ARG1 (s14city / city
                        :name (s14cn / name :op1 "垒固")
                        :mod (s14sh / 首府 :mod (s14zhou / 州)))))
            :op2 (s14fb / 爆发-01
                :aspect performance
                :ARG0 (s14bd / 部队
                    :mod (s14fan / 反)
                    :mod (s14gov / government-organization
                        :name (s14gn / name :op1 "军政府")))
                :ARG1 (s14cf / 冲突-01 :aspect performance)
                :place (s14pl / and
                    :op1 (s14ra / state :name (s14rn / name :op1 "若开"))
                    :op2 (s14bei / 北部
                        :part-of (s14qz / state :name (s14qn / name :op1 "钦"))))
                :mod (s14cx / 重新)))))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15ss / 夺取-01
        :aspect performance
        :ARG0 (s15arm / 武装
            :mod (s15fan / 反)
            :mod (s15gov / government-organization
                :name (s15gn / name :op1 "军政府")))
        :ARG1 (s15cy / city
            :name (s15cn / name :op1 "高林")
            :mod (s15xz / 县级)
            :part-of (s15loc / local-region :name (s15ln / name :op1 "实皆")))
        :place (s15xia / 之下
            :op1 (s15atk / 攻势
                :source (s15war / war
                    :name (s15wn / name :op1 "1027" :op2 "行动"))))
        :temporal (s15sj / 上旬
            :op1 (s15d1 / date-entity :year 2023 :month 11)))
    :op2 (s15sh / 收复-01
        :aspect performance
        :ARG0 (s15bd / 部队 :mod s15gov)
        :ARG1 s15cy
        :temporal (s15hou / 后
            :op1 s15ss))
    :op3 (s15zh / 占领-01
        :aspect performance
        :ARG0 s15arm
        :ARG1 (s15lj / city
            :name (s15ljn / name :op1 "老街")
            :mod (s15sy / 首府
                :possessor (s15gz / state
                    :name (s15gzn / name :op1 "果敢")
                    :mod (s15zz / 自治区))))
        :temporal (s15sjy / 上旬
            :op1 (s15d2 / date-entity :year 2024 :month 1))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16j / 进行-02
        :aspect state
        :ARG1 (s16war / war
            :name (s16wn / name :op1 "1027" :op2 "行动"))
        :mod (s16xu / 继续)
        :temporal (s16hou / 后
            :op1 (s16t / 停火-01
                :aspect performance
                :ARG0 s16war
                :place (s16bei / 北部
                    :part-of (s16ss / state :name (s16sn / name :op1 "掸邦"))))))
    :op2 (s16l / 落入-01
        :aspect performance
        :ARG0 (s16dq / 地区
            :ARG2-of (s16inc / include-91
                :aspect state
                :ARG1 (s16and / and
                    :op1 (s16lm / local-region :name (s16lmn / name :op1 "谬杭"))
                    :op2 (s16deng / 等))))
        :ARG1 (s16sh / 手
            :possessor (s16jm / military
                :name (s16jn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1u)
        (s1u :overlap s1c1)
        (s1u :overlap s1id)
        (s1u :overlap s1pk)
        (s1u :before s1v)
        (s1u :overlap s1cp)
        (s1u :overlap s1s)
        (s1s :overlap s1pr)
        (document-creation-time :before s2d)
        (s2d :overlap s2f)
        (s2f :overlap s2inc)
        (document-creation-time :before s3w)
        (s3w :overlap s3q)
        (s3w :overlap s3z)
        (s3w :overlap s3h)
        (document-creation-time :before s4d)
        (s4d :overlap s4e)
        (s4d :before s4d2)
        (s4e :overlap s4nd)
        (s4e :overlap s4ld)
        (s4e :overlap s4dm)
        (s4e :overlap s4aid)
        (s4e :overlap s4cg)
        (s4e :before s4zb)
        (document-creation-time :before s5b)
        (s5b :overlap s5f)
        (s5b :overlap s5inc)
        (document-creation-time :before s6k)
        (s6k :overlap s6l)
        (s6k :overlap s6z)
        (s6z :overlap s6jin)
        (s6k :before s6zb)
        (document-creation-time :before s7d)
        (s7d :overlap s7k)
        (s7k :overlap s7xi)
        (document-creation-time :before s8h)
        (s8h :overlap s8a)
        (s8h :overlap s8d)
        (document-creation-time :before s9d)
        (s9d :overlap s9ji)
        (s9d :overlap s9c)
        (s9c :overlap s9l)
        (s9c :overlap s9ct)
        (s9c :before s9co)
        (document-creation-time :before s10z)
        (s10z :overlap s10g)
        (s10z :overlap s10k)
        (s10k :overlap s10bk)
        (document-creation-time :before s11d)
        (s11d :overlap s11c)
        (s11c :overlap s11bd)
        (s11c :overlap s11zc)
        (s11zc :overlap s11k)
        (document-creation-time :before s12x)
        (s12x :overlap s12p)
        (s12p :overlap s12e)
        (document-creation-time :before s13d)
        (s13d :overlap s13kq)
        (s13kq :overlap s13mf)
        (s13kq :overlap s13pu)
        (s13kq :overlap s13xc)
        (s13kq :overlap s13dl)
        (s13kq :overlap s13qa)
        (s13kq :overlap s13fa)
        (s13kq :overlap s13id)
        (s13dd :before s13cz)
        (document-creation-time :before s14d1)
        (s14d1 :overlap s14fs)
        (s14d1 :after s14d2)
        (s14fs :overlap s14r)
        (s14fs :overlap s14bg)
        (s14fs :overlap s14wz)
        (s14fs :overlap s14fb)
        (s14fs :overlap s14cf)
        (document-creation-time :before s15d1)
        (s15d1 :overlap s15ss)
        (s15d1 :after s15d2)
        (s15ss :overlap s15sh)
        (s15sh :before s15ss)
        (s15d2 :overlap s15zh)
        (document-creation-time :before s16d)
        (s16d :overlap s16l)
        (s16l :overlap s16j)
        (s16j :before s16t))
    :modal ((root :modal author)
        (author :full-affirmative s1c1)
        (author :full-affirmative s1id)
        (author :full-affirmative s1pk)
        (author :full-affirmative s1u)
        (author :full-affirmative s1v)
        (author :full-affirmative s1cp)
        (author :full-affirmative s1s)
        (author :full-affirmative s1pr)
        (author :full-affirmative s2inc)
        (author :full-affirmative s2f)
        (author :full-affirmative s3w)
        (author :full-affirmative s3q)
        (author :full-affirmative s3z)
        (author :full-affirmative s3h)
        (author :full-affirmative s4e)
        (author :full-affirmative s4nd)
        (author :full-affirmative s4zb)
        (author :full-affirmative s4ld)
        (author :full-affirmative s4dm)
        (author :full-affirmative s4aid)
        (author :full-affirmative s4cg)
        (author :full-affirmative s5b)
        (author :full-affirmative s5f)
        (author :full-affirmative s5inc)
        (author :full-affirmative s6k)
        (author :full-affirmative s6l)
        (author :full-affirmative s6z)
        (author :full-affirmative s6jin)
        (author :full-affirmative s6zb)
        (author :full-affirmative s7k)
        (author :full-affirmative s7xi)
        (author :full-affirmative s8h)
        (author :full-affirmative s8a)
        (author :full-affirmative s8d)
        (author :full-affirmative s9c)
        (author :full-affirmative s9l)
        (author :full-affirmative s9ct)
        (author :full-affirmative s9co)
        (author :neutral-affirmative s10g)
        (author :full-affirmative s10z)
        (author :full-affirmative s10k)
        (author :full-affirmative s10bk)
        (author :full-affirmative s11c)
        (author :full-affirmative s11bd)
        (author :full-affirmative s11zc)
        (author :full-affirmative s11k)
        (author :full-affirmative s12p)
        (author :full-affirmative s12e)
        (author :full-affirmative s13kq)
        (author :full-affirmative s13mf)
        (author :full-affirmative s13pu)
        (author :full-affirmative s13xc)
        (author :full-affirmative s13dl)
        (author :full-affirmative s13qa)
        (author :full-affirmative s13fa)
        (author :full-affirmative s13id)
        (author :full-affirmative s13cz)
        (author :full-affirmative s14fs)
        (author :full-affirmative s14r)
        (author :full-affirmative s14bg)
        (author :full-affirmative s14wz)
        (author :full-affirmative s14fb)
        (author :full-affirmative s14cf)
        (author :full-affirmative s15ss)
        (author :full-affirmative s15sh)
        (author :full-affirmative s15zh)
        (author :full-affirmative s16j)
        (author :full-affirmative s16t)
        (author :full-affirmative s16l)
        (author :full-affirmative s16inc))
    :coref ((s1c :same-entity s4c)
        (s2mil :same-entity s3mil)
        (s3mil :same-entity s10mil)
        (s10mil :same-entity s11m)
        (s11m :same-entity s13mil)
        (s6opp :same-entity s7opp)
        (s6gov :same-entity s8gov)
        (s8gov :same-entity s13gv)
        (s13gv :same-entity s14gov)
        (s14gov :same-entity s15gov)
        (s12st :same-entity s14qz)
        (s13war :same-entity s15war)
        (s15war :same-entity s16war)
        (s13atk :same-entity s15atk)
        (s14bd :same-entity s15arm)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1w / war
        :name (s1n / name :op1 "缅甸" :op2 "内战")
        :temporal (s1z / 至今 :op1 (s1d / date-entity :year 2021))
        :ARG1-of (s1c / 称为-01
            :ARG2 (s1x / and
                :op1 (s1g / 革命 :mod (s1sc / 春季) :mod (s1mc / country :name (s1mn / name :op1 "缅甸")))
                :op2 (s1bw / 保卫战 :mod (s1pp / 人民)))
            :aspect state))
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / war
            :quant 1
            :unit (s1uu / 场)
            :ARG1-of (s1cx / 持续-01 :aspect state)
            :ARG0-of (s1py / 伴随-01 :ARG1 (s1ni / 内乱 :possessor s1mc) :aspect state)
            :aspect state)
        :aspect state)
    :op3 (s1up / 升级-02
        :ARG1 (s1ni2 / 内乱 :possessor s1mc)
        :cause (s1cz / and
            :op1 (s1cp / 政变-01 :mod (s1mil / 军事) :temporal (s1d2 / date-entity :year 2021) :aspect performance)
            :op2 (s1ss / 镇压-01 :mod (s1vio / 暴力) :ARG1 (s1act / 活动 :mod (s1prot / 抗议-00 :ARG1 s1cp :aspect activity)) :aspect performance))
        :extent (s1big / 大幅)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 包括-01
    :ARG0 (s2f / 不战而降-01
        :ARG1 (s2s / 士兵 :quant (s2q / 数千) :unit (s2u / 名))
        :temporal (s2t / 截至 :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :ARG1 (s2g / 将军 :quant "六" :unit (s2gu / 名) :part-of (s2ar / armed-organization :name (s2nn / name :op1 "国防军") :possessor (s2cy / country :name (s2cn / name :op1 "缅甸")) :mod (s2zq / 政权 :mod (s2gai / 该))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家 :quant "一" :unit (s3g / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01 :ARG1 (s3army / 军队 :possessor (s3mil / military :name (s3mn / name :op1 "缅军"))) :mod (s3rr / 仍然) :aspect state)
        :op2 (s3eq / 精良-00 :ARG1 s3army :aspect state)
        :op3 (s3yo / 拥有-01 :ARG0 s3army :ARG1 (s3and2 / and :op1 (s3ally / 盟友 :mod (s3wb / 外部)) :op2 (s3res / 资源 :mod (s3jj / 经济))) :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4g / 估计-01
    :ARG0 (s4un / international-organization :name (s4unn / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4n / 需要-01 :ARG0 (s4p / 人 :quant (s4q / 1760万)) :ARG1 (s4rj / 援助-01 :mod (s4rd / 人道)) :place (s4my / country :name (s4mn / name :op1 "缅甸")) :aspect state)
        :op2 (s4lp / 流离失所-00 :ARG1 (s4p2 / 人 :quant (s4q2 / 160万)) :place (s4in / 境内) :aspect state)
        :op3 (s4dest / 摧毁-01 :ARG1 (s4b / 建筑 :mod (s4mi / 民用) :quant (s4mo / more-than :op1 55000) :unit (s4ju / 座)) :aspect performance))
    :temporal (s4and / and
        :op1 (s4t / 截至 :op1 (s4d / date-entity :year 2023 :month 3))
        :op2 (s4lai / 以来 :op1 (s4cp / 政变-01 :temporal (s4d2 / date-entity :year 2021 :month 2) :aspect performance)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5o / international-organization :name (s5on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "UNOCHA"))
    :ARG1 (s5e / 逃往-01
        :ARG0 (s5p / 人 :quant (s5q / 4万多))
        :ARG1 (s5lg / 邻国 :ARG2-of (s5inc / include-91 :ARG1 (s5and / and :op1 (s5bg / country :name (s5bgn / name :op1 "孟加拉")) :op2 (s5in / country :name (s5inn / name :op1 "印度")) :op3 (s5th / country :name (s5thn / name :op1 "泰国")) :op4 (s5deng / 等))))
        :mod (s5yi / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6s / 开始-01
        :ARG0 (s6op / 反对派)
        :ARG1 (s6lh / 联合-01
            :ARG0 s6op
            :place (s6zhou / 周围 :op1 (s6gov / government-organization :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect performance)
        :temporal (s6li / 里 :op1 (s6mo / 月 :quant (s6jh / 几个) :mod (s6hou / 后 :op1 (s6cp / 政变-01 :aspect performance))))
        :aspect performance)
    :op2 (s6fq / 发起-01
        :ARG0 s6op
        :ARG1 (s6jg / 进攻-01 :ARG0 s6op :ARG1 (s6jzf / 军政府) :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7op / 反对派)
    :ARG1 (s7t / 领土 :mod (s7b / but-91 :ARG1 (s7ds / 大片) :ARG2 (s7xs / 稀少-01 :ARG1 (s7rk / 人口))))
    :temporal (s7dt / 到 :op1 (s7d / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8xj / 袭击-01
        :ARG0 (s8jz / 军政府)
        :place (s8and / and :op1 (s8v / 村庄) :op2 (s8zh / 城镇) :quant (s8xd / 许多))
        :aspect performance)
    :ARG1 (s8qq / 驱逐-01 :ARG1 (s8p / 人 :quant (s8q / 数万)) :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9m / individual-person
        :name (s9mn / name :op1 "敏昂莱")
        :ARG1-of (s9ho / have-org-role-91 :ARG2 (s9gc / government-organization :name (s9gn / name :op1 "国家" :op2 "行政" :op3 "委员会")) :ARG3 (s9zx / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9m
        :ARG1 (s9ctl / 控制-01
            :ARG1 (s9t / 镇区 :quant (s9cg / 超过-01 :ARG1 (s9f / 三分之一)))
            :mod (s9stb / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9and / and
        :op1 (s9d / date-entity :year 2023 :month 2)
        :op2 (s9ji / 际 :op1 (s9zn / 周年 :quant "两" :mod (s9cp / 政变-01 :aspect performance))))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 指出-01
    :ARG0 (s10o / 观察员 :mod (s10du / 独立))
    :ARG1 (s10and / and
        :op1 (s10h / 高-01 :ARG1 (s10sh / 数字 :mod (s10si / 实际)) :mod (s10d / 多) :aspect state)
        :op2 (s10k / 控制-01
            :ARG0 (s10mil / military :name (s10mn / name :op1 "缅军"))
            :ARG1 (s10z / 镇区 :quant 72 :unit (s10g / 个) :part-of (s10y / 镇区 :quant 330 :unit (s10g2 / 个)))
            :mod (s10r / 仍)
            :concession (s10j / 包括-01
                :ARG0 (s10zs / 镇区 :mod (s10zx / 这些))
                :ARG1 (s10c / 中心 :mod (s10rk / 人口) :mod (s10zy / 主要) :quant (s10sy / 所有)))
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / 控制-01
    :ARG0 (s11mil / military :name (s11mn / name :op1 "缅军"))
    :ARG1 (s11t / 领土 :possessor (s11gc / 国 :mod (s11gai / 该)) :quant (s11bd / 不到-01 :ARG0 (s11p / percentage-entity :value 40)))
    :temporal (s11dt / 截至 :op1 (s11d / date-entity :year 2023 :month 10))
    :concession (s11zc / 坚称-01
        :ARG0 s11mil
        :ARG1 (s11cc / 控制-01
            :ARG0 s11mil
            :ARG1 (s11xz / 乡镇 :quant 330 :unit (s11g1 / 个) :part-of s11gc)
            :quant (s11yo / 约 :op1 (s11fe / 三分之二))
            :aspect state)
        :aspect performance)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 占领-01
        :ARG0 (s12mil / military :name (s12mn / name :op1 "钦兰" :op2 "国防军") :possessor (s12st / state :name (s12sn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区 :quant (s12dp / 大部分) :part-of (s12bang / 邦 :mod (s12gai / 该)))
        :temporal (s12h / 下半年 :op1 (s12y / date-entity :year 2023))
        :aspect performance)
    :op2 (s12ex / exist-91
        :ARG1 (s12pl / and
            :op1 (s12cz / 地区 :mod (s12cs / 城市))
            :op2 (s12yb / 沿线 :mod (s12ybg / 边境 :mod (s12yin / 印缅))))
        :ARG2 (s12fz / 分子 :mod (s12wg / 顽固) :quant (s12ss / 少数))
        :mod (s12jz / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :ARG0 (s13mil / military :name (s13mn / name :op1 "缅军"))
        :ARG1 (s13m / 面临-01 :ARG0 s13mil :ARG1 (s13pw / 问题 :mod (s13rl / 人力)))
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13q / 普遍-01
        :ARG1 (s13qk / 情况 :mod (s13and2 / and :op1 (s13kx / 开小差-00 :ARG0 s13mil) :op2 (s13ld / 低落-00 :ARG1 (s13sq / 士气))))
        :mod (s13jw / 极为)
        :aspect state)
    :op3 (s13ch / 恰逢-00
        :ARG1 (s13fd / 发动-01
            :ARG0 (s13and3 / and :op1 (s13pdf / military :name (s13pdn / name :op1 "人民" :op2 "防卫军" :op3 "PDF")) :op2 (s13lm / military :name (s13lmn / name :op1 "三兄弟" :op2 "联盟")))
            :ARG1 (s13id / identity-91 :ARG1 (s13ag / 攻势 :mod (s13dg / 叛军) :mod (s13bm / 大规模)) :ARG2 (s13war / war :name (s13wn / name :op1 "1027" :op2 "行动")))
            :place (s13xb / 西部 :part-of (s13gc / 国 :mod (s13gai / 该)))
            :aspect performance)
        :aspect performance)
    :op4 (s13cg / 成功-01
        :ARG0 s13war
        :ARG1 (s13zl / 占领-01
            :ARG0 s13war
            :ARG1 (s13and4 / and
                :op1 (s13jd / 基地 :quant 80 :unit (s13g / 个))
                :op2 (s13zd / 阵地 :quant 220 :unit (s13g2 / 个) :mod (s13jz / 军政府))
                :op3 (s13cz / 城镇 :quant (s13jg / 几个)))
            :aspect performance)
        :temporal (s13qf / 之前 :op1 (s13d2 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14fa / 发生-01
    :ARG1 (s14fg / 反攻-00
        :quant (s14xl / 一系列)
        :ARG0-of (s14bk / 包括-01
            :ARG1 (s14and / and
                :op1 (s14w1 / war :name (s14wn / name :op1 "1111" :op2 "行动") :ARG0-of (s14wk / 围困-01 :ARG1 (s14lg / city :name (s14ln / name :op1 "垒固") :mod (s14sf / 首府 :mod (s14zhou / 州))))))
                :op2 (s14ch / 爆发-01
                    :ARG0 (s14bd / 部队 :ARG0-of (s14fd / 反对-01 :ARG1 (s14jz2 / 军政府)))
                    :ARG1 (s14cf / 冲突)
                    :mod (s14cx / 重新)
                    :place (s14pl / and :op1 (s14ro / state :name (s14ron / name :op1 "若开" :op2 "邦")) :op2 (s14bf / 北部 :part-of (s14qin / state :name (s14qn / name :op1 "钦" :op2 "邦"))))
                    :aspect performance))))
    :temporal (s14dd / and :op1 (s14d1 / date-entity :year 2023 :month 10) :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15fd / 夺取-01
        :ARG0 (s15wz / 武装 :ARG0-of (s15fd2 / 反对-01 :ARG1 (s15jz / 军政府)))
        :ARG1 (s15gl / city :name (s15gn / name :op1 "高林") :mod (s15xj / 县级) :part-of (s15dq / 地区 :mod (s15sj / 实皆)) :ARG1-of (s15sh / 收复-01 :ARG0 (s15bd / 部队 :mod (s15jz2 / 军政府)) :mod (s15hou / 后)))
        :place (s15xia / 之下 :op1 (s15gq / 攻势 :source (s15w / war :name (s15wn / name :op1 "1027" :op2 "行动"))))
        :temporal (s15ss / 上旬 :op1 (s15d1 / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s15zh / 占领-01
        :ARG0 s15wz
        :ARG1 (s15lj / city :name (s15ln / name :op1 "老街") :mod (s15sy / 首府 :mod (s15zz / 自治区 :name (s15zn / name :op1 "果敢"))))
        :temporal (s15ss2 / 上旬 :op1 (s15d2 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :temporal (s16hou / 后 :op1 (s16tf / 停火-01 :ARG0 (s16war / war :name (s16wn / name :op1 "1027" :op2 "行动")) :place (s16sb / 北部 :part-of (s16st / state :name (s16sn / name :op1 "掸邦"))) :aspect performance))
        :ARG1 (s16jx / 进行-02 :ARG1 s16war :aspect performance)
        :aspect performance)
    :op2 (s16lr / 落入-01
        :ARG0 (s16dq / 地区 :ARG2-of (s16inc / include-91 :ARG1 (s16and2 / and :op1 (s16mh / city :name (s16mhn / name :op1 "谬杭")) :op2 (s16deng / 等))))
        :ARG1 (s16hd / 手 :possessor (s16ka / military :name (s16kn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1z)
        (s1z :overlap s1up)
        (s1up :overlap s1c)
        (s1up :overlap s1cx)
        (s1up :overlap s1py)
        (s1up :before s1cp)
        (s1up :overlap s1ss)
        (s1up :overlap s1prot)
        (s1up :overlap s1i)
        (s1d2 :overlap s1cp)
        (document-creation-time :before s2d)
        (s2d :overlap s2b)
        (s2b :overlap s2f)
        (document-creation-time :before s3w)
        (s3w :overlap s3q)
        (s3w :overlap s3eq)
        (s3w :overlap s3yo)
        (document-creation-time :before s4d)
        (s4d :overlap s4g)
        (s4g :overlap s4n)
        (s4g :overlap s4lp)
        (s4g :overlap s4dest)
        (s4g :before s4cp)
        (s4d2 :overlap s4cp)
        (document-creation-time :before s5b)
        (s5b :overlap s5e)
        (document-creation-time :before s6s)
        (s6s :overlap s6lh)
        (s6s :overlap s6fq)
        (s6fq :overlap s6jg)
        (s6s :before s6cp)
        (document-creation-time :before s7d)
        (s7d :overlap s7c)
        (document-creation-time :before s8c)
        (s8c :overlap s8xj)
        (s8c :overlap s8qq)
        (document-creation-time :before s9d)
        (s9d :overlap s9a)
        (s9a :overlap s9l)
        (s9l :overlap s9ctl)
        (s9a :before s9cp)
        (document-creation-time :before s10b)
        (s10b :overlap s10h)
        (s10b :overlap s10k)
        (s10b :overlap s10j)
        (document-creation-time :before s11d)
        (s11d :overlap s11c)
        (s11c :overlap s11zc)
        (s11zc :overlap s11cc)
        (s11c :overlap s11bd)
        (document-creation-time :before s12h)
        (s12h :overlap s12c)
        (s12c :overlap s12ex)
        (document-creation-time :before s13d)
        (s13d :overlap s13k)
        (s13k :overlap s13m)
        (s13k :overlap s13q)
        (s13k :overlap s13ch)
        (s13k :overlap s13fd)
        (s13k :overlap s13id)
        (s13k :overlap s13kx)
        (s13k :overlap s13ld)
        (s13d2 :before s13cg)
        (s13cg :overlap s13zl)
        (document-creation-time :before s14dd)
        (s14dd :overlap s14fa)
        (s14fa :overlap s14fg)
        (s14fg :overlap s14bk)
        (s14bk :overlap s14wk)
        (s14bk :overlap s14ch)
        (s14bk :overlap s14fd)
        (document-creation-time :before s15d1)
        (s15d1 :overlap s15fd)
        (s15fd :overlap s15sh)
        (s15fd :overlap s15fd2)
        (s15d2 :before s15d1)
        (s15d2 :overlap s15zh)
        (document-creation-time :before s16d)
        (s16d :overlap s16lr)
        (s16lr :overlap s16c)
        (s16c :before s16tf)
        (s16c :overlap s16jx))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1cx)
        (author :full-affirmative s1py)
        (author :full-affirmative s1up)
        (author :full-affirmative s1cp)
        (author :full-affirmative s1ss)
        (author :full-affirmative s1prot)
        (author :full-affirmative s1i)
        (author :full-affirmative s2b)
        (author :full-affirmative s2f)
        (author :full-affirmative s3w)
        (author :full-affirmative s3q)
        (author :full-affirmative s3eq)
        (author :full-affirmative s3yo)
        (author :full-affirmative s4g)
        (author :full-affirmative s4n)
        (author :full-affirmative s4lp)
        (author :full-affirmative s4dest)
        (author :full-affirmative s4cp)
        (author :full-affirmative s5b)
        (author :full-affirmative s5e)
        (author :full-affirmative s6s)
        (author :full-affirmative s6lh)
        (author :full-affirmative s6fq)
        (author :full-affirmative s6jg)
        (author :full-affirmative s6cp)
        (author :full-affirmative s7c)
        (author :full-affirmative s8c)
        (author :full-affirmative s8xj)
        (author :full-affirmative s8qq)
        (author :full-affirmative s9a)
        (author :full-affirmative s9l)
        (author :full-affirmative s9ctl)
        (author :full-affirmative s9cp)
        (author :full-affirmative s10b)
        (author :neutral-affirmative s10h)
        (author :full-affirmative s10k)
        (author :full-affirmative s10j)
        (author :full-affirmative s11c)
        (author :full-affirmative s11zc)
        (author :full-affirmative s11cc)
        (author :full-affirmative s11bd)
        (author :full-affirmative s12c)
        (author :full-affirmative s12ex)
        (author :full-affirmative s13k)
        (author :full-affirmative s13m)
        (author :full-affirmative s13q)
        (author :full-affirmative s13kx)
        (author :full-affirmative s13ld)
        (author :full-affirmative s13ch)
        (author :full-affirmative s13fd)
        (author :full-affirmative s13id)
        (author :full-affirmative s13cg)
        (author :full-affirmative s13zl)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14fg)
        (author :full-affirmative s14bk)
        (author :full-affirmative s14wk)
        (author :full-affirmative s14fd)
        (author :full-affirmative s14ch)
        (author :full-affirmative s15fd)
        (author :full-affirmative s15fd2)
        (author :full-affirmative s15sh)
        (author :full-affirmative s15zh)
        (author :full-affirmative s16c)
        (author :full-affirmative s16tf)
        (author :full-affirmative s16jx)
        (author :full-affirmative s16lr))
    :coref ((s1mc :same-entity s4my)
        (s1cp :same-event s4cp)
        (s4cp :same-event s6cp)
        (s6cp :same-event s9cp)
        (s3mil :same-entity s10mil)
        (s10mil :same-entity s11mil)
        (s11mil :same-entity s13mil)
        (s6op :same-entity s7op)
        (s6jzf :same-entity s8jz)
        (s8jz :same-entity s14jz2)
        (s14jz2 :same-entity s15jz)
        (s13war :same-event s15w)
        (s15w :same-event s16war)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1w / war
            :name (s1n4 / name
                :op1 "缅甸"
                :op2 "内战")
            :ARG1-of (s1x10 / 称为-01
                :ARG2 (s1a2 / and
                    :op1 (s1x19 / 缅甸春季革命)
                    :op2 (s1x4 / 人民保卫战))
                :aspect state
                :mod (s1x / 也))
            :temporal (s1x7 / 至今-01
                :op1 (s1d / date-entity
                    :year 2021)))
        :ARG2 (s1x2 / 内战
            :ARG0-of (s1x3 / 持续-01
                :aspect activity)
            :unit (s1x8 / 场)
            :quant 1
            :ARG1-of (s1x5 / 伴随-01
                :ARG0 (s1x14 / 内乱
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "缅甸"))
                    :mod (s1x17 / 长期))
                :aspect activity)))
    :ARG2 (s1h / have-cause-91
        :ARG1 (s1x24 / 升级-02
            :ARG0 (s1x18 / 内乱
                :place (s1c2 / country
                    :name (s1n2 / name
                        :op1 "缅甸")))
            :extent (s1x25 / 大幅)
            :aspect performance)
        :ARG2 (s1a5 / and
            :op1 (s1x15 / 政变-01
                :mod (s1x16 / 军事)
                :year 2021
                :aspect performance)
            :op2 (s1x11 / 镇压-01
                :ARG1 (s1x13 / 活动
                    :mod (s1x21 / 抗议)
                    :topic (s1x26 / 反政变))
                :manner (s1x12 / 暴力)
                :aspect performance
                :mod (s1x9 / 随后)))))

# ::snt 2
# sentence level graph:
(s2x / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2x2 / 士兵
            :unit (s2x3 / 名)
            :quant (s2x4 / 数千))
        :op2 (s2h / have-org-role-91
            :ARG1 (s2o / organization
                :name (s2n / name
                    :op1 "缅甸"
                    :op2 "国防军")
                :possessor-of (s2x9 / 政权
                    :mod (s2x6 / 该
                        :refer-person 3rd
                        :refer-number singular)))
            :ARG2 (s2x8 / 将军
                :quant 6
                :unit (s2x7 / 名)))
        :mod (s2x5 / 包括))
    :aspect performance
    :temporal (s2x11 / 截至
        :op1 (s2d2 / date-entity
            :year 2024
            :month 2)))

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3x2 / 观察家
        :unit (s3x3 / 群)
        :quant 1)
    :ARG1 (s3a / and
        :op1 (s3a3 / and
            :op1 (s3x13 / 强大-01
                :ARG0 (s3x5 / 军队
                    :part (s3m2 / military
                        :name (s3n2 / name
                            :op1 "缅军")))
                :aspect state)
            :op2 (s3x14 / 精良-01
                :ARG0-of (s3x15 / 装备)
                :aspect state)
            :mod (s3x4 / 仍然))
        :op2 (s3h2 / have-91
            :ARG0 s3x5
            :ARG1 (s3a2 / and
                :op1 (s3x8 / 盟友
                    :mod (s3x9 / 外部))
                :op2 (s3x10 / 资源
                    :mod (s3x11 / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (s4i2 / international-organization
        :name (s4n / name
            :op1 "联合国"
            :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x2 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4x20 / 1760万)
                :unit (s4x21 / 人))
            :ARG1 (s4x11 / 援助
                :mod (s4x12 / 人道))
            :aspect state)
        :op2 (s4x3 / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4x9 / 160万)
                :unit (s4x10 / 人))
            :place (s4x15 / 境内)
            :aspect state)
        :op3 (s4x4 / 摧毁-01
            :ARG1 (s4x16 / 建筑
                :mod (s4x17 / 民用)
                :unit (s4x18 / 座)
                :quant (s4x5 / 55000
                    :mod (s4x6 / 超过)))
            :aspect performance))
    :temporal (s4x7 / 自
        :time (s4d / date-entity
            :year 2021
            :month 2)
        :temporal-of (s4x8 / 政变-01))
    :temporal (s4x19 / 截至
        :time (s4d2 / date-entity
            :year 2023
            :month 3))
    :aspect performance
    :place (s4c2 / country
        :name (s4n2 / name
            :op1 "缅甸")))

# ::snt 5
# sentence level graph:
(s5x / 表示-01
    :ARG0 (s5i2 / international-organization
        :name (s5n / name
            :op1 "联合国"
            :op2 "人道"
            :op3 "事务"
            :op4 "协调"
            :op5 "厅"
            :op6 "（"
            :op7 "UNOCHA"
            :op8 "）"))
    :ARG1 (s5x2 / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5x4 / 4万多)
            :unit (s5x3 / 人)
            :mod (s5x6 / 已)
            :aspect performance)
        :ARG1 (s5x5 / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name
                        :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name
                        :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name
                        :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

# ::snt 7
# sentence level graph:
(s7x / 控制-01
    :ARG0 (s7x2 / 反对派)
    :ARG1 (s7x3 / 领土
        :mod (s7b / but-91
            :op1 (s7x7 / 大片)
            :op2 (s7x8 / 稀少-01
                :ARG0-of (s7x9 / 人口))))
    :aspect performance
    :temporal (s7x4 / 到
        :op1 (s7d / date-entity
            :year 2022)))

# ::snt 8
# sentence level graph:
(s8x / 导致-01
    :ARG1 (s8x2 / 袭击-01
        :ARG0 (s8x9 / 军政府)
        :place (s8a / and
            :op1 (s8x4 / 村庄)
            :op2 (s8x5 / 城镇)
            :quant (s8x3 / 许多))
        :aspect performance)
    :ARG2 (s8x6 / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8x10 / 数万)
            :unit (s8x11 / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9i / individual-person
        :name (s9n / name
            :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / organization
                :name (s9n2 / name
                    :op1 "国家"
                    :op2 "行政"
                    :op3 "委员会"))
            :ARG3 (s9x2 / 主席)))
    :ARG1 (s9x6 / 失去-01
        :ARG1 (s9x3 / 控制-01
            :ARG1 (s9x7 / 镇区
                :quant (s9x11 / 三分之一
                    :mod (s9x12 / 超过)))
            :aspect performance
            :manner (s9x5 / 稳定))
        :aspect performance)
    :temporal (s9d / date-entity
        :year 2023
        :month 2
        :temporal-of (s9x8 / 政变-01
            :quant 2
            :unit (s9x13 / 周年)
            :mod (s9x4 / 际)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 观察员
        :mod (s10x3 / 独立))
    :ARG1 (s10a / and
        :op1 (s10x4 / 高-02
            :ARG1 (s10x5 / 数字
                :mod (s10x6 / 实际))
            :degree (s10x9 / 得多)
            :aspect state
            :mod (s10x8 / 要)
            :mod (s10x7 / 可能))
        :op2 (s10x10 / 控制-01
            :ARG0 (s10x11 / 缅军)
            :ARG1 (s10x12 / 镇区
                :quant 72
                :unit (s10x13 / 个)
                :mod (s10x16 / 只有)
                :part (s10i2 / implicit-argument
                    :quant 330
                    :unit (s10x14 / 个)))
            :concession (s10x17 / 包括-01
                :ARG1 (s10x18 / 镇区
                    :quant (s10x19 / 这些))
                :ARG2 (s10x20 / 中心
                    :quant (s10x21 / 所有)
                    :mod (s10x22 / 主要)
                    :mod (s10x23 / 人口))
                :aspect state)
            :aspect activity
            :mod (s10x15 / 仍))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11x / 控制-01
        :ARG0 (s11x4 / 缅军)
        :ARG1 (s11x10 / 领土
            :quant (s11x11 / 不到-01
                :ARG0 (s11p / percentage-entity
                    :value 40))
            :possessor-of (s11x12 / 该国
                :refer-number singular))
        :aspect performance
        :temporal (s11x9 / 截至
            :op1 (s11d2 / date-entity
                :year 2023
                :month 10)))
    :ARG2 (s11x2 / 坚称-01
        :ARG0 (s11p2 / person
            :refer-person 3rd
            :refer-number plural
            :mod (s11x7 / 自己))
        :ARG1 (s11x3 / 控制-02
            :ARG1 (s11x5 / 乡镇
                :unit (s11x13 / 个)
                :possessor s11x12
                :quant (s11x6 / 三分之二
                    :ratio-of 330))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name
                :op1 "钦兰"
                :op2 "国防军")
            :possessor-of (s12x4 / 钦邦))
        :ARG1 (s12x5 / 地区
            :quant (s12x6 / 大部分)
            :possessor-of (s12x7 / 该邦
                :refer-number singular))
        :temporal (s12x17 / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x14 / 分子
            :mod (s12x15 / 顽固)
            :quant (s12x16 / 少数))
        :place (s12a2 / and
            :op1 (s12x3 / 城市
                :mod (s12x8 / 地区))
            :op2 (s12x11 / 边境
                :mod (s12x13 / 沿线)
                :possessor-of (s12c2 / country-region
                    :name (s12n3 / name
                        :op1 "印缅"))))
        :aspect state
        :mod (s12x2 / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13a2 / and
        :op1 (s13x / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name
                    :op1 "缅军"))
            :ARG1 (s13x2 / 问题
                :mod (s13x3 / 人力))
            :ARG1-of (s13x4 / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity
                :year 2023
                :month 10)
            :aspect state)
        :op2 (s13x5 / 普遍-01
            :degree (s13x6 / 极为)
            :ARG0-of (s13x7 / 情况
                :mod (s13a3 / and
                    :op1 (s13x8 / 开小差-00)
                    :op2 (s13x9 / 低落-01
                        :ARG0 (s13x10 / 士气))))
            :aspect state)
        :temporal (s13x29 / 恰逢
            :op1 (s13x11 / 发动-01
                :ARG0 (s13a4 / and
                    :op1 (s13m3 / military
                        :name (s13n4 / name
                            :op1 "人民"
                            :op2 "防卫军"
                            :op3 "PDF"))
                    :op2 (s13m2 / military
                        :name (s13n3 / name
                            :op1 "三兄弟"
                            :op2 "联盟")))
                :ARG1 (s13x15 / 攻势
                    :mod (s13x16 / 大规模)
                    :mod (s13x30 / 叛军)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n2 / name
                                :op1 "1027"
                                :op2 "行动"))))
                :aspect activity
                :place (s13x13 / 该国
                    :part-of (s13x14 / 西部)
                    :refer-number singular))))
    :op2 (s13x17 / 占领-01
        :ARG1 (s13a5 / and
            :op1 (s13x23 / 基地
                :quant 80
                :unit (s13x24 / 个))
            :op2 (s13x21 / 阵地
                :quant 220
                :unit (s13x22 / 个)
                :possessor-of (s13x28 / 军政府))
            :op3 (s13x25 / 城镇
                :unit (s13x26 / 个)
                :quant (s13x27 / 几)))
        :duration (s13x18 / 行动
            :mod (s13x19 / 该
                :refer-number singular))
        :manner (s13x20 / 成功)
        :temporal (s13x12 / 之前
            :op1 (s13d3 / date-entity
                :year 2023
                :month 11
                :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14x4 / 一系列)
        :place (s14a3 / and
            :op1 (s14m2 / military
                :name (s14n5 / name
                    :op1 "若开"
                    :op2 "邦"))
            :op2 (s14s2 / state
                :name (s14n6 / name
                    :op1 "钦"
                    :op2 "邦")))
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14a2 / and
                :op1 (s14w / war
                    :name (s14n4 / name
                        :op1 "1111"
                        :op2 "行动")
                    :place (s14c / city
                        :name (s14n2 / name
                            :op1 "垒固")
                        :mod (s14x8 / 首府)
                        :part (s14s3 / state
                            :name (s14n7 / name
                                :op1 "围困"
                                :op2 "州"))))
                :op2 (s14x2 / 爆发-01
                    :ARG0 (s14x6 / 部队
                        :mod (s14x7 / 反军政府))
                    :ARG1 (s14x5 / 冲突)
                    :aspect performance
                    :ARG0-of (s14x3 / 重新-01)))))
    :aspect performance
    :temporal (s14d / date-entity
        :year 2023
        :month (s14a4 / and
            :op1 10
            :op2 11)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15m / military
            :name (s15n4 / name
                :op1 "反"
                :op2 "军政府"
                :op3 "武装"))
        :ARG1 (s15l / 城镇
            :name (s15n / name
                :op1 "高林")
            :place (s15d / 地区
                :name (s15x4 / 实皆))
            :level (s15x3 / 县级)
            :ARG1-of (s15x5 / 收复-01
                :ARG0 (s15x7 / 部队
                    :possessor-of (s15m2 / military
                        :name (s15n2 / name
                            :op1 "军政府")))
                :temporal (s15x6 / 后)))
        :temporal (s15t / date-entity
            :year 2023
            :month 11
            :part-of (s15x8 / 上旬))
        :aspect performance
        :start (s15o / 攻势
            :mod (s15w / war
                :name (s15n5 / name
                    :op1 "1027"
                    :op2 "行动"))
            :mod (s15x9 / 起自)))
    :op2 (s15x2 / 占领-01
        :ARG1 (s15c / 首府
            :name (s15n3 / name
                :op1 "老街")
            :place (s15z / 自治区
                :name (s15x10 / 果敢)))
        :time (s15t2 / date-entity
            :year 2024
            :month 1
            :part-of (s15x11 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i2)
        (document-creation-time :before s1x15)
        (s1x15 :after s1x11)
        (document-creation-time :overlap s2x)
        (document-creation-time :before s3x)
        (document-creation-time :overlap s3x13)
        (document-creation-time :overlap s3x14)
        (document-creation-time :before s4x)
        (document-creation-time :before s4x2)
        (document-creation-time :before s4x3)
        (document-creation-time :before s4x4)
        (document-creation-time :before s5x)
        (document-creation-time :before s5x2)
        (document-creation-time :before s7x)
        (document-creation-time :before s8x)
        (document-creation-time :before s8x2)
        (document-creation-time :before s8x6)
        (s8x2 :after s8x6)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x6)
        (s6x13 :before s9x8)
        (document-creation-time :before s10x)
        (document-creation-time :overlap s10x4)
        (document-creation-time :overlap s10x17)
        (document-creation-time :before s11x2)
        (document-creation-time :before s11x)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x8)
        (document-creation-time :before s13x)
        (document-creation-time :before s13x5)
        (document-creation-time :before s13x11)
        (document-creation-time :before s13x17)
        (s13d :after s13x17)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x2)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x2)
        (s15x :after s15x2)
        (document-creation-time :before s16x2)
        (document-creation-time :before s16x7)
        (s15x2 :after s16x7))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x21)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x5)
        (root :modal author)
        (author :full-negative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :neutral-affirmative s10x4)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x10)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x3)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x8)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x5)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x17)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x2)
        (root :modal author)
        (author :full-affirmative s16x2)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x9))
    :coref ((s6x2 :same-entity s7x2)
        (s8x9 :same-entity s6x16)
        (s4c2 :same-entity s11x9)
        (s4c2 :same-entity s11x12)
        (s11p2 :subset-of s11x7)))

### Differences between run 1 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :mod 也; 也; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战; 持续-01; 持续-01 :aspect activity; 伴随-01 :ARG1 内战 ... (17 more)
  you have, the gold does not: and :op1 称为-01; war :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod country; 革命 :mod 春季; 春季; and :op2 保卫战; 保卫战; 保卫战 :mod 人民; 人民; and :op2 identity-91 ... (21 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括; 包括 ... (1 more)
  you have, the gold does not: 包括-01; 包括-01 :aspect state; 包括-01 :temporal 截至; 包括-01 :ARG0 士兵; 不战而降-01 :ARG1 士兵; 包括-01 :ARG1 将军; 将军 :possessor military; military; military :name name; military :mod 政权
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 写道-01; 写道-01 :ARG0 观察家; 写道-01 :ARG1 and; and :op1 and; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91 :ARG0 军队; have-91 :ARG1 and ... (2 more)
  you have, the gold does not: 写-01; 写-01 :aspect performance; 写-01 :ARG0 观察家; 写-01 :ARG1 and; 强大-01 :mod 仍然; 军队 :possessor military; and :op2 装备-01; 装备-01; 装备-01 :aspect state; 装备-01 :ARG1 军队; 装备-01 :mod 精良; 精良; and :op3 have-91; have-91 :ARG1 军队 ... (1 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; have-quant-91 :unit 人; 建筑 :quant 55000; 55000; 55000 :mod 超过 ... (6 more)
  you have, the gold does not: 需要-01 :ARG0 人; 人 :quant 1760万; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :aspect performance; 援助-01 :mod 人道; 需要-01 :place country; 需要-01 :temporal 以来; 以来; 以来 :op1 政变-01; 政变-01 :aspect performance; 政变-01 :temporal date-entity; 流离失所-01 :ARG0 人; 人 :quant 160万 ... (5 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 邻国 :example and
  you have, the gold does not: name :op6 "UNOCHA"; 逃往-01 :ARG0 人; 人 :quant 4万多; include-91 :ARG2 邻国; include-91; include-91 :aspect state; include-91 :ARG1 and; and :op4 等; 等; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 进攻-01 :ARG1 军政府; 军政府; consecutive :duration temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里 ... (2 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :aspect performance; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :temporal 里; 里 :op1 temporal-quantity; temporal-quantity :unit 月; 月; temporal-quantity :mod 后; 政变-01 :aspect performance ... (7 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 领土 :quant 大片; 稀少-01 :ARG1 领土; 稀少-01 :aspect state; 稀少-01 :ARG0 人口
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; 袭击-01 :ARG0 军政府; 军政府; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :aspect state; have-cause-91 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; have-cause-91 :ARG2 袭击-01; 袭击-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "军政府"; 村庄 :mod 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 镇区 :quant 三分之一; 三分之一; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 承认-01 :temporal date-entity; 政变-01 :temporal date-entity; 政变-01 :quant 2 ... (3 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 government-organization; government-organization; government-organization :name name; None :ARG3 主席; 失去-01 :ARG0 individual-person; 控制-01 :aspect state; 控制-01 :mod 稳定; 镇区 :quant 超过; 超过 :op1 三分之一; 承认-01 :temporal and; and; and :op1 date-entity ... (6 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有 ... (9 more)
  you have, the gold does not: 指出-01 :aspect performance; and :op1 高-01; 高-01; 高-01 :aspect state; 高-01 :ARG1 数字; 高-01 :mod 多; 多; 控制-01 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :mod 只 ... (6 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 该国 :possessor 领土; 该国; 该国 :refer-number singular; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己 ... (9 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 不到-01 :aspect state; 国 :part 领土; 国; 国 :mod 该; 该; 国 :part 乡镇; 控制-01 :concession 坚称-01; 坚称-01 :aspect performance; 坚称-01 :ARG0 military ... (11 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境; country-region ... (2 more)
  you have, the gold does not: 下半年 :op1 date-entity; date-entity; date-entity :year 2023; military :possessor state; state; state :name name; name :op1 "钦邦"; 邦 :part 地区; 邦; 邦 :mod 该; 该; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市 ... (5 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; and :op1 开小差-00; 开小差-00; and :temporal 恰逢; 恰逢; 恰逢 :op1 发动-01; 发动-01 :aspect activity; 发动-01 :place 该国; 该国 ... (13 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :temporal date-entity; 普遍-01 :degree intensifier; 普遍-01 :ARG1 情况; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect performance; 低落-01 :aspect state; and :op3 恰逢-00; 恰逢-00; 恰逢-00 :aspect performance; 恰逢-00 :ARG1 发动-01; 发动-01 :aspect performance; 发动-01 :place 西部 ... (13 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; name :op2 "邦"; and :op2 state; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city ... (13 more)
  you have, the gold does not: and :op1 发生-01; 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :aspect performance; 反攻-01 :mod 一系列; 发生-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :year 2023; date-entity :month 11; and :op2 包括-01; 包括-01 ... (26 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (18 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 反; 武装 :mod government-organization; government-organization; government-organization :name name; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name ... (26 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 继续-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county ... (3 more)
  you have, the gold does not: and; and :op1 进行-02; 进行-02; 进行-02 :aspect state; 进行-02 :ARG1 war; 进行-02 :mod 继续; 继续; 进行-02 :temporal 后; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦" ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :before 写道-01(s3)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (author :full-affirmative 写道-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)) ... (26 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 升级-02(s1)); (升级-02(s1) :overlap 称为-01(s1)); (升级-02(s1) :overlap identity-91(s1)); (升级-02(s1) :overlap 伴随-01(s1)); (升级-02(s1) :before 政变-01(s1)); (升级-02(s1) :overlap 政变-01(s1)); (升级-02(s1) :overlap 镇压-01(s1)); (镇压-01(s1) :overlap 抗议-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 抗议-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 不战而降-01(s2)); (不战而降-01(s2) :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (document-creation-time :before 写-01(s3)); (写-01(s3) :overlap 强大-01(s3)); (写-01(s3) :overlap 装备-01(s3)); (写-01(s3) :overlap have-91(s3)); (author :full-affirmative 写-01(s3)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative have-91(s3)); (military(s2) :same-entity military(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (date-entity(s4) :before date-entity(s4)); (估计-01(s4) :overlap 需要-01(s4)) ... (104 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :mod 也; 也; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; identity-91 :ARG2 内战; 内战; 持续-01 :ARG0 内战; 持续-01 :aspect activity ... (26 more)
  you have, the gold does not: and :op1 war; war :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :mod country; and :op2 保卫战; 保卫战; 保卫战 :mod 人民; 人民; and :op2 identity-91 ... (24 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op2 "国防军"; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; 将军 :quant 6 ... (2 more)
  you have, the gold does not: 包括-01; 包括-01 :ARG0 不战而降-01; 不战而降-01 :ARG1 士兵; 包括-01 :ARG1 将军; 将军 :quant "六"; armed-organization :part 将军; armed-organization; armed-organization :name name; name :op1 "国防军"; armed-organization :possessor country; country; country :name name; name; armed-organization :mod 政权 ... (1 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 观察家 :quant 1; and :op1 and; 强大-01 :ARG0 军队; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and ... (2 more)
  you have, the gold does not: 观察家 :quant "一"; 强大-01 :ARG1 军队; 军队 :possessor military; 强大-01 :mod 仍然; and :op2 精良-00; 精良-00; 精良-00 :ARG1 军队; 精良-00 :aspect state; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; and :op2 流离失所-01; 流离失所-01; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; have-quant-91 :unit 人; 流离失所-01 :place 境内 ... (13 more)
  you have, the gold does not: 需要-01 :ARG0 人; 人 :quant 1760万; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 需要-01 :place country; and :op2 流离失所-00; 流离失所-00; 流离失所-00 :ARG1 人; 人 :quant 160万; 流离失所-00 :place 境内; 流离失所-00 :aspect state; 建筑 :quant more-than; more-than ... (11 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 邻国 :example and
  you have, the gold does not: name :op6 "UNOCHA"; 逃往-01 :ARG0 人; 人 :quant 4万多; include-91 :ARG2 邻国; include-91; include-91 :ARG1 and; and :op4 等; 等; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01 :place government-organization; government-organization :mod 周围; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里; temporal-quantity :quant 几; 几; temporal-quantity :unit 个月; 个月
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG0 反对派; 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :aspect performance; 开始-01 :temporal 里; 里 :op1 月; 月; 月 :quant 几个; 几个; 月 :mod 后; 政变-01 :aspect performance; and :op2 发起-01 ... (1 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 大片; but-91 :ARG2 稀少-01; 稀少-01 :ARG1 人口; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 承认-01 :temporal date-entity; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 individual-person; 镇区 :quant 超过-01; 超过-01; 超过-01 :ARG1 三分之一; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal and; and; and :op1 date-entity; and :op2 际; 际 :op1 周年 ... (3 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有 ... (9 more)
  you have, the gold does not: and :op1 高-01; 高-01; 高-01 :ARG1 数字; 高-01 :mod 多; 多; 高-01 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个 ... (6 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己 ... (9 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 国; 国; 国 :mod 该; 该; 国 :part 乡镇; 控制-01 :concession 坚称-01; 坚称-01 :ARG0 military; 坚称-01 :ARG1 控制-01; 控制-01 ... (9 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境; country-region ... (2 more)
  you have, the gold does not: military :possessor state; state; state :name name; name :op1 "钦邦"; 邦 :part 地区; 邦; 邦 :mod 该; 该; 下半年 :op1 date-entity; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市 ... (5 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; 面临-01 :aspect state; 普遍-01 :degree 极为; 情况 :ARG0 普遍-01; and :op2 低落-01; 低落-01; 低落-01 :ARG0 士气; and :temporal 恰逢; 恰逢; 恰逢 :op1 发动-01; 发动-01 :ARG1 攻势; 发动-01 :aspect activity ... (18 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 开始-01 :temporal date-entity; 普遍-01 :ARG1 情况; 开小差-00 :ARG0 military; and :op2 低落-00; 低落-00; 低落-00 :ARG1 士气; 普遍-01 :mod 极为; and :op3 恰逢-00; 恰逢-00; 恰逢-00 :ARG1 发动-01; 发动-01 :ARG1 identity-91; 发动-01 :place 西部 ... (15 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :part state; name ... (15 more)
  you have, the gold does not: 发生-01 :ARG1 反攻-00; 反攻-00; 反攻-00 :quant 一系列; 包括-01 :ARG0 反攻-00; 包括-01; 包括-01 :ARG1 and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; 首府 :mod 州; 州; 包括-01 :op2 爆发-01; 反对-01 :ARG0 部队; 反对-01 ... (9 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区 :name 实皆; 城镇 :level 县级; 收复-01 :ARG1 城镇; military :possessor 部队 ... (18 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 反对-01 :ARG0 武装; 反对-01; 反对-01 :ARG1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; 地区 :part city; 地区 :mod 实皆; 收复-01 :ARG1 city; 部队 :mod 军政府 ... (18 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name ... (2 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :temporal 后; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 war; 进行-02 :aspect performance; 继续-01 :aspect performance ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (author :full-affirmative 流离失所-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)); (document-creation-time :before 坚称-01(s11)) ... (22 more)
  you have, the gold does not: (document-creation-time :overlap 至今(s1)); (至今(s1) :overlap 升级-02(s1)); (升级-02(s1) :overlap 称为-01(s1)); (升级-02(s1) :overlap 持续-01(s1)); (升级-02(s1) :overlap 伴随-01(s1)); (升级-02(s1) :before 政变-01(s1)); (升级-02(s1) :overlap 镇压-01(s1)); (升级-02(s1) :overlap 抗议-00(s1)); (升级-02(s1) :overlap identity-91(s1)); (date-entity(s1) :overlap 政变-01(s1)); (author :full-affirmative 抗议-00(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 包括-01(s2)); (包括-01(s2) :overlap 不战而降-01(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 精良-00(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 精良-00(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-00(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (估计-01(s4) :before 政变-01(s4)); (date-entity(s4) :overlap 政变-01(s4)) ... (91 more)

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
