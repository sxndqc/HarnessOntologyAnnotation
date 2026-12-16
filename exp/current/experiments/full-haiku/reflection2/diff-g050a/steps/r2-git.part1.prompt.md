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

- Chinese documents: every lexical concept is the Chinese word as written in the text. Do not use English translations such as `many`, `all`, `another`, `almost`, `first`, `society`, `scholar`, `teacher`, `afternoon` or `typhoon`. Write 多, 所有, 另, 几乎, 社会, 学者, 下午 instead. Only abstract concepts (person, city, thing, date-entity …) and NE types are English.
- Follow the word segmentation, one concept per token. Split space-separated compounds: 贞孝 节烈 牌坊 → 牌坊 :mod 贞孝 :mod 节烈; 极端 情况 → 情况 :mod 极端; 建筑 形式 → 形式 :mod 建筑; 紧急 短讯 系统 → 系统 :mod (短讯 :mod 紧急). Keep a word whole only when the text writes it as one token (贞孝节烈, 节孝祠, 贞节牌坊). Never invent a merged concept like 封建时代, 政府当局, 五百年一遇 or 下暴雨.
- Do not write `:modal-strength` inside the sentence graphs. Put modality only at document level: `(author :full-affirmative X)` for every event, nested events included. Use `:full-negative` for negated events. Keep author as the conceiver even inside reported speech, unless clearly needed otherwise.
- Every event node, nested ones included (purpose clauses, relative clauses, `:ARG1-of` modifiers), gets `:aspect`. Copular identity-91 and have-mod-91 get `:aspect state`.
- Document-level temporal: place each event directly against document-creation-time. Use `(document-creation-time :before X)` for past events and `(document-creation-time :overlap X)` for states that still hold (definitions, classifications, "现存", opinions). Do not use `past-reference :contained` or `present-reference :contained` for ordinary events.
- When a date expression is present, use `(date :contained event)`. Add event–event links where order is clear (`:before`, `:after`, `:overlap`).
- Coreference: link every later mention of a recurring entity to its first mention with `:same-entity`. This applies especially to the document's topic (e.g. 牌坊 in every sentence), recurring persons and organizations.
- Coreference: never put a `name` node, a `date-entity` node or a sentence-internal re-entrancy in a `:coref` triple.
- Number + classifier: write the number as a concept (Chinese numerals kept as written) and the classifier as `:unit`. 一种 → `:quant (一) :unit (种)`; 这座牌坊 → 牌坊 `:quant (这) :unit (座)`; 一个人 → 人 `:quant (一) :unit (个)`. Arabic numerals stay numbers (`:quant 10`, `:quant 11`).
- Number words: vague quantity words stay as concepts (`:quant 所有`, `:quant "数"`, `:quant "一些"`, `:mod 至少`). Do not convert numbers (Chinese numerals stay as written), and do not convert calendars: 民国 十三 年 → 民国 `:year 十三`, not 1924.
- Dynasties and periods (秦代, 明代, 清代, 古代, 封建 时代, 北洋 政府 时期) are plain concepts, not `date-entity :era`. Attach them with `:temporal`, or `:era` on the event/entity.
- Clock times: never write a colon inside a value. Write `:time 23h44m` / `00h15m`. Weekdays and day periods use the Chinese words (`:weekday 星期五`, `:dayperiod 下午`).
- 由于/因为 X，所以 Y → `(have-cause-91 :ARG1 Y :ARG2 X)` at the root, Y being the result. A simple 因为 X 而 Y inside a clause can be `:cause` on Y.
- 但 / 但是 between clauses → `but-91` (clauses `:ARG1`/`:ARG2` or `:op1`/`:op2`), even though the spec says English rarely uses it. 而 / 则 contrasts between parallel clauses → `and-contrast`. 然后 / 于是 / 并 in sequence → `consecutive`. 虽然…但 → `but-91` with the 虽然 clause first.
- 如 … at the start of a sentence giving an example: the gold wrapped it as `(have-example-91 :ARG1 (implicit-predicate) :ARG2 <event>)`, and did the same for 其他有名的 … 包括 ….
- X 为/是 Y 的一种, X 是 … 产物 → `identity-91`. Each 是 clause is an identity-91 (no `是-01`). Do not use have-role-91 for 是.
- 不同 → `同-00/01 :polarity -`, not `have-mod-91 … 不同`.
- 有 / 存在 / location:
  - Location + 有 + thing → `exist-91 (:ARG1 location, :ARG2 thing)` or `有-03 (:ARG1 possessor/place, :ARG2 thing)`.
  - X 位于 Y → `位于-01 :ARG0 X :ARG1 Y`, not have-place-91.
  - 只有 X 的情况下 → have-91 under `:condition`.
- Possession: write it as possessum `:possessor-of` possessor (妇女的贞操 → 贞操 `:possessor-of` 妇女). Never use `:poss`, `:location`, `:domain`, `:and` or `:ARG2-of?`.
- Persons with a post: person `:ARG1-of (have-org-role-91 :ARG2 organization :ARG3 职位)` (the gold also uses have-rel-role-91). Never attach the role reification with `:mod`, and never repeat the person inside it.
- Named persons in Chinese: `individual-person`.
- Names: one `:op` per segmented token. 香港 中文 大学 → "香港" "中文" "大学"; 四川 高等 检察厅 → three ops; 维基 新闻 → `newspaper` with "维基" "新闻".
- Entity types: 香港 and 深圳 are `city`. The gold made 政府 / 官方 a government-organization only when it is used as a name. Common nouns (局, 当局, 政府 in general) stay plain concepts.
- Degree words stay as concept nodes: 非常/十分/很 → `:degree (s / 非常)` or `:mod (很)`, not `:degree intensifier`. 最高 / 新高 / 最早 → `have-degree-91 (:ARG2 高 :ARG3 最)` on the entity.
- Adverbs 仍, 亦, 也, 已经, 均, 都, 又, 只, 同样, 必须, 才能 are kept as `:mod` concepts on the event.
- 无法 X / 只能 X / 不得不: keep X as the event, with `:mod 无法` (X full-negative) or `:mod 只能`. Do not make 无法-01 or 只能-00 a predicate.
- Lines with two sentences (a 。 inside the line): the gold used `(and :snt1 … :snt2 …)` rather than multi-sentence.
- Reported speech: the speech verb (表示, 说, 指) takes the content as `:ARG1`, or `:quote` when it is a direct quotation in “ ”. Do not add a back-pointing `:quote` on every inner clause.
- Sense numbers: prefer `-01` for common verbs found in PropBank (建立-01, 执政-01, 开考-01, 重考-01, 准许-01, 允许-01). Check with `propbank_lookup` and use `-00` only when the word has no entry.
- 等 after a list → `include-91` (list `:ARG1`, the category `:ARG2`), or list items under `and` plus 等.

## Practice document 1 (zh-t0011)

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
            :mod 贞孝
            :mod 节烈)
        :ARG2 (s1q / 牌坊
            :quant (一)
            :unit (种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化
                :possessor (s1z / country
                    :name (s1n / name
                        :op1 "中国"))))
        :temporal (s1d / 古代)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod 贞孝
        :mod 节烈)
    :ARG2 (s2c / 产物
        :ARG1-of (s2e / 衍生-01
            :cause (s2z / 制度
                :mod (s2t / 旌表
                    :mod 贞节)
                :possessor (s2s / 社会
                    :mod 封建
                    :possessor (s2cn / country
                        :name (s2n / name
                            :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod 贞孝
            :mod 节烈)
        :ARG2 (s3r / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3s / 守节-01
                        :ARG0 (s3w / 女性)
                        :aspect activity)
                    :mod (s3h / 守孝-00
                        :ARG0 s3w
                        :aspect activity))
                :aspect performance))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3o / 社会
            :mod (s3cn / country
                :name (s3n / name
                    :op1 "中国")))
        :ARG1 (and
            :op1 (s3q / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3y / 孝义))
        :mod 非常
        :temporal (s3t / 时代
            :mod 封建)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4c / have-cause-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4p / 牌坊
            :mod 贞孝
            :mod 节烈)
        :ARG2 (s4l / include-91
            :ARG1 (and
                :op1 贞节
                :op2 贞寿
                :op3 贞烈
                :op4 节孝
                :op5 节烈)
            :ARG2 (s4b / 牌坊))
        :mod 亦
        :aspect performance)
    :ARG2 (s4x / 有-01
        :ARG0 (s4y / 事迹
            :mod 生平
            :possessor (s4r / 人士
                :ARG1-of (s4q / 表扬-01
                    :aspect performance)))
        :ARG1 (s4z / 同-00
            :polarity -
            :aspect state)
        :mod 均
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5t / 旌表
                :mod 贞节))
        :temporal (s5q / 秦代)
        :mod 早
        :mod 已经
        :aspect state)
    :ARG2 (and-contrast
        :op1 (s5r / 追溯-02
            :ARG0 (s5j / 记载
                :mod 最早
                :topic (s5p / 牌坊
                    :mod 贞孝
                    :mod 节烈))
            :ARG1 (s5m / 明代)
            :aspect performance)
        :op2 (s5g / 得到-01
            :ARG0 s5p
            :ARG1 (s5f / 保证
                :mod 法制)
            :temporal (s5n / 年间
                :mod (s5m2 / 明代))
            :mod 亦
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod 贞孝
        :mod 节烈)
    :temporal (s6t / 代
        :quant 二
        :mod 明清)
    :place (s6l / 地
        :mod 各
        :part-of (s6c / country
            :name (s6n / name
                :op1 "中国")))
    :mod 大肆
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7p / 拨发-01
        :ARG0 (s7d / 当局
            :mod 政府)
        :ARG1 (s7y / 银两)
        :purpose (s7b / 兴建-01
            :ARG1 (s7t / 牌坊
                :mod 贞孝
                :mod 节烈)
            :aspect performance)
        :temporal (s7c / 清代)
        :aspect performance)
    :ARG2 (s7k / 种
        :quant (一)
        :mod 其中
        :part-of (s7m / 方法
            :quant (三)
            :unit (种)
            :mod (s7x / 表扬-01
                :ARG0 (s7o / 朝廷)
                :ARG1 (s7r / 旌表
                    :mod 贞节)
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / have-cause-91
    :ARG1 (s8e / 设立-01
        :ARG0 (s8d / 当局
            :mod 清代)
        :ARG1 (s8j / 节孝祠)
        :place (s8zh / 地
            :mod 各
            :part-of (s8co / country
                :name (s8cn / name
                    :op1 "中国")))
        :mod 最后
        :aspect performance)
    :ARG2 (s8f / 达到-01
        :ARG1 (s8x / 效果
            :purpose (s8y / 彰显-00
                :ARG1 (and
                    :op1 (s8w / 守节-01
                        :aspect activity)
                    :op2 (s8v / 守孝-00
                        :aspect activity))
                :aspect performance))
        :cause (s8h / have-mod-91
            :ARG1 (s8n / 数目
                :possessor (s8b / 银两
                    :ARG1-of (s8g / 拨发-01
                        :aspect performance)))
            :ARG2 有限
            :aspect state)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / 实行-01
    :ARG0 (s9g / 政府
        :mod 北洋)
    :ARG1 (s9t / 旌表
        :mod 贞节)
    :temporal (s9b / 建立-01
        :ARG1 (s9c / country
            :name (s9n / name
                :op1 "中华民国")))
    :mod 仍
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10c / 遭到-00
    :ARG1 (s10i / 冲击-01
        :ARG1 (s10h / 习惯
            :mod 风俗
            :ARG1-of (s10q / 要求-01
                :ARG1 (s10k / 恪守-01
                    :ARG0 (s10f / 女性)
                    :ARG1 (s10z / 贞节)
                    :aspect activity)
                :aspect state))
        :cause (s10g / 倡议
            :topic (and
                :op1 (s10j / 解放-01
                    :ARG1 s10f
                    :aspect performance)
                :op2 (s10m / 平等
                    :mod 男女))
            :ARG1-of (s10y / 引发-01
                :ARG0 (s10x / 运动
                    :mod 新
                    :mod 文化)
                :aspect performance))
        :aspect performance)
    :mod 但
    :mod 不久)

# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name
            :op1 "国民"
            :op2 "政府"))
    :ARG1 (s11t / 旌表
        :mod 贞节)
    :temporal (s11e / 执政-01
        :ARG0 s11g
        :aspect performance)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12k / 考查-01
    :ARG0 (s12g / government-organization
        :name (s12gn / name
            :op1 "文物局")
        :place (s12c / county
            :name (s12cn / name
                :op1 "衡阳县")
            :part-of (s12pv / province
                :name (s12pn / name
                    :op1 "湖南省")
                :part-of (s12co / country
                    :name (s12cw / name
                        :op1 "中华"
                        :op2 "人民"
                        :op3 "共和国")))))
    :ARG1 (s12f / 发现-01
        :ARG0 s12g
        :ARG1 (s12p / 牌坊
            :mod 贞孝
            :mod 节烈
            :quant (一)
            :unit (座)
            :mod 最后
            :ARG1-of (s12e / 存在-01
                :ARG0 (s12zh / country
                    :name (s12zn / name
                        :op1 "中国"))
                :mod 现
                :aspect state)
            :ARG1-of (s12h / 考证-01
                :mod 可
                :ARG1 (s12t / 时间
                    :possessor s12p)
                :aspect state)))
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (这)
            :unit (座))
        :ARG1 (s13v / 村
            :mod 柳树
            :part-of (s13t / 镇
                :mod 台源
                :part-of (s13x / 县
                    :mod 该)))
        :aspect state)
    :op2 (s13i / identity-91
        :ARG1 s13p
        :ARG2 (s13b / 建-01
            :ARG0 (s13m / 村民
                :mod 当地)
            :ARG1 s13p
            :affectee (s13q / individual-person
                :name (s13n / name
                    :op1 "廖黄氏")
                :mod 寡妇
                :ARG0-of (s13g / 守节-01
                    :aspect activity))
            :temporal (s13d / date-entity
                :year 1921)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect state)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant 四
            :ARG1-of (s14h / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14xn / name
                        :op1 "徐世昌")
                    :ARG1-of (have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14cn / name
                                :op1 "中华民国"))
                        :ARG3 (s14zz / 总统
                            :mod 大
                            :ord (s14o / ordinal-entity
                                :value 2))))
                :aspect performance)
            :value (s14sv / string-entity
                :value "节励松筠"))
        :ARG2 s14s
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15s / 同-00
        :polarity -
        :ARG1 (s15f / 形式
            :mod 建筑)
        :cause (s15i / 因应-01
            :ARG0 s15f
            :ARG1 (s15d / 地区
                :mod 各)
            :aspect state)
        :mod 略
        :aspect state)
    :ARG2 (and-contrast
        :op1 (s15a1 / identity-91
            :ARG1 s15f
            :ARG2 (s15m / 形式
                :mod 牌楼)
            :mod 一般
            :aspect state)
        :op2 (s15a2 / identity-91
            :ARG1 (s15n / 形式
                :mod 少数)
            :ARG2 (s15o / 形式
                :mod 墓碑)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16w / 字
            :quant 四
            :mod 大
            :mod 上面
            :ARG1-of (s16u / 用-01
                :mod 常
                :aspect state))
        :ARG2 (s16l / include-91
            :ARG1 (and
                :op1 钦
                :op2 旌
                :op3 节
                :op4 孝)
            :ARG2 s16w)
        :aspect state)
    :op2 (or
        :op1 (s16r / 记载-01
            :place (s16q / 其下)
            :ARG1 (s16e / 事迹
                :topic (s16g / 节妇)
                :mod (s16f / 资料
                    :mod 相))
            :aspect state)
        :op2 (s16a2 / 附-01
            :ARG1 (and
                :op1 对联
                :op2 诗句)
            :mod 相关
            :ARG2 (s16y / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17b / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod 贞孝
            :mod 节烈)
        :mod 才能
        :aspect state)
    :ARG2 (s17g / 得到-01
        :ARG0 s17p
        :ARG1 (s17a / 准许-01
            :ARG0 (s17o / 官方)
            :ARG1 s17p
            :aspect state)
        :mod 必须
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18m / 掌控-01
        :ARG0 (s18d / 官
            :mod 地方)
        :ARG1 (s18p / 程序
            :mod 建造)
        :aspect state)
    :op2 (consecutive
        :op1 (s18r / 报告-01
            :ARG0 s18d
            :ARG2 (s18sh / 督抚
                :mod 直省)
            :temporal (s18q / 查访-01
                :ARG0 s18d
                :aspect performance)
            :aspect performance)
        :op2 (s18j / 奏请-00
            :ARG0 s18d
            :ARG1 (s18l / 旌表)
            :ARG2 (s18g / government-organization
                :name (s18n / name
                    :op1 "礼部"))
            :temporal (s18u / 上报-00
                :ARG2 s18g
                :aspect performance)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19f / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (and
            :op1 (s19j / 人
                :ARG1-of (s19q / 褒扬-01
                    :aspect performance))
            :op2 (s19r / 家属)
            :op3 (s19c / 同乡))
        :ARG2 (and
            :op1 (s19k / 建-01
                :ARG0 s19c
                :ARG1 (s19o / 坊)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19c
                :ARG1 (s19n / 碑)
                :aspect performance))
        :temporal (s19t / 时期
            :mod (s19p / 政府
                :mod 北洋))
        :aspect performance)
    :op2 (s19z / 撰写-01
        :ARG0 (s19y / 官员
            :mod 地方)
        :ARG1 (s19x / 碑文)
        :mod 亦
        :mod 亲
        :aspect performance))

# ::snt 20
# sentence level graph:
(have-example-91
    :ARG1 (implicit-predicate)
    :ARG2 (s20w / 撰写-01
        :ARG0 (s20h / individual-person
            :name (s20n / name
                :op1 "黄绶")
            :ARG1-of (have-org-role-92
                :ARG2 (s20g / government-organization
                    :name (s20gn / name
                        :op1 "四川"
                        :op2 "高等"
                        :op3 "检察厅"))
                :ARG3 (s20z / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20q / individual-person
            :name (s20qn / name
                :op1 "牛萧福贞")
            :mod 寡妇
            :ARG0-of (s20v / 惨死-01
                :place (s20c / city
                    :name (s20cn / name
                        :op1 "成都"))
                :aspect performance))
        :temporal (s20d / 民国
            :year 十三
            :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21h / 有-03
        :ARG0 (s21d / 地区
            :mod 台金)
        :ARG1 (s21p / 牌坊
            :quant 10
            :unit (座)
            :mod 至少
            :mod 贞孝
            :mod 节烈)
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21k / 坊
            :mod 节孝
            :possessor (s21m / 母
                :possessor (s21j / individual-person
                    :name (s21n / name
                        :op1 "邱良功")))
            :part-of s21p
            :ARG0-of (s21o / 位于-01
                :ARG1 (s21c / county
                    :name (s21cn / name
                        :op1 "金门"
                        :op2 "县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod 国定)
        :mod 更
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 包括-01
    :ARG0 (s22t / 牌坊
        :mod 其他
        :mod 有名
        :mod 贞孝
        :mod 节烈)
    :ARG1 (and
        :op1 (s22b / 坊
            :mod 贞孝
            :possessor (s22l / individual-person
                :name (s22ln / name
                    :op1 "林氏"))
            :ARG0-of (s22ll / 位于-01
                :ARG1 (s22c / city-district
                    :name (s22cn / name
                        :op1 "大甲"
                        :op2 "区")
                    :part-of (s22ct / city
                        :name (s22ctn / name
                            :op1 "台中市")))
                :aspect state))
        :op2 (s22d / 坊
            :mod 节孝
            :possessor (s22p / individual-person
                :name (s22pn / name
                    :op1 "黄氏"))
            :ARG0-of (s22pl / 位于-01
                :ARG1 (s22e / park
                    :name (s22en / name
                        :op1 "二二八"
                        :op2 "和平"
                        :op3 "纪念"
                        :op4 "公园")
                    :part-of (s22ct2 / city
                        :name (s22ct2n / name
                            :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23nn / name
            :op1 "厦门"
            :op2 "晚报"))
    :ARG1 (and-contrast
        :op1 (s23h / 有-03
            :ARG0 (s23c / city
                :name (s23cn / name
                    :op1 "厦门市")
                :part-of (s23p / province
                    :name (s23pn / name
                        :op1 "福建省")))
            :ARG1 (s23t / 牌坊
                :quant 11
                :unit (座)
                :mod 总共
                :mod 贞孝
                :mod 节烈)
            :mod 现在
            :mod 还
            :aspect state)
        :op2 (s23h2 / 有-03
            :ARG0 (s23q / province
                :name (s23qn / name
                    :op1 "湖南省"))
            :ARG1 (s23w / 牌坊
                :quant 1
                :unit (座)
                :mod 至少)
            :aspect state))
    :temporal (s23d / date-entity
        :year 2013)
    :mod 根据
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24s / 社会
        :mod 现代)
    :ARG1 (and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod 贞节)
            :ARG1 (s24f / 自由
                :possessor (s24g / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24d / 社会
                    :mod 封建))
            :aspect state))
    :mod 普遍
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / 认为-01
    :ARG0 (s25s / 学者
        :mod 现代
        :mod 有)
    :ARG1 (and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 牌坊
                :mod 贞节)
            :ARG2 (s25t / 工具
                :purpose (s25y / 炫耀-00
                    :ARG0 (s25j / 人家
                        :mod 大户
                        :mod 富有)
                    :ARG1 (s25h / 地位
                        :mod 显赫
                        :possessor s25j)
                    :aspect performance))
            :mod 其实
            :aspect state)
        :op2 (s25f / 进行-01
            :ARG1 (s25k / 关怀-01
                :ARG0 s25j
                :ARG1 (s25m / 妇女
                    :ARG0-of (s25n / 守节-01
                        :aspect activity))
                :mod 真正
                :aspect state)
            :mod 并未
            :aspect activity))
    :mod 亦
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1i2)
        (s1d :contained s1i2)
        (document-creation-time :overlap s2i)
        (document-creation-time :before s2e)
        (document-creation-time :before s3i)
        (document-creation-time :before s3k)
        (document-creation-time :before s3b)
        (document-creation-time :before s3s)
        (document-creation-time :before s3h)
        (s3t :contained s3k)
        (document-creation-time :overlap s4d)
        (document-creation-time :overlap s4x)
        (document-creation-time :overlap s4z)
        (document-creation-time :before s4q)
        (document-creation-time :overlap s5e)
        (s5q :after s5e)
        (document-creation-time :before s5r)
        (document-creation-time :before s5g)
        (s5n :contained s5g)
        (s6t :contained s6b)
        (document-creation-time :before s6b)
        (document-creation-time :before s7a)
        (document-creation-time :before s7p)
        (document-creation-time :before s7b)
        (document-creation-time :before s7x)
        (s7c :contained s7p)
        (document-creation-time :before s8e)
        (document-creation-time :before s8f)
        (document-creation-time :before s8h)
        (document-creation-time :before s8g)
        (document-creation-time :before s8x)
        (document-creation-time :before s8y)
        (document-creation-time :before s8w)
        (document-creation-time :before s8v)
        (document-creation-time :before s9a)
        (document-creation-time :before s9b)
        (s9b :after s9a)
        (document-creation-time :before s10c)
        (document-creation-time :before s10i)
        (document-creation-time :before s10q)
        (document-creation-time :before s10k)
        (document-creation-time :before s10y)
        (document-creation-time :before s10j)
        (document-creation-time :before s11a)
        (document-creation-time :before s11e)
        (s11e :after s11a)
        (document-creation-time :before s12k)
        (document-creation-time :before s12f)
        (s12d :contained s12k)
        (document-creation-time :overlap s12e)
        (document-creation-time :overlap s12h)
        (document-creation-time :overlap s13w)
        (document-creation-time :overlap s13i)
        (document-creation-time :before s13b)
        (document-creation-time :before s13g)
        (s13d :contained s13b)
        (document-creation-time :overlap s14f)
        (document-creation-time :overlap s14k)
        (document-creation-time :before s14h)
        (document-creation-time :overlap s15s)
        (document-creation-time :overlap s15i)
        (document-creation-time :overlap s15a1)
        (document-creation-time :overlap s15a2)
        (document-creation-time :overlap s16i)
        (document-creation-time :overlap s16u)
        (document-creation-time :overlap s16r)
        (document-creation-time :overlap s16a2)
        (document-creation-time :overlap s17b)
        (document-creation-time :overlap s17g)
        (document-creation-time :overlap s17a)
        (document-creation-time :overlap s18m)
        (document-creation-time :overlap s18r)
        (document-creation-time :overlap s18q)
        (document-creation-time :overlap s18j)
        (document-creation-time :overlap s18u)
        (document-creation-time :before s19f)
        (document-creation-time :before s19k)
        (document-creation-time :before s19l)
        (document-creation-time :before s19q)
        (document-creation-time :before s19z)
        (s19t :contained s19f)
        (document-creation-time :before s20w)
        (document-creation-time :before s20v)
        (s20d :contained s20w)
        (document-creation-time :overlap s21h)
        (document-creation-time :overlap s21o)
        (document-creation-time :before s21l)
        (document-creation-time :overlap s22a)
        (document-creation-time :overlap s22ll)
        (document-creation-time :overlap s22pl)
        (document-creation-time :before s23r)
        (s23d :contained s23r)
        (document-creation-time :overlap s23h)
        (document-creation-time :overlap s23h2)
        (document-creation-time :overlap s24a)
        (document-creation-time :overlap s24b)
        (document-creation-time :overlap s24i)
        (document-creation-time :overlap s25a)
        (document-creation-time :overlap s25i)
        (document-creation-time :overlap s25y)
        (document-creation-time :overlap s25f)
        (document-creation-time :overlap s25k)
        (document-creation-time :before s25n))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1i2)
        (author :full-affirmative s2i)
        (author :full-affirmative s2e)
        (author :full-affirmative s3i)
        (author :full-affirmative s3b)
        (author :full-affirmative s3s)
        (author :full-affirmative s3h)
        (author :full-affirmative s3k)
        (author :full-affirmative s4d)
        (author :full-affirmative s4x)
        (author :full-affirmative s4z)
        (author :full-affirmative s4q)
        (author :full-affirmative s5e)
        (author :full-affirmative s5r)
        (author :full-affirmative s5g)
        (author :full-affirmative s6b)
        (author :full-affirmative s7a)
        (author :full-affirmative s7p)
        (author :full-affirmative s7b)
        (author :full-affirmative s7x)
        (author :full-affirmative s8e)
        (author :full-negative s8f)
        (author :full-affirmative s8h)
        (author :full-affirmative s8g)
        (author :full-affirmative s8x)
        (author :full-affirmative s8y)
        (author :full-affirmative s8w)
        (author :full-affirmative s8v)
        (author :full-affirmative s9a)
        (author :full-affirmative s9b)
        (author :full-affirmative s10c)
        (author :full-affirmative s10i)
        (author :full-affirmative s10q)
        (author :full-affirmative s10k)
        (author :full-affirmative s10y)
        (author :full-affirmative s10j)
        (author :full-affirmative s11a)
        (author :full-affirmative s11e)
        (author :full-affirmative s12k)
        (author :full-affirmative s12f)
        (author :full-affirmative s12e)
        (author :partial-affirmative s12h)
        (author :full-affirmative s13w)
        (author :full-affirmative s13i)
        (author :full-affirmative s13b)
        (author :full-affirmative s13g)
        (author :full-affirmative s14f)
        (author :full-affirmative s14k)
        (author :full-affirmative s14h)
        (author :full-affirmative s15s)
        (author :full-affirmative s15i)
        (author :full-affirmative s15a1)
        (author :full-affirmative s15a2)
        (author :full-affirmative s16i)
        (author :full-affirmative s16u)
        (author :partial-affirmative s16r)
        (author :full-affirmative s16a2)
        (author :full-affirmative s17b)
        (author :full-affirmative s17g)
        (author :full-affirmative s17a)
        (author :full-affirmative s18m)
        (author :full-affirmative s18r)
        (author :full-affirmative s18q)
        (author :full-affirmative s18j)
        (author :full-affirmative s18u)
        (author :full-affirmative s19f)
        (author :full-affirmative s19k)
        (author :full-affirmative s19l)
        (author :full-affirmative s19q)
        (author :full-affirmative s19z)
        (author :full-affirmative s20w)
        (author :full-affirmative s20v)
        (author :full-affirmative s21h)
        (author :full-affirmative s21o)
        (author :full-affirmative s21l)
        (author :full-affirmative s22a)
        (author :full-affirmative s22ll)
        (author :full-affirmative s22pl)
        (author :full-affirmative s23r)
        (author :full-affirmative s23h)
        (author :full-affirmative s23h2)
        (author :full-affirmative s24a)
        (author :full-affirmative s24b)
        (author :full-affirmative s24i)
        (author :full-affirmative s25a)
        (author :full-affirmative s25i)
        (author :full-affirmative s25y)
        (author :full-negative s25f)
        (author :full-negative s25k)
        (author :full-affirmative s25n))
    :coref ((s1p :same-entity s2p)
        (s1p :same-entity s3p)
        (s1p :same-entity s4p)
        (s1p :same-entity s5p)
        (s1p :same-entity s6p)
        (s1p :same-entity s7t)
        (s1p :same-entity s12p)
        (s12p :same-entity s13p)
        (s13p :same-entity s14p)
        (s1p :same-entity s17p)
        (s1p :same-entity s24p)
        (s24p :same-entity s25p)
        (s1z :same-entity s2cn)
        (s1z :same-entity s3cn)
        (s1z :same-entity s6c)
        (s1z :same-entity s8co)
        (s1z :same-entity s12zh)
        (s9c :same-entity s14c)
        (s9g :same-entity s19p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1b / 贞孝)
            :mod (s1j / 节烈))
        :ARG2 (s1q / 牌坊
            :quant (s1y / 一)
            :unit (s1k / 种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :temporal (s1g / 古代
                :mod (s1cn / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2b / 贞孝)
        :mod (s2j / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2e / 衍生-01
            :cause (s2z / 制度
                :mod (s2t / 旌表)
                :mod (s2q / 贞节)
                :possessor-of (s2sh / 社会
                    :mod (s2f / 封建)
                    :possessor-of (s2cn / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3b1 / 贞孝)
            :mod (s3b2 / 节烈))
        :ARG2 (s3r / 奖励
            :purpose (s3bb / 表扬-01
                :ARG1 (s3q / 行为
                    :possessor-of (s3w / 女性)
                    :mod (s3s / 守节-01
                        :ARG0 s3w
                        :aspect activity)
                    :mod (s3t / 守孝-00
                        :ARG0 s3w
                        :aspect activity))
                :aspect performance))
        :mod 则
        :aspect state)
    :ARG2 (s3y / 看重-01
        :ARG0 (s3c / 社会
            :mod (s3cn / country
                :name (s3nn / name :op1 "中国")))
        :ARG1 (s3and / and
            :op1 (s3o / 贞操
                :possessor-of (s3f / 妇女))
            :op2 (s3g / 孝义
                :possessor-of s3f))
        :temporal (s3e / 时代
            :mod 封建)
        :mod 非常
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4z / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4b / 贞孝节烈))
        :ARG2 (s4inc / include-91
            :ARG1 (s4and / and
                :op1 (s4c1 / 贞节)
                :op2 (s4c2 / 贞寿)
                :op3 (s4c3 / 贞烈)
                :op4 (s4c4 / 节孝)
                :op5 (s4c5 / 节烈))
            :ARG2 (s4bb / 牌坊))
        :mod 亦
        :aspect performance)
    :ARG2 (s4x / 有-01
        :ARG0 (s4e / 事迹
            :mod (s4sp / 生平)
            :possessor-of (s4r / 人士
                :quant 每
                :unit 个
                :ARG1-of (s4t / 表扬-01
                    :aspect performance)))
        :ARG1 (s4d / 同-01
            :polarity -)
        :mod 均
        :aspect state))

# ::snt 5
# sentence level graph:
(s5r / and-contrast
    :op1 (s5b / but-91
        :ARG1 (s5e / 存在-01
            :ARG1 (s5sys / 制度
                :mod (s5t / 旌表)
                :mod (s5q / 贞节))
            :temporal (s5qin / 秦代)
            :mod 已经
            :aspect state)
        :ARG2 (s5f / 追溯-02
            :ARG0 (s5rec / 记载
                :mod 最早
                :topic (s5p / 牌坊
                    :mod (s5b2 / 贞孝)
                    :mod (s5j / 节烈)))
            :ARG1 (s5mg / 明代)
            :aspect performance))
    :op2 (s5g / 得到-01
        :ARG0 (s5p2 / 牌坊
            :mod (s5b3 / 贞孝)
            :mod (s5j2 / 节烈))
        :ARG1 (s5bz / 保证
            :mod (s5fz / 法制))
        :temporal (s5y / 年间
            :mod (s5mg2 / 明代))
        :mod 亦
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6z / 贞孝节烈))
    :temporal (s6d / 代
        :quant 二
        :mod (s6m / 明清))
    :place (s6cn / country
        :name (s6n / name :op1 "中国")
        :part (s6x / 地方
            :quant 各))
    :mod 大肆
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod 政府)
        :ARG1 (s7yl / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7z / 贞孝节烈))
            :aspect performance)
        :temporal (s7qin / 清代)
        :aspect performance)
    :ARG2 (s7m / 方法
        :quant 一
        :unit 种
        :part-of (s7f / 方法
            :quant 三
            :unit 种
            :mod (s7ff / 旌表)
            :purpose (s7t / 表扬-01
                :ARG0 (s7cc / 朝廷)
                :ARG1 (s7qq / 贞节)
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / have-cause-91
    :ARG1 (s8sj / 设立-01
        :ARG0 (s8g / 当局
            :temporal (s8q1 / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8cn / country
            :name (s8n / name :op1 "中国")
            :part (s8d / 地方
                :quant 各))
        :mod 最后
        :aspect performance)
    :ARG2 (s8q / 达到-01
        :ARG1 (s8e / 效果
            :ARG1-of (s8w / 彰显-00
                :ARG1 (s8ii / 守节-01
                    :mod 守孝
                    :aspect activity)))
        :cause (s8x / have-mod-91
            :ARG1 (s8n2 / 数目
                :possessor-of (s8y / 银两
                    :purpose (s8bu / 建-01
                        :ARG1 (s8p / 牌坊)
                        :aspect performance)))
            :ARG2 (s8yx / 有限)
            :aspect state)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9nn / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9j / 旌表
        :mod (s9q / 贞节))
    :temporal (s9a / 建立-01
        :ARG1 (s9c / country
            :name (s9n / name :op1 "中华民国"))
        :aspect performance)
    :mod 仍
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 遭到-01
    :ARG0 (s10h / 习惯
        :mod 风俗
        :ARG1-of (s10k / 要求-02
            :ARG1 (s10v / 女性)
            :ARG2 (s10q / 恪守-01
                :ARG0 s10v
                :ARG1 (s10w / 贞节)
                :aspect activity)
            :aspect performance))
    :ARG1 (s10c / 冲击)
    :cause (s10x / 引发-01
        :ARG0 (s10rr / 运动
            :mod 新文化)
        :ARG1 (s10and / and
            :op1 (s10j / 解放-01
                :ARG1 (s10nv / 女性)
                :aspect performance)
            :op2 (s10y / 倡议
                :mod (s10p / 平等
                    :mod 男女)))
        :aspect performance)
    :temporal 不久
    :mod 即
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11b / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民" :op2 "政府"))
    :ARG1 (s11j / 旌表
        :mod (s11q / 贞节))
    :temporal (s11a / 执政-01
        :ARG0 s11g
        :aspect performance)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12k / 考查-01
    :ARG0 (s12o / 文物局
        :part-of (s12co / county
            :name (s12n2 / name :op1 "衡阳县")))
    :ARG1 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 (s12p / 牌坊
            :quant (s12y / 一)
            :unit (s12z / 座)
            :mod (s12zh / 最后)
            :mod (s12b / 贞孝)
            :mod (s12j / 节烈)
            :ARG1-of (s12ex / 存在-01
                :ARG0 (s12cnn / country
                    :name (s12cn / name :op1 "中国"))
                :mod 现
                :aspect state)
            :ARG1-of (s12ka / 考证-01
                :ARG1 (s12t / 时间)
                :mod 可
                :aspect activity))
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13r / and
    :op1 (s13l / 位于-01
        :ARG0 (s13p / 牌坊
            :quant 这
            :unit 座)
        :ARG1 (s13v / 村
            :mod 柳树
            :part-of (s13t / 镇
                :mod 台源
                :part-of (s13x / 县
                    :mod 该)))
        :aspect state)
    :op2 (s13i / identity-91
        :ARG1 s13p
        :ARG2 (s13b / 建-01
            :ARG0 (s13vm / 村民
                :mod 当地)
            :ARG1 s13p
            :affectee (s13w / individual-person
                :name (s13nm / name :op1 "廖黄氏")
                :mod 寡妇
                :ARG0-of (s13sj / 守节-01
                    :aspect activity))
            :temporal (s13d / date-entity
                :year 1921)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14r / and-contrast
    :op1 (s14c / 放-01
        :ARG1 (s14b / 石匾)
        :place (s14p / 牌坊)
        :aspect performance)
    :op2 (s14e / 刻-01
        :ARG1 (s14w / 字
            :quant 四
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14xu / individual-person
                    :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14ro / have-org-role-92
                        :ARG2 (s14gg / country
                            :name (s14gn / name :op1 "中华民国"))
                        :ARG3 (s14zx / 总统
                            :ord (s14or / ordinal-entity
                                :value 二))
                        :aspect state))
                :ARG1 (s14str / string-entity
                    :value "节励松筠")
                :aspect performance))
        :place s14b
        :mod 则
        :aspect performance))

# ::snt 15
# sentence level graph:
(but-91
    :ARG1 (s15y / 有-01
        :ARG0 (s15f / 形式
            :mod (s15b / 建筑)
            :ARG0-of (s15ya / 因应-01
                :ARG1 (s15g / 地区
                    :quant 各)
                :aspect performance))
        :ARG1 (s15dt / 同-01
            :polarity -)
        :mod 略
        :aspect state)
    :ARG2 (and-contrast
        :op1 (s15i1 / identity-91
            :ARG1 s15f
            :ARG2 (s15m / 形式
                :mod 牌楼)
            :mod 一般
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15sy / 形式
                :quant 少数)
            :ARG2 (s15tomb / 形式
                :mod 墓碑)
            :mod 则
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16and / and
    :op1 (s16i / identity-91
        :ARG1 (s16zi / 字
            :quant 四
            :mod 大
            :place (s16sh / 上面)
            :ARG1-of (s16cy / 常用-01
                :mod 常
                :aspect habitual))
        :ARG2 (s16inc / include-91
            :ARG1 (s16and2 / and
                :op1 (s16c1 / 钦)
                :op2 (s16c2 / 旌)
                :op3 (s16c3 / 节)
                :op4 (s16c4 / 孝))
            :ARG2 s16zi)
        :aspect state)
    :op2 (s16or / or
        :op1 (s16j / 记载-01
            :place (s16xia / 其下)
            :ARG1 (s16zl / 事迹
                :mod (s16zs / 资料)
                :possessor-of (s16nf / 节妇))
            :mod 可能
            :aspect performance)
        :op2 (s16fu / 附-00
            :place (s16lc / 两侧)
            :ARG1 (s16dl / 对联
                :mod 相关)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17g / 得到-01
    :ARG0 (s17p / 牌坊
        :mod (s17z / 贞孝节烈))
    :ARG1 (s17k / 准许-01
        :ARG0 (s17gv / 官方)
        :ARG1 s17p
        :ARG2 (s17b / 兴建-01
            :ARG1 s17p
            :mod 才能
            :aspect performance)
        :aspect performance)
    :mod 必须
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 掌控-01
        :ARG0 (s18o / 官
            :mod 地方)
        :ARG1 (s18cp / 程序
            :mod (s18j / 建造-01
                :aspect performance))
        :aspect performance)
    :op2 (s18c / 报告-01
        :ARG0 s18o
        :ARG2 (s18gv2 / 督抚
            :mod 直省)
        :temporal (s18d / 查访-01
            :ARG0 s18o
            :aspect performance)
        :aspect performance)
    :op3 (s18e / 上报-01
        :ARG0 s18o
        :ARG2 (s18li / 礼部)
        :ARG1 (s18f / 奏请-00
            :ARG1 (s18zb / 旌表)
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19e / 允许-01
        :ARG0 (s19g / 政府
            :mod (s19n / 北洋))
        :ARG2 (s19b / 旌表
            :mod (s19q / 贞节)
            :ARG1 (s19and / and
                :op1 (s19p / 人
                    :ARG1-of (s19w / 褒扬-01
                        :aspect state))
                :op2 (s19f / 家属)
                :op3 (s19c / 同乡
                    :ARG0-of (s19x / 建-01
                        :ARG1 (s19y / 坊)
                        :affectee s19p
                        :aspect performance))))
        :temporal (s19t / 时期
            :mod (s19tp / 北洋 ))
        :aspect performance)
    :op2 (s19m / 撰写-01
        :ARG0 (s19go / 官员
            :mod 地方)
        :ARG1 (s19bw / 碑文)
        :mod 亲
        :mod 亦
        :aspect performance))

# ::snt 20
# sentence level graph:
(have-example-91
    :ARG1 (s20imp / implicit-predicate)
    :ARG2 (s20a / 撰写-01
        :ARG0 (s20h / person
            :name (s20hn / name :op1 "黄绶")
            :ARG1-of (s20ro / have-org-role-92
                :ARG2 (s20org / government-organization
                    :name (s20on / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20zh / 检察长)
                :aspect state))
        :ARG1 (s20bw / 碑文)
        :affectee (s20w / person
            :name (s20wn / name :op1 "牛萧福贞")
            :mod 寡妇
            :ARG0-of (s20ab / 死-01
                :mod 惨
                :place (s20cd / city
                    :name (s20cn / name :op1 "成都"))
                :aspect performance))
        :temporal (s20d / 民国
            :year 十三
            :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21h / 有-03
        :ARG0 (s21dd / 地区
            :mod 台金)
        :ARG1 (s21x / 牌坊
            :quant 10
            :unit 座
            :mod 至少
            :mod 贞孝
            :mod 节烈)
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21b / 节孝坊
            :mod (s21m / 邱良功)
            :mod (s21mu / 母)
            :mod 其中
            :ARG1-of (s21p / 位于-01
                :ARG1 (s21cty / 县
                    :mod 金门)
                :aspect state))
        :ARG2 (s21cu / 古迹
            :mod 国定)
        :mod 更
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 包括-01
    :ARG0 (s22x / 牌坊
        :mod 其他
        :mod 有名
        :mod 贞孝节烈)
    :ARG1 (s22and / and
        :op1 (s22b / 贞孝坊
            :mod 林氏
            :ARG1-of (s22p1 / 位于-01
                :ARG1 (s22c1 / 区
                    :mod 大甲
                    :part-of (s22c2 / city
                        :name (s22n1 / name :op1 "台中市"))))
        :op2 (s22b2 / 节孝坊
            :mod 黄氏
            :ARG1-of (s22p2 / 位于-01
                :ARG1 (s22c3 / park
                    :name (s22n2 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22c4 / city
                        :name (s22n3 / name :op1 "台北市")))))) 
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23nn / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23ac / and-contrast
        :op1 (s23h / 有-03
            :ARG0 (s23c1 / city
                :name (s23c1n / name :op1 "厦门市")
                :part-of (s23p1 / province
                    :name (s23p1n / name :op1 "福建省")))
            :ARG1 (s23x / 牌坊
                :quant 11
                :unit 座
                :mod 总共
                :mod 贞孝节烈)
            :mod 还
            :mod 现在
            :aspect state)
        :op2 (s23h2 / 有-03
            :ARG0 (s23pv / province
                :name (s23pvn / name :op1 "湖南省"))
            :ARG1 (s23z / 牌坊
                :quant 1
                :unit 座
                :mod 至少)
            :mod 则
            :aspect state))
    :temporal (s23d / date-entity
        :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24s / 社会
        :mod 现代)
    :ARG1 (s24i / identity-91
        :ARG1 (s24b / 束缚-01
            :ARG0 (s24x / 牌坊
                :mod 贞节)
            :ARG1 (s24zy / 自由
                :possessor-of (s24nv / 女子))
            :aspect performance)
        :ARG2 (s24t / 糟粕
            :possessor-of (s24so / 社会
                :mod 封建))
        :aspect state)
    :mod 普遍
    :aspect state)

# ::snt 25
# sentence level graph:
(and-contrast
    :op1 (s25y / 有-03
        :ARG1 (s25xu / 学者
            :mod 现代
            :ARG0-of (s25r / 认为-01
                :mod 亦
                :ARG1 (s25i / identity-91
                    :ARG1 (s25x / 牌坊
                        :mod 贞节)
                    :ARG2 (s25g / 工具
                        :purpose (s25xy / 炫耀-01
                            :ARG0 (s25h / 人家
                                :mod 富有
                                :mod 大户)
                            :ARG1 (s25dl / 地位
                                :mod 显赫
                                :possessor-of s25h)
                            :aspect performance))
                    :mod 其实
                    :aspect state)
                :aspect state))
        :aspect state)
    :op2 (s25e / 进行-01
        :ARG0 s25h
        :ARG1 (s25f / 关怀-01
            :ARG0 s25h
            :ARG1 (s25wd / 妇女
                :ARG0-of (s25sj / 守节-01
                    :aspect activity))
            :mod 真正
            :aspect performance)
        :mod 并未
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :before s2e)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3y)
               (document-creation-time :before s3bb)
               (document-creation-time :before s3s)
               (document-creation-time :before s3t)
               (document-creation-time :overlap s4x)
               (document-creation-time :overlap s4d)
               (document-creation-time :before s4z)
               (document-creation-time :before s4t)
               (document-creation-time :before s5e)
               (document-creation-time :before s5f)
               (document-creation-time :before s5g)
               (document-creation-time :before s6b)
               (document-creation-time :overlap s7i)
               (document-creation-time :before s7b)
               (document-creation-time :before s7x)
               (document-creation-time :before s7t)
               (document-creation-time :before s8sj)
               (document-creation-time :before s8q)
               (document-creation-time :overlap s8x)
               (document-creation-time :before s8w)
               (document-creation-time :before s8bu)
               (document-creation-time :before s8ii)
               (document-creation-time :before s9b)
               (document-creation-time :before s9a)
               (s9b :before s9a)
               (document-creation-time :before s10r)
               (document-creation-time :before s10k)
               (document-creation-time :before s10q)
               (document-creation-time :before s10x)
               (document-creation-time :before s10j)
               (document-creation-time :before s11b)
               (document-creation-time :before s11a)
               (s11b :before s11a)
               (document-creation-time :before s12d)
               (s12d :contained s12k)
               (document-creation-time :before s12k)
               (document-creation-time :before s12f)
               (document-creation-time :overlap s12ex)
               (document-creation-time :overlap s12ka)
               (document-creation-time :overlap s13l)
               (document-creation-time :overlap s13i)
               (document-creation-time :before s13d)
               (s13d :contained s13b)
               (document-creation-time :before s13b)
               (document-creation-time :before s13sj)
               (document-creation-time :before s14c)
               (document-creation-time :before s14e)
               (document-creation-time :before s14t)
               (document-creation-time :overlap s15y)
               (document-creation-time :overlap s15ya)
               (document-creation-time :overlap s15i1)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16cy)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16fu)
               (document-creation-time :overlap s17g)
               (document-creation-time :overlap s17k)
               (document-creation-time :overlap s17b)
               (document-creation-time :before s18b)
               (document-creation-time :before s18c)
               (s18c :before s18b)
               (document-creation-time :before s18d)
               (document-creation-time :before s18e)
               (s18e :before s18c)
               (document-creation-time :before s18f)
               (document-creation-time :before s18j)
               (document-creation-time :before s19e)
               (document-creation-time :before s19b)
               (document-creation-time :overlap s19w)
               (document-creation-time :before s19x)
               (document-creation-time :before s19m)
               (document-creation-time :before s20a)
               (s20d :contained s20a)
               (document-creation-time :before s20d)
               (document-creation-time :before s20ab)
               (document-creation-time :overlap s21h)
               (document-creation-time :overlap s21l)
               (document-creation-time :overlap s21p)
               (document-creation-time :overlap s22a)
               (document-creation-time :overlap s22p1)
               (document-creation-time :overlap s22p2)
               (document-creation-time :before s23a)
               (s23d :contained s23a)
               (document-creation-time :before s23d)
               (document-creation-time :overlap s23h)
               (document-creation-time :overlap s23h2)
               (document-creation-time :overlap s24a)
               (document-creation-time :overlap s24i)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s25y)
               (document-creation-time :overlap s25r)
               (document-creation-time :overlap s25i)
               (document-creation-time :overlap s25xy)
               (document-creation-time :overlap s25e)
               (document-creation-time :overlap s25f)
               (document-creation-time :overlap s25sj))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s3i)
            (author :full-affirmative s3y)
            (author :full-affirmative s3bb)
            (author :full-affirmative s3s)
            (author :full-affirmative s3t)
            (author :full-affirmative s4z)
            (author :full-affirmative s4x)
            (author :full-affirmative s4d)
            (author :full-affirmative s4t)
            (author :full-affirmative s5e)
            (author :full-affirmative s5f)
            (author :full-affirmative s5g)
            (author :full-affirmative s6b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7t)
            (author :full-affirmative s8sj)
            (author :full-negative s8q)
            (author :full-affirmative s8x)
            (author :full-affirmative s8w)
            (author :full-affirmative s8bu)
            (author :full-affirmative s8ii)
            (author :full-affirmative s9a)
            (author :full-affirmative s9b)
            (author :full-affirmative s10r)
            (author :full-affirmative s10k)
            (author :full-affirmative s10q)
            (author :full-affirmative s10x)
            (author :full-affirmative s10j)
            (author :full-affirmative s11a)
            (author :full-affirmative s11b)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12ex)
            (author :full-affirmative s12ka)
            (author :full-affirmative s13l)
            (author :full-affirmative s13i)
            (author :full-affirmative s13b)
            (author :full-affirmative s13sj)
            (author :full-affirmative s14c)
            (author :full-affirmative s14e)
            (author :full-affirmative s14t)
            (author :full-affirmative s15y)
            (author :full-affirmative s15ya)
            (author :full-affirmative s15i1)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16cy)
            (author :full-affirmative s16i)
            (author :partial-affirmative s16j)
            (author :partial-affirmative s16fu)
            (author :full-affirmative s17g)
            (author :full-affirmative s17k)
            (author :full-affirmative s17b)
            (author :full-affirmative s18b)
            (author :full-affirmative s18c)
            (author :full-affirmative s18d)
            (author :full-affirmative s18e)
            (author :full-affirmative s18f)
            (author :full-affirmative s18j)
            (author :full-affirmative s19e)
            (author :full-affirmative s19b)
            (author :full-affirmative s19w)
            (author :full-affirmative s19x)
            (author :full-affirmative s19m)
            (author :full-affirmative s20a)
            (author :full-affirmative s20ab)
            (author :full-affirmative s21h)
            (author :full-affirmative s21l)
            (author :full-affirmative s21p)
            (author :full-affirmative s22a)
            (author :full-affirmative s22p1)
            (author :full-affirmative s22p2)
            (author :full-affirmative s23a)
            (author :full-affirmative s23h)
            (author :full-affirmative s23h2)
            (author :full-affirmative s24a)
            (author :full-affirmative s24i)
            (author :full-affirmative s24b)
            (author :full-affirmative s25y)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-affirmative s25xy)
            (author :full-negative s25e)
            (author :full-negative s25f)
            (author :full-affirmative s25sj))
    :coref ((s1p :same-entity s2p)
            (s1p :same-entity s3p)
            (s1p :same-entity s4p)
            (s1p :same-entity s5p)
            (s1p :same-entity s5p2)
            (s1p :same-entity s6p)
            (s1p :same-entity s7p)
            (s1p :same-entity s12p)
            (s1p :same-entity s13p)
            (s1p :same-entity s14p)
            (s1p :same-entity s17p)
            (s1p :same-entity s21x)
            (s1p :same-entity s24x)
            (s1p :same-entity s25x)
            (s1cn :same-entity s2cn)
            (s1cn :same-entity s3cn)
            (s1cn :same-entity s6cn)
            (s1cn :same-entity s8cn)
            (s1cn :same-entity s12cnn)
            (s9c :same-entity s14gg)
            (s9g :same-entity s19g))))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 贞孝; 节烈; 牌坊 :quant 一; 一; 牌坊 :unit 种; 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant None; None; 牌坊 :unit None; None; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 文化 :possessor country; identity-91 :temporal 古代; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 贞孝; 节烈; identity-91 :cause 制度; 贞节; 制度 :place 社会; 封建; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :cause 制度; 制度 :possessor 社会; 社会 :possessor country; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; 看重-01 :ARG1 and; and; and :op1 贞操; and :op2 孝义; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; 封建; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (7 more)
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect activity; 行为 :mod 守孝-00; 守孝-00; 守孝-00 :ARG0 女性; 守孝-00 :aspect activity; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 社会 :mod country ... (7 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and; and :op1 贞节; 贞节; and :op2 贞寿; 贞寿; and :op3 贞烈; 贞烈 ... (17 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 区分-02 :ARG2 include-91; include-91; include-91 :ARG1 None; None; None :op1 贞节; None :op2 贞寿; None :op3 贞烈; None :op4 节孝; None :op5 节烈 ... (10 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节; 贞节 :mod 旌表; 已经; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (9 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 旌表 :mod 贞节; but-91 :ARG2 None; None; None :op1 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最早; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 追溯-02 :ARG1 明代; None :op2 得到-01; 得到-01 :temporal 年间 ... (3 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 大肆
  you have, the gold does not: 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 兴建-01 :temporal 代; 代 :quant 二; 代 :mod 明清; 兴建-01 :place 地; 地; 地 :mod 各; country :part 地; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (4 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 s7x种; s7x种; s7x种 :quant None; None; s7x种 :mod 其中; 方法 :part s7x种; 方法 :quant None; None ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 拨发-01 :purpose 建-01; 建-01 ... (17 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 地; 地 :mod 各; country :part 地; 设立-01 :mod 最后; have-cause-91 :ARG2 达到-01; 效果 :purpose 彰显-00; 彰显-00; 彰显-00 :ARG1 None; None; None :op1 守节-01; 守节-01; 守节-01 :aspect activity; None :op2 守孝-00 ... (9 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 贞节; 仍; 建立-01 :ARG0 country; 建立-01 :aspect performance; 建立-01 :mod 后; 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and ... (18 more)
  you have, the gold does not: 遭到-00; 遭到-00 :ARG1 冲击-01; 要求-01 :ARG1 习惯; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 恪守-01 :aspect activity; 要求-01 :aspect state; 冲击-01 :cause 倡议; 倡议; 倡议 :topic None; None; None :op1 解放-01; None :op2 平等 ... (7 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 贞节; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后; 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民"; name :op2 "政府"; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :unit 座; 座 ... (12 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 government-organization; name :op1 "文物局"; government-organization :place county; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province ... (23 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 村 :name 柳树; 柳树; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (9 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :quant None; None; 牌坊 :unit None; None; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01 ... (8 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (12 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect state; and-contrast :op2 刻-01; 刻-01 :ARG1 字; 字; 字 :quant 四; 题写-01 :ARG1 字; None :ARG1 individual-person; None; None :ARG2 country ... (10 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 建筑; 同-01 :reason 因应-01; 地区 :quant 各; 各; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast ... (10 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-00; 同-00; 同-00 :polarity -; 同-00 :ARG1 形式; 同-00 :cause 因应-01; 因应-01 :ARG0 形式; 地区 :mod 各; 同-00 :mod 略; 同-00 :aspect state; but-91 :ARG2 None; None; None :op1 identity-91; identity-91 :ARG1 形式 ... (4 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and; and :ARG1 identity-91; 大; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument ... (26 more)
  you have, the gold does not: s16and; s16and :op1 identity-91; 字 :mod 上面; 用-01 :ARG1 字; 用-01; 用-01 :mod 常; 用-01 :aspect state; identity-91 :ARG2 include-91; include-91; include-91 :ARG1 None; None; None :op1 钦; None :op2 旌; None :op3 节 ... (18 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :aspect performance; 必须; 准许-01 :aspect performance; 才能; 兴建-01 :aspect performance
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 兴建-01 :aspect state; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :aspect state; 得到-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 地方; 建造; 掌控-01 :consecutive consecutive; consecutive; consecutive :ARG1 报告-01; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 查访-01 :ARG1 程序; 查访-01 :mod 后; 后; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization ... (4 more)
  you have, the gold does not: and; and :op1 掌控-01; and :op2 None; None; None :op1 报告-01; None :op2 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG2 government-organization; 奏请-00 :temporal 上报-00; 上报-00; 上报-00 :ARG2 government-organization; 上报-00 :aspect performance
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; and :op1 人; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; and :op2 家属 ... (32 more)
  you have, the gold does not: s19and; s19and :op1 允许-01; 允许-01 :ARG1 None; None; None :op1 人; None :op2 家属; None :op3 同乡; None :op1 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊; 建-01 :aspect performance; None :op2 立-01 ... (18 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 寡妇; individual-person :place city ... (4 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 撰写-01; None :ARG1 individual-person; None; None :ARG2 government-organization; government-organization; government-organization :name name; None :ARG3 检察长; 惨死-01 :ARG0 individual-person; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal 民国
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; 台金; exist-91 :ARG1 牌坊; 至少; 节烈; 贞孝; 牌坊 :unit 座; 座; exist-91 :aspect state; and :ARG2 列为-01 ... (7 more)
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG0 地区; 有-03 :ARG1 牌坊; 牌坊 :unit None; None; 牌坊 :part 坊; 有-03 :aspect state; and :op2 列为-01; 列为-01 :ARG1 坊; 坊; 坊 :mod 节孝; 坊 :possessor 母; 母 ... (6 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 其他; 有名; 节烈; 贞孝; 包括-01 :ARG1 and; and; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; 贞孝坊 :place district ... (11 more)
  you have, the gold does not: 包括-01 :ARG1 None; None; None :op1 坊; 坊; 坊 :mod 贞孝; 坊 :possessor individual-person; 位于-01 :ARG0 坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "大甲"; name :op2 "区"; city :part city-district ... (13 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 贞孝; 节烈; 牌坊 :unit 座; 座; 总共; 有-03 :temporal 现在 ... (13 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 None; None; None :op1 有-03; 有-03 :ARG0 city; province :part city; 有-03 :ARG1 牌坊; 牌坊 :unit None; None; 有-03 :mod 现在; None :op2 有-03; 有-03 :ARG0 province; 有-03 :ARG1 牌坊 ... (6 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 贞节; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 封建; 普遍
  you have, the gold does not: 认为-01 :ARG1 None; None; None :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; None :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 炫耀-01; 炫耀-01 :ARG0 人家; 大户; 富有; 炫耀-01 :ARG1 地位; 显赫; 炫耀-01 :aspect performance; 其实 ... (11 more)
  you have, the gold does not: 学者 :mod 有; 认为-01 :ARG1 None; None; None :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 工具 :purpose 炫耀-00; 炫耀-00; 炫耀-00 :ARG0 人家; 炫耀-00 :ARG1 地位; 地位 :possessor 人家; 炫耀-00 :aspect performance; identity-91 :aspect state ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (document-creation-time :overlap 区分-01(s4)); (author :full-affirmative 区分-01(s4)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (author :full-affirmative 银两(s7)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)); (author :full-affirmative 设立-01(s8)); (author :full-affirmative 有限-01(s8)); (author :full-affirmative 彰显-01(s8)); (author :full-affirmative 达到-01(s8)); (document-creation-time :before 旌表(s9)); (制度(s2) :same-entity 旌表(s9)); (document-creation-time :before 倡议-01(s10)); (document-creation-time :before 平等-01(s10)); (解放-01(s10) :after 引发-01(s10)); (倡议-01(s10) :after 平等-01(s10)) ... (75 more)
  you have, the gold does not: (古代(s1) :contained identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :before 表扬-01(s3)); (document-creation-time :before 守节-01(s3)); (document-creation-time :before 守孝-00(s3)); (时代(s3) :contained 看重-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (country(s1) :same-entity country(s3)); (document-creation-time :overlap 区分-02(s4)); (document-creation-time :overlap 有-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 有-01(s4)); (author :full-affirmative 表扬-01(s4)); (秦代(s5) :after 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (年间(s5) :contained 得到-01(s5)); (代(s6) :contained 兴建-01(s6)); (country(s1) :same-entity country(s6)); (document-creation-time :before identity-91(s7)); (清代(s7) :contained 拨发-01(s7)); (author :full-affirmative 兴建-01(s7)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达到-01(s8)) ... (86 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal 古代; 古代 :mod country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :cause 制度; 制度 :mod 贞节; 社会 :possessor 制度; country :possessor 社会; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; 封建; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节 ... (3 more)
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 女性 :possessor 行为; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect activity; 行为 :mod 守孝-00; 守孝-00; 守孝-00 :ARG0 女性; 守孝-00 :aspect activity ... (8 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 每; 个; 同-00 :polarity - ... (3 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 include-91; include-91; include-91 :ARG1 and; include-91 :ARG2 牌坊; 区分-02 :mod 亦; 区分-02 :aspect performance; have-cause-91 :ARG2 有-01; 有-01; 有-01 :ARG0 事迹; 有-01 :ARG1 同-01; 同-01 ... (3 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 已经; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早 ... (7 more)
  you have, the gold does not: and-contrast; and-contrast :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最早; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 追溯-02 :ARG1 明代; and-contrast :op2 得到-01 ... (9 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 大肆
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 二; 代 :mod 明清; 兴建-01 :place country; country :part 地方; 地方; 地方 :quant 各; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"; 表扬-01 :ARG1 旌表 ... (2 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 一; 方法 :unit 种; 方法 :part 方法; 方法; 方法 :quant 三; 方法 :unit 种; 方法 :mod 旌表; 表扬-01 :ARG1 贞节; identity-91 :aspect state
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01 ... (16 more)
  you have, the gold does not: 当局 :temporal 清代; country :part 地方; 地方; 地方 :quant 各; 设立-01 :mod 最后; have-cause-91 :ARG2 达到-01; 彰显-00 :ARG1 效果; 彰显-00; 彰显-00 :ARG1 守节-01; 守节-01; 守节-01 :mod 守孝; 守节-01 :aspect activity; 达到-01 :cause have-mod-91; have-mod-91 ... (7 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 仍; 建立-01 :ARG0 country; 建立-01 :mod 后; 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 建立-01 :ARG1 country; name; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 风俗; 习惯 :mod 要求-02; 恪守-01 :aspect state; 遭到-01 :ARG1 冲击-01; 冲击-01; 冲击-01 :ARG1 习惯; 冲击-01 :aspect performance; 遭到-01 :cause and; 引发-01 :ARG1 解放-01; 新文化; and :op2 倡议-01; 倡议-01 ... (10 more)
  you have, the gold does not: 要求-02 :ARG1 习惯; 恪守-01 :ARG0 女性; 恪守-01 :aspect activity; 遭到-01 :ARG1 冲击; 冲击; 遭到-01 :cause 引发-01; 引发-01 :ARG1 and; and :op2 倡议; 倡议; 倡议 :mod 平等; 平等; 平等 :mod 男女; 遭到-01 :temporal 不久; 遭到-01 :mod 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后; 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民"; name :op2 "政府"; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "中华"; name :op2 "人民"; name :op3 "共和国"; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization ... (13 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 文物局; 文物局; county :part 文物局; county; county :name name; name :op1 "衡阳县"; 考查-01 :ARG1 发现-01; 发现-01 :ARG0 文物局; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 存在-01 :ARG1 牌坊 ... (15 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 这; 座; 村 :name 柳树; 柳树; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; 该; and :ARG2 建-01 ... (7 more)
  you have, the gold does not: and :op1 位于-01; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01; 建-01 :ARG1 牌坊; 守节-01 :ARG0 individual-person; 守节-01; 守节-01 :aspect activity ... (4 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (10 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 刻-01 :ARG1 字; 字; 字 :quant 四; 题写-01 :ARG1 字; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country ... (9 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 一般 ... (8 more)
  you have, the gold does not: None; None :ARG1 有-01; 有-01; 有-01 :ARG0 形式; 因应-01 :ARG0 形式; 因应-01 :aspect performance; 有-01 :ARG1 同-01; 有-01 :mod 略; 有-01 :aspect state; None :ARG2 None; None; None :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般 ... (5 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 大; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01; 记载-01 :ARG1 and ... (18 more)
  you have, the gold does not: and :op1 identity-91; 字 :place 上面; 常用-01 :mod 常; identity-91 :ARG2 include-91; include-91; include-91 :ARG1 and; and :op1 钦; 钦; and :op2 旌; 旌; and :op3 节; 节; and :op4 孝; 孝 ... (14 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 必须; 才能
  you have, the gold does not: 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 地方; 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 查访-01 :ARG1 程序; 查访-01 :mod 后; 后; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization ... (7 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect performance; 掌控-01 :aspect performance; consecutive :op2 报告-01; consecutive :op3 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 礼部; 礼部; 上报-01 :ARG1 奏请-00
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (26 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 北洋; 允许-01 :ARG2 旌表; 旌表 :ARG1 and; 褒扬-01 :aspect state; 建-01 :ARG0 同乡; 建-01; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect performance; 允许-01 :temporal 时期; 时期 ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; have-example-91 :ARG2 撰写-01; 撰写-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person ... (11 more)
  you have, the gold does not: None; None :ARG1 implicit-predicate; None :ARG2 撰写-01; 撰写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; have-org-role-92 :aspect state; 撰写-01 :affectee person ... (9 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; 台金; exist-91 :ARG1 牌坊; 至少; 节烈; 贞孝; 座; exist-91 :aspect state; and :ARG2 列为-01; 列为-01 :ARG1 牌坊 ... (13 more)
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG0 地区; 有-03 :ARG1 牌坊; 有-03 :aspect state; and :op2 列为-01; 列为-01 :ARG1 节孝坊; 节孝坊; 节孝坊 :mod 邱良功; 邱良功; 节孝坊 :mod 母; 母; 节孝坊 :mod 其中; 位于-01 :ARG1 节孝坊 ... (4 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 其他; 有名; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏" ... (18 more)
  you have, the gold does not: 牌坊 :mod 贞孝节烈; 贞孝坊 :mod 林氏; 位于-01 :ARG1 贞孝坊; 位于-01; 位于-01 :ARG1 区; 区; 区 :mod 大甲; city :part 区; 贞孝坊 :op2 节孝坊; 节孝坊 :mod 黄氏; 位于-01 :ARG1 节孝坊; 位于-01; 位于-01 :ARG1 park; name :op1 "二二八" ... (4 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 座; 总共; 有-03 :temporal 现在; 现在 ... (10 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and-contrast; 有-03 :ARG0 city; province :part city; 有-03 :ARG1 牌坊; 牌坊 :mod 贞孝节烈; 有-03 :mod 现在; 有-03 :ARG0 province; 有-03 :ARG1 牌坊; 有-03 :mod 则; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013 ... (1 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 贞节; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 封建; 普遍
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 社会 :possessor 糟粕; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 大户; 富有; 显赫; 其实; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未 ... (7 more)
  you have, the gold does not: None; None :op1 有-03; 有-03; 有-03 :ARG1 学者; 认为-01 :ARG1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 工具 :purpose 炫耀-01; 人家 :possessor 地位; identity-91 :aspect state; 有-03 :aspect state; None :op2 进行-01; 进行-01 :ARG0 人家 ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (author :full-affirmative 银两(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)); (author :full-affirmative 设立-01(s8)); (author :full-affirmative 有限-01(s8)); (author :full-affirmative 彰显-01(s8)); (author :full-affirmative 达到-01(s8)); (document-creation-time :before 旌表(s9)); (建立-01(s9) :after 实行-01(s9)) ... (77 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 表扬-01(s3)); (document-creation-time :before 守节-01(s3)); (document-creation-time :before 守孝-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (country(s1) :same-entity country(s3)); (document-creation-time :overlap 有-01(s4)); (document-creation-time :overlap 同-01(s4)); (document-creation-time :before 区分-02(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 有-01(s4)); (author :full-affirmative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (country(s1) :same-entity country(s6)); (author :full-affirmative 兴建-01(s7)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达到-01(s8)); (document-creation-time :overlap have-mod-91(s8)); (document-creation-time :before 彰显-00(s8)) ... (88 more)

## Practice document 2 (zh-t0012)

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
    :op1 (s1k / 开考-00
        :ARG1 (s1e / 考试
            :name (s1en / name :op1 "DSE")
            :mod (s1z / 文凭
                :mod (s1zh / 中学
                    :mod (s1hk / city
                        :name (s1hkn / name :op1 "香港")))))
        :temporal (s1t / 今日
            :mod (s1dt / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 人 :quant 一 :unit 位
            :mod 考生
            :mod 维基人
            :ARG0-of (s1c / 参加-01
                :ARG1 s1e
                :mod 二度
                :aspect performance))
        :aspect performance)
    :op3 (s1zy / 直言-01
        :ARG0 s1p
        :ARG1 (s1b / but-91
            :ARG1 (s1h / have-mod-91
                :ARG1 (s1cy / 重考-00
                    :ARG0 s1p
                    :ARG1 s1e
                    :aspect performance)
                :ARG2 (s1yl / 压力
                    :possessor-of s1p
                    :mod (s1da / 大 :mod 很))
                :aspect state)
            :ARG2 (s1jd / 坚定-01
                :ARG1 (s1mb / 目标
                    :possessor-of s1p
                    :ARG1-of (s1kr / 考入-01
                        :ARG0 s1p
                        :ARG1 (s1uni / university
                            :name (s1unn / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :temporal (s1ts / 推移-01
                    :ARG0 (s1sj / 时间)
                    :aspect process)
                :mod 愈发
                :mod 只会
                :aspect process)))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2p / person
        :name (s2n / name :op1 "阿耀")
        :mod 化名)
    :ARG2 (s2nw / newspaper
        :name (s2nwn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2a / and
        :op1 (s2fh / 发挥-01
            :ARG0 s2p
            :ARG1 (s2k / 科 :quant 一)
            :manner 失常
            :temporal (s2qn / 去年)
            :place (s2dse / 考试
                :name (s2dsen / name :op1 "DSE"))
            :aspect performance)
        :op2 (s2ru / 入读-01
            :ARG0 s2p
            :ARG1 (s2zd / university
                :name (s2zdn / name :op1 "中大"))
            :mod 无法
            :aspect performance)
        :op3 (s2rc / 入读-01
            :ARG0 s2p
            :ARG1 (s2zy / 专业 :quant 一 :unit 个
                :ARG1-of (s2gx / 感兴趣-01
                    :ARG0 s2p
                    :mod 并
                    :aspect state))
            :place (s2cd / university
                :name (s2cdn / name :op1 "城大"))
            :mod 只能
            :aspect performance)
        :op4 (s2gn / 感到-01
            :ARG0 s2p
            :ARG1 (s2tk / 痛苦 :mod 十分)
            :topic (s2ci / 此)
            :aspect performance)
        :op5 (s2xd / 下定决心-01
            :ARG0 s2p
            :ARG1 (s2and / and
                :op1 (s2tx / 退学-01
                    :ARG0 s2p
                    :aspect performance)
                :op2 (s2cx / 重考-00
                    :ARG0 s2p
                    :ARG1 s2dse
                    :aspect performance))
            :mod 最后
            :temporal (s2m / 月 :quant 一 :unit 个 :mod 后
                :mod (s2ry / 入学-01
                    :ARG0 s2p
                    :aspect performance))
            :aspect performance)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3zy / 直言-01
        :ARG0 (s3p / person
            :name (s3pn / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3sh / identity-91
                :ARG1 (s3zh / 这)
                :ARG2 (s3jd / 决定 :quant 一 :unit 个 :mod 痛苦)
                :aspect state)
            :ARG2 (s3ph / have-mod-91
                :ARG1 (s3rd / 读-01
                    :ARG0 s3p
                    :ARG1 (s3zy2 / 专业
                        :ARG1-of (s3xh / 喜欢-01
                            :ARG0 s3p
                            :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3xh2 / 喜欢-01
                            :ARG0 s3p
                            :aspect state))
                    :aspect performance)
                :ARG2 (s3tk / 痛苦
                    :experiencer s3p
                    :mod 更)
                :aspect state)))
    :op2 (s3jr / 加入-01
        :ARG0 s3p
        :ARG1 (s3dd / 队伍
            :mod (s3ks / 考生
                :mod (s3dse / 考试
                    :name (s3dsn / name :op1 "DSE"))))
        :mod 重新
        :temporal (s3y / 十月
            :ARG1-of (s3q / 退-00
                :ARG1 (s3ql / 暑气)
                :mod 未
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4t / 提到-01
        :ARG1 (s4yy / 原因
            :ARG1-of (s4ch / 坚持-01
                :ARG0 (s4p / person
                    :name (s4pn / name :op1 "阿耀"))
                :aspect performance))
        :aspect performance)
    :op2 (s4b1 / 表示-01
        :ARG0 s4p
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4r / 人 :quant 许多
                    :mod (s4or / or
                        :op1 同学
                        :op2 朋友))
                :ARG1 (s4j / and
                    :op1 (s4en / 鼓励 :mod 莫大)
                    :op2 支持)
                :ARG2 s4p
                :mod 都
                :aspect performance)
            :ARG2 (s4gd / 感到-01
                :ARG0 (s4ll / 老师 :quant 一些
                    :mod (s4sd / 时代 :mod 中学))
                :ARG1 (s4j2 / and
                    :op1 (s4ce / 错愕-01
                        :ARG0 s4ll
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4ll
                        :aspect state))
                :temporal (s4hd / 听闻-01
                    :ARG0 s4ll
                    :ARG1 (s4sh / 此事)
                    :aspect performance)
                :aspect performance)))
        :aspect performance)
    :op3 (s4b2 / 表示-01
        :ARG0 s4p
        :ARG1 (s4hw / 好玩-01
            :ARG0 (s4yx / 游戏 :quant 这 :unit 场 :mod 人生)
            :condition (s4y / 有-03
                :ARG0 s4yx
                :ARG1 (s4da / 大起大落)
                :mod 要
                :aspect state)
            :mod 才
            :aspect state)
        :topic (s4dt / 此)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5y / 染疫-00
        :ARG1 (s5p / person
            :name (s5pn / name :op1 "阿耀"))
        :temporal (s5d / 年底
            :mod (s5dt / date-entity :year 2022))
        :condition (s5fz / 震荡-01
            :ARG0 (s5fy / 疫情
                :mod (s5c / medical-condition
                    :name (s5cn / name :op1 "COVID-19")))
            :mod 反复
            :aspect process)
        :aspect performance)
    :op2 (s5dq / 渡过-01
        :ARG0 s5p
        :ARG1 (s5sj / 圣诞)
        :place (s5zx / 中心
            :mod 检疫
            :mod (s5zg / location
                :name (s5zgn / name :op1 "竹篙湾")))
        :mod 不得不
        :aspect performance)
    :op3 (s5jc / 坚持-01
        :ARG0 s5p
        :ARG1 (s5wsh / 温书-01
            :ARG0 s5p
            :aspect performance)
        :condition (s5hv / have-91
            :ARG1 s5p
            :ARG2 (s5lh / 胶囊 :mod 连花清瘟)
            :mod 只有
            :aspect state)
        :mod 仍然
        :aspect performance)
    :op4 (s5kf / 康复-01
        :ARG0 s5p
        :temporal (s5yd / 元旦 :mod 前)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6w / 完成-01
        :ARG0 (s6p / person
            :ARG1-of (s6hr / have-role-91
                :ARG2 (s6wk / 维基百科)
                :ARG3 编者))
        :ARG1 (s6jh / 计划
            :possessor-of s6p
            :mod 目标
            :topic (s6zt / 专题
                :mod (s6us / country
                    :name (s6usn / name :op1 "美国"))))
        :mod 成功
        :mod 同时
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6yl / 压力)
            :aspect performance)
        :aspect performance)
    :op2 (s6l / 落下-03
        :ARG0 s6p
        :ARG1 (s6gz / 工作
            :place s6wk)
        :mod 也
        :mod 一点
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7w / 完成-01
        :ARG0 (s7p / person
            :name (s7pn / name :op1 "阿耀"))
        :ARG1 (s7f / and
            :op1 (s7f1 / 分卷 :quant 所有 :mod 数学 :mod DSE
                :temporal (s7y1 / between
                    :op1 (s7d1 / date-entity :year 1980)
                    :op2 (s7d2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷 :quant 所有 :mod 化学 :mod DSE
                :temporal (s7y2 / between
                    :op1 (s7d3 / date-entity :year 1984)
                    :op2 (s7d4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷 :quant 所有 :mod 英文 :mod DSE
                :temporal (s7y3 / between
                    :op1 (s7d5 / date-entity :year 2012)
                    :op2 (s7d6 / date-entity :year 2022))))
        :temporal (s7t / 初
            :mod (s7m / date-entity :month 4))
        :mod 已经
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7p
        :ARG1 (s7sj / 试题 :quant 大量 :mod 模拟)
        :mod 还
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8s / 表示-01
    :ARG0 (s8p / person
        :name (s8pn / name :op1 "阿耀"))
    :ARG2 (s8n / newspaper
        :name (s8nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8hc / have-cause-91
        :ARG1 (s8ic / identity-91
            :ARG1 (s8pr / 压力)
            :ARG2 (s8gs / 事 :quant 一 :unit 件 :mod 坏)
            :mod 有时
            :mod 并
            :aspect state)
        :ARG2 (s8ac / 推动-01
            :ARG0 s8pr
            :ARG1 (s8rr / 人 :quant 一 :unit 个)
            :ARG2 (s8fa / and
                :op1 (s8fh / 发挥-01
                    :ARG0 s8rr
                    :ARG1 (s8li / 力 :quant 所有
                        :possessor-of s8rr))
                :op2 (s8bf / 爆发-01
                    :ARG0 s8rr
                    :ARG1 (s8xy / 小宇宙
                        :possessor-of s8rr)))
            :mod 只有
            :mod 才
            :mod 会
            :aspect performance)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1t)
               (document-creation-time :overlap s1k)
               (s1t :contained s1k)
               (s1k :overlap s1v)
               (document-creation-time :before s1c)
               (document-creation-time :overlap s1zy)
               (document-creation-time :overlap s1h)
               (document-creation-time :overlap s1cy)
               (document-creation-time :before s1kr)
               (document-creation-time :overlap s1jd)
               (s1jd :overlap s1ts)
               (document-creation-time :before s2qn)
               (s2qn :contained s2fh)
               (document-creation-time :overlap s2b)
               (document-creation-time :before s2ru)
               (document-creation-time :before s2rc)
               (document-creation-time :before s2gx)
               (document-creation-time :before s2gn)
               (document-creation-time :before s2xd)
               (s2xd :overlap s2tx)
               (document-creation-time :before s2cx)
               (document-creation-time :before s2ry)
               (document-creation-time :overlap s3zy)
               (document-creation-time :overlap s3sh)
               (document-creation-time :before s3rd)
               (document-creation-time :overlap s3ph)
               (document-creation-time :overlap s3xh)
               (document-creation-time :overlap s3xh2)
               (document-creation-time :before s3y)
               (s3y :contained s3jr)
               (s3y :contained s3q)
               (document-creation-time :overlap s4t)
               (document-creation-time :before s4ch)
               (document-creation-time :overlap s4b1)
               (document-creation-time :before s4g)
               (document-creation-time :before s4gd)
               (document-creation-time :before s4hd)
               (s4hd :overlap s4ce)
               (s4hd :overlap s4bj)
               (document-creation-time :overlap s4b2)
               (document-creation-time :overlap s4hw)
               (document-creation-time :overlap s4y)
               (document-creation-time :before s5d)
               (s5d :contained s5y)
               (s5y :overlap s5fz)
               (document-creation-time :before s5dq)
               (document-creation-time :before s5jc)
               (document-creation-time :before s5wsh)
               (document-creation-time :before s5hv)
               (document-creation-time :before s5yd)
               (s5yd :before s5kf)
               (document-creation-time :before s6w)
               (document-creation-time :before s6h)
               (document-creation-time :before s6l)
               (document-creation-time :before s7t)
               (s7t :before s7w)
               (document-creation-time :before s7z)
               (document-creation-time :overlap s8s)
               (document-creation-time :overlap s8hc)
               (document-creation-time :overlap s8ic)
               (document-creation-time :overlap s8ac)
               (document-creation-time :overlap s8fh)
               (document-creation-time :overlap s8bf))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1zy)
            (author :full-affirmative s1h)
            (author :full-affirmative s1cy)
            (author :full-affirmative s1kr)
            (author :full-affirmative s1jd)
            (author :full-affirmative s1ts)
            (author :full-affirmative s2b)
            (author :full-affirmative s2fh)
            (author :full-negative s2ru)
            (author :full-affirmative s2rc)
            (author :full-negative s2gx)
            (author :full-affirmative s2gn)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cx)
            (author :full-affirmative s2ry)
            (author :full-affirmative s3zy)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3rd)
            (author :full-affirmative s3ph)
            (author :full-negative s3xh)
            (author :full-negative s3xh2)
            (author :full-affirmative s3jr)
            (author :full-negative s3q)
            (author :full-affirmative s4t)
            (author :full-affirmative s4ch)
            (author :full-affirmative s4b1)
            (author :full-affirmative s4g)
            (author :full-affirmative s4gd)
            (author :full-affirmative s4hd)
            (author :full-affirmative s4ce)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4y)
            (author :full-affirmative s5y)
            (author :full-affirmative s5fz)
            (author :full-affirmative s5dq)
            (author :full-affirmative s5jc)
            (author :full-affirmative s5wsh)
            (author :full-affirmative s5hv)
            (author :full-affirmative s5kf)
            (author :full-affirmative s6w)
            (author :full-affirmative s6h)
            (author :full-negative s6l)
            (author :full-affirmative s7w)
            (author :full-affirmative s7z)
            (author :full-affirmative s8s)
            (author :full-affirmative s8hc)
            (author :full-negative s8ic)
            (author :full-affirmative s8ac)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bf))
    :coref ((s1p :same-entity s2p)
            (s1p :same-entity s3p)
            (s1p :same-entity s4p)
            (s1p :same-entity s5p)
            (s1p :same-entity s6p)
            (s1p :same-entity s7p)
            (s1p :same-entity s8p)
            (s1w :same-entity s2nw)
            (s1w :same-entity s8n)
            (s1e :same-entity s2dse)
            (s1yl :same-entity s6yl)
            (s1yl :same-entity s8pr)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1b / but-91
    :ARG1 (s1a / and
        :op1 (s1v / 访问-01
            :ARG0 (s1w / newspaper
                :name (s1wn / name :op1 "维基" :op2 "新闻"))
            :ARG1 (s1p / person
                :quant 一
                :unit 位
                :mod 考生
                :mod 维基人
                :ARG1-of (s1c / 参加-01
                    :ARG0 s1p
                    :ARG1 s1k
                    :mod 二度
                    :aspect performance))
            :temporal (s1o / 开考-00
                :ARG1 (s1k / 考试
                    :name (s1n / name :op1 "DSE")
                    :mod 香港
                    :mod 中学
                    :mod 文凭)
                :temporal (s1d / date-entity :month 4 :day 21 :mod 今日)
                :aspect performance)
            :aspect performance)
        :op2 (s1z / 直言-01
            :ARG0 s1p
            :ARG1 (s1h / have-mod-91
                :ARG1 (s1r / 重考-00
                    :ARG0 s1p
                    :ARG1 s1k
                    :aspect performance)
                :ARG2 (s1big / 大
                    :mod 很
                    :topic (s1yl / 压力
                        :possessor-of s1p))
                :aspect state)
            :aspect performance))
    :ARG2 (s1h2 / have-mod-91
        :ARG1 (s1g / 目标
            :possessor-of s1p
            :ARG1-of (s1ru / 考入-00
                :ARG0 s1p
                :ARG1 (s1u / university
                    :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                :aspect performance))
        :ARG2 (s1jj / 坚定
            :mod 愈发)
        :mod 只会
        :temporal (s1tm / 推移-00
            :ARG1 (s1ti / 时间)
            :aspect process)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2an / name :op1 "阿耀"))
    :ARG2 (s2w / newspaper
        :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2h / 有-03
            :ARG1 s2a
            :ARG2 (s2k / 科
                :quant 一
                :unit 科
                :ARG1-of (s2f / 发挥-01
                    :ARG0 s2a
                    :mod 失常
                    :aspect performance))
            :place (s2e / 考试
                :name (s2en / name :op1 "DSE")
                :temporal (s2d / 去年))
            :aspect state)
        :op2 (and-contrast
            :op1 (s2r / 入读-01
                :ARG0 s2a
                :ARG1 (s2zd / university
                    :name (s2zdn / name :op1 "中大")
                    :ARG1-of (s2wish / 希望-01
                        :ARG0 s2a
                        :aspect state))
                :mod 无法
                :aspect performance)
            :op2 (s2r2 / 入读-01
                :ARG0 s2a
                :ARG1 (s2zq / 专业
                    :quant 一
                    :unit 个
                    :ARG1-of (s2gx / 感兴趣-00
                        :ARG0 s2a
                        :mod 并
                        :polarity -
                        :aspect state))
                :place (s2cd / university
                    :name (s2cdn / name :op1 "城大"))
                :mod 只能
                :aspect performance))
        :op3 (s2gan / 感到-01
            :ARG0 s2a
            :ARG1 (s2pk / 痛苦
                :mod 十分)
            :aspect state)
        :op4 (s2dx / 下定决心-00
            :ARG0 s2a
            :ARG1 (and
                :op1 (s2tq / 退学-01
                    :ARG0 s2a
                    :aspect performance)
                :op2 (s2cq / 重考-00
                    :ARG0 s2a
                    :ARG1 (s2e2 / 考试
                        :name (s2e2n / name :op1 "DSE"))
                    :aspect performance))
            :temporal (s2aft / 后
                :ARG1 (s2ru / 入学-00
                    :ARG0 s2a
                    :aspect performance)
                :quant (s2tq2 / temporal-quantity
                    :quant 一
                    :unit 月))
            :mod 最后
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3b / 直言-01
    :ARG0 (s3a / individual-person
        :name (s3an / name :op1 "阿耀"))
    :ARG1 (s3cons / consecutive
        :op1 (s3bu / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3zh / thing :mod 这)
                :ARG2 (s3dc / 决定
                    :quant 一
                    :unit 个
                    :mod 痛苦)
                :aspect state)
            :ARG2 (s3ra / 让-00
                :ARG0 (s3du / 读-01
                    :ARG0 s3a
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3lk / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3lk2 / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :aspect performance)
                :ARG1 (s3hm / have-mod-91
                    :ARG1 s3a
                    :ARG2 痛苦
                    :mod 更
                    :aspect state)
                :aspect performance))
        :op2 (s3jr / 加入-01
            :ARG0 s3a
            :ARG1 (s3tm / 队伍
                :possessor-of (s3kc / 考生
                    :mod (s3ex / 考试
                        :name (s3exn / name :op1 "DSE"))))
            :temporal (s3m2 / date-entity
                :month 十
                :ARG1-of (s3tu / 退-00
                    :ARG1 (s3qi / 暑气)
                    :mod 未
                    :aspect performance))
            :mod 重新
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4q / 表示-01
    :ARG0 (s4a / individual-person
        :name (s4an / name :op1 "阿耀"))
    :quote (s4hw / 好玩-00
        :ARG1 (s4game / 游戏
            :quant 这
            :unit 场
            :mod 人生)
        :mod 才
        :condition (s4you / 有-03
            :ARG1 s4game
            :ARG2 (s4dq / 大起大落)
            :mod 要
            :aspect state)
        :aspect state)
    :topic (s4r / 表示-01
        :ARG0 s4a
        :topic (s4tp / 提到-01
            :ARG1 (s4yy / 原因
                :ARG1-of (s4ci / 坚持-01
                    :ARG0 s4a
                    :aspect performance))
            :aspect performance)
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4pe / person
                    :quant 许多
                    :mod (s4ta / and
                        :op1 (s4tb / 同学
                            :place (s4cd / university
                                :name (s4cdn / name :op1 "城大")))
                        :op2 (s4tc / 朋友
                            :place (s4zd / university
                                :name (s4zdn / name :op1 "中大")))))
                :ARG1 (s4bl / and
                    :op1 鼓励
                    :op2 支持
                    :mod 莫大)
                :ARG2 s4a
                :mod 都
                :aspect performance)
            :ARG2 (s4ob / 感到-01
                :ARG0 (s4t / 老师
                    :quant 一些
                    :temporal (s4sd / 时代
                        :mod 中学))
                :ARG1 (s4ce / and
                    :op1 错愕
                    :op2 不解)
                :temporal (s4ting / 听闻-01
                    :ARG0 s4t
                    :ARG1 (s4sh / 事
                        :mod 此)
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5r / 染疫-00
        :ARG1 (s5a / individual-person
            :name (s5an / name :op1 "阿耀"))
        :temporal (s5d / date-entity :year 2022 :mod 年底)
        :condition (s5zd / 震荡-00
            :ARG1 (s5ep / 疫情
                :mod 反复
                :mod (s5cv / disease
                    :name (s5cvn / name :op1 "COVID-19")))
            :aspect process)
        :aspect performance)
    :op2 (s5y / 渡过-01
        :ARG0 s5a
        :ARG1 (s5x / 圣诞)
        :place (s5c / 中心
            :mod 检疫
            :mod (s5g / location
                :name (s5gn / name :op1 "竹篙湾")))
        :mod 不得不
        :aspect performance)
    :op3 (s5w / 坚持-01
        :ARG0 s5a
        :ARG1 (s5wd / 温书-01
            :ARG0 s5a
            :aspect performance)
        :condition (s5h / have-91
            :ARG1 s5a
            :ARG2 (s5j / 胶囊
                :mod 连花清瘟)
            :mod 只有
            :aspect state)
        :mod 仍然
        :aspect performance)
    :op4 (s5k / 康复-01
        :ARG0 s5a
        :temporal (s5yd / 元旦
            :mod 前)
        :mod 并
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6lz / 落下-03
        :ARG0 (s6p / person
            :ARG1-of (s6ro / have-org-role-92
                :ARG2 (s6wk / publication
                    :name (s6wkn / name :op1 "维基" :op2 "百科"))
                :ARG3 编者))
        :ARG1 (s6gz / 工作
            :place s6wk
            :mod 维基百科)
        :mod 也
        :mod 一点
        :polarity -
        :purpose (s6hd / 缓解-01
            :ARG0 s6p
            :ARG1 (s6ys / 压力)
            :mod 同时
            :aspect performance)
        :aspect performance)
    :op2 (s6cc / 完成-01
        :ARG0 s6p
        :ARG1 (s6pl / 计划
            :mod 目标
            :topic (s6zt / 专题
                :mod 美国))
        :mod 成功
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7wc / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7and2 / and
            :op1 (s7f1 / 分卷
                :quant 所有
                :mod 数学
                :mod DSE
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant 所有
                :mod 化学
                :mod DSE
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant 所有
                :mod 英文
                :mod DSE
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7d / date-entity :month 四 :mod 初)
        :mod 已经
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7a
        :ARG1 (s7ts / 试题
            :quant 大量
            :mod 模拟)
        :mod 还
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :quote (s8ca / have-cause-91
        :ARG1 (s8id / identity-91
            :ARG1 (s8ps / 压力)
            :ARG2 (s8bad / 坏事
                :quant 一
                :unit 件)
            :mod 有时
            :polarity -
            :aspect state)
        :ARG2 (s8tu / 推动-01
            :ARG0 s8ps
            :ARG1 (s8p / person
                :quant 一
                :unit 个)
            :ARG2 (s8fa / 发挥-01
                :ARG0 s8p
                :ARG1 (and
                    :op1 (s8li / 力
                        :quant 所有
                        :possessor-of s8p)
                    :op2 (s8bo / 爆发-01
                        :ARG0 s8p
                        :ARG1 (s8xy / 小宇宙
                            :possessor-of s8p)
                        :aspect performance))
                :aspect performance)
            :mod 只有
            :mod 才会
            :aspect performance)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1v)
               (document-creation-time :overlap s1h2)
               (document-creation-time :overlap s1tm)
               (document-creation-time :before s1z)
               (s1d :contained s1o)
               (s1o :overlap s1v)
               (document-creation-time :before s2b)
               (document-creation-time :before s2h)
               (s2d :contained s2h)
               (document-creation-time :before s2r)
               (document-creation-time :before s2wish)
               (document-creation-time :overlap s2gx)
               (document-creation-time :before s2gan)
               (document-creation-time :before s2dx)
               (s2ru :before s2tq)
               (s2aft :after s2ru)
               (document-creation-time :before s3b)
               (document-creation-time :overlap s3id)
               (s3ra :before s3jr)
               (document-creation-time :before s3jr)
               (s3m2 :contained s3jr)
               (document-creation-time :before s4q)
               (document-creation-time :before s4r)
               (s4g :before s4ob)
               (document-creation-time :overlap s4hw)
               (document-creation-time :overlap s4you)
               (document-creation-time :before s5r)
               (s5r :overlap s5zd)
               (s5d :contained s5r)
               (document-creation-time :before s5k)
               (s5yd :after s5k)
               (document-creation-time :before s5y)
               (document-creation-time :before s5w)
               (document-creation-time :before s5wd)
               (document-creation-time :before s5h)
               (document-creation-time :before s6lz)
               (document-creation-time :before s6cc)
               (s6hd :before s6lz)
               (document-creation-time :before s7wc)
               (s7d :contained s7wc)
               (s7zz :after s7wc)
               (document-creation-time :overlap s8id)
               (document-creation-time :before s8b)
               (document-creation-time :overlap s8tu)
               (s8tu :before s8fa))
    :modal ((root :modal author)
            (author :full-affirmative s1v)
            (author :full-affirmative s1o)
            (author :full-affirmative s1c)
            (author :full-affirmative s1z)
            (author :full-affirmative s1r)
            (author :full-affirmative s1h)
            (author :full-affirmative s1h2)
            (author :full-affirmative s1ru)
            (author :full-affirmative s1tm)
            (author :full-affirmative s2b)
            (author :full-affirmative s2h)
            (author :full-affirmative s2f)
            (author :full-affirmative s2wish)
            (author :full-negative s2r)
            (author :full-affirmative s2r2)
            (author :full-negative s2gx)
            (author :full-affirmative s2gan)
            (author :full-affirmative s2dx)
            (author :full-affirmative s2tq)
            (author :full-affirmative s2cq)
            (author :full-affirmative s2ru)
            (author :full-affirmative s3b)
            (author :full-affirmative s3id)
            (author :full-affirmative s3ra)
            (author :full-affirmative s3du)
            (author :full-negative s3lk)
            (author :full-negative s3lk2)
            (author :full-affirmative s3hm)
            (author :full-affirmative s3jr)
            (author :full-negative s3tu)
            (author :full-affirmative s4q)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4you)
            (author :full-affirmative s4r)
            (author :full-affirmative s4tp)
            (author :full-affirmative s4g)
            (author :full-affirmative s4ob)
            (author :full-affirmative s4ci)
            (author :full-affirmative s4ting)
            (author :full-affirmative s5r)
            (author :full-affirmative s5zd)
            (author :full-affirmative s5y)
            (author :full-affirmative s5w)
            (author :full-affirmative s5wd)
            (author :full-affirmative s5h)
            (author :full-affirmative s5k)
            (author :full-affirmative s6lz)
            (author :full-affirmative s6hd)
            (author :full-affirmative s6cc)
            (author :full-affirmative s7wc)
            (author :full-affirmative s7zz)
            (author :full-affirmative s8b)
            (author :full-affirmative s8ca)
            (author :full-negative s8id)
            (author :full-affirmative s8tu)
            (author :full-affirmative s8fa)
            (author :full-affirmative s8bo))
    :coref ((s1p :same-entity s2a)
            (s1p :same-entity s3a)
            (s1p :same-entity s4a)
            (s1p :same-entity s5a)
            (s1p :same-entity s6p)
            (s1p :same-entity s7a)
            (s1p :same-entity s8a)
            (s1w :same-entity s2w)
            (s1w :same-entity s8w)
            (s1u :same-entity s2zd)
            (s1u :same-entity s4zd)
            (s2cd :same-entity s4cd)
            (s1yl :same-entity s8ps)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 参加-01 :frequency 2; 维基人 ... (29 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 考试; 考试 :mod 文凭; 文凭; 文凭 :mod 中学; 中学; 中学 :mod city; city; city :name name; 开考-00 :temporal 今日; 今日 :mod date-entity; 开考-00 :aspect performance ... (28 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 化名; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university; 无法; 感兴趣-01 :polarity -; 感兴趣-01 :degree full-affirmative ... (29 more)
  you have, the gold does not: 发挥-01 :ARG1 科; 科 :quant 一; 发挥-01 :temporal 去年; 发挥-01 :place 考试; 考试; 考试 :name name; 入读-01 :ARG1 university; 入读-01 :ARG0 person; 感兴趣-01 :mod 并; 入读-01 :place university; and :op4 感到-01; 感到-01; 感到-01 :ARG0 person; 感到-01 :ARG1 痛苦 ... (21 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG1 identity-91; 这 :refer-number singular; 一; 个; 痛苦-01 :cause 决定; 痛苦-01; 直言-01 :aspect performance; but-91 :ARG2 痛苦-01; 痛苦-01; 痛苦-01 :ARG0 他; 他; 他 :refer-person 3rd ... (20 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; 决定 :mod 痛苦; identity-91 :aspect state; but-91 :ARG2 have-mod-91; have-mod-91; have-mod-91 :ARG1 读-01; 读-01 :ARG0 person; 喜欢-01 :ARG0 person; 喜欢-01 :ARG0 person; 读-01 :aspect performance; have-mod-91 :ARG2 痛苦; 痛苦 ... (16 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学; 同学 :place university; university; university :name name; name; name :op1 "城大"; and :op2 朋友; 朋友; 朋友 :place university; university ... (48 more)
  you have, the gold does not: consecutive; consecutive :op1 提到-01; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 person; 坚持-01 :aspect performance; consecutive :op2 表示-01; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 人 :mod or; or ... (23 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞" ... (39 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 person; person; person :name name; 染疫-00 :temporal 年底; 年底 :mod date-entity; date-entity; date-entity :year 2022; 染疫-00 :condition 震荡-01; 疫情 :mod medical-condition; medical-condition; medical-condition :name name; name :op1 "COVID-19"; 震荡-01 :aspect process ... (30 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者; 编者 :mod 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点 ... (9 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 person; person; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG2 维基百科; have-role-91 :ARG3 编者; person :possessor 计划; 完成-01 :mod 成功; 完成-01 :mod 同时; 完成-01 :purpose 缓解-01; 缓解-01 :ARG0 person; and :op2 落下-03; 落下-03 ... (6 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; date-interval; 数学; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 所有; DSE ... (23 more)
  you have, the gold does not: and :op1 完成-01; 分卷 :quant 所有; 分卷 :temporal between; between; between :op1 date-entity; date-entity; date-entity :year 1980; between :op2 date-entity; date-entity; date-entity :year 2022; 分卷 :quant 所有; 分卷 :temporal between; between; between :op1 date-entity ... (22 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 一; 个; 力 :mod 所有 ... (16 more)
  you have, the gold does not: 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; identity-91 :mod 有时; identity-91 :mod 并; have-cause-91 :ARG2 推动-01; 发挥-01 :ARG0 人; 力 :quant 所有; 人 :possessor 力 ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 痛苦-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (28 more)
  you have, the gold does not: (document-creation-time :overlap 今日(s1)); (document-creation-time :overlap 开考-00(s1)); (今日(s1) :contained 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (document-creation-time :before 参加-01(s1)); (document-creation-time :overlap 直言-01(s1)); (document-creation-time :overlap have-mod-91(s1)); (document-creation-time :overlap 重考-00(s1)); (document-creation-time :before 考入-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative 重考-00(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :contained 发挥-01(s2)); (document-creation-time :overlap 表示-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 感兴趣-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 下定决心-01(s2)); (下定决心-01(s2) :overlap 退学-01(s2)); (document-creation-time :before 重考-00(s2)); (document-creation-time :before 入学-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)) ... (69 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人 ... (44 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 访问-01; 访问-01 :ARG1 person; person; person :quant 一; person :unit 位; person :mod 考生; person :mod 维基人; 参加-01 :ARG1 person; 参加-01 :ARG0 person; 考试 :mod 香港; 考试 :mod 中学; 考试 :mod 文凭 ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name ... (51 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 s2andx; s2andx; s2andx :op1 有-03; 有-03; 有-03 :ARG1 individual-person; 有-03 :ARG2 科; 科 :quant 一; 科 :unit 科; 发挥-01 :ARG1 科; 发挥-01 :ARG0 individual-person; 发挥-01 :mod 失常 ... (57 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 一; 个; 痛苦-01 :cause 决定; 痛苦-01; 直言-01 :aspect performance; but-91 :ARG2 痛苦-01 ... (24 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 consecutive; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :mod 这; 决定 :mod 痛苦; identity-91 :aspect state; but-91 :ARG2 让-00; 让-00; 让-00 :ARG0 读-01; 读-01 :ARG0 individual-person ... (26 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; 鼓励; 鼓励 :mod 莫大; 莫大; 支持; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd; 表示-01 :topic 原因 ... (27 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :quote 好玩-00; 好玩-00; 好玩-00 :ARG1 游戏; 游戏 :mod 人生; 好玩-00 :mod 才; 好玩-00 :condition 有-03; 有-03; 有-03 :ARG1 游戏; 有-03 :ARG2 大起大落; 有-03 :mod 要; 有-03 :aspect state ... (26 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization ... (41 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 individual-person; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; 染疫-00 :condition 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 疫情 :mod 反复; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19" ... (32 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 维基百科; 落下-01 :degree 一点; 一点 ... (12 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 person; person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 publication; publication; publication :name name; name :op1 "维基"; name :op2 "百科"; have-org-role-92 :ARG3 编者; 落下-03 :ARG1 工作; 工作 :place publication ... (10 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 数学; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (27 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity; date-entity :year 2022; 分卷 :quant 所有; 分卷 :temporal date-interval ... (25 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; 表示-01 :quote identity-91; 件; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 推动-01 :ARG1 人; 人; 人 :quant 一; 一; 人 :unit 个 ... (22 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :quote have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :mod 有时; identity-91 :polarity -; have-cause-91 :ARG2 推动-01; 推动-01 :ARG1 person; person :quant 一; person :unit 个; 推动-01 :ARG2 发挥-01; 发挥-01 :ARG0 person ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 痛苦-01(s3)) ... (32 more)
  you have, the gold does not: (document-creation-time :before 访问-01(s1)); (document-creation-time :overlap have-mod-91(s1)); (document-creation-time :overlap 推移-00(s1)); (document-creation-time :before 直言-01(s1)); (date-entity(s1) :contained 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative 考入-00(s1)); (author :full-affirmative 推移-00(s1)); (document-creation-time :before 有-03(s2)); (去年(s2) :contained 有-03(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 希望-01(s2)); (document-creation-time :overlap 感兴趣-00(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 下定决心-00(s2)); (入学-00(s2) :before 退学-01(s2)); (后(s2) :after 入学-00(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-00(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-00(s2)); (author :full-affirmative 重考-00(s2)) ... (63 more)

## Practice document 3 (zh-t0016)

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

Below is the annotation for all 15 sentences, followed by the document-level graph. Several constructions were settled by the guidelines and notes; the rest are judgement calls, noted where they matter.

# ::snt 1
# sentence level graph:
(and
    :snt1 (and
        :op1 (重创-01
            :ARG0 (s1b / 暴雨)
            :ARG1 (s1a / and
                :op1 (s1h / city
                    :name (s1hn / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1szn / name :op1 "深圳")))
            :aspect process)
        :op2 (出现-01
            :ARG0 (s1d / 地 :mod 多)
            :ARG1 (s1o / and
                :op1 水浸
                :op2 (s1q2 / 倾泻-00 :mod 山泥))
            :aspect process))
    :snt2 (and
        :op1 (启动-01
            :ARG0 s1h
            :ARG1 (s1i / 情况 :mod 极端)
            :duration (s1dur / temporal-quantity :quant 16 :unit 小时)
            :aspect performance)
        :op2 (形容-01
            :ARG0 (s1g / 当局)
            :ARG1 (s1y / 遇-00
                :ARG1 (s1w / 雨势)
                :frequency (s1f / temporal-quantity :quant 五百 :unit 年)
                :aspect state)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(影响-01
    :ARG0 (s2c / 云带 :mod 残留 :possessor-of (s2f / 风暴 :name (s2fn / name :op1 "海葵")))
    :ARG1 (s2a / and
        :op1 (降-03
            :ARG1 (s2b / 暴雨)
            :mod 普遍
            :place (s2q / 区 :quant 各 :part-of (s2hk / city :name (s2hn / name :op1 "香港")))
            :temporal (s2d / date-entity :day 7)
            :aspect process)
        :op2 (涌入-01
            :ARG0 (s2w / 洪水)
            :ARG1 (s2z / and
                :op1 (s2t / 大堂 :part-of (s2st / station :mod 港铁 :name (s2sn / name :op1 "黄大仙")))
                :op2 (s2p / 月台 :part-of s2st))
            :aspect process))
    :aspect process)

# ::snt 3
# sentence level graph:
(and
    :op1 (identity-91
        :ARG1 (s3c / 中心 :mod 黄大仙 :mod 邻近)
        :ARG2 (s3h / 重灾区 :mod 另 :quant 一 :unit 个)
        :aspect state)
    :op2 (淹没-01
        :ARG0 (s3w / 洪水)
        :ARG1 (s3r / 餐厅 :place (s3u / 底层 :mod 地下))
        :temporal (s3d / date-entity :day 8)
        :aspect process)
    :op3 (浸泡-01
        :ARG0 s3w
        :ARG1 (s3e / 电梯 :mod 扶手)
        :aspect process)
    :op4 (漂浮-01
        :ARG0 (s3z / and :op1 桌椅 :op2 杂物 :mod 等)
        :aspect process))

# ::snt 4
# sentence level graph:
(and
    :op1 (暂停-01
        :ARG1 (s4s / 服务 :mod (and :op1 巴士 :op2 电车) :quant 所有 :mod 几乎 :part-of (s4h / city :name (s4hn / name :op1 "香港")))
        :duration (s4d / temporal-quantity :quant 数 :unit 小时)
        :mod 都
        :aspect process)
    :op2 (恢复-01
        :ARG0 s4s
        :temporal (s4p / date-entity :dayperiod 下午)
        :aspect process)
    :op3 (关闭-01
        :ARG1 (s4q / 站点 :quant 多 :unit 个 :possessor-of (s4g / company :name (s4gn / name :op1 "港铁")))
        :mod 需要
        :aspect process))

# ::snt 5
# sentence level graph:
(and
    :op1 (发出-01
        :ARG0 (s5o / government-organization :mod 气象 :name (s5on / name :op1 "天文台"))
        :ARG1 (s5x / 信号 :mod 警告 :mod 暴雨 :mod (and :op1 黄色 :op2 红色 :op3 黑色))
        :temporal (temporal-quantity :quant 两 :unit 小时 :mod 内)
        :mod 相继
        :aspect process)
    :op2 (维持-01
        :ARG1 (s5r / 雨 :mod 黑)
        :duration (more-than :op1 (temporal-quantity :quant 16 :unit 小时))
        :mod 一共
        :aspect state))

# ::snt 6
# sentence level graph:
(and
    :snt1 (and
        :op1 (启动-01
            :ARG0 (s6g / 政府)
            :mod 又
            :mod 首次
            :ARG1 (s6q / 情况 :mod 极端)
            :aspect process)
        :op2 (停课-01
            :ARG1 (s6x / 学校 :mod 全 :mod 港)
            :aspect process)
        :op3 (上班-00
            :ARG0 (s6z / 上班族 :quant 大部分)
            :mod 无需
            :aspect activity))
    :snt2 (and
        :op1 (指-02
            :ARG0 (s6j / government-organization :name (s6jn / name :op1 "医管局") :mod 公立 :mod 医疗)
            :ARG1 (and
                :op1 (受伤-01
                    :ARG0 (s6p / 人 :quant 110)
                    :place (s6r / 暴雨)
                    :temporal (s6d / date-entity :weekday 星期五 :dayperiod 下午)
                    :aspect process)
                :op2 (送院-00
                    :ARG1 s6p
                    :aspect process))
            :aspect performance)
        :op2 (have-mod-91
            :ARG1 (s6q2 / 情况 :possessor-of (s6four / 人 :quant 四))
            :ARG2 (s6sv / 严重)
            :aspect state)))

# ::snt 7
# sentence level graph:
(and
    :op1 (录得-01
        :ARG0 (s7t / government-organization :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7y / 雨量 :quant 158.1 :unit 毫米 :mod 每 :mod 小时)
        :temporal (s7i / date-interval
            :op1 (s7d1 / date-entity :weekday 星期四 :dayperiod 晚 :time 23h00m)
            :op2 (s7d2 / date-entity :time 00h00m))
        :aspect performance)
    :op2 (创下-01
        :ARG0 s7y
        :ARG1 (s7n / 纪录 :mod 有
            :temporal (s7yr / date-entity :year 1884)
            :ARG1-of (have-degree-91 :ARG2 高 :ARG3 最))
        :aspect performance))

# ::snt 8
# sentence level graph:
(and
    :op1 (影响-01
        :ARG0 (s8b / 暴雨)
        :ARG1 (s8sz / city :name (s8szn / name :op1 "深圳"))
        :mod 同样
        :aspect process)
    :op2 (位于-01
        :ARG0 (s8st / station :name (s8stn / name :op1 "深圳" :op2 "火车站"))
        :ARG1 (s8lh / city :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op3 (遭遇-01
        :ARG0 (s8ck / 出入口)
        :ARG1 (s8ws / 水浸)
        :mod 同样
        :aspect process)
    :op4 (困-01
        :ARG1 (s8pp / 人 :quant 一百 :mod 约)
        :ARG2 s8st
        :aspect state)
    :op5 (停驶-00
        :ARG1 (s8tr / 列车 :ARG0-of (开往-01 :ARG1 s8sz :ARG2 (s8di / 地 :mod 多)
            :aspect process))
        :mod 要
        :aspect process))

# ::snt 9
# sentence level graph:
(and
    :op1 (录得-01
        :ARG1 (s9r / 降雨量 :quant 465.5 :unit 毫米 :temporal (temporal-quantity :quant 12 :unit 小时))
        :place (s9p / 地 :mod 当地)
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (创下-01
        :ARG0 s9r
        :ARG1 (s9n / 纪录 :mod 有 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 新))
        :mod 同样
        :aspect performance))

# ::snt 10
# sentence level graph:
(表示-01
    :ARG0 (s10sz / city :name (s10szn / name :op1 "深圳"))
    :ARG1 (consecutive
        :op1 (开始-01
            :ARG0 s10sz
            :ARG1 (s10pj / 排洪-01
                :ARG0 s10sz
                :aspect process)
            :temporal (s10t / date-entity :time 00h15m)
            :aspect process)
        :op2 (加大-01
            :ARG0 s10sz
            :ARG1 (s10l / 流量 :mod 排洪)
            :temporal (temporal-quantity :quant 三 :unit 小时 :mod 后)
            :aspect process))
    :temporal (s10d / date-entity :weekday 星期五 :time 00h00m)
    :aspect performance)

# ::snt 11
# sentence level graph:
(and
    :op1 (预告-01
        :ARG0 (s11g / 政府 :mod 港)
        :ARG1 (s11p1 / 排洪-01 :temporal (s11t0 / date-entity :time 00h00m) :aspect process)
        :temporal (s11d / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (指-02
        :ARG0 (s11o / 官员)
        :ARG1 (consecutive
            :op1 (接获-01
                :ARG0 s11o
                :ARG1 (s11tz / 通知 :source (s11sz / city :name (s11szn / name :op1 "深圳")))
                :extent (temporal-quantity :quant 45 :unit 分钟 :mod 提早)
                :aspect performance)
            :op2 (联络-01
                :ARG0 s11g
                :ARG1 (s11dep / 部门 :quant 各)
                :purpose (准备-01 :ARG0 s11g :aspect process)
                :aspect performance))
        :aspect performance)
    :op3 (表示-01
        :ARG0 s11g
        :ARG1 (s11gx / 关系-00
            :ARG1 (and
                :op1 (s11sw / 水浸 :place (s11qu / 区 :quant 多))
                :op2 s11p1)
            :mod 似乎
            :mod 直接
            :polarity -
            :aspect state)
        :mod 又
        :aspect performance))

# ::snt 12
# sentence level graph:
(and
    :op1 (形容-01
        :ARG0 (s12g / 政府 :mod 港)
        :ARG1 (s12i / identity-91
            :ARG1 (s12r / 雨势 :possessor-of (s12hk / city :name (s12hkn / name :op1 "香港")))
            :ARG2 (s12f / 遇-00 :frequency (temporal-quantity :quant 五百 :unit 年))
            :aspect state)
        :aspect performance)
    :op2 (达到-01
        :ARG1 (s12p / 概率 :quant 千分之二 :ARG1-of (s12dd / 达到-01 :ARG1 (s12ru / 雨势 :mod 如此) :frequency 每年 :aspect process))
        :aspect process)
    :op3 (提早-00
        :ARG1 (s12yd / 应对-01
            :ARG0 s12g
            :mod 大幅
            :aspect process)
        :mod 难
        :aspect performance))

# ::snt 13
# sentence level graph:
(说-01
    :ARG0 (s13p / individual-person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (have-org-role-92
            :ARG2 (s13z / government-organization :name (s13zn / name :op1 "政务司"))
            :ARG3 司长))
    :quote (and
        :op1 (have-mod-91
            :ARG1 (s13r / 雨势)
            :ARG2 (s13b / 大 :mod 非常 :mod 非常)
            :aspect state)
        :op2 (identity-91
            :ARG1 (s13it / 它)
            :ARG2 (s13w / 遇-00 :frequency (temporal-quantity :quant 五百 :unit 年))
            :aspect state)
        :op3 (have-cause-91
            :ARG1 (s13yd / 应对-01
                :ARG0 (s13pp / person :refer-person 1st :refer-number non-singular)
                :ARG1 (s13tf / 台风 :name (s13tfn / name :op1 "苏拉"))
                :mod 无法
                :aspect performance)
            :ARG2 (have-mod-91
                :ARG1 (s13ys / 程度 :mod 预测)
                :ARG2 低
                :mod 很
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(and
    :snt1 (and
        :op1 (宣布-01
            :ARG0 (s14g / 政府)
            :ARG1 (启动-01
                :ARG0 s14g
                :ARG1 (s14q / 状况 :mod 极端)
                :temporal (s14d / date-entity :dayperiod 清晨 :time 05h30m)
                :aspect performance)
            :aspect performance)
        :op2 (but-91
            :ARG1 (要求-01
                :ARG0 s14g
                :ARG1 (停课-01
                    :ARG1 (s14x / 学校 :quant 所有)
                    :aspect process)
                :aspect performance)
            :ARG2 (呼吁-01
                :ARG0 s14g
                :ARG1 (s14e / 雇主)
                :ARG2 (参考-01
                    :ARG0 s14e
                    :ARG1 (s14sit / 情况 :mod 台风)
                    :aspect performance)
                :mod 只
                :aspect performance))
        :op3 (发出-01
            :ARG0 s14g
            :ARG1 (s14zy / 指引 :mod 另)
            :temporal (s14d2 / date-entity :dayperiod 早上 :time 07h00m)
            :mod 才
            :aspect performance)
        :op4 (指-02
            :ARG0 s14zy
            :ARG1 (要求-01
                :ARG1 (返回-00
                    :ARG1 (s14yg / 雇员 :mod (外 :mod 必要))
                    :ARG2 (s14gz / 地点 :mod 工作)
                    :aspect process)
                :mod 不
                :mod 应
                :polarity -
                :aspect performance)
            :aspect performance))
    :snt2 (and
        :op1 (解释-01
            :ARG0 (s14c / 当局)
            :ARG1 (identity-91
                :ARG1 (s14zy2 / 指引)
                :ARG2 (s14zz / 资料 :mod 补充)
                :aspect state)
            :aspect performance)
        :op2 (指-02
            :ARG0 s14c
            :ARG1 (have-mod-91
                :ARG1 (s14m / 机制)
                :ARG2 (s14v / 有效 :mod 行之)
                :aspect state)
            :aspect performance)
        :op3 (回应-01
            :ARG0 s14c
            :ARG1 (作出-01
                :ARG0 s14c
                :ARG1 (s14yq / 要求)
                :temporal (启动-01
                    :ARG1 (s14st / 情况 :mod 极端)
                    :aspect performance)
                :mod 一并
                :reason umr-unknown
                :mod 不
                :aspect performance)
            :mod 正面
            :polarity -
            :aspect performance)))

# ::snt 15
# sentence level graph:
(and
    :op1 (使用-01
        :polarity -
        :ARG1 (s15sys / 系统 :mod (短讯 :mod 紧急) :ARG1-of (搭建-00 :extent (monetary-quantity :quant 一亿五千万 :unit 港元) :aspect performance))
        :place (s15rain / 暴雨)
        :aspect performance)
    :op2 (说-01
        :ARG0 (s15p / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (have-org-role-92
                :ARG2 (s15z / government-organization :name (s15zn / name :op1 "政务司"))
                :ARG3 (副 :mod 司长)))
        :quote (认为-01
            :ARG0 (s15w / person :refer-person 1st :refer-number singular)
            :ARG1 (have-cause-91
                :ARG1 (告知-01
                    :ARG2 (s15cm / 市民)
                    :ARG1 (s15sit / 情况 :mod 明显 :mod 如此)
                    :polarity -
                    :aspect performance)
                :ARG2 (知道-01
                    :ARG0 (s15gz / 公众 :mod 清醒 :quant 所有)
                    :ARG1 (下-00 :ARG1 (s15rb / 暴雨))
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1r)
               (document-creation-time :before s1e)
               (document-creation-time :before s1q)
               (document-creation-time :before s1x)
               (document-creation-time :overlap s1y)
               (document-creation-time :before s2y)
               (document-creation-time :before s2r)
               (document-creation-time :before s2e)
               (s2d :contained s2r)
               (document-creation-time :before s3f)
               (document-creation-time :before s3p)
               (document-creation-time :before s3v)
               (document-creation-time :overlap s3i)
               (s3d :contained s3f)
               (document-creation-time :before s4a)
               (document-creation-time :before s5f)
               (document-creation-time :before s5r)
               (document-creation-time :before s6q)
               (document-creation-time :before s6x)
               (document-creation-time :before s6sy)
               (s6d :contained s6sy)
               (document-creation-time :before s7y)
               (s7i :contained s7y)
               (document-creation-time :before s7n)
               (document-creation-time :before s8y)
               (document-creation-time :before s8ws)
               (document-creation-time :before s8tr)
               (document-creation-time :overlap s8st)
               (document-creation-time :before s9r)
               (s9d :contained s9r)
               (document-creation-time :before s10pj)
               (s10d :contained s10pj)
               (document-creation-time :before s11p1)
               (s11d :contained s11p1)
               (document-creation-time :before s11tz)
               (document-creation-time :overlap s12i)
               (document-creation-time :before s12yd)
               (document-creation-time :before s13yd)
               (document-creation-time :before s13sy)
               (document-creation-time :before s14q)
               (document-creation-time :before s14zy)
               (document-creation-time :before s15sys)
               (document-creation-time :before s15p)
               (s10d :before s10pj)
               (s2d :before s3d)
               (s3d :before s6d)
               (s6d :before s7i)
               (s7i :before s8y)
               (s11d :before s11tz))
    :modal ((root :modal author)
            (author :full-affirmative s1r)
            (author :full-affirmative s1e)
            (author :full-affirmative s1q)
            (author :full-affirmative s1x)
            (author :full-affirmative s1y)
            (author :full-affirmative s2y)
            (author :full-affirmative s2r)
            (author :full-affirmative s2e)
            (author :full-affirmative s3i)
            (author :full-affirmative s3f)
            (author :full-affirmative s3p)
            (author :full-affirmative s3v)
            (author :full-affirmative s4a)
            (author :full-affirmative s4hf)
            (author :full-affirmative s4gx)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s6q)
            (author :full-negative s6sb)
            (author :full-affirmative s6tk)
            (author :full-affirmative s6zh)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6sh)
            (author :full-affirmative s7y)
            (author :full-affirmative s7n)
            (author :full-affirmative s8y)
            (author :full-affirmative s8wz)
            (author :full-affirmative s8ws)
            (author :full-affirmative s8kr)
            (author :full-affirmative s8tr)
            (author :full-affirmative s9r)
            (author :full-affirmative s9n)
            (author :full-affirmative s10bd)
            (author :full-affirmative s10pj)
            (author :full-affirmative s10jd)
            (author :full-affirmative s11yg)
            (author :full-affirmative s11p1)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11jh)
            (author :full-affirmative s11ll)
            (author :full-negative s11gx)
            (author :full-affirmative s12xx)
            (author :full-affirmative s12i)
            (author :full-affirmative s12yd)
            (author :full-affirmative s13sy)
            (author :full-negative s13yd)
            (author :full-affirmative s14bd)
            (author :full-negative s14zy)
            (author :full-negative s14hy)
            (author :full-affirmative s15sy)
            (author :full-negative s15gg)
            (author :full-negative s15sys))
    :coref ((s1h :same-entity s2hk)
            (s1h :same-entity s4h)
            (s1h :same-entity s12hk)
            (s1b :same-entity s2b)
            (s1b :same-entity s8b)
            (s1sz :same-entity s8sz)
            (s1sz :same-entity s10sz)
            (s1sz :same-entity s11sz)
            (s1w :same-entity s12r)
            (s1w :same-entity s13r)
            (s1g :same-entity s14c)
            (s6g :same-entity s11g)
            (s6g :same-entity s12g)
            (s6g :same-entity s14g)
            (s6x :same-entity s14x)
            (s5o :same-entity s7t)
            (s5r :same-entity s9r))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1and / and
    :snt1 (and
        :op1 (s1c / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (and
                :op1 (s1hk / city
                    :name (s1hkn / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1szn / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1e / 出现-01
            :ARG0 (s1dd / 地 :quant 多)
            :ARG1 (and
                :op1 (s1ws / 水浸)
                :op2 (s1xq / 倾泻-01
                    :ARG1 (s1sn / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (and
        :op1 (s1q / 启动-01
            :ARG0 s1hk
            :ARG1 (s1qq / 情况 :mod 极端)
            :duration (s1tq / temporal-quantity :quant 16 :unit (s1hr / 小时))
            :aspect performance)
        :op2 (s1x / 形容-01
            :ARG0 (s1cq / 当局)
            :ARG1 (s1ry / 雨势)
            :ARG2 (s1yu / 遇-00
                :quant 一
                :frequency (s1nn / 年 :quant 五百)
                :aspect state)
            :aspect performance))
    )

# ::snt 2
# sentence level graph:
(s2e / 涌入-01
    :ARG0 (s2fs / 洪水)
    :ARG1 (and
        :op1 (s2dt / 大堂
            :part-of (s2st / station
                :mod (s2mtr / 港铁)
                :name (s2stn / name :op1 "黄大仙")))
        :op2 (s2yt / 月台
            :part-of s2st))
    :cause (s2y / 降-03
        :ARG1 (s2bx / 暴雨)
        :place (s2qy / 区 :quant 各
            :part-of (s2hk / city
                :name (s2hkn / name :op1 "香港")))
        :temporal (s2d / date-entity :day 7)
        :mod 普遍
        :cause (s2yi / 影响-01
            :ARG0 (s2cl / 云带 :mod 残留
                :source (s2f / natural-disaster
                    :mod 风暴
                    :name (s2fn / name :op1 "海葵")))
            :ARG1 s2qy
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(and
    :op1 (s3id / identity-91
        :ARG1 (s3zx / 中心
            :name (s3zn / name :op1 "黄大仙" :op2 "中心")
            :mod (s3ds / 地铁站 :mod 邻近))
        :ARG2 (s3cz / 重灾区 :quant 一 :unit 个 :mod 另)
        :aspect state)
    :op2 (s3sg / 淹没-01
        :ARG1 (s3cy / 餐厅 :mod 地下 :mod 底层)
        :temporal (s3d / date-entity :day 8)
        :aspect performance)
    :op3 (s3jp / 浸泡-01
        :ARG0 (s3fs / 洪水)
        :ARG1 (s3fe / 电梯 :mod 扶手)
        :aspect process)
    :op4 (s3pf / 漂浮-01
        :ARG0 (s3in / include-91
            :ARG1 桌椅
            :ARG2 杂物)
        :aspect process))

# ::snt 4
# sentence level graph:
(and
    :op1 (s4s / 暂停-01
        :ARG1 (s4sv / 服务 :quant 所有 :mod 几乎
            :mod (and :op1 (s4bus / 巴士) :op2 (s4tr / 电车)))
        :place (s4hk / city
            :name (s4hkn / name :op1 "香港"))
        :duration (s4tq / temporal-quantity :quant 数 :unit 小时)
        :mod 都
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4sv
        :temporal (s4d / date-entity :dayperiod 下午)
        :aspect performance)
    :op3 (s4n / 需要-01
        :ARG1 (s4g / 关闭-01
            :ARG1 (s4zd / 站点 :quant 多
                :mod (s4mtr / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / organization
            :mod 气象
            :name (s5tn / name :op1 "天文台"))
        :ARG1 (s5s / 信号
            :mod (s5w2 / 警告 :mod (s5rain / 暴雨))
            :mod (and
                :op1 黄色
                :op2 红色
                :op3 (s5bk / 黑色
                    :mod (s5lv / 级别
                        :ARG1-of (have-degree-91 :ARG2 高 :ARG3 最)))))
        :temporal (s5tq / temporal-quantity :quant 两 :unit 小时 :mod 内)
        :mod 相继
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5hy / 黑雨)
        :duration (more-than
            :op1 (s5tq2 / temporal-quantity :quant 16 :unit 小时))
        :mod 一共
        :aspect state))

# ::snt 6
# sentence level graph:
(and
    :snt1 (and
        :op1 (s6q / 启动-01
            :ARG0 (s6gov / 政府)
            :ARG1 (s6qq / 情况 :mod 极端)
            :mod 又
            :mod 首次
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6x / 学校 :quant 全 :mod 港)
            :aspect performance)
        :op3 (s6sh / 上班-00
            :ARG0 (s6sj / 上班族 :quant 大部分)
            :mod 无需
            :aspect performance))
    :snt2 (and
        :op1 (s6z / 指-02
            :ARG0 (s6y / organization
                :mod 公立
                :mod 医疗
                :name (s6yn / name :op1 "医管局"))
            :ARG1 (and
                :op1 (s6sy / 受伤-01
                    :ARG0 (s6p / 人 :quant 110)
                    :cause (s6rain / 暴雨)
                    :temporal (s6d / date-entity :weekday 星期五 :dayperiod 下午)
                    :aspect performance)
                :op2 (s6sn / 送院-00
                    :ARG1 s6p
                    :aspect performance))
            :aspect state)
        :op2 (s6h / have-mod-91
            :ARG1 (s6qk / 情况 :possessor (s6p2 / 人 :quant 四))
            :ARG2 严重
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7c / 创下-01
    :ARG0 (s7l / 录得-01
        :ARG0 (s7t / organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / rate-entity-91
            :ARG1 (s7q / 雨量 :quant 158.1 :unit 毫米)
            :ARG2 (s7hr / 小时))
        :temporal (s7d / date-entity :weekday 星期四 :dayperiod 晚 :time 23h00m)
        :aspect performance)
    :ARG1 (s7hh / have-degree-91
        :ARG1 s7q
        :ARG2 高
        :ARG3 最)
    :temporal (s7y / date-entity :year 1884)
    :aspect performance)

# ::snt 8
# sentence level graph:
(and
    :op1 (s8yi / 影响-01
        :ARG0 (s8rain / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳"))
        :mod 同样
        :aspect performance)
    :op2 (s8wy / 位于-01
        :ARG0 (s8st / station
            :name (s8stn / name :op1 "深圳" :op2 "火车站"))
        :ARG1 (s8lh / city
            :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8wz / 遭遇-01
        :ARG0 (s8ex / 出入口 :part-of s8st)
        :ARG1 (s8sw / 水浸)
        :mod 同样
        :aspect performance)
    :op4 (s8kn / 困-01
        :ARG1 (s8p / 人 :quant 一百 :mod 约)
        :ARG2 s8st
        :aspect performance)
    :op5 (s8t / 停驶-00
        :ARG1 (s8lc / 列车
            :ARG0-of (s8k / 开往-01
                :ARG1 (s8sz2 / city
                    :name (s8szn2 / name :op1 "深圳"))
                :ARG2 (s8di / 地 :quant 多)
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(and
    :op1 (s9l / 录得-01
        :ARG1 (s9rf / 降雨量 :quant 465.5 :unit 毫米
            :duration (s9tq / temporal-quantity :quant 12 :unit 小时))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 (s9dq / 当地)
        :ARG1 (s9hd / have-degree-91
            :ARG1 (s9ng / 纪录)
            :ARG2 高
            :ARG3 新)
        :aspect performance))

# ::snt 10
# sentence level graph:
(and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city
            :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10k / 开始-01
            :ARG0 s10sz
            :ARG1 (s10p / 排洪-01
                :ARG0 s10sz
                :aspect performance)
            :temporal (s10d2 / date-entity :time 00h15m)
            :aspect performance)
        :temporal (s10d / date-entity :weekday 星期五 :dayperiod 午夜)
        :aspect performance)
    :op2 (s10j / 加大-01
        :ARG0 s10sz
        :ARG1 (s10lf / 流量 :mod 排洪)
        :temporal (s10q / temporal-quantity :quant 三 :unit 小时 :mod 后)
        :aspect performance))

# ::snt 11
# sentence level graph:
(and
    :op1 (s11y / 预告-01
        :ARG0 (s11gov / 港府)
        :ARG1 (s11p / 排洪-01
            :temporal (s11d2 / date-entity :time 00h00m)
            :aspect performance)
        :temporal (s11d / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11zy / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11t / 提早-01
            :ARG1 (s11jh / 接获-01
                :ARG0 s11off
                :ARG1 (s11tz / 通知
                    :source (s11sz / city
                        :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11tq / temporal-quantity :quant 45 :unit 分钟)
            :aspect performance)
        :aspect state)
    :op3 (s11lx / 联络-01
        :ARG0 s11gov
        :ARG1 (s11dep / 部门 :quant 各)
        :purpose (s11zb / 准备-01
            :ARG0 s11dep
            :aspect performance)
        :aspect performance)
    :op4 (s11bb / 表示-01
        :ARG0 s11gov
        :ARG1 (s11hr / have-mod-91
            :ARG1 (s11wp / 水浸 :quant 多)
            :ARG2 (s11rel / 关系 :mod 直接 :polarity -)
            :aspect state)
        :mod 又
        :aspect performance))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12x / 形容-01
        :ARG0 (s12gov / 港府)
        :ARG1 (s12id / identity-91
            :ARG1 (s12ry / 雨势
                :possessor-of (s12hk / city
                    :name (s12hkn / name :op1 "香港")))
            :ARG2 (s12yu / 遇-00
                :quant 一
                :frequency (s12nn / 年 :quant 五百)
                :aspect state)
            :aspect state)
        :aspect performance)
    :op2 (s12d / 达到-01
        :ARG0 (s12p / 概率 :quant 千分之二)
        :ARG1 s12ry
        :frequency (s12fq / rate-entity-91 :ARG2 (s12yr / 年))
        :aspect performance)
    :op3 (s12t / 提早-01
        :ARG0 s12gov
        :ARG1 (s12y / 应对-01
            :ARG0 s12gov
            :aspect performance)
        :mod 难以
        :mod 大幅
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13p / individual-person
        :name (s13pn / name :op1 "陈国基")
        :ARG1-of (have-org-role-92
            :ARG2 (s13org / government-organization
                :name (s13orgn / name :op1 "政务司"))
            :ARG3 (s13sj / 司长)))
    :quote (s13and / and
        :op1 (s13hc / have-cause-91
            :ARG1 (s13y / 预告-01
                :ARG0 (s13we / person :refer-person 1st :refer-number plural)
                :mod 无法
                :mod 大幅
                :mod 提早
                :manner (s13yd / 应对-01
                    :ARG0 s13we
                    :ARG1 (s13tf / 台风
                        :mod 之前
                        :name (s13tfn / name :op1 "苏拉"))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s13pl / have-mod-91
                :ARG1 (s13cd / 程度 :mod 可 :mod 预测)
                :ARG2 (低 :degree (s13vy / 很))
                :aspect state)
            :aspect state)
        :op2 (s13id / identity-91
            :ARG1 (s13rn / 雨)
            :ARG2 (s13yy / 遇-00 :quant 一 :frequency (s13nn / 年 :quant 五百) :aspect state)
            :aspect state)
        :op3 (s13m / have-mod-91
            :ARG1 s13ry
            :ARG2 (大 :degree (s13dg / 非常))
            :aspect state)
        :op4 (s13t / 提及-00
            :ARG0 (s13cs / 同事)
            :mod 正如
            :aspect performance))
    :aspect performance)

# ::snt 14
# sentence level graph:
(and
    :snt1 (and
        :op1 (s14s / 宣布-01
            :ARG0 (s14gov / 政府)
            :ARG1 (s14q / 启动-01
                :ARG0 s14gov
                :ARG1 (s14zt / 状况 :mod 极端)
                :aspect performance)
            :temporal (s14d / date-entity :dayperiod 清晨 :time 05h30m)
            :aspect performance)
        :op2 (s14yq / 要求-02
            :ARG0 s14gov
            :ARG1 (s14sx / 学校 :quant 所有)
            :ARG2 (s14t / 停课-01
                :ARG0 s14sx
                :aspect performance)
            :aspect performance)
        :op3 (s14hu / 呼吁-01
            :ARG0 s14gov
            :ARG1 (s14ys / 雇主)
            :ARG2 (s14can / 参考-01
                :ARG0 s14ys
                :ARG1 (s14tc / 情况 :mod 台风)
                :purpose (s14an / 安排-01
                    :ARG1 (s14wk / 工作 :mod 弹性))
                :aspect performance)
            :mod 只
            :aspect performance)
        :op4 (s14fa / 发出-01
            :ARG0 s14gov
            :ARG1 (s14yj / 指引 :mod 另)
            :temporal (s14d2 / date-entity :dayperiod 早上 :time 07h00m :mod 许)
            :aspect performance)
        :op5 (s14zh / 指-02
            :ARG0 s14yj
            :ARG1 (s14yq2 / 要求-02
                :ARG0 s14yj
                :ARG1 (s14em / 雇员 :mod 外 :mod (人员 :mod 必要))
                :ARG2 (s14fh / 返回-01
                    :ARG0 s14em
                    :goal (s14dd / 地点 :mod 工作)
                    :aspect performance)
                :aspect performance)
            :aspect state))
    :snt2 (and
        :op1 (s14jq / 解释-01
            :ARG0 (s14cq / 当局)
            :ARG1 (s14id / identity-91
                :ARG1 s14yj
                :ARG2 (s14bz / 资料 :mod 补充)
                :aspect state)
            :aspect performance)
        :op2 (s14zh2 / 指-02
            :ARG0 s14cq
            :ARG1 (s14xh / have-mod-91
                :ARG1 (s14jz / 机制)
                :ARG2 行之有效
                :aspect state)
            :aspect state)
        :op3 (s14hy / 回应-01
            :ARG0 s14cq
            :ARG1 (s14zz / 作出-01
                :ARG0 s14gov
                :ARG1 (s14rq / 要求)
                :temporal s14q
                :mod 一并
                :aspect performance)
            :ARG2 (s14qq / umr-unknown)
            :mod 正面
            :aspect performance)))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15u1 / 使用-01
        :ARG1 (s15mq / monetary-quantity :quant 一亿五千万 :unit (s15hk / 港元))
        :ARG2 (s15s / 搭建-01
            :ARG1 (s15sy / 系统
                :mod (s15sm / 短讯 :mod 紧急))
            :aspect performance)
        :aspect performance)
    :op2 (s15u2 / 使用-01
        :ARG1 s15sy
        :temporal (s15rain / 暴雨)
        :aspect performance)
    :op3 (s15sh / 说-01
        :ARG0 (s15p / individual-person
            :name (s15pn / name :op1 "卓永兴")
            :ARG1-of (have-org-role-92
                :ARG2 (s15org / government-organization
                    :name (s15orgn / name :op1 "政务司"))
                :ARG3 (s15sj / 司长 :mod 副)))
        :quote (s15rr / 认为-01
            :ARG0 s15p
            :ARG1 (s15zy / 知道-01
                :ARG0 (s15pub / 公众 :quant 所有 :mod 清醒)
                :ARG1 (s15xj / 下-00
                    :ARG1 s15rain
                    :aspect performance)
                :mod 都
                :aspect state)
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
        (document-creation-time :before s1e)
        (document-creation-time :before s1xq)
        (document-creation-time :before s1q)
        (document-creation-time :before s1x)
        (document-creation-time :overlap s1yu)
        (document-creation-time :before s2e)
        (document-creation-time :before s2y)
        (document-creation-time :before s2yi)
        (document-creation-time :before s2d)
        (document-creation-time :overlap s3id)
        (document-creation-time :before s3sg)
        (document-creation-time :before s3jp)
        (document-creation-time :before s3pf)
        (document-creation-time :before s3d)
        (document-creation-time :before s4s)
        (document-creation-time :before s4r)
        (document-creation-time :before s4n)
        (document-creation-time :before s4g)
        (document-creation-time :before s4d)
        (document-creation-time :before s5f)
        (document-creation-time :overlap s5w)
        (document-creation-time :before s6q)
        (document-creation-time :before s6t)
        (document-creation-time :before s6sh)
        (document-creation-time :before s6z)
        (document-creation-time :before s6sy)
        (document-creation-time :before s6sn)
        (document-creation-time :overlap s6h)
        (document-creation-time :before s6d)
        (document-creation-time :before s7c)
        (document-creation-time :before s7l)
        (document-creation-time :before s7d)
        (document-creation-time :before s7y)
        (document-creation-time :before s8yi)
        (document-creation-time :overlap s8wy)
        (document-creation-time :before s8wz)
        (document-creation-time :before s8kn)
        (document-creation-time :before s8k)
        (document-creation-time :before s8t)
        (document-creation-time :before s9l)
        (document-creation-time :before s9c)
        (document-creation-time :before s9d)
        (document-creation-time :before s10b)
        (document-creation-time :before s10k)
        (document-creation-time :before s10p)
        (document-creation-time :before s10j)
        (document-creation-time :before s10d)
        (document-creation-time :before s10d2)
        (document-creation-time :before s11y)
        (document-creation-time :before s11p)
        (document-creation-time :before s11zy)
        (document-creation-time :before s11t)
        (document-creation-time :before s11jh)
        (document-creation-time :before s11lx)
        (document-creation-time :before s11zb)
        (document-creation-time :before s11bb)
        (document-creation-time :overlap s11hr)
        (document-creation-time :before s11d)
        (document-creation-time :before s12x)
        (document-creation-time :overlap s12id)
        (document-creation-time :before s12d)
        (document-creation-time :before s12t)
        (document-creation-time :before s12y)
        (document-creation-time :before s13s)
        (document-creation-time :before s13y)
        (document-creation-time :before s13yd)
        (document-creation-time :before s13t)
        (document-creation-time :overlap s13id)
        (document-creation-time :overlap s13m)
        (document-creation-time :before s13hc)
        (document-creation-time :before s14s)
        (document-creation-time :before s14q)
        (document-creation-time :before s14yq)
        (document-creation-time :before s14t)
        (document-creation-time :before s14hu)
        (document-creation-time :before s14can)
        (document-creation-time :before s14an)
        (document-creation-time :before s14fa)
        (document-creation-time :before s14zh)
        (document-creation-time :before s14yq2)
        (document-creation-time :before s14jq)
        (document-creation-time :overlap s14id)
        (document-creation-time :overlap s14xh)
        (document-creation-time :before s14hy)
        (document-creation-time :before s14zz)
        (document-creation-time :before s14d)
        (document-creation-time :before s14d2)
        (document-creation-time :before s15s)
        (document-creation-time :before s15u1)
        (document-creation-time :before s15u2)
        (document-creation-time :before s15sh)
        (document-creation-time :before s15rr)
        (document-creation-time :before s15zy)
        (document-creation-time :before s15xj)
        (s2d :contained s2y)
        (s3d :contained s3sg)
        (s4d :contained s4r)
        (s6d :contained s6sy)
        (s7d :contained s7l)
        (s9d :contained s9l)
        (s10d :contained s10b)
        (s10d2 :contained s10k)
        (s11d :contained s11y)
        (s14d :contained s14s)
        (s14d2 :contained s14fa)
        (s2y :before s2e)
        (s10k :before s10j)
        (s11y :before s11p))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1e)
        (author :full-affirmative s1xq)
        (author :full-affirmative s1q)
        (author :full-affirmative s1x)
        (author :full-affirmative s1yu)
        (author :full-affirmative s2e)
        (author :full-affirmative s2y)
        (author :full-affirmative s2yi)
        (author :full-affirmative s3id)
        (author :full-affirmative s3sg)
        (author :full-affirmative s3jp)
        (author :full-affirmative s3pf)
        (author :full-affirmative s4s)
        (author :full-affirmative s4r)
        (author :full-affirmative s4n)
        (author :full-affirmative s4g)
        (author :full-affirmative s5f)
        (author :full-affirmative s5w)
        (author :full-affirmative s6q)
        (author :full-affirmative s6t)
        (author :full-negative s6sh)
        (author :full-affirmative s6z)
        (author :full-affirmative s6sy)
        (author :full-affirmative s6sn)
        (author :full-affirmative s6h)
        (author :full-affirmative s7c)
        (author :full-affirmative s7l)
        (author :full-affirmative s8yi)
        (author :full-affirmative s8wy)
        (author :full-affirmative s8wz)
        (author :full-affirmative s8kn)
        (author :full-affirmative s8k)
        (author :full-affirmative s8t)
        (author :full-affirmative s9l)
        (author :full-affirmative s9c)
        (author :full-affirmative s10b)
        (author :full-affirmative s10k)
        (author :full-affirmative s10p)
        (author :full-affirmative s10j)
        (author :full-affirmative s11y)
        (author :full-affirmative s11p)
        (author :full-affirmative s11zy)
        (author :full-affirmative s11t)
        (author :full-affirmative s11jh)
        (author :full-affirmative s11lx)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bb)
        (author :full-negative s11hr)
        (author :full-affirmative s12x)
        (author :full-affirmative s12id)
        (author :full-affirmative s12d)
        (author :full-negative s12t)
        (author :full-affirmative s12y)
        (author :full-affirmative s13s)
        (author :full-negative s13y)
        (author :full-affirmative s13yd)
        (author :full-affirmative s13t)
        (author :full-affirmative s13id)
        (author :full-affirmative s13m)
        (author :full-affirmative s13hc)
        (author :full-affirmative s14s)
        (author :full-affirmative s14q)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14t)
        (author :full-affirmative s14hu)
        (author :full-affirmative s14can)
        (author :full-affirmative s14an)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14zh)
        (author :full-negative s14yq2)
        (author :full-affirmative s14jq)
        (author :full-affirmative s14id)
        (author :full-affirmative s14xh)
        (author :full-negative s14hy)
        (author :full-negative s14zz)
        (author :full-affirmative s15s)
        (author :full-negative s15u1)
        (author :full-negative s15u2)
        (author :full-affirmative s15sh)
        (author :full-affirmative s15rr)
        (author :full-affirmative s15zy)
        (author :full-affirmative s15xj))
    :coref ((s1hk :same-entity s2hk)
        (s1hk :same-entity s4hk)
        (s1hk :same-entity s12hk)
        (s1sz :same-entity s8sz)
        (s1sz :same-entity s9dq)
        (s1sz :same-entity s10sz)
        (s1sz :same-entity s11sz)
        (s1cq :same-entity s6gov)
        (s1cq :same-entity s14cq)
        (s6gov :same-entity s11gov)
        (s6gov :same-entity s12gov)
        (s6gov :same-entity s14gov)
        (s5t :same-entity s7t)
        (s2mtr :same-entity s4mtr)
        (s1ry :same-entity s12ry)
        (s1ry :same-entity s13ry)
        (s1r :same-entity s2bx)
        (s2bx :same-entity s5rain)
        (s2bx :same-entity s6rain)
        (s2bx :same-entity s8rain)
        (s2bx :same-entity s15rain)))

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
  the gold has, you do not: and; and :snt1 and; and; and :op1 重创-01; 重创-01; 重创-01 :ARG0 暴雨; 重创-01 :ARG1 and; and; and :op1 city; and :op2 city; 重创-01 :aspect performance; and :op2 出现-01; 出现-01; 出现-01 :ARG0 地 ... (37 more)
  you have, the gold does not: None; None :snt1 None; None :op1 None; None; None :ARG0 暴雨; None :ARG1 s1and; s1and; s1and :op1 city; s1and :op2 city; None :aspect process; None :op2 None; None; None :ARG0 地; None :ARG1 s1and ... (23 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 降-01 :cause 影响-01; 影响-01; 影响-01 :ARG0 云带; 残留-01 :ARG0 云带; 残留-01 ... (22 more)
  you have, the gold does not: None; None :ARG0 云带; 云带 :mod 残留; 风暴 :possessor 云带; 风暴 :name name; name :op1 "海葵"; None :ARG1 and; and :op1 None; None; None :ARG1 暴雨; None :mod 普遍; None :place 区; 区; 区 :quant 各 ... (13 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state ... (30 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 中心; 中心; 中心 :mod 黄大仙; 中心 :mod 邻近; None :ARG2 重灾区; 重灾区 :quant 一; None :aspect state; None :op2 None; None; None :ARG0 洪水; None :ARG1 餐厅 ... (15 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and; and :op1 巴士; 巴士; and :op2 电车; 电车; and :quant 所有; 所有; 所有 :mod 几乎 ... (27 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 服务; 服务; 服务 :mod None; 服务 :quant 所有; 服务 :mod 几乎; city :part 服务; None :duration temporal-quantity; temporal-quantity :quant 数; None :mod 都; None :aspect process; None :op1 巴士 ... (19 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: and; and :op1 发出-01; 发出-01; 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 气象; 发出-01 :ARG1 信号; 警告; 暴雨; 信号 :mod and; and; and :op1 黄色 ... (39 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 government-organization; government-organization; government-organization :mod 气象; government-organization :name name; None :ARG1 信号; 信号 :mod None; None :temporal None; None; None :quant 两; None :unit 小时; None :mod 内 ... (17 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and; and :op1 启动-01; 启动-01; 启动-01 :ARG0 政府; 启动-01 :ARG1 情况; 极端; 启动-01 :mod 又; 又; 启动-01 :aspect performance; and :cause 启动-01; and; and :op1 停课-01; 停课-01; 停课-01 :ARG0 学校 ... (51 more)
  you have, the gold does not: None; None :snt1 None; None :op1 None; None; None :ARG0 政府; None :mod 又; None :mod 首次; None :ARG1 情况; None :aspect process; None :op2 None; None; None :ARG1 学校; 学校 :mod 全; 学校 :mod 港 ... (32 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01; 录得-01 :ARG0 organization; organization; organization :name name; 录得-01 :ARG1 雨量; 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最 ... (18 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 government-organization; government-organization; government-organization :name name; None :ARG1 雨量; 雨量 :mod 每; 雨量 :mod 小时; None :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity; date-entity :time 00h00m ... (12 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: and; and :op1 影响-01; 影响-01; 影响-01 :ARG0 暴雨; 影响-01 :ARG1 city; 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :mod 同样; 同样; 影响-01 :aspect performance ... (39 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 暴雨; None :ARG1 city; None :mod 同样; None :aspect process; None :op2 None; None; None :ARG0 station; None :ARG1 city; city; city :name name; None :aspect state ... (24 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 录得-01; 录得-01 :ARG1 降雨量; 毫米; 降雨量 :duration 小时; 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来 ... (7 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 降雨量; 降雨量 :temporal None; None; None :quant 12; None :unit 小时; None :place 地; 地; 地 :mod 当地; None :temporal date-entity; None :aspect performance; None :op2 None ... (10 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 city; 表示-01 :ARG1 and; and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; and :op2 加大-01; 加大-01; 加大-01 :ARG1 流量; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance ... (13 more)
  you have, the gold does not: None; None :ARG0 city; None :ARG1 None; None; None :op1 None; None; None :ARG0 city; None :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect process; None :temporal date-entity; None :aspect process; None :op2 None; None ... (12 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: and; and :op1 预告-01; 预告-01; 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 预告-01 :ARG1 排洪-01; 00h00m; 排洪-01 :aspect activity; 预告-01 :aspect performance; 预告-01 :temporal date-entity; 23h44m; and :op2 指-02 ... (53 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 政府; 政府; 政府 :mod 港; None :ARG1 排洪-01; 排洪-01 :aspect process; None :temporal date-entity; None :aspect performance; None :op2 None; None; None :ARG0 官员; None :ARG1 None ... (39 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 形容-01 :ARG1 雨势; name; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity ... (41 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 政府; 政府; 政府 :mod 港; None :ARG1 identity-91; identity-91; identity-91 :ARG1 雨势; identity-91 :ARG2 遇-00; 遇-00; 遇-00 :frequency None; None; None :quant 五百 ... (21 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01; 说-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 司长; 说-01 :ARG1 and; and; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨 ... (74 more)
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 individual-person; None; None :ARG2 government-organization; None :ARG3 司长; None :quote None; None; None :op1 None; None; None :ARG1 雨势; None :ARG2 大; 大; 大 :mod 非常 ... (31 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and; and :snt1 and; and; and :op1 宣布-01; 宣布-01; 宣布-01 :ARG0 政府; 宣布-01 :ARG1 启动-01; 启动-01; 启动-01 :ARG1 状况; 极端; 启动-01 :aspect performance; 宣布-01 :temporal date-entity; 清晨; 05h30m ... (116 more)
  you have, the gold does not: None; None :snt1 None; None :op1 None; None; None :ARG0 政府; None :ARG1 None; None; None :ARG0 政府; None :ARG1 状况; None :temporal date-entity; None :aspect performance; None :ARG1 情况; None :aspect performance; None :aspect performance ... (87 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: and; and :op1 使用-01; 使用-01; 使用-01 :ARG1 系统; 系统 :mod 短讯; 短讯; 短讯 :mod 紧急; 紧急; 搭建-01 :ARG1 系统; 搭建-01; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity ... (44 more)
  you have, the gold does not: None; None :op1 None; None; None :polarity -; None :ARG1 系统; 系统 :mod None; None; None :mod 紧急; None :ARG1 系统; None; None :extent None; None; None :quant 一亿五千万; None :unit 港元 ... (34 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 重创-01(s1)); (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 重创-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (author :full-affirmative 出现-01(s1)); (author :full-affirmative 启动-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 影响-01(s2)); (author :full-affirmative 降-01(s2)); (author :full-affirmative 涌入-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (author :full-affirmative identity-91(s3)) ... (195 more)
  you have, the gold does not: (document-creation-time :overlap 遇-00(s1)); (author :full-affirmative 遇-00(s1)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (date-entity(s2) :before date-entity(s3)); (city(s1) :same-entity city(s4)); (document-creation-time :before 雨(s5)); (author :full-affirmative 雨(s5)); (document-creation-time :before 情况(s6)); (document-creation-time :before 学校(s6)); (date-entity(s3) :before date-entity(s6)); (author :full-affirmative 情况(s6)); (document-creation-time :before 雨量(s7)); (date-interval(s7) :contained 雨量(s7)); (document-creation-time :before 纪录(s7)); (date-entity(s6) :before date-interval(s7)); (author :full-affirmative 雨量(s7)); (author :full-affirmative 纪录(s7)); (government-organization(s5) :same-entity government-organization(s7)); (document-creation-time :before 水浸(s8)); (document-creation-time :before 列车(s8)); (document-creation-time :overlap station(s8)); (author :full-affirmative 水浸(s8)); (author :full-affirmative 列车(s8)); (暴雨(s1) :same-entity 暴雨(s8)); (city(s1) :same-entity city(s8)); (document-creation-time :before 降雨量(s9)); (date-entity(s9) :contained 降雨量(s9)) ... (33 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and; and :snt1 and; and; and :op1 重创-01; 重创-01 :ARG1 and; and; and :op1 city; and :op2 city; and :op2 出现-01; 地 :part and; 地 :mod 多; 多; 出现-01 :ARG1 and; and ... (25 more)
  you have, the gold does not: s1andx; s1andx :snt1 None; None; None :op1 重创-01; 重创-01 :ARG1 None; None :op1 city; None :op2 city; None :op2 出现-01; 地 :quant 多; 出现-01 :ARG1 None; None :op1 水浸; 水浸; None :op2 倾泻-01; None :op1 启动-01 ... (14 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵 ... (17 more)
  you have, the gold does not: 涌入-01 :ARG1 None; None; None :op1 大堂; station :part 大堂; station :mod 港铁; None :op2 月台; station :part 月台; 涌入-01 :cause 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :quant 各; city :part 区 ... (9 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; 另; 重灾区 :quant 1; 个; and-91 :op2 淹没-01; 餐厅 :place 底层 ... (17 more)
  you have, the gold does not: None; None :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :name name; 中心 :mod 地铁站; 地铁站 :mod 邻近; 重灾区 :quant 一; None :op2 淹没-01; 餐厅 :mod 地下; 餐厅 :mod 底层; None :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect process ... (4 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and; and :op1 巴士; and :op2 电车; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; temporal-quantity :quant "数" ... (13 more)
  you have, the gold does not: None; None :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :quant 所有; 服务 :mod 几乎; 服务 :mod None; 暂停-01 :place city; temporal-quantity :quant 数; None :op1 巴士; None :op2 电车; None :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal date-entity ... (5 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: and; and :op1 发出-01; 气象; 信号 :mod 暴雨; 信号 :mod and; and; and :op1 黄色; 黄色; and :op2 红色; 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别 ... (24 more)
  you have, the gold does not: None; None :op1 发出-01; 警告 :mod 暴雨; 信号 :mod None; 发出-01 :temporal temporal-quantity; temporal-quantity :quant 两; temporal-quantity :mod 内; 发出-01 :mod 相继; None :op1 黄色; None :op2 红色; None :op3 黑色; 黑色 :mod 级别; None :ARG1 级别; None ... (11 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and; and :op1 启动-01; 极端; 又; and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; 港; 港 :mod 全; 全; and :op2 上班-01; 上班-01; 上班-01 :ARG0 上班族 ... (40 more)
  you have, the gold does not: None; None :snt1 None; None :op1 启动-01; 启动-01 :mod 首次; None :op2 停课-01; 学校 :quant 全; 学校 :mod 港; None :op3 上班-00; 上班-00; 上班-00 :ARG0 上班族; 上班族 :quant 大部分; 上班-00 :mod 无需; 上班-00 :aspect performance; None :snt2 None ... (20 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG1 雨量; 毫米; 雨量 :frequency 每小时; 每小时; 高; 最; have-degree-91 :range 以来; 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91 ... (11 more)
  you have, the gold does not: 创下-01; 创下-01 :ARG0 录得-01; 录得-01 :ARG1 rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 雨量; rate-entity-91 :ARG2 小时; 小时; 录得-01 :temporal date-entity; 创下-01 :ARG1 have-degree-91; 创下-01 :temporal date-entity; 创下-01 :aspect performance
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: and; and :op1 影响-01; 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 同样; and :op2 遭遇-01; 出入口 :part station; 位于-01 :ARG1 city-district; city-district; city-district :name name ... (22 more)
  you have, the gold does not: None; None :op1 影响-01; None :op2 位于-01; 位于-01 :ARG1 city; city; city :name name; 位于-01 :aspect state; None :op3 遭遇-01; station :part 出入口; 遭遇-01 :ARG1 水浸; 水浸; None :op4 困-01; 人 :quant 一百; 人 :mod 约 ... (11 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 毫米; 降雨量 :duration 小时; 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; 高; 新; have-degree-91 :range 以来; 以来; 以来 :op1 纪录; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: None; None :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; None :op2 创下-01; 创下-01; 创下-01 :ARG0 当地; 创下-01 :ARG1 have-degree-91; have-degree-91 :ARG1 纪录; 创下-01 :aspect performance
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; and :op2 加大-01; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 加大-01 :temporal 后; 后; 后 :op1 temporal-quantity; 小时 ... (3 more)
  you have, the gold does not: None; None :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect performance; 开始-01 :temporal date-entity; 开始-01 :aspect performance; None :op2 加大-01; 加大-01 :ARG0 city; 流量 :mod 排洪; 加大-01 :temporal temporal-quantity ... (2 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: and; and :op1 预告-01; 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 00h00m; 排洪-01 :aspect activity; 23h44m; and :op2 指-02; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :ARG0 government-organization ... (32 more)
  you have, the gold does not: None; None :op1 预告-01; 预告-01 :ARG0 港府; 港府; 排洪-01 :aspect performance; None :op2 指-02; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 官员; 提早-01 :aspect performance; None :op3 联络-01; 联络-01 :ARG0 港府; 部门 :quant 各; 联络-01 :purpose 准备-01 ... (14 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 形容-01 :ARG1 雨势; name; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 500; temporal-quantity :unit 年 ... (34 more)
  you have, the gold does not: None; None :op1 形容-01; 形容-01 :ARG0 港府; 港府; 形容-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 雨势; identity-91 :ARG2 遇-00; 遇-00; 遇-00 :quant 一; 遇-00 :frequency 年; 年 :quant 五百; 遇-00 :aspect state; identity-91 :aspect state ... (13 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势 ... (62 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 government-organization; None :ARG3 司长; 说-01 :quote and; and :op1 have-cause-91; have-cause-91; have-cause-91 :ARG1 预告-01; person :refer-person 1st; 预告-01 :mod 无法; 预告-01 :mod 大幅; 预告-01 :mod 提早; 预告-01 :manner 应对-01; 应对-01 :ARG0 person ... (38 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and; and :snt1 and; and; and :op1 宣布-01; 极端; 清晨; 05h30m; and :op2 but-91; but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有 ... (74 more)
  you have, the gold does not: None; None :snt1 None; None :op1 宣布-01; 启动-01 :ARG0 政府; None :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; None :op3 呼吁-01; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :ARG1 工作 ... (43 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: and; and :op1 使用-01; 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; 使用-01 :polarity -; and :op2 说-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG0 person ... (30 more)
  you have, the gold does not: None; None :op1 使用-01; monetary-quantity :quant 一亿五千万; 使用-01 :ARG2 搭建-01; None :op2 使用-01; 使用-01 :aspect performance; None :op3 说-01; None :ARG1 individual-person; None; None :ARG2 government-organization; None :ARG3 司长; 司长; 司长 :mod 副; 说-01 :quote 认为-01 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)) ... (122 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 倾泻-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-01(s1)); (document-creation-time :overlap 遇-00(s1)); (author :full-affirmative 形容-01(s1)); (author :full-affirmative 遇-00(s1)); (document-creation-time :before 涌入-01(s2)); (document-creation-time :before 降-03(s2)); (document-creation-time :before 影响-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 降-03(s2)); (降-03(s2) :before 涌入-01(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 关闭-01(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 恢复-01(s4)); (city(s1) :same-entity city(s4)) ... (112 more)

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
