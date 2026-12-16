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
  - Present or generic states: `(document-creation-time :overlap e)`.
  - Explicit date: `(document-creation-time :before date)`, then `(date :overlap e)` or `(date :contained e)`.
- Only ONE node per sentence is anchored to document-creation-time: the date if there is one (`(document-creation-time :before date)` then `(date :overlap main)`), else the main event. Every other event of the sentence is chained from the main event, never from document-creation-time: `(main :overlap e2)`, `(e2 :overlap e3)`, `(main :after earlier)`, `(main :before later)`. Both runs wrote a document-creation-time triple for nearly every event, and these all missed the gold.
  - NEVER use `past-reference`, `present-reference` or `future-reference` as a parent, and never write `root :depends-on`. Run 1 used `past-reference :contained` and run 2 used `root :depends-on` for almost every event: both were wrong.
- Coreference: link clear repeated mentions of the same entity or event (the topic company, 该台, the same application 申请 → 申请, CRTC).
- Each later mention links to the PREVIOUS mention (a chain: s1c→s2x, s2x→s3x, s3x→s4c), not to the first. In `X 是 Y`, link the named entity X, not Y.
  - Do not link entities that are only related (a parent company and its subsidiary).
  - Use `:subset-of` for "两项 交易" covering two earlier deals.
  - Never corefer `name` nodes, and never link a node to itself. Within a sentence, reuse the variable.
- Predicates: look up Chinese predicates before writing `-00`. Recorded senses:
- Event verbs: 贴出-01, 捐出-01, 刻有-01, 下达-01, 批准-01/02, 视-01, 困难-01, 降-01 (降 暴雨 → 降-01 :ARG1 暴雨), 下-05 (下 暴雨 → 下-05 :ARG0 暴雨), 形容-03, 升级-02, 暂停-01, 隔-01, 浸-01 (ARG2 the water; 水浸 → (浸-01 :ARG2 (水))), 运-02 (ARG1 the thing moved, ARG2 the destination), 运回-01.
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

## Edits so far (most recent last)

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
- applied modify: gold chains events within the sentence; runs anchored all events to DCT
- applied modify: gold chains coref to the previous mention; run 2 linked everything to the first
- applied modify: gold doc 12 writes 改组-01 / 改革-01 with no 进行-01 node
- applied modify: gold s2 uses 设-01 for both the headquarters and the branch; runs wrote 设有-01
- applied add: runs wrote 改变-01, 购-01, 掉-01, :source and a bare 收费 where gold has these predicates
- applied delete: duplicates the HARD RULE bullet; merged there to shorten the notes
- applied modify: run 1 again left dozens of nodes without variables; merges the two duplicate bullets
- applied modify: both runs still wrote -92 despite the note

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
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / 金币
            :quant 3
            :unit (s1u / 美元)
            :ARG1-of (s1d / 设计-01
                :ARG0 (s1p / individual-person
                    :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                    :ARG1-of (s1h / have-org-role-91
                        :ARG2 (s1o / government-organization
                            :name (s1on / name :op1 "铸币局")
                            :possessor (s1cy / country :name (s1cn / name :op1 "美国")))
                        :ARG3 (s1r / 雕刻师 :mod (s1f / 首席))))
                :aspect performance))
        :ARG2 (s1k / 金币
            :quant 1
            :unit (s1kk / 种)
            :ARG1-of (s1pp / 生产-01
                :temporal (s1ti / date-interval
                    :op1 (s1y1 / date-entity :year 1854)
                    :op2 (s1y2 / date-entity :year 1889))
                :aspect activity))
        :aspect state)
    :op2 (s1g / 获得-01
        :ARG0 s1c
        :ARG1 (s1au / 授权-01 :ARG1 s1c)
        :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2h / 头像
            :mod (s2g / 女神 :mod (s2z / 自由))
            :ARG1-of (s2w / 头戴-01
                :ARG0 s2g
                :ARG1 (s2t / 头饰
                    :possessor (s2gg / 公主
                        :mod (s2yy / 原住民 :mod (s2am / 美洲))))))
        :place (s2zm / 正面)
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2zh / 中间 :place (s2bm / 背面))
        :ARG2 (s2and / and :op1 (s2mz / 面值) :op2 (s2nf / 年份))
        :aspect state)
    :op3 (s2hy / have-91
        :ARG1 s2c
        :ARG2 (s2hw / 花环
            :ARG0-of (s2zz / 组成-01
                :ARG1 (s2an / and :op1 (s2yu / 玉米) :op2 (s2xm / 小麦) :op3 (s2mh / 棉花) :op4 (s2yc / 烟草))))
        :place (s2zw / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3q / 授权-01
    :ARG0 (s3g / government-organization :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币 :mod (s3y / 银质) :quant 3 :unit (s3u / 美分)))
    :purpose (s3x / 需要-01
        :polarity -
        :mod (s3zai / 再)
        :ARG0 (s3p / person :refer-number plural)
        :ARG1 (s3u2 / 使用-01
            :ARG0 s3p
            :ARG1 (s3f2 / 分币
                :mod (s3t / 铜质)
                :ARG1-of (s3bu / 不得人心-00 :mod (s3hen / 很))))
        :temporal (s3and / and
            :op1 (s3jh / 今后)
            :op2 (s3shi / 时 :op1 (s3g2 / 购买-01 :ARG0 s3p :ARG1 (s3y2 / 邮票 :quant 3 :unit (s3u3 / 美分)))))
        :aspect state)
    :temporal (s3d / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization :name (s4n / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4s / 授权-01
            :ARG1 (s4fa / 发行-01
                :ARG1 (s4c / 金币 :quant 3 :unit (s4u / 美元)))))
    :mod (s4you / 又)
    :temporal (s4h / 后 :op1 (s4tq / temporal-quantity :quant 2 :unit (s4y / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5y / 来源 :mod (s5bf / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币 :mod (s5z / 这种))
        :purpose (s5f / 方便-01
            :ARG1 (s5p / person :refer-number plural)
            :ARG2 (s5b / 购买-01
                :ARG0 s5p
                :ARG1 (s5st / 邮票)
                :mod (s5d / 大量)
                :aspect performance)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-04
    :ARG0 (s6p / individual-person :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6bf / 办法
        :mod (s6mz / 多种)
        :purpose (s6q / 确保-01
            :ARG0 (s6and / and
                :op1 (s6ba / 薄-01
                    :ARG0 (s6pi / 坯饼
                        :ARG1-of (s6cy / 采用-01 :ARG0 s6p :aspect performance))
                    :mod (s6geng / 更))
                :op2 (s6bj / 别具一格-00
                    :ARG1 (s6sj / 设计-01 :ARG0 s6p :ARG1 (s6tu / 图案))
                    :mod (s6ye / 也)))
            :ARG1 (s6qq / 区别-01
                :ARG0 (s6nc / and :op1 (s6xb / 新币) :op2 (s6gj / 金币 :quant 2.5 :unit (s6mm / 美元)))
                :mod (s6xz / 显著)
                :aspect state)
            :aspect performance))
    :temporal (s6shi / 时 :op1 (s6de / 设计-01 :ARG0 s6p :ARG1 (s6c / 金币)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7but / but-91
    :ARG1 (s7chu / 出产-01
        :ARG1 (s7mei / 枚 :quant (s7mt / more-than :op1 (s7w / 10万)))
        :mod (s7jiu / 就)
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :mod (s7h / 后 :op1 (s7t / 投产-01 :ARG1 (s7c / 金币))))
        :aspect performance)
    :ARG2 (s7yx / 有限-01
        :ARG1 (s7cd / 程度 :mod (s7lt / 流通-01 :ARG0 s7c))
        :mod (s7fc / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8but / but-91
    :ARG1 (s8a1 / and
        :op1 (s8ja / 接受-01
            :ARG0 (s8d / 地区
                :mod (s8bu / 部分)
                :part-of (s8xa / 西岸 :mod (s8g / country :name (s8gn / name :op1 "美国"))))
            :ARG1 (s8zb / 纸币)
            :polarity -
            :aspect habitual)
        :op2 (s8sy / 使用-01
            :ARG0 s8d
            :ARG1 (s8and1 / and :op1 (s8j / 金币) :op2 (s8yb / 银币))
            :mod (s8zhi / 只)
            :aspect habitual))
    :ARG2 (s8and / and
        :op1 (s8bt / 不同-01
            :ARG0 (s8qk / 情况 :possessor (s8ed / 东部))
            :mod (s8jr / 截然)
            :aspect state)
        :op2 (s8rare / 难得一见-00
            :ARG1 (s8c2 / 金币 :quant 3 :unit (s8mm / 美元))
            :mod (s8ji / 基本上)
            :mod (s8te / 特别)
            :place (s8jy / 交易 :mod (s8sp / 商品) :possessor s8ed)
            :temporal (s8hou / 后 :op1 (s8ch / 陷入-01
                :ARG0 (s8jg / 经济)
                :ARG1 (s8dd / 动荡)
                :cause (s8bf / 爆发-01 :ARG1 (s8nz / 内战))
                :aspect performance))
            :aspect state)
        :op3 (s8ap / 出现-01
            :polarity -
            :ARG1 (s8lt / 流通-01 :ARG0 s8c2 :mod (s8dfw / 大范围))
            :mod (s8zai / 再)
            :temporal (s8ci / 此后)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9tp / 停产-01
        :ARG0 (s9c / 金币 :quant 3 :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9zh / 中止-01
        :ARG0 (s9g / government-organization :name (s9n / name :op1 "国会"))
        :ARG1 (s9q / 授权-01 :ARG1 (s9fx / 发行-01 :ARG1 s9c))
        :temporal (s9ci / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10cz / 存在-01
        :ARG0 (s10c / 硬币 :mod (s10zh / 这种))
        :ARG1 (s10v / 版本 :mod (s10nf / 年份) :mod (s10mz / 多种))
        :aspect state)
    :op2 (s10but / but-91
        :ARG1 (s10sh / 少-01
            :ARG1 (s10lz / 铸造量 :possessor (s10b / 版本 :mod (s10xu / 许多) :part-of s10v))
            :mod (s10du / 都)
            :mod (s10hn / 很)
            :aspect state)
        :ARG2 (s10id / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (s10hd / have-degree-91 :ARG2 (s10rr / 罕见) :ARG3 (s10zu / 最)))
            :ARG2 (s10ver / 版
                :mod (s10x / 1870-S)
                :ARG1-of (s10da / 打造-01
                    :ARG0 (s10gu / government-organization
                        :name (s10gn / name :op1 "铸币局")
                        :possessor (s10ci2 / city :name (s10cn / name :op1 "旧金山")))
                    :temporal (s10yr / date-entity :year 1870)
                    :aspect performance))
            :mod (s10hu / 还是)
            :aspect state))
    :op3 (s10qr / 确认-01
        :ARG1 (s10ex / 存在-01
            :ARG1 (s10c4 / 硬币 :quant 1 :unit (s10mei / 枚) :mod (s10jj / 仅有)))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1g)
               (s1g :overlap s1d)
               (s1g :overlap s1i)
               (s1g :overlap s1au)
               (s1g :after s1ti)
               (s1ti :overlap s1pp)
               (document-creation-time :overlap s2k)
               (s2k :overlap s2i)
               (s2k :overlap s2hy)
               (s2k :overlap s2w)
               (document-creation-time :before s3d)
               (s3d :overlap s3q)
               (s3d :depends-on s4h)
               (s3q :overlap s3f)
               (s3q :overlap s3x)
               (s3x :overlap s3u2)
               (s3x :overlap s3g2)
               (s3x :overlap s3jh)
               (document-creation-time :before s4t)
               (s4t :overlap s4s)
               (s4s :overlap s4fa)
               (s4t :overlap s4h)
               (document-creation-time :overlap s5r)
               (s5r :overlap s5i)
               (s5r :overlap s5f)
               (s5r :overlap s5b)
               (document-creation-time :before s6x)
               (s6x :overlap s6de)
               (s6x :overlap s6q)
               (s6x :overlap s6qq)
               (s6x :overlap s6ba)
               (s6x :overlap s6cy)
               (s6x :overlap s6bj)
               (s6x :overlap s6sj)
               (document-creation-time :before s7chu)
               (s7chu :before s7t)
               (s7chu :overlap s7y)
               (s7chu :overlap s7yx)
               (s7yx :overlap s7lt)
               (document-creation-time :overlap s8ja)
               (s8ja :overlap s8sy)
               (s8ja :overlap s8bt)
               (s8ja :overlap s8rare)
               (s8ja :overlap s8ap)
               (s8ja :before s8ch)
               (s8ch :before s8bf)
               (s8rare :before s8ch)
               (s8rare :overlap s8hou)
               (s8ap :overlap s8lt)
               (s8ap :overlap s8ci)
               (document-creation-time :before s9d)
               (s9d :overlap s9tp)
               (s9tp :after s9zh)
               (s9zh :overlap s9q)
               (s9q :overlap s9fx)
               (s9zh :overlap s9ci)
               (document-creation-time :overlap s10cz)
               (s10cz :before s10yr)
               (s10yr :overlap s10da)
               (s10cz :overlap s10sh)
               (s10cz :overlap s10id)
               (s10cz :before s10qr)
               (s10qr :overlap s10ex))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s1au)
            (author :full-affirmative s1pp)
            (author :full-affirmative s2k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2hy)
            (author :full-affirmative s2w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3f)
            (author :full-negative s3x)
            (author :full-affirmative s3u2)
            (author :full-affirmative s3g2)
            (author :full-affirmative s4t)
            (author :full-affirmative s4s)
            (author :full-affirmative s4fa)
            (author :full-affirmative s5r)
            (author :full-affirmative s5i)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6x)
            (author :full-affirmative s6de)
            (author :full-affirmative s6q)
            (author :full-affirmative s6qq)
            (author :full-affirmative s6ba)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6bj)
            (author :full-affirmative s6sj)
            (author :full-affirmative s7chu)
            (author :full-affirmative s7t)
            (author :full-affirmative s7yx)
            (author :full-affirmative s7lt)
            (author :full-negative s8ja)
            (author :full-affirmative s8sy)
            (author :full-affirmative s8bt)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8rare)
            (author :full-negative s8ap)
            (author :full-affirmative s8lt)
            (author :full-affirmative s9tp)
            (author :full-affirmative s9zh)
            (author :full-affirmative s9q)
            (author :full-affirmative s9fx)
            (author :full-affirmative s10cz)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10id)
            (author :full-affirmative s10da)
            (author :full-affirmative s10qr)
            (author :full-affirmative s10ex))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s8c2)
            (s8c2 :same-entity s9c)
            (s9c :same-entity s10c)
            (s1p :same-entity s6p)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1u / 美元)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / person
                :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克"))
            :aspect performance)
        :ARG1-of (s1a / 授权-01
            :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
            :aspect performance))
    :ARG2 (s1k / 金币
        :mod (s1yz / 一种)
        :ARG1-of (s1pr / 生产-02
            :temporal (s1di / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect activity))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2h / 头像
            :mod (s2g / 女神
                :mod (s2fr / 自由)
                :ARG0-of (s2w / 头戴-01
                    :ARG1 (s2j / 头饰
                        :mod (s2gp / 公主
                            :mod (s2yz / 原住民
                                :mod (s2my / 美洲)))))))
        :place (s2z / 正面)
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2m / 中间
            :part-of (s2b / 背面))
        :ARG2 (s2n / and
            :op1 (s2mv / 面值)
            :op2 (s2nn / 年份))
        :aspect state)
    :op3 (s2hv / have-91
        :ARG1 s2c
        :ARG2 (s2f / 花环
            :ARG0-of (s2zu / 组成-01
                :ARG1 (s2ss / and
                    :op1 (s2yu / 玉米)
                    :op2 (s2xx / 小麦)
                    :op3 (s2cm / 棉花)
                    :op4 (s2yc / 烟草))
                :aspect state))
        :place (s2zh / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3y / 银质)
            :quant 3
            :unit (s3u / 美分))
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3ns / 需要-01
        :polarity -
        :ARG0 (s3r / 人们)
        :ARG1 (s3sy / 使用-01
            :ARG0 s3r
            :ARG1 (s3fb / 分币
                :mod (s3ct / 铜质)
                :ARG1-of (s3bu / 不得人心-00
                    :mod (s3hn / 很)
                    :aspect state))
            :aspect performance)
        :mod (s3zai / 再)
        :temporal (s3shi / 时
            :op1 (s3gm / 购买-01
                :ARG0 s3r
                :ARG1 (s3yj / 邮票
                    :quant 3
                    :unit (s3mf / 美分))
                :temporal (s3jh / 今后)
                :aspect performance))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4p / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4gn / name :op1 "国会"))
    :ARG1 (s4fa / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4f / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4t / temporal-quantity
            :quant 2
            :unit (s4yr / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5ren / 认为-01
    :ARG0 (s5y / 来源
        :mod (s5b / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币
            :mod (s5z / 这种))
        :purpose (s5f / 方便-02
            :ARG0 s5c
            :ARG1 (s5g / 购买-01
                :ARG0 (s5r / 人们)
                :ARG1 (s5st / 邮票)
                :mod (s5dl / 大量)
                :aspect performance)
            :aspect activity)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6tk / 想-01
    :ARG0 (s6p / person
        :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6m / 办法
        :mod (s6dz / 多种)
        :purpose (s6ens / 确保-01
            :ARG0 s6m
            :ARG1 (s6qb / 区别-01
                :ARG1 (s6and / and
                    :op1 (s6xb / 新币)
                    :op2 (s6yj / 金币
                        :quant 2.5
                        :unit (s6yu / 美元)))
                :mod (s6sx / 显著)
                :aspect state)
            :aspect performance))
    :temporal (s6sj / 时
        :op1 (s6sd / 设计-01
            :ARG0 s6p
            :ARG1 (s6jb / 金币)
            :aspect performance))
    :topic (s6ad / additive
        :op1 (s6bp / 薄-01
            :ARG0 (s6pb / 坯饼
                :ARG1-of (s6cy / 采用-01
                    :ARG0 s6p
                    :aspect performance))
            :mod (s6gn / 更)
            :aspect state)
        :op2 (s6bj / 别具一格-00
            :ARG1 (s6tu / 图案
                :ARG1-of (s6sx2 / 设计-01
                    :ARG0 s6p
                    :aspect performance))
            :mod (s6ye / 也)
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c / 出产-01
        :ARG0 (s7k / 金币)
        :ARG1 (s7q / 枚
            :quant (s7m / 10万)
            :mod (s7j / 超过-01
                :ARG1 s7m
                :aspect state))
        :temporal (s7yr / 年
            :ord (s7o / ordinal-entity :value 1)
            :mod (s7h / 后
                :op1 (s7ct / 投产-01
                    :ARG1 s7k
                    :aspect performance)))
        :mod (s7jiu / 就)
        :aspect performance)
    :ARG2 (s7fx / 有限-01
        :ARG0 (s7cd / 程度
            :mod (s7lt / 流通-01
                :ARG0 s7k
                :aspect state))
        :mod (s7fei / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8ua / and
        :op1 (s8j / 接受-01
            :ARG0 (s8di / 地区
                :mod (s8bf2 / 部分)
                :part-of (s8xi / 西岸
                    :part-of (s8us / country
                        :name (s8usn / name :op1 "美国"))))
            :ARG1 (s8zb / 纸币)
            :polarity -
            :aspect habitual)
        :op2 (s8sy / 使用-01
            :ARG0 s8di
            :ARG1 (s8ab / and
                :op1 (s8jb2 / 金币)
                :op2 (s8yb / 银币))
            :mod (s8zh / 只)
            :aspect habitual))
    :ARG2 (s8ab2 / and
        :op1 (s8bt / 不同-01
            :ARG0 (s8q / 情况
                :mod (s8dd / 东部))
            :mod (s8jr / 截然)
            :temporal (s8sh / 后
                :op1 (s8xl / 陷入-01
                    :ARG0 (s8jj / 经济)
                    :ARG1 (s8dl / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战))
                    :aspect performance))
            :aspect state)
        :op2 (s8nd / 难得一见-00
            :ARG1 (s8c / 金币
                :quant 3
                :unit (s8u / 美元))
            :place (s8jy / 交易
                :mod (s8sp / 商品)
                :place (s8db / 东部))
            :mod (s8jb3 / 基本上)
            :aspect state)
        :op3 (s8cx / 出现-01
            :polarity -
            :ARG1 (s8lt / 流通-01
                :ARG0 s8c
                :mod (s8dfw / 大范围)
                :aspect performance)
            :temporal (s8hh / 此后)
            :mod (s8zw / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9p / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9x / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "国会"))
        :ARG1 (s9q / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9ci / 次年
            :op1 s9d)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10c1 / 存在-01
        :ARG0 (s10c / 硬币)
        :ARG1 (s10v / 版本
            :mod (s10mz / 多种)
            :mod (s10nf / 年份))
        :aspect state)
    :op2 (s10bu / but-91
        :ARG1 (s10sh / 少-00
            :ARG1 (s10cz / 铸造量
                :possessor (s10vv / 版本
                    :part-of s10v
                    :mod (s10xu / 许多)))
            :mod (s10hn / 很)
            :mod (s10dd / 都)
            :aspect state)
        :ARG2 (s10id / identity-91
            :ARG1 (s10pn / 品种
                :ARG1-of (s10hd / have-degree-91
                    :ARG2 (s10rr / 罕见-01
                        :aspect state)
                    :ARG3 (s10zz / 最为)))
            :ARG2 (s10dv / 版
                :mod (s10x / 1870-S)
                :ARG1-of (s10dz / 打造-01
                    :ARG0 (s10gb / government-organization
                        :name (s10gn / name :op1 "铸币局")
                        :possessor (s10cc / city
                            :name (s10cn / name :op1 "旧金山")))
                    :temporal (s10d / date-entity :year 1870)
                    :aspect performance))
            :mod (s10hu / 还是)
            :aspect state))
    :op3 (s10qr / 确认-01
        :ARG1 (s10cz2 / 存在-01
            :ARG1 (s10m / thing
                :quant 1
                :unit (s10mm / 枚)
                :mod (s10jy / 仅有))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1a)
               (s1a :before s1d)
               (s1a :after s1pr)
               (s1a :overlap s1i)
               (document-creation-time :overlap s2k)
               (s2k :overlap s2i)
               (s2k :overlap s2hv)
               (s2k :overlap s2zu)
               (s2k :overlap s2w)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :overlap s3f)
               (s3a :after s3gm)
               (s3a :overlap s3ns)
               (s3ns :overlap s3sy)
               (s3a :overlap s3bu)
               (document-creation-time :before s4p)
               (s4p :overlap s4a)
               (s4a :overlap s4f)
               (document-creation-time :overlap s5ren)
               (s5ren :overlap s5i)
               (s5ren :overlap s5f)
               (s5ren :overlap s5g)
               (document-creation-time :before s6tk)
               (s6tk :overlap s6sd)
               (s6tk :overlap s6ens)
               (s6tk :overlap s6qb)
               (s6tk :overlap s6bp)
               (s6tk :overlap s6cy)
               (s6tk :overlap s6bj)
               (s6tk :overlap s6sx2)
               (document-creation-time :before s7c)
               (s7c :before s7ct)
               (s7c :overlap s7j)
               (s7c :overlap s7lt)
               (s7c :overlap s7fx)
               (document-creation-time :overlap s8bt)
               (s8bt :overlap s8j)
               (s8bt :overlap s8sy)
               (s8bt :before s8bf)
               (s8xl :before s8bf)
               (s8bt :overlap s8nd)
               (s8bt :overlap s8cx)
               (s8cx :overlap s8lt)
               (document-creation-time :before s9d)
               (s9d :overlap s9p)
               (s9p :after s9x)
               (s9x :overlap s9q)
               (s9x :overlap s9f)
               (document-creation-time :before s10d)
               (s10d :overlap s10dz)
               (s10dz :overlap s10c1)
               (s10dz :overlap s10sh)
               (s10dz :overlap s10rr)
               (s10dz :overlap s10qr)
               (s10dz :overlap s10cz2))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1a)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2hv)
            (author :full-affirmative s2zu)
            (author :full-affirmative s2w)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3ns)
            (author :full-affirmative s3sy)
            (author :full-affirmative s3gm)
            (author :full-affirmative s3bu)
            (author :full-affirmative s4p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5ren)
            (author :full-affirmative s5i)
            (author :full-affirmative s5f)
            (author :full-affirmative s5g)
            (author :full-affirmative s6tk)
            (author :full-affirmative s6ens)
            (author :full-affirmative s6qb)
            (author :full-affirmative s6sd)
            (author :full-affirmative s6bp)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6bj)
            (author :full-affirmative s6sx2)
            (author :full-affirmative s7c)
            (author :full-affirmative s7ct)
            (author :full-affirmative s7j)
            (author :full-affirmative s7lt)
            (author :full-affirmative s7fx)
            (author :full-negative s8j)
            (author :full-affirmative s8sy)
            (author :full-affirmative s8bt)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8xl)
            (author :full-affirmative s8nd)
            (author :full-negative s8cx)
            (author :full-negative s8lt)
            (author :full-affirmative s9p)
            (author :full-affirmative s9x)
            (author :full-affirmative s9q)
            (author :full-affirmative s9f)
            (author :full-affirmative s10c1)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10rr)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10qr)
            (author :full-affirmative s10cz2))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6jb)
            (s6jb :same-entity s7k)
            (s7k :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10c)
            (s1p :same-entity s6p)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; 金币 :name three-dollar-piece; three-dollar-piece; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 获得-01 :ARG1 授权; 授权 ... (5 more)
  you have, the gold does not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 雕刻师; 雕刻师 :mod 首席 ... (19 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面; 背面 :part 中间; and :op3 有-03; 有-03 ... (5 more)
  you have, the gold does not: 头像 :mod 女神; 头戴-01 :ARG1 头像; 公主 :mod 原住民; 原住民 :mod 美洲; identity-91 :ARG1 中间; 中间 :place 背面; and :op1 面值; and :op2 年份; and :op3 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 花环; have-91 :place 周围; have-91 :aspect state
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :material 银质; 发行-01 :aspect performance; 授权-01 :time date-entity; 需要-01 :ARG0 人们; 人们; 分币 :material 铜质; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :ARG0 人们; 购买-01 :temporal 今后; 购买-01 :aspect activity
  you have, the gold does not: 硬币 :mod 银质; 需要-01 :polarity -; 需要-01 :mod 再; 再; 需要-01 :ARG0 person; person; person :refer-number plural; 使用-01 :ARG0 person; 分币 :mod 铜质; 不得人心-00 :ARG1 分币; 不得人心-00; 不得人心-00 :mod 很; 很; 需要-01 :temporal and ... (6 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 金币 :mod 这; 这; 金币 :unit 种; 种; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 金币 :mod 这种; 这种; 方便-01 :ARG1 person; person; person :refer-number plural; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 person; 购买-01 :aspect performance; 方便-01 :aspect state; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; exist-91 :ARG2 区别; 区别; 区别 :mod 显著; 确保-01 :aspect state; 办法 :quant 多; 多 ... (15 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :mod 多种; 多种; 确保-01 :ARG0 and; 采用-01 :ARG1 坯饼; 采用-01; 采用-01 :ARG0 individual-person; 采用-01 :aspect performance; 薄-01 :mod 更; 更 ... (17 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; 投产-01 :aspect performance ... (4 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG1 枚; 枚 :quant more-than; more-than; more-than :op1 10万; 10万; 出产-01 :mod 就; 就; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :mod 后; but-91 :ARG2 有限-01; 有限-01 :ARG1 程度; 程度 :mod 流通-01 ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; country :part 西岸; 接受-01 :aspect state; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name ... (27 more)
  you have, the gold does not: but-91 :ARG1 and; 西岸 :part 地区; 西岸 :mod country; 接受-01 :polarity -; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :possessor 东部 ... (29 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 授权-01 :ARG1 发行-01
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 版本 :quant 许多; 版本 :mod 其中 ... (24 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :mod 多种; 版本 :part 版本; 存在-01 :aspect state; and :op2 but-91; but-91 :ARG1 少-01; 版本 :mod 许多; 少-01 :mod 都; 都; 少-01 :mod 很 ... (33 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (36 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :overlap 设计-01(s1)); (获得-01(s1) :overlap identity-91(s1)); (获得-01(s1) :overlap 授权-01(s1)); (获得-01(s1) :after date-interval(s1)); (date-interval(s1) :overlap 生产-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (刻有-01(s2) :overlap identity-91(s2)); (刻有-01(s2) :overlap have-91(s2)); (刻有-01(s2) :overlap 头戴-01(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative 头戴-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (授权-01(s3) :overlap 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (需要-01(s3) :overlap 购买-01(s3)); (需要-01(s3) :overlap 今后(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (date-entity(s3) :depends-on 后(s4)); (document-creation-time :before 通过-01(s4)); (通过-01(s4) :overlap 授权-01(s4)) ... (67 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name; name :op1 "铸币局"; government-organization :possessor country; country ... (21 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; 设计-01 :ARG0 person; person; person :name name; 授权-01 :ARG1 金币; 授权-01; 授权-01 :temporal date-entity; 授权-01 :aspect performance; identity-91 :ARG2 金币; 金币; 金币 :mod 一种 ... (12 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面; and :op3 有-03; 有-03 ... (5 more)
  you have, the gold does not: 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 花环; 组成-01 :aspect state; have-91 :place 周围; have-91 :aspect state
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :material 银质; 授权-01 :time date-entity; 分币 :material 铜质; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :aspect activity
  you have, the gold does not: 硬币 :mod 银质; 授权-01 :temporal date-entity; 需要-01 :polarity -; 使用-01 :ARG0 人们; 分币 :mod 铜质; 不得人心-00 :ARG1 分币; 不得人心-00; 不得人心-00 :mod 很; 很; 不得人心-00 :aspect state; 使用-01 :aspect performance; 需要-01 :mod 再; 再; 需要-01 :temporal 时 ... (2 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 金币 :mod 这种; 这种; identity-91 :purpose 方便-02; 方便-02; 方便-02 :ARG0 金币; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人们; 购买-01 :aspect performance; 方便-02 :aspect activity; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; exist-91 :ARG2 区别; 区别; 区别 :mod 显著; 确保-01 :aspect state; 办法 :quant 多; 多; 办法 :unit 种; 种; identity-91 :ARG1 办法; identity-91; identity-91 :ARG2 and ... (8 more)
  you have, the gold does not: 办法 :mod 多种; 多种; 确保-01 :ARG0 办法; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG1 and; 区别-01 :mod 显著; 区别-01 :aspect state; 确保-01 :aspect performance; 设计-01 :aspect performance; 想-01 :topic additive; additive; additive :op1 薄-01; 采用-01 :ARG1 坯饼 ... (15 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG0 金币; 出产-01 :ARG1 枚; 枚 :quant 10万; 10万; 枚 :mod 超过-01; 超过-01; 超过-01 :ARG1 10万; 超过-01 :aspect state; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :mod 后; 出产-01 :mod 就; 就 ... (6 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; 接受-01 :aspect state; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部" ... (25 more)
  you have, the gold does not: but-91 :ARG1 and; 西岸 :part 地区; 接受-01 :polarity -; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :mod 东部; 东部 ... (27 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance; 次年 :op1 date-entity
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量 ... (28 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :mod 多种; 存在-01 :aspect state; and :op2 but-91; but-91 :ARG1 少-00; 少-00; 少-00 :ARG1 铸造量; 版本 :part 版本; 版本 :mod 许多; 少-00 :mod 很; 很; 少-00 :mod 都 ... (37 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 获得-01(s1)); (author :full-affirmative 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)) ... (36 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 授权-01(s1)); (授权-01(s1) :before 设计-01(s1)); (授权-01(s1) :after 生产-02(s1)); (授权-01(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (author :full-affirmative 生产-02(s1)); (document-creation-time :overlap 刻有-01(s2)); (刻有-01(s2) :overlap identity-91(s2)); (刻有-01(s2) :overlap have-91(s2)); (刻有-01(s2) :overlap 组成-01(s2)); (刻有-01(s2) :overlap 头戴-01(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (授权-01(s3) :overlap 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (授权-01(s3) :overlap 不得人心-00(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative 不得人心-00(s3)); (document-creation-time :before 通过-01(s4)); (通过-01(s4) :overlap 授权-01(s4)) ... (62 more)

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
(s1l / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / product
        :name (s1pn / name :op1 "Apple" :op2 "Vision" :op3 "Pro")
        :possessor s1c
        :ord (s1o / ordinal-entity :value 1 :unit (s1uk / 款))
        :mod (s1zq / 增强)
        :mod (s1xr / 现实)
        :mod (s1zb / 装置)
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity :quant 3499 :unit (s1mu / 美元))
            :aspect state))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2p / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2d / product
        :name (s2dn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2a / 活动
        :mod (s2w / 西岸
            :mod (s2u / country
                :name (s2un / name :op1 "美国"))))
    :temporal (s2t / date-entity
        :weekday (s2wd / 星期一))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3h / 头戴))
        :ARG1 (s3ar / and
            :op1 (s3x / 传感器 :quant 5 :unit (s3u / 个))
            :op2 (s3l / 镜头 :quant 12 :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3c / 配置-01
        :ARG0 s3d
        :ARG1 (s3sc / 荧幕 :quant 1 :unit (s3u3 / 面) :mod (s3k / 4K))
        :ARG2 (s3e / 眼睛 :quant 2 :unit (s3u4 / 个))
        :mod (s3g / 各)
        :aspect state)
    :op3 (s3hv / have-91
        :ARG1 s3d
        :ARG2 (s3sc2 / 荧幕 :quant 1 :unit (s3u5 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3eye / 眼部 :possessor (s3yj / 用家))
                :aspect state))
        :place (s3p / 正面 :part-of s3d)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 相同-01
        :ARG0 (s4k / 控制-01
            :ARG0 (s4and / and
                :op1 (s4eye / 眼球)
                :op2 (s4hand / 手部)
                :op3 (s4voice / 语音))
            :ARG1 (s4h / 头盔)
            :aspect state)
        :ARG1 (s4rum / 传闻
            :temporal (s4e / 早前))
        :aspect state)
    :op2 (s4l / 连线-01
        :ARG0 s4h
        :aspect performance)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4mac / product
            :name (s4mn / name :op1 "Mac" :op2 "电脑")
            :possessor (s4ap / company
                :name (s4apn / name :op1 "苹果")))
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5hv / have-91
        :ARG1 (s5hm / 头盔)
        :ARG2 (s5m2 / product
            :name (s5m2n / name :op1 "M2" :op2 "处理器")
            :possessor (s5co / company
                :name (s5con / name :op1 "苹果")))
        :aspect state)
    :op2 (s5bi / 表示-01
        :ARG0 s5co
        :ARG1 (s5j / 减少-01
            :ARG0 (s5r2 / product
                :name (s5rn / name :op1 "R1" :op2 "处理器")
                :ARG1-of (s5r / 研发-01
                    :ARG0 s5co
                    :mod (s5sp / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5bu / 不适
                :temporal (s5t / 时
                    :op1 (s5op / 操作-01
                        :ARG0 (s5u / 用家)
                        :aspect activity)))
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6p / 指-02
    :ARG0 (s6c / company
        :name (s6cn / name :op1 "苹果"))
    :ARG1 (s6u / 上市-01
        :ARG0 (s6d / 显示器
            :mod (s6h / 头戴)
            :ARG1-of (s6hv / have-value-91
                :ARG2 (s6m / monetary-quantity :quant 3499 :unit (s6mu / 美元))
                :aspect state))
        :place (s6us / country
            :name (s6usn / name :op1 "美国"))
        :temporal (s6t / 初
            :op1 (s6ty / 明年))
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7main / 主导-01
        :ARG0 (s7me / company
            :name (s7men / name :op1 "Meta")
            :ARG0-of (s7acq / 收购-01
                :ARG1 (s7oc / company
                    :name (s7ocn / name :op1 "Oculus"))
                :temporal (s7d / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7mk / 市场
            :mod (s7hm / 头盔
                :mod (s7v1 / 虚拟)
                :mod (s7x1 / 现实)
                :mod (s7vr / VR)
                :mod (s7zq / 增强)
                :mod (s7x2 / 现实)
                :mod (s7ar / AR)))
        :temporal (s7now / 目前)
        :aspect state)
    :op2 (s7dn / 降-01
        :ARG1 (s7price / 价格
            :possessor (s7qp / product
                :name (s7qpn / name :op1 "Quest" :op2 "Pro")
                :possessor s7me
                :mod (s7hd / 高端)
                :temporal (s7shi / 时
                    :op1 (s7push / 推出-01
                        :ARG1 s7qp
                        :place (s7us / country
                            :name (s7usn / name :op1 "美国"))
                        :mod (s7gang / 刚)
                        :aspect performance))
                :ARG1-of (s7sell / have-value-91
                    :ARG2 (s7m1 / monetary-quantity :quant 1500 :unit (s7mu1 / 美元))
                    :aspect state)))
        :ARG4 (s7m2 / monetary-quantity :quant 999 :unit (s7mu2 / 美元))
        :temporal (s7o / 其后)
        :aspect performance)
    :op3 (s7dd / have-value-91
        :ARG1 (s7q3 / product
            :name (s7q3n / name :op1 "Quest" :op2 "3")
            :mod (s7pj / 普及)
            :mod (s7zx / 最新))
        :ARG2 (s7m3 / monetary-quantity :quant 500 :unit (s7mu3 / 美元))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8dn / 下跌-01
        :ARG0 (s8px / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :mod (s8d / 当日)
            :quant 184
            :unit (s8u / 美元))
        :temporal (s8hou / 后
            :op1 (s8rel / 推出-01
                :ARG1 (s8p / product
                    :name (s8pn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8sc / 收市-00
        :temporal (s8wd / date-entity
            :weekday (s8w / 星期一))
        :ARG1 (s8pr / 价格
            :quant 179.58
            :unit (s8y / 元))
        :aspect performance)
    :op3 (s8dd / 跌-01
        :ARG0 s8px
        :ARG1 (s8pct / percentage-entity :value 0.8)
        :ARG2 (s8f / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9inv / 投入-01
        :ARG0 (s9t / 巨擎
            :mod (s9k / 科技)
            :ARG2-of (s9inc / include-91
                :ARG1 (s9and / and
                    :op1 (s9ms / company
                        :name (s9mn / name :op1 "微软"))
                    :op2 (s9gg / company
                        :name (s9gn / name :op1 "Google")))))
        :ARG1 (s9c / 竞逐-01
            :ARG0 s9t
            :ARG1 (s9p / 平台
                :mod (s9ai / 人工)
                :mod (s9zn / 智能)
                :mod (s9dl / 对话))
            :aspect activity)
        :manner (s9lx / 陆续)
        :aspect performance)
    :op2 (s9fb / 发布-01
        :ARG0 (s9ap / company
            :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9np / 产品
            :mod (s9xin / 新)
            :mod (s9xg / 相关))
        :place (s9conf / 大会
            :mod (s9dev / 开发商))
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10sub / subtract-91
        :ARG1 (s10tui / 推出-01
            :ARG0 (s10ap / company
                :name (s10apn / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10in / 吋)
                :possessor (s10pc / product
                    :name (s10pn / name :op1 "MacBook" :op2 "Air")
                    :mod (s10lb / 轻薄)
                    :mod (s10xx / 型)
                    :mod (s10pe / 个人)
                    :mod (s10dn / 电脑
                        :mod (s10bk / 笔记本))))
            :ord (s10o / ordinal-entity :value 1 :unit (s10uc / 次))
            :mod (s10hai / 还)
            :aspect performance)
        :ARG2 (s10upd / 更新-01
            :ARG1 (s10os / 操作系统
                :mod (s10pf / 平台)
                :mod (s10ge / 各个))
            :mod (s10nd / 年度)
            :aspect performance))
    :op2 (s10yy / 一样-01
        :ARG0 (s10and / and
            :op1 (s10nv / 版本
                :mod (s10new / 新)
                :possessor (s10mb / product
                    :name (s10mbn / name :op1 "MacBook" :op2 "Air")))
            :op2 (s10mp / product
                :name (s10mpn / name :op1 "Mac" :op2 "产品")
                :mod (s10qt / 其他)
                :ARG1-of (s10fb / 发布-01
                    :temporal (s10wd / date-entity
                        :weekday (s10wk / 星期一))
                    :mod (s10xn / 新)
                    :aspect performance)))
        :aspect state)
    :op3 (s10ad / and-but
        :op1 (s10yan / 研发-01
            :ARG0 s10ap
            :ARG1 (s10proc / 处理器
                :mod (s10qb / 全部))
            :manner (s10zz / 自主)
            :aspect performance)
        :op2 (s10tg / 提供-01
            :ARG0 (s10intel / company
                :name (s10in2 / name :op1 "英特尔")
                :mod (s10mk / 制造商
                    :mod (s10pr / 处理器)))
            :ARG1 s10proc
            :aspect performance))
    :op4 (s10xia / 下挫-01
        :ARG0 (s10sj / 股价
            :possessor s10intel)
        :ARG1 (s10pct / percentage-entity :value 4.6)
        :temporal (s10dd / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1l)
        (s1l :overlap s1h)
        (document-creation-time :before s2t)
        (s2t :overlap s2p)
        (document-creation-time :overlap s3s)
        (s3s :overlap s3c)
        (s3s :overlap s3hv)
        (s3s :overlap s3z)
        (document-creation-time :overlap s4x)
        (s4x :before s4e)
        (s4x :overlap s4k)
        (s4x :overlap s4l)
        (s4x :overlap s4o)
        (document-creation-time :before s5bi)
        (s5bi :overlap s5hv)
        (s5bi :overlap s5j)
        (s5bi :overlap s5r)
        (s5bi :overlap s5op)
        (document-creation-time :after s6t)
        (s6t :overlap s6u)
        (s6t :before s6p)
        (s6u :overlap s6hv)
        (document-creation-time :before s7d)
        (s7d :overlap s7acq)
        (s7main :overlap s7now)
        (s7main :before s7acq)
        (s7main :before s7push)
        (s7dn :before s7push)
        (s7dn :overlap s7o)
        (s7main :overlap s7dd)
        (s7main :overlap s7sell)
        (document-creation-time :before s8wd)
        (s8wd :overlap s8sc)
        (s8sc :overlap s8dn)
        (s8sc :overlap s8dd)
        (s8dn :before s8rel)
        (s8dn :overlap s8d)
        (document-creation-time :before s9inv)
        (s9inv :overlap s9c)
        (s9inv :overlap s9fb)
        (document-creation-time :before s10wd)
        (s10wd :overlap s10tui)
        (s10tui :overlap s10upd)
        (s10tui :overlap s10yy)
        (s10tui :overlap s10yan)
        (s10tui :overlap s10tg)
        (s10wd :overlap s10xia)
        (s10wd :overlap s10fb))
    :modal ((root :modal author)
        (author :full-affirmative s1l)
        (author :full-affirmative s1h)
        (author :full-affirmative s2p)
        (author :full-affirmative s3s)
        (author :full-affirmative s3c)
        (author :full-affirmative s3hv)
        (author :neutral-affirmative s3z)
        (author :full-affirmative s4x)
        (author :neutral-affirmative s4k)
        (author :neutral-affirmative s4l)
        (author :neutral-affirmative s4o)
        (author :full-affirmative s5hv)
        (author :full-affirmative s5bi)
        (author :neutral-affirmative s5j)
        (author :full-affirmative s5r)
        (author :full-affirmative s5op)
        (author :full-affirmative s6p)
        (author :full-affirmative s6u)
        (author :full-affirmative s6hv)
        (author :full-affirmative s7main)
        (author :full-affirmative s7acq)
        (author :full-affirmative s7push)
        (author :full-affirmative s7dn)
        (author :full-affirmative s7sell)
        (author :full-affirmative s7dd)
        (author :full-affirmative s8dn)
        (author :full-affirmative s8rel)
        (author :full-affirmative s8sc)
        (author :full-affirmative s8dd)
        (author :full-affirmative s9inv)
        (author :full-affirmative s9c)
        (author :full-negative s9fb)
        (author :full-affirmative s10tui)
        (author :full-affirmative s10upd)
        (author :full-affirmative s10yy)
        (author :full-affirmative s10fb)
        (author :full-affirmative s10yan)
        (author :full-affirmative s10tg)
        (author :full-affirmative s10xia))
    :coref ((s1d :same-entity s2d)
        (s2d :same-entity s3d)
        (s3d :same-entity s4h)
        (s4h :same-entity s5hm)
        (s5hm :same-entity s6d)
        (s6d :same-entity s8p)
        (s1c :same-entity s2c)
        (s2c :same-entity s4ap)
        (s4ap :same-entity s5co)
        (s5co :same-entity s6c)
        (s6c :same-entity s8c)
        (s8c :same-entity s9ap)
        (s9ap :same-entity s10ap)
        (s3yj :same-entity s5u)
        (s1l :same-event s8rel)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1a / company :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / product :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro") :mod (s1g / 增强) :mod (s1h / 现实) :ord (s1o / ordinal-entity :value 1 :unit (s1u / 款)) :ARG1-of (s1v / have-value-91 :ARG2 (s1m / monetary-quantity :quant 3499 :unit (s1u2 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2a / company :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2h / 活动 :temporal (s2w / 星期一 :mod (s2x / 时间 :mod (s2x2 / 西岸 :mod (s2y / country :name (s2n3 / name :op1 "美国"))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 搭载-01
        :ARG0 (s3d / 显示器 :mod (s3h / 头戴))
        :ARG1 (s3l / and
            :op1 (s3c / 传感器 :quant 5 :unit (s3u / 个))
            :op2 (s3c2 / 镜头 :quant 12 :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3f / 配置-01
        :ARG0 s3d
        :ARG1 (s3s / 荧幕 :quant 1 :unit (s3m / 面) :mod (s3k / 4K))
        :purpose (s3i / 眼睛 :quant 2 :unit (s3u3 / 个))
        :mod (s3g / 各)
        :aspect performance)
    :op3 (s3hv / have-91
        :ARG1 s3d
        :ARG2 (s3y3 / 荧幕 :quant 1 :unit (s3m2 / 面) :ARG1-of (s3z / 展示-01 :ARG1 (s3y / 眼部 :possessor (s3y2 / 用家)) :aspect performance))
        :place (s3p / 正面)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 相同-01
        :ARG0 (s4and / and :op1 (s4h / 头盔) :op2 (s4r / 传闻 :mod (s4e / 早前)))
        :aspect state)
    :op2 (s4k / 控制-01
        :ARG1 s4h
        :instrument (s4ey / and :op1 (s4y / 眼球) :op2 (s4hd / 手部) :op3 (s4v / 语音))
        :aspect state)
    :op3 (s4l / 连线-01 :ARG0 s4h :aspect performance)
    :op4 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4m / product :name (s4mn / name :op1 "Mac" :op2 "电脑") :possessor (s4ap / company :name (s4an / name :op1 "苹果")))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5m / product :name (s5n / name :op1 "M2" :op2 "处理器") :possessor (s5ap / company :name (s5an / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 s5ap
        :ARG1 (s5r / 减少-01
            :ARG0 (s5rp / product :name (s5rn / name :op1 "R1" :op2 "处理器") :ARG1-of (s5rd / 研发-01 :mod (s5x / 专门) :mod (s5xx / 新) :aspect performance))
            :ARG1 (s5bu / 不适 :possessor (s5u / 用家) :temporal (s5t / 时 :op1 (s5op / 操作-01 :ARG0 s5u :aspect activity)))
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6p / 指-02
    :ARG0 (s6a / company :name (s6n / name :op1 "苹果"))
    :ARG1 (s6u / 上市-01
        :ARG0 (s6d / 显示器 :mod (s6h / 头戴) :ARG1-of (s6v / have-value-91 :ARG2 (s6m / monetary-quantity :quant 3499 :unit (s6u2 / 美元))))
        :place (s6c2 / country :name (s6cn / name :op1 "美国"))
        :temporal (s6y / 明年 :mod (s6c / 初))
        :aspect performance)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :ARG0 (s7mt / company :name (s7mn / name :op1 "Meta") :ARG0-of (s7bg / 收购-01 :ARG1 (s7oc / company :name (s7on / name :op1 "Oculus")) :temporal (s7yr / date-entity :year 2014) :aspect performance))
        :ARG1 (s7m / 市场 :mod (s7hm / 头盔 :mod (s7and / and :op1 (s7rv / 现实 :mod (s7xn / 虚拟) :mod (s7vr / VR)) :op2 (s7ra / 现实 :mod (s7zz / 增强) :mod (s7ar / AR)))))
        :temporal (s7mq / 目前)
        :aspect state)
    :op2 (s7sl / 售卖-01
        :ARG0 s7mt
        :ARG1 (s7qp / product :name (s7qn / name :op1 "Quest" :op2 "Pro") :mod (s7lv / 级 :mod (s7gd / 高端)) :possessor s7mt :ARG1-of (s7hv1 / have-value-91 :ARG2 (s7m1 / monetary-quantity :quant 1500 :unit (s7u1 / 美元))))
        :temporal (s7sh / 时 :op1 (s7tc / 推出-01 :ARG1 s7qp :place (s7us / country :name (s7usn / name :op1 "美国")) :mod (s7g / 刚) :aspect performance))
        :aspect performance)
    :op3 (s7dj / 降价-01 :ARG1 s7qp :temporal (s7q / 其后) :goal (s7m2 / monetary-quantity :quant 999 :unit (s7u2 / 美元)) :aspect performance)
    :op4 (s7hv3 / have-value-91
        :ARG1 (s7q3 / product :name (s7q3n / name :op1 "Quest" :op2 "3") :mod (s7zk / 最新) :mod (s7k / 款) :purpose (s7pm / 市场 :mod (s7pu / 普及)))
        :ARG2 (s7m3 / monetary-quantity :quant 500 :unit (s7u3 / 美元))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 下跌-01
        :ARG0 (s8s / 股价 :possessor (s8ap / company :name (s8an / name :op1 "苹果")))
        :start (s8hi / 高位 :mod (s8d / 当日) :ARG1-of (s8hv / have-value-91 :ARG2 (s8m / monetary-quantity :quant 184 :unit (s8u / 美元))))
        :temporal (s8hou / 后 :op1 (s8tc / 推出-01 :ARG1 (s8vp / product :name (s8vn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))))
        :aspect performance)
    :op2 (s8sh / 收市-00
        :ARG1 s8s
        :temporal (s8w / 星期一)
        :ARG2 (s8q / monetary-quantity :quant 179.58 :unit (s8yu / 元))
        :aspect performance)
    :op3 (s8dd / 跌-01
        :ARG0 s8s
        :ARG1 (s8p / percentage-entity :value 0.8)
        :ARG2 (s8f / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎 :mod (s9k / 科技) :ARG2-of (s9inc / include-91 :ARG1 (s9and / and :op1 (s9ms / company :name (s9mn / name :op1 "微软")) :op2 (s9gg / company :name (s9gn / name :op1 "Google")) :op3 (s9d / 等))))
        :manner (s9lx / 陆续)
        :ARG1 (s9c / 竞逐-01 :ARG0 s9j :ARG1 (s9p / 平台 :mod (s9ai / 人工) :mod (s9zh / 智能) :mod (s9dh / 对话)))
        :aspect activity)
    :op2 (s9f / 发布-01
        :polarity -
        :ARG0 (s9ap / company :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9pd / 产品 :mod (s9xin / 新) :mod (s9xg / 相关))
        :place (s9m / 大会 :mod (s9dv / 开发商))
        :mod (s9jiu / 就)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10m / multi-sentence
    :snt1 (s10sub / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10ap / company :name (s10an / name :op1 "苹果"))
            :ARG1 (s10v / 版本 :quant 15 :unit (s10in / 吋) :mod (s10l / product :name (s10ln / name :op1 "MacBook" :op2 "Air") :mod (s10lt / 轻薄) :mod (s10xn / 型) :mod (s10gr / 个人) :mod (s10nb / 笔记本)))
            :ord (s10o / ordinal-entity :value 1 :unit (s10cc / 次))
            :mod (s10hai / 还)
            :aspect performance)
        :ARG2 (s10u / 更新 :mod (s10n / 年度) :possessor (s10os / 操作系统 :mod (s10p / 平台) :mod (s10g / 各个))))
    :snt2 (s10and / and
        :op1 (s10yy / 一样-01
            :ARG0 (s10and2 / and
                :op1 (s10nv / product :name (s10nvn / name :op1 "MacBook" :op2 "Air") :mod (s10xb / 新版))
                :op2 (s10mp / 产品 :mod (s10oth / 其他) :mod (s10mac / product :name (s10macn / name :op1 "Mac")) :ARG1-of (s10fb / 发布-01 :temporal (s10w / 星期一) :mod (s10xin / 新) :aspect performance)))
            :aspect state)
        :op2 (s10ab / and-but
            :op1 (s10yf / 研发-01 :ARG0 s10ap :ARG1 (s10pr / 处理器 :mod (s10all / 全部)) :mod (s10zz / 自主) :aspect performance)
            :op2 (s10tp / 提供-01 :ARG0 (s10intel / company :name (s10in2 / name :op1 "英特尔") :mod (s10mk / 制造商 :mod (s10pm / 处理器))) :ARG1 s10pr :aspect performance))
        :op3 (s10xd / 下挫-00 :ARG1 (s10gp / 股价 :possessor s10intel :mod (s10dr / 当日)) :extent (s10pc / percentage-entity :value 4.6) :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :overlap s1v)
        (document-creation-time :before s2w)
        (s2w :overlap s2f)
        (document-creation-time :overlap s3e)
        (s3e :overlap s3f)
        (s3e :overlap s3hv)
        (s3e :overlap s3z)
        (document-creation-time :overlap s4s)
        (s4s :overlap s4k)
        (s4s :overlap s4l)
        (s4s :overlap s4o)
        (document-creation-time :overlap s5p)
        (s5p :overlap s5b)
        (s5b :overlap s5r)
        (s5r :overlap s5rd)
        (s5r :overlap s5op)
        (document-creation-time :after s6y)
        (s6y :overlap s6u)
        (s6u :overlap s6p)
        (s6u :overlap s6v)
        (document-creation-time :overlap s7mq)
        (s7mq :overlap s7z)
        (s7z :after s7bg)
        (s7bg :overlap s7yr)
        (s7z :after s7tc)
        (s7tc :overlap s7sl)
        (s7sl :before s7dj)
        (s7z :overlap s7hv1)
        (s7z :overlap s7hv3)
        (document-creation-time :before s8w)
        (s8w :overlap s8sh)
        (s8sh :overlap s8x)
        (s8x :after s8tc)
        (s8sh :overlap s8dd)
        (s8x :overlap s8hv)
        (document-creation-time :before s9f)
        (s9f :overlap s9t)
        (s9t :overlap s9c)
        (document-creation-time :before s10t)
        (s10t :overlap s10yy)
        (s10t :overlap s10fb)
        (s10t :overlap s10yf)
        (s10t :overlap s10tp)
        (s10t :overlap s10xd)
        (document-creation-time :before s10w)
        (s10w :overlap s10fb))
    :modal ((root :modal author)
        (author :full-affirmative s1t)
        (author :full-affirmative s1v)
        (author :full-affirmative s2f)
        (author :full-affirmative s3e)
        (author :full-affirmative s3f)
        (author :full-affirmative s3hv)
        (author :neutral-affirmative s3z)
        (author :full-affirmative s4s)
        (author :neutral-affirmative s4k)
        (author :neutral-affirmative s4l)
        (author :neutral-affirmative s4o)
        (author :full-affirmative s5p)
        (author :full-affirmative s5b)
        (author :neutral-affirmative s5r)
        (author :full-affirmative s5rd)
        (author :full-affirmative s5op)
        (author :full-affirmative s6p)
        (author :full-affirmative s6u)
        (author :full-affirmative s6v)
        (author :full-affirmative s7z)
        (author :full-affirmative s7bg)
        (author :full-affirmative s7sl)
        (author :full-affirmative s7tc)
        (author :full-affirmative s7dj)
        (author :full-affirmative s7hv1)
        (author :full-affirmative s7hv3)
        (author :full-affirmative s8x)
        (author :full-affirmative s8tc)
        (author :full-affirmative s8sh)
        (author :full-affirmative s8dd)
        (author :full-affirmative s8hv)
        (author :full-negative s9f)
        (author :full-affirmative s9t)
        (author :full-affirmative s9c)
        (author :full-affirmative s10t)
        (author :full-affirmative s10yy)
        (author :full-affirmative s10yf)
        (author :full-affirmative s10tp)
        (author :full-affirmative s10fb)
        (author :full-affirmative s10xd))
    :coref ((s1a :same-entity s2a)
        (s1d :same-entity s2p)
        (s2p :same-entity s8vp)
        (s2a :same-entity s4ap)
        (s3d :same-entity s4h)
        (s4h :same-entity s5h)
        (s4ap :same-entity s5ap)
        (s5h :same-entity s6d)
        (s5ap :same-entity s6a)
        (s6a :same-entity s8ap)
        (s8ap :same-entity s9ap)
        (s9ap :same-entity s10ap)
        (s10l :same-entity s10nv)))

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
  the gold has, you do not: 推出-01 :ARG1 装置; 装置 :mod 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; identity-91 :ARG1 装置; identity-91; identity-91 :ARG2 product; have-value-91 :ARG1 装置
  you have, the gold does not: 推出-01 :ARG1 product; product :possessor company; product :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 款; 款; product :mod 增强; product :mod 现实; product :mod 装置; have-value-91 :ARG1 product; have-value-91 :aspect state
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :temporal date-entity; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 活动 :mod 西岸; 西岸 :mod country; country; country :name name; name; name :op1 "美国"; 发布-01 :temporal date-entity
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; have-91 :ARG1 显示器; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect state; have-91 :place 正面; 显示器 :part 正面
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 传闻 :mod 早前; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; 连线-01 :aspect state; and :op2 操作-01; 操作-01 :instrument s4x17; s4x17; 操作-01 :aspect state
  you have, the gold does not: 相同-01 :ARG0 控制-01; 控制-01 :ARG0 and; 传闻 :temporal 早前; and :op2 连线-01; 连线-01 :ARG0 头盔; 连线-01 :aspect performance; and :op3 操作-01; 操作-01 :ARG0 头盔; 操作-01 :aspect activity
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: and :op1 配有-01; 配有-01; 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; 配有-01 :aspect state; 表示-01 :ARG0 公司; 公司; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance ... (1 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 头盔; have-91 :ARG2 product; product :possessor company; have-91 :aspect state; 表示-01 :ARG0 company; 研发-01 :ARG1 product; 研发-01; 研发-01 :ARG0 company; 研发-01 :mod 专门; 研发-01 :mod 新; 研发-01 :aspect performance; 操作-01 :aspect activity ... (1 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :aspect state
  you have, the gold does not: have-value-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; 头盔 :mod and; and; and :op1 现实; 现实 :mod 虚拟; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; name :op1 "VR"; and :op2 现实; 现实 :mod 增强; identity-91 :ARG1 现实 ... (55 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 头盔 :mod 虚拟; 头盔 :mod 现实; 头盔 :mod VR; VR; 头盔 :mod 增强; 头盔 :mod 现实; 头盔 :mod AR; AR; 主导-01 :aspect state; and :op2 降-01; 降-01 ... (38 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :temporal 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元; 报-01 :temporal 收市 ... (4 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; 高位 :mod 当日; 推出-01 :aspect performance; and :op2 收市-00; 收市-00; 收市-00 :temporal date-entity; date-entity; date-entity :weekday 星期一; 收市-00 :ARG1 价格; 价格 ... (6 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; 智能 :mod 人工; 投入-01 :mod 陆续; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and; 竞逐-01 :ARG0 巨擎; 平台 :mod 人工; 竞逐-01 :aspect activity; 投入-01 :manner 陆续; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统 ... (28 more)
  you have, the gold does not: and :op1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 版本 :possessor product; product :mod 轻薄; 轻薄; product :mod 型; 型; product :mod 个人; product :mod 电脑; 推出-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (42 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (document-creation-time :before 指-02(s6)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)); (售卖-01(s7) :after 定价-01(s7)) ... (30 more)
  you have, the gold does not: (推出-01(s1) :overlap have-value-91(s1)); (author :full-affirmative have-value-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (product(s1) :same-entity product(s2)); (company(s1) :same-entity company(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap 展示-01(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 相同-01(s4)); (相同-01(s4) :before 早前(s4)); (相同-01(s4) :overlap 控制-01(s4)); (相同-01(s4) :overlap 连线-01(s4)); (相同-01(s4) :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (显示器(s3) :same-entity 头盔(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :overlap have-91(s5)); (表示-01(s5) :overlap 减少-01(s5)); (表示-01(s5) :overlap 研发-01(s5)); (表示-01(s5) :overlap 操作-01(s5)); (author :full-affirmative have-91(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (头盔(s4) :same-entity 头盔(s5)) ... (48 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 推出-01 :ARG1 装置; 装置; 装置 :mod 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; identity-91 :ARG1 装置; identity-91; identity-91 :ARG2 product; have-value-91 :ARG1 装置
  you have, the gold does not: 推出-01 :ARG1 product; product :mod 增强; product :mod 现实; product :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 款; 款; have-value-91 :ARG1 product
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :temporal date-entity; date-entity; date-entity :weekday 星期一; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 活动 :temporal 星期一; 星期一 :mod 时间; 时间; 时间 :mod 西岸; 西岸 :mod country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :aspect state; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :purpose 眼睛; 配置-01 :aspect performance; have-91 :ARG1 显示器; 展示-01 :ARG1 荧幕; 眼部 :possessor 用家; 展示-01 :aspect performance; have-91 :place 正面
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and :op1 连线-01; 连线-01 :ARG1 product; 连线-01 :aspect state; and :op2 操作-01; 操作-01 :instrument s4x17; s4x17; 操作-01 :aspect state
  you have, the gold does not: 相同-01 :ARG0 and; and :op1 头盔; and :op2 传闻; 控制-01 :instrument and; and :op3 连线-01; 连线-01 :ARG0 头盔; 连线-01 :aspect performance; and :op4 操作-01; 操作-01 :ARG0 头盔; 操作-01 :aspect performance
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; 表示-01 :ARG0 公司; 公司; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 表示-01 :aspect state
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 product; product :possessor company; 表示-01 :ARG0 company; 研发-01 :ARG1 product; 研发-01; 研发-01 :mod 专门; 研发-01 :mod 新; 研发-01 :aspect performance; 不适 :possessor 用家; 操作-01 :aspect activity; 表示-01 :aspect performance
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 上市-01 :temporal 初; 初 :op1 明年
  you have, the gold does not: 上市-01 :temporal 明年; 明年 :mod 初
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; name :op1 "VR"; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; name :op1 "AR"; 主导-01 :aspect performance; 售卖-01 :ARG1 头盔; 头盔 ... (38 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 主导-01 :aspect state; 售卖-01 :ARG1 product; product :mod 级; 级 :mod 高端; product :possessor company; have-value-91 :ARG1 product; have-value-91 ... (31 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 高位 :temporal 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58 ... (6 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :start 高位; 高位 :mod 当日; have-value-91 :ARG1 高位; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; and :op2 收市-00; 收市-00 ... (10 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; 智能 :mod 人工; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就
  you have, the gold does not: and :op1 投入-01; include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and; and :op3 等; 等; 投入-01 :manner 陆续; 竞逐-01 :ARG0 巨擎; 平台 :mod 人工; 投入-01 :aspect activity; and :op2 发布-01; 发布-01 :mod 就
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑; 电脑 :name name; 电脑 :mod 笔记本; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01 ... (33 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 版本 :mod product; product :mod 轻薄; 轻薄; product :mod 型; 型; product :mod 个人; product :mod 笔记本; 推出-01 :ord ordinal-entity; ordinal-entity ... (43 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (document-creation-time :before 指-02(s6)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)) ... (27 more)
  you have, the gold does not: (推出-01(s1) :overlap have-value-91(s1)); (author :full-affirmative have-value-91(s1)); (document-creation-time :before 星期一(s2)); (星期一(s2) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap 展示-01(s3)); (author :neutral-affirmative 展示-01(s3)); (document-creation-time :overlap 相同-01(s4)); (相同-01(s4) :overlap 控制-01(s4)); (相同-01(s4) :overlap 连线-01(s4)); (相同-01(s4) :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (配有-01(s5) :overlap 表示-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (减少-01(s5) :overlap 研发-01(s5)); (减少-01(s5) :overlap 操作-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (头盔(s4) :same-entity 头盔(s5)); (company(s4) :same-entity company(s5)); (document-creation-time :after 明年(s6)); (明年(s6) :overlap 上市-01(s6)) ... (43 more)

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
(s1p / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1gn / name :op1 "政府")
        :possessor (s1c / country
            :name (s1cn / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1z / 中央)
        :mod (s1y / 一号)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1x / 乡村)
                :mod (s1x2 / 振兴))
            :aspect performance)
        :ARG0-of (s1t2 / 提及-01
            :ARG1 (s1zh / 整治-01
                :ARG1 (s1q2 / 问题
                    :mod (s1nc / 农村)
                    :topic (s1b / 彩礼
                        :mod (s1tj / 天价)))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2p / 发布-01
        :ARG0 (s2g / 政府
            :mod (s2d / 地方)
            :mod (s2bf / 部分)
            :quant (s2y / 有))
        :ARG1 (s2w / 文件)
        :temporal (s2c / 此前)
        :mod (s2al / 也)
        :aspect performance)
    :op2 (s2f / 禁止-01
        :ARG0 s2g
        :ARG1 (s2sq / 收取-01
            :ARG1 (s2cai / 彩礼
                :mod (s2tj / 天价))
            :aspect activity)
        :aspect state)
    :op3 (s2yq / 要求-01
        :ARG0 s2g
        :ARG1 (s2bs / 摒弃-01
            :ARG1 (s2xx / 习俗
                :mod (s2ld / 落后)
                :mod (s2dz / 这种))
            :aspect performance)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3r / 记者
        :mod (s3wk / organization
            :name (s3wn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3you / person
        :refer-person 2nd)
    :ARG2 (s3l / 了解-01
        :ARG0 s3you
        :ARG1 (s3q / 情况
            :mod (s3sj / 实际)
            :topic (s3cai / 彩礼
                :possessor (s3c / country
                    :name (s3cn / name :op1 "中国"))))
        :aspect process)
    :topic (s3t / 专题
        :mod (s3xw / 新闻)
        :mod (s3bq / 本期))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4ex / exist-91
        :ARG1 (s4min / 民间
            :part-of (s4c / country
                :name (s4cn / name :op1 "中国")))
        :ARG2 (s4xs / 习俗
            :quant 1
            :unit (s4zz / 种))
        :aspect state)
    :op2 (s4gy / 给予-01
        :ARG0 (s4xl / 新郎)
        :ARG1 (s4or / or
            :op1 (s4cy / 财产
                :quant (s4bf / 部分 :op1 1))
            :op2 (s4sp / 首饰))
        :ARG2 (s4xn / 新娘)
        :purpose (s4pl / 聘礼
            :mod (s4jhh / 结婚-01
                :aspect performance))
        :temporal (s4shi / 时
            :op1 (s4jh / 结婚-01
                :ARG0 (s4nv / person
                    :refer-number plural)
                :aspect habitual))
        :aspect habitual)
    :op3 (s4cw / 称为-01
        :ARG1 s4xs
        :ARG2 (s4cai4 / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5h / 交还-01
    :ARG1 (s5cai / 彩礼)
    :ARG2 (s5fq / 夫妻
        :quant 2
        :unit (s5ren / 人))
    :mod (s5tc / 通常)
    :temporal (s5hh / 后
        :op1 (s5jh / 结婚-01
            :aspect performance))
    :purpose (s5gm / 购置-01
        :ARG0 s5fq
        :ARG1 (s5or / or
            :op1 (s5jj / 家具)
            :op2 (s5yp / 用品
                :mod (s5sh / 生活)))
        :aspect process)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6yy / 一样-01
        :polarity -
        :ARG1 (s6cai / 彩礼
            :possessor (s6qu / 地区
                :mod (s6bt / 不同-01)))
        :mod (s6tt / 通常)
        :aspect state)
    :op2 (s6jd / 决定-01
        :ARG0 (s6nf / 女方)
        :ARG1 (s6jj2 / 金额)
        :mod (s6ye / 也)
        :temporal (s6qian / 前
            :op1 (s6jh / 结婚-01
                :aspect performance))
        :manner (s6sh / 视-01
            :ARG0 s6nf
            :ARG1 (s6tjj / 条件
                :possessor (s6nm / 男方))
            :aspect process)
        :aspect habitual)
    :op3 (s6cc / 出现-01
        :ARG0 (s6dq / 地区
            :quant (s6dbf / 大部分)
            :part-of (s6zg / country
                :name (s6zgn / name :op1 "中国")))
        :ARG1 (s6xs / 习俗)
        :mod (s6jun / 均)
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7h / have-cause-91
    :ARG1 (s7kn / 困难-01
        :ARG1 (s7jh / 结婚-01
            :place (s7cc / country
                :name (s7cn / name :op1 "中国"))
            :aspect habitual)
        :mod (s7jz / 极为)
        :aspect state)
    :ARG2 (s7and / and
        :op1 (s7cx / 出现-01
            :ARG0 s7cc
            :ARG1 (s7xz / 现象
                :mod (s7wz / 萎缩-01
                    :ARG0 (s7rk / 人口)
                    :aspect process))
            :aspect performance)
        :op2 (s7bl / 比例
            :possessor (s7nv / person
                :refer-number plural)
            :ARG1-of (s7jy / 均匀-00
                :polarity -
                :aspect state)))
    :mod (s7but / 但)
    :temporal (s7nian / 近年)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8cc / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8zx / 这些))
        :ARG1 (s8fy / 费用
            :mod (s8cai / 彩礼))
        :ARG2 (s8bs / 飙升-01
            :ARG0 s8fy
            :aspect performance)
        :aspect performance)
    :op2 (s8dc / 达到-01
        :ARG0 (s8pj / 彩礼
            :mod (s8pjv / 平均)
            :possessor (s8dq / 地区
                :quant (s8bf / 部分)))
        :ARG1 (s8mq / monetary-quantity
            :quant 14
            :unit (s8wy / 万元)
            :mod (s8jr / 惊人))
        :aspect performance)
    :op3 (s8cx / 出现-01
        :ARG1 (s8hc / have-condition-91
            :ARG1 (s8jb / 拒绝-01
                :ARG1 (s8jh / 结婚-01
                    :ARG0 (s8sf / person
                        :refer-number plural
                        :mod (s8nv / 男女)
                        :mod (s8sh2 / 双方))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s8yq / 要求-02
                :ARG0 (s8js / 家属
                    :mod (s8nf / 女方))
                :ARG1 (s8nm / 男方)
                :ARG2 (s8gy / 给予-01
                    :ARG0 s8nm
                    :ARG1 (s8qj / 钱
                        :mod (s8cai2 / 彩礼)
                        :quant 50
                        :unit (s8wy2 / 万元)
                        :mod (s8zs / 至少))
                    :aspect performance)
                :aspect performance)
            :aspect state)
        :mod (s8sz / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9sh / 视-02
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "政府")
            :possessor (s9c / country
                :name (s9cn / name :op1 "中国")))
        :ARG1 (s9cai / 彩礼)
        :ARG2 (s9lm / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG1 (s9zl / 治理-01
            :ARG0 s9g
            :ARG1 s9cai
            :mod (s9zb / 逐步)
            :aspect process)
        :temporal (s9h / 后
            :op1 (s9jr / 进入-01
                :ARG1 (s9d1 / date-entity
                    :year 2000)
                :aspect performance))
        :mod (s9bi / 便)
        :aspect performance)
    :op3 (s9p / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9z / 中央)
            :mod (s9y / 一号)
            :ARG0-of (s9t / 提及-01
                :ARG1 (s9zh / 整治-01
                    :ARG1 (s9q / 问题
                        :mod (s9nc / 农村)
                        :topic (s9b / 彩礼
                            :mod (s9tj / 天价)))
                    :aspect process)
                :aspect performance))
        :temporal (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :topic (s10yi / 意见
        :ARG0 (s10gv / government-organization
            :name (s10gn / name :op1 "中共" :op2 "中央" :op3 "国务院"))
        :topic (s10zq / 做好-01
            :ARG1 (s10wk / 工作
                :mod (s10zd / 重点)
                :mod (s10ch / 乡村)
                :mod (s10zv / 振兴))
            :aspect performance))
    :op1 (s10jq / 健全-01
        :ARG0 (s10zz / 党组织)
        :ARG1 (s10tx / 体系
            :mod (s10xc / 乡村)
            :mod (s10zl / 治理)
            :ARG1-of (s10ld / 领导-01
                :ARG0 s10zz
                :aspect state))
        :aspect performance)
    :op2 (s10jj / 加强-01
        :ARG1 (s10ls / 建设-01
            :ARG1 (s10wm / 文明
                :mod (s10jl / 精神)
                :mod (s10nc / 农村))
            :aspect process)
        :aspect process)
    :op3 (s10dh / 带头-01
        :ARG0 (s10dg / and
            :op1 (s10dy / 党员)
            :op2 (s10gb / 干部))
        :ARG1 (s10sf / 示范-01
            :ARG0 s10dg
            :aspect habitual)
        :aspect performance)
    :op4 (s10kz / 开展-01
        :ARG1 (s10zh / 治理-01
            :ARG1 (s10wt / 问题
                :mod (s10ct / 突出)
                :topic (s10gj / 彩礼
                    :mod (s10gj2 / 高价)))
            :mod (s10zx / 专项)
            :aspect process)
        :mod (s10jz / 扎实)
        :aspect process)
    :op5 (s10tj / 推进-01
        :ARG1 (s10sx / 改革-01
            :ARG1 (s10sh / 习俗
                :mod (s10nc2 / 农村)
                :mod (s10sw / 丧葬))
            :aspect process)
        :aspect process))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11p / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11d / 地方))
        :ARG1 (s11w / 文件)
        :mod (s11ye / 也)
        :temporal (s11c / 此前)
        :aspect performance)
    :op2 (s11j / 举行-01
        :ARG0 s11g
        :ARG1 (s11hd / 活动
            :mod (s11xg / 相关))
        :aspect performance)
    :op3 (s11f / 禁止-01
        :ARG0 s11g
        :ARG1 (s11sq / 收取-01
            :ARG0 (s11nf / 女方)
            :ARG1 (s11cai / 彩礼
                :mod (s11tj / 天价))
            :aspect process)
        :aspect state)
    :op4 (s11jb / 举办-01
        :ARG0 s11g
        :ARG1 (s11hl / 婚礼
            :mod (s11jt / 集体))
        :place (s11ty / 体育馆)
        :aspect performance)
    :op5 (s11yq / 要求-02
        :ARG0 s11g
        :ARG1 s11nf
        :ARG2 (s11qm / 签署-01
            :ARG0 s11nf
            :ARG1 (s11cn / 承诺书
                :mod (s11gk / 公开))
            :aspect performance)
        :purpose (s11zy / 抵制-01
            :ARG0 s11nf
            :ARG1 s11cai
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12df / 得到-01
        :ARG1 (s12jd / 肯定-01
            :ARG1 (s12ju / 举措
                :mod (s12zh / 这一)))
        :polarity -
        :aspect performance)
    :ARG2 (s12an / and
        :op1 (s12hs / 回复-03
            :ARG0 (s12wm / 网民
                :mod (s12dbf / 大部分))
            :ARG1 (s12lw / 留言
                :mod (s12xg / 相关))
            :place (s12xf / 下方)
            :aspect performance)
        :op2 (s12rw / 认为-01
            :ARG0 s12wm
            :ARG1 (s12ac / and
                :op1 (s12id / identity-91
                    :ARG1 s12ju
                    :ARG2 (s12bm / 本末倒置-00
                        :aspect state)
                    :aspect state)
                :op2 (s12gl / 管理-01
                    :ARG1 (s12si / 思想
                        :mod (s12zn / 重男轻女-00)
                        :ARG1-of (s12cz / 存在-01
                            :ARG0 (s12zz / 民众)
                            :aspect state))
                    :mod (s12xian / 先)
                    :aspect process))
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1p)
        (s1p :overlap s1q)
        (s1p :overlap s1t2)
        (s1p :after s1zh)
        (document-creation-time :before s2p)
        (s2c :after s2p)
        (s2p :overlap s2f)
        (s2p :overlap s2yq)
        (s2yq :overlap s2bs)
        (s2f :overlap s2sq)
        (document-creation-time :overlap s3d)
        (s3d :overlap s3l)
        (document-creation-time :overlap s4ex)
        (s4ex :overlap s4gy)
        (s4ex :overlap s4cw)
        (s4gy :overlap s4jh)
        (s4gy :overlap s4jhh)
        (document-creation-time :overlap s5h)
        (s5h :before s5jh)
        (s5h :overlap s5gm)
        (document-creation-time :overlap s6yy)
        (s6yy :overlap s6jd)
        (s6yy :overlap s6cc)
        (s6jd :overlap s6sh)
        (s6jd :after s6jh)
        (document-creation-time :overlap s7h)
        (s7nian :overlap s7h)
        (s7h :overlap s7kn)
        (s7h :overlap s7cx)
        (s7h :overlap s7wz)
        (s7h :overlap s7jh)
        (s7h :overlap s7jy)
        (document-creation-time :before s8cc)
        (s8cc :overlap s8bs)
        (s8cc :overlap s8dc)
        (s8cc :overlap s8cx)
        (s8cx :overlap s8hc)
        (s8hc :overlap s8jb)
        (s8hc :overlap s8yq)
        (s8yq :overlap s8gy)
        (s8jb :overlap s8jh)
        (document-creation-time :before s9d2)
        (s9d2 :overlap s9p)
        (s9p :overlap s9t)
        (s9p :after s9zh)
        (s9p :before s9k)
        (s9p :overlap s9sh)
        (s9k :overlap s9zl)
        (s9k :overlap s9jr)
        (s9d1 :after s9k)
        (document-creation-time :overlap s10jq)
        (s10jq :overlap s10jj)
        (s10jq :overlap s10dh)
        (s10jq :overlap s10kz)
        (s10jq :overlap s10tj)
        (s10jq :overlap s10zq)
        (s10jq :overlap s10ld)
        (s10jq :overlap s10sf)
        (s10kz :overlap s10zh)
        (s10jj :overlap s10ls)
        (s10tj :overlap s10sx)
        (document-creation-time :before s11p)
        (s11c :after s11p)
        (s11p :overlap s11j)
        (s11p :overlap s11f)
        (s11p :overlap s11jb)
        (s11p :overlap s11yq)
        (s11f :overlap s11sq)
        (s11yq :overlap s11qm)
        (s11yq :overlap s11zy)
        (document-creation-time :before s12df)
        (s12df :overlap s12hs)
        (s12df :overlap s12rw)
        (s12df :overlap s12jd)
        (s12df :overlap s12bm)
        (s12rw :overlap s12id)
        (s12rw :overlap s12gl))
    :modal ((root :modal author)
        (author :full-affirmative s1p)
        (author :full-affirmative s1q)
        (author :full-affirmative s1t2)
        (author :full-affirmative s1zh)
        (author :full-affirmative s2p)
        (author :full-affirmative s2f)
        (author :full-negative s2sq)
        (author :full-affirmative s2yq)
        (author :full-affirmative s2bs)
        (author :full-affirmative s3d)
        (author :full-affirmative s3l)
        (author :full-affirmative s4ex)
        (author :full-affirmative s4gy)
        (author :full-affirmative s4cw)
        (author :full-affirmative s4jh)
        (author :full-affirmative s4jhh)
        (author :full-affirmative s5h)
        (author :full-affirmative s5jh)
        (author :full-affirmative s5gm)
        (author :full-negative s6yy)
        (author :full-affirmative s6jd)
        (author :full-affirmative s6sh)
        (author :full-affirmative s6jh)
        (author :full-affirmative s6cc)
        (author :full-affirmative s7h)
        (author :full-affirmative s7kn)
        (author :full-affirmative s7jh)
        (author :full-affirmative s7cx)
        (author :full-affirmative s7wz)
        (author :full-negative s7jy)
        (author :full-affirmative s8cc)
        (author :full-affirmative s8bs)
        (author :full-affirmative s8dc)
        (author :full-affirmative s8cx)
        (author :full-affirmative s8hc)
        (author :full-affirmative s8jb)
        (author :full-affirmative s8jh)
        (author :full-affirmative s8yq)
        (author :full-affirmative s8gy)
        (author :full-affirmative s9sh)
        (author :full-affirmative s9k)
        (author :full-affirmative s9zl)
        (author :full-affirmative s9jr)
        (author :full-affirmative s9p)
        (author :full-affirmative s9t)
        (author :full-affirmative s9zh)
        (author :full-affirmative s10zq)
        (author :full-affirmative s10jq)
        (author :full-affirmative s10ld)
        (author :full-affirmative s10jj)
        (author :full-affirmative s10ls)
        (author :full-affirmative s10dh)
        (author :full-affirmative s10sf)
        (author :full-affirmative s10kz)
        (author :full-affirmative s10zh)
        (author :full-affirmative s10tj)
        (author :full-affirmative s10sx)
        (author :full-affirmative s11p)
        (author :full-affirmative s11j)
        (author :full-affirmative s11f)
        (author :full-negative s11sq)
        (author :full-affirmative s11jb)
        (author :full-affirmative s11yq)
        (author :full-affirmative s11qm)
        (author :full-affirmative s11zy)
        (author :full-negative s12df)
        (author :full-negative s12jd)
        (author :full-affirmative s12hs)
        (author :full-affirmative s12rw)
        (author :full-affirmative s12id)
        (author :full-affirmative s12gl)
        (author :full-affirmative s12bm))
    :coref ((s1p :same-event s9p)
        (s1t2 :same-event s9t)
        (s1zh :same-event s9zh)
        (s1g :same-entity s9g)
        (s1c :same-entity s3c)
        (s3c :same-entity s4c)
        (s4c :same-entity s6zg)
        (s6zg :same-entity s7cc)
        (s7cc :same-entity s9c)
        (s1b :same-entity s2cai)
        (s2cai :same-entity s3cai)
        (s3cai :same-entity s4cai4)
        (s4cai4 :same-entity s5cai)
        (s5cai :same-entity s6cai)
        (s6cai :same-entity s9b)
        (s9b :same-entity s11cai)
        (s2xx :same-entity s4xs)
        (s4xs :same-entity s6xs)
        (s4nv :same-entity s7nv)
        (s6nf :same-entity s8nf)
        (s8nf :same-entity s11nf)
        (s6nm :same-entity s8nm)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / 政府 :possessor (s1c / country :name (s1cn / name :op1 "中国")))
    :ARG1 (s1w / 文件 :mod (s1z / 中央) :mod (s1h / 一号) :mod (s1d2 / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务 :mod (s1v / 乡村) :mod (s1vz / 振兴))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :ARG1 (s1x / 整治-01
                :ARG1 (s1p / 问题 :mod (s1o / 农村) :topic (s1cl / 彩礼 :mod (s1tj / 天价)))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2g / 政府 :mod (s2d / 地方) :mod (s2b / 部分) :quant (s2y / 有))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2k / 收取-01 :ARG1 (s2t / 彩礼 :mod (s2tj / 天价)) :aspect activity)
            :aspect state)
        :ARG0-of (s2q / 要求-01
            :ARG1 (s2r / 摒弃-01
                :ARG1 (s2xi / 习俗 :mod (s2zh / 这种) :mod (s2lh / 落后))
                :aspect process)
            :aspect performance))
    :mod (s2a / 也)
    :temporal (s2c / 此前)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3r / 记者 :possessor (s3w / organization :name (s3wn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3y / person :refer-person 2nd :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG0 s3y
        :ARG1 (s3q / 情况 :mod (s3s / 实际) :topic (s3p / 彩礼 :possessor (s3c / country :name (s3cn / name :op1 "中国"))))
        :aspect process)
    :topic (s3z / 专题 :mod (s3yy / 本期) :mod (s3x / 新闻))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4e / exist-91
    :ARG1 (s4m / 民间 :mod (s4c / country :name (s4cn / name :op1 "中国")))
    :ARG2 (s4x / 习俗 :quant 1 :unit (s4u / 种)
        :topic (s4g / 给予-01
            :ARG0 (s4n / 新郎)
            :ARG1 (s4or / or :op1 (s4fc / 财产 :mod (s4bf / 一部分)) :op2 (s4sh / 首饰))
            :ARG2 (s4xn / 新娘)
            :temporal (s4t / 时 :op1 (s4jm / 结婚-01 :ARG0 (s4ny / person :refer-number plural) :aspect performance))
            :purpose (s4zw / 作为-02 :ARG1 s4or :ARG2 (s4pl / 聘礼 :mod (s4jj / 结婚-01 :aspect performance)) :aspect state)
            :aspect performance)
        :ARG1-of (s4cw / 称为-01 :ARG2 (s4cl / 彩礼) :aspect state))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5g / 交还-01
    :ARG1 (s5x / 彩礼)
    :ARG2 (s5f / 夫妻 :quant 2 :unit (s5r / 人))
    :mod (s5tt / 通常)
    :temporal (s5h / 后 :op1 (s5j / 婚))
    :purpose (s5y / 用于-01
        :ARG1 s5x
        :ARG2 (s5gm / 购置-01 :ARG0 s5f :ARG1 (s5or / or :op1 (s5jj / 家具) :op2 (s5yp / 用品 :mod (s5sh / 生活))) :aspect performance)
        :aspect state)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :ARG1 (s6x / 彩礼 :possessor (s6d / 地区 :mod (s6bt / 不同)))
        :mod (s6tt / 通常)
        :polarity -
        :aspect state)
    :op2 (s6k / 决定-01
        :ARG0 (s6nu / 女方)
        :ARG1 (s6jj / 金额)
        :manner (s6sh / 视-01 :ARG0 s6nu :ARG1 (s6tj / 条件 :possessor (s6nm / 男方)) :aspect state)
        :temporal (s6q / 前 :op1 (s6j / 结婚-01 :aspect performance))
        :mod (s6ye / 也)
        :aspect performance)
    :op3 (s6c / 出现-01
        :ARG1 (s6z / 习俗 :mod (s6zh / 这种))
        :place (s6dd / 地区 :mod (s6dz / 大部分) :part-of (s6ch / country :name (s6chn / name :op1 "中国")))
        :mod (s6jun / 均)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7e / and
        :op1 (s7f / 出现-01
            :ARG0 (s7cc / country :name (s7cn / name :op1 "中国"))
            :ARG1 (s7g / 现象 :mod (s7h / 萎缩-01 :ARG0 (s7i / 人口)))
            :temporal (s7tt / 近年)
            :aspect performance)
        :op2 (s7m / 均匀-00 :ARG1 (s7n / 比例 :mod (s7nn / 男女)) :polarity - :aspect state))
    :ARG2 (s7c / have-cause-91
        :ARG1 (s7q / 困难-01 :ARG1 (s7j / 结婚-01 :place s7cc :aspect performance) :mod (s7k / 极为) :aspect state)
        :ARG2 s7e
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 促使-01
        :ARG0 (s8q / 情况 :mod (s8zx / 这些))
        :ARG1 (s8fe / 费用 :mod (s8cl / 彩礼))
        :ARG2 (s8fy / 飙升-01 :ARG0 s8fe :aspect performance)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8pa / 彩礼 :mod (s8pj / 平均) :possessor (s8df / 地区 :mod (s8bf / 部分)))
        :ARG1 (s8mq / monetary-quantity :quant 14 :unit (s8wy / 万元) :mod (s8jr / 惊人))
        :aspect performance)
    :op3 (s8cx / 出现-01
        :mod (s8sz / 甚至)
        :ARG1 (s8ci / 情况
            :topic (s8ad / and
                :op1 (s8yq / 要求-02
                    :ARG0 (s8jt / 家属 :possessor (s8nwf / 女方))
                    :ARG1 (s8mn / 男方)
                    :ARG2 (s8gy / 给予-01
                        :ARG0 s8mn
                        :ARG1 (s8qq / 钱 :mod (s8zs / 至少) :quant 50 :unit (s8wy2 / 万元) :mod (s8cl2 / 彩礼))
                        :aspect performance)
                    :aspect process)
                :op2 (s8jj / 拒绝-01
                    :ARG0 s8jt
                    :ARG1 (s8jh / 结婚-01 :ARG0 (s8sy / person :refer-number plural) :aspect performance)
                    :mod (s8ff / 否则)
                    :aspect performance)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府 :possessor (s9c / country :name (s9cn / name :op1 "中国")))
        :ARG1 (s9cl / 彩礼)
        :ARG2 (s9lx / 陋习)
        :aspect state)
    :op2 (s9kq / 开始-01
        :ARG0 s9g
        :ARG1 (s9zh / 治理-02 :ARG0 s9g :mod (s9zb / 逐步) :aspect activity)
        :temporal (s9h / 后 :op1 (s9jj / 进入-01 :ARG1 (s9dy / date-entity :year 2000)) :mod (s9bi / 便))
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件 :mod (s9zc / 中央) :mod (s9yi / 一号) :mod (s9dy2 / date-entity :year 2023)
            :ARG0-of (s9t / 提及-01
                :ARG1 (s9x / 整治-01
                    :ARG1 (s9p / 问题 :mod (s9o / 农村) :topic s9cl)
                    :aspect process)
                :mod (s9qz / 就)
                :mod (s9qi / 其中)
                :aspect performance))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10p / publication-91
    :ARG0 (s10g / government-organization :name (s10gn / name :op1 "中共" :op2 "中央" :op3 "国务院"))
    :ARG1 (s10y / 意见
        :topic (s10z / 做好-01
            :ARG1 (s10w / 工作 :mod (s10x / 重点)
                :topic (s10v / 推进-01 :ARG1 (s10vv / 振兴 :mod (s10vx / 乡村)) :mod (s10xx / 全面) :aspect process))
            :aspect performance))
    :ARG3 (s10an / and
        :op1 (s10j / 加强-01 :ARG1 (s10k / 建设-01 :ARG1 (s10l / 文明 :mod (s10m / 精神) :mod (s10o2 / 农村))) :aspect process)
        :op2 (s10dd / 开展-02
            :ARG1 (s10zl / 治理-01
                :ARG1 (s10pb / 问题 :mod (s10tp / 突出) :mod (s10zk / 重点) :mod (s10lf / 领域) :mod (s10zk2 / 专项)
                    :topic (s10and / and :op1 (s10cl / 彩礼 :mod (s10gj / 高价)) :op2 (s10dd2 / 大操大办)))
                :aspect process)
            :aspect performance)
        :op3 (s10q / 推进-01 :ARG1 (s10r / 改革-01 :ARG1 (s10sx / 习俗 :mod (s10dz / 丧葬) :mod (s10nc / 农村))) :aspect process))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府 :mod (s11d / 地方))
        :ARG1 (s11w / 文件
            :ARG0-of (s11j / 禁止-01
                :ARG1 (s11k / 收取-01 :ARG0 (s11nu / 女方) :ARG1 (s11tq / 彩礼 :mod (s11ti / 天价)) :aspect activity)
                :aspect state))
        :temporal (s11c / 此前)
        :mod (s11y / 也)
        :aspect performance)
    :op2 (s11ju / 举行-01 :ARG0 s11g :ARG1 (s11ac / 活动 :mod (s11ar / 相关)) :aspect performance)
    :op3 (s11ww / 举办-01 :ARG0 s11g :ARG1 (s11wed / 婚礼 :mod (s11jt / 集体)) :place (s11gym / 体育馆) :aspect performance)
    :op4 (s11qq / 要求-02
        :ARG0 s11g
        :ARG1 s11nu
        :ARG2 (s11sign / 签署-01 :ARG0 s11nu :ARG1 (s11ap / 承诺书 :mod (s11go / 公开)) :aspect performance)
        :purpose (s11zd / 抵制-01 :ARG1 s11tq :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG2 (s12g / 得到-01
        :ARG0 (s12j / 举措 :mod (s12zh / 这) :quant 1)
        :ARG1 (s12k / 肯定)
        :mod (s12bg / 并)
        :polarity -
        :aspect state)
    :ARG1 (s12an / and
        :op1 (s12r / 回复-03
            :ARG0 (s12n / 网民 :quant (s12dp / 大部分))
            :ARG1 (s12m / 留言 :mod (s12xg / 相关))
            :place (s12xf / 下方)
            :aspect performance)
        :op2 (s12ren / 认为-01
            :ARG0 s12n
            :ARG1 (s12aa / and
                :op1 (s12id / identity-91 :ARG1 s12j :ARG2 (s12bm / 本末倒置-00))
                :op2 (s12gl / 管理-01
                    :ARG1 (s12ss / 思想 :mod (s12zn / 重男轻女) :ARG1-of (s12cz / 存在-01 :place (s12mz / 民众) :aspect state))
                    :mod (s12xian / 先)
                    :aspect process))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1f)
        (s1d :overlap s1d2)
        (s1f :overlap s1q)
        (s1f :overlap s1t)
        (s1t :after s1x)
        (document-creation-time :before s2f)
        (s2f :before s2c)
        (s2f :overlap s2j)
        (s2j :overlap s2k)
        (s2f :overlap s2q)
        (s2q :overlap s2r)
        (document-creation-time :overlap s3d)
        (s3d :overlap s3l)
        (document-creation-time :overlap s4e)
        (s4e :overlap s4g)
        (s4g :overlap s4t)
        (s4e :overlap s4cw)
        (s4e :overlap s4zw)
        (s4e :overlap s4jm)
        (s4e :overlap s4jj)
        (document-creation-time :overlap s5g)
        (s5g :overlap s5h)
        (s5g :overlap s5y)
        (s5y :overlap s5gm)
        (document-creation-time :overlap s6y)
        (s6y :overlap s6k)
        (s6k :after s6j)
        (s6k :overlap s6q)
        (s6k :overlap s6sh)
        (s6y :overlap s6c)
        (document-creation-time :overlap s7q)
        (s7q :overlap s7tt)
        (s7q :overlap s7f)
        (s7q :overlap s7h)
        (s7q :overlap s7j)
        (s7q :overlap s7m)
        (document-creation-time :before s8p)
        (s8p :overlap s8fy)
        (s8p :overlap s8d)
        (s8p :overlap s8cx)
        (s8cx :overlap s8yq)
        (s8yq :overlap s8gy)
        (s8cx :overlap s8jj)
        (s8cx :overlap s8jh)
        (document-creation-time :before s9d)
        (s9d :overlap s9f)
        (s9d :overlap s9dy2)
        (s9f :overlap s9v)
        (s9f :before s9kq)
        (s9f :overlap s9t)
        (s9t :after s9x)
        (s9kq :overlap s9h)
        (s9kq :overlap s9zh)
        (document-creation-time :before s9dy)
        (s9dy :after s9kq)
        (document-creation-time :before s10p)
        (s10p :overlap s10z)
        (s10p :overlap s10v)
        (s10p :overlap s10j)
        (s10j :overlap s10k)
        (s10p :overlap s10dd)
        (s10dd :overlap s10zl)
        (s10p :overlap s10q)
        (s10q :overlap s10r)
        (document-creation-time :before s11f)
        (s11f :overlap s11c)
        (s11f :overlap s11j)
        (s11j :overlap s11k)
        (s11f :overlap s11ju)
        (s11f :overlap s11ww)
        (s11f :overlap s11qq)
        (s11qq :overlap s11sign)
        (s11qq :overlap s11zd)
        (document-creation-time :before s12g)
        (s12g :overlap s12r)
        (s12g :overlap s12ren)
        (s12ren :overlap s12gl))
    :modal ((root :modal author)
        (author :full-affirmative s1f)
        (author :full-affirmative s1q)
        (author :full-affirmative s1t)
        (author :full-affirmative s1x)
        (author :full-affirmative s2f)
        (author :full-affirmative s2j)
        (author :full-affirmative s2k)
        (author :full-affirmative s2q)
        (author :full-affirmative s2r)
        (author :full-affirmative s3d)
        (author :full-affirmative s3l)
        (author :full-affirmative s4e)
        (author :full-affirmative s4g)
        (author :full-affirmative s4jm)
        (author :full-affirmative s4jj)
        (author :full-affirmative s4zw)
        (author :full-affirmative s4cw)
        (author :full-affirmative s5g)
        (author :full-affirmative s5y)
        (author :full-affirmative s5gm)
        (author :full-negative s6y)
        (author :full-affirmative s6k)
        (author :full-affirmative s6j)
        (author :full-affirmative s6sh)
        (author :full-affirmative s6c)
        (author :full-affirmative s7f)
        (author :full-affirmative s7h)
        (author :full-affirmative s7j)
        (author :full-affirmative s7q)
        (author :full-negative s7m)
        (author :full-affirmative s8p)
        (author :full-affirmative s8fy)
        (author :full-affirmative s8d)
        (author :full-affirmative s8cx)
        (author :full-affirmative s8yq)
        (author :full-affirmative s8gy)
        (author :full-affirmative s8jh)
        (author :full-affirmative s8jj)
        (author :full-affirmative s9v)
        (author :full-affirmative s9kq)
        (author :full-affirmative s9zh)
        (author :full-affirmative s9jj)
        (author :full-affirmative s9f)
        (author :full-affirmative s9t)
        (author :full-affirmative s9x)
        (author :full-affirmative s10p)
        (author :full-affirmative s10z)
        (author :full-affirmative s10v)
        (author :full-affirmative s10j)
        (author :full-affirmative s10k)
        (author :full-affirmative s10dd)
        (author :full-affirmative s10zl)
        (author :full-affirmative s10q)
        (author :full-affirmative s10r)
        (author :full-affirmative s11f)
        (author :full-affirmative s11j)
        (author :full-affirmative s11k)
        (author :full-affirmative s11ju)
        (author :full-affirmative s11ww)
        (author :full-affirmative s11qq)
        (author :full-affirmative s11sign)
        (author :full-affirmative s11zd)
        (author :full-negative s12g)
        (author :full-affirmative s12r)
        (author :full-affirmative s12ren)
        (author :full-affirmative s12gl))
    :coref ((s1c :same-entity s3c)
        (s3c :same-entity s4c)
        (s4c :same-entity s6ch)
        (s6ch :same-entity s7cc)
        (s7cc :same-entity s9c)
        (s1g :same-entity s9g)
        (s1w :same-entity s9w)
        (s1p :same-entity s9p)
        (s1cl :same-entity s2t)
        (s2t :same-entity s3p)
        (s3p :same-entity s4cl)
        (s4cl :same-entity s5x)
        (s5x :same-entity s6x)
        (s6x :same-entity s8pa)
        (s8pa :same-entity s9cl)
        (s9cl :same-entity s10cl)
        (s10cl :same-entity s11tq)
        (s4x :same-entity s6z)
        (s6nm :same-entity s8mn)
        (s6nu :same-entity s8nwf)
        (s8nwf :same-entity s11nu))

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
  the gold has, you do not: country :possessor government-organization; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity; date-entity; date-entity :year 2023; 发布-01 :purpose 强调-01; 任务 :mod 振兴-01 ... (4 more)
  you have, the gold does not: government-organization :possessor country; 强调-01 :ARG0 文件; 任务 :mod 乡村; 任务 :mod 振兴; 振兴; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼; 整治-01 :aspect process; 提及-01 :aspect performance; 发布-01 :temporal date-entity
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 要求-01 :place s2d; s2d; and :temporal 此前
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :mod 部分; 政府 :quant 有; 有; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :ARG0 政府; 收取-01 :aspect activity; 要求-01 :ARG0 政府
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您" ... (6 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod organization; organization; organization :name name; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :possessor country; 带-03 :topic 专题; 专题 :mod 本期; 带-03 :aspect performance
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and ... (8 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; country :part 民间; exist-91 :ARG2 习俗; exist-91 :aspect state; 给予-01 :ARG1 or; or; or :op1 财产; 财产 :quant 部分; 部分; 部分 :op1 1; or :op2 首饰; 给予-01 :ARG2 新娘 ... (10 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 交还-01 :purpose 用于-01; 用于-01; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and ... (3 more)
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :mod 通常; 通常; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 交还-01 :purpose 购置-01; 购置-01 :ARG0 夫妻; 购置-01 :ARG1 or ... (4 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01 ... (5 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 彩礼 :possessor 地区; 地区 :mod 不同-01; 不同-01; 一样-01 :mod 通常; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 条件 :possessor 男方; 视-01 :aspect process ... (7 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; and :op2 均匀-01; 均匀-01; 均匀-01 :ARG1 比例; 比例 :mod 男女 ... (15 more)
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect habitual; 困难-01 :mod 极为; 极为; 困难-01 :aspect state; have-cause-91 :ARG2 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口 ... (13 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 达到-01 :theme 彩礼; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01; 给予-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :quant 50; monetary-quantity :unit 万元 ... (12 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 地区 :quant 部分; 出现-01 :ARG1 have-condition-91; have-condition-91; have-condition-91 :ARG1 拒绝-01; 拒绝-01 :ARG1 结婚-01; 结婚-01 :ARG0 person; person; person :refer-number plural; person :mod 男女 ... (21 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization :mod country; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :manner 逐步; 治理-02 :aspect activity ... (14 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 government-organization; government-organization :possessor country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG1 治理-01; 治理-01; 治理-01 :ARG0 government-organization; 治理-01 :ARG1 彩礼; 治理-01 :mod 逐步 ... (22 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; and :op3 and; and :op1 带头-01; and; 带头-01 :ARG1 示范; 示范; 带头-01 :aspect process; and :op2 开展-01; 开展-01 :ARG0 s10a3 ... (38 more)
  you have, the gold does not: and :topic 意见; 意见 :ARG0 government-organization; 意见 :topic 做好-01; 工作 :mod 乡村; 工作 :mod 振兴; 做好-01 :aspect performance; 健全-01 :ARG0 党组织; 体系 :mod 乡村; 领导-01 :ARG1 体系; 健全-01 :aspect performance; 建设-01 :ARG1 文明; 文明 :mod 农村; 建设-01 :aspect process; and :op3 带头-01 ... (11 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person; person ... (8 more)
  you have, the gold does not: 发布-01 :mod 也; 也; 发布-01 :temporal 此前; 收取-01 :ARG0 女方; 收取-01 :aspect process; and :op4 举办-01; 举办-01 :ARG0 政府; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方; 签署-01 :aspect performance ... (4 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: 得到-01 :ARG0 举措; 举措 :mod 这; 这; 举措 :quant 1; 得到-01 :ARG1 肯定; 肯定; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 网民 :quant 大部分; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这 ... (16 more)
  you have, the gold does not: 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :ARG1 举措; 举措 :mod 这一; 这一; and :op1 回复-03; 回复-03; 回复-03 :ARG0 网民; 网民 :mod 大部分; 回复-03 :ARG1 留言; 回复-03 :place 下方; 回复-03 :aspect performance; and :op2 认为-01; 认为-01 ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 收取-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)); (前(s6) :contained 决定-01(s6)) ... (57 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (此前(s2) :after 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (author :full-negative 收取-01(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (country(s1) :same-entity country(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (exist-91(s4) :overlap 给予-01(s4)); (exist-91(s4) :overlap 称为-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 结婚-01(s4)); (country(s3) :same-entity country(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (document-creation-time :overlap 交还-01(s5)); (交还-01(s5) :before 结婚-01(s5)); (交还-01(s5) :overlap 购置-01(s5)); (author :full-affirmative 结婚-01(s5)) ... (86 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity ... (6 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :possessor country; 强调-01 :ARG0 文件; 任务 :mod 乡村; 任务 :mod 振兴; 振兴; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼; 整治-01 :aspect process; 提及-01 :aspect performance; 发布-01 :temporal date-entity
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; and :op3 要求-01 ... (4 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :mod 部分; 政府 :quant 有; 有; 禁止-01 :ARG0 文件; 收取-01 :aspect activity; 要求-01 :ARG0 文件; 摒弃-01 :aspect process; 发布-01 :mod 也; 也; 发布-01 :temporal 此前
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您" ... (6 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :possessor organization; organization; organization :name name; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :possessor country; 带-03 :topic 专题; 专题 :mod 本期 ... (1 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; name; and :op2 给予-01; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and ... (10 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 民间; exist-91 :ARG2 习俗; 习俗 :topic 给予-01; 给予-01 :ARG1 or; or; or :op1 财产; 财产 :mod 一部分; or :op2 首饰; 给予-01 :ARG2 新娘; 结婚-01 :ARG0 person; person; person :refer-number plural; 结婚-01 :aspect performance ... (12 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品 ... (1 more)
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :mod 通常; 通常; 交还-01 :temporal 后; 后; 后 :op1 婚; 婚; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG0 夫妻; 购置-01 :ARG1 or ... (5 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 彩礼 :place 地区; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01; 地区 :mod country; country :mod 大部分; 出现-01 :aspect habitual
  you have, the gold does not: and; and :op1 一样-01; 彩礼 :possessor 地区; 一样-01 :mod 通常; 一样-01 :polarity -; 一样-01 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 视-01 :aspect state; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; and :op3 出现-01; 地区 :mod 大部分 ... (4 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; and :op2 均匀-01; 均匀-01; 均匀-01 :ARG1 比例; 均匀-01 :aspect state ... (13 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口; 出现-01 :temporal 近年; and :op2 均匀-00; 均匀-00; 均匀-00 :ARG1 比例; 均匀-00 :polarity -; 均匀-00 :aspect state; but-91 :ARG2 have-cause-91; have-cause-91 ... (10 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 达到-01 :theme 彩礼; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01; 给予-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :quant 50; monetary-quantity :unit 万元 ... (12 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 出现-01 :mod 甚至; 甚至; 出现-01 :ARG1 情况; 情况 :topic and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 家属; 家属 :possessor 女方 ... (21 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后 ... (18 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :possessor country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG0 政府; 开始-01 :ARG1 治理-02; 治理-02 :ARG0 政府; 治理-02 :mod 逐步 ... (26 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and :op1 健全-01; 健全-01; 健全-01 :ARG1 体系; 体系; 体系 :mod 领导-01; 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process ... (51 more)
  you have, the gold does not: publication-91; publication-91 :ARG0 government-organization; publication-91 :ARG1 意见; 意见 :topic 做好-01; 工作 :topic 推进-01; 做好-01 :aspect performance; publication-91 :ARG3 and; and :op1 加强-01; 建设-01 :ARG1 文明; 文明 :mod 农村; and :op2 开展-02; 开展-02; 开展-02 :ARG1 治理-01; 问题 :mod 重点 ... (8 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; and :op3 禁止-01; 禁止-01 :ARG0 政府; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01 ... (9 more)
  you have, the gold does not: 禁止-01 :ARG0 文件; 收取-01 :ARG0 女方; 收取-01 :aspect activity; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; and :op3 举办-01; 举办-01 :ARG0 政府; and :op4 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方 ... (3 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01 :aspect performance; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置; 本末倒置 :aspect performance ... (12 more)
  you have, the gold does not: but-91 :ARG2 得到-01; 得到-01 :mod 并; 并; 得到-01 :aspect state; but-91 :ARG1 and; and :op1 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :ARG1 留言; 回复-03 :place 下方; 回复-03 :aspect performance; and :op2 认为-01; 认为-01; 认为-01 :ARG0 网民 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)); (前(s6) :contained 决定-01(s6)) ... (63 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (date-entity(s1) :overlap date-entity(s1)); (发布-01(s1) :overlap 强调-01(s1)); (提及-01(s1) :after 整治-01(s1)); (发布-01(s2) :before 此前(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (country(s1) :same-entity country(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (exist-91(s4) :overlap 给予-01(s4)); (给予-01(s4) :overlap 时(s4)); (exist-91(s4) :overlap 称为-01(s4)); (exist-91(s4) :overlap 作为-02(s4)); (exist-91(s4) :overlap 结婚-01(s4)); (exist-91(s4) :overlap 结婚-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (country(s3) :same-entity country(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (document-creation-time :overlap 交还-01(s5)) ... (85 more)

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
(s1r / and
    :op1 (s1kk / 开考-00
        :ARG1 (s1x / event
            :name (s1xn / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "DSE"))
        :temporal (s1d / date-entity :month 4 :day 21)
        :mod (s1j / 今日)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / publication :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1a / and
            :op1 (s1k / 考生
                :ARG0-of (s1c / 参加-01
                    :ARG1 s1x
                    :ord (s1o / ordinal-entity :value 2 :unit (s1ct / 次))
                    :aspect performance))
            :op2 (s1wk / 维基人))
        :aspect performance)
    :op3 (s1zh / 直言-01
        :ARG0 s1k
        :ARG1 (s1b / but-91
            :ARG1 (s1dd / 大-01
                :ARG0 (s1p / 压力 :possessor s1k)
                :mod (s1hn / 很)
                :cause (s1cc / 重考-00
                    :ARG0 s1k
                    :ARG1 s1x
                    :aspect performance)
                :aspect state)
            :ARG2 (s1jj / 坚定-01
                :ARG1 (s1g / 目标
                    :possessor s1k
                    :purpose (s1ru / 考入-01
                        :ARG0 s1k
                        :ARG1 (s1uni / university :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :temporal (s1sz / 随着 :op1 (s1sh / 推移-00 :ARG1 (s1sj / 时间) :aspect state))
                :mod (s1ay / 只会)
                :mod (s1yf / 愈发)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b0 / 表示-01
    :ARG0 (s2a / individual-person :name (s2an / name :op1 "阿耀") :mod (s2hm / 化名))
    :ARG2 (s2w / publication :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2r / and
        :op1 (s2fh / 发挥-01
            :ARG0 (s2ke / 科 :quant 1)
            :mod (s2sc / 失常-00 :aspect state)
            :temporal (s2ny / 去年)
            :place (s2dx / event :name (s2dxn / name :op1 "DSE"))
            :aspect performance)
        :op2 (s2ni / 入读-01
            :ARG0 s2a
            :ARG1 (s2zd / university
                :name (s2zdn / name :op1 "中大")
                :ARG1-of (s2wh / 希望-01 :ARG0 s2a :aspect state))
            :polarity -
            :aspect performance)
        :op3 (s2ru / 入读-01
            :ARG0 s2a
            :ARG1 (s2cd / university :name (s2cdn / name :op1 "城大"))
            :mod (s2nc / 只能)
            :aspect performance)
        :op4 (s2gx / 感兴趣-01
            :ARG0 s2a
            :ARG1 (s2sp / 专业 :quant 1 :unit (s2gu / 个) :place s2cd)
            :polarity -
            :aspect state)
        :op5 (s2gd / 感到-01
            :ARG0 s2a
            :ARG1 (s2tk / 痛苦-01 :ARG0 s2a :mod (s2sh / 十分) :aspect state)
            :aspect state)
        :op6 (s2xd / 下定决心-01
            :ARG0 s2a
            :ARG1 (s2and / and
                :op1 (s2tx / 退学-01 :ARG0 s2a :aspect performance)
                :op2 (s2cn / 重考-00 :ARG0 s2a :ARG1 s2dx :aspect performance))
            :temporal (s2hou / 后
                :op1 (s2rx / 入学-01 :ARG0 s2a :aspect performance)
                :quant (s2yq / temporal-quantity :quant 1 :unit (s2yu / 月)))
            :mod (s2zj / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3r / 直言-01
    :ARG0 (s3a / individual-person :name (s3an / name :op1 "阿耀"))
    :ARG1 (s3c / consecutive
        :op1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / thing)
                :ARG2 (s3dc / 决定 :quant 1 :unit (s3gu / 个) :mod (s3pn / 痛苦))
                :aspect state)
            :ARG2 (s3tk / 痛苦-01
                :ARG0 s3a
                :ARG1 (s3rd / 读-01
                    :ARG0 s3a
                    :ARG1 (s3pr / 专业 :ARG1-of (s3xh / 喜欢-01 :ARG0 s3a :polarity - :aspect state))
                    :place (s3sc / 学校 :ARG1-of (s3xh2 / 喜欢-01 :ARG0 s3a :polarity - :aspect state))
                    :aspect activity)
                :mod (s3gg / 更)
                :aspect state))
        :op2 (s3j / 加入-01
            :ARG0 s3a
            :ARG1 (s3dq / 队伍 :possessor (s3kc / 考生 :mod (s3dx / event :name (s3dxn / name :op1 "DSE"))))
            :mod (s3cz / 重新)
            :temporal (s3d / date-entity :month 10 :mod (s3tq / 退-02 :ARG0 (s3qh / 暑气) :polarity - :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4t1 / 提到-01
        :ARG0 (s4a / individual-person :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4yy / 原因 :ARG1-of (s4ch / 坚持-01 :ARG0 s4a :aspect state))
        :aspect performance)
    :op2 (s4b1 / 表示-01
        :ARG0 s4a
        :ARG1 (s4bu / but-91
            :ARG1 (s4gi / 给-01
                :ARG0 (s4pe / 人
                    :quant (s4mu / 许多)
                    :mod (s4oo / or
                        :op1 (s4ts / 同学 :place (s4cd / university :name (s4cdn / name :op1 "城大")))
                        :op2 (s4tf / 朋友 :place (s4zd / university :name (s4zdn / name :op1 "中大")))))
                :ARG1 (s4and / and
                    :op1 (s4en / 鼓励 :mod (s4md / 莫大))
                    :op2 (s4zc / 支持))
                :ARG2 s4a
                :aspect performance)
            :ARG2 (s4gn / 感到-01
                :ARG0 (s4ls / 老师 :quant (s4ys / 一些) :temporal (s4sd / 时代 :mod (s4xz / 中学)))
                :ARG1 (s4cu / and
                    :op1 (s4cuo1 / 错愕-01 :ARG0 s4ls :aspect state)
                    :op2 (s4bj / 不解-01 :ARG0 s4ls :aspect state))
                :temporal (s4sh / 时
                    :op1 (s4tl / 听闻-01 :ARG0 s4ls :ARG1 (s4cs / 此事) :aspect performance))
                :aspect performance))
        :aspect performance)
    :op3 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4hw / 好玩-01
            :ARG0 (s4yx / 游戏 :mod (s4rs2 / 人生) :mod (s4zh / 这场))
            :condition (s4dq / 有-03 :ARG1 (s4dqn / 大起大落) :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5ri / 染疫-00
        :ARG0 (s5a / individual-person :name (s5an / name :op1 "阿耀"))
        :temporal (s5yd2 / date-entity :year 2022 :mod (s5ny / 年底))
        :condition (s5zd / 震荡-01
            :ARG0 (s5qy / 疫情 :mod (s5dz / disease :name (s5dzn / name :op1 "COVID-19")))
            :mod (s5fw / 反复)
            :aspect performance)
        :aspect performance)
    :op2 (s5dy / 渡过-01
        :ARG0 s5a
        :ARG1 (s5xs / 圣诞)
        :place (s5zj / 中心
            :mod (s5jc / 检疫-01 :aspect performance)
            :place (s5zg / local-region :name (s5zgn / name :op1 "竹篙湾")))
        :aspect performance)
    :op3 (s5cc / 坚持-01
        :ARG0 s5a
        :ARG1 (s5wsh / 温书-01 :ARG0 s5a :aspect activity)
        :condition (s5qk / 情况
            :ARG1-of (s5ex / exist-91
                :ARG2 (s5lhj / 胶囊 :mod (s5lh / 连花清瘟))
                :mod (s5only / 只)
                :aspect state))
        :mod (s5rs / 仍然)
        :aspect performance)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5qian / 前 :op1 (s5yuan / date-entity :month 1 :day 1))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6z / 作为-02
        :ARG0 (s6h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s6bd / 编者 :mod (s6wk / publication :name (s6wkn / name :op1 "维基百科")))
        :aspect state)
    :op2 (s6lx / 落下-03
        :ARG0 s6h
        :ARG1 (s6gz / 工作 :place s6wk :quant (s6yd / 一点))
        :mod (s6ye / 也)
        :polarity -
        :aspect performance)
    :op3 (s6ww / 完成-01
        :ARG0 s6h
        :ARG1 (s6pl / 计划-01
            :ARG1 (s6zt / 专题 :place (s6us / country :name (s6usn / name :op1 "美国")))
            :mod (s6mb / 目标)
            :aspect endeavor)
        :purpose (s6hy / 缓解-01 :ARG1 (s6yl / 压力))
        :mod (s6cg / 成功)
        :temporal (s6tt / 同时)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7ww / 完成-01
        :ARG0 (s7a / individual-person :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7f1 / 分卷
                :quant (s7sy / 所有)
                :mod (s7sx / 数学)
                :mod (s7dx / event :name (s7dxn / name :op1 "DSE"))
                :temporal (s7di1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7sy2 / 所有)
                :mod (s7hx / 化学)
                :mod s7dx
                :temporal (s7di2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 s7y2))
            :op3 (s7f3 / 分卷
                :quant (s7sy3 / 所有)
                :mod (s7yw / 英文)
                :mod s7dx
                :temporal (s7di3 / date-interval
                    :op1 (s7y4 / date-entity :year 2012)
                    :op2 s7y2)))
        :temporal (s7dl / 到了 :op1 (s7dt / date-entity :month 4 :mod (s7c / 初)))
        :mod (s7yi / 已经)
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7a
        :ARG1 (s7sj / 试题 :quant (s7dq / 大量) :mod (s7mn / 模拟))
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / publication :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :polarity -
            :ARG1 (s8ys / 压力)
            :ARG2 (s8hs / 坏事 :quant 1 :unit (s8gu2 / 件))
            :mod (s8yy / 有时)
            :aspect state)
        :ARG2 (s8ce / 推动-01
            :ARG0 s8ys
            :ARG1 (s8r / 人 :quant 1 :unit (s8ge / 个))
            :ARG2 (s8fa / and
                :op1 (s8ff / 发挥-01
                    :ARG0 s8r
                    :ARG1 (s8l / 力 :quant (s8sy4 / 所有) :possessor s8r)
                    :aspect performance)
                :op2 (s8bb / 爆发-01
                    :ARG0 s8r
                    :ARG1 (s8xy / 小宇宙 :possessor s8r)
                    :aspect performance))
            :mod (s8zh / 只)
            :aspect performance))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1kk)
               (s1kk :overlap s1v)
               (s1kk :overlap s1zh)
               (s1v :before s1c)
               (s1kk :overlap s1dd)
               (s1kk :overlap s1cc)
               (s1kk :overlap s1jj)
               (s1kk :overlap s1ru)
               (s1kk :overlap s1sh)
               (document-creation-time :before s2ny)
               (s2ny :overlap s2fh)
               (s2ny :overlap s2sc)
               (s2ny :overlap s2b0)
               (s2ny :overlap s2wh)
               (s2ny :overlap s2ni)
               (s2ny :overlap s2ru)
               (s2ny :overlap s2gx)
               (s2ny :overlap s2gd)
               (s2ny :overlap s2tk)
               (s2ny :overlap s2tx)
               (s2ny :overlap s2cn)
               (s2ny :overlap s2rx)
               (s2ny :overlap s2xd)
               (s2xd :before s2rx)
               (s2xd :after s2tx)
               (s2tx :after s2cn)
               (document-creation-time :before s3d)
               (s3d :overlap s3j)
               (s3j :overlap s3r)
               (s3j :overlap s3i)
               (s3j :overlap s3tk)
               (s3j :overlap s3rd)
               (s3j :overlap s3xh)
               (s3j :overlap s3xh2)
               (s3d :overlap s3tq)
               (document-creation-time :before s4t1)
               (s4t1 :overlap s4ch)
               (s4t1 :overlap s4b1)
               (s4t1 :before s4gi)
               (s4t1 :before s4gn)
               (s4t1 :before s4tl)
               (s4gn :overlap s4cuo1)
               (s4gn :overlap s4bj)
               (s4t1 :overlap s4b2)
               (s4t1 :overlap s4hw)
               (s4t1 :overlap s4dq)
               (document-creation-time :before s5yd2)
               (s5yd2 :overlap s5ri)
               (s5ri :after s5dy)
               (s5ri :overlap s5zd)
               (s5ri :overlap s5jc)
               (s5ri :overlap s5cc)
               (s5ri :overlap s5wsh)
               (s5ri :overlap s5ex)
               (s5ri :overlap s5kf)
               (s5kf :after s5yuan)
               (s5dy :overlap s5xs)
               (document-creation-time :before s6ww)
               (s6ww :overlap s6z)
               (s6ww :overlap s6lx)
               (s6ww :overlap s6pl)
               (s6ww :overlap s6hy)
               (s6ww :overlap s6tt)
               (document-creation-time :before s7dt)
               (s7dt :overlap s7ww)
               (s7ww :overlap s7zz)
               (s7ww :overlap s7di1)
               (s7ww :overlap s7di2)
               (s7ww :overlap s7di3)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8b :overlap s8ce)
               (s8b :overlap s8ff)
               (s8b :overlap s8bb))
    :modal ((root :modal author)
            (author :full-affirmative s1kk)
            (author :full-affirmative s1v)
            (author :full-affirmative s1zh)
            (author :full-affirmative s1c)
            (author :full-affirmative s1dd)
            (author :full-affirmative s1cc)
            (author :full-affirmative s1jj)
            (author :full-affirmative s1ru)
            (author :full-affirmative s1sh)
            (author :full-affirmative s2b0)
            (author :full-affirmative s2fh)
            (author :full-affirmative s2sc)
            (author :full-negative s2ni)
            (author :full-affirmative s2wh)
            (author :full-affirmative s2ru)
            (author :full-negative s2gx)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2gd)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2rx)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cn)
            (author :full-affirmative s3r)
            (author :full-affirmative s3i)
            (author :full-affirmative s3tk)
            (author :full-affirmative s3rd)
            (author :full-affirmative s3j)
            (author :full-negative s3xh)
            (author :full-negative s3xh2)
            (author :full-negative s3tq)
            (author :full-affirmative s4t1)
            (author :full-affirmative s4ch)
            (author :full-affirmative s4b1)
            (author :full-affirmative s4gi)
            (author :full-affirmative s4gn)
            (author :full-affirmative s4tl)
            (author :full-affirmative s4cuo1)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4dq)
            (author :full-affirmative s5ri)
            (author :full-affirmative s5zd)
            (author :full-affirmative s5dy)
            (author :full-affirmative s5jc)
            (author :full-affirmative s5wsh)
            (author :full-affirmative s5cc)
            (author :full-affirmative s5ex)
            (author :full-affirmative s5kf)
            (author :full-affirmative s6z)
            (author :full-negative s6lx)
            (author :full-affirmative s6ww)
            (author :full-affirmative s6pl)
            (author :full-affirmative s6hy)
            (author :full-affirmative s7ww)
            (author :full-affirmative s7zz)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8ce)
            (author :full-affirmative s8ff)
            (author :full-affirmative s8bb))
    :coref ((s1k :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7a)
            (s7a :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1uni :same-entity s2zd)
            (s2zd :same-entity s4zd)
            (s2cd :same-entity s4cd)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1kk / 开考-00
        :ARG1 (s1e / 考试
            :mod (s1w / 文凭
                :mod (s1z / 中学
                    :mod (s1h / city :name (s1hn / name :op1 "香港"))))
            :mod (s1dse / event :name (s1dn / name :op1 "DSE")))
        :temporal (s1j / 今日 :op1 (s1d / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1o / organization :name (s1on / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1k / 考生
            :ARG0-of (s1c / 参加-01 :ARG1 s1e :frequency (s1f / 二度) :aspect performance)
            :mod (s1wp / 维基人))
        :aspect performance)
    :op3 (s1b / but-91
        :ARG1 (s1zy / 直言-01
            :ARG0 s1k
            :ARG1 (s1ya / 大-01
                :ARG0 (s1yl / 压力 :mod (s1cy / 重考-00 :ARG0 s1k :ARG1 s1e))
                :degree intensifier
                :aspect state))
        :ARG2 (s1ding / 坚定-01
            :ARG1 (s1g / 目标
                :possessor s1k
                :purpose (s1ru / 考入-01
                    :ARG0 s1k
                    :ARG1 (s1u / university :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                    :aspect performance))
            :temporal (s1sw / 随着 :op1 (s1ts / 推移-01 :ARG0 (s1tm / 时间)))
            :mod (s1mm / 愈发)
            :mod (s1zz / 只会)
            :aspect state)))

# ::snt 2
# sentence level graph:
(s2sb / 表示-01
    :ARG0 (s2a / individual-person :name (s2an / name :op1 "阿耀") :mod (s2hm / 化名-01))
    :ARG2 (s2o2 / organization :name (s2on / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2r / and
        :op1 (s2fh / 发挥-01
            :ARG0 s2a
            :ARG1 (s2fc / 失常-00 :ARG1 (s2ke / 科 :quant 1))
            :temporal (s2qn / 去年)
            :place (s2ex / event :name (s2dn2 / name :op1 "DSE"))
            :aspect performance)
        :op2 (s2wy / 入读-01
            :polarity -
            :ARG0 s2a
            :ARG1 (s2cu / university :name (s2cun / name :op1 "中大") :ARG1-of (s2xw / 希望-01 :ARG0 s2a))
            :aspect performance)
        :op3 (s2zy / 入读-01
            :ARG0 s2a
            :ARG1 (s2pro / 专业 :quant 1 :unit (s2ge / 个) :ARG1-of (s2gx / 感兴趣-01 :ARG0 s2a :polarity -))
            :place (s2cd / university :name (s2cdn / name :op1 "城大"))
            :mod (s2zh / 只)
            :aspect performance)
        :op4 (s2gd / 感到-01
            :ARG0 s2a
            :ARG1 (s2tk / 痛苦-01 :ARG0 s2a :ARG1 s2zy :degree intensifier :aspect state)
            :aspect state)
        :op5 (s2dd / 下定-01
            :ARG0 s2a
            :ARG1 (s2jue / 决心
                :topic (s2tx2 / and
                    :op1 (s2tx / 退学-01 :ARG0 s2a)
                    :op2 (s2cs / 重考-00 :ARG0 s2a :ARG1 (s2ex2 / event :name (s2dn3 / name :op1 "DSE")))))
            :temporal (s2hou / 后 :op1 (s2ru4 / 入学-00 :ARG0 s2a) :quant 1 :unit (s2yue / 月))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3r / consecutive
    :op1 (s3zy / 直言-01
        :ARG0 (s3a / individual-person :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3t / thing :refer-number singular)
                :ARG2 (s3dc / 决定 :mod (s3pn / 痛苦-01))
                :aspect state)
            :ARG2 (s3pn2 / 痛苦-01
                :ARG0 s3a
                :ARG1 (s3rd / 读-01
                    :ARG0 s3a
                    :ARG1 (s3zh / 专业 :ARG1-of (s3xh / 喜欢-01 :ARG0 s3a :polarity -))
                    :place (s3xx / 学校 :ARG1-of (s3xh2 / 喜欢-01 :ARG0 s3a :polarity -))
                    :aspect performance)
                :mod (s3geng / 更)
                :aspect state)))
    :op2 (s3j / 加入-01
        :ARG0 s3a
        :ARG1 (s3dt / 队伍 :possessor (s3ks / 考生 :mod (s3dse / event :name (s3dn / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3oct / 十月 :mod (s3tq / 退-01 :polarity - :ARG1 (s3sq / 暑气) :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4tj / 提到-01
        :ARG0 (s4a / individual-person :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4re / 原因 :mod (s4jc / 坚持-01 :ARG0 s4a))
        :aspect performance)
    :op2 (s4bt / but-91
        :ARG1 (s4bm / 表示-01
            :ARG0 s4a
            :ARG1 (s4gi / 给-01
                :ARG0 (s4pp / 人
                    :mod (s4xd / 许多)
                    :mod (s4ch / inclusive-disj
                        :op1 (s4tx / 同学 :temporal (s4sh / 时 :op1 (s4cd / university :name (s4cdn / name :op1 "城大"))))
                        :op2 (s4jy / 朋友 :place (s4zc / university :name (s4zn / name :op1 "中大")))))
                :ARG1 (s4and / and
                    :op1 (s4gl / 鼓励 :mod (s4mo / 莫大))
                    :op2 (s4zt / 支持 :mod (s4mo2 / 莫大)))
                :ARG2 s4a
                :aspect performance)
            :aspect performance)
        :ARG2 (s4cu / 感到-01
            :ARG0 (s4teach / 老师 :mod (s4xi / 一些) :mod (s4sj / 时代 :mod (s4zx / 中学)))
            :ARG1 (s4and2 / and
                :op1 (s4ce / 错愕-01 :ARG0 s4teach)
                :op2 (s4bj / 不解-01 :ARG0 s4teach))
            :temporal (s4sh2 / 时 :op1 (s4tl / 听闻-01 :ARG0 s4teach :ARG1 (s4sh3 / 此事)))
            :aspect state))
    :op3 (s4bm2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4gh / 好玩-01
            :ARG0 (s4ps / 游戏 :mod (s4rs / 人生) :mod (s4zc3 / 这场))
            :condition (s4dq / 大起大落)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5rt / and
    :op1 (s5r / 染疫-00
        :ARG1 (s5a / individual-person :name (s5an / name :op1 "阿耀"))
        :temporal (s5ye / 年底 :op1 (s5y / date-entity :year 2022))
        :aspect performance)
    :op2 (s5dy / 渡过-01
        :ARG0 s5a
        :ARG1 (s5sd / 圣诞)
        :place (s5jz / 中心
            :mod (s5jy / 检疫-01 :ARG1 s5a)
            :mod (s5bw / local-region :name (s5bwn / name :op1 "竹篙湾")))
        :mod (s5bu / 不得不)
        :aspect performance)
    :op3 (s5cj / 坚持-01
        :ARG0 s5a
        :ARG1 (s5ws / 温书-01 :ARG0 s5a)
        :condition (s5qk / 情况 :mod (s5lh / 胶囊 :mod (s5lh2 / 连花清瘟)) :mod (s5zy / 只有))
        :mod (s5rr / 仍然)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5qy / 前 :op1 (s5yd / 元旦))
        :mod (s5bing / 并)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6rt / and
    :op1 (s6l / 落下-03
        :polarity -
        :ARG0 (s6a / person :refer-person 3rd :refer-number singular)
        :ARG1 (s6gz / 工作
            :mod (s6wk / publication :name (s6wkn / name :op1 "维基百科"))
            :mod (s6yd / 一点))
        :mod (s6as / 作为-02 :ARG0 s6a :ARG1 (s6ed / 编者) :ARG2 s6wk)
        :mod (s6ye / 也)
        :purpose (s6hl / 缓解-01 :ARG1 (s6ys / 压力))
        :temporal (s6tm / 同时)
        :aspect performance)
    :op2 (s6wc / 完成-01
        :ARG0 s6a
        :ARG1 (s6pl / 计划-01
            :ARG0 s6a
            :ARG1 (s6zt / 专题 :mod (s6us / country :name (s6usn / name :op1 "美国")))
            :aspect endeavor)
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7rt / and
    :op1 (s7r / 完成-01
        :ARG0 (s7a / individual-person :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7m1 / 分卷
                :mod (s7al / 所有)
                :mod (s7sub1 / 数学)
                :mod (s7dse1 / event :name (s7dn1 / name :op1 "DSE"))
                :temporal (s7ri1 / date-interval :op1 (s7d1 / date-entity :year 1980) :op2 (s7d2 / date-entity :year 2022)))
            :op2 (s7m2 / 分卷
                :mod (s7al2 / 所有)
                :mod (s7sub2 / 化学)
                :mod (s7dse2 / event :name (s7dn2 / name :op1 "DSE"))
                :temporal (s7ri2 / date-interval :op1 (s7d3 / date-entity :year 1984) :op2 (s7d4 / date-entity :year 2022)))
            :op3 (s7m3 / 分卷
                :mod (s7al3 / 所有)
                :mod (s7sub3 / 英文)
                :mod (s7dse3 / event :name (s7dn3 / name :op1 "DSE"))
                :temporal (s7ri3 / date-interval :op1 (s7d5 / date-entity :year 2012) :op2 (s7d6 / date-entity :year 2022))))
        :temporal (s7cc / 初 :op1 (s7ap / date-entity :month 4))
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7a
        :ARG1 (s7sj / 试题 :mod (s7mo / 模拟-01) :quant (s7dl / 大量))
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8r / 表示-01
    :ARG0 (s8a / individual-person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8o / organization :name (s8on / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8id / have-cause-91
        :ARG1 (s8is / identity-91
            :ARG1 (s8ps / 压力 :mod (s8yt / 有时))
            :ARG2 (s8bd / 坏事 :quant 1 :unit (s8jian / 件))
            :polarity -
            :aspect state)
        :ARG2 (s8tv / 推动-01
            :ARG0 s8ps
            :ARG1 (s8ren / 人 :quant 1 :unit (s8ge / 个))
            :ARG2 (s8an2 / and
                :op1 (s8fh / 发挥-01 :ARG0 s8ren :ARG1 (s8li / 力 :possessor s8ren :mod (s8sy / 所有)))
                :op2 (s8bl / 爆发-01 :ARG0 s8ren :ARG1 (s8xz / 小宇宙 :possessor s8ren)))
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :aspect habitual)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1kk)
               (s1kk :overlap s1v)
               (s1kk :before s1c)
               (s1kk :overlap s1zy)
               (s1kk :overlap s1cy)
               (s1kk :overlap s1ya)
               (s1kk :overlap s1ding)
               (s1kk :before s1ru)
               (s1kk :overlap s1ts)
               (document-creation-time :before s2sb)
               (s2sb :before s2fh)
               (s2fh :overlap s2fc)
               (s2sb :before s2wy)
               (s2sb :before s2zy)
               (s2sb :overlap s2xw)
               (s2sb :overlap s2hm)
               (s2sb :overlap s2gx)
               (s2sb :before s2gd)
               (s2gd :overlap s2tk)
               (s2sb :before s2dd)
               (s2sb :before s2tx)
               (s2sb :before s2cs)
               (s2sb :before s2ru4)
               (document-creation-time :before s3oct)
               (s3oct :overlap s3j)
               (s3j :before s3zy)
               (s3zy :overlap s3id)
               (s3id :overlap s3pn)
               (s3zy :overlap s3pn2)
               (s3zy :overlap s3rd)
               (s3zy :overlap s3xh)
               (s3zy :overlap s3xh2)
               (s3oct :overlap s3tq)
               (document-creation-time :before s4tj)
               (s4tj :before s4gi)
               (s4tj :overlap s4jc)
               (s4tj :overlap s4bm)
               (s4tj :overlap s4cu)
               (s4cu :overlap s4ce)
               (s4cu :overlap s4bj)
               (s4cu :overlap s4tl)
               (s4tj :overlap s4bm2)
               (s4tj :overlap s4gh)
               (document-creation-time :before s5y)
               (s5y :overlap s5r)
               (s5r :after s5dy)
               (s5r :overlap s5cj)
               (s5cj :overlap s5ws)
               (s5r :after s5kf)
               (s5r :overlap s5jy)
               (document-creation-time :overlap s6l)
               (s6l :before s6wc)
               (s6l :overlap s6as)
               (s6l :overlap s6hl)
               (s6wc :overlap s6pl)
               (document-creation-time :before s7ap)
               (s7ap :overlap s7r)
               (s7r :overlap s7zz)
               (s7r :overlap s7mo)
               (document-creation-time :before s8r)
               (s8r :overlap s8tv)
               (s8r :overlap s8is)
               (s8r :overlap s8id)
               (s8r :overlap s8fh)
               (s8r :overlap s8bl))
    :modal ((root :modal author)
            (author :full-affirmative s1kk)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1zy)
            (author :full-affirmative s1cy)
            (author :full-affirmative s1ya)
            (author :full-affirmative s1ding)
            (author :full-affirmative s1ru)
            (author :full-affirmative s1ts)
            (author :full-affirmative s2sb)
            (author :full-affirmative s2fh)
            (author :full-affirmative s2fc)
            (author :full-affirmative s2xw)
            (author :full-affirmative s2hm)
            (author :full-affirmative s2zy)
            (author :full-affirmative s2gd)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2dd)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cs)
            (author :full-affirmative s2ru4)
            (author :full-negative s2wy)
            (author :full-negative s2gx)
            (author :full-affirmative s3zy)
            (author :full-affirmative s3j)
            (author :full-affirmative s3id)
            (author :full-affirmative s3pn)
            (author :full-affirmative s3pn2)
            (author :full-affirmative s3rd)
            (author :full-negative s3xh)
            (author :full-negative s3xh2)
            (author :full-negative s3tq)
            (author :full-affirmative s4tj)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4bm)
            (author :full-affirmative s4gi)
            (author :full-affirmative s4cu)
            (author :full-affirmative s4ce)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tl)
            (author :full-affirmative s4bm2)
            (author :full-affirmative s4gh)
            (author :full-affirmative s5r)
            (author :full-affirmative s5dy)
            (author :full-affirmative s5cj)
            (author :full-affirmative s5ws)
            (author :full-affirmative s5kf)
            (author :full-affirmative s5jy)
            (author :full-negative s6l)
            (author :full-affirmative s6hl)
            (author :full-affirmative s6as)
            (author :full-affirmative s6wc)
            (author :full-affirmative s6pl)
            (author :full-affirmative s7r)
            (author :full-affirmative s7zz)
            (author :full-affirmative s7mo)
            (author :full-affirmative s8r)
            (author :full-negative s8is)
            (author :full-affirmative s8id)
            (author :full-affirmative s8tv)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bl))
    :coref ((s1k :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6a)
            (s6a :same-entity s7a)
            (s7a :same-entity s8a)
            (s1o :same-entity s2o2)
            (s2o2 :same-entity s8o)
            (s1cy :same-event s2cs)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG0 newspaper; newspaper; newspaper :name name ... (40 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; name :op5 "DSE"; 开考-00 :temporal date-entity; 开考-00 :mod 今日; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG0 publication; publication; publication :name name ... (41 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91 ... (36 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 表示-01 :ARG2 publication; publication; publication :name name; 发挥-01 :ARG0 科; 发挥-01 :mod 失常-00; 失常-00; 失常-00 :aspect state; 发挥-01 :temporal 去年; 发挥-01 :place event; event ... (42 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; 痛苦-01; 痛苦-01 :ARG0 他; 他 ... (19 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 consecutive; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; 决定 :quant 1; 决定 :mod 痛苦; 痛苦; identity-91 :aspect state; 痛苦-01 :ARG0 individual-person; 痛苦-01 :ARG1 读-01; 读-01 :ARG0 individual-person ... (21 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd; 表示-01 :topic 原因; 原因 :mod 坚持 ... (30 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人 ... (42 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization; government-organization :name name ... (31 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; 染疫-00 :condition 震荡-01; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; 渡过-01 :ARG1 圣诞; 圣诞 ... (31 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (11 more)
  you have, the gold does not: and :op1 作为-02; 作为-02; 作为-02 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG1 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科"; 作为-02 :aspect state; and :op2 落下-03; 落下-03 ... (20 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (33 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG2 newspaper; newspaper; newspaper :name name; 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (14 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG2 publication; publication; publication :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :polarity -; 坏事 :quant 1; identity-91 :mod 有时; have-cause-91 :ARG2 推动-01; 人 :quant 1 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)) ... (27 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (开考-00(s1) :overlap 直言-01(s1)); (访问-01(s1) :before 参加-01(s1)); (开考-00(s1) :overlap 大-01(s1)); (开考-00(s1) :overlap 重考-00(s1)); (开考-00(s1) :overlap 坚定-01(s1)); (开考-00(s1) :overlap 考入-01(s1)); (开考-00(s1) :overlap 推移-00(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 推移-00(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :overlap 发挥-01(s2)); (去年(s2) :overlap 失常-00(s2)); (去年(s2) :overlap 表示-01(s2)); (去年(s2) :overlap 希望-01(s2)); (去年(s2) :overlap 入读-01(s2)); (去年(s2) :overlap 入读-01(s2)); (去年(s2) :overlap 感兴趣-01(s2)); (去年(s2) :overlap 感到-01(s2)); (去年(s2) :overlap 痛苦-01(s2)); (去年(s2) :overlap 退学-01(s2)); (去年(s2) :overlap 重考-00(s2)); (去年(s2) :overlap 入学-01(s2)); (去年(s2) :overlap 下定决心-01(s2)) ... (91 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试 :name name; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG0 newspaper ... (40 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 考试; 考试 :mod 文凭; 文凭; 文凭 :mod 中学; 中学; 中学 :mod city; city; city :name name; 考试 :mod event; event; event :name name ... (38 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91 ... (45 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名-01; 化名-01; 表示-01 :ARG2 organization; organization; organization :name name; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 失常-00; 失常-00; 失常-00 :ARG1 科; 发挥-01 :temporal 去年; 发挥-01 :place event ... (47 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定 ... (21 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-number singular; 决定 :mod 痛苦-01; identity-91 :aspect state; 痛苦-01 :ARG0 individual-person; 痛苦-01 :ARG1 读-01; 读-01 :ARG0 individual-person ... (17 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; and :op2 朋友; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd; 表示-01 :topic 原因; 原因 :mod 坚持; 坚持 ... (30 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 原因 :mod 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; and :op2 but-91; 表示-01 :ARG0 individual-person; 给-01 :ARG0 人; 人; 人 :mod 许多; 许多; 人 :mod inclusive-disj ... (39 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization ... (39 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 individual-person; 染疫-00 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; 渡过-01 :ARG1 圣诞; 圣诞; 渡过-01 :place 中心; 中心; 中心 :mod 检疫-01; 检疫-01 ... (25 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (10 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :polarity -; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 落下-03 :ARG1 工作; 工作 :mod publication; publication; publication :name name; name :op1 "维基百科"; 工作 :mod 一点; 落下-03 :mod 作为-02 ... (17 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (24 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (43 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG2 newspaper; newspaper; newspaper :name name; 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (15 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG2 organization; organization; organization :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; 压力 :mod 有时; 坏事 :quant 1; identity-91 :polarity -; have-cause-91 :ARG2 推动-01; 人 :quant 1 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)) ... (24 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (开考-00(s1) :before 参加-01(s1)); (开考-00(s1) :overlap 直言-01(s1)); (开考-00(s1) :overlap 重考-00(s1)); (开考-00(s1) :overlap 大-01(s1)); (开考-00(s1) :overlap 坚定-01(s1)); (开考-00(s1) :before 考入-01(s1)); (开考-00(s1) :overlap 推移-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 大-01(s1)); (发挥-01(s2) :overlap 失常-00(s2)); (表示-01(s2) :before 入读-01(s2)); (表示-01(s2) :before 入读-01(s2)); (表示-01(s2) :overlap 希望-01(s2)); (表示-01(s2) :overlap 化名-01(s2)); (表示-01(s2) :overlap 感兴趣-01(s2)); (表示-01(s2) :before 感到-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (表示-01(s2) :before 下定-01(s2)); (表示-01(s2) :before 退学-01(s2)); (表示-01(s2) :before 重考-00(s2)); (表示-01(s2) :before 入学-00(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 失常-00(s2)); (author :full-affirmative 希望-01(s2)) ... (78 more)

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
