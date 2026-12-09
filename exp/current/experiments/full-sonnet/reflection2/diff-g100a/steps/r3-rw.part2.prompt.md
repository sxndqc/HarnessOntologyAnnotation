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

- Before writing a sentence, check every token against these notes. In past runs, most lost points came from rules already stated here and then ignored: compounds wrongly joined or split, bare constants, `:modal-strength` written in the graph, wrong ARG numbers on 导致/发生/包括, and 超过 written as an operator.
- **One concept per token.** Concepts follow the sentence's word segmentation. Do not join tokens into one concept. Write each token as its own node:
  - 电视 :mod 收费; 时段 :mod 节目; 社群 :part (族裔 :mod 少数); 情况 :mod 极端; 机构 :mod 气象; 城市 :mod 地区
  - A single token stays whole and is never split: 常用 → 常用-01, not 用-01 + 常. Also 送院-00, 贞孝节烈, 维基人, 各地, 每小时, 一系列, 个月, 数码制式, 另一条, 节孝祠.
  - The same word can be one token in one sentence and two in another (贞孝 节烈 vs 贞孝节烈). Follow each sentence as it is written.
  - Exceptions seen in the gold:
    - 反 + noun becomes one concept: 反政变, 反军政府.
    - Alternative titles after 称为 become one concept each.
    - 该 国 / 该 邦 → one node 该国 / 该邦.
- **该台 / 该国 / 该县:** write the head noun with :mod (该), or the single token if it is one token. Do not add :refer-number to it, and never write `电视台 :refer-person 3rd`.
- **Coordinated modifiers before a noun** ("韩语及越南语节目时段"): write `and` of two full nouns, each with its own modifier: (and :op1 (时段 :mod 节目 :medium 韩语) :op2 (时段 :mod 节目 :medium 越南语)).
- **Hidden predicate + argument.** If a noun-like token hides a verb, use the verb with its argument:
  - 水浸 → 浸-01 :ARG2 (水); 山泥 倾泻 → 倾泻-01 :ARG1 (山泥). Both have aspect process.
  - 政变 is an event: 政变-01 :aspect performance.
  - Event nouns in "X的Y倡议" → events: 女性解放 → 解放-01 :ARG1 女性; 男女平等 → 平等-01 :ARG1 男女; 倡议-01.
  - An event noun that only refers back stays a plain noun: 此限制 → (限制 :mod 此); 批-01 :ARG1 (申请); 计划 告吹.
- **Negated compounds and modal words:**
  - 达不到X → 达到-01 :polarity -
  - 无需上班 → 上班-01 :polarity -
  - 并未关怀 → 关怀-01 :polarity - :mod (并未)
  - 有不同 / 略有不同 → 同-01 :polarity - (with :mod (略有)). For a plain predicate "X与Y不同", use 不同-01.
  - 无意 has a roleset: 无意-01 :ARG0 subject :ARG1 the act. Do not write the act with :polarity -.
  - 无法X → X :mod (无法), with (author :full-negative X). Never write 无法-01.
  - 可 / 可能 / 会 before a verb: in these documents the gold wrote no node, only (author :neutral-affirmative X) for 可/可能. 只能/不得不/必须/仍然/要 → :mod on the event.
- **Name :opN follow the tokens.**
  - "新 时代 传媒 集团" → four ops; "温哥华 市" → :op1 "温哥华" :op2 "市".
  - Titles in 《》 keep the brackets as ops: 《在 加 学 英语》 → :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》".
  - An abbreviation in parentheses after a full name:
    - as a further :op: 联合国（UN）→ :op2 "UN"
    - or as identity-91: 加拿大视讯委员会（CRTC） → government-organization :ARG1-of (identity-91 :ARG2 (organization :name "CRTC")).
  - 简称「X」 → :ARG1-of (简称-01 :ARG2 (name …)).
- **Places:**
  - Administrative nesting uses :part-of, smallest first.
  - A country word before a noun is :place, never :mod (缅甸内乱, 加拿大一间电视台, 中国中央电视台 → company "中央 电视台" :place country 中国).
  - "X地区内" / "公园内" → the place with :direction (内). "X以内" → (以内 :op1 X).
  - 本地 → :place (本地). 海外 (购入) → :place.
  - 各地 :part (country 中国).
  - 位于-01: ARG0 entity, ARG1 location.
  - 设于 / 设有 + location → 设-01 :ARG1 thing :ARG3 location :aspect performance. This includes 并设X ("…并设韩语节目时段" → 设-01 :ARG1 …).
- **Do not add possessors the text does not state** (总部 with no 的 → plain 总部; no :possessor taken from context).
- **Historical periods** (古代, 清代, 封建时代, 民国) attach with :era.
- **Language words** (中文, 粤语, 普通话, 韩语…) are always (language :name …), attached with :medium.
- **Every modifier word gets its own node and variable.** Only Arabic digits, strings and attribute values stand bare.
- **Look up every verb and adjective in PropBank and use its numbered ARGs.**
  - Never write :actor/:theme/:undergoer/:experiencer/:recipient on a predicate that has a roleset.
  - Prefer the whole verb token when it has an entry: 迁至-01, 购自-01, 调往-01, 自制-01, 批准-01, 斥资-01 (ARG1 project, ARG2 fund), 加入-02 (ARG0, ARG1 thing added, ARG2 what it is added into), 收费-01, 简称-01, 介乎-01 (ARG0 entity, ARG1 range).
  - Use -00 only when there is no entry.
  - Adjective predicates use their rolesets, with the subject as ARG0: 强大-01, 有限-01, 严重-01.
- **ARG numbers the gold uses:**
  - 不同-01: ARG0 = `and` of both things.
  - 来自-01: ARG0 entity, ARG1 source.
  - 达到-01: ARG0 theme, ARG1 point reached.
  - 限于-01: ARG0 theme, ARG1 range. 限于-02: ARG0 thing limited, ARG1 range, ARG2 activity.
  - 追溯-02: ARG0 thing, ARG1 what it goes back to.
  - 设-01: ARG1 thing, ARG3 location.
  - 批-01: ARG1 thing approved.
  - **导致-01: ARG1 cause, ARG2 result.**
  - **发生-01: ARG1 the event.**
  - 获-01: ARG0 recipient, ARG1 thing. "获X发放牌照" → 获-01 :ARG0 台 :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 X)).
  - 转移-01 "对象由A转移为B" → :ARG1 对象 :ARG2 A :ARG3 B.
  - 改革-01: the company is ARG1.
  - 发展 ("集中发展X") → 发展-05 :ARG0 :ARG1 X :manner (集中).
  - 包括-01 as a verb: ARG0 the whole, ARG1 the members. "自制其它节目，包括《A》…" → 节目 :ARG0-of (包括-01 :ARG1 (and …)). Do not turn the verb 包括 into include-91.
  - "X等Y" → Y :ARG2-of (include-91 :ARG1 (and … :opN (等))), or Y :example (and …).
  - 拥有 → have-91. 转型-01: ARG0, :source, :end-state. 改为-01: ARG2 new, :source old. 改组-01: :end-state.
- **Aspectual verbs 开始 / 继续:** in the latest gold these are the head of the clause.
  - 开始播放X → 开始-01 :ARG0 subject :ARG1 (播放-01 :ARG0 subject …).
  - 继续限于… → 继续-01 :ARG1 (限于-02 …).
  - Put the clause's :temporal / :mod (亦, date) on 开始/继续.
- **Manner and extent:**
  - 暴力/稳定/成功/轮流/亲/相继 → :manner; 大幅 → :extent; 极为/得多/非常 → :degree.
  - 联同X → :companion X. 同时 → :temporal (同时). 分别 → :mod (分别).
- **Never repeat a role on one node**; join the fillers in `and`.
  - "1993年10月和12月" → (and :op1 (date-entity :year 1993 :month 10) :op2 (date-entity :year 1993 :month 12)).
- **Words with no entry:** try their parts first (获批 → 批-01; 批予 → 批-01 :ARG1 (予-01 :ARG0 当局 …); 启播 → 启-01 :ARG1 (播-01 :aspect habitual)).
- **Superlatives:** 最大股东 → 股东 :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)). Never one 最高/最大 node.
- **Copula 是/为 with two nominals → identity-91** (ARG1 subject, ARG2 predicate nominal), including apposition and 即. "X的节目长度为一小时" → identity-91 :ARG1 长度 :ARG2 temporal-quantity.
- **Numerals and classifiers:**
  - Keep the classifier as :unit.
  - Counts 两/三 with a classifier were Arabic digits in the gold: 两条频道 → :quant 2 :unit (条); 三套 → :quant 3; 两项 → :quant 2; 一间 → :quant 1.
  - Other Chinese numerals (一种, 一座, 二代, 四字) stayed word nodes.
  - 这座 → :quant (这) :unit (座); 每个 → :quant (每) :unit (个).
- **Counts of people** ("N 人" with no other head) → have-quant-91 :ARG2 (number as written) :unit (人).
- **Amounts:**
  - Money → monetary-quantity. Arabic digits + 万 are computed: 925 万 加元 → :quant 9250000 :unit (加元); 380万元 → :quant 3800000.
  - Fully Chinese-written amounts stay as written ("一亿五千万").
  - 半小时 → temporal-quantity :quant 0.5 :unit (小时).
- **Frequency:**
  - 每天 alone → :frequency (每天).
  - 每天播放两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
  - 每晚7:30播放 → :frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30))).
- **Clock time:** a node in 24-hour form, `:time (s28h / h19m30)`. Evening 11:30 → h23m30; 01:30 → h01m30. A clock range "介乎A和B" → (range :op1 (date-entity …) :op2 (date-entity …)).
- **Comparison words stay as words, never operators:** 超过55000座 → :quant (55000 :mod (超过)); 至少10座 → :quant 10 :mod (至少); 不到40% → 不到-01. Avoid at-least, more-than, less-than.
- **Pronouns:**
  - If the antecedent is in the same sentence, reuse its variable. 前者/后者 → the variable of the node they point to.
  - Otherwise use (thing/person :refer-person 3rd …) or the pronoun word, linked by :coref.
  - 自己 → :mod (自己).
- **Named-entity types in the gold:**
  - TV stations, media groups, 贝尔公司 → company. Named channels and programs → broadcast-program.
  - CRTC, 医管局, 港府 → government-organization. 联合国 → international-organization.
  - 厦门 晚报 → newspaper. People → individual-person. 圣诞 → festival. Named operations → war. Armies → military.
  - 台湾, 香港, 中国大陆, 加东, 加西 → country-region. 中国, 美国 → country. 邦 → state. 县 → county.
  - Streets → road; buildings, 坊 → building; parks → park.
  - A non-name noun is not a named entity: 新文化运动 → 运动 :mod (新文化); 北洋政府 → government :mod (北洋).
- **Office holders and relations:**
  - In these documents the gold wrote have-rel-role-91, not -92, for both kinship and titles.
    - 章建国（章小蕙之父） → individual-person :ARG1-of (have-rel-role-91 :ARG2 章小蕙 :ARG3 (父)).
    - 检察长 → :ARG1-of (have-rel-role-91 :ARG2 (organization :name …) :ARG3 (检察长)).
    - 第二任…总统 → :quant (第二) :unit (任) on the role predicate.
  - X旗下的Y → Y :possessor X :mod (旗下).
- **以 + language, channel, signal or technology** → :medium. Alternatives "以A、B和C接收" → `or`.
- **Discourse connectives:**
  - 但/但是 between two clauses → but-91 (ARG1, ARG2 only the two clauses it joins).
  - 而/则 contrasting parallel facts → and-contrast. But a sentence listing several facts after a colon ("…：A，而B") → one flat `and` with all clauses as :op1…:opN.
  - Clauses in time order → consecutive.
  - 除了…外 → subtract-91.
  - 尽管/虽然 → have-concession-91, or :concession inside one conjunct.
  - 如 / 例如 opening an example sentence → have-example-91 :ARG1 (implicit-predicate) :ARG2 <the event>.
  - 根据X的报道 → :source (报道 :source X) on the reported clause; do not make 报道-01 the root.
- **Causal links:**
  - 因为/由于…所以/因此/因…而 → have-cause-91 :ARG1 result :ARG2 cause.
  - A conclusion ("…，计划因此告吹"; 见…认为…因此…) → have-reason-91 :ARG1 result :ARG2 reasons.
  - Keep perception verbs like 见 as their own event (见-01 :ARG0 当局 :ARG1 …).
  - A small cause inside one clause → :cause / :reason on that event.
  - 只有…才 / 必须…才能 → Y :condition (准许-01 :ARG0 官方 :ARG1-of (得到-01 :mod (必须))) :mod (才能).
  - 以/为了/用以 + goal → :purpose.
- **Keep every clause:** each verb is its own event (e.g. 两台随后亦进行改组 → 改组-01 :ARG0 (台 :quant 2) next to the two specific 改组 clauses). 进行X → X-event.
- **Root of a line with two sentences:** `and` with :snt1 and :snt2 only.
- **Direct quotation in “ ”** → :quote on the speech verb. Quoted fragments inside 写道 → :ARG1.
- **Time words:** X后 → (后 :op1 X); X前 → (前 :op1 X); 截至/到/起 + date → same pattern. 同年 → reuse the date variable. Weekday and dayperiod take word nodes.
- **Adverbs** (亦, 也, 又, 仍, 已经, 再度, 重新, 再次, 遂, 曾, 一直, 均, 只, 其实, 普遍) → :mod on the event. Do not drop them. 会 / 将 get no node.
- **Modality:**
  - Never :modal-strength in the graph.
  - Nearly every event → (author :full-affirmative X), including complements of 计划/申请/表示 and conditions.
  - Negated events → :full-negative.
  - 可/可能 → :neutral-affirmative. 难以X → :partial-negative.
- **Aspect:**
  - Single acts: approve, found, buy, import, self-produce (自制/购入/引入/制作 when no frequency word), move, sell, abolish → performance.
  - Repeated broadcasting, 服务, 担任, 讲/操 a language with 每天 etc. → habitual.
  - Planned or applied-for act → process; 计划 → endeavor.
  - States, adjectives, identity-91, 限于 → state.
  - 播-01 under 启-01 → habitual. Do not use activity for 播放/广播.
- **Possession:**
  - X的Y → Y :possessor X by default. 历史 of a company → :mod.
  - 原属X的牌照 → 牌照 :ARG0-of (属-02 :ARG1 X :mod (原)).
- **Temporal triples:**
  - Link each clause's main event to document-creation-time: :before for past, :overlap for present states.
  - When a clause has an absolute date: add (document-creation-time :before date) and (date :overlap event).
  - Link the other events of the same sentence to its main event with :overlap, or :before/:after when the text gives an order (随后, 后).
  - Vague periods (封建时代, 当年) may hang on past-reference.
- **Coreference** (the gold links much more than past runs did):
  - Link every repeated mention of a recurring entity across sentences: the main company, its sister station, the regulator (CRTC = 当局), cities, provinces, the main object (牌坊). This includes 该台/其 and later full names. Link each to its previous mention (a chain) or to its first mention.
  - Event mentions: 申请-01 … 申请 (获批) → :same-event.
  - Parts or members of an earlier group: :subset-of (member first). Examples: one deal ⊂ 两项交易; one station ⊂ 两台; a named 坊 ⊂ the type 牌坊.
  - Never self-links, never name nodes, never within one sentence.

The practice material is given to you in 2 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 3 (zh-t0012)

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
    :op1 (s1k0 / 开考-00
        :ARG1 (s1x / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "（DSE）"))
        :temporal (s1j / 今日
            :time (s1d / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1f / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant (s1q / 一)
            :unit (s1u / 位)
            :ARG0-of (s1p / 参加-01
                :ARG1 s1x
                :frequency 2
                :aspect state)
            :ARG1-of (s1i / identity-91
                :ARG2 (s1v / 维基人)
                :aspect state))
        :aspect performance)
    :op3 (s1s / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1y / 压力
                    :possessor s1c
                    :cause (s1r / 重考-00
                        :ARG0 s1c
                        :ARG1 s1x
                        :aspect performance))
                :degree (s1dg / 很)
                :aspect state)
            :ARG2 (s1z / 坚定-01
                :ARG1 (s1m / 目标
                    :possessor s1c
                    :topic (s1ru / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1uv / university
                            :name (s1n3 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :mod (s1h / 愈发)
                :mod (s1o / 只)
                :mod (s1hu / 会)
                :temporal (s1t / 推移-00
                    :ARG1 (s1ti / 时间)
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2r / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀" :op2 "（化名）"))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥-01
            :ARG0 s2a
            :ARG1 (s2k / thing
                :quant (s2q / 一)
                :unit (s2u0 / 科)
                :part-of (s2d / event
                    :name (s2n3 / name :op1 "DSE")
                    :mod (s2m / 去年)))
            :manner (s2sc / 失常)
            :aspect performance)
        :op2 (s2i / 入读-01
            :ARG0 s2a
            :ARG1 (s2u / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :mod (s2wf / 无法)
            :aspect performance)
        :op3 (s2j / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / 专业
                :quant (s2q2 / 一)
                :unit (s2g0 / 个)
                :part-of (s2c2 / university
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 s2a
                    :polarity -
                    :mod (s2b / 并)
                    :aspect state))
            :mod (s2zn / 只能)
            :aspect performance)
        :op4 (s2e / 感到-01
            :ARG0 s2a
            :ARG1 (s2p / 痛苦-01
                :ARG0 s2a
                :ARG1 (s2t / thing
                    :mod (s2ci / 此))
                :degree (s2sf / 十分)
                :aspect state)
            :aspect state)
        :op5 (s2de / 下定-01
            :ARG0 s2a
            :ARG1 (s2jue / 决心
                :topic (s2an / and
                    :op1 (s2tu / 退学-01
                        :ARG0 s2a
                        :aspect performance)
                    :op2 (s2ch / 重考-00
                        :ARG0 s2a
                        :ARG1 (s2d2 / event
                            :name (s2n6 / name :op1 "DSE"))
                        :aspect performance)))
            :mod (s2zu / 最后)
            :temporal (s2af / 后
                :op1 (s2ru / 入学-00
                    :ARG0 s2a
                    :aspect performance)
                :quant (s2tq / temporal-quantity
                    :quant (s2yi / 一)
                    :unit (s2ge / 个月)))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3s / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3th / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG2 (s3d / 决定-01
                    :quant (s3q / 一)
                    :unit (s3u / 个)
                    :ARG0-of (s3p / 痛苦-01
                        :aspect state)
                    :aspect performance)
                :aspect state)
            :ARG2 (s3r / 让-02
                :ARG0 (s3du / 读-01
                    :ARG0 s3a
                    :ARG1 (s3z / 专业
                        :ARG1-of (s3x / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :place (s3sc / 学校
                        :ARG1-of (s3x2 / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :aspect activity)
                :ARG1 s3a
                :ARG2 (s3p2 / 痛苦-01
                    :ARG0 s3a
                    :aspect state)
                :degree (s3g / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3jr / 加入-01
        :ARG0 s3a
        :ARG1 (s3q2 / 队伍
            :possessor (s3k / 考生
                :topic (s3e / event
                    :name (s3n2 / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3m / date-entity
            :month 10
            :mod (s3t / 退-01
                :polarity -
                :ARG1 (s3sh / 暑气)
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4r / 表示-01
        :ARG0 (s4i / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG3 (s4tj / 提到-01
            :ARG0 s4i
            :ARG1 (s4jc / 坚持-01
                :ARG0 s4i
                :reason (s4y / 原因)
                :aspect activity)
            :aspect performance)
        :ARG1 (s4b / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4p / person
                    :quant (s4q / 许多)
                    :example (s4o / or
                        :op1 (s4t / 同学
                            :place (s4cu / university
                                :name (s4n2 / name :op1 "城大"))
                            :mod (s4sh / 时))
                        :op2 (s4f / 朋友
                            :place (s4zu / university
                                :name (s4n3 / name :op1 "中大")))
                        :mod (s4w / 无论)))
                :ARG1 (s4n4 / and
                    :op1 (s4e / 鼓励-02
                        :ARG0 s4p
                        :ARG1 s4i
                        :aspect habitual)
                    :op2 (s4u / 支持-01
                        :ARG0 s4p
                        :ARG1 s4i
                        :aspect habitual)
                    :mod (s4m / 莫大))
                :ARG2 s4i
                :mod (s4d / 都)
                :aspect performance)
            :ARG2 (s4gn / 感到-01
                :ARG0 (s4l / 老师
                    :quant (s4yx / 一些)
                    :era (s4sd / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4an / and
                    :op1 (s4cuo / 错愕-01
                        :ARG0 s4l
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4l
                        :aspect state))
                :temporal (s4sj / 时
                    :op1 (s4tw / 听闻-01
                        :ARG0 s4l
                        :ARG1 (s4sh2 / 事
                            :mod (s4ci2 / 此))
                        :aspect performance))
                :aspect state))
        :aspect performance)
    :op2 (s4r2 / 表示-01
        :ARG0 s4i
        :ARG3 (s4ci / thing
            :mod (s4cs / 此))
        :quote (s4h / 好玩-01
            :ARG0 (s4gm / 游戏
                :quant (s4zh / 这)
                :unit (s4ch / 场)
                :mod (s4rs / 人生))
            :condition (s4hv / have-91
                :ARG1 s4gm
                :ARG2 (s4dq / 大起大落)
                :mod (s4yao / 要)
                :aspect state)
            :mod (s4cai / 才)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5ra / and
    :op1 (s5r / 染疫-00
        :ARG0 (s5i / individual-person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5y / 年底
            :year 2022)
        :cause (s5z / 震荡-00
            :ARG1 (s5yq / 疫情
                :mod (s5cv / disease
                    :name (s5n2 / name :op1 "COVID-19")))
            :manner (s5fa / 反复)
            :aspect activity)
        :aspect performance)
    :op2 (s5d / 渡过-01
        :ARG0 s5i
        :ARG1 (s5sd / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5jc / government-organization
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5i
        :ARG1 (s5w / 温书-01
            :ARG0 s5i
            :aspect activity)
        :mod (s5r2 / 仍然)
        :condition (s5q / 情况
            :mod (s5e / exist-91
                :ARG2 (s5pr / product
                    :name (s5n5 / name :op1 "连花清瘟" :op2 "胶囊"))
                :mod (s5zy / 只有)
                :aspect state))
        :aspect activity)
    :op4 (s5k / 康复-01
        :ARG0 s5i
        :temporal (s5q2 / 前
            :op1 (s5yd / festival
                :name (s5n6 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :mod (s6tm / 同时)
    :op1 (s6l / 落下-03
        :polarity -
        :ARG0 (s6h / person
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6i / identity-91
                :ARG2 (s6e / 编者
                    :mod (s6w / organization
                        :name (s6n / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6g / 工作
            :place s6w)
        :extent (s6y / 一点)
        :mod (s6ye / 也)
        :purpose (s6hj / 缓解-01
            :ARG0 s6h
            :ARG1 (s6p / 压力)
            :aspect process)
        :aspect state)
    :op2 (s6c / 完成-01
        :ARG0 s6h
        :ARG1 (s6j / 计划
            :mod (s6m / 目标)
            :possessor s6h
            :topic (s6z / 专题
                :place (s6us / country
                    :name (s6n2 / name :op1 "美国"))))
        :manner (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 完成-01
        :ARG0 (s7i / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7ad / and
            :op1 (s7f1 / 分卷
                :mod (s7ma / 数学)
                :mod (s7d1 / event
                    :name (s7n1 / name :op1 "DSE"))
                :quant (s7s1 / 所有)
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7ch / 化学)
                :mod (s7d2 / event
                    :name (s7n2 / name :op1 "DSE"))
                :quant (s7s2 / 所有)
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7en / 英文)
                :mod (s7d3 / event
                    :name (s7n3 / name :op1 "DSE"))
                :quant (s7s3 / 所有)
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7dao / 到
            :op1 (s7m / date-entity
                :month 4
                :part-of (s7chu / 初)))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7i
        :ARG1 (s7sh / 试题
            :quant (s7dl / 大量)
            :mod (s7mn / 模拟))
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8r / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :quote (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :polarity -
            :ARG1 (s8p / 压力)
            :ARG2 (s8s / 事
                :quant (s8q / 一)
                :unit (s8u / 件)
                :mod (s8b / 坏))
            :mod (s8yj / 有时)
            :mod (s8bg / 并)
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8p
            :ARG1 (s8m / person
                :quant (s8q2 / 一)
                :unit (s8u2 / 个))
            :ARG2 (s8an / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8m
                    :ARG1 (s8l / 力
                        :possessor s8m
                        :quant (s8so / 所有))
                    :aspect process)
                :op2 (s8bf / 爆发-01
                    :ARG0 s8m
                    :ARG1 (s8xy / 小宇宙
                        :possessor s8m)
                    :aspect process))
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1j)
               (s1j :contained s1k0)
               (document-creation-time :before s1f)
               (document-creation-time :before s1p)
               (document-creation-time :before s1s)
               (document-creation-time :overlap s1g)
               (document-creation-time :before s1r)
               (document-creation-time :overlap s1z)
               (document-creation-time :overlap s1ru)
               (document-creation-time :overlap s1t)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s2r)
               (document-creation-time :before s2f)
               (document-creation-time :before s2i)
               (document-creation-time :before s2x)
               (document-creation-time :before s2j)
               (document-creation-time :before s2g)
               (document-creation-time :before s2e)
               (document-creation-time :before s2p)
               (document-creation-time :before s2de)
               (document-creation-time :before s2tu)
               (document-creation-time :before s2ch)
               (document-creation-time :before s2ru)
               (s2de :before s2ru)
               (document-creation-time :before s3s)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3p)
               (document-creation-time :before s3r)
               (document-creation-time :before s3du)
               (document-creation-time :before s3x)
               (document-creation-time :before s3x2)
               (document-creation-time :before s3p2)
               (document-creation-time :before s3jr)
               (document-creation-time :before s3t)
               (document-creation-time :before s3m)
               (document-creation-time :before s4r)
               (document-creation-time :before s4tj)
               (document-creation-time :before s4jc)
               (document-creation-time :before s4g)
               (document-creation-time :before s4e)
               (document-creation-time :before s4u)
               (document-creation-time :before s4gn)
               (document-creation-time :before s4cuo)
               (document-creation-time :before s4bj)
               (document-creation-time :before s4tw)
               (document-creation-time :before s4r2)
               (document-creation-time :overlap s4h)
               (document-creation-time :overlap s4hv)
               (document-creation-time :before s5r)
               (document-creation-time :before s5z)
               (document-creation-time :before s5d)
               (document-creation-time :before s5j)
               (document-creation-time :before s5w)
               (document-creation-time :before s5e)
               (document-creation-time :before s5k)
               (document-creation-time :before s6l)
               (document-creation-time :before s6hj)
               (document-creation-time :before s6c)
               (document-creation-time :overlap s6i)
               (document-creation-time :before s7c)
               (document-creation-time :before s7z)
               (document-creation-time :before s8r)
               (document-creation-time :overlap s8i)
               (document-creation-time :overlap s8t)
               (document-creation-time :overlap s8f)
               (document-creation-time :overlap s8bf))
    :modal ((root :modal author)
            (author :full-affirmative s1k0)
            (author :full-affirmative s1f)
            (author :full-affirmative s1p)
            (author :full-affirmative s1i)
            (author :full-affirmative s1s)
            (author :full-affirmative s1g)
            (author :full-affirmative s1r)
            (author :full-affirmative s1z)
            (author :full-affirmative s1ru)
            (author :full-affirmative s1t)
            (author :full-affirmative s2r)
            (author :full-affirmative s2f)
            (author :full-negative s2i)
            (author :full-affirmative s2x)
            (author :full-affirmative s2j)
            (author :full-negative s2g)
            (author :full-affirmative s2e)
            (author :full-affirmative s2p)
            (author :full-affirmative s2de)
            (author :full-affirmative s2tu)
            (author :full-affirmative s2ch)
            (author :full-affirmative s2ru)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p)
            (author :full-affirmative s3r)
            (author :full-affirmative s3du)
            (author :full-negative s3x)
            (author :full-negative s3x2)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3jr)
            (author :full-negative s3t)
            (author :full-affirmative s4r)
            (author :full-affirmative s4tj)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4g)
            (author :full-affirmative s4e)
            (author :full-affirmative s4u)
            (author :full-affirmative s4gn)
            (author :full-affirmative s4cuo)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4r2)
            (author :full-affirmative s4h)
            (author :full-affirmative s4hv)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5d)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5e)
            (author :full-affirmative s5k)
            (author :full-negative s6l)
            (author :full-affirmative s6hj)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :full-affirmative s8r)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s2a :same-entity s4i)
            (s2a :same-entity s5i)
            (s2a :same-entity s6h)
            (s2a :same-entity s7i)
            (s2a :same-entity s8a)
            (s1w :same-entity s2w)
            (s1w :same-entity s8w)
            (s2u :same-entity s4zu)
            (s2c2 :same-entity s4cu)
            (s1x :same-entity s3e)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k1 / 开考-00
        :ARG1 (s1e / event
            :name (s1n1 / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "（DSE）"))
        :temporal (s1d / 今日
            :time (s1d2 / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1b / and
            :op1 (s1k / 考生
                :quant (s1q / 一)
                :unit (s1u / 位)
                :ARG0-of (s1c / 参加-01
                    :ARG1 (s1e2 / event
                        :name (s1n3 / name :op1 "DSE"))
                    :frequency 2
                    :aspect performance))
            :op2 (s1m / 维基人))
        :aspect performance)
    :op3 (s1s / 直言-01
        :ARG0 s1k
        :ARG1 (s1x / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1y / 压力
                    :possessor s1k
                    :cause (s1r / 重考-00
                        :ARG0 s1k
                        :ARG1 (s1e3 / event
                            :name (s1n4 / name :op1 "DSE"))
                        :aspect process))
                :degree (s1h / 很)
                :aspect state)
            :ARG2 (s1j / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1k
                    :topic (s1z / 考入-01
                        :ARG0 s1k
                        :ARG1 (s1u2 / university
                            :name (s1n5 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :degree (s1i / 愈发)
                :mod (s1l / 只会)
                :temporal (s1t / 随着
                    :op1 (s1p / 推移-00
                        :ARG1 (s1ti / 时间)
                        :aspect process))
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 表示-01
    :ARG0 (s2p / individual-person
        :name (s2n1 / name :op1 "阿耀")
        :mod (s2h / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2b / and
        :op1 (s2c / 发挥-01
            :ARG0 (s2k / 科
                :quant (s2q / 一)
                :part-of (s2e / event
                    :name (s2n3 / name :op1 "DSE")
                    :temporal (s2l / 去年)))
            :mod (s2s / 失常)
            :aspect performance)
        :op2 (s2d / 入读-01
            :ARG0 s2p
            :ARG1 (s2u / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2p
                    :aspect state))
            :mod (s2m / 无法)
            :aspect process)
        :op3 (s2f / 入读-01
            :ARG0 s2p
            :ARG1 (s2z / 专业
                :quant (s2q2 / 一)
                :unit (s2t / 个)
                :part-of (s2u2 / university
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2i / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :mod (s2y / 并)
                    :aspect state))
            :mod (s2o / 只能)
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2p
            :ARG1 (s2r / 痛苦-01
                :ARG0 s2p
                :degree (s2v / 十分)
                :aspect state)
            :cause s2f
            :aspect state)
        :op5 (s2j / 下定-01
            :ARG0 s2p
            :ARG1 (s2e2 / 决心
                :topic (s2a2 / and
                    :op1 (s2tq / 退学-01
                        :ARG0 s2p
                        :aspect performance)
                    :op2 (s2ch / 重考-00
                        :ARG0 s2p
                        :ARG1 (s2e3 / event
                            :name (s2n6 / name :op1 "DSE"))
                        :aspect process)))
            :temporal (s2af / 后
                :op1 (s2en / 入学-00
                    :ARG0 s2p
                    :aspect performance)
                :duration (s2mo / 月
                    :quant (s2q3 / 一)
                    :unit (s2un / 个)))
            :mod (s2zu / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / consecutive
    :op1 (s3b / 直言-01
        :ARG0 (s3p / individual-person
            :name (s3n1 / name :op1 "阿耀"))
        :ARG1 (s3c / but-91
            :ARG1 (s3d / identity-91
                :ARG1 (s3t / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s3e / 决定-01
                    :ARG0 s3p
                    :quant (s3q / 一)
                    :unit (s3u / 个)
                    :ARG0-of (s3f / 痛苦-01
                        :aspect state))
                :aspect state)
            :ARG2 (s3g / 让-01
                :ARG0 (s3h / 读-01
                    :ARG0 s3p
                    :ARG1 (s3i / 专业
                        :ARG1-of (s3j / 喜欢-01
                            :ARG0 s3p
                            :polarity -
                            :aspect state))
                    :place (s3k / 学校
                        :ARG1-of (s3l / 喜欢-01
                            :ARG0 s3p
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :ARG1 s3p
                :ARG2 (s3m / 痛苦-01
                    :ARG0 s3p
                    :degree (s3n2 / 更)
                    :aspect state)
                :aspect process))
        :aspect performance)
    :op2 (s3r / 加入-01
        :ARG0 s3p
        :ARG1 (s3s / 队伍
            :possessor (s3v / 考生
                :mod (s3w / event
                    :name (s3n3 / name :op1 "DSE"))))
        :mod (s3x / 重新)
        :temporal (s3y / date-entity
            :month 10
            :mod (s3z / 退-01
                :ARG1 (s3z2 / 暑气)
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 表示-01
        :ARG0 (s4p / individual-person
            :name (s4n1 / name :op1 "阿耀"))
        :temporal (s4c / 提到-01
            :ARG0 s4p
            :ARG1 (s4d / 原因
                :topic (s4e / 坚持-01
                    :ARG0 s4p
                    :aspect state))
            :aspect performance)
        :ARG1 (s4f / but-91
            :ARG1 (s4g / and
                :op1 (s4h / 鼓励-01
                    :ARG0 (s4r / 人
                        :quant (s4q / 许多)
                        :example (s4o / or
                            :op1 (s4t / 同学
                                :place (s4u / university
                                    :name (s4n2 / name :op1 "城大")))
                            :op2 (s4v / 朋友
                                :place (s4w / university
                                    :name (s4n3 / name :op1 "中大")))))
                    :ARG1 s4p
                    :degree (s4x / 莫大)
                    :aspect habitual)
                :op2 (s4i / 支持-01
                    :ARG0 s4r
                    :ARG1 s4p
                    :aspect habitual)
                :mod (s4y / 都))
            :ARG2 (s4j / 感到-01
                :ARG0 (s4k / 老师
                    :quant (s4l / 一些)
                    :era (s4m / 时代
                        :mod (s4z / 中学)))
                :ARG1 (s4n4 / and
                    :op1 (s4aa / 错愕-01
                        :ARG0 s4k
                        :aspect state)
                    :op2 (s4ab / 不解-00
                        :ARG0 s4k
                        :aspect state))
                :temporal (s4ac / 时
                    :op1 (s4ad / 听闻-01
                        :ARG0 s4k
                        :ARG1 (s4ae / 事
                            :mod (s4af / 此))
                        :aspect performance))
                :aspect state))
        :aspect performance)
    :op2 (s4q2 / 表示-01
        :ARG0 s4p
        :topic s4j
        :quote (s4hw / 好玩-01
            :ARG0 (s4ga / 游戏
                :quant (s4th / 这)
                :unit (s4ch / 场)
                :mod (s4rs / 人生))
            :condition (s4hv / have-91
                :ARG1 s4ga
                :ARG2 (s4dd / 大起大落)
                :mod (s4yo / 要)
                :aspect state)
            :mod (s4ca / 才)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 染疫-00
        :ARG0 (s5p / individual-person
            :name (s5n1 / name :op1 "阿耀"))
        :temporal (s5c / 年底
            :year 2022)
        :cause (s5e / 震荡-00
            :ARG1 (s5f / 疫情
                :mod (s5g / disease
                    :name (s5n2 / name :op1 "COVID-19")))
            :manner (s5h / 反复)
            :aspect process)
        :aspect performance)
    :op2 (s5d / 渡过-01
        :ARG0 s5p
        :ARG1 (s5i / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5j / government-organization
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5k / 不得不)
        :aspect performance)
    :op3 (s5l / 坚持-01
        :ARG0 s5p
        :ARG1 (s5m / 温书-01
            :ARG0 s5p
            :aspect activity)
        :mod (s5o / 仍然)
        :condition (s5q / 情况
            :mod (s5r / 只有)
            :topic (s5s / product
                :name (s5n5 / name :op1 "连花清瘟" :op2 "胶囊")))
        :aspect activity)
    :op4 (s5t / 康复-01
        :ARG0 s5p
        :temporal (s5u / 前
            :op1 (s5v / festival
                :name (s5n6 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 落下-03
        :ARG0 (s6p / person
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6c / identity-91
                :ARG2 (s6d / 编者
                    :mod (s6w / organization
                        :name (s6n1 / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6e / 工作
            :place s6w)
        :polarity -
        :degree (s6f / 一点)
        :mod (s6g / 也)
        :mod (s6j / 同时)
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6i / 压力)
            :aspect process)
        :aspect state)
    :op2 (s6k / 完成-01
        :ARG0 s6p
        :ARG1 (s6l / 计划
            :mod (s6m / 目标)
            :possessor s6p
            :topic (s6o / 专题
                :place (s6q / country
                    :name (s6n2 / name :op1 "美国"))))
        :manner (s6r / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7n1 / name :op1 "阿耀"))
        :ARG1 (s7c / and
            :op1 (s7d / 分卷
                :mod (s7e / 所有)
                :mod (s7f / 数学)
                :mod (s7g / event
                    :name (s7n2 / name :op1 "DSE"))
                :temporal (s7h / date-interval
                    :op1 (s7h1 / date-entity :year 1980)
                    :op2 (s7h2 / date-entity :year 2022)))
            :op2 (s7i / 分卷
                :mod (s7j / 所有)
                :mod (s7k / 化学)
                :mod (s7l / event
                    :name (s7n3 / name :op1 "DSE"))
                :temporal (s7m / date-interval
                    :op1 (s7m1 / date-entity :year 1984)
                    :op2 (s7m2 / date-entity :year 2022)))
            :op3 (s7o / 分卷
                :mod (s7q / 所有)
                :mod (s7r / 英文)
                :mod (s7s / event
                    :name (s7n4 / name :op1 "DSE"))
                :temporal (s7t / date-interval
                    :op1 (s7t1 / date-entity :year 2012)
                    :op2 (s7t2 / date-entity :year 2022))))
        :mod (s7u / 已经)
        :temporal (s7v / 到
            :op1 (s7w / date-entity
                :month 4
                :part-of (s7x / 初)))
        :aspect performance)
    :op2 (s7y / 做-01
        :ARG0 s7p
        :ARG1 (s7z / 试题
            :quant (s7aa / 大量)
            :mod (s7ab / 模拟))
        :mod (s7ac / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n1 / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :quote (s8c / have-reason-91
        :ARG1 (s8d / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8e / 事
                :quant (s8q / 一)
                :unit (s8u / 件)
                :mod (s8b / 坏))
            :polarity -
            :frequency (s8f / 有时)
            :aspect state)
        :ARG2 (s8g / 推动-01
            :ARG0 s8y
            :ARG1 (s8h / 人
                :quant (s8q2 / 一)
                :unit (s8u2 / 个))
            :ARG2 (s8i / and
                :op1 (s8j / 发挥-01
                    :ARG0 s8h
                    :ARG1 (s8k / 力
                        :possessor s8h
                        :mod (s8m / 所有))
                    :aspect process)
                :op2 (s8l / 爆发-01
                    :ARG0 s8h
                    :ARG1 (s8o / 小宇宙
                        :possessor s8h)
                    :aspect process))
            :mod (s8r / 只有)
            :mod (s8s / 才)
            :mod (s8t / 会)
            :aspect process))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1d)
               (s1d :contained s1k1)
               (document-creation-time :before s1v)
               (document-creation-time :before s1s)
               (document-creation-time :before s1g)
               (document-creation-time :before s1j)
               (document-creation-time :before s2a)
               (document-creation-time :before s2c)
               (document-creation-time :before s2d)
               (document-creation-time :before s2f)
               (document-creation-time :before s2g)
               (document-creation-time :before s2j)
               (s2j :before s2en)
               (document-creation-time :before s3b)
               (document-creation-time :before s3r)
               (document-creation-time :before s4b)
               (document-creation-time :before s4q2)
               (document-creation-time :before s4h)
               (document-creation-time :before s4j)
               (document-creation-time :before s4ad)
               (document-creation-time :overlap s4hw)
               (document-creation-time :before s5b)
               (document-creation-time :before s5d)
               (document-creation-time :before s5l)
               (document-creation-time :before s5t)
               (document-creation-time :before s6b)
               (document-creation-time :before s6k)
               (document-creation-time :before s7b)
               (document-creation-time :before s7y)
               (document-creation-time :before s8a)
               (document-creation-time :overlap s8d))
    :modal ((root :modal author)
            (author :full-affirmative s1k1)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1s)
            (author :full-affirmative s1r)
            (author :full-affirmative s1g)
            (author :full-affirmative s1j)
            (author :full-affirmative s1z)
            (author :full-affirmative s2a)
            (author :full-affirmative s2c)
            (author :full-negative s2d)
            (author :full-affirmative s2f)
            (author :full-negative s2i)
            (author :full-affirmative s2g)
            (author :full-affirmative s2r)
            (author :full-affirmative s2j)
            (author :full-affirmative s2tq)
            (author :full-affirmative s2ch)
            (author :full-affirmative s3b)
            (author :full-affirmative s3d)
            (author :full-negative s3j)
            (author :full-negative s3l)
            (author :full-affirmative s3g)
            (author :full-affirmative s3r)
            (author :full-affirmative s4b)
            (author :full-affirmative s4c)
            (author :full-affirmative s4h)
            (author :full-affirmative s4i)
            (author :full-affirmative s4j)
            (author :full-affirmative s4aa)
            (author :full-affirmative s4ab)
            (author :full-affirmative s4ad)
            (author :full-affirmative s4q2)
            (author :full-affirmative s4hw)
            (author :full-affirmative s5b)
            (author :full-affirmative s5d)
            (author :full-affirmative s5l)
            (author :full-affirmative s5m)
            (author :full-affirmative s5t)
            (author :full-negative s6b)
            (author :full-affirmative s6h)
            (author :full-affirmative s6k)
            (author :full-affirmative s7b)
            (author :full-affirmative s7y)
            (author :full-affirmative s8a)
            (author :full-negative s8d)
            (author :full-affirmative s8g)
            (author :full-affirmative s8j)
            (author :full-affirmative s8l))
    :coref ((s1k :same-entity s2p)
            (s1k :same-entity s3p)
            (s1k :same-entity s4p)
            (s1k :same-entity s5p)
            (s1k :same-entity s6p)
            (s1k :same-entity s7p)
            (s1k :same-entity s8p)
            (s1w :same-entity s2w)
            (s1w :same-entity s8w)
            (s1e :same-entity s2e)
            (s1e :same-entity s3w)
            (s1r :same-event s2ch)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; 开考-01 :temporal 今日; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 参加-01 :ARG1 考试; 参加-01 :aspect performance ... (31 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; 开考-00 :temporal 今日; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 一; 考生 :unit 位; 参加-01 :ARG0 考生 ... (33 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91 ... (30 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "（化名）"; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 thing; thing; thing :quant 一; thing :unit 科; event :part thing; event; event :name name; event :mod 去年; 入读-01 :ARG0 individual-person ... (51 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个; 痛苦-01 :cause 决定 ... (20 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 一; 决定-01 :unit 个 ... (31 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持; 支持; 给-01 :ARG2 他; 他 ... (29 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG3 提到-01; 提到-01 :ARG0 individual-person; 提到-01 :ARG1 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :reason 原因; 坚持-01 :aspect activity; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 person ... (66 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19; covid-19; 震荡-01 :mod 反复; 震荡-01 :aspect performance ... (16 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal 年底; 年底 :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :manner 反复; 震荡-00 :aspect activity; and :op2 渡过-01; 渡过-01 :ARG0 individual-person ... (19 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (5 more)
  you have, the gold does not: and :mod 同时; and :op1 落下-03; 落下-03; 落下-03 :polarity -; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG1 person; identity-91; identity-91 :ARG2 编者; 编者 :mod organization; organization; organization :name name ... (15 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :quant 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (45 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 推动-01 :ARG1 人; 人; 人 :quant 一 ... (16 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :quote have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :mod 有时 ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)); (提到-01(s4) :depends-on 表示-01(s4)) ... (24 more)
  you have, the gold does not: (document-creation-time :depends-on 今日(s1)); (今日(s1) :contained 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 参加-01(s1)); (document-creation-time :before 直言-01(s1)); (document-creation-time :overlap 大-01(s1)); (document-creation-time :before 重考-00(s1)); (document-creation-time :overlap 考入-01(s1)); (document-creation-time :overlap 推移-00(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 推移-00(s1)); (document-creation-time :before 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 希望-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 感兴趣-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 痛苦-01(s2)); (document-creation-time :before 下定-01(s2)); (document-creation-time :before 退学-01(s2)); (document-creation-time :before 重考-00(s2)); (document-creation-time :before 入学-00(s2)); (下定-01(s2) :before 入学-00(s2)); (author :full-affirmative 发挥-01(s2)) ... (81 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; 开考-01 :temporal 今日; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 参加-01 :ARG1 考试; 人 :mod 维基人 ... (30 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; 开考-00 :temporal 今日; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 and; and; and :op1 考生; 考生; 考生 :quant 一 ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91 ... (29 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 科; 科 :quant 一; event :part 科; event; event :name name; event :temporal 去年; 发挥-01 :mod 失常; 入读-01 :ARG0 individual-person; 入读-01 :ARG1 university; 希望-01 :ARG1 university ... (46 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个; 痛苦-01 :cause 决定 ... (19 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :ARG0 individual-person; 决定-01 :quant 一 ... (30 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG1 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持 ... (30 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :temporal 提到-01; 提到-01 :ARG0 individual-person; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-01; 鼓励-01 ... (55 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19; covid-19; 震荡-01 :mod 反复; 震荡-01 :aspect performance ... (16 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal 年底; 年底 :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :manner 反复; 震荡-00 :aspect process; and :op2 渡过-01; 渡过-01 :ARG0 individual-person ... (16 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (5 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG1 person; identity-91; identity-91 :ARG2 编者; 编者 :mod organization; organization; organization :name name; name :op1 "维基百科"; identity-91 :aspect state ... (15 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (45 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 他 :possessor 力; 他 ... (11 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :quote have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :polarity -; identity-91 :frequency 有时 ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 痛苦-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 读-01(s3)) ... (29 more)
  you have, the gold does not: (document-creation-time :depends-on 今日(s1)); (今日(s1) :contained 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (document-creation-time :before 大-01(s1)); (document-creation-time :before 坚定-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 大-01(s1)); (document-creation-time :before 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 下定-01(s2)); (下定-01(s2) :before 入学-00(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定-01(s2)); (author :full-affirmative 重考-00(s2)); (考生(s1) :same-entity individual-person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (event(s1) :same-entity event(s2)); (重考-00(s1) :same-event 重考-00(s2)); (document-creation-time :before 直言-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-negative 喜欢-01(s3)); (author :full-negative 喜欢-01(s3)) ... (37 more)

## Practice document 4 (zh-t0016)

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
    :snt1 (s1a2 / and
        :op1 (s1z / 重创-01
            :ARG0 (s1b / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1h / country-region
                    :name (s1n1 / name :op1 "香港"))
                :op2 (s1s / city
                    :name (s1n2 / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1c / 出现-01
            :ARG0 (s1d / 地
                :quant (s1q / 多))
            :ARG1 (s1a4 / and
                :op1 (s1j / 浸-01
                    :ARG2 (s1w / 水)
                    :aspect process)
                :op2 (s1k / 倾泻-01
                    :ARG1 (s1m / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a5 / and
        :op1 (s1e / 启动-01
            :ARG0 s1h
            :ARG1 (s1f / 情况
                :mod (s1g / 极端)
                :duration (s1t / temporal-quantity
                    :quant 16
                    :unit (s1u / 小时)))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1y / 当局)
            :ARG1 (s1r / 雨势)
            :ARG2 (s1v / 遇-01
                :aspect habitual
                :frequency (s1ra / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1t2 / temporal-quantity
                        :quant 500
                        :unit (s1u2 / 年))))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2j / 降-01
        :ARG1 (s2b / 暴雨)
        :place (s2q / 区
            :mod (s2g / 各)
            :part-of (s2h / country-region
                :name (s2n / name :op1 "香港")))
        :temporal (s2qi / 起
            :op1 (s2d / date-entity :day 7))
        :mod (s2p / 普遍)
        :cause (s2y / 影响-01
            :ARG0 (s2c / 云带
                :mod (s2r / 残留-01 :aspect state)
                :part-of (s2s / natural-disaster
                    :name (s2n2 / name :op1 "风暴" :op2 "海葵")))
            :ARG1 s2q
            :aspect state)
        :aspect activity)
    :op2 (s2k / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2dt / 大堂
                :part-of (s2z / station
                    :name (s2n3 / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2yt / 月台
                :part-of s2z))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / building
            :name (s3n / name :op1 "黄大仙" :op2 "中心")
            :ARG1-of (s3l / 邻近-01
                :ARG2 (s3m / 地铁站)
                :aspect state))
        :ARG2 (s3z / 重灾区
            :mod (s3o / 另)
            :quant (s3q / 一)
            :unit (s3u / 个))
        :aspect state)
    :op2 (s3j / 淹没-01
        :ARG1 (s3r / 餐厅
            :place (s3d / 底层
                :mod (s3g / 地下)))
        :temporal (s3dt / date-entity :day 8)
        :aspect performance)
    :op3 (s3k / 浸泡-01
        :ARG0 (s3f / 洪水)
        :ARG1 (s3e / 电梯
            :mod (s3s / 扶手))
        :aspect activity)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3y / 杂物
            :ARG2-of (s3in / include-91
                :ARG1 (s3b / and
                    :op1 (s3t / 桌椅)
                    :op2 (s3dd / 等))))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 暂停-01
        :ARG1 (s4s / 服务
            :mod (s4b2 / and
                :op1 (s4b / 巴士)
                :op2 (s4d / 电车))
            :quant (s4q / 所有
                :mod (s4j / 几乎))
            :place (s4h / country-region
                :name (s4n / name :op1 "香港")))
        :mod (s4du / 都)
        :duration (s4t / temporal-quantity
            :quant (s4sh / 数)
            :unit (s4u / 小时))
        :temporal (s4zh / 直至
            :op1 (s4dd / date-entity
                :dayperiod (s4x / 下午)))
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4s
        :aspect performance)
    :op3 (s4g / 关闭-01
        :ARG1 (s4p / 站点
            :quant (s4m / 多)
            :unit (s4gm / 个)
            :part-of (s4o / organization
                :name (s4n2 / name :op1 "港铁")))
        :mod (s4xy / 需要)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name :op1 "天文台")
            :mod (s5q / 气象))
        :ARG1 (s5x / 信号
            :mod (s5w / 警告)
            :mod (s5b / 暴雨)
            :mod (s5l / and
                :op1 (s5y / 黄色)
                :op2 (s5r / 红色)
                :op3 (s5j / 级别
                    :mod (s5k / 黑色)
                    :ARG1-of (s5d / have-degree-91
                        :ARG2 (s5g / 高)
                        :ARG3 (s5z / 最)))))
        :temporal (s5ne / 内
            :op1 (s5t / temporal-quantity
                :quant 2
                :unit (s5u / 小时)))
        :manner (s5m / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5h / natural-disaster
            :name (s5n2 / name :op1 "黑雨"))
        :ARG2 (s5t2 / temporal-quantity
            :quant (s5qq / 16
                :mod (s5c / 超过))
            :unit (s5u2 / 小时))
        :mod (s5yi / 一共)
        :aspect activity))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6s / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6q / 情况
                :mod (s6j / 极端))
            :mod (s6y / 又)
            :mod (s6f / 首次)
            :aspect performance)
        :op2 (s6t / 停课-00
            :ARG0 (s6x / 学校
                :place (s6h / 港
                    :mod (s6al / 全)))
            :aspect performance)
        :op3 (s6w / 上班-01
            :polarity -
            :ARG0 (s6p / 上班族
                :quant (s6d / 大部分))
            :mod (s6xu / 无需)
            :aspect activity))
    :snt2 (s6c / and
        :op1 (s6z / 指-02
            :ARG0 (s6m / government-organization
                :name (s6n / name :op1 "医管局")
                :ARG1-of (s6i / identity-91
                    :ARG2 (s6o / 机构
                        :mod (s6pu / 公立)
                        :mod (s6yl / 医疗))
                    :aspect state))
            :ARG1 (s6e / and
                :op1 (s6r / 受伤-01
                    :ARG0 (s6hq / have-quant-91
                        :ARG2 110
                        :unit (s6ren / 人))
                    :temporal (s6dt / date-entity
                        :weekday (s6wd / 星期五)
                        :dayperiod (s6dp / 下午))
                    :place (s6bu / 暴雨)
                    :aspect performance)
                :op2 (s6sy / 送院-00
                    :ARG1 s6hq
                    :aspect performance)
                :op3 (s6yz / 严重-01
                    :ARG0 (s6qk / 情况
                        :possessor (s6hq2 / have-quant-91
                            :ARG2 (s6si / 四)
                            :unit (s6ren2 / 人)))
                    :aspect state))
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7a / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name :op1 "天文台"))
    :ARG1 (s7r / 雨量
        :quant 158.1
        :unit (s7u / 毫米)
        :mod (s7x / 小时
            :quant (s7e / 每))
        :ARG1-of (s7d / have-degree-91
            :ARG2 (s7g / 高)
            :ARG3 (s7z / 最)
            :range (s7y / 以来
                :op1 (s7k / 纪录
                    :temporal (s7dy / date-entity :year 1884)))))
    :temporal (s7i / date-interval
        :op1 (s7d1 / date-entity
            :weekday (s7w / 星期四)
            :dayperiod (s7p / 晚)
            :time 11h)
        :op2 (s7d2 / date-entity
            :dayperiod (s7m / 午夜)))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8z / 影响-01
        :ARG0 (s8b / 暴雨)
        :ARG1 (s8s / city
            :name (s8n / name :op1 "深圳")
            :ARG1-of (s8g / 隔-01
                :ARG2 (s8h / 河
                    :quant (s8q / 一))
                :aspect state))
        :mod (s8t / 同样)
        :aspect state)
    :op2 (s8y / 遭遇-01
        :ARG0 (s8c / 出入口
            :part-of (s8f / station
                :name (s8n2 / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8w / 位于-01
                    :ARG1 (s8l / city-district
                        :name (s8n3 / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8j / 浸-01
            :ARG2 (s8x / 水)
            :aspect process)
        :mod (s8t2 / 同样)
        :aspect performance)
    :op3 (s8k / 困-01
        :ARG1 (s8hq / have-quant-91
            :ARG2 (s8yu / 一百
                :mod (s8yy / 约))
            :unit (s8r / 人))
        :place (s8nei / 内
            :op1 s8f)
        :aspect state)
    :op4 (s8l2 / 停驶-01
        :ARG1 (s8e / 列车
            :ARG1-of (s8kw / 开往-01
                :source s8s
                :goal (s8d / 地
                    :quant (s8dd / 多))
                :aspect process))
        :mod (s8yao / 要)
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / 录得-01
    :ARG1 (s9r / 降雨量
        :quant 465.5
        :unit (s9u / 毫米)
        :duration (s9t / temporal-quantity
            :quant 12
            :unit (s9h / 小时))
        :ARG1-of (s9d / have-degree-91
            :ARG2 (s9g / 高)
            :ARG3 (s9x / 新)
            :range (s9y / 以来
                :op1 (s9k / 纪录))))
    :temporal (s9dt / date-entity :day 8)
    :place (s9p / 当地)
    :mod (s9m / 同样)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10s / city
        :name (s10n / name :op1 "深圳"))
    :temporal (s10d / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10m / 午夜))
    :ARG1 (s10c / consecutive
        :op1 (s10p / 排洪-01
            :ARG1-of (s10k / 开始-01
                :aspect performance)
            :temporal (s10d2 / date-entity :time 0h15m)
            :mod (s10h / 会)
            :aspect activity)
        :op2 (s10j / 加大-01
            :ARG1 (s10l / 流量
                :mod (s10p2 / 排洪-01
                    :aspect process))
            :temporal (s10ho / 后
                :op1 (s10t / temporal-quantity
                    :quant 3
                    :unit (s10u / 小时)))
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name :op1 "港府"))
        :ARG1 (s11p / 排洪-01
            :temporal (s11d2 / date-entity :time 0h)
            :aspect process)
        :temporal (s11d / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11z / 指-02
        :ARG0 (s11o / 官员)
        :ARG1 (s11b / and
            :op1 (s11j / 接获-01
                :ARG0 s11o
                :ARG1 (s11t / 通知
                    :source (s11s / city
                        :name (s11n2 / name :op1 "深圳")))
                :manner (s11ti / 提早-01
                    :extent (s11q / temporal-quantity
                        :quant 45
                        :unit (s11u / 分钟))
                    :aspect performance)
                :aspect performance)
            :op2 (s11l / 联络-01
                :ARG0 s11o
                :ARG1 (s11bu / 部门
                    :quant (s11ge / 各))
                :purpose (s11zb / 准备-01
                    :aspect process)
                :aspect performance))
        :aspect performance)
    :op3 (s11r / 表示-01
        :ARG0 s11o
        :ARG1 (s11x / 关系-01
            :polarity -
            :ARG1 (s11w / 浸-01
                :ARG2 (s11wa / 水)
                :place (s11qu / 区
                    :quant (s11dd / 多))
                :aspect process)
            :ARG2 s11p
            :mod (s11zj / 直接)
            :mod (s11sj / 似乎)
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12g / government-organization
            :name (s12n / name :op1 "港府"))
        :ARG1 (s12r / 雨势
            :possessor (s12h / country-region
                :name (s12n2 / name :op1 "香港")))
        :ARG2 (s12v / 遇-01
            :aspect habitual
            :frequency (s12ra / rate-entity-91
                :ARG1 1
                :ARG3 (s12t / temporal-quantity
                    :quant 500
                    :unit (s12u / 年))))
        :aspect performance)
    :op2 (s12p / 概率
        :quant (s12q / 千分之二)
        :topic (s12d / 达到-01
            :ARG0 (s12y / 雨势
                :mod (s12ci / 如此))
            :frequency (s12rb / rate-entity-91
                :ARG1 1
                :ARG2 (s12t2 / temporal-quantity
                    :quant 1
                    :unit (s12u2 / 年)))
            :manner (s12an / 按照
                :op1 (s12ji / 记载
                    :mod (s12gu / 过往)
                    :topic (s12yl / 雨量)))
            :aspect habitual))
    :op3 (s12ying / 应对-01
        :mod (s12nan / 难)
        :manner (s12ti / 提早-01
            :extent (s12da / 大幅)
            :aspect performance)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13p / individual-person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-92
            :ARG2 (s13o / organization
                :name (s13n2 / name :op1 "政务司"))
            :ARG3 (s13si / 司长)))
    :quote (s13a / and
        :op1 (s13b / 大-01
            :ARG0 (s13r / 雨势)
            :degree (s13d / 非常
                :mod (s13d2 / 非常))
            :topic (s13y / 雨
                :quant (s13z / 这)
                :unit (s13c / 场))
            :aspect state)
        :op2 (s13v / 遇-01
            :aspect habitual
            :frequency (s13ra / rate-entity-91
                :ARG1 1
                :ARG3 (s13t2 / temporal-quantity
                    :quant 500
                    :unit (s13u2 / 年)))
            :ARG1-of (s13t / 提及-01
                :ARG0 (s13tx / 同事)
                :aspect performance))
        :op3 (s13u / and
            :op1 (s13e / 大-01
                :ARG0 s13y
                :aspect state)
            :op2 (s13tu / 突然-01
                :ARG0 s13y
                :aspect state))
        :op4 (s13x / have-reason-91
            :ARG1 (s13yy / 预告-01
                :ARG0 (s13w / person
                    :refer-person 1st
                    :refer-number plural)
                :mod (s13wf / 无法)
                :manner (s13ti / 提早-01
                    :extent (s13da / 大幅)
                    :manner (s13r2 / 般
                        :op1 (s13ya / 应对-01
                            :ARG1 (s13tf / natural-disaster
                                :name (s13n3 / name :op1 "台风" :op2 "苏拉"))
                            :temporal (s13zq / 之前)
                            :aspect performance))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s13lo / 低-01
                :ARG0 (s13cd / 程度
                    :mod (s13kc / 预测-01
                        :mod (s13ke / 可)))
                :degree (s13he / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / and
        :op1 (s14c / 宣布-01
            :ARG0 (s14g / 政府)
            :ARG1 (s14d / 启动-01
                :ARG0 s14g
                :ARG1 (s14e / 状况
                    :mod (s14f / 极端))
                :aspect performance)
            :temporal (s14t / date-entity
                :dayperiod (s14q / 清晨)
                :time 5h30m)
            :aspect performance)
        :op2 (s14but / but-91
            :ARG1 (s14h / 要求-01
                :ARG0 s14g
                :ARG1 (s14i / 停课-00
                    :ARG0 (s14j / 学校
                        :quant (s14k / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14l / 呼吁-01
                :ARG0 s14g
                :ARG1 (s14m / 雇主)
                :ARG2 (s14n / 参考-01
                    :ARG0 s14m
                    :ARG1 (s14o / 情况
                        :mod (s14p / 台风))
                    :purpose (s14r / 安排-01
                        :mod (s14s / 弹性)
                        :topic (s14u / 工作)
                        :aspect process)
                    :aspect process)
                :mod (s14v / 只)
                :aspect performance))
        :op3 (s14w / 发出-01
            :ARG0 s14g
            :ARG1 (s14x / 指引
                :topic (s14y / 要求-01
                    :polarity -
                    :mod (s14z / 应)
                    :ARG0 s14g
                    :ARG1 (s14aa / 返回-01
                        :ARG0 (s14ab / 雇员
                            :mod (s14ac / 外
                                :op1 (s14ad / 人员
                                    :mod (s14ae / 必要))))
                        :ARG1 (s14af / 地点
                            :mod (s14ag / 工作))
                        :aspect performance)
                    :aspect performance))
            :mod (s14ah / 另)
            :mod (s14ai / 才)
            :temporal (s14aj / date-entity
                :dayperiod (s14ak / 早上)
                :time 7h)
            :aspect performance))
    :snt2 (s14bb / and
        :op1 (s14al / 解释-01
            :ARG0 (s14am / 当局)
            :ARG1 (s14an / identity-91
                :ARG1 s14x
                :ARG2 (s14ao / 资料
                    :mod (s14ap / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14aq / 指-02
            :ARG0 s14am
            :ARG1 (s14ar / 行之有效-01
                :ARG0 (s14as / 机制)
                :aspect state)
            :aspect performance)
        :op3 (s14at / 回应-01
            :polarity -
            :ARG0 s14am
            :ARG1 (s14av / 要求-01
                :polarity -
                :cause (s14aw / umr-unknown)
                :manner (s14ax / 一并)
                :temporal (s14ay / 启动-01
                    :ARG1 (s14az / 情况
                        :mod (s14ba / 极端))
                    :aspect performance)
                :aspect performance)
            :manner (s14bc / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15u / 使用-01
        :polarity -
        :ARG1 (s15x / 系统
            :mod (s15j / 紧急)
            :mod (s15d / 短讯)
            :ARG1-of (s15b / 搭建-01
                :instrument (s15m / monetary-quantity
                    :quant "一亿五千万"
                    :unit (s15h / 港元))
                :aspect performance))
        :place (s15r / 暴雨)
        :aspect performance)
    :op2 (s15s / 说-01
        :ARG0 (s15p / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15o / have-org-role-92
                :ARG2 (s15g / organization
                    :name (s15n2 / name :op1 "政务司"))
                :ARG3 (s15si / 司长
                    :mod (s15fu / 副))))
        :quote (s15c / 认为-01
            :ARG0 (s15w / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15hr / have-reason-91
                :ARG1 (s15f / 发信-00
                    :polarity -
                    :mod (s15bi / 必要)
                    :ARG0 s15w
                    :instrument s15x
                    :purpose (s15gz / 告知-01
                        :ARG0 s15w
                        :ARG2 (s15sm / 市民)
                        :ARG1 (s15qk / 情况
                            :mod (s15mx / 明显)
                            :degree (s15rc / 如此))
                        :aspect performance)
                    :aspect performance)
                :ARG2 (s15z / 知道-01
                    :ARG0 (s15gg / 公众
                        :quant (s15sy / 所有)
                        :mod (s15qx / 清醒))
                    :mod (s15du / 都)
                    :ARG1 (s15xb / 下-05
                        :ARG0 s15r
                        :aspect process)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1z)
               (document-creation-time :before s1c)
               (document-creation-time :before s1e)
               (document-creation-time :before s1x)
               (present-reference :overlap s1v)
               (document-creation-time :before s2j)
               (document-creation-time :before s2k)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3j)
               (document-creation-time :before s3k)
               (document-creation-time :before s3p)
               (document-creation-time :before s4z)
               (document-creation-time :before s4r)
               (document-creation-time :before s4g)
               (s4z :before s4r)
               (document-creation-time :before s5f)
               (document-creation-time :before s5v)
               (document-creation-time :before s6s)
               (document-creation-time :before s6t)
               (document-creation-time :before s6w)
               (document-creation-time :before s6z)
               (document-creation-time :before s6r)
               (document-creation-time :before s6sy)
               (document-creation-time :before s6yz)
               (document-creation-time :before s7a)
               (document-creation-time :before s8z)
               (document-creation-time :before s8y)
               (document-creation-time :before s8k)
               (document-creation-time :before s8l2)
               (document-creation-time :before s9a)
               (document-creation-time :before s10a)
               (document-creation-time :before s10p)
               (document-creation-time :before s10j)
               (s10p :before s10j)
               (document-creation-time :before s11y)
               (document-creation-time :before s11z)
               (document-creation-time :before s11j)
               (document-creation-time :before s11l)
               (document-creation-time :before s11r)
               (document-creation-time :before s12x)
               (present-reference :overlap s12v)
               (document-creation-time :before s12ying)
               (document-creation-time :before s13s)
               (document-creation-time :before s13b)
               (present-reference :overlap s13v)
               (document-creation-time :before s13yy)
               (document-creation-time :before s14c)
               (document-creation-time :before s14d)
               (document-creation-time :before s14h)
               (document-creation-time :before s14l)
               (document-creation-time :before s14w)
               (document-creation-time :before s14y)
               (document-creation-time :before s14al)
               (document-creation-time :before s14aq)
               (document-creation-time :before s14at)
               (document-creation-time :before s15u)
               (document-creation-time :before s15s)
               (document-creation-time :before s15c)
               (document-creation-time :before s15f)
               (document-creation-time :before s15z))
    :modal ((root :modal author)
            (author :full-affirmative s1z)
            (author :full-affirmative s1c)
            (author :full-affirmative s1e)
            (author :full-affirmative s1x)
            (author :full-affirmative s1v)
            (author :full-affirmative s2j)
            (author :full-affirmative s2k)
            (author :full-affirmative s3i)
            (author :full-affirmative s3j)
            (author :full-affirmative s3k)
            (author :full-affirmative s3p)
            (author :full-affirmative s4z)
            (author :full-affirmative s4r)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5v)
            (author :full-affirmative s6s)
            (author :full-affirmative s6t)
            (author :full-negative s6w)
            (author :full-affirmative s6z)
            (author :full-affirmative s6r)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6yz)
            (author :full-affirmative s7a)
            (author :full-affirmative s8z)
            (author :full-affirmative s8y)
            (author :full-affirmative s8k)
            (author :full-affirmative s8l2)
            (author :full-affirmative s9a)
            (author :full-affirmative s10a)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s11y)
            (author :full-affirmative s11z)
            (author :full-affirmative s11j)
            (author :full-affirmative s11l)
            (author :full-affirmative s11r)
            (author :full-negative s11x)
            (author :full-affirmative s12x)
            (author :full-affirmative s12v)
            (author :partial-negative s12ying)
            (author :full-affirmative s13s)
            (author :full-affirmative s13b)
            (author :full-affirmative s13v)
            (author :full-affirmative s13e)
            (author :full-affirmative s13tu)
            (author :full-negative s13yy)
            (author :full-affirmative s13lo)
            (author :full-affirmative s14c)
            (author :full-affirmative s14d)
            (author :full-affirmative s14h)
            (author :full-affirmative s14l)
            (author :full-affirmative s14w)
            (author :full-negative s14y)
            (author :full-affirmative s14al)
            (author :full-affirmative s14aq)
            (author :full-affirmative s14ar)
            (author :full-negative s14at)
            (author :full-negative s15u)
            (author :full-affirmative s15s)
            (author :full-affirmative s15c)
            (author :full-negative s15f)
            (author :full-affirmative s15z))
    :coref ((s1h :same-entity s2h)
            (s1h :same-entity s4h)
            (s1h :same-entity s12h)
            (s1s :same-entity s8s)
            (s1s :same-entity s10s)
            (s1s :same-entity s11s)
            (s1r :same-entity s12r)
            (s1r :same-entity s13r)
            (s1v :same-event s12v)
            (s1v :same-event s13v)
            (s5o :same-entity s7o)
            (s11g :same-entity s12g)
            (s1b :same-entity s2b)
            (s14d :same-event s14ay)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1b / and
        :op1 (s1c / 重创-01
            :ARG0 (s1d / 暴雨)
            :ARG1 (s1e / and
                :op1 (s1f / country-region
                    :name (s1g / name :op1 "香港"))
                :op2 (s1h / city
                    :name (s1i / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1j / 出现-01
            :ARG0 (s1k / 多地)
            :ARG1 (s1l / and
                :op1 (s1m / 浸-01
                    :ARG2 (s1n / 水)
                    :aspect process)
                :op2 (s1o / 倾泻-01
                    :ARG1 (s1p / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1q / and
        :op1 (s1r / 启动-01
            :ARG0 s1f
            :ARG1 (s1s / 情况
                :mod (s1t / 极端)
                :duration (s1u / temporal-quantity
                    :quant 16
                    :unit (s1v / 小时)))
            :aspect performance)
        :op2 (s1w / 形容-03
            :ARG0 (s1x / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1z / 遇-01
                :aspect habitual
                :frequency (s1z2 / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1z3 / temporal-quantity
                        :quant 500
                        :unit (s1z4 / 年))))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-01
        :ARG1 (s2c / 暴雨)
        :place (s2d / 各区
            :part-of (s2e / country-region
                :name (s2f / name :op1 "香港")))
        :temporal (s2g / 起
            :op1 (s2h / date-entity :day 7))
        :mod (s2i / 普遍)
        :cause (s2j / 影响-01
            :ARG0 (s2k / 云带
                :mod (s2l / 残留)
                :part-of (s2m / natural-disaster
                    :mod (s2n / 风暴)
                    :name (s2o / name :op1 "海葵")))
            :ARG1 s2d
            :aspect process)
        :aspect activity)
    :op2 (s2p / 涌入-01
        :ARG0 (s2q / 洪水)
        :ARG1 (s2r / and
            :op1 (s2s / 大堂)
            :op2 (s2t / 月台)
            :part-of (s2u / station
                :name (s2v / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3e / 邻近-01
                :ARG1 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant (s3i / 一)
            :unit (s3j / 个))
        :aspect state)
    :op2 (s3k / 淹没-01
        :ARG1 (s3l / 餐厅
            :part-of (s3m / 底层
                :mod (s3n / 地下)))
        :temporal (s3o / date-entity :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3q / 洪水)
        :ARG1 (s3r / 电梯
            :mod (s3s / 扶手))
        :aspect activity)
    :op4 (s3t / 漂浮-01
        :ARG0 (s3u / 杂物
            :ARG2-of (s3v / include-91
                :ARG1 (s3w / and
                    :op1 (s3x / 桌椅)
                    :op2 (s3y / 等))))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有
                :mod (s4h / 几乎))
            :place (s4i / country-region
                :name (s4j / name :op1 "香港")))
        :mod (s4k / 都)
        :duration (s4l / temporal-quantity
            :quant (s4m / 数)
            :unit (s4n / 小时))
        :temporal (s4o / 直至
            :op1 (s4p / 下午))
        :aspect performance)
    :op2 (s4q / 恢复-01
        :ARG0 s4c
        :aspect performance)
    :op3 (s4r / 需要-04
        :ARG0 (s4s / 站点
            :quant (s4t / 多个)
            :possessor (s4u / company
                :name (s4v / name :op1 "港铁")))
        :ARG1 (s4w / 关闭-01
            :ARG1 s4s
            :aspect process)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / organization
            :name (s5d / name :op1 "天文台")
            :ARG1-of (s5e / identity-91
                :ARG2 (s5f / 机构
                    :mod (s5g / 气象))))
        :ARG1 (s5h / 信号
            :mod (s5i / 警告)
            :mod (s5j / 暴雨)
            :mod (s5k / and
                :op1 (s5l / 黄色)
                :op2 (s5m / 红色)
                :op3 (s5n / 级别
                    :mod (s5o / 黑色)
                    :ARG1-of (s5p / have-degree-91
                        :ARG2 (s5q / 高)
                        :ARG3 (s5r / 最)))))
        :duration (s5s / temporal-quantity
            :quant 2
            :unit (s5t / 小时))
        :manner (s5u / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5w / natural-disaster
            :name (s5x / name :op1 "黑雨"))
        :ARG2 (s5y / temporal-quantity
            :quant (s5z / 16
                :mod (s5z2 / 超过))
            :unit (s5z3 / 小时))
        :mod (s5z4 / 一共)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6c / 启动-01
            :ARG0 (s6d / 政府)
            :ARG1 (s6e / 情况
                :mod (s6f / 极端))
            :mod (s6g / 又)
            :mod (s6h / 首次)
            :aspect performance)
        :op2 (s6i / 停课-01
            :ARG0 (s6j / 学校
                :place (s6k / 港
                    :mod (s6l / 全)))
            :aspect performance)
        :op3 (s6m / 上班-01
            :polarity -
            :ARG0 (s6n / 上班族
                :quant (s6o / 大部分))
            :aspect state))
    :snt2 (s6p / and
        :op1 (s6q / 指-02
            :ARG0 (s6r / government-organization
                :name (s6s / name :op1 "医管局")
                :ARG1-of (s6t / identity-91
                    :ARG2 (s6u / 机构
                        :mod (s6v / 公立)
                        :mod (s6w / 医疗))))
            :ARG1 (s6x / and
                :op1 (s6y / 受伤-01
                    :ARG0 (s6z / have-quant-91
                        :ARG2 110
                        :unit (s6a2 / 人))
                    :place (s6b2 / 暴雨)
                    :temporal (s6c2 / date-entity
                        :weekday (s6d2 / 星期五)
                        :dayperiod (s6e2 / 下午))
                    :aspect performance)
                :op2 (s6f2 / 送院-00
                    :ARG1 s6z
                    :aspect performance))
            :aspect performance)
        :op2 (s6g2 / 严重-01
            :ARG0 (s6h2 / 情况
                :possessor (s6i2 / have-quant-91
                    :ARG2 (s6j2 / 四)
                    :unit (s6k2 / 人)))
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7a / 录得-01
    :ARG0 (s7b / organization
        :name (s7c / name :op1 "天文台"))
    :ARG1 (s7d / 雨量
        :quant 158.1
        :unit (s7e / 毫米)
        :mod (s7f / 小时
            :mod (s7g / 每))
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7i / 高)
            :ARG3 (s7j / 最)
            :range (s7k / 以来
                :op1 (s7l / 纪录
                    :time (s7m / date-entity :year 1884)))))
    :temporal (s7n / 至
        :op1 (s7o / date-entity
            :weekday (s7p / 星期四)
            :dayperiod (s7q / 晚)
            :time 23h00m)
        :op2 (s7r / 午夜))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-01
                :ARG2 (s8g / 河
                    :quant (s8h / 一))
                :aspect state))
        :mod (s8i / 同样)
        :aspect performance)
    :op2 (s8j / 遭遇-01
        :ARG0 (s8k / 出入口
            :part-of (s8l / station
                :name (s8m / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8n / 位于-01
                    :ARG1 (s8o / city-district
                        :name (s8p / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8q / 浸-01
            :ARG2 (s8r / 水)
            :aspect process)
        :mod (s8s / 同样)
        :aspect performance)
    :op3 (s8t / 困-01
        :ARG1 (s8u / have-quant-91
            :ARG2 (s8v / 一百
                :mod (s8w / 约))
            :unit (s8x / 人))
        :place (s8y / 站内)
        :aspect state)
    :op4 (s8z / 停驶-00
        :ARG0 (s8a2 / 列车
            :ARG1-of (s8b2 / 开往-01
                :ARG2 (s8c2 / 地
                    :quant (s8d2 / 多))
                :source s8d))
        :mod (s8e2 / 要)
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / 录得-01
    :ARG1 (s9b / 降雨量
        :quant 465.5
        :unit (s9c / 毫米)
        :duration (s9d / temporal-quantity
            :quant 12
            :unit (s9e / 小时))
        :place (s9f / 当地)
        :ARG1-of (s9g / have-degree-91
            :ARG2 (s9h / 高)
            :ARG3 (s9i / 新)
            :range (s9j / 以来
                :op1 (s9k / 纪录))))
    :temporal (s9l / date-entity :day 8)
    :mod (s9m / 同样)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / and
        :op1 (s10e / 排洪-01
            :ARG0 s10b
            :ARG1-of (s10f / 开始-01
                :aspect performance)
            :temporal (s10g / date-entity :time 0h15m)
            :aspect process)
        :op2 (s10h / 加大-01
            :ARG0 s10b
            :ARG1 (s10i / 流量
                :mod (s10j / 排洪-01
                    :aspect process))
            :temporal (s10k / 后
                :op1 (s10l / temporal-quantity
                    :quant 3
                    :unit (s10m / 小时)))
            :aspect process))
    :temporal (s10n / date-entity
        :weekday (s10o / 星期五)
        :dayperiod (s10p / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-01
            :temporal (s11f / date-entity :time 0h)
            :aspect process)
        :temporal (s11g / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11h / 指-02
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 接获-01
                :ARG0 s11c
                :ARG1 (s11l / 通知-01
                    :ARG0 (s11m / city
                        :name (s11n / name :op1 "深圳")))
                :manner (s11o / 提早-01
                    :extent (s11p / temporal-quantity
                        :quant 45
                        :unit (s11q / 分钟)))
                :aspect performance)
            :op2 (s11r / 联络-01
                :ARG0 s11c
                :ARG1 (s11s / 部门
                    :mod (s11t / 各))
                :ARG2 (s11u / 准备-01
                    :aspect process)
                :aspect performance))
        :aspect performance)
    :op3 (s11v / 表示-01
        :ARG0 s11i
        :ARG1 (s11w / 关系-01
            :polarity -
            :ARG1 (s11x / 浸-01
                :ARG2 (s11y / 水)
                :place (s11z / 多区)
                :aspect process)
            :ARG2 (s11a2 / 排洪-01
                :aspect process)
            :mod (s11b2 / 直接)
            :mod (s11c2 / 似乎)
            :aspect state)
        :mod (s11d2 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 雨势
            :possessor (s12f / country-region
                :name (s12g / name :op1 "香港")))
        :ARG2 (s12h / 遇-01
            :aspect habitual
            :frequency (s12i / rate-entity-91
                :ARG1 1
                :ARG3 (s12j / temporal-quantity
                    :quant 500
                    :unit (s12k / 年))))
        :aspect performance)
    :op2 (s12l / 概率
        :quant (s12m / 千分之二)
        :mod (s12n / 达到-01
            :ARG1 (s12o / 雨势
                :mod (s12p / 如此))
            :frequency (s12q / rate-entity-91
                :ARG1 1
                :ARG2 (s12r / temporal-quantity
                    :quant 1
                    :unit (s12s / 年)))
            :manner (s12t / 按照
                :op1 (s12u / 雨量
                    :mod (s12v / 记载)
                    :mod (s12w / 过往)))
            :aspect state))
    :op3 (s12x / 应对-01
        :mod (s12y / 难以)
        :manner (s12z / 提早-01
            :extent (s12a2 / 大幅))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :quote (s13h / have-reason-91
        :ARG1 (s13i / 预告-01
            :ARG0 (s13j / person
                :refer-person 1st
                :refer-number plural)
            :mod (s13k / 无法)
            :manner (s13l / and
                :op1 (s13m / 提早-01
                    :extent (s13n / 大幅))
                :op2 (s13o / 如
                    :op1 (s13p / 应对-01
                        :ARG1 (s13q / natural-disaster
                            :mod (s13r / 之前)
                            :name (s13s / name :op1 "台风" :op2 "苏拉")))))
            :aspect process)
        :ARG2 (s13t / and
            :op1 (s13u / 大-01
                :ARG1 (s13v / 雨势)
                :degree (s13w / and
                    :op1 (s13x / 非常)
                    :op2 (s13y / 非常))
                :topic (s13z / 雨
                    :mod (s13a2 / 大)
                    :quant (s13b2 / 这)
                    :unit (s13c2 / 场))
                :aspect state)
            :op2 (s13d2 / 提及-01
                :ARG0 (s13e2 / 同事)
                :ARG1 (s13f2 / identity-91
                    :ARG1 (s13g2 / thing
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG2 (s13h2 / 遇-01
                        :aspect habitual
                        :frequency (s13i2 / rate-entity-91
                            :ARG1 1
                            :ARG3 (s13j2 / temporal-quantity
                                :quant 500
                                :unit (s13k2 / 年))))
                    :aspect state)
                :aspect performance)
            :op3 (s13l2 / and
                :op1 (s13m2 / 大-01
                    :ARG1 (s13n2 / 雨)
                    :aspect state)
                :op2 (s13o2 / 突然-01
                    :ARG1 s13n2
                    :aspect state))
            :op4 (s13p2 / 低-01
                :ARG0 (s13q2 / 程度
                    :mod (s13r2 / 预测-01
                        :mod (s13s2 / 可)))
                :degree (s13t2 / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / consecutive
        :op1 (s14c / 宣布-01
            :ARG0 (s14d / 政府)
            :ARG1 (s14e / 启动-01
                :ARG0 s14d
                :ARG1 (s14f / 状况
                    :mod (s14g / 极端))
                :aspect performance)
            :temporal (s14h / date-entity
                :dayperiod (s14i / 清晨)
                :time 5h30m)
            :aspect performance)
        :op2 (s14j / but-91
            :ARG1 (s14k / 要求-02
                :ARG0 s14d
                :ARG1 (s14l / 学校
                    :quant (s14m / 所有))
                :ARG2 (s14n / 停课-01
                    :ARG0 s14l
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14o / 呼吁-01
                :ARG0 s14d
                :ARG1 (s14p / 雇主)
                :ARG2 (s14q / 参考-01
                    :ARG0 s14p
                    :ARG1 (s14r / 情况
                        :mod (s14s / 台风))
                    :purpose (s14t / 安排-01
                        :ARG0 s14p
                        :ARG1 (s14u / 工作
                            :mod (s14v / 弹性)))
                    :aspect process)
                :mod (s14w / 只)
                :mod (s14x / 要)
                :aspect performance))
        :op3 (s14y / 发出-01
            :ARG0 s14d
            :ARG1 (s14z / 指引
                :ARG0-of (s14a2 / 指-02
                    :ARG1 (s14b2 / 要求-02
                        :polarity -
                        :mod (s14c2 / 应)
                        :ARG1 (s14d2 / 雇员
                            :mod (s14e2 / 外
                                :op1 (s14f2 / 人员
                                    :mod (s14g2 / 必要))))
                        :ARG2 (s14h2 / 返回-01
                            :ARG1 s14d2
                            :ARG2 (s14i2 / 地点
                                :mod (s14j2 / 工作)))
                        :aspect process)
                    :aspect performance))
            :mod (s14k2 / 另)
            :mod (s14l2 / 才)
            :temporal (s14m2 / 直至
                :op1 (s14n2 / date-entity
                    :dayperiod (s14o2 / 早上)
                    :time 7h))
            :aspect performance))
    :snt2 (s14p2 / and
        :op1 (s14q2 / 解释-01
            :ARG0 (s14r2 / 当局)
            :ARG1 (s14s2 / identity-91
                :ARG1 s14z
                :ARG2 (s14t2 / 资料
                    :mod (s14u2 / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14v2 / 指-02
            :ARG0 s14r2
            :ARG1 (s14w2 / 行之有效-01
                :ARG0 (s14x2 / 机制)
                :aspect state)
            :aspect performance)
        :op3 (s14y2 / 回应-01
            :polarity -
            :ARG0 s14r2
            :ARG2 (s14z2 / 要求-02
                :polarity -
                :reason (s14a3 / umr-unknown)
                :manner (s14b3 / 一并)
                :temporal (s14c3 / 启动-01
                    :ARG1 (s14d3 / 情况
                        :mod (s14e3 / 极端))
                    :aspect performance)
                :aspect process)
            :manner (s14f3 / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 短讯)
            :mod (s15e / 紧急)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / 使用-01
                    :ARG1 (s15h / monetary-quantity
                        :quant "一亿五千万"
                        :unit (s15i / 港元))
                    :aspect performance)
                :aspect performance))
        :place (s15j / 暴雨)
        :aspect state)
    :op2 (s15k / 说-01
        :ARG0 (s15l / individual-person
            :name (s15m / name :op1 "卓永兴")
            :ARG1-of (s15n / have-org-role-92
                :ARG2 (s15o / government-organization
                    :name (s15p / name :op1 "政务司"))
                :ARG3 (s15q / 司长
                    :mod (s15r / 副))))
        :quote (s15s / have-reason-91
            :ARG1 (s15t / 必要-01
                :polarity -
                :ARG1 (s15u / 发信-00
                    :instrument s15c
                    :purpose (s15v / 告知-01
                        :ARG1 (s15w / 情况
                            :mod (s15x / 明显)
                            :degree (s15y / 如此))
                        :ARG2 (s15z / 市民)
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :ARG2 (s15a2 / 认为-01
                :ARG0 (s15b2 / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15c2 / 知道-01
                    :ARG0 (s15d2 / 公众
                        :mod (s15e2 / 清醒)
                        :quant (s15f2 / 所有))
                    :ARG1 (s15g2 / 下-05
                        :ARG0 (s15h2 / 暴雨)
                        :aspect process)
                    :mod (s15i2 / 都)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1j)
               (document-creation-time :before s1r)
               (document-creation-time :before s1w)
               (present-reference :overlap s1z)
               (document-creation-time :before s2b)
               (document-creation-time :before s2j)
               (document-creation-time :before s2p)
               (document-creation-time :overlap s3b)
               (document-creation-time :before s3k)
               (document-creation-time :before s3p)
               (document-creation-time :before s3t)
               (document-creation-time :before s4b)
               (document-creation-time :before s4q)
               (document-creation-time :before s4r)
               (s4b :after s4q)
               (document-creation-time :before s5b)
               (document-creation-time :before s5v)
               (document-creation-time :before s6c)
               (document-creation-time :before s6i)
               (document-creation-time :before s6m)
               (document-creation-time :before s6q)
               (document-creation-time :before s6y)
               (document-creation-time :before s6f2)
               (document-creation-time :overlap s6g2)
               (document-creation-time :before s7a)
               (document-creation-time :before s8b)
               (document-creation-time :before s8j)
               (document-creation-time :before s8t)
               (document-creation-time :before s8z)
               (document-creation-time :before s9a)
               (document-creation-time :before s10a)
               (s10a :after s10e)
               (s10a :after s10h)
               (document-creation-time :before s11b)
               (document-creation-time :before s11h)
               (document-creation-time :before s11k)
               (document-creation-time :before s11r)
               (document-creation-time :before s11v)
               (document-creation-time :before s12b)
               (document-creation-time :overlap s12n)
               (document-creation-time :before s12x)
               (document-creation-time :before s13a)
               (document-creation-time :before s13i)
               (document-creation-time :before s13d2)
               (document-creation-time :before s14c)
               (document-creation-time :before s14k)
               (document-creation-time :before s14o)
               (document-creation-time :before s14y)
               (s14c :after s14y)
               (document-creation-time :before s14q2)
               (document-creation-time :before s14v2)
               (document-creation-time :before s14y2)
               (document-creation-time :before s15b)
               (document-creation-time :before s15k)
               (document-creation-time :before s15a2))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1j)
            (author :full-affirmative s1m)
            (author :full-affirmative s1o)
            (author :full-affirmative s1r)
            (author :full-affirmative s1w)
            (author :full-affirmative s1z)
            (author :full-affirmative s2b)
            (author :full-affirmative s2j)
            (author :full-affirmative s2p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3k)
            (author :full-affirmative s3p)
            (author :full-affirmative s3t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4q)
            (author :full-affirmative s4r)
            (author :full-affirmative s4w)
            (author :full-affirmative s5b)
            (author :full-affirmative s5v)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6q)
            (author :full-affirmative s6y)
            (author :full-affirmative s6f2)
            (author :full-affirmative s6g2)
            (author :full-affirmative s7a)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s8j)
            (author :full-affirmative s8n)
            (author :full-affirmative s8q)
            (author :full-affirmative s8t)
            (author :full-affirmative s8z)
            (author :full-affirmative s9a)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10h)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11l)
            (author :full-affirmative s11r)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-negative s11w)
            (author :full-affirmative s11x)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12n)
            (author :partial-negative s12x)
            (author :full-affirmative s13a)
            (author :full-negative s13i)
            (author :full-affirmative s13u)
            (author :full-affirmative s13d2)
            (author :full-affirmative s13f2)
            (author :full-affirmative s13m2)
            (author :full-affirmative s13o2)
            (author :full-affirmative s13p2)
            (author :full-affirmative s14c)
            (author :full-affirmative s14e)
            (author :full-affirmative s14k)
            (author :full-affirmative s14n)
            (author :full-affirmative s14o)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14a2)
            (author :full-negative s14b2)
            (author :full-affirmative s14q2)
            (author :full-affirmative s14s2)
            (author :full-affirmative s14v2)
            (author :full-affirmative s14w2)
            (author :full-negative s14y2)
            (author :full-negative s14z2)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15k)
            (author :full-negative s15t)
            (author :full-affirmative s15a2)
            (author :full-affirmative s15c2)
            (author :full-affirmative s15g2))
    :coref ((s1f :same-entity s2e)
            (s1f :same-entity s4i)
            (s1f :same-entity s12f)
            (s1d :same-entity s2c)
            (s1d :same-entity s6b2)
            (s1h :same-entity s8d)
            (s1h :same-entity s10b)
            (s1h :same-entity s11m)
            (s5c :same-entity s7b)
            (s11c :same-entity s12c)
            (s1s :same-entity s6e)
            (s1s :same-entity s14f)
            (s1y :same-entity s12e)
            (s1z :same-event s12h)
            (s1z :same-event s13h2)))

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
  the gold has, you do not: and :op1 city; city; city :name name; 地 :part and; 地 :mod 多; 启动-01 :ARG0 s1c; s1c; 遇-01 :frequency temporal-quantity
  you have, the gold does not: and :op1 country-region; country-region; country-region :name name; 地 :quant 多; 启动-01 :ARG0 country-region; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; city; city :name name; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91 ... (10 more)
  you have, the gold does not: and :op1 降-01; 降-01 :place 区; 区; 区 :mod 各; 各; country-region :part 区; country-region; country-region :name name; 降-01 :mod 普遍; 云带 :mod 残留-01; 残留-01 :aspect state; natural-disaster :part 云带; name :op1 "风暴"; name :op2 "海葵" ... (10 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01 :ARG1 地铁站; 重灾区 :quant 1; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; 漂浮-01 :aspect state
  you have, the gold does not: and :op1 identity-91; 邻近-01 :ARG1 building; 邻近-01 :ARG2 地铁站; 重灾区 :quant 一; 一; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; and; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; city; city :name name; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至 :op1 下午 ... (7 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :place country-region; country-region; country-region :name name; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; 直至 :op1 date-entity; date-entity ... (13 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 维持-01 :duration 超过-01; 超过-01; 超过-01 :ARG1 temporal-quantity; 超过-01 :aspect state; 维持-01 :aspect state
  you have, the gold does not: and :op3 级别; 级别 :mod 黑色; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG2 temporal-quantity; temporal-quantity; 16; 16 :mod 超过; 超过; temporal-quantity :unit 小时; 维持-01 :mod 一共; 一共; 维持-01 :aspect activity
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 停课-01; 停课-01 :ARG0 学校; 港 :possessor 学校; 停课-01 :aspect performance; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1 ... (14 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-00; 停课-00; 停课-00 :ARG0 学校; 学校 :place 港; 停课-00 :aspect performance; and :op3 上班-01; 上班族 :quant 大部分; 上班-01 :mod 无需; 无需; 上班-01 :aspect activity; and :snt2 and ... (18 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; 每小时; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; date-entity :time 23h00m; 23h00m; range-91 :ARG2 date-entity; range-91 :temporal date-entity; date-entity
  you have, the gold does not: 雨量 :mod 小时; 小时; 小时 :quant 每; 每; 纪录 :temporal date-entity; 录得-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-entity :time 11h; date-interval :op2 date-entity
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01 :ARG1 河; 河 :quant 1; 影响-01 :aspect performance; 出入口 :part station; and :cause 遭遇-01; and; and :op1 困-01; 困-01 :ARG1 人; 人 :quant 约; 约 :quant 100; 困-01 :ARG2 站内; 站内; 站内 :part station ... (9 more)
  you have, the gold does not: 隔-01 :ARG1 city; 隔-01 :ARG2 河; 河 :quant 一; 一; 影响-01 :aspect state; station :part 出入口; 位于-01 :aspect state; and :op3 困-01; 困-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 一百; 一百; 一百 :mod 约; have-quant-91 :unit 人 ... (14 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; 录得-01 :place 当地; 录得-01 :mod 同样; 同样
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and; and :op1 排洪-01; date-entity :time 00h15m; 00h15m; and :op2 加大-01; 流量 :aspect performance
  you have, the gold does not: 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 排洪-01; 开始-01 :ARG1 排洪-01; 开始-01; 开始-01 :aspect performance; date-entity :time 0h15m; 排洪-01 :mod 会; 会; consecutive :op2 加大-01; 排洪-01 :aspect process
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; 23h44m; 接获-01 :ARG0 government-organization; 接获-01 :temporal 提早-01; 提早-01 :ARG2 temporal-quantity; 联络-01 :ARG0 government-organization; 部门 :mod 各; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15; s11x15; 准备-02 :aspect process ... (14 more)
  you have, the gold does not: date-entity :time 0h; 排洪-01 :aspect process; 接获-01 :ARG0 官员; 接获-01 :manner 提早-01; 提早-01 :extent temporal-quantity; 提早-01 :aspect performance; 联络-01 :ARG0 官员; 部门 :quant 各; 联络-01 :purpose 准备-01; 准备-01; 准备-01 :aspect process; 指-02 :aspect performance; 表示-01 :ARG0 官员; 表示-01 :ARG1 关系-01 ... (9 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; city; city :name name; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01 ... (17 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor country-region; country-region; country-region :name name; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 概率; 概率 :quant 千分之二; 概率 :topic 达到-01; 达到-01 :ARG0 雨势 ... (16 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常 ... (29 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization; organization; organization :name name; have-org-role-92 :ARG3 司长; 说-01 :quote and; 大-01 :degree 非常; 非常 :mod 非常; 非常; 大-01 :topic 雨; 雨; 雨 :quant 这; 这 ... (26 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: date-entity :time 05h30m; 05h30m; 要求-01 :ARG1 停课-01; 停课-01; 停课-01 :ARG0 学校; 学校 :mod 所有; 停课-01 :aspect performance; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主; 作-01 :ARG1 安排-01; 安排-01 :ARG1 工作-01 ... (44 more)
  you have, the gold does not: 启动-01 :ARG0 政府; date-entity :time 5h30m; 要求-01 :ARG1 停课-00; 停课-00; 停课-00 :ARG0 学校; 学校 :quant 所有; 停课-00 :aspect performance; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :topic 工作; 工作; 参考-01 :aspect process; 呼吁-01 :mod 只; 只 ... (34 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01 ... (10 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; 使用-01 :place 暴雨; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization; organization; organization :name name; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :quote 认为-01; 认为-01 :ARG1 have-reason-91 ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)) ... (132 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :before 降-01(s2)); (document-creation-time :before 涌入-01(s2)); (country-region(s1) :same-entity country-region(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (document-creation-time :before 关闭-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (country-region(s1) :same-entity country-region(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)); (document-creation-time :before 停课-00(s6)); (document-creation-time :before 上班-01(s6)); (document-creation-time :before 受伤-01(s6)); (document-creation-time :before 送院-00(s6)); (document-creation-time :before 严重-01(s6)); (author :full-affirmative 停课-00(s6)); (document-creation-time :before 录得-01(s7)); (organization(s5) :same-entity organization(s7)); (document-creation-time :before 遭遇-01(s8)); (document-creation-time :before 困-01(s8)) ... (47 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :op1 city; city; city :name name; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 启动-01 :ARG0 s1c; s1c; 遇-01 :frequency temporal-quantity
  you have, the gold does not: and :op1 country-region; country-region; country-region :name name; 出现-01 :ARG0 多地; 多地; 启动-01 :ARG0 country-region; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 各区 :part city; city; city :name name; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴 ... (8 more)
  you have, the gold does not: and :op1 降-01; country-region :part 各区; country-region; country-region :name name; 降-01 :mod 普遍; 云带 :mod 残留; 残留; natural-disaster :part 云带; natural-disaster :mod 风暴; name :op1 "海葵"; 影响-01 :ARG1 各区; 影响-01 :aspect process; 降-01 :aspect activity; and :op2 涌入-01 ... (5 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 重灾区 :quant 1; and-91 :op2 淹没-01; 餐厅 :place 底层; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; 漂浮-01 :aspect state
  you have, the gold does not: and :op1 identity-91; 重灾区 :quant 一; 一; and :op2 淹没-01; 底层 :part 餐厅; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; and; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; city; city :name name; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; and-91 :op3 需要-01 ... (9 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :place country-region; country-region; country-region :name name; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; and :op2 恢复-01; 恢复-01 :ARG0 服务 ... (13 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; and :op3 黑色; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; 发出-01 :temporal 内; 内; 内 :quant 2; 内 :unit 小时; 维持-01 :duration 超过-01; 超过-01; 超过-01 :ARG1 temporal-quantity; 超过-01 :aspect state
  you have, the gold does not: identity-91 :ARG1 organization; identity-91 :ARG2 机构; 机构; 机构 :mod 气象; and :op3 级别; 级别 :mod 黑色; 发出-01 :duration temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG2 temporal-quantity; temporal-quantity; 16; 16 :mod 超过; 超过; temporal-quantity :unit 小时 ... (2 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; and :op1 consecutive; consecutive; consecutive :op1 受伤-01 ... (9 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; and :snt2 and; and :op1 指-02; and; and :op1 受伤-01; 受伤-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 110 ... (10 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; 每小时; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; 23h00m; range-91 :ARG2 date-entity; date-entity; date-entity :dayperiod 午夜; range-91 :temporal date-entity; date-entity
  you have, the gold does not: 雨量 :mod 小时; 小时; 小时 :mod 每; 每; 纪录 :time date-entity; 录得-01 :temporal 至; 至; 至 :op1 date-entity; 至 :op2 午夜
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01 :ARG1 河; 河 :quant 1; 出入口 :part station; and :cause 遭遇-01; and; and :op1 困-01; 困-01 :ARG1 人; 人 :quant 约; 约 :quant 100; 困-01 :ARG2 站内; 站内 :part station; and :op2 停驶-00; 停驶-00 :ARG1 列车 ... (5 more)
  you have, the gold does not: 隔-01 :ARG1 city; 隔-01 :ARG2 河; 河 :quant 一; 一; station :part 出入口; 位于-01 :aspect state; and :op3 困-01; 困-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 一百; 一百; 一百 :mod 约; have-quant-91 :unit 人; 困-01 :place 站内 ... (8 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; 降雨量 :place 当地; 录得-01 :mod 同样; 同样
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 排洪-01 :aspect activity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance; 加大-01 :aspect performance
  you have, the gold does not: 排洪-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 开始-01; 开始-01 :aspect performance; date-entity :time 0h15m; 排洪-01 :aspect process; 加大-01 :ARG0 city; 排洪-01 :aspect process; 加大-01 :aspect process
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; 23h44m; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 提早-01 :ARG2 temporal-quantity; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15; s11x15; 准备-02 :aspect process ... (17 more)
  you have, the gold does not: date-entity :time 0h; 排洪-01 :aspect process; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 接获-01 :manner 提早-01; 提早-01 :extent temporal-quantity; 联络-01 :ARG2 准备-01; 准备-01; 准备-01 :aspect process; 指-02 :aspect performance; 表示-01 :ARG0 官员; 表示-01 :ARG1 关系-01; 关系-01 ... (13 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; city; city :name name; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; rate-entity-91 :ARG3 temporal-quantity ... (15 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor country-region; country-region; country-region :name name; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 概率; 概率 :quant 千分之二; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity ... (13 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; have-rel-role-91 :ARG2 同事 ... (30 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 说-01 :quote have-reason-91; person :refer-person 1st; 预告-01 :mod 无法; 无法; 预告-01 :manner and; and :op1 提早-01; 提早-01 :extent 大幅; and :op2 如; 如; 如 :op1 应对-01 ... (39 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and :op1 宣布-01; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01 ... (46 more)
  you have, the gold does not: and :snt1 consecutive; consecutive; consecutive :op1 宣布-01; 启动-01 :ARG0 政府; date-entity :time 5h30m; consecutive :op2 but-91; but-91 :ARG1 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; 情况 :mod 台风; 参考-01 :purpose 安排-01 ... (43 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; have-reason-91 :ARG2 知道-01 ... (2 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument 使用-01; 使用-01 :place 暴雨; 使用-01 :aspect state; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :quote have-reason-91; 必要-01 :ARG1 发信-00; 发信-00 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)) ... (117 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :before 降-01(s2)); (document-creation-time :before 影响-01(s2)); (document-creation-time :before 涌入-01(s2)); (country-region(s1) :same-entity country-region(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (document-creation-time :before 需要-04(s4)); (author :full-affirmative 需要-04(s4)); (country-region(s1) :same-entity country-region(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)); (document-creation-time :before 停课-01(s6)); (document-creation-time :before 上班-01(s6)); (document-creation-time :before 受伤-01(s6)); (document-creation-time :before 送院-00(s6)); (document-creation-time :overlap 严重-01(s6)); (暴雨(s1) :same-entity 暴雨(s6)); (情况(s1) :same-entity 情况(s6)); (document-creation-time :before 录得-01(s7)); (organization(s5) :same-entity organization(s7)) ... (50 more)

## Practice document 5 (zh-t0017)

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
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :place (s1c2 / country
                :name (s1n / name :op1 "缅甸"))
            :temporal (s1z / 至今-01
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1a2 / and
            :op1 (s1g / 缅甸春季革命)
            :op2 (s1r / 人民保卫战))
        :mod (s1y / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant (s1q / 一)
            :unit (s1u / 场)
            :mod (s1t / 持续)
            :ARG1-of (s1b / 伴随-01
                :ARG0 (s1l / 内乱
                    :place s1c2
                    :mod (s1m / 长期))
                :aspect activity))
        :aspect state)
    :op3 (s1e / 升级-02
        :ARG0 (s1l2 / 内乱
            :place s1c2)
        :cause (s1a3 / and
            :op1 (s1x / 政变-01
                :mod (s1j / 军事)
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1k / 镇压-01
                :ARG1 (s1h / 活动
                    :mod (s1k2 / 抗议)
                    :topic (s1f / 反政变))
                :manner (s1o / 暴力)
                :temporal (s1s / 随后)
                :aspect performance))
        :extent (s1d3 / 大幅)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2n / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2s / 士兵
            :quant (s2q / 数千)
            :unit (s2u / 名))
        :op2 (s2g / 将军
            :quant (s2q2 / 六)
            :unit (s2u2 / 名)
            :possessor (s2m / military
                :name (s2n2 / name :op1 "缅甸" :op2 "国防军")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2r / 政权
                        :mod (s2h / 该)))))
        :mod (s2c / 包括))
    :temporal (s2t / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3o / 观察家
        :quant (s3q / 一)
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3a2 / and
            :op1 (s3s / 强大-01
                :ARG0 (s3j / 军队
                    :part (s3m / military
                        :name (s3n / name :op1 "缅军")))
                :aspect state)
            :op2 (s3z / 精良-01
                :ARG0 (s3e / 装备
                    :possessor s3j)
                :aspect state)
            :mod (s3r / 仍然))
        :op2 (s3h / 拥有-01
            :ARG0 s3j
            :ARG1 (s3b / and
                :op1 (s3l / 盟友
                    :mod (s3w / 外部))
                :op2 (s3c / 资源
                    :mod (s3k / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 1760万
                :unit (s4p / 人))
            :ARG1 (s4y / 援助
                :mod (s4r / 人道))
            :place (s4c / country
                :name (s4n2 / name :op1 "缅甸"))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 160万
                :unit (s4p2 / 人))
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4d / 摧毁-01
            :ARG1 (s4b / 建筑
                :mod (s4m / 民用)
                :quant (s4q2 / 55000
                    :mod (s4o / 超过))
                :unit (s4u2 / 座))
            :aspect performance)
        :temporal (s4z / 自
            :op1 (s4g / 政变-01
                :temporal (s4d3 / date-entity :year 2021 :month 2)
                :aspect performance)))
    :temporal (s4t / 截至
        :op1 (s4d2 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "（" :op7 "UNOCHA" :op8 "）"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 4万多
            :unit (s5p / 人))
        :ARG1 (s5g / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name :op1 "泰国"))))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6u / 联合-01
        :ARG0 (s6o / 反对派)
        :ARG1-of (s6b / 开始-01
            :aspect performance)
        :place (s6z / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :duration (s6d / temporal-quantity
            :quant (s6q / 几个)
            :unit (s6m / 月)
            :mod (s6l / 里)
            :temporal (s6a / 后
                :op1 (s6x / 政变-01
                    :aspect performance)))
        :aspect activity)
    :op2 (s6j / 进攻-01
        :ARG0 s6o
        :ARG1 (s6h / 军政府)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7b / but-91
            :op1 (s7d / 大片)
            :op2 (s7x / 稀少-01
                :ARG0 (s7r / 人口)
                :aspect state)))
    :temporal (s7z / 到
        :op1 (s7d2 / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8d / 导致-01
    :ARG1 (s8a / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance)
    :ARG2 (s8q / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 数万
            :unit (s8p / 人))
        :aspect performance)
    :place (s8c / and
        :op1 (s8v / 村庄
            :quant (s8m / 许多))
        :op2 (s8t / 城镇))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-92
            :ARG2 (s9o / organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG1 (s9t / 镇区
                :quant (s9q / 三分之一
                    :mod (s9m / 超过)))
            :manner (s9s / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9x / and
        :op1 (s9d / date-entity :year 2023 :month 2)
        :op2 (s9y / 之际
            :op1 (s9w / 周年
                :quant (s9v / 两)
                :mod (s9c / 政变-01
                    :aspect performance))))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-02
            :ARG1 (s10s / 数字
                :mod (s10r / 实际))
            :mod (s10k / 可能)
            :mod (s10y / 要)
            :degree (s10e / 得多)
            :aspect state)
        :op2 (s10c / 控制-01
            :ARG0 (s10m / military
                :name (s10n / name :op1 "缅军"))
            :ARG1 (s10t / 镇区
                :quant 72
                :unit (s10u / 个)
                :mod (s10j / 只有)
                :ARG1-of (s10i / include-91
                    :ARG2 (s10z / 镇区
                        :quant 330
                        :unit (s10u2 / 个))))
            :mod (s10x / 仍)
            :concession (s10b / 包括-01
                :ARG1 s10z
                :ARG2 (s10v / 中心
                    :mod (s10w / 人口)
                    :mod (s10f / 主要)
                    :quant (s10g / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / have-concession-91
    :ARG1 (s11k / 控制-01
        :ARG0 (s11m / military
            :name (s11n / name :op1 "缅军"))
        :ARG1 (s11t / 领土
            :possessor (s11g / 该国
                :refer-number singular)
            :quant (s11u / 不到-01
                :ARG0 (s11p / percentage-entity :value 40)))
        :temporal (s11z / 截至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11j / 坚称-01
        :ARG0 s11m
        :ARG1 (s11k2 / 控制-01
            :ARG0 s11m
            :ARG1 (s11q / 三分之二
                :mod (s11a / 约)
                :part-of (s11x / 乡镇
                    :quant 330
                    :unit (s11v / 个)
                    :possessor s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :possessor (s12s / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :quant (s12q / 大部分)
            :possessor (s12g / 该邦
                :refer-number singular))
        :temporal (s12h / 下半年 :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12b / and
            :op1 (s12c / 地区
                :mod (s12u / 城市))
            :op2 (s12r / 边境
                :mod (s12i / 印缅)
                :mod (s12l / 沿线)))
        :ARG2 (s12f / 分子
            :mod (s12k / 顽固)
            :quant (s12w / 少数))
        :mod (s12y / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / and
        :op1 (s13f / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name :op1 "缅军"))
            :ARG1 (s13p / 问题
                :mod (s13l / 人力))
            :ARG1-of (s13s / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity :year 2023 :month 10)
            :aspect state)
        :op2 (s13g / 普遍-01
            :ARG0 (s13q / 情况
                :mod (s13o / and
                    :op1 (s13k / 开小差-00
                        :aspect state)
                    :op2 (s13j / 低落-01
                        :ARG0 (s13u / 士气)
                        :aspect state)))
            :degree (s13y / 极为)
            :temporal (s13e / 恰逢
                :op1 (s13h / 发动-01
                    :ARG0 (s13c / and
                        :op1 (s13m2 / military
                            :name (s13n2 / name :op1 "人民" :op2 "防卫军" :op3 "PDF"))
                        :op2 (s13t / military
                            :name (s13n3 / name :op1 "三兄弟" :op2 "联盟")))
                    :ARG1 (s13w2 / 攻势
                        :mod (s13r / 叛军)
                        :mod (s13z / 大规模)
                        :ARG1-of (s13i / identity-91
                            :ARG2 (s13w / war
                                :name (s13n4 / name :op1 "1027" :op2 "行动")))
                        :place (s13x / 该国
                            :refer-number singular
                            :part-of (s13v / 西部)))
                    :aspect activity))
            :aspect state))
    :op2 (s13o2 / 占领-01
        :ARG0 s13w
        :manner (s13m3 / 成功)
        :ARG1 (s13l2 / and
            :op1 (s13b2 / 基地
                :quant 80
                :unit (s13u2 / 个))
            :op2 (s13z2 / 阵地
                :mod (s13j2 / 军政府)
                :quant 220
                :unit (s13u3 / 个))
            :op3 (s13c2 / 城镇
                :quant (s13q2 / 几个)))
        :temporal (s13t2 / 之前
            :op1 (s13d2 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14q / 一系列)
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14b / and
                :op1 (s14w / war
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14e / 围困-01
                        :ARG1 (s14c / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14i / identity-91
                                :ARG2 (s14s / 首府
                                    :mod (s14z / 州))))
                        :aspect activity))
                :op2 (s14k / 爆发-01
                    :ARG0 (s14u / 部队
                        :mod (s14r / 反军政府))
                    :ARG1 (s14d / 冲突)
                    :place (s14p / and
                        :op1 (s14t / state
                            :name (s14n3 / name :op1 "若开" :op2 "邦"))
                        :op2 (s14t2 / state
                            :name (s14n4 / name :op1 "钦" :op2 "邦")
                            :part (s14v / 北部)))
                    :mod (s14y / 重新)
                    :aspect performance))))
    :temporal (s14d2 / date-entity :year 2023
        :month (s14m / and :op1 10 :op2 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15f / 反军政府))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :part-of (s15l / local-region
                :name (s15n2 / name :op1 "实皆" :op2 "地区"))
            :ARG1-of (s15i / identity-91
                :ARG2 (s15x / 城镇
                    :mod (s15j / 县级)
                    :ARG1-of (s15r / 收复-01
                        :ARG0 (s15u / 部队
                            :mod (s15m / 军政府))
                        :mod (s15h / 后)
                        :aspect performance))))
        :temporal (s15d / date-entity :year 2023 :month 11
            :part-of (s15p / 上旬))
        :aspect performance)
    :op2 (s15o / 占领-01
        :ARG0 s15w
        :ARG1 (s15k / city
            :name (s15n3 / name :op1 "老街")
            :ARG1-of (s15i2 / identity-91
                :ARG2 (s15s / 首府
                    :possessor (s15z / local-region
                        :name (s15n4 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15d2 / date-entity :year 2024 :month 1
            :part-of (s15p2 / 上旬))
        :aspect performance)
    :start (s15t / 攻势
        :mod (s15e / war
            :name (s15n5 / name :op1 "1027" :op2 "行动"))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16j / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16c / 继续-01)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :ARG0 s16w
                :place (s16s / state
                    :name (s16n2 / name :op1 "掸邦")
                    :part (s16b / 北部))
                :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16c2 / county
                :name (s16n4 / name :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name :op1 "若开" :op2 "军部队"))
        :temporal (s16e / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :before s1e)
               (document-creation-time :before s1x)
               (document-creation-time :before s1k)
               (document-creation-time :before s2n)
               (document-creation-time :before s3x)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3z)
               (document-creation-time :overlap s3h)
               (document-creation-time :before s4e)
               (document-creation-time :before s4x)
               (document-creation-time :before s4l)
               (document-creation-time :before s4d)
               (document-creation-time :before s4g)
               (document-creation-time :before s5b)
               (document-creation-time :before s5f)
               (document-creation-time :before s6u)
               (document-creation-time :before s6b)
               (document-creation-time :before s6j)
               (document-creation-time :before s6x)
               (s6u :after s6j)
               (document-creation-time :before s7k)
               (document-creation-time :before s8d)
               (document-creation-time :before s8a)
               (document-creation-time :before s8q)
               (document-creation-time :before s9a)
               (document-creation-time :before s9l)
               (document-creation-time :before s9k)
               (document-creation-time :before s9c)
               (document-creation-time :before s10p)
               (document-creation-time :overlap s10h)
               (document-creation-time :overlap s10c)
               (document-creation-time :overlap s10b)
               (document-creation-time :before s11k)
               (document-creation-time :before s11j)
               (document-creation-time :before s11k2)
               (document-creation-time :before s12o)
               (document-creation-time :overlap s12e)
               (document-creation-time :before s13f)
               (document-creation-time :before s13s)
               (document-creation-time :before s13g)
               (document-creation-time :before s13k)
               (document-creation-time :before s13j)
               (document-creation-time :before s13h)
               (document-creation-time :before s13o2)
               (s13g :overlap s13h)
               (document-creation-time :before s14f)
               (document-creation-time :before s14e)
               (document-creation-time :before s14k)
               (document-creation-time :before s15a)
               (document-creation-time :before s15o)
               (document-creation-time :before s15r)
               (s15a :after s15o)
               (s15a :after s15r)
               (document-creation-time :before s16j)
               (document-creation-time :before s16c)
               (document-creation-time :before s16t)
               (document-creation-time :before s16l)
               (s16t :before s16j)
               (document-creation-time :depends-on s1d)
               (document-creation-time :depends-on s1d2)
               (document-creation-time :depends-on s2d)
               (document-creation-time :depends-on s4d2)
               (document-creation-time :depends-on s4d3)
               (document-creation-time :depends-on s7d2)
               (document-creation-time :depends-on s9d)
               (document-creation-time :depends-on s11d)
               (document-creation-time :depends-on s12h)
               (document-creation-time :depends-on s13d)
               (document-creation-time :depends-on s13d2)
               (document-creation-time :depends-on s14d2)
               (document-creation-time :depends-on s15d)
               (document-creation-time :depends-on s15d2)
               (document-creation-time :depends-on s16e)
               (s14d2 :contained s14f)
               (s15d :contained s15a)
               (s15d2 :contained s15o)
               (s16e :contained s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s1x)
            (author :full-affirmative s1k)
            (author :full-affirmative s2n)
            (author :full-affirmative s3x)
            (author :full-affirmative s3s)
            (author :full-affirmative s3z)
            (author :full-affirmative s3h)
            (author :full-affirmative s4e)
            (author :full-affirmative s4x)
            (author :full-affirmative s4l)
            (author :full-affirmative s4d)
            (author :full-affirmative s4g)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s6u)
            (author :full-affirmative s6b)
            (author :full-affirmative s6j)
            (author :full-affirmative s6x)
            (author :full-affirmative s7k)
            (author :full-affirmative s7x)
            (author :full-affirmative s8d)
            (author :full-affirmative s8a)
            (author :full-affirmative s8q)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s9c)
            (author :full-affirmative s10p)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10c)
            (author :full-affirmative s10b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k2)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s13f)
            (author :full-affirmative s13s)
            (author :full-affirmative s13g)
            (author :full-affirmative s13k)
            (author :full-affirmative s13j)
            (author :full-affirmative s13h)
            (author :full-affirmative s13o2)
            (author :full-affirmative s14f)
            (author :full-affirmative s14e)
            (author :full-affirmative s14k)
            (author :full-affirmative s15a)
            (author :full-affirmative s15r)
            (author :full-affirmative s15o)
            (author :full-affirmative s16j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s3m :same-entity s10m)
            (s3m :same-entity s11m)
            (s3m :same-entity s13m)
            (s13w :same-entity s15e)
            (s13w :same-entity s16w)
            (s1x :same-event s4g)
            (s1x :same-event s6x)
            (s1x :same-event s9c)
            (s6o :same-entity s7o)
            (s6h :same-entity s8j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :place (s1c1 / country
                :name (s1n1 / name :op1 "缅甸"))
            :temporal (s1z / 至今-01
                :op1 (s1d / date-entity :year 2021)
                :aspect state))
        :ARG2 (s1b / and
            :op1 (s1g / 缅甸春季革命)
            :op2 (s1r / 人民保卫战))
        :mod (s1x / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant (s1q / 一)
            :unit (s1u / 场)
            :ARG1-of (s1l / 伴随-01
                :ARG0 (s1m / 内乱
                    :mod (s1y / 长期)
                    :place (s1c2 / country
                        :name (s1n2 / name :op1 "缅甸")))
                :aspect activity)
            :ARG1-of (s1p / 持续-01
                :aspect activity))
        :aspect state)
    :op3 (s1e / 升级-02
        :ARG0 (s1m2 / 内乱
            :place (s1c3 / country
                :name (s1n3 / name :op1 "缅甸")))
        :extent (s1x2 / 大幅)
        :cause (s1h / and
            :op1 (s1k / 政变-01
                :mod (s1j / 军事)
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1s / 镇压-01
                :ARG1 (s1t / 活动
                    :mod (s1ky / 抗议)
                    :topic (s1f / 反政变))
                :manner (s1bl / 暴力)
                :temporal (s1sw / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2s / 士兵
            :quant (s2q / 数千)
            :unit (s2u / 名))
        :op2 (s2j / 将军
            :quant (s2q2 / 六)
            :unit (s2u2 / 名)
            :part-of (s2m / military
                :name (s2n / name :op1 "缅甸" :op2 "国防军")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2r / 政权
                        :mod (s2th / 该))
                    :aspect state)))
        :mod (s2in / 包括))
    :temporal (s2z / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant (s3q / 一)
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3b / and
            :op1 (s3s / 强大-01
                :ARG0 (s3j / 军队
                    :part (s3m / military
                        :name (s3n / name :op1 "缅军")))
                :aspect state)
            :op2 (s3f / 精良-01
                :ARG0 (s3e / 装备
                    :possessor s3j)
                :aspect state)
            :mod (s3r / 仍然))
        :op2 (s3h / have-91
            :ARG1 s3j
            :ARG2 (s3c / and
                :op1 (s3al / 盟友
                    :mod (s3ex / 外部))
                :op2 (s3rs / 资源
                    :mod (s3ec / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4n1 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4q1 / 1760万)
                :unit (s4p / 人))
            :ARG1 (s4y / 援助
                :mod (s4r / 人道))
            :place (s4c / country
                :name (s4n2 / name :op1 "缅甸"))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4q2 / 160万)
                :unit (s4p2 / 人))
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4d / 摧毁-01
            :ARG1 (s4b / 建筑
                :mod (s4m / 民用)
                :quant (s4q3 / 55000
                    :mod (s4o / 超过))
                :unit (s4z / 座))
            :aspect performance)
        :temporal (s4s / 自
            :op1 (s4co / 政变-01
                :temporal (s4d2 / date-entity :year 2021 :month 2)
                :aspect performance)))
    :temporal (s4t / 截至
        :op1 (s4d3 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "（" :op7 "UNOCHA" :op8 "）"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5q / 4万多)
            :unit (s5p / 人))
        :ARG1 (s5c / 邻国
            :example (s5a / and
                :op1 (s5k1 / country
                    :name (s5n1 / name :op1 "孟加拉"))
                :op2 (s5k2 / country
                    :name (s5n2 / name :op1 "印度"))
                :op3 (s5k3 / country
                    :name (s5n3 / name :op1 "泰国"))))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6u / 联合-01
        :ARG0 (s6o / 反对派)
        :ARG1-of (s6b / 开始-01
            :aspect performance)
        :place (s6w / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :duration (s6t / temporal-quantity
            :quant (s6q / 几)
            :unit (s6m / 个月)
            :mod (s6l / 里)
            :temporal (s6a / 后
                :op1 (s6k / 政变-01
                    :aspect performance)))
        :aspect activity)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6j / 进攻-01
            :ARG0 s6o
            :ARG1 (s6x / 军政府)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7b / but-91
            :op1 (s7d / 大片)
            :op2 (s7x / 稀少-01
                :ARG0 (s7r / 人口)
                :aspect state)))
    :temporal (s7z / 到
        :op1 (s7d2 / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG1 (s8a / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance)
    :ARG2 (s8d / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8q / 数万)
            :unit (s8p / 人))
        :aspect performance)
    :place (s8b / and
        :op1 (s8v / 村庄)
        :op2 (s8t / 城镇)
        :quant (s8m / 许多))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-92
            :ARG2 (s9o / organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9t / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG0 s9p
            :ARG1 (s9z / 镇区
                :quant (s9q / 三分之一
                    :mod (s9m / 超过)))
            :manner (s9s / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9x / and
        :op1 (s9d / date-entity :year 2023 :month 2)
        :op2 (s9j / 之际
            :op1 (s9y / 周年
                :quant (s9w / 两)
                :possessor (s9v / 政变-01
                    :aspect performance))))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10c / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10i / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-02
            :ARG1 (s10d / 数字
                :mod (s10r / 实际))
            :mod (s10k / 可能)
            :mod (s10y / 要)
            :degree (s10g / 得多)
            :aspect state)
        :op2 (s10m / 控制-01
            :ARG0 (s10j / military
                :name (s10n / name :op1 "缅军"))
            :ARG1 (s10t / 镇区
                :quant 72
                :unit (s10u / 个)
                :mod (s10v / 只有)
                :part-of (s10t2 / 镇区
                    :quant 330
                    :unit (s10u2 / 个)))
            :mod (s10x / 仍)
            :concession (s10b / 包括-01
                :ARG1 s10t2
                :ARG2 (s10p / 中心
                    :mod (s10pp / 人口)
                    :mod (s10z / 主要)
                    :quant (s10l / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11m / military
            :name (s11n / name :op1 "缅军"))
        :ARG1 (s11t / 领土
            :possessor (s11g / 该国
                :refer-number singular)
            :quant (s11b / 不到-01
                :ARG0 (s11pe / percentage-entity :value 40)
                :aspect state))
        :temporal (s11z / 截至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11j / 坚称-01
        :ARG0 s11m
        :ARG1 (s11k / 控制-01
            :ARG0 s11m
            :ARG1 (s11x / 乡镇
                :quant (s11q / 三分之二
                    :mod (s11o / 约))
                :part-of (s11x2 / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :possessor s11g))
            :aspect activity)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :possessor (s12s / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12r / 地区
            :quant (s12q / 大部分)
            :part-of s12s)
        :temporal (s12d / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12l / and
            :op1 (s12cd / 地区
                :mod (s12ci / 城市))
            :op2 (s12bd / 边境
                :mod (s12in / 印缅)
                :direction (s12y / 沿线)))
        :ARG2 (s12f / 分子
            :mod (s12g / 顽固)
            :quant (s12sh / 少数))
        :mod (s12j / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / and
        :op1 (s13c / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name :op1 "缅军"))
            :ARG1 (s13p / 问题
                :mod (s13l / 人力))
            :ARG1-of (s13k / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity :year 2023 :month 10)
            :aspect activity)
        :op2 (s13e / 普遍-01
            :ARG0 (s13f / 情况
                :mod (s13g / and
                    :op1 (s13h / 开小差-00
                        :aspect process)
                    :op2 (s13i / 低落-01
                        :ARG0 (s13j / 士气)
                        :aspect state)))
            :degree (s13x / 极为)
            :temporal (s13o / 恰逢
                :op1 (s13q / 发动-01
                    :ARG0 (s13r / and
                        :op1 (s13t / military
                            :name (s13n2 / name :op1 "人民" :op2 "防卫军" :op3 "PDF"))
                        :op2 (s13u / military
                            :name (s13n3 / name :op1 "三兄弟" :op2 "联盟")))
                    :ARG1 (s13v / 攻势
                        :mod (s13w / 叛军)
                        :mod (s13y / 大规模)
                        :ARG1-of (s13z / identity-91
                            :ARG2 (s13wr / war
                                :name (s13n4 / name :op1 "1027" :op2 "行动"))
                            :aspect state))
                    :place (s13gc / 该国
                        :refer-number singular
                        :part-of (s13xb / 西部))
                    :aspect activity))
            :aspect state))
    :op2 (s13aa / 占领-01
        :ARG0 (s13ac / 行动
            :mod (s13ad / 该
                :refer-number singular))
        :manner (s13ae / 成功)
        :ARG1 (s13af / and
            :op1 (s13ag / 基地
                :quant 80
                :unit (s13ai / 个))
            :op2 (s13aj / 阵地
                :quant 220
                :unit (s13ak / 个)
                :possessor (s13al / 军政府))
            :op3 (s13am / 城镇
                :quant (s13an / 几)
                :unit (s13ao / 个)))
        :temporal (s13ap / 之前
            :op1 (s13aq / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG1 (s14c / 反攻-01
        :quant (s14q / 一系列)
        :ARG1-of (s14e / have-example-91
            :ARG2 (s14a / and
                :op1 (s14w / war
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14s / 围困-01
                        :ARG1 (s14cc / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14i / identity-91
                                :ARG2 (s14h / 首府
                                    :mod (s14z / 州))
                                :aspect state))
                        :aspect activity))
                :op2 (s14b / 爆发-01
                    :ARG0 (s14u / 部队
                        :mod (s14aa / 反军政府))
                    :ARG1 (s14d / 冲突)
                    :mod (s14r / 重新)
                    :place (s14pl / and
                        :op1 (s14x / state
                            :name (s14n3 / name :op1 "若开" :op2 "邦"))
                        :op2 (s14y / state
                            :name (s14n4 / name :op1 "钦" :op2 "邦")
                            :part (s14np / 北部)))
                    :aspect performance)))
        :aspect performance)
    :temporal (s14d2 / date-entity
        :year 2023
        :month (s14m / and :op1 10 :op2 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :start (s15x / 攻势
        :mod (s15w / war
            :name (s15n / name :op1 "1027" :op2 "行动")))
    :op1 (s15d / 夺取-01
        :ARG0 (s15a / 武装
            :mod (s15b / 反军政府))
        :ARG1 (s15g / city
            :name (s15n2 / name :op1 "高林")
            :ARG1-of (s15i / identity-91
                :ARG2 (s15t / 城镇
                    :mod (s15k / 县级)
                    :place (s15r / local-region
                        :name (s15n3 / name :op1 "实皆" :op2 "地区")))
                :aspect state))
        :temporal (s15e / date-entity
            :year 2023
            :month 11
            :part-of (s15u / 上旬))
        :aspect performance)
    :op2 (s15o / 收复-01
        :ARG0 (s15p / 部队
            :mod (s15q / 军政府))
        :ARG1 s15g
        :aspect performance)
    :op3 (s15f / 占领-01
        :ARG0 s15a
        :ARG1 (s15l / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15j / identity-91
                :ARG2 (s15h / 首府
                    :possessor (s15z / local-region
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))
                :aspect state))
        :temporal (s15e2 / date-entity
            :year 2024
            :month 1
            :part-of (s15u2 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16k / 继续-01
            :aspect activity)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16s / state
                    :name (s16n2 / name :op1 "掸邦")
                    :part (s16b / 北部))
                :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16m / county
                :name (s16n3 / name :op1 "谬杭")))
        :ARG1 (s16j / military
            :name (s16n4 / name :op1 "若开军" :op2 "部队"))
        :temporal (s16e / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1l)
               (document-creation-time :overlap s1p)
               (document-creation-time :before s1e)
               (document-creation-time :before s1k)
               (document-creation-time :before s1s)
               (s1k :after s1s)
               (document-creation-time :overlap s1z)
               (document-creation-time :before s1d2)
               (document-creation-time :before s2b)
               (document-creation-time :overlap s2i)
               (document-creation-time :before s2d)
               (document-creation-time :before s3w)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3f)
               (document-creation-time :overlap s3h)
               (document-creation-time :before s4e)
               (document-creation-time :before s4n1)
               (document-creation-time :before s4l)
               (document-creation-time :before s4d)
               (document-creation-time :before s4co)
               (document-creation-time :before s4d2)
               (document-creation-time :before s4d3)
               (document-creation-time :before s5b)
               (document-creation-time :before s5f)
               (document-creation-time :before s6u)
               (document-creation-time :before s6f)
               (document-creation-time :before s6j)
               (document-creation-time :before s6k)
               (s6k :after s6u)
               (document-creation-time :before s7c)
               (document-creation-time :overlap s7x)
               (document-creation-time :before s7d2)
               (document-creation-time :before s8c)
               (document-creation-time :before s8a)
               (document-creation-time :before s8d)
               (document-creation-time :before s9c)
               (document-creation-time :before s9l)
               (document-creation-time :before s9k)
               (document-creation-time :before s9v)
               (document-creation-time :before s9d)
               (document-creation-time :before s10c)
               (document-creation-time :overlap s10h)
               (document-creation-time :overlap s10m)
               (document-creation-time :overlap s10b)
               (document-creation-time :before s11c)
               (document-creation-time :before s11j)
               (document-creation-time :before s11k)
               (document-creation-time :before s11d)
               (document-creation-time :before s12c)
               (document-creation-time :before s12e)
               (document-creation-time :before s12d)
               (document-creation-time :before s13c)
               (document-creation-time :before s13e)
               (document-creation-time :before s13h)
               (document-creation-time :before s13i)
               (document-creation-time :before s13q)
               (document-creation-time :before s13aa)
               (document-creation-time :before s13d)
               (document-creation-time :before s13aq)
               (document-creation-time :before s14f)
               (document-creation-time :before s14c)
               (document-creation-time :before s14s)
               (document-creation-time :before s14b)
               (document-creation-time :before s14d2)
               (document-creation-time :before s15d)
               (document-creation-time :before s15o)
               (document-creation-time :before s15f)
               (s15d :after s15o)
               (s15o :after s15f)
               (document-creation-time :before s15e)
               (document-creation-time :before s15e2)
               (document-creation-time :before s16c)
               (document-creation-time :before s16t)
               (s16c :before s16t)
               (document-creation-time :before s16l)
               (document-creation-time :before s16e))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1l)
            (author :full-affirmative s1p)
            (author :full-affirmative s1e)
            (author :full-affirmative s1k)
            (author :full-affirmative s1s)
            (author :full-affirmative s2b)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3s)
            (author :full-affirmative s3f)
            (author :full-affirmative s3h)
            (author :full-affirmative s4e)
            (author :full-affirmative s4n1)
            (author :full-affirmative s4l)
            (author :full-affirmative s4d)
            (author :full-affirmative s4co)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s6u)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6j)
            (author :full-affirmative s6k)
            (author :full-affirmative s7c)
            (author :full-affirmative s7x)
            (author :full-affirmative s8c)
            (author :full-affirmative s8a)
            (author :full-affirmative s8d)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s9v)
            (author :full-affirmative s10c)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10m)
            (author :full-affirmative s10b)
            (author :full-affirmative s11c)
            (author :full-affirmative s11b)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-affirmative s13c)
            (author :full-affirmative s13k)
            (author :full-affirmative s13e)
            (author :full-affirmative s13h)
            (author :full-affirmative s13i)
            (author :full-affirmative s13q)
            (author :full-affirmative s13z)
            (author :full-affirmative s13aa)
            (author :full-affirmative s14f)
            (author :full-affirmative s14c)
            (author :full-affirmative s14s)
            (author :full-affirmative s14b)
            (author :full-affirmative s15d)
            (author :full-affirmative s15o)
            (author :full-affirmative s15f)
            (author :full-affirmative s16c)
            (author :full-affirmative s16k)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1c1 :same-entity s4c)
            (s1k :same-event s4co)
            (s1k :same-event s6k)
            (s3m :same-entity s10j)
            (s3m :same-entity s11m)
            (s3m :same-entity s13m)
            (s6o :same-entity s7o)
            (s6x :same-entity s8j)
            (s13wr :same-entity s13ac)
            (s13wr :same-entity s15w)
            (s13wr :same-entity s16w)))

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
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; war :temporal 至今-01; 持续-01 :ARG0 内战; 持续-01; 持续-01 :aspect activity; 内战 :quant 1; name; name :op1 "缅甸"; and :ARG2 have-cause-91 ... (9 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal 至今-01; and :op2 identity-91; identity-91 :ARG1 内战; 内战; 内战 :quant 一; 一; 内战 :mod 持续; 持续; identity-91 :aspect state; and :op3 升级-02; 升级-02 :cause and ... (4 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; 将军 :quant 6
  you have, the gold does not: and :op2 将军; 将军 :quant 六; 六; 将军 :possessor military; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 观察家 :quant 1; 装备 :ARG0 精良-01; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; have-91 :aspect state
  you have, the gold does not: 观察家 :quant 一; 一; 精良-01 :ARG0 装备; 装备 :possessor 军队; and :op2 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 1760万; 160万; 估计-01 :temporal 自; 自 :time date-entity; 政变-01 :temporal 自; 截至 :time date-entity; 估计-01 :place country
  you have, the gold does not: 需要-01 :place country; and :temporal 自; 自 :op1 政变-01; 政变-01 :temporal date-entity; 政变-01 :aspect performance; 截至 :op1 date-entity
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: 4万多; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: 联合-01 :place government-organization; government-organization :mod 周围; consecutive :op2 发起-01; 发起-01; 发起-01 :ARG0 反对派; 发起-01 :ARG1 进攻-01; 发起-01 :aspect performance; consecutive :duration temporal-quantity; temporal-quantity :quant 几; 几; temporal-quantity :unit 个月; 个月
  you have, the gold does not: 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :duration temporal-quantity; temporal-quantity :quant 几个; 几个; temporal-quantity :unit 月; 月; 政变-01 :aspect performance; consecutive :op2 进攻-01; 进攻-01 :ARG0 反对派
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 人口 :ARG0 稀少-01; 控制-01 :aspect performance
  you have, the gold does not: 稀少-01 :ARG0 人口; 稀少-01 :aspect state; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 袭击-01 :place and; and :quant 许多; 数万
  you have, the gold does not: 导致-01 :place and; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; have-org-role-91 :ARG3 主席; 控制-01 :aspect performance; 承认-01 :temporal date-entity; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 individual-person; 控制-01 :aspect state; 承认-01 :temporal and; and; and :op1 date-entity; and :op2 之际; 之际; 之际 :op1 周年; 周年 :quant 两; 两 ... (2 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 镇区 :quant 这些; 这些; 控制-01 :aspect activity
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; include-91 :ARG1 镇区; include-91; include-91 :ARG2 镇区; 镇区 :quant 330; 镇区 :unit 个; 控制-01 :aspect state; 指出-01 :aspect performance
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 该国 :possessor 领土; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02; 控制-02; 控制-02 :ARG1 乡镇; 乡镇 :quant 三分之二 ... (3 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 该国; 控制-01 :aspect state; 坚称-01 :ARG0 military; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 military; 控制-01 :ARG1 三分之二; 三分之二 :mod 约; 约 ... (4 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; country-region :possessor 边境; country-region; country-region :name name; name :op1 "印缅"
  you have, the gold does not: military :possessor state; state; state :name name; name :op1 "钦邦"; 地区 :possessor 该邦; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; 边境 :mod 印缅; 印缅; exist-91 :ARG2 分子
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: 情况 :ARG0 普遍-01; and :temporal 恰逢; 发动-01 :place 该国; 军政府 :possessor 阵地; 城镇 :unit 个; 个; 城镇 :quant 几; 几; 占领-01 :duration 行动; 行动; 行动 :mod 该; 该; 该 :refer-number singular
  you have, the gold does not: 普遍-01 :ARG0 情况; 开小差-00 :aspect state; 低落-01 :aspect state; 普遍-01 :temporal 恰逢; 攻势 :place 该国; 占领-01 :ARG0 war; 阵地 :mod 军政府; 城镇 :quant 几个; 几个
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 反攻 :place and; and :op1 military; military; military :name name; war :place city; city :mod 首府; city :part state; name; name :op1 "围困"; name :op2 "州"; 重新-01 :ARG0 爆发-01; 重新-01
  you have, the gold does not: 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 首府 :mod 州; 州; 围困-01 :aspect activity; 爆发-01 :place and; and :op1 state; state :part 北部; 北部; 爆发-01 :mod 重新 ... (1 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: and; and :op1 夺取-01; 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆 ... (17 more)
  you have, the gold does not: consecutive; consecutive :op1 夺取-01; 夺取-01 :ARG0 武装; 武装; 武装 :mod 反军政府; 反军政府; 夺取-01 :ARG1 city; city; city :name name; local-region :part city; local-region; local-region :name name; name :op1 "实皆"; name :op2 "地区" ... (23 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 落入-01 :time date-entity
  you have, the gold does not: and; and :op1 进行-01; 停火-01 :ARG0 war; 停火-01 :place state; state; state :name name; name :op1 "掸邦"; state :part 北部; and :op2 落入-01; name; 落入-01 :temporal date-entity
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (开始-01(s6) :before 政变-01(s9)); (author :full-affirmative 控制-02(s11)); (country(s4) :same-entity 截至(s11)); (country(s4) :same-entity 该国(s11)); (person(s11) :subset-of 自己(s11)); (document-creation-time :before 地区(s12)); (author :full-affirmative 地区(s12)); (date-entity(s13) :after 占领-01(s13)); (占领-01(s15) :after 落入-01(s16))
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :overlap 伴随-01(s1)); (document-creation-time :before 升级-02(s1)); (document-creation-time :before 镇压-01(s1)); (document-creation-time :depends-on date-entity(s1)); (document-creation-time :depends-on date-entity(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 不战而降-01(s2)); (document-creation-time :depends-on date-entity(s2)); (document-creation-time :overlap 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before 政变-01(s4)); (document-creation-time :depends-on date-entity(s4)); (document-creation-time :depends-on date-entity(s4)); (author :full-affirmative 政变-01(s4)); (政变-01(s1) :same-event 政变-01(s4)); (document-creation-time :before 联合-01(s6)); (document-creation-time :before 开始-01(s6)); (document-creation-time :before 进攻-01(s6)); (document-creation-time :before 政变-01(s6)); (联合-01(s6) :after 进攻-01(s6)); (author :full-affirmative 联合-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 进攻-01(s6)); (author :full-affirmative 政变-01(s6)); (政变-01(s1) :same-event 政变-01(s6)); (document-creation-time :depends-on date-entity(s7)); (author :full-affirmative 稀少-01(s7)) ... (44 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; war :temporal 至今-01; 持续-01 :ARG0 内战; 内战 :quant 1; and :ARG2 have-cause-91; have-cause-91; have-cause-91 :ARG1 升级-02; have-cause-91 :ARG2 and; 政变-01 :year 2021 ... (1 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal 至今-01; 至今-01 :aspect state; and :op2 identity-91; identity-91 :ARG1 内战; 内战; 内战 :quant 一; 一; 持续-01 :ARG1 内战; identity-91 :aspect state; and :op3 升级-02; country ... (6 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; 将军 :quant 6
  you have, the gold does not: and :op2 将军; 将军 :quant 六; 六; military :part 将军; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权; identity-91 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 观察家 :quant 1; 装备 :ARG0 精良-01; have-91 :ARG0 军队; have-91 :ARG1 and
  you have, the gold does not: 观察家 :quant 一; 一; 精良-01 :ARG0 装备; 装备 :possessor 军队; have-91 :ARG1 军队; have-91 :ARG2 and
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 估计-01 :temporal 自; 自 :time date-entity; 政变-01 :temporal 自; 截至 :time date-entity; 估计-01 :place country
  you have, the gold does not: 需要-01 :place country; and :temporal 自; 自 :op1 政变-01; 政变-01 :temporal date-entity; 政变-01 :aspect performance; 截至 :op1 date-entity
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: 联合-01 :place government-organization; government-organization :mod 周围; consecutive :duration temporal-quantity
  you have, the gold does not: 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :duration temporal-quantity; 政变-01 :aspect performance; 进攻-01 :ARG0 反对派
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 人口 :ARG0 稀少-01
  you have, the gold does not: 稀少-01 :ARG0 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 袭击-01 :place and
  you have, the gold does not: 导致-01 :place and
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; have-org-role-91 :ARG3 主席; 控制-01 :aspect performance; 承认-01 :temporal date-entity; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 控制-01 :aspect state; 承认-01 :temporal and; and; and :op1 date-entity; and :op2 之际; 之际; 之际 :op1 周年; 周年 :quant 两 ... (3 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 镇区 :quant 这些; 这些; 控制-01 :aspect activity
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个; 控制-01 :aspect state; 指出-01 :aspect performance
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 该国 :possessor 领土; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02; 控制-02; 控制-02 :ARG1 乡镇; 三分之二 :ratio-of 330 ... (2 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 该国; 不到-01 :aspect state; 控制-01 :aspect state; 坚称-01 :ARG0 military; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 military; 控制-01 :ARG1 乡镇; 三分之二 :mod 约 ... (6 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; 边境 :mod 沿线; country-region :possessor 边境; country-region; country-region :name name; name :op1 "印缅"
  you have, the gold does not: military :possessor state; state; state :name name; name :op1 "钦邦"; state :part 地区; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; 边境 :mod 印缅; 印缅; 边境 :direction 沿线; exist-91 :ARG2 分子
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: 面临-01 :aspect state; 情况 :ARG0 普遍-01; and :temporal 恰逢; 军政府 :possessor 阵地; 占领-01 :duration 行动
  you have, the gold does not: 面临-01 :aspect activity; 普遍-01 :ARG0 情况; 开小差-00 :aspect process; 低落-01 :aspect state; 普遍-01 :temporal 恰逢; identity-91 :aspect state; 占领-01 :ARG0 行动; 阵地 :possessor 军政府
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; have-example-91 :ARG1 反攻; war :place city; city :mod 首府; city :part state; name; name :op1 "围困"; name :op2 "州" ... (2 more)
  you have, the gold does not: 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 一系列; have-example-91 :ARG1 反攻-01; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 首府 :mod 州; 州; identity-91 :aspect state; 围困-01 :aspect activity ... (7 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: and; and :op1 夺取-01; 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆 ... (19 more)
  you have, the gold does not: consecutive; consecutive :start 攻势; consecutive :op1 夺取-01; 夺取-01 :ARG0 武装; 武装; 武装 :mod 反军政府; 反军政府; 夺取-01 :ARG1 city; city; city :name name; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 城镇; 城镇 :mod 县级 ... (26 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; name :op1 "若开"; name :op2 "军部队"; 落入-01 :time date-entity
  you have, the gold does not: and; and :op1 进行-01; 继续-01 :aspect activity; 停火-01 :place state; state; state :name name; name :op1 "掸邦"; state :part 北部; and :op2 落入-01; name; name :op1 "若开军"; name :op2 "部队"; 落入-01 :temporal date-entity
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (开始-01(s6) :before 政变-01(s9)); (author :full-affirmative 控制-02(s11)); (country(s4) :same-entity 截至(s11)); (country(s4) :same-entity 该国(s11)); (person(s11) :subset-of 自己(s11)); (document-creation-time :before 地区(s12)); (author :full-affirmative 地区(s12)); (date-entity(s13) :after 占领-01(s13)); (夺取-01(s15) :after 占领-01(s15)); (占领-01(s15) :after 落入-01(s16))
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :overlap 伴随-01(s1)); (document-creation-time :overlap 持续-01(s1)); (document-creation-time :before 升级-02(s1)); (document-creation-time :before 镇压-01(s1)); (document-creation-time :overlap 至今-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 不战而降-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :before date-entity(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :overlap have-91(s3)); (author :full-affirmative have-91(s3)); (document-creation-time :before 政变-01(s4)); (document-creation-time :before date-entity(s4)); (document-creation-time :before date-entity(s4)); (author :full-affirmative 政变-01(s4)); (country(s1) :same-entity country(s4)); (政变-01(s1) :same-event 政变-01(s4)); (document-creation-time :before 联合-01(s6)); (document-creation-time :before 发起-01(s6)); (document-creation-time :before 进攻-01(s6)); (document-creation-time :before 政变-01(s6)); (政变-01(s6) :after 联合-01(s6)); (author :full-affirmative 联合-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 发起-01(s6)) ... (48 more)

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
