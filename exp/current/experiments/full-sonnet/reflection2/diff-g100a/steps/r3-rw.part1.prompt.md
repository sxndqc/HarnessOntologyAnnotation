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

- Before writing a sentence, check every token against these notes. In past runs most lost points came from rules already stated here and then ignored: compounds wrongly joined or split, bare constants, `:modal-strength` written in the graph, wrong ARG numbers on 导致/发生/包括, and 超过 written as an operator.
- **One concept per token.** Concepts follow the sentence's word segmentation. Do not join tokens into a compound concept. Write each token as its own node:
  - 电视 :mod 收费; 时段 :mod 节目; 社群 :part (族裔 :mod 少数)
  - 情况 :mod 极端; 电梯 :mod 扶手; 机构 :mod 气象; 所有 :mod 几乎; 城市 :mod 地区
  - A single token stays whole (贞孝节烈, 贞节牌坊, 送院-00, 维基人, 不战而降-01, 行之有效-01, 各地, 每小时, 重灾区, 一系列, 个月). Do not split a single token into its parts (送院 ≠ 送-01 + 院; 一系列 ≠ 1 :unit 系列).
  - The same word can be one token in one sentence and two in another (贞孝 节烈 vs 贞孝节烈). Follow each sentence as it is written.
  - Exceptions seen in the gold:
    - 反 + noun becomes one concept: 反 政变 抗议活动 → 活动 :topic (反政变); 反 军政府 部队 → 部队 :mod (反军政府). Never write 反 :op1 X, and do not make it 反对-01.
    - Alternative titles after 称为 become one concept each: 称为 缅甸 春季 革命 和 人民 保卫战 → :ARG2 (and :op1 (缅甸春季革命) :op2 (人民保卫战)).
    - 该 国 / 该 邦 → one node 该国 / 该邦 :refer-number singular.
- **Hidden predicate + argument.** If a noun-like token hides a verb, use the verb with its argument:
  - 水浸 → 浸-01 :ARG2 (水); 山泥 倾泻 → 倾泻-01 :ARG1 (山泥). The aspect of both is process.
  - 收费 used as a modifier ("收费电视台") → 电视台 :mod (收费-01 :aspect state)
  - "五百年一遇" → 遇-01 :aspect habitual :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年)))
  - 政变 (coup) is an event: 政变-01 :aspect performance, also in "政变后" and "自…政变以来".
- **Negated compounds and modal adverbs.** Use the positive verb with :polarity -, and write the modal word as a :mod:
  - 达不到X → 达到-01 :polarity -
  - 无需上班 → 上班-01 :polarity -
  - 并未关怀 → 关怀-01 :polarity - :mod (并未)
  - 有不同 / 略有不同 → 同-01 :polarity - (with :mod (略有)). When the 不同 phrase is a plain predicate "X与Y不同", use 不同-01 instead.
  - 无法X → X :mod (无法), with (author :full-negative X). Never write 无法-01.
  - 只能/不得不/必须/仍然/可能/要 → :mod on the event. Example: 可能要高得多 → 高-02 :mod (可能) :mod (要) :degree (得多), with (author :neutral-affirmative 高-02).
- **Name :opN follow the tokens.**
  - "新 时代 传媒 集团" → :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团"; "1027 行动" → two ops; "温哥华 市" → :op1 "温哥华" :op2 "市".
  - An abbreviation in parentheses after a full name becomes further :op. The gold writes it in two ways:
    - plain: 联合国（UN）→ :op2 "UN"
    - with the brackets kept: 联合国人道事务协调厅（UNOCHA）→ … :op6 "（" :op7 "UNOCHA" :op8 "）"; 香港中学文凭考试（DSE）→ :op5 "（DSE）"
    - A name whose ops already run long tends to keep the brackets.
  - Or use identity-91: 加拿大视讯委员会（CRTC） → government-organization :ARG1-of (identity-91 :ARG2 (organization :name "CRTC")).
  - 简称「X」 → :ARG1-of (简称-01 :ARG2 (name …)).
- **Places.**
  - Administrative nesting uses :part-of, smallest first: city :part-of local-region :part-of province.
  - A country word before a noun is :place, never :mod. Examples:
    - 缅甸内乱 → 内乱 :place (country "缅甸")
    - 加拿大一间电视台 → 电视台 :place (country 加拿大)
    - 中国社会 → 社会 :place (country 中国)
    - 中国中央电视台 → company "中央 电视台" :place (country 中国)
    - road :place city
  - "X地区内" / "公园内" → the place with :direction (内).
  - 位于-01: ARG0 entity, ARG1 location. Write "位于X的Y" as Y :ARG0-of (位于-01 :ARG1 X).
  - 掸邦北部 → 掸邦 :part (北部); 该国西部 → 该国 :part-of (西部).
- **Historical periods** (古代, 清代, 明代, 封建时代, 民国): attach them with :era. Examples: 中国古代的文化产物 → 产物 :era (古代 :place country); 清代当局 → 当局 :era (清代); 封建社会 → 社会 :era (封建).
- **Language words** (中文, 粤语, 普通话, 韩语…) are always (language :name …), attached with :medium: 中文电视台 → 电视台 :medium (language "中文"). Never write them as :mod.
- **Every modifier word gets its own node and variable:** `:mod (s1x / 愈发)`, `:quant (s4q / 许多)`, `:degree (s3d / 更)`. Never write a bare word. Only Arabic digits, strings and attribute values stand bare.
- **Look up every verb and adjective in PropBank and use its numbered ARGs.**
  - Never write :actor, :theme, :undergoer, :experiencer or :recipient on a predicate that has a roleset.
  - Never use -00 for a word that has an entry. Prefer the whole verb token when it has an entry:
    - 迁至-01 (ARG1 moved, ARG2 destination)
    - 购自-01 (ARG1 thing, ARG2 source)
    - 调往-01 (ARG1 thing, ARG2 destination)
    - 自制-01, 批准-01
    - 斥资-01 (ARG1 project, ARG2 fund)
    - 加入-02 (ARG0, ARG1 thing added, ARG2 what it is added into)
    - 收费-01 (ARG3 collected from)
    - 简称-01
    - 介乎-01 (ARG0 entity, ARG1 range)
  - Other common ones: 重创-01, 出现-01, 启动-01, 形容-03, 暂停-01, 恢复-01, 发出-01, 维持-01, 录得-01, 表示-01 (ARG0, ARG1 message, ARG2 hearer), 指-02, 说-01, 写道-01, 开小差-00.
  - Rain: 降 暴雨 → 降-01 :ARG1 (暴雨). 下 暴雨 → 下-05 :ARG0 (暴雨).
  - Adjective predicates use their rolesets, with the subject as ARG0: 强大-01, 普遍-01, 严重-01, 低-01, 有限-01, 精良-01, 稀少-01. Do not wrap them in have-mod-91 when a roleset exists.
  - The gold's 高: "X要高得多" → 高-02 :ARG1 X.
  - Never write :poss; the role is :possessor.
- **ARG numbers the gold uses (often not PropBank's first guess).** Copy these:
  - 不同-01: ARG0 = both things that differ, joined in one `and`
  - 来自-01: ARG0 entity, ARG1 source
  - 达到-01: ARG0 theme, ARG1 point reached
  - 限于-01: ARG0 theme, ARG1 range
  - 限于-02: ARG0 thing limited, ARG1 range, ARG2 the activity
  - 追溯-02: ARG0 thing, ARG1 what it goes back to
  - 设-01: ARG1 thing set up, ARG3 location
  - 批-01: ARG1 thing approved
  - **导致-01: ARG1 cause, ARG2 result.** Never write ARG0/ARG1 on it.
  - **发生-01: ARG1 the event that happens.** Not ARG0.
  - 包括-01 as the verb of a clause: the gold uses both ARG0 the whole + ARG1 the members, and ARG1 the whole + ARG2 the members ("这些镇区包括所有主要人口中心" → :ARG1 镇区 :ARG2 中心). Do not turn the verb 包括 into include-91.
  - "A，包括B" (an appositive list of examples): two forms in the gold.
    - B is part of A's count → and :op1 A :op2 B :mod (包括). Example: 数千名士兵…包括六名将军 → :ARG0 (and :op1 士兵 :op2 将军 :mod (包括)).
    - B are examples of A → A :ARG1-of (have-example-91 :ARG2 (and …)).
    - "X等Y" stays Y :example (and …).
  - 升级 (to escalate) → 升级-02 :ARG0 the thing escalating.
  - 伴随: "伴随X的Y" → Y :ARG1-of (伴随-01 :ARG0 X).
  - 2021年至今 → 至今-01 :op1 (date-entity :year 2021), as :temporal.
  - 联合起来 → 联合-01 :ARG0 the group.
  - 拥有 (possession) → have-91 :ARG0 possessor :ARG1 possessum.
  - 转型-01: ARG0 thing, :source (old state), :end-state (new state). 改为-01: ARG2 new, :source old. 改组-01: :end-state.
- **Aspectual verbs 开始 / 继续.** The main verb is the head node; 开始/继续 hangs on it as :ARG1-of:
  - 缅军开始面临问题 → 面临-01 :ARG0 缅军 :ARG1-of (开始-01 :aspect performance)
  - 继续进行 → 进行-01 :ARG1-of (继续-01) :aspect activity
  - Do not make 开始-01 the root with ARG0/ARG1.
- **Manner and extent adverbs:**
  - 暴力镇压 → :manner (暴力); 稳定控制 → :manner (稳定); 成功占领 → :manner (成功).
  - 大幅升级 → :extent (大幅).
  - 极为普遍 / 得多 → :degree.
- **Never repeat a role on one node** (two :ARG0, two :temporal). Join the fillers in `and` and give that one role.
  - 今日（4月21日） → 今日 :time (date-entity …), not two :temporal.
  - 2023年10月和11月 → date-entity :year 2023 :month (and :op1 10 :op2 11).
- **Words with no PropBank entry:** try their parts before using -00:
  - 获批 → 批-01
  - 批予 → 批-01 :ARG1 (予-01 …)
  - 启播 → 启-01 :ARG0 (the station) :ARG1 (播-01)
  - 告吹 → 告吹-00
  - An event noun that refers back may stay a plain noun: 批-01 :ARG1 (申请).
- **Superlatives, comparatives and records:**
  - 最大股东 → 股东 :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)).
  - Also 最高 级别 → 级别 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最)).
  - "录得…雨量，创下…以来的最高/新高" → 雨量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最 / 新) :range (以来 :op1 (纪录 …))). The gold writes no separate 创下 event.
  - Never write 最高, 新高 or 最大 as one :mod node.
- **Copula 是/为 with two nominals → identity-91** (ARG1 subject, ARG2 predicate nominal). This includes apposition and 即: "X子公司Y", "姊妹台X", "公立医疗机构医管局" → 医管局 :ARG1-of (identity-91 :ARG2 机构); "攻势，即1027行动" → 攻势 :ARG1-of (identity-91 :ARG2 war). Do not use have-role-91 for these.
- **Numerals and classifiers:**
  - Chinese numeral characters stay as word nodes: 一种 → :quant (一) :unit (种); 一位考生 → :quant (一) :unit (位); 明清二代 → 明清 :quant (二) :unit (代).
  - Arabic digits stay bare numbers: 10座 → :quant 10 :unit (座).
  - Demonstrative or distributive + classifier works the same way: 这座牌坊 → 牌坊 :quant (这) :unit (座); 每个人士 → :quant (每) :unit (个).
  - Always keep the classifier. Never write 这座 or 每个 as one :mod node. 几个城镇 → :quant (几) :unit (个).
  - 二度参加 → :frequency 2.
- **Counts of people** ("N 人" with no other head noun) → have-quant-91 :ARG2 (number as written) :unit (人):
  - 1760 万 人 → (have-quant-91 :ARG2 (1760万) :unit (人))
  - 4 万 多 人 → :ARG2 (4万多)
  - 数万 人 → :ARG2 (数万)
  - Never write person :quant 17600000.
- **Amounts:**
  - Money is always (monetary-quantity :quant … :unit (港元/加元)). Never write the bare currency with a :quant on it. Big Chinese-written amounts stay as written: :quant "一亿五千万".
  - Other measured amounts: the head noun with :quant and :unit (雨量 :quant 158.1 :unit (毫米)).
  - 半小时 → temporal-quantity :quant 0.5 :unit (小时).
  - 每天播放两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
  - 政变后的几个月里 → :duration (temporal-quantity :quant (几) :unit (个月) :mod (里) :temporal (后 :op1 政变-01)).
- **Comparison words stay as words and are never operators.**
  - 超过55000座 → :quant (55000 :mod (超过))
  - 超过三分之一 → :quant (三分之一 :mod (超过))
  - Never write (超过 :op1 X).
  - 不到40% → (不到-01 :ARG0 (percentage-entity :value 40))
  - 至少10座 → :quant 10 :mod (至少)
  - 约三分之二 → (三分之二 :mod (约))
  - Avoid at-least, more-than and less-than.
- **Pronouns and anaphors:**
  - If the antecedent is in the same sentence, reuse its variable (其姊妹台 → 姊妹台 :possessor <company var>). 前者 / 后者 → reuse the variable of the node they point to.
  - Otherwise write (person / thing :refer-person 3rd :refer-number singular), or the pronoun word itself (他/其 with refer attributes), and link it with :same-entity at document level.
  - 该台 / 该国: the head noun with :mod (该), or the single token. Never write `电视台 :refer-person 3rd`.
  - 该行动 → 行动 :mod (该 :refer-number singular).
  - 自己 → :mod (自己) on the pronoun node.
- **Named-entity types in the gold:**
  - TV stations and media groups → company
  - Named channels and programs → broadcast-program
  - CRTC, 医管局, 港府, 竹篙湾检疫中心, 民族团结政府 → government-organization
  - 联合国 and its agencies → international-organization
  - 天文台 → organization (:mod (气象))
  - 维基新闻, 厦门晚报 → newspaper
  - Named people → individual-person
  - 圣诞, 元旦 → festival
  - 连花清瘟胶囊 → product
  - 台风苏拉, 黑雨 → natural-disaster
  - Wars and named operations (1027 行动, 1111 行动) → war
  - Armies and armed groups → military (国防军, 人民防卫军, 三兄弟联盟, 若开军部队, 缅军 when it is the subject named alone)
  - 台湾, 香港, 加东 → country-region; 中国, 美国, 缅甸, 孟加拉 → country
  - Named 邦 → state; 谬杭 → county
  - Streets → road; buildings → building; stations → station; parks → park
  - A non-name noun is not a named entity: 新文化运动 → 运动 :mod (新文化), not war.
- **Office holders and relations:**
  - Office holder → person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 title). Use :ARG1-of, never :ARG0-of. In the gold the organization is often plain `organization` (国家行政委员会主席).
  - Kinship → have-rel-role-92 (章建国（章小蕙之父） → :ARG1-of (have-rel-role-92 :ARG2 章小蕙 :ARG3 (父))).
  - X旗下的Y → Y :possessor X :mod (旗下).
  - "缅军的军队" → 军队 :part (military 缅军).
- **以 + language, channel, signal or technology** ("以普通话广播"): use :medium, not :manner. Alternatives 以A、B和C接收 → `or`.
- **Discourse connectives:**
  - 但/但是 between two clauses of one sentence → but-91, never and-but. Its ARG1 and ARG2 are only the two clauses that 但 joins. "大片但人口稀少的领土" → 领土 :mod (but-91 :op1 大片 :op2 …).
  - A sentence-initial 然而/但 that only links to the previous sentence: do not build a one-argument but-91. Annotate the sentence's own structure.
  - 而/则 contrasts of parallel facts → and-contrast.
  - Two clauses in time order (X…，向Y发起…; X后继续…，…于…落入) → consecutive :op1 :op2, not and.
  - 恰逢X → :temporal (恰逢 :op1 X).
  - 除了…外 → subtract-91 at the root (ARG1 main clause, ARG2 the exception).
  - 尽管/虽然:
    - as the whole sentence → have-concession-91 root (ARG1 main, ARG2 尽管 clause)
    - inside one conjunct → :concession on that event
  - "X等Y" → Y :ARG2-of (include-91 :ARG1 (and :op1 X1 … :opN (等))). Example: 桌椅等杂物 → 杂物 :ARG2-of (include-91 :ARG1 (and :op1 桌椅 :op2 等)). For 等 + country/region lists, Y :example (and …) is also used.
  - 如 / 例如 at the start of an example sentence → keep (如) as :mod or use have-example-91.
- **Causal links:**
  - 因为/由于/因…而 in a sentence whose clauses are cause and result → have-cause-91 :ARG1 (result), :ARG2 (cause). With a first clause before it, the root `and` takes them as :ARG1 / :ARG2 as in the gold, or :op1 / :op2.
  - A conclusion from reasoning (所以/因此 inside a quoted argument, "即…") → have-reason-91 :ARG1 result, :ARG2 reason.
  - A small cause inside one clause stays as :cause (因应各地区而不同 → 同-01 :reason (因应-01 …)).
  - 只有…才 → have-condition-91. "必须得到X才能Y" → Y :condition X :mod (才能), with (得到 :mod (必须)). Every event in it is (author :full-affirmative …).
  - 以/为了/用以 + goal → :purpose.
  - 起自X的攻势之下 → :start (攻势 :mod X).
- **Keep every clause.** Write every verb and clause as its own event, e.g. three 改组 clauses → three 改组-01 under one `and`. 进行X → X-event.
- **Root of a line with two sentences** (a 。 inside the line): `and` with exactly :snt1 and :snt2, one per sentence. The clauses inside each sentence go into their own `and` with :op1, :op2, …. Never write :snt3 or :snt4.
- **Direct quotation in “ ”:** attach the quoted content to the speech verb with :quote (表示-01 :ARG0 X :ARG2 hearer :quote <content>), not :ARG1. For quoted fragments inside a 写道/指出 report, use :ARG1.
- **Time words stay as concepts with :op1.**
  - X后 → (后 :op1 X); X前 / X之前 → (前 / 之前 :op1 X); 截至2024年2月 → (截至 :op1 (date-entity …)); 7日起 → (起 :op1 …); 到2022年 → (到 :op1 date).
  - 自X以来 → (自 :time (date-entity …)).
  - 同年 with an earlier date in the same sentence → reuse that date-entity variable.
  - Parts of a period:
    - 2023年下半年 → (下半年 :year 2023)
    - 2023年11月上旬 → (date-entity :year 2023 :month 11 :part-of (上旬))
  - Weekday and dayperiod take word nodes: :weekday (星期五) :dayperiod (下午).
  - Clock time: `:time 23h44m`. Never write "23:44".
- **Adverbs** (亦, 也, 又, 仍, 仍然, 已, 已经, 同样, 都, 遂, 曾, 再度, 重新, 均, 只, 只有, 仅, 其实, 普遍 on 认为): write :mod (x / <word>) on the event.
  - When the adverb scopes over two coordinated predicates (仍然"强大且装备精良"), put the two in their own `and` with the :mod on that `and`.
  - Use :manner for 相继/一并/逐渐/轮流/大肆/亲.
  - Do not drop them.
- **Modality:**
  - Never write :modal-strength inside the sentence graphs.
  - Put nearly every event directly under author as (author :full-affirmative X). This includes complements of 计划/申请/表示, quoted events and 必须/才能 conditions. Do not use partial-affirmative for planned or required events.
  - Negated events: :polarity - and (author :full-negative X).
  - 可/可能 → neutral-affirmative.
  - 难以X → (author :partial-negative X).
- **Temporal triples:**
  - Give each clause's main event a direct link to document-creation-time: :before for past events (including events under 估计/表示/写道), :overlap for present states (identity-91 descriptions, 强大/精良 "still", what observers say holds now).
  - Embedded events of a reported clause also get their own DCT link (需要/流离失所/摧毁 → DCT :before), not (估计 :overlap X).
  - Add an event-to-event link only where the text states an order: 随后, 后, 后被收复, 之前 + date → (date :after event).
  - Do not add many date :contained triples or long chains; the gold rarely has them.
  - Use present-reference only for 五百年一遇-type habitual statements.
- **Aspect:**
  - Repeated broadcasting, 服务 and 担任 → habitual.
  - Single historical acts (approve, found, build, abolish, move, coup, capture, escalate) → performance.
  - Ongoing processes (持续, 伴随, 联合, 进行, 发动攻势, ongoing 控制着) → activity.
  - Stative relations, adjectives, identity-91 and limits → state.
  - 计划 → endeavor; the planned act inside it → process.
  - Do not use activity for 播放.
- **Possession:**
  - X的Y → Y :possessor X by default (历史, 牌照, 自由, 节目, 该国的领土, 军政府的阵地, 钦邦的国防军, 印缅边境).
  - Use :part-of only for real parts or branches.
  - 原属X的牌照 → 牌照 :ARG0-of (属-02 :ARG1 X :mod (原)).
  - 落入X之手 → 落入-01 :ARG1 X directly (no 手 node).
- **Variables:** every node has its own variable. A node already defined is reused by its variable alone. Define each named entity once per sentence.
- **Coreference:** keep it sparse; the gold links only clear repeated mentions.
  - Link later mentions of a recurring entity across sentences with :same-entity, and event mentions with :same-event. Link each later mention to the first mention.
  - Never self-links, never name nodes, never within one sentence (use re-entrancy there).
  - Do not chain every recurrence of a named army or operation.

The practice material is given to you in 2 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0003)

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

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1d / 电视台
            :place (s1k / country :name (s1m / name :op1 "加拿大"))
            :quant (s1q / 一)
            :unit (s1u / 间)
            :mod (s1s / 收费-01 :aspect state))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language :name (s1o / name :op1 "普通话"))
        :temporal (s1t / 时段 :quant (s1r / 大部分))
        :aspect habitual)
    :op3 (s1e / 设有-01
        :ARG0 s1c
        :ARG1 (s1j / 时段
            :mod (s1g / 节目)
            :medium (s1h / and
                :op1 (s1l2 / language :name (s1n2 / name :op1 "韩语"))
                :op2 (s1l3 / language :name (s1n3 / name :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :possessor (s2t / 该台 :refer-number singular)
            :ARG1-of (s2d / have-degree-91 :ARG2 (s2h / 大) :ARG3 (s2m / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2j / identity-91
                :ARG2 (s2z / 子公司
                    :possessor (s2c2 / company :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))
                :aspect state))
        :aspect state)
    :op2 (s2s / 设-01
        :ARG1 (s2b / 总部 :possessor s2t)
        :ARG3 (s2l / city
            :name (s2n3 / name :op1 "列治文")
            :part-of (s2r / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2p / province :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2e / 设有-01
        :ARG0 s2t
        :ARG1 (s2f / 分部)
        :ARG2 (s2y / city
            :name (s2n6 / name :op1 "列治文山")
            :part-of (s2x / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2w / province :name (s2n8 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 设有-01
        :ARG0 (s3t / 该台 :refer-number singular)
        :ARG1 (s3p / 频道 :quant (s3q / 两) :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3p
        :ARG2 (s3b / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :ARG1-of (s3v / 播放-01 :medium (s3d / 标清) :aspect habitual)
                :name (s3n / name :op1 "1" :op2 "台"))
            :op2 (s3h / broadcast-program
                :name (s3n2 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3w / 播放-01 :medium (s3g / 高清) :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :place (s3y / 全国)
        :medium (s3o / and
            :op1 (s3c1 / 电视 :mod (s3c2 / 有线))
            :op2 (s3c3 / 电视 :mod (s3c4 / 宽带))
            :op3 (s3c5 / 电视 :mod (s3c6 / 卫星)))
        :mod (s3k / 可)
        :aspect state)
    :op4 (s3f / 播放-01
        :ARG1 s3h
        :place (s3s / 系统
            :mod (s3d2 / 电视 :mod (s3d3 / 宽带))
            :possessor (s3cc / company :name (s3n3 / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3j / 初期
            :mod (s3l / 启-01 :ARG0 s3h :ARG1 (s3bb / 播-01 :aspect performance) :aspect performance))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4b / and
            :op1 (s4p / 频道
                :mod (s4m / 主)
                :possessor (s4s / 姊妹台
                    :possessor (s4c / company :name (s4n / name :op1 "城市" :op2 "电视"))
                    :ARG1-of (s4i / identity-91
                        :ARG2 (s4w / company :name (s4n2 / name :op1 "新" :op2 "时代" :op3 "电视"))
                        :aspect state)))
            :op2 (s4q / 频道 :quant (s4r / 两) :unit (s4u / 条) :possessor s4c))
        :aspect state)
    :op2 (s4f / 播放-01
        :ARG0 s4q
        :place (s4g / 全国)
        :manner (s4h / 各自)
        :medium (s4x / 讯号 :mod (s4y / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :polarity -
        :ARG1 (s4v / and
            :op1 (s4v1 / 版 :mod (s4k / country-region :name (s4n3 / name :op1 "加东")))
            :op2 (s4v2 / 版 :mod (s4k2 / country-region :name (s4n4 / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5v / city :name (s5n3 / name :op1 "温哥华")))
    :mod (s5k / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 该台 :refer-number singular)
        :aspect performance)
    :op2 (s6f / 发放-01
        :ARG0 (s6o / government-organization
            :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
            :ARG1-of (s6i / identity-91 :ARG2 (s6r / organization :name (s6n3 / name :op1 "CRTC")) :aspect state))
        :ARG1 (s6l / 牌照
            :mod (s6d / 电视 :mod (s6s / 收费))
            :mod (s6g / 地区性))
        :ARG2 s6t
        :temporal (s6y / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG0 s6t
        :ARG1 (s6b / 播-01 :aspect performance)
        :temporal s6y
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod (s7g / 广播)
            :possessor (s7c / company :name (s7n / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7c
        :ARG1 (s7q / 社群
            :part (s7z / 族裔 :mod (s7m / 少数))
            :place (s7w / 省内))
        :medium (s7y / 语言
            :ARG2-of (s7i / include-91
                :ARG1 (s7o / and
                    :op1 (s7l1 / language :name (s7n3 / name :op1 "粤语"))
                    :op2 (s7l2 / language :name (s7n4 / name :op1 "国语"))
                    :op3 (s7l3 / language :name (s7n5 / name :op1 "旁遮普语"))
                    :op4 (s7d / 等))))
        :aspect habitual)
    :op3 (s7e / 设-01
        :ARG1 (s7h / 总部 :possessor s7c)
        :ARG3 (s7x / road
            :name (s7n6 / name :op1 "市甘比街")
            :place (s7v / city :name (s7n7 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8f / 允许-01
        :polarity -
        :ARG1 (s8t / 该台 :refer-number singular)
        :ARG2 (s8b / 播放-01 :ARG0 s8t :ARG1 (s8g / 广告) :aspect habitual)
        :temporal (s8d / 当年)
        :aspect state)
    :op2 (s8c / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8s / 收费-01 :ARG3 (s8h / 户 :mod (s8i / 定义)) :aspect habitual)
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8l / 限制-01 :mod (s8m / 此) :aspect state)
        :temporal (s8y / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9d / 电视 :mod (s9e / 收费))
            :medium (s9g / language :name (s9n2 / name :op1 "中文"))
            :mod (s9h / 全国性))
        :ARG2 (s9o / government-organization :name (s9n3 / name :op1 "CRTC"))
        :temporal (s9y / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批-01
        :ARG0 (s9a / 当局)
        :ARG1 (s9r / 予-01
            :ARG1 (s9l2 / 牌照 :mod (s9m / 此))
            :ARG2 (s9c / company
                :name (s9n4 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9j / 创办-01
                    :ARG0 (s9z / individual-person
                        :name (s9n5 / name :op1 "章建国")
                        :ARG1-of (s9k / have-rel-role-92
                            :ARG2 (s9x / individual-person :name (s9n6 / name :op1 "章小蕙"))
                            :ARG3 (s9f / 父)))
                    :place (s9u / city :name (s9n7 / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9q / 简称-01
                    :ARG2 (s9v / name :op1 "中文" :op2 "电视")
                    :aspect state))
            :aspect performance)
        :temporal (s9y2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10a / and
        :op1 (s10j / 加入-02
            :ARG0 (s10d / 当局)
            :ARG1 (s10t / 条款)
            :ARG2 (s10l / 牌照
                :possessor (s10z / company :name (s10n / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :op2 (s10x / 限制-02
            :ARG0 s10d
            :ARG1 (s10w / company :name (s10n2 / name :op1 "世界" :op2 "电视"))
            :ARG2 (s10g / 落地-01
                :polarity -
                :ARG0 s10w
                :place (s10p / province :name (s10n3 / name :op1 "卑诗省"))
                :duration (s10q / temporal-quantity
                    :quant (s10u / 两) :unit (s10y / 年)
                    :temporal (s10k / 启-01 :ARG0 s10w :ARG1 (s10b / 播-01 :aspect performance) :aspect performance))
                :aspect process)
            :aspect performance)
        :op3 (s10m / 维持-01
            :ARG0 s10w
            :ARG1 (s10e / 地位
                :mod (s10c / 电视台
                    :medium (s10h / language :name (s10n4 / name :op1 "中文"))
                    :mod (s10i / 唯一)
                    :place (s10o / 省内)))
            :aspect state))
    :ARG2 (s10f / and
        :op1 (s10s / 处于-01
            :ARG0 (s10v / 业
                :mod (s10v1 / 广播)
                :mod (s10v2 / 电视)
                :medium (s10h2 / language :name (s10n5 / name :op1 "中文"))
                :place (s10k2 / country :name (s10n6 / name :op1 "加拿大")))
            :ARG1 (s10y2 / 阶段 :mod (s10y3 / 起步))
            :temporal (s10d2 / 当年)
            :aspect state)
        :op2 (s10n7 / 认为-01
            :ARG0 s10d
            :ARG1 (s10zz / 支持-01
                :ARG0 (s10dd / 地区 :mod (s10cc / city :name (s10n8 / name :op1 "温哥华")))
                :ARG1 (s10ee / 电视台
                    :medium (s10h3 / language :name (s10n9 / name :op1 "中文"))
                    :quant (s10qq / 两) :unit (s10uu / 间)
                    :ARG1-of (s10ff / 竞争-01 :manner (s10mm / 相互) :aspect state))
                :mod (s10nn / 难以)
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 宣布-01
        :ARG0 (s11b / and
            :op1 (s11c / company
                :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
                :possessor (s11p / individual-person
                    :name (s11n2 / name :op1 "冯永发")
                    :ARG1-of (s11i / identity-91
                        :ARG2 (s11m / 商人 :mod (s11h / 华裔) :place (s11v / city :name (s11n3 / name :op1 "温哥华")))
                        :aspect state))
                :mod (s11x / 旗下))
            :op2 (s11e / company :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11s / 收购-01
            :ARG0 s11b
            :ARG1 (s11z / 资产 :possessor (s11w / company :name (s11n5 / name :op1 "中文" :op2 "电视")))
            :instrument (s11q / 斥资-01
                :ARG2 (s11r / monetary-quantity :quant "925万" :unit (s11u / 加元)))
            :aspect performance)
        :temporal (s11y / date-entity :year 1992)
        :aspect performance)
    :op2 (s11g / 收购-01
        :ARG0 s11b
        :ARG1 (s11t / company :name (s11n6 / name :op1 "国泰" :op2 "电视"))
        :instrument (s11k / monetary-quantity :quant "380万" :unit (s11l / 元))
        :mod (s11o / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12c / government-organization :name (s12n / name :op1 "CRTC"))
        :ARG1 (s12j / 交易 :quant (s12q / 两) :unit (s12u / 项))
        :temporal (s12d / date-entity :year 1993 :month (s12m / and :op1 10 :op2 12))
        :aspect performance)
    :op2 (s12b / and-contrast
        :op1 (s12g / 改组-01
            :ARG1 (s12l / 牌照
                :mod (s12e / 电视) :mod (s12f / 地区性)
                :ARG0-of (s12s / 属-02 :ARG1 (s12x / company :name (s12n2 / name :op1 "国泰" :op2 "电视")) :mod (s12o / 原)))
            :end-state (s12y / company :name (s12n3 / name :op1 "城市" :op2 "电视"))
            :aspect performance)
        :op2 (s12h / 改组-01
            :ARG1 (s12k / 牌照
                :mod (s12e2 / 电视) :mod (s12f2 / 全国性)
                :ARG0-of (s12s2 / 属-02 :ARG1 (s12z / company :name (s12n4 / name :op1 "中文" :op2 "电视")) :mod (s12o2 / 原)))
            :end-state (s12w / company :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect performance)
        :mod (s12v / 亦)
        :mod (s12r / 随后)))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13l / 限于-02
            :ARG0 (s13c / company :name (s13n / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13p / province :name (s13n2 / name :op1 "卑诗省") :direction (s13i / 以内))
            :ARG2 (s13g / 广播-01 :ARG0 s13c :aspect activity)
            :ARG1-of (s13k / 继续-01 :aspect activity)
            :temporal (s13t / 后 :op1 (s13r / 改组-01 :aspect performance))
            :aspect state)
        :op2 (s13d / identity-91
            :ARG1 (s13y / 语言 :mod (s13m / 服务) :mod (s13z / 主要))
            :ARG2 (s13o / and
                :op1 (s13l1 / language :name (s13n3 / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13f / 播放-01
            :ARG0 s13c
            :ARG1 (s13j / 节目 :possessor (s13w / company :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13s / 开始-01 :aspect performance)
            :aspect activity))
    :ARG2 (s13h / 制作-01
        :ARG0 s13c
        :ARG1 (s13e / 节目 :quant (s13q / 一些) :mod (s13x / 本地))
        :mod (s13v / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14c / company :name (s14n / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14c
        :ARG1 (s14t / company :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14d / 发展-01
            :ARG0 s14c
            :ARG1 (s14w / company :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :manner (s14m / 集中)
            :aspect process)
        :aspect process)
    :temporal (s14y / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company :name (s15n / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15t / 转型-01
            :ARG0 (s15z / thing :refer-person 3rd :refer-number singular)
            :source (s15c / 电视台 :mod (s15y / 有线))
            :end-state (s15f / 频道 :mod (s15g / 广播) :mod (s15h / 地面))
            :aspect process)
        :op2 (s15j / 加入-02
            :ARG0 s15r
            :ARG1 (s15d / 电视节目 :mod (s15l / 语言 :quant 11 :unit (s15u / 种)))
            :aspect process))
    :temporal (s15x / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16g / 改变-01
        :ARG0 (s16c / company :name (s16n / name :op1 "新" :op2 "时代"))
        :ARG1 (s16i / 初衷)
        :temporal (s16h / 后来)
        :aspect performance)
    :op2 (s16b / 表示-01
        :ARG0 s16c
        :ARG1 (s16f / 放弃-01
            :polarity -
            :ARG0 s16c
            :ARG1 (s16l / 牌照 :possessor (s16t / company :name (s16n2 / name :op1 "城市" :op2 "电视")))
            :mod (s16w / 无意)
            :aspect process)
        :temporal (s16r / 听证会 :mod (s16o / government-organization :name (s16n3 / name :op1 "CRTC")))
        :aspect performance)
    :op3 (s16k / 告吹-00
        :ARG1 (s16p / 计划)
        :mod (s16y / 因此)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17g / 改革-01
            :ARG0 (s17c / company :name (s17n / name :op1 "城市" :op2 "电视"))
            :mod (s17z / 再度)
            :aspect performance)
        :op2 (s17t / 转型-01
            :ARG0 s17c
            :end-state (s17f / 频道 :quant (s17q / 一) :unit (s17u / 个) :mod (s17m / 全)
                :medium (s17l / language :name (s17n2 / name :op1 "普通话")))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17y / 转移-01
            :ARG1 (s17h / 对象 :possessor s17c)
            :ARG2 (s17k / and
                :op1 (s17k1 / 移民 :mod (s17k2 / country :name (s17n3 / name :op1 "中国"))
                    :ARG0-of (s17s / 讲-01 :ARG1 (s17l2 / language :name (s17n4 / name :op1 "普通话"))))
                :op2 (s17k3 / 移民 :mod (s17k4 / country-region :name (s17n5 / name :op1 "台湾"))
                    :ARG0-of (s17s2 / 讲-01 :ARG1 s17l)))
            :ARG3 (s17j / 移民
                :mod (s17j1 / country-region :name (s17n6 / name :op1 "香港"))
                :ARG0-of (s17s3 / 讲-01 :ARG1 (s17l3 / language :name (s17n7 / name :op1 "粤语"))))
            :aspect performance)
        :op4 (s17w / 改为-01
            :ARG0 s17c
            :ARG2 (s17b / 播放-01
                :ARG0 s17c
                :ARG1 (s17e / 节目
                    :ARG1-of (s17x / 制作-01
                        :ARG0 (s17o / and
                            :op1 (s17o1 / 电视台 :place (s17o2 / country-region :name (s17n8 / name :op1 "中国" :op2 "大陆")))
                            :op2 (s17o3 / 电视台 :place (s17o4 / country-region :name (s17n9 / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17i / 增加-01
        :ARG1 (s17m2 / 移民
            :ARG0-of (s17v / 来自-01
                :ARG1 (s17p / and
                    :op1 (s17p1 / country :name (s17n10 / name :op1 "中国"))
                    :op2 (s17p2 / country-region :name (s17n11 / name :op1 "台湾")))
                :aspect state)
            :ARG0-of (s17c2 / 操-01 :ARG1 (s17l4 / language :name (s17n12 / name :op1 "普通话")) :aspect state))
        :manner (s17gg / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and-contrast
    :op1 (s18d / 顶替-01
        :ARG1 (s18w / company :name (s18n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18e / 电视)
            :possessor (s18i / 移民 :mod (s18y / 粤语) :mod (s18h / country-region :name (s18n2 / name :op1 "香港"))))
        :aspect performance)
    :op2 (s18g / 掉往-00
        :ARG1 (s18j / 节目
            :quant (s18q / 部分 :mod (s18x / 小))
            :possessor (s18c / company :name (s18n3 / name :op1 "香港" :op2 "亚洲" :op3 "电视")))
        :ARG2 s18w
        :purpose (s18p / 播放-01 :ARG1 s18j :aspect habitual)
        :mod (s18v / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19s / 申请-01
    :ARG0 (s19c / company :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照 :possessor s19c)
        :source (s19a / 电视 :mod (s19b / 地区性) :mod (s19d / 收费))
        :ARG2 (s19e / 电视 :mod (s19f / 全国性) :mod (s19h / 收费))
        :aspect performance)
    :ARG2 (s19o / government-organization :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19y / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20b / 播放-01
        :ARG0 (s20c / company :name (s20n / name :op1 "城市" :op2 "电视"))
        :ARG1-of (s20k / 开始-01 :aspect performance)
        :place (s20y / 全国)
        :temporal (s20t / date-entity :year 2001 :season (s20u / 秋季))
        :mod (s20v / 亦)
        :aspect activity))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21b / and
            :op1 (s21h / 总部
                :possessor (s21t / 该台 :refer-number singular)
                :mod (s21v / city :name (s21n / name :op1 "温哥华") :part-of (s21w / country-region :name (s21n2 / name :op1 "加西"))))
            :op2 (s21c / company :name (s21n3 / name :op1 "新" :op2 "时代" :op3 "电视")))
        :source (s21o / 旧址
            :place (s21r / road
                :name (s21n4 / name :op1 "百老汇" :op2 "西街")
                :place (s21k / city :name (s21n5 / name :op1 "温哥华" :op2 "市"))))
        :ARG2 (s21s / building
            :name (s21n6 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG0-of (s21z / 属-02
                :ARG1 (s21g / company :name (s21n7 / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21x / 同)))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21u / 采用-01
        :ARG0 s21h
        :ARG1 (s21y / 用具 :mod (s21q / 摄影) :mod (s21p / 制式 :mod (s21e / 数码)))
        :manner (s21f / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22s / 申请-01
        :ARG0 (s22c / company :name (s22n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22b / 创办-01
            :ARG0 s22c
            :ARG1 (s22p / 频道 :mod (s22d / 另) :quant (s22q / 一) :unit (s22u / 条) :mod (s22e / 全国性) :mod (s22f / 收费))
            :aspect process)
        :ARG2 (s22o / government-organization :name (s22n2 / name :op1 "CRTC"))
        :manner (s22m / 名义
            :possessor (s22t / broadcast-program :name (s22n3 / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22y / date-entity :year 2008)
        :aspect performance)
    :op2 (s22g / 播放-01
        :ARG0 s22p
        :ARG1 (s22j / 节目 :medium (s22l / language :name (s22n4 / name :op1 "普通话")))
        :mod (s22x / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请)
        :temporal (s23d / date-entity :year 2009)
        :mod (s23c / 曾)
        :aspect performance)
    :ARG2 (s23k / 启-01
        :polarity -
        :ARG0 (s23t / 该台 :refer-number singular)
        :ARG1 (s23g / 播-01 :aspect performance)
        :mod (s23y / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24s / 申请-01
        :ARG0 (s24c / company :name (s24n / name :op1 "新" :op2 "时代"))
        :ARG1 (s24b / 创办-01
            :ARG0 s24c
            :ARG1 (s24t / broadcast-program :name (s24n2 / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :mod (s24z / 遂)
        :mod (s24x / 重新)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 s24s
        :temporal (s24e / date-entity :year 2013 :month 2)
        :mod (s24y / 再次)
        :aspect performance)
    :op3 (s24k / 启-01
        :ARG0 s24t
        :ARG1 (s24g / 播-01 :aspect performance)
        :manner (s24m / 名义
            :possessor (s24h / broadcast-program :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :temporal (s24f / date-entity :year 2013 :month 5 :day 23)
        :mod (s24w / 再)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25f / 频道 :mod (s25m / 主) :possessor (s25c / company :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25v / 电视剧 :quant (s25q / 三) :unit (s25u / 套))
        :frequency (s25r / rate-entity-91 :ARG1 1 :ARG2 (s25t / temporal-quantity :quant 1 :unit (s25d / 天)))
        :temporal (s25x / 现时)
        :mod (s25z / 重点)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25v
        :ARG2 (s25b / and
            :op1 (s25b1 / country-region :name (s25n2 / name :op1 "中国" :op2 "大陆"))
            :op2 (s25b2 / country-region :name (s25n3 / name :op1 "台湾")))
        :mod (s25y / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26v / 电视剧 :mod (s26m / 该) :quant (s26q / 三) :unit (s26u / 文件))
    :frequency (s26r / rate-entity-91 :ARG1 2 :ARG2 (s26t / temporal-quantity :quant 1 :unit (s26d / 天)))
    :purpose (s26a / and
        :op1 (s26g / 配合-01
            :ARG1 (s26f / 覆盖-01
                :ARG0 (s26c / 该台 :refer-number singular)
                :ARG1 (s26l / 两岸 :mod (s26e / 东西))
                :instrument (s26x / 讯号 :mod (s26y / 单一))
                :aspect state)
            :aspect state)
        :op2 (s26h / 迎合-01
            :ARG0 s26p
            :ARG1 (s26o / 观众 :mod (s26z / 时区 :mod (s26w / 不同)))
            :aspect state))
    :mod (s26k / 亦)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27z / 自制-01
        :ARG0 (s27c / company :name (s27n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27j / 节目 :mod (s27d / 电视))
        :purpose (s27m / 满足-01
            :ARG0 s27c
            :ARG2 (s27t / 条款
                :mod (s27e / 制作) :mod (s27l / 本地)
                :ARG1-of (s27f / 定下-01
                    :ARG0 (s27o / government-organization :name (s27n2 / name :op1 "CRTC"))
                    :aspect performance))
            :aspect process)
        :mod (s27y / 亦)
        :aspect habitual)
    :ARG2 (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27k / 节目 :mod (s27h / 电视))
        :source (s27i / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28j / 节目
            :mod (s28z / 自制) :mod (s28x / 新闻)
            :possessor (s28c / company :name (s28n / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28i / identity-91
                :ARG2 (s28b / broadcast-program :name (s28n2 / name :op1 "晚间" :op2 "新闻"))
                :aspect state))
        :temporal (s28d / date-entity :dayperiod (s28e / 每晚) :time 19h30m)
        :mod (s28y / 现时)
        :aspect habitual)
    :op2 (s28q / and-contrast
        :op1 (s28r / identity-91
            :ARG1 (s28l / 长度 :mod (s28k / 节目) :temporal (s28w / 工作日))
            :ARG2 (s28t / temporal-quantity :quant 1 :unit (s28u / 小时))
            :aspect state)
        :op2 (s28v / identity-91
            :ARG1 (s28l2 / 长度 :mod (s28k2 / 节目) :temporal (s28w2 / 周末))
            :ARG2 (s28t2 / temporal-quantity :quant 0.5 :unit (s28u2 / 小时))
            :aspect state))
    :op3 (s28g / 回放-00
        :ARG1 s28j
        :temporal (s28h / and
            :op1 (s28h1 / date-entity :dayperiod (s28h2 / 当晚) :time 23h30m)
            :op2 (s28h3 / date-entity :weekday (s28h4 / 星期六) :time 23h40m)
            :op3 (s28h5 / date-entity :weekday (s28h6 / 星期日) :time 23h50m))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29z / 直播室
            :place (s29b / building :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29e / and
            :op1 (s29e1 / individual-person :name (s29n2 / name :op1 "邱荣"))
            :op2 (s29e2 / individual-person :name (s29n3 / name :op1 "叶一滔"))
            :op3 (s29e3 / individual-person :name (s29n4 / name :op1 "成松子")))
        :ARG1 (s29f / 主播)
        :manner (s29m / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 节目
            :mod (s30k / 新闻)
            :possessor (s30b / and
                :op1 (s30d / company
                    :name (s30n2 / name :op1 "中央" :op2 "电视台")
                    :place (s30e / country :name (s30n3 / name :op1 "中国")))
                :op2 (s30f / company
                    :name (s30n4 / name :op1 "TVBS")
                    :place (s30g / country-region :name (s30n5 / name :op1 "台湾")))))
        :instrument (s30h / 技术 :mod (s30l / 卫星))
        :mod (s30m / 亦)
        :aspect habitual)
    :op2 (s30o / 播出-01
        :ARG1 s30j
        :temporal (s30p / 时间 :mod (s30q / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30r / 节目
            :mod (s30s / 种类 :mod (s30t / 其它))
            :ARG1-of (s30u / have-example-91
                :ARG2 (s30v / and
                    :op1 (s30v1 / broadcast-program :name (s30w1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30v2 / broadcast-program :name (s30w2 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30v3 / broadcast-program :name (s30w3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30v4 / broadcast-program :name (s30w4 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30v5 / broadcast-program :name (s30w5 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30v6 / broadcast-program :name (s30w6 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30v7 / broadcast-program :name (s30w7 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30v8 / broadcast-program :name (s30w8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30x / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and-contrast
    :op1 (s31i / 介乎-01
        :ARG0 (s31t / 时段
            :mod (s31m / 节目)
            :medium (s31l / language :name (s31n / name :op1 "韩语"))
            :possessor (s31c / company :name (s31n2 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31b / and
            :op1 (s31d / date-entity :time 10h00m)
            :op2 (s31e / date-entity :time 12h00m))
        :aspect state)
    :op2 (s31j / 介乎-01
        :ARG0 (s31u / 时段
            :mod (s31o / 节目)
            :medium (s31p / language :name (s31n3 / name :op1 "越南语")))
        :ARG1 (s31q / and
            :op1 (s31f / date-entity :time 1h30m)
            :op2 (s31g / date-entity :time 4h00m))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1e)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2s)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3f)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4f)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6c)
               (document-creation-time :before s6f)
               (document-creation-time :before s6q)
               (document-creation-time :before s7l)
               (document-creation-time :before s7s)
               (document-creation-time :before s7e)
               (document-creation-time :before s8f)
               (document-creation-time :before s8c)
               (document-creation-time :before s8q)
               (document-creation-time :before s9s)
               (document-creation-time :before s9p)
               (document-creation-time :before s10x)
               (document-creation-time :before s10j)
               (document-creation-time :before s10m)
               (document-creation-time :before s10s)
               (document-creation-time :before s10n7)
               (document-creation-time :before s11d)
               (document-creation-time :before s11s)
               (document-creation-time :before s11g)
               (document-creation-time :before s12p)
               (document-creation-time :before s12g)
               (document-creation-time :before s12h)
               (s12p :before s12g)
               (s12p :before s12h)
               (document-creation-time :before s13l)
               (document-creation-time :before s13d)
               (document-creation-time :before s13f)
               (document-creation-time :before s13h)
               (s13r :before s13l)
               (document-creation-time :before s14p)
               (document-creation-time :before s14s)
               (document-creation-time :before s15p)
               (document-creation-time :before s15t)
               (document-creation-time :before s15j)
               (document-creation-time :before s16g)
               (document-creation-time :before s16b)
               (document-creation-time :before s16f)
               (document-creation-time :before s16k)
               (document-creation-time :before s17g)
               (document-creation-time :before s17t)
               (document-creation-time :before s17y)
               (document-creation-time :before s17w)
               (document-creation-time :before s17i)
               (document-creation-time :before s18d)
               (document-creation-time :before s18g)
               (document-creation-time :before s19s)
               (document-creation-time :before s19g)
               (document-creation-time :before s20p)
               (document-creation-time :before s20b)
               (document-creation-time :before s21m)
               (document-creation-time :before s21u)
               (document-creation-time :before s22s)
               (document-creation-time :before s22g)
               (document-creation-time :before s23p)
               (document-creation-time :before s23k)
               (document-creation-time :before s24s)
               (document-creation-time :before s24p)
               (document-creation-time :before s24k)
               (document-creation-time :overlap s25p)
               (document-creation-time :overlap s25g)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s27z)
               (document-creation-time :overlap s27g)
               (document-creation-time :overlap s28p)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s28v)
               (document-creation-time :overlap s28g)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30i)
               (document-creation-time :overlap s30o)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31i)
               (document-creation-time :overlap s31j))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2s)
            (author :full-affirmative s2e)
            (author :full-affirmative s3e)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3f)
            (author :full-affirmative s4d)
            (author :full-affirmative s4f)
            (author :full-negative s4e)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e)
            (author :full-negative s8f)
            (author :full-affirmative s8c)
            (author :full-affirmative s8q)
            (author :full-affirmative s9s)
            (author :full-affirmative s9p)
            (author :full-affirmative s10j)
            (author :full-affirmative s10x)
            (author :full-negative s10g)
            (author :full-affirmative s10m)
            (author :full-affirmative s10s)
            (author :full-affirmative s10n7)
            (author :partial-negative s10zz)
            (author :full-affirmative s11d)
            (author :full-affirmative s11s)
            (author :full-affirmative s11g)
            (author :full-affirmative s12p)
            (author :full-affirmative s12g)
            (author :full-affirmative s12h)
            (author :full-affirmative s13l)
            (author :full-affirmative s13d)
            (author :full-affirmative s13f)
            (author :full-affirmative s13h)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16b)
            (author :full-negative s16f)
            (author :full-affirmative s16k)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s17y)
            (author :full-affirmative s17w)
            (author :full-affirmative s17i)
            (author :full-affirmative s18d)
            (author :full-affirmative s18g)
            (author :full-affirmative s19s)
            (author :full-affirmative s19g)
            (author :full-affirmative s20p)
            (author :full-affirmative s20b)
            (author :full-affirmative s21m)
            (author :full-affirmative s21u)
            (author :full-affirmative s22s)
            (author :full-affirmative s22g)
            (author :full-affirmative s23p)
            (author :full-negative s23k)
            (author :full-affirmative s24s)
            (author :full-affirmative s24p)
            (author :full-affirmative s24k)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s27z)
            (author :full-affirmative s27g)
            (author :full-affirmative s28p)
            (author :full-affirmative s28r)
            (author :full-affirmative s28v)
            (author :full-affirmative s28g)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30o)
            (author :full-affirmative s30z)
            (author :full-affirmative s31i)
            (author :full-affirmative s31j))
    :coref ((s1c :same-entity s2t)
            (s1c :same-entity s3t)
            (s1c :same-entity s6t)
            (s5w :same-entity s7c)
            (s7c :same-entity s9w)
            (s9p :same-event s12p)
            (s14t :same-entity s15z)
            (s19s :same-event s20s)
            (s22s :same-event s23s)
            (s22t :same-entity s24t)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / identity-91
        :ARG1 (s1c / company
            :name (s1d / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1e / 电视台
            :place (s1f / country
                :name (s1g / name :op1 "加拿大"))
            :quant (s1h / 一)
            :unit (s1i / 间)
            :mod (s1j / 收费-01
                :aspect state))
        :aspect state)
    :op2 (s1k / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1m / name :op1 "普通话"))
        :temporal (s1n / 时段
            :mod (s1o / 大部分))
        :aspect habitual)
    :op3 (s1p / 设有-01
        :ARG0 s1c
        :ARG1 (s1q / 时段
            :mod (s1r / 节目)
            :medium (s1s / and
                :op1 (s1t / language
                    :name (s1u / name :op1 "韩语"))
                :op2 (s1v / language
                    :name (s1w / name :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / identity-91
        :ARG1 (s2c / 股东
            :possessor (s2d / 该台)
            :ARG1-of (s2e / have-degree-91
                :ARG2 (s2f / 大)
                :ARG3 (s2g / 最)))
        :ARG2 (s2h / company
            :name (s2i / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2j / identity-91
                :ARG2 (s2k / 子公司
                    :possessor (s2l / company
                        :name (s2m / name :op1 "新" :op2 "时代" :op3 "集团")))
                :aspect state))
        :aspect state)
    :op2 (s2n / 设-01
        :ARG1 (s2o / 总部
            :possessor s2h)
        :ARG3 (s2p / city
            :name (s2q / name :op1 "列治文")
            :part-of (s2r / local-region
                :name (s2s / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2t / province
                    :name (s2u / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2v / 设有-01
        :ARG0 s2h
        :ARG1 (s2w / 分部)
        :ARG2 (s2x / city
            :name (s2y / name :op1 "列治文山")
            :part-of (s2z / local-region
                :name (s2a2 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2b2 / province
                    :name (s2c2 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 设有-01
        :ARG0 (s3c / 该台)
        :ARG1 (s3d / 频道
            :quant (s3e / 两)
            :unit (s3f / 条))
        :temporal (s3g / 现时)
        :aspect state)
    :op2 (s3h / identity-91
        :ARG1 s3d
        :ARG2 (s3i / and
            :op1 (s3j / 频道
                :mod (s3k / 主)
                :ARG1-of (s3l / 播放-01
                    :medium (s3m / 标清)
                    :aspect habitual))
            :op2 (s3n / broadcast-program
                :name (s3o / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3p / 播放-01
                    :medium (s3q / 高清)
                    :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3j
        :place (s3s / 全国)
        :medium (s3t / and
            :op1 (s3u / 电视
                :mod (s3v / 有线))
            :op2 (s3w / 电视
                :mod (s3x / 宽带))
            :op3 (s3y / 电视
                :mod (s3z / 卫星)))
        :mod (s3a2 / 可)
        :aspect state)
    :op4 (s3b2 / 播放-01
        :ARG1 s3n
        :place (s3c2 / 系统
            :mod (s3d2 / 电视
                :mod (s3e2 / 宽带))
            :possessor (s3f2 / company
                :name (s3g2 / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3h2 / 初期
            :mod (s3i2 / 启-01
                :ARG0 s3c
                :ARG1 (s3j2 / 播-01
                    :aspect performance)
                :aspect performance))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 不同-01
        :ARG0 (s4c / and
            :op1 (s4d / 频道
                :quant (s4e / 两)
                :unit (s4f / 条)
                :possessor (s4g / company
                    :name (s4h / name :op1 "城市" :op2 "电视")))
            :op2 (s4i / 频道
                :mod (s4j / 主)
                :possessor (s4k / company
                    :name (s4l / name :op1 "新" :op2 "时代" :op3 "电视")
                    :ARG1-of (s4m / identity-91
                        :ARG2 (s4n / 姊妹台
                            :possessor s4g)
                        :aspect state))))
        :aspect state)
    :op2 (s4o / 播放-01
        :ARG1 s4d
        :place (s4p / 全国)
        :manner (s4q / 各自)
        :instrument (s4r / 讯号
            :mod (s4s / 同一))
        :aspect habitual)
    :op3 (s4t / 设-01
        :polarity -
        :ARG1 (s4u / and
            :op1 (s4v / 版
                :mod (s4w / country-region
                    :name (s4x / name :op1 "加东")))
            :op2 (s4y / 版
                :mod (s4z / country-region
                    :name (s4a2 / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 追溯-02
    :ARG0 (s5b / 历史
        :possessor (s5c / company
            :name (s5d / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5e / company
        :name (s5f / name :op1 "世界" :op2 "电视")
        :place (s5g / city
            :name (s5h / name :op1 "温哥华")))
    :mod (s5i / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 创办-01
        :ARG0 (s6c / individual-person
            :name (s6d / name :op1 "刘天均"))
        :ARG1 (s6e / 该台)
        :aspect performance)
    :op2 (s6f / 发放-01
        :ARG0 (s6g / government-organization
            :name (s6h / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
            :ARG1-of (s6i / identity-91
                :ARG2 (s6j / organization
                    :name (s6k / name :op1 "CRTC"))))
        :ARG1 (s6l / 牌照
            :mod (s6m / 地区性)
            :mod (s6n / 电视
                :mod (s6o / 收费-01
                    :aspect state)))
        :ARG2 s6e
        :mod (s6p / 获)
        :temporal (s6q / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6r / 启-01
        :ARG0 s6e
        :ARG1 (s6s / 播-01
            :aspect performance)
        :temporal s6q
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 限于-01
        :ARG0 (s7c / 范围
            :mod (s7d / 广播)
            :possessor (s7e / company
                :name (s7f / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7g / province
            :name (s7h / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7i / 服务-01
        :ARG0 s7e
        :ARG1 (s7j / 社群
            :part (s7k / 族裔
                :mod (s7l / 少数))
            :place (s7m / 省
                :direction (s7n / 内)))
        :medium (s7o / 语言
            :ARG2-of (s7p / include-91
                :ARG1 (s7q / and
                    :op1 (s7r / language
                        :name (s7s / name :op1 "粤语"))
                    :op2 (s7t / language
                        :name (s7u / name :op1 "国语"))
                    :op3 (s7v / language
                        :name (s7w / name :op1 "旁遮普语"))
                    :op4 (s7x / 等))))
        :aspect habitual)
    :op3 (s7y / 设-01
        :ARG1 (s7z / 总部
            :possessor s7e)
        :ARG3 (s7a2 / road
            :name (s7b2 / name :op1 "市甘比街")
            :place (s7c2 / city
                :name (s7d2 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 允许-01
        :polarity -
        :ARG1 (s8c / 该台)
        :ARG2 (s8d / 播放-01
            :ARG0 s8c
            :ARG1 (s8e / 广告)
            :aspect process)
        :temporal (s8f / 当年)
        :mod (s8g / 并)
        :aspect state)
    :op2 (s8h / 来自-01
        :ARG0 (s8i / 收入)
        :ARG1 (s8j / 收费-01
            :ARG3 (s8k / 户
                :mod (s8l / 定义)))
        :aspect state)
    :op3 (s8m / 取消-01
        :ARG1 (s8n / 限制
            :mod (s8o / 此))
        :temporal (s8p / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9b / 申请-01
        :ARG0 (s9c / company
            :name (s9d / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9e / 牌照
            :mod (s9f / 全国性)
            :mod (s9g / 电视
                :mod (s9h / 收费-01
                    :aspect state))
            :medium (s9i / language
                :name (s9j / name :op1 "中文")))
        :ARG2 (s9k / government-organization
            :name (s9l / name :op1 "CRTC"))
        :temporal (s9m / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9n / 批-01
        :ARG0 (s9o / 当局)
        :ARG1 (s9p / 予-01
            :ARG1 (s9q / 牌照
                :mod (s9r / 此))
            :ARG2 (s9s / company
                :name (s9t / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9u / 创办-01
                    :ARG0 (s9v / individual-person
                        :name (s9w / name :op1 "章建国")
                        :ARG1-of (s9x / have-rel-role-92
                            :ARG2 (s9y / individual-person
                                :name (s9z / name :op1 "章小蕙"))
                            :ARG3 (s9a2 / 父)))
                    :place (s9b2 / city
                        :name (s9c2 / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9d2 / 简称-01
                    :ARG2 (s9e2 / name :op1 "中文" :op2 "电视"))))
        :temporal (s9f2 / date-entity
            :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / have-cause-91
    :ARG1 (s10b / 维持-01
        :ARG0 (s10c / company
            :name (s10d / name :op1 "世界" :op2 "电视"))
        :ARG1 (s10e / 地位
            :possessor (s10f / 电视台
                :mod (s10g / 中文)
                :mod (s10h / 唯一)
                :place (s10i / 省
                    :direction (s10j / 内))
                :possessor s10c))
        :mod (s10k / 得以)
        :aspect state)
    :ARG2 (s10l / have-reason-91
        :ARG1 (s10m / 加入-02
            :ARG0 (s10n / 当局)
            :ARG1 (s10o / 条款
                :ARG0-of (s10p / 限制-01
                    :ARG1 (s10q / 落地-01
                        :polarity -
                        :ARG1 (s10r / 该台)
                        :place (s10s / province
                            :name (s10t / name :op1 "卑诗省"))
                        :mod (s10u / 不能)
                        :duration (s10v / temporal-quantity
                            :quant (s10w / 两)
                            :unit (s10x / 年)
                            :temporal (s10y / 启-01
                                :ARG0 s10r
                                :ARG1 (s10z / 播-01
                                    :aspect performance)
                                :aspect performance))
                        :aspect state)
                    :aspect state))
            :ARG2 (s10a2 / 牌照
                :possessor (s10b2 / company
                    :name (s10c2 / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :ARG2 (s10d2 / and
            :op1 (s10e2 / 处于-01
                :ARG0 (s10f2 / 业
                    :mod (s10g2 / 广播)
                    :mod (s10h2 / 电视
                        :mod (s10i2 / language
                            :name (s10j2 / name :op1 "中文")))
                    :place (s10k2 / country
                        :name (s10l2 / name :op1 "加拿大")))
                :ARG1 (s10m2 / 阶段
                    :mod (s10n2 / 起步))
                :temporal (s10o2 / 当年)
                :aspect state)
            :op2 (s10p2 / 认为-01
                :ARG0 s10n
                :ARG1 (s10q2 / 支持-01
                    :ARG0 (s10r2 / 地区
                        :mod (s10s2 / city
                            :name (s10t2 / name :op1 "温哥华")))
                    :ARG1 (s10u2 / 电视台
                        :quant (s10v2 / 两)
                        :unit (s10w2 / 间)
                        :mod (s10x2 / 中文)
                        :ARG0-of (s10y2 / 竞争-01
                            :manner (s10z2 / 相互)
                            :aspect state))
                    :mod (s10a3 / 难以)
                    :aspect state)
                :aspect state)))
    :aspect state)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 宣布-01
        :ARG0 (s11c / company
            :name (s11d / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11e / individual-person
                :name (s11f / name :op1 "冯永发")
                :ARG1-of (s11g / identity-91
                    :ARG2 (s11h / 商人
                        :mod (s11i / 华裔)
                        :place (s11j / city
                            :name (s11k / name :op1 "温哥华")))))
            :mod (s11l / 旗下)
            :companion (s11m / company
                :name (s11n / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11o / 斥资-01
            :ARG1 (s11p / 收购-01
                :ARG0 s11c
                :ARG1 (s11q / 资产
                    :possessor (s11r / company
                        :name (s11s / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :ARG2 (s11t / monetary-quantity
                :quant "925万"
                :unit (s11u / 加元))
            :aspect process)
        :temporal (s11v / date-entity
            :year 1992)
        :aspect performance)
    :op2 (s11w / 收购-01
        :ARG0 s11c
        :ARG1 (s11x / company
            :name (s11y / name :op1 "国泰" :op2 "电视"))
        :instrument (s11z / monetary-quantity
            :quant "380万"
            :unit (s11a2 / 元))
        :mod (s11b2 / 同时)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12b / 批准-01
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "CRTC"))
        :ARG1 (s12e / 交易
            :quant (s12f / 两)
            :unit (s12g / 项))
        :temporal (s12h / date-entity
            :year 1993
            :month (s12i / and :op1 10 :op2 12))
        :aspect performance)
    :op2 (s12j / and
        :op1 (s12k / 改组-01
            :ARG1 (s12l / 牌照
                :mod (s12m / 地区性)
                :mod (s12n / 电视)
                :ARG0-of (s12o / 属-02
                    :ARG1 (s12p / company
                        :name (s12q / name :op1 "国泰" :op2 "电视"))
                    :mod (s12r / 原)
                    :aspect state))
            :end-state (s12s / company
                :name (s12t / name :op1 "城市" :op2 "电视"))
            :mod (s12u / 亦)
            :aspect performance)
        :op2 (s12v / 改组-01
            :ARG1 (s12w / 牌照
                :mod (s12x / 全国性)
                :mod (s12y / 电视)
                :ARG0-of (s12z / 属-02
                    :ARG1 (s12a2 / company
                        :name (s12b2 / name :op1 "中文" :op2 "电视"))
                    :mod (s12c2 / 原)
                    :aspect state))
            :end-state (s12d2 / company
                :name (s12e2 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 限于-02
        :ARG0 (s13c / company
            :name (s13d / name :op1 "城市" :op2 "电视"))
        :ARG1 (s13e / province
            :name (s13f / name :op1 "卑诗省")
            :direction (s13g / 以内))
        :ARG2 (s13h / 广播-01
            :ARG0 s13c
            :aspect activity)
        :ARG1-of (s13i / 继续-01
            :aspect activity)
        :temporal (s13j / 后
            :op1 (s13k / 改组-01
                :aspect performance))
        :aspect state)
    :op2 (s13l / identity-91
        :ARG1 (s13m / 语言
            :mod (s13n / 服务)
            :mod (s13o / 主要))
        :ARG2 (s13p / and
            :op1 (s13q / language
                :name (s13r / name :op1 "粤语"))
            :op2 (s13s / language
                :name (s13t / name :op1 "普通话")))
        :aspect state)
    :op3 (s13u / but-91
        :ARG1 (s13v / 播放-01
            :ARG0 s13c
            :ARG1 (s13w / 节目
                :possessor (s13x / company
                    :name (s13y / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13z / 开始-01
                :aspect performance)
            :aspect habitual)
        :ARG2 (s13a2 / 制作-01
            :ARG0 s13c
            :ARG1 (s13b2 / 节目
                :mod (s13c2 / 本地)
                :quant (s13d2 / 一些))
            :mod (s13e2 / 也)
            :mod (s13f2 / 会)
            :aspect habitual)))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14b / company
        :name (s14c / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14d / 售予-00
        :ARG0 s14b
        :ARG1 (s14e / company
            :name (s14f / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14g / company
            :name (s14h / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :purpose (s14i / 集中-01
        :ARG0 s14b
        :ARG1 (s14j / 发展-01
            :ARG0 s14b
            :ARG1 (s14k / company
                :name (s14l / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect process)
        :aspect process)
    :temporal (s14m / date-entity
        :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 计划-01
        :ARG0 (s15c / company
            :name (s15d / name :op1 "罗渣士"))
        :ARG1 (s15e / 转型-01
            :ARG0 (s15f / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15g / 电视台
                :mod (s15h / 有线))
            :end-state (s15i / 频道
                :mod (s15j / 地面)
                :mod (s15k / 广播))
            :aspect process)
        :temporal (s15l / 当时)
        :aspect endeavor)
    :op2 (s15m / 加入-02
        :ARG0 s15c
        :ARG1 (s15n / 电视节目
            :mod (s15o / 语言
                :quant 11
                :unit (s15p / 种)))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / have-reason-91
    :ARG1 (s16b / 告吹-00
        :ARG1 (s16c / 计划)
        :aspect performance)
    :ARG2 (s16d / and
        :op1 (s16e / 改变-01
            :ARG0 (s16f / company
                :name (s16g / name :op1 "新" :op2 "时代"))
            :ARG1 (s16h / 初衷)
            :temporal (s16i / 后来)
            :aspect performance)
        :op2 (s16j / 表示-01
            :ARG0 s16f
            :ARG1 (s16k / 放弃-01
                :polarity -
                :ARG0 s16f
                :ARG1 (s16l / 牌照
                    :possessor (s16m / company
                        :name (s16n / name :op1 "城市" :op2 "电视")))
                :mod (s16o / 无意)
                :aspect process)
            :place (s16p / 听证会
                :mod (s16q / government-organization
                    :name (s16r / name :op1 "CRTC")))
            :aspect performance))
    :aspect state)

# ::snt 17
# sentence level graph:
(s17a / have-cause-91
    :ARG1 (s17b / and
        :op1 (s17c / 改革-01
            :ARG0 (s17d / company
                :name (s17e / name :op1 "城市" :op2 "电视"))
            :mod (s17f / 再度)
            :aspect performance)
        :op2 (s17g / 转型-01
            :ARG0 s17d
            :end-state (s17h / 频道
                :quant (s17i / 一)
                :unit (s17j / 个)
                :mod (s17k / 全)
                :medium (s17l / language
                    :name (s17m / name :op1 "普通话")))
            :temporal (s17n / date-entity
                :year 1998
                :month 6
                :day 1)
            :aspect performance)
        :op3 (s17o / 转移-01
            :ARG1 (s17p / 对象)
            :source (s17q / 移民
                :mod (s17r / country-region
                    :name (s17s / name :op1 "香港"))
                :ARG0-of (s17t / 讲-01
                    :ARG1 (s17u / language
                        :name (s17v / name :op1 "粤语"))
                    :aspect habitual))
            :goal (s17w / and
                :op1 (s17x / 移民
                    :mod (s17y / country
                        :name (s17z / name :op1 "中国"))
                    :ARG0-of (s17a2 / 讲-01
                        :ARG1 (s17b2 / language
                            :name (s17c2 / name :op1 "普通话"))
                        :aspect habitual))
                :op2 (s17d2 / 移民
                    :mod (s17e2 / country-region
                        :name (s17f2 / name :op1 "台湾"))
                    :ARG0-of (s17g2 / 讲-01
                        :ARG1 (s17h2 / language
                            :name (s17i2 / name :op1 "普通话"))
                        :aspect habitual)))
            :aspect performance)
        :op4 (s17j2 / 改为-01
            :ARG2 (s17k2 / 播放-01
                :ARG0 s17d
                :ARG1 (s17l2 / 节目
                    :ARG1-of (s17m2 / 制作-01
                        :ARG0 (s17n2 / and
                            :op1 (s17o2 / 电视台
                                :mod (s17p2 / country-region
                                    :name (s17q2 / name :op1 "中国" :op2 "大陆")))
                            :op2 (s17r2 / 电视台
                                :mod (s17s2 / country-region
                                    :name (s17t2 / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17u2 / 增加-01
        :ARG1 (s17v2 / 移民
            :ARG0-of (s17w2 / 操-01
                :ARG1 (s17x2 / language
                    :name (s17y2 / name :op1 "普通话"))
                :aspect habitual)
            :ARG1-of (s17z2 / 来自-01
                :ARG1 (s17a3 / and
                    :op1 (s17b3 / country
                        :name (s17c3 / name :op1 "中国"))
                    :op2 (s17d3 / country-region
                        :name (s17e3 / name :op1 "台湾")))
                :aspect state))
        :manner (s17f3 / 逐渐)
        :aspect process)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18a / and-contrast
    :op1 (s18b / 顶替-01
        :ARG0 (s18c / company
            :name (s18d / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18e / 市场
            :mod (s18f / 电视)
            :possessor (s18g / 移民
                :mod (s18h / country-region
                    :name (s18i / name :op1 "香港"))
                :medium (s18j / language
                    :name (s18k / name :op1 "粤语"))))
        :aspect performance)
    :op2 (s18l / 掉往-00
        :ARG1 (s18m / 节目
            :quant (s18n / 部分
                :mod (s18o / 小))
            :possessor (s18p / company
                :name (s18q / name :op1 "香港" :op2 "亚洲" :op3 "电视")))
        :ARG2 s18c
        :purpose (s18r / 播放-01
            :ARG0 s18c
            :ARG1 s18m
            :aspect habitual)
        :mod (s18s / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19b / company
        :name (s19c / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19d / 改为-01
        :ARG1 (s19e / 牌照
            :possessor s19b)
        :ARG2 (s19f / 电视
            :mod (s19g / 全国性)
            :mod (s19h / 收费-01
                :aspect state))
        :source (s19i / 电视
            :mod (s19j / 地区性)
            :mod (s19k / 收费-01
                :aspect state))
        :aspect process)
    :ARG2 (s19l / government-organization
        :name (s19m / name :op1 "CRTC"))
    :temporal (s19n / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 批-01
        :ARG1 (s20c / 申请)
        :temporal (s20d / date-entity
            :year 2001
            :month 5)
        :aspect performance)
    :op2 (s20e / 播放-01
        :ARG0 (s20f / company
            :name (s20g / name :op1 "城市" :op2 "电视"))
        :place (s20h / 全国)
        :ARG1-of (s20i / 开始-01
            :aspect performance)
        :mod (s20j / 亦)
        :temporal (s20k / date-entity
            :year 2001
            :season (s20l / 秋季))
        :aspect habitual))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 迁至-01
        :ARG1 (s21c / 总部
            :possessor (s21d / 该台)
            :part-of (s21e / 温哥华
                :mod (s21f / 加西)))
        :ARG2 (s21g / building
            :name (s21h / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG0-of (s21i / 属-02
                :ARG1 (s21j / company
                    :name (s21k / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21l / 同)
                :aspect state))
        :source (s21m / 旧址
            :place (s21n / road
                :name (s21o / name :op1 "百老汇" :op2 "西街")
                :place (s21p / city
                    :name (s21q / name :op1 "温哥华" :op2 "市"))))
        :companion (s21r / company
            :name (s21s / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21t / date-entity
            :year 2006
            :month 2)
        :aspect performance)
    :op2 (s21u / 采用-01
        :ARG0 s21c
        :ARG1 (s21v / 用具
            :mod (s21w / 摄影)
            :mod (s21x / 数码制式))
        :manner (s21y / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 申请-01
    :ARG0 (s22b / company
        :name (s22c / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22d / 创办-01
        :ARG0 s22b
        :ARG1 (s22e / 频道
            :mod (s22f / 另)
            :quant (s22g / 一)
            :unit (s22h / 条)
            :mod (s22i / 全国性)
            :mod (s22j / 电视
                :mod (s22k / 收费-01
                    :aspect state))
            :ARG0-of (s22l / 播放-01
                :ARG1 (s22m / 节目
                    :medium (s22n / language
                        :name (s22o / name :op1 "普通话")))
                :mod (s22p / 主要)
                :aspect habitual))
        :aspect process)
    :ARG2 (s22q / government-organization
        :name (s22r / name :op1 "CRTC"))
    :manner (s22s / 名义
        :mod (s22t / broadcast-program
            :name (s22u / name :op1 "Talentvision" :op2 "II")))
    :temporal (s22v / date-entity
        :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23b / 批-01
        :ARG1 (s23c / 申请)
        :mod (s23d / 曾)
        :temporal (s23e / date-entity
            :year 2009)
        :aspect performance)
    :ARG2 (s23f / 启-01
        :polarity -
        :ARG0 (s23g / 该台)
        :ARG1 (s23h / 播-01
            :aspect performance)
        :mod (s23i / 一直)
        :mod (s23j / 未能)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24b / 申请-01
        :ARG0 (s24c / company
            :name (s24d / name :op1 "新" :op2 "时代"))
        :ARG1 (s24e / 创办-01
            :ARG0 s24c
            :ARG1 (s24f / broadcast-program
                :name (s24g / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (s24h / 遂)
        :mod (s24i / 重新)
        :temporal (s24j / date-entity
            :year 2012
            :month 6)
        :aspect performance)
    :op2 (s24k / 批-01
        :ARG1 (s24l / 申请)
        :mod (s24m / 再次)
        :temporal (s24n / date-entity
            :year 2013
            :month 2)
        :aspect performance)
    :op3 (s24o / 启-01
        :ARG0 s24c
        :ARG1 (s24p / 播-01
            :aspect performance)
        :mod (s24q / 再)
        :manner (s24r / 名义
            :mod (s24s / broadcast-program
                :name (s24t / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :temporal (s24u / date-entity
            :year 2013
            :month 5
            :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01
        :ARG0 (s25c / 频道
            :mod (s25d / 主)
            :possessor (s25e / company
                :name (s25f / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25g / 电视剧
            :quant (s25h / 三)
            :unit (s25i / 套))
        :temporal (s25j / 现时)
        :frequency (s25k / rate-entity-91
            :ARG1 1
            :ARG2 (s25l / temporal-quantity
                :quant 1
                :unit (s25m / 天)))
        :mod (s25n / 重点)
        :aspect habitual)
    :op2 (s25o / 购自-01
        :ARG1 s25g
        :ARG2 (s25p / and
            :op1 (s25q / country-region
                :name (s25r / name :op1 "中国" :op2 "大陆"))
            :op2 (s25s / country-region
                :name (s25t / name :op1 "台湾")))
        :mod (s25u / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / 播放-01
    :ARG1 (s26b / 电视剧
        :mod (s26c / 该)
        :quant (s26d / 三)
        :unit (s26e / 文件))
    :frequency (s26f / rate-entity-91
        :ARG1 2
        :ARG2 (s26g / temporal-quantity
            :quant 1
            :unit (s26h / 天)))
    :mod (s26i / 亦)
    :purpose (s26j / and
        :op1 (s26k / 配合-01
            :ARG1 (s26l / 覆盖-01
                :ARG0 (s26m / 该台)
                :ARG1 (s26n / 两岸
                    :mod (s26o / 东西))
                :instrument (s26p / 讯号
                    :mod (s26q / 单一))
                :aspect state)
            :aspect process)
        :op2 (s26r / 迎合-01
            :ARG0 s26b
            :ARG1 (s26s / 观众
                :mod (s26t / 时区
                    :mod (s26u / 不同)))
            :aspect process))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27b / 自制-01
        :ARG0 (s27c / company
            :name (s27d / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27e / 节目
            :mod (s27f / 电视))
        :mod (s27g / 亦)
        :purpose (s27h / 满足-01
            :ARG0 s27c
            :ARG1 (s27i / 条款
                :mod (s27j / 制作)
                :mod (s27k / 本地)
                :ARG1-of (s27l / 定下-01
                    :ARG0 (s27m / government-organization
                        :name (s27n / name :op1 "CRTC"))
                    :aspect performance))
            :aspect process)
        :aspect habitual)
    :ARG2 (s27o / 购入-01
        :ARG0 s27c
        :ARG1 (s27p / 节目
            :mod (s27q / 电视))
        :source (s27r / 海外)
        :aspect habitual)
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28c / broadcast-program
            :name (s28d / name :op1 "晚间" :op2 "新闻")
            :mod (s28e / 节目
                :mod (s28f / 新闻))
            :mod (s28g / 自制)
            :possessor (s28h / company
                :name (s28i / name :op1 "城市" :op2 "电视")))
        :temporal (s28j / 现时)
        :frequency (s28k / 每晚)
        :aspect habitual)
    :op2 (s28l / and-contrast
        :op1 (s28m / identity-91
            :ARG1 (s28n / 长度
                :mod (s28o / 节目)
                :temporal (s28p / 工作日))
            :ARG2 (s28q / temporal-quantity
                :quant (s28r / 一)
                :unit (s28s / 小时))
            :aspect state)
        :op2 (s28t / identity-91
            :ARG1 (s28u / 长度
                :mod (s28v / 节目)
                :temporal (s28w / 周末))
            :ARG2 (s28x / temporal-quantity
                :quant 0.5
                :unit (s28y / 小时))
            :aspect state))
    :op3 (s28z / 回放-01
        :ARG1 s28c
        :temporal (s28a2 / and
            :op1 (s28b2 / date-entity
                :time 11h30m
                :dayperiod (s28c2 / 当晚))
            :op2 (s28d2 / date-entity
                :weekday (s28e2 / 星期六)
                :time 11h40m)
            :op3 (s28f2 / date-entity
                :weekday (s28g2 / 星期日)
                :time 11h50m))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 制作-01
        :ARG1 (s29c / 节目)
        :place (s29d / 直播室
            :place (s29e / building
                :name (s29f / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29g / 担任-01
        :ARG0 (s29h / and
            :op1 (s29i / individual-person
                :name (s29j / name :op1 "邱荣"))
            :op2 (s29k / individual-person
                :name (s29l / name :op1 "叶一滔"))
            :op3 (s29m / individual-person
                :name (s29n / name :op1 "成松子")))
        :ARG1 (s29o / 主播)
        :manner (s29p / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 引入-01
        :ARG0 (s30c / company
            :name (s30d / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30e / 节目
            :mod (s30f / 新闻)
            :possessor (s30g / and
                :op1 (s30h / company
                    :name (s30i / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30j / company
                    :name (s30k / name :op1 "台湾" :op2 "TVBS"))))
        :medium (s30l / 技术
            :mod (s30m / 卫星))
        :mod (s30n / 亦)
        :aspect habitual)
    :op2 (s30o / 播出-01
        :ARG1 s30e
        :temporal (s30p / 时间
            :mod (s30q / 下列))
        :aspect habitual)
    :op3 (s30r / 自制-01
        :ARG0 s30c
        :ARG1 (s30s / 节目
            :mod (s30t / 种类
                :mod (s30u / 其它))
            :ARG1-of (s30v / have-example-91
                :ARG2 (s30w / and
                    :op1 (s30x / broadcast-program
                        :name (s30y / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30z / broadcast-program
                        :name (s30a2 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30b2 / broadcast-program
                        :name (s30c2 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30d2 / broadcast-program
                        :name (s30e2 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30f2 / broadcast-program
                        :name (s30g2 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30h2 / broadcast-program
                        :name (s30i2 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30j2 / broadcast-program
                        :name (s30k2 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30l2 / broadcast-program
                        :name (s30m2 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30n2 / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and-contrast
    :op1 (s31b / 介乎-01
        :ARG0 (s31c / 时段
            :mod (s31d / 节目)
            :medium (s31e / language
                :name (s31f / name :op1 "韩语"))
            :possessor (s31g / company
                :name (s31h / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31i / value-interval
            :op1 (s31j / date-entity
                :time 10h00m)
            :op2 (s31k / date-entity
                :time 12h00m))
        :aspect state)
    :op2 (s31l / 介乎-01
        :ARG0 (s31m / 时段
            :mod (s31n / 节目)
            :medium (s31o / language
                :name (s31p / name :op1 "越南语")))
        :ARG1 (s31q / value-interval
            :op1 (s31r / date-entity
                :time 1h30m)
            :op2 (s31s / date-entity
                :time 4h00m))
        :ARG1-of (s31t / 播放-01
            :aspect habitual)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1b)
               (document-creation-time :overlap s1k)
               (document-creation-time :overlap s1p)
               (document-creation-time :overlap s2b)
               (document-creation-time :overlap s2n)
               (document-creation-time :overlap s2v)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3b2)
               (document-creation-time :overlap s4b)
               (document-creation-time :overlap s4o)
               (document-creation-time :overlap s4t)
               (document-creation-time :overlap s5a)
               (document-creation-time :before s6b)
               (document-creation-time :before s6f)
               (document-creation-time :before s6r)
               (s6f :before s6r)
               (document-creation-time :before s7b)
               (document-creation-time :before s7i)
               (document-creation-time :before s7y)
               (document-creation-time :before s8b)
               (document-creation-time :before s8h)
               (document-creation-time :before s8m)
               (document-creation-time :before s9b)
               (document-creation-time :before s9n)
               (document-creation-time :before s10b)
               (document-creation-time :before s10m)
               (document-creation-time :before s10e2)
               (document-creation-time :before s10p2)
               (document-creation-time :before s11b)
               (document-creation-time :before s11w)
               (document-creation-time :before s12b)
               (document-creation-time :before s12k)
               (document-creation-time :before s12v)
               (s12b :before s12k)
               (document-creation-time :before s13b)
               (document-creation-time :before s13l)
               (document-creation-time :before s13v)
               (document-creation-time :before s13a2)
               (s13k :before s13b)
               (document-creation-time :before s14a)
               (document-creation-time :before s15b)
               (document-creation-time :before s15m)
               (document-creation-time :before s16e)
               (document-creation-time :before s16j)
               (document-creation-time :before s16b)
               (document-creation-time :before s17c)
               (document-creation-time :before s17g)
               (document-creation-time :before s17o)
               (document-creation-time :before s17j2)
               (document-creation-time :before s17u2)
               (document-creation-time :before s18b)
               (document-creation-time :before s18l)
               (document-creation-time :before s19a)
               (document-creation-time :before s20b)
               (document-creation-time :before s20e)
               (document-creation-time :before s21b)
               (document-creation-time :before s21u)
               (document-creation-time :before s22a)
               (document-creation-time :before s23b)
               (document-creation-time :before s23f)
               (document-creation-time :before s24b)
               (document-creation-time :before s24k)
               (document-creation-time :before s24o)
               (s24b :before s24k)
               (s24k :before s24o)
               (document-creation-time :overlap s25b)
               (document-creation-time :overlap s25o)
               (document-creation-time :overlap s26a)
               (document-creation-time :overlap s27b)
               (document-creation-time :overlap s27o)
               (document-creation-time :overlap s28b)
               (document-creation-time :overlap s28m)
               (document-creation-time :overlap s28t)
               (document-creation-time :overlap s28z)
               (document-creation-time :overlap s29b)
               (document-creation-time :overlap s29g)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30o)
               (document-creation-time :overlap s30r)
               (document-creation-time :overlap s31b)
               (document-creation-time :overlap s31l))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s2b)
            (author :full-affirmative s2n)
            (author :full-affirmative s2v)
            (author :full-affirmative s3b)
            (author :full-affirmative s3h)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3b2)
            (author :full-affirmative s4b)
            (author :full-affirmative s4o)
            (author :full-negative s4t)
            (author :neutral-affirmative s5a)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6r)
            (author :full-affirmative s7b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7y)
            (author :full-negative s8b)
            (author :full-negative s8d)
            (author :full-affirmative s8h)
            (author :full-affirmative s8m)
            (author :full-affirmative s9b)
            (author :full-affirmative s9n)
            (author :full-affirmative s9u)
            (author :full-affirmative s10b)
            (author :full-affirmative s10m)
            (author :full-negative s10q)
            (author :full-affirmative s10e2)
            (author :full-affirmative s10p2)
            (s10p2 :partial-negative s10q2)
            (author :full-affirmative s11b)
            (author :full-affirmative s11p)
            (author :full-affirmative s11w)
            (author :full-affirmative s12b)
            (author :full-affirmative s12k)
            (author :full-affirmative s12v)
            (author :full-affirmative s13b)
            (author :full-affirmative s13l)
            (author :full-affirmative s13v)
            (author :full-affirmative s13a2)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s15b)
            (author :full-affirmative s15e)
            (author :full-affirmative s15m)
            (author :full-affirmative s16e)
            (author :full-affirmative s16j)
            (author :full-negative s16k)
            (author :full-affirmative s16b)
            (author :full-affirmative s17c)
            (author :full-affirmative s17g)
            (author :full-affirmative s17o)
            (author :full-affirmative s17j2)
            (author :full-affirmative s17u2)
            (author :full-affirmative s18b)
            (author :full-affirmative s18l)
            (author :full-affirmative s19a)
            (author :full-affirmative s19d)
            (author :full-affirmative s20b)
            (author :full-affirmative s20e)
            (author :full-affirmative s21b)
            (author :full-affirmative s21u)
            (author :full-affirmative s22a)
            (author :full-affirmative s22d)
            (author :full-affirmative s23b)
            (author :full-negative s23f)
            (author :full-affirmative s24b)
            (author :full-affirmative s24k)
            (author :full-affirmative s24o)
            (author :full-affirmative s25b)
            (author :full-affirmative s25o)
            (author :full-affirmative s26a)
            (author :full-affirmative s27b)
            (author :full-affirmative s27o)
            (author :full-affirmative s28b)
            (author :full-affirmative s28m)
            (author :full-affirmative s28t)
            (author :full-affirmative s28z)
            (author :full-affirmative s29b)
            (author :full-affirmative s29g)
            (author :full-affirmative s30b)
            (author :full-affirmative s30o)
            (author :full-affirmative s30r)
            (author :full-affirmative s31b)
            (author :full-affirmative s31l))
    :coref ((s1c :same-entity s2d)
            (s1c :same-entity s3c)
            (s1c :same-entity s5c)
            (s1c :same-entity s6e)
            (s5e :same-entity s7e)
            (s7e :same-entity s9c)
            (s12s :same-entity s13c)
            (s22a :same-event s24b)
            (s22c :same-entity s23g)))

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
  the gold has, you do not: 电视台 :quant 1; 时段 :mod 大部分; and :op3 设-01; 设-01; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 电视台 :quant 一; 一; 时段 :quant 大部分; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language; 设有-01 :aspect state
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01 ... (3 more)
  you have, the gold does not: 股东 :possessor 该台; 该台; 该台 :refer-number singular; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; identity-91 :aspect state; 总部 :possessor 该台; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 该台; 设有-01 :ARG1 分部; 设有-01 :ARG2 city ... (1 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台; 台 :mod 该; 该; 频道 :quant 2; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :manner 标清 ... (16 more)
  you have, the gold does not: 设有-01 :ARG0 该台; 该台; 该台 :refer-number singular; 频道 :quant 两; 两; and :op2 identity-91; 播放-01 :ARG1 频道; 播放-01 :medium 标清; 频道 :name name; name :op1 "1"; name :op2 "台"; 播放-01 :medium 高清; and :op3 接收-01; 接收-01 :medium and ... (18 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; identity-91 :ARG2 姊妹台; 频道 :quant 2; company :part 频道; 设-01 :ARG0 频道
  you have, the gold does not: 频道 :possessor 姊妹台; identity-91 :ARG1 姊妹台; identity-91 :ARG2 company; identity-91 :aspect state; 频道 :quant 两; 两; 频道 :possessor company; 播放-01 :manner 各自; 各自
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG1 台; 台; 台 :mod 该; 该; and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 获-01 :temporal date-entity; 获-01 :aspect performance; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01 ... (3 more)
  you have, the gold does not: 创办-01 :ARG1 该台; 该台; 该台 :refer-number singular; and :op2 发放-01; identity-91 :aspect state; 发放-01 :ARG2 该台; 发放-01 :temporal date-entity; and :op3 启-01; 启-01; 启-01 :ARG0 该台; 启-01 :ARG1 播-01; 播-01 :aspect performance; 启-01 :temporal date-entity; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; name :op1 "甘比街"; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 总部 :possessor company; name :op1 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :aspect process; 收费-01 :ARG3 定义户; 定义户; 取消-01 :ARG1 限制; 限制; 限制 :mod 此
  you have, the gold does not: 允许-01 :ARG1 该台; 该台; 该台 :refer-number singular; 播放-01 :ARG0 该台; 播放-01 :aspect habitual; 收费-01 :ARG3 户; 户; 户 :mod 定义; 定义; 收费-01 :aspect habitual; 取消-01 :ARG1 限制-01; 限制-01; 限制-01 :mod 此; 限制-01 :aspect state
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; name :op1 中文; 中文; name :op2 电视 ... (3 more)
  you have, the gold does not: 电视 :mod 收费; 收费; 牌照 :medium language; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; name :op1 "中文"; name :op2 "电视"; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; 落地-01 :aspect performance; 落地-01 :range 内; 内; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 限制-02 :aspect state; have-reason-91; have-reason-91 :ARG1 维持-01; 维持-01 :ARG1 company; 维持-01 :ARG2 地位; 地位 :possessor company; 维持-01 :aspect activity ... (22 more)
  you have, the gold does not: 牌照 :possessor company; name :op2 "电视"; 落地-01 :polarity -; 落地-01 :duration temporal-quantity; temporal-quantity :quant 两; 两; temporal-quantity :temporal 启-01; 启-01; 启-01 :ARG0 company; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect performance; 启-01 :aspect performance; 落地-01 :aspect process ... (33 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG1 and; and :op1 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; monetary-quantity :quant 9250000; 斥资-01 :aspect performance; 收购-01 :temporal 同时; monetary-quantity :quant 3800000
  you have, the gold does not: and :op1 宣布-01; identity-91 :aspect state; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 and; 收购-01 :instrument 斥资-01; monetary-quantity :quant "925万"; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 and; monetary-quantity :quant "380万"; monetary-quantity :unit 元; 元; 收购-01 :mod 同时 ... (1 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 交易 :quant 2; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :month 12; date-entity :year 1993; and :op2 改组-01; 改组-01 :ARG0 台; 台; 台 :quant 2 ... (8 more)
  you have, the gold does not: 交易 :quant 两; 两; 批准-01 :temporal date-entity; date-entity :month and; and :op1 10; and :op2 12; and :op2 and-contrast; and-contrast; and-contrast :op1 改组-01; and-contrast :op2 改组-01; and-contrast :mod 亦; and-contrast :mod 随后
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 限于-02 :ARG1 以内; 以内 :op1 province; 广播-01 :aspect habitual; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; and :op3 开始-01; 开始-01 :ARG0 company; company; 播放-01 :aspect habitual; 开始-01 :aspect state ... (4 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-02; 限于-02 :ARG1 province; province :direction 以内; 广播-01 :aspect activity; 继续-01 :aspect activity; 限于-02 :temporal 后; 语言 :mod 服务; 服务; and :op3 播放-01; 开始-01 :aspect performance; 播放-01 :aspect activity; but-91 :ARG2 制作-01; 节目 :mod 本地 ... (1 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中
  you have, the gold does not: 售-01 :purpose 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; 发展-01 :manner 集中; 发展-01 :aspect process
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 广播 :mod 地面; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 电视
  you have, the gold does not: 频道 :mod 地面; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 无意-01 :aspect state; 表示-01 :place 听证会; 听证会 :place government-organization
  you have, the gold does not: 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :mod 无意; 无意; 表示-01 :temporal 听证会; 听证会 :mod government-organization; and :op3 告吹-00; 告吹-00 :ARG1 计划; 告吹-00 :mod 因此; 因此; 告吹-00 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :ARG1 company; 频道 :quant 1; 转移-01 :ARG2 移民; 讲-01 :aspect state; 转移-01 :ARG3 and; 讲-01 :ARG0 and; 讲-01 :aspect state; and :ARG0 移民; 操-01 :reason 来自-01; and; 增加-01 :aspect state
  you have, the gold does not: 改革-01 :ARG0 company; 频道 :quant 一; 一; 对象 :possessor company; 转移-01 :ARG2 and; 讲-01 :ARG0 移民; 转移-01 :ARG3 移民; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 改为-01 :ARG0 company; 播放-01 :ARG0 company; 增加-01 :aspect process
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: and; and :op1 顶替-01; 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; language; language :name name; name :op1 "粤语"; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; name ... (10 more)
  you have, the gold does not: and-contrast; and-contrast :op1 顶替-01; 市场 :possessor 移民; 移民 :mod 粤语; 粤语; 移民 :mod country-region; country-region; country-region :name name; and-contrast :op2 掉往-00; 掉往-00; 掉往-00 :ARG1 节目; 掉往-00 :ARG2 company; 掉往-00 :purpose 播放-01; 掉往-00 :mod 亦 ... (1 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 改为-01 :aspect process; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 改为-01 :ARG2 电视; 电视 :mod 全国性; 改为-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and :op2 开始-01; 开始-01 :ARG0 company; 播放-01 :aspect habitual; 开始-01 :mod 亦; 开始-01 :temporal date-entity
  you have, the gold does not: and :op2 播放-01; 播放-01 :temporal date-entity; 播放-01 :mod 亦; 播放-01 :aspect activity
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 迁至-01 :ARG1 总部; 总部 :place city; city :place country-region; 迁至-01 :companion company; 属-02 :ARG0 company; 属-02 :aspect state; 摄影 :instrument 用具; 用具 :mod 数码制式; 数码制式; 采用-01 :mod 全面
  you have, the gold does not: 迁至-01 :ARG1 and; and; and :op1 总部; 该台 :refer-number singular; 总部 :mod city; country-region :part city; and :op2 company; 属-02 :ARG0 building; 采用-01 :ARG0 总部; 用具 :mod 摄影; 用具 :mod 制式; 制式; 制式 :mod 数码; 数码 ... (1 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :mod 另; 另; 频道 :quant 一; 一; 频道 :unit 条; 条; 频道 :mod 收费; 申请-01 :manner 名义; 名义 :possessor broadcast-program; broadcast-program; broadcast-program :name name ... (3 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 播-01 :aspect process
  you have, the gold does not: 该台 :refer-number singular; 播-01 :aspect performance
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 批-01 :ARG1 申请-01; 启-01 :ARG0 broadcast-program; 播-01 :aspect performance; 启-01 :manner 名义; 名义 :possessor broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 启-01 :mod 再; 再
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 电视剧 :quant 3; 播放-01 :frequency 每天; 每天
  you have, the gold does not: and :op1 播放-01; 电视剧 :quant 三; 三; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西; 西 ... (5 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :quant 三; 三; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 该台 :refer-number singular; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西 ... (7 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 满足-01 :ARG0 company; 条款 :mod 制作; 制作; 条款 :mod 本地; 满足-01 :aspect process; 自制-01 :aspect habitual; 购入-01 :ARG0 company; 购入-01 :source 海外; 购入-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :temporal 现时; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; date-entity :time h19m30 ... (14 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :possessor company; identity-91 :ARG1 节目; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; 播放-01 :temporal date-entity; date-entity :dayperiod 每晚; 每晚; date-entity :time 19h30m; 播放-01 :mod 现时; and :op2 and-contrast ... (17 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; 引入-01 :aspect performance; and :op2 自制-01; 节目; 包括-01 :ARG0 节目; 包括-01; 包括-01 :ARG1 and; name :op1 "《" ... (39 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; and :op2 company; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect habitual; and :op3 自制-01 ... (26 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and :op1 介乎-01; 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; and :op2 介乎-01; 介乎-01 :ARG0 节目 ... (13 more)
  you have, the gold does not: and-contrast; and-contrast :op1 介乎-01; 时段 :mod 节目; 时段 :medium language; 时段 :possessor company; 介乎-01 :ARG1 and; and :op1 date-entity; date-entity :time 10h00m; and :op2 date-entity; date-entity :time 12h00m; and-contrast :op2 介乎-01; 介乎-01 :ARG0 时段; 时段; 时段 :mod 节目 ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (台(s2) :same-entity 台(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)) ... (241 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设有-01(s1)); (author :full-affirmative 设有-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity 该台(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (company(s1) :same-entity 该台(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (document-creation-time :before 发放-01(s6)); (document-creation-time :before 启-01(s6)); (author :full-affirmative 启-01(s6)); (company(s1) :same-entity 该台(s6)); (document-creation-time :before 服务-01(s7)); (document-creation-time :before 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 来自-01(s8)); (document-creation-time :before 取消-01(s8)); (document-creation-time :before 申请-01(s9)); (document-creation-time :before 批-01(s9)); (company(s7) :same-entity company(s9)); (document-creation-time :before 限制-02(s10)) ... (79 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :quant 1; and :op3 设-01; 设-01; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 电视台 :quant 一; 一; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language; 设有-01 :aspect state
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01 ... (3 more)
  you have, the gold does not: 股东 :possessor 该台; 该台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; identity-91 :aspect state; 总部 :possessor company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台; 台 :mod 该; 该; 频道 :quant 2; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :manner 标清 ... (16 more)
  you have, the gold does not: 设有-01 :ARG0 该台; 该台; 频道 :quant 两; 两; and :op2 identity-91; 播放-01 :ARG1 频道; 播放-01 :medium 标清; 播放-01 :medium 高清; and :op3 接收-01; 接收-01 :medium and; and; and :op1 电视; and :op2 电视; and :op3 电视 ... (13 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; 频道 :quant 2; company :part 频道; 播放-01 :ARG0 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道
  you have, the gold does not: 频道 :quant 两; 两; 频道 :possessor company; 频道 :possessor company; identity-91 :ARG1 company; identity-91 :aspect state; 播放-01 :ARG1 频道; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG1 台; 台; 台 :mod 该; 该; and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 电视 :mod 收费; 收费; 获-01 :temporal date-entity; 获-01 :aspect performance; and :op3 启-02; 启-02 ... (5 more)
  you have, the gold does not: 创办-01 :ARG1 该台; 该台; and :op2 发放-01; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 发放-01 :ARG2 该台; 发放-01 :mod 获; 获; 发放-01 :temporal date-entity; and :op3 启-01; 启-01; 启-01 :ARG0 该台; 启-01 :ARG1 播-01 ... (3 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :place 省内; 省内; name :op1 "甘比街"; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 社群 :place 省; 省; 省 :direction 内; 内; 总部 :possessor company; name :op1 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 播放-01 :ARG0 台; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 允许-01 :ARG1 该台; 该台; 播放-01 :ARG0 该台; 允许-01 :mod 并; 并; 收费-01 :ARG3 户; 户; 户 :mod 定义; 定义
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; 收费-01 :ARG0 电视; 予-01 :ARG0 当局; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; name :op1 中文; 中文; name :op2 电视; 电视 ... (4 more)
  you have, the gold does not: 电视 :mod 收费-01; 收费-01 :aspect state; 牌照 :medium language; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; name :op1 "中文"; name :op2 "电视"; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 牌照 :mod 电视; 电视 :medium language; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内; 内 :op1 temporal-quantity; temporal-quantity :quant 2 ... (40 more)
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 维持-01; 维持-01 :ARG0 company; 维持-01 :ARG1 地位; 地位 :possessor 电视台; 电视台 :mod 中文; 中文; 电视台 :place 省; 省; 省 :direction 内; 电视台 :possessor company; 维持-01 :mod 得以; 得以; 维持-01 :aspect state ... (52 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; and :op2 company; 宣布-01 :ARG1 and; and; and :op1 斥资-01; monetary-quantity :quant 9250000; 斥资-01 :aspect performance; 收购-01 :aspect performance; 收购-01 :temporal 同时; monetary-quantity :quant 3800000
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; company :companion company; 宣布-01 :ARG1 斥资-01; 收购-01 :ARG0 company; monetary-quantity :quant "925万"; 斥资-01 :aspect process; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; monetary-quantity :quant "380万"; monetary-quantity :unit 元; 元 ... (2 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 交易 :quant 2; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :month 12; date-entity :year 1993; 改组-01 :ARG0 台; 台; 台 :quant 2 ... (6 more)
  you have, the gold does not: consecutive; consecutive :op1 批准-01; 交易 :quant 两; 两; 批准-01 :temporal date-entity; date-entity :month and; and :op1 10; and :op2 12; consecutive :op2 and; and :op1 改组-01
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 限于-02 :ARG1 以内; 以内 :op1 province; 广播-01 :aspect habitual; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; and :op3 开始-01; 开始-01 :ARG0 company; company; 开始-01 :aspect state; and :op4 but-91 ... (3 more)
  you have, the gold does not: and :op1 限于-02; 限于-02 :ARG1 province; province :direction 以内; 广播-01 :aspect activity; 继续-01 :aspect activity; 限于-02 :temporal 后; 语言 :mod 服务; 服务; and :op3 but-91; but-91 :ARG1 播放-01; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :mod 会 ... (2 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; 售-01 :ARG2 company; 售-01 :aspect process; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: 计划-01 :ARG1 售予-00; 售予-00; 售予-00 :ARG0 company; 售予-00 :ARG1 company; 售予-00 :ARG2 company; 售予-00 :aspect process; 计划-01 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG1 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; 发展-01 :aspect process ... (1 more)
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 广播 :mod 地面; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 电视
  you have, the gold does not: 计划-01 :ARG1 转型-01; 频道 :mod 地面; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :ARG0 计划; 告吹-00 :aspect state; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 无意-01 :aspect state; 听证会 :place government-organization
  you have, the gold does not: 告吹-00 :ARG1 计划; 告吹-00 :aspect performance; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :mod 无意; 无意; 听证会 :mod government-organization; have-reason-91 :aspect state
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; 改革-01 :ARG1 company; 频道 :quant 1; 转移-01 :ARG2 移民; 讲-01 :aspect state; 转移-01 :ARG3 and; 讲-01 :ARG0 and; 讲-01 :aspect state; 电视台 :place country-region; 电视台 :place country-region; have-reason-91 :ARG2 增加-01; and :ARG0 移民; 操-01 :reason 来自-01 ... (4 more)
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 and; 改革-01 :ARG0 company; 频道 :quant 一; 一; 转移-01 :source 移民; 讲-01 :aspect habitual; 转移-01 :goal and; 讲-01 :ARG0 移民; 讲-01 :aspect habitual; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 讲-01 :aspect habitual ... (12 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: and; and :op1 顶替-01; 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 移民 :mod city; city; city :name name; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 调往-01 :ARG2 company; company; company :name name ... (6 more)
  you have, the gold does not: and-contrast; and-contrast :op1 顶替-01; 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 移民 :mod country-region; country-region; country-region :name name; and-contrast :op2 掉往-00; 掉往-00; 掉往-00 :ARG1 节目; 掉往-00 :ARG2 company; 掉往-00 :purpose 播放-01; 掉往-00 :mod 亦 ... (1 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 电视 :place 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视 :mod 地区性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and :op2 开始-01; 开始-01 :ARG0 company; 开始-01 :mod 亦; 开始-01 :temporal date-entity
  you have, the gold does not: and :op2 播放-01; 播放-01 :mod 亦; 播放-01 :temporal date-entity
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 属-02 :ARG0 company; name; city; city :name name; name; name :op1 "温哥华"; 摄影 :instrument 用具; 采用-01 :mod 全面
  you have, the gold does not: 温哥华 :part 总部; 温哥华; 温哥华 :mod 加西; 加西; 属-02 :ARG0 building; 采用-01 :ARG0 总部; 用具 :mod 摄影; 采用-01 :manner 全面
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :mod 另; 另; 频道 :quant 一; 一; 频道 :unit 条; 条; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 申请-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name ... (2 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 播-01 :aspect process
  you have, the gold does not: 播-01 :aspect performance; 启-01 :mod 未能; 未能
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; and :op2 批-01; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: consecutive; consecutive :op1 申请-01; consecutive :op2 批-01; 批-01 :ARG1 申请; 申请; consecutive :op3 启-01; 启-01 :ARG0 company; 播-01 :aspect performance; 启-01 :mod 再; 再; 启-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name ... (4 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 电视剧 :quant 3; 播放-01 :frequency 每天; 每天
  you have, the gold does not: and :op1 播放-01; 电视剧 :quant 三; 三; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西; 西 ... (5 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :quant 三; 三; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西; 东西 ... (6 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod 制作; 制作; 条款 :mod 本地; 满足-01 :aspect process; 自制-01 :aspect habitual; 购入-01 :ARG0 company; 购入-01 :source 海外; 购入-01 :aspect habitual; subtract-91 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; date-entity :time h19m30; h19m30 ... (19 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 节目; broadcast-program :mod 自制; 自制; broadcast-program :possessor company; 播放-01 :frequency 每晚; 每晚; and :op2 and-contrast; and-contrast; and-contrast :op1 identity-91; 长度 :mod 节目; 长度 :temporal 工作日 ... (17 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "TVBS"; company :place country-region ... (51 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 引入-01 :medium 技术; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 节目; 播出-01 :temporal 时间; 时间 ... (30 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and; and :op1 介乎-01; 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; and :op2 介乎-01 ... (12 more)
  you have, the gold does not: and-contrast; and-contrast :op1 介乎-01; 时段 :mod 节目; 时段 :medium language; 时段 :possessor company; 介乎-01 :ARG1 value-interval; value-interval; value-interval :op1 date-entity; date-entity :time 10h00m; value-interval :op2 date-entity; date-entity :time 12h00m; and-contrast :op2 介乎-01; 介乎-01 :ARG0 时段; 时段 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (台(s2) :same-entity 台(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)) ... (245 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设有-01(s1)); (author :full-affirmative 设有-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity 该台(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (company(s1) :same-entity 该台(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (company(s1) :same-entity company(s5)); (document-creation-time :before 发放-01(s6)); (document-creation-time :before 启-01(s6)); (发放-01(s6) :before 启-01(s6)); (author :full-affirmative 启-01(s6)); (company(s1) :same-entity 该台(s6)); (document-creation-time :before 服务-01(s7)); (document-creation-time :before 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 来自-01(s8)); (document-creation-time :before 取消-01(s8)); (author :full-negative 播放-01(s8)); (document-creation-time :before 申请-01(s9)) ... (78 more)

## Practice document 2 (zh-t0011)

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
            :mod (s1m1 / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1p2 / 牌坊
            :quant (s1q / 一)
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :era (s1e / 古代
                :place (s1y / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m1 / 贞孝节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :cause (s2z / 制度
                :mod (s2m2 / 贞节)
                :mod (s2m3 / 旌表)
                :possessor (s2s / 社会
                    :era (s2f / 封建)
                    :place (s2y / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m1 / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3a / and
                        :op1 (s3s1 / 守节-00)
                        :op2 (s3s2 / 守孝-00)
                        :ARG0 (s3w / 女性)))
                :aspect habitual))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3y / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3c / and
            :op1 (s3t / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3v / 孝义))
        :degree (s3d / 非常)
        :temporal (s3e / 时代
            :mod (s3g / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m1 / 贞孝节烈))
        :ARG2 (s4r / 牌坊
            :example (s4a / and
                :op1 (s4e1 / 贞节)
                :op2 (s4e2 / 贞寿)
                :op3 (s4e3 / 贞烈)
                :op4 (s4e4 / 节孝)
                :op5 (s4e5 / 节烈)
                :op6 (s4e6 / 等)))
        :mod (s4y / 亦)
        :mod (s4w / 会)
        :aspect performance)
    :ARG2 (s4d / 同-01
        :polarity -
        :ARG0 (s4s / 事迹
            :mod (s4m2 / 生平)
            :possessor (s4n / 人士
                :quant (s4z / 每)
                :unit (s4u / 个)
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5h / have-concession-91
    :ARG1 (s5a / and-contrast
        :op1 (s5t / 追溯-02
            :ARG0 (s5r / 记载
                :topic (s5p / 牌坊
                    :mod (s5m1 / 贞孝)
                    :mod (s5m2 / 节烈))
                :ARG1-of (s5d / have-degree-91
                    :ARG2 (s5e / 早)
                    :ARG3 (s5f / 最)))
            :ARG1 (s5g / 明代)
            :mod (s5z / 则)
            :aspect state)
        :op2 (s5k / 得到-01
            :ARG0 s5p
            :ARG1 (s5b / 保证
                :mod (s5l / 法制))
            :temporal (s5n / 年间
                :op1 (s5g2 / 明代))
            :mod (s5y / 亦)
            :aspect performance))
    :ARG2 (s5c / 存在-01
        :ARG1 (s5s / 制度
            :mod (s5m3 / 旌表)
            :mod (s5m4 / 贞节))
        :temporal (s5w / 早于
            :op1 (s5q / 秦代))
        :mod (s5x / 已经)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 明清
        :quant (s6q / 二)
        :unit (s6u / 代))
    :place (s6g / 各地
        :place (s6y / country
            :name (s6n / name :op1 "中国")))
    :manner (s6d / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府)
            :era (s7e / 清代))
        :ARG1 (s7y / 银两)
        :purpose (s7c / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m1 / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect performance)
        :aspect habitual)
    :ARG2 (s7f / 方法
        :mod (s7w / 其中)
        :quant (s7q / 一)
        :unit (s7u / 种)
        :ARG1-of (s7x / 表扬-01
            :ARG0 (s7h / 朝廷)
            :ARG1 (s7z / 旌表
                :mod (s7m3 / 贞节))
            :aspect habitual))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :era (s8e / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8g / 各地
            :place (s8y / country
                :name (s8n / name :op1 "中国")))
        :mod (s8z / 最后)
        :aspect performance)
    :ARG2 (s8a / 达到-01
        :polarity -
        :ARG0 s8d
        :ARG1 (s8x / 效果
            :ARG0-of (s8b / 彰显-01
                :ARG1 (s8c / and
                    :op1 (s8c1 / 守节-00)
                    :op2 (s8c2 / 守孝-00))
                :aspect process))
        :cause (s8l / 有限-01
            :ARG0 (s8m / 数目
                :possessor (s8q / 银两
                    :ARG1-of (s8r / 拨发-01
                        :purpose (s8k / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9j / 旌表
        :mod (s9m / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9c / country
                :name (s9n2 / name :op1 "中华民国"))
            :aspect performance))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10z / 遭到-01
    :ARG0 (s10x / 习惯
        :mod (s10f / 风俗)
        :ARG0-of (s10y / 要求-02
            :ARG1 (s10w / 女性)
            :ARG2 (s10h / 恪守-01
                :ARG0 s10w
                :ARG1 (s10j / 贞节)
                :aspect state)
            :aspect state))
    :ARG1 (s10c / 冲击-01
        :ARG1 s10x
        :cause (s10q / 倡议
            :topic (s10a / and
                :op1 (s10j1 / 解放
                    :mod (s10n1 / 女性))
                :op2 (s10p / 平等
                    :mod (s10n2 / 男女)))
            :ARG1-of (s10i / 引发-01
                :ARG0 (s10u / 运动
                    :mod (s10m / 新文化))
                :aspect performance))
        :aspect performance)
    :mod (s10k / 即)
    :temporal (s10b / 不久)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11j / 旌表
        :mod (s11m / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 考查-01
        :ARG0 (s12g / government-organization
            :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
        :ARG1 (s12p / 牌坊
            :mod (s12m1 / 贞孝)
            :mod (s12m2 / 节烈)
            :quant (s12q / 一)
            :unit (s12u / 座)
            :place (s12y / country
                :name (s12n2 / name :op1 "中国"))
            :ARG1-of (s12e / 存在-01
                :temporal (s12x / 现)
                :aspect state)
            :ARG1-of (s12c / 考证-01
                :ARG1 (s12t / 时间)
                :mod (s12o / 可)
                :aspect state)
            :ARG1-of (s12d / have-degree-91
                :ARG2 (s12h / 后)
                :ARG3 (s12z / 最)))
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12g
        :ARG1 s12p
        :aspect performance)
    :temporal (s12w / date-entity :year 2015))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :part-of (s13z / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13g / 该
                        :refer-number singular))))
        :aspect state)
    :op2 (s13b / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13h / individual-person
            :name (s13n3 / name :op1 "廖黄氏")
            :ARG1-of (s13i / identity-91
                :ARG2 (s13j / 寡妇
                    :mod (s13k / 守节))))
        :temporal (s13t / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14f / 放-01
        :ARG1 (s14b / 石匾)
        :place (s14p / 牌坊
            :direction (s14d / 上))
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant (s14q / 四)
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14g / 总统
                            :mod (s14m / 大)
                            :ord (s14o / ordinal-entity :value 2))))
                :aspect performance)
            :ARG1-of (s14i / identity-91
                :ARG2 (s14s / string-entity :value "节励松筠")))
        :ARG2 s14b
        :mod (s14y / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 同-01
        :polarity -
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :mod (s15m / 略有)
        :reason (s15y / 因应-01
            :ARG1 (s15g / 地区
                :mod (s15h / 各))
            :aspect state)
        :aspect state)
    :ARG2 (s15a / and-contrast
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15p / 形式
                :mod (s15l / 牌楼))
            :mod (s15z / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15q / 形式
                :mod (s15k / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant (s16q / 四)
            :mod (s16d / 大)
            :place (s16w / 上面)
            :ARG1-of (s16u / 用-01
                :mod (s16c / 常)
                :aspect habitual))
        :ARG2 (s16s / string-entity
            :value "钦旌节孝"
            :mod (s16e / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :ARG1 (s16b / and
                :op1 (s16x / 资料
                    :mod (s16y / 相))
                :op2 (s16j / 事迹
                    :possessor (s16f / 节妇)))
            :ARG2 (s16g / 其下)
            :mod (s16k / 可能)
            :aspect state)
        :op2 (s16t / 附-00
            :ARG1 (s16v / 诗句
                :mod (s16m / 对联)
                :mod (s16n / 相关))
            :place (s16h / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17b / 兴建-01
    :ARG1 (s17p / 牌坊
        :mod (s17m / 贞孝节烈))
    :condition (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17j / 准许
            :mod (s17g / 官方))
        :mod (s17z / 必须)
        :aspect performance)
    :mod (s17c / 才能)
    :aspect process)

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18d / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造))
        :aspect activity)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18t / 督抚
            :mod (s18s / 直省))
        :temporal (s18h / 后
            :op1 (s18c / 查访-00
                :ARG0 s18g
                :aspect performance))
        :aspect performance)
    :op3 (s18q / 奏请-00
        :ARG0 s18g
        :ARG1 (s18x / 旌表)
        :ARG2 (s18l / government-organization
            :name (s18n / name :op1 "礼部"))
        :temporal (s18w / 上报-00
            :ARG0 s18g
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19b / and
            :op1 (s19c / 建-01
                :ARG0 (s19o / and
                    :op1 (s19p / 人
                        :ARG1-of (s19r / 褒扬-00
                            :ARG0 s19g
                            :mod (s19m1 / 贞节)
                            :mod (s19m2 / 旌表)))
                    :op2 (s19f / 家属)
                    :op3 (s19t / 同乡))
                :ARG1 (s19w / 坊)
                :affectee s19p
                :aspect performance)
            :op2 (s19d / 立-01
                :ARG0 s19o
                :ARG1 (s19e / 碑)
                :affectee s19p
                :aspect performance))
        :temporal (s19h / 时期
            :mod (s19n / government-organization
                :name (s19n2 / name :op1 "北洋" :op2 "政府")))
        :aspect state)
    :op2 (s19z / 撰-01
        :ARG0 (s19k / 官员
            :mod (s19l / 地方))
        :ARG1 (s19j / 碑文)
        :mod (s19x / 亦)
        :mod (s19v / 会)
        :manner (s19q / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20w / 撰写-01
    :ARG0 (s20p / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20h / have-org-role-92
            :ARG2 (s20g / government-organization
                :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20j / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20q / individual-person
        :name (s20n3 / name :op1 "牛萧福贞")
        :ARG1-of (s20i / identity-91
            :ARG2 (s20k / 寡妇
                :ARG1-of (s20d / 惨死-00
                    :place (s20c / city
                        :name (s20n4 / name :op1 "成都"))
                    :aspect performance))))
    :temporal (s20t / date-entity
        :era (s20e / 民国)
        :year 13
        :month 11)
    :mod (s20m / 如)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21d / 地区
            :mod (s21m / 台金)
            :direction (s21n / 内))
        :ARG2 (s21p / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21z / 至少)
            :mod (s21m1 / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21b / building
            :name (s21n2 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n3 / name :op1 "金门" :op2 "县"))
                :aspect state)
            :ARG1-of (s21i / include-91
                :ARG2 s21p))
        :ARG2 (s21g / 古迹
            :mod (s21h / 国定))
        :mod (s21y / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG1 (s22p / 牌坊
        :mod (s22o / 其他)
        :mod (s22m1 / 贞孝)
        :mod (s22m2 / 节烈)
        :ARG1-of (s22y / 有名-01
            :aspect state))
    :ARG2 (s22a / and
        :op1 (s22c / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22n2 / name :op1 "大甲区")
                    :part-of (s22e / city
                        :name (s22n3 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22f / building
            :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22x / 位于-01
                :ARG1 (s22g / park
                    :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :direction (s22h / 内)
                    :part-of (s22i / city
                        :name (s22n6 / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23n1 / name :op1 "厦门晚报"))
    :ARG1 (s23a / and-contrast
        :op1 (s23e / exist-91
            :ARG1 (s23c / city
                :name (s23n2 / name :op1 "厦门市")
                :direction (s23d / 内)
                :part-of (s23p1 / province
                    :name (s23n3 / name :op1 "福建省")))
            :ARG2 (s23p / 牌坊
                :quant 11
                :unit (s23u / 座)
                :mod (s23z / 总共)
                :mod (s23m1 / 贞孝)
                :mod (s23m2 / 节烈))
            :temporal (s23x / 现在)
            :mod (s23y / 还)
            :aspect state)
        :op2 (s23f / exist-91
            :ARG1 (s23g / province
                :name (s23n4 / name :op1 "湖南省"))
            :ARG2 (s23q / 牌坊
                :quant 1
                :unit (s23u2 / 座)
                :mod (s23w / 至少))
            :aspect state))
    :temporal (s23t / date-entity :year 2013)
    :mod (s23k / 根据)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :era (s24m / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24j / 贞节))
            :ARG1 (s24z / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24d / 社会
                    :era (s24e / 封建)))
            :aspect state))
    :mod (s24g / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25g / 工具
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25d / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25t / 地位
                        :mod (s25w / 显赫)
                        :possessor s25h)
                    :aspect activity))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25c / 关怀-01
            :polarity -
            :ARG0 s25h
            :ARG1 (s25k / 妇女
                :mod (s25l / 守节))
            :mod (s25n / 并未)
            :mod (s25z / 真正)
            :aspect state))
    :mod (s25u / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :before s2d)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3k)
               (document-creation-time :before s4q)
               (document-creation-time :overlap s4d)
               (document-creation-time :before s5t)
               (document-creation-time :before s5k)
               (document-creation-time :before s5c)
               (document-creation-time :before s6b)
               (document-creation-time :before s7b)
               (document-creation-time :overlap s7i)
               (document-creation-time :before s8s)
               (document-creation-time :before s8a)
               (document-creation-time :before s9s)
               (s9s :after s9b)
               (document-creation-time :before s10z)
               (document-creation-time :before s11f)
               (s11f :after s11z)
               (document-creation-time :before s12k)
               (document-creation-time :before s12f)
               (document-creation-time :before s13w)
               (document-creation-time :before s13b)
               (document-creation-time :before s14f)
               (document-creation-time :before s14k)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16r)
               (document-creation-time :overlap s16t)
               (document-creation-time :overlap s17b)
               (document-creation-time :overlap s18k)
               (document-creation-time :overlap s18b)
               (document-creation-time :overlap s18q)
               (document-creation-time :before s19y)
               (document-creation-time :before s19z)
               (document-creation-time :before s20w)
               (document-creation-time :overlap s21e)
               (document-creation-time :before s21l)
               (document-creation-time :overlap s22b)
               (document-creation-time :before s23r)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23f)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s24i)
               (document-creation-time :overlap s25r)
               (document-creation-time :overlap s25i)
               (document-creation-time :overlap s25c))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s4q)
            (author :full-affirmative s4d)
            (author :full-affirmative s5t)
            (author :full-affirmative s5k)
            (author :full-affirmative s5c)
            (author :full-affirmative s6b)
            (author :full-affirmative s7b)
            (author :full-affirmative s7i)
            (author :full-affirmative s8s)
            (author :full-negative s8a)
            (author :full-affirmative s9s)
            (author :full-affirmative s10z)
            (author :full-affirmative s11f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s13w)
            (author :full-affirmative s13b)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-negative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16r)
            (author :neutral-affirmative s16t)
            (author :full-affirmative s17b)
            (author :full-affirmative s17d)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s19y)
            (author :full-affirmative s19z)
            (author :full-affirmative s20w)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s22b)
            (author :full-affirmative s23r)
            (author :full-affirmative s23e)
            (author :full-affirmative s23f)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-negative s25c))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s1y :same-entity s2y)
            (s12p :same-entity s13p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1m / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1a / 贞孝)
            :mod (s1b / 节烈))
        :ARG2 (s1q / 牌坊
            :quant (s1c / 一)
            :unit (s1d / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1r / 产物
            :mod (s1w / 文化)
            :era (s1e / 古代
                :place (s1k / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2a / 贞孝)
        :mod (s2b / 节烈))
    :ARG2 (s2r / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2m / 贞节)
                :mod (s2o / 旌表)
                :possessor (s2s / 社会
                    :era (s2f / 封建)
                    :place (s2k / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3a / 贞孝)
            :mod (s3b / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3e / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3y / 守节)
                    :mod (s3z / 守孝)
                    :possessor (s3w / 女性))
                :aspect state))
        :mod (s3t / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3c / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3d / and
            :op1 (s3g / 贞操
                :possessor s3w)
            :op2 (s3q / 孝义))
        :degree (s3v / 非常)
        :temporal (s3r / 时代
            :mod (s3f / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4a / 贞孝节烈))
        :ARG2 (s4l / and
            :op1 (s4m / 牌坊
                :mod (s4m1 / 贞节))
            :op2 (s4n / 牌坊
                :mod (s4n1 / 贞寿))
            :op3 (s4o / 牌坊
                :mod (s4o1 / 贞烈))
            :op4 (s4q / 牌坊
                :mod (s4q1 / 节孝))
            :op5 (s4r / 牌坊
                :mod (s4r1 / 节烈))
            :op6 (s4t / 等))
        :mod (s4y / 亦)
        :mod (s4u / 会)
        :aspect performance)
    :ARG2 (s4e / 同-01
        :polarity -
        :ARG0 (s4s / 事迹
            :mod (s4g / 生平)
            :possessor (s4k / 人士
                :quant (s4v / 每)
                :unit (s4w / 个)
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5z / 追溯-02
        :ARG0 (s5r / 记载-01
            :ARG1 (s5p / 牌坊
                :mod (s5b / 贞孝)
                :mod (s5c / 节烈))
            :ARG1-of (s5d / have-degree-91
                :ARG2 (s5e / 早)
                :ARG3 (s5f / 最)))
        :ARG1 (s5m / 明代)
        :mod (s5t / 则)
        :concession (s5x / 存在-01
            :ARG1 (s5s / 制度
                :mod (s5g / 旌表)
                :mod (s5h / 贞节))
            :temporal (s5q / 早于
                :op1 (s5w / 秦代))
            :mod (s5i / 就)
            :mod (s5j / 已经)
            :aspect state)
        :aspect state)
    :op2 (s5y / 得到-01
        :ARG0 (s5p2 / 牌坊
            :mod (s5k / 贞孝)
            :mod (s5l / 节烈))
        :ARG1 (s5u / 保证-01
            :ARG0 (s5v / 法制))
        :temporal (s5n / 年间
            :mod (s5o / 明代))
        :mod (s5aa / 亦)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6a / 贞孝节烈))
    :temporal (s6m / 明清
        :quant (s6q / 二)
        :unit (s6u / 代))
    :place (s6g / 各地
        :place (s6c / country
            :name (s6n / name :op1 "中国")))
    :manner (s6d / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod (s7f / 政府)
            :era (s7q / 清代))
        :ARG1 (s7y / 银两)
        :purpose (s7c / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7a / 贞孝)
                :mod (s7e / 节烈))
            :aspect performance)
        :aspect performance)
    :ARG2 (s7k / 种
        :quant (s7o / 一)
        :mod (s7w / 其中)
        :part-of (s7m / 方法
            :quant (s7r / 三)
            :unit (s7u / 种)
            :purpose (s7d / 表扬-01
                :ARG0 (s7h / 朝廷)
                :ARG1 (s7s / 旌表
                    :mod (s7t / 贞节))
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG1 (s8j / 节孝祠)
        :place (s8g / 各地
            :place (s8c / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8d / 达到-01
        :polarity -
        :ARG0 (s8a / 当局
            :era (s8q / 清代)
            :mod (s8z / 最后))
        :ARG1 (s8e / 效果
            :topic (s8f / 彰显-01
                :ARG1 (s8k / and
                    :op1 (s8l / 守节)
                    :op2 (s8m / 守孝))
                :aspect state))
        :reason (s8y / 有限-01
            :ARG0 (s8u / 数目
                :mod (s8v / 银两
                    :purpose (s8b / 建-01
                        :ARG1 (s8p / 牌坊)
                        :aspect performance))
                :ARG1-of (s8r / 拨发-01
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9j / 旌表
        :mod (s9k / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9c / country
                :name (s9m / name :op1 "中华民国"))
            :aspect performance))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10c / 冲击-01
    :ARG0 (s10d / 倡议
        :topic (s10a / and
            :op1 (s10e / 解放
                :mod (s10f / 女性))
            :op2 (s10g / 平等
                :mod (s10h / 男女)))
        :ARG1-of (s10i / 引发-01
            :ARG0 (s10j / 运动
                :mod (s10k / 新文化))
            :aspect performance))
    :ARG1 (s10x / 习惯
        :mod (s10y / 风俗)
        :ARG0-of (s10r / 要求-01
            :ARG1 (s10s / 恪守-01
                :ARG0 (s10w / 女性)
                :ARG1 (s10z / 贞节)
                :aspect state)
            :aspect state))
    :temporal (s10b / 不久)
    :mod (s10t / 即)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11d / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11j / 旌表
        :mod (s11k / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect activity))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12k / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "文物局")
            :part-of (s12x / county
                :name (s12y / name :op1 "衡阳县")
                :part-of (s12v / province
                    :name (s12w / name :op1 "湖南省")
                    :part-of (s12u / country
                        :name (s12t / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
        :temporal (s12d / date-entity :year 2015)
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 (s12p / 牌坊
            :quant (s12q / 一)
            :unit (s12r / 座)
            :mod (s12a / 贞孝)
            :mod (s12b / 节烈)
            :mod (s12z / 最后)
            :ARG1-of (s12e / 现存-01
                :place (s12m / country
                    :name (s12l / name :op1 "中国"))
                :aspect state)
            :mod (s12g / 考证-01
                :ARG1 (s12h / 时间)
                :mod (s12i / 可)
                :aspect state))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13m / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement
                :name (s13o / name :op1 "台源" :op2 "镇")
                :part-of (s13c / 该县
                    :refer-number singular)))
        :aspect state)
    :op2 (s13b / 建-01
        :ARG0 (s13x / 村民
            :mod (s13y / 当地))
        :ARG1 s13p
        :affectee (s13k / 寡妇
            :mod (s13l / 守节)
            :name (s13z / name :op1 "廖黄氏"))
        :temporal (s13d / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant (s14q / 四)
            :mod (s14e / string-entity :value "节励松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14m / name :op1 "中华民国"))
                        :ARG3 (s14g / 总统
                            :mod (s14h / 大)
                            :quant (s14i / 第二)
                            :unit (s14j / 任))))
                :aspect performance))
        :ARG2 s14s
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 同-01
        :polarity -
        :ARG0 (s15f / 形式
            :mod (s15g / 建筑))
        :mod (s15h / 略有)
        :reason (s15i / 因应-01
            :ARG1 (s15j / 地区
                :mod (s15k / 各))
            :aspect state)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15l / identity-91
            :ARG1 s15f
            :ARG2 (s15m / 形式
                :mod (s15n / 牌楼))
            :mod (s15o / 一般)
            :aspect state)
        :op2 (s15q / identity-91
            :ARG1 (s15r / 少数)
            :ARG2 (s15s / 形式
                :mod (s15t / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant (s16q / 四)
            :mod (s16d / 大)
            :ARG1-of (s16u / 用-01
                :frequency (s16f / 常)
                :place (s16g / 上面)
                :aspect habitual))
        :ARG2 (s16t / string-entity
            :value "钦旌节孝"
            :mod (s16e / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16s / 事迹
                :mod (s16m / 资料)
                :mod (s16x / 相)
                :mod (s16y / 节妇))
            :place (s16h / 其下)
            :mod (s16k / 可能)
            :aspect state)
        :op2 (s16w / 附-01
            :ARG1 (s16v / 诗句
                :mod (s16r / 对联)
                :mod (s16c / 相关))
            :ARG2 (s16b / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17b / 兴建-01
    :ARG1 (s17p / 牌坊
        :mod (s17a / 贞孝节烈))
    :condition (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17e / 准许-01
            :ARG0 (s17g / 官方)
            :aspect performance)
        :mod (s17h / 必须)
        :aspect performance)
    :mod (s17c / 才能)
    :aspect process)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18d / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18h / 地方))
        :ARG1 (s18p / 程序
            :mod (s18b / 建造-01
                :aspect process))
        :aspect activity)
    :op2 (s18e / 报告-01
        :ARG0 s18g
        :ARG2 (s18t / 督抚
            :mod (s18u / 直省))
        :temporal (s18k / 后
            :op1 (s18f / 查访-01
                :aspect performance))
        :aspect performance)
    :op3 (s18i / 奏请-00
        :ARG0 s18g
        :ARG1 (s18j / 旌表)
        :temporal (s18m / 上报-01
            :ARG2 (s18n / government-organization
                :name (s18o / name :op1 "礼部"))
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19c / and
            :op1 (s19d / 建-01
                :ARG0 (s19m / and
                    :op1 (s19p / 人
                        :mod (s19j / 旌表
                            :mod (s19k / 贞节))
                        :ARG1-of (s19l / 褒扬-01
                            :aspect performance))
                    :op2 (s19q / 家属)
                    :op3 (s19r / 同乡))
                :ARG1 (s19u / 坊)
                :affectee s19p
                :aspect performance)
            :op2 (s19e / 立-01
                :ARG0 s19m
                :ARG1 (s19v / 碑)
                :affectee s19p
                :aspect performance))
        :temporal (s19t / 时期
            :mod (s19n / government-organization
                :name (s19o / name :op1 "北洋" :op2 "政府")))
        :aspect performance)
    :op2 (s19f / 撰写-01
        :ARG0 (s19x / 官员
            :mod (s19y / 地方))
        :ARG1 (s19w / 碑文)
        :manner (s19z / 亲)
        :mod (s19h / 亦)
        :mod (s19i / 会)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20w / 撰写-01
    :ARG0 (s20h / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20o / have-org-role-92
            :ARG2 (s20g / government-organization
                :name (s20m / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20j / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20k / 寡妇
        :name (s20l / name :op1 "牛萧福贞")
        :ARG1-of (s20d / 死-01
            :manner (s20e / 惨)
            :place (s20c / city
                :name (s20f / name :op1 "成都"))
            :aspect performance))
    :temporal (s20t / date-entity
        :era (s20u / 民国)
        :year (s20y / 十三)
        :month (s20z / 十一))
    :mod (s20a / 如)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21r / local-region
            :name (s21n / name :op1 "台金" :op2 "地区")
            :direction (s21d / 内))
        :ARG2 (s21p / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21m / 至少)
            :mod (s21b / 贞孝)
            :mod (s21c / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21k / building
            :name (s21o / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :mod (s21q / 其中)
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21x / county
                    :name (s21y / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21j / 古迹
            :mod (s21i / 国定))
        :mod (s21g / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22a / 其他)
        :mod (s22c / 贞孝)
        :mod (s22d / 节烈)
        :ARG0-of (s22e / 有名-01
            :aspect state))
    :ARG1 (s22m / and
        :op1 (s22k / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22w / 位于-01
                :ARG1 (s22x / city-district
                    :name (s22y / name :op1 "大甲区")
                    :part-of (s22t / city
                        :name (s22u / name :op1 "台中市")))
                :aspect state))
        :op2 (s22l / building
            :name (s22o / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22v / 位于-01
                :ARG1 (s22q / park
                    :name (s22r / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22s / city
                        :name (s22z / name :op1 "台北市"))
                    :direction (s22f / 内))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23m / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23a / and-contrast
        :op1 (s23e / exist-91
            :ARG1 (s23c / city
                :name (s23d / name :op1 "厦门市")
                :part-of (s23f / province
                    :name (s23g / name :op1 "福建省"))
                :direction (s23h / 内))
            :ARG2 (s23p / 牌坊
                :quant 11
                :unit (s23u / 座)
                :mod (s23t / 总共)
                :mod (s23v / 贞孝)
                :mod (s23w / 节烈))
            :temporal (s23x / 现在)
            :mod (s23y / 还)
            :aspect state)
        :op2 (s23i / exist-91
            :ARG1 (s23j / province
                :name (s23k / name :op1 "湖南省"))
            :ARG2 (s23q / 牌坊
                :quant 1
                :unit (s23z / 座)
                :mod (s23l / 至少))
            :aspect state))
    :temporal (s23o / date-entity :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24m / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 贞节牌坊)
            :ARG1 (s24f / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24z / 糟粕
                :possessor (s24x / 社会
                    :era (s24e / 封建)))
            :aspect state))
    :mod (s24u / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25g / 工具
                :purpose (s25j / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25d / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25k / 地位
                        :mod (s25l / 显赫)
                        :possessor s25h)
                    :aspect activity))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25c / 关怀-01
            :polarity -
            :ARG0 s25h
            :ARG1 (s25w / 妇女
                :mod (s25n / 守节))
            :mod (s25o / 并未)
            :mod (s25t / 真正)
            :aspect state))
    :mod (s25y / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (document-creation-time :before s2d)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3k)
               (document-creation-time :before s4d)
               (document-creation-time :before s4e)
               (document-creation-time :before s5z)
               (document-creation-time :before s5x)
               (document-creation-time :before s5y)
               (document-creation-time :before s6x)
               (document-creation-time :before s7i)
               (document-creation-time :before s7b)
               (document-creation-time :before s8s)
               (document-creation-time :before s8d)
               (document-creation-time :before s9s)
               (document-creation-time :before s9b)
               (document-creation-time :before s10c)
               (document-creation-time :before s11d)
               (document-creation-time :before s11e)
               (document-creation-time :before s12k)
               (document-creation-time :before s12f)
               (document-creation-time :before s12d)
               (document-creation-time :before s13b)
               (document-creation-time :before s13d)
               (document-creation-time :overlap s13w)
               (document-creation-time :before s14f)
               (document-creation-time :before s14k)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s15l)
               (document-creation-time :overlap s15q)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16w)
               (document-creation-time :before s17b)
               (document-creation-time :before s18d)
               (document-creation-time :before s18e)
               (document-creation-time :before s18i)
               (document-creation-time :before s19b)
               (document-creation-time :before s19d)
               (document-creation-time :before s19e)
               (document-creation-time :before s19f)
               (document-creation-time :before s20w)
               (document-creation-time :overlap s21e)
               (document-creation-time :before s21l)
               (document-creation-time :overlap s22b)
               (document-creation-time :before s23r)
               (document-creation-time :before s23o)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23i)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s24i)
               (document-creation-time :overlap s25r)
               (document-creation-time :overlap s25i)
               (document-creation-time :overlap s25c)
               (s9b :before s9s)
               (s11e :before s11d)
               (s12k :before s12f)
               (s18d :before s18e)
               (s18e :before s18i)
               (s18f :before s18e)
               (s18m :before s18i))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3e)
            (author :full-affirmative s4d)
            (author :full-negative s4e)
            (author :full-affirmative s4b)
            (author :full-affirmative s5z)
            (author :full-affirmative s5x)
            (author :full-affirmative s5y)
            (author :full-affirmative s5r)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s8s)
            (author :full-negative s8d)
            (author :full-affirmative s8y)
            (author :full-affirmative s8b)
            (author :full-affirmative s9s)
            (author :full-affirmative s9b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10i)
            (author :full-affirmative s10r)
            (author :full-affirmative s11d)
            (author :full-affirmative s11e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12e)
            (author :full-affirmative s13w)
            (author :full-affirmative s13b)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-negative s15d)
            (author :full-affirmative s15l)
            (author :full-affirmative s15q)
            (author :full-affirmative s16i)
            (author :full-affirmative s16u)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16w)
            (author :full-affirmative s17b)
            (author :full-affirmative s17d)
            (author :full-affirmative s18d)
            (author :full-affirmative s18e)
            (author :full-affirmative s18i)
            (author :full-affirmative s19b)
            (author :full-affirmative s19d)
            (author :full-affirmative s19e)
            (author :full-affirmative s19f)
            (author :full-affirmative s20w)
            (author :full-affirmative s20d)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s22b)
            (author :full-affirmative s23r)
            (author :full-affirmative s23e)
            (author :full-affirmative s23i)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-negative s25c))
    :coref ((s1p :same-entity s2p)
            (s1p :same-entity s3p)
            (s1p :same-entity s4p)
            (s1p :same-entity s6p)
            (s1p :same-entity s7p)
            (s1p :same-entity s17p)
            (s12p :same-entity s13p)
            (s12x :same-entity s13c)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :mod 封建
  you have, the gold does not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :era 封建; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; and :op1 守节-00; 守节-00; and :op2 守孝-00; 守孝-00; and :ARG0 女性; 表扬-01 :aspect habitual; identity-91 :mod 则; 则; identity-91 :aspect state ... (3 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; and :op6 等; 等; 区分-02 :mod 亦; 区分-02 :mod 会; 会; 区分-02 :aspect performance; have-cause-91 :ARG2 同-01; 同-01; 同-01 :polarity - ... (4 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91; but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早 ... (7 more)
  you have, the gold does not: have-concession-91; have-concession-91 :ARG1 and-contrast; and-contrast; and-contrast :op1 追溯-02; 追溯-02 :ARG0 记载; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; have-degree-91 :ARG1 记载; have-degree-91; have-degree-91 :ARG2 早; have-degree-91 :ARG3 最; 追溯-02 :ARG1 明代 ... (15 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 各地 :part country
  you have, the gold does not: 各地 :place country
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三" ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 当局 :era 清代; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :aspect habitual; identity-91 :ARG2 方法; 方法 :mod 其中; 方法 :quant 一; 一; 方法 :unit 种 ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 :mod 彰显-01; and :op1 守节 ... (5 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :place country; 设立-01 :mod 最后; have-cause-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 彰显-01 :ARG0 效果; and :op1 守节-00; 守节-00; and :op2 守孝-00; 守孝-00; 彰显-01 :aspect process; 达到-01 :cause 有限-01; 数目 :possessor 银两 ... (2 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and ... (6 more)
  you have, the gold does not: 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 要求-02 :aspect state; 冲击-01 :cause 倡议; 倡议; 倡议 :topic and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议; 遭到-01 :mod 即 ... (2 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod 最后; 最后; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国; 现存-01 :aspect state ... (3 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; 考查-01 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :place country; country; country :name name; name; name :op1 "中国"; 存在-01 :ARG1 牌坊 ... (17 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (4 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (10 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任 ... (9 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 刻-01 :ARG1 字; 字; 字 :quant 四; 四; 题写-01 :ARG1 字; have-org-role-92 :ARG1 individual-person; have-org-role-92 ... (15 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 地区 :quant 各; contrast-01 :ARG2 and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91; 形式 :mod 少数; contrast-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 地区 :mod 各; but-91 :ARG2 and-contrast; and-contrast :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and-contrast :op2 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (17 more)
  you have, the gold does not: and :op1 identity-91; 字 :place 上面; 用-01 :ARG1 字; 用-01; 用-01 :mod 常; 常; 用-01 :aspect habitual; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01 ... (16 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 准许-01 :aspect performance; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :condition 得到-01; 得到-01 :ARG0 牌坊; 得到-01 :ARG1 准许; 准许; 准许 :mod 官方; 官方; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization ... (4 more)
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect activity; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :ARG0 官; 查访-00 :aspect performance; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG2 government-organization; 奏请-00 :temporal 上报-00; 上报-00; 上报-00 :ARG0 官 ... (1 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表 :mod 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡 ... (17 more)
  you have, the gold does not: and :op1 允许-01; and :op1 建-01; 建-01; 建-01 :ARG0 and; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :ARG0 政府; 褒扬-00 :mod 贞节; 褒扬-00 :mod 旌表; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect performance; and :op2 立-01 ... (17 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇 ... (7 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 惨死-00 :ARG1 寡妇; 惨死-00; 惨死-00 :place city; 惨死-00 :aspect performance; 撰写-01 :temporal date-entity ... (6 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG0 building; name :op2 "县"; include-91 :ARG1 building; include-91; include-91 :ARG2 牌坊; 列为-01 :mod 更; 更
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 包括-01 :ARG0 牌坊; 牌坊 :mod 有名; 有名; 包括-01 :ARG1 and; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district ... (10 more)
  you have, the gold does not: 包括-01 :ARG1 牌坊; 有名-01 :ARG1 牌坊; 有名-01; 有名-01 :aspect state; 包括-01 :ARG2 and; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name ... (14 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03; 有-03 :ARG1 province ... (9 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; name :op1 "厦门晚报"; 报道-01 :ARG1 and-contrast; and-contrast :op1 exist-91; exist-91; exist-91 :ARG1 city; city :direction 内; 内; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state ... (11 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 社会 :mod 现代; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会
  you have, the gold does not: 社会 :era 现代; and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect activity; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (牌坊(s1) :same-entity 牌坊(s7)) ... (116 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :before 区分-02(s4)); (document-creation-time :overlap 同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 追溯-02(s5)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达到-01(s8)); (author :full-negative 达到-01(s8)); (实行-01(s9) :after 建立-01(s9)); (document-creation-time :before 遭到-01(s10)); (废除-01(s11) :after 执政-01(s11)); (document-creation-time :before 考查-01(s12)); (author :full-affirmative 考查-01(s12)); (document-creation-time :before 位于-01(s13)); (牌坊(s12) :same-entity 牌坊(s13)); (document-creation-time :before 放-01(s14)); (author :full-affirmative 放-01(s14)); (author :full-negative 同-01(s15)) ... (21 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :mod 封建
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :era 封建; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 妇女; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 守节; 行为 :mod 守孝; 行为 :possessor 女性; 表扬-01 :aspect state; identity-91 :mod 则; 则; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 贞操 :possessor 女性 ... (1 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00 ... (5 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈; and :op4 牌坊; 牌坊 ... (17 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91; but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (12 more)
  you have, the gold does not: and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; have-degree-91 :ARG1 记载-01; have-degree-91; have-degree-91 :ARG2 早; have-degree-91 :ARG3 最; 追溯-02 :ARG1 明代 ... (25 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 各地 :part country
  you have, the gold does not: 各地 :place country
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三" ... (1 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 当局 :era 清代; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 一; 一; 种 :mod 其中 ... (6 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :ARG0 当局; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 拨发-01 :ARG1 银两; 拨发-01 :purpose 建-01; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01 ... (3 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :place country; have-cause-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 当局 :mod 最后; 效果 :topic 彰显-01; 彰显-01 :aspect state; 达到-01 :reason 有限-01; 银两 :purpose 建-01; 建-01 :aspect performance; 拨发-01 :ARG1 数目; 达到-01 :aspect state
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性 ... (13 more)
  you have, the gold does not: 冲击-01 :ARG0 倡议; 倡议; 倡议 :topic and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议; 要求-01 :ARG0 习惯; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性 ... (4 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect activity
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; and; and :op1 现存-01; 现存-01 :place 中国 ... (4 more)
  you have, the gold does not: consecutive; consecutive :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; name :op1 "文物局"; county :part government-organization; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name; name ... (23 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (8 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 该县 :part human-settlement; 该县; 该县 :refer-number singular ... (8 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二 ... (7 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 四; 四; 字 :mod string-entity; string-entity; string-entity :value "节励松筠"; 题写-01 :ARG1 字; have-org-role-92 :ARG1 individual-person ... (8 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 地区 :quant 各; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91; 形式 :mod 少数; contrast-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 地区 :mod 各; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and :op2 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (17 more)
  you have, the gold does not: and :op1 identity-91; 用-01 :ARG1 字; 用-01; 用-01 :frequency 常; 常; 用-01 :place 上面; 用-01 :aspect habitual; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01 ... (14 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :condition 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 上报-01 :mod 在 ... (1 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect process; 掌控-01 :aspect activity; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :temporal 上报-01
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 建坊-00 :affectee 人 ... (14 more)
  you have, the gold does not: and :op1 允许-01; and :op1 建-01; 建-01; 建-01 :ARG0 and; 人 :mod 旌表; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect performance; and :op2 立-01; 立-01 :ARG0 and; 立-01 :ARG1 碑; 碑; 立-01 :affectee 人 ... (14 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person; individual-person :name name ... (8 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee 寡妇; 寡妇 :name name; 死-01 :ARG1 寡妇; 死-01; 死-01 :manner 惨; 惨; 死-01 :place city; 死-01 :aspect performance ... (7 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; local-region :direction 内; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; building :mod 其中; 其中 ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name ... (8 more)
  you have, the gold does not: 有名-01 :ARG0 牌坊; 有名-01; 有名-01 :aspect state; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state ... (12 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03; 有-03 :ARG1 province ... (7 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and-contrast; and-contrast :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; city :direction 内; 内; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and-contrast :op2 exist-91 ... (8 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 束缚-01 :ARG0 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会
  you have, the gold does not: and :op1 束缚-01; 束缚-01 :ARG0 贞节牌坊; 贞节牌坊; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; identity-91 :ARG1 贞节牌坊; 糟粕 :possessor 社会
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect activity; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)); (author :full-affirmative 设立-01(s8)) ... (97 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before 区分-02(s4)); (document-creation-time :before 同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (document-creation-time :before 追溯-02(s5)); (document-creation-time :before 存在-01(s5)); (author :full-affirmative 记载-01(s5)); (document-creation-time :before identity-91(s7)); (author :full-affirmative 兴建-01(s7)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达到-01(s8)); (author :full-negative 达到-01(s8)); (author :full-affirmative 建-01(s8)); (document-creation-time :before 建立-01(s9)); (建立-01(s9) :before 实行-01(s9)); (author :full-affirmative 要求-01(s10)); (执政-01(s11) :before 废除-01(s11)); (document-creation-time :before 考查-01(s12)); (document-creation-time :before date-entity(s12)); (考查-01(s12) :before 发现-01(s12)); (author :full-affirmative 考查-01(s12)); (document-creation-time :before date-entity(s13)) ... (35 more)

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
