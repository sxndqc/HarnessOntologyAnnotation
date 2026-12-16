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

- Format: write exactly one `# ::snt N` graph for each numbered sentence, using the document's own numbering. Never split a sentence into "15b"/"29b", never skip a sentence, and never add free-text "Note:" lines. Use only the roles in the specification. Invented roles such as `:poss`, `:location`, `:conj`, `:same-event-marker`, `:location-of?`, or `:opN` under an event predicate are errors. Use `:possessor`, `:place`, and `:part`/`:part-of`.
- Do not put `:modal-strength` inside sentence graphs (the gold never does). Modal strength goes only in the document-level `:modal` group.
- Lexical concepts are the Chinese words as written in the sentence (after segmentation): 年, 天, 小时, 米, 公里, 汽车, 医院, 家属, 人, 以为-01. English words such as year, day, meter, car, hospital, family, think-01, almost or rare-02 are wrong. English is used only for abstract concepts (spec 2.1/2.2) and named-entity types.
- Predicates: look up every verb with propbank_lookup and use the sense it has. Common verbs (设计, 授权, 认为, 发行, 生产, 通过, 出产, 接受, 批评, 宣布, 造成, 发布, 地震, 位于, 接驳, 半倒) all have entries. When the lookup returns nothing, the gold still writes `-01`, never `-00`: 失联-01, 停驶-01, 移除-01, 外宿-01. Examples: 空袭-01, 停产-01, 中止-01, 援助-01, 刻有-01 (ARG1 = the thing carved on, ARG2 = what is carved), 身亡-01 (ARG0 = the one who dies), 发生-01, 致使-01, 授权-01 ('授权发行 X': ARG1 = 发行-01), 方便-01, 地震-01. Keep the word as segmented: 刻有-01, not 刻-01; 头戴-01, not 戴-01. A verb + complement written as two tokens is looked up as one word first: 贴 出 → 贴出-01 (ARG2 = where it is posted).
- Event nouns are given predicate senses when they denote actions: 援助-01, 救援-01, 行动-01, 裁决-01, 空袭-01, 发言-01. Nominalized events get `:aspect` and modal triples too.
- Copula 是 with a nominal predicate becomes `identity-91` (ARG1 subject, ARG2 predicate noun), never `be-01`. "X 是 为了 Y" becomes `(identity-91 :ARG1 X :purpose Y)`. An adjective predicate is its own PropBank sense whenever the lookup has one, not `have-mod-91`: `(有限-01 :ARG0 流通-01 :degree (非常))`, `(少-01 :ARG1 铸造量)`, `(离谱-01 :ARG0 金额)`, `(薄-01 :ARG0 坯饼)`. Use `have-mod-91` only when there is no sense. The definitional "X 是 由 A 设计、… 生产 的 一种 N", where N repeats X, gets no identity-91: the main relative-clause verb is the root, `(设计-01 :ARG0 A :ARG1 X)`, and the other events hang on X (`:ARG1-of 生产-01`).
- Existential/possessive 有: "处所 有 X" is `exist-91` (ARG1 the location, ARG2 the theme) or 有-03. "X 有/存在 Y" for ownership or parts is `have-91` (ARG1 possessor, ARG2 possessum). Don't use 存在-01 with the possessor as ARG0.
- Numbers with classifiers or units: put them straight on the noun, `(金币 :quant 3 :unit (美元))`, `(人员 :quant 173 :unit (名))`, `(货车 :quant 1 :unit (辆))`. Do not wrap them in monetary-quantity or person. Use distance-quantity, temporal-quantity and seismic-quantity only for real measures (15.5 千米, 数十 秒钟), with the Chinese unit word. Write 约 N as `(约 :op1 N)`. Keep demonstrative + classifier as two nodes: 这种 is `:mod (这) :unit (种)`.
- Relative time words become a node with `:op1`, attached by `:temporal`:
  - "X 后" is `:temporal (后 :op1 X)`.
  - "X 时" is `(时 :op1 X)`.
- "截至/至 date" is `(截至 :op1 date-entity)` or `(至 :op1 date-entity)`: use the word that is actually in the sentence.
  - "事发前3天" is `(temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - "两年后" is `(后 :op1 (两年))`.
  - Do not resolve relative times to computed dates (次年 stays 次年, not 1890).
- Keep adverbs as `:mod`/`:temporal` nodes: 立刻 (:temporal), 曾, 已, 原本, 最终, 只能, 再也, 随后, 今后, 一度, 全面. 此后 is `:temporal (后 :op1 (此))`, and 此 can corefer with the earlier event.
- Discourse connectives:
  - 但/但是/还是 (adversative) is `but-91` (ARG1 the first clause, ARG2 the 但 clause). This includes 虽然…但 and 即使…还是.
  - 而/而是 contrast is `contrast-91` or `and-but`.
  - 并/并且/及/和 between clauses is `and`.
  - Clear temporal succession (然后, 随即, 随后, 尔后) is `consecutive`.
  - 因/由于/因为 X is `:cause X` (or `:reason`).
  - Light causal verbs like 致使 ("X 致使 Y") are `(have-cause-91 :ARG1 Y :ARG2 X)`.
- Named entities: put the name in `name`, one `:opN` per segmented token. Do not include generic words that are separate concepts (行为, 案, 事件). Type choices from the gold:
  - 世界中央厨房 / 联合国 bodies: `international-organization`.
  - 以色列国防军: `(armed-organization :name "国防军")` linked to `(country "以色列")`.
  - 哈马斯: `armed-organization`.
  - 加沙/加沙地带: `local-region`.
  - 国会/联邦国会: `government-organization`.
  - 以军: `(军队)` linked to `(country "以色列")`.
  - A named operation: `event` with all words in the name, e.g. "阿克萨" "洪水" "行动".
  - A named person is `person` with `:name`.
- Titles and roles:
  - "机构 + 职位 + 人名": `(person :name … :ARG1-of (have-org-role-92 :ARG2 机构 :ARG3 职位))`.
  - An unnamed official ("联合国国际法院法官", "联合国观察员"): `(法官 :ARG3-of (have-org-role-92 :ARG2 机构))`.
  - Kinship ("妻子"): `have-rel-role-92`, with ARG4 = 妻子.
- Quoted or reported speech: the content is the ARG1 of the speech verb (称-02, 表示-01, 指出-01, 写道-01), inside the same graph. Several quoted clauses are an `and` under ARG1. Annotate the quoted clauses fully: negation, imperative `:mode`, conditionals with `have-condition-91`, 才能 with `have-condition-91`, 都会 with `have-cause-91`. Quoted pronouns (我, 我们, 咱) stay nodes inside the quote. Don't collapse quoted clauses into noun nodes, and don't write them as separate graphs.
- Aspect choices from the gold:
  - performance: completed past events.
  - state: descriptions such as 刻有, 有, 位于, identity-91.
  - activity: ongoing 正在/正 events (面临, 发生 饥荒).
  - habitual: general or repeated practice (提供武器, 工作-01 of employees, generic statements).
  - endeavor: an incomplete or interrupted attempt (继续逃命, 计划中的供应).
- Document-level temporal:
  - Use `(document-creation-time :before E)` for the main past event of each sentence, or for its date-entity.
  - Use `(date :contained E)` or `(date :overlap E)` to anchor an event to its date.
  - Relate the other events of the sentence to the main event: `(Main :after Sub)` means Sub is after Main. `(Main :before Sub)` means Sub is before Main.
  - Never use `root` as a temporal parent.
  - Don't dump events under `past-reference`. Use `present-reference :overlap` only for current states (coin designs, nationalities).
  - Every event needs a temporal parent, including subordinate ones.
- Document-level modal:
  - Write `(root :modal author)` once.
  - Give EVERY event node (main, subordinate, relative-clause, nominalized, and events inside quotes) a triple, normally `(author :full-affirmative E)`.
  - Negated events (不, 没有, 不可, polarity -) get `(author :full-negative E)`. Hedged events (难得 = rarely) get partial-negative.
  - Don't invent triples like `(X :quote Y)` or `(E :partial-affirmative purpose)` in the modal group.
- Coreference: keep it selective. Link mainly anaphoric mentions to their antecedent: 这场袭击/本次空袭 → the attack, 事发 → the attack event, 此 → the earlier event, 该组织 → the organization. Example: `(s1x :same-event s2x2)`. Chain each pair from the earlier to the later mention. Do NOT chain a repeated full name (世界中央厨房, 以色列) through every sentence. Separate parts of a set (第二次空袭 vs 这次空袭) are `:subset-of`.
- One sentence = exactly ONE rooted graph. Never write two or more top-level graphs under one `# ::snt N`. When a sentence has several clauses (posting + staying out, criticizing + removing + saying, a claim + a quote), join them under one `and` / `consecutive` / `but-91` root, or attach the extra clause by `:cause`, `:temporal`, etc.
- Every concept is a node with its own variable, including the ROOT and every `and`, `but-91`, `后`, `temporal-quantity` and `country`: `(s2r / and …)`, `:mod (s2x4 / 自由)`, `:temporal (s3x16 / 后 :op1 …)`. A node without a variable, `(全员)`, `(and …)`, or two words in one node, `(基本 生活所需)`, makes the WHOLE sentence unscorable: give each word its own node. The nodes most often left without a variable are `and`, `have-org-role-92`, `have-rel-role-92`, `have-mod-91`, `have-91` and `identity-91`. Always write `:ARG1-of (s9h / have-org-role-92 …)` and `:op1 (s10a / and …)`. Before you finish, scan every `(` and check that a variable and ` / ` follow it. Never write a bare word as a value (`:mod 自由`). The only bare values are numbers, quoted strings, `-`/`+` and attribute values. Define every variable before you reuse it, and never append notes or fixes after the graphs.
- '位于' / 'X 在 处所' (predicative location) is `(have-place-91 :ARG1 X :ARG2 location)`, not 位于-01. A latitude/longitude point: `(location :direction (北) :quant 23.77 :unit (度))`.
- Name ops follow the document's tokens exactly: one op per token, never re-split or merged. A token like 中横公路, 苏花公路, 苏花改 or 傅崐萁 is one `:op1`. The separate tokens 民主 进步 党 are three ops, never "民主进步党". Chinese personal names are ONE `:op1` with the whole name as segmented: `:op1 "傅崐萁"`, `:op1 "张维倩"`, `:op1 "王如意"`. Never split surname and given name into separate ops.
- Occurrence counts 'N 次' on an event ('发生 7 次 地震') are `:mod (frequency-quantity :quant 7 :unit (次))` on the event. Magnitudes and intensities (7.2 级, 烈度 6 强) are `seismic-quantity` with the Chinese unit word.
- Never use `:poss`, `:quantity`, `:time` (outside date-entity) or `:location` in sentence graphs. The temporal group uses only `:before`, `:after`, `:overlap`, `:contained` and `:depends-on`: never `:same-event` (that is coref) and never `:contains`. Modal triples go only on event nodes, never on persons or have-org-role nodes.
- Ordinals (第一 辆, 第三次, 第二 批): `:ord (ordinal-entity :value 1 :unit (辆))`. Never write a bare `:ord 1`. A number written as a Chinese numeral (两天, 一小时) keeps the word as a node: `:quant (两)`, `:quant (一)`. Arabic numerals stay digits.
- Verbal modifiers inside noun phrases become events: 救援物资 → `(物资 :mod (救援-01))`, 武装成员/武装人员 → `:mod (武装-01)`, 工作人员 → `(人员 :ARG0-of (工作-01))`, 种族灭绝罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`. Each one gets aspect and modal triples.
- Subsets use include-91 (ARG1 subset, ARG2 superset). '其中 27 人 为 儿童' → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`. '遇难者 中 1 人…' → `(include-91 :ARG1 (and …) :ARG2 (遇难者))`. 'X 等 缘故' → `(缘故 :ARG2-of (include-91 :ARG1 X))`. Do not use :part for this.
- Parenthesised alternatives in a name: (简称 UNRWA) → `:ARG1-of (简称-01 :ARG2 (unrwa))`. An abbreviation or English gloss in brackets → `:ARG1-of (identity-91 :ARG2 (ocha))`, `(deconflicted-zone)`. Never add it as an extra name op. Punctuation inside a name is its own op: "以色列" "—" "哈马斯" "战争"; "何塞" "·" "安德烈斯".
- Support verbs that have PropBank senses are the predicate, with the event noun as an argument: 予以-01 (ARG1 反击-01), 长达-01 (ARG0 thing, ARG1 length), 获-01 (ARG1 指定-01), 离-02 (ARG0 entity, ARG1 reference point, ARG2 distance), 用于-01 / 用以-01 (ARG2 purpose), 发动-01 (ARG1 袭击-01). A bare 进行 before an event noun is dropped: 进行 封锁 → 封锁-01, 进行 分析 → 分析-01.
- Look up the whole compound before you split a segmented sequence: 营养 不 良 → 营养不良-01, 不治 身亡 → 不治身亡-01, 致力 于 → 致力于-01. 'X 是否 Y' → `(调查-01 :ARG1 (truth-value :polarity-of Y))`, not `:polarity umr-unknown`.
- Temporal and modal triples connect only event variables (and date or temporal-quantity nodes for temporal). Never put them on persons, organizations, body nouns (遗体) or places. Chain each sentence's sub-events: e.g. (卸下 :after 离开), (离开 :after 命中). A narrative sentence may also be anchored to an event of the previous sentence.
- Materials take `:material`: 银质 硬币 → `(硬币 :material (银质))`, 铜质 分币 → `:material (铜质)`. A side or part of an object as the site of a description is `:place`: "硬币 正面 刻有 X" → `(刻有-01 :ARG1 (硬币) :ARG2 X :place (正面))`. "周围 有 X" (said of that object) → `(有-03 :ARG1 <object> :ARG2 X :place (周围))`. "背面 的 中间 是 Y" → `(identity-91 :ARG1 <object> :ARG2 Y :place (背面 :part (中间)))`.
- An event noun that only names or refers back to an event already introduced (地震 期间, 受 地震 影响, 该 次 地震, 地震 发生 时) is a plain node `地震`: no `-01`, no aspect, no modal triple. Give the sense only where the event itself is asserted, e.g. the first 发生 逆冲 地震. Do not `:same-event` chain such repeated mentions across sentences.

## Edits so far (most recent last)

- applied add: gold uses frequency-quantity and seismic-quantity here
- applied add: invented roles and misplaced relations in both runs
- applied modify: quotes in doc 2 (sentences 10, 12, 13) were detached or collapsed
- applied modify: run 1 wrote 截至 where the text had 至
- applied modify: gold splits 此后 into 后 + 此
- applied add: bare :ord values and digitized Chinese numerals in both runs
- applied add: runs left these as plain nouns or merged them
- applied add: both runs used :part/identity for 其中/中/等
- applied add: UNRWA put in :op9, glosses dropped, punctuation ops dropped
- applied add: runs dropped 予以/长达/获/离/用于 and kept 进行
- applied add: run 1 split 营养不良 into 营养-01 + polarity; 是否 was mishandled
- applied modify: run 1 chained named entities everywhere; gold links anaphora (事发, 此, 该组织)
- applied modify: run 2 again wrote variable-less nodes; sentences 8, 11, 21 were lost
- applied add: run 2 used persons and organizations as temporal and modal endpoints
- applied modify: Run 2 again lost sentences to variable-less and/have-mod-91 nodes, and run 1 wrote a bare have-org-role-92 three times.
- applied modify: The runs split single-token road names and merged a multi-token party name.
- applied modify: The gold uses -01 for unlisted verbs (失联/停驶/移除/外宿) and the compound 贴出-01; the runs wrote -00 and 贴-01.
- applied modify: The gold uses adjective -01 senses and a 设计-01 root; the runs used have-mod-91 and identity-91/and roots.
- applied add: Both runs used :mod for materials and made 正面/周围 the arguments.
- applied add: The gold keeps the referring 地震 plain in sentences 3-7 with no coref; the runs made 地震-01 nodes and chained them.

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
(s1i / identity-91
    :ARG1 (s1a / 案
        :mod (s1y / 遇袭-00
            :undergoer (s1v / 车队
                :possessor (s1o / international-organization
                    :name (s1on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :place (s1g / local-region
                :name (s1gn / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1e / 事件
        :mod (s1k / 空袭-01
            :ARG0 (s1m / armed-organization
                :mod (s1c / country :name (s1cn / name :op1 "以色列"))
                :name (s1mn / name :op1 "国防军"))
            :ARG1 s1v
            :instrument (s1d / 无人机)
            :mod (s1f / frequency-quantity :quant 3 :unit (s1u / 次))
            :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1dp / 晚))
            :aspect performance))
    :temporal (s1sh / 时
        :op1 (s1pr / 提供-01
            :ARG0 s1v
            :ARG1 (s1ae / 援助-01
                :mod (s1h / 人道)
                :mod (s1fo / 粮食)
                :aspect performance)
            :aspect activity)))

# ::snt 2
# sentence level graph:
(s2c / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :mod (s2h / 人道)
            :part-of (s2v / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2x / 袭击-01
        :ARG1 s2v
        :mod (s2z / 这)
        :unit (s2u / 场)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3ac / 行动-01
                :ARG0 s3o
                :mod (s3ha / 援助-01
                    :ARG0 s3o
                    :mod (s3hu / 人道)
                    :place (s3g / local-region
                        :name (s3gn / name :op1 "加沙" :op2 "地带"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :temporal (s3bh / 后
            :op1 (s3f / 发生-01
                :ARG0 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3q / 指出-01
        :ARG0 s3o
        :ARG1 (s3r / have-mod-91
            :ARG1 (s3xw / 行为
                :ARG1-of (s3and / and
                    :op1 (s3wz / 作为-01
                        :ARG1 (s3fl / 粮食)
                        :ARG2 (s3wp / 武器 :mod (s3zz / 战争))
                        :aspect habitual)
                    :op2 (s3jj / 袭击-01
                        :ARG1 (s3aa / 援助者 :mod (s3hu2 / 人道))
                        :aspect habitual)))
            :ARG2 (s3bu / 饶恕-01
                :ARG1 s3xw
                :polarity -
                :aspect state))
        :aspect performance)
    :op3 (s3lh / 表示-01
        :ARG0 (s3ld / 领袖
            :mod (s3sj / 世界)
            :mod (s3gc / 各国))
        :ARG1 (s3zj / 震惊-01
            :ARG1 s3ld
            :aspect performance)
        :aspect performance)
    :op4 (s3cd / 谴责-01
        :ARG0 s3ld
        :ARG1 (s3kk / 空袭-01
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country :name (s4in / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 s4i
        :ARG1 (s4id / identity-91
            :ARG1 (s4kz / 空袭-01
                :mod (s4zh / 这)
                :unit (s4ci / 次)
                :aspect performance)
            :ARG2 (s4y / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4dao / 导致-01
                    :ARG0 (s4w / 误以为-00
                        :ARG0 s4i
                        :ARG1 (s4hh / 混入-01
                            :ARG0 (s4hm / 成员
                                :mod (s4hz / 武装)
                                :mod (s4hmn / armed-organization
                                    :name (s4hn / name :op1 "哈马斯")))
                            :ARG1 (s4cd / 车队)
                            :aspect performance)
                        :aspect state)
                    :aspect performance))))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5ev / event
            :name (s5evn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5y / 予以-01
            :ARG0 (s5ic / country :name (s5icn / name :op1 "以色列"))
            :ARG1 (s5rf / 反击-01
                :ARG0 s5ic
                :ARG1 s5ev
                :aspect performance)
            :aspect performance)
        :op2 (s5w / 宣战-01
            :ARG0 s5ic
            :ARG1 s5h
            :aspect performance))
    :op3 (s5b / 爆发-01
        :ARG1 (s5war / war
            :name (s5wn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region
        :name (s6gn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒
        :mod (s6rr / 大)
        :mod (s6rw / 人为))
    :temporal (s6hh / 后
        :op1 (s6ci / 此))
    :cause (s6c / 缘故
        :ARG2-of (s6in / include-91
            :ARG1 (s6b / 封锁-01
                :ARG0 (s6is / country :name (s6isn / name :op1 "以色列"))
                :ARG1 s6g
                :aspect performance)))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7m / 名)
        :ARG0-of (s7w / 工作-01 :aspect activity)
        :part-of (s7org / international-organization
            :name (s7on / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7j / 简称-01 :ARG2 (s7u / unrwa))
            :ARG0-of (s7pr / 提供-01
                :ARG1 (s7h / 援助-01
                    :mod (s7rh / 人道)
                    :aspect performance)
                :ARG2 (s7pm / 平民
                    :mod (s7gz / local-region :name (s7gn / name :op1 "加沙")))
                :aspect activity)))
    :temporal (s7t / 至
        :op1 (s7dt / date-entity :year 2024 :month 4 :day 2))
    :place (s7a / 行动-01 :aspect performance)
    :mod (s7yi / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8t / 通过-01
        :ARG0 (s8j / 法官
            :ARG3-of (s8ho / have-org-role-92
                :ARG2 (s8ico / international-organization
                    :name (s8icn / name :op1 "联合国" :op2 "国际法院"))))
        :ARG1 (s8rj / 裁决-01
            :mod (s8lw / 临时)
            :aspect performance)
        :temporal (s8fa / 事发-01
            :aspect performance)
        :aspect performance)
    :op2 (s8yq / 要求-01
        :ARG0 s8j
        :ARG2 (s8is / country :name (s8isn / name :op1 "以色列"))
        :ARG1 (s8and / and
            :op1 (s8bz / 保证-01
                :ARG0 s8is
                :ARG1 (s8jy / 进入-01
                    :ARG0 (s8wz / 物资 :mod (s8jz0 / 救援-01))
                    :ARG1 (s8gz / local-region :name (s8gzn / name :op1 "加沙"))
                    :manner (s8jz / 阻碍-01
                        :polarity -
                        :aspect performance)
                    :aspect performance)
                :aspect performance)
            :op2 (s8bz2 / 保证-01
                :ARG0 s8is
                :ARG1 (s8ss / 供应-01
                    :ARG1 (s8sw / 水电)
                    :mod (s8bl / 基本)
                    :aspect performance)
                :aspect performance)
            :op3 (s8zk / 展开-01
                :ARG0 s8is
                :ARG1 (s8jy2 / 救援-01
                    :mod (s8rh / 人道)
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9rl / 裁决 :mod (s9lw / 临时))
    :ARG1 (s9c / contrast-91
        :ARG1 (s9id / identity-91
            :polarity -
            :ARG1 (s9g / local-region :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9cr / 危机
                :ARG1-of (s9mf / 面临-01
                    :ARG0 s9g
                    :ARG1 (s9ff / 饥荒 :mod (s9dd / 大))
                    :aspect activity)))
        :ARG2 (s9fs / 发生-01
            :ARG1 (s9ff2 / 饥荒 :mod (s9dd2 / 大))
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10o / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10un / international-organization :name (s10n / name :op1 "联合国"))))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10p / 人
            :quant 31
            :ARG2-of (s10in / include-91
                :ARG1 (s10q / 人
                    :quant 27
                    :ARG1-of (s10id / identity-91
                        :ARG2 (s10k / 儿童))))
            :place (s10g / local-region :name (s10gn / name :op1 "加沙")))
        :ARG0 (s10c / or
            :op1 (s10yy / 营养不良-01 :aspect performance)
            :op2 (s10ts / 脱水-00 :aspect performance))
        :mod (s10yi / 已经)
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11i / identity-91
    :ARG1 (s11o / international-organization
        :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11g / 组织
        :mod (s11h / 人道)
        :ARG1-of (s11c / 创办-01
            :ARG0 (s11p / person
                :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯"))
            :ARG1 s11g
            :aspect performance)
        :ARG0-of (s11z / 致力于-01
            :ARG1 (s11x / 提供-01
                :ARG0 s11g
                :ARG1 (s11ah / 援助-01
                    :mod (s11sh / 食品)
                    :aspect performance)
                :ARG2 (s11and / and
                    :op1 (s11d1 / 灾民
                        :ARG1-of (s11ss / 影响-01
                            :ARG0 (s11zh / 灾害 :mod (s11zr / 自然))
                            :aspect performance))
                    :op2 (s11d2 / 难民))
                :aspect habitual)
            :aspect habitual)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12f / 开火-01
        :ARG0 (s12sn / 狙击手
            :part-of (s12m / armed-organization
                :mod (s12c2 / country :name (s12cn / name :op1 "以色列"))
                :name (s12mn / name :op1 "国防军")))
        :ARG1 (s12car / 汽车
            :possessor (s12o / international-organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12fa / 事发-01
            :mod (s12qian / 前))
        :aspect performance)
    :op2 (s12c / 投诉-01
        :ARG0 s12o
        :ARG2 (s12ii / country :name (s12iin / name :op1 "以色列"))
        :temporal (s12li / 立刻)
        :aspect performance)
    :op3 (s12y / 要求-01
        :ARG0 s12o
        :ARG1 (s12b / 保障-01
            :ARG1 (s12an / 安全
                :possessor (s12wr / 人员
                    :mod (s12rh / 人道)
                    :ARG0-of (s12gz / 工作-01 :aspect activity)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13xl / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13q / 约 :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13y / 用于-01
            :ARG2 (s13jy / 救援-01
                :mod (s13rh / 人道)
                :aspect performance)))
    :source (s13gh / 货船
        :part-of (s13pt / 港口
            :mod (s13bj / 北部)
            :mod (s13gz / local-region :name (s13gzn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13fq / 前
        :op1 (s13f2 / 发生-01
            :ARG0 (s13k / 空袭-01
                :aspect performance)
            :aspect performance)
        :mod (s13hr / 一)) 
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14t / 前往-01
    :ARG0 (s14gh / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / international-organization
            :name (s14on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG0-of (s14ys / 运送-01
            :ARG1 (s14wz / 物资 :mod (s14jz / 救援-01))
            :aspect performance))
    :ARG1 (s14cl / 仓库
        :ARG1-of (s14wd / have-place-91
            :ARG2 (s14cd / city :name (s14cdn / name :op1 "代尔拜莱赫")))
        :ARG2-of (s14cz2 / 存放-01
            :ARG1 (s14lq / 粮食 :mod (s14lw / 救援-01))
            :aspect performance))
    :temporal (s14sn / 尔后)
    :manner (s14hs / 护送-01
        :ARG1 s14gh
        :ARG0 (s14cz / 车队
            :ARG1-of (s14zu / 组成-01
                :ARG2 (s14qc / 汽车 :quant 3 :unit (s14ucr / 辆))))
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15m / 命中-01
        :ARG0 (s15jun / 军队 :mod (s15ct / country :name (s15cn / name :op1 "以色列")))
        :ARG1 (s15c1 / 汽车 :ord (ordinal-entity :value 1 :unit (s15u1 / 辆)))
        :instrument (s15dr / 导弹
            :mod (s15xs / 小型)
            :mod (s15jz / 精确)
            :mod (s15zd / 制导-01))
        :temporal (s15h / 后
            :op1 (s15and2 / and
                :op1 (s15xl / 卸下-01
                    :ARG0 (s15cs2 / 车队)
                    :ARG1 (s15lt2 / 粮食))
                :op2 (s15lk / 离开-01
                    :ARG0 s15cs2
                    :ARG1 (s15cl / 仓库))))
        :aspect performance)
    :op2 (s15mv / 移动-01
        :ARG1 (s15p / 人员
            :ARG0-of (s15cs / 存活-01 :aspect state))
        :goal (s15c2 / 车 :ord (ordinal-entity :value 2 :unit (s15u2 / 辆)))
        :purpose (s15lt / 逃命-01
            :ARG0 s15p
            :aspect performance)
        :aspect performance)
    :op3 (s15hu / 呼救-01
        :ARG0 s15p
        :ARG1 (s15sup / 上级)
        :instrument (s15wx / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16m / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车 :ord (ordinal-entity :value 2 :unit (s16u / 辆)))
        :temporal (s16h / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16dq / temporal-quantity :quant (s16sh / 数十) :unit (s16sc / 秒钟))
                :aspect performance))
        :mod (s16al / 也)
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 (s16p / 位置
            :ARG1-of (s16bj / 击毁-01
                :ARG1 (s16f / 汽车 :ord (ordinal-entity :value 1 :unit (s16u1 / 辆)))
                :aspect performance))
        :ARG1 s16f
        :ARG2 (s16ds / distance-quantity :quant (s16y / 约 :op1 900) :unit (s16mi / 米))
        :mod (s16jn / 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17mv / 移动-01
            :ARG1 (s17s / 幸存者)
            :goal (s17c / 汽车 :ord (ordinal-entity :value 3 :unit (s17u / 辆)))
            :purpose (s17lm / 逃命-01
                :ARG0 s17s
                :aspect performance)
            :aspect performance)
        :ARG2 (s17zd / 遭到-01
            :ARG0 s17s
            :ARG1 (s17xj / 袭击-01
                :ARG0 (s17wr / 无人机)
                :ARG1 s17s
                :ord (ordinal-entity :value 3 :unit (s17ci / 次))
                :temporal (s17h / 后
                    :op1 (s17jy / 驶离-01
                        :ARG0 s17s
                        :ARG1 (s17c2 / 汽车 :ord (ordinal-entity :value 2 :unit (s17u2 / 辆)))
                        :extent (s17ex / distance-quantity :quant (s17y / 约 :op1 1.6) :unit (s17gl / 公里))
                        :aspect performance))
                :aspect performance)
            :aspect performance))
    :op2 (s17sd / 身亡-01
        :ARG0 (s17wk / 工作者
            :quant 7
            :mod (s17rh / 人道)
            :part-of (s17vh / 车队)
            :mod (s17qy / 全员))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离 :mod (s18z / 整个))
        :ARG1 (s18dq / distance-quantity :quant 2.43 :unit (s18g / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18c / 车 :mod (s18mei / 每) :quant (s18yi / 一) :unit (s18ub / 辆))
        :mod (s18j / 几乎)
        :manner (s18p / 精确)
        :aspect performance)
    :op3 (s18n / 命中-01
        :ARG1 (s18c2 / 车 :ord (ordinal-entity :value 2 :unit (s18u / 辆)))
        :mod (s18m / 更)
        :mod (s18dr / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19c / 发现-01
        :ARG0 (s19j / 军队 :mod (s19k / country :name (s19kn / name :op1 "以色列")))
        :ARG1 (s19h / 混-01
            :ARG0 (s19p / 人员
                :quant (s19yi / 一)
                :unit (s19ren / 名)
                :mod (s19wz / 武装-01)
                :ARG1-of (s19cy / 持有-01 :ARG1 (s19gun / 枪械)))
            :ARG1 (s19g / 货车)
            :aspect performance)
        :aspect performance)
    :ARG2 (s19d / 下达-01
        :ARG0 (s19bu / 部门)
        :ARG1 (s19ml / 命令
            :mod (s19atk / 攻击-01 :aspect performance))
        :ARG2 (s19op / 操作员 :mod (s19wr / 无人机))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20i / 指出-01
    :ARG0 (s20wo / international-organization
        :name (s20wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20y / 印有-01
            :ARG0 (s20bs / 标志
                :ARG1-of (s20tg / 团体 :mod (s20gt / 该)))
            :ARG1 (s20cz / 车顶)
            :aspect state)
        :ARG2 (s20f / 发动-01
            :ARG0 (s20jn / 军队 :mod (s20jc / country :name (s20jcn / name :op1 "以色列")))
            :ARG1 (s20xj / 袭击-01
                :ARG1 (s20cd / 车队))
            :location (s20dz / 去-冲突-地带 :mod (s20dc / deconflicted))
            :aspect performance)))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / 组织 :name (s21on / name :op1 "啤令猫"))
        :ARG1 (s21ys / 影像
            :mod (s21ak / 报导-01 :ARG0 s21o))
        :aspect performance)
    :op2 (s21r / 报导-01
        :ARG0 s21o
        :ARG1 (s21b / have-mod-91
            :ARG1 (s21ak2 / 空袭-01
                :mod (s21zh / 这)
                :unit (s21ci / 次)
                :aspect performance)
            :ARG2 (s21tz / 特征
                :mod (s21is / country :name (s21isn / name :op1 "以色列"))
                :mod (s21jz / 精准)),
        :aspect performance)
    :op3 (s21c / identity-91
        :ARG1 (s21zb / 坐标
            :mod (s21k1 / 第一次))
        :ARG2 (s21l1 / location
            :direction (s21n1 / 北)
            :quant 31.4118
            :unit (s21d1 / 度)
            :part (s21l2 / location
                :direction (s21e1 / 东)
                :quant 34.3231
                :unit (s21d2 / 度)))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22l / 离-02
        :ARG0 (s22p / 位置
            :mod (s22k / 第二次)
            :ARG1-of (s22f / 发生-01 :ARG1 (s22ak / 空袭-01 :ord (ordinal-entity :value 2 :unit (s22cy / 次)) :aspect performance)))
        :ARG1 (s22ak2 / 空袭-01
            :ord (ordinal-entity :value 1 :unit (s22cy2 / 次))
            :aspect performance)
        :ARG2 (s22d / distance-quantity :quant 800 :unit (s22m / 米))
        :aspect state)
    :op2 (s22l2 / 离-02
        :ARG0 (s22p2 / 位置)
        :ARG1 (s22ak3 / 空袭-01
            :ord (ordinal-entity :value 2 :unit (s22cy3 / 次))
            :aspect performance)
        :ARG2 (s22d2 / distance-quantity :quant 1.6 :unit (s22gl / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23z / 指定-01
        :ARG0 (s23i / country :name (s23in / name :op1 "以色列"))
        :ARG1 (s23dl / 道路
            :mod (s23tt / 头)
            :mod (s23lx / 两次)
            :ARG1-of (s23yu / 遇袭-00 :aspect performance))
        :ARG2 (s23ac / 道路
            :mod (s23hm / 人道)
            :mod (s23ay / 援助)
            :mod (s23kx / 可用))
        :aspect performance)
    :op2 (s23hp / have-place-91
        :ARG1 (s23dd / 地点
            :ARG1-of (s23yz / 遇袭-00
                :ord (ordinal-entity :value 3 :unit (s23cw / 次)) :aspect performance))
        :ARG2 (s23bs / 旁边
            :part-of (s23gl / 公路 :mod (s23zt / 这条))))
    :mod (s23oc / 根据-00 :op1 (s23oo / international-organization :name (s23oon / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24rc / international-organization :name (s24rcn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 人员
            :quant 7
            :unit (s24u / 名)
            :mod (s24ch / 穿着-00)
            :part-of (s24wo / international-organization :name (s24won / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24gz / 工作-01 :mod (s24rh / 人道) :aspect activity))
        :ARG2 (s24h / 医院
            :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨")
            :mod (s24ci / city :name (s24cin / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (s24jz / 抢救-01
            :ARG1 s24w
            :aspect performance)
        :aspect performance)
    :ARG2 (s24bs / 不治身亡-01
        :ARG0 s24w
        :mod (s24qy / 全员)
        :temporal (s24zz / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-01
    :ARG1 (s25yt / 遗体)
    :ARG2 (s25yy / 医院
        :mod (s25gz / local-region :name (s25gzn / name :op1 "加沙"))
        :mod (s25nb / 南部))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26yt / 遗体
            :possessor (s26p / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26wq / 外籍)
                :ARG0-of (s26g / 工作-01 :aspect activity)))
        :path (s26eg / country :name (s26egn / name :op1 "埃及"))
        :ARG2 (s26yr / 原居国)
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26b / 葬-00
        :ARG1 (s26pz / 人员
            :mod (s26bs / 巴勒斯坦)
            :ARG0-of (s26gu / 雇佣-00))
        :place (s26gz / local-region :name (s26gzn2 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27i / include-91
    :ARG1 (s27a / and
        :op1 (s27p1 / 人 :quant 1 :unit (s27u1 / 人)
            :ARG0-of (s27w1 / 居住-01
                :location (s27lf / city :name (s27lfn / name :op1 "拉法"))
                :aspect state)
            :ARG1-of (s27pl / identity-91 :ARG2 (s27pal / 巴勒斯坦人)))
        :op2 (s27p2 / 人 :quant 1 :unit (s27u2 / 人) :source (s27po / country :name (s27pon / name :op1 "波兰")))
        :op3 (s27p3 / 人 :quant 1 :unit (s27u3 / 人) :source (s27au / country :name (s27aun / name :op1 "澳大利亚")))
        :op4 (s27p4 / 人 :quant 1 :unit (s27u4 / 人) :ARG1-of (s27dual / 具有-00 :ARG1 (s27nat / 国籍 :mod (s27us / country :name (s27usn / name :op1 "美国")) :mod (s27ca / country :name (s27can / name :op1 "加拿大")))))
        :op5 (s27p5 / 人 :quant 3 :unit (s27u5 / 人) :source (s27uk / country :name (s27ukn / name :op1 "英国")))
        :op6 (s27p6 / 人 :quant 2 :unit (s27u6 / 名)
            :mod (s27ukw / 英国)
            :ARG0-of (s27wk / 工作-01 :mod (s27rh / 人道) :aspect activity)
            :ARG1-of (s27sv / 服役-01 :ARG0 s27p6 :ARG1 (s27mil / armed-organization :name (s27milN / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队")) :aspect performance)))
    :ARG2 (s27yc / 遇难者))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28y / 要求-01
        :ARG0 (s28f1 / 家属
            :part-of (s28w1 / 人道工作者 :mod (s28au / 澳大利亚) :mod (s28s / 籍)))
        :ARG1 (s28dj / 调查-01
            :ARG1 (s28tv / truth-value
                :polarity-of (s28sj / 涉及-01
                    :ARG0 (s28sc / 事件)
                    :ARG1 (s28zz / 罪行 :mod (s28zh / 战争)) :aspect performance)))
        :aspect performance)
    :op2 (s28j / 拒绝-01
        :ARG0 (s28f2 / 家属
            :part-of (s28w2 / 人道工作者 :mod (s28mj / 美加) :mod (s28jj / 籍)))
        :ARG1 (s28jr / 接受-01
            :ARG0 s28f2
            :ARG1 (s28dy / 道歉-01 :ARG0 (s28ys / country :name (s28ysn / name :op1 "以色列")) :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s28y2 / 要求-01
        :ARG0 s28f2
        :ARG1 (s28zk / 展开-01
            :ARG1 (s28dl / 调查 :mod (s28dd / 独立))
            :aspect performance)
        :ARG2? (s28nh / 停止-01)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29o / international-organization :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29c / 协调-01
            :ARG0 s29o
            :ARG1 (s29s / 供应-01
                :ARG1 (s29g / 粮食 :quant 340 :unit (s29gu / 公吨))
                :ARG2 (s29pl / 平民 :mod (s29gz / local-region :name (s29gzn / name :op1 "加沙")))
                :aspect performance)
            :aspect performance)
        :aspect state)
    :ARG2 (s29t / and
        :op1 (s29z / 折返-01
            :ARG0 (s29bo / 船队
                :ord (ordinal-entity :value 2 :unit (s29dz / 队))
                :ARG0-of (s29yf / 运送-01
                    :ARG1 (s29lq / 粮食 :mod (s29jy / 救援-01))
                    :aspect performance))
            :ARG1 (s29cy / country :name (s29cyn / name :op1 "塞浦路斯"))
            :temporal (s29d / date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (s29id / identity-91
            :ARG1 (s29yq / 粮食
                :quant (s29y2 / 约 :op1 240)
                :unit (s29u2 / 公吨)
                :ARG1-of (s29yz / 运载-01 :ARG0 s29bo :aspect performance))
            :ARG2 (s29pc / 批
                :ord (ordinal-entity :value 2 :unit (s29pu / 批))
                :part-of (s29aid / 粮食 :mod (s29ai / 援助-01))))
        :op3 (s29id2 / identity-91
            :ARG1 (s29yq2 / 粮食
                :quant 100
                :unit (s29u3 / 公吨)
                :ord (ordinal-entity :value 1 :unit (s29pu2 / 批)))
            :ARG2 (s29bf / 卸下-01
                :ARG0 s29o
                :ARG1 s29yq2
                :temporal (s29xq / 前 :op1 (s29kx / 空袭-01 :aspect performance))
                :source (s29pt / 港口 :mod (s29bj2 / 北部) :mod (s29gz2 / local-region :name (s29gzn2 / name :op1 "加沙")))
                :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :contained s1k)
               (s1dt :contained s1y)
               (s1dt :overlap s1pr)
               (s1dt :overlap s1ae)
               (document-creation-time :before s3x)
               (s3f :after s3x)
               (s3x :overlap s3p)
               (s3x :overlap s3q)
               (s3x :overlap s3lh)
               (s3p :overlap s3ac)
               (s3ac :overlap s3ha)
               (s3q :overlap s3wz)
               (s3wz :overlap s3jj)
               (s3q :overlap s3bu)
               (s3lh :overlap s3zj)
               (s3lh :overlap s3cd)
               (s3cd :overlap s3kk)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (s4c :overlap s4k)
               (s4k :overlap s4kz)
               (s4kz :overlap s4w)
               (s4kz :overlap s4hh)
               (s4kz :overlap s4dao)
               (s4w :after s4dao)
               (document-creation-time :before s5f)
               (s5d :contained s5f)
               (s5f :after s5y)
               (s5f :after s5b)
               (s5y :overlap s5rf)
               (s5f :overlap s5w)
               (document-creation-time :before s6m)
               (s5b :after s6m)
               (s6m :overlap s6b)
               (document-creation-time :before s7dt)
               (s7dt :contained s7d)
               (s7d :overlap s7a)
               (s7d :overlap s7w)
               (s7w :overlap s7pr)
               (s7pr :overlap s7h)
               (document-creation-time :before s8fa)
               (s8fa :before s8t)
               (s8t :overlap s8rj)
               (s8t :overlap s8sh)
               (s8sh :overlap s8ct)
               (s8ct :overlap s8gen)
               (s8yq :overlap s8bz)
               (s8yq :overlap s8bz2)
               (s8yq :overlap s8zk)
               (s8bz :overlap s8jy)
               (s8bz :overlap s8jz)
               (s8bz2 :overlap s8ss)
               (s8zk :overlap s8jy2)
               (document-creation-time :before s9w)
               (s9w :overlap s9mf)
               (s9w :overlap s9fs)
               (document-creation-time :before s10r)
               (s10r :overlap s10d)
               (s10d :overlap s10yy)
               (s10d :overlap s10ts)
               (document-creation-time :before s11c)
               (s11c :overlap s11z)
               (s11z :overlap s11x)
               (s11x :overlap s11ah)
               (s11c :overlap s11ss)
               (document-creation-time :before s12fa)
               (s12fa :before s12f)
               (s12f :overlap s12c)
               (s12c :overlap s12y)
               (document-creation-time :before s13k)
               (s13k :before s13xl)
               (s13f2 :overlap s13k)
               (document-creation-time :before s14t)
               (s14t :overlap s14hs)
               (s14ys :overlap s14zu)
               (s14cz2 :overlap s14ys)
               (document-creation-time :before s15m)
               (s15lk :after s15m)
               (s15xl :overlap s15lk)
               (s15m :overlap s15mv)
               (s15mv :overlap s15hu)
               (s15mv :overlap s15lt)
               (s15cs :overlap s15mv)
               (document-creation-time :before s16m)
               (s16m :overlap s16l)
               (document-creation-time :before s17mv)
               (s17mv :overlap s17zd)
               (s17zd :overlap s17xj)
               (s17xj :overlap s17jy)
               (document-creation-time :before s18h)
               (s18h :overlap s18n)
               (document-creation-time :before s19c)
               (s19c :overlap s19d)
               (document-creation-time :before s20i)
               (s20i :overlap s20f)
               (document-creation-time :before s21f)
               (s21f :overlap s21r)
               (document-creation-time :before s22l)
               (document-creation-time :before s23z)
               (s23z :overlap s23hp)
               (document-creation-time :before s24m)
               (s24m :overlap s24bs)
               (document-creation-time :before s25y)
               (document-creation-time :before s26y)
               (s26y :overlap s26b)
               (document-creation-time :before s27yc)
               (document-creation-time :before s28y)
               (s28y :overlap s28j)
               (document-creation-time :before s29p)
               (s29p :overlap s29c)
               (s29z :overlap s29yf))
    :modal ((root :modal author)
            (author :full-affirmative s1y)
            (author :full-affirmative s1k)
            (author :full-affirmative s1pr)
            (author :full-affirmative s1ae)
            (author :full-affirmative s2d)
            (author :full-affirmative s2x)
            (author :full-affirmative s3x)
            (author :full-affirmative s3p)
            (author :full-affirmative s3ac)
            (author :full-affirmative s3ha)
            (author :full-affirmative s3f)
            (author :full-affirmative s3q)
            (author :full-affirmative s3wz)
            (author :full-affirmative s3jj)
            (author :full-negative s3bu)
            (author :full-affirmative s3lh)
            (author :full-affirmative s3zj)
            (author :full-affirmative s3cd)
            (author :full-affirmative s3kk)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4kz)
            (author :full-affirmative s4dao)
            (author :full-affirmative s4w)
            (author :full-negative s4hh)
            (author :full-affirmative s5f)
            (author :full-affirmative s5y)
            (author :full-affirmative s5rf)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d)
            (author :full-affirmative s7w)
            (author :full-affirmative s7pr)
            (author :full-affirmative s7h)
            (author :full-affirmative s7a)
            (author :full-affirmative s8t)
            (author :full-affirmative s8rj)
            (author :full-affirmative s8fa)
            (author :full-affirmative s8sh)
            (author :full-affirmative s8ct)
            (author :full-affirmative s8gen)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8bz2)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8jy)
            (author :full-negative s8jz)
            (author :full-affirmative s8ss)
            (author :full-affirmative s8jy2)
            (author :full-affirmative s9w)
            (author :full-affirmative s9mf)
            (author :full-affirmative s9fs)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s10yy)
            (author :full-affirmative s10ts)
            (author :full-affirmative s11c)
            (author :full-affirmative s11z)
            (author :full-affirmative s11x)
            (author :full-affirmative s11ah)
            (author :full-affirmative s11ss)
            (author :full-affirmative s12f)
            (author :full-affirmative s12c)
            (author :full-affirmative s12y)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f2)
            (author :full-affirmative s14t)
            (author :full-affirmative s14ys)
            (author :full-affirmative s14cz2)
            (author :full-affirmative s14hs)
            (author :full-affirmative s14zu)
            (author :full-affirmative s15m)
            (author :full-affirmative s15xl)
            (author :full-affirmative s15lk)
            (author :full-affirmative s15cs)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15lt)
            (author :full-affirmative s15hu)
            (author :full-affirmative s16m)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s17mv)
            (author :full-affirmative s17lm)
            (author :full-affirmative s17zd)
            (author :full-affirmative s17xj)
            (author :full-affirmative s17jy)
            (author :full-affirmative s17sd)
            (author :full-affirmative s18h)
            (author :full-affirmative s18n)
            (author :full-affirmative s18l)
            (author :full-affirmative s19c)
            (author :full-affirmative s19h)
            (author :full-affirmative s19d)
            (author :full-affirmative s19atk)
            (author :full-affirmative s20y)
            (author :full-affirmative s20f)
            (author :full-affirmative s20xj)
            (author :full-affirmative s21f)
            (author :full-affirmative s21r)
            (author :full-affirmative s21ak)
            (author :full-affirmative s22l)
            (author :full-affirmative s22l2)
            (author :full-affirmative s23z)
            (author :full-affirmative s23hp)
            (author :full-affirmative s24m)
            (author :full-affirmative s24bs)
            (author :full-affirmative s24jz)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26b)
            (author :full-affirmative s27sv)
            (author :full-affirmative s28y)
            (author :full-affirmative s28j)
            (author :full-affirmative s28y2)
            (author :full-affirmative s29p)
            (author :full-affirmative s29c)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29bf))
    :coref ((s1k :same-event s2x)
            (s2x :same-event s3f)
            (s3f :same-event s3kk)
            (s3kk :same-event s4kz)
            (s4kz :same-event s8fa)
            (s8fa :same-event s12fa)
            (s12fa :same-event s13k)
            (s1v :same-entity s2v)
            (s4cd :same-entity s1v)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / 指-01
    :ARG1 (s1a / 案
        :mod (s1x / 遇袭-00
            :ARG1 (s1c / 车队
                :possessor (s1o / international-organization
                    :name (s1on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :place (s1g / local-region
                :name (s1gn / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1e / 空袭-01
        :ARG0 (s1f / armed-organization
            :name (s1fn / name :op1 "国防军")
            :mod (s1k / country
                :name (s1kn / name :op1 "以色列")))
        :ARG1 s1c
        :instrument (s1u / 无人机)
        :mod (s1q / frequency-quantity :quant 3 :unit (次))
        :mod (s1cx / 连续)
        :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod (晚))
        :aspect performance)
    :temporal (s1dg / 当时
        :op1 (s1p / 提供-01
            :ARG0 s1c
            :ARG1 (s1y / 援助-01
                :ARG0 s1c
                :ARG1 (s1lg / 粮食
                    :mod (s1rd / 人道)))
            :place (s1ct / city
                :name (s1cn / name :op1 "代尔拜莱赫"))
            :aspect activity)))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :mod (s2rd / 人道)
            :part-of (s2c / 车队
                :possessor (s2o / international-organization
                    :name (s2on / name :op1 "世界" :op2 "中央" :op3 "厨房"))))
        :mod (s2qa / 全员)
        :aspect performance)
    :ARG2 (s2e / 袭击-01
        :ARG1 s2c
        :mod (s2z / 这)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / and
    :temporal (s3h / 后
        :op1 (s3fs / 发生-01
            :ARG0 (s3ev / 事件)
            :aspect performance))
    :op1 (s3a / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3b / 暂停-01
            :ARG0 s3o
            :ARG1 (s3ac / 行动-01
                :ARG0 s3o
                :mod (s3ai / 援助-01
                    :mod (s3hu / 人道))
                :place (s3gz / local-region
                    :name (s3gzn / name :op1 "加沙" :op2 "地带"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s3c / 指出-01
        :ARG0 s3o
        :ARG1 (s3k / 饶恕-01
            :polarity -
            :ARG1 (s3xw / 行为
                :mod (s3and / and
                    :op1 (s3q1 / 作为-01
                        :ARG1 (s3f / 粮食)
                        :ARG2 (s3w / 武器
                            :mod (s3wr / 战争)))
                    :op2 (s3q2 / 袭击-01
                        :ARG1 (s3hz / 援助者
                            :mod (s3hu2 / 人道)))))
            :aspect state)
        :aspect performance)
    :op3 (s3d / 表示-01
        :ARG0 (s3l / 领袖
            :mod (s3wg / 世界)
            :mod (s3gg / 各国))
        :ARG1 (s3sh / 震惊-01
            :ARG1 s3l
            :aspect state)
        :aspect performance)
    :op4 (s3g / 谴责-01
        :ARG0 s3l
        :ARG1 (s3kj / 空袭-01
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4cr / 承认-01
            :ARG0 (s4y / country
                :name (s4yn / name :op1 "以色列"))
            :ARG1 (s4zr / 责任)
            :temporal (s4lj / 立刻)
            :aspect performance)
        :op2 (s4dd / 道歉-01
            :ARG0 s4y
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 (s4p / 方
            :mod s4y)
        :ARG1 (s4id / identity-91
            :ARG1 (s4ch / 空袭-01
                :mod (s4th / 这次)
                :aspect performance)
            :ARG2 (s4yi / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4ge / 导致-01
                    :ARG0 (s4wy / 以为-01
                        :ARG0 s4p
                        :ARG1 (s4hh / 混入-01
                            :ARG0 (s4hm / 成员
                                :mod (s4hs / armed-organization
                                    :name (s4hsn / name :op1 "哈马斯"))
                                :mod (s4wa / 武装-01
                                    :aspect state))
                            :ARG1 (s4cj / 车队)
                            :aspect performance)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5r / consecutive
    :op1 (s5a / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5en / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5dt / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5and / and
        :op1 (s5b / 反击-01
            :ARG0 (s5i / country
                :name (s5in / name :op1 "以色列"))
            :ARG1 s5e
            :aspect performance)
        :op2 (s5w / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5x / 爆发-01
        :ARG1 (s5wa / war
            :name (s5wn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 面临-01
    :ARG0 (s6g / local-region
        :name (s6gn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6hu / 饥荒
        :mod (s6dg / 大)
        :mod (s6ren / 人为))
    :temporal (s6h / 后
        :op1 (s6t / 此))
    :cause (s6yg / 缘故
        :ARG2-of (s6inc / include-91
            :ARG1 (s6bl / 封锁-01
                :ARG0 (s6i / country
                    :name (s6in / name :op1 "以色列"))
                :ARG1 s6g
                :aspect performance)))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7r / 人员
        :quant 173
        :unit (名)
        :possessor (s7o / international-organization
            :name (s7on / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (简称-01
                :ARG2 (s7u / unrwa))
            :ARG0-of (s7pv / 提供-01
                :ARG1 (s7aid / 援助-01
                    :mod (s7hm / 人道主义))
                :ARG2 (s7pp / 平民
                    :mod (s7gz / local-region
                        :name (s7gzn / name :op1 "加沙")))
                :aspect state))
        :ARG0-of (s7w / 工作-01
            :aspect state))
    :place (s7x / 行动-01
        :aspect performance)
    :mod (s7y / 已)
    :temporal (s7t / 至
        :op1 (s7dd / date-entity :year 2024 :month 4 :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / and
    :temporal (s8tq / temporal-quantity
        :quant 3
        :unit (天)
        :mod (s8qf / 前
            :op1 (s8ev / 事发-01
                :aspect performance)))
    :op1 (s8a / 通过-01
        :ARG0 (s8j / 法官
            :manner (s8yz / 一致)
            :ARG3-of (s8ro / have-org-role-92
                :ARG2 (s8un / international-organization
                    :name (s8un2 / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8cy / 参与-01
                :ARG1 (s8cs / 审理-01
                    :ARG1 (s8ca / case
                        :ARG0 (s8nf / country
                            :name (s8nfn / name :op1 "南非"))
                        :ARG1 (s8ik / country
                            :name (s8ikn / name :op1 "以色列")))
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8rj / 裁决-01
            :mod (s8lt / 临时)
            :aspect performance)
        :aspect performance)
    :op2 (s8yq / 要求-01
        :ARG0 s8j
        :ARG1 (s8bz / 保证-01
            :ARG0 s8ik
            :ARG1 (s8and / and
                :op1 (s8jr / 进入-01
                    :ARG0 (s8wz / 物资
                        :mod (s8jy / 救援-01
                            :aspect performance))
                    :ARG1 (s8gz / local-region
                        :name (s8gzn / name :op1 "加沙"))
                    :aspect performance)
                :op2 (s8bs / 保证-01
                    :ARG0 s8ik
                    :ARG1 (s8sh2 / 供应-01
                        :ARG1 (s8ws / 水电)
                        :ARG2 (s8gz2 / local-region
                            :name (s8gzn2 / name :op1 "加沙" :op2 "地带"))
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :aspect performance)
    :op3 (s8zk / 展开-01
        :ARG0 s8ik
        :ARG1 (s8jy2 / 救援-01
            :mod (s8rt / 人道主义)
            :aspect performance)
        :aspect performance)
    :op4 (s8fx / 犯下-01
        :ARG0 s8ik
        :ARG1 (s8zz / 罪
            :mod (s8mx / 灭绝-01
                :ARG1 (s8zj / 种族)
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9j / 裁决-01
        :mod (s9l / 临时)
        :aspect performance)
    :ARG1 (s9ct / contrast-91
        :ARG1 (s9id / identity-91
            :polarity -
            :ARG1 (s9g / local-region
                :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9cr / 危机
                :topic (s9fm / 面临-01
                    :ARG0 s9g
                    :ARG1 (s9dh / 饥荒
                        :mod (s9dg / 大))
                    :aspect activity))
            :aspect state)
        :ARG2 (s9fa / 发生-01
            :ARG1 (s9hg / 饥荒
                :mod (s9dg2 / 大))
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10o / 观察员
        :ARG3-of (s10ro / have-org-role-92
            :ARG2 (s10un / international-organization
                :name (s10un2 / name :op1 "联合国"))))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10p / 人
            :quant 31
            :ARG2-of (s10in / include-91
                :ARG1 (s10c / 人
                    :quant 27
                    :ARG1-of (s10id / identity-91
                        :ARG2 (s10ch / 儿童)))))
        :place (s10g / local-region
            :name (s10gn / name :op1 "加沙"))
        :cause (s10or / or
            :op1 (s10nb / 营养不良-01
                :aspect state)
            :op2 (s10tw / 脱水
                :aspect state))
        :mod (s10yi / 已经)
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11i / identity-91
    :ARG1 (s11o / international-organization
        :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11g / 组织
        :mod (s11hm / 人道主义)
        :ARG1-of (s11cb / 创办-01
            :ARG0 (s11p / person
                :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                :mod (s11ch / 厨师))
            :aspect performance)
        :ARG0-of (s11zy / 致力于-01
            :ARG1 (s11pf / 提供-01
                :ARG0 s11g
                :ARG1 (s11fa / 援助-01
                    :mod (s11sw / 食品))
                :ARG2 (s11vt / 灾民
                    :ARG1-of (s11ys / 影响-01
                        :ARG0 (s11dr / or
                            :op1 (s11zh / 灾害
                                :mod (s11zr / 自然))
                            :op2 (s11wc / 冲突
                                :mod (s11wq / 武装)))
                        :aspect state))
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12k / 开火-01
        :ARG0 (s12f / armed-organization
            :name (s12fn / name :op1 "国防军")
            :mod (s12ik / country
                :name (s12ikn / name :op1 "以色列")))
        :ARG1 (s12c / 汽车
            :possessor (s12o / international-organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / temporal-quantity
            :quant (两)
            :unit (天)
            :mod (s12q / 前
                :op1 (s12e / 事发-01
                    :aspect performance)))
        :ARG0-of? 
        :aspect performance)
    :op2 (s12v / 投诉-01
        :ARG0 s12o
        :ARG2 s12ik
        :temporal (s12l / 立刻)
        :aspect performance)
    :op3 (s12y / 要求-01
        :ARG0 s12o
        :ARG1 (s12b / 保障-01
            :ARG1 (s12sa / 安全
                :possessor (s12w / 人员
                    :mod (s12hd / 人道)
                    :ARG0-of (s12gz / 工作-01
                        :aspect state)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13r / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13y / 约
            :op1 100)
        :unit (公吨)
        :ARG1-of (s13ut / 用于-01
            :ARG2 (s13rs / 救援-01
                :mod (s13hm / 人道主义)
                :aspect performance)))
    :source (s13sh / 货船
        :place (s13pt / 港口
            :mod (s13n / 北部)
            :part-of (s13g / local-region
                :name (s13gn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13tq / temporal-quantity
        :quant (一)
        :unit (小时)
        :mod (s13pq / 前
            :op1 (s13fa / 发生-01
                :ARG0 (s13kx / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / 前往-01
    :ARG0 (s14tr / 货车
        :quant (一)
        :unit (辆)
        :possessor (s14o / international-organization
            :name (s14on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG0-of (s14yh / 运送-01
            :ARG1 (s14wz / 物资
                :mod (s14jy / 救援-01
                    :aspect performance))
            :aspect performance)
        :ARG1-of (s14hu / 护送-01
            :ARG0 (s14cx / 车队
                :ARG0-of (s14zc / 组成-01
                    :ARG1 (s14c3 / 汽车
                        :quant 3
                        :unit (辆))
                    :aspect state))
            :aspect performance))
    :ARG1 (s14wh / 仓库
        :ARG1-of (s14pl / have-place-91
            :ARG2 (s14ct / city
                :name (s14cn / name :op1 "代尔拜莱赫"))
            :aspect state)
        :mod (s14yy / 用于-01
            :ARG2 (s14cf / 存放-01
                :ARG1 (s14gl / 粮食
                    :mod (s14jy2 / 救援-01
                        :aspect performance))
                :aspect performance)))
    :temporal (s14e / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15h / 命中-01
        :ARG0 (s15mil / 军队
            :mod (s15ik / country
                :name (s15ikn / name :op1 "以色列")))
        :ARG1 (s15c1 / 汽车
            :ord (ordinal-entity :value 1 :unit (辆)))
        :instrument (s15ms / 导弹
            :mod (s15dr / 无人机)
            :mod (s15xx / 小型)
            :mod (s15gd / 制导-01
                :manner (s15jq / 精确)))
        :temporal (s15hou / 后
            :op1 (s15af / and
                :op1 (s15cs / 卸下-01
                    :ARG0 (s15cc / 车队)
                    :ARG1 (s15gr / 粮食)
                    :aspect performance)
                :op2 (s15lv / 离开-01
                    :ARG0 s15cc
                    :ARG1 (s15wh / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15cn / consecutive
        :op1 (s15mv / 移动-01
            :ARG1 (s15p / 人员
                :ARG0-of (s15sv / 存活-01
                    :aspect state))
            :goal (s15c2 / 车
                :ord (ordinal-entity :value 2 :unit (辆)))
            :aspect performance)
        :op2 (s15rr / 逃跑-01
            :ARG0 s15p
            :aspect performance)
        :op3 (s15hl / 呼救-01
            :ARG0 s15p
            :ARG1 (s15sup / 上级)
            :instrument (s15wr / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16h / 命中-01
        :ARG1 (s16car2 / 车
            :ord (ordinal-entity :value 2 :unit (辆)))
        :instrument (s16ms / 导弹)
        :temporal (s16hou / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16car2
                :duration (temporal-quantity
                    :quant (数十)
                    :unit (秒钟))
                :aspect performance))
        :mod (s16ad / 也)
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16car2
        :ARG1 (s16wz / 位置
            :ARG1-of (s16d / 击毁-01
                :ARG1 (s16car1 / 汽车
                    :ord (ordinal-entity :value 1 :unit (辆)))
                :aspect performance))
        :ARG2 (distance-quantity
            :quant (约 :op1 900)
            :unit (米)
            :mod (s16jz / 仅有))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17m / 移动-01
        :ARG1 (s17s / 幸存者)
        :goal (s17c3 / 汽车
            :ord (ordinal-entity :value 3 :unit (辆)))
        :op1 (s17n / 逃命-01
            :ARG0 s17s
            :aspect endeavor)
        :aspect performance)
    :ARG2 (s17and / and
        :op1 (s17x / 遭到-01
            :ARG0 s17s
            :ARG1 (s17a / 袭击-01
                :ARG0 (s17dr / 无人机)
                :ord (ordinal-entity :value 3 :unit (次))
                :aspect performance)
            :temporal (s17hou / 后
                :op1 (s17y / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17car2 / 车
                        :ord (ordinal-entity :value 2 :unit (辆)))
                    :ARG2 (s17pl / 地点
                        :ARG1-of (s17pl2 / 袭击-01
                            :aspect performance))
                    :distance (distance-quantity
                        :quant (约 :op1 1.6)
                        :unit (公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17d / 身亡-01
            :ARG0 (s17w / 工作者
                :quant 7
                :mod (s17rd / 人道)
                :part-of (s17cz / 车队))
            :mod (s17qa / 全员)
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18e / 逃离-01
                :aspect performance)
            :mod (s18z / 整个))
        :ARG1 (s18dq / distance-quantity
            :quant 2.43
            :unit (公里))
        :aspect state)
    :op2 (s18m / 命中-01
        :ARG1 (s18c / 车
            :mod (s18ev / 每)
            :quant (一)
            :unit (辆))
        :mod (s18j / 几乎)
        :manner (s18ac / 精确)
        :temporal (s18p / 过程)
        :aspect performance)
    :op3 (s18n / 命中-01
        :ARG1 (s18c2 / 车
            :ord (ordinal-entity :value 2 :unit (辆)))
        :mod (s18r / 更)
        :manner (s18dd / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19ch / 称-02
            :ARG0 (s19mil / 军队
                :mod (s19ik / country
                    :name (s19ikn / name :op1 "以色列")))
            :ARG1 (s19fa / 发现-01
                :ARG0 s19mil
                :ARG1 (s19hz / 混入-01
                    :ARG0 (s19wr / 人
                        :quant (一)
                        :unit (名)
                        :mod (s19ar / 武装-01
                            :aspect state)
                        :ARG0-of (s19cz / 持有-01
                            :ARG1 (s19qx / 枪械)))
                    :ARG1 (s19tr / 货车
                        :mod (s19g / 该))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s19dw / 停留-01
            :ARG0 s19wr
            :ARG1 (s19ws / 仓库)
            :aspect performance)
        :op3 (s19ld / 离开-01
            :ARG0 (s19cc / 车队
                :possessor (s19ow / international-organization
                    :name (s19own / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19ws
            :manner (s19ac / 按照)
            :aspect performance))
    :ARG2 (s19xx / 下达-01
        :ARG0 s19mil
        :ARG1 (s19oa / 命令
            :mod (s19atk / 攻击-01
                :aspect performance))
        :ARG2 (s19op / 人
            :mod (s19dr / 无人机)
            :mod (s19op2 / 操作))
        :aspect performance)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20s / 指出-01
    :ARG0 (s20o / international-organization
        :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20p / 印有-01
            :ARG0 (s20sg / 标志
                :possessor s20o)
            :ARG1 (s20and / and
                :op1 (s20top / 车顶
                    :part-of (s20cv / 汽车
                        :mod (s20cvh / 车队)))
                :op2 (s20side / 侧面
                    :part-of s20cv))
            :manner (s20cl / 清楚)
            :aspect state)
        :ARG2 (s20f / 发动-01
            :ARG0 (s20mil / 军队
                :mod (s20ik / country
                    :name (s20ikn / name :op1 "以色列")))
            :ARG1 (s20ak / 袭击-01
                :ARG1 (s20cc / 车队)
                :place (s20zn / 地带
                    :mod (s20qu / 去)
                    :mod (s20cf / 冲突)
                    :ARG1-of (identity-91
                        :ARG2 (s20dz / deconflicted-zone))
                    :ARG1-of (s20kz / 控制-01
                        :ARG0 s20mil))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21r / and
    :op1 (s21a / 分析-01
        :ARG0 (s21o / organization
            :name (s21on / name :op1 "啤令猫")
            :mod (s21ib / 调查-01
                :aspect activity))
        :ARG1 (s21v / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21x / 具有-01
            :ARG0 (s21k / 空袭-01
                :mod (s21zh / 这次)
                :aspect performance)
            :ARG1 (s21t / 特征
                :mod (s21k2 / 空袭-01
                    :ARG0 (s21ik / country
                        :name (s21ikn / name :op1 "以色列"))
                    :mod (s21jz / 精准)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s21c1 / identity-91
        :ARG1 (s21gp1 / 坐标
            :mod (s21gl / 全球定位)
            :possessor (s21ord1 / 空袭-01
                :ord (ordinal-entity :value 1 :unit (次))
                :aspect performance))
        :ARG2 (s21l1 / location
            :direction (北)
            :quant 31.4118
            :unit (度)
            :mod (s21l1e / location
                :direction (东)
                :quant 34.3231
                :unit (度)))
        :aspect state)
    :op4 (s21c2 / identity-91
        :ARG1 (s21gp2 / 坐标
            :mod (s21gl2 / 全球定位)
            :possessor (s21ord2 / 空袭-01
                :ord (ordinal-entity :value 2 :unit (次))
                :aspect performance))
        :ARG2 (s21l2 / location
            :direction (北)
            :quant 31.4168
            :unit (度)
            :mod (s21l2e / location
                :direction (东)
                :quant 34.3290
                :unit (度)))
        :aspect state)
    :op5 (s21c3 / identity-91
        :ARG1 (s21gp3 / 坐标
            :mod (s21gl3 / 全球定位)
            :possessor (s21ord3 / 空袭-01
                :ord (ordinal-entity :value 3 :unit (次))
                :aspect performance))
        :ARG2 (s21l3 / location
            :direction (北)
            :quant 31.4005
            :unit (度)
            :mod (s21l3e / location
                :direction (东)
                :quant 34.3115
                :unit (度)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22r / and
    :op1 (s22a / 离-02
        :ARG0 (s22p2 / 位置
            :mod (s22k2 / 空袭-01
                :ord (ordinal-entity :value 2 :unit (次))
                :aspect performance))
        :ARG1 (s22p1 / 位置
            :mod (s22k1 / 空袭-01
                :ord (ordinal-entity :value 1 :unit (次))
                :aspect performance))
        :ARG2 (distance-quantity
            :quant 800
            :unit (米))
        :aspect state)
    :op2 (s22b / 离-02
        :ARG0 (s22p3 / 位置
            :mod (s22k3 / 空袭-01
                :ord (ordinal-entity :value 3 :unit (次))
                :aspect performance))
        :ARG1 s22p2
        :ARG2 (distance-quantity
            :quant 1.6
            :unit (公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23r / and
    :op1 (s23g / 获-01
        :ARG0 (s23dd / 道路
            :mod (s23ch / 遇袭-00
                :quant (两)
                :aspect performance))
        :ARG1 (s23p / 指定-01
            :ARG0 (s23ik / country
                :name (s23ikn / name :op1 "以色列"))
            :ARG1 s23dd
            :ARG2 (s23ac / 道路
                :mod (s23h / 人道主义)
                :mod (s23av / 可用))
            :aspect performance)
        :source (s23o / international-organization
            :name (s23on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (identity-91
                :ARG2 (s23oc / ocha)))
        :aspect performance)
    :op2 (s23l / have-place-91
        :ARG1 (s23th / 地点
            :mod (s23ch2 / 遇袭-00
                :ord (ordinal-entity :value 3 :unit (次))
                :aspect performance))
        :ARG2 (s23pp / 旁边
            :part-of (s23gl / 公路
                :mod (s23zt / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24tr / and
        :op1 (s24ym / 移送-01
            :ARG0 (s24org / organization
                :name (s24on / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
            :ARG1 (s24w / 工作者
                :quant 7
                :mod (s24rd / 人道)
                :possessor (s24wck / international-organization
                    :name (s24wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                :ARG0-of (s24cw / 穿-01
                    :ARG1 (s24eq / 装备
                        :mod (s24bh / 保护))
                    :aspect state))
            :ARG2 (s24h / 医院
                :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
                :place (s24c / city
                    :name (s24cn / name :op1 "代尔拜莱赫" :op2 "市")))
            :purpose (s24ju / 抢救-01
                :ARG1 s24w
                :aspect performance)
            :aspect performance))
    :ARG2 (s24dd / 不治身亡-01
        :ARG0 s24w
        :mod (s24zz / 最终)
        :mod (s24qa / 全员)
        :aspect performance)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25t / 遗体)
    :ARG2 (s25h / 医院
        :mod (s25n / 南部)
        :part-of (s25g / local-region
            :name (s25gn / name :op1 "加沙")))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26a / 运回-01
        :ARG1 (s26w / 遗体
            :quant 6
            :mod (s26fo / 外籍)
            :possessor (s26p / 人员
                :ARG0-of (s26g / 工作-01
                    :aspect state)))
        :path (s26eg / country
            :name (s26en / name :op1 "埃及"))
        :ARG2 (s26o / 国家
            :mod (s26or / 原居))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26b / 葬-00
        :ARG1 (s26y / 雇员
            :mod (s26pl / 巴勒斯坦))
        :place (s26gz / local-region
            :name (s26gzn / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27r / include-91
    :ARG1 (s27a / and
        :op1 (s27p1 / 人
            :quant 1
            :mod (s27pl / 巴勒斯坦)
            :ARG1-of (s27j / 居-02
                :ARG1 (s27c1 / city
                    :name (s27c1n / name :op1 "拉法" :op2 "市"))
                :aspect state))
        :op2 (s27p2 / 人
            :quant 1
            :ARG1-of (s27lp / 来自-01
                :ARG1 (s27pol / country
                    :name (s27poln / name :op1 "波兰"))
                :aspect state))
        :op3 (s27p3 / 人
            :quant 1
            :ARG1-of (s27au / 来自-01
                :ARG1 (s27aun / country
                    :name (s27aun2 / name :op1 "澳大利亚"))
                :aspect state))
        :op4 (s27p4 / 人
            :quant 1
            :ARG0-of (s27gx / 具有-01
                :ARG1 (s27gj / 国籍
                    :mod (s27sh / 双重)
                    :mod (s27us / country
                        :name (s27usn / name :op1 "美国"))
                    :mod (s27ca / country
                        :name (s27can / name :op1 "加拿大")))
                :aspect state))
        :op5 (s27p5 / 人
            :quant 3
            :ARG1-of (s27uk / 来自-01
                :ARG1 (s27ukc / country
                    :name (s27ukn / name :op1 "英国"))
                :aspect state))
        :op6 (s27p6 / 人
            :quant (两)
            :mod (s27dg / 人道)
            :ARG0-of (s27fs / 服役-01
                :place (s27rm / armed-organization
                    :name (s27rmn / name :op1 "英国" :op2 "皇家" :op3 "海军陆战队"))
                :aspect performance)))
    :ARG2 (s27v / 人
        :ARG0-of (s27ix / 遇难-01
            :aspect performance)))

# ::snt 28
# sentence level graph:
(s28r / and
    :op1 (s28a / 要求-01
        :ARG0 (s28f1 / 家属
            :possessor (s28w1 / 工作者
                :mod (s28c1 / country
                    :name (s28c1n / name :op1 "澳大利亚"))
                :mod (s28rd1 / 人道)))
        :ARG1 (s28i1 / 调查-01
            :ARG1 (truth-value
                :polarity-of (s28in / 涉及-01
                    :ARG0 (s28ev / 事件)
                    :ARG1 (s28wr / 罪行
                        :mod (s28zh / 战争))
                    :aspect performance)))
        :aspect performance)
    :op2 (s28b / 拒绝-01
        :ARG0 (s28f2 / 家属
            :possessor (s28w2 / 工作者
                :mod (s28rd2 / 人道)
                :mod (s28ui / 美加)))
        :ARG1 (s28ac / 接受-01
            :ARG0 s28f2
            :ARG1 (s28ap / 道歉-01
                :ARG0 (s28is / country
                    :name (s28isn / name :op1 "以色列")))
            :aspect performance)
        :aspect performance)
    :op3 (s28d / 要求-01
        :ARG0 s28f2
        :ARG1 (s28ex / 展开-01
            :ARG0 s28f2
            :ARG1 (s28id / 调查-01
                :mod (s28du / 独立))
            :aspect performance)
        :aspect performance)
    :op4 (s28e / 要求-01
        :ARG0 s28f2
        :ARG1 (s28st / 停止-01
            :ARG0 (s28us / country
                :name (s28usn / name :op1 "美国"))
            :ARG1 (s28pr / 提供-01
                :ARG0 s28us
                :ARG1 (s28wp / 武器)
                :ARG2 (s28il / country
                    :name (s28iln / name :op1 "以色列")))
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29pl / 计划-01
        :ARG0 (s29o / international-organization
            :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29cy / 协调-01
            :ARG0 s29o
            :ARG1 (s29su / 供应-01
                :ARG0 s29o
                :ARG1 (s29gr / 粮食
                    :quant 340
                    :unit (公吨))
                :ARG2 (s29pe / 平民
                    :mod (s29gz / local-region
                        :name (s29gzn / name :op1 "加沙")))
                :aspect performance)
            :aspect performance)
        :aspect state)
    :ARG2 (s29ar / and
        :op1 (s29rt / 折返-01
            :ARG0 (s29fl / 船队
                :ord (ordinal-entity :value 2 :unit (队))
                :ARG0-of (s29qh / 前往-01
                    :ARG1 (s29gz2 / local-region
                        :name (s29gzn2 / name :op1 "加沙"))
                    :aspect performance)
                :ARG0-of (s29yh / 运送-01
                    :ARG1 (s29jy / 粮食
                        :mod (s29jy2 / 救援-01
                            :aspect performance))
                    :aspect performance)
                :ARG0-of (s29yz / 运载-01
                    :ARG1 (s29lo / 粮食
                        :quant (约 :op1 240)
                        :unit (公吨))
                    :aspect performance))
            :ARG1 (s29st / country
                :name (s29stn / name :op1 "塞浦路斯"))
            :temporal (s29dt / date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (s29id2 / identity-91
            :ARG1 s29lo
            :ARG2 (s29bt2 / 批
                :ord (ordinal-entity :value 2 :unit (批))))
        :op3 (s29id1 / identity-91
            :ARG1 (s29lo1 / 粮食
                :quant 100
                :unit (公吨))
            :ARG2 (s29bt1 / 批
                :ord (ordinal-entity :value 1 :unit (批)))
            :mod (s29bh1 / 本次)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1dt :contained s1e)
               (s1e :overlap s1p)
               (present-reference :overlap s1i)
               (document-creation-time :before s2d)
               (s2e :overlap s2d)
               (document-creation-time :before s3a)
               (s3a :overlap s3b)
               (s3b :overlap s3ac)
               (s3ac :overlap s3ai)
               (s3a :overlap s3c)
               (s3c :overlap s3k)
               (s3a :overlap s3d)
               (s3d :overlap s3sh)
               (s3a :overlap s3g)
               (s3g :overlap s3kj)
               (s3fs :before s3a)
               (document-creation-time :before s4cr)
               (s4cr :overlap s4dd)
               (s4cr :overlap s4j)
               (s4j :overlap s4id)
               (s4id :overlap s4ch)
               (s4ge :overlap s4wy)
               (s4wy :overlap s4hh)
               (document-creation-time :before s5a)
               (s5a :before s5b)
               (s5b :before s5w)
               (s5w :before s5x)
               (document-creation-time :before s6f)
               (s6f :overlap s6bl)
               (document-creation-time :before s7d)
               (s7d :overlap s7pv)
               (s7pv :overlap s7aid)
               (s7d :overlap s7x)
               (s7w :overlap s7d)
               (document-creation-time :before s8a)
               (s8a :overlap s8cy)
               (s8cy :overlap s8cs)
               (s8a :overlap s8yq)
               (s8yq :overlap s8bz)
               (s8bz :overlap s8jr)
               (s8bz :overlap s8bs)
               (s8bs :overlap s8sh2)
               (s8zk :overlap s8jy2)
               (s8fx :overlap s8mx)
               (s8ev :before s8a)
               (document-creation-time :before s9w)
               (s9w :overlap s9j)
               (s9fa :overlap s9fm)
               (document-creation-time :before s10r)
               (s10d :overlap s10nb)
               (s10d :overlap s10tw)
               (document-creation-time :before s11i)
               (s11cb :overlap s11zy)
               (s11zy :overlap s11pf)
               (s11pf :overlap s11fa)
               (s11pf :overlap s11ys)
               (document-creation-time :before s12e)
               (s12k :overlap s12v)
               (s12v :overlap s12y)
               (s12y :overlap s12b)
               (s12e :overlap s12k)
               (document-creation-time :before s13kx)
               (s13kx :overlap s13fa)
               (s13r :overlap s13fa)
               (s13rs :overlap s13r)
               (document-creation-time :before s14m)
               (s14m :overlap s14yy)
               (s14cf :overlap s14yy)
               (s14e :before s14m)
               (document-creation-time :before s15h)
               (s15h :before s15cn)
               (s15cs :before s15h)
               (s15lv :before s15h)
               (s15mv :before s15rr)
               (s15rr :before s15hl)
               (document-creation-time :before s16h)
               (s16h :after s16x)
               (s16x :overlap s16l)
               (s16d :before s16l)
               (document-creation-time :before s17b)
               (s17m :overlap s17n)
               (s17x :after s17m)
               (s17d :overlap s17x)
               (s17y :before s17x)
               (document-creation-time :before s18l)
               (s18l :overlap s18m)
               (s18m :overlap s18n)
               (s18e :before s18l)
               (document-creation-time :before s19b)
               (s19fa :overlap s19ch)
               (s19hz :overlap s19fa)
               (s19dw :overlap s19ld)
               (s19ld :before s19xx)
               (s19xx :after s19ld)
               (s19atk :overlap s19xx)
               (document-creation-time :before s20s)
               (s20p :overlap s20f)
               (s20f :overlap s20ak)
               (s20s :overlap s20p)
               (document-creation-time :before s21a)
               (s21a :overlap s21b)
               (s21b :overlap s21x)
               (s21x :overlap s21k)
               (document-creation-time :before s22a)
               (s22a :overlap s22b)
               (document-creation-time :before s23g)
               (s23g :overlap s23p)
               (s23l :overlap s23g)
               (document-creation-time :before s24ym)
               (s24ym :before s24dd)
               (s24ju :overlap s24ym)
               (document-creation-time :before s25y)
               (document-creation-time :before s26a)
               (s26a :before s26b)
               (document-creation-time :before s27r)
               (s27r :overlap s27fs)
               (document-creation-time :before s28a)
               (s28a :overlap s28d)
               (s28d :overlap s28e)
               (s28b :overlap s28a)
               (document-creation-time :before s29pl)
               (s29pl :overlap s29cy)
               (s29cy :overlap s29su)
               (s29rt :before s29pl)
               (s29rt :overlap s29qh)
               (s29qh :overlap s29yh)
               (s29yh :overlap s29yz))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1x)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s1y)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s3a)
            (author :full-affirmative s3b)
            (author :full-affirmative s3ac)
            (author :full-affirmative s3ai)
            (author :full-affirmative s3c)
            (author :full-negative s3k)
            (author :full-affirmative s3q1)
            (author :full-affirmative s3q2)
            (author :full-affirmative s3d)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3g)
            (author :full-affirmative s3kj)
            (author :full-affirmative s3fs)
            (author :full-affirmative s4b)
            (author :full-affirmative s4cr)
            (author :full-affirmative s4dd)
            (author :full-affirmative s4j)
            (author :full-affirmative s4id)
            (author :full-affirmative s4ch)
            (author :full-affirmative s4ge)
            (author :full-affirmative s4wy)
            (author :full-affirmative s4hh)
            (author :full-affirmative s5a)
            (author :full-affirmative s5b)
            (author :full-affirmative s5w)
            (author :full-affirmative s5x)
            (author :full-affirmative s6f)
            (author :full-affirmative s6bl)
            (author :full-affirmative s7d)
            (author :full-affirmative s7pv)
            (author :full-affirmative s7aid)
            (author :full-affirmative s7w)
            (author :full-affirmative s7x)
            (author :full-affirmative s8a)
            (author :full-affirmative s8cy)
            (author :full-affirmative s8cs)
            (author :full-affirmative s8rj)
            (author :full-affirmative s8fx)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8jr)
            (author :full-affirmative s8jy)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8jy2)
            (author :full-affirmative s8ev)
            (author :full-affirmative s9w)
            (author :full-affirmative s9j)
            (author :full-negative s9id)
            (author :full-affirmative s9fa)
            (author :full-affirmative s9fm)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s10nb)
            (author :full-affirmative s10tw)
            (author :full-affirmative s11i)
            (author :full-affirmative s11cb)
            (author :full-affirmative s11zy)
            (author :full-affirmative s11pf)
            (author :full-affirmative s11fa)
            (author :full-affirmative s11ys)
            (author :full-affirmative s12k)
            (author :full-affirmative s12v)
            (author :full-affirmative s12y)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s13r)
            (author :full-affirmative s13fa)
            (author :full-affirmative s13kx)
            (author :full-affirmative s13rs)
            (author :full-affirmative s14m)
            (author :full-affirmative s14yh)
            (author :full-affirmative s14cf)
            (author :full-affirmative s14yy)
            (author :full-affirmative s15h)
            (author :full-affirmative s15cs)
            (author :full-affirmative s15lv)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15rr)
            (author :full-affirmative s15hl)
            (author :full-affirmative s16h)
            (author :full-affirmative s16x)
            (author :full-affirmative s16d)
            (author :full-affirmative s16l)
            (author :full-affirmative s17m)
            (author :full-affirmative s17n)
            (author :full-affirmative s17x)
            (author :full-affirmative s17a)
            (author :full-affirmative s17y)
            (author :full-affirmative s17d)
            (author :full-affirmative s18l)
            (author :full-affirmative s18m)
            (author :full-affirmative s18n)
            (author :full-affirmative s18e)
            (author :full-affirmative s19b)
            (author :full-affirmative s19fa)
            (author :full-affirmative s19hz)
            (author :full-affirmative s19dw)
            (author :full-affirmative s19ld)
            (author :full-affirmative s19xx)
            (author :full-affirmative s19atk)
            (author :full-affirmative s20s)
            (author :full-affirmative s20p)
            (author :full-affirmative s20f)
            (author :full-affirmative s20ak)
            (author :full-affirmative s21a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21x)
            (author :full-affirmative s21k)
            (author :full-affirmative s22a)
            (author :full-affirmative s22b)
            (author :full-affirmative s23g)
            (author :full-affirmative s23p)
            (author :full-affirmative s24ym)
            (author :full-affirmative s24dd)
            (author :full-affirmative s24ju)
            (author :full-affirmative s25y)
            (author :full-affirmative s26a)
            (author :full-affirmative s26b)
            (author :full-affirmative s27fs)
            (author :full-affirmative s28a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28d)
            (author :full-affirmative s28e)
            (author :full-affirmative s29pl)
            (author :full-affirmative s29cy)
            (author :full-affirmative s29su)
            (author :full-affirmative s29rt)
            (author :full-affirmative s29qh)
            (author :full-affirmative s29yh)
            (author :full-affirmative s29yz))
    :coref ((s1e :same-event s2e)
            (s2e :same-event s3ev)
            (s3ev :same-event s8ev)
            (s8ev :same-event s12e)
            (s12e :same-event s13kx)
            (s13kx :same-event s21k)
            (s1o :same-entity s14o)))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房" ... (34 more)
  you have, the gold does not: 案 :mod 遇袭-00; 遇袭-00 :undergoer 车队; 车队 :possessor international-organization; armed-organization :mod country; 空袭-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :quant 3; frequency-quantity :unit 次; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚 ... (6 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 车队 :part 工作者; 身亡-01 :mod 全员; 全员; 袭击-01 :ARG1 车队; 袭击-01 :mod 这; 这; 袭击-01 :unit 场; 场
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :place local-region; 行动-01 :possessor international-organization; 指出-01 :ARG1 饶恕-01; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 作为-02 :aspect state; 袭击-01 :aspect performance ... (14 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 行动-01 :ARG0 international-organization; 援助-01 :ARG0 international-organization; 援助-01 :mod 人道; 援助-01 :place local-region; 援助-01 :aspect performance; 行动-01 :aspect performance; 宣布-01 :temporal 后; 指出-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 行为; and :ARG1 行为; and :op1 作为-01; 作为-01 ... (15 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 空袭-01 :mod 这次; 这次; 导致-01 :ARG0 以为-01; 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92 ... (7 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 空袭-01 :mod 这; 这; 空袭-01 :unit 次; 次; 导致-01 :ARG0 误以为-00; 误以为-00; 误以为-00 :ARG0 country; 误以为-00 :ARG1 混入-01; 成员 :mod 武装; 武装; 成员 :mod armed-organization ... (6 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 宣战-01 :ARG1 and
  you have, the gold does not: 反击-01 :ARG0 country; 反击-01 :ARG1 event; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state
  you have, the gold does not: 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :aspect state; 援助-01 :mod 人道主义; 人道主义; 平民 :place local-region; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 工作-01 :aspect activity; international-organization :part 人员; 援助-01 :mod 人道; 人道; 援助-01 :aspect performance; 平民 :mod local-region; 身亡-01 :place 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; name :op1 "南非"; 诉-00 :ARG1 country; country; country :name name; 诉-00 :ARG2 犯下-01; 犯下-01; 犯下-01 :ARG0 country ... (45 more)
  you have, the gold does not: 裁决-01 :mod 临时; 临时; 通过-01 :temporal 事发-01; 事发-01 :aspect performance; and :op2 要求-01; 要求-01; 要求-01 :ARG0 法官; 要求-01 :ARG2 country; 要求-01 :ARG1 and; 保证-01 :ARG0 country; 进入-01 :manner 阻碍-01; 保证-01 :aspect performance; 保证-01 :ARG0 country; 供应-01 :mod 基本 ... (7 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时 ... (2 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; contrast-91 :ARG2 发生-01 ... (5 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: or :op2 脱水-01; 脱水-01; identity-91 :aspect state; 死亡-01 :place local-region
  you have, the gold does not: 人 :place local-region; 营养不良-01 :aspect performance; or :op2 脱水-00; 脱水-00; 脱水-00 :aspect performance; 死亡-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; and :op1 厨师; 厨师; and :op2 老板; 老板; 老板 :possessor 餐馆; 餐馆; and :mod 著名; 著名; 组织 :mod 人道主义 ... (23 more)
  you have, the gold does not: 组织 :mod 人道; 人道; 创办-01 :ARG1 组织; 致力于-01 :ARG0 组织; 提供-01 :ARG0 组织; 援助-01 :mod 食品; and :op1 灾民; 影响-01 :ARG1 灾民; 影响-01 :ARG0 灾害; 影响-01 :aspect performance; and :op2 难民; 提供-01 :aspect habitual; 致力于-01 :aspect habitual
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; 开火-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前 :op1 事发-01; 事发-01 :aspect performance; temporal-quantity :unit 天; 天; temporal-quantity :quant 两; 两; and :op2 and; and ... (8 more)
  you have, the gold does not: armed-organization :part 狙击手; armed-organization :mod country; 汽车 :possessor international-organization; 开火-01 :temporal 事发-01; 事发-01 :mod 前; and :op2 投诉-01; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-01; 要求-01 :ARG1 保障-01; 安全 :possessor 人员; 人员 :mod 人道; 工作-01 :aspect activity; 保障-01 :aspect performance
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :mod 主义; 主义; 主义 :topic 人道; 用于-01 :aspect state; 货船 :place 港口; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 卸下-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; temporal-quantity :quant 一; temporal-quantity :unit 小时 ... (1 more)
  you have, the gold does not: 救援-01 :mod 人道; 港口 :part 货船; 港口 :mod 北部; 港口 :mod local-region; local-region; local-region :name name; 卸下-01 :temporal 前; 前 :mod 一
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 用以-01 :ARG0 仓库; 用以-01 ... (12 more)
  you have, the gold does not: 货车 :possessor international-organization; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 运送-01 :aspect performance; have-place-91 :ARG1 仓库; have-place-91; have-place-91 :ARG2 city; name; 存放-01 :ARG2 仓库; 存放-01 :aspect performance; 前往-01 :temporal 尔后 ... (6 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; 卸下-01 :aspect performance; 离开-01 :aspect performance; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 无人机; 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 军队 :possessor 导弹; country :possessor 军队; 汽车 :ord ordinal-entity ... (16 more)
  you have, the gold does not: and :op1 命中-01; 命中-01 :ARG0 军队; 军队 :mod country; 汽车 :ord None; None; None :value 1; None :unit 辆; None :value 2; None :unit 辆; 命中-01 :instrument 导弹; 导弹 :mod 精确; 导弹 :mod 制导-01; 制导-01; 命中-01 :temporal 后 ... (10 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; 离-02 :ARG0 车; 离-02 :ARG1 位置; 击毁-01 :place 位置; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; ordinal-entity :value 1
  you have, the gold does not: 车 :ord None; None; None :value 2; None :unit 辆; None :value 1; None :unit 辆; 行驶-01 :ARG0 车; 行驶-01 :aspect performance; 命中-01 :mod 也; 也; 离-02 :ARG0 位置; 击毁-01 :ARG1 位置; 汽车 :ord None; 离-02 :ARG1 汽车 ... (2 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive ... (23 more)
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 汽车; 汽车 :ord None; None; None :value 3; None :unit 辆; None :value 3; None :unit 次; None :value 2; None :unit 辆 ... (16 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; 过程; 车 :ord ordinal-entity ... (5 more)
  you have, the gold does not: 车 :mod 每; 每; 车 :quant 一; 一; 车 :unit 辆; 命中-01 :mod 几乎; 车 :ord None; None; None :value 2; None :unit 辆; 辆; 命中-01 :mod 更; 更; 命中-01 :mod 直接
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; country :possessor 军队; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and; and :op1 混-03; 混-03 ... (83 more)
  you have, the gold does not: but-91 :ARG1 发现-01; 发现-01 :ARG0 军队; 军队 :mod country; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG0 人员; 人员 :quant 一; 一; 持有-01 :ARG1 人员; 混-01 :ARG1 货车; 混-01 :aspect performance; but-91 :ARG2 下达-01
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 团体 :possessor 标志; 印有-01 :ARG1 and; and; and :op1 车顶; and :op2 侧面; 侧面; 汽车 :possessor and; 汽车; 车队 :part 汽车; 印有-01 :manner 清楚; 清楚; country :possessor 军队; 车队; 袭击-01 :aspect performance ... (11 more)
  you have, the gold does not: 团体 :ARG1 标志; 印有-01 :ARG1 车顶; 军队 :mod country; 发动-01 :location 去-冲突-地带; 去-冲突-地带; 去-冲突-地带 :mod deconflicted; deconflicted
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; organization; organization :name name; name; name :op1 "啤令猫"; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and ... (68 more)
  you have, the gold does not: empty
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米" ... (12 more)
  you have, the gold does not: and :op1 离-02; 离-02; 离-02 :ARG0 位置; 位置 :mod 第二次; 第二次; 发生-01 :ARG1 位置; 发生-01; 发生-01 :ARG1 空袭-01; 空袭-01 :ord None; None; None :value 2; None :unit 次; 次; None :value 1 ... (21 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路 ... (27 more)
  you have, the gold does not: and :op1 指定-01; 道路 :mod 头; 头; 道路 :mod 两次; 两次; 遇袭-00 :ARG1 道路; 道路 :mod 人道; 人道; 道路 :mod 援助; 援助; 道路 :mod 可用; 可用; 遇袭-00 :ARG1 地点; 遇袭-00 :ord None ... (11 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG0 organization; organization; organization :name name; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :quant 7 ... (12 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 移送-01 :ARG0 international-organization; 移送-01 :ARG1 人员; 人员; 人员 :quant 7; 人员 :unit 名; 人员 :mod 穿着-00; international-organization :part 人员; international-organization; international-organization :name name; 工作-01 :ARG0 人员; 工作-01; 工作-01 :mod 人道; 工作-01 :aspect activity ... (10 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: 运-01; 运-01 :ARG1 遗体; 运-01 :ARG2 医院; 医院 :mod local-region; 医院 :mod 南部; 运-01 :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员; 雇员 :mod country; country; country :name name; name :op1 "巴勒斯坦"; name
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 工作-01 :aspect activity; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 人员; 人员; 人员 :mod 巴勒斯坦; 巴勒斯坦; 雇佣-00 :ARG0 人员; 雇佣-00
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部; 南部 :part local-region; local-region; local-region :name name; name :op1 "加沙" ... (55 more)
  you have, the gold does not: and :op1 人; 人; 人 :quant 1; 人 :unit 人; 人; 居住-01 :ARG0 人; 居住-01; 居住-01 :location city; 居住-01 :aspect state; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 巴勒斯坦人; 巴勒斯坦人; and :op2 人 ... (43 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod nationality; nationality; nationality :name name; name :op1 "澳大利亚"; 涉及-01 :aspect state; 调查-01 :aspect performance; and :op2 and; and; and :op1 拒绝-01; 工作者 :possessor 家属 ... (50 more)
  you have, the gold does not: 人道工作者 :part 家属; 人道工作者; 人道工作者 :mod 澳大利亚; 澳大利亚; 人道工作者 :mod 籍; 籍; 涉及-01 :aspect performance; and :op2 拒绝-01; 人道工作者 :part 家属; 人道工作者; 人道工作者 :mod 美加; 美加; 人道工作者 :mod 籍; 籍 ... (12 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本; 原本; 计划-01 :aspect performance ... (64 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :mod local-region; 供应-01 :aspect performance; 协调-01 :aspect performance; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord None; None; None :value 2; None :unit 队 ... (29 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 混入-01(s4)); (author :full-affirmative 以为-01(s4)); (author :full-affirmative identity-91(s4)) ... (266 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (date-entity(s1) :contained 遇袭-00(s1)); (date-entity(s1) :overlap 提供-01(s1)); (date-entity(s1) :overlap 援助-01(s1)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (行动-01(s3) :overlap 援助-01(s3)); (指出-01(s3) :overlap 作为-01(s3)); (作为-01(s3) :overlap 袭击-01(s3)); (表示-01(s3) :overlap 震惊-01(s3)); (谴责-01(s3) :overlap 空袭-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 震惊-01(s3)); (袭击-01(s2) :same-event 发生-01(s3)); (发生-01(s3) :same-event 空袭-01(s3)); (承认-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :overlap 空袭-01(s4)); (空袭-01(s4) :overlap 误以为-00(s4)); (空袭-01(s4) :overlap 混入-01(s4)); (空袭-01(s4) :overlap 导致-01(s4)); (误以为-00(s4) :after 导致-01(s4)); (author :full-affirmative 误以为-00(s4)); (author :full-negative 混入-01(s4)) ... (72 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91; identity-91 :ARG1 案; identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization ... (35 more)
  you have, the gold does not: 指-01; 指-01 :ARG1 案; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; 指-01 :ARG2 空袭-01; armed-organization :mod country; 空袭-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :quant 3; frequency-quantity :unit None; None; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity ... (12 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 车队 :part 工作者; 车队 :possessor international-organization; international-organization; international-organization :name name; name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 身亡-01 :mod 全员; 全员; 袭击-01 :ARG1 车队; 袭击-01 :mod 这; 这; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :possessor international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 作为-02 :aspect state; 袭击-01 :aspect performance; and :op3 and; and ... (11 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 行动-01 :ARG0 international-organization; 援助-01 :mod 人道; 行动-01 :aspect performance; 行为 :mod and; and :op1 作为-01; 作为-01; 作为-01 :ARG1 粮食; 作为-01 :ARG2 武器; and :op3 表示-01; 领袖 :mod 世界; 领袖 :mod 各国; 各国; 表示-01 :ARG1 震惊-01 ... (5 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 以为-01 :ARG0 country; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯; 以为-01 :manner 误; 误; 以为-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 方; 方; 方 :mod country; 以为-01 :ARG0 方; 成员 :mod armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 武装-01 :aspect state; 以为-01 :aspect performance ... (1 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG1 and
  you have, the gold does not: and :op1 反击-01; 反击-01 :ARG0 country; 反击-01 :ARG1 event; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state
  you have, the gold does not: 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 人员 :unit 名; 名; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; 简称-01 :aspect state; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 人员 :unit None; None; 人员 :possessor international-organization; None :ARG1 international-organization; None; None :ARG2 unrwa; 平民 :mod local-region; 提供-01 :aspect state; 工作-01 :aspect state; 身亡-01 :place 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 诉-00 :aspect performance; 通过-01 :mod 一致; and :op2 要求-02; 要求-02; 要求-02 :ARG0 法官; 要求-02 :ARG1 country; 要求-02 :ARG2 and; and :op1 保证-01; 保证-01 :ARG1 进入-01 ... (21 more)
  you have, the gold does not: temporal-quantity :unit None; None; 事发-01 :aspect performance; 法官 :manner 一致; 审理-01 :ARG1 case; case; case :ARG0 country; case :ARG1 country; 裁决-01 :mod 临时; 临时; and :op2 要求-01; 要求-01; 要求-01 :ARG0 法官; 要求-01 :ARG1 保证-01 ... (17 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; 面临-01 :ARG1 危机; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决-01; 写道-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 危机 :topic 面临-01; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; identity-91 :aspect state; contrast-91 :ARG2 发生-01 ... (5 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or :op2 脱水-01; 脱水-01; identity-91 :aspect state
  you have, the gold does not: 死亡-01 :cause or; 营养不良-01 :aspect state; or :op2 脱水; 脱水; 脱水 :aspect state; 死亡-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and; and :op1 identity-91; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; and :op1 厨师; and :op2 老板; 老板; 老板 :possessor 餐馆; 餐馆; and :mod 著名; 著名; and :op2 致力于-01 ... (17 more)
  you have, the gold does not: person :mod 厨师; 致力于-01 :ARG0 组织; 提供-01 :ARG0 组织; 援助-01 :mod 食品; 提供-01 :ARG2 灾民; 影响-01 :ARG1 灾民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 开火-01 :ARG0 狙击手; 狙击手; 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :unit 天; 天; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name ... (8 more)
  you have, the gold does not: 开火-01 :ARG0 armed-organization; armed-organization :mod country; 汽车 :possessor international-organization; temporal-quantity :quant None; None; temporal-quantity :unit None; None; 开火-01 :ARG0-of? None; and :op2 投诉-01; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-01; 要求-01 :ARG1 保障-01; 安全 :possessor 人员 ... (2 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 粮食 :unit 公吨; 公吨; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; temporal-quantity :quant 一; 一; temporal-quantity :unit 小时 ... (1 more)
  you have, the gold does not: 粮食 :unit None; None; 救援-01 :mod 人道主义; 人道主义; 港口 :mod 北部; local-region :part 港口; local-region; local-region :name name; temporal-quantity :quant None; None; temporal-quantity :unit None; None
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 货车 :unit 辆; 辆; 货车 :quant 1; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city ... (14 more)
  you have, the gold does not: 货车 :quant None; None; 货车 :unit None; None; 货车 :possessor international-organization; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 救援-01 :aspect performance; 运送-01 :aspect performance; 护送-01 :ARG1 货车; 汽车 :unit None ... (13 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 制导; 制导; 制导 :mod 精确; 军队 :possessor 导弹; country :possessor 军队; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 辆; 辆; 汽车 :part 车队 ... (12 more)
  you have, the gold does not: and :op1 命中-01; 命中-01 :ARG0 军队; 军队 :mod country; 汽车 :ord None; None; None :value 1; None :unit None; None; None :value 2; None :unit None; 命中-01 :instrument 导弹; 导弹 :mod 制导-01; 制导-01; 制导-01 :manner 精确 ... (11 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 命中-01 :ARG0 导弹; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十; 数十; temporal-quantity :unit 秒钟; 秒钟; 击毁-01 :place 位置 ... (12 more)
  you have, the gold does not: 车 :ord None; None; None :value 2; None :unit None; None; None :value 1; None :unit None; 命中-01 :instrument 导弹; 行驶-01 :ARG0 车; 行驶-01 :duration None; None; None :quant None; None; None :unit None ... (15 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive ... (26 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 汽车; 汽车 :ord None; None; None :value 3; None :unit None; None; None :value 3; None :unit None; None; None :value 2; None :unit None ... (22 more)
Sentence 18: your graph is missing or cannot be read.
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; country :possessor 军队; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员 ... (74 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 称-02; 称-02; 称-02 :ARG0 军队; 军队 :mod country; 称-02 :ARG1 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 混入-01; 混入-01; 混入-01 :ARG0 人; 人; 人 :quant None; None; 人 :unit None ... (21 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 汽车 :possessor and; 车队 :part 汽车; country :possessor 军队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; 控制-01 :aspect state; identity-91 :ARG1 去冲突地带; identity-91; identity-91 :ARG2 deconflicted-zone
  you have, the gold does not: 标志 :possessor international-organization; 汽车 :part 车顶; 汽车 :mod 车队; 汽车 :part 侧面; 军队 :mod country; 袭击-01 :place 地带; 地带; 地带 :mod 去; 去; 地带 :mod 冲突; 冲突; None :ARG1 地带; None; None :ARG2 deconflicted-zone ... (2 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01 ... (37 more)
  you have, the gold does not: organization :mod 调查-01; 调查-01 :aspect activity; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :mod 空袭-01; 空袭-01 :ARG0 country; 空袭-01 :mod 精准; 具有-01 :aspect state; and :op3 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :mod 全球定位 ... (67 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity ... (18 more)
  you have, the gold does not: and :op1 离-02; 离-02; 离-02 :ARG0 位置; 位置 :mod 空袭-01; 空袭-01 :ord None; None; None :value 2; None :unit None; None; None :value 1; None :unit None; None :value 3; None :unit None; 离-02 :ARG1 位置 ... (23 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 道路; identity-91 :ARG1 道路; identity-91; identity-91 :ARG2 accessible-road-for-humanitarian-aid; accessible-road-for-humanitarian-aid; 可用-01 :ARG0 道路 ... (19 more)
  you have, the gold does not: 道路 :mod 遇袭-00; 遇袭-00 :quant None; None; 道路 :mod 人道主义; 道路 :mod 可用; 可用; 获-01 :source international-organization; None :ARG1 international-organization; None; None :ARG2 ocha; 地点 :mod 遇袭-00; 遇袭-00 :ord None; None; None :value 3 ... (6 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 工作者 :unit 名; 名; 移送-01 :ARG2 facility; facility; facility :name name ... (2 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 移送-01; 工作者 :possessor international-organization; 穿-01 :ARG0 工作者; 穿-01; 穿-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿-01 :aspect state; 移送-01 :ARG2 医院; 医院; 医院 :name name; 医院 :place city ... (4 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 医院 :mod 南部; local-region :part 医院
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country; country ... (3 more)
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :quant 6; 遗体 :mod 外籍; 遗体 :possessor 人员; 工作-01 :aspect state; 运回-01 :ARG2 国家; 国家; 国家 :mod 原居; 原居; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员; 雇员 :mod 巴勒斯坦; 巴勒斯坦
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; city :part 南部; 南部; 南部 :part local-region; local-region; local-region :name name; name :op1 "加沙"; 居-02 :mod 原; 原 ... (44 more)
  you have, the gold does not: and :op1 人; 人; 人 :quant 1; 人 :mod 巴勒斯坦; 巴勒斯坦; 居-02 :ARG1 人; name :op2 "市"; and :op2 人; 人; 人 :quant 1; 来自-01 :ARG1 人; and :op3 人; 人; 人 :quant 1 ... (28 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :aspect state; 调查-01 :aspect performance; and :op2 and; and; and :op1 拒绝-01; 工作者 :possessor 家属; 工作者 :mod and ... (28 more)
  you have, the gold does not: 家属 :possessor 工作者; 工作者 :mod country; 调查-01 :ARG1 None; None; 涉及-01 :polarity None; 涉及-01 :aspect performance; and :op2 拒绝-01; 家属 :possessor 工作者; 工作者 :mod 美加; 美加; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op3 要求-01; 要求-01 ... (13 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本; 原本; 计划-01 :aspect performance ... (77 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit None; None; 平民 :mod local-region; 供应-01 :aspect performance; 协调-01 :aspect performance; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord None; None ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 空袭-01(s4)); (发动-01(s5) :after 予以-01(s5)) ... (260 more)
  you have, the gold does not: (document-creation-time :before 空袭-01(s1)); (date-entity(s1) :contained 空袭-01(s1)); (present-reference :overlap 指-01(s1)); (author :full-affirmative 指-01(s1)); (document-creation-time :before 身亡-01(s2)); (袭击-01(s2) :overlap 身亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (行动-01(s3) :overlap 援助-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (表示-01(s3) :overlap 震惊-01(s3)); (宣布-01(s3) :overlap 谴责-01(s3)); (谴责-01(s3) :overlap 空袭-01(s3)); (发生-01(s3) :before 宣布-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 震惊-01(s3)); (袭击-01(s2) :same-event 事件(s3)); (承认-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :overlap identity-91(s4)); (identity-91(s4) :overlap 空袭-01(s4)); (导致-01(s4) :overlap 以为-01(s4)); (以为-01(s4) :overlap 混入-01(s4)); (author :full-affirmative but-91(s4)); (document-creation-time :before 发动-01(s5)); (发动-01(s5) :before 反击-01(s5)) ... (108 more)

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
