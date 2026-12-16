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
- Predicates: look up every verb with propbank_lookup and use the sense it has. For example: 空袭-01, 停产-01, 中止-01, 援助-01, 刻有-01 (ARG1 = the thing carved on, ARG2 = what is carved), 身亡-01 (ARG0 = the one who dies), 发生-01 (ARG0 = the event that happens), 致使-01. Use `-00` only when the lookup finds nothing. Keep the word as segmented: 刻有-01, not 刻-01; 头戴-01, not 戴-01.
- Event nouns are given predicate senses when they denote actions: 援助-01, 救援-01, 行动-01, 裁决-01, 空袭-01, 发言-01. Nominalized events get `:aspect` and modal triples too.
- Copula 是 with a nominal predicate becomes `identity-91` (ARG1 subject, ARG2 predicate noun), never `be-01`. "X 是 为了 Y" becomes `(identity-91 :ARG1 X :purpose Y)`. An adjective predicate gives the adjective as its own predicate or `have-mod-91`.
- Existential/possessive 有: "处所 有 X" is `exist-91` (ARG1 the location, ARG2 the theme) or 有-03. "X 有/存在 Y" for ownership or parts is `have-91` (ARG1 possessor, ARG2 possessum). Don't use 存在-01 with the possessor as ARG0.
- Numbers with classifiers or units: put them straight on the noun, `(金币 :quant 3 :unit (美元))`, `(人员 :quant 173 :unit (名))`, `(货车 :quant 1 :unit (辆))`. Do not wrap them in monetary-quantity or person. Use distance-quantity, temporal-quantity and seismic-quantity only for real measures (15.5 千米, 数十 秒钟), with the Chinese unit word. Write 约 N as `(约 :op1 N)`. Keep demonstrative + classifier as two nodes: 这种 is `:mod (这) :unit (种)`.
- Relative time words become a node with `:op1`, attached by `:temporal`:
  - "X 后" is `:temporal (后 :op1 X)`.
  - "X 时" is `(时 :op1 X)`.
  - "截至 date" is `(截至 :op1 date-entity)`.
  - "事发前3天" is `(temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - "两年后" is `(后 :op1 (两年))`.
  - Do not resolve relative times to computed dates (次年 stays 次年, not 1890).
  - Keep adverbs as `:mod`/`:temporal` nodes: 立刻, 已, 原本, 最终, 只能, 再也, 随后, 此后, 今后, 一度, 全面.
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
- Quoted or reported speech: the content is the ARG1 of the speech verb (称-02, 表示-01, 指出-01, 写道-01). Annotate the quoted clauses fully (negation, imperative `:mode`, conditionals with `have-condition-91`). Don't collapse quoted clauses into noun nodes.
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
- Coreference: keep it selective. Link only clear repeated mentions of the same entity or event (the same coin type across sentences, the same attack), e.g. `(s1x :same-event s2x2)`. Chain each pair from the earlier to the later mention. Don't link entities that are merely of the same type or name across every sentence.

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
(s1i / identity-91
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1m / 美元)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / person
                :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                :ARG1-of (s1h / have-org-role-92
                    :ARG2 (s1g / government-organization
                        :name (s1n2 / name :op1 "铸币局")
                        :mod (s1co / country :name (s1n3 / name :op1 "美国")))
                    :ARG3 (s1r / 雕刻师 :mod (s1x / 首席))))
            :aspect performance)
        :ARG0-of (s1ac / 获得-01
            :ARG1 (s1a / 授权-01
                :temporal (s1dt / date-entity :year 1853 :month 2 :day 21))
            :aspect performance)
        :ARG1-of (s1pr / 生产-01
            :temporal (s1iv / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect performance))
    :ARG2 (s1k / 金币 :mod (s1yi / 一) :unit (s1z / 种))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2and0 / and
    :op1 (s2c / 刻有-01
        :ARG1 (s2coin / 硬币 :part (s2f / 正面))
        :ARG2 (s2h / 头像
            :mod (s2g / 女神 :mod (自由)
                :ARG0-of (s2w / 头戴-01
                    :ARG1 (s2hd / 头饰
                        :mod (s2pr / 公主 :mod (s2ap / 原住民 :mod (美洲))))
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2b / 中间 :part-of (s2bk / 背面))
        :ARG2 (s2and / and :op1 (s2mv / 面值) :op2 (s2nf / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2zh / 周围)
        :ARG2 (s2hw / 花环
            :ARG0-of (s2zz / 组成-01
                :ARG1 (s2and2 / and :op1 (s2c1 / 玉米) :op2 (s2c2 / 小麦) :op3 (s2c3 / 棉花) :op4 (s2c4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-02
    :ARG0 (s3c / government-organization :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3co / 硬币 :mod (银质) :quant 3 :unit (美分))
        :aspect performance)
    :temporal (s3dt / date-entity :year 1851)
    :purpose (s3nd / 需要-01
        :polarity -
        :mod (再)
        :ARG0 (s3p / 人)
        :ARG1 (s3u / 使用-01
            :ARG0 s3p
            :ARG1 (s3fb / 分币 :mod (铜质) :mod (不得人心 :mod (很)))
            :aspect habitual)
        :temporal (s3sh / 时 :op1 (s3b / 购买-01
            :ARG0 s3p
            :ARG1 (s3st / 邮票 :quant 3 :unit (美分))
            :temporal (s3jh / 今后)
            :aspect habitual))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4p / 通过-01
    :ARG0 (s4c / government-organization :name (s4n / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-02
            :ARG2 (s4fa / 发行-01
                :ARG1 (s4co / 金币 :quant 3 :unit (美元))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后 :op1 (s4y / 两年))
    :mod (又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 认为-01
    :ARG0 (s5src / 来源 :mod (部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币 :mod (这) :unit (种))
        :purpose (s5f / 方便-02
            :ARG0 s5c
            :ARG1 (s5b / 购买-01
                :ARG0 (s5p / 人)
                :ARG1 (s5st / 邮票)
                :mod (大量)
                :aspect habitual)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6p / 想-04
    :ARG0 (s6pe / person :name (s6n / name :op1 "朗埃克"))
    :temporal (s6sh / 时 :op1 (s6d / 设计-01
        :ARG0 s6pe
        :ARG1 (s6co / 金币)
        :aspect performance))
    :ARG1 (s6m / 办法 :mod (多种)
        :purpose (s6e / 确保-01
            :ARG0 s6m
            :ARG1 (s6h / have-91
                :ARG1 (s6an / and :op1 (s6xb / 新币) :op2 (s6co2 / 金币 :quant 2.5 :unit (美元)))
                :ARG2 (s6df / 区别 :mod (显著))
                :aspect state)
            :manner (s6and2 / and
                :op1 (s6hw / have-mod-91
                    :ARG1 (s6pt / 坯饼 :ARG1-of (s6ad / 采用-01 :ARG0 s6pe :aspect performance))
                    :ARG2 (s6th / 薄 :mod (更))
                    :aspect state)
                :op2 (s6hm / have-mod-91
                    :ARG1 (s6pic / 图案 :ARG1-of (s6dj / 设计-01 :ARG0 s6pe :aspect performance))
                    :ARG2 (s6bd / 别具一格 :mod (也))
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (more-than :op1 (s7c / 金币 :quant 100000 :unit (枚)))
        :temporal (s7y / 年
            :ord (ordinal-entity :value 1)
            :mod (后 :op1 (s7q / 投产-01 :ARG1 s7c :aspect performance)))
        :aspect performance)
    :ARG2 (s7h / have-mod-91
        :ARG1 (s7bu / 程度 :mod (s7lt / 流通-01 :ARG0 s7c :aspect state))
        :ARG2 (s7lim / 有限 :mod (非常))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8ac / 接受-01
            :ARG0 (s8loc / 地区 :mod (部分) :mod (西岸)
                :part-of (s8us0 / country :name (s8n0 / name :op1 "美国")))
            :ARG1 (s8pm / 纸币)
            :polarity -
            :aspect habitual)
        :op2 (s8us / 使用-01
            :ARG0 s8loc
            :ARG1 (and :op1 (s8gd / 金币) :op2 (s8yb / 银币))
            :mod (只能)
            :aspect habitual))
    :ARG2 (s8and / and
        :op1 (s8h / 不同-01
            :ARG0 (s8q / 情况 :possessor (s8dz / 东部))
            :mod (截然)
            :aspect state)
        :op2 (s8see / 见-01
            :ARG1 (s8c / 金币 :quant 3 :unit (美元))
            :place (s8tr / 交易-01 :mod (商品) :place s8dz)
            :mod (基本上)
            :mod (难得)
            :temporal (s8hh / 后 :op1 (s8ch / 陷入-01
                :ARG0 (s8jj / 经济)
                :ARG1 (s8dd / 动荡)
                :cause (s8bf / 爆发-01 :ARG1 (s8nz / 内战))
                :aspect performance))
            :aspect habitual)
        :op3 (s8out / 出现-01
            :ARG1 (s8lt / 流通-01 :mod (大范围) :aspect state)
            :polarity -
            :mod (再也)
            :temporal (s8after / 此后)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9and / and
    :op1 (s9s / 停产-01
        :ARG0 (s9c / 金币 :quant 3 :unit (美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization :name (s9n / name :op1 "国会"))
        :ARG1 (s9ax / 授权-01
            :ARG1 (s9fx / 发行-01 :ARG1 s9c :aspect performance)
            :aspect performance)
        :temporal (s9nx / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10coin / 硬币 :mod (这) :unit (种))
            :ARG2 (s10vs / 版本 :mod (年份) :mod (多种))
            :aspect state)
        :op2 (s10m / have-mod-91
            :ARG1 (s10xl / 铸造量 :possessor (s10vx / 版本 :mod (许多)))
            :ARG2 (s10sh / 少 :mod (很))
            :mod (都)
            :aspect state))
    :ARG2 (s10and / and
        :op1 (s10id / identity-91
            :ARG1 (s10pz / 品种 :mod (罕见) :mod (最为))
            :ARG2 (s10ver / 版
                :name (s10nm / name :op1 "1870-S")
                :ARG1-of (s10dz / 打造-01
                    :ARG0 (s10mint / government-organization
                        :name (s10nn / name :op1 "铸币局")
                        :mod (s10sf / city :name (s10nf / name :op1 "旧金山")))
                    :temporal (s10y / date-entity :year 1870)
                    :aspect performance))
            :aspect state)
        :op2 (s10cf / 确认-01
            :ARG1 (s10ex / 存在-01
                :ARG1 s10ver
                :mod (仅))
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :contained s1a)
               (s1dt :contained s1ac)
               (s1a :before s1d)
               (s1a :after s1pr)
               (document-creation-time :before s1iv)
               (s1iv :contained s1pr)
               (present-reference :overlap s1i)
               (present-reference :overlap s2c)
               (s2c :overlap s2w)
               (present-reference :overlap s2i)
               (present-reference :overlap s2e)
               (s2e :overlap s2zz)
               (document-creation-time :before s3dt)
               (s3dt :contained s3a)
               (s3a :after s3f)
               (future-reference :overlap s3jh)
               (s3jh :contained s3b)
               (s3jh :contained s3nd)
               (future-reference :overlap s3sh)
               (s3nd :overlap s3u)
               (s3dt :before s4h)
               (s4h :overlap s4p)
               (s4p :overlap s4a)
               (s4a :after s4fa)
               (present-reference :overlap s5a)
               (s5a :overlap s5i)
               (s5i :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6sh)
               (s6sh :overlap s6p)
               (s6sh :overlap s6d)
               (s6p :after s6e)
               (s6e :overlap s6h)
               (s6sh :overlap s6ad)
               (s6sh :overlap s6dj)
               (present-reference :overlap s6hw)
               (present-reference :overlap s6hm)
               (document-creation-time :before s7y)
               (s7y :contained s7o)
               (s7q :before s7y)
               (present-reference :overlap s7lt)
               (present-reference :overlap s7h)
               (document-creation-time :before s8bf)
               (s8bf :after s8ch)
               (s8ch :before s8hh)
               (s8hh :overlap s8see)
               (present-reference :overlap s8ac)
               (s8ac :overlap s8us)
               (present-reference :overlap s8h)
               (s8see :before s8after)
               (s8after :overlap s8out)
               (s8out :overlap s8lt)
               (document-creation-time :before s9d)
               (s9d :contained s9s)
               (s9d :before s9nx)
               (s9nx :contained s9z)
               (s9z :before s9ax)
               (s9ax :overlap s9fx)
               (document-creation-time :before s10y)
               (s10y :contained s10dz)
               (present-reference :overlap s10h)
               (present-reference :overlap s10m)
               (present-reference :overlap s10id)
               (present-reference :overlap s10cf)
               (s10cf :overlap s10ex))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1ac)
            (author :full-affirmative s1a)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2c)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2w)
            (author :full-affirmative s2zz)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3nd)
            (author :full-affirmative s3u)
            (author :full-affirmative s3b)
            (author :full-affirmative s4p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4fa)
            (author :full-affirmative s5a)
            (author :full-affirmative s5i)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6p)
            (author :full-affirmative s6d)
            (author :full-affirmative s6e)
            (author :full-affirmative s6h)
            (author :full-affirmative s6ad)
            (author :full-affirmative s6dj)
            (author :full-affirmative s6hw)
            (author :full-affirmative s6hm)
            (author :full-affirmative s7o)
            (author :full-affirmative s7q)
            (author :full-affirmative s7h)
            (author :full-affirmative s7lt)
            (author :full-negative s8ac)
            (author :full-affirmative s8us)
            (author :full-affirmative s8h)
            (author :full-affirmative s8ch)
            (author :partial-negative s8see)
            (author :full-negative s8out)
            (author :full-negative s8lt)
            (author :full-affirmative s9s)
            (author :full-affirmative s9z)
            (author :full-affirmative s9fx)
            (author :full-affirmative s9ax)
            (author :full-affirmative s10h)
            (author :full-affirmative s10m)
            (author :full-affirmative s10id)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10cf)
            (author :full-affirmative s10ex))
    :coref ((s1p :same-entity s6pe)
            (s1c :same-entity s2coin)
            (s2coin :same-entity s4co)
            (s4co :same-entity s5c)
            (s5c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10coin)
            (s1d :same-event s6d)
            (s4a :same-event s9ax)
            (s4fa :same-event s9fx)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1y / 美元)
        :ARG1-of (s1d / 设计-00
            :ARG0 (s1p / person
                :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                :ARG1-of (s1o / have-org-role-92
                    :ARG2 (s1m / government-organization
                        :name (s1mn / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1r / 首席雕刻师)))
            :aspect performance)
        :ARG1-of (s1a / 授权-00
            :temporal (s1d1 / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1g / 生产-00
            :temporal (s1dr / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect performance))
    :ARG2 (s1g2 / 金币 :quant 1 :unit (s1z / 种))
    :aspect state)

# ::snt 2
# sentence level graph:
(and
    :op1 (s2k / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2h / 头像
            :mod (s2l / 女神
                :mod 自由
                :ARG0-of (s2hd / 头戴-01
                    :ARG1 (s2t / 头饰
                        :mod (s2pr / 公主
                            :mod (s2yz / 原住民 :mod 美洲)))
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2z / 中间
            :part-of (s2b / 背面
                :part-of s2c))
        :ARG2 (and :op1 面值 :op2 年份)
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2s / 周围)
        :ARG2 (s2hw / 花环
            :ARG1-of (s2zc / 组成-00
                :material (and :op1 玉米 :op2 小麦 :op3 棉花 :op4 烟草)
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-00
    :ARG0 (s3g / government-organization
        :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3i / 发行-00
        :ARG1 (s3c / 硬币 :mod 银质 :quant 3 :unit (美分))
        :purpose (s3n / 需要-00
            :ARG0 (s3p / person :refer-number plural)
            :ARG1 (s3u / 使用-00
                :ARG0 s3p
                :ARG1 (s3f / 分币
                    :mod 铜质
                    :ARG1-of (have-mod-91
                        :ARG2 (s3b / 不得人心 :degree intensifier)))
                :aspect habitual)
            :polarity -
            :temporal (s3t / 时
                :op1 (s3by / 购买-00
                    :ARG0 s3p
                    :ARG1 (s3e / 邮票 :quant 3 :unit (美分))
                    :temporal 今后
                    :aspect habitual))
            :aspect state)
        :aspect endeavor)
    :temporal (s3d / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 通过-00
    :ARG0 (s4g / government-organization
        :name (s4gn / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4au / 授权-00
            :ARG1 (s4i / 发行-00
                :ARG1 (s4c / 金币 :quant 3 :unit (美元))
                :aspect performance)
            :aspect performance))
    :temporal (后 :op1 两年)
    :mod 又
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5c / 认为-00
    :ARG0 (s5s / 来源 :mod 部分)
    :ARG1 (s5i / identity-91
        :ARG1 (s5g / 金币 :mod 这 :unit 种)
        :purpose (s5f / 方便-00
            :ARG1 (s5b / 购买-00
                :ARG0 (s5pp / person :refer-number plural)
                :ARG1 (s5e / 邮票)
                :mod 大量
                :aspect activity)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-00
    :ARG0 (s6p / person :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6a / 办法
        :mod 多种
        :purpose (s6e / 确保-00
            :ARG1 (s6h / have-91
                :ARG1 (and :op1 新币 :op2 (金币 :quant 2.5 :unit (美元)))
                :ARG2 (区别 :mod 显著))
            :aspect state)
        :example (and
            :op1 (s6y / 采用-00
                :ARG1 (坯饼 :ARG1-of (have-mod-91 :ARG2 (薄 :degree intensifier)))
                :aspect performance)
            :op2 (s6hm / have-mod-91
                :ARG1 (图案 :ARG1-of (s6dd / 设计-00
                    :ARG0 s6p
                    :aspect performance))
                :ARG2 别具一格)))
    :temporal (时 :op1 (s6d / 设计-00
        :ARG0 s6p
        :ARG1 (s6c / 金币)
        :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(but-91
    :ARG1 (s7x / 出产-00
        :ARG1 (s7e / 枚 :quant (s7m / more-than :op1 100000))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :mod (后 :op1 (s7t / 投产-00
                :ARG1 (s7c / 金币)
                :aspect performance)))
        :mod 就
        :aspect performance)
    :ARG2 (have-mod-91
        :ARG1 (程度 :ARG1-of (s7l / 流通-00
            :ARG1 s7c
            :aspect state))
        :ARG2 (有限 :degree intensifier)))

# ::snt 8
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s8a / 接受-00
            :polarity -
            :ARG0 (s8d / 地区
                :mod 部分
                :mod 西岸
                :part-of (s8c / country
                    :name (s8cn / name :op1 "美国")))
            :ARG1 纸币
            :aspect state)
        :op2 (s8u / 使用-00
            :ARG0 s8d
            :ARG1 (and :op1 (s8g / 金币) :op2 银币)
            :mod 只能
            :aspect state))
    :ARG2 (and
        :op1 (s8hm / have-mod-91
            :ARG1 (情况 :mod 东部)
            :ARG2 (不同 :degree intensifier)
            :aspect state)
        :op2 (s8o / 一见-00
            :ARG1 (s8h / 金币 :quant 3 :unit (美元))
            :place (交易-00 :ARG1 商品 :mod 东部)
            :temporal (后 :op1 (s8f / 陷入-00
                :ARG1 经济
                :goal 动荡
                :cause (s8b / 爆发-00 :ARG1 内战)
                :aspect performance))
            :mod 基本上
            :mod 难得
            :aspect state)
        :op3 (s8x / 出现-00
            :polarity -
            :ARG1 (s8l / 流通-00 :mod 大范围 :aspect state)
            :temporal 此后
            :mod 再也
            :aspect performance)))

# ::snt 9
# sentence level graph:
(and
    :op1 (s9p / 停产-01
        :ARG1 (s9c / 金币 :quant 3 :unit (美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "国会"))
        :ARG1 (s9a / 授权-00
            :ARG1 (s9i / 发行-00
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal 次年
        :aspect performance))

# ::snt 10
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s10h / have-91
            :ARG1 (s10k / 硬币 :mod 这 :unit 种)
            :ARG2 (版本 :mod 年份 :mod 多种)
            :aspect state)
        :op2 (s10m / have-mod-91
            :ARG1 (铸造量 :possessor (版本 :mod 许多))
            :ARG2 (少 :degree intensifier)
            :aspect state))
    :ARG2 (and
        :op1 (s10i / identity-91
            :ARG1 (品种 :ARG1-of (have-mod-91
                :ARG2 (罕见 :degree intensifier)))
            :ARG2 (版 :mod (string-entity :value "1870-S")
                :ARG1-of (s10b / 打造-00
                    :ARG0 (s10g / government-organization
                        :name (s10gn / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10d / date-entity :year 1870)
                    :aspect performance))
            :aspect state)
        :op2 (s10c / 确认-00
            :ARG1 (枚 :quant 1 :unit (枚) :mod 仅)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d1)
               (s1d1 :contained s1a)
               (s1a :after s1g)
               (s1a :before s1d)
               (document-creation-time :before s1dr)
               (s1dr :contained s1g)
               (present-reference :overlap s1i)
               (present-reference :overlap s2k)
               (present-reference :overlap s2hd)
               (present-reference :overlap s2i)
               (present-reference :overlap s2e)
               (present-reference :overlap s2zc)
               (document-creation-time :before s3d)
               (s3d :contained s3a)
               (s3a :after s3i)
               (s3a :after s3n)
               (s3n :after s3u)
               (future-reference :overlap s3by)
               (document-creation-time :before s4a)
               (s3a :after s4a)
               (s4a :overlap s4au)
               (s4au :overlap s4i)
               (document-creation-time :before s5c)
               (present-reference :overlap s5i)
               (present-reference :overlap s5f)
               (future-reference :overlap s5b)
               (document-creation-time :before s6x)
               (s6x :overlap s6d)
               (s6x :overlap s6e)
               (s6x :overlap s6y)
               (s6x :overlap s6dd)
               (present-reference :overlap s6h)
               (present-reference :overlap s6hm)
               (document-creation-time :before s7x)
               (s7x :before s7t)
               (present-reference :overlap s7l)
               (document-creation-time :before s8f)
               (present-reference :overlap s8a)
               (present-reference :overlap s8u)
               (present-reference :overlap s8hm)
               (s8f :before s8b)
               (s8f :after s8o)
               (s8o :after s8x)
               (s8x :overlap s8l)
               (present-reference :overlap s8o)
               (document-creation-time :before s9p)
               (s9d :contained s9p)
               (s9p :after s9z)
               (s9z :overlap s9a)
               (s9a :overlap s9i)
               (present-reference :overlap s10h)
               (present-reference :overlap s10m)
               (present-reference :overlap s10i)
               (document-creation-time :before s10b)
               (s10d :contained s10b)
               (document-creation-time :before s10c))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1a)
            (author :full-affirmative s1g)
            (author :full-affirmative s2k)
            (author :full-affirmative s2hd)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2zc)
            (author :full-affirmative s3a)
            (author :full-affirmative s3i)
            (author :full-negative s3n)
            (author :unspecified s3u)
            (author :full-affirmative s3by)
            (author :full-affirmative s4a)
            (author :full-affirmative s4au)
            (author :full-affirmative s4i)
            (author :full-affirmative s5c)
            (s5s :full-affirmative s5i)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6x)
            (author :full-affirmative s6d)
            (author :full-affirmative s6e)
            (author :full-affirmative s6y)
            (author :full-affirmative s6dd)
            (author :full-affirmative s6h)
            (author :full-affirmative s6hm)
            (author :full-affirmative s7x)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-negative s8a)
            (author :full-affirmative s8u)
            (author :full-affirmative s8hm)
            (author :full-affirmative s8f)
            (author :full-affirmative s8b)
            (author :partial-negative s8o)
            (author :full-negative s8x)
            (author :full-negative s8l)
            (author :full-affirmative s9p)
            (author :full-affirmative s9z)
            (author :full-affirmative s9a)
            (author :full-affirmative s9i)
            (author :full-affirmative s10h)
            (author :full-affirmative s10m)
            (author :full-affirmative s10i)
            (author :full-affirmative s10b)
            (author :full-affirmative s10c))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5g)
            (s5g :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s8h)
            (s8h :same-entity s9c)
            (s9c :same-entity s10k)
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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization :possessor country; 金币 :name three-dollar-piece; three-dollar-piece; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 获得-01 :ARG1 授权 ... (5 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; 设计-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization :mod country; have-org-role-92 :ARG3 雕刻师; 雕刻师 :mod 首席; 获得-01 :ARG1 授权-01 ... (16 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; 女神 :mod 自由; 自由; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份 ... (9 more)
  you have, the gold does not: 硬币 :part 正面; 头像 :mod 女神; 女神 :mod None; None; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod None; None; 头戴-01 :aspect state; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91 ... (4 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; 授权-01 :ARG1 发行-01; 硬币 :unit 美分; 美分; 硬币 :material 银质; 银质; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01 :ARG0 人们; 人们; 分币 :material 铜质; 铜质 ... (8 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 government-organization; 授权-02 :ARG2 发行-01; 硬币 :mod None; None; 硬币 :unit None; None; 授权-02 :temporal date-entity; 授权-02 :purpose 需要-01; 需要-01 :polarity -; 需要-01 :mod None; None; 需要-01 :ARG0 人; 人 ... (14 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 金币 :unit 美元; 美元; 发行-01 :temporal 后; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-02 :ARG0 法案; 授权-02; 授权-02 :ARG2 发行-01; 金币 :unit None; None; 授权-02 :aspect performance; 通过-01 :temporal 后; 通过-01 :mod None; None; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 部分; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量; 大量; 购买-01 :aspect process ... (1 more)
  you have, the gold does not: 来源 :mod None; None; 金币 :mod None; None; 金币 :unit None; None; identity-91 :purpose 方便-02; 方便-02; 方便-02 :ARG0 金币; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 购买-01 :mod None; None ... (3 more)
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :unit 美元; 美元; exist-91 :ARG2 区别; 区别 :mod 显著; 显著; 确保-01 :aspect state; 办法 :quant 多; 多 ... (17 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 person; 想-04 :temporal 时; 设计-01 :aspect performance; 想-04 :ARG1 办法; 办法 :mod None; None; 确保-01 :ARG0 办法; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; 金币 :unit None; None; have-91 :ARG2 区别 ... (30 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 后; 后 :op1 投产-01; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年 ... (11 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 出产-01 :ARG1 None; None; None :op1 金币; 金币 :quant 100000; 金币 :unit None; None; 出产-01 :temporal 年; 年 :ord None; None; None :value 1; 年 :mod None; None; None :op1 投产-01 ... (11 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; and; and :op1 接受-01; 地区 :mod 部分; 部分; 地区 :place 西岸; 西岸; country :part 西岸; 接受-01 :aspect state; and :op2 使用-01; 使用-01 :ARG1 and; and; and :op1 金币; and :op2 银币 ... (42 more)
  you have, the gold does not: but-91 :ARG1 s8andx; s8andx; s8andx :op1 接受-01; 地区 :mod None; None; 地区 :mod None; None; country :part 地区; 接受-01 :polarity -; 接受-01 :aspect habitual; s8andx :op2 使用-01; 使用-01 :ARG0 地区; 使用-01 :ARG1 None; None ... (44 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :unit 美元; 美元; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; 金币 :unit None; None; and :op2 中止-01; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; 硬币 :unit 种; 种; 硬币 :mod 这; 这; 版本 :mod 年份; 年份; 年份 :mod 多种; 多种; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量; 版本 :quant 许多; 许多 ... (25 more)
  you have, the gold does not: but-91 :ARG1 and; 硬币 :mod None; None; 硬币 :unit None; None; 版本 :mod None; None; 版本 :mod None; None; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 铸造量; 版本 :mod None; None ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (40 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 授权-01(s1)); (date-entity(s1) :contained 获得-01(s1)); (授权-01(s1) :before 设计-01(s1)); (授权-01(s1) :after 生产-01(s1)); (document-creation-time :before date-interval(s1)); (date-interval(s1) :contained 生产-01(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (刻有-01(s2) :overlap 头戴-01(s2)); (present-reference :overlap exist-91(s2)); (exist-91(s2) :overlap 组成-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-02(s3)); (授权-02(s3) :after 发行-01(s3)); (future-reference :overlap 今后(s3)); (今后(s3) :contained 购买-01(s3)); (今后(s3) :contained 需要-01(s3)); (future-reference :overlap 时(s3)); (需要-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-02(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)) ... (72 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01; 设计-01 :ARG0 雕刻师; 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name ... (20 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; 设计-00 :ARG1 金币; 设计-00; 设计-00 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; name :op2 "铸币局"; have-org-role-92 :ARG3 首席雕刻师 ... (22 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: and; and :op1 刻有-01; 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 自由; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 美洲; 刻有-01 :place 正面; and :op2 identity-91 ... (28 more)
  you have, the gold does not: None; None :op1 刻有-01; 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; None :op2 identity-91; identity-91 :ARG1 中间; 硬币 :part 背面; identity-91 :ARG2 None; None :op1 面值 ... (14 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; 授权-01 :ARG1 发行-01; 发行-01; 发行-01 :ARG1 硬币; 硬币 :unit 美分; 美分; 硬币 :material 银质; 银质; 发行-01 :aspect performance; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01 ... (19 more)
  you have, the gold does not: 授权-00; 授权-00 :ARG0 government-organization; 授权-00 :ARG1 发行-00; 发行-00; 发行-00 :ARG1 硬币; 硬币 :mod 银质; 硬币 :unit None; None; 发行-00 :purpose 需要-00; 需要-00; 需要-00 :ARG0 person; person; person :refer-number plural; 需要-00 :ARG1 使用-00 ... (22 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01; 发行-01 :ARG0 government-organization; 发行-01 :ARG1 金币; 金币 :unit 美元; 美元; 发行-01 :temporal 后; 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案; 授权-01 :aspect performance
  you have, the gold does not: 通过-00; 通过-00 :ARG0 government-organization; 通过-00 :ARG1 法案; 授权-00 :ARG0 法案; 授权-00; 授权-00 :ARG1 发行-00; 发行-00; 发行-00 :ARG1 金币; 金币 :unit None; None; 发行-00 :aspect performance; 授权-00 :aspect performance; 通过-00 :temporal None; None ... (3 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01; 认为-01 :ARG0 来源; 部分; 认为-01 :ARG1 identity-91; 这; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01; 购买-01 :ARG1 邮票; 购买-01 :mod 大量 ... (4 more)
  you have, the gold does not: 认为-00; 认为-00 :ARG0 来源; 认为-00 :ARG1 identity-91; identity-91 :purpose 方便-00; 方便-00; 方便-00 :ARG1 购买-00; 购买-00; 购买-00 :ARG0 person; person; person :refer-number plural; 购买-00 :ARG1 邮票; 购买-00 :mod 大量; 购买-00 :aspect activity; 方便-00 :aspect state ... (2 more)
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and; and :op1 新币; 新币; and :op2 金币; 金币; 金币 :quant 2.5 ... (35 more)
  you have, the gold does not: 想-00; 想-00 :ARG0 person; 想-00 :ARG1 办法; 办法 :mod 多种; 办法 :purpose 确保-00; 确保-00; 确保-00 :ARG1 have-91; have-91; have-91 :ARG1 None; None; None :op1 新币; None :op2 None; None; None :quant 2.5 ... (35 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91; but-91 :op1 出产-01; 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :aspect performance; 出产-01 :temporal 后; 后; 后 :op1 投产-01; 投产-01 ... (16 more)
  you have, the gold does not: None; None :ARG1 出产-00; 出产-00; 出产-00 :ARG1 枚; 枚 :quant more-than; more-than; more-than :op1 100000; 出产-00 :temporal 年; 年 :ord ordinal-entity; 年 :mod None; None; None :op1 投产-00; 投产-00; 投产-00 :ARG1 金币 ... (14 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91; but-91 :op1 and; and; and :op1 接受-01; 接受-01; 接受-01 :ARG0 地区; 部分; 地区 :place 西岸; 西岸; country :part 西岸; 接受-01 :ARG1 纸币; 纸币; 接受-01 :aspect state; and :op2 使用-01 ... (61 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 接受-00; 接受-00; 接受-00 :polarity -; 接受-00 :ARG0 地区; 地区 :mod 西岸; country :part 地区; 接受-00 :ARG1 纸币; 接受-00 :aspect state; None :op2 使用-00; 使用-00; 使用-00 :ARG0 地区 ... (47 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 停产-01 :ARG0 金币; 金币 :unit 美元; 美元; consecutive :op2 中止-01; 中止-01 :ARG1 授权-01; 授权-01; 发行-01 :ARG1 授权-01; 发行-01; 发行-01 :ARG1 金币; 授权-01 :aspect performance; 次年
  you have, the gold does not: None; None :op1 停产-01; 停产-01 :ARG1 金币; 金币 :unit None; None; None :op2 中止-01; 中止-01 :ARG1 授权-00; 授权-00; 授权-00 :ARG1 发行-00; 发行-00; 发行-00 :ARG1 金币; 发行-00 :aspect performance; 授权-00 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91; but-91 :op1 and; and; and :op1 have-91; 种; 这; have-91 :ARG2 版本; 版本; 版本 :mod 年份; 年份; 年份 :mod 多种; 多种; and :op2 少-01; 少-01 ... (42 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 have-91; have-91 :ARG2 None; None; None :mod 年份; None :mod 多种; None :mod 许多; None :op2 s10have-mod-91; s10have-mod-91; s10have-mod-91 :ARG1 None; None; None :possessor None ... (36 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 获得-01(s1)); (author :full-affirmative 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 发行-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (author :full-affirmative 授权-01(s4)) ... (55 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 授权-00(s1)); (授权-00(s1) :after 生产-00(s1)); (授权-00(s1) :before 设计-00(s1)); (document-creation-time :before date-interval(s1)); (date-interval(s1) :contained 生产-00(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 设计-00(s1)); (author :full-affirmative 授权-00(s1)); (author :full-affirmative 生产-00(s1)); (present-reference :overlap 头戴-01(s2)); (present-reference :overlap exist-91(s2)); (present-reference :overlap 组成-00(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-00(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-00(s3)); (授权-00(s3) :after 发行-00(s3)); (授权-00(s3) :after 需要-00(s3)); (需要-00(s3) :after 使用-00(s3)); (future-reference :overlap 购买-00(s3)); (author :full-affirmative 授权-00(s3)); (author :full-affirmative 发行-00(s3)); (author :full-negative 需要-00(s3)); (author :unspecified 使用-00(s3)); (author :full-affirmative 购买-00(s3)) ... (75 more)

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
(s1e / 发生-01
    :ARG0 (s1q / 地震
        :mod (s1r / 逆冲))
    :place (s1j / 近海
        :part-of (s1c / county
            :name (s1cn / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country
                :name (s1tn / name :op1 "台湾"))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod "上午" :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2zl / 资料
        :mod (s2gc / 观测-00
            :ARG0 (s2gv / government-organization
                :name (s2gn / name :op1 "中央" :op2 "气象署"))))
    :ARG1 (s2and / and
        :op1 (s2wz / 位于-00
            :ARG1 (s2zx / 震中)
            :place (s2cd / and
                :op1 (s2bw / 北纬 :quant 23.77 :unit (度))
                :op2 (s2dw / 东经 :quant 121.66 :unit (度)))
            :aspect state)
        :op2 (s2dd / 达到-00
            :ARG1 (s2zj / 震级
                :mod (s2ls / 里氏)
                :quant 7.2
                :unit (级))
            :aspect performance)
        :op3 (s2sd / 深度
            :mod (s2zy / 震源)
            :extent (s2dq / distance-quantity :quant 15.5 :unit (千米)))
        :op4 (s2gc2 / 观测-00
            :ARG0 s2gv
            :ARG1 (s2and2 / and
                :op1 (s2eq / 地震
                    :mod (s2ys / 烈度 :quant 6 :mod (强)))
                :op2 (s2mj / 地震
                    :mod (s2mq / 麦加利)
                    :mod (s2ys2 / 烈度 :quant 8 :unit (度) :mod (s2bh / 表))))
            :place (s2vl / human-settlement
                :name (s2vn / name :op1 "和平" :op2 "村")
                :part-of (s2xl / human-settlement
                    :name (s2xln / name :op1 "秀林" :op2 "乡")))
            :aspect performance)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-00
    :ARG0 (s3tw / country-region
        :name (s3n / name :op1 "台湾")
        :mod (s3qq / 全))
    :ARG1 (s3al / 警报 :quant 2 :unit (则) :mod (国家))
    :temporal (s3and / and
        :op1 (期间 :op1 (s3q / 地震))
        :op2 (s3d / date-entity :dayperiod "上午" :time "07:58:18")
        :op3 (s3d2 / date-entity :dayperiod "上午" :time "07:58:24"))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / 造成-00
    :ARG0 (s4eq / 地震
        :mod (s4g / 该)
        :unit (s4w / 次))
    :ARG1 (s4and / and
        :op1 (s4lv / 罹难-00 :ARG1 (s4r1 / 人 :quant 17))
        :op2 (s4sh / 受伤-00 :ARG1 (s4r2 / 人 :quant 1155))
        :op3 (s4lz / 留置-00 :ARG1 (s4r3 / 人 :quant 37))
        :op4 (s4sl / 失联-00 :ARG1 (s4r4 / 人 :quant 2))
        :op5 (s4dt / 倒塌-00
            :ARG1 (s4fw / 房屋 :mod (多) :unit (栋))
            :mod (s4bd / 半倒))
        :op6 (s4hs / 损毁-00
            :ARG1 (s4inf / 基建
                :example (s4lk / and
                    :op1 (道路)
                    :op2 (桥梁)
                    :op3 (维生流水线)
                    :op4 (学校)))
            :manner (s4dg / 程度 :mod (不同)))
        :op7 (s4z / have-mod-91
            :ARG1 (s4zh / 灾情
                :mod (s4td / 东部
                    :part-of (s4tt / country-region
                        :name (s4tn / name :op1 "台湾"))))
            :ARG2 (s4sv / 严重 :degree intensifier)))
    :temporal (截至 :op1 (s4dd / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
    :place (s4tw / country-region
        :name (s4tn2 / name :op1 "台湾")
        :mod (s4qw / 全))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / consecutive
    :op1 (s5t / 停驶-00
        :ARG1 (s5and / and
            :op1 (railway-line :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (高铁)
            :op3 (系统 :mod (捷运) :mod (各)))
        :mod (s5y / 一度)
        :manner (s5w / 全面)
        :cause (s5c / 适逢-00
            :ARG1 (s5ps / 时段 :mod (通勤) :mod (高峰))
            :temporal (时 :op1 (s5f / 发生-00 :ARG0 (s5q / 地震))))
        :aspect performance)
    :op2 (s5sq / 启动-00
        :ARG0 (s5bz / 业者 :mod (多家) :mod (客运))
        :ARG1 (s5jj / and
            :op1 (接驳 :mod (临时))
            :op2 (s5sy / 疏运-00 :ARG1 (人潮 :mod (通勤))))
        :temporal (s5h / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6y / 影响-00
        :ARG0 (s6q / 地震)
        :ARG1 (s6a / and
            :op1 (road :name (s6n1 / name :op1 "中横" :op2 "公路"))
            :op2 (road :name (s6n2 / name :op1 "苏花" :op2 "公路"))
            :op3 (road :name (s6n3 / name :op1 "苏花改")))
        :aspect performance)
    :op2 (s6f / 封闭-00
        :ARG1 s6a
        :mod (均)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / 发生-01
    :ARG0 (s7q / 地震
        :quant 7
        :unit (次)
        :mod (s7g / 规模 :quant 7.0 :mod (以上)))
    :place (s7tw / country-region :name (s7n / name :op1 "台湾"))
    :temporal (过去 :op1 (temporal-quantity :quant 50 :unit (年)))
    :aspect performance)

# ::snt 8
# sentence level graph:
(争议)

# ::snt 9
# sentence level graph:
(s9x / and
    :op1 (s9t / 贴出-00
        :ARG0 (s9f / person
            :name (s9fn / name :op1 "傅" :op2 "崐萁")
            :mod (political-party :name (s9pn / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9hr / have-org-role-92
                :ARG2 (county :name (s9cn / name :op1 "花莲" :op2 "县"))
                :ARG3 (立法委员)))
        :ARG1 (s9kq / 状况 :mod (自家) :mod (灾情))
        :place (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9w / 外宿-00
        :ARG0 s9f
        :companion (s9wf / person
            :name (s9wfn / name :op1 "徐" :op2 "榛蔚")
            :ARG1-of (s9hr2 / have-org-role-92
                :ARG2 (county :name (s9cn2 / name :op1 "花莲" :op2 "县"))
                :ARG3 (县长)))
        :cause (s9s / 散落-00
            :ARG1 (s9wu / 物品 :mod (屋中))
            :extent (s9yd / 地 :quant 1 :unit (地)))
        :mod (只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10and / and
    :op1 (s10b / 批评-00
        :ARG0 (s10wy / 网友 :mod (大批))
        :ARG1 (s10pc / and
            :op1 (收礼-00
                :ARG0 (s10f / person :name (s10fn / name :op1 "傅" :op2 "崐萁"))
                :manner (手软-00))
            :op2 (identity-91 :ARG1 s10f :ARG2 (民脂民膏)))
        :temporal (后 :op1 (s10p / 发布-00 :ARG1 (s10v / 视频)))
        :aspect performance)
    :op2 (s10rm / 移除-00
        :ARG0 s10f
        :ARG1 s10v
        :temporal (随后)
        :aspect performance)
    :op3 (s10a / 接受-00
        :ARG0 s10f
        :ARG1 (s10fw / 访问-00
            :ARG0 (s10md / 媒体)
            :ARG1 s10f
            :aspect performance)
        :temporal (s10d / date-entity :day 6)
        :aspect performance)
    :op4 (s10bi / 表示-01
        :ARG0 s10f
        :ARG1 (s10qt / and
            :op1 (have-condition-91
                :ARG1 (s10xz / 息灾-00 :ARG0 (s10we / 我们))
                :ARG2 (s10xf / 惜福-00 :ARG0 s10we))
            :op2 (have-condition-91
                :ARG1 (s10hy / 祸延-00 :ARG1 (子孙))
                :ARG2 (s10z / 造-01 :ARG0 s10we :ARG1 (口业 :mod (任何)))))
        :temporal (时 :op1 s10fw)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-00
    :ARG0 (s11zw / person
        :name (s11zn / name :op1 "张" :op2 "维" :op3 "倩")
        :ARG1-of (s11hr / have-org-role-92
            :ARG2 (government-organization
                :name (s11gn / name :op1 "新北市" :op2 "议会"))
            :ARG3 (党团总召))
        :quant 28
        :unit (位))
    :ARG1 (s11j / 捐出-00
        :ARG0 (s11r / 人 :mod (每))
        :ARG1 (s11xz / 薪资 :quant 2000 :unit (元))
        :extent (s11t / 金额 :quant 5.6 :unit (万元) :mod (共)))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12and / and
    :op1 (s12c / 称-02
        :ARG0 (s12ww / person :name (s12wn / name :op1 "王" :op2 "如意"))
        :ARG1 (s12q / have-mod-91
            :ARG1 (s12jn / 金额 :quant 5.6 :unit (万元))
            :ARG2 (s12lp / 离谱 :degree intensifier))
        :aspect performance)
    :op2 (s12d / 对比-00
        :ARG0 (s12ww2 / person :name (s12wn2 / name :op1 "王" :op2 "如意"))
        :ARG1 (s12j / 捐-01
            :ARG0 (s12zz / 职员 :mod (全体) :part-of (s12jy / government-organization
                :name (s12jn2 / name :op1 "金门县" :op2 "议会")))
            :ARG1 (s12xz / 薪资 :quant 1 :unit (日)))
        :aspect performance)
    :op3 (s12fy / 发言-01
        :ARG0 s12ww
        :temporal (其后)
        :aspect performance)
    :op4 (s12zy / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 s12fy
        :ARG2 (s12ds / 勒索 :mod (道德))
        :mod (广)
        :aspect performance)
    :op5 (s12yy / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :ARG0 (s12kz / person :name (s12kzn / name :op1 "柯" :op2 "文哲"))
            :temporal (过往)
            :ARG1-of (s12tp / have-org-role-92
                :ARG2 (city :name (s12tpn / name :op1 "台北市"))
                :ARG3 (市长)))
        :aspect performance)
    :op6 (s12pp / 批评-01
        :ARG0 s12wm
        :ARG1 (s12qt / and
            :op1 (讨厌-01
                :ARG0 s12kz
                :ARG1 (s12gn / 遇到-01
                    :ARG0 s12kz
                    :ARG1 (灾难 :mod (地震)))
                :degree intensifier
                :aspect state)
            :op2 (捐-01
                :ARG0 s12kz
                :ARG1 (s12sx / 薪水 :quant 1 :unit (月)))
            :op3 (贪污-01
                :ARG0 s12kz
                :polarity -
                :aspect performance))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13zq / person :name (s13zn / name :op1 "张" :op2 "启楷"))
    :ARG1 (s13and / and
        :op1 (s13m / 节骨眼 :mod (这) :mod (救灾-01))
        :op2 (identity-91
            :ARG1 (s13xx / 捐-01
                :ARG0 (s13ren / 人 :mod (每个))
                :ARG1 (s13u / umr-unknown))
            :ARG2 (s13xs / 心意 :quant 1 :unit (份)))
        :op3 (s13q / 问题 :polarity - :mod (多少))
        :op4 (s13yx / 一心-00
            :ARG1 (s13dj / 人 :mod (大家) :mod (台湾) :mod (咱))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1e)
               (s1d :contained s2dd)
               (s1d :contained s2gc2)
               (document-creation-time :before s2x)
               (present-reference :overlap s2wz)
               (s1e :after s2x)
               (document-creation-time :before s3f)
               (s1e :same-event s3q)
               (s3d :contained s3f)
               (document-creation-time :before s4c)
               (s4dd :contained s4c)
               (s4c :after s3f)
               (document-creation-time :before s5r)
               (s5f :contained s5c)
               (s5c :after s4c)
               (document-creation-time :before s6c)
               (s6y :after s5r)
               (document-creation-time :before s7r)
               (s7r :after s6c)
               (document-creation-time :before s9x)
               (s9d :contained s9t)
               (s9t :after s7r)
               (document-creation-time :before s10and)
               (s10d :contained s10a)
               (s10and :after s9x)
               (document-creation-time :before s11x)
               (s11d :contained s11x)
               (s11x :after s10and)
               (document-creation-time :before s12and)
               (s12c :after s11x)
               (document-creation-time :before s13c)
               (s13c :after s12and))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s2x)
            (author :full-affirmative s2gc)
            (author :full-affirmative s2wz)
            (author :full-affirmative s2dd)
            (author :full-affirmative s2gc2)
            (author :full-affirmative s3f)
            (author :full-affirmative s3q)
            (author :full-affirmative s4c)
            (author :full-affirmative s4lv)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4lz)
            (author :full-affirmative s4sl)
            (author :full-affirmative s4dt)
            (author :full-affirmative s4hs)
            (author :full-affirmative s5f)
            (author :full-affirmative s5t)
            (author :full-affirmative s5c)
            (author :full-affirmative s5sq)
            (author :full-affirmative s5sy)
            (author :full-affirmative s6y)
            (author :full-affirmative s6f)
            (author :full-affirmative s7r)
            (author :full-affirmative s7q)
            (author :full-affirmative s9t)
            (author :full-affirmative s9w)
            (author :full-affirmative s9s)
            (author :full-affirmative s10b)
            (author :full-affirmative s10p)
            (author :full-affirmative s10rm)
            (author :full-affirmative s10a)
            (author :full-affirmative s10fw)
            (author :full-affirmative s10bi)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s12c)
            (author :full-affirmative s12d)
            (author :full-affirmative s12fy)
            (author :full-affirmative s12zy)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12pp)
            (author :full-negative s12tp)
            (author :full-affirmative s13c)
            (author :full-affirmative s13xx)
            (author :full-negative s13q)
            (author :partial-negative s12kz))
    :coref ((s1e :same-event s3q)
            (s3q :same-event s4eq)
            (s4eq :same-event s5q)
            (s5q :same-event s6q)
            (s9f :same-entity s10f)
            (s12ww :same-entity s13zq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1e / 地震-00
        :mod (s1r / 逆冲)
        :mod (s1o / 近海)
        :aspect performance)
    :place (s1c / county
        :name (s1cn / name :op1 "花莲")
        :part-of (s1tw / country :name (s1twn / name :op1 "台湾")))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod 上午 :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2d / 资料
        :mod (s2g / 观测-01 :aspect performance)
        :source (s2gv / government-organization
            :name (s2gvn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2and / and
        :op1 (s2l / 位于-01
            :ARG0 (s2zz / 震中)
            :ARG1 (s2co / 北纬 :quant 23.77 :unit (度) :mod (s2ea / 东经 :quant 121.66 :unit (度)))
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2m / 震级
                :mod (s2ml / 里氏)
                :possessor (s2e / 地震-00 :aspect performance))
            :ARG1 (s2v / 级 :quant 7.2 :mod (s2mlv / ML))
            :aspect performance)
        :op3 (s2id / identity-91
            :ARG1 (s2dp / 深度 :mod (s2zy / 震源))
            :ARG2 (s2km / distance-quantity :quant 15.5 :unit (千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :place (s2vil / human-settlement
                :name (s2vn / name :op1 "和平" :op2 "村")
                :part-of (s2xl / county :name (s2xln / name :op1 "花莲")))
            :ARG1 (and
                :op1 (s2ev / 地震-00 :mod (s2i1 / 烈度 :quant 6 :mod 强) :aspect performance)
                :op2 (s2i2 / 烈度 :quant 8 :unit (度))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3tw / country :name (s3twn / name :op1 "台湾") :mod (全))
    :ARG1 (s3a / 警报 :quant 2 :unit (则) :mod (国家级))
    :temporal (s3d / date-entity :dayperiod 上午 :time "07:58:18")
    :temporal (s3d2 / date-entity :time "07:58:24")
    :temporal (期间 :op1 (s3e / 地震-00 :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4f / 造成-01
    :ARG0 (s4e / 地震-00 :mod (该) :unit (次) :aspect performance)
    :place (s4tw / 台湾 :mod (全))
    :ARG1 (and
        :op1 (罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
        :op2 (s4p2 / 人 :quant 1155 :ARG0-of (受伤-01 :aspect performance))
        :op3 (留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
        :op4 (失联-00 :ARG0 (s4p4 / 人 :quant 2) :aspect performance)
        :op5 (倒塌-01 :ARG0 (s4h / 房屋 :mod (多) :unit (栋) :mod (半倒)) :aspect performance)
        :op6 (损毁-01 :ARG1 (s4inf / and
            :op1 (道路)
            :op2 (桥梁)
            :op3 (维生流水线)
            :op4 (学校)
            :op5 (基建))
            :aspect performance))
    :temporal (截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
    :mod (s4w / 最为 :op1 (灾情 :mod (台湾东部) :mod (严重)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5f / 适逢-01
    :ARG0 (s5t / 时 :op1 (s5h / 发生-01
        :ARG0 (s5e / 地震-00 :aspect performance)
        :aspect performance))
    :ARG1 (s5pk / 时段 :mod (通勤) :mod (高峰))
    :aspect state)
(s5st / 停驶-00
    :ARG1 (and
        :op1 (s5rail / 台铁 :name (s5rn / name :op1 "北回线"))
        :op2 (s5hsr / 高铁)
        :op3 (s5mrt / 捷运 :mod (各) :ARG1-of (系统-00)))
    :mod (一度)
    :mod (全面)
    :aspect performance)
(s5sq / 启动-01
    :ARG0 (s5op / 业者 :mod (客运) :mod (多) :unit (家))
    :ARG1 (and
        :op1 (s5jb / 接驳-01 :ARG1 (s5pp / 人潮 :mod (通勤)) :mod (临时) :aspect performance)
        :op2 (s5sh / 疏运-00 :ARG1 s5pp :aspect performance))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (and
        :op1 (s6h / 公路 :name (s6hn / name :op1 "中横"))
        :op2 (s6sh / 公路 :name (s6shn / name :op1 "苏花"))
        :op3 (s6sg / 公路 :name (s6sgn / name :op1 "苏花改")))
    :mod (均)
    :ARG1-of (s6i / 影响-01
        :ARG0 (s6ev / 地震-00 :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7f / 发生-01
    :ARG0 (s7e / 地震-00
        :quant 7
        :unit (次)
        :mod (达到-01 :ARG0 (s7g / 规模) :ARG1 (以上 :op1 (s7mg / 级 :quant 7.0)))
        :aspect performance)
    :place (s7tw / country :name (s7twn / name :op1 "台湾"))
    :temporal (过去 :op1 (temporal-quantity :quant 50 :unit (年)))
    :mod (共)
    :aspect performance)
(s7q / event
    :name (s7qn / name :op1 "恒春" :op2 "地震")
    :mod (s7mg2 / 以上 :op1 (s7mg3 / 级 :quant 7.0))
    :temporal (s7d / date-entity :year 2006)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / 争议-01
    :aspect state)

# ::snt 9
# sentence level graph:
(s9p / 贴出-01
    :ARG0 (s9f / person
        :name (s9fn / name :op1 "傅崐萁")
        :ARG1-of (have-org-role-92
            :ARG2 (s9kmt / political-party :name (s9kn / name :op1 "中国" :op2 "国民党"))
            :ARG3 (立法委员)))
    :ARG1 (s9st / 状况 :mod (自家) :mod (灾情))
    :ARG2 (s9fb / product :name (s9fbn / name :op1 "Facebook"))
    :temporal (s9d / date-entity :month 4 :day 5)
    :aspect performance)
(s9s / 散落-01
    :ARG0 (s9wp / 物品 :mod (屋中))
    :place (地 :quant 1)
    :aspect state)
(s9w / 外宿-00
    :ARG0 s9f
    :companion (s9xu / person
        :name (s9xun / name :op1 "徐榛蔚")
        :ARG1-of (have-org-role-92
            :ARG2 (s9xc / county :name (s9xcn / name :op1 "花莲"))
            :ARG3 (县长)))
    :mod (只好)
    :aspect performance)
(s9rel / have-rel-role-92
    :ARG1 s9f
    :ARG2 s9xu
    :ARG4 (妻子))

# ::snt 10
# sentence level graph:
(s10b / 批评-01
    :ARG0 (s10net / 网友 :mod (大批))
    :ARG1 (and
        :op1 (s10q1 / 收礼-00 :ARG1 (s10q2 / 手软) :aspect performance)
        :op2 (s10q3 / identity-91 :ARG1 (s10q4 / 都) :ARG2 (民脂民膏)))
    :ARG2 (s10v / 视频 :mod (发布-01 :aspect performance))
    :temporal (后 :op1 (s10pub / 发布-01 :ARG1 s10v :aspect performance))
    :aspect performance)
(s10r / 移除-00
    :ARG0 (s10f / person :name (s10fn / name :op1 "傅崐萁"))
    :ARG1 s10v
    :mod (随后)
    :aspect performance)
(s10a / 接受-01
    :ARG0 s10f
    :ARG1 (s10visit / 访问-01 :ARG0 (s10m / 媒体) :aspect performance)
    :temporal (s10t / 时 :op1 (s10d / date-entity :day 6))
    :aspect performance)
(s10y / 表示-01
    :ARG0 s10f
    :ARG1 (and
        :op1 (s10x / 惜福-00 :ARG0 (s10we / 我们) :aspect performance)
        :op2 (s10ff / 息灾-00 :aspect performance)
        :op3 (s10k / 造-01 :ARG1 (s10kk / 口业) :aspect performance)
        :op4 (s10hy / 祸延-00 :ARG1 (子孙) :mod (都会) :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11mem / 议员 :quant 28 :unit (位)
        :example (s11cw / person :name (s11cwn / name :op1 "张维倩")))
    :ARG1 (s11d / 捐出-01
        :ARG0 s11mem
        :ARG1 (s11sal / 薪资 :quant 2000 :unit (元) :mod (每人))
        :aspect performance)
    :temporal (s11dt / date-entity :month 4 :day 5)
    :aspect performance)
(s11tot / 总额 :quant 5.6 :unit (万元) :mod (共))

# ::snt 12
# sentence level graph:
(s12c / 对比-00
    :ARG0 (s12w / person
        :name (s12wn / name :op1 "王如意")
        :ARG1-of (have-org-role-92
            :ARG2 (s12tt / organization :name (s12ttn / name :op1 "国会" :op2 "办公室"))
            :ARG3 (主任)))
    :ARG1 (s12c2 / 捐 :ARG0 (s12z / 职员 :mod (金门县议会) :mod (全体))
        :ARG1 (所得 :mod (一日) :mod (薪资)))
    :mod (则)
    :aspect performance)
(s12s / 称-02
    :ARG0 (s12zk / person :name (s12zkn / name :op1 "张启楷"))
    :ARG1 (s12ds / 金额 :quant 5.6 :unit (万元) :mod (真的) :degree intensifier)
    :aspect performance)
(s12q / 质疑-01
    :ARG0 (s12pub / 公众)
    :ARG1 (s12fy / 发言 :poss (s12fyy / person :name (s12fyn / name :op1 "张启楷")))
    :ARG2 (s12mor / 道德勒索)
    :mod (广受)
    :aspect performance)
(s12yn / 引用-01
    :ARG0 (s12wk / 网民)
    :ARG1 (s12sp / 言论 :mod (柯文哲) :mod (台北市长) :mod (任内) :mod (过往))
    :aspect performance)
(s12cb / 批评-01
    :ARG0 s12wk
    :ARG1 s12sp
    :aspect performance)
(s12hate / 讨厌-00
    :ARG0 (s12kwe / 我)
    :ARG1 (s12dis / 遇到-00 :ARG1 (灾难 :mod (地震)) :aspect performance)
    :polarity -
    :aspect state)
(s12j / 捐-00
    :ARG1 (s12sal2 / 薪水 :quant 1 :unit (个月))
    :aspect habitual)
(s12tw / 贪污-01
    :ARG0 (s12kwe2 / 我)
    :polarity -
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / person :name (s13zn / name :op1 "张启楷") :mod (本人))
    :ARG1 (s13m / 捐-00
        :ARG0 (s13p / 人 :mod (每个))
        :quantity (s13mm / 多少)
        :aspect habitual)
    :aspect performance)
(s13r / 救灾-01
    :ARG0 (s13t / 台湾人)
    :time (s13dd / 节骨眼 :mod (这))
    :aspect activity)
(s13m2 / 心意 :quant 1 :unit (份) :mod (都是))
(s13c3 / 一心 :ARG0 (s13t2 / 台湾人 :mod (大家)) :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1f)
               (s1d :contained s1e)
               (s1f :after s2x)
               (s1f :after s2g)
               (s1f :after s2l)
               (s1f :after s2r)
               (s1f :after s2ob)
               (present-reference :overlap s2id)
               (s1d :contained s2e)
               (document-creation-time :before s3d)
               (s3d :overlap s3d2)
               (s3d :contained s3f)
               (s3d :contained s3e)
               (document-creation-time :before s4d)
               (s4d :contained s4f)
               (s4d :contained s4e)
               (document-creation-time :before s5h)
               (s5h :contained s5f)
               (s5f :after s5st)
               (s5f :after s5sq)
               (s5f :after s5jb)
               (document-creation-time :before s6c)
               (s6c :after s6i)
               (document-creation-time :before s7f)
               (s7f :contains s7e)
               (s7d :contained s7q)
               (document-creation-time :before s7d)
               (document-creation-time :before s8c)
               (document-creation-time :before s9d)
               (s9d :contained s9p)
               (s9d :contained s9s)
               (s9d :contained s9w)
               (s9p :before s10b)
               (s10b :before s10r)
               (s10b :before s10a)
               (s10a :before s10y)
               (document-creation-time :before s11dt)
               (s11dt :contained s11a)
               (s11a :after s11d)
               (document-creation-time :before s12c)
               (s12c :after s12s)
               (s12s :after s12q)
               (s12q :after s12yn)
               (document-creation-time :before s13c)
               (s13c :after s13r))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1e)
            (author :full-affirmative s2x)
            (author :full-affirmative s2g)
            (author :full-affirmative s2l)
            (author :full-affirmative s2r)
            (author :full-affirmative s2e)
            (author :full-affirmative s2id)
            (author :full-affirmative s2ob)
            (author :full-affirmative s2ev)
            (author :full-affirmative s3f)
            (author :full-affirmative s3e)
            (author :full-affirmative s4f)
            (author :full-affirmative s4e)
            (author :full-affirmative s4d)
            (author :full-affirmative s5f)
            (author :full-affirmative s5h)
            (author :full-affirmative s5e)
            (author :full-affirmative s5st)
            (author :full-affirmative s5sq)
            (author :full-affirmative s5jb)
            (author :full-affirmative s5sh)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-affirmative s6ev)
            (author :full-affirmative s7f)
            (author :full-affirmative s7e)
            (author :full-affirmative s7q)
            (author :full-affirmative s8c)
            (author :full-affirmative s9p)
            (author :full-affirmative s9s)
            (author :full-affirmative s9w)
            (author :full-affirmative s10b)
            (author :full-affirmative s10r)
            (author :full-affirmative s10a)
            (author :full-affirmative s10y)
            (author :full-affirmative s11a)
            (author :full-affirmative s11d)
            (author :full-affirmative s12c)
            (author :full-affirmative s12s)
            (author :full-affirmative s12q)
            (author :full-affirmative s12yn)
            (author :full-affirmative s12cb)
            (author :partial-negative s12hate)
            (author :full-negative s12tw)
            (author :full-affirmative s13c)
            (author :full-affirmative s13r)
            (author :full-affirmative s13c3))
    :coref ((s1e :same-event s2e)
            (s1e :same-event s3e)
            (s1e :same-event s4e)
            (s1e :same-event s5e)
            (s1e :same-event s6ev)
            (s9f :same-entity s10f)
            (s9f :same-entity s12fyy)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; name :op1 "花莲"; name :op2 "县"; country :part county; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod "上午"; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; 度 ... (69 more)
  you have, the gold does not: 资料 :mod 观测-00; 观测-00; 观测-00 :ARG0 government-organization; and :op1 位于-00; 位于-00; 位于-00 :ARG1 震中; 位于-00 :place and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit None; None; and :op2 东经; 东经 ... (43 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01; 发布-01 :ARG0 region; region; region :name name; name :op1 "全"; name :op2 "台"; 发布-01 :ARG1 警报; 警报 :unit 则; 则; 警报 :mod 国家级; 国家级; 发布-01 :aspect performance; 发布-01 :temporal 期间; 期间 ... (7 more)
  you have, the gold does not: 发布-00; 发布-00 :ARG0 country-region; country-region; country-region :name name; name :op1 "台湾"; country-region :mod 全; 全; 发布-00 :ARG1 警报; 警报 :unit None; None; 警报 :mod None; None; 发布-00 :temporal and; and :op1 None ... (8 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01; 造成-01 :ARG0 地震; 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and :op1 罹难-01; 罹难-01; 罹难-01 :ARG1 人; 罹难-01 :aspect performance; and :op2 受伤-01; 受伤-01 ... (54 more)
  you have, the gold does not: 造成-00; 造成-00 :ARG0 地震; 地震 :mod 该; 该; 地震 :unit 次; 次; 造成-00 :ARG1 and; and :op1 罹难-00; 罹难-00; 罹难-00 :ARG1 人; and :op2 受伤-00; 受伤-00; 受伤-00 :ARG1 人; and :op3 留置-00 ... (50 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; and :op2 高铁; 高铁; and :op3 系统; 系统; 系统 :mod 捷运; 捷运; 系统 :mod 各; 各 ... (41 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; and :op1 None; None; None :name name; and :op2 None; None; and :op3 None; None; None :mod None; None; None :mod None ... (35 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01; 封闭-01 :ARG1 and; and :op1 road; road; road :name name; name :op1 "中横公路"; and :op2 road; road; road :name name; name :op1 "苏花公路"; and :op3 road; road; road :name name; 封闭-01 :cause 影响-01 ... (6 more)
  you have, the gold does not: consecutive; consecutive :op1 影响-00; 影响-00; 影响-00 :ARG0 地震; 影响-00 :ARG1 and; and :op1 None; None; None :name name; name :op1 "中横"; name :op2 "公路"; None :name name; name :op1 "苏花"; name :op2 "公路"; None :name name ... (9 more)
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: and; and :op1 发生-01; 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7; 发生-01 :place region ... (29 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :unit None; None; 地震 :mod 规模; 规模; 规模 :quant 7.0; 规模 :mod None; None; 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :temporal None; None ... (5 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: None
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "傅崐萁"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党" ... (45 more)
  you have, the gold does not: and :op1 贴出-00; 贴出-00; 贴出-00 :ARG0 person; person; person :name name; name :op1 "傅"; name :op2 "崐萁"; person :mod None; None; None :name name; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG1 person; have-org-role-92 ... (47 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到 ... (77 more)
  you have, the gold does not: and :op1 批评-00; 批评-00; 批评-00 :ARG0 网友; 网友 :mod None; None; 批评-00 :ARG1 and; and :op1 None; None; None :ARG0 person; name :op1 "傅"; name :op2 "崐萁"; None :manner None; None; and :op2 None ... (53 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01; 宣布-01 :ARG0 议员; 议员; 议员 :quant 28; 议员 :example person; name :op1 "张维倩"; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party ... (29 more)
  you have, the gold does not: 宣布-00; 宣布-00 :ARG0 person; name :op1 "张"; name :op2 "维"; name :op3 "倩"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 None; None; None :name name; name :op2 "议会"; have-org-role-92 :ARG3 None; None; person :quant 28 ... (23 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "台湾"; name :op2 "民众"; name :op3 "党"; name :op4 "立法" ... (107 more)
  you have, the gold does not: 称-02 :ARG0 person; name :op1 "王"; name :op2 "如意"; 称-02 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 金额; 金额 :unit None; None; have-mod-91 :ARG2 离谱; 离谱; 离谱 :degree intensifier; and :op2 对比-00; 对比-00; 对比-00 :ARG0 person ... (66 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: name :op1 "张启楷"; person :mod 本人; 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 多少; 捐-01 :temporal 节骨眼 ... (20 more)
  you have, the gold does not: name :op1 "张"; name :op2 "启楷"; and :op1 节骨眼; 节骨眼 :mod None; None; 节骨眼 :mod None; None; and :op2 None; None; None :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod None; None ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 达到-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 倒塌-01(s4)) ... (88 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (date-entity(s1) :contained 达到-00(s2)); (date-entity(s1) :contained 观测-00(s2)); (present-reference :overlap 位于-00(s2)); (发生-01(s1) :after 显示-01(s2)); (author :full-affirmative 观测-00(s2)); (author :full-affirmative 位于-00(s2)); (author :full-affirmative 达到-00(s2)); (author :full-affirmative 观测-00(s2)); (document-creation-time :before 发布-00(s3)); (发生-01(s1) :same-event 地震(s3)); (date-entity(s3) :contained 发布-00(s3)); (author :full-affirmative 发布-00(s3)); (author :full-affirmative 地震(s3)); (发生-01(s1) :same-event 地震(s3)); (document-creation-time :before 造成-00(s4)); (date-entity(s4) :contained 造成-00(s4)); (造成-00(s4) :after 发布-00(s3)); (author :full-affirmative 造成-00(s4)); (author :full-affirmative 罹难-00(s4)); (author :full-affirmative 受伤-00(s4)); (author :full-affirmative 留置-00(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 倒塌-00(s4)); (author :full-affirmative 损毁-00(s4)); (地震(s3) :same-event 地震(s4)); (document-creation-time :before consecutive(s5)) ... (45 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震-00; 地震-00; 地震-00 :mod 逆冲; 地震-00 :mod 近海; 地震-00 :aspect performance; 发生-01 :place county; name :op1 "花莲"; country :part county; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and; and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; 显示-01 :ARG1 and; and; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and; and :op1 location; location ... (66 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :aspect performance; 资料 :source government-organization; 显示-01 :ARG1 s2andx; s2andx; s2andx :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit None; None ... (39 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name :op1 "全"; name :op2 "台"; 警报 :unit 则; 则; 警报 :mod 国家级; 国家级; 发布-01 :temporal 期间; 期间; 期间 :op1 地震; 地震; 发布-01 :time and ... (7 more)
  you have, the gold does not: 发布-01 :ARG0 country; country; country :name name; name :op1 "台湾"; country :mod None; None; 警报 :unit None; None; 警报 :mod None; None; 发布-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:18"; 发布-01 :temporal date-entity ... (6 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01; 罹难-01 :ARG1 人; 罹难-01 :aspect performance ... (61 more)
  you have, the gold does not: 造成-01 :ARG0 地震-00; 地震-00; 地震-00 :mod None; None; 地震-00 :unit None; None; 地震-00 :aspect performance; 造成-01 :place 台湾; 台湾; 台湾 :mod None; None; 造成-01 :ARG1 None; None; None :op1 None ... (51 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and; and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; and :op2 高铁; 高铁; and :op3 系统 ... (46 more)
  you have, the gold does not: 适逢-01 :ARG0 时; 发生-01 :ARG0 地震-00; 地震-00; 地震-00 :aspect performance; 发生-01 :aspect performance; 时段 :mod None; None; 时段 :mod None; None; 适逢-01 :aspect state
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :ARG1 and; and; and :op1 road; road; road :name name; name :op1 "中横公路"; and :op2 road; road; road :name name; name :op1 "苏花公路"; and :op3 road; road; road :name name; 封闭-01 :cause 影响-01 ... (4 more)
  you have, the gold does not: 封闭-01 :ARG1 None; None; None :op1 公路; 公路; 公路 :name name; name :op1 "中横"; None :op2 公路; 公路; 公路 :name name; name :op1 "苏花"; None :op3 公路; 公路; 公路 :name name; 封闭-01 :mod None ... (5 more)
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: and; and :op1 发生-01; 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7 ... (30 more)
  you have, the gold does not: 发生-01 :ARG0 地震-00; 地震-00; 地震-00 :quant 7; 地震-00 :unit None; None; 地震-00 :mod None; None; None :ARG0 规模; 规模; None :ARG1 None; None; None :op1 级; 级; 级 :quant 7.0 ... (13 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county ... (43 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; None :ARG1 person; None; None :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; None :ARG3 None; None; 状况 :mod None; None; 状况 :mod None; None ... (4 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01 :ARG1 and; and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到 ... (83 more)
  you have, the gold does not: 网友 :mod None; None; 批评-01 :ARG1 None; None; None :op1 收礼-00; 收礼-00; 收礼-00 :ARG1 手软; 收礼-00 :aspect performance; None :op2 identity-91; identity-91 :ARG1 都; identity-91 :ARG2 None; None; 批评-01 :ARG2 视频; 视频 :mod None ... (8 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party ... (21 more)
  you have, the gold does not: 议员 :unit None; None; 捐出-01 :ARG0 议员; 薪资 :unit None; None; 薪资 :mod None; None; 捐出-01 :aspect performance; 宣布-01 :temporal date-entity; date-entity; date-entity :month 4; date-entity :day 5
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and; and :op1 称-02; 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name ... (139 more)
  you have, the gold does not: 对比-00; 对比-00 :ARG0 person; None :ARG1 person; None; None :ARG2 organization; organization; organization :name name; None :ARG3 None; None; 对比-00 :ARG1 捐; 捐; 捐 :ARG0 职员; 职员; 职员 :mod None ... (12 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: person :mod 本人; 本人; 称-02 :ARG1 and; and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少 ... (26 more)
  you have, the gold does not: person :mod None; None; 称-02 :ARG1 捐-00; 捐-00; 捐-00 :ARG0 人; 人; 人 :mod None; None; 捐-00 :quantity 多少; 捐-00 :aspect habitual
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 倒塌-01(s4)); (author :full-affirmative 半倒-01(s4)) ... (81 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (date-entity(s1) :contained 地震-00(s1)); (author :full-affirmative 地震-00(s1)); (发生-01(s1) :after 显示-01(s2)); (发生-01(s1) :after 观测-01(s2)); (发生-01(s1) :after 位于-01(s2)); (发生-01(s1) :after 达到-01(s2)); (发生-01(s1) :after 观测-01(s2)); (present-reference :overlap identity-91(s2)); (date-entity(s1) :contained 地震-00(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative 地震-00(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 地震-00(s2)); (地震-00(s1) :same-event 地震-00(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap date-entity(s3)); (date-entity(s3) :contained 发布-01(s3)); (date-entity(s3) :contained 地震-00(s3)); (author :full-affirmative 地震-00(s3)); (地震-00(s1) :same-event 地震-00(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 造成-01(s4)); (date-entity(s4) :contained 地震-00(s4)); (author :full-affirmative 地震-00(s4)) ... (21 more)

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
