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

- Each sentence gets one graph with a single root. Never add a second top-level graph, a stray `:mod (...)` outside the root, or a `multi-sentence` inside one sentence. If a sentence has several clauses, join them with `and`, `consecutive`, `but-91` and so on. Every concept needs its own variable: write `:mod (s2x / 人道主义)`, never `:mod 人道主义`. The only bare values are numbers, strings, `-` and `umr-unknown`.
- Do not use `:domain`, `:poss`, `:location` or `:quote-of`. Do not put `:modal-strength` on graph nodes; modal strength goes only in the document-level triples.
- Concepts follow the tokens of the text: one token is one concept. As a rule, two tokens are not merged into one.
  - Keep single-token compounds whole: 刻有-01, 贴出-01, 捐出-01, 收礼-01, 印有-01, 长达-01, 写道-01, 致力于-01, 不治身亡-01, 别具一格-01, 薄-01, 原居国, 每一辆, 大饥荒, 两年 (两年 后 → `(后 :op1 (两年))`).
  - Words written as separate tokens stay separate concepts, related by `:mod`/`:topic`/ARGs:
    - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`
    - 精确 制导 导弹 → `(导弹 :mod (制导 :mod (精确)))`
    - 人道 主义 救援 → `(救援-01 :mod (主义 :topic (人道)))`
  - The gold now and then merges a short fixed phrase: 国家 级 → 国家级, 多 家 → 多家, 每 人 → 每人 (`:manner (每人)`). Do not rely on this. Keep tokens separate by default.
- Demonstrative and classifier:
  - Some tokens are written as one concept: 这场 → `(这场)`, 这次 → `(这次)`, 该 → `(该)`.
  - 这种 X → `(X :mod (这) :unit (种))`.
  - 多种 X → `(X :quant (多) :unit (种))`.
  - 该次 地震 is often dropped.
- One noun with several relative clauses (X 是由 A 设计、获得授权、于…生产的金币): do not join the verbs with `and`.
  - Make the main verb the root, and hang the other verbs on the shared noun as `:ARG0-of` / `:ARG1-of`.
  - Relative clauses of location take `:place-of`: 遇袭地点 → `(地点 :place-of (遇袭-00))`.
- "X 是 (由 Y 创办的) 人道主义组织", with a distinct category noun → `(identity-91 :ARG1 X :ARG2 (组织 :mod (人道主义) :ARG1-of (创办-01 :ARG0 Y)))`. The gold once wrote 是-01 (ARG1, ARG2) instead. identity-91 is the default.
- Apposition, a descriptor noun next to a name (人道主义组织世界中央厨房) → the named entity takes `:ARG1-of (identity-91 :ARG2 (组织 :mod …))`.
- Profession or role words before a person's name (著名厨师和餐馆老板何塞) → `(person :name … :ARG1-of (have-role-91 :ARG3 (and (厨师) (老板 :possessor (餐馆)) :mod (著名))))`. The gold sometimes puts the name on the profession noun instead: `(雕刻师 :name (name …))`.
- "X事件" (空袭事件) → 事件 is the head: `(事件 :mod (空袭-01 …))`.
- Possession ("X 的 Y"): the possessed noun is the parent with `:possessor` X, or write X `:possessor-of` Y.
- Part and whole: the part is the parent and the whole is its `:part-of` child, nested. Writing `:part` would mean the parent is the whole.
  - 美国西岸 → `(西岸 :part-of (country 美国))`
  - 车队的7名工作者 → `(工作者 :part-of 车队)`
  - An area inside an area (西岸部分地区) → `(地区 :place (西岸 …))`.
- People of a place (加沙平民) → `(平民 :place 加沙)`, not `:part`.
- Sides and areas of an object (硬币正面刻有…): the object is the argument, and the area is `:place` on the event.
  - `(刻有-01 :ARG1 (硬币) :ARG2 … :place (正面))`
  - 周围有花环 → `(有-03 :ARG1 硬币 :ARG2 花环 :place (周围))`
  - 背面的中间是 A 和 B → `(identity-91 :ARG1 硬币 :ARG2 (and A B) :place (背面 :part (中间)))`
- Possession and existence:
  - "X 有 Y" → 有-03 :ARG1 X :ARG2 Y. have-91 is also accepted.
  - "X 存在 多种 Y" (X has Y) → have-91 :ARG1 X :ARG2 Y.
  - A 和 B 有区别 → `(exist-91 :ARG1 (and A B) :ARG2 (区别))`.
  - 没有…问题 → `have-91 :ARG1 (问题)` with full-negative.
- Membership and office:
  - Members or officials → `have-org-role-92 :ARG2 org`, e.g. 哈马斯成员 → `(成员 :ARG1-of (have-org-role-92 :ARG2 哈马斯))`. The person is ARG1. Do not add `:ARG0`.
  - X的工作人员 → `(人员 :ARG0-of (工作-01 :place X))`. 外籍工作人员 → `(人员 :mod (外籍) :ARG0-of (工作-01))`.
  - Kinship (妻子) → have-rel-role-92 with `:ARG2` the other person and the role word as a node (`:ARG4 (妻子)`).
- Within a sentence, a later reference to the same participant (以方, 其, 他们, 该组织) is a re-entrancy of the earlier variable, not a new node. 以色列方面 → just `(country 以色列)`.
- Named entities:
  - 世界中央厨房 and any 联合国 body → international-organization. Gaza → local-region.
  - 台湾 → region. 全台 → `(region :name (name :op1 "全" :op2 "台"))`. 东部, used alone for a part of the country, → `(country-region :name "东部")`.
  - Armed groups → armed-organization. 以军 → `(军队 :possessor-of (country 以色列))`.
  - Hospital → facility. Facebook → `platform`. 国会 and city councils → government-organization. Railway lines → railway-line. Roads → road.
  - Other NGOs and groups → `organization`. Nationality modifiers → nationality. 美加籍 → `(and (nationality 美国) (nationality 加拿大))`.
  - Named versions of a product (1870-S 版) → `(product :name (name :op1 "1870-S" :op2 "版"))`. A named earthquake (恒春 地震) → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
- An organization name led by a place: the place comes out as `:possessor`.
  - 美国 铸币局 → `(government-organization :name (name :op1 "铸币局") :possessor (country :name "美国"))`
  - 旧金山 铸币局 → `铸币局 :possessor (旧金山)`
  - 新北市 议会 → `议会 :possessor (city 新北市)`
- A chain of place names written in a row (台湾 花莲 县; 花莲 县 秀林 乡 和平 村) → one named entity whose name has every token as an op. The type comes from the first unit (county). Do not split the chain into nested `:part-of` entities.
- Names: one `:opN` per token of the text. The gold sometimes keeps the separator `·` as an op and sometimes drops it (詹姆斯 巴顿 朗埃克). Quoted descriptive labels are plain concepts. A parenthetical English gloss → `:ARG1-of (identity-91 :ARG2 (three-dollar-piece))`, lower-case and hyphenated.
- Geographic coordinates: one document used `(geographical-coordinate-entity :lat … :long …)`. Another wrote 震中位于北纬…东经… as `(have-place-91 :ARG1 震中 :ARG2 (and (location :direction (北) :quant 23.77 :unit (度)) (location :direction (东) …)))`.
- An elided head noun (第一次 meaning the first position) → `implicit-argument` with its modifiers. An elided predicate → `implicit-predicate`.
- Chinese verb senses: look the word up before writing `-00`.
  - Event nouns, also when they modify a noun, take a sense: 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01, 裁决-01, 事发-01, 工作-01, 武装-01, 地震-01, 攻击-01, 调查-01. The gold sometimes writes a repeated 地震 bare.
  - Other words with a -01 sense: 罹难-01, 受伤-01, 投产-01, 头戴-01, 留置-01, 失联-01, 半倒-01, 适逢-01, 散落-01, 移除-01, 指出-01, 开火-01, 表示-01, 接驳-01, 停驶-01, 外宿-01, 离谱-01.
  - The gold wrote -00 for 遇袭-00, 诉-00, 葬-00, 穿着-00, 相隔-00, 隔-00 and 一心-00.
  - Bare, with no number: 观测, 争议, 流通, 疏运, 不同 (as a predicate).
- Senses and argument numbers:
  - 称 meaning "say" → 称-02 (ARG0 the speaker, ARG1 the content), never 称-01, which is naming.
  - 想 办法 → 想-01 :ARG1 (办法). 办法 then takes `:purpose (确保-01 …)`.
  - 发生-01: the event is ARG0 (the gold also wrote ARG1). The place is `:place`, not ARG1.
  - 罹难-01, 受伤-01, 留置-01, 失联-01: PropBank gives ARG0 for the person, but the latest gold wrote ARG1. Use ARG1 for persons in casualty lists.
  - 停驶-01 :ARG1 the vehicles or lines.
  - 死亡-01: ARG1 the dead, ARG0 the cause. 因为 X 而死亡 → `(死亡-01 :ARG0 X)`.
  - 造成-01: ARG0 the cause, ARG1 the casualties, ARG2 further damage. "造成 A 罹难…，另有房屋倒塌…，道路…受到损毁" is all one 造成-01: the casualties go under ARG1, and 倒塌/半倒/损毁 go under ARG2 as `and`.
  - 要求-02: ARG0 the asker, ARG1 the person asked, ARG2 the action.
  - 组成-01: ARG0 the whole, ARG1 the parts.
  - 位于-01: ARG0 the thing, ARG1 the place.
  - 相隔-00 / 隔-00: ARG0 A, ARG1 B, ARG2 the distance.
  - 来自-01: `person :ARG0-of (来自-01 :ARG1 country)`.
  - 长达-01: ARG0 the thing, ARG1 the measure.
  - 方便-01: ARG0 the person helped, ARG1 the activity.
  - 有限-01 / 少-01: ARG0 / ARG1 the thing described.
  - 影响-01: ARG0 the cause only, unless an object is written.
- "是否 Y" → `(truth-value :polarity-of Y)`.
- Adjectives used as predicates (有限, 少, 不同, 离谱, 薄, 严重) are the predicate itself, not have-mod-91. Adjectives modifying a noun stay `:mod`. Material adjectives (银质, 铜质) → `:material`. 罕见的品种 → `(品种 :mod (罕见 :degree intensifier))`.
- Copulas, light verbs and passives:
  - 进行 + an event noun → the event noun alone is the predicate.
  - Passive markers 遭, 受, 受到 are dropped: the event alone is the predicate, with its real arguments. 遭大批网友批评 → `(批评-01 :ARG0 网友 …)`. 受到损毁 → `损毁-01`. 受地震影响 → `影响-01`.
  - Only 遭到 (遭到袭击) was kept as 遭到-01 in one gold.
  - Keep 予以-01, 获-01, 发动-01, 用于-01, 用以-01 and 位于-01 as predicates.
  - 据 X 显示/报告 → 显示-01 / 报告-01 as the root, with ARG0 X and ARG1 the reported clauses.
- Clauses with a shared subject → `(and (通过-01 :ARG0 法官) (要求-02 :ARG0 法官 …))`.
- Subsets and examples:
  - 其中27人为儿童 → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 …)))`. "其中许多版本的…" was simpler in the gold: `(版本 :quant (许多) :mod (其中))`.
  - "A 等 N 位 Y" and lists with 等 → `(Y :quant N :example A)`.
  - 特别是 (在)… → `:example` on the clause it illustrates.
- Cause:
  - 致使/导致 → `have-cause-91 :ARG1 result :ARG2 cause`.
  - 因/由于 → `:cause`. 因 X 而 Y has also been written `:reason`.
  - "造任何口业，都会祸延子孙" → have-cause-91.
  - "要 X，才能 Y" → `(have-condition-91 :ARG1 X :ARG2 Y)`.
- Numbers:
  - Arabic numerals stay as in the text, with the Chinese unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
  - Numbers written in characters stay concepts: 两 → `:quant (两)`.
  - Number + unit + noun, including currency: put `:quant` and `:unit` directly on the noun, never a monetary-quantity inside. 3 美元 金币 → `(金币 :quant 3 :unit (美元))`. 3 美分 邮票 → `(邮票 :quant 3 :unit (美分))`. Also 金额, 薪资, 粮食.
  - Use a `*-quantity` concept only for a free-standing measure: a distance, 7.2 级 → `(seismic-quantity :quant 7.2 :unit (级))`, a total. 共 5.6 万元 → `:ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 5.6 :unit (万元)))`.
  - N 以上 (magnitude) → `(seismic-quantity :quant 7.0 :scale (以上))`.
  - 约 N → `:quant (约 :op1 N)`. Classifiers are `:unit`.
- Adverbs such as 一度, 全面, 均, 只能, 已, 最终, 特别, 再也, 难得, 大量, 都, 临时, 后续 → `:mod (word)`. 大量 is `:mod`, not `:manner`.
- Locative and temporal nouns used like prepositions are concepts with `:op1`: 后, 前, 时, 中, 期间, 截至. 此后 → `(后 :op1 (此))`. Dates attach with `:temporal`. Clock times: `:time "7h58m09s"`. 上午 next to a clock time → `:mod (上午)` on the event.
- Discourse connectives:
  - Never use and-but or and-contrast for 但, 而, 则. The only and-but is 不是…而是.
  - 但, 虽然…但, 即使…还是 → but-91. Write its children as `:op1`/`:op2`, as both recent gold documents did.
  - 而/则 contrasting two parallel facts → contrast-91. 不但…而且 and plain coordination → `and`.
  - Successive events in time → `consecutive` with the ops in time order. This includes two clauses with successive dates: 于1889年停产，国会在次年中止 → consecutive, not `and`.
- Sources and quotes: 根据 X → `:ARG1-of (have-source-91 :ARG2 X)`. Quoted content after 写道/称/表示 → ARG1 of the reporting event.
- Pronouns: 我们 → `(person :refer-person 1st :refer-number plural)`. 咱/大家 → `:refer-person incl`.
- Do not add arguments the sentence leaves unexpressed. Do not copy the subject into embedded verbs (使用, 购买) unless it is written there.
- Aspect:
  - Completed past events → performance.
  - Properties, descriptions and relative-clause states → state.
  - Repeated or general events → habitual. Ongoing efforts → endeavor.
  - Activity only for an ongoing, unbounded event. A title line gets no aspect.
- Modal strength:
  - Attach every event directly to author, with no triple whose first element is an event.
  - Negation: full-negative only on the single event really denied. 不再需要使用 → 使用-01 only. Do not also negate 需要 or the 时 clause.
  - 难得一见 → `(author :partial-negative 一见)`.
  - Purpose and conditional events may take neutral-affirmative.
- Temporal triples:
  - The gold rarely writes `(document-creation-time :before date-entity)`. Give each sentence's main event a parent: `(document-creation-time :before X)` for the past, `(present-reference :overlap X)` for states that still hold.
  - A date may be linked to its event with `(date :overlap event)` or `(date :contained event)`. Do this once per date at most.
  - Then add intra-sentence links: `:overlap` for co-occurring events, `:after`/`:before` for 后/前 and sequences. `(A :after B)` means B is after A. Leave out links you are unsure of.
- Coreference: keep it small, 0–3 links per document. One recent gold had three; another had none.
  - Link only clear cross-sentence mentions marked by a demonstrative or pronoun, such as 这种金币 → an earlier 金币.
  - Do not chain every repetition of the main event (地震 in each sentence) or of a repeated name.
  - Use `:subset-of` for one of several. Never link a node to itself.

The practice material is given to you in 2 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 3 (zh-t0018)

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
(s1a / identity-91
    :ARG1 (s1b / 案
        :ARG1-of (s1c / identity-91
            :ARG2 (s1d / 遇袭-00
                :ARG1 (s1e / 车队
                    :possessor (s1f / international-organization
                        :name (s1g / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :ARG1-of (s1h / identity-91
                            :ARG2 (s1i / 组织
                                :mod (s1j / 人道主义)))))
                :place (s1k / local-region
                    :name (s1l / name :op1 "加沙"))
                :aspect performance)))
    :ARG2 (s1m / 事件
        :mod (s1n / 空袭-01
            :ARG0 (s1o / armed-organization
                :name (s1p / name :op1 "国防军")
                :possessor-of (s1q / country
                    :name (s1r / name :op1 "以色列")))
            :ARG1 s1e
            :frequency 3
            :unit (s1s / 次)
            :mod (s1t / 无人机)
            :manner (s1u / 连续)
            :temporal (s1v / date-entity
                :year 2024
                :month 4
                :day 1
                :dayperiod (s1w / 晚))
            :temporal (s1x / 提供-01
                :ARG0 s1e
                :ARG1 (s1y / 援助-01
                    :mod (s1z / 人道)
                    :ARG1 (s1a2 / 粮食))
                :place (s1b2 / city
                    :name (s1c2 / name :op1 "代尔拜莱赫")
                    :part-of (s1d2 / 中部
                        :part-of (s1e2 / local-region
                            :name (s1f2 / name :op1 "加沙" :op2 "地带"))))
                :aspect activity)
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / have-cause-91
    :ARG1 (s2b / 身亡-01
        :ARG0 (s2c / 工作者
            :quant 7
            :unit (s2d / 名)
            :mod (s2e / 人道)
            :mod (s2f / 全员)
            :part-of (s2g / 车队))
        :aspect performance)
    :ARG2 (s2h / 袭击-01
        :mod (s2i / 这场)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3c / international-organization
            :name (s3d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3e / 暂停-01
            :ARG0 s3c
            :ARG1 (s3f / 行动-01
                :mod (s3g / 援助-01
                    :mod (s3h / 人道))
                :place (s3i / local-region
                    :name (s3j / name :op1 "加沙" :op2 "地带"))
                :possessor s3c)
            :aspect performance)
        :temporal (s3k / 后
            :op1 (s3l / 发生-01
                :ARG0 (s3m / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3n / 指出-01
        :ARG0 s3c
        :ARG1 (s3o / 饶恕-01
            :ARG1 (s3p / 行为
                :mod (s3q / and
                    :op1 (s3r / 作为-02
                        :ARG1 (s3s / 粮食)
                        :ARG2 (s3t / 武器
                            :mod (s3u / 战争))
                        :aspect habitual)
                    :op2 (s3v / 袭击-01
                        :ARG1 (s3w / 援助者
                            :mod (s3x / 人道))
                        :aspect habitual)))
            :polarity -
            :aspect state)
        :aspect performance)
    :op3 (s3y / 表示-01
        :ARG0 (s3z / 领袖
            :part-of (s3a2 / 各国
                :mod (s3b2 / 世界)))
        :ARG1 (s3c2 / 震惊-01
            :ARG0 s3z
            :aspect state)
        :aspect performance)
    :op4 (s3d2 / 谴责-01
        :ARG0 s3z
        :ARG1 (s3e2 / 事件
            :mod (s3f2 / 空袭-01
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / but-91
    :ARG1 (s4b / and
        :op1 (s4c / 承认-01
            :ARG0 (s4d / country
                :name (s4e / name :op1 "以色列"))
            :ARG1 (s4f / 责任)
            :temporal (s4g / 立刻)
            :aspect performance)
        :op2 (s4h / 道歉-01
            :ARG0 s4d
            :aspect performance))
    :ARG2 (s4i / 坚持-01
        :ARG0 s4d
        :ARG1 (s4j / identity-91
            :ARG1 (s4k / 空袭-01
                :mod (s4l / 这次)
                :aspect performance)
            :ARG2 (s4m / 意外
                :mod (s4n / 不幸)
                :ARG1-of (s4o / 导致-01
                    :ARG0 (s4p / 以为-01
                        :ARG0 s4d
                        :ARG1 (s4q / 混入-01
                            :ARG1 (s4r / 成员
                                :mod (s4s / 武装-01)
                                :ARG1-of (s4t / have-org-role-92
                                    :ARG2 (s4u / armed-organization
                                        :name (s4v / name :op1 "哈马斯"))))
                            :place (s4w / 车队)
                            :aspect performance)
                        :mod (s4x / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发动-01
        :ARG0 (s5c / armed-organization
            :name (s5d / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5f / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5g / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5h / 予以-01
        :ARG0 (s5i / country
            :name (s5j / name :op1 "以色列"))
        :ARG1 (s5k / 反击-01
            :ARG0 s5i
            :ARG1 s5e
            :aspect performance)
        :temporal (s5l / 随即)
        :aspect performance)
    :op3 (s5m / 宣战-01
        :ARG0 s5i
        :ARG1 s5c
        :aspect performance)
    :op4 (s5n / 爆发-01
        :ARG1 (s5o / war
            :name (s5p / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 面临-01
    :ARG0 (s6b / local-region
        :name (s6c / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6d / 饥荒
        :mod (s6e / 大)
        :mod (s6f / 人为))
    :temporal (s6g / 后
        :op1 (s6h / 此))
    :cause (s6i / 封锁-01
        :ARG0 (s6j / country
            :name (s6k / name :op1 "以色列"))
        :ARG1 s6b
        :aspect activity)
    :mod (s6l / 正)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / 身亡-01
    :ARG0 (s7b / 人员
        :quant 173
        :unit (s7c / 名)
        :ARG0-of (s7d / 工作-01
            :place (s7e / international-organization
                :name (s7f / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7g / 简称-01
                    :ARG2 (s7h / unrwa))
                :ARG0-of (s7i / 提供-01
                    :ARG1 (s7j / 援助-01
                        :mod (s7k / 人道主义))
                    :ARG2 (s7l / 平民
                        :place (s7m / local-region
                            :name (s7n / name :op1 "加沙")))
                    :aspect activity))
            :aspect state))
    :place (s7o / 行动-01)
    :temporal (s7p / 至
        :op1 (s7q / date-entity
            :year 2024
            :month 4
            :day 2))
    :mod (s7r / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 通过-01
        :ARG0 (s8c / 法官
            :ARG3-of (s8d / have-org-role-92
                :ARG2 (s8e / international-organization
                    :name (s8f / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8g / 参与-01
                :ARG1 (s8h / 审理-01
                    :ARG1 (s8i / 诉-00
                        :ARG0 (s8j / country
                            :name (s8k / name :op1 "南非"))
                        :ARG1 (s8l / country
                            :name (s8m / name :op1 "以色列"))
                        :ARG2 (s8n / 犯下-01
                            :ARG0 s8l
                            :ARG1 (s8o / 罪
                                :mod (s8p / 灭绝-01
                                    :ARG1 (s8q / 种族))))
                        :aspect performance)
                    :aspect activity)
                :aspect performance))
        :ARG1 (s8r / 裁决-01
            :mod (s8s / 临时)
            :aspect performance)
        :manner (s8t / 一致)
        :temporal (s8u / temporal-quantity
            :quant 3
            :unit (s8v / 天)
            :mod (s8w / 前
                :op1 (s8x / 事发-01)))
        :aspect performance)
    :op2 (s8y / 要求-02
        :ARG0 s8c
        :ARG1 s8l
        :ARG2 (s8z / and
            :op1 (s8a2 / 保证-01
                :ARG0 s8l
                :ARG1 (s8b2 / 进入-01
                    :ARG1 (s8c2 / 物资
                        :mod (s8d2 / 救援-01))
                    :ARG2 (s8e2 / local-region
                        :name (s8f2 / name :op1 "加沙"))
                    :manner (s8g2 / 受-01
                        :polarity -
                        :ARG1 (s8h2 / 阻碍-01
                            :quant (s8i2 / 任何)))
                    :mod (s8j2 / 能够)
                    :aspect performance)
                :mod (s8k2 / 必须)
                :aspect performance)
            :op2 (s8l2 / 保证-01
                :ARG0 s8l
                :ARG1 (s8m2 / 供应-01
                    :ARG1 (s8n2 / 水电
                        :mod (s8o2 / 所需
                            :mod (s8p2 / 基本)
                            :mod (s8q2 / 生活))
                        :place (s8r2 / local-region
                            :name (s8s2 / name :op1 "加沙" :op2 "地带")))
                    :aspect performance)
                :aspect performance)
            :op3 (s8t2 / 展开-01
                :ARG0 s8l
                :ARG1 (s8u2 / 救援-01
                    :mod (s8v2 / 人道主义))
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / 写道-01
    :ARG0 (s9b / 裁决-01
        :mod (s9c / 临时)
        :aspect performance)
    :ARG1 (s9d / and-but
        :op1 (s9e / 面临-01
            :ARG0 (s9f / local-region
                :name (s9g / name :op1 "加沙"))
            :ARG1 (s9h / 危机
                :topic (s9i / 大饥荒))
            :aspect state)
        :op2 (s9j / 发生-01
            :ARG0 (s9k / 大饥荒)
            :ARG1 s9f
            :aspect state))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 报告-01
    :ARG0 (s10b / 观察员
        :ARG3-of (s10c / have-org-role-92
            :ARG2 (s10d / international-organization
                :name (s10e / name :op1 "联合国"))))
    :ARG1 (s10f / 死亡-01
        :ARG0 (s10g / and
            :op1 (s10h / 营养不良-01
                :aspect state)
            :op2 (s10i / 脱水-01
                :aspect state))
        :ARG1 (s10j / 人
            :quant 31
            :ARG2-of (s10k / include-91
                :ARG1 (s10l / 人
                    :quant 27
                    :mod (s10m / 儿童))))
        :place (s10n / local-region
            :name (s10o / name :op1 "加沙"))
        :mod (s10p / 已经)
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / identity-91
        :ARG1 (s11c / international-organization
            :name (s11d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11e / 组织
            :mod (s11f / 人道主义)
            :ARG1-of (s11g / 创办-01
                :ARG0 (s11h / person
                    :name (s11i / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11j / have-role-91
                        :ARG3 (s11k / and
                            :op1 (s11l / 厨师)
                            :op2 (s11m / 老板
                                :possessor (s11n / 餐馆))
                            :mod (s11o / 著名))))
                :aspect performance))
        :aspect state)
    :op2 (s11p / 致力于-01
        :ARG0 s11c
        :ARG1 (s11q / 提供-01
            :ARG0 s11c
            :ARG1 (s11r / 援助-01
                :mod (s11s / 食品))
            :ARG2 (s11t / and
                :op1 (s11u / 灾民)
                :op2 (s11v / 难民)
                :ARG1-of (s11w / 影响-01
                    :ARG0 (s11x / or
                        :op1 (s11y / 灾害
                            :mod (s11z / 自然))
                        :op2 (s11a2 / 冲突
                            :mod (s11b2 / 武装)))
                    :aspect performance)
                :place (s11c2 / 各地
                    :mod (s11d2 / 世界)))
            :aspect habitual)
        :aspect endeavor))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 开火-01
        :ARG0 (s12c / 狙击手
            :part-of (s12d / armed-organization
                :name (s12e / name :op1 "国防军")
                :possessor-of (s12f / country
                    :name (s12g / name :op1 "以色列"))))
        :ARG1 (s12h / 汽车
            :possessor (s12i / international-organization
                :name (s12j / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12k / temporal-quantity
            :quant (s12l / 两)
            :unit (s12m / 天)
            :mod (s12n / 前
                :op1 (s12o / 事发-01)))
        :mod (s12p / 曾)
        :aspect performance)
    :op2 (s12q / 投诉-01
        :ARG0 s12i
        :ARG2 s12f
        :temporal (s12r / 立刻)
        :aspect performance)
    :op3 (s12s / 要求-02
        :ARG0 s12i
        :ARG1 s12f
        :ARG2 (s12t / 保障-01
            :ARG1 (s12u / 安全
                :possessor (s12v / 人员
                    :ARG0-of (s12w / 工作-01
                        :mod (s12x / 人道))))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 卸下-01
    :ARG0 (s13b / international-organization
        :name (s13c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13d / 粮食
        :quant (s13e / 约 :op1 100)
        :unit (s13f / 公吨)
        :ARG0-of (s13g / 用于-01
            :ARG1 (s13h / 救援-01
                :mod (s13i / 主义
                    :topic (s13j / 人道)))))
    :source (s13k / 货船
        :place (s13l / 港口
            :part-of (s13m / 北部
                :part-of (s13n / local-region
                    :name (s13o / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13p / temporal-quantity
        :quant (s13q / 一)
        :unit (s13r / 小时)
        :mod (s13s / 前
            :op1 (s13t / 发生-01
                :ARG0 (s13u / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 前往-01
    :ARG0 (s14b / 货车
        :possessor (s14c / organization
            :ARG1-of (s14d / identity-91
                :ARG2 (s14e / 组织)))
        :ARG0-of (s14f / 运送-01
            :ARG1 (s14g / 物资
                :mod (s14h / 救援-01))
            :aspect activity))
    :ARG1 (s14i / 仓库
        :ARG0-of (s14j / 位于-01
            :ARG1 (s14k / city
                :name (s14l / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG0-of (s14m / 用以-01
            :ARG1 (s14n / 存放-01
                :ARG1 (s14o / 粮食
                    :mod (s14p / 救援-01))
                :aspect habitual)
            :aspect state))
    :manner (s14q / 护送-01
        :ARG0 (s14r / 车队
            :ARG0-of (s14s / 组成-01
                :ARG1 (s14t / 汽车
                    :quant 3
                    :unit (s14u / 辆))
                :aspect state))
        :ARG1 s14b
        :aspect activity)
    :temporal (s14v / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / 命中-01
        :ARG0 (s15c / 导弹
            :mod (s15d / 小型)
            :mod (s15e / 制导
                :mod (s15f / 精确))
            :possessor (s15g / 无人机
                :possessor (s15h / 军队
                    :possessor-of (s15i / country
                        :name (s15j / name :op1 "以色列")))))
        :ARG1 (s15k / 汽车
            :ord (s15l / ordinal-entity :value 1 :unit (s15m / 辆)))
        :temporal (s15n / 后
            :op1 (s15o / and
                :op1 (s15p / 卸下-01
                    :ARG0 (s15q / 车队)
                    :ARG1 (s15r / 粮食)
                    :aspect performance)
                :op2 (s15s / 离开-01
                    :ARG0 s15q
                    :ARG1 (s15t / 仓库)
                    :aspect performance)))
        :mod (s15u / 首先)
        :aspect performance)
    :op2 (s15v / 移动-01
        :ARG0 (s15w / 人员
            :ARG0-of (s15x / 存活-01
                :aspect performance))
        :goal (s15y / 车
            :ord (s15z / ordinal-entity :value 2 :unit (s15a2 / 辆)))
        :aspect performance)
    :op3 (s15b2 / 逃跑-01
        :ARG0 s15w
        :aspect performance)
    :op4 (s15c2 / 呼救-01
        :ARG0 s15w
        :ARG2 (s15d2 / 上级)
        :instrument (s15e2 / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 命中-01
        :ARG0 (s16c / 导弹)
        :ARG1 (s16d / 车
            :ord (s16e / ordinal-entity :value 2 :unit (s16f / 辆)))
        :temporal (s16g / 后
            :op1 (s16h / 行驶-01
                :ARG0 s16d
                :duration (s16i / temporal-quantity
                    :quant (s16j / 数十)
                    :unit (s16k / 秒钟))
                :aspect performance))
        :mod (s16l / 也)
        :aspect performance)
    :op2 (s16m / 离-02
        :ARG0 s16d
        :ARG1 (s16n / 位置
            :place-of (s16o / 击毁-01
                :ARG1 (s16p / 汽车
                    :ord (s16q / ordinal-entity :value 1 :unit (s16r / 辆)))
                :aspect performance))
        :ARG2 (s16s / distance-quantity
            :quant (s16t / 约 :op1 900)
            :unit (s16u / 米))
        :mod (s16v / 仅)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17c / and
            :op1 (s17d / 移动-01
                :ARG0 (s17e / 幸存者)
                :goal (s17f / 汽车
                    :ord (s17g / ordinal-entity :value 3 :unit (s17h / 辆)))
                :aspect performance)
            :op2 (s17i / 继续-01
                :ARG0 s17e
                :ARG1 (s17j / 逃命-01
                    :aspect activity)
                :aspect activity))
        :ARG2 (s17k / 遭到-01
            :ARG1 (s17l / 袭击-01
                :ord (s17m / ordinal-entity :value 3 :unit (s17n / 次))
                :ARG0 (s17o / 无人机)
                :aspect performance)
            :ARG0 s17e
            :temporal (s17p / 后
                :op1 (s17q / 驶离-01
                    :ARG0 s17e
                    :ARG1 (s17r / 地点
                        :place-of (s17s / 袭击-01
                            :ARG1 (s17t / 车
                                :ord (s17u / ordinal-entity :value 2 :unit (s17v / 辆)))
                            :aspect performance))
                    :extent (s17w / distance-quantity
                        :quant (s17x / 约 :op1 1.6)
                        :unit (s17y / 公里))
                    :aspect performance))
            :aspect performance))
    :op2 (s17z / 身亡-01
        :ARG0 (s17a2 / 工作者
            :quant 7
            :unit (s17b2 / 名)
            :mod (s17c2 / 人道)
            :mod (s17d2 / 全员)
            :part-of (s17e2 / 车队))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 长达-01
        :ARG0 (s18c / 距离
            :mod (s18d / 整个)
            :mod (s18e / 逃离-01
                :ARG1 (s18f / 追杀-01
                    :aspect activity)
                :aspect activity))
        :ARG1 (s18g / distance-quantity
            :quant 2.43
            :unit (s18h / 公里))
        :aspect state)
    :op2 (s18i / 命中-01
        :ARG1 (s18j / 车
            :quant 1
            :unit (s18k / 辆)
            :mod (s18l / 每))
        :manner (s18m / 精确)
        :mod (s18n / 几乎)
        :temporal (s18o / 中
            :op1 (s18p / 过程))
        :aspect performance)
    :op3 (s18q / 命中-01
        :ARG1 (s18r / 车
            :ord (s18s / ordinal-entity :value 2 :unit (s18t / 辆)))
        :manner (s18u / 直接)
        :mod (s18v / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / but-91
    :ARG1 (s19b / 得到-01
        :ARG0 (s19c / 军队
            :possessor-of (s19d / country
                :name (s19e / name :op1 "以色列")))
        :ARG1 (s19f / 情报
            :ARG1-of (s19g / 称-01
                :ARG1 (s19h / and
                    :op1 (s19i / 发现-01
                        :ARG0 s19c
                        :ARG1 (s19j / 混-01
                            :ARG1 (s19k / 人员
                                :quant 1
                                :unit (s19l / 名)
                                :mod (s19m / 武装-01)
                                :ARG0-of (s19n / 持有-01
                                    :ARG1 (s19o / 枪械)
                                    :aspect state))
                            :place (s19p / 货车
                                :mod (s19q / 该))
                            :aspect state)
                        :temporal (s19r / 当时)
                        :aspect performance)
                    :op2 (s19s / contrast-91
                        :ARG1 (s19t / 停留-01
                            :ARG0 (s19u / and
                                :op1 s19k
                                :op2 s19p)
                            :place (s19v / 仓库)
                            :aspect state)
                        :ARG2 (s19w / 离开-01
                            :ARG0 (s19x / 车队
                                :possessor (s19y / international-organization
                                    :name (s19z / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                            :ARG1 s19v
                            :path (s19a2 / 路线
                                :mod (s19b2 / 事先)
                                :ARG1-of (s19c2 / 获-01
                                    :ARG1 (s19d2 / 批准-01
                                        :ARG0 s19c
                                        :aspect performance)))
                            :aspect performance)))
                :aspect performance))
        :aspect performance)
    :ARG2 (s19e2 / 下达-01
        :ARG0 (s19f2 / 部门
            :ARG0-of (s19g2 / 负责-01
                :ARG1 (s19h2 / 确保-01
                    :ARG1 (s19i2 / 安全
                        :possessor (s19j2 / 路线
                            :mod (s19k2 / 行驶-01)
                            :possessor s19x))
                    :aspect state)
                :aspect state))
        :ARG1 (s19l2 / 命令
            :mod (s19m2 / 攻击-01
                :aspect performance))
        :ARG2 (s19n2 / 操作员
            :mod (s19o2 / 无人机))
        :purpose (s19p2 / 确保-01
            :ARG1 (s19q2 / 安全
                :possessor (s19r2 / 路线
                    :mod (s19s2 / 交通)))
            :aspect state)
        :mod (s19t2 / 还是)
        :aspect performance)
    :ARG1-of (s19u2 / have-source-91
        :ARG2 s19c))

# ::snt 20
# sentence level graph:
(s20a / 指出-01
    :ARG0 (s20b / international-organization
        :name (s20c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20d / but-91
        :ARG1 (s20e / 印有-01
            :ARG1 (s20f / 汽车
                :part-of (s20g / 车队))
            :ARG2 (s20h / 标志
                :possessor s20b)
            :place (s20i / and
                :op1 (s20j / 车顶)
                :op2 (s20k / 侧面))
            :mod (s20l / 清楚)
            :aspect state)
        :ARG2 (s20m / 发动-01
            :ARG0 (s20n / 军队
                :possessor-of (s20o / country
                    :name (s20p / name :op1 "以色列")))
            :ARG1 (s20q / 袭击-01
                :ARG1 s20g
                :aspect performance)
            :place (s20r / 地带
                :mod (s20s / 冲突
                    :mod (s20t / 去))
                :ARG1-of (s20u / 控制-01
                    :ARG0 s20n
                    :aspect state)
                :ARG1-of (s20v / identity-91
                    :ARG2 (s20w / deconflicted-zone)))
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 分析-01
        :ARG0 (s21c / organization
            :name (s21d / name :op1 "啤令猫")
            :ARG1-of (s21e / identity-91
                :ARG2 (s21f / 组织
                    :mod (s21g / and
                        :op1 (s21h / 调查-01)
                        :op2 (s21i / 报导-01)))))
        :ARG1 (s21j / 影像)
        :aspect performance)
    :op2 (s21k / 报导-01
        :ARG0 s21c
        :ARG1 (s21l / have-91
            :ARG1 (s21m / 空袭-01
                :mod (s21n / 这次)
                :aspect performance)
            :ARG2 (s21o / 特征
                :possessor (s21p / 空袭-01
                    :mod (s21q / 精准)
                    :ARG0 (s21r / country
                        :name (s21s / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (s21t / identity-91
        :ARG1 (s21u / 坐标
            :mod (s21v / 定位-01
                :mod (s21w / 全球))
            :possessor (s21x / 空袭-01
                :ord (s21y / ordinal-entity :value 1 :unit (s21z / 次))
                :aspect performance))
        :ARG2 (s21a2 / geographical-coordinate-entity :lat 31.4118 :long 34.3231)
        :aspect state)
    :op4 (s21b2 / identity-91
        :ARG1 (s21c2 / 坐标
            :mod (s21d2 / 定位-01
                :mod (s21e2 / 全球))
            :possessor (s21f2 / 空袭-01
                :ord (s21g2 / ordinal-entity :value 2 :unit (s21h2 / 次))
                :aspect performance))
        :ARG2 (s21i2 / geographical-coordinate-entity :lat 31.4168 :long 34.3290)
        :aspect state)
    :op5 (s21j2 / identity-91
        :ARG1 (s21k2 / 坐标
            :mod (s21l2 / 定位-01
                :mod (s21m2 / 全球))
            :possessor (s21n2 / 空袭-01
                :ord (s21o2 / ordinal-entity :value 3 :unit (s21p2 / 次))
                :aspect performance))
        :ARG2 (s21q2 / geographical-coordinate-entity :lat 31.4005 :long 34.3115)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-00
        :ARG0 (s22c / 位置
            :place-of (s22d / 发生-01
                :ARG0 (s22e / 空袭-01
                    :ord (s22f / ordinal-entity :value 2 :unit (s22g / 次))
                    :aspect performance)
                :aspect performance))
        :ARG1 (s22h / implicit-argument
            :ord (s22i / ordinal-entity :value 1 :unit (s22j / 次)))
        :ARG2 (s22k / distance-quantity
            :quant 800
            :unit (s22l / 米))
        :aspect state)
    :op2 (s22m / 隔-00
        :ARG0 (s22n / 空袭-01
            :ord (s22o / ordinal-entity :value 3 :unit (s22p / 次))
            :aspect performance)
        :ARG1 (s22q / 位置
            :ord (s22r / ordinal-entity :value 2 :unit (s22s / 次)))
        :ARG2 (s22t / distance-quantity
            :quant 1.6
            :unit (s22u / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / contrast-91
    :ARG1 (s23b / 获-01
        :ARG1 (s23c / 指定-01
            :ARG0 (s23d / country
                :name (s23e / name :op1 "以色列"))
            :ARG1 (s23f / 道路
                :place (s23g / 地点
                    :place-of (s23h / 遇袭-00
                        :mod (s23i / 头)
                        :quant (s23j / 两)
                        :unit (s23k / 次)
                        :aspect performance)))
            :ARG2 (s23l / 道路
                :ARG1-of (s23m / 可用-01
                    :purpose (s23n / 援助-01
                        :mod (s23o / 人道主义)))
                :ARG1-of (s23p / identity-91
                    :ARG2 (s23q / accessible-road))
                :aspect state)
            :aspect performance)
        :aspect performance)
    :ARG2 (s23r / have-place-91
        :ARG1 (s23s / 地点
            :place-of (s23t / 遇袭-00
                :ord (s23u / ordinal-entity :value 3 :unit (s23v / 次))
                :aspect performance))
        :ARG2 (s23w / 旁边
            :part-of (s23x / 公路
                :mod (s23y / 这条)))
        :aspect state)
    :ARG1-of (s23z / have-source-91
        :ARG2 (s23a2 / international-organization
            :name (s23b2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (s23c2 / identity-91
                :ARG2 (s23d2 / ocha)))))

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 移送-01
        :ARG0 (s24c / organization
            :name (s24d / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24e / 工作者
            :quant 7
            :unit (s24f / 名)
            :mod (s24g / 人道)
            :part-of (s24h / international-organization
                :name (s24i / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24j / 穿着-00
                :ARG1 (s24k / 装备
                    :mod (s24l / 保护))
                :aspect state))
        :goal (s24m / facility
            :name (s24n / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24o / city
                :name (s24p / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect activity)
        :aspect performance)
    :ARG2 (s24r / 身亡-01
        :ARG0 s24e
        :mod (s24s / 不治)
        :mod (s24t / 全员)
        :mod (s24u / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25c / 医院
        :part-of (s25d / 南部
            :part-of (s25e / local-region
                :name (s25f / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / contrast-91
    :ARG1 (s26b / 运回-01
        :ARG1 (s26c / 遗体
            :possessor (s26d / 人员
                :quant 6
                :unit (s26e / 名)
                :mod (s26f / 外籍)
                :ARG0-of (s26g / 工作-01
                    :aspect state)))
        :path (s26h / country
            :name (s26i / name :op1 "埃及"))
        :goal (s26j / 原居国)
        :temporal (s26k / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :ARG2 (s26l / 葬-00
        :ARG1 (s26m / 雇员
            :mod (s26n / nationality
                :name (s26o / name :op1 "巴勒斯坦")))
        :place (s26p / local-region
            :name (s26q / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / identity-91
        :ARG1 (s27c / 人
            :quant 1
            :part-of (s27d / 遇难者))
        :ARG2 (s27e / 人
            :mod (s27f / nationality
                :name (s27g / name :op1 "巴勒斯坦"))
            :ARG0-of (s27h / 原居-01
                :place (s27i / city
                    :name (s27j / name :op1 "拉法" :op2 "市")
                    :part-of (s27k / 南部
                        :part-of (s27l / local-region
                            :name (s27m / name :op1 "加沙"))))
                :aspect state))
        :aspect state)
    :op2 (s27n / 来自-01
        :ARG0 (s27o / 人
            :quant 1
            :part-of s27d)
        :ARG1 (s27p / country
            :name (s27q / name :op1 "波兰"))
        :aspect state)
    :op3 (s27r / 来自-01
        :ARG0 (s27s / 人
            :quant 1
            :part-of s27d)
        :ARG1 (s27t / country
            :name (s27u / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27v / have-91
        :ARG1 (s27w / 人
            :quant 1
            :part-of s27d)
        :ARG2 (s27x / 国籍
            :mod (s27y / 双重)
            :mod (s27z / and
                :op1 (s27a2 / nationality
                    :name (s27b2 / name :op1 "美国"))
                :op2 (s27c2 / nationality
                    :name (s27d2 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27e2 / 来自-01
        :ARG0 (s27f2 / 人
            :quant 3
            :mod (s27g2 / 另外)
            :part-of s27d
            :ARG2-of (s27h2 / include-91
                :ARG1 (s27i2 / 人
                    :quant 2
                    :unit (s27j2 / 名)
                    :mod (s27k2 / nationality
                        :name (s27l2 / name :op1 "英国"))
                    :mod (s27m2 / 道工作者)
                    :ARG0-of (s27n2 / 遇难-01
                        :aspect performance)
                    :ARG0-of (s27o2 / 服役-01
                        :place (s27p2 / military
                            :name (s27q2 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
                        :mod (s27r2 / 曾)
                        :aspect performance))))
        :ARG1 (s27s2 / country
            :name (s27t2 / name :op1 "英国"))
        :aspect state))

# ::snt 28
# sentence level graph:
(s28a / contrast-91
    :ARG1 (s28b / 要求-01
        :ARG0 (s28c / person
            :ARG1-of (s28d / have-rel-role-92
                :ARG2 (s28e / 工作者
                    :mod (s28f / 人道)
                    :mod (s28g / nationality
                        :name (s28h / name :op1 "澳大利亚")))
                :ARG4 (s28i / 家属)))
        :ARG1 (s28j / 调查-01
            :ARG1 (s28k / truth-value
                :polarity-of (s28l / 涉及-01
                    :ARG0 (s28m / 事件)
                    :ARG1 (s28n / 罪行
                        :mod (s28o / 战争))
                    :aspect state))
            :aspect activity)
        :aspect performance)
    :ARG2 (s28p / and
        :op1 (s28q / 拒绝-01
            :ARG0 (s28r / person
                :ARG1-of (s28s / have-rel-role-92
                    :ARG2 (s28t / 工作者
                        :mod (s28u / 人道)
                        :mod (s28v / and
                            :op1 (s28w / nationality
                                :name (s28x / name :op1 "美国"))
                            :op2 (s28y / nationality
                                :name (s28z / name :op1 "加拿大"))))
                    :ARG4 (s28a2 / 家属)))
            :ARG1 (s28b2 / 接受-01
                :ARG0 s28r
                :ARG1 (s28c2 / 道歉-01
                    :ARG0 (s28d2 / country
                        :name (s28e2 / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28f2 / 要求-01
            :ARG0 s28r
            :ARG1 (s28g2 / 展开-01
                :ARG1 (s28h2 / 调查-01
                    :mod (s28i2 / 独立)
                    :aspect activity)
                :aspect performance)
            :aspect performance)
        :op3 (s28j2 / 要求-02
            :ARG0 s28r
            :ARG1 (s28k2 / country
                :name (s28l2 / name :op1 "美国"))
            :ARG2 (s28m2 / 停止-01
                :ARG0 s28k2
                :ARG1 (s28n2 / 提供-01
                    :ARG0 s28k2
                    :ARG1 (s28o2 / 武器)
                    :ARG2 s28d2
                    :aspect habitual)
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / but-91
    :ARG1 (s29b / 计划-01
        :ARG0 (s29c / international-organization
            :name (s29d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29e / 协调-01
            :ARG0 s29c
            :ARG1 (s29f / 供应-01
                :ARG1 (s29g / 粮食
                    :quant 340
                    :unit (s29h / 公吨))
                :ARG2 (s29i / 平民
                    :place (s29j / local-region
                        :name (s29k / name :op1 "加沙")))
                :aspect performance)
            :aspect performance)
        :mod (s29l / 原本)
        :aspect state)
    :ARG2 (s29m / and
        :op1 (s29n / 折返-01
            :ARG0 (s29o / 船队
                :mod (s29p / 货船)
                :ord (s29q / ordinal-entity :value 2 :unit (s29r / 队))
                :ARG0-of (s29s / 前往-01
                    :ARG1 (s29t / local-region
                        :name (s29u / name :op1 "加沙"))
                    :purpose (s29v / 运送-01
                        :ARG1 (s29w / 粮食
                            :mod (s29x / 救援-01))
                        :aspect activity)
                    :aspect activity))
            :goal (s29y / country
                :name (s29z / name :op1 "塞浦路斯"))
            :temporal (s29a2 / date-entity
                :month 4
                :day 3)
            :temporal (s29b2 / 后
                :op1 (s29c2 / 宣布-01
                    :ARG0 s29c
                    :ARG1 (s29d2 / 暂停-01
                        :ARG0 s29c
                        :ARG1 (s29e2 / 行动-01
                            :mod (s29f2 / 人道主义)
                            :place s29t)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29g2 / identity-91
            :ARG1 (s29h2 / 粮食
                :quant (s29i2 / 约 :op1 240)
                :unit (s29j2 / 公吨)
                :ARG1-of (s29k2 / 运载-01
                    :ARG0 s29o
                    :aspect activity))
            :ARG2 (s29l2 / 批
                :ord (s29m2 / ordinal-entity :value 2)
                :part-of (s29n2 / 粮
                    :mod (s29o2 / 援助-01)))
            :aspect state)
        :op3 (s29p2 / identity-91
            :ARG1 (s29q2 / 批次
                :ord (s29r2 / ordinal-entity :value 1)
                :quant 100
                :unit (s29s2 / 公吨))
            :ARG2 (s29t2 / 批
                :ARG1-of (s29u2 / 卸下-01
                    :source (s29v2 / 港口
                        :part-of (s29w2 / 北部
                            :part-of (s29x2 / local-region
                                :name (s29y2 / name :op1 "加沙"))))
                    :temporal (s29z2 / 前
                        :op1 (s29a3 / 事件
                            :mod (s29b3 / 空袭-01
                                :mod (s29c3 / 本次)
                                :aspect performance)))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1v)
               (s1v :contained s1n)
               (s1n :overlap s1x)
               (document-creation-time :before s1d)
               (s1n :overlap s1d)
               (document-creation-time :before s2b)
               (s1n :overlap s2b)
               (document-creation-time :before s3b)
               (s3l :before s3b)
               (s3b :overlap s3n)
               (s3b :before s3y)
               (s3y :overlap s3d2)
               (document-creation-time :before s4c)
               (s4c :overlap s4h)
               (s4c :before s4i)
               (document-creation-time :before s5g)
               (s5g :contained s5b)
               (s5b :before s5h)
               (s5h :overlap s5m)
               (s5m :before s5n)
               (s5n :before s6a)
               (present-reference :overlap s6a)
               (document-creation-time :before s7q)
               (s7q :contained s7a)
               (document-creation-time :before s8b)
               (s8b :overlap s8y)
               (s8b :before s1n)
               (s9a :overlap s9j)
               (document-creation-time :before s9a)
               (document-creation-time :before s10f)
               (document-creation-time :before s10a)
               (present-reference :overlap s11b)
               (present-reference :overlap s11p)
               (document-creation-time :before s12b)
               (s12b :before s12q)
               (s12q :overlap s12s)
               (s12b :before s1n)
               (document-creation-time :before s13a)
               (s13a :before s1n)
               (document-creation-time :before s14a)
               (s13a :before s14a)
               (s14a :overlap s14q)
               (document-creation-time :before s15b)
               (s15p :before s15b)
               (s15b :before s15v)
               (s15v :before s15b2)
               (s15b2 :overlap s15c2)
               (document-creation-time :before s16b)
               (s15b :before s16b)
               (s16h :before s16b)
               (s16b :overlap s16m)
               (document-creation-time :before s17d)
               (s16b :before s17d)
               (s17d :before s17i)
               (s17q :before s17k)
               (s17k :overlap s17z)
               (document-creation-time :before s18i)
               (s18i :overlap s18q)
               (s18i :overlap s18b)
               (document-creation-time :before s19b)
               (s19b :before s19e2)
               (s19w :overlap s19t)
               (document-creation-time :before s20a)
               (s20a :after s20m)
               (s20e :overlap s20m)
               (document-creation-time :before s21b)
               (s21b :before s21k)
               (document-creation-time :before s22d)
               (document-creation-time :before s23h)
               (document-creation-time :before s23t)
               (document-creation-time :before s24b)
               (s24b :before s24r)
               (document-creation-time :before s25a)
               (s24r :before s25a)
               (document-creation-time :before s26a)
               (s26k :contained s26b)
               (document-creation-time :before s26k)
               (document-creation-time :before s26l)
               (document-creation-time :before s27n2)
               (s27n2 :before s27o2)
               (document-creation-time :before s28b)
               (document-creation-time :before s28q)
               (s28q :overlap s28f2)
               (s28f2 :overlap s28j2)
               (document-creation-time :before s29a2)
               (s29a2 :contained s29n)
               (s29c2 :before s29n)
               (document-creation-time :before s29c2)
               (document-creation-time :before s29u2)
               (s29u2 :before s29z2))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1n)
            (author :full-affirmative s1x)
            (author :full-affirmative s1a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2h)
            (author :full-affirmative s2a)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3l)
            (author :full-affirmative s3n)
            (author :full-negative s3o)
            (author :full-affirmative s3r)
            (author :full-affirmative s3v)
            (author :full-affirmative s3y)
            (author :full-affirmative s3c2)
            (author :full-affirmative s3d2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4h)
            (author :full-affirmative s4i)
            (author :full-affirmative s4j)
            (author :full-affirmative s4o)
            (author :full-affirmative s4p)
            (author :full-affirmative s4q)
            (author :full-affirmative s4k)
            (author :full-affirmative s5b)
            (author :full-affirmative s5h)
            (author :full-affirmative s5k)
            (author :full-affirmative s5m)
            (author :full-affirmative s5n)
            (author :full-affirmative s6a)
            (author :full-affirmative s6i)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s8b)
            (author :full-affirmative s8g)
            (author :full-affirmative s8h)
            (author :full-affirmative s8i)
            (author :full-affirmative s8y)
            (author :neutral-affirmative s8a2)
            (author :neutral-affirmative s8b2)
            (author :neutral-affirmative s8l2)
            (author :neutral-affirmative s8m2)
            (author :neutral-affirmative s8t2)
            (author :full-affirmative s9a)
            (author :full-negative s9e)
            (author :full-affirmative s9j)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s10h)
            (author :full-affirmative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11g)
            (author :full-affirmative s11p)
            (author :full-affirmative s11q)
            (author :full-affirmative s11w)
            (author :full-affirmative s12b)
            (author :full-affirmative s12q)
            (author :full-affirmative s12s)
            (author :neutral-affirmative s12t)
            (author :full-affirmative s13a)
            (author :full-affirmative s13g)
            (author :full-affirmative s14a)
            (author :full-affirmative s14f)
            (author :full-affirmative s14j)
            (author :full-affirmative s14m)
            (author :full-affirmative s14n)
            (author :full-affirmative s14q)
            (author :full-affirmative s14s)
            (author :full-affirmative s15b)
            (author :full-affirmative s15p)
            (author :full-affirmative s15s)
            (author :full-affirmative s15v)
            (author :full-affirmative s15x)
            (author :full-affirmative s15b2)
            (author :full-affirmative s15c2)
            (author :full-affirmative s16b)
            (author :full-affirmative s16h)
            (author :full-affirmative s16m)
            (author :full-affirmative s16o)
            (author :full-affirmative s17d)
            (author :full-affirmative s17i)
            (author :full-affirmative s17j)
            (author :full-affirmative s17k)
            (author :full-affirmative s17l)
            (author :full-affirmative s17q)
            (author :full-affirmative s17s)
            (author :full-affirmative s17z)
            (author :full-affirmative s18b)
            (author :full-affirmative s18e)
            (author :full-affirmative s18f)
            (author :full-affirmative s18i)
            (author :full-affirmative s18q)
            (author :full-affirmative s19b)
            (author :full-affirmative s19g)
            (author :full-affirmative s19i)
            (author :full-affirmative s19j)
            (author :full-affirmative s19n)
            (author :full-affirmative s19t)
            (author :full-affirmative s19w)
            (author :full-affirmative s19d2)
            (author :full-affirmative s19c2)
            (author :full-affirmative s19e2)
            (author :full-affirmative s19g2)
            (author :full-affirmative s19h2)
            (author :full-affirmative s19m2)
            (author :full-affirmative s19p2)
            (author :full-affirmative s20a)
            (author :full-affirmative s20e)
            (author :full-affirmative s20m)
            (author :full-affirmative s20q)
            (author :full-affirmative s20u)
            (author :full-affirmative s21b)
            (author :full-affirmative s21k)
            (author :full-affirmative s21l)
            (author :full-affirmative s21t)
            (author :full-affirmative s21b2)
            (author :full-affirmative s21j2)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s22m)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s23h)
            (author :full-affirmative s23m)
            (author :full-affirmative s23r)
            (author :full-affirmative s23t)
            (author :full-affirmative s24b)
            (author :full-affirmative s24j)
            (author :full-affirmative s24q)
            (author :full-affirmative s24r)
            (author :full-affirmative s25a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26g)
            (author :full-affirmative s26l)
            (author :full-affirmative s27b)
            (author :full-affirmative s27h)
            (author :full-affirmative s27n)
            (author :full-affirmative s27r)
            (author :full-affirmative s27v)
            (author :full-affirmative s27e2)
            (author :full-affirmative s27n2)
            (author :full-affirmative s27o2)
            (author :full-affirmative s28b)
            (author :neutral-affirmative s28j)
            (author :full-affirmative s28l)
            (author :full-affirmative s28q)
            (author :full-affirmative s28b2)
            (author :full-affirmative s28c2)
            (author :full-affirmative s28f2)
            (author :neutral-affirmative s28g2)
            (author :neutral-affirmative s28h2)
            (author :full-affirmative s28j2)
            (author :neutral-affirmative s28m2)
            (author :neutral-affirmative s28n2)
            (author :full-affirmative s29b)
            (author :neutral-affirmative s29e)
            (author :neutral-affirmative s29f)
            (author :full-affirmative s29n)
            (author :full-affirmative s29s)
            (author :full-affirmative s29v)
            (author :full-affirmative s29c2)
            (author :full-affirmative s29d2)
            (author :full-affirmative s29g2)
            (author :full-affirmative s29k2)
            (author :full-affirmative s29p2)
            (author :full-affirmative s29u2)
            (author :full-affirmative s29b3))
    :coref ((s1n :same-event s2h)
            (s1m :same-event s3m)
            (s1n :same-event s3f2)
            (s1n :same-event s4k)
            (s1n :same-event s21m)
            (s1e :same-entity s2g)
            (s1d :same-event s3l)
            (s1n :same-event s13u)
            (s1n :same-event s29b3)
            (s1o :same-entity s12d)
            (s1n :subset-of s22e)
            (s17l :subset-of s1n)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / identity-91
    :ARG1 (s1b / 案
        :ARG1-of (s1c / identity-91
            :ARG2 (s1d / 遇袭-00
                :ARG1 (s1e / 车队
                    :possessor (s1f / international-organization
                        :name (s1x1 / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :ARG1-of (s1g / identity-91
                            :ARG2 (s1h / 组织 :mod (s1i / 人道主义)))))
                :place (s1j / local-region :name (s1x2 / name :op1 "加沙"))
                :aspect performance)))
    :ARG2 (s1k / 事件
        :mod (s1l / 空袭-01
            :ARG0 (s1m / armed-organization
                :name (s1x3 / name :op1 "国防军")
                :possessor-of (s1o / country :name (s1x4 / name :op1 "以色列")))
            :ARG1 s1e
            :manner (s1p / 连续)
            :instrument (s1q / 无人机)
            :frequency 3
            :unit (s1r / 次)
            :temporal (s1s / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1t / 晚))
            :temporal (s1u / 提供-01
                :ARG0 s1e
                :ARG1 (s1v / 援助-01 :mod (s1w / 人道) :ARG1 (s1x / 粮食))
                :place (s1y / city
                    :name (s1x5 / name :op1 "代尔拜莱赫")
                    :part-of (s1z / 中部
                        :part-of (s1aa / local-region :name (s1x6 / name :op1 "加沙" :op2 "地带"))))
                :aspect activity)
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / have-cause-91
    :ARG1 (s2b / 身亡-01
        :ARG0 (s2c / 工作者
            :quant 7
            :unit (s2d / 名)
            :mod (s2e / 人道)
            :mod (s2f / 全员)
            :part-of (s2g / 车队))
        :aspect performance)
    :ARG2 (s2h / 袭击-01 :mod (s2i / 这场) :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3c / international-organization
            :name (s3x1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3d / 暂停-01
            :ARG0 s3c
            :ARG1 (s3e / 行动-01
                :mod (s3f / 援助-01 :mod (s3g / 人道))
                :possessor s3c
                :place (s3h / local-region :name (s3x2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3i / 后
            :op1 (s3j / 发生-01 :ARG0 (s3k / 事件) :aspect performance))
        :aspect performance)
    :op2 (s3l / 指出-01
        :ARG0 s3c
        :ARG1 (s3m / 饶恕-01
            :polarity -
            :ARG1 (s3o / 行为
                :ARG1-of (s3p / identity-91
                    :ARG2 (s3q / and
                        :op1 (s3r / 作为-02
                            :ARG1 (s3s / 粮食)
                            :ARG2 (s3t / 武器 :mod (s3u / 战争)))
                        :op2 (s3v / 袭击-01
                            :ARG1 (s3w / 援助者 :mod (s3x / 人道))))))
            :aspect state)
        :aspect performance)
    :op3 (s3y / 表示-01
        :ARG0 (s3z / 领袖 :part-of (s3aa / 各国 :mod (s3ab / 世界)))
        :ARG1 (s3ac / 震惊-01 :aspect state)
        :aspect performance)
    :op4 (s3ad / 谴责-01
        :ARG0 s3z
        :ARG1 (s3ae / 事件 :mod (s3af / 空袭-01))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / but-91
    :ARG1 (s4b / and
        :op1 (s4c / 承认-01
            :ARG0 (s4d / country :name (s4x1 / name :op1 "以色列"))
            :ARG1 (s4f / 责任)
            :temporal (s4e / 立刻)
            :aspect performance)
        :op2 (s4g / 道歉-01 :ARG0 s4d :aspect performance))
    :ARG2 (s4h / 坚持-01
        :ARG0 s4d
        :ARG1 (s4i / identity-91
            :ARG1 (s4j / 空袭-01 :mod (s4k / 这次))
            :ARG2 (s4l / 意外
                :mod (s4m / 不幸)
                :ARG1-of (s4n / 导致-01
                    :ARG0 (s4o / 以为-01
                        :ARG0 s4d
                        :mod (s4p / 误)
                        :ARG1 (s4q / 混入-01
                            :ARG1 (s4r / 成员
                                :mod (s4s / 武装-01)
                                :ARG1-of (s4t / have-org-role-92
                                    :ARG2 (s4u / armed-organization :name (s4x2 / name :op1 "哈马斯"))))
                            :place (s4v / 车队))
                        :aspect state))))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5b / 发动-01
        :ARG0 (s5c / armed-organization :name (s5x1 / name :op1 "哈马斯"))
        :ARG1 (s5d / event :name (s5x2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5e / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5f / and
        :op1 (s5g / 予以-01
            :ARG0 (s5h / country :name (s5x3 / name :op1 "以色列"))
            :ARG1 (s5i / 反击-01 :ARG0 s5h :ARG1 s5d :aspect performance)
            :temporal (s5j / 随即)
            :aspect performance)
        :op2 (s5k / 宣战-01 :ARG0 s5h :ARG1 s5c :aspect performance))
    :op3 (s5l / 爆发-01
        :ARG1 (s5m / war :name (s5x4 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 面临-01
    :ARG0 (s6b / local-region :name (s6x1 / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6c / 大饥荒 :mod (s6d / 人为))
    :temporal (s6e / 后 :op1 (s6f / 此))
    :cause (s6g / 封锁-01
        :ARG0 (s6h / country :name (s6x2 / name :op1 "以色列"))
        :ARG1 s6b
        :mod (s6i / 等)
        :aspect performance)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / 身亡-01
    :ARG0 (s7b / 人员
        :quant 173
        :unit (s7c / 名)
        :ARG0-of (s7d / 工作-01
            :place (s7e / international-organization
                :name (s7x1 / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG0-of (s7f / 提供-01
                    :ARG1 (s7g / 援助-01 :mod (s7h / 人道主义))
                    :ARG2 (s7i / 平民 :place (s7j / local-region :name (s7x2 / name :op1 "加沙")))
                    :aspect state)
                :ARG1-of (s7k / 简称-01 :ARG2 (s7l / unrwa)))
            :aspect state))
    :temporal (s7m / 至 :op1 (s7n / date-entity :year 2024 :month 4 :day 2))
    :temporal (s7o / 中 :op1 (s7p / 行动-01))
    :mod (s7q / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 通过-01
        :ARG0 (s8c / 法官
            :ARG3-of (s8d / have-org-role-92
                :ARG2 (s8e / international-organization
                    :name (s8x1 / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8f / 参与-01
                :ARG1 (s8g / 审理-01
                    :ARG1 (s8h / 诉-00
                        :ARG0 (s8i / country :name (s8x2 / name :op1 "南非"))
                        :ARG1 (s8j / country :name (s8x3 / name :op1 "以色列"))
                        :ARG2 (s8k / 罪 :mod (s8l / 灭绝-01 :ARG1 (s8m / 种族)))
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8n / 裁决-01 :mod (s8o / 临时))
        :manner (s8p / 一致)
        :temporal (s8q / temporal-quantity
            :quant 3
            :unit (s8r / 天)
            :mod (s8s / 前 :op1 (s8t / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s8u / 要求-02
        :ARG0 s8c
        :ARG1 s8j
        :ARG2 (s8v / and
            :mod (s8ae / 必须)
            :op1 (s8w / 保证-01
                :ARG0 s8j
                :ARG1 (s8x / 进入-01
                    :ARG1 (s8y / 物资 :mod (s8z / 救援-01))
                    :ARG2 (s8aa / local-region :name (s8x4 / name :op1 "加沙"))
                    :manner (s8ab / 受-01
                        :polarity -
                        :ARG1 (s8ac / 阻碍 :quant (s8ad / 任何))
                        :aspect state)
                    :mod (s8ag / 能够)
                    :aspect performance)
                :aspect performance)
            :op2 (s8af / 保证-01
                :ARG0 s8j
                :ARG1 (s8ah / 供应-01
                    :ARG1 (s8ai / 水电
                        :mod (s8aj / 所需 :mod (s8ak / 基本) :topic (s8al / 生活)))
                    :place (s8am / local-region :name (s8x5 / name :op1 "加沙" :op2 "地带"))
                    :aspect performance)
                :aspect performance)
            :op3 (s8an / 展开-01
                :ARG0 s8j
                :ARG1 (s8ao / 救援-01 :mod (s8ap / 人道主义))
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / 写道-01
    :ARG0 (s9b / 裁决-01 :mod (s9c / 临时))
    :ARG1 (s9d / and-but
        :op1 (s9e / 面临-01
            :polarity -
            :ARG0 (s9f / local-region :name (s9x1 / name :op1 "加沙"))
            :ARG1 (s9g / 危机 :mod (s9h / 大饥荒))
            :aspect state)
        :op2 (s9i / 发生-01
            :ARG0 (s9j / 大饥荒)
            :ARG1 s9f
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 报告-01
    :ARG0 (s10b / 观察员
        :mod (s10c / international-organization :name (s10x1 / name :op1 "联合国")))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10e / 人
            :quant 31
            :place (s10f / local-region :name (s10x2 / name :op1 "加沙"))
            :ARG2-of (s10g / include-91
                :ARG1 (s10h / 人
                    :quant 27
                    :ARG1-of (s10i / have-role-91 :ARG3 (s10j / 儿童)))))
        :ARG0 (s10k / or
            :op1 (s10l / 营养不良-01)
            :op2 (s10m / 脱水-01))
        :mod (s10n / 已经)
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / identity-91
        :ARG1 (s11c / international-organization
            :name (s11x1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11d / 组织
            :mod (s11e / 人道主义)
            :ARG1-of (s11f / 创办-01
                :ARG0 (s11g / person
                    :name (s11x2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11h / have-role-91
                        :ARG3 (s11i / and
                            :op1 (s11j / 厨师)
                            :op2 (s11k / 老板 :possessor (s11l / 餐馆))
                            :mod (s11m / 著名))))
                :aspect performance))
        :aspect state)
    :op2 (s11o / 致力于-01
        :ARG0 s11c
        :ARG1 (s11p / 提供-01
            :ARG0 s11c
            :ARG1 (s11q / 援助-01 :mod (s11r / 食品))
            :ARG2 (s11s / and
                :op1 (s11t / 灾民)
                :op2 (s11u / 难民)
                :ARG1-of (s11v / 影响-01
                    :ARG0 (s11w / or
                        :op1 (s11x / 灾害 :mod (s11y / 自然))
                        :op2 (s11z / 冲突 :mod (s11aa / 武装)))
                    :aspect state))
            :place (s11ab / 各地 :mod (s11ac / 世界))
            :aspect habitual)
        :aspect endeavor))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 开火-01
        :ARG0 (s12c / 狙击手
            :part-of (s12d / armed-organization
                :name (s12x1 / name :op1 "国防军")
                :possessor-of (s12e / country :name (s12x2 / name :op1 "以色列"))))
        :ARG1 (s12f / 汽车
            :possessor (s12g / international-organization
                :name (s12x3 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12h / temporal-quantity
            :quant (s12i / 两)
            :unit (s12j / 天)
            :mod (s12k / 前 :op1 (s12l / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s12m / and
        :op1 (s12n / 投诉-01
            :ARG0 s12g
            :ARG1 s12e
            :temporal (s12o / 立刻)
            :aspect performance)
        :op2 (s12p / 要求-02
            :ARG0 s12g
            :ARG1 s12e
            :ARG2 (s12q / 保障-01
                :ARG1 (s12r / 安全
                    :possessor (s12s / 人员
                        :ARG0-of (s12t / 工作-01 :mod (s12u / 人道))))
                :aspect state)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / 卸下-01
    :ARG0 (s13b / international-organization
        :name (s13x1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13c / 粮食
        :quant (s13d / 约 :op1 100)
        :unit (s13e / 公吨)
        :ARG0-of (s13f / 用于-01
            :ARG1 (s13g / 救援-01 :mod (s13h / 主义 :topic (s13i / 人道)))))
    :source (s13j / 货船
        :place (s13k / 港口
            :part-of (s13l / 北部
                :part-of (s13m / local-region
                    :name (s13x2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13n / temporal-quantity
        :quant (s13o / 一)
        :unit (s13p / 小时)
        :mod (s13q / 前 :op1 (s13r / 发生-01 :ARG0 (s13s / 空袭-01) :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 前往-01
    :ARG0 (s14b / 货车
        :quant 1
        :unit (s14c / 辆)
        :possessor (s14d / 组织 :mod (s14e / 该))
        :ARG0-of (s14f / 运送-01
            :ARG1 (s14g / 物资 :mod (s14h / 救援-01))
            :aspect performance)
        :ARG1-of (s14i / 护送-01
            :ARG0 (s14j / 车队
                :quant 1
                :unit (s14k / 个)
                :ARG0-of (s14l / 组成-01
                    :ARG1 (s14m / 汽车 :quant 3 :unit (s14n / 辆))))
            :aspect performance))
    :ARG1 (s14o / 仓库
        :ARG0-of (s14p / 位于-01
            :ARG1 (s14q / city :name (s14x1 / name :op1 "代尔拜莱赫")))
        :ARG0-of (s14r / 用以-01
            :ARG1 (s14s / 存放-01
                :ARG1 (s14t / 粮食 :mod (s14u / 救援-01)))))
    :temporal (s14v / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / 命中-01
        :ARG0 (s15c / 导弹
            :mod (s15d / 小型)
            :mod (s15e / 制导 :mod (s15f / 精确))
            :possessor (s15g / 无人机
                :possessor (s15h / 军队
                    :possessor-of (s15i / country :name (s15x1 / name :op1 "以色列")))))
        :ARG1 (s15j / 汽车 :ord (s15k / ordinal-entity :value 1 :unit (s15l / 辆)))
        :mod (s15m / 首先)
        :temporal (s15n / 后
            :op1 (s15o / and
                :op1 (s15p / 卸下-01 :ARG0 (s15q / 车队) :ARG1 (s15r / 粮食) :aspect performance)
                :op2 (s15s / 离开-01 :ARG0 s15q :ARG1 (s15t / 仓库) :aspect performance)))
        :aspect performance)
    :op2 (s15u / and
        :op1 (s15v / 移动-01
            :ARG0 (s15w / 人员 :ARG0-of (s15x / 存活-01 :aspect performance))
            :goal (s15y / 车 :ord (s15z / ordinal-entity :value 2 :unit (s15aa / 辆)))
            :aspect performance)
        :op2 (s15ab / 逃跑-01 :ARG0 s15w :aspect performance)
        :op3 (s15ac / 呼救-01
            :ARG0 s15w
            :instrument (s15ad / 无线电)
            :ARG2 (s15ae / 上级)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 命中-01
        :ARG0 (s16f / 导弹)
        :ARG1 (s16c / 车 :ord (s16d / ordinal-entity :value 2 :unit (s16e / 辆)))
        :mod (s16g / 也)
        :temporal (s16h / 后
            :op1 (s16i / 行驶-01
                :ARG0 s16c
                :duration (s16j / temporal-quantity :quant (s16k / 数十) :unit (s16l / 秒钟))
                :aspect performance))
        :aspect performance)
    :op2 (s16m / 离-02
        :ARG0 s16c
        :ARG1 (s16n / 位置
            :place-of (s16o / 击毁-01
                :ARG1 (s16p / 汽车 :ord (s16q / ordinal-entity :value 1 :unit (s16r / 辆)))
                :aspect performance))
        :ARG2 (s16s / distance-quantity :quant (s16t / 约 :op1 900) :unit (s16u / 米))
        :mod (s16v / 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17b / 移动-01
        :ARG0 (s17c / 幸存者)
        :goal (s17d / 汽车 :ord (s17e / ordinal-entity :value 3 :unit (s17f / 辆)))
        :purpose (s17g / 继续-01
            :ARG1 (s17h / 逃命-01 :ARG0 s17c :aspect activity)
            :aspect activity)
        :aspect performance)
    :ARG2 (s17i / and
        :op1 (s17j / 遭到-01
            :ARG1 (s17k / 袭击-01
                :ARG0 (s17l / 无人机)
                :ARG1 s17c
                :ord (s17m / ordinal-entity :value 3 :unit (s17n / 次))
                :aspect performance)
            :temporal (s17o / 后
                :op1 (s17p / 驶离-01
                    :ARG0 s17c
                    :ARG1 (s17q / 地点
                        :place-of (s17r / 袭击-01
                            :ARG1 (s17s / 车 :ord (s17t / ordinal-entity :value 2 :unit (s17u / 辆)))
                            :aspect performance))
                    :extent (s17v / distance-quantity :quant (s17w / 约 :op1 1.6) :unit (s17x / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17y / 身亡-01
            :ARG0 (s17z / 工作者
                :quant 7
                :unit (s17aa / 名)
                :mod (s17ab / 人道)
                :mod (s17ac / 全员)
                :part-of (s17ad / 车队))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 长达-01
        :ARG0 (s18c / 距离
            :mod (s18d / 整个)
            :mod (s18e / 逃离-01 :ARG1 (s18f / 追杀-01)))
        :ARG1 (s18g / distance-quantity :quant 2.43 :unit (s18h / 公里))
        :aspect state)
    :op2 (s18i / 命中-01
        :ARG1 (s18j / 车 :mod (s18k / 每) :quant 1 :unit (s18l / 辆))
        :manner (s18m / 精确)
        :mod (s18n / 几乎)
        :mod (s18o / 都)
        :temporal (s18p / 中 :op1 (s18q / 过程))
        :aspect performance)
    :op3 (s18r / 命中-01
        :ARG1 (s18s / 车
            :ord (s18t / ordinal-entity :value 2 :unit (s18u / 辆))
            :ARG1-of (s18v / include-91 :ARG2 s18j))
        :mod (s18w / 更)
        :manner (s18x / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :ARG1-of (s19b / have-source-91
        :ARG2 (s19c / 说法
            :possessor (s19d / 军队
                :possessor-of (s19e / country :name (s19x1 / name :op1 "以色列")))))
    :op1 (s19f / 得到-01
        :ARG0 s19d
        :ARG1 (s19g / 情报
            :ARG1-of (s19h / 称-01
                :ARG1 (s19i / 发现-01
                    :ARG1 (s19j / 混-01
                        :ARG1 (s19k / 人员
                            :quant 1
                            :unit (s19l / 名)
                            :mod (s19m / 武装-01)
                            :ARG0-of (s19n / 持有-01 :ARG1 (s19o / 枪械)))
                        :place (s19p / 货车 :mod (s19q / 该))
                        :aspect state)
                    :temporal (s19r / 当时)
                    :aspect performance)))
        :aspect performance)
    :op2 (s19s / but-91
        :ARG1 (s19t / contrast-91
            :ARG1 (s19u / 停留-01
                :ARG0 (s19v / and :op1 s19k :op2 s19p)
                :place (s19w / 仓库)
                :aspect state)
            :ARG2 (s19x / 离开-01
                :ARG0 (s19y / 车队
                    :possessor (s19z / international-organization
                        :name (s19x2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19w
                :path (s19aa / 路线
                    :ARG1-of (s19ab / 批准-01
                        :ARG0 s19d
                        :temporal (s19ac / 事先)
                        :aspect performance))
                :aspect performance))
        :ARG2 (s19ad / 下达-01
            :ARG0 (s19ae / 部门
                :ARG0-of (s19af / 负责-01
                    :ARG1 (s19ag / 确保-01
                        :ARG1 (s19ah / 安全
                            :possessor (s19ai / 路线 :mod (s19aj / 行驶) :possessor s19y))
                        :aspect state)
                    :aspect state))
            :ARG1 (s19ak / 命令 :mod (s19al / 攻击-01))
            :ARG2 (s19am / 操作员 :mod (s19an / 无人机))
            :purpose (s19ao / 确保-01
                :ARG1 (s19ap / 安全 :possessor (s19aq / 路线 :mod (s19ar / 交通)))
                :aspect state)
            :mod (s19as / 还是)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20a / 指出-01
    :ARG0 (s20b / international-organization
        :name (s20x1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20c / but-91
        :ARG1 (s20d / 印有-01
            :ARG1 (s20e / 汽车 :possessor (s20f / 车队))
            :ARG2 (s20g / 标志 :possessor (s20h / 团体 :mod (s20i / 该)))
            :place (s20j / and :op1 (s20k / 车顶) :op2 (s20l / 侧面))
            :manner (s20m / 清楚)
            :aspect state)
        :ARG2 (s20n / 发动-01
            :ARG0 (s20o / 军队
                :possessor-of (s20p / country :name (s20x2 / name :op1 "以色列")))
            :ARG1 (s20q / 袭击-01 :ARG1 s20f :aspect performance)
            :place (s20r / 地带
                :mod (s20s / 冲突 :mod (s20t / 去))
                :ARG1-of (s20u / 控制-01 :ARG0 s20o :aspect state)
                :ARG1-of (s20v / identity-91 :ARG2 (s20w / deconflicted-zone)))
            :mod (s20x / 还是)
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 分析-01
        :ARG0 (s21c / organization
            :name (s21x1 / name :op1 "啤令猫")
            :ARG1-of (s21d / identity-91
                :ARG2 (s21e / 组织
                    :mod (s21f / and :op1 (s21g / 调查-01) :op2 (s21h / 报导-01)))))
        :ARG1 (s21i / 影像)
        :aspect performance)
    :op2 (s21j / 报导-01
        :ARG0 s21c
        :ARG1 (s21k / 具有-01
            :ARG0 (s21l / 空袭-01 :mod (s21m / 这次))
            :ARG1 (s21n / 特征
                :possessor (s21o / 空袭-01
                    :mod (s21p / 精准)
                    :possessor (s21q / country :name (s21x2 / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (s21r / and
        :op1 (s21s / identity-91
            :ARG1 (s21t / 坐标
                :mod (s21u / 全球)
                :mod (s21v / 定位)
                :possessor (s21w / 空袭-01 :ord (s21y / ordinal-entity :value 1 :unit (s21z / 次))))
            :ARG2 (s21aa / geographical-coordinate-entity :lat 31.4118 :long 34.3231)
            :aspect state)
        :op2 (s21ab / identity-91
            :ARG1 (s21ac / implicit-argument :ord (s21ad / ordinal-entity :value 2 :unit (s21ae / 次)))
            :ARG2 (s21af / geographical-coordinate-entity :lat 31.4168 :long 34.3290)
            :aspect state)
        :op3 (s21ag / identity-91
            :ARG1 (s21ah / implicit-argument :ord (s21ai / ordinal-entity :value 3 :unit (s21aj / 次)))
            :ARG2 (s21ak / geographical-coordinate-entity :lat 31.4005 :long 34.3115)
            :aspect state)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-00
        :ARG0 (s22c / 位置
            :place-of (s22d / 发生-01
                :ARG0 (s22e / 空袭-01 :ord (s22f / ordinal-entity :value 2 :unit (s22g / 次)))
                :aspect performance))
        :ARG1 (s22h / implicit-argument :ord (s22i / ordinal-entity :value 1 :unit (s22j / 次)))
        :ARG2 (s22k / distance-quantity :quant 800 :unit (s22l / 米))
        :aspect state)
    :op2 (s22m / 隔-00
        :ARG0 (s22n / 空袭-01 :ord (s22o / ordinal-entity :value 3 :unit (s22p / 次)))
        :ARG1 (s22q / 位置
            :possessor (s22r / implicit-argument :ord (s22s / ordinal-entity :value 2 :unit (s22t / 次))))
        :ARG2 (s22u / distance-quantity :quant 1.6 :unit (s22v / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / contrast-91
    :ARG1 (s23b / 获-01
        :ARG1 (s23c / 指定-01
            :ARG0 (s23d / country :name (s23x1 / name :op1 "以色列"))
            :ARG1 (s23e / 道路
                :place (s23f / 地点
                    :place-of (s23g / 遇袭-00
                        :mod (s23h / 头)
                        :frequency 2
                        :unit (s23i / 次)
                        :aspect performance)))
            :ARG2 (s23j / 道路
                :ARG1-of (s23k / 可用-01 :ARG2 (s23l / 援助-01 :mod (s23m / 人道主义)))
                :ARG1-of (s23n / identity-91 :ARG2 (s23o / accessible-road-for-humanitarian-aid)))
            :aspect performance)
        :ARG1-of (s23p / have-source-91
            :ARG2 (s23q / international-organization
                :name (s23x2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23r / identity-91 :ARG2 (s23s / ocha))))
        :aspect performance)
    :ARG2 (s23t / have-place-91
        :ARG1 (s23u / 地点
            :place-of (s23v / 遇袭-00
                :ord (s23w / ordinal-entity :value 3 :unit (s23x / 次))
                :aspect performance))
        :ARG2 (s23y / 旁边 :part-of (s23z / 公路 :mod (s23aa / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 移送-01
        :ARG0 (s24c / organization
            :name (s24x1 / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24d / 工作者
            :quant 7
            :unit (s24e / 名)
            :mod (s24f / 人道)
            :part-of (s24g / international-organization
                :name (s24x2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24h / 穿着-00
                :ARG1 (s24i / 装备 :mod (s24j / 保护))
                :aspect state))
        :goal (s24k / facility
            :name (s24x3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :part-of (s24l / city
                :name (s24x4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24m / 抢救-01)
        :aspect performance)
    :ARG2 (s24n / 不治身亡-01
        :ARG0 s24d
        :mod (s24o / 全员)
        :mod (s24p / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25c / 医院
        :part-of (s25d / 南部
            :part-of (s25e / local-region :name (s25x1 / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / contrast-91
    :ARG1 (s26b / 运回-01
        :ARG1 (s26c / 遗体
            :possessor (s26d / 人员
                :quant 6
                :unit (s26e / 名)
                :mod (s26f / 外籍)
                :ARG0-of (s26g / 工作-01)))
        :path (s26h / country :name (s26x1 / name :op1 "埃及"))
        :goal (s26i / 原居国)
        :temporal (s26j / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26k / 葬-00
        :ARG1 (s26l / 雇员
            :mod (s26m / nationality :name (s26x2 / name :op1 "巴勒斯坦")))
        :place (s26n / local-region :name (s26x3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / identity-91
        :ARG1 (s27c / 人
            :quant 1
            :ARG1-of (s27d / include-91 :ARG2 (s27e / 遇难者)))
        :ARG2 (s27f / 人
            :mod (s27g / nationality :name (s27x1 / name :op1 "巴勒斯坦"))
            :ARG0-of (s27h / 原居-01
                :place (s27i / city
                    :name (s27x2 / name :op1 "拉法" :op2 "市")
                    :part-of (s27j / 南部
                        :part-of (s27k / local-region :name (s27x3 / name :op1 "加沙"))))
                :aspect state))
        :aspect state)
    :op2 (s27l / 来自-01
        :ARG0 (s27m / 人 :quant 1 :ARG1-of (s27n / include-91 :ARG2 s27e))
        :ARG1 (s27o / country :name (s27x4 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27p / 来自-01
        :ARG0 (s27q / 人 :quant 1 :ARG1-of (s27r / include-91 :ARG2 s27e))
        :ARG1 (s27s / country :name (s27x5 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27t / have-91
        :ARG1 (s27u / 人 :quant 1 :ARG1-of (s27v / include-91 :ARG2 s27e))
        :ARG2 (s27w / 国籍
            :mod (s27x / 双重)
            :mod (s27y / and
                :op1 (s27z / nationality :name (s27x6 / name :op1 "美国"))
                :op2 (s27aa / nationality :name (s27x7 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27ab / 来自-01
        :ARG0 (s27ac / 人
            :quant 3
            :mod (s27ad / 另外)
            :ARG1-of (s27ae / include-91 :ARG2 s27e))
        :ARG1 (s27af / country :name (s27x8 / name :op1 "英国"))
        :aspect state)
    :op6 (s27ag / 服役-01
        :ARG0 (s27ah / 道工作者
            :quant 2
            :unit (s27ai / 名)
            :mod (s27aj / nationality :name (s27x9 / name :op1 "英国"))
            :ARG1-of (s27ak / include-91 :ARG2 s27ac)
            :ARG0-of (s27al / 遇难-01 :aspect performance))
        :place (s27am / military
            :name (s27x10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / contrast-91
    :ARG1 (s28b / 要求-01
        :ARG0 (s28c / 家属
            :possessor (s28d / 工作者
                :mod (s28e / 人道)
                :mod (s28f / nationality :name (s28x1 / name :op1 "澳大利亚"))))
        :ARG1 (s28g / 调查-01
            :ARG1 (s28h / truth-value
                :polarity-of (s28i / 涉及-01
                    :ARG0 (s28j / 事件)
                    :ARG1 (s28k / 罪行 :mod (s28l / 战争))
                    :aspect performance))
            :aspect performance)
        :aspect performance)
    :ARG2 (s28m / and
        :op1 (s28n / 拒绝-01
            :ARG0 (s28o / 家属
                :possessor (s28p / 工作者
                    :mod (s28q / 人道)
                    :mod (s28r / and
                        :op1 (s28s / nationality :name (s28x2 / name :op1 "美国"))
                        :op2 (s28t / nationality :name (s28x3 / name :op1 "加拿大")))))
            :ARG1 (s28u / 接受-01
                :ARG0 s28o
                :ARG1 (s28v / 道歉-01
                    :ARG0 (s28w / country :name (s28x4 / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28y / 要求-01
            :ARG0 s28o
            :ARG1 (s28z / 调查-01
                :mod (s28aa / 独立)
                :aspect performance)
            :aspect performance)
        :op3 (s28ab / 要求-02
            :ARG0 s28o
            :ARG1 (s28ac / country :name (s28x5 / name :op1 "美国"))
            :ARG2 (s28ad / 停止-01
                :ARG0 s28ac
                :ARG1 (s28ae / 提供-01
                    :ARG0 s28ac
                    :ARG1 (s28af / 武器)
                    :ARG2 s28w
                    :aspect activity)
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / but-91
    :ARG1 (s29b / 计划-01
        :ARG0 (s29c / international-organization
            :name (s29x1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29d / 协调-01
            :ARG0 s29c
            :ARG1 (s29e / 供应-01
                :ARG0 s29c
                :ARG1 (s29f / 粮食 :quant 340 :unit (s29g / 公吨))
                :ARG2 (s29h / 平民
                    :place (s29i / local-region :name (s29x2 / name :op1 "加沙")))
                :aspect performance)
            :aspect performance)
        :mod (s29j / 原本)
        :aspect state)
    :ARG2 (s29k / and
        :op1 (s29l / 折返回-01
            :ARG0 (s29m / 船队
                :mod (s29n / 货船)
                :ord (s29o / ordinal-entity :value 2 :unit (s29p / 队))
                :ARG0-of (s29q / 前往-01
                    :ARG1 s29i
                    :purpose (s29r / 运送-01
                        :ARG1 (s29s / 粮食 :mod (s29t / 救援-01))
                        :aspect performance)
                    :aspect performance))
            :goal (s29u / country :name (s29x3 / name :op1 "塞浦路斯"))
            :temporal (s29v / date-entity :month 4 :day 3)
            :temporal (s29w / 后
                :op1 (s29x / 宣布-01
                    :ARG0 s29c
                    :ARG1 (s29y / 暂停-01
                        :ARG1 (s29z / 行动-01
                            :mod (s29aa / 人道主义)
                            :place (s29ab / local-region :name (s29x4 / name :op1 "加沙")))
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29ac / identity-91
            :ARG1 (s29ad / 粮食
                :quant (s29ae / 约 :op1 240)
                :unit (s29af / 公吨)
                :ARG1-of (s29ag / 运载-01
                    :ARG0 (s29ah / 船队 :mod (s29ai / 该))
                    :aspect performance))
            :ARG2 (s29aj / 批
                :ord (s29ak / ordinal-entity :value 2)
                :part-of (s29al / 粮 :mod (s29am / 援助-01)))
            :aspect state)
        :op3 (s29an / identity-91
            :ARG1 (s29ao / 批次
                :ord (s29ap / ordinal-entity :value 1)
                :quant 100
                :unit (s29aq / 公吨))
            :ARG2 (s29ar / 批
                :mod (s29as / 那)
                :quant 1
                :ARG1-of (s29at / 卸下-01
                    :path (s29au / 港口
                        :part-of (s29av / 北部
                            :part-of (s29aw / local-region :name (s29x5 / name :op1 "加沙"))))
                    :temporal (s29ax / 前
                        :op1 (s29ay / 事件
                            :mod (s29az / 空袭-01 :mod (s29ba / 本次))))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1s)
               (s1s :contained s1l)
               (s1l :overlap s1u)
               (document-creation-time :before s1d)
               (document-creation-time :before s2b)
               (s1l :overlap s2h)
               (s2h :overlap s2b)
               (document-creation-time :before s3b)
               (document-creation-time :before s3j)
               (s3j :after s3b)
               (s3b :overlap s3d)
               (s3b :overlap s3l)
               (s3b :overlap s3y)
               (s3b :overlap s3ad)
               (document-creation-time :before s4c)
               (s4c :overlap s4g)
               (s4c :overlap s4h)
               (document-creation-time :before s4o)
               (document-creation-time :before s5e)
               (s5e :contained s5b)
               (s5b :after s5g)
               (s5g :overlap s5i)
               (s5g :overlap s5k)
               (s5k :after s5l)
               (document-creation-time :before s5b)
               (s5l :after s6g)
               (present-reference :overlap s6a)
               (s6g :overlap s6a)
               (document-creation-time :before s7n)
               (s7n :contained s7a)
               (s7a :overlap s7d)
               (s7d :overlap s7f)
               (document-creation-time :before s7a)
               (document-creation-time :before s8b)
               (s8t :after s8b)
               (s8b :overlap s8f)
               (s8b :before s8u)
               (s8u :after s8w)
               (s8u :after s8af)
               (s8u :after s8am)
               (document-creation-time :before s9a)
               (s9a :overlap s9e)
               (s9a :overlap s9i)
               (document-creation-time :before s10a)
               (s10a :overlap s10d)
               (present-reference :overlap s11b)
               (present-reference :overlap s11o)
               (s11o :overlap s11p)
               (document-creation-time :before s11f)
               (document-creation-time :before s12b)
               (s12l :after s12b)
               (s12b :after s12n)
               (s12n :overlap s12p)
               (document-creation-time :before s13a)
               (s13r :after s13a)
               (document-creation-time :before s14a)
               (s13a :after s14a)
               (s14a :overlap s14i)
               (document-creation-time :before s15b)
               (s15n :after s15b)
               (s15p :after s15b)
               (s15p :overlap s15s)
               (s15b :after s15v)
               (s15v :after s15ab)
               (s15v :overlap s15ac)
               (document-creation-time :before s16b)
               (s15b :after s16b)
               (s16i :after s16b)
               (s16b :overlap s16m)
               (document-creation-time :before s17b)
               (s16b :after s17b)
               (s17b :overlap s17h)
               (s17p :after s17j)
               (s17j :overlap s17y)
               (document-creation-time :before s18b)
               (s18b :overlap s18i)
               (s18i :overlap s18r)
               (document-creation-time :before s19f)
               (s19f :overlap s19j)
               (s19u :overlap s19x)
               (s19x :before s19ad)
               (document-creation-time :before s20a)
               (s20a :after s20n)
               (s20d :overlap s20n)
               (document-creation-time :before s21b)
               (s21b :before s21j)
               (document-creation-time :before s22d)
               (s22d :overlap s22b)
               (document-creation-time :before s23b)
               (s23b :overlap s23t)
               (document-creation-time :before s24b)
               (s24b :before s24n)
               (document-creation-time :before s25a)
               (s24n :before s25a)
               (document-creation-time :before s26j)
               (s26j :contained s26b)
               (s26b :overlap s26k)
               (document-creation-time :before s27al)
               (present-reference :overlap s27b)
               (present-reference :overlap s27l)
               (present-reference :overlap s27p)
               (present-reference :overlap s27t)
               (present-reference :overlap s27ab)
               (document-creation-time :before s27ag)
               (document-creation-time :before s28b)
               (s28b :overlap s28n)
               (s28n :overlap s28y)
               (s28y :overlap s28ab)
               (document-creation-time :before s29v)
               (s29v :contained s29l)
               (s29w :after s29l)
               (s29x :after s29l)
               (s29x :overlap s29y)
               (document-creation-time :before s29b)
               (s29b :before s29x)
               (s29l :overlap s29q)
               (s29q :before s29r)
               (document-creation-time :before s29at)
               (s29at :before s29l))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1d)
            (author :full-affirmative s1l)
            (author :full-affirmative s1u)
            (author :full-affirmative s2b)
            (author :full-affirmative s2h)
            (author :full-affirmative s3b)
            (author :full-affirmative s3d)
            (author :full-affirmative s3j)
            (author :full-affirmative s3l)
            (author :full-negative s3m)
            (author :full-affirmative s3y)
            (author :full-affirmative s3ac)
            (author :full-affirmative s3ad)
            (author :full-affirmative s4c)
            (author :full-affirmative s4g)
            (author :full-affirmative s4h)
            (author :full-affirmative s4o)
            (author :full-affirmative s5b)
            (author :full-affirmative s5g)
            (author :full-affirmative s5i)
            (author :full-affirmative s5k)
            (author :full-affirmative s5l)
            (author :full-affirmative s6a)
            (author :full-affirmative s6g)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s7f)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s8t)
            (author :full-affirmative s8u)
            (author :neutral-affirmative s8w)
            (author :neutral-affirmative s8x)
            (author :full-negative s8ab)
            (author :neutral-affirmative s8af)
            (author :neutral-affirmative s8ah)
            (author :neutral-affirmative s8am)
            (author :full-affirmative s9a)
            (author :full-negative s9e)
            (author :full-affirmative s9i)
            (author :full-affirmative s10a)
            (author :full-affirmative s10d)
            (author :full-affirmative s11b)
            (author :full-affirmative s11f)
            (author :full-affirmative s11o)
            (author :full-affirmative s11p)
            (author :full-affirmative s12b)
            (author :full-affirmative s12l)
            (author :full-affirmative s12n)
            (author :full-affirmative s12p)
            (author :neutral-affirmative s12q)
            (author :full-affirmative s13a)
            (author :full-affirmative s13r)
            (author :full-affirmative s14a)
            (author :full-affirmative s14f)
            (author :full-affirmative s14i)
            (author :full-affirmative s15b)
            (author :full-affirmative s15p)
            (author :full-affirmative s15s)
            (author :full-affirmative s15v)
            (author :full-affirmative s15ab)
            (author :full-affirmative s15ac)
            (author :full-affirmative s16b)
            (author :full-affirmative s16i)
            (author :full-affirmative s16m)
            (author :full-affirmative s16o)
            (author :full-affirmative s17b)
            (author :full-affirmative s17h)
            (author :full-affirmative s17j)
            (author :full-affirmative s17k)
            (author :full-affirmative s17p)
            (author :full-affirmative s17r)
            (author :full-affirmative s17y)
            (author :full-affirmative s18b)
            (author :full-affirmative s18i)
            (author :full-affirmative s18r)
            (author :full-affirmative s19f)
            (author :full-affirmative s19j)
            (author :full-affirmative s19u)
            (author :full-affirmative s19x)
            (author :full-affirmative s19ab)
            (author :full-affirmative s19ad)
            (author :full-affirmative s20a)
            (author :full-affirmative s20d)
            (author :full-affirmative s20n)
            (author :full-affirmative s20q)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s21k)
            (author :full-affirmative s21s)
            (author :full-affirmative s21ab)
            (author :full-affirmative s21ag)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s22m)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s23g)
            (author :full-affirmative s23t)
            (author :full-affirmative s23v)
            (author :full-affirmative s24b)
            (author :full-affirmative s24h)
            (author :full-affirmative s24n)
            (author :full-affirmative s25a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26k)
            (author :full-affirmative s27b)
            (author :full-affirmative s27h)
            (author :full-affirmative s27l)
            (author :full-affirmative s27p)
            (author :full-affirmative s27t)
            (author :full-affirmative s27ab)
            (author :full-affirmative s27ag)
            (author :full-affirmative s27al)
            (author :full-affirmative s28b)
            (author :neutral-affirmative s28g)
            (author :neutral-affirmative s28i)
            (author :full-affirmative s28n)
            (author :full-negative s28u)
            (author :full-affirmative s28v)
            (author :full-affirmative s28y)
            (author :neutral-affirmative s28z)
            (author :full-affirmative s28ab)
            (author :neutral-affirmative s28ad)
            (author :neutral-affirmative s28ae)
            (author :full-affirmative s29b)
            (author :neutral-affirmative s29d)
            (author :neutral-affirmative s29e)
            (author :full-affirmative s29l)
            (author :full-affirmative s29q)
            (author :full-affirmative s29r)
            (author :full-affirmative s29x)
            (author :full-affirmative s29y)
            (author :full-affirmative s29ac)
            (author :full-affirmative s29ag)
            (author :full-affirmative s29an)
            (author :full-affirmative s29at))
    :coref ((s1l :same-event s2h)
            (s1l :same-event s3af)
            (s1l :same-event s4j)
            (s1l :same-event s13s)
            (s1l :same-event s21l)
            (s1l :same-event s29az)
            (s1f :same-entity s3c)
            (s3c :same-entity s11c)
            (s11c :same-entity s14d)
            (s1d :same-event s3k)
            (s2b :same-event s17y)
            (s17y :same-event s24n)
            (s22e :subset-of s1l)
            (s22n :subset-of s1l)
            (s17k :subset-of s1l)))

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
  the gold has, you do not: 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 空袭-01 :instrument 无人机; 空袭-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :year 2024; temporal-quantity :month 4 ... (7 more)
  you have, the gold does not: 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; 空袭-01 :mod 无人机; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 提供-01 :ARG0 车队; 中部 :part city; local-region :part 中部
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队
  you have, the gold does not: 工作者 :unit 名; 名; 工作者 :mod 全员; 全员; 车队 :part 工作者; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 作为-02 :aspect state; 袭击-01 :aspect performance; and :op3 and; and; and :op1 表示-01; 国 :possessor 领袖; 国 ... (8 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 援助-01 :mod 人道; 宣布-01 :temporal 后; 行为 :mod and; 作为-02 :ARG1 粮食; 作为-02 :ARG2 武器; 作为-02 :aspect habitual; 袭击-01 :aspect habitual; and :op3 表示-01; 各国 :part 领袖; 各国; 各国 :mod 世界; 表示-01 :ARG1 震惊-01; 震惊-01 ... (5 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 混入-01 :ARG0 成员; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队; 以为-01 :manner 误
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 混入-01 :ARG1 成员; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 混入-01 :place 车队; 以为-01 :mod 误
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; consecutive :op2 and; and :op1 予以-01; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01
  you have, the gold does not: and :op1 发动-01; and :op2 予以-01; 反击-01 :ARG0 country; 反击-01 :ARG1 event; 予以-01 :temporal 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG1 armed-organization; and :op4 爆发-01
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: 面临-01 :cause 封锁-01; 封锁-01 :aspect activity; 面临-01 :mod 正; 正
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 简称-01 :aspect state; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 工作-01 :aspect state; 身亡-01 :place 行动-01
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 灭绝-01 :aspect performance; 犯下-01 :aspect performance; 审理-01 :aspect performance; 通过-01 :mod 一致; 进入-01 :ARG0 物资; 救援-01 :aspect performance; 进入-01 :ARG1 local-region; 阻碍-01 :ARG1 进入-01; 阻碍-01 :mod 任何; 阻碍-01 :polarity -; 阻碍-01 :aspect performance; 保证-01 :aspect state; 需-01 :ARG1 水电; 需-01 ... (9 more)
  you have, the gold does not: 审理-01 :aspect activity; 裁决-01 :mod 临时; 临时; 通过-01 :manner 一致; 通过-01 :temporal temporal-quantity; 保证-01 :ARG0 country; 进入-01 :ARG1 物资; 进入-01 :ARG2 local-region; 进入-01 :manner 受-01; 受-01; 受-01 :polarity -; 受-01 :ARG1 阻碍-01; 阻碍-01 :quant 任何; 进入-01 :mod 能够 ... (19 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; 发生-01 :aspect activity; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决-01; 危机 :topic 大饥荒; 面临-01 :aspect state; 发生-01 :aspect state; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or; or :op1 营养不良-01; or :op2 脱水-01; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童; identity-91 :aspect state
  you have, the gold does not: 死亡-01 :ARG0 and; and; and :op1 营养不良-01; 营养不良-01 :aspect state; and :op2 脱水-01; 脱水-01 :aspect state; 人 :mod 儿童; 死亡-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and; and :op1 灾害; and :op2 冲突; 影响-01 :place 各地; 各地 :part 世界; 影响-01 :aspect state; 提供-01 :aspect performance; 致力于-01 :aspect state
  you have, the gold does not: 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突; 影响-01 :aspect performance; and :place 各地; 各地 :mod 世界; 提供-01 :aspect habitual; 致力于-01 :aspect endeavor
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; international-organization :possessor 汽车; 事发-01 :aspect performance; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01; 要求-01 :ARG0 international-organization; 要求-01 :ARG1 country ... (5 more)
  you have, the gold does not: armed-organization :part 狙击手; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-02; 要求-02; 要求-02 :ARG0 international-organization; 要求-02 :ARG1 country; 要求-02 :ARG2 保障-01; 安全 :possessor 人员; 保障-01 :aspect performance ... (1 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name
  you have, the gold does not: 用于-01 :ARG0 粮食; 用于-01 :ARG1 救援-01; 北部 :part 港口; local-region :part 北部; local-region; local-region :name name
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 货车 :unit 辆; 货车 :quant 1; 组织 :possessor 货车; 组织 :mod 该; 该; 救援-01 :aspect process; 救援-01 :aspect process; 存放-01 :aspect activity; 前往-01 :aspect activity; 车队 :quant 1; 车队 :unit 个; 个 ... (2 more)
  you have, the gold does not: 货车 :possessor organization; organization; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 存放-01 :aspect habitual; 护送-01 :ARG1 货车; 护送-01 :aspect activity; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 军队 :possessor 导弹; 汽车 :part 车队; consecutive :op3 and; and; and :op1 移动-01; 存活-01 :aspect state; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; and :op2 呼救-01; 呼救-01 :ARG1 上级
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :possessor 无人机; 无人机 :possessor 军队; 命中-01 :temporal 后; 后; 后 :op1 and; 命中-01 :mod 首先; 首先; consecutive :op2 移动-01; 存活-01 :aspect performance; consecutive :op3 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect performance; consecutive :op4 呼救-01 ... (1 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor
  you have, the gold does not: 行驶-01 :ARG0 车; 行驶-01 :aspect performance; 命中-01 :mod 也; 也; 离-02 :mod 仅; 仅
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 移动-01 :purpose 继续-01; 逃命-01 :aspect endeavor; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 驶离-01 :ARG2 地点; consecutive :op2 身亡-01; 工作者 :part 车队
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :goal 汽车; and :op2 继续-01; 继续-01 :ARG0 幸存者; 逃命-01 :aspect activity; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点 ... (4 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :mode expressive
  you have, the gold does not: 距离 :mod 逃离-01; 逃离-01 :aspect activity; 车 :quant 1; 车 :unit 辆; 车 :mod 每; 每; 命中-01 :mod 几乎; 辆; 命中-01 :mod 更; 更
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 武装-01 :aspect performance; 混-03 :place 货车; 混-03 :aspect state; and :op2 停留-01; 停留-01 :ARG1 仓库; identity-91 :aspect state ... (32 more)
  you have, the gold does not: but-91 :ARG1 得到-01; 称-01 :ARG1 情报; 称-01; 称-01 :ARG1 and; and :op1 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG1 人员; 混-01 :place 货车; 混-01 :aspect state; and :op2 contrast-91; contrast-91 :ARG1 停留-01; 停留-01 :place 仓库 ... (23 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 印有-01 :ARG0 标志; 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 印有-01 :ARG1 and; 汽车 :possessor and; 印有-01 :manner 清楚; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; identity-91 :ARG1 去冲突地带
  you have, the gold does not: 印有-01 :ARG1 汽车; 印有-01 :ARG2 标志; 标志 :possessor international-organization; 印有-01 :place and; 印有-01 :mod 清楚; 发动-01 :place 地带; 地带; 地带 :mod 冲突; 冲突; 冲突 :mod 去; 去; 控制-01 :ARG1 地带; identity-91 :ARG1 地带
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 调查-01 :aspect process; 报导-01 :aspect process; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and; and; and :op1 空袭-01; 空袭-01 :place geographical-coordinate-entity; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ord ordinal-entity ... (13 more)
  you have, the gold does not: 报导-01 :ARG1 have-91; have-91; have-91 :ARG1 空袭-01; have-91 :ARG2 特征; 特征 :possessor 空袭-01; 空袭-01 :mod 精准; 空袭-01 :ARG0 country; have-91 :aspect state; and :op3 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :mod 定位-01; 定位-01; 定位-01 :mod 全球 ... (38 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 空袭-01 :place 位置; distance-quantity :unit "米"; 隔-00 :ARG0 implicit-argument; implicit-argument; 空袭-01 :place implicit-argument
  you have, the gold does not: 发生-01 :place 位置; 发生-01; 发生-01 :ARG0 空袭-01; ordinal-entity :unit 次; 次; 发生-01 :aspect performance; ordinal-entity :unit 次; 次; distance-quantity :unit 米; 米; 隔-00 :ARG0 空袭-01; ordinal-entity :unit 次; 次; 位置 ... (5 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01 :ARG0 道路; 地点 :place 道路; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; identity-91 :ARG2 accessible-road-for-humanitarian-aid; accessible-road-for-humanitarian-aid; 可用-01 :ARG0 道路; 援助-01 :aspect performance ... (6 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 获-01; 道路 :place 地点; 遇袭-00 :mod 头; 头; 遇袭-00 :quant 两; 两; 遇袭-00 :unit 次; 次; 可用-01 :ARG1 道路; identity-91 :ARG2 accessible-road; accessible-road; 道路 :aspect state; contrast-91 :ARG2 have-place-91 ... (7 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01; 不治身亡-01; 不治身亡-01 :ARG0 工作者; 不治身亡-01 :mod 全员 ... (2 more)
  you have, the gold does not: but-91 :ARG1 移送-01; international-organization :part 工作者; 装备 :mod 保护; 保护; 穿着-00 :aspect state; 移送-01 :goal facility; facility :place city; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; 抢救-01 :aspect activity; but-91 :ARG2 身亡-01; 身亡-01; 身亡-01 :ARG0 工作者 ... (5 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 南部 :part 医院; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country; country; country :name name
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 工作-01 :aspect state; 运回-01 :goal 原居国; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员; 雇员 :mod nationality; nationality; nationality :name name
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person ... (33 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; 遇难者 :part 人; 遇难者 :part 人; identity-91 :ARG2 人; 人; 人 :mod nationality; 原居-01 :ARG0 人; 原居-01; 原居-01 :place city; name :op2 "市" ... (49 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 调查-01 :aspect performance; and :op2 and; 拒绝-01 :ARG0 家属; 工作者 :possessor 家属; and; 接受-01 :ARG0 道歉-01; and :op2 and; and; and :op1 要求-02; 要求-02 :ARG0 家属; 要求-02 :ARG2 展开-01 ... (9 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-01; 要求-01 :ARG0 person; person; have-rel-role-92 :ARG1 person; have-rel-role-92; have-rel-role-92 :ARG2 工作者; have-rel-role-92 :ARG4 家属; 调查-01 :aspect activity; contrast-91 :ARG2 and; 拒绝-01 :ARG0 person; person; have-rel-role-92 :ARG1 person; have-rel-role-92 ... (14 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance; but-91 :ARG2 折返-01; 运送-01 :ARG0 船队 ... (38 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :place local-region; 供应-01 :aspect performance; 协调-01 :aspect performance; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队 ... (34 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 空袭-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 空袭-01(s4)) ... (238 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (document-creation-time :before 遇袭-00(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (document-creation-time :before 身亡-01(s2)); (空袭-01(s1) :overlap 身亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (发生-01(s3) :before 宣布-01(s3)); (宣布-01(s3) :before 表示-01(s3)); (author :full-affirmative 震惊-01(s3)); (事件(s1) :same-event 事件(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (遇袭-00(s1) :same-event 发生-01(s3)); (承认-01(s4) :before 坚持-01(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (发动-01(s5) :before 予以-01(s5)); (予以-01(s5) :overlap 宣战-01(s5)); (宣战-01(s5) :before 爆发-01(s5)); (爆发-01(s5) :before 面临-01(s6)); (present-reference :overlap 面临-01(s6)); (date-entity(s7) :contained 身亡-01(s7)); (document-creation-time :before 通过-01(s8)); (通过-01(s8) :overlap 要求-02(s8)); (通过-01(s8) :before 空袭-01(s1)); (author :neutral-affirmative 保证-01(s8)); (author :neutral-affirmative 进入-01(s8)) ... (84 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 空袭-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :year 2024; temporal-quantity :month 4; temporal-quantity :day 1 ... (6 more)
  you have, the gold does not: 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 提供-01 :ARG0 车队; 中部 :part city; local-region :part 中部
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队
  you have, the gold does not: 工作者 :unit 名; 名; 工作者 :mod 全员; 全员; 车队 :part 工作者
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 作为-02 :aspect state; 袭击-01 :aspect performance; and :op3 and; and; and :op1 表示-01; 国 :possessor 领袖; 国; 国 :mod 各; 各; 国 :part 世界 ... (6 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 援助-01 :mod 人道; 宣布-01 :temporal 后; 作为-02 :ARG1 粮食; 作为-02 :ARG2 武器; and :op3 表示-01; 各国 :part 领袖; 各国; 各国 :mod 世界; 表示-01 :ARG1 震惊-01; 震惊-01; 震惊-01 :aspect state; and :op4 谴责-01; 事件 ... (1 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 空袭-01 :aspect performance; 混入-01 :ARG0 成员; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队; 混入-01 :aspect performance; 以为-01 :manner 误; 导致-01 :aspect performance; identity-91 :aspect state; 坚持-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 以为-01 :mod 误; 混入-01 :ARG1 成员; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 混入-01 :place 车队; 坚持-01 :aspect performance
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 宣战-01 :ARG1 and
  you have, the gold does not: 反击-01 :ARG0 country; 反击-01 :ARG1 event; 予以-01 :temporal 随即; 随即; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 饥荒 :mod 人为; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01
  you have, the gold does not: 面临-01 :ARG1 大饥荒; 大饥荒; 大饥荒 :mod 人为; 面临-01 :cause 封锁-01; 封锁-01 :mod 等; 等
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 简称-01 :aspect state; 提供-01 :aspect activity; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 提供-01 :aspect state; 工作-01 :aspect state; 身亡-01 :temporal 中; 中; 中 :op1 行动-01
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 诉-00 :ARG2 犯下-01; 犯下-01; 犯下-01 :ARG0 country; 犯下-01 :ARG1 罪; 灭绝-01 :aspect performance; 犯下-01 :aspect performance; 裁决-01 :aspect performance; 通过-01 :mod 一致; 进入-01 :ARG0 物资; 救援-01 :aspect performance; 进入-01 :ARG1 local-region; 阻碍-01 :ARG1 进入-01; 阻碍-01; 阻碍-01 :mod 任何 ... (14 more)
  you have, the gold does not: 诉-00 :ARG2 罪; 裁决-01 :mod 临时; 临时; 通过-01 :manner 一致; 通过-01 :temporal temporal-quantity; 事发-01 :aspect performance; and :mod 必须; 必须; 保证-01 :ARG0 country; 进入-01 :ARG1 物资; 进入-01 :ARG2 local-region; 进入-01 :manner 受-01; 受-01; 受-01 :polarity - ... (22 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决-01; 面临-01 :polarity -; 危机 :mod 大饥荒; 面临-01 :aspect state; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童; identity-91 :aspect state; 死亡-01 :place local-region
  you have, the gold does not: 观察员 :mod international-organization; 人 :place local-region; have-role-91 :ARG1 人; have-role-91; have-role-91 :ARG3 儿童; 死亡-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and; and :op1 灾害; and :op2 冲突; 影响-01 :place 各地; 各地 :part 世界; 提供-01 :aspect performance; 致力于-01 :aspect state
  you have, the gold does not: 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突; 提供-01 :place 各地; 各地 :mod 世界; 提供-01 :aspect habitual; 致力于-01 :aspect endeavor
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; international-organization :possessor 汽车; 投诉-01 :ARG2 country; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01; 要求-01 :ARG0 international-organization; 要求-01 :ARG1 country; 要求-01 :ARG2 保障-01; 人员 :possessor 安全; 工作-01 :aspect state ... (1 more)
  you have, the gold does not: armed-organization :part 狙击手; 汽车 :possessor international-organization; 投诉-01 :ARG1 country; 投诉-01 :temporal 立刻; 立刻; and :op2 要求-02; 要求-02; 要求-02 :ARG0 international-organization; 要求-02 :ARG1 country; 要求-02 :ARG2 保障-01; 安全 :possessor 人员; 要求-02 :aspect performance
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 空袭-01 :aspect performance
  you have, the gold does not: 用于-01 :ARG0 粮食; 用于-01 :ARG1 救援-01; 北部 :part 港口; local-region :part 北部; local-region; local-region :name name
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :aspect state; 救援-01 :aspect process; 存放-01 :aspect activity; 用以-01 :aspect state; 前往-01 :aspect activity; 前往-01 :manner 护送-01; 组成-01 :aspect state
  you have, the gold does not: 货车 :possessor 组织; 运送-01 :aspect performance; 护送-01 :ARG1 货车; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 军队 :possessor 导弹; 汽车 :part 车队; consecutive :op3 and; 存活-01 :aspect state; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; and :op2 呼救-01; 呼救-01 :ARG1 上级
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :possessor 无人机; 无人机 :possessor 军队; 命中-01 :mod 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 and; 存活-01 :aspect performance; and :op2 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect performance; and :op3 呼救-01 ... (1 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :aspect performance; 离-02 :mod 仅有; 仅有
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 逃命-01 :aspect endeavor; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 驶离-01 :ARG2 地点; consecutive :op2 身亡-01; 工作者 :part 车队
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :goal 汽车; 逃命-01 :ARG0 幸存者; 逃命-01 :aspect activity; but-91 :ARG2 and; and; and :op1 遭到-01; 袭击-01 :ARG1 幸存者; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点; and :op2 身亡-01; 工作者 :mod 全员; 全员 ... (1 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :mode expressive
  you have, the gold does not: 距离 :mod 逃离-01; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 命中-01 :mod 几乎; 命中-01 :mod 都; 都; 辆; include-91 :ARG1 车; include-91; include-91 :ARG2 车; 命中-01 :mod 更; 更
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 持有-01 :aspect state; 武装-01 :aspect performance; 混-03 :place 货车; 混-03 :aspect state; and :op2 停留-01; 停留-01 :ARG1 仓库 ... (35 more)
  you have, the gold does not: have-source-91 :ARG1 and; have-source-91 :ARG2 说法; 说法 :possessor 军队; and :op1 得到-01; 称-01 :ARG1 情报; 称-01; 称-01 :ARG1 发现-01; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG1 人员; 混-01 :place 货车; 混-01 :aspect state; and :op2 but-91; but-91 :ARG1 contrast-91 ... (22 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 车队 :part 汽车; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; identity-91 :ARG1 去冲突地带
  you have, the gold does not: 印有-01 :ARG1 汽车; 汽车 :possessor 车队; 印有-01 :ARG2 标志; 标志 :possessor 团体; 印有-01 :place and; 发动-01 :place 地带; 地带; 地带 :mod 冲突; 冲突; 冲突 :mod 去; 去; 控制-01 :ARG1 地带; identity-91 :ARG1 地带; 发动-01 :mod 还是 ... (1 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 调查-01 :aspect process; 报导-01 :aspect process; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and; and :op1 空袭-01; 空袭-01 :place geographical-coordinate-entity; 空袭-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ord ordinal-entity ... (14 more)
  you have, the gold does not: 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :possessor 空袭-01; 空袭-01 :mod 精准; 空袭-01 :possessor country; 具有-01 :aspect state; and :op3 and; and :op1 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :mod 全球; 全球 ... (25 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 空袭-01 :place 位置; 空袭-01 :aspect performance; distance-quantity :unit "米"; 隔-00 :ARG0 implicit-argument; 空袭-01 :place implicit-argument; 空袭-01 :aspect performance
  you have, the gold does not: 发生-01 :place 位置; 发生-01; 发生-01 :ARG0 空袭-01; ordinal-entity :unit 次; 次; 发生-01 :aspect performance; ordinal-entity :unit 次; 次; distance-quantity :unit 米; 米; 隔-00 :ARG0 空袭-01; ordinal-entity :unit 次; 次; 位置 ... (6 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01 :ARG0 道路; 地点 :place 道路; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; 可用-01 :ARG0 道路; 可用-01 :purpose 援助-01; 援助-01 :aspect performance; 可用-01 :aspect state ... (5 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 获-01; 道路 :place 地点; 遇袭-00 :mod 头; 头; 遇袭-00 :frequency 2; 遇袭-00 :unit 次; 次; 可用-01 :ARG1 道路; 可用-01 :ARG2 援助-01; have-source-91 :ARG1 获-01; contrast-91 :ARG2 have-place-91; ordinal-entity :unit 次; 次 ... (4 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01
  you have, the gold does not: but-91 :ARG1 移送-01; international-organization :part 工作者; 装备 :mod 保护; 保护; 穿着-00 :aspect state; 移送-01 :goal facility; city :part facility; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; but-91 :ARG2 不治身亡-01
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 南部 :part 医院; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country; country; country :name name
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 运回-01 :goal 原居国; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员; 雇员 :mod nationality; nationality; nationality :name name
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person ... (30 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; include-91 :ARG1 人; identity-91 :ARG2 人; 人; 人 :mod nationality; 原居-01 :ARG0 人; 原居-01; 原居-01 :place city; name :op2 "市"; 南部 :part city ... (53 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; 涉及-01 :aspect state; and :op2 and; 工作者 :possessor 家属; and; 接受-01 :ARG0 道歉-01; and :op2 and; and; and :op1 要求-02; 要求-02 :ARG2 展开-01; 展开-01; 展开-01 :ARG1 调查-01; 展开-01 :aspect activity ... (9 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-01; 家属 :possessor 工作者; 涉及-01 :aspect performance; contrast-91 :ARG2 and; 家属 :possessor 工作者; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op2 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 调查-01; 调查-01 :aspect performance; 要求-01 :aspect performance ... (3 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance; but-91 :ARG2 折返-01; 折返-01 ... (43 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :place local-region; 供应-01 :aspect performance; 协调-01 :aspect performance; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返回-01; 折返回-01; 折返回-01 :ARG0 船队; 船队 :ord ordinal-entity ... (44 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 表示-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-affirmative 空袭-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 空袭-01(s4)) ... (253 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (document-creation-time :before 遇袭-00(s1)); (document-creation-time :before 身亡-01(s2)); (空袭-01(s1) :overlap 袭击-01(s2)); (袭击-01(s2) :overlap 身亡-01(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (宣布-01(s3) :overlap 谴责-01(s3)); (author :full-affirmative 震惊-01(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (遇袭-00(s1) :same-event 事件(s3)); (承认-01(s4) :overlap 坚持-01(s4)); (document-creation-time :before 以为-01(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (予以-01(s5) :overlap 宣战-01(s5)); (宣战-01(s5) :after 爆发-01(s5)); (document-creation-time :before 发动-01(s5)); (爆发-01(s5) :after 封锁-01(s6)); (present-reference :overlap 面临-01(s6)); (封锁-01(s6) :overlap 面临-01(s6)); (date-entity(s7) :contained 身亡-01(s7)); (身亡-01(s7) :overlap 工作-01(s7)); (工作-01(s7) :overlap 提供-01(s7)); (document-creation-time :before 身亡-01(s7)); (document-creation-time :before 通过-01(s8)) ... (100 more)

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
