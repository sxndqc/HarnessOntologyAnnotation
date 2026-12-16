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
- Predicates: look up every verb with propbank_lookup and use the sense it has. Common verbs (设计, 授权, 认为, 发行, 生产, 通过, 出产, 接受, 批评, 宣布, 造成, 发布, 地震, 位于) all have entries, so never write -00 for them without looking up. Use `-00` only when the lookup returns nothing. Examples: 空袭-01, 停产-01, 中止-01, 援助-01, 刻有-01 (ARG1 = the thing carved on, ARG2 = what is carved), 身亡-01 (ARG0 = the one who dies), 发生-01, 致使-01, 授权-01 ('授权发行 X': ARG1 = 发行-01), 方便-01, 地震-01. Keep the word as segmented: 刻有-01, not 刻-01; 头戴-01, not 戴-01.
- Event nouns are given predicate senses when they denote actions: 援助-01, 救援-01, 行动-01, 裁决-01, 空袭-01, 发言-01. Nominalized events get `:aspect` and modal triples too.
- Copula 是 with a nominal predicate becomes `identity-91` (ARG1 subject, ARG2 predicate noun), never `be-01`. "X 是 为了 Y" becomes `(identity-91 :ARG1 X :purpose Y)`. An adjective predicate gives the adjective as its own predicate or `have-mod-91`.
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
- Every concept is a node with its own variable, including the ROOT and every `and`, `but-91`, `后`, `temporal-quantity` and `country`: `(s2r / and …)`, `:mod (s2x4 / 自由)`, `:temporal (s3x16 / 后 :op1 …)`. A node without a variable, `(全员)`, `(and …)`, or two words in one node, `(基本 生活所需)`, makes the WHOLE sentence unscorable: give each word its own node. Never write a bare word as a value (`:mod 自由`). The only bare values are numbers, quoted strings, `-`/`+` and attribute values. Define every variable before you reuse it, and never append notes or fixes after the graphs.
- '位于' / 'X 在 处所' (predicative location) is `(have-place-91 :ARG1 X :ARG2 location)`, not 位于-01. A latitude/longitude point: `(location :direction (北) :quant 23.77 :unit (度))`.
- Chinese personal names are ONE `:op1` with the whole name as segmented: `:op1 "傅崐萁"`, `:op1 "张维倩"`, `:op1 "王如意"`. Never split surname and given name into separate ops.
- Occurrence counts 'N 次' on an event ('发生 7 次 地震') are `:mod (frequency-quantity :quant 7 :unit (次))` on the event. Magnitudes and intensities (7.2 级, 烈度 6 强) are `seismic-quantity` with the Chinese unit word.
- Never use `:poss`, `:quantity`, `:time` (outside date-entity) or `:location` in sentence graphs. The temporal group uses only `:before`, `:after`, `:overlap`, `:contained` and `:depends-on`: never `:same-event` (that is coref) and never `:contains`. Modal triples go only on event nodes, never on persons or have-org-role nodes.
- Ordinals (第一 辆, 第三次, 第二 批): `:ord (ordinal-entity :value 1 :unit (辆))`. Never write a bare `:ord 1`. A number written as a Chinese numeral (两天, 一小时) keeps the word as a node: `:quant (两)`, `:quant (一)`. Arabic numerals stay digits.
- Verbal modifiers inside noun phrases become events: 救援物资 → `(物资 :mod (救援-01))`, 武装成员/武装人员 → `:mod (武装-01)`, 工作人员 → `(人员 :ARG0-of (工作-01))`, 种族灭绝罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`. Each one gets aspect and modal triples.
- Subsets use include-91 (ARG1 subset, ARG2 superset). '其中 27 人 为 儿童' → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`. '遇难者 中 1 人…' → `(include-91 :ARG1 (and …) :ARG2 (遇难者))`. 'X 等 缘故' → `(缘故 :ARG2-of (include-91 :ARG1 X))`. Do not use :part for this.
- Parenthesised alternatives in a name: (简称 UNRWA) → `:ARG1-of (简称-01 :ARG2 (unrwa))`. An abbreviation or English gloss in brackets → `:ARG1-of (identity-91 :ARG2 (ocha))`, `(deconflicted-zone)`. Never add it as an extra name op. Punctuation inside a name is its own op: "以色列" "—" "哈马斯" "战争"; "何塞" "·" "安德烈斯".
- Support verbs that have PropBank senses are the predicate, with the event noun as an argument: 予以-01 (ARG1 反击-01), 长达-01 (ARG0 thing, ARG1 length), 获-01 (ARG1 指定-01), 离-02 (ARG0 entity, ARG1 reference point, ARG2 distance), 用于-01 / 用以-01 (ARG2 purpose), 发动-01 (ARG1 袭击-01). A bare 进行 before an event noun is dropped: 进行 封锁 → 封锁-01, 进行 分析 → 分析-01.
- Look up the whole compound before you split a segmented sequence: 营养 不 良 → 营养不良-01, 不治 身亡 → 不治身亡-01, 致力 于 → 致力于-01. 'X 是否 Y' → `(调查-01 :ARG1 (truth-value :polarity-of Y))`, not `:polarity umr-unknown`.
- Temporal and modal triples connect only event variables (and date or temporal-quantity nodes for temporal). Never put them on persons, organizations, body nouns (遗体) or places. Chain each sentence's sub-events: e.g. (卸下 :after 离开), (离开 :after 命中). A narrative sentence may also be anchored to an event of the previous sentence.

## Edits so far (most recent last)

- applied add: run 2 split many doc-2 sentences into several unconnected graphs
- applied add: bare-word values and variable-less (争议) graphs could not be scored
- applied modify: run 2 used -00 for verbs that have PropBank senses; 授权-02 and 方便-02 were wrong
- applied add: gold uses have-place-91 for 位于
- applied add: both runs split names into characters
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

The practice material is given to you in 2 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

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
(s1r / and
    :op1 (s1d / 设计-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
            :ARG1-of (s1ro / have-org-role-92
                :ARG2 (s1o / government-organization :name (s1on / name :op1 "美国" :op2 "铸币局"))
                :ARG3 (s1rr / 雕刻师 :mod (s1h / 首席))))
        :ARG1 (s1c / 金币 :quant 3 :unit (s1u / 美元)
            :ARG1-of (s1id / identity-91 :ARG2 (s1g / three-dollar-piece)))
        :aspect performance)
    :op2 (s1ah / 获得-01
        :ARG1 (s1ea / 授权-01 :aspect performance)
        :temporal (s1d1 / date-entity :year 1853 :month 2 :day 21)
        :aspect performance)
    :op3 (s1pro / 生产-01
        :ARG1 s1c
        :temporal (s1yr / date-interval
            :op1 (s1y1 / date-entity :year 1854)
            :op2 (s1y2 / date-entity :year 1889))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2r / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2z / 正面 :part-of (s2c / 硬币))
        :ARG2 (s2h / 头像
            :mod (s2g / 女神
                :mod (s2l / 自由)
                :ARG0-of (s2t / 头戴-01
                    :ARG1 (s2d / 头饰
                        :possessor (s2q / 公主
                            :mod (s2y / 原住民 :mod (s2a / 美洲))))
                    :aspect state)))
        :aspect state)
    :op2 (s2id / identity-91
        :ARG1 (s2mid / 中间 :part-of (s2bm / 背面))
        :ARG2 (s2and / and :op1 (s2mv / 面值) :op2 (s2nf / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2b / 周围)
        :ARG2 (s2hh / 花环
            :ARG0-of (s2zc / 组成-01
                :ARG1 (s2and2 / and
                    :op1 (s2yu / 玉米)
                    :op2 (s2xm / 小麦)
                    :op3 (s2mh / 棉花)
                    :op4 (s2yc / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币 :mod (s3yz / 银质) :quant 3 :unit (s3mf / 美分))
        :purpose (s3n / 需要-01
            :polarity -
            :ARG0 (s3pp / 人们)
            :ARG1 (s3u / 使用-01
                :ARG0 s3pp
                :ARG1 (s3dd / 分币 :mod (s3tn / 铜质)
                    :ARG0-of (s3bu / 不得人心-01 :mod (s3hn / 很) :aspect state))
                :aspect habitual)
            :temporal (s3sh / 时 :op1 (s3b / 购买-01
                :ARG0 s3pp
                :ARG1 (s3st / 邮票 :quant 3 :unit (s3mf2 / 美分))
                :aspect habitual))
            :temporal (s3jj / 今后)
            :aspect state)
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization :name (s4gn / name :op1 "国会"))
    :ARG1 (s4a / 法案
        :ARG0-of (s4au / 授权-01
            :ARG1 (s4f / 发行-01
                :ARG1 (s4c / 金币 :quant 3 :unit (s4me / 美元))
                :aspect performance)
            :aspect performance))
    :temporal (s4b / 后 :op1 (s4y / 两年))
    :mod (s4v / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源 :mod (s5bf / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币 :mod (s5z / 这) :unit (s5zh / 种))
        :purpose (s5f / 方便-01
            :ARG1 (s5p / 人们)
            :ARG2 (s5b / 购买-01
                :ARG0 s5p
                :ARG1 (s5st / 邮票)
                :mod (s5dl / 大量)
                :aspect habitual)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6r / 想-04
        :ARG0 (s6p / person :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6b / 办法
            :quant (s6d / 多) :unit (s6zh / 种)
            :purpose (s6ka / 确保-01
                :ARG1 (s6hv / have-91
                    :ARG1 (s6and1 / and
                        :op1 (s6xb / 新币)
                        :op2 (s6jj / 金币 :quant 2.5 :unit (s6me / 美元)))
                    :ARG2 (s6qb / 区别-01 :mod (s6xs / 显著) :aspect state)
                    :aspect state)
                :aspect performance))
        :temporal (s6sh / 时 :op1 (s6sj / 设计-01
            :ARG0 s6p
            :ARG1 s6xb
            :aspect performance))
        :aspect performance)
    :op2 (s6ca / 采用-01
        :ARG0 s6p
        :ARG1 (s6pz / 坯饼 :mod (s6bo / 薄 :mod (s6g / 更)))
        :aspect performance)
    :op3 (s6hj / 别具一格-01
        :ARG0 (s6tu / 图案
            :ARG1-of (s6sj2 / 设计-01 :ARG0 s6p :aspect performance))
        :mod (s6ye / 也)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7a / 出产-01
        :ARG1 (s7c / 金币 :quant 100000 :unit (s7mei / 枚))
        :temporal (s7yr / 年
            :ord (s7o / ordinal-entity :value 1 :unit (s7n / 年))
            :mod (s7h / 后 :op1 (s7tp / 投产-01 :ARG1 s7c :aspect performance)))
        :aspect performance)
    :ARG2 (s7hm / have-mod-91
        :ARG1 (s7q / 程度 :mod (s7l / 流通-01 :ARG0 s7c :aspect state))
        :ARG2 (s7yx / 有限 :mod (s7fei / 非常)))
    )

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8and0 / and
        :op1 (s8a / 接受-01
            :polarity -
            :ARG0 (s8e / 地区
                :mod (s8bf2 / 部分)
                :part-of (s8w / 西岸 :part-of (s8us / 美国)))
            :ARG1 (s8zp / 纸币)
            :aspect habitual)
        :op2 (s8u / 使用-01
            :ARG0 s8e
            :ARG1 (s8and1 / and :op1 (s8jb / 金币) :op2 (s8yb / 银币))
            :mod (s8zn / 只能)
            :aspect habitual))
    :ARG2 (s8and2 / and
        :op1 (s8d / 截然不同-01
            :ARG0 (s8q / 情况 :mod (s8dong / 东部))
            :temporal (s8hou2 / 后
                :op1 (s8l / 陷入-01
                    :ARG0 (s8jj2 / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :op2 (s8nd / 难得-01
            :ARG0 (s8cc / 金币 :quant 3 :unit (s8me / 美元))
            :mod (s8jb2 / 基本上)
            :aspect state)
        :op3 (s8c / 出现-01
            :polarity -
            :ARG1 (s8lt / 流通-01 :mod (s8dfw / 大范围) :aspect performance)
            :mod (s8zf / 再也)
            :temporal (s8hou / 后 :op1 (s8ch / 此))
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9s / 停产-01
        :ARG0 (s9c / 金币 :quant 3 :unit (s9me / 美元))
        :temporal (s9dt / date-entity :year 1889)
        :aspect performance)
    :op2 (s9m / 中止-01
        :ARG0 (s9g / government-organization :name (s9gn / name :op1 "国会"))
        :ARG1 (s9au / 授权-01
            :ARG1 (s9fa / 发行-01 :ARG1 s9c :aspect performance)
            :aspect performance)
        :temporal (s9ny / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / and
    :op1 (s10e / 存在-01
        :ARG0 (s10h / 硬币 :mod (s10z / 这) :unit (s10zh / 种))
        :ARG1 (s10v / 版本 :quant (s10d / 多) :unit (s10zz / 种) :mod (s10nf / 年份))
        :aspect state)
    :op2 (s10bu / but-91
        :ARG1 (s10hm / have-mod-91
            :ARG1 (s10l / 铸造量 :part-of (s10y / 版本 :quant (s10x / 许多)))
            :ARG2 (s10sh / 少 :mod (s10hn / 很)))
        :ARG2 (s10hm2 / have-mod-91
            :ARG1 (s10pp / 品种 :mod (s10zw / 最为) :mod (s10rr / 罕见))
            :ARG2 (s10dz / 打造-01
                :ARG0 (s10gu / government-organization
                    :name (s10gn / name :op1 "旧金山" :op2 "铸币局"))
                :ARG1 (s10v2 / 版 :mod (s10dt / date-entity :year 1870) :mod (s10ss / S))
                :temporal (s10dt2 / date-entity :year 1870)
                :aspect performance)))
    :op3 (s10cf / 确认-01
        :ARG1 (s10ex / 存在-01
            :ARG1 (s10kb / 硬币 :quant (s10yi / 一) :unit (s10mei / 枚) :mod (s10jj / 仅有))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1d1)
               (s1d1 :contained s1ah)
               (s1d1 :contained s1ea)
               (s1ah :after s1pro)
               (document-creation-time :before s1yr)
               (s1yr :contained s1pro)
               (present-reference :overlap s2k)
               (present-reference :overlap s2t)
               (present-reference :overlap s2zc)
               (document-creation-time :before s3a)
               (document-creation-time :before s3d)
               (s3d :contained s3a)
               (s3a :overlap s3f)
               (future-reference :overlap s3n)
               (s3n :overlap s3u)
               (s3n :overlap s3b)
               (present-reference :overlap s3bu)
               (document-creation-time :before s4t)
               (s4b :depends-on s3d)
               (s4b :overlap s4t)
               (s4t :overlap s4au)
               (s4au :after s4f)
               (document-creation-time :before s5r)
               (present-reference :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6r)
               (s6r :overlap s6ka)
               (s6r :overlap s6sj)
               (document-creation-time :before s6ca)
               (present-reference :overlap s6hj)
               (document-creation-time :before s6sj2)
               (present-reference :overlap s6qb)
               (document-creation-time :before s7a)
               (s7a :before s7tp)
               (present-reference :overlap s7l)
               (present-reference :overlap s8a)
               (present-reference :overlap s8u)
               (present-reference :overlap s8d)
               (document-creation-time :before s8bf)
               (s8l :before s8bf)
               (s8hou2 :depends-on s8bf)
               (present-reference :overlap s8nd)
               (document-creation-time :before s8c)
               (s8hou :depends-on s8l)
               (document-creation-time :before s9s)
               (document-creation-time :before s9dt)
               (s9dt :contained s9s)
               (s9ny :depends-on s9dt)
               (s9ny :overlap s9m)
               (s9au :overlap s9m)
               (s9fa :overlap s9au)
               (present-reference :overlap s10e)
               (document-creation-time :before s10dz)
               (document-creation-time :before s10dt2)
               (s10dt2 :contained s10dz)
               (s10dz :before s10cf)
               (document-creation-time :before s10cf)
               (present-reference :overlap s10ex))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1ah)
            (author :full-affirmative s1ea)
            (author :full-affirmative s1pro)
            (author :full-affirmative s2k)
            (author :full-affirmative s2t)
            (author :full-affirmative s2zc)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-affirmative s3u)
            (author :full-affirmative s3b)
            (author :full-affirmative s3bu)
            (author :full-affirmative s4t)
            (author :full-affirmative s4au)
            (author :full-affirmative s4f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6r)
            (author :full-affirmative s6ka)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6ca)
            (author :full-affirmative s6hj)
            (author :full-affirmative s6sj2)
            (author :full-affirmative s6qb)
            (author :full-affirmative s7a)
            (author :full-affirmative s7tp)
            (author :full-affirmative s7l)
            (author :full-negative s8a)
            (author :full-affirmative s8u)
            (author :full-affirmative s8d)
            (author :full-affirmative s8l)
            (author :full-affirmative s8bf)
            (author :partial-negative s8nd)
            (author :full-negative s8c)
            (author :full-negative s8lt)
            (author :full-affirmative s9s)
            (author :full-affirmative s9m)
            (author :full-affirmative s9au)
            (author :full-affirmative s9fa)
            (author :full-affirmative s10e)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10cf)
            (author :full-affirmative s10ex))
    :coref ((s1d :same-event s6sj)
            (s1p :same-entity s6p)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s1c :same-entity s9c)
            (s9c :same-entity s10h)
            (s4c :same-entity s5c)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币 :quant 3 :unit (s1mm / 美元)
        :ARG1-of (s1d / 设计-01 :ARG0 (s1p / person :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克") :ARG1-of (s1h / have-org-role-92 :ARG2 (s1g / government-organization :name (s1gn / name :op1 "铸币局") :mod (s1us / country :name (s1usn / name :op1 "美国"))) :ARG3 (s1r / 雕刻师 :mod (s1ch / 首席)))) :aspect performance)
        :ARG1-of (s1gd / 获得-01 :ARG1 (s1ac / 授权-01 :aspect performance) :temporal (s1dt / date-entity :year 1853 :month 2 :day 21) :aspect performance)
        :ARG1-of (s1pr / 生产-01 :temporal (s1bt / between :op1 (s1y1 / date-entity :year 1854) :op2 (s1y2 / date-entity :year 1889)) :aspect performance))
    :ARG2 (s1k / 金币 :mod (s1z / 种 :quant (s1yi / 一))))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / 刻有-01 :ARG1 (s2f / 正面 :part-of (s2co / 硬币)) :ARG2 (s2h / 头像 :mod (s2g / 女神 :mod (s2zy / 自由) :ARG0-of (s2t / 头戴-01 :ARG1 (s2tf / 头饰 :mod (s2p / 公主 :mod (s2yr / 原住民 :mod (s2am / 美洲)))) :aspect state)) :aspect state) :aspect state)
    :op2 (s2id / identity-91 :ARG1 (s2zm / 中间 :part-of (s2bm / 背面)) :ARG2 (s2and / and :op1 (s2mv / 面值) :op2 (s2nf / 年份)))
    :op3 (s2ex / exist-91 :ARG1 (s2sur / 周围) :ARG2 (s2hw / 花环 :ARG0-of (s2zc / 组成-01 :ARG1 (s2gr / and :op1 (s2yu / 玉米) :op2 (s2xm / 小麦) :op3 (s2mh / 棉花) :op4 (s2yc / 烟草)) :aspect state)) :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01 :ARG1 (s3c / 硬币 :mod (s3y / 银质) :quant 3 :unit (s3mc / 美分)) :aspect performance)
    :temporal (s3dt / date-entity :year 1851)
    :purpose (s3n / 需要-01 :polarity - :ARG0 (s3p / 人) :ARG1 (s3u / 使用-01 :ARG0 s3p :ARG1 (s3fb / 分币 :mod (s3ct / 铜质) :ARG1-of (s3bu / 不得人心 :mod (s3hen / 很))) :aspect habitual)
        :temporal (s3jh / 今后)
        :temporal (s3sh / 时 :op1 (s3gm / 购买-01 :ARG0 s3p :ARG1 (s3st / 邮票 :quant 3 :unit (s3mc2 / 美分)) :aspect habitual))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization :name (s4gn / name :op1 "国会"))
    :ARG1 (s4a / 法案 :ARG0-of (s4au / 授权-01 :ARG1 (s4fi / 发行-01 :ARG1 (s4c / 金币 :quant 3 :unit (s4mm / 美元)) :aspect performance) :aspect performance))
    :temporal (s4hou / 后 :op1 (s4nian / 年 :quant (s4lia / 两)))
    :mod (s4you / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5x / 来源 :mod (s5b / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币 :mod (s5z / 这) :unit (s5zh / 种))
        :purpose (s5f / 方便-01
            :ARG1 (s5p / 人)
            :ARG2 (s5gm / 购买-01 :ARG0 s5p :ARG1 (s5st / 邮票) :mod (s5dl / 大量) :aspect habitual)
            :aspect state))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6t / 想-04
        :ARG0 (s6p / person :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6b / 办法 :quant (s6duo / 多) :unit (s6zh / 种)
            :purpose (s6q / 确保-01
                :ARG1 (s6h / have-91
                    :ARG1 (s6and / and :op1 (s6xb / 币 :mod (s6xn / 新)) :op2 (s6jb / 金币 :quant 2.5 :unit (s6mm / 美元)))
                    :ARG2 (s6qb / 区别 :mod (s6xs / 显著)))
                :aspect performance))
        :temporal (s6sh / 时 :op1 (s6sj / 设计-01 :ARG0 s6p :ARG1 (s6jg / 金币) :aspect performance))
        :aspect performance)
    :op2 (s6x1 / have-mod-91
        :ARG1 (s6pi / 坯饼 :ARG1-of (s6cy / 采用-01 :aspect performance))
        :ARG2 (s6thin / 薄 :mod (s6geng / 更))
        :aspect state)
    :op3 (s6x2 / have-mod-91
        :ARG1 (s6tu / 图案 :ARG1-of (s6sj2 / 设计-01 :ARG0 s6p :aspect performance))
        :ARG2 (s6bi / 别具一格 :mod (s6ye / 也))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7o / but-91
    :ARG1 (s7ch / 出产-01
        :ARG1 (s7mt / more-than :op1 (s7zh / 枚 :quant 100000))
        :temporal (s7y / 年 :ord (s7od / ordinal-entity :value 1 :unit (s7un / 年)) :mod (s7hou / 后 :op1 (s7tc / 投产-01 :ARG1 (s7c / 金币) :aspect performance)))
        :aspect performance)
    :ARG2 (have-mod-91
        :ARG1 (s7d / 程度 :mod (s7lt / 流通-01 :ARG0 s7c :aspect state))
        :ARG2 (s7yx / 有限 :mod (s7fei / 非常))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8r / but-91
    :ARG1 (and
        :op1 (s8a1 / 接受-01 :polarity - :ARG0 (s8d / 地区 :mod (s8bf / 部分) :mod (s8xa / 西岸) :part-of (s8us / country :name (s8usn / name :op1 "美国"))) :ARG1 (s8p / 纸币) :aspect performance)
        :op2 (s8a2 / 使用-01 :ARG0 s8d :mod (s8zn / 只能) :ARG1 (and :op1 (s8jb / 金币) :op2 (s8yb / 银币)) :aspect habitual))
    :ARG2 (and
        :op1 (have-mod-91 :ARG1 (s8q / 情况 :mod (s8dong / 东部)) :ARG2 (s8bt / 不同 :mod (s8jr / 截然)) :aspect state)
        :op2 (s8jian / 见-01
            :ARG1 (s8gc / 金币 :quant 3 :unit (s8mm / 美元))
            :mod (s8ndy / 难得)
            :mod (s8jb2 / 基本上)
            :mod (s8te / 特别)
            :place (s8jy / 交易-01 :ARG1 (s8sp / 商品) :mod (s8dong2 / 东部))
            :temporal (s8hou / 后 :op1 (s8ch / 陷入-01 :ARG0 (s8jj / 经济) :ARG1 (s8dd / 动荡) :cause (s8bq / 爆发-01 :ARG1 (s8nz / 内战) :aspect performance) :aspect performance))
            :aspect state)
        :op3 (s8c3 / 出现-01 :polarity - :ARG1 (s8lt / 流通-01 :ARG0 s8gc :mod (s8dfw / 大范围) :aspect state) :mod (s8zai / 再也) :temporal (s8hou2 / 后 :op1 (s8ci / 此)) :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9s / 停产-01 :ARG0 (s9g / 金币 :quant 3 :unit (s9mm / 美元)) :temporal (s9dt / date-entity :year 1889) :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9gv / government-organization :name (s9gn / name :op1 "国会"))
        :ARG1 (s9au / 授权-01 :ARG1 (s9fi / 发行-01 :ARG1 s9g :aspect performance) :aspect performance)
        :temporal (s9n / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / but-91
    :ARG1 (and
        :op1 (have-91
            :ARG1 (s10c / 硬币 :mod (s10z / 这) :unit (s10zh / 种))
            :ARG2 (s10v / 版本 :quant (s10duo / 多) :unit (s10zh2 / 种) :mod (s10nf / 年份)))
        :op2 (have-mod-91
            :ARG1 (s10m / 铸造量 :mod (s10vb / 版本 :quant (s10xu / 许多)))
            :ARG2 (s10sh / 少 :mod (s10dou / 都) :mod (s10hen / 很))))
    :ARG2 (and
        :op1 (identity-91
            :ARG1 (s10pz / 品种 :ARG1-of (s10rj / 罕见 :mod (s10zu / 最为)))
            :ARG2 (s10b / 版 :name (s10n / name :op1 "1870-S") :ARG1-of (s10dz / 打造-01 :ARG0 (s10jg / government-organization :name (s10jgn / name :op1 "旧金山" :op2 "铸币局")) :temporal (s10dy / date-entity :year 1870) :aspect performance)))
        :op2 (s10q / 确认-01
            :ARG1 (s10e / 存在-01 :ARG1 (s10e2 / 枚 :quant (s10yi / 一) :mod (s10jj / 仅有)) :aspect state)
            :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :contained s1gd)
               (s1gd :after s1pr)
               (s1bt :contained s1pr)
               (document-creation-time :before s1d)
               (s1dt :contained s1ac)
               (present-reference :overlap s2c)
               (present-reference :overlap s2t)
               (present-reference :overlap s2ex)
               (present-reference :overlap s2zc)
               (document-creation-time :before s3dt)
               (s3dt :contained s3a)
               (s3dt :contained s3f)
               (s3a :after s3n)
               (s3n :overlap s3u)
               (s3n :overlap s3gm)
               (document-creation-time :before s4t)
               (s4t :overlap s4au)
               (s4t :overlap s4fi)
               (document-creation-time :before s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5gm)
               (document-creation-time :before s6t)
               (s6t :overlap s6q)
               (s6t :overlap s6sj)
               (s6t :overlap s6cy)
               (s6t :overlap s6sj2)
               (document-creation-time :before s7ch)
               (s7ch :after s7tc)
               (s7ch :overlap s7lt)
               (document-creation-time :before s8bq)
               (s8a1 :overlap s8a2)
               (s8ch :after s8bq)
               (s8jian :overlap s8ch)
               (s8c3 :overlap s8jian)
               (document-creation-time :before s9dt)
               (s9dt :contained s9s)
               (s9s :after s9z)
               (s9z :overlap s9au)
               (s9au :overlap s9fi)
               (document-creation-time :before s10dy)
               (s10dy :contained s10dz)
               (s10q :overlap s10e))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1gd)
            (author :full-affirmative s1ac)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2c)
            (author :full-affirmative s2t)
            (author :full-affirmative s2zc)
            (author :full-affirmative s2ex)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-affirmative s3u)
            (author :full-affirmative s3gm)
            (author :full-affirmative s4t)
            (author :full-affirmative s4au)
            (author :full-affirmative s4fi)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5gm)
            (author :full-affirmative s6t)
            (author :full-affirmative s6q)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6sj2)
            (author :full-affirmative s7ch)
            (author :full-affirmative s7tc)
            (author :full-affirmative s7lt)
            (author :full-negative s8a1)
            (author :full-affirmative s8a2)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8bq)
            (author :partial-negative s8jian)
            (author :full-negative s8c3)
            (author :full-negative s8lt)
            (author :full-affirmative s9s)
            (author :full-affirmative s9z)
            (author :full-affirmative s9au)
            (author :full-affirmative s9fi)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10q)
            (author :full-affirmative s10e))
    :coref ((s1p :same-entity s6p)
            (s1c :same-entity s5c)
            (s1c :same-entity s10c)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (11 more)
  you have, the gold does not: and; and :op1 设计-01; 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; name :op2 "铸币局"; have-org-role-92 :ARG3 雕刻师 ... (19 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面; and :op3 有-03 ... (6 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91; exist-91 :ARG1 周围; exist-91 :ARG2 花环; 组成-01 :aspect state ... (1 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :material 银质; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 分币 :material 铜质; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :temporal 今后; 购买-01 :aspect activity
  you have, the gold does not: 硬币 :mod 银质; 发行-01 :purpose 需要-01; 需要-01 :polarity -; 使用-01 :ARG0 人们; 分币 :mod 铜质; 不得人心-01 :ARG0 分币; 不得人心-01; 不得人心-01 :mod 很; 很; 不得人心-01 :aspect state; 使用-01 :aspect habitual; 需要-01 :temporal 时; 购买-01 :aspect habitual; 需要-01 :temporal 今后 ... (2 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :temporal 后; 通过-01 :mod 又; 又; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :aspect habitual; 方便-01 :aspect state; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; exist-91 :ARG2 区别; 区别; 区别 :mod 显著; 确保-01 :aspect state; identity-91 :ARG1 办法; identity-91; identity-91 :ARG2 and; and :op1 薄-01 ... (10 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; have-91 :ARG2 区别-01; 区别-01; 区别-01 :mod 显著; 区别-01 :aspect state; have-91 :aspect state; 确保-01 :aspect performance; 想-04 :temporal 时 ... (19 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 ... (4 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; ordinal-entity :unit 年; 年; 年 :mod 后; but-91 :ARG2 have-mod-91; have-mod-91; have-mod-91 :ARG1 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币; 流通-01 :aspect state ... (3 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"; 接受-01 :aspect state; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region ... (28 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 西岸 :part 地区; 美国 :part 西岸; 美国; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 截然不同-01; 截然不同-01; 截然不同-01 :ARG0 情况; 情况 :mod 东部; 东部 ... (21 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量; 铸造量 :possessor 版本; 版本 :mod 其中; 其中 ... (27 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多; 多; 版本 :unit 种; 种; 存在-01 :aspect state; and :op2 but-91; but-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 铸造量; 版本 :part 铸造量; have-mod-91 :ARG2 少 ... (34 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative identity-91(s2)); (金币(s1) :same-entity 硬币(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (root :partial-affirmative 购买-01(s5)) ... (37 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 获得-01(s1)); (date-entity(s1) :contained 授权-01(s1)); (获得-01(s1) :after 生产-01(s1)); (document-creation-time :before date-interval(s1)); (date-interval(s1) :contained 生产-01(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap 头戴-01(s2)); (present-reference :overlap 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before 授权-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (future-reference :overlap 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (需要-01(s3) :overlap 购买-01(s3)); (present-reference :overlap 不得人心-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative 不得人心-01(s3)); (document-creation-time :before 通过-01(s4)); (后(s4) :depends-on date-entity(s3)); (后(s4) :overlap 通过-01(s4)); (通过-01(s4) :overlap 授权-01(s4)) ... (53 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization :possessor country; 金币 :name three-dollar-piece; three-dollar-piece; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3 ... (9 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization ... (22 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面 ... (8 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; 头像 :aspect state; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91; exist-91 :ARG1 周围 ... (3 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :material 银质; 授权-01 :time date-entity; 需要-01 :ARG0 人们; 人们; 分币 :material 铜质; 分币 :mod 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :ARG0 人们; 购买-01 :temporal 今后; 购买-01 :aspect activity
  you have, the gold does not: 硬币 :mod 银质; 授权-01 :temporal date-entity; 需要-01 :polarity -; 需要-01 :ARG0 人; 人; 使用-01 :ARG0 人; 分币 :mod 铜质; 不得人心 :ARG1 分币; 不得人心 :mod 很; 很; 使用-01 :aspect habitual; 需要-01 :temporal 今后; 需要-01 :temporal 时; 购买-01 :ARG0 人 ... (2 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :temporal 后; 后 :op1 年; 年; 年 :quant 两; 两; 通过-01 :mod 又; 又; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual; 认为-01 :aspect state
  you have, the gold does not: 方便-01 :ARG1 人; 人; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人; 购买-01 :aspect habitual; 方便-01 :aspect state; 认为-01 :aspect performance
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; exist-91 :ARG2 区别; 确保-01 :aspect state; identity-91 :ARG1 办法; identity-91; identity-91 :ARG2 and; and :op1 薄-01 ... (11 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; and :op1 币; 币; 币 :mod 新; 新; have-91 :ARG2 区别; 确保-01 :aspect performance; 想-04 :temporal 时 ... (25 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01 ... (5 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG1 more-than; more-than; more-than :op1 枚; 枚 :quant 100000; 出产-01 :temporal 年; 年 :ord ordinal-entity; ordinal-entity :unit 年; 年; 年 :mod 后; but-91 :ARG2 None; None; None :ARG1 程度; 程度 :mod 流通-01 ... (6 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; and; and :op1 接受-01; 地区 :place 西岸; country :part 西岸; 接受-01 :aspect state; and :op2 使用-01; 使用-01 :ARG1 and; and; and :op1 金币; and :op2 银币; 使用-01 :aspect state; but-91 :op2 不同; 不同 :ARG0 情况 ... (29 more)
  you have, the gold does not: but-91 :ARG1 None; None; None :op1 接受-01; 接受-01 :polarity -; 地区 :mod 西岸; country :part 地区; 接受-01 :aspect performance; None :op2 使用-01; 使用-01 :ARG0 地区; 使用-01 :ARG1 None; 使用-01 :aspect habitual; None :op1 金币; None :op2 银币; None :op1 None ... (38 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 发行-01 :ARG1 授权-01
  you have, the gold does not: 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and; and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量; 铸造量 :possessor 版本; 版本 :mod 其中 ... (27 more)
  you have, the gold does not: but-91 :ARG1 None; None; None :op1 None; None; None :ARG1 硬币; None :ARG2 版本; 版本 :quant 多; 多; 版本 :unit 种; 种; None :op2 None; None; None :ARG1 铸造量; 铸造量 :mod 版本 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative identity-91(s2)); (金币(s1) :same-entity 硬币(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (root :partial-affirmative 购买-01(s5)) ... (40 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 获得-01(s1)); (获得-01(s1) :after 生产-01(s1)); (between(s1) :contained 生产-01(s1)); (document-creation-time :before 设计-01(s1)); (date-entity(s1) :contained 授权-01(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap 头戴-01(s2)); (present-reference :overlap exist-91(s2)); (present-reference :overlap 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (author :full-affirmative exist-91(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-01(s3)); (date-entity(s3) :contained 发行-01(s3)); (授权-01(s3) :after 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (需要-01(s3) :overlap 购买-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before 通过-01(s4)); (通过-01(s4) :overlap 授权-01(s4)); (通过-01(s4) :overlap 发行-01(s4)); (author :full-affirmative 通过-01(s4)); (认为-01(s5) :overlap 方便-01(s5)); (金币(s1) :same-entity 金币(s5)) ... (32 more)

## Practice document 2 (zh-t0013)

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
(s1f / 发生-01
    :ARG0 (s1e / 地震-01
        :mod (s1r / 逆冲)
        :aspect performance)
    :ARG1 (s1o / 近海
        :part-of (s1c / county
            :name (s1cn / name :op1 "花莲")
            :part-of (s1tw / country
                :name (s1tn / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024 :month 4 :day 3
        :dayperiod (s1am / 上午)
        :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2r / 显示-01
    :ARG0 (s2zl / 资料
        :mod (s2gc / 观测-01
            :ARG0 (s2qx / government-organization
                :name (s2qn / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2and / and
        :op1 (s2hp / have-place-91
            :ARG1 (s2zh / 震中)
            :ARG2 (s2ll / and
                :op1 (s2lat / location
                    :direction (s2bei / 北)
                    :quant 23.77
                    :unit (s2du1 / 度))
                :op2 (s2lon / location
                    :direction (s2dong / 东)
                    :quant 121.66
                    :unit (s2du2 / 度)))
            :aspect state)
        :op2 (s2da / 达到-01
            :ARG0 (s2mag / 震级
                :mod (s2ri / 里氏)
                :part-of (s2eq / 地震-01 :aspect performance))
            :ARG1 (s2mq / seismic-quantity
                :quant 7.2
                :unit (s2ji / 级)
                :scale (s2ml / ML))
            :aspect performance)
        :op3 (s2hv / have-mod-91
            :ARG1 (s2sd / 深度
                :part-of (s2zy / 震源))
            :ARG2 (s2dq / distance-quantity
                :quant 15.5
                :unit (s2km / 千米))
            :aspect state)
        :op4 (s2gc2 / 观测-01
            :ARG1 (s2or / and
                :op1 (s2in / seismic-quantity
                    :quant 6
                    :unit (s2qiang / 强)
                    :scale (s2yd / 烈度))
                :op2 (s2dd / seismic-quantity
                    :quant 8
                    :unit (s2du3 / 度)
                    :scale (s2lh / 烈度表)))
            :place (s2xl / human-settlement
                :name (s2xln / name :op1 "和平")
                :part-of (s2xx / human-settlement
                    :name (s2xxn / name :op1 "秀林")))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3p / 发布-01
        :ARG0 (s3q / 台湾 :mod (s3qu / 全))
        :ARG1 (s3jg / 警报
            :quant 2
            :unit (s3ze / 则)
            :mod (s3gj / 级
                :mod (s3guo / 国家)))
        :mod (s3gong / 共)
        :temporal (s3tm / 期间
            :op1 (s3e / 地震-01 :aspect performance))
        :aspect performance)
    :op2 (s3id / identity-91
        :ARG1 s3jg
        :ARG2 (s3and / and
            :op1 (s3d1 / date-entity :dayperiod (s3am / 上午) :time "07:58:18")
            :op2 (s3d2 / date-entity :time "07:58:24"))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震-01
            :mod (s4gai / 该)
            :aspect performance)
        :ARG1 (s4and / and
            :op1 (s4ld / 人
                :quant 17
                :ARG0-of (s4lm / 罹难-01 :aspect performance))
            :op2 (s4rs / 人
                :quant 1155
                :ARG0-of (s4sh2 / 受伤-01 :aspect performance))
            :op3 (s4lz / 人
                :quant 37
                :ARG1-of (s4lz2 / 留置-01 :aspect performance))
            :op4 (s4sl / 人
                :quant 2
                :ARG0-of (s4sl2 / 失联-00 :aspect performance))
            :op5 (s4hs / or
                :op1 (s4dq / 倒塌-01
                    :ARG0 (s4fw / 房屋
                        :quant (s4duo / 多)
                        :unit (s4dong / 栋))
                    :aspect performance)
                :op2 (s4bd / 半倒-00
                    :ARG1 s4fw
                    :aspect performance))
            :op6 (s4sj / 受到-01
                :ARG0 (s4ji / and
                    :op1 (s4dl / 道路)
                    :op2 (s4qq / 桥梁)
                    :op3 (s4wsx / 流水线 :mod (s4ws / 维生))
                    :op4 (s4xx / 学校))
                :ARG1 (s4sx / 损毁-01
                    :ARG1 s4ji
                    :mod (s4bt / 不同)
                    :aspect performance)
                :aspect performance))
        :temporal (s4jz / 截至
            :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
        :aspect performance)
    :op2 (s4hm / have-mod-91
        :ARG1 (s4zq / 灾情
            :part-of (s4db / 东部
                :part-of (s4tw / 台湾)))
        :ARG2 (s4yz / 严重
            :mod (s4zu / 最))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5sf / 适逢-01
        :ARG0 (s5sh / 时
            :op1 (s5fa / 发生-01
                :ARG0 (s5e / 地震-01 :aspect performance)
                :aspect performance))
        :ARG1 (s5sd / 时段
            :mod (s5gf / 高峰)
            :mod (s5tq / 通勤-01 :aspect habitual))
        :aspect performance)
    :op2 (s5tt2 / 停驶-00
        :ARG1 (s5tr / and
            :op1 (s5tn / railway-line
                :name (s5tnn / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5gt / 高铁)
            :op3 (s5xt / 系统
                :mod (s5jy / 捷运)
                :mod (s5ge / 各)))
        :mod (s5yd / 一度)
        :mod (s5qm / 全面)
        :aspect performance)
    :op3 (s5zr / 启动-01
        :ARG0 (s5ye / 业者
            :quant (s5duo / 多)
            :unit (s5jia / 家)
            :mod (s5ke / 客运))
        :ARG1 (s5and2 / and
            :op1 (s5jd / 接驳-01
                :mod (s5ls / 临时)
                :aspect performance)
            :op2 (s5sy / 疏运-00
                :ARG1 (s5rc / 人潮
                    :mod (s5tq2 / 通勤-01 :aspect habitual))
                :aspect performance))
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (s6and / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横" :op2 "公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花" :op2 "公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :cause (s6y / 影响-01
        :ARG0 (s6e / 地震-01 :aspect performance)
        :ARG1 s6and
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7f / 发生-01
        :ARG0 (s7e / 地震-01
            :mod (s7dd / 达到-01
                :ARG0 (s7mg / 震级 :part-of s7e)
                :ARG1 (s7mq / seismic-quantity
                    :quant 7.0
                    :mod (s7sy / 以上))
                :aspect state)
            :aspect performance)
        :ARG1 (s7tw / 台湾)
        :mod (s7fq / frequency-quantity :quant 7 :unit (s7ci / 次))
        :mod (s7gg / 共)
        :temporal (s7tq / temporal-quantity
            :quant 50
            :unit (s7nian / 年)
            :mod (s7gq / 过去))
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7e2 / 地震-01
            :mod (s7zj / 最近)
            :quant (s7yi / 一)
            :unit (s7cc / 次)
            :mod (s7d2 / 达到-01
                :ARG0 (s7mg2 / 震级 :part-of s7e2)
                :ARG1 (s7mq2 / seismic-quantity
                    :quant 7.0
                    :mod (s7sy2 / 以上))
                :aspect state)
            :aspect performance)
        :ARG2 (s7q / earthquake
            :name (s7qn / name :op1 "恒春")
            :mod (s7d / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议-01
    :aspect state)

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9t / 贴-01
        :ARG0 (s9f / person
            :name (s9fn / name :op1 "傅崐萁")
            :ARG1-of (have-org-role-92
                :ARG2 (s9kmt / political-party
                    :name (s9kmtn / name :op1 "中国国民党"))
                :ARG3 (s9lw / 立法委员)))
        :ARG1 (s9zk / 状况
            :mod (s9zj / 灾情)
            :mod (s9zz / 自家))
        :medium (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9dt / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-01
        :ARG0 (s9wp / 物品
            :place (s9wu / 屋))
        :ARG1 (s9yd / 地 :quant (s9yi / 一))
        :aspect performance)
    :op3 (s9w / 外宿-00
        :ARG0 s9f
        :companion (s9xu / person
            :name (s9xun / name :op1 "徐榛蔚")
            :ARG1-of (have-org-role-92
                :ARG2 (s9hl / county :name (s9hln / name :op1 "花莲"))
                :ARG3 (s9cz / 县长))
            :ARG2-of (have-rel-role-92
                :ARG1 s9f
                :ARG4 (s9qz / 妻子)))
        :mod (s9zt / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / consecutive
    :op1 (s10bp / 批评-01
        :ARG0 (s10wm / 网友 :quant (s10da / 大批))
        :ARG1 (s10and / and
            :op1 (s10sl / 收礼-01
                :ARG0 (s10f / person
                    :refer-person 3rd
                    :name (s10fn / name :op1 "傅崐萁"))
                :mod (s10sh / 手软)
                :aspect habitual)
            :op2 (s10id / identity-91
                :ARG1 s10f
                :ARG2 (s10mz / 民脂民膏)
                :mod (s10du / 都)
                :aspect state))
        :temporal (s10hou / 后
            :op1 (s10fb / 发布-01
                :ARG1 (s10sp / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10rm / 移除-00
        :ARG0 s10f
        :ARG1 s10sp
        :aspect performance)
    :op3 (s10bi / 表示-01
        :ARG0 s10f
        :ARG1 (s10q / and
            :op1 (s10x1 / 惜福-00
                :ARG0 (s10we / 我们)
                :aspect habitual)
            :op2 (s10x2 / have-condition-91
                :ARG1 (s10x3 / 息灾-00
                    :ARG0 s10we
                    :aspect performance)
                :ARG2 s10x1
                :aspect state)
            :op3 (s10x4 / have-cause-91
                :ARG1 (s10x5 / 祸延-00
                    :ARG0 s10x6
                    :ARG1 (s10x7 / 子孙)
                    :aspect performance)
                :ARG2 (s10x8 / 造-01
                    :ARG0 s10we
                    :ARG1 (s10x6 / 口业 :mod (s10rn / 任何))
                    :aspect performance)
                :aspect state))
        :temporal (s10shi / 时
            :op1 (s10sj / 接受-01
                :ARG0 s10f
                :ARG1 (s10fw / 访问-01
                    :ARG0 (s10mt / 媒体)
                    :ARG1 s10f
                    :aspect performance)
                :temporal (s10d / date-entity :day 6)
                :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11sx / 宣布-01
    :ARG0 (s11and / and
        :op1 (s11zw / person
            :name (s11zwn / name :op1 "张维倩")
            :ARG1-of (have-org-role-92
                :ARG2 (s11dpp / political-party
                    :name (s11dppn / name :op1 "民主进步党"))
                :ARG3 (s11zz / 总召
                    :mod (s11dt2 / 党团))))
        :op2 (s11ys / 议员
            :quant 28
            :unit (s11wei / 位)))
    :ARG1 (s11x2 / and
        :op1 (s11cj / 捐出-01
            :ARG0 s11and
            :ARG1 (s11xy / 薪资
                :quant 2000
                :unit (s11yuan / 元)
                :mod (s11mei / 每))
            :aspect performance)
        :op2 (s11qq / 钱
            :quant 5.6
            :unit (s11wan / 万元)
            :mod (s11gong / 共)))
    :temporal (s11dt / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12cm / 对比-01
        :ARG0 (s12wr / person
            :name (s12wrn / name :op1 "王如意")
            :ARG1-of (have-org-role-92
                :ARG2 (s12gh / government-organization
                    :name (s12ghn / name :op1 "国会"))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12jw / 捐-01
            :ARG0 (s12zy2 / 职员
                :mod (s12qt2 / 全体)
                :part-of (s12jy / 议会
                    :mod (s12jx / 金门县)))
            :ARG1 (s12sw / 薪资
                :quant (s12yi1 / 一)
                :unit (s12ri / 日)
                :mod (s12sd / 所得))
            :aspect performance)
        :aspect performance)
    :op2 (s12c2 / 称-02
        :ARG0 s12wr
        :ARG1 (s12mod / have-mod-91
            :ARG1 (s12jq / 金额
                :quant 5.6
                :unit (s12wan / 万元))
            :ARG2 (s12ll / 离谱
                :degree intensifier)
            :aspect state)
        :aspect performance)
    :op3 (s12zy / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言-01
            :ARG0 s12wr
            :aspect performance)
        :temporal (s12hou / 后 :op1 s12fy)
        :aspect performance)
    :op4 (s12id / identity-91
        :ARG1 s12fy
        :ARG2 (s12lx / 勒索-00
            :mod (s12dd / 道德))
        :aspect state)
    :op5 (s12yy / 引用-01
        :ARG0 (s12wa / 网民)
        :ARG1 (s12yan / 言论
            :possessor (s12kwp / person
                :name (s12kwn / name :op1 "柯文哲")
                :ARG1-of (have-org-role-92
                    :ARG2 (s12ppy / political-party)
                    :ARG3 (s12zs / 主席))))
        :temporal (s12ren / 任内
            :op1 (s12mayor / 市长
                :mod (s12tp / city
                    :name (s12tpn / name :op1 "台北"))))
        :aspect performance)
    :op6 (s12pl / 批评-01
        :ARG0 s12wa
        :ARG1 (s12qtand / and
            :op1 (s12qt / 讨厌-01
                :ARG0 s12kwp
                :ARG1 (s12yu / 遇到-01
                    :ARG0 (s12ren2 / 人)
                    :ARG1 (s12zn / 灾难
                        :example (s12dz / 地震-01 :aspect performance))
                    :aspect habitual)
                :mod (s12zui / 最)
                :aspect state)
            :op2 (s12jj2 / 捐-01
                :ARG0 (s12ren3 / 人)
                :ARG1 (s12xin / 薪水
                    :quant (s12yi2 / 一)
                    :unit (s12gy / 个月))
                :aspect habitual)
            :op3 (s12tw / 贪污-01
                :ARG0 (s12wo / 我)
                :polarity -
                :aspect performance)
            :op4 (s12yo / have-91
                :ARG1 s12wo
                :ARG2 (s12qian / 钱
                    :mod (s12na / 那么)
                    :quant (s12duo / 多))
                :manner (s12zm / 怎么)
                :mode interrogative
                :aspect state))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13r / 称-02
    :ARG0 (s13zk / person
        :name (s13zkn / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13and / and
        :op1 (s13jj / 捐-01
            :ARG0 (s13ren / 人 :mod (s13mei / 每个))
            :ARG1 (s13dsh / 多少)
            :temporal (s13jie / 节骨眼
                :mod (s13zhe / 这)
                :mod (s13jz / 救灾-01 :aspect activity))
            :aspect habitual)
        :op2 (s13id / identity-91
            :ARG1 s13jj
            :ARG2 (s13xy / 心意
                :quant (s13yf / 一)
                :unit (s13fen / 份))
            :mod (s13du / 都)
            :aspect state)
        :op3 (s13wt / 问题
            :mod (s13dsh2 / 多少)
            :polarity -)
        :op4 (s13cc / have-concessive-condition-91
            :ARG1 (s13yi / 一心-00
                :ARG1 (s13ren2 / 人
                    :mod (s13zan / 咱)
                    :mod (s13tw2 / 台湾)
                    :mod (s13dj / 大家))
                :aspect state)
            :ARG2 (s13wu / and
                :op1 (s13wz / 物质)
                :op2 (s13jl / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :contained s1f)
        (s1f :overlap s1e)
        (document-creation-time :before s2r)
        (s2r :before s2gc)
        (s2r :overlap s2hp)
        (s2r :overlap s2da)
        (s2r :overlap s2hv)
        (s2r :overlap s2gc2)
        (s1f :overlap s2eq)
        (document-creation-time :before s3p)
        (s3e :contained s3p)
        (s1f :overlap s3e)
        (s3p :overlap s3id)
        (document-creation-time :before s4d)
        (s4d :overlap s4c)
        (s1f :overlap s4e)
        (s4c :overlap s4lm)
        (s4c :overlap s4sh2)
        (s4c :overlap s4lz2)
        (s4c :overlap s4sl2)
        (s4c :overlap s4dq)
        (s4c :overlap s4bd)
        (s4c :overlap s4sj)
        (s4c :overlap s4sx)
        (s4c :overlap s4hm)
        (document-creation-time :before s5sf)
        (s5sf :overlap s5fa)
        (s1f :overlap s5e)
        (s5sf :overlap s5tq)
        (s5sf :overlap s5tt2)
        (s5tt2 :after s5zr)
        (s5zr :overlap s5jd)
        (s5zr :overlap s5sy)
        (s5zr :overlap s5tq2)
        (document-creation-time :before s6c)
        (s6c :before s6y)
        (s1f :overlap s6e)
        (document-creation-time :before s7tq)
        (s7tq :contained s7f)
        (s7tq :contained s7e)
        (s7f :overlap s7dd)
        (present-reference :overlap s7id)
        (document-creation-time :before s7e2)
        (s7e2 :overlap s7d2)
        (document-creation-time :before s7d)
        (document-creation-time :before s8z)
        (document-creation-time :before s9t)
        (s9t :overlap s9s)
        (s9t :overlap s9w)
        (s9dt :contained s9t)
        (document-creation-time :before s10d)
        (s10d :contained s10sj)
        (document-creation-time :before s10fb)
        (s10fb :after s10bp)
        (s10bp :after s10rm)
        (s10rm :after s10sj)
        (s10sj :overlap s10fw)
        (s10sj :overlap s10bi)
        (s10bp :overlap s10sl)
        (s10bp :overlap s10id)
        (s10bi :overlap s10x1)
        (s10bi :overlap s10x2)
        (s10bi :overlap s10x3)
        (s10bi :overlap s10x4)
        (s10bi :overlap s10x5)
        (s10bi :overlap s10x8)
        (document-creation-time :before s11dt)
        (s11dt :contained s11sx)
        (s11sx :overlap s11cj)
        (document-creation-time :before s12cm)
        (s12cm :overlap s12c2)
        (s12c2 :overlap s12mod)
        (s12cm :overlap s12jw)
        (s12cm :overlap s12zy)
        (s12cm :overlap s12fy)
        (s12fy :after s12zy)
        (s12zy :overlap s12id)
        (s12cm :overlap s12yy)
        (s12cm :overlap s12pl)
        (s12pl :overlap s12qt)
        (s12pl :overlap s12yu)
        (s12pl :overlap s12jj2)
        (s12pl :overlap s12tw)
        (s12pl :overlap s12yo)
        (document-creation-time :before s13r)
        (s13r :overlap s13jj)
        (s13r :overlap s13id)
        (s13r :overlap s13cc)
        (s13r :overlap s13yi)
        (s13r :overlap s13jz))
    :modal ((root :modal author)
        (author :full-affirmative s1f)
        (author :full-affirmative s1e)
        (author :full-affirmative s2r)
        (author :full-affirmative s2gc)
        (author :full-affirmative s2hp)
        (author :full-affirmative s2da)
        (author :full-affirmative s2eq)
        (author :full-affirmative s2hv)
        (author :full-affirmative s2gc2)
        (author :full-affirmative s3p)
        (author :full-affirmative s3e)
        (author :full-affirmative s3id)
        (author :full-affirmative s4c)
        (author :full-affirmative s4e)
        (author :full-affirmative s4lm)
        (author :full-affirmative s4sh2)
        (author :full-affirmative s4lz2)
        (author :full-affirmative s4sl2)
        (author :full-affirmative s4dq)
        (author :full-affirmative s4bd)
        (author :full-affirmative s4sj)
        (author :full-affirmative s4sx)
        (author :full-affirmative s4hm)
        (author :full-affirmative s5sf)
        (author :full-affirmative s5fa)
        (author :full-affirmative s5e)
        (author :full-affirmative s5tq)
        (author :full-affirmative s5tt2)
        (author :full-affirmative s5zr)
        (author :full-affirmative s5jd)
        (author :full-affirmative s5sy)
        (author :full-affirmative s5tq2)
        (author :full-affirmative s6c)
        (author :full-affirmative s6y)
        (author :full-affirmative s6e)
        (author :full-affirmative s7f)
        (author :full-affirmative s7e)
        (author :full-affirmative s7dd)
        (author :full-affirmative s7id)
        (author :full-affirmative s7e2)
        (author :full-affirmative s7d2)
        (author :full-affirmative s8z)
        (author :full-affirmative s9t)
        (author :full-affirmative s9s)
        (author :full-affirmative s9w)
        (author :full-affirmative s10bp)
        (author :full-affirmative s10sl)
        (author :full-affirmative s10id)
        (author :full-affirmative s10fb)
        (author :full-affirmative s10rm)
        (author :full-affirmative s10bi)
        (author :full-affirmative s10sj)
        (author :full-affirmative s10fw)
        (author :full-affirmative s10x1)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x3)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x8)
        (author :full-affirmative s11sx)
        (author :full-affirmative s11cj)
        (author :full-affirmative s12cm)
        (author :full-affirmative s12jw)
        (author :full-affirmative s12c2)
        (author :full-affirmative s12mod)
        (author :full-affirmative s12fy)
        (author :full-affirmative s12zy)
        (author :full-affirmative s12id)
        (author :full-affirmative s12yy)
        (author :full-affirmative s12pl)
        (author :full-affirmative s12qt)
        (author :full-affirmative s12yu)
        (author :full-affirmative s12jj2)
        (author :full-negative s12tw)
        (author :full-affirmative s12yo)
        (author :full-affirmative s13r)
        (author :full-affirmative s13jj)
        (author :full-affirmative s13id)
        (author :full-affirmative s13cc)
        (author :full-affirmative s13yi)
        (author :full-affirmative s13jz))
    :coref ((s1e :same-event s2eq)
        (s2eq :same-event s3e)
        (s3e :same-event s4e)
        (s4e :same-event s5e)
        (s5e :same-event s6e)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1e / 发生-01
    :ARG1 (s1c / county
        :name (s1n / name :op1 "花莲"))
    :ARG0 (s1q / 地震-01
        :mod (s1x / 逆冲)
        :mod (s1o / 近海)
        :aspect performance)
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1pd / 上午) :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2d / 资料
        :mod (s2o / 观测-01
            :ARG0 (s2g / government-organization :name (s2gn / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2a / and
        :op1 (s2h / have-place-91
            :ARG1 (s2zx / 震中)
            :ARG2 (s2loc / location
                :direction (s2bei / 北) :quant 23.77 :unit (s2du / 度)
                :mod (s2loc2 / location :direction (s2dong / 东) :quant 121.66 :unit (s2du2 / 度)))
            :aspect state)
        :op2 (s2dz / 达到-01
            :ARG0 (s2zj / 震级 :possessor (s2dq1 / 地震 :mod (s2li / 里氏)))
            :ARG1 (s2ml / seismic-quantity :quant 7.2 :unit (s2ji / 级) :mod (s2mlx / ML))
            :aspect performance)
        :op3 (s2sd / identity-91
            :ARG1 (s2sdp / 深度 :possessor (s2zy / 震源))
            :ARG2 (s2dk / distance-quantity :quant 15.5 :unit (s2qi / 千米))
            :aspect state)
        :op4 (s2gc / 观测-01
            :ARG0 s2g
            :ARG1 (s2and2 / and
                :op1 (s2e1 / 地震 :mod (s2sc / seismic-quantity :quant 6 :unit (s2qq / 强)) :mod (s2zd / 最大))
                :op2 (s2e2 / 地震 :mod (s2mj / 麦加利) :mod (s2sc2 / seismic-quantity :quant 8 :unit (s2du3 / 度))))
            :place (s2pl / human-settlement :name (s2pn / name :op1 "和平" :op2 "村"))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3p / 发布-01
    :ARG0 (s3q / 台 :mod (s3qq / 全))
    :ARG1 (s3a / 警报 :quant 2 :unit (s3u / 则) :mod (s3g / 国家) :mod (s3j / 级))
    :temporal (s3qi / 期间 :op1 (s3eq / 地震-01 :aspect performance))
    :temporal (s3and / and
        :op1 (s3d1 / date-entity :dayperiod (s3am / 上午) :time "07:58:18")
        :op2 (s3d2 / date-entity :time "07:58:24"))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4c / 造成-01
        :ARG0 (s4eq / 地震-01 :mod (s4gai / 该) :mod (s4ci / 次) :aspect performance)
        :ARG1 (s4and / and
            :op1 (s4luo / 罹难-01 :ARG0 (s4rn / 人 :quant 17) :aspect performance)
            :op2 (s4sh / 受伤-01 :ARG0 (s4rn2 / 人 :quant 1155) :aspect performance)
            :op3 (s4liu / 留置-01 :ARG1 (s4rn3 / 人 :quant 37) :aspect performance)
            :op4 (s4sl / 失联-00 :ARG0 (s4rn4 / 人 :quant 2) :aspect performance))
        :place (s4tw / 台 :mod (s4qq / 全))
        :temporal (s4jz / 截至 :op1 (s4dt / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
        :aspect performance)
    :op2 (s4dao / 倒塌-01
        :ARG0 (s4fw / 房屋 :quant (s4du / 多) :unit (s4dong / 栋))
        :mod (s4bd / 倒)
        :aspect performance)
    :op3 (s4sf / 受到-01
        :ARG0 (s4jc / and
            :op1 (s4dl / 道路)
            :op2 (s4ql / 桥梁)
            :op3 (s4wsl / 流水线 :mod (s4ws / 维生))
            :op4 (s4xx / 学校)
            :op5 (s4jj / 基建))
        :ARG1 (s4sun / 损毁-01 :ARG1 s4jc :aspect performance)
        :aspect performance)
    :op4 (s4hm / have-mod-91
        :ARG1 (s4zq / 灾情 :place (s4td / 东部 :mod (s4tw2 / 台湾)))
        :ARG2 (s4yz / 严重 :mod (s4zui / 最))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5r / consecutive
    :op1 (s5t / 停驶-00
        :ARG1 (s5tr / and
            :op1 (s5bl / 线 :mod (s5tie / 台铁))
            :op2 (s5gt / 高铁)
            :op3 (s5jy / 系统 :mod (s5jw / 捷运) :quant (s5gg / 各)))
        :temporal (s5yd / 一度)
        :mod (s5qm / 全面)
        :cause (s5ca / 适逢-01
            :ARG0 (s5dz / 地震-01 :aspect performance)
            :ARG1 (s5tg / 时段 :mod (s5gf / 高峰 :mod (s5tq / 通勤)))
            :aspect performance)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5ye / 业者 :quant (s5dj / 多家) :mod (s5kr / 客运))
        :ARG1 (s5jj / and
            :op1 (s5jb / 接驳-00 :mod (s5lm / 临时))
            :op2 (s5sy / 疏运-00 :ARG1 (s5rc / 人潮 :mod (s5tq2 / 通勤))))
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横" :op2 "公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花" :op2 "公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花" :op2 "改")))
    :mod (s6j / 均)
    :cause (s6i / 影响-01
        :ARG0 (s6e / 地震-01 :aspect performance)
        :ARG1 s6a
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7e / 发生-01
        :ARG1 (s7tw / country :name (s7tn / name :op1 "台湾"))
        :ARG0 (s7q / 地震-01
            :mod (s7dd / 达到-01
                :ARG0 (s7gm / 规模)
                :ARG1 (s7al / at-least :op1 (s7sc / seismic-quantity :quant 7.0 :unit (s7ji / 级)))
                :aspect performance)
            :aspect performance)
        :mod (s7fq / frequency-quantity :quant 7 :unit (s7ci / 次))
        :temporal (s7tq / temporal-quantity :quant 50 :unit (s7nian / 年) :mod (s7gq / 过去))
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7q2 / 地震-01
            :mod (s7zj / 最近)
            :mod (s7dd2 / 达到-01
                :ARG0 (s7gm2 / 震级)
                :ARG1 (s7al2 / at-least :op1 (s7sc2 / seismic-quantity :quant 7.0 :unit (s7ji2 / 级)))
                :aspect performance)
            :aspect performance)
        :ARG2 (s7hc / earthquake
            :name (s7hn / name :op1 "恒春")
            :temporal (s7y / date-entity :year 2006)
            :aspect performance)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8c / 争议-01 :aspect activity)

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / person
            :name (s9pn / name :op1 "傅崐萁")
            :ARG1-of (s9ro / have-org-role-92
                :ARG2 (s9ly / political-organization :name (s9lyn / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9ti / 立法委员)))
        :ARG1 (s9zk / 状况 :mod (s9zz / 灾情) :possessor (s9zj / 自家))
        :ARG2 (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9dt / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9wj / 外宿-00
        :ARG0 s9p
        :companion (s9w / person
            :name (s9wn / name :op1 "徐榛蔚")
            :ARG1-of (s9hr / have-org-role-92
                :ARG2 (s9xl / government-organization :name (s9xln / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9xz / 县长))
            :ARG1-of (s9rel / have-rel-role-92 :ARG2 s9p :ARG4 (s9qi / 妻子)))
        :cause (s9sc / 散落-01
            :ARG0 (s9wu / 物品 :place (s9wz / 屋中))
            :ARG1 (s9yd / 地 :quant (s9y / 一))
            :aspect performance)
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / consecutive
    :op1 (s10bp / 批评-01
        :ARG0 (s10wy / 网友 :mod (s10dq / 大批))
        :ARG1 (s10and / and
            :op1 (s10sh / 收礼-01
                :ARG0 (s10fk / person :name (s10fkn / name :op1 "傅崐萁"))
                :mod (s10rs / 手软)
                :aspect performance)
            :op2 (s10iq / identity-91
                :ARG1 (s10it / thing :refer-person 3rd)
                :ARG2 (s10mj / 民脂民膏)
                :aspect state))
        :temporal (s10hh / 后 :op1 (s10fb / 发布-01
            :ARG1 (s10sp / 视频)
            :aspect performance))
        :aspect performance)
    :op2 (s10rm / 移除-00
        :ARG0 s10fk
        :ARG1 s10sp
        :temporal (s10sui / 随后)
        :aspect performance)
    :op3 (s10jj / and
        :op1 (s10jr / 接受-01
            :ARG0 s10fk
            :ARG1 (s10fw / 访问-01 :ARG0 (s10mt / 媒体) :ARG1 s10fk :aspect performance)
            :temporal (s10dd / date-entity :day 6)
            :aspect performance)
        :op2 (s10bo / 表示-01
            :ARG0 s10fk
            :ARG1 (s10qc / and
                :op1 (s10xf / 惜福-00 :ARG0 (s10wm / 我们) :aspect habitual)
                :op2 (s10xz / have-condition-91
                    :ARG1 (s10xi / 息灾-00 :ARG0 s10wm :aspect activity)
                    :ARG2 s10xf)
                :op3 (s10yy / have-cause-91
                    :ARG1 (s10ds / 祸延-00 :ARG0 (s10zi / 子孙) :aspect performance)
                    :ARG2 (s10bk / 造-01
                        :ARG0 s10wm
                        :ARG1 (s10kou / 口业 :mod (s10rw / 任何))
                        :aspect performance)))
            :aspect performance)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11r / 宣布-01
    :ARG0 (s11p / 议员 :quant 28 :unit (s11wei / 位)
        :ARG2-of (s11inc / include-91
            :ARG1 (s11zh / person
                :name (s11zn / name :op1 "张维倩")
                :ARG1-of (s11ho / have-org-role-92
                    :ARG2 (s11dt / political-party :name (s11dtn / name :op1 "民主" :op2 "进步" :op3 "党"))
                    :ARG3 (s11zc / 党团总召)))))
    :ARG1 (s11and / and
        :op1 (s11ca / 捐出-01
            :ARG0 s11p
            :ARG1 (s11sal / 薪资 :quant 2000 :unit (s11yuan / 元) :mod (s11mei / 每人))
            :aspect performance)
        :op2 (s11tot / 钱 :quant 5.6 :unit (s11wy / 万元) :mod (s11gg / 共)))
    :temporal (s11dd / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12r / consecutive
    :op1 (s12b / 对比-01
        :ARG0 (s12and / and
            :op1 (s12zk / person
                :name (s12zkn / name :op1 "张启楷")
                :ARG1-of (s12h1 / have-org-role-92
                    :ARG2 (s12pp / political-party :name (s12ppn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (s12lr / 立法委员)))
            :op2 (s12wr / person
                :name (s12wrn / name :op1 "王如意")
                :ARG1-of (s12h2 / have-org-role-92
                    :ARG2 (s12gv / government-organization :name (s12gvn / name :op1 "国会" :op2 "办公室"))
                    :ARG3 (s12zz / 主任))))
        :ARG1 (s12c / 捐出-01
            :ARG0 (s12jm / 职员 :mod (s12qq / 全体))
            :ARG1 (s12sl / 所得 :mod (s12rs / 薪资) :quant (s12yr / 一) :unit (s12ri / 日))
            :aspect performance)
        :aspect performance)
    :op2 (s12cj / 称-02
        :ARG0 s12zk
        :ARG1 (s12lx / have-mod-91
            :ARG1 (s12am / 金额 :quant 5.6 :unit (s12wy / 万元))
            :ARG2 (s12lp / 离谱 :degree intensifier)
            :aspect state)
        :aspect performance)
    :op3 (s12sx / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12id / identity-91
            :ARG1 (s12fy / 发言-01 :ARG0 s12zk :aspect performance)
            :ARG2 (s12dl / 勒索-00 :mod (s12dd / 道德))
            :aspect state)
        :temporal (s12hh / 后 :op1 s12fy)
        :aspect performance)
    :op4 (s12bp / 批评-01
        :ARG0 (s12wy / 网民)
        :ARG1 (s12ya / 言论
            :ARG0 (s12kw / person :name (s12kwn / name :op1 "柯文哲"))
            :ARG1 (s12qc / and
                :op1 (s12ly / 讨厌-01
                    :ARG0 s12kw
                    :ARG1 (s12yy / 遇到-01
                        :ARG0 s12kw
                        :ARG1 (s12zh / 灾难 :mod (s12dh / 地震)))
                    :mod (s12zu / 最)
                    :aspect state)
                :op2 (s12cn / have-condition-91
                    :ARG1 (s12jz / 捐出-01
                        :ARG0 s12kw
                        :ARG1 (s12xs / 薪水 :quant (s12yi / 一) :unit (s12yg / 个月))
                        :aspect performance)
                    :ARG2 s12yy)
                :op3 (s12tw / 贪污-01 :ARG0 (s12wo / 我) :polarity - :aspect performance)))
        :temporal (s12rn / 任内 :op1 (s12tn / 市长 :mod (s12tb / 台北市)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13r / 称-02
    :ARG0 (s13zk / person :name (s13zkn / name :op1 "张启楷") :mod (s13bj / 本人))
    :ARG1 (s13and / and
        :op1 (s13id / identity-91
            :ARG1 (s13jq / 捐出-01
                :ARG0 (s13rw / 人 :mod (s13mg / 每个))
                :ARG1 (s13dd / 多少)
                :aspect performance)
            :ARG2 (s13xx / 心意 :quant (s13yf / 一) :unit (s13fen / 份))
            :aspect state)
        :op2 (s13pp / 问题 :mod (s13dd2 / 多少) :polarity -)
        :op3 (s13mm / have-concessive-condition-91
            :ARG1 (s13yy / 一心-00
                :ARG1 (s13ta / person :refer-person incl :mod (s13tw / country :name (s13twn / name :op1 "台湾")))
                :aspect state)
            :ARG2 (s13wz / and :op1 (s13wl / 物质) :op2 (s13jl / 精神))))
    :temporal (s13jg / 节骨眼 :mod (s13zh / 这) :mod (s13jzg / 救灾-01 :aspect activity))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :contained s1e)
        (s1e :overlap s1q)
        (document-creation-time :before s2x)
        (s2x :overlap s2o)
        (s2x :overlap s2gc)
        (s2x :overlap s2dz)
        (s2x :overlap s2sd)
        (present-reference :overlap s2h)
        (document-creation-time :before s3eq)
        (s3eq :contained s3p)
        (s3p :overlap s3d1)
        (s3p :overlap s3d2)
        (document-creation-time :before s4dt)
        (s4dt :contained s4c)
        (s4c :overlap s4eq)
        (s4c :overlap s4luo)
        (s4c :overlap s4sh)
        (s4c :overlap s4liu)
        (s4c :overlap s4sl)
        (s4c :overlap s4dao)
        (s4c :overlap s4sf)
        (s4sf :overlap s4sun)
        (present-reference :overlap s4hm)
        (document-creation-time :before s5t)
        (s5t :after s5q)
        (s5t :overlap s5ca)
        (s5ca :overlap s5dz)
        (s5q :overlap s5sy)
        (s5q :overlap s5jb)
        (document-creation-time :before s6c)
        (s6c :overlap s6i)
        (s6i :overlap s6e)
        (document-creation-time :before s7tq)
        (s7tq :contained s7e)
        (s7e :overlap s7q)
        (s7q :overlap s7dd)
        (s7e :overlap s7id)
        (s7id :overlap s7q2)
        (s7q2 :overlap s7dd2)
        (document-creation-time :before s7y)
        (s7y :contained s7hc)
        (document-creation-time :before s8c)
        (document-creation-time :before s9dt)
        (s9dt :contained s9t)
        (s9t :overlap s9wj)
        (s9t :overlap s9sc)
        (document-creation-time :before s10dd)
        (s10dd :contained s10jr)
        (s10jr :before s10rm)
        (s10rm :before s10bp)
        (s10bp :before s10fb)
        (s10bp :overlap s10sh)
        (s10jr :overlap s10fw)
        (s10jr :overlap s10bo)
        (s10bo :overlap s10xf)
        (s10bo :overlap s10xi)
        (s10bo :overlap s10ds)
        (s10bo :overlap s10bk)
        (document-creation-time :before s11dd)
        (s11dd :contained s11r)
        (s11r :overlap s11ca)
        (document-creation-time :before s12b)
        (s12b :overlap s12c)
        (s12b :overlap s12cj)
        (s12b :overlap s12sx)
        (s12sx :overlap s12fy)
        (s12sx :overlap s12bp)
        (s12bp :overlap s12ly)
        (s12ly :overlap s12yy)
        (s12bp :overlap s12jz)
        (s12bp :overlap s12tw)
        (document-creation-time :before s13r)
        (s13r :overlap s13id)
        (s13id :overlap s13jq)
        (s13r :overlap s13jzg))
    :modal ((root :modal author)
        (author :full-affirmative s1e)
        (author :full-affirmative s1q)
        (author :full-affirmative s2x)
        (author :full-affirmative s2o)
        (author :full-affirmative s2h)
        (author :full-affirmative s2dz)
        (author :full-affirmative s2sd)
        (author :full-affirmative s2gc)
        (author :full-affirmative s3p)
        (author :full-affirmative s3eq)
        (author :full-affirmative s4c)
        (author :full-affirmative s4eq)
        (author :full-affirmative s4luo)
        (author :full-affirmative s4sh)
        (author :full-affirmative s4liu)
        (author :full-affirmative s4sl)
        (author :full-affirmative s4dao)
        (author :full-affirmative s4sf)
        (author :full-affirmative s4sun)
        (author :full-affirmative s4hm)
        (author :full-affirmative s5t)
        (author :full-affirmative s5ca)
        (author :full-affirmative s5dz)
        (author :full-affirmative s5q)
        (author :full-affirmative s5sy)
        (author :full-affirmative s5jb)
        (author :full-affirmative s6c)
        (author :full-affirmative s6i)
        (author :full-affirmative s6e)
        (author :full-affirmative s7e)
        (author :full-affirmative s7q)
        (author :full-affirmative s7dd)
        (author :full-affirmative s7id)
        (author :full-affirmative s7q2)
        (author :full-affirmative s7dd2)
        (author :full-affirmative s7hc)
        (author :full-affirmative s8c)
        (author :full-affirmative s9t)
        (author :full-affirmative s9wj)
        (author :full-affirmative s9sc)
        (author :full-affirmative s10bp)
        (author :full-affirmative s10fb)
        (author :full-affirmative s10rm)
        (author :full-affirmative s10sh)
        (author :full-affirmative s10jr)
        (author :full-affirmative s10fw)
        (author :full-affirmative s10bo)
        (author :full-affirmative s10xf)
        (author :full-affirmative s10xi)
        (author :full-affirmative s10ds)
        (author :full-affirmative s10bk)
        (author :full-affirmative s11r)
        (author :full-affirmative s11ca)
        (author :full-affirmative s12b)
        (author :full-affirmative s12c)
        (author :full-affirmative s12cj)
        (author :full-affirmative s12sx)
        (author :full-affirmative s12fy)
        (author :full-affirmative s12bp)
        (author :full-affirmative s12ly)
        (author :full-affirmative s12yy)
        (author :full-affirmative s12jz)
        (author :full-negative s12tw)
        (author :full-affirmative s13r)
        (author :full-affirmative s13id)
        (author :full-affirmative s13jq)
        (author :full-affirmative s13jzg))
    :coref ((s1q :same-event s3eq)
        (s3eq :same-event s4eq)
        (s4eq :same-event s5dz)
        (s5dz :same-event s6e)
        (s9p :same-entity s10fk)
        (s12zk :same-entity s13zk)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震-01; 地震-01 :aspect performance; 发生-01 :ARG1 近海; name :op1 "花莲"; country :part county; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; 震级 :mod 地震; 地震; 达到-01 :aspect state; and :op3 identity-91; identity-91; identity-91 :ARG1 深度; 深度 :possessor 震源; identity-91 :ARG2 distance-quantity; 显示-01 :aspect state; and :op2 观测 ... (37 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect performance; have-place-91 :aspect state; 地震-01 :part 震级; 地震-01; 地震-01 :aspect performance; seismic-quantity :scale ML; ML; 达到-01 :aspect performance; and :op3 have-mod-91; have-mod-91; have-mod-91 :ARG1 深度 ... (22 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 期间 :op1 地震; 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24 ... (1 more)
  you have, the gold does not: and :op1 发布-01; 发布-01 :ARG0 台湾; 台湾; 台湾 :mod 全; 全; 警报 :mod 级; 级; 级 :mod 国家; 国家; 发布-01 :mod 共; 共; 期间 :op1 地震-01; 地震-01; 地震-01 :aspect performance ... (10 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; and :op1 罹难-01; 罹难-01 :ARG1 人; and :op2 受伤-01; 受伤-01 :ARG1 人; and :op3 留置-01; and :op4 失联-01 ... (29 more)
  you have, the gold does not: and :op1 造成-01; 造成-01 :ARG0 地震-01; 地震-01; 地震-01 :mod 该; 该; 地震-01 :aspect performance; and :op1 人; 罹难-01 :ARG0 人; and :op2 人; 受伤-01 :ARG0 人; and :op3 人; and :op4 人; 失联-00 :ARG0 人; 失联-00 ... (30 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 业者 :quant 多家; 多家; 接驳-01 :ARG1 人潮; 人潮 :mod 通勤; 通勤; and :op2 疏运; 疏运 ... (12 more)
  you have, the gold does not: and :op1 适逢-01; 适逢-01 :ARG0 时; 发生-01 :ARG0 地震-01; 地震-01; 地震-01 :aspect performance; 发生-01 :aspect performance; 时段 :mod 通勤-01; 通勤-01; 通勤-01 :aspect habitual; 适逢-01 :aspect performance; and :op2 停驶-00; 停驶-00; 停驶-00 :ARG1 and; 停驶-00 :mod 一度 ... (16 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: name :op1 "中横公路"; name :op1 "苏花公路"; 影响-01 :ARG0 地震; 地震
  you have, the gold does not: name :op1 "中横"; name :op2 "公路"; name :op1 "苏花"; name :op2 "公路"; 影响-01 :ARG0 地震-01; 地震-01; 地震-01 :aspect performance; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 发生-01 :place region; region; region :name name; name :op1 "台湾"; 发生-01 :temporal 过去50年间; 过去50年间; identity-91 :ARG1 地震; 地震; 地震 :mod 最近; 地震 :unit 次 ... (7 more)
  you have, the gold does not: 发生-01 :ARG0 地震-01; 地震-01; 地震-01 :mod 达到-01; 达到-01; 达到-01 :ARG0 震级; 震级; 地震-01 :part 震级; 达到-01 :ARG1 seismic-quantity; seismic-quantity :mod 以上; 达到-01 :aspect state; 地震-01 :aspect performance; 发生-01 :ARG1 台湾; 台湾; 发生-01 :mod 共 ... (24 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county ... (32 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :ARG0 person; person; person :name name; None :ARG1 person; None; None :ARG2 political-party; name :op1 "中国国民党"; None :ARG3 立法委员; 立法委员; None :ARG1 person; None :ARG2 county; None :ARG3 县长 ... (29 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 收礼-01 :aspect performance; consecutive :op2 移除-01; 移除-01; 移除-01 :ARG0 individual-person; individual-person ... (38 more)
  you have, the gold does not: 网友 :quant 大批; 大批; 收礼-01 :ARG0 person; person :refer-person 3rd; 收礼-01 :mod 手软; 收礼-01 :aspect habitual; identity-91 :ARG1 person; identity-91 :aspect state; consecutive :op2 移除-00; 移除-00; 移除-00 :ARG0 person; 移除-00 :ARG1 视频; 移除-00 :aspect performance; 表示-01 :ARG0 person ... (25 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party; political-organization; political-organization :name name; name ... (16 more)
  you have, the gold does not: 宣布-01 :ARG0 and; and; and :op1 person; None :ARG1 person; None; None :ARG2 political-party; name :op1 "民主进步党"; None :ARG3 总召; 总召 :mod 党团; and :op2 议员; 议员 :unit 位; 位; 宣布-01 :ARG1 and; and ... (15 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "台湾"; name :op2 "民众"; name :op3 "党" ... (81 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 person; None :ARG1 person; None; None :ARG2 government-organization; None :ARG3 主任; 主任; None :ARG1 person; None :ARG2 political-party; political-party; None :ARG3 主席; 主席; 对比-01 :ARG1 捐-01 ... (71 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 节骨眼 :op1 救灾; 救灾; 是-01 :ARG2 心意; 心意 :quant 1; 是-01 :aspect state; and :op2 have-91 ... (9 more)
  you have, the gold does not: and :op1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 节骨眼 :mod 这; 这; 节骨眼 :mod 救灾-01; 救灾-01; 救灾-01 :aspect activity; 捐-01 :aspect habitual; and :op2 identity-91; identity-91; identity-91 :ARG1 捐-01 ... (25 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)) ... (53 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (发生-01(s1) :overlap 地震-01(s1)); (author :full-affirmative 地震-01(s1)); (显示-01(s2) :before 观测-01(s2)); (显示-01(s2) :overlap have-place-91(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap have-mod-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (发生-01(s1) :overlap 地震-01(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative have-place-91(s2)); (author :full-affirmative 地震-01(s2)); (author :full-affirmative have-mod-91(s2)); (author :full-affirmative 观测-01(s2)); (地震-01(s1) :same-event 地震-01(s2)); (document-creation-time :before 发布-01(s3)); (地震-01(s3) :contained 发布-01(s3)); (发生-01(s1) :overlap 地震-01(s3)); (发布-01(s3) :overlap identity-91(s3)); (author :full-affirmative 地震-01(s3)); (author :full-affirmative identity-91(s3)); (地震-01(s2) :same-event 地震-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (发生-01(s1) :overlap 地震-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)) ... (103 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 发生-01 :place 近海; county :part 近海; name :op1 "台湾"; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG1 county; name :op1 "花莲"; 发生-01 :ARG0 地震-01; 地震-01 :mod 近海; 地震-01 :aspect performance; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; have-place-91 :ARG2 and; and; and :op1 location; and :op2 location; 震级 :mod 里氏; 震级 :mod 地震; 达到-01 :aspect state; 显示-01 :aspect state; and :op2 观测; 观测 ... (37 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect performance; have-place-91 :ARG2 location; location :mod location; have-place-91 :aspect state; 震级 :possessor 地震; 地震 :mod 里氏; seismic-quantity :mod ML; ML; 达到-01 :aspect performance; identity-91 :aspect state; and :op4 观测-01 ... (19 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 期间 :op1 地震; 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24 ... (1 more)
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 警报 :mod 国家; 国家; 警报 :mod 级; 级; 期间 :op1 地震-01; 地震-01; 地震-01 :aspect performance; 发布-01 :temporal and; date-entity :dayperiod 上午; 上午 ... (2 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance ... (27 more)
  you have, the gold does not: and :op1 造成-01; 造成-01 :ARG0 地震-01; 地震-01; 地震-01 :mod 该; 该; 地震-01 :mod 次; 次; 地震-01 :aspect performance; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op4 失联-00; 失联-00; 失联-00 :ARG0 人; 失联-00 :aspect performance ... (30 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; 系统 :mod 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01 ... (20 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; and :op1 线; 线; 线 :mod 台铁; 台铁; 系统 :quant 各; 停驶-00 :temporal 一度; 停驶-00 :mod 全面; 停驶-00 :cause 适逢-01; 适逢-01 :ARG0 地震-01; 地震-01 ... (11 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: name :op1 "中横公路"; name :op1 "苏花公路"; name :op1 "苏花改"; 影响-01 :ARG0 地震; 地震
  you have, the gold does not: name :op1 "中横"; name :op2 "公路"; name :op1 "苏花"; name :op2 "公路"; name :op1 "苏花"; name :op2 "改"; 影响-01 :ARG0 地震-01; 地震-01; 地震-01 :aspect performance; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 以上; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; identity-91 :ARG1 地震; 地震; 地震 :mod 最近; 地震 :unit 次 ... (7 more)
  you have, the gold does not: 发生-01 :ARG1 country; country; country :name name; 发生-01 :ARG0 地震-01; 地震-01; 地震-01 :mod 达到-01; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 seismic-quantity; seismic-quantity :unit 级; 级 ... (24 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect activity
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county ... (33 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG3 立法委员; 立法委员; 状况 :possessor 自家; 自家 ... (33 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; identity-91 :mod 都; 都; consecutive :op2 移除-01; 移除-01; 移除-01 :ARG0 individual-person ... (43 more)
  you have, the gold does not: 网友 :mod 大批; 大批; 收礼-01 :ARG0 person; 收礼-01 :mod 手软; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; identity-91 :aspect state; consecutive :op2 移除-00; 移除-00; 移除-00 :ARG0 person; 移除-00 :ARG1 视频; 移除-00 :temporal 随后; 随后 ... (29 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name; name :op1 "议会"; political-organization :possessor city ... (13 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; have-org-role-92 :ARG3 党团总召; 党团总召; 宣布-01 :ARG1 and; and; and :op1 捐出-01; 捐出-01 :ARG0 议员 ... (12 more)
Sentence 12: your graph is missing or cannot be read.
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 救灾; 是-01 :ARG2 心意; 心意 :quant 1 ... (11 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐出-01; 捐出-01; 捐出-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐出-01 :ARG1 多少; 捐出-01 :aspect performance; identity-91 :ARG2 心意; 心意 :quant 一; 一; identity-91 :aspect state ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)) ... (70 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (发生-01(s1) :overlap 地震-01(s1)); (author :full-affirmative 地震-01(s1)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (present-reference :overlap have-place-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative have-place-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (document-creation-time :before 地震-01(s3)); (地震-01(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap date-entity(s3)); (发布-01(s3) :overlap date-entity(s3)); (author :full-affirmative 地震-01(s3)); (地震-01(s1) :same-event 地震-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 造成-01(s4)); (造成-01(s4) :overlap 地震-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 受到-01(s4)) ... (92 more)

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
