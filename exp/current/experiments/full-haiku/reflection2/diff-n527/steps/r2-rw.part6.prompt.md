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

- READ FIRST: most points are lost to structure, not to labels.
  - Write exactly ONE rooted graph per sentence. An extra root is lost, along with everything inside it.
  - EVERY node needs a variable, and so does THE ROOT. In the last practice document, both runs again began sentences with `(and :op1`, `(but-91`, `(have-reason-91`, `(计划-01`, `(申请-01`, `(播放-01` or `(subtract-91`, and every edge from those roots was lost. Write `(s3a / and`, `(s14x / 计划-01`.
  - Use a mechanical naming scheme so that you never skip a variable. Number the nodes of sentence N in the order you write them: sN x, sN x2, sN x3 … (for example s7x, s7x2, s7x3). Write one node per line, indented, the way the gold does. Then check that every `(` is followed by `variable /`.
  - This also applies to `name` nodes: write `:name (s4n / name :op1 …)`. A run wrote `(s4x / company :name (name …))` and lost the name.
  - It applies to every :mod / :unit / :quant / :medium / :temporal / :place child, every `and` / `or`, every date-entity, quantity and ordinal-entity, every `:op1` child of 后 / 内 / 截至, and every count noun.
    - A node written without a variable is scored as "None", and every relation into and out of it is lost. Both runs still wrote hundreds of these: `:mod (收费)`, `:unit (间)`, `:mod (亦)`, `(date-entity :year 1982)`.
  - The examples in these notes leave out variables for brevity. You must still add them.
  - Write only the graphs and the document-level block.
    - Never write a sentence about your work, a disclaimer, or a "Note:" line before, between or after graphs.
    - Never write drafts, placeholders, `...`, `?` (seen: `:ARG?`, `:name?`, `:ARG1-of?`), `implicit-argument`, or invented concepts (seen: `electric`).
  - Never write `:modal-strength` inside a graph. Both runs did again.
  - Never write a string or a bare number as a node. Never write a role with no child.
  - Never use a variable before it is defined or that is not defined. Never reuse a variable from another sentence.
  - Never invent relations.
    - Seen and wrong: `:location`, `:poss`, `:domain`, `:destination`, `:coord`, `:ability`, `:week`, `:ref`, `:time-after`, `:same-event-as`, `:mod-also`, `:quote-of`, `:quant-group`, `:condition-of`.
    - Use :place for locations, :goal for destinations and :possessor for possessors.
  - Join the clauses under one root: `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`, `have-reason-91`, `have-condition-91`, or a role such as :cause or :temporal.
  - When one line holds two sentences (two `。`), the gold wrote `(s1m / and :snt1 (…) :snt2 (…))`, not multi-sentence.
- Role nodes:
  - Write `have-org-role-91` and `have-rel-role-91` (ARG1 person, ARG2 organization or other person, ARG3 role).
  - Example: (individual-person "黄绶" :ARG1-of (have-rel-role-91 :ARG2 (organization "四川" "高等" "检察厅") :ARG3 (检察长))).
  - Father of: 章建国 （ 即 章小蕙 之父 ） → (individual-person "章建国" :ARG1-of (have-rel-role-91 :ARG2 (individual-person "章小蕙") :ARG3 (父))).
  - Shareholder: 该台 的 最大 股东 → (股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod (该))) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最))).
- Use the Chinese words exactly as written, one node per token. A token is everything between two spaces.
  - Never split a token. Seen and wrong: 贞孝节烈 → 贞孝 + 节烈; 节孝祠 → (祠 :mod 节孝); 各地 → (地 :mod 各); 明清 → 明 + 清.
  - Never merge separate tokens: 武装 人员 → (人员 :mod (武装-01)); 恐怖 袭击 → (袭击-01 :mod (恐怖)).
  - Never translate a word into English, and never replace it with another word.
    - Seen and wrong: 多 → 很多; 大部分 → 很多; 此前 → 之前; 大批 → 很多; 视 → 视为; 写道 → 写-01; 致使 → 导致-01; 迁至 → 迁-01.
    - 多地 → (地 :mod (多)); 多个 站点 → (站点 :quant (多) :unit (个)); 多家 业者 → (业者 :quant (多家)).
  - Single tokens stay whole nodes: 此前, 婚后, 次年, 近年, 今年, 当年, 当时, 现时, 后来, 今日, 首款, 一号, 一系列, 各地, 节孝祠, 国民政府, 省内, 旧址, 数码制式, 另一条.
    - Exception: 此后 → :temporal (后 :op1 (此)).
  - 人们 → (人们).
  - The gold splits some single tokens:
    - 关键词 → (词 :mod (关键)); 资料馆 → (馆 :topic (资料)); 定时炸弹 → (炸弹 :mod (定时)); 反恐 → (反-01 :ARG1 (恐)).
    - 水浸 → (浸-01 :ARG2 (水)).
    - 子公司 → (公司 :mod (子)).
  - Verb tokens that have no PropBank entry are split into PropBank verbs. Look them up before writing -00.
    - 启播 → (启-01 :ARG0 station :ARG1 (播-01 :aspect habitual)).
    - 批予 → (批-01 :ARG0 当局 :ARG1 (予-01 :ARG1 thing :ARG2 recipient)).
    - 获批 → (批-01 :ARG1 (申请)), with 申请 as a plain noun.
  - Tokens that have their own sense are kept whole: 迁至-01 (ARG1 thing moved, ARG2 destination, plus :source); 购自-01 (ARG1 thing, ARG2 source); 调往-01; 限于-01 / 限于-02; 定下-01; 自制-01; 无意-01; 来自-01; 设有-01; 刻有-01; 头戴-01; 称为-01; 写道-01.
  - 无意 V → (无意-01 :ARG0 x :ARG1 V). Do not put :polarity - on V.
  - Negated words:
    - 不同 → 不同-01 (ARG0 the things compared). 达不到 → (达到-01 :polarity -).
    - 营养 不 良 → 营养不良-01; 不治 身亡 → 不治身亡-01.
  - Agent nouns are 者 or 人 plus a predicate:
    - 掌权者 → (者 :ARG0-of (掌权-01)); 受害者 → (者 :ARG1-of (受害-01)); 负责人 → (人 :ARG0-of (负责-01)).
    - The noun keeps its relative-clause predicate as its child: 接受 祝福 的 人 → (人 :ARG0-of (接受-01)).
  - Kinship, occupation and role nouns stay plain nouns, never -00: 父母, 记者, 主播, 商人, 股东, 官员, 居民, 网民, 专家, 雇员, 幸存者.
  - A verb written with its complement as separate tokens is one predicate: 放 上 → 放上-01; 致力 于 → 致力于-01; 贴 出 → 贴出-01.
  - A heading or title line ("争议 ：") is a plain noun with no sense and no aspect.
- Units and numbers:
  - Units are Chinese words: (temporal-quantity :quant 3 :unit (天)). Likewise 美元, 元, 年, 小时, 千米, 公里, 加元.
  - Digits → a number. A Chinese-character numeral → a node with the character: 两天 → :quant (两) :unit (天).
    - The gold made exceptions: 一 小时 → :quant 1; 半小时 → :quant 0.5 :unit (小时); 两条 频道 → :quant 2 :unit (条).
  - When 万 is fused into the unit token, keep it and do not multiply: 14 万元 → :quant 14 :unit (万元).
  - A separate 万 token is multiplied out: 925 万 加元 → :quant 9250000 :unit (加元).
  - Classifiers are never dropped:
    - 一款 游戏 → (游戏 :quant 1 :unit (款)); 一间 电视台 → (电视台 :quant 1 :unit (间)); 两项 交易 → (交易 :quant 2 :unit (项)).
    - 多所 学校 → (学校 :quant (多) :unit (所)).
  - Ordinals:
    - 第一 辆 汽车 → (汽车 :ord (ordinal-entity :value 1 :unit (辆))).
    - 首次 + event → :ord (ordinal-entity :value 1 :unit (次)).
    - （ 1 台 ） after a channel → (频道 :ARG1-of (identity-91 :ARG2 (台 :ord (ordinal-entity :value 1)))).
  - "Some X" with existential 有: 有 学校 强制… → (学校 :quant (有)). Write no exist-91.
  - 部分 / 某些 / 各 / 所有 / 大部分 / 一些 / 全 / 每 → :quant or :mod, with the word as written. 小 部分 节目 → (节目 :quant (部分 :mod (小))).
  - Bounds: 逾 N → (逾-01 :ARG1 …); 约 100 → :quant (约 :op1 100); 至少 N → :quant N :mod (至少).
  - Ages: 22 岁 的 移民 → (移民 :age 22).
  - Prices: 以 380 万元 收购 → :instrument (monetary-quantity …). 斥资 X 收购 Y → (斥资-01 :ARG1 (收购-01 :ARG1 Y) :ARG2 (monetary-quantity …)).
- Dates and times:
  - Date parts are nodes with variables: :weekday (星期六), :dayperiod (下午), :season (秋季).
  - Clock times are a node. The gold has written both `23h44m` and `h19m30`; in the TV-schedule document it wrote h19m30 / h23m30. Evening times are converted to 24-hour time: 7 : 30 → 19h30.
  - 每晚 7:30 → :frequency (rate-entity-91 :ARG2 (date-entity :time …)).
  - 介乎 A 和 B → (介乎-01 :ARG0 x :ARG1 (range :op1 A :op2 B)).
  - 同年 refers back to an earlier date: re-use that sentence's date-entity variable, or write a new date-entity with the year.
  - 1968 年 底 → (底 :part-of (date-entity :year 1968)). 20 世纪 30 年代 → (date-entity :decade 30 :century 20).
  - Era words → :era: 清代 当局 → (当局 :era (清代)).
  - 截至 / 至 / 直至 DATE → :temporal (截至 :op1 (date-entity …)). 随着 X → :temporal (随着 :op1 X). 期间 / 中 / 后 / 前 / 初期 → (后 :op1 X).
  - 当地 时间 → :timezone (时间 :mod (当地)).
- Named entities:
  - Names: one `:opN` per token as written. Never split a token: 七濑美雪 → "七濑美雪". 《》 inside a program title are ops of the name.
  - An abbreviation in brackets is not part of the name: 加拿大 视讯 委员会 （ CRTC ） → (government-organization "加拿大" "视讯" "委员会" :ARG1-of (identity-91 :ARG2 (organization "CRTC"))).
  - 简称 「X」 → (简称-01 :ARG2 (name :op1 … )).
  - Languages are named entities: 普通话, 粤语, 韩语, 越南语, 中文, 国语 → (language :name "普通话").
    - 以 X语 广播 / 服务 → :medium (language …).
    - X语 节目 / 中文 电视 / 中文 电视台 → (节目 :medium (language "X语")).
  - TV stations, broadcasters and media groups (城市 电视, 新 时代 集团, 亚洲 电视) → company, never organization.
  - Program and channel names → broadcast-program or show.
  - A chain of place and organization tokens forms one name:
    - 大 温哥华 地区 → (local-region "大" "温哥华" "地区").
    - 温哥华 市 → (city "温哥华" "市").
    - 中华 人民 共和国 湖南省 衡阳县 文物局 → one government-organization name.
  - Nested places: (city "列治文" :part-of (local-region …)) or :place (province "卑诗省").
  - Types:
    - country: 美国, 加拿大, 中国, 日本, 以色列.
    - country-region: 台湾, 中国 大陆, 加东, 加西 (and sometimes 香港). city: 香港, 深圳, 温哥华. province: 卑诗省, 安大略省.
    - 欧洲 → continent. 加沙 → local-region.
    - Buildings and malls → building. Armies → military. UN agencies → international-organization. Parties → political-party. Roads → road.
  - Apposition: description + name → (name-entity :ARG1-of (identity-91 :ARG2 description)).
    - Example: 子公司 新 时代 传媒 集团 → (company "新" "时代" "传媒" "集团" :ARG1-of (identity-91 :ARG2 (公司 :mod (子) :part (company "新" "时代" "集团")))).
    - Example: 温哥华 华裔 商人 冯永发 → (individual-person :ARG1-of (identity-91 :ARG2 (商人 …))).
  - Government bodies:
    - 中国 政府 → (government-organization "政府" :mod (country "中国")); 港府 → (government-organization "港府").
    - 政府 alone, 当局 and 地方 政府 stay plain nouns.
  - X 籍 → (nationality :name "澳大利亚").
  - Plain descriptive nouns get no :name: 情报 部门 → (部门 :mod (情报)).
- Persons with a role:
  - Description + name: 真凶 X → X :ARG1-of (identity-91 :ARG2 (真凶)).
  - Occupation before a name → (person X :ARG1-of (have-role-91 :ARG3 occupation)).
  - Title: 教宗 方济各 → (person "方济各" :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (教宗))).
- Demonstratives and pronouns:
  - 该台 / 此 牌照 / 此 限制 → (台 :mod (该)), (牌照 :mod (此)), (限制 :mod (此)). The gold sometimes wrote (该台) whole; never write thing + :refer-person for these.
  - 该国 / 该邦 → (该国) / (该邦).
  - 他 / 她 → (person :refer-person 3rd :refer-number singular); 他们 → plural.
  - 之 / 其 referring to something outside the sentence → (thing :refer-person 3rd :refer-number singular).
  - Inside a sentence, 其 / 自己 is a re-entrancy.
- Relational words and places:
  - Spatial words usually take :op1: (上 :op1 (海滩)); 卑诗省 以内 → (以内 :op1 (province …)).
  - These drop the spatial word:
    - 在 X 听证会 上 → :place (听证会).
    - 在 某些 情况 下 → :condition (情况).
    - 在 寒潮 下 → :force (寒潮).
    - 在 暴雨 中 → :temporal (暴雨).
  - 原 属 X 的 Y → (Y :ARG0-of (属-02 :ARG1 X :mod (原))).
  - 同属 X 的 Y → (Y :ARG1-of (属-02 :ARG0 X :mod (同))).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
  - 位于-01 (ARG0 entity, ARG1 place), state. 来自 X → (来自-01 :ARG0 thing :ARG1 X), state.
  - Possessive 有 / 拥有 / 具有 → have-91.
- Senses from the gold (look up every predicate; prefer -01 and the whole token):
  - Never write -00 when PropBank has the token. Never write 是-01, 为-01, 有-01 or 但-00, and never write predicates for nouns or adverbs.
  - 追溯 至 X → (追溯-02 :ARG0 thing :ARG1 X). 限于 → 限于-01 (:ARG0 theme, :ARG1 range).
  - 继续 V → (继续-01 :ARG1 V). 开始 V → (开始-01 :ARG0 x :ARG1 V). 改为 / 改组 / 转型 + 为 → :end-state for the result and :source for the start.
  - 收费 modifying a noun → (收费-01 :aspect state), or the plain word.
  - 视 X 为 Y → 视-01. 需要 + verb → 需要-01. 要求 + person + verb → 要求-02; 要求 + event → 要求-01.
  - 用于 / 用以 → 用于-01 / 用以-01 (:ARG1 thing, :ARG2 use). 予以 反击 → (予以-01 :ARG1 (反击-01)).
  - Victims of 罹难-01, 受伤-01, 失联-01, 死亡-01, 杀-01 → :ARG1. Victims of 身亡-01 → :ARG0.
  - Deverbal nouns used as objects stay plain nouns: 获得 授权 → (授权); 申请 获批 → (申请); 改变 初衷 → (初衷).
  - Adjectival predicates are events (可疑-01, 严重-01). Passive 被 / 遭 / 受 / 获 (before another verb) is never a node.
- Adverbs become nodes:
  - :mod nodes: 也, 亦, 还, 又, 就, 却, 都, 均, 已, 曾, 再次, 重新, 再度, 遂, 一直, 主要, 分别, 原, 重点, 只能, 无法, 将, 仍.
  - :manner nodes: 普遍, 相继, 成功, 轮流, 集中, 逐渐, 全面, 直接.
  - 同时 / 随后 → :temporal.
- Degree words: 很 / 非常 / 十分 / 太 → `:degree intensifier`. 最 + adjective → (X :ARG1-of (have-degree-91 :ARG2 (adj) :ARG3 (最))).
- Rates:
  - 每天 两次 → (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))). 每天 alone → :frequency (每天).
  - X 年 一 遇 → rate-entity-91 :ARG3, aspect habitual. N 次 X → :frequency N.
- Copulas: 是 / 为 / 即 / 系 between two nouns, or between a noun and a quantity (长度 为 一 小时), → identity-91.
  - 分别 是 A 和 B → (X :ARG1-of (identity-91 :ARG2 (and :op1 A :op2 B))).
  - 主要 服务 语言 为 粤语 和 普通话 → (identity-91 :ARG1 (语言 :medium-of (服务-01) :mod (主要)) :ARG2 (and …)).
- Discourse connectives:
  - Contrast:
    - 但 / 但是 / 不过 / 然而 between two clauses → but-91 (:ARG1 first clause, :ARG2 the 但 clause).
    - 虽然 X 但 Y → (but-91 :ARG1 X :ARG2 Y).
    - 尽管 Y → :concession.
    - 而 / 则 joining parallel statements → contrast-91 or and. In the TV-station document the gold used plain `and`.
    - 而是 → and-but.
  - Cause:
    - 因 / 因为 / 由于 X on one clause → :cause on the main event.
    - X ，因此 / 因而 Y, and 有见于 X ，Y → (have-reason-91 :ARG1 Y-result :ARG2 X-reason). This is the gold's root in three sentences of the TV-station document, even after a sentence-initial 然而.
    - 因为 X 所以 Y / X 致使 Y → have-cause-91 (:ARG1 result, :ARG2 cause).
    - These were lost only when the root had no variable.
  - Purpose: 为 / 为了 / 以 / 以便 + verb → :purpose. A sentence may have two :purpose children.
  - 除了 X 外 ，Y 亦 … / 除…外 / 此外 → (subtract-91 :ARG1 Y-main :ARG2 X).
  - 例如 / 如 opening a sentence → (have-example-91 :ARG2 main-event). X 等 N → (N :ARG2-of (include-91 :ARG1 (and :op1 X … :op4 (等)))).
  - Sequential narration → consecutive or and. 并 / 、 / 和 / 及 / 且 → and. 或, and alternatives such as 以 有线 、 宽带 和 卫星 电视 接收, → or.
  - Condition: 若 / 只有…才 → have-condition-91 or :condition.
  - Questions: 是否 X 还是 Y → umr-choice. 是否 X → truth-value :polarity-of. 谁 / 什么 / 为何 → umr-unknown.
- Negation: 不 / 没 / 未 / 未能 / 非 / 无 → `:polarity -` on the event, plus (author :full-negative e).
- Reported speech: the content of 表示 / 称 / 说 / 指出 / 认为 / 宣布 is :ARG1 of the reporting verb. 根据 / 据 X → X is the reporting ARG0, or :source.
- Aspect:
  - Single past events → performance. Future, planned and purpose events → process.
  - 计划-01 → endeavor.
  - States, identity-91, have-91, 位于-01, 来自-01, 设-01 for a location, adjectives, 需要, 让-02 → state.
  - Habitual covers anything presented as regular or recurring: broadcasting schedules (广播, 播放, 回放, 每天 播放), what a station or channel does, 服务, 接收, 轮流 担任, customs, rules, what usually happens, and "once in N years". Both runs wrote activity or state for these; the gold wrote habitual.
  - Scene descriptions with 着 / 著 → state.
- Modal triples:
  - Write (root :modal author) once.
  - Then write (author :full-affirmative e) for every event and (author :full-negative e) for every event with :polarity -. Give each event exactly one triple.
  - e must be the variable of a defined EVENT node. Never write a triple for a noun, a name, and, but-91 or contrast-91.
  - The gold writes full-affirmative under 应 / 应该 / 要 / 必须 / 宜.
  - Use neutral-affirmative for 可 / 可以 / 能 meaning possibility (可 于 全国 接收, 可 追溯 至), for 可能 / 或 / 似乎, and for the content of 怀疑.
  - 难以 V → (author :partial-negative V).
- Temporal triples:
  - With a date in the sentence: (document-creation-time :before date-entity), then (date-entity :overlap e). The gold has also used :contained.
  - Past events → (document-creation-time :before e). Present states → (document-creation-time :overlap e). Generic statements → (present-reference :overlap e).
  - Chain the other events of the sentence to its main event: (main :overlap e), (main :after earlier), (main :before later).
  - Never link an event to itself or to a non-event.
- Coreference:
  - Link pronouns, 此 / 该 / 这 noun phrases, 其 / 之, and repeated mentions of the document's main entities. In the TV-station document these were the station itself, CRTC, the parent company, and 当局 = CRTC.
  - Both linking styles are in the gold. This gold mostly linked each mention to the previous mention of the same entity: (s1c :same-entity s2x3), (s2x3 :same-entity s3x3), …. Do not link incidental country names.
  - Use :same-event for a repeated event: 申请 in s20 = 申请-01 in s19.
  - Use :subset-of for a member of a group: each 收购 is :subset-of 两项 交易.
  - Both ends must be defined entity or event nodes, never a name node. Never link a node to itself.

The practice material is given to you in 11 parts; this is part 6. The current notes already hold what you wrote from the earlier parts.

## Practice document 13 (zh-t0005)

The document, one sentence per line: the sentence number, a tab, its words.

1	于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， 1970 年 考入 中国 人民 解放军 军乐团 。
2	1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 。
3	他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院 颁发 的 政府 特殊 津贴 。
4	于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。
5	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 建议 人 。
6	于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。
7	在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐器 演奏 出 语录歌 和 样板戏 片段 。
8	幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。
9	1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。
10	虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。
11	1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。
12	于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。
13	后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。
14	考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。
15	在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。
16	进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。
17	由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的 时间 偷偷 练习 单簧管 ， 学习 视唱 练耳 和 音乐 理论 。
18	凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。
19	在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。
20	于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任 中国 人民 解放军 军乐团 团长 ， 至 2010 年 7 月 不再 担任 。
21	2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。
22	翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。
23	2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 全国 各地 的 部队 、 学校 、 机关 、 厂矿 演出 ， 受到 热烈 欢迎 。
24	他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国际 管乐 大赛 评委 ， 2010 年 被 教育部 聘为 全国 艺术 教育 委员会 常委 。
25	此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 管乐 节 、 中国 青岛 青少年 管乐 夏令营 等 大型 活动 ， 并 担任 艺术 总监 。
26	于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。
27	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。
28	他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； 在 婚丧 、 商业 活动 中 播放 国歌 。
29	还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。
30	而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。
31	2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 中 引用 的 一个 国歌 曲谱 版本 有 几十处 错误 的 新闻 ， 并 表示 “ 这些 现象 都 太 不 应该 了 ” 。
32	他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。
33	为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 国歌 。
34	他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。
35	2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌 法 》 。
36	在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩 ” 。
37	另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。
38	于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。
39	2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。
40	1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， 适度 严谨 ， 柔中 有 刚 ， 刚中 有 柔 ， 他 的 指挥棒 运行 的 点 和 线 之间 闪烁着 生命 的 活力 与 光彩 ” ， 被 乐评界 誉为 国内 “ 最具 人气 和 影响力 的 军旅 指挥家 ” 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(consecutive
    :op1 (s1g / 毕业-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "于海")
            :place (s1ci / city
                :name (s1cn / name :op1 "日照")
                :place (s1pv / province :name (s1pn / name :op1 "山东"))))
        :ARG1 (s1a / and
            :op1 (s1u / university :name (s1un / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / university :name (s1un2 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op2 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1m / military :name (s1mn / name :op1 "解放军" :op2 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(consecutive
    :op1 (s2r / 任-01
        :ARG0 (s2p / individual-person :name (s2n / name :op1 "于海"))
        :ARG1 (s2a / and
            :op1 (s2e / 演奏员 :part-of (s2o / military :name (s2on / name :op1 "解放军" :op2 "军乐团")))
            :op2 (s2f / 指挥)
            :op3 (s2g / 队长 :mod (s2h / 乐队))
            :op4 (s2i / 团长 :mod (s2j / 副))
            :op5 (s2k / 团长 :part-of s2o))
        :temporal (s2t / 间
            :op1 (s2tt / 至
                :op1 (s2d1 / date-entity :year 1990)
                :op2 (s2d2 / date-entity :year 2011 :month 7)))
        :aspect performance)
    :op2 (s2r2 / 任-01
        :ARG0 s2p
        :ARG1 (s2m / 总监 :mod (s2m2 / 音乐) :possessor s2o)
        :aspect state))

# ::snt 3
# sentence level graph:
(and
    :op1 (s3i / identity-91
        :ARG1 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3a / and
            :op1 (s3c1 / 委员 :mod (s3pl / 政协 :mod (s3q / 全国)))
            :op2 (s3c2 / 委员 :mod (s3w / 文联 :mod (s3q2 / 全国)))
            :op3 (s3c3 / 主席 :topic (s3x / 学会 :mod (s3x2 / 管乐)))
            :op4 (s3c4 / 理事 :topic (s3y / 协会 :mod (s3y2 / 音乐家))))
        :aspect state)
    :op2 (s3y3 / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3j2 / 政府)
            :mod (s3j3 / 特殊)
            :ARG1-of (s3f / 颁发-01
                :ARG0 (s3g / government-organization :name (s3gn / name :op1 "国务院"))
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(have-reason-91
    :ARG1 (s4k / 知名-01
        :ARG0 (s4p / individual-person :name (s4n / name :op1 "于海"))
        :aspect state)
    :ARG2 (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥-01
            :ARG0 s4p
            :ARG1 (s4g / 演奏-01 :ARG1 (s4y / 国歌))
            :place (s4v / 活动
                :mod (s4q / 庆典 :mod (s4w / 重大) :mod (s4u / 国家)))
            :aspect activity)
        :aspect performance))

# ::snt 5
# sentence level graph:
(consecutive
    :op1 (s5t / 提出-01
        :ARG0 (s5p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5a / 提案 :topic (s5l / 立法-01 :ARG1 (s5g / 国歌)))
        :place (s5sh / 上 :op1 (s5hy / 会议 :mod (s5pz / 政协 :mod (s5qq / 全国))))
        :duration (s5dd / temporal-quantity :quant 10 :unit (s5u / 年))
        :temporal (s5h / 后
            :op1 (s5r / 当选-01
                :ARG0 s5p
                :ARG1 (s5m / 委员 :mod (s5pp / 政协 :mod (s5qg / 全国)))
                :temporal (s5y / date-entity :year 2008)
                :aspect performance))
        :aspect performance)
    :op2 (s5f / 成为-01
        :ARG0 s5p
        :ARG1 (s5j / 人
            :mod (s5mj / 主要)
            :ARG0-of (s5jy / 建议-01 :ARG1 s5l))
        :aspect performance))

# ::snt 6
# sentence level graph:
(and
    :op1 (s6c / 出生-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6ci / city
            :name (s6cn / name :op1 "日照")
            :place (s6pv / province :name (s6pn / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6gc / city :name (s6gcn / name :op1 "高密"))
        :aspect performance)
    :op3 (s6x / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :aspect state))

# ::snt 7
# sentence level graph:
(and
    :op1 (s7p / 参加-01
        :ARG0 (s7q / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7d / 宣传队 :mod (s7sc / 学校))
        :temporal (s7tm / 时 :op1 (s7nj / 年级 :mod (s7xx / 小学) :ord (ordinal-entity :value 3)))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7q
        :ARG1 (s7z / 自学-01
            :ARG0 s7q
            :ARG1 (s7i / and :op1 (s7zd / 竹笛) :op2 (s7kk / 口琴) :op3 (s7er / 二胡))
            :aspect activity)
        :aspect performance)
    :op3 (s7y / 演奏-01
        :ARG0 s7q
        :ARG1 (s7yy / and :op1 (s7ys / 语录歌) :op2 (s7sy / 片段 :mod (样板戏)))
        :instrument (s7ins / 乐器 :quant (一些))
        :aspect performance))

# ::snt 8
# sentence level graph:
(consecutive
    :op1 (and
        :op1 (s8x / 学习-01
            :ARG0 (s8p / person :refer-person 3rd :refer-number singular)
            :ARG1 (s8m / 音乐)
            :manner (s8mz / 摸索-01 :ARG0 s8p :aspect activity)
            :aspect activity)
        :op2 (s8l / 了解-01 :ARG0 s8p :ARG1 s8m :aspect state))
    :op2 (s8j / 尽显-00
        :ARG1 (s8t / 天赋 :mod (s8t2 / 音乐) :possessor s8p)
        :temporal (s8af / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(consecutive
    :op1 (s9x / 虚报-01
        :ARG0 (s9p / individual-person :name (s9n / name :op1 "于海") :age 13)
        :ARG1 (s9nl / 年龄)
        :temporal (s9d / 底 :part-of (s9dy / date-entity :year 1968))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :ARG1 (s9c / 参加-01 :ARG0 s9p :ARG1 (s9e / 工程兵))
        :aspect performance))

# ::snt 10
# sentence level graph:
(have-concession-91
    :ARG1 (s10l / 录取-01
        :ARG1 (s10p / person :refer-person 3rd :refer-number singular)
        :reason (s10y / 要求 :mod (s10n / 年龄))
        :polarity -
        :aspect performance)
    :ARG2 (s10t / 通过-01
        :ARG1 (s10a / and :op1 (s10tj / 体检) :op2 (s10zs / 政审))
        :mod (s10q / 全部)
        :aspect performance))

# ::snt 11
# sentence level graph:
(and
    :op1 (s11z / 招生-01
        :ARG0 (s11m / military :name (s11mn / name :op1 "解放军" :op2 "军乐团"))
        :place (s11p / province :name (s11pn / name :op1 "山东"))
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11h / have-91
        :ARG1 (s11g / city :name (s11gn / name :op1 "高密"))
        :ARG2 (s11q / 名额 :quant 8 :unit (s11u / 个))
        :aspect state))

# ::snt 12
# sentence level graph:
(but-91
    :ARG1 (have-reason-91
        :ARG1 (s12r / 入选-01
            :ARG0 (s12p / individual-person :name (s12n / name :op1 "于海"))
            :polarity -
            :aspect performance)
        :ARG2 (s12d / 导致-01
            :ARG0 (s12k / 咳嗽-01 :ARG0 s12p :aspect performance)
            :ARG1 (s12h / have-91
                :ARG1 (s12f / 肺部 :part-of s12p)
                :ARG2 (s12c2 / 钙化点)
                :aspect state)
            :aspect performance))
    :ARG2 (have-reason-91
        :ARG1 (s12j / 接到-01
            :ARG0 s12p
            :ARG1 (s12t / 通知
                :topic (s12ti / 体检-01 :ARG0 s12p :mod (s12z / 再次) :aspect performance))
            :temporal (s12af / 后 :op1 (s12ds / temporal-quantity :quant 数 :unit (s12tn / 天)))
            :aspect performance)
        :ARG2 (s12ky / 空缺-01
            :ARG0 (s12m / 名额 :quant 1 :unit (s12g / 个)
                :place (s12lx / county :name (s12lxn / name :op1 "临县")))
            :aspect state)))

# ::snt 13
# sentence level graph:
(and
    :op1 (s13t / 通过-01
        :ARG0 (s13p / person :refer-person 3rd :refer-number singular :age (以下 :op1 15))
        :ARG1 (s13tj / 体检)
        :mod (s13sul / 顺利)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13p
        :ARG1 (s13m / military :name (s13mn / name :op1 "解放军" :op2 "军乐团"))
        :manner (s13ff / 凭借-01 :ARG0 s13p :ARG1 (s13ef / and :op1 (s13qq / 努力) :op2 (s13tt / 天赋)))
        :mod (s13cg / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(开始-01
    :ARG0 (s14p / individual-person :name (s14n / name :op1 "于海"))
    :ARG1 (s14x / 学习-01 :ARG0 s14p :ARG1 (s14y / 音乐) :aspect activity)
    :mod (s14zs / 正式)
    :temporal (s14h / 后
        :op1 (s14k / 考入-01
            :ARG0 s14p
            :ARG1 (s14m / military :name (s14mn / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(接触-01
    :ARG0 (s15p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s15i / 乐器 :mod (s15w / 西洋))
    :polarity -
    :temporal (s15tt / 之前
        :op1 (s15l / 离开-01 :ARG0 s15p :ARG1 (s15jx / 家乡) :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(分配-01
    :ARG0 (s16l / 老师)
    :ARG1 (s16x / 吹奏-01
        :ARG0 s16p
        :ARG1 (s16d / 单簧管)
        :aspect activity)
    :ARG2 (s16p / person :refer-person 3rd :refer-number singular)
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16m / military :name (s16mn / name :op1 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(have-reason-91
    :ARG1 (but-91
        :ARG1 (have-91
            :ARG1 (s17s / 学员 :part-of (s17m / military :name (s17mn / name :op1 "解放军" :op2 "军乐团")))
            :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17u / 小时) :mod (s17bd / 不到))
            :aspect state)
        :ARG2 (and
            :op1 (s17l / 练习-01
                :ARG0 (s17p / person :refer-person 3rd :refer-number singular)
                :ARG1 (s17kb / 单簧管)
                :manner (s17tx / 偷偷)
                :aspect activity)
            :op2 (s17y / 学习-01
                :ARG0 s17p
                :ARG1 (and :op1 (s17sc / 视唱) :op2 (s17lj / 练耳) :op3 (s17lz / 理论 :mod (s17yy / 音乐)))
                :aspect activity)))
    :ARG2 (s17ch / 处于-01
        :ARG0 (s17n / 当年)
        :ARG1 (s17hs / 时期 :mod (s17da / 大革命 :mod (s17wh / 文化)))
        :aspect state))

# ::snt 18
# sentence level graph:
(掌握-01
    :ARG0 (s18p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领 :mod (s18q / 乐器 :mod (s18w / 西洋)))
    :manner (s18f / 凭借-01 :ARG0 s18p :ARG1 (s18k / and :op1 (s18qin / 勤奋) :op2 (s18wu / 悟性)))
    :aspect performance)

# ::snt 19
# sentence level graph:
(consecutive
    :op1 (s19t / 脱颖而出-00
        :ARG1 (s19p / individual-person :name (s19n / name :op1 "于海"))
        :temporal (中 :op1 (s19k / 考核 :temporal (s19z / 之后)))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19ph / 阶段
            :temporal-of (s19x / 学习-01
                :ARG0 s19p
                :ARG1 (s19y / 院校 :mod (s19zh / 正规) :mod (s19jz / 紧张))
                :aspect activity))
        :temporal (s19z2 / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(consecutive
    :op1 (s20r / 任-01
        :ARG0 (s20p / individual-person :name (s20n / name :op1 "于海"))
        :ARG1 (s20a / and
            :op1 (s20e / 演奏员 :part-of (s20o / military :name (s20on / name :op1 "解放军" :op2 "军乐团")))
            :op2 (s20f / 指挥)
            :op3 (s20g / 队长 :mod (s20h / 乐队))
            :op4 (s20i / 团长 :mod (s20j / 副)))
        :temporal (s20t / 间
            :op1 (s20tt / 至
                :op1 (s20d1 / date-entity :year 1990)
                :op2 (s20d2 / date-entity :year 2003 :month 3)))
        :aspect performance)
    :op2 (s20c / 出任-01
        :ARG0 s20p
        :ARG1 (s20z / 团长 :part-of (s20zo / military :name (s20zn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团")))
        :temporal (s20dd / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20d / 担任-01
        :ARG0 s20p
        :polarity -
        :temporal (s20q / 至 :op1 (s20e7 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(and
    :op1 (s21z / 自办-01
        :ARG0 (s21p / individual-person :name (s21n / name :op1 "于海"))
        :ARG1 (s21x / 学会
            :mod (s21m / 管乐)
            :part-of (s21a / association :name (s21an / name :op1 "中国" :op2 "音乐家" :op3 "协会")))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21p
        :ARG2 (s21h / 主席 :ord (ordinal-entity :value 1))
        :aspect performance))

# ::snt 22
# sentence level graph:
(举办-01
    :ARG0 (s22p / individual-person :name (s22n / name :op1 "于海"))
    :ARG1 (s22e / 展演
        :mod (s22c / 中国)
        :ord (ordinal-entity :value 1)
        :mod (s22t / 团队 :mod (s22o / 管乐 :mod (s22q / 优秀 :mod (s22r / 非职业))))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(consecutive
    :op1 (s23f / 放到-01
        :ARG0 (s23p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j2 / 精力 :quant (很多))
        :ARG2 (and
            :op1 (s23ts / 推广-01 :ARG1 (s23gy / 管乐))
            :op2 (s23pu / 普及-01 :ARG1 s23gy))
        :temporal (s23h / 后 :op1 (s23dt / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (and
        :op1 (s23ju / 举办-01
            :ARG0 s23p
            :ARG1 (s23lz / 讲座 :mod (普及-01) :mod (音乐))
            :place (s23gx / 高校 :mod (各大))
            :manner (s23ss / 先后)
            :aspect performance)
        :op2 (s23d / 演出-01
            :ARG0 s23p
            :manner (s23dj / 带队-01 :ARG0 s23p)
            :place (s23bd / 部队 :mod (s23qg / 全国) :mod (s23qd / 各地)
                :part-of? (s23zz / 学校))
            :aspect activity))
    :op3 (s23sh / 受到-01
        :ARG0 s23p
        :ARG1 (s23hy / 欢迎 :mod (热烈))
        :aspect performance))

# ::snt 24
# sentence level graph:
(and
    :op1 (s24d1 / 担任-01
        :ARG0 (s24p / person :refer-person 3rd :refer-number singular)
        :ARG1 (and
            :op1 (s24zs / 执委 :mod (s24yy / 资格 :mod (评审)) :mod (s24ys / 艺术 :mod (解放军)))
            :op2 (s24zm / 主任 :mod (s24fu / 副)))
        :aspect state)
    :op2 (s24d2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24pp / 评委 :mod (s24bs / 比赛 :mod (s24ym / 音乐) :mod (s24qg / 全国性)))
        :quant (很多)
        :aspect state)
    :op3 (s24x / 赴-01
        :ARG0 s24p
        :ARG1 (s24gw / 国外)
        :purpose (s24d3 / 担任-01
            :ARG0 s24p
            :ARG1 (s24pj / 评委 :mod (s24gg / 大赛 :mod (s24gm / 管乐) :mod (s24ig / 国际)))
            :aspect state)
        :aspect performance)
    :op4 (s24p2 / 聘-01
        :ARG0 (s24gv / government-organization :name (s24gvn / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24cw / 常委 :part-of (s24cc / 委员会 :mod (s24ed / 教育) :mod (s24ar / 艺术) :mod (s24qz / 全国)))
        :temporal (s24dy / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(and
    :op1 (implicit-predicate)
    :op2 (identity-91
        :ARG1 (s25p / individual-person :name (s25n / name :op1 "于海"))
        :ARG2 (s25j / 教授 :mod (s25zj / 兼职) :topic (s25u / 大学 :quant (十余所) :mod (s25bj / 北京 :mod (s25dx / 大学)))
        :aspect state)
    :op3 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (and
            :op1 (s25nc / 节 :mod (s25nn / 南昌) :mod (s25gj / 国际) :mod (s25jy / 军乐))
            :op2 (s25sh / 节 :mod (s25sh2 / 上海) :mod (s25gy / 管乐))
            :op3 (s25xl / 夏令营 :mod (s25qd / 青岛) :mod (s25qs / 青少年) :mod (s25gy2 / 管乐)))
        :aspect performance)
    :op4 (s25d / 担任-01
        :ARG0 s25p
        :ARG1 (s25zd / 总监 :mod (s25ya / 艺术))
        :aspect performance))

# ::snt 26
# sentence level graph:
(consecutive
    :op1 (s26d / 当选-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "于海"))
        :ARG1 (s26m / 委员 :mod (s26pl / 政协 :mod (s26q / 全国)) :ord (ordinal-entity :value 11))
        :temporal (s26y / date-entity :year 2008)
        :aspect performance)
    :op2 (and
        :op1 (s26j / 进入-01
            :ARG0 s26p
            :ARG1 (s26zj / 政界)
            :aspect performance)
        :op2 (s26c2 / 参政-01 :ARG0 s26p :aspect activity))
    :op3 (s26l / 连任-01
        :ARG0 s26p
        :ARG1 (s26w / 委员)
        :temporal (s26x / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(提出-01
    :ARG0 (s27p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s27a / 提案 :topic (s27l / 立法-01 :ARG1 (s27g / 国歌)))
    :place (s27sh / 上 :op1 (s27hy / 会议 :mod (s27pz / 政协 :mod (s27qq / 全国))))
    :duration (s27dd / temporal-quantity :quant 10 :unit (s27u / 年))
    :temporal (s27h / 后
        :op1 (s27r / 当选-01
            :ARG0 s27p
            :ARG1 (s27m / 委员 :mod (s27pp / 政协 :mod (s27qg / 全国)))
            :temporal (s27y / date-entity :year 2008)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(表示-01
    :ARG0 (s28p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28l / 乱象 :quant (一些)
            :example (and
                :op1 (s28g / 改变-01 :ARG1 (s28sp / 速度 :part-of (s28gg / 国歌)) :ARG2 (s28qx / 情绪 :part-of (s28gg2 / 国歌)))
                :op2 (s28xx / 嬉笑-00 :temporal (s28sz / 时 :op1 (s28yc / 演唱-01 :ARG1 (s28gy / 国歌))))
                :op3 (s28dz / 打闹-00)
                :op4 (s28bp / 播放-01 :ARG1 (s28gy2 / 国歌)
                    :place (s28hs / 活动 :mod (and :op1 (s28hs1 / 婚丧) :op2 (s28hs2 / 商业))))))
        :aspect performance)
    :place (s28hy / 上 :op1 (s28hh / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(作出-01
    :ARG0 (s29p / 人 :quant (一些))
    :ARG1 (s29a / 行为
        :mod (and :op1 (s29b / 尊重-01 :polarity - :ARG1 (s29n / 国歌) :aspect state)
                  :op2 (s29c / 亵渎-00 :ARG1 s29n :aspect performance)
                  :op3 (s29d / 侮辱-01 :ARG1 s29n :aspect performance))
        :example (s29e / 篡改-01
            :ARG0 (s29q / 人 :quant (一些))
            :ARG1 s29n
            :end-state (s29x / and :op1 (s29xa / 歌 :mod (二奶)) :op2 (s29xb / 歌 :mod (炒股)))
            :aspect performance))
    :aspect performance)

# ::snt 30
# sentence level graph:
(and
    :op1 (s30j / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30bz / 变动 :quant (几次))
        :temporal (s30ls / 历史)
        :aspect performance)
    :op2 (s30t / 统一-01
        :ARG1 (s30bp / 版本 :mod (s30lp / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30t2 / 统一-01
        :ARG1 (s30bl / 标准)
        :polarity -
        :place (s30fa / 方面 :mod (and :op1 (s30cz / 唱奏-00 :ARG1 (s30sd / 速度)) :op2 (s30ld / 力度)))
        :aspect state))

# ::snt 31
# sentence level graph:
(and
    :op1 (s31k / 看到-01
        :ARG0 (s31p / individual-person :name (s31n / name :op1 "于海"))
        :ARG1 (s31f / 发现-01
            :ARG0 (s31o / 音乐家 :quant 1 :unit (位) :age 70 :mod (老))
            :ARG1 (s31nw / 新闻
                :topic (s31ver / 版本 :mod (国歌) :mod (曲谱)
                    :ARG1-of (s31yy / 引用-01 :ARG0 (s31md / 媒体 :mod (报道)))
                    :ARG2-of (s31ce / 错误 :quant (几十))))
            :aspect performance)
        :temporal (s31dd / date-entity :year 2017 :month 6)
        :aspect performance)
    :op2 (s31bz / 表示-01
        :ARG0 s31p
        :ARG1 (s31yg / 应该-01
            :polarity -
            :ARG1 (s31xx / 现象 :mod (这些))
            :mod (太)
            :aspect state)
        :aspect performance))

# ::snt 32
# sentence level graph:
(表示-01
    :ARG0 (s32p / individual-person :name (s32n / name :op1 "他"))
    :ARG1 (s32c / 存在-01
        :ARG0 (s32ye / 意识 :mod (教育) :possessor (s32gy / 国歌))
        :ARG1 (s32wt / 问题)
        :aspect state)
    :temporal (s32sh / 时
        :op1 (s32fb / 发表-01
            :ARG0 s32p
            :ARG1 (s32wz / 文章)
            :place (s32np / newspaper :name (s32npn / name :op1 "《" :op2 "中国" :op3 "艺术" :op4 "报" :op5 "》"))
            :aspect performance))
    :aspect performance)

# ::snt 33
# sentence level graph:
(have-reason-91
    :ARG1 (s33l / 立法-01
        :ARG0 (s33p / individual-person :name (s33n / name :op1 "于海"))
        :ARG1 (s33pr / 保护-01 :ARG0 (s33lw / 法律) :ARG1 (s33g / 国歌))
        :aspect process)
    :ARG2 (s33r / 认为-01
        :ARG0 s33p
        :ARG1 (s33a / and
            :op1 (s33i / identity-91
                :ARG1 s33g
                :ARG2 (s33q / and
                    :op1 (s33q1 / 声音 :mod (国家) :ord (ordinal-entity :value 1))
                    :op2 (s33q2 / 标志 :possessor (s33q3 / 声音 :mod (国家))))
                :aspect state)
            :op2 (s33x / 受到-01 :ARG0 s33g :ARG1 s33pr :aspect performance))
        :aspect performance))

# ::snt 34
# sentence level graph:
(希望-02
    :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34r / 反映-01
        :ARG0 (s34l / 立法-01 :ARG0 s34p :aspect process)
        :ARG1 (s34x / and
            :op1 (s34m / 精神 :mod (民族))
            :op2 (s34c / 主义 :mod (爱国))
            :op3 (s34g / 故事 :mod (中国))
            :ARG1-of (s34v / 渗透-01 :ARG0 (s34gw / 国歌) :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(通过-01
    :ARG0 (s35m / 会议
        :ord (ordinal-entity :value 3)
        :mod (全体)
        :part-of (s35c / 会议
            :ord (ordinal-entity :value 29)
            :part-of (s35o / 委员会
                :mod (常务)
                :part-of (s35d / 大会
                    :mod (代表)
                    :mod (人民)
                    :mod (全国)
                    :ord (ordinal-entity :value 12)))))
    :ARG1 (s35l / law :name (s35n / name :op1 "《" :op2 "中华" :op3 "人民" :op4 "共和国" :op5 "国歌" :op6 "法" :op7 "》"))
    :manner (s35bj / 表决-01 :ARG0 s35m :ARG1 s35l :aspect performance)
    :temporal (s35t / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(写下-01
    :ARG0 (s36p / individual-person :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :topic (s36a / and
            :op1 (exist-91
                :ARG1 (s36k / 国歌)
                :ARG2 (s36l / 故事 :mod (中国))
                :aspect state)
            :op2 (exist-91
                :ARG1 s36k
                :ARG2 (s36m / 精神 :mod (民族))
                :aspect state)
            :op3 (喝彩-00
                :ARG0 (s36w / person :refer-person 1st :refer-number non-singular)
                :ARG1 (s36li / 立法-01 :ARG1 s36k :aspect performance)
                :aspect performance)))
    :temporal (s36af / 后
        :op1 (s36s / 宣布-01
            :ARG1 (s36t / 通过-01 :ARG1 (s36lw / 法 :mod (国歌)) :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 37
# sentence level graph:
(呼吁-01
    :ARG0 (s37p / individual-person :name (s37n / name :op1 "于海"))
    :ARG2 (s37r / 让-02
        :ARG0 s37p
        :ARG1 (s37k / 孩子 :quant (很多))
        :ARG2 (s37x / 喜欢-01 :ARG0 s37k :ARG1 (s37a / 艺术 :mod (管乐)) :aspect state)
        :aspect state)
    :place (s37hy / 上 :op1 (s37h / 会))
    :aspect performance)

# ::snt 38
# sentence level graph:
(and
    :op1 (s38h / 获评-00
        :ARG1 (s38p / individual-person :name (s38pn / name :op1 "于海"))
        :ARG2 (s38q / 青年 :mod (杰出) :mod (北京) :ord (ordinal-entity :value 4))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38e / 评选-01
        :ARG0 (s38n / newspaper :name (s38nn / name :op1 "《" :op2 "音乐" :op3 "周报" :op4 "》"))
        :ARG1 (s38j / 人物 :mod (年度) :mod (音乐) :mod (中国))
        :ARG2 s38p
        :temporal (s38y / date-entity :year 2009)
        :aspect performance))

# ::snt 39
# sentence level graph:
(授予-01
    :ARG0 (s39m / military :name (s39mn / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39a / and
        :op1 (s39ms / 名师 :mod (德艺双馨))
        :op2 (s39n / 名家))
    :ARG2 (s39p / individual-person :name (s39pn / name :op1 "于海"))
    :temporal (s39t / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(and
    :op1 (s40p / 评价-01
        :ARG0 (s40n / newspaper
            :name (s40nn / name :op1 "《" :op2 "解放军报" :op3 "》")
            :ARG1-of (s40c / 出版-01 :temporal (s40d / date-entity :year 1995 :month 11 :day 20) :aspect performance))
        :ARG1 (s40g / individual-person :name (s40gn / name :op1 "于海"))
        :topic (s40t / 指挥 :mod (s40y / 青年 :mod (军中) :ord (ordinal-entity :value 1)))
        :aspect performance)
    :op2 (s40s / 称-02
        :ARG0 s40n
        :ARG1 (s40ct / and
            :op1 (s40f / 朴实-01 :ARG1 (s40mv / 动作 :mod (指挥)) :aspect state)
            :op2 (s40k / 大方-01 :ARG1 s40mv :aspect state)
            :op3 (s40l / 严谨-01 :ARG1 s40mv :aspect state)
            :op4 (s40b / 闪烁-01
                :ARG0 (s40bd / 点)
                :ARG1 (s40ht / and
                    :op1 (s40ht2 / 活力 :mod (生命))
                    :op2 (s40gl / 光彩 :mod (生命)))
                :aspect state)))
        :aspect performance)
    :op3 (s40w / 誉为-01
        :ARG0 (s40jy / 界 :mod (乐评))
        :ARG1 s40g
        :ARG2 (s40zx / 指挥家 :mod (军旅) :mod (国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1g)
               (s1g :before s1k)
               (document-creation-time :before s2r)
               (s2r :before s2r2)
               (document-creation-time :before s3y3)
               (document-creation-time :before s4d)
               (s4k :overlap s4d)
               (document-creation-time :before s5t)
               (s5t :before s5f)
               (document-creation-time :before s6c)
               (s6c :before s6g)
               (document-creation-time :before s7p)
               (s7p :before s7k)
               (document-creation-time :before s8x)
               (document-creation-time :before s8j)
               (document-creation-time :before s9x)
               (s9x :before s9b)
               (document-creation-time :before s10l)
               (document-creation-time :before s10t)
               (document-creation-time :before s11z)
               (document-creation-time :before s12r)
               (document-creation-time :before s12j)
               (document-creation-time :before s13t)
               (s13t :before s13k)
               (document-creation-time :before s14k)
               (document-creation-time :before s15tt)
               (document-creation-time :before s16j)
               (document-creation-time :before s17l)
               (document-creation-time :before s18m)
               (document-creation-time :before s19t)
               (document-creation-time :before s20r)
               (s20r :before s20c)
               (document-creation-time :before s21z)
               (document-creation-time :before s22j)
               (document-creation-time :before s23f)
               (document-creation-time :before s24d1)
               (document-creation-time :before s25c)
               (document-creation-time :before s26d)
               (document-creation-time :before s27t)
               (document-creation-time :before s28b)
               (document-creation-time :before s29z)
               (document-creation-time :before s30j)
               (document-creation-time :before s31k)
               (document-creation-time :before s32fb)
               (document-creation-time :before s33l)
               (document-creation-time :before s34r)
               (document-creation-time :before s35t)
               (document-creation-time :before s36x)
               (document-creation-time :before s37h)
               (document-creation-time :before s38h)
               (document-creation-time :before s39s)
               (document-creation-time :before s40p)
               (s35t :overlap s36s)
               (s40d :contained s40c))
    :modal ((root :modal author)
            (author :full-affirmative s1g) (author :full-affirmative s1k)
            (author :full-affirmative s2r) (author :full-affirmative s2r2)
            (author :full-affirmative s3i) (author :full-affirmative s3y3) (author :full-affirmative s3f)
            (author :full-affirmative s4k) (author :full-affirmative s4d) (author :full-affirmative s4z)
            (author :full-affirmative s5t) (author :full-affirmative s5r) (author :full-affirmative s5f)
            (author :full-affirmative s6c) (author :full-affirmative s6g) (author :full-affirmative s6x)
            (author :full-affirmative s7p) (author :full-affirmative s7k) (author :full-affirmative s7z)
            (author :neutral-affirmative s7y)
            (author :full-affirmative s8x) (author :full-affirmative s8l) (author :full-affirmative s8mz) (author :full-affirmative s8j)
            (author :full-affirmative s9x) (author :full-affirmative s9b) (author :full-affirmative s9c)
            (author :full-affirmative s10l) (author :full-affirmative s10t)
            (author :full-affirmative s11z) (author :full-affirmative s11h)
            (author :full-affirmative s12r) (author :full-affirmative s12d) (author :full-affirmative s12k)
            (author :full-affirmative s12h) (author :full-affirmative s12j) (author :full-affirmative s12ti)
            (author :full-affirmative s12ky)
            (author :full-affirmative s13t) (author :full-affirmative s13k)
            (author :full-affirmative s14kai) (author :full-affirmative s14x) (author :full-affirmative s14k)
            (author :full-affirmative s15jc) (author :full-affirmative s15l)
            (author :full-affirmative s16f) (author :full-affirmative s16x) (author :full-affirmative s16j)
            (author :full-affirmative s17hv) (author :full-affirmative s17l) (author :full-affirmative s17y) (author :full-affirmative s17ch)
            (author :full-affirmative s18m) (author :full-affirmative s18f)
            (author :full-affirmative s19t) (author :full-affirmative s19j) (author :full-affirmative s19x)
            (author :full-affirmative s20r) (author :full-affirmative s20c) (author :full-affirmative s20d)
            (author :full-affirmative s21z) (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f) (author :full-affirmative s23ju) (author :full-affirmative s23d) (author :full-affirmative s23sh)
            (author :full-affirmative s24d1) (author :full-affirmative s24d2) (author :full-affirmative s24x) (author :full-affirmative s24p2)
            (author :full-affirmative s25c) (author :full-affirmative s25d)
            (author :full-affirmative s26d) (author :full-affirmative s26j) (author :full-affirmative s26c2) (author :full-affirmative s26l)
            (author :full-affirmative s27t) (author :full-affirmative s27r)
            (author :full-affirmative s28b) (author :full-affirmative s28c)
            (author :full-affirmative s29z) (author :full-affirmative s29e)
            (author :full-affirmative s30j) (author :full-affirmative s30t) (author :full-affirmative s30t2)
            (author :full-affirmative s31k) (author :full-affirmative s31f) (author :full-affirmative s31bz) (author :full-affirmative s31yg)
            (author :full-affirmative s32c) (author :full-affirmative s32fb)
            (author :full-affirmative s33l) (author :full-affirmative s33r) (author :full-affirmative s33x)
            (author :full-affirmative s34r) (author :full-affirmative s34l)
            (author :full-affirmative s35t) (author :full-affirmative s35bj)
            (author :full-affirmative s36x) (author :full-affirmative s36s) (author :full-affirmative s36t)
            (author :full-affirmative s37h) (author :full-affirmative s37r) (author :full-affirmative s37x)
            (author :full-affirmative s38h) (author :full-affirmative s38e)
            (author :full-affirmative s39s)
            (author :full-affirmative s40p) (author :full-affirmative s40s) (author :full-affirmative s40w)
            (author :full-negative s10l) (author :full-negative s12r) (author :full-negative s15jc)
            (author :full-negative s20d) (author :full-negative s29b) (author :full-negative s31yg))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7q)
            (s7q :same-entity s8p)
            (s8p :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s21p)
            (s21p :same-entity s22p)
            (s22p :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s31p)
            (s31p :same-entity s32p)
            (s32p :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s39p)
            (s39p :same-entity s40g))
    :coref-note ())

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1c / consecutive
    :op1 (s1b / 毕业-01
        :aspect performance
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "于海")
            :source (s1ci / city
                :name (s1cn / name :op1 "日照")
                :place (s1pr / province :name (s1pn / name :op1 "山东")))
            :ARG1-of (s1id / identity-91
                :aspect state
                :ARG2 (s1zh / 指挥家
                    :mod (s1co / country :name (s1con / name :op1 "中华" :op2 "人民" :op3 "共和国"))
                    :mod (军旅)
                    :mod (s1r / 军衔 :mod (少将) :mod (陆军)))))
        :ARG1 (s1and / and
            :op1 (s1sc / school :name (s1scn / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u / university :name (s1un / name :op1 "北京" :op2 "大学"))))
    :op2 (s1k / 考入-01
        :aspect performance
        :ARG0 s1p
        :ARG1 (s1m / military :name (s1mn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1y / date-entity :year 1970)))

# ::snt 2
# sentence level graph:
(s2c / consecutive
    :op1 (s2a / 任-01
        :aspect state
        :ARG0 (s2p / individual-person :name (s2n / name :op1 "于海"))
        :ARG1 (s2and / and
            :op1 (s2yz / 演奏员 :part-of (s2mb / military :name (s2mn / name :op1 "解放军" :op2 "军乐团")))
            :op2 (s2zh / 指挥)
            :op3 (s2dz / 队长 :mod (乐队))
            :op4 (s2fz / 团长 :mod (副))
            :op5 (s2tz / 团长 :part-of s2mb))
        :temporal (s2j / 间 :op1 (and :op1 (date-entity :year 1990) :op2 (date-entity :year 2011 :month 7))))
    :op2 (s2b / 任-01
        :aspect state
        :ARG0 s2p
        :ARG1 (s2zj / 总监 :mod (音乐) :part-of s2mb)
        :temporal (s2x / 现在)))

# ::snt 3
# sentence level graph:
(s3c / and
    :op1 (s3i / identity-91
        :aspect state
        :ARG1 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3and / and
            :op1 (s3w1 / 委员 :mod (政协) :mod (全国) :ord (ordinal-entity :value 11))
            :op2 (s3w2 / 委员 :mod (政协) :mod (全国) :ord (ordinal-entity :value 12))
            :op3 (s3w3 / 委员 :mod (文联) :mod (全国))
            :op4 (s3w4 / 主席 :mod (学会) :mod (管乐))
            :op5 (s3w5 / 理事 :mod (协会) :mod (音乐家))))
    :op2 (s3x / 享受-01
        :aspect state
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (政府)
            :mod (特殊)
            :ARG1-of (s3f / 颁发-01
                :aspect performance
                :ARG0 (s3g / government-organization :name (s3gn / name :op1 "国务院"))))))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91
    :aspect state
    :ARG1 (s4z / 知名-01
        :aspect state
        :ARG0 (s4p / individual-person :name (s4n / name :op1 "于海")))
    :ARG2 (s4d / 担任-01
        :aspect performance
        :ARG0 s4p
        :ARG1 (s4zh / 指挥-01
            :aspect activity
            :ARG1 (s4y / 演奏-01
                :aspect activity
                :ARG1 (s4gq / 国歌)))
        :frequency (s4c / 次 :quant (很多))
        :place (s4hd / 活动 :mod (庆典) :mod (重大) :mod (国家))))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5a / 当选-01
        :aspect performance
        :ARG0 (s5p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5w / 委员 :mod (政协) :mod (全国))
        :temporal (s5h / 后 :op1 (s5y / date-entity :year 2008)))
    :op2 (s5and / and
        :op1 (s5t / 提出-01
            :aspect performance
            :ARG0 s5p
            :ARG1 (s5tp / 提案
                :topic (s5l / 立法-01
                    :aspect process
                    :ARG1 (s5g / 国歌)))
            :duration (s5d / temporal-quantity :quant 10 :unit (年))
            :place (s5m / 会议 :mod (政协) :mod (全国)))
        :op2 (s5cc / 成为-01
            :aspect performance
            :ARG0 s5p
            :ARG1 (s5r / 人
                :mod (主要)
                :ARG0-of (s5jy / 建议-01
                    :aspect performance
                    :ARG1 s5l)))))

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6a / 出生-01
        :aspect performance
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6ci / city
            :name (s6cn / name :op1 "日照")
            :place (s6pr / province :name (s6pn / name :op1 "山东"))))
    :op2 (s6b / 成长-01
        :aspect activity
        :ARG0 s6p
        :place (s6g / city :name (s6gn / name :op1 "高密")))
    :op3 (s6e / 喜欢-01
        :aspect state
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 时 :mod (小))))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7j / 参加-01
        :aspect performance
        :ARG0 (s7p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7q / 队 :mod (宣传) :mod (学校))
        :temporal (s7t / 时
            :op1 (and
                :op1 (年级 :mod (小学) :ord (ordinal-entity :value 3))
                :op2 (年级 :mod (小学) :ord (ordinal-entity :value 4)))))
    :op2 (s7k / 开始-01
        :aspect performance
        :ARG0 s7p
        :ARG1 (s7z / 自学-01
            :aspect activity
            :ARG0 s7p
            :ARG1 (s7yq / 乐器
                :mod (民族)
                :example (and :op1 (竹笛) :op2 (口琴) :op3 (二胡) :op4 (等)))))
    :op3 (s7d / 演奏-01
        :aspect activity
        :ARG0 s7p
        :instrument (s7yq2 / 乐器 :mod (一些))
        :ARG1 (and :op1 (语录歌) :op2 (片段 :mod (样板戏)))
        :temporal (s7dt / 当时)))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8and / and
        :op1 (s8x / 学习-01
            :aspect activity
            :ARG0 (s8p / person :refer-person 3rd :refer-number singular)
            :ARG1 (s8y / 音乐)
            :temporal (s8t0 / 幼年)
            :manner (s8mo / 摸索-01
                :aspect activity
                :ARG0 s8p))
        :op2 (s8l / 了解-02
            :aspect state
            :ARG0 s8p
            :ARG1 s8y))
    :op2 (s8z / 尽显-00
        :aspect performance
        :ARG1 (s8tal / 天赋 :mod (音乐) :possessor s8p)
        :temporal (s8zh / 之后)))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 虚报-01
        :aspect performance
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age 13)
        :ARG1 (s9nl / 年龄)
        :temporal (s9d / 底 :part-of (s9y / date-entity :year 1968)))
    :op2 (s9b / 报名-01
        :aspect performance
        :ARG0 s9p
        :ARG1 (s9c2 / 参加-01
            :aspect performance
            :ARG0 s9p
            :ARG1 (s9m / military :name (s9mn / name :op1 "工程兵")))))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-01
        :aspect performance
        :ARG1 (s10and / and
            :op1 (s10tj / 体检-01
                :aspect performance
                :ARG0 (s10p / person :refer-person 3rd :refer-number singular))
            :op2 (s10zs / 政审-00
                :aspect performance
                :ARG1 s10p))
        :mod (全部))
    :ARG2 (s10l / have-reason-91
        :aspect state
        :ARG1 (s10lu / 录取-01
            :aspect performance
            :polarity -
            :ARG1 s10p)
        :ARG2 (s10y / 要求-02
            :aspect state
            :ARG1 (s10nl / 年龄))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11z / 招生-01
        :aspect performance
        :ARG0 (s11m / military :name (s11mn / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11sd / province :name (s11sn / name :op1 "山东"))
        :temporal (s11t / date-entity :year 1969 :month 10))
    :op2 (s11h / have-91
        :aspect state
        :ARG1 (s11g / city :name (s11gn / name :op1 "高密") :mod (整个))
        :ARG2 (s11q / 名额 :quant 8 :unit (个))))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / have-reason-91
        :aspect state
        :ARG1 (s12j / 入选-01
            :aspect performance
            :polarity -
            :ARG0 (s12p / individual-person :name (s12n / name :op1 "于海")))
        :ARG2 (s12d / 导致-01
            :aspect performance
            :ARG0 (s12k / 咳嗽-01
                :aspect performance
                :ARG0 s12p)
            :ARG1 (s12h / have-91
                :aspect state
                :ARG1 (s12fb / 肺部)
                :ARG2 (s12jh / 钙化点))))
    :ARG2 (s12x / have-reason-91
        :aspect state
        :ARG1 (s12a / 接到-01
            :aspect performance
            :ARG0 s12p
            :ARG1 (s12tz / 通知-01
                :aspect performance
                :ARG1 (s12rang / 让-02
                    :aspect state
                    :ARG1 s12p
                    :ARG2 (s12tj / 体检-01
                        :aspect performance
                        :ARG0 s12p
                        :mod (再次))))
            :temporal (后 :op1 (temporal-quantity :quant (数) :unit (天))))
        :ARG2 (s12kc / 空缺-01
            :aspect state
            :ARG0 (s12mz / 名额 :quant 1 :unit (个))
            :place (s12lx / 县 :mod (临)))))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 通过-01
        :aspect performance
        :ARG0 (s13p / person
            :refer-person 3rd
            :refer-number singular
            :age (未满 :op1 (temporal-quantity :quant 15 :unit (岁))))
        :ARG1 (s13tj / 体检-01
            :aspect performance
            :ARG0 s13p)
        :temporal (s13h / 后来))
    :op2 (s13k / 凭借-01
        :aspect performance
        :ARG0 s13p
        :ARG1 (and :op1 (努力) :op2 (天赋 :possessor s13p)))
    :op3 (s13c / 考入-01
        :aspect performance
        :ARG0 s13p
        :ARG1 (s13m / military :name (s13mn / name :op1 "解放军" :op2 "军乐团"))
        :mod (成功)))

# ::snt 14
# sentence level graph:
(s14s / 开始-01
    :aspect performance
    :ARG0 (s14p / individual-person :name (s14n / name :op1 "于海"))
    :ARG1 (s14x / 学习-01
        :aspect activity
        :ARG0 s14p
        :ARG1 (s14y / 音乐))
    :mod (才)
    :mod (正式)
    :temporal (s14z / 之后
        :op1 (s14k / 考入-01
            :aspect performance
            :ARG0 s14p
            :ARG1 (s14m / military :name (s14mn / name :op1 "解放军" :op2 "军乐团")))))

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :aspect performance
    :polarity -
    :ARG0 (s15p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s15y / 乐器 :mod (西洋))
    :mod (完全)
    :temporal (s15z / 之前
        :op1 (s15l / 离开-01
            :aspect performance
            :ARG0 s15p
            :ARG1 (s15h / 家乡))))

# ::snt 16
# sentence level graph:
(s16a / 分配-01
    :aspect performance
    :ARG0 (s16t / 老师)
    :ARG1 (s16p / person :refer-person 3rd :refer-number singular)
    :ARG2 (s16b / 吹奏-01
        :aspect activity
        :ARG0 s16p
        :ARG1 (s16d / 单簧管))
    :temporal (s16z / 后
        :op1 (s16j / 进入-01
            :aspect performance
            :ARG0 s16p
            :ARG1 (s16m / military :name (s16mn / name :op1 "军乐团")))))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17r / have-reason-91
        :aspect state
        :ARG1 (s17h / have-91
            :aspect state
            :ARG1 (s17xy / 学员
                :part-of (s17m / military :name (s17mn / name :op1 "解放军" :op2 "军乐团")))
            :ARG2 (s17t / 时间
                :mod (专业)
                :mod (学习)
                :quant (不到 :op1 (s17q / temporal-quantity :quant 1 :unit (小时)))))
        :ARG2 (s17c / 处于-01
            :aspect state
            :ARG1 (s17sy / 时期
                :mod (大革命 :mod (文化))
                :temporal (s17dq / 当年))))
    :ARG2 (and
        :op1 (s17u / 利用-01
            :aspect activity
            :ARG0 (s17p / person :refer-person 3rd :refer-number singular)
            :ARG1 (s17sj / 时间 :ARG1-of (s17xx / 休息-01
                :aspect activity
                :ARG0 (s17r2 / 人 :mod (别人))))
            :mod (也)
            :purpose (s17lx / 练习-01
                :aspect activity
                :ARG0 s17p
                :ARG1 (s17dl / 单簧管)
                :manner (偷偷)))
        :op2 (s17xl / 学习-01
            :aspect activity
            :ARG0 s17p
            :ARG1 (and
                :op1 (视唱)
                :op2 (练耳)
                :op3 (s17lly / 理论 :mod (音乐))))))

# ::snt 18
# sentence level graph:
(s18a / 掌握-01
    :aspect performance
    :ARG0 (s18p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领 :topic (乐器 :mod (西洋)))
    :manner (s18k / 凭借-01
        :aspect performance
        :ARG0 s18p
        :ARG1 (and :op1 (勤奋) :op2 (悟性))))

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19t / 脱颖而出-00
        :aspect performance
        :ARG0 (s19p / individual-person :name (s19n / name :op1 "于海"))
        :temporal (s19z / 中
            :op1 (s19k / 考核 :temporal (s19w / 之后))))
    :op2 (s19j / 进入-01
        :aspect performance
        :ARG0 s19p
        :ARG1 (s19st / 阶段
            :mod (学习)
            :mod (院校)
            :mod (正规)
            :mod (紧张))
        :temporal (s19zh / 之后)))

# ::snt 20
# sentence level graph:
(s20c / consecutive
    :op1 (s20a / 任-01
        :aspect performance
        :ARG0 (s20p / individual-person :name (s20n / name :op1 "于海"))
        :ARG1 (s20and / and
            :op1 (s20y / 演奏员 :part-of (s20m / military :name (s20mn / name :op1 "解放军" :op2 "军乐团")))
            :op2 (s20z / 指挥)
            :op3 (s20d / 队长 :mod (乐队))
            :op4 (s20f / 团长 :mod (副)))
        :mod (先后)
        :temporal (s20j / 间
            :op1 (and
                :op1 (date-entity :year 1990)
                :op2 (date-entity :year 2003 :month 3))))
    :op2 (s20c2 / 出任-01
        :aspect performance
        :ARG0 s20p
        :ARG1 (s20t / 团长
            :part-of (s20mm / military :name (s20mmn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团")))
        :temporal (s20dt / date-entity :year 2003 :month 3))
    :op3 (s20x / 担任-01
        :aspect state
        :polarity -
        :ARG0 s20p
        :temporal (s20z2 / 至 :op1 (date-entity :year 2010 :month 7))))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 自办-01
        :aspect performance
        :ARG0 (s21p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s21x / 学会
            :mod (管乐)
            :part-of (s21ax / association :name (s21an / name :op1 "中国" :op2 "音乐家" :op3 "协会")))
        :temporal (s21y / date-entity :year 2004))
    :op2 (s21c / 推举-01
        :aspect performance
        :ARG1 s21p
        :ARG2 (s21z / 主席 :ord (ordinal-entity :value 1))))

# ::snt 22
# sentence level graph:
(s22b / 举办-01
    :aspect performance
    :ARG0 (s22p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s22e / 展演
        :mod (country :name (s22cn / name :op1 "中国"))
        :mod (非职业)
        :mod (优秀)
        :mod (管乐)
        :mod (团队)
        :ord (ordinal-entity :value 1))
    :temporal (s22y / 翌年))

# ::snt 23
# sentence level graph:
(s23c / consecutive
    :op1 (s23f / 放到-01
        :aspect performance
        :ARG0 (s23p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力 :quant (很多))
        :ARG2 (s23and / and
            :op1 (s23t / 推广-01
                :aspect activity
                :ARG1 (s23g / 管乐))
            :op2 (s23pu / 普及-01
                :aspect activity
                :ARG1 s23g))
        :temporal (s23h / 后 :op1 (date-entity :year 2010 :month 7)))
    :op2 (s23and2 / and
        :op1 (s23ju / 举办-01
            :aspect performance
            :ARG0 s23p
            :ARG1 (s23lz / 讲座
                :mod (普及)
                :mod (音乐)
                :place (s23gx / 高校 :mod (各大)))
            :mod (先后))
        :op2 (s23dx / 演出-01
            :aspect activity
            :ARG0 s23p
            :place (s23bd / 部队 :mod (全国) :mod (各地)))
        :op3 (s23sc / 受到-01
            :aspect performance
            :ARG1 (s23hy / 欢迎 :mod (热烈)))))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :aspect state
        :ARG0 (s24p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s24and / and
            :op1 (s24ss / 执委 :mod (资格 评审) :mod (艺术 系列))
            :op2 (s24zr / 主任 :mod (副))))
    :op2 (s24c / 担任-01
        :aspect state
        :ARG0 s24p
        :ARG1 (s24pj / 评委
            :mod (比赛)
            :mod (音乐)
            :mod (全国性)
            :quant (很多)))
    :op3 (s24d / 赴-01
        :aspect performance
        :ARG0 s24p
        :ARG1 (s24gw / 国外)
        :frequency (s24cc / 次 :quant (很多))
        :purpose (s24e / 担任-01
            :aspect state
            :ARG0 s24p
            :ARG1 (s24pg / 评委 :mod (大赛) :mod (管乐) :mod (国际))))
    :op4 (s24f / 聘-01
        :aspect performance
        :ARG0 (s24ed / government-organization :name (s24en / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24cg / 常委
            :part-of (s24cm / 委员会 :mod (教育) :mod (艺术) :mod (全国)))
        :temporal (s24y / date-entity :year 2010)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i / identity-91
        :aspect state
        :ARG1 (s25p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s25j / 教授
            :mod (兼职)
            :part-of (大学
                :quant (十余)
                :example (and
                    :op1 (university :name (s25un / name :op1 "北京" :op2 "大学"))
                    :op2 (university :name (s25un2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                    :op3 (school :name (s25sn / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                    :op4 (等)))))
    :op2 (s25c / 策划-01
        :aspect performance
        :ARG0 s25p
        :ARG1 (s25and / and
            :op1 (s25n / 节 :place (city :name (s25nn / name :op1 "南昌")) :mod (国际) :mod (军乐))
            :op2 (s25sh / 节 :place (city :name (s25sn2 / name :op1 "上海")) :mod (管乐))
            :op3 (s25xl / 夏令营 :place (city :name (s25qd / name :op1 "青岛")) :mod (青少年) :mod (管乐) :mod (中国))
            :op4 (s25hd / 活动 :mod (大型))))
    :op3 (s25d / 担任-01
        :aspect state
        :ARG0 s25p
        :ARG1 (s25zj / 总监 :mod (艺术))))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 当选-01
        :aspect performance
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员 :mod (政协) :mod (全国) :ord (ordinal-entity :value 11))
        :temporal (s26y / date-entity :year 2008))
    :op2 (s26c / 进入-01
        :aspect performance
        :ARG0 s26p
        :ARG1 (s26j / 政界)
        :temporal (s26t / 从此))
    :op3 (s26d / 参政-01
        :aspect activity
        :ARG0 s26p)
    :op4 (s26e / 连任-01
        :aspect performance
        :ARG0 s26p
        :temporal (s26f / date-entity :year 2013)))

# ::snt 27
# sentence level graph:
(s27c / consecutive
    :op1 (s27a / 当选-01
        :aspect performance
        :ARG0 (s27p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s27w / 委员 :mod (政协) :mod (全国))
        :temporal (s27h / 后 :op1 (s27y / date-entity :year 2008)))
    :op2 (s27t / 提出-01
        :aspect performance
        :ARG0 s27p
        :ARG1 (s27tp / 提案
            :topic (s27l / 立法-01
                :aspect process
                :ARG1 (s27g / 国歌)))
        :duration (s27d / temporal-quantity :quant 10 :unit (年))
        :place (s27m / 会议 :mod (政协) :mod (全国))))

# ::snt 28
# sentence level graph:
(s28r / 表示-01
    :aspect performance
    :ARG0 (s28p / person :refer-person 3rd :refer-number singular)
    :place (s28m / 会)
    :ARG1 (s28c / 出现-01
        :aspect performance
        :ARG0 (s28u / 使用-01
            :aspect state
            :ARG1 (s28gq / 国歌)
            :temporal (s28jn / 近年来))
        :ARG1 (s28x / 乱象
            :quant (一些)
            :example (and
                :op1 (s28g / 改变-01
                    :aspect performance
                    :ARG1 (and
                        :op1 (速度 :part-of s28gq)
                        :op2 (情绪 :part-of s28gq))
                    :mod (随意))
                :op2 (s28q / 嬉笑-00
                    :aspect activity
                    :temporal (s28sg / 时
                        :op1 (s28yy / 演唱-01
                            :aspect activity
                            :ARG1 s28gq)))
                :op3 (s28bb / 播放-01
                    :aspect activity
                    :ARG1 s28gq
                    :place (s28hh / 活动 :mod (婚丧) :mod (商业)))))))

# ::snt 29
# sentence level graph:
(s29a / 作出-01
    :aspect performance
    :ARG0 (s29p / 人 :quant (一些))
    :ARG1 (s29xb / 行为
        :mod (不尊重)
        :mod (亵渎)
        :mod (侮辱)
        :topic (s29gq / 国歌)
        :example (s29ct / 篡改-01
            :aspect performance
            :ARG0 s29p
            :ARG1 s29gq
            :end-state (and
                :op1 (歌 :mod (二奶))
                :op2 (歌 :mod (炒股))
                :op3 (等)))))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 经历-01
        :aspect performance
        :ARG0 (s30g / 国歌)
        :ARG1 (s30c / 变动-01
            :aspect performance
            :quant (几)
        )
        :temporal (s30h / 上 :op1 (历史)))
    :op2 (s30d / 统一-01
        :aspect state
        :polarity -
        :ARG1 (s30e / 版本 :mod (乐谱)))
    :op3 (s30f / 统一-01
        :aspect state
        :polarity -
        :ARG1 (s30k / 标准)
        :topic (and :op1 (速度 :mod (唱奏)) :op2 (力度))))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 看到-01
        :aspect performance
        :ARG0 (s31p / individual-person :name (s31n / name :op1 "于海"))
        :ARG1 (s31m / 音乐家
            :mod (老)
            :age (多 :op1 70)
            :ARG0-of (s31f / 发现-01
                :aspect performance
                :ARG1 (s31x / 新闻
                    :topic (s31v / 版本
                        :mod (曲谱)
                        :mod (国歌)
                        :ARG1-of (s31q / 引用-01
                            :aspect performance
                            :ARG0 (s31md / 媒体))
                        :ARG1-of (s31hm / have-mod-91
                            :aspect state
                            :ARG2 (s31er / 错误 :quant (几十))))))))
        :temporal (s31ti / 时
            :op1 (s31ti2 / 提交-01
                :aspect performance
                :ARG1 (s31cg / 草案 :topic (s31lf / law :name (s31lfn / name :op1 "《" :op2 "国歌法" :op3 "》")))
                :ARG2 (s31rw / government-organization :name (s31rn / name :op1 "全国" :op2 "人大" :op3 "常委会"))
                :purpose (s31cs / 初审-01
                    :aspect performance
                    :ARG1 s31cg))))
    :op2 (s31t / 表示-01
        :aspect performance
        :ARG0 s31p
        :ARG1 (应该-01
            :aspect state
            :polarity -
            :degree intensifier
            :ARG1 (现象 :mod (这些)))))

# ::snt 32
# sentence level graph:
(s32a / 表示-01
    :aspect performance
    :ARG0 (s32p / person :refer-person 3rd :refer-number singular)
    :mod (还)
    :ARG1 (s32c / 存在-01
        :aspect state
        :ARG1 (s32q / 问题
            :topic (s32e / 意识
                :mod (教育)
                :part-of (s32gq / 国歌)
                :mod (当时))))
    :temporal (s32t / 时
        :op1 (s32f / 发表-01
            :aspect performance
            :ARG0 s32p
            :ARG1 (s32wz / 文章)
            :place (newspaper :name (s32nn / name :op1 "中国" :op2 "艺术" :op3 "报")))))

# ::snt 33
# sentence level graph:
(s33r / have-reason-91
    :aspect state
    :ARG1 (s33l / 立法-01
        :aspect process
        :purpose (s33bh / 保护-01
            :aspect process
            :ARG1 (s33g / 国歌)))
    :ARG2 (s33c / 认为-01
        :aspect performance
        :ARG0 (s33p / individual-person :name (s33n / name :op1 "于海"))
        :ARG1 (s33and / and
            :op1 (s33i / identity-91
                :aspect state
                :ARG1 s33g
                :ARG2 (s33v / 声音 :mod (国家) :ord (ordinal-entity :value 1)))
            :op2 (s33rg / 受到-01
                :aspect state
                :ARG0 s33g
                :ARG1 (s33fb / 保护-01
                    :aspect state
                    :ARG0 (s33fl / 法律)
                    :ARG1 s33g)))))

# ::snt 34
# sentence level graph:
(s34a / 希望-02
    :aspect state
    :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34r / 反映-01
        :aspect performance
        :manner (s34lx / 通过-01
            :aspect process
            :ARG1 (s34lf / 立法-01 :aspect process))
        :ARG1 (s34and / and
            :op1 (s34m / 精神 :mod (民族))
            :op2 (s34ql / 情结 :mod (爱国) :mod (主义))
            :op3 (s34cs / 故事 :mod (中国))
            :ARG1-of (s34sp / 渗透-01
                :aspect performance
                :place (s34gg / 国歌)))))

# ::snt 35
# sentence level graph:
(s35t / 通过-01
    :aspect performance
    :ARG0 (s35m / 会议
        :ord (ordinal-entity :value 3)
        :mod (全体)
        :part-of (s35n / 会议
            :ord (ordinal-entity :value 29)
            :part-of (s35c / 委员会
                :mod (常务)
                :part-of (s35d / 大会
                    :ord (ordinal-entity :value 12)
                    :mod (全国)
                    :mod (人民)
                    :mod (代表)))))
    :ARG1 (s35l / law :name (s35ln / name :op1 "《" :op2 "中华" :op3 "人民" :op4 "共和国" :op5 "国歌" :op6 "法" :op7 "》"))
    :temporal (s35dt / date-entity :year 2017 :month 9 :day 1))

# ::snt 36
# sentence level graph:
(s36w / 写下-01
    :aspect performance
    :ARG0 (s36p / individual-person :name (s36n / name :op1 "于海"))
    :ARG1 (s36ga / and
        :op1 (s36h1 / have-91
            :aspect state
            :ARG1 (s36g / 国歌)
            :ARG2 (s36s1 / 故事 :mod (中国)))
        :op2 (s36h2 / have-91
            :aspect state
            :ARG1 s36g
            :ARG2 (s36s2 / 精神 :mod (民族)))
        :op3 (s36h3 / 喝彩-00
            :aspect performance
            :ARG0 s36p
            :ARG1 (s36lx / 立法-01
                :aspect performance
                :ARG1 (s36g3 / 国歌 :possessor (s36we / 我们)))
            :mod (终于)))
    :mod (也)
    :temporal (s36hou / 后
        :op1 (s36y / 宣布-01
            :aspect performance
            :ARG1 (s36t / 通过-01
                :aspect performance))))

# ::snt 37
# sentence level graph:
(s37r / 呼吁-01
    :aspect performance
    :ARG0 (s37p / individual-person :name (s37n / name :op1 "于海"))
    :place (s37m / 会)
    :mod (另外)
    :ARG2 (s37xl / 让-02
        :aspect state
        :ARG1 (s37k / 孩子 :quant (很多))
        :ARG2 (s37yy / 喜欢-01
            :aspect state
            :ARG0 s37k
            :ARG1 (s37ya / 艺术 :mod (管乐)))))

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 获评-00
        :aspect performance
        :ARG1 (s38p / individual-person :name (s38n / name :op1 "于海"))
        :ARG2 (s38t / 青年
            :mod (北京)
            :mod (杰出)
            :quant (十大)
            :ord (ordinal-entity :value 4))
        :temporal (s38y / date-entity :year 2000))
    :op2 (s38c / 评选-01
        :aspect performance
        :ARG0 (s38m / newspaper :name (s38mn / name :op1 "《" :op2 "音乐" :op3 "周报" :op4 "》"))
        :ARG1 (s38j / 人物
            :mod (年度)
            :mod (音乐)
            :mod (中国)
            :temporal (s38y2 / date-entity :year 2009))
        :ARG2 s38p))

# ::snt 39
# sentence level graph:
(s39a / 授予-01
    :aspect performance
    :ARG0 (s39o / military :name (s39on / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39t / 名家 :mod (名师) :mod (德艺双馨))
    :ARG2 (s39p / individual-person :name (s39n / name :op1 "于海"))
    :temporal (s39y / date-entity :year 2011))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40e / 评价-01
        :aspect performance
        :ARG0 (s40n / newspaper
            :name (s40nn / name :op1 "《" :op2 "解放军报" :op3 "》")
            :ARG1-of (s40cb / 出版-01
                :aspect performance
                :temporal (s40dt / date-entity :year 1995 :month 11 :day 20)))
        :ARG1 (s40p / individual-person :name (s40pn / name :op1 "于海"))
        :topic (s40tt / 指挥 :mod (军中) :mod (青年) :ord (ordinal-entity :value 1)))
    :op2 (s40c / 称-02
        :aspect performance
        :ARG0 s40n
        :ARG1 (s40d / and
            :op1 (朴实-01 :ARG1 (s40z / 动作 :mod (指挥)))
            :op2 (大方-01 :ARG1 s40z)
            :op3 (严谨-01 :ARG1 s40z)))
    :op3 (s40v / 誉为-01
        :aspect performance
        :ARG0 (s40yl / 乐评界)
        :ARG1 s40p
        :ARG2 (s40jf / 指挥家
            :mod (军旅)
            :mod (国内)
            :mod (人气)
            :mod (影响力))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
        (s1k :after s1b)
        (document-creation-time :before s1y)
        (s1y :overlap s1k)
        (document-creation-time :before s2a)
        (s2b :after s2a)
        (document-creation-time :overlap s2b)
        (document-creation-time :overlap s3i)
        (document-creation-time :overlap s3x)
        (document-creation-time :before s3f)
        (document-creation-time :overlap s4z)
        (document-creation-time :before s4d)
        (document-creation-time :before s4zh)
        (document-creation-time :before s4y)
        (document-creation-time :before s5a)
        (s5t :after s5a)
        (document-creation-time :before s5cc)
        (document-creation-time :before s5jy)
        (document-creation-time :overlap s5l)
        (document-creation-time :before s6a)
        (s6b :after s6a)
        (document-creation-time :before s6e)
        (document-creation-time :before s7j)
        (document-creation-time :before s7k)
        (document-creation-time :before s7z)
        (document-creation-time :before s7d)
        (document-creation-time :before s8x)
        (document-creation-time :before s8l)
        (document-creation-time :before s8z)
        (document-creation-time :before s9x)
        (document-creation-time :before s9b)
        (document-creation-time :before s9c2)
        (document-creation-time :before s10tj)
        (document-creation-time :before s10zs)
        (document-creation-time :before s10t)
        (document-creation-time :before s10lu)
        (document-creation-time :before s10y)
        (document-creation-time :before s11z)
        (document-creation-time :before s11h)
        (document-creation-time :before s12j)
        (document-creation-time :before s12k)
        (document-creation-time :before s12d)
        (document-creation-time :overlap s12h)
        (document-creation-time :before s12a)
        (document-creation-time :before s12tz)
        (document-creation-time :before s12tj)
        (document-creation-time :before s12rang)
        (document-creation-time :before s12kc)
        (document-creation-time :before s13t)
        (document-creation-time :before s13tj)
        (document-creation-time :before s13k)
        (document-creation-time :before s13c)
        (document-creation-time :before s14s)
        (document-creation-time :before s14x)
        (document-creation-time :before s14k)
        (document-creation-time :before s15j)
        (document-creation-time :before s15l)
        (document-creation-time :before s16a)
        (document-creation-time :before s16b)
        (document-creation-time :before s16j)
        (document-creation-time :before s17u)
        (document-creation-time :before s17lx)
        (document-creation-time :before s17xl)
        (document-creation-time :before s17xx)
        (document-creation-time :before s17c)
        (document-creation-time :overlap s17h)
        (document-creation-time :before s18a)
        (document-creation-time :before s18k)
        (document-creation-time :before s19t)
        (document-creation-time :before s19j)
        (document-creation-time :before s20a)
        (document-creation-time :before s20c2)
        (document-creation-time :before s20x)
        (document-creation-time :before s21b)
        (document-creation-time :before s21c)
        (document-creation-time :before s22b)
        (document-creation-time :before s23f)
        (document-creation-time :before s23t)
        (document-creation-time :before s23pu)
        (document-creation-time :before s23ju)
        (document-creation-time :before s23dx)
        (document-creation-time :before s23sc)
        (document-creation-time :before s24b)
        (document-creation-time :before s24c)
        (document-creation-time :before s24d)
        (document-creation-time :before s24e)
        (document-creation-time :before s24f)
        (document-creation-time :overlap s25i)
        (document-creation-time :before s25c)
        (document-creation-time :before s25d)
        (document-creation-time :before s26b)
        (document-creation-time :before s26c)
        (document-creation-time :before s26d)
        (document-creation-time :before s26e)
        (document-creation-time :before s27a)
        (document-creation-time :before s27t)
        (document-creation-time :before s28r)
        (document-creation-time :before s28c)
        (document-creation-time :before s28u)
        (document-creation-time :before s28g)
        (document-creation-time :before s28yy)
        (document-creation-time :before s28q)
        (document-creation-time :before s28bb)
        (document-creation-time :before s29a)
        (document-creation-time :before s29ct)
        (document-creation-time :before s30b)
        (document-creation-time :before s30c)
        (document-creation-time :overlap s30d)
        (document-creation-time :overlap s30f)
        (document-creation-time :before s31b)
        (document-creation-time :before s31f)
        (document-creation-time :before s31t)
        (document-creation-time :before s31ti2)
        (document-creation-time :before s31cs)
        (document-creation-time :before s32a)
        (document-creation-time :before s32f)
        (document-creation-time :overlap s32c)
        (document-creation-time :overlap s33l)
        (document-creation-time :before s33c)
        (document-creation-time :overlap s33rg)
        (document-creation-time :before s34a)
        (document-creation-time :before s34r)
        (document-creation-time :before s34lx)
        (document-creation-time :before s35t)
        (document-creation-time :before s36w)
        (document-creation-time :before s36y)
        (document-creation-time :before s36t)
        (document-creation-time :before s36h3)
        (document-creation-time :before s36lx)
        (document-creation-time :before s37r)
        (document-creation-time :before s37xl)
        (document-creation-time :before s38b)
        (document-creation-time :before s38c)
        (document-creation-time :before s39a)
        (document-creation-time :before s40e)
        (document-creation-time :before s40c)
        (document-creation-time :before s40v))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s1k)
        (author :full-affirmative s2a)
        (author :full-affirmative s2b)
        (author :full-affirmative s3i)
        (author :full-affirmative s3x)
        (author :full-affirmative s3f)
        (author :full-affirmative s4z)
        (author :full-affirmative s4d)
        (author :full-affirmative s4zh)
        (author :full-affirmative s4y)
        (author :full-affirmative s5a)
        (author :full-affirmative s5t)
        (author :full-affirmative s5cc)
        (author :full-affirmative s5jy)
        (author :full-affirmative s5l)
        (author :full-affirmative s6a)
        (author :full-affirmative s6b)
        (author :full-affirmative s6e)
        (author :full-affirmative s7j)
        (author :full-affirmative s7k)
        (author :full-affirmative s7z)
        (author :neutral-affirmative s7d)
        (author :full-affirmative s8x)
        (author :full-affirmative s8l)
        (author :full-affirmative s8z)
        (author :full-affirmative s9x)
        (author :full-affirmative s9b)
        (author :full-affirmative s9c2)
        (author :full-affirmative s10tj)
        (author :full-affirmative s10zs)
        (author :full-affirmative s10t)
        (author :full-negative s10lu)
        (author :full-affirmative s10y)
        (author :full-affirmative s11z)
        (author :full-affirmative s11h)
        (author :full-negative s12j)
        (author :full-affirmative s12k)
        (author :full-affirmative s12d)
        (author :full-affirmative s12h)
        (author :full-affirmative s12a)
        (author :full-affirmative s12tz)
        (author :full-affirmative s12tj)
        (author :full-affirmative s12rang)
        (author :full-affirmative s12kc)
        (author :full-affirmative s13t)
        (author :full-affirmative s13tj)
        (author :full-affirmative s13k)
        (author :full-affirmative s13c)
        (author :full-affirmative s14s)
        (author :full-affirmative s14x)
        (author :full-affirmative s14k)
        (author :full-negative s15j)
        (author :full-affirmative s15l)
        (author :full-affirmative s16a)
        (author :full-affirmative s16b)
        (author :full-affirmative s16j)
        (author :neutral-affirmative s17u)
        (author :full-affirmative s17lx)
        (author :full-affirmative s17xl)
        (author :full-affirmative s17xx)
        (author :full-affirmative s17c)
        (author :full-affirmative s17h)
        (author :full-affirmative s18a)
        (author :full-affirmative s18k)
        (author :full-affirmative s19t)
        (author :full-affirmative s19j)
        (author :full-affirmative s20a)
        (author :full-affirmative s20c2)
        (author :full-negative s20x)
        (author :full-affirmative s21b)
        (author :full-affirmative s21c)
        (author :full-affirmative s22b)
        (author :full-affirmative s23f)
        (author :full-affirmative s23t)
        (author :full-affirmative s23pu)
        (author :full-affirmative s23ju)
        (author :full-affirmative s23dx)
        (author :full-affirmative s23sc)
        (author :full-affirmative s24b)
        (author :full-affirmative s24c)
        (author :full-affirmative s24d)
        (author :full-affirmative s24e)
        (author :full-affirmative s24f)
        (author :full-affirmative s25i)
        (author :full-affirmative s25c)
        (author :full-affirmative s25d)
        (author :full-affirmative s26b)
        (author :full-affirmative s26c)
        (author :full-affirmative s26d)
        (author :full-affirmative s26e)
        (author :full-affirmative s27a)
        (author :full-affirmative s27t)
        (author :full-affirmative s28r)
        (author :full-affirmative s28c)
        (author :full-affirmative s28u)
        (author :full-affirmative s28g)
        (author :full-affirmative s28yy)
        (author :full-affirmative s28q)
        (author :full-affirmative s28bb)
        (author :full-affirmative s29a)
        (author :full-affirmative s29ct)
        (author :full-affirmative s30b)
        (author :full-affirmative s30c)
        (author :full-negative s30d)
        (author :full-negative s30f)
        (author :full-affirmative s31b)
        (author :full-affirmative s31f)
        (author :full-affirmative s31t)
        (author :full-affirmative s31ti2)
        (author :full-affirmative s31cs)
        (author :full-affirmative s32a)
        (author :full-affirmative s32f)
        (author :full-affirmative s32c)
        (author :full-affirmative s33l)
        (author :full-affirmative s33c)
        (author :partial-affirmative s33rg)
        (author :full-affirmative s34a)
        (author :full-affirmative s34r)
        (author :full-affirmative s34lx)
        (author :full-affirmative s35t)
        (author :full-affirmative s36w)
        (author :full-affirmative s36y)
        (author :full-affirmative s36t)
        (author :full-affirmative s36h3)
        (author :full-affirmative s36lx)
        (author :full-affirmative s37r)
        (author :neutral-affirmative s37xl)
        (author :full-affirmative s38b)
        (author :full-affirmative s38c)
        (author :full-affirmative s39a)
        (author :full-affirmative s40e)
        (author :full-affirmative s40c)
        (author :full-affirmative s40v))
    :coref ((s1p :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s4p)
        (s4p :same-entity s5p)
        (s5p :same-entity s6p)
        (s6p :same-entity s7p)
        (s7p :same-entity s8p)
        (s8p :same-entity s9p)
        (s9p :same-entity s10p)
        (s10p :same-entity s12p)
        (s12p :same-entity s13p)
        (s13p :same-entity s14p)
        (s14p :same-entity s15p)
        (s15p :same-entity s16p)
        (s16p :same-entity s17p)
        (s17p :same-entity s18p)
        (s18p :same-entity s19p)
        (s19p :same-entity s20p)
        (s20p :same-entity s21p)
        (s21p :same-entity s22p)
        (s22p :same-entity s23p)
        (s23p :same-entity s24p)
        (s24p :same-entity s25p)
        (s25p :same-entity s26p)
        (s26p :same-entity s27p)
        (s27p :same-entity s28p)
        (s28p :same-entity s31p)
        (s31p :same-entity s33p)
        (s33p :same-entity s34p)
        (s34p :same-entity s36p)
        (s36p :same-entity s37p)
        (s37p :same-entity s38p)
        (s38p :same-entity s39p)
        (s39p :same-entity s40p)
        (s4gq :same-entity s5g)
        (s5g :same-entity s27g)
        (s27g :same-entity s28gq)
        (s28gq :same-entity s29gq)
        (s29gq :same-entity s30g)
        (s30g :same-entity s33g)
        (s33g :same-entity s36g)
        (s31lf :same-entity s35l)
        (s5t :same-event s27t)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i5 / identity-91
        :ARG1 (s1i3 / individual-person
            :name (s1n4 / name
                :op1 "于海"))
        :ARG2 (s1x11 / 人
            :place (s1c2 / city
                :name (s1n3 / name
                    :op1 "日照")
                :place (s1p / province
                    :name (s1n2 / name
                        :op1 "山东"))))
        :aspect state)
    :op2 (s1i6 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x10 / 指挥家
            :ARG3-of (s1h3 / have-org-role-91
                :ARG2 (s1x12 / 军旅
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "中华"
                            :op2 "人民"
                            :op3 "共和国")))))
        :aspect state)
    :op3 (s1i7 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x6 / 指挥
            :mod (s1x7 / 国家)
            :mod (s1x8 / 一级))
        :aspect state)
    :op4 (s1i8 / implicit-predicate
        :ARG1 s1i3
        :ARG1 (s1x2 / 军衔
            :ARG1-of (s1i4 / identity-91
                :ARG2 (s1x3 / 少将
                    :mod (s1x4 / 陆军))))
        :aspect state)
    :op5 (s1x / 毕业-01
        :ARG0 s1i3
        :ARG1 (s1a2 / and
            :op1 (s1u / university
                :name (s1n5 / name
                    :op1 "中央"
                    :op2 "音乐"
                    :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name
                    :op1 "北京"
                    :op2 "大学")))
        :aspect performance)
    :op6 (s1x5 / 考入-01
        :ARG0 s1i3
        :ARG1 (s1o / organization
            :name (s1n7 / name
                :op1 "中国"
                :op2 "人民"
                :op3 "解放军"
                :op4 "军乐团"))
        :temporal (s1d2 / date-entity
            :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 任-01
        :ARG0 (s2i2 / implicit-argument)
        :ARG1 (s2c / consecutive
            :op1 (s2x2 / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2a3 / armed-organization
                        :name (s2n2 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s2x3 / 指挥
                :ARG3-of s2h)
            :op3 (s2x4 / 队长
                :mod (s2x8 / 乐队)
                :ARG3-of s2h)
            :op4 (s2x5 / 团长
                :mod (s2x9 / 副)
                :ARG3-of s2h)
            :op5 (s2x6 / 团长
                :ARG3-of s2h))
        :aspect state
        :duration (s2x14 / 间
            :op1 (s2d2 / date-entity
                :year 1990)
            :op2 (s2d3 / date-entity
                :month 7
                :year 2011)))
    :op2 (s2x10 / 现任-01
        :ARG0 s2i2
        :ARG1 (s2x11 / 总监
            :mod (s2x12 / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2a3))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3i3 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG2 (s3a3 / and
            :op1 (s3x10 / 委员
                :ARG3-of (s3h5 / have-org-role-91
                    :ARG2 (s3p3 / political-organization
                        :name (s3n6 / name
                            :op1 "全国"
                            :op2 "政协")
                        :ord (s3a4 / and
                            :op1 (s3o5 / ordinal-entity
                                :unit (s3x11 / 届)
                                :value 11)
                            :op2 (s3o6 / ordinal-entity
                                :unit (s3x12 / 届)
                                :value 12)))))
            :op2 (s3x8 / 委员
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG2 (s3o3 / organization
                        :name (s3n4 / name
                            :op1 "全国"
                            :op2 "文联"))))
            :op3 (s3x7 / 主席
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG2 (s3o2 / organization
                        :name (s3n3 / name
                            :op1 "中国"
                            :op2 "音协"
                            :op3 "管乐"
                            :op4 "学会"))))
            :op4 (s3x6 / 理事
                :ARG3-of (s3h / have-org-role-91
                    :ARG2 (s3o / organization
                        :name (s3n2 / name
                            :op1 "中国"
                            :op2 "音乐家"
                            :op3 "协会")))))
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3i3
        :ARG1 (s3x2 / 津贴
            :ARG1-of (s3x3 / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n / name
                        :op1 "国务院"))
                :aspect performance)
            :mod (s3x4 / 政府)
            :mod (s3x5 / 特殊))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4x9 / 知名-01
        :ARG0 (s4i3 / individual-person
            :name (s4n / name
                :op1 "于海"))
        :aspect state)
    :ARG2 (s4x / 担任-01
        :ARG0 s4i3
        :ARG1 (s4x2 / 指挥
            :mod (s4x3 / 演奏-01
                :ARG1 (s4x4 / 国歌)
                :aspect performance)
            :place (s4x5 / 活动
                :topic (s4x6 / 庆典
                    :mod (s4x7 / 重大)
                    :mod (s4x8 / 国家))))
        :frequency (s4x10 / 多次)
        :mod (s4x11 / 曾)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5x6 / 提出-01
        :ARG0 (s5i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s5x8 / 提案-01
            :ARG0 s5i2
            :ARG1 (s5x9 / 立法-01
                :affectee (s5x10 / 国歌)
                :aspect process)
            :aspect performance)
        :place (s5x7 / 会议
            :mod (s5g2 / government-organization
                :name (s5n2 / name
                    :op1 "全国"
                    :op2 "政协")))
        :temporal (s5x / 后
            :op1 (s5x2 / 当选-01
                :ARG0 s5i2
                :ARG1 (s5x3 / 委员
                    :ARG3-of (s5h / have-org-role-91
                        :ARG2 (s5g / government-organization
                            :name (s5n / name
                                :op1 "全国"
                                :op2 "政协"))))
                :temporal (s5d / date-entity
                    :year 2008)
                :aspect performance))
        :duration (s5t / temporal-quantity
            :quant 10
            :unit (s5x4 / 年))
        :frequency (s5x5 / 连续)
        :aspect habitual)
    :op2 (s5x11 / 成为-01
        :ARG0 s5i2
        :ARG1 (s5x12 / 人
            :ARG0-of (s5x13 / 建议-01
                :ARG1 (s5x15 / 立法-01
                    :affectee (s5x16 / 国歌)
                    :aspect process)
                :aspect performance)
            :mod (s5x14 / 主要))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 出生-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "于海"))
        :temporal (s6d / date-entity
            :year 1955
            :month 3)
        :place (s6c / city
            :name (s6n2 / name
                :op1 "日照")
            :place (s6p / province
                :name (s6n3 / name
                    :op1 "山东")))
        :aspect performance)
    :op2 (s6x2 / 成长-01
        :ARG0 s6x
        :place (s6c2 / city
            :name (s6n4 / name
                :op1 "高密"))
        :aspect performance)
    :op3 (s6x3 / 喜欢-01
        :ARG0 s6i2
        :ARG1 (s6x4 / 文艺)
        :temporal (s6x5 / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 参加-01
        :ARG0 (s7i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s7x25 / 宣传队
            :possessor (s7x26 / 学校))
        :temporal (s7b / between
            :op1 (s7x22 / 年级
                :ord (s7o / ordinal-entity
                    :value 3)
                :temporal (s7x24 / 小学))
            :op2 (s7x23 / 年级
                :value 4
                :temporal s7x24))
        :aspect endeavor)
    :op2 (s7x5 / 开始-01
        :ARG0 s7i2
        :ARG1 (s7x6 / 自学-01
            :ARG0 s7i2
            :ARG1 (s7x7 / 乐器
                :mod (s7x8 / 民族)
                :example (s7a2 / and
                    :op1 (s7x9 / 竹笛)
                    :op2 (s7x10 / 口琴)
                    :op3 (s7x11 / 二胡)
                    :op4 (s7x12 / 等)))
            :aspect endeavor)
        :aspect performance)
    :op3 (s7x13 / 演奏-01
        :ARG0 s7i2
        :ARG1 (s7a3 / and
            :op1 (s7x14 / 歌
                :topic (s7x18 / 语录))
            :op2 (s7x15 / 片段
                :part (s7x16 / 戏
                    :topic (s7x17 / 样板))))
        :instrument (s7x19 / 乐器
            :quant (s7x20 / 一些))
        :temporal (s7x21 / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x10 / 为主-01
        :ARG0 (s8a / and
            :op1 (s8x5 / 学习-01
                :ARG0 (s8i2 / individual-person
                    :mod (s8x7 / 幼年)
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8x6 / 音乐)
                :aspect performance)
            :op2 (s8x4 / 了解-02
                :ARG0 s8i2
                :ARG1 (s8s / s8x7)
                :aspect performance))
        :ARG1 (s8x8 / 摸索-02
            :ARG0 s8i2
            :aspect performance)
        :aspect state)
    :op2 (s8x / 尽显-00
        :ARG0 (s8x2 / 天赋
            :mod (s8x3 / 音乐)
            :possessor s8i2)
        :temporal (s8x9 / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9i2 / individual-person
            :name (s9n / name
                :op1 "于海")
            :age (s9t / temporal-quantity
                :quant 13
                :unit (s9x6 / 岁)))
        :ARG1 (s9x7 / 年龄)
        :temporal (s9x8 / 底
            :part-of (s9d / date-entity
                :year 1968))
        :aspect performance)
    :op2 (s9x2 / 报名-01
        :ARG0 (s9s / s9i2)
        :aspect performance
        :purpose (s9x3 / 参加-01
            :ARG0 s9i2
            :ARG1 (s9x4 / 兵
                :topic (s9x5 / 工程))
            :aspect performance)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10x / 通过-03
        :ARG0 (s10i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s10a / and
            :op1 (s10x2 / 体检)
            :op2 (s10x3 / 政审))
        :mod (s10x4 / 全部)
        :aspect performance)
    :ARG2 (s10x5 / 录取-01
        :ARG1 s10i2
        :reason (s10x6 / 满-02
            :ARG0 (s10x8 / 年龄)
            :ARG1 (s10x7 / 要求)
            :aspect state
            :polarity -)
        :aspect performance
        :polarity -))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 到-01
        :ARG0 (s11a2 / armed-organization
            :name (s11n4 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n / name
                :op1 "山东"))
        :aspect performance
        :temporal (s11d / date-entity
            :month 10
            :year 1969)
        :purpose (s11x2 / 招生-01
            :ARG0 s11a2
            :aspect performance))
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n2 / name
                :op1 "高密")
            :mod (s11x5 / 整个))
        :ARG2 (s11x6 / 名额
            :quant 8
            :unit (s11x7 / 个))
        :mod (s11x8 / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-01
    :ARG1 (s12h3 / have-reason-91
        :ARG1 (s12x6 / 接到-01
            :ARG0 (s12i3 / individual-person
                :name (s12n2 / name
                    :op1 "于海"))
            :ARG1 (s12x9 / 通知
                :ARG0-of (s12x10 / 让-02
                    :ARG1 s12i3
                    :ARG2 (s12x11 / 体检-01
                        :ARG1 s12i3
                        :frequency (s12x12 / 再次)
                        :aspect performance)))
            :temporal (s12x13 / 后
                :op1 (s12t / temporal-quantity
                    :quant (s12x14 / 数)
                    :unit (s12x15 / 天)))
            :aspect performance)
        :ARG2 (s12x5 / 空缺-01
            :place (s12x7 / 县
                :mod (s12x8 / 临))
            :aspect state))
    :ARG2 (s12h / have-reason-91
        :ARG1 (s12x / 入选-01
            :ARG0 s12i3
            :aspect performance
            :polarity -)
        :ARG2 (s12e / exist-91
            :ARG0 (s12x2 / 肺部)
            :ARG1 (s12x3 / 钙化点)
            :reason (s12x4 / 咳嗽-01
                :ARG0 s12i3
                :aspect habitual)
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 通过-03
        :ARG0 (s13i2 / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s13x4 / 满-02
                :ARG1 (s13t / temporal-quantity
                    :quant 15
                    :unit (s13x13 / 岁))
                :temporal (s13x5 / 当时)
                :aspect state
                :polarity -))
        :ARG1 (s13x7 / 体检)
        :manner (s13x6 / 顺利)
        :aspect performance)
    :op2 (s13x3 / 考入-01
        :ARG0 s13i2
        :ARG1 (s13a / armed-organization
            :name (s13n / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance
        :mod (s13x10 / 成功)
        :reason (s13x2 / 凭借-01
            :ARG0 s13i2
            :ARG1 (s13a2 / and
                :op1 (s13x9 / 努力
                    :possessor s13i2)
                :op2 (s13x8 / 天赋
                    :possessor s13i2))
            :aspect state)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 考入-01
        :ARG1 (s14a2 / armed-organization
            :name (s14n3 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance)
    :op2 (s14x2 / 开始-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "于海"))
        :ARG1 (s14x3 / 学习-01
            :ARG1 (s14x4 / 音乐)
            :aspect process)
        :mod (s14x7 / 才)
        :aspect activity))

# ::snt 15
# sentence level graph:
(s15x / 接触-00
    :ARG0 (s15i3 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15x2 / 乐器
        :mod (s15x3 / 西洋))
    :temporal (s15x4 / 之前
        :op1 (s15x5 / 离开-01
            :ARG0 s15i3
            :ARG1 (s15x6 / 家乡)
            :aspect performance))
    :aspect performance
    :polarity -)

# ::snt 16
# sentence level graph:
(s16x / 分配-01
    :ARG0 (s16x2 / 老师)
    :ARG1 (s16x3 / 吹奏-00
        :ARG0 (s16i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s16x4 / 单簧管)
        :aspect habitual)
    :ARG2 s16i3
    :temporal (s16x5 / 后
        :op1 (s16x6 / 进入-01
            :ARG0 s16i3
            :ARG1 (s16x7 / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-reason-91
        :ARG1 (s17h2 / have-91
            :ARG0 (s17x4 / 学员
                :part (s17a3 / armed-organization
                    :name (s17n2 / name
                        :op1 "解放军"
                        :op2 "军乐团")))
            :ARG1 (s17x5 / 时间
                :purpose (s17x7 / 学习-01
                    :ARG0 s17x4
                    :ARG1 (s17x8 / 专业)
                    :aspect performance)
                :ARG0-of (s17x6 / 到-01
                    :ARG0 (s17t / temporal-quantity
                        :quant 1
                        :unit (s17x9 / 小时))
                    :aspect state
                    :polarity -))
            :frequency (s17x11 / 每天)
            :aspect state)
        :ARG2 (s17x / 处于-01
            :ARG0 (s17x2 / 当年)
            :ARG1 (s17x3 / 时期
                :temporal-of (s17e / event
                    :name (s17n / name
                        :op1 "文化"
                        :op2 "大革命")))
            :aspect state))
    :ARG2 (s17x18 / 利用-01
        :ARG0 (s17i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17x19 / 时间
            :duration-of (s17x20 / 休息-01
                :ARG0 (s17x21 / 别人)
                :aspect state))
        :purpose (s17x16 / 练习-01
            :ARG0 s17i3
            :ARG1 (s17x17 / 单簧管)
            :aspect performance)
        :purpose (s17x10 / 学习-01
            :ARG0 s17i3
            :ARG1 (s17a2 / and
                :op1 (s17x23 / 视唱练耳)
                :op2 (s17x12 / 理论
                    :mod (s17x13 / 音乐)))
            :aspect performance)
        :aspect performance
        :mod (s17x22 / 也)))

# ::snt 18
# sentence level graph:
(s18h / have-91
    :ARG0 (s18i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s18x2 / 掌握-01
        :ARG0 s18i2
        :ARG1 (s18x3 / 要领
            :mod (s18x4 / 乐器
                :mod (s18x5 / 西洋)))
        :aspect state)
    :reason (s18x6 / 凭借-01
        :ARG0 s18i2
        :ARG1 (s18a / and
            :op1 (s18x7 / 勤奋)
            :op2 (s18x8 / 悟性))
        :aspect performance)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19x / 脱颖而出-01
        :ARG0 (s19i2 / individual-person
            :name (s19n / name
                :op1 "于海"))
        :ARG1 (s19x8 / 考核
            :temporal (s19x9 / 之后))
        :aspect performance)
    :op2 (s19x2 / 进入-01
        :ARG0 s19i2
        :ARG1 (s19x3 / 阶段
            :duration-of (s19x4 / 学习-01
                :ARG0 s19i2
                :place (s19x5 / 院校)
                :aspect process)
            :mod (s19x6 / 正规)
            :mod (s19x7 / 紧张))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / consecutive
    :op1 (s20x / 任-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "于海"))
        :ARG1 (s20a2 / and
            :op1 (s20x2 / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20a / armed-organization
                        :name (s20n4 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s20x6 / 指挥
                :ARG3-of s20h)
            :op3 (s20x7 / 队长
                :ARG3-of (s20h2 / have-org-role-91
                    :ARG2 (s20x11 / 乐队)))
            :op4 (s20x8 / 团长
                :ARG3 s20h
                :mod (s20x12 / 副)))
        :mod (s20x5 / 先后)
        :duration (s20b / between
            :op1 (s20d4 / date-entity
                :year 1990)
            :op2 (s20d5 / date-entity
                :year 2003
                :month 3))
        :aspect state)
    :op2 (s20x9 / 出任-01
        :ARG0 s20i2
        :ARG1 (s20x10 / 团长
            :ARG3-of (s20h3 / have-org-role-91
                :ARG2 (s20a3 / armed-organization
                    :name (s20n3 / name
                        :op1 "中国"
                        :op2 "人民"
                        :op3 "解放军"
                        :op4 "军乐团"))))
        :temporal (s20d / date-entity
            :year 2003
            :month 3)
        :aspect state)
    :op3 (s20x14 / 不再-01
        :ARG0 (s20x15 / 担任-01
            :ARG0 s20i2
            :ARG1 s20x10
            :aspect state)
        :aspect state
        :temporal (s20x4 / 至
            :op1 (s20d2 / date-entity
                :month 7
                :year 2010))))

# ::snt 21
# sentence level graph:
(s21c / consecutive
    :op1 (s21x / 自办-01
        :ARG0 (s21i2 / implicit-argument)
        :ARG1 (s21a / association
            :name (s21n / name
                :op1 "中国"
                :op2 "音乐家"
                :op3 "协会"
                :op4 "管乐"
                :op5 "学会"))
        :temporal (s21d / date-entity
            :year 2004)
        :aspect performance)
    :op2 (s21x2 / 推举-01
        :ARG1 s21i2
        :ARG2 (s21x3 / 主席
            :mod (s21x4 / 首任))
        :temporal s21d
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 举办-01
    :ARG0 (s22i2 / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name
            :op1 "中国"
            :op2 "首届"
            :op3 "非职业"
            :op4 "优秀"
            :op5 "管乐"
            :op6 "团队"
            :op7 "展演"))
    :temporal (s22x2 / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23x20 / 放到-01
        :ARG0 (s23i2 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23x21 / 精力
            :quant (s23x22 / 精力))
        :ARG2 (s23a4 / and
            :op1 (s23x23 / 推广-01
                :ARG0 s23i2
                :ARG1 (s23x25 / 管乐)
                :aspect performance)
            :op2 (s23x24 / 普及-01
                :ARG0 s23i2
                :ARG1 s23x25
                :aspect performance))
        :aspect performance)
    :op2 (s23x / 举办-01
        :ARG0 s23i2
        :ARG1 (s23x2 / 讲座
            :cause-of (s23x3 / 普及-01
                :ARG0 s23i2
                :ARG1 (s23x4 / 音乐)
                :aspect performance))
        :place (s23x5 / 高校
            :mod (s23x6 / 各大))
        :temporal (s23x7 / 先后)
        :aspect performance)
    :op3 (s23x8 / 带队-01
        :ARG0 s23i2
        :aspect performance
        :frequency (s23x9 / 经常)
        :purpose (s23x10 / 演出-01
            :ARG0 s23i2
            :aspect performance
            :ARG0-of (s23x11 / 受到-02
                :ARG1 (s23x12 / 欢迎
                    :mod (s23x13 / 热烈))
                :aspect performance)
            :place (s23a3 / and
                :op1 (s23x17 / 部队
                    :mod (s23x18 / 各地
                        :part (s23x19 / 全国)))
                :op2 (s23x16 / 学校
                    :mod s23x19)
                :op3 (s23x15 / 机关
                    :mod s23x19)
                :op4 (s23x14 / 厂矿
                    :mod s23x19))))
    :temporal (s23x26 / 后
        :op1 (s23d / date-entity
            :month 7
            :year 2010)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 担任-01
        :ARG0 (s24i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s24a2 / and
            :op1 (s24x7 / 执委
                :ARG3-of (s24h3 / have-org-role-91
                    :ARG2 (s24a3 / association
                        :name (s24n2 / name
                            :op1 "解放军"
                            :op2 "艺术"
                            :op3 "系列"
                            :op4 "（"
                            :op5 "音乐"
                            :op6 "专业"
                            :op7 "）"
                            :op8 "资格"
                            :op9 "评审"))))
            :op2 (s24x8 / 主任
                :mod (s24x9 / 副)
                :ARG3-of s24h3))
        :aspect performance)
    :op2 (s24x2 / 担任-01
        :ARG0 s24i2
        :ARG1 (s24x10 / 评委
            :place (s24x11 / 比赛
                :topic (s24x12 / 音乐)
                :mod (s24x13 / 全国性)
                :quant (s24x14 / 许多)))
        :aspect performance)
    :op3 (s24x3 / 赴-01
        :ARG0 s24i2
        :ARG1 (s24x17 / 国外)
        :aspect performance
        :frequency (s24x16 / 多次)
        :purpose (s24x15 / 担任-01
            :ARG0 s24i2
            :ARG1 (s24x18 / 评委
                :ARG3-of (s24h2 / have-org-role-91
                    :ARG2 (s24x19 / 大赛
                        :mod (s24x20 / 国际)
                        :topic (s24x21 / 管乐))))
            :aspect performance))
    :op4 (s24x4 / 聘-01
        :ARG0 (s24x5 / 教育部)
        :ARG1 s24i2
        :ARG2 (s24x6 / 常委
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24g / government-organization
                    :name (s24n / name
                        :op1 "全国"
                        :op2 "艺术"
                        :op3 "教育"
                        :op4 "委员会"))))
        :temporal (s24d / date-entity
            :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i2 / identity-91
        :ARG1 (s25i3 / individual-person
            :name (s25n4 / name
                :op1 "于海"))
        :ARG2 (s25x8 / 教授
            :mod (s25x9 / 兼职)
            :place (s25x10 / 大学
                :unit (s25x11 / 所)
                :example (s25a3 / and
                    :op1 (s25s / school
                        :name (s25n5 / name
                            :op1 "北京"
                            :op2 "大学"))
                    :op2 (s25s2 / school
                        :name (s25n6 / name
                            :op1 "中国"
                            :op2 "人民"
                            :op3 "大学"))
                    :op3 (s25s3 / school
                        :name (s25n7 / name
                            :op1 "中央"
                            :op2 "音乐"
                            :op3 "学院"))
                    :op4 (s25x12 / 等))
                :quant (s25x13 / 十余)))
        :aspect state)
    :op2 (s25x / 策划-01
        :ARG0 s25i3
        :ARG1 (s25x3 / 活动
            :mod (s25x4 / 大型)
            :example (s25a2 / and
                :op1 (s25f / festival
                    :name (s25n / name
                        :op1 "南昌"
                        :op2 "国际"
                        :op3 "军乐"
                        :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25n2 / name
                        :op1 "上海"
                        :op2 "管乐"
                        :op3 "节"))
                :op3 (s25f3 / festival
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "青岛"
                        :op3 "青少年"
                        :op4 "管乐"
                        :op5 "夏令营"))
                :op4 (s25x5 / 等)))
        :aspect performance)
    :op3 (s25x2 / 担任-01
        :ARG0 s25i3
        :ARG1 (s25x6 / 总监
            :mod (s25x7 / 艺术))
        :aspect state
        :place s25x3))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 当选-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "于海"))
        :ARG1 (s26x2 / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26x3 / 政协
                    :ord (s26o / ordinal-entity
                        :unit (s26x4 / 届)
                        :value 11)
                    :mod (s26x5 / 全国))))
        :temporal (s26d / date-entity
            :year 2008)
        :aspect performance)
    :op2 (s26x6 / 进入-01
        :ARG0 s26i2
        :ARG1 (s26x9 / 政界)
        :aspect performance
        :temporal (s26x7 / 从此)
        :purpose (s26x8 / 参政-01
            :ARG0 s26i2
            :aspect activity))
    :op3 (s26x10 / 连任-01
        :ARG0 s26i2
        :temporal (s26d2 / date-entity
            :year 2013)
        :aspect state))

# ::snt 27
# sentence level graph:
(s27x / 提出-01
    :ARG0 (s27i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s27x2 / 提案-01
        :ARG0 s27i2
        :ARG1 (s27x3 / 立法-01
            :affectee (s27x4 / 国歌)
            :aspect process)
        :aspect performance)
    :duration (s27t / temporal-quantity
        :quant 10
        :unit (s27x5 / 年))
    :mod (s27x6 / 连续)
    :temporal (s27x7 / 后
        :op1 (s27x8 / 当选-01
            :ARG0 s27i2
            :ARG1 (s27x9 / 委员
                :ARG3-of (s27h / have-org-role-91
                    :ARG2 (s27x10 / 政协
                        :mod (s27x11 / 全国))))
            :temporal (s27d / date-entity
                :year 2008)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28x / 表示-01
    :ARG0 (s28i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s28x2 / 出现-01
        :ARG0 (s28x3 / 使用-01
            :ARG1 (s28x4 / 国歌)
            :aspect performance)
        :ARG1 (s28x5 / 乱象
            :quant (s28x6 / 一些)
            :example (s28a / and
                :op1 (s28x7 / 改变-01
                    :ARG1 (s28a2 / and
                        :op1 (s28x9 / 速度
                            :mod s28x4)
                        :op2 (s28x10 / 情绪
                            :mod s28x4))
                    :manner (s28x8 / 随意)
                    :aspect performance)
                :op2 (s28a3 / and
                    :op1 (s28x12 / 嬉笑-00
                        :aspect performance)
                    :op2 (s28x13 / 打闹-00
                        :aspect performance)
                    :temporal (s28x14 / 演唱-01
                        :ARG1 s28x4
                        :aspect performance))
                :op3 (s28x16 / 播放-01
                    :ARG1 s28x4
                    :aspect performance
                    :place (s28o / or
                        :op1 (s28x20 / 婚丧)
                        :op2 (s28x21 / 活动
                            :topic (s28x22 / 商业))))))
        :aspect state
        :temporal (s28x15 / 近年来))
    :place (s28x11 / 上
        :op1 (s28x18 / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29x / 作出-01
    :ARG0 (s29x2 / 人
        :quant (s29x3 / 一些))
    :ARG1 (s29x4 / 行为
        :mod (s29o / or
            :op1 (s29x5 / 尊重
                :polarity -)
            :op2 (s29x6 / 亵渎)
            :op3 (s29x7 / 侮辱
                :mod (s29x8 / 甚至)))
        :example (s29x9 / 篡改-01
            :ARG0 (s29x10 / 人
                :quant (s29x11 / 一些))
            :ARG1 s29x12
            :aspect performance
            :end-state (s29h / have-example-91
                :ARG2 (s29a / and
                    :op1 (s29x14 / 歌
                        :topic (s29x16 / 二奶))
                    :op2 (s29x15 / 歌
                        :topic (s29x17 / 炒股))
                    :op3 (s29x13 / 等)))))
    :affectee (s29x12 / 国歌)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a2 / and
    :op1 (s30x / 经历-01
        :ARG0 (s30x2 / 国歌)
        :ARG1 (s30x3 / 变动
            :quant (s30x4 / 几)
            :unit (s30x5 / 次))
        :place (s30x6 / 历史)
        :aspect performance)
    :op2 (s30h / have-mod-91
        :ARG0 (s30x7 / 版本
            :mod (s30x8 / 乐谱))
        :ARG1 (s30x9 / 统一)
        :aspect state
        :polarity -)
    :op3 (s30e / exist-91
        :ARG1 (s30x12 / 方面
            :example (s30a / and
                :op1 (s30x13 / 速度
                    :mod (s30x14 / 唱奏))
                :op2 (s30x15 / 力度
                    :mod s30x14)
                :op3 (s30x16 / 等)))
        :ARG2 (s30x10 / 标准
            :mod (s30x11 / 统一))
        :aspect state
        :polarity -))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 看到-01
        :ARG0 (s31i2 / individual-person
            :name (s31n / name
                :op1 "于海"))
        :ARG1 (s31x25 / 新闻
            :ARG1-of (s31i3 / identity-91
                :ARG1 (s31x2 / 发现-01
                    :ARG0 (s31x14 / 音乐家
                        :age (s31x15 / 多
                            :op1 70)
                        :unit (s31x16 / 位)
                        :quant 1
                        :mod (s31x17 / 老))
                    :ARG1 (s31e / exist-91
                        :ARG1 (s31x7 / 版本
                            :ARG1-of (s31x8 / 引用-01
                                :ARG0 (s31x9 / 报道-01
                                    :ARG0 (s31x10 / 媒体)
                                    :aspect performance)
                                :aspect performance)
                            :mod (s31x11 / 曲谱
                                :part (s31x12 / 国歌))
                            :unit (s31x13 / 个)
                            :quant 1)
                        :ARG2 (s31x6 / 错误
                            :quant (s31x4 / 几十)
                            :unit (s31x5 / 处)))
                    :aspect state)))
        :temporal (s31x22 / 提交-01
            :ARG1 (s31x23 / 草案
                :mod (s31l / law
                    :name (s31n2 / name
                        :op1 "国歌法")))
            :ARG2 (s31g / government-organization
                :name (s31n3 / name
                    :op1 "全国"
                    :op2 "人大"
                    :op3 "常委会"))
            :purpose (s31x3 / 初审-00)
            :temporal (s31d / date-entity
                :year 2017
                :month 6)
            :aspect performance)
        :aspect state)
    :op2 (s31x18 / 表示-01
        :ARG0 s31i2
        :ARG1 (s31h2 / have-mod-91
            :ARG0 (s31x19 / 现象
                :quant (s31x20 / 这些))
            :ARG1 (s31x21 / 应该
                :degree intensifier)
            :aspect state)
        :aspect performance
        :temporal s31x22))

# ::snt 32
# sentence level graph:
(s32x / 表示-01
    :ARG0 (s32i2 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32x4 / 存在-01
        :ARG0 (s32x6 / 意识
            :mod (s32x7 / 教育
                :mod (s32x8 / 国歌)))
        :ARG1 (s32x10 / 问题)
        :mod (s32x5 / 也)
        :temporal (s32x9 / 当时)
        :aspect state)
    :temporal (s32x2 / 发表-01
        :ARG0 s32i2
        :ARG1 (s32x3 / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name
                :op1 "中国"
                :op2 "艺术"
                :op3 "报"))
        :aspect performance)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33x / 认为-02
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "于海"))
    :ARG1 (s33h / have-reason-91
        :ARG1 (s33x11 / 必须-01
            :ARG0 (s33x12 / 立法-01
                :purpose (s33x13 / 保护-01
                    :ARG1 (s33x14 / 国歌))))
        :ARG2 (s33h2 / have-reason-91
            :ARG1 (s33x17 / 理应-00
                :ARG0 (s33x3 / 受到-01
                    :ARG1 (s33x5 / 保护-01
                        :ARG0 (s33x16 / 法律)
                        :ARG1 s33x14
                        :aspect process)
                    :aspect performance)
                :aspect state)
            :ARG2 (s33a / and
                :op1 (s33i4 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x9 / 声音
                        :mod (s33x10 / 国家)
                        :ord (s33o / ordinal-entity
                            :value 1))
                    :aspect state)
                :op2 (s33i3 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x6 / 标志
                        :mod (s33x7 / 声音
                            :mod (s33x8 / 国家)))
                    :aspect state)))
        :aspect state)
    :reason (s33t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s34x2 / 反映-02
        :ARG1 (s34a / and
            :op1 (s34x8 / 精神
                :mod (s34x9 / 民族))
            :op2 (s34x5 / 情结
                :mod (s34x6 / 主义
                    :topic (s34x7 / 爱国)))
            :op3 (s34x4 / 故事
                :topic (s34c / country
                    :name (s34n / name
                        :op1 "中国")))
            :ARG0-of (s34x3 / 渗透-01
                :ARG1 (s34x10 / 国歌)
                :aspect performance))
        :medium (s34x11 / 立法-01
            :aspect process)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 表决-01
    :ARG0 (s35x4 / 会议
        :ord (s35o2 / ordinal-entity
            :value 29
            :unit (s35x6 / 次))
        :part (s35p / political-organization
            :name (s35n2 / name
                :op1 "全国"
                :op2 "人民"
                :op3 "代表"
                :op4 "大会"
                :op5 "常务"
                :op6 "委员会")
            :ord (s35o3 / ordinal-entity
                :value 12
                :unit (s35x7 / 届))))
    :ARG1 (s35x2 / 通过-01
        :ARG1 (s35l / law
            :name (s35n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "国歌"
                :op5 "法"))
        :aspect performance)
    :aspect performance
    :temporal (s35d / date-entity
        :year 2017
        :month 9
        :day 1)
    :mod (s35x3 / 全体)
    :ord (s35o / ordinal-entity
        :unit (s35x5 / 次)
        :value 3))

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36i2 / individual-person
        :name (s36n / name
            :op1 "于海"))
    :ARG1 (s36x2 / 感慨
        :ARG1-of (s36i3 / identity-91
            :ARG2 (s36a / and
                :op1 (s36e / exist-91
                    :ARG1 (s36x6 / 中
                        :op1 (s36x15 / 国歌))
                    :ARG2 (s36x7 / 故事
                        :topic (s36c / country
                            :name (s36n2 / name
                                :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36x6
                    :ARG2 (s36x9 / 精神
                        :mod (s36x10 / 民族))
                    :aspect state)
                :op3 (s36x11 / 喝彩-01
                    :ARG1 (s36x12 / 立法-01
                        :temporal (s36x13 / 终于)
                        :affectee (s36x14 / 国歌
                            :possessor (s36p / person
                                :refer-person 1st
                                :refer-number plural))
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36x3 / 后
        :op1 (s36x4 / 宣布-01
            :ARG1 (s36x5 / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 呼吁-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "于海"))
    :ARG2 (s37x2 / 让-02
        :ARG1 (s37x6 / 孩子
            :quant (s37x7 / 更多))
        :ARG2 (s37x3 / 喜欢-01
            :ARG0 s37x6
            :ARG1 (s37x4 / 艺术
                :mod (s37x5 / 管乐))
            :aspect state)
        :aspect endeavor)
    :place (s37x8 / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x5 / 评为-01
        :ARG1 (s38i3 / individual-person
            :name (s38n3 / name
                :op1 "于海"))
        :ARG2 (s38a2 / award
            :name (s38n / name
                :op1 "北京"
                :op2 "十大"
                :op3 "杰出"
                :op4 "青年")
            :ord (s38o / ordinal-entity
                :unit (s38x6 / 届)
                :value 4))
        :aspect performance
        :temporal (s38d2 / date-entity
            :year 2000))
    :op2 (s38x / 评选-01
        :ARG0 (s38m / magazine
            :name (s38n4 / name
                :op1 "音乐"
                :op2 "周报"))
        :ARG1 (s38x2 / 人物
            :mod (s38x3 / 年度)
            :temporal (s38d / date-entity
                :year 2009)
            :topic (s38x4 / 音乐)
            :place (s38c / country
                :name (s38n2 / name
                    :op1 "中国")))
        :ARG2 s38i3
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39x / 授予-01
    :ARG0 (s39x5 / 政治部
        :mod (s39x6 / 总)
        :part (s39a2 / armed-organization
            :name (s39n / name
                :op1 "解放军")))
    :ARG1 (s39a / and
        :op1 (s39x2 / 名师
            :mod (s39x4 / 德艺双馨))
        :op2 (s39x3 / 名家
            :mod s39x4))
    :ARG2 (s39i2 / implicit-argument)
    :temporal (s39d / date-entity
        :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40x / 评价-02
        :ARG0 (s40n / newspaper
            :name (s40n2 / name
                :op1 "解放军报")
            :ARG1-of (s40x4 / 出版-01
                :temporal (s40d / date-entity
                    :year 1995
                    :month 11
                    :day 20)
                :aspect performance))
        :ARG1 (s40i2 / individual-person
            :name (s40n3 / name
                :op1 "于海"))
        :aspect performance
        :instrument (s40x13 / 题
            :ARG0-of (s40x14 / 为-01
                :ARG1 (s40x15 / 指挥
                    :mod (s40x16 / 青年)
                    :place (s40x17 / 军中)
                    :ord (s40o / ordinal-entity
                        :value 1))
                :mod (s40x18 / 曾)
                :aspect state)))
    :op2 (s40x2 / 称-01
        :ARG0 s40n
        :ARG1 s40i2
        :ARG2 (s40a3 / and
            :op1 (s40x34 / 朴实-01
                :ARG0 (s40x19 / 动作
                    :ARG1-of (s40i3 / identity-91
                        :ARG2 (s40x20 / 指挥-01
                            :ARG0 s40i2))))
            :op2 (s40x35 / 大方-01
                :ARG0 s40x19)
            :op3 (s40x22 / 适度-01
                :ARG0 s40x19)
            :op4 (s40x36 / 严谨-01
                :ARG0 s40x19)
            :op5 (s40e / exist-91
                :ARG1 (s40x21 / 柔)
                :ARG2 (s40x23 / 刚)
                :topic s40x19)
            :op6 (s40e2 / exist-91
                :ARG2 (s40x24 / 刚)
                :ARG2 (s40x25 / 柔)
                :topic s40x19)
            :op7 (s40x26 / 闪烁-00
                :ARG0 (s40a5 / and
                    :op1 (s40x27 / 点
                        :mod (s40x29 / 运行-01
                            :ARG1 (s40x30 / 指挥棒
                                :possessor s40i2)))
                    :op2 (s40x28 / 线
                        :mod s40x27))
                :ARG1 (s40a6 / and
                    :op1 (s40x31 / 活力
                        :mod (s40x33 / 生命))
                    :op2 (s40x32 / 光彩
                        :mod s40x33))
                :aspect state))
        :aspect performance)
    :op3 (s40x3 / 誉为-01
        :ARG0 (s40x5 / 界
            :topic (s40x6 / 乐评))
        :ARG1 s40i2
        :ARG2 (s40x7 / 指挥家
            :mod (s40x8 / 军旅)
            :ARG0-of (s40x9 / 具-01
                :ARG1 (s40a2 / and
                    :op1 (s40x10 / 人气)
                    :op2 (s40x11 / 影响力))
                :aspect state)
            :place (s40x12 / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1i6 :overlap s1i7)
        (s1i7 :overlap s1i8)
        (s1i8 :before s1x)
        (s1d2 :overlap s1x5)
        (s2x14 :overlap s2x)
        (s2x :after s2x10)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x)
        (s3x :overlap s3x3)
        (document-creation-time :overlap s4x9)
        (s4x9 :before s4x)
        (s4x :overlap s4x3)
        (s5x :overlap s5x6)
        (s5x6 :overlap s5x8)
        (s5x6 :before s5x2)
        (s5x6 :after s5x11)
        (s5x11 :overlap s5x13)
        (s6d :overlap s6x)
        (s6x :after s6x2)
        (s6x2 :overlap s6x3)
        (document-creation-time :before s7x)
        (s7x :overlap s7x5)
        (s7x5 :overlap s7x6)
        (s7x5 :overlap s7x13)
        (document-creation-time :before s8x10)
        (s8x10 :overlap s8x5)
        (s8x10 :overlap s8x4)
        (s8x10 :overlap s8x8)
        (s8x10 :after s8x)
        (s9x8 :overlap s9x)
        (s9x :overlap s9x2)
        (s9x2 :overlap s9x3)
        (s9x2 :overlap s10x)
        (s10x :after s10x5)
        (s10x5 :overlap s10x6)
        (s11d :overlap s11x)
        (s11x :overlap s11x2)
        (s11x :overlap s11e)
        (s11e :overlap s12x)
        (s12x5 :overlap s12x6)
        (s12x6 :overlap s12x10)
        (s12x10 :overlap s12x11)
        (s12x6 :before s12e)
        (s12e :before s12x4)
        (s12e :overlap s12x)
        (document-creation-time :before s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x2)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s14x2 :after s14x3)
        (document-creation-time :before s15x)
        (s15x :after s15x5)
        (document-creation-time :before s16x)
        (s16x :overlap s16x3)
        (s16x :before s16x6)
        (s17x3 :overlap s17x)
        (s17h2 :overlap s17x6)
        (s17x6 :overlap s17x7)
        (s17h2 :overlap s17x)
        (s17h2 :overlap s17x18)
        (s17x18 :overlap s17x20)
        (s17x18 :overlap s17x16)
        (s17x16 :overlap s17x10)
        (document-creation-time :before s18h)
        (s18h :overlap s18x2)
        (s18x2 :overlap s18x6)
        (document-creation-time :before s19x)
        (s19x :after s19x2)
        (s19x2 :overlap s19x4)
        (s20b :overlap s20x)
        (s20d :overlap s20x9)
        (s20x4 :overlap s20x14)
        (s20x14 :overlap s20x15)
        (s21d :overlap s21x)
        (s21x :overlap s21x2)
        (s22x2 :overlap s22x)
        (s21d :after s22x2)
        (s23x26 :overlap s23x20)
        (s23x20 :overlap s23x23)
        (s23x20 :overlap s23x24)
        (s23x20 :overlap s23x)
        (s23x :overlap s23x3)
        (s23x :overlap s23x8)
        (s23x8 :overlap s23x10)
        (s23x10 :overlap s23x11)
        (document-creation-time :before s24x)
        (s24x :overlap s24x2)
        (s24x2 :overlap s24x3)
        (s24x3 :overlap s24x15)
        (s24d :overlap s24x4)
        (document-creation-time :before s25i2)
        (s25i2 :overlap s25x)
        (s25x :overlap s25x2)
        (s26d :overlap s26x)
        (s26d2 :overlap s26x10)
        (s26x :after s26x6)
        (s26d :after s26d2)
        (s27d :overlap s27x8)
        (s27x8 :after s27x)
        (s27x :overlap s27x2)
        (s27x2 :overlap s27x3)
        (document-creation-time :before s28x)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x4)
        (s28x2 :overlap s28x7)
        (s28x2 :overlap s28x12)
        (s28x12 :overlap s28x14)
        (s28x2 :overlap s28x13)
        (s28x2 :overlap s28x16)
        (document-creation-time :before s29x)
        (s29x :overlap s29x9)
        (document-creation-time :before s30x)
        (s30x :overlap s30h)
        (s31d :overlap s31x)
        (s31d :overlap s31x18)
        (s31x :before s31x2)
        (s31x2 :overlap s31e)
        (s31x2 :before s31x8)
        (s31x8 :overlap s31x9)
        (s31d :overlap s31x22)
        (s31x18 :overlap s31h2)
        (s31x22 :overlap s31x3)
        (document-creation-time :before s32x)
        (s32x :overlap s32x4)
        (s32x :overlap s32x2)
        (document-creation-time :before s33x)
        (s33x :overlap s33x11)
        (s33x11 :overlap s33x12)
        (s33x12 :overlap s33x13)
        (s33x :overlap s33i3)
        (s33x :overlap s33i4)
        (s33x :overlap s33x8)
        (s33x8 :overlap s33x9)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (s34x2 :before s34x3)
        (s34x :overlap s34x11)
        (s35d :overlap s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s36x)
        (s36x :overlap s36e)
        (s36x :overlap s36e2)
        (s36x :overlap s36x11)
        (s36x :before s36x4)
        (s36x4 :before s36x5)
        (document-creation-time :before s37x)
        (s37x :overlap s37x2)
        (s37x2 :overlap s37x3)
        (s38d2 :overlap s38x5)
        (s38x5 :after s38x3)
        (s39d :overlap s39x)
        (s40d :overlap s40x4)
        (s40x :overlap s40x4)
        (s40x :overlap s40x14)
        (s40x :overlap s40x2)
        (s40x26 :overlap s40x29)
        (s40x2 :overlap s40x3)
        (s40x3 :overlap s40x9)
        (s40x2 :overlap s40x34)
        (s40x34 :overlap s40x20)
        (s40x2 :overlap s40x35)
        (s40x2 :overlap s40x22)
        (s40x2 :overlap s40x36)
        (s40x2 :overlap s40e)
        (s40x2 :overlap s40e2))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1i6)
        (author :full-affirmative s1i7)
        (author :full-affirmative s1i8)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x10)
        (root :modal author)
        (author :full-affirmative s3h2)
        (author :full-affirmative s3h3)
        (author :full-affirmative s3h5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x9)
        (root :modal author)
        (author :full-affirmative s5x9)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x15)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x3)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x13)
        (author :neutral-affirmative s7x13)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9i2)
        (s9i2 :full-affirmative s9x2)
        (s9x2 :unspecified s9x3)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-negative s10x5)
        (author :full-negative s10x6)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11e)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x4)
        (author :full-negative s12x)
        (author :full-affirmative s12h)
        (author :full-affirmative s12e)
        (root :modal author)
        (author :full-negative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-negative s15x)
        (author :full-affirmative s15x5)
        (root :modal author)
        (author :full-affirmative s16x3)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x7)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17h2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x20)
        (author :full-affirmative s17x18)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x10)
        (root :modal author)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18h)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x9)
        (author :full-affirmative s20x15)
        (author :full-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x23)
        (author :full-affirmative s23x24)
        (author :full-affirmative s23x20)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x11)
        (root :modal author)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (author :full-affirmative s24x3)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x4)
        (root :modal author)
        (author :full-affirmative s25i2)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x6)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x10)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x8)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x7)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x2)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x5)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-negative s30h)
        (root :modal author)
        (author :full-affirmative s31x16)
        (author :full-affirmative s31x15)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x22)
        (author :full-affirmative s31x)
        (author :full-negative s31x21)
        (author :full-affirmative s31x18)
        (author :full-affirmative s31x9)
        (author :full-affirmative s31x8)
        (author :full-negative s31h2)
        (root :modal author)
        (author :full-affirmative s32x4)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33i4)
        (author :full-affirmative s33x9)
        (author :strong-partial-affirmative s33x8)
        (author :full-affirmative s33h)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34x3)
        (author :full-affirmative s34x11)
        (author :full-affirmative s34x2)
        (author :neutral-affirmative s34x)
        (root :modal author)
        (author :full-affirmative s35x2)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36e)
        (author :full-affirmative s36e2)
        (author :full-affirmative s36x12)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36i3)
        (author :full-affirmative s36x5)
        (author :full-affirmative s36x4)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x2)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x2)
        (author :full-affirmative s38x3)
        (author :full-affirmative s38x5)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (author :full-affirmative s40x4)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x14)
        (author :full-affirmative s40x26)
        (author :full-affirmative s40x9))
    :coref ((s1i3 :same-entity s2i2)
        (s2i2 :same-entity s3i3)
        (s3i3 :same-entity s4i3)
        (s4i3 :same-entity s5i2)
        (s5i2 :same-entity s6i2)
        (s1c2 :same-entity s6c)
        (s6i2 :same-entity s7i2)
        (s7i2 :same-entity s8i2)
        (s8i2 :same-entity s9i2)
        (s9i2 :same-entity s10i2)
        (s10i2 :same-entity s12i3)
        (s12i3 :same-entity s13i2)
        (s13i2 :same-entity s14i2)
        (s14i2 :same-entity s15i3)
        (s15i3 :same-entity s16i3)
        (s18i2 :same-entity s19i2)
        (s19i2 :same-entity s20i2)
        (s20i2 :same-entity s21i2)
        (s21i2 :same-entity s22i2)
        (s22i2 :same-entity s23i2)
        (s23i2 :same-entity s24i2)
        (s24i2 :same-entity s25i3)
        (s25i3 :same-entity s26i2)
        (s26i2 :same-entity s27i2)
        (s27i2 :same-entity s28i2)
        (s28i2 :same-entity s31i2)
        (s31i2 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s32x4 :same-event s33t)
        (s33i2 :same-entity s34i2)
        (s34i2 :same-entity s36i2)
        (s35x2 :same-event s36x5)
        (s36x5 :same-event s36t)
        (s36i2 :same-entity s37i2)
        (s35x4 :same-entity s37x8)
        (s37i2 :same-entity s38i3)
        (s37i2 :same-entity s39i2)
        (s39i2 :same-entity s40i2)))

### Differences between run 1 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 人; 人; 人 :place city; identity-91 :aspect state; and :op2 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 指挥家; 指挥家; have-org-role-91 :ARG3 指挥家; have-org-role-91 ... (42 more)
  you have, the gold does not: None; None :op1 毕业-01; individual-person :place city; None :op2 考入-01; 考入-01 :ARG1 military; military; military :name name; name :op1 "解放军"; name :op2 "军乐团"
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: and :op1 任-01; 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长 ... (16 more)
  you have, the gold does not: None; None :op1 任-01; 任-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 任-01 :ARG1 and; and :op1 演奏员; military :part 演奏员; military; military :name name; name; and :op2 指挥; and :op3 队长 ... (14 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; identity-91 :ARG2 and; and; and :op1 委员; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name ... (48 more)
  you have, the gold does not: None; None :op1 identity-91; identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG2 s3and; s3and; s3and :op1 委员; 委员 :mod 政协; 政协; 政协 :mod 全国; 全国; s3and :op2 委员 ... (17 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 担任-01 :ARG1 指挥; 指挥; 指挥 :mod 演奏-01; 演奏-01 :aspect performance; 指挥 :place 活动; 活动 :topic 庆典; 担任-01 :frequency 多次; 多次; 担任-01 :mod 曾; 曾
  you have, the gold does not: None; None :ARG1 知名-01; None :ARG2 担任-01; 担任-01 :ARG1 指挥-01; 指挥-01; 指挥-01 :ARG0 individual-person; 指挥-01 :ARG1 演奏-01; 指挥-01 :place 活动; 活动 :mod 庆典; 指挥-01 :aspect activity
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :place 会议 ... (25 more)
  you have, the gold does not: None; None :op1 提出-01; 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :ARG1 国歌; 提出-01 :place 上; 上; 上 :op1 会议; 会议 :mod 政协 ... (11 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: and; and :op1 出生-01; and :op2 成长-01; 成长-01 :ARG0 出生-01; and :op3 喜欢-01; 喜欢-01 :temporal 从小; 从小
  you have, the gold does not: None; None :op1 出生-01; None :op2 成长-01; 成长-01 :ARG0 individual-person; None :op3 喜欢-01
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and; and :op1 参加-01; 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学 ... (37 more)
  you have, the gold does not: None; None :op1 参加-01; 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 宣传队 :mod 学校; 参加-01 :temporal 时; 时; 时 :op1 年级; 年级 :mod 小学; 年级 :ord None; None; None :value 3 ... (21 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; 为主-01; 为主-01 :ARG0 and; and; and :op1 学习-01; 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :aspect performance; and :op2 了解-02 ... (14 more)
  you have, the gold does not: None; None :op1 None; None; None :op1 学习-01; 学习-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 学习-01 :manner 摸索-01; 摸索-01; 摸索-01 :ARG0 person; 摸索-01 :aspect activity; 学习-01 :aspect activity; None :op2 了解-01 ... (8 more)
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 报名-01 :purpose 参加-01; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程 ... (2 more)
  you have, the gold does not: None; None :op1 虚报-01; individual-person :age 13; None :op2 报名-01; 报名-01 :ARG0 individual-person; 报名-01 :ARG1 参加-01; 参加-01 :ARG1 工程兵; 工程兵
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: but-91; but-91 :ARG1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 通过-03 :ARG1 and; 通过-03 :mod 全部; 通过-03 :aspect performance; but-91 :ARG2 录取-01; 录取-01 :ARG1 individual-person; 录取-01 :reason 满-02; 满-02 ... (4 more)
  you have, the gold does not: None; None :ARG1 录取-01; 录取-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 录取-01 :reason 要求; 要求 :mod 年龄; None :ARG2 通过-01; 通过-01; 通过-01 :ARG1 and; 通过-01 :mod 全部; 通过-01 :aspect performance
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and; and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; 招生-01 :ARG0 armed-organization; and :op2 exist-91; exist-91; exist-91 :ARG1 city ... (6 more)
  you have, the gold does not: None; None :op1 招生-01; 招生-01 :ARG0 military; military; military :name name; 招生-01 :place province; 招生-01 :temporal date-entity; None :op2 have-91; have-91; have-91 :ARG1 city; have-91 :ARG2 名额; have-91 :aspect state
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 数; have-reason-91 :ARG2 空缺-01; 空缺-01 :place 县; 县 ... (13 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 入选-01; None :ARG2 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-01; 咳嗽-01 :aspect performance; 导致-01 :ARG1 have-91; have-91; have-91 :ARG1 肺部; individual-person :part 肺部; have-91 :ARG2 钙化点; have-91 :aspect state ... (17 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; temporal-quantity; temporal-quantity :quant 15; temporal-quantity :unit 岁; 岁 ... (21 more)
  you have, the gold does not: None; None :op1 通过-01; 通过-01; 通过-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; person :age None; None; None :op1 15; 通过-01 :ARG1 体检; 通过-01 :mod 顺利; 通过-01 :aspect performance; None :op2 考入-01 ... (10 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 开始-01; 开始-01; 开始-01 :ARG0 individual-person; 开始-01 :ARG1 学习-01; 学习-01 :aspect process; 开始-01 :mod 才; 才; 开始-01 :aspect activity
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :aspect activity; None :mod 正式; 正式; None :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person; 考入-01 :ARG1 military; military; military :name name ... (1 more)
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 离开-01 :ARG0 individual-person; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: None; None :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; None :ARG1 乐器; None :polarity -; None :temporal 之前; 离开-01 :ARG0 person; None :aspect performance
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01; 分配-01 :ARG0 老师; 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 分配-01 :temporal 后; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 军乐团 ... (2 more)
  you have, the gold does not: None; None :ARG0 老师; None :ARG1 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect activity; None :ARG2 person; None :temporal 后; 进入-01 :ARG0 person; 进入-01 :ARG1 military ... (5 more)
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; have-91 :ARG1 时间; 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业 ... (45 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 None; None; None :ARG1 学员; military :part 学员; military; military :name name; None :ARG2 temporal-quantity; temporal-quantity :mod 不到; 不到; None :aspect state; None :ARG2 None ... (23 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01; 掌握-01 :ARG0 individual-person; 掌握-01 :ARG1 要领; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: None; None :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; None :ARG1 要领; None :manner 凭借-01; 凭借-01 :ARG0 person; None :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive; consecutive :op1 脱颖而出-01; 脱颖而出-01; 脱颖而出-01 :ARG0 individual-person; 脱颖而出-01 :ARG1 考核; 脱颖而出-01 :aspect performance; consecutive :op2 进入-01; 学习-01 :duration 阶段; 学习-01 :place 院校; 学习-01 :aspect process; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: None; None :op1 脱颖而出-00; 脱颖而出-00; 脱颖而出-00 :ARG1 individual-person; 脱颖而出-00 :temporal None; None; None :op1 考核; 脱颖而出-00 :aspect performance; None :op2 进入-01; 学习-01 :temporal 阶段; 学习-01 :ARG1 院校; 院校 :mod 正规; 院校 :mod 紧张; 学习-01 :aspect activity ... (2 more)
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; 先后 ... (18 more)
  you have, the gold does not: None; None :op1 任-01; military :part 演奏员; military; military :name name; 队长 :mod 乐队; 任-01 :temporal 间; 间; 间 :op1 至; 至 :op2 date-entity; 任-01 :aspect performance; None :op2 出任-01; military :part 团长; military ... (7 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; name :op4 "管乐"; name :op5 "学会"; consecutive :op2 推举-01; 推举-01 :ARG1 implicit-argument; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: None; None :op1 自办-01; 自办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 自办-01 :ARG1 学会; 学会; 学会 :mod 管乐; 管乐; association :part 学会; name; None :op2 推举-01; 推举-01 :ARG1 individual-person ... (3 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01; 举办-01 :ARG0 implicit-argument; implicit-argument; 举办-01 :ARG1 show; show; show :name name; name :op1 "中国"; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"; 举办-01 :temporal 翌年 ... (1 more)
  you have, the gold does not: None; None :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; None :ARG1 展演; 展演; 展演 :mod 中国; 中国; 展演 :ord None; None; None :value 1; 展演 :mod 团队; 团队 ... (8 more)
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and; and :op1 放到-01; 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; and; and :op1 推广-01; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; and :op2 普及-01 ... (42 more)
  you have, the gold does not: None; None :op1 放到-01; 放到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 精力 :quant None; None; 放到-01 :ARG2 None; None; None :op1 推广-01; None :op2 s23x普及01; s23x普及01; s23x普及01 :ARG1 管乐 ... (26 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: and; and :op1 担任-01; 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 担任-01 :ARG1 and; and; and :op1 执委; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name ... (41 more)
  you have, the gold does not: None; None :op1 担任-01; 担任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 担任-01 :ARG1 None; 担任-01 :aspect state; None :op1 执委; 执委 :mod 资格; 资格; 资格 :mod None; None; 执委 :mod 艺术 ... (29 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授 :place 大学; 大学 :unit 所; 所; 大学 :example and; and; and :op1 school; school; school :name name; name ... (57 more)
  you have, the gold does not: None; None :op1 None; None; None :op2 None; None; None :ARG1 individual-person; None :ARG2 教授; 教授 :topic 大学; 大学 :quant None; None; 大学 :mod 北京; 北京; 北京 :mod 大学; 大学 ... (27 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11; consecutive :op2 进入-01; 进入-01 :temporal 从此; 从此; 进入-01 :purpose 参政-01 ... (2 more)
  you have, the gold does not: None; None :op1 当选-01; 委员 :mod 政协; 委员 :ord None; None; None :value 11; None :op2 None; None; None :op1 进入-01; None :op2 参政-01; None :op3 连任-01; 连任-01 :ARG1 委员; 委员; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :duration temporal-quantity; 提出-01 :mod 连续 ... (7 more)
  you have, the gold does not: None; None :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; None :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :ARG1 国歌; None :place 上; 上; 上 :op1 会议; 会议; 会议 :mod 政协 ... (8 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 表示-01 :ARG1 出现-01; 出现-01 :ARG0 使用-01; 使用-01; 使用-01 :ARG1 国歌; 使用-01 :aspect performance; 乱象 :quant 一些; 一些; 乱象 :example and; and ... (30 more)
  you have, the gold does not: None; None :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; None :ARG1 出现-01; 乱象 :quant None; None; 乱象 :example None; None; None :op1 改变-01; 改变-01 :ARG1 速度; 国歌 :part 速度; 改变-01 :ARG2 情绪 ... (17 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01; 作出-01 :ARG0 人; 人 :quant 一些; 一些; 作出-01 :ARG1 行为; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱 ... (18 more)
  you have, the gold does not: None; None :ARG0 人; 人 :quant None; None; None :ARG1 行为; 行为 :mod None; None; None :op1 尊重-01; 尊重-01; 尊重-01 :polarity -; 尊重-01 :ARG1 国歌; 尊重-01 :aspect state; None :op2 亵渎-00; 亵渎-00 ... (16 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: and; and :op1 经历-01; 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 统一; have-mod-91 :aspect state; have-mod-91 :polarity - ... (17 more)
  you have, the gold does not: None; None :op1 经历-01; 变动 :quant None; None; 经历-01 :temporal 历史; None :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state; None :op3 统一-01; 统一-01; 统一-01 :ARG1 标准; 统一-01 :polarity - ... (7 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; 看到-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位; 音乐家 :mod 老; 老; 发现-01 :ARG1 exist-91 ... (52 more)
  you have, the gold does not: None; None :op1 看到-01; 看到-01 :ARG1 发现-01; 音乐家 :unit None; None; 音乐家 :age 70; 音乐家 :mod None; None; 发现-01 :ARG1 新闻; 新闻 :topic 版本; 版本 :mod None; None; 版本 :mod None; None ... (19 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 表示-01 :ARG1 存在-01; 意识 :mod 教育; 教育; 教育 :mod 国歌; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 当时; 表示-01 :temporal 发表-01; name :op1 "中国" ... (3 more)
  you have, the gold does not: None; None :ARG0 individual-person; individual-person :name name; name :op1 "他"; None :ARG1 存在-01; 意识 :mod None; None; 意识 :possessor 国歌; None :temporal 时; 时; 时 :op1 发表-01; name; name :op1 "《"; name :op2 "中国" ... (4 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 保护-01 ... (24 more)
  you have, the gold does not: None; None :ARG1 立法-01; 立法-01 :ARG0 individual-person; 立法-01 :ARG1 保护-01; 立法-01 :aspect process; None :ARG2 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 and; identity-91 :ARG2 and; and; and :op1 声音; 声音 :mod None; None ... (9 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01; 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 精神 :mod 民族; 民族; and :op2 情结; 情结; 情结 :mod 主义; 主义 :topic 爱国 ... (11 more)
  you have, the gold does not: None; None :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; None :ARG1 反映-01; 反映-01; 反映-01 :ARG0 立法-01; 立法-01 :ARG0 person; 反映-01 :ARG1 and; 精神 :mod None; None; and :op2 主义; 主义 :mod None ... (7 more)
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op2 "人民"; name :op3 "代表"; name :op4 "大会"; name :op5 "常务"; name :op6 "委员会" ... (23 more)
  you have, the gold does not: None; None :ARG0 会议; 会议 :ord None; None; None :value 3; None :value 29; None :value 12; 会议 :mod None; None; 会议 :part 会议; 会议; 会议 :ord None; 委员会 :part 会议; 委员会 ... (23 more)
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: 写下-01; 写下-01 :ARG0 individual-person; 写下-01 :ARG1 感慨; identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; 中; 中 :op1 国歌; 国歌; exist-91 :ARG2 故事; 故事 :topic country ... (29 more)
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 感慨; 感慨 :topic and; and :op1 None; None; None :ARG1 s36x国歌; s36x国歌; None :ARG2 故事; 故事 :mod None; None; None :aspect state; and :op2 None; None :ARG1 s36x国歌 ... (17 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; 呼吁-01 :ARG2 让-02; 孩子 :quant 更多; 更多; 艺术 :mod 管乐; 管乐; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上; 呼吁-01 :aspect performance
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG2 让-02; 让-02 :ARG0 individual-person; 孩子 :quant None; None; 艺术 :mod None; None; 让-02 :aspect state; None :place 上; 上; 上 :op1 会; 会; None :aspect performance
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and; and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; award; award :name name; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届 ... (21 more)
  you have, the gold does not: None; None :op1 获评-00; 获评-00; 获评-00 :ARG1 individual-person; 获评-00 :ARG2 青年; 青年; 青年 :mod None; None; 青年 :mod None; None; 青年 :ord None; None; None :value 4; 获评-00 :temporal date-entity ... (16 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01; 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; 名师 :mod 德艺双馨; 德艺双馨; 名家 :mod 德艺双馨; 授予-01 :ARG2 implicit-argument; implicit-argument ... (2 more)
  you have, the gold does not: None; None :ARG0 military; military; military :name name; name :op2 "总"; name :op3 "政治部"; None :ARG1 and; 名师 :mod None; None; None :ARG2 individual-person; individual-person; individual-person :name name; name; name :op1 "于海" ... (2 more)
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and; and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; name :op1 "解放军报"; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥; 指挥 :mod 青年 ... (87 more)
  you have, the gold does not: None; None :op1 评价-01; 评价-01; 评价-01 :ARG0 newspaper; name :op1 "《"; name :op2 "解放军报"; name :op3 "》"; 评价-01 :ARG1 individual-person; 评价-01 :topic s40x指挥; s40x指挥; s40x指挥 :mod 青年; 青年 :mod None; None; 青年 :ord None ... (31 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)) ... (270 more)
  you have, the gold does not: (document-creation-time :before 毕业-01(s1)); (毕业-01(s1) :before 考入-01(s1)); (document-creation-time :before 任-01(s2)); (任-01(s2) :before 任-01(s2)); (author :full-affirmative 任-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 享受-01(s3)); (author :full-affirmative identity-91(s3)); (individual-person(s2) :same-entity person(s3)); (document-creation-time :before 担任-01(s4)); (知名-01(s4) :overlap 担任-01(s4)); (author :full-affirmative 指挥-01(s4)); (person(s3) :same-entity individual-person(s4)); (document-creation-time :before 提出-01(s5)); (提出-01(s5) :before 成为-01(s5)); (individual-person(s4) :same-entity person(s5)); (document-creation-time :before 出生-01(s6)); (出生-01(s6) :before 成长-01(s6)); (person(s5) :same-entity individual-person(s6)); (参加-01(s7) :before 开始-01(s7)); (individual-person(s6) :same-entity person(s7)); (document-creation-time :before 学习-01(s8)); (document-creation-time :before 尽显-00(s8)); (author :full-affirmative 了解-01(s8)); (author :full-affirmative 摸索-01(s8)); (person(s7) :same-entity person(s8)); (document-creation-time :before 虚报-01(s9)); (虚报-01(s9) :before 报名-01(s9)) ... (75 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: and :op1 identity-91; identity-91 :ARG2 人; 人; 人 :place city; and :op2 identity-91; identity-91; identity-91 :ARG1 individual-person; have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅; 军旅 :place country; identity-91 :aspect state; and :op3 identity-91 ... (29 more)
  you have, the gold does not: consecutive; consecutive :op1 毕业-01; individual-person :source city; 指挥家 :mod country; 指挥家 :mod None; None; 指挥家 :mod 军衔; 军衔 :mod None; None; 军衔 :mod None; None; and :op1 school; school; school :name name ... (4 more)
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: and; and :op1 任-01; 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长 ... (27 more)
  you have, the gold does not: consecutive :op1 任-01; 任-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 任-01 :ARG1 s2andx; s2andx; s2andx :op1 演奏员; military :part 演奏员; military; military :name name; name; military :part 总监; s2andx :op2 指挥 ... (26 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op2 "政协"; political-organization :ord and; and; and :op1 ordinal-entity ... (44 more)
  you have, the gold does not: identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :mod None; None; 委员 :mod None; None; 委员 :ord None; None; None :value 11; None :value 12; 委员 :mod None; 委员 :mod None ... (21 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: 担任-01 :ARG1 指挥; 指挥; 指挥 :mod 演奏-01; 演奏-01 :aspect performance; 指挥 :place 活动; 活动 :topic 庆典; 庆典; 庆典 :mod 重大; 重大; 庆典 :mod 国家; 国家; 担任-01 :frequency 多次; 多次; 担任-01 :mod 曾 ... (1 more)
  you have, the gold does not: have-reason-91 :aspect state; 担任-01 :ARG1 指挥-01; 指挥-01; 指挥-01 :aspect activity; 指挥-01 :ARG1 演奏-01; 演奏-01 :aspect activity; 担任-01 :frequency 次; 次; 次 :quant None; None; 担任-01 :place 活动; 活动 :mod None; None; 活动 :mod None ... (3 more)
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name ... (28 more)
  you have, the gold does not: consecutive :op1 当选-01; 当选-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :mod None; None; 委员 :mod None; None; 当选-01 :temporal 后; 后 :op1 date-entity; consecutive :op2 and; and; and :op1 提出-01 ... (14 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: and; and :op1 出生-01; and :op2 成长-01; 成长-01 :ARG0 出生-01; 成长-01 :aspect performance; and :op3 喜欢-01; 喜欢-01 :temporal 从小; 从小
  you have, the gold does not: consecutive; consecutive :op1 出生-01; consecutive :op2 成长-01; 成长-01 :aspect activity; 成长-01 :ARG0 individual-person; consecutive :op3 喜欢-01; 喜欢-01 :temporal 时; 时; 时 :mod None; None
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and; and :op1 参加-01; 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 参加-01 :ARG1 宣传队; 宣传队; 宣传队 :possessor 学校; 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 ... (43 more)
  you have, the gold does not: s7and; s7and :op1 参加-01; 参加-01 :aspect performance; 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 参加-01 :ARG1 队; 队; 队 :mod None; None; 队 :mod None; None; 参加-01 :temporal 时 ... (41 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive :op1 为主-01; 为主-01; 为主-01 :ARG0 and; 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :ARG1 音乐; 音乐; 学习-01 :aspect performance; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7 ... (11 more)
  you have, the gold does not: consecutive :op1 and; 学习-01 :aspect activity; 学习-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 学习-01 :ARG1 s8x音乐; s8x音乐; 学习-01 :temporal 幼年; 学习-01 :manner 摸索-01; 摸索-01; 摸索-01 :aspect activity; 摸索-01 :ARG0 person; 了解-02 :aspect state ... (7 more)
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 报名-01 :purpose 参加-01; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程 ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 虚报-01; individual-person :age 13; consecutive :op2 报名-01; 报名-01 :ARG0 individual-person; 报名-01 :ARG1 参加-01; 参加-01 :ARG1 military; military; military :name name; name; name :op1 "工程兵"
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: but-91 :ARG1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 通过-03 :ARG1 and; and :op1 体检; 体检; and :op2 政审; 政审; 通过-03 :mod 全部; 全部; 通过-03 :aspect performance ... (9 more)
  you have, the gold does not: but-91 :ARG1 通过-01; 通过-01; 通过-01 :aspect performance; 通过-01 :ARG1 and; and :op1 体检-01; 体检-01; 体检-01 :aspect performance; 体检-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; and :op2 政审-00; 政审-00; 政审-00 :aspect performance ... (12 more)
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; 招生-01 :ARG0 armed-organization; and :op2 exist-91; exist-91; exist-91 :ARG1 city; city :mod 整个 ... (7 more)
  you have, the gold does not: and :op1 招生-01; 招生-01 :ARG0 military; military; military :name name; 招生-01 :ARG1 province; 招生-01 :temporal date-entity; and :op2 have-91; have-91; have-91 :aspect state; have-91 :ARG1 city; city :mod None; None; have-91 :ARG2 名额; 名额 :unit None ... (1 more)
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; 接到-01 :ARG1 通知; 通知; 让-02 :ARG0 通知; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 再次; 接到-01 :temporal 后; 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 数; 数 ... (12 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG2 导致-01; 导致-01; 导致-01 :aspect performance; 导致-01 :ARG0 咳嗽-01; 咳嗽-01 :aspect performance; 导致-01 :ARG1 have-91; have-91; have-91 :aspect state; have-91 :ARG1 肺部; have-91 :ARG2 钙化点; but-91 :ARG2 have-reason-91; have-reason-91 :aspect state ... (23 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; temporal-quantity; temporal-quantity :quant 15; temporal-quantity :unit 岁; 岁 ... (27 more)
  you have, the gold does not: s13and; s13and :op1 通过-01; 通过-01; 通过-01 :aspect performance; 通过-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; person :age None; None; None :op1 None; None; None :quant 15; None :unit None ... (24 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 开始-01; 学习-01 :aspect process; 开始-01 :mod 才; 才; 开始-01 :aspect activity
  you have, the gold does not: 开始-01 :aspect performance; 学习-01 :aspect activity; 学习-01 :ARG0 individual-person; 开始-01 :mod None; None; 开始-01 :mod None; None; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 考入-01 :ARG1 military; military; military :name name
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 乐器 :mod 西洋; 西洋; 接触-00 :temporal 之前; 离开-01 :ARG0 individual-person; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :aspect performance; 接触-01 :polarity -; 接触-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接触-01 :ARG1 乐器; 乐器 :mod None; None; 接触-01 :mod None; None; 接触-01 :temporal 之前; 离开-01 :ARG0 person
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: 分配-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 分配-01 :ARG2 吹奏-01; 吹奏-01; 吹奏-01 :aspect activity; 吹奏-01 :ARG0 person; 吹奏-01 :ARG1 单簧管; 进入-01 :ARG0 person; 进入-01 :ARG1 military; military; military :name name; name ... (1 more)
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: have-91 :ARG0 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; temporal-quantity :unit 小时 ... (37 more)
  you have, the gold does not: have-reason-91 :aspect state; have-91 :ARG1 学员; military :part 学员; military; military :name name; have-91 :ARG2 时间; 时间 :mod None; None; 时间 :mod None; None; 时间 :quant None; None; None :op1 temporal-quantity; temporal-quantity :unit None ... (37 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 要领 :mod 乐器; 乐器; 乐器 :mod 西洋; 西洋; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :ARG0 individual-person ... (7 more)
  you have, the gold does not: 掌握-01 :aspect performance; 掌握-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 要领 :topic None; None; None :mod None; None; 掌握-01 :manner 凭借-01; 凭借-01 :ARG0 person; 凭借-01 :ARG1 None; None; None :op1 None ... (3 more)
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive :op1 脱颖而出-01; 脱颖而出-01; 脱颖而出-01 :ARG0 individual-person; 脱颖而出-01 :ARG1 考核; 脱颖而出-01 :aspect performance; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 院校; 学习-01 :aspect process; 阶段 :mod 正规; 正规; 阶段 :mod 紧张 ... (1 more)
  you have, the gold does not: consecutive :op1 脱颖而出-00; 脱颖而出-00; 脱颖而出-00 :aspect performance; 脱颖而出-00 :ARG0 individual-person; 脱颖而出-00 :temporal 中; 中; 中 :op1 考核; 阶段 :mod None; None; 阶段 :mod None; None; 阶段 :mod None; None; 阶段 :mod None ... (3 more)
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: 任-01 :ARG1 and; and; and :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; and :op2 指挥; have-org-role-91 :ARG3 指挥; and :op3 队长; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队 ... (37 more)
  you have, the gold does not: 任-01 :aspect performance; 任-01 :ARG1 s20andx; s20andx; s20andx :op1 演奏员; military :part 演奏员; military; military :name name; s20andx :op2 指挥; s20andx :op3 队长; 队长 :mod None; None; s20andx :op4 团长; 团长 :mod None; None ... (26 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; name :op4 "管乐"; name :op5 "学会"; consecutive :op2 推举-01; 推举-01 :ARG1 implicit-argument; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-01; 自办-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 自办-01 :ARG1 学会; 学会; 学会 :mod None; None; association :part 学会; and :op2 推举-01; 推举-01 :ARG1 person; 主席 :ord None ... (2 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG0 implicit-argument; implicit-argument; 举办-01 :ARG1 show; show; show :name name; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: 举办-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 举办-01 :ARG1 展演; 展演; 展演 :mod None; None; None :name name; 展演 :mod None; None; 展演 :mod None; None; 展演 :mod None ... (6 more)
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; and :op2 举办-01; 举办-01 :ARG0 individual-person; 普及-01 :cause 讲座 ... (46 more)
  you have, the gold does not: consecutive; consecutive :op1 放到-01; 放到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 精力 :quant None; None; 推广-01 :aspect activity; 普及-01 :aspect activity; 放到-01 :temporal 后; 后 :op1 None; None; None :year 2010 ... (27 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: and; and :op1 担任-01; 担任-01; 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 担任-01 :ARG1 and; and; and :op1 执委; 执委; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association ... (75 more)
  you have, the gold does not: empty
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 教授 :mod 兼职; 兼职; 教授 :place 大学; 大学; 大学 :unit 所; 所; 大学 :example and; and ... (47 more)
  you have, the gold does not: s25andx; s25andx :op1 identity-91; identity-91 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 教授 :mod None; None; None :part 教授; None; None :quant None; None; None :example None; None ... (46 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11; 政协 :mod 全国; 全国; consecutive :op2 进入-01 ... (3 more)
  you have, the gold does not: and; and :op1 当选-01; 委员 :mod None; None; 委员 :mod None; None; 委员 :ord None; None; None :value 11; and :op2 进入-01; and :op3 参政-01; and :op4 连任-01; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 提案-01 :aspect performance; temporal-quantity :unit 年; 年; 提出-01 :mod 连续; 连续 ... (10 more)
  you have, the gold does not: consecutive; consecutive :op1 当选-01; 当选-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 委员 :mod None; None; 委员 :mod None; None; 当选-01 :temporal 后; 后 :op1 date-entity; consecutive :op2 提出-01; 提出-01 :ARG0 person ... (10 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 使用-01 :aspect performance; 乱象 :quant 一些; 一些; 乱象 :example and; and; and :op1 改变-01; 改变-01 :ARG1 and; and; and :op1 速度; 速度 ... (29 more)
  you have, the gold does not: 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 表示-01 :place 会; 出现-01 :aspect performance; 使用-01 :aspect state; 使用-01 :temporal 近年来; 乱象 :quant None; None; 乱象 :example None; None; None :op1 改变-01; 改变-01 :ARG1 None ... (21 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 人 :quant 一些; 一些; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至; 甚至; 人 ... (17 more)
  you have, the gold does not: 人 :quant None; None; 行为 :mod None; None; 行为 :mod None; None; 行为 :mod None; None; 行为 :topic 国歌; 篡改-01 :end-state None; None; None :op1 None; None; None :mod None ... (6 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: and; and :op1 经历-01; 经历-01 :ARG1 变动; 变动; 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; 版本 :mod 乐谱 ... (25 more)
  you have, the gold does not: s30and; s30and :op1 经历-01; 经历-01 :ARG1 变动-01; 变动-01; 变动-01 :aspect performance; 变动-01 :quant None; None; 经历-01 :temporal 上; 上; 上 :op1 None; None; s30and :op2 统一-01; 统一-01; 统一-01 :aspect state ... (17 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: 看到-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位; 音乐家 :quant 1; 音乐家 :mod 老; 老; 发现-01 :ARG1 exist-91; exist-91 ... (41 more)
  you have, the gold does not: 看到-01 :aspect performance; 看到-01 :ARG1 音乐家; 音乐家 :mod None; None; 音乐家 :age None; None; None :op1 70; 发现-01 :aspect performance; 发现-01 :ARG1 新闻; 新闻 :topic 版本; 版本 :mod None; None; 版本 :mod None; None ... (16 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 存在-01 :ARG0 意识; 意识 :mod 教育; 教育; 教育 :mod 国歌; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 当时; 表示-01 :temporal 发表-01; 发表-01 :ARG0 individual-person ... (4 more)
  you have, the gold does not: 表示-01 :aspect performance; 表示-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 表示-01 :mod None; None; 问题 :topic 意识; 意识 :mod None; None; 国歌 :part 意识; 意识 :mod None; None; 表示-01 :temporal 时 ... (6 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01 :aspect performance; 理应-00 :aspect state; have-reason-91 :ARG2 and ... (20 more)
  you have, the gold does not: have-reason-91 :ARG1 立法-01; 立法-01 :aspect process; have-reason-91 :ARG2 认为-01; 认为-01; 认为-01 :aspect performance; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 and; 声音 :mod None; None; 声音 :ord None; None; None :value 1; and :op2 受到-01; 受到-01 :aspect state ... (2 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01; 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 精神 :mod 民族; 民族; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国 ... (10 more)
  you have, the gold does not: 希望-02; 希望-02 :aspect state; 希望-02 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 希望-02 :ARG1 反映-01; 反映-01; 反映-01 :aspect performance; 反映-01 :manner 通过-01; 通过-01; 通过-01 :aspect process; 通过-01 :ARG1 立法-01; 反映-01 :ARG1 and ... (10 more)
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01; 表决-01 :ARG0 会议; 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op2 "人民"; name :op3 "代表"; name :op4 "大会" ... (23 more)
  you have, the gold does not: 通过-01 :ARG0 会议; 会议 :ord None; None; None :value 3; None :value 29; None :value 12; 会议 :mod None; None; 会议 :part 会议; 会议; 会议 :ord None; 委员会 :part 会议; 委员会; 委员会 :mod None ... (18 more)
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: 写下-01 :ARG1 感慨; 感慨; identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; 中; 中 :op1 国歌; exist-91 :ARG2 故事; 故事 :topic country; country; country :name name ... (26 more)
  you have, the gold does not: 写下-01 :ARG1 and; and :op1 have-91; have-91; have-91 :aspect state; have-91 :ARG1 国歌; have-91 :ARG2 故事; 故事 :mod None; None; and :op2 have-91; have-91; have-91 :aspect state; have-91 :ARG1 国歌; have-91 :ARG2 精神; 精神 :mod None ... (13 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 孩子 :quant 更多; 更多; 艺术 :mod 管乐; 管乐; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上
  you have, the gold does not: 呼吁-01 :place 会; 会; 呼吁-01 :mod None; None; 让-02 :aspect state; 孩子 :quant None; None; 艺术 :mod None; None
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; award; award :name name; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届 ... (18 more)
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :aspect performance; 获评-00 :ARG1 individual-person; 获评-00 :ARG2 青年; 青年; 青年 :mod None; None; 青年 :mod None; None; 青年 :quant None; None; 青年 :ord None; None ... (15 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家 ... (3 more)
  you have, the gold does not: 授予-01 :ARG0 military; military; military :name name; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 名家; 名家 :mod None; None; 名家 :mod None; None; 授予-01 :ARG2 individual-person; individual-person; individual-person :name name; name ... (1 more)
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; name :op1 "解放军报"; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥; 指挥 :mod 青年; 青年 ... (86 more)
  you have, the gold does not: and :op1 评价-01; 评价-01; 评价-01 :aspect performance; 评价-01 :ARG0 newspaper; name :op1 "《"; name :op2 "解放军报"; name :op3 "》"; 评价-01 :ARG1 individual-person; 评价-01 :topic s40x指挥; s40x指挥; s40x指挥 :mod None; None; s40x指挥 :mod None; None ... (29 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (author :full-affirmative 提案-01(s5)); (author :full-affirmative 立法-01(s5)) ... (247 more)
  you have, the gold does not: (document-creation-time :before 毕业-01(s1)); (考入-01(s1) :after 毕业-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before 任-01(s2)); (任-01(s2) :after 任-01(s2)); (document-creation-time :overlap 任-01(s2)); (author :full-affirmative 任-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 享受-01(s3)); (document-creation-time :before 颁发-01(s3)); (author :full-affirmative identity-91(s3)); (individual-person(s2) :same-entity person(s3)); (document-creation-time :before 担任-01(s4)); (document-creation-time :before 指挥-01(s4)); (document-creation-time :before 演奏-01(s4)); (author :full-affirmative 指挥-01(s4)); (person(s3) :same-entity individual-person(s4)); (document-creation-time :before 当选-01(s5)); (提出-01(s5) :after 当选-01(s5)); (document-creation-time :before 成为-01(s5)); (document-creation-time :before 建议-01(s5)); (document-creation-time :overlap 立法-01(s5)); (individual-person(s4) :same-entity person(s5)); (国歌(s4) :same-entity 国歌(s5)); (document-creation-time :before 出生-01(s6)); (成长-01(s6) :after 出生-01(s6)); (document-creation-time :before 喜欢-01(s6)) ... (167 more)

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
