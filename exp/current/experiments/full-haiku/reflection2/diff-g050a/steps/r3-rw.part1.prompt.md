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

- Every node needs a variable, nested ones too: `:quant (s1q / 一)`, `:mod (s3m / 已经)`, `(s2a / and …)`, `(s13h / have-org-role-91 …)`. Write the root as `(s3a / and`, never as a bare `(and`. A node without a variable cannot be scored, and it cannot appear at document level. Document-level triples may use only variables that are defined in the sentence graphs. Check this before finishing.
- Chinese documents: every lexical concept is the Chinese word as written. Do not use English translations (many, all, society, teacher, typhoon…): write 多, 所有, 社会, 老师, 台风. Only abstract concepts (person, thing, city, date-entity …), NE types and roleset names are English.
- Follow the word segmentation: one concept per token. Split tokens that are separated by spaces: 贞孝 节烈 牌坊 → 牌坊 :mod 贞孝 :mod 节烈; 紧急 短讯 系统 → 系统 :mod (短讯 :mod 紧急). Keep a token that has no space inside it whole, even when it could be analysed further: 各地, 各区, 贞孝节烈, 节孝祠, 贞节牌坊, 国民政府, 每小时, 副司长, 行之有效 (→ 行之有效-01), 钦旌节孝. Never merge tokens into one invented concept (封建时代, 政府当局, 下暴雨).
- Do not write `:modal-strength` inside the sentence graphs. At document level, give every event an author triple: `(author :full-affirmative X)`, or `:full-negative` for negated events. Keep author as the conceiver inside reported speech too. Give modal triples only to events, never to entity nodes.
- Negation: put `:polarity -` on the negated event node in the graph (没/不/未/并未/无需/没有/达不到 → 达到-01 :polarity -; 一点 没 落下 → 落下 :polarity -), and also mark that event `:full-negative` at document level. Do not leave 不 or 没 as a `:mod` concept.
- Every event node gets `:aspect`, nested ones included. Use performance for single completed events, even ones described as "happening" (重创, 淹没, 涌入, 发出, 启动). Do not use process for them. Use state for 是/有/位于/困/停驶 situations and for property predicates. Use habitual for 常用, for generic "五百年一遇" and for regular practice.
- Document-level temporal:
  - Past events: `(document-creation-time :before X)`. States that still hold: `(document-creation-time :overlap X)`.
  - Generic or habitual statements (五百年一遇, a description of a construction that is always true): `(present-reference :overlap X)`.
  - Add event–event links inside a sentence: `(A :overlap B)` for co-occurring events, `(A :after B)` when B follows A, and `(date :contained event)` when a date is given. The gold anchors the first event to the DCT or to the date, then chains the rest of the sentence's events to it.
- Coreference:
  - Link every later mention of a recurring entity to its first mention with `:same-entity`: the topic of the document, recurring persons, organisations, places.
  - Use `:subset-of` when a later mention is one member of a class mentioned earlier (one specific 牌坊 vs 贞孝节烈牌坊 in general).
  - Never put a `name`, a `date-entity` or a re-entrancy inside one sentence in a `:coref` triple.
- Overt pronouns: keep 他, 其 and 它 as concepts written as in the text, with `:refer-person 3rd :refer-number singular`. Write 我 / 我们 as `person :refer-person 1st :refer-number singular/plural`. Do not replace a pronoun with a re-entrancy of the named person; link it with `:same-entity` at document level instead.
- Number + classifier: the number (as written) goes on `:quant` and the classifier on `:unit`, each with a variable: 一种 → `:quant (s1y / 一) :unit (s1k / 种)`; 这座牌坊 → `:quant (s13q / 这) :unit (s13u / 座)`.
- Counts with a measure or plain count noun: the gold wrote these in digits: 两小时 → `temporal-quantity :quant 2 :unit (小时)`; 四人 → 人 :quant 4; 约一百人 → `:quant 100`; 五百年 → `:quant 500`; 三小时 → 3. Arabic numerals stay numbers.
- Vague quantity words stay concepts: `:quant "数"`, `:quant "多"`, `:quant "一些"`, `:mod 所有`, `:mod 至少`.
- Calendars are not converted: 民国 十三 年 十一 月 → `(民国 :year 十三 :month 十一)`.
- Dynasties and periods (古代, 封建 时代, 清代, 民国 …) are plain concepts attached with `:era`, not with `:temporal`: 产物 :era 古代; 看重 :era (时代 :mod 封建). Clock times have no colon: `:time 23h44m`. Weekdays and day periods are the Chinese words (`:weekday 星期五`, `:dayperiod 下午`, `:dayperiod 午夜`).
- A country or place that modifies a noun is attached with `:place`, not with `:possessor` or `:mod`: 中国社会 → 社会 :place country; 封建社会的制度 → 制度 :place 社会; 中国古代 → 古代 :place country.
- Reason and contrast between clauses:
  - 由于/因为 X，所以 Y → `(have-cause-91 :ARG1 Y :ARG2 X)`. A causal clause inside a clause can be `:cause` on its result. The gold also used `have-reason-91 :ARG1 result :ARG2 reason` for 所以.
  - 但/但是 → `but-91`. 虽然…但 → but-91 with the 虽然 clause first.
  - 而/则 between parallel clauses → `and-contrast`. 然后/于是/并, and a 而 that continues a story → `consecutive`. Do not put 则 in as a `:mod`.
- 有 不同 / 略有 不同 / 均 有 不同 → write `同-01` (or 同-00) `:polarity -` directly, with `:ARG0` the things compared and `:mod` 均 / 略有. No 有-01 node.
- 有 (exist, location): `有-03` takes `:ARG1` for the place or possessor and `:ARG2` for the thing (the gold's choice). Never use ARG0. `exist-91` (ARG1 location, ARG2 theme) is also fine for X 内 有 Y. X 位于 Y → `位于-01 :ARG0 X :ARG1 Y`.
- 只有 X 的情况下 → have-91 under `:condition`.
- X 为/是 Y → `identity-91`, no 是-01, no have-role-91. A cleft such as 是 当地 村民 … 所 建 is just the event 建-01 (no identity-91).
- Possession: write possessum `:possessor-of` possessor, or possessor `:possessor` possessum. Never `:poss`, `:location`, `:domain`.
- 如 … at the start of a sentence, and 其他有名的 … 包括 …: wrap as `(have-example-91 :ARG1 (sNi / implicit-predicate) :ARG2 <event>)`.
- 等 after a list → `include-91` (list `:ARG1`, category `:ARG2`), or the list under `and` with 等 as an item.
- Persons with a post: person `:ARG1-of (have-org-role-91 :ARG2 organization :ARG3 职位)`. The gold wrote the -91 names, have-org-role-91 for 司长 / 副司长 and have-rel-role-91 for other relations, so use them. Never attach the role with `:mod`. Named persons in Chinese are `individual-person`.
- Names: one `:op` per segmented token. 香港 中文 大学 → "香港" "中文" "大学"; 维基 新闻 → `newspaper` "维基" "新闻".
- When an organisation is written with its full location chain, the gold put the whole chain into one name: 中华 人民 共和国 湖南省 衡阳县 文物局 → `government-organization` with six ops.
- 香港 and 深圳 are `city`. 港府 → `government-organization :name "港府"`. 黄大仙 中心 → `building`. 圣诞 and 元旦 → `festival`. 台风 苏拉 and 风暴 海葵 → `natural-disaster`. Common nouns (当局, 官员, 政府 used in general) stay plain concepts.
- Degree words: 非常/十分/更 → `:degree (sNd / 非常)`. 很 → `:mod (很)`. 最高 / 新高 → `have-degree-91 :ARG1 entity :ARG2 (高) :ARG3 (最/新)`, with `:range (以来 :op1 纪录)` for 有纪录以来.
- Adverbs 仍, 亦, 也, 已经, 均, 都, 又, 只, 同样, 必须, 才能, 其实, 真正 are `:mod` concepts on the event. 无法 X / 只能 X / 不得不 X: X is the event, with `:mod 无法` (X full-negative) or `:mod 只能`. 大肆, 相继, 成功, 正面, 亲 → `:manner`.
- A line with two sentences (a 。 inside the line): write `(sNa / and :snt1 … :snt2 …)`.
- Reported speech: the speech verb (表示, 说, 指) takes the content as `:ARG1`, or `:quote` for a direct quotation in “ ”.
- Recorded senses and cases:
  - 水浸 → `浸-01 :ARG2 (水)`; 山泥 倾泻 → `倾泻-01 :ARG1 山泥`.
  - 五百年一遇 → `遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual`. 形容 X 是 Y → `形容-01 :ARG1 X :ARG2 Y`, no identity-91.
  - 区分 → 区分-01. 痛苦 used as a verb → `痛苦-01` (ARG0 sufferer, ARG1 cause). 落下 'leave undone' → 落下-01.
  - 开考, 重考 → -01. 考查 → 考查-00.
  - 黑雨 → the gold made it a named `natural-disaster`.
- Sense numbers: check with `propbank_lookup` and use the listed sense. Use `-01` for common verbs the gold wrote as -01 even when PropBank lacks them (建立-01, 执政-01, 开考-01, 重考-01, 准许-01, 允许-01, 降-01, 遭到-01). Use `-00` only for a word that has no entry and is not on this list.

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
            :mod (s1g / 贞孝)
            :mod (s1j / 节烈))
        :ARG2 (s1x / thing
            :quant (s1y / 一)
            :unit (s1k / 种)
            :part-of s1p)
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1q / 产物
            :mod (s1w / 文化)
            :era (s1o / 古代
                :place (s1c / country
                    :name (s1cn / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2g / 贞孝)
        :mod (s2j / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2tb / 旌表
                    :mod (s2tq / 贞节))
                :place (s2sh / 社会
                    :mod (s2fe / 封建)
                    :place (s2ch / country
                        :name (s2cn / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3g / 贞孝)
            :mod (s3j / 节烈))
        :ARG2 (s3rw / 奖励
            :ARG1-of (s3yy / 用于-01
                :ARG2 (s3bb / 表扬-01
                    :ARG1 (s3nv / 女性)
                    :reason (s3xing / 行为
                        :mod (s3sj / 守节-01
                            :ARG0 s3nv
                            :aspect habitual)
                        :mod (s3sx / 守孝-00
                            :ARG0 s3nv
                            :aspect habitual))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3sh / 社会
            :place (s3c / country
                :name (s3cn / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3zc / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3x / 孝义
                :possessor s3f))
        :degree (s3d / 非常)
        :era (s3shi / 时代
            :mod (s3fe / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4d / 区分-01
        :ARG1 (s4p / 牌坊
            :mod (s4g / 贞孝节烈))
        :ARG2 (s4inc / include-91
            :ARG1 (s4l / and
                :op1 (s4q1 / 贞节)
                :op2 (s4q2 / 贞寿)
                :op3 (s4q3 / 贞烈)
                :op4 (s4q4 / 节孝)
                :op5 (s4q5 / 节烈))
            :ARG2 (s4cat / 牌坊))
        :mod (s4yi / 亦)
        :aspect habitual)
    :ARG2 (s4t / 同-01
        :polarity -
        :ARG0 (s4sj / 事迹
            :possessor (s4r / 人士
                :quant (s4e / 每个)
                :ARG1-of (s4bb / 表扬-01
                    :aspect performance))
            :mod (s4sheng / 生平))
        :mod (s4jun / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and-contrast
    :op1 (s5b / but-91
        :ARG1 (s5c / 存在-01
            :ARG1 (s5z / 制度
                :mod (s5zz / 旌表
                    :mod (s5zq / 贞节)))
            :era (s5qin / 秦代)
            :mod (s5jiu / 就)
            :mod (s5yi / 已经)
            :aspect state)
        :ARG2 (s5t / 追溯-02
            :ARG0 (s5j / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5g / 贞孝)
                    :mod (s5jie / 节烈))
                :mod (s5zao / 早
                    :degree (s5zui / 最))
                :aspect performance)
            :ARG1 (s5ming / 明代)
            :aspect performance))
    :op2 (s5d / 得到-01
        :ARG0 s5p
        :ARG1 (s5bz / 保证
            :mod (s5fz / 法制))
        :mod (s5yi2 / 亦)
        :era (s5nj / 年间
            :mod (s5ming2 / 明代))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6i / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6g / 贞孝节烈))
    :place (s6dd / 各地
        :place (s6c / country
            :name (s6cn / name :op1 "中国")))
    :era (s6er / 二代
        :mod (s6mq / 明清))
    :manner (s6ds / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7a / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7gz / 政府))
        :ARG1 (s7yl / 银两)
        :purpose (s7j / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7g / 贞孝)
                :mod (s7jie / 节烈)))
        :era (s7q / 清代)
        :aspect performance)
    :ARG2 (s7x / thing
        :quant (s7y / 一)
        :unit (s7k / 种)
        :part-of (s7f / 方法
            :quant 3
            :unit (s7u / 种)
            :mod (s7b / 旌表
                :mod (s7bq / 贞节))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8e / 设立-01
        :ARG0 (s8q / 当局
            :era (s8ch / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8dd / 各地
            :place (s8c / country
                :name (s8cn / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8d / 达到-01
        :polarity -
        :ARG0 s8q
        :ARG1 (s8xg / 效果
            :ARG1-of (s8zx / 彰显-01
                :ARG1 (s8sj / 守节-01
                    :aspect habitual)))
        :mod (s8zh / 最后)
        :cause (s8r / have-mod-91
            :ARG1 (s8sh / 数目
                :possessor (s8yin / 银两
                    :ARG1-of (s8bf / 拨发-01
                        :purpose (s8jian / 建-01
                            :ARG1 (s8pp / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :ARG2 (s8yx / 有限)
            :aspect state)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9j / 建立-01
        :ARG1 (s9m / country
            :name (s9mn / name :op1 "中华民国"))
        :aspect performance)
    :op2 (s9s / 实行-01
        :ARG0 (s9b / government-organization
            :name (s9bn / name :op1 "北洋" :op2 "政府"))
        :ARG1 (s9tb / 旌表
            :mod (s9tq / 贞节))
        :mod (s9rg / 仍)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10e / 遭到-01
    :ARG0 (s10x / 习惯
        :mod (s10fs / 风俗)
        :topic (s10tq / 贞节)
        :ARG1-of (s10rq / 要求-02
            :ARG1 (s10nv / 女性)
            :ARG2 (s10k / 恪守-00
                :ARG0 s10nv
                :aspect state)
            :aspect performance))
    :ARG1 (s10c / 冲击-01
        :ARG1 s10x
        :aspect performance)
    :cause (s10y / 引发-01
        :ARG0 (s10xw / 运动
            :mod (s10xn / 新文化))
        :ARG1 (s10and / and
            :op1 (s10j / 解放-01
                :ARG1 (s10nw / 女性)
                :aspect performance)
            :op2 (s10pl / 倡议-01
                :ARG1 (s10pe / 平等
                    :mod (s10nn / 男女))
                :aspect performance))
        :aspect performance)
    :temporal (s10bj / 不久)
    :mod (s10ji / 即)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11zc / 执政-01
        :ARG0 (s11g / government-organization
            :name (s11gn / name :op1 "国民政府"))
        :aspect performance)
    :op2 (s11f / 废除-01
        :ARG0 s11g
        :ARG1 (s11jb / 旌表
            :mod (s11tq / 贞节))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / 考查-00
    :ARG0 (s12w / government-organization
        :name (s12nm / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
    :ARG1 (s12f / 发现-01
        :ARG0 s12w
        :ARG1 (s12p / 牌坊
            :mod (s12z / 最后)
            :quant (s12y / 一)
            :unit (s12u / 座)
            :mod (s12g / 贞孝)
            :mod (s12j / 节烈)
            :ARG1-of (s12bz / 存在-01
                :ARG0 (s12ch / country
                    :name (s12chn / name :op1 "中国"))
                :aspect state)
            :ARG1-of (s12kz / 考证-01
                :ARG1 (s12sj / 时间)
                :mod (s12k / 可)
                :aspect state))
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13i / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / 村
            :mod (s13lu / 柳树)
            :place (s13z / 镇
                :mod (s13tu / 台源)
                :place (s13x / 县
                    :mod (s13gai / 该))))
        :aspect state)
    :op2 (s13j / identity-91
        :ARG1 s13p
        :ARG2 (s13k / 建-01
            :ARG0 (s13cm / 村民
                :mod (s13dd / 当地))
            :ARG1 s13p
            :temporal (s13d / date-entity
                :year 1921)
            :affectee (s13n / individual-person
                :mod (s13w / 寡妇)
                :name (s13nn / name :op1 "廖黄氏"))
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14f / 放-01
        :ARG1 (s14sh / 石匾)
        :ARG2 (s14bj / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / string-entity
            :value "节励松筠"
            :quant 4
            :unit (s14t / 字)
            :ARG1-of (s14w / 题写-01
                :ARG0 (s14p / individual-person
                    :name (s14pn / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-92
                        :ARG2 (s14o / government-organization
                            :name (s14on / name :op1 "中华民国"))
                        :ARG3 (s14r / 总统
                            :mod (s14dd / 大)
                            :ord (s14d / 第二))))
                :aspect performance))
        :ARG2 s14sh
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and-contrast
    :op1 (s15t / 同-01
        :polarity -
        :ARG0 (s15f / 形式
            :mod (s15jz / 建筑))
        :mod (s15lv / 略有)
        :cause (s15d / 因应-00
            :ARG1 (s15dq / 地区
                :quant (s15g / 各))
            :aspect performance)
        :aspect state)
    :op2 (s15i / identity-91
        :ARG1 s15f
        :ARG2 (s15pl / 形式
            :mod (s15pq / 牌楼))
        :mod (s15yb / 一般)
        :aspect habitual)
    :op3 (s15j / identity-91
        :ARG1 (s15sh / 少数)
        :ARG2 (s15mb / 形式
            :mod (s15mz / 墓碑))
        :aspect state))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16zi / 字
            :quant 4
            :mod (s16da / 大)
            :place (s16shm / 上面)
            :ARG1-of (s16yong / 用-01
                :mod (s16cy / 常)
                :aspect habitual))
        :ARG2 (s16ss / string-entity
            :value "钦旌节孝"
            :mod (s16deng / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :ARG0 (s16xia / 下
                :place (s16q / 其
                    :refer-person 3rd
                    :refer-number singular))
            :ARG1 (s16zl / 事迹
                :mod (s16zs / 资料
                    :mod (s16xg / 相
                        :mod (s16jf / 节妇))))
            :mod (s16kn / 可能)
            :aspect performance)
        :op2 (s16fu / 附-01
            :ARG1 (s16dl / and
                :op1 (s16dl1 / 对联
                    :mod (s16xgg / 相关))
                :op2 (s16sj / 诗句))
            :place (s16cl / 侧
                :quant 2)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17c / have-condition-91
    :ARG1 (s17j / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17g0 / 贞孝节烈))
        :mod (s17cn / 才能)
        :aspect performance)
    :ARG2 (s17g / 得到-01
        :ARG0 s17p
        :ARG1 (s17z / 准许-01
            :ARG0 (s17o / 官方)
            :ARG1 s17p
            :ARG2 s17j)
        :mod (s17bx / 必须)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18r / consecutive
    :op1 (s18ctrl / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18di / 地方))
        :ARG1 (s18p / 程序
            :ARG1-of (s18j / 建造-01
                :aspect habitual))
        :aspect habitual)
    :op2 (s18cz / 查访-01
        :ARG0 s18g
        :aspect performance)
    :op3 (s18bg / 报告-01
        :ARG0 s18g
        :ARG2 (s18du / 督抚
            :mod (s18zh / 直省))
        :aspect performance)
    :op4 (s18sh / 上报-01
        :ARG0 s18g
        :ARG2 (s18li / government-organization
            :name (s18lin / name :op1 "礼部"))
        :aspect performance)
    :op5 (s18qing / 奏请-00
        :ARG0 s18g
        :ARG1 (s18zh2 / 旌表-00)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19c / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19z / 旌表-00
            :mod (s19zj / 贞节)
            :ARG1 (s19r / and
                :op1 (s19ren / 人
                    :ARG1-of (s19bj / 褒扬-00
                        :aspect performance))
                :op2 (s19jia / 家属)))
        :ARG2 (s19j / and
            :op1 (s19jj / 建-01
                :ARG0 (s19ct / 同乡)
                :ARG1 (s19f / 坊)
                :affectee (s19qi / 其
                    :refer-person 3rd
                    :refer-number singular)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19ct
                :ARG1 (s19bei / 碑)
                :aspect performance))
        :era (s19sq / 时期
            :mod (s19b / government-organization
                :name (s19bn / name :op1 "北洋" :op2 "政府")))
        :aspect performance)
    :op2 (s19sz / 撰写-01
        :ARG0 (s19dg / 官员
            :mod (s19di / 地方))
        :ARG1 (s19by / 碑文)
        :mod (s19yi / 亦)
        :manner (s19qin / 亲)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20e / have-example-91
    :ARG1 (s20i / implicit-predicate)
    :ARG2 (s20w / 撰写-01
        :ARG0 (s20h / individual-person
            :name (s20hn / name :op1 "黄绶")
            :ARG1-of (s20hr / have-org-role-92
                :ARG2 (s20org / government-organization
                    :name (s20orn / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20z / 检察长)))
        :ARG1 (s20by / 碑文)
        :affectee (s20n / individual-person
            :mod (s20w2 / 寡妇)
            :name (s20nn / name :op1 "牛萧福贞")
            :ARG1-of (s20dead / 惨死-00
                :ARG1 s20n
                :place (s20cd / city
                    :name (s20cdn / name :op1 "成都"))
                :aspect performance))
        :temporal (s20d / 民国
            :year 十三
            :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21exist / 有-03
        :ARG1 (s21d / 地区
            :mod (s21ta / 台金))
        :ARG2 (s21pk / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21z / 至少)
            :mod (s21g / 贞孝)
            :mod (s21j2 / 节烈))
        :aspect state)
    :op2 (s21w / 位于-01
        :ARG0 (s21j / 节孝坊
            :possessor (s21m / 母
                :possessor (s21q / individual-person
                    :name (s21qn / name :op1 "邱良功"))))
        :ARG1 (s21k / county
            :name (s21kn / name :op1 "金门" :op2 "县"))
        :aspect state)
    :op3 (s21l / 列为-01
        :ARG1 s21j
        :ARG2 (s21gd / 古迹
            :mod (s21gdq / 国定))
        :degree (s21geng / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22h / have-example-91
    :ARG1 (s22i / implicit-predicate)
    :ARG2 (s22b / 包括-01
        :ARG0 (s22p / 牌坊
            :mod (s22o / 其他)
            :mod (s22y / 有名)
            :mod (s22g / 贞孝)
            :mod (s22j / 节烈))
        :ARG1 (s22and / and
            :op1 (s22w1 / 位于-01
                :ARG0 (s22lin / 贞孝坊
                    :possessor (s22lf / family
                        :name (s22lfn / name :op1 "林氏")))
                :ARG1 (s22dq / city-district
                    :name (s22dqn / name :op1 "大甲" :op2 "区")
                    :part-of (s22c / city
                        :name (s22cn / name :op1 "台中市")))
                :aspect state)
            :op2 (s22w2 / 位于-01
                :ARG0 (s22hw / 节孝坊
                    :possessor (s22hf / family
                        :name (s22hfn / name :op1 "黄氏")))
                :ARG1 (s22pk / park
                    :name (s22pkn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :place (s22tp / city
                        :name (s22tpn / name :op1 "台北市")))
                :aspect state))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23r / 根据-01
    :ARG1 (s23bd / 报道-01
        :ARG0 (s23p / newspaper
            :name (s23pn / name :op1 "厦门" :op2 "晚报"))
        :ARG1 (s23c / and-contrast
            :op1 (s23h / 有-03
                :ARG1 (s23fx / city
                    :name (s23fxn / name :op1 "厦门市")
                    :place (s23fj / province
                        :name (s23fjn / name :op1 "福建省")))
                :ARG2 (s23p2 / 牌坊
                    :quant 11
                    :unit (s23u / 座)
                    :mod (s23zg / 总共)
                    :mod (s23g / 贞孝)
                    :mod (s23j / 节烈))
                :temporal (s23n / 现在)
                :mod (s23hai / 还)
                :aspect state)
            :op2 (s23hu / 有-03
                :ARG1 (s23hn / province
                    :name (s23hnn / name :op1 "湖南省"))
                :ARG2 (s23p3 / 牌坊
                    :quant 1
                    :unit (s23u2 / 座)
                    :mod (s23z / 至少))
                :aspect state))
        :aspect performance)
    :temporal (s23d / date-entity
        :year 2013)
    :aspect state)

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24p / 社会
        :mod (s24xd / 现代))
    :ARG1 (s24and / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24bz / 牌坊
                :mod (s24gj / 贞节))
            :ARG1 (s24zy / 自由
                :possessor (s24nz / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24bz
            :ARG2 (s24zc / 糟粕
                :place (s24sh / 社会
                    :mod (s24fe / 封建)))
            :aspect state))
    :mod (s24pb / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25c / and-contrast
    :op1 (s25a / 认为-01
        :ARG0 (s25x / 学者
            :mod (s25xm / 现代))
        :ARG1 (s25i / identity-91
            :ARG1 (s25b / 贞节牌坊)
            :ARG2 (s25t / 工具
                :purpose-of (s25k / 炫耀-01
                    :ARG0 (s25r / 人家
                        :mod (s25dh / 大户)
                        :mod (s25fy / 富有))
                    :ARG1 (s25dz / 地位
                        :mod (s25xh / 显赫)
                        :possessor (s25q / 其
                            :refer-person 3rd
                            :refer-number singular))
                    :aspect state))
            :mod (s25qs / 其实)
            :aspect state)
        :mod (s25yi / 亦)
        :aspect state)
    :op2 (s25p / 进行-01
        :polarity -
        :ARG0 s25r
        :ARG1 (s25g / 关怀-01
            :ARG0 s25r
            :ARG1 (s25wo / 妇女
                :ARG0-of (s25sj / 守节-01
                    :aspect habitual))
            :mod (s25zz / 真正)
            :aspect performance)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
               (present-reference :overlap s1i2)
               (present-reference :overlap s2i)
               (document-creation-time :before s2d)
               (document-creation-time :before s3k)
               (present-reference :overlap s3i)
               (present-reference :overlap s4d)
               (present-reference :overlap s4t)
               (document-creation-time :overlap s5c)
               (document-creation-time :before s5t)
               (document-creation-time :before s5d)
               (document-creation-time :before s6i)
               (document-creation-time :before s7a)
               (document-creation-time :before s8e)
               (s8d :after s8e)
               (document-creation-time :before s9j)
               (s9j :after s9s)
               (document-creation-time :before s10e)
               (s10e :before s10y)
               (document-creation-time :before s11zc)
               (s11zc :after s11f)
               (document-creation-time :before s12d)
               (s12d :contained s12c)
               (document-creation-time :before s13d)
               (s13d :contained s13k)
               (present-reference :overlap s13i)
               (document-creation-time :before s14f)
               (present-reference :overlap s15t)
               (present-reference :overlap s15i)
               (present-reference :overlap s16i)
               (present-reference :overlap s17j)
               (present-reference :overlap s18ctrl)
               (document-creation-time :before s19c)
               (document-creation-time :before s20d)
               (s20d :contained s20w)
               (document-creation-time :overlap s21exist)
               (document-creation-time :before s21l)
               (document-creation-time :overlap s22b)
               (document-creation-time :before s23d)
               (s23d :contained s23bd)
               (document-creation-time :overlap s23h)
               (present-reference :overlap s24a)
               (present-reference :overlap s25a)
               (document-creation-time :before s25p))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3yy)
            (author :full-affirmative s3bb)
            (author :full-affirmative s3sj)
            (author :full-affirmative s3sx)
            (author :full-affirmative s3k)
            (author :full-affirmative s4d)
            (author :full-negative s4t)
            (author :full-affirmative s4bb)
            (author :full-affirmative s5c)
            (author :full-affirmative s5t)
            (author :full-affirmative s5j)
            (author :full-affirmative s5d)
            (author :full-affirmative s6i)
            (author :full-affirmative s7i)
            (author :full-affirmative s7a)
            (author :full-affirmative s7j)
            (author :full-affirmative s8e)
            (author :full-negative s8d)
            (author :full-affirmative s8r)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8jian)
            (author :full-affirmative s8zx)
            (author :full-affirmative s9j)
            (author :full-affirmative s9s)
            (author :full-affirmative s10e)
            (author :full-affirmative s10c)
            (author :full-affirmative s10y)
            (author :full-affirmative s10j)
            (author :full-affirmative s10pl)
            (author :full-affirmative s10k)
            (author :full-affirmative s10rq)
            (author :full-affirmative s11zc)
            (author :full-affirmative s11f)
            (author :full-affirmative s12c)
            (author :full-affirmative s12f)
            (author :full-affirmative s12bz)
            (author :full-affirmative s12kz)
            (author :full-affirmative s13i)
            (author :full-affirmative s13k)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14w)
            (author :full-affirmative s15t)
            (author :full-affirmative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15j)
            (author :full-affirmative s16r)
            (author :full-affirmative s16fu)
            (author :full-affirmative s16i)
            (author :full-affirmative s16yong)
            (author :full-affirmative s17j)
            (author :full-affirmative s17g)
            (author :full-affirmative s17z)
            (author :full-affirmative s18ctrl)
            (author :full-affirmative s18cz)
            (author :full-affirmative s18bg)
            (author :full-affirmative s18sh)
            (author :full-affirmative s18qing)
            (author :full-affirmative s19c)
            (author :full-affirmative s19sz)
            (author :full-affirmative s19jj)
            (author :full-affirmative s19l)
            (author :full-affirmative s19z)
            (author :full-affirmative s20w)
            (author :full-affirmative s20dead)
            (author :full-affirmative s21exist)
            (author :full-affirmative s21w)
            (author :full-affirmative s21l)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w1)
            (author :full-affirmative s22w2)
            (author :full-affirmative s23bd)
            (author :full-affirmative s23h)
            (author :full-affirmative s23hu)
            (author :full-affirmative s24a)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25a)
            (author :full-affirmative s25k)
            (author :full-negative s25p)
            (author :full-affirmative s25g))
    :coref ((s1p :same-entity s2p)
            (s1p :same-entity s3p)
            (s1p :same-entity s4p)
            (s1p :same-entity s5p)
            (s1p :same-entity s6p)
            (s1p :same-entity s7p)
            (s1p :same-entity s8pp)
            (s1p :same-entity s17p)
            (s12p :subset-of s1p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14bj)
            (s21pk :subset-of s1p)
            (s22p :subset-of s1p)
            (s23p2 :subset-of s1p)
            (s7d :same-entity s8q)
            (s9m :same-entity s14o)
            (s9b :same-entity s19bn)
            (s1c :same-entity s2ch)
            (s1c :same-entity s3c)
            (s1c :same-entity s6c)
            (s1c :same-entity s8c)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1q / 贞孝)
            :mod (s1j / 节烈))
        :ARG2 (s1k / 种
            :quant (s1y / 一)
            :part-of (s1b / 牌坊))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :era (s1g / 古代
                :place (s1co / country
                    :name (s1cn / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2q / 贞孝)
        :mod (s2j / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2t / 旌表
                    :mod (s2tt / 贞节))
                :place (s2s / 社会
                    :mod (s2m / 封建)
                    :place (s2co / country
                        :name (s2cn / name :op1 "中国"))))
            :aspect performance))
    :cause s2d
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3q / 贞孝)
            :mod (s3j / 节烈))
        :ARG2 (s3r / 奖励
            :ARG1-of (s3u / 用于-01
                :ARG2 (s3bb / 表扬-01
                    :ARG1 (s3g / 行为
                        :mod (s3nv / 女性)
                        :mod (s3sj / 守节)
                        :mod (s3sx / 守孝))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3soc / 社会
            :place (s3cc / country
                :name (s3cn / name :op1 "中国")))
        :ARG1 (s3and / and
            :op1 (s3zc / 贞操
                :possessor (s3w / 妇女))
            :op2 (s3xy / 孝义))
        :degree (s3d / 非常)
        :era (s3e / 时代
            :mod (s3f / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4v / 区分-01
        :ARG1 (s4p / 牌坊
            :mod (s4q / 贞孝)
            :mod (s4j / 节烈))
        :ARG2 (s4inc / include-91
            :ARG1 (s4a / and
                :op1 (s4o1 / 贞节)
                :op2 (s4o2 / 贞寿)
                :op3 (s4o3 / 贞烈)
                :op4 (s4o4 / 节孝)
                :op5 (s4o5 / 节烈))
            :ARG2 (s4t / 牌坊))
        :mod (s4y / 亦)
        :aspect performance)
    :ARG2 (s4s / 同-01
        :polarity -
        :ARG0 (s4e / 事迹
            :mod (s4g / 生平)
            :possessor (s4r / 人士
                :quant (s4qq / 每个)
                :ARG1-of (s4bp / 表扬-01
                    :aspect performance)))
        :mod (s4jun / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and-contrast
    :op1 (s5b / but-91
        :ARG1 (s5ex / 存在-01
            :ARG1 (s5z / 制度
                :mod (s5t / 旌表
                    :mod (s5tt / 贞节)))
            :mod (s5yj / 已经)
            :mod (s5zao / 早)
            :era (s5qd / 秦代)
            :aspect state)
        :ARG2 (s5tr / 追溯-02
            :ARG0 (s5n / 记载
                :mod (s5zz / 最早)
                :topic (s5p / 牌坊
                    :mod (s5q / 贞孝)
                    :mod (s5j / 节烈)))
            :era (s5m / 明代)
            :aspect performance))
    :op2 (s5de / 得到-01
        :ARG0 s5p
        :ARG1 (s5g / 保证
            :mod (s5f / 法制))
        :mod (s5aa / 亦)
        :era (s5nn / 年间
            :mod (s5mm / 明代))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6q / 贞孝节烈))
    :era (s6e / 代
        :quant 2
        :mod (s6m / 明清))
    :place (s6l / 各地
        :place (s6co / country
            :name (s6cn / name :op1 "中国")))
    :manner (s6ma / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府))
        :ARG1 (s7yl / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7q / 贞孝)
                :mod (s7j / 节烈))
            :aspect performance)
        :era (s7qq / 清代)
        :aspect performance)
    :ARG2 (s7k / 种
        :quant (s7y1 / 一)
        :part-of (s7f / 方法
            :quant 3
            :unit (s7u / 种)
            :purpose (s7bq / 表扬-01
                :ARG0 (s7cc / 朝廷)
                :ARG1 (s7t / 旌表
                    :mod (s7tt / 贞节))
                :aspect habitual)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8set / 设立-01
        :ARG0 (s8d / 当局
            :era (s8q / 清代))
        :ARG1 (s8jk / 节孝祠)
        :place (s8ge / 各地
            :place (s8co / country
                :name (s8cn / name :op1 "中国")))
        :mod (s8zu / 最后)
        :aspect performance)
    :ARG2 (s8c / 达到-01
        :polarity -
        :ARG0 s8d
        :ARG1 (s8ef / 效果
            :ARG1-of (s8zx / 彰显-01
                :ARG1 (s8and / and
                    :op1 (s8sj2 / 守节)
                    :op2 (s8sx2 / 守孝))
                :aspect performance))
        :cause (s8hm / have-mod-91
            :ARG1 (s8nm / 数目
                :mod (s8yl / 银两
                    :purpose (s8jj / 建-01
                        :ARG1 (s8p / 牌坊)
                        :aspect performance)))
            :ARG2 (s8yx / 有限)
            :aspect state)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9j / 建立-01
        :ARG1 (s9c / country
            :name (s9cn / name :op1 "中华民国"))
        :aspect performance)
    :op2 (s9x / 实行-01
        :ARG0 (s9g / 政府
            :mod (s9bp / 北洋))
        :ARG1 (s9tj / 旌表
            :mod (s9tt / 贞节))
        :mod (s9rr / 仍)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10y / 要求-01
        :ARG1 (s10ke / 恪守-00
            :ARG0 (s10nv / 女性)
            :ARG1 (s10xi / 习惯
                :mod (s10fs / 风俗)
                :mod (s10jd / 贞节)))
        :mod (s10bu / 不久)
        :aspect performance)
    :ARG2 (s10zt / 遭到-01
        :ARG0 s10xi
        :ARG1 (s10ch / 冲击-01
            :ARG1 s10xi
            :aspect performance)
        :cause (s10yin / 引发-01
            :ARG0 (s10yd / 运动
                :mod (s10nc / 新文化))
            :ARG1 (s10and / and
                :op1 (s10jf / 解放
                    :mod (s10nv2 / 女性))
                :op2 (s10pj / 倡议
                    :mod (s10pe / 平等
                        :mod (s10nan / 男女))))
            :aspect performance)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11z / 执政-01
        :ARG0 (s11g / government-organization
            :name (s11n / name :op1 "国民政府"))
        :aspect performance)
    :op2 (s11f / 废除-01
        :ARG0 s11g
        :ARG1 (s11zr / 旌表
            :mod (s11tt / 贞节))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12k / 考查-00
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
    :ARG1 (s12f / 发现-01
        :ARG0 s12g
        :ARG1 (s12p / 牌坊
            :quant (s12y / 一)
            :unit (s12u / 座)
            :mod (s12z / 最后)
            :mod (s12q / 贞孝)
            :mod (s12j / 节烈)
            :ARG1-of (s12cz / 存在-01
                :ARG0 (s12co / country
                    :name (s12cn / name :op1 "中国"))
                :mod (s12x / 现)
                :aspect state)
            :ARG1-of (s12kz / 考证-01
                :ARG1 (s12sh / 时间)
                :mod (s12ke / 可)
                :aspect state))
        :aspect performance)
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13wy / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / 村
            :mod (s13zh / 柳树)
            :part-of (s13t / 镇
                :mod (s13tai / 台源)
                :part-of (s13x / 县
                    :quant (s13g / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13vm / 村民
            :mod (s13dq / 当地))
        :ARG1 s13p
        :affectee (s13w / person
            :mod (s13x2 / 寡妇
                :mod (s13sj / 守节))
            :name (s13nn / name :op1 "廖黄氏"))
        :temporal (s13d / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14fang / 放-01
        :ARG1 (s14sb / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14ke / 刻-01
        :ARG1 (s14zi / 字
            :quant 4
            :mod (s14str / string-entity :value "节励松筠")
            :ARG1-of (s14ti / 题写-01
                :ARG0 (s14xu / individual-person
                    :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14ho / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14cn / name :op1 "中华民国"))
                        :ARG3 (s14zt / 总统
                            :mod (s14dd / 大)
                            :ord (s14o / ordinal-entity :value 2))))
                :aspect performance))
        :ARG2 s14sb
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15tong / 同-01
        :polarity -
        :ARG0 (s15fx / 形式
            :mod (s15jz / 建筑))
        :mod (s15lu / 略有)
        :cause (s15yy / 因应-00
            :ARG0 s15fx
            :ARG1 (s15dq / 地区
                :mod (s15ge / 各))
            :aspect performance)
        :aspect state)
    :ARG2 (s15and / and-contrast
        :op1 (s15id1 / identity-91
            :ARG1 s15fx
            :ARG2 (s15pl / 形式
                :mod (s15pq / 牌楼))
            :mod (s15yb / 一般)
            :aspect state)
        :op2 (s15id2 / identity-91
            :ARG1 (s15sh / 少数)
            :ARG2 (s15mb / 形式
                :mod (s15mq / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16id / identity-91
        :ARG1 (s16zi / 字
            :quant 4
            :mod (s16da / 大)
            :place (s16sh / 上面)
            :ARG1-of (s16cy / 用-01
                :mod (s16ch / 常)
                :aspect habitual))
        :ARG2 (s16and / and
            :op1 (s16j / 钦)
            :op2 (s16z / 旌)
            :op3 (s16n / 节)
            :op4 (s16x / 孝))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16jz / 记载-01
            :ARG1 (s16ss / 事迹
                :mod (s16jr / 节妇)
                :mod (s16zl / 资料))
            :place (s16xa / 其下)
            :aspect performance)
        :op2 (s16fu / 附-01
            :ARG1 (s16dl / 诗句
                :mod (s16dd / 对联)
                :mod (s16xg / 相关))
            :place (s16ls / 两侧)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17g / 得到-01
    :ARG0 (s17p / 牌坊
        :mod (s17q / 贞孝节烈))
    :ARG1 (s17z / 准许-01
        :ARG0 (s17o / 官方)
        :ARG2 (s17b / 兴建-01
            :ARG1 s17p
            :mod (s17c / 才能)
            :aspect habitual)
        :aspect habitual)
    :mod (s17m / 必须)
    :aspect habitual)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18z / 掌控-01
        :ARG0 (s18d / 官
            :mod (s18di / 地方))
        :ARG1 (s18cx / 程序
            :mod (s18j / 建造))
        :aspect habitual)
    :op2 (s18c / consecutive
        :op1 (s18b / 报告-01
            :ARG0 s18d
            :ARG2 (s18du / 督抚
                :mod (s18zx / 直省))
            :temporal (s18cha / 查访-00
                :ARG0 s18d
                :aspect performance)
            :aspect performance)
        :op2 (s18s / 奏请-00
            :ARG0 s18d
            :ARG1 (s18tj / 旌表)
            :ARG2 (s18li / government-organization
                :name (s18ln / name :op1 "礼部"))
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府
            :mod (s19bp / 北洋))
        :ARG1 (s19z / and
            :op1 (s19r / 人
                :ARG1-of (s19bb / 褒扬-00
                    :mod (s19tj / 旌表
                        :mod (s19tt / 贞节))
                    :aspect performance))
            :op2 (s19jz / 家属)
            :op3 (s19tc / 同乡))
        :ARG2 (s19jj / 建-01
            :ARG0 s19tc
            :ARG1 (s19fa / 坊)
            :ARG2 (s19lb / 立-00
                :ARG1 (s19bei / 碑))
            :affectee s19r
            :aspect performance)
        :era (s19sq / 时期
            :mod s19bp)
        :aspect performance)
    :op2 (s19sx / 撰写-01
        :ARG0 (s19dy / 官员
            :mod (s19dq / 地方))
        :ARG1 (s19bw / 碑文)
        :manner (s19qq / 亲)
        :mod (s19yy / 亦)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20e / have-example-91
    :ARG1 (s20i / implicit-predicate)
    :ARG2 (s20w / 撰写-01
        :ARG0 (s20p / individual-person
            :name (s20pn / name :op1 "黄绶")
            :ARG1-of (s20h / have-org-role-92
                :ARG2 (s20og / government-organization
                    :name (s20on / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20r / 检察长)))
        :ARG1 (s20by / 碑文)
        :affectee (s20q / person
            :mod (s20sw / 寡妇)
            :name (s20qn / name :op1 "牛萧福贞")
            :ARG0-of (s20x / 惨死-01
                :place (s20cd / city
                    :name (s20cdn / name :op1 "成都"))
                :aspect performance))
        :temporal (s20d / 民国
            :year 十三
            :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21y / 有-03
        :ARG1 (s21dq / 地区
            :mod (s21tai / 台金))
        :ARG2 (s21t / 牌坊
            :quant 10
            :unit (s21uz / 座)
            :mod (s21zs / 至少)
            :mod (s21ze / 贞孝)
            :mod (s21jx / 节烈))
        :aspect state)
    :op2 (s21lw / 列为-01
        :ARG1 (s21j / 坊
            :mod (s21zh / 节孝)
            :possessor (s21mo / 母
                :possessor (s21qi / individual-person
                    :name (s21qn / name :op1 "邱良功")))
            :part-of s21t
            :ARG0-of (s21wy / 位于-01
                :ARG1 (s21cty / county
                    :name (s21cn / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21gd / 古迹
            :mod (s21gu / 国定))
        :degree (s21geng / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22e / have-example-91
    :ARG1 (s22i / implicit-predicate)
    :ARG2 (s22inc / 包括-01
        :ARG0 (s22p / 牌坊
            :mod (s22ot / 其他)
            :mod (s22yn / 有名)
            :mod (s22q / 贞孝)
            :mod (s22j / 节烈))
        :ARG1 (s22and / and
            :op1 (s22f / 坊
                :mod (s22z / 贞孝)
                :possessor (s22lin / person
                    :name (s22ln / name :op1 "林氏"))
                :ARG0-of (s22wa / 位于-01
                    :ARG1 (s22d / city-district
                        :name (s22dn / name :op1 "大甲区")
                        :part-of (s22c / city
                            :name (s22cn / name :op1 "台中市")))
                    :aspect state))
            :op2 (s22h / 坊
                :mod (s22hz / 节孝)
                :possessor (s22hu / person
                    :name (s22hun / name :op1 "黄氏"))
                :ARG0-of (s22wb / 位于-01
                    :ARG1 (s22pk / park
                        :name (s22pn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22tp / city
                            :name (s22tpn / name :op1 "台北市")))
                    :aspect state)))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and-contrast
    :op1 (s23y1 / 有-03
        :ARG1 (s23c / city
            :name (s23cn / name :op1 "厦门市")
            :part-of (s23pv / province
                :name (s23pn / name :op1 "福建省")))
        :ARG2 (s23t / 牌坊
            :quant 11
            :unit (s23uz / 座)
            :mod (s23zz / 总共)
            :mod (s23ss / 贞孝)
            :mod (s23jj / 节烈))
        :mod (s23xz / 现在)
        :mod (s23hu / 还)
        :source (s23b / 报道-01
            :ARG0 (s23n / newspaper
                :name (s23nn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity :year 2013)
            :aspect performance)
        :aspect state)
    :op2 (s23y2 / 有-03
        :ARG1 (s23hn / province
            :name (s23hnn / name :op1 "湖南省"))
        :ARG2 (s23ow / 牌坊
            :quant 1
            :unit (s23ou / 座)
            :mod (s23zs / 至少))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24soc / 社会
        :era (s24mo / 现代))
    :ARG1 (s24and / and
        :op1 (s24sk / 束缚-01
            :ARG0 (s24ch / 牌坊
                :mod (s24bb / 贞节))
            :ARG1 (s24zy / 自由
                :possessor (s24wm / 女子))
            :aspect state)
        :op2 (s24id / identity-91
            :ARG1 s24ch
            :ARG2 (s24zp / 糟粕
                :place (s24fs / 社会
                    :mod (s24fe / 封建)))
            :aspect state))
    :mod (s24pu / 普遍)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25h / 有-03
    :ARG2 (s25x / 学者
        :era (s25xd / 现代)
        :ARG0-of (s25r / 认为-01
            :mod (s25yi / 亦)
            :ARG1 (s25and / and
                :op1 (s25id / identity-91
                    :ARG1 (s25b / 牌坊
                        :mod (s25bb / 贞节))
                    :ARG2 (s25gg / 工具
                        :purpose (s25pp / 炫耀-01
                            :ARG0 (s25da / 人家
                                :mod (s25fu / 富有)
                                :mod (s25dk / 大户))
                            :ARG1 (s25dr / 地位
                                :mod (s25xr / 显赫)
                                :possessor (s25qi / 其
                                    :refer-person 3rd
                                    :refer-number singular))
                            :aspect performance))
                    :mod (s25qs / 其实)
                    :aspect state)
                :op2 (s25jj / 进行-01
                    :polarity -
                    :ARG0 s25da
                    :ARG1 (s25gx / 关怀-01
                        :ARG0 s25da
                        :ARG1 (s25zh / 妇女
                            :mod (s25sj / 守节))
                        :aspect performance)
                    :mod (s25zz / 真正)
                    :aspect performance))
            :aspect performance))
    :aspect state)

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
               (present-reference :overlap s2i)
               (document-creation-time :before s2d)
               (present-reference :overlap s3i)
               (document-creation-time :before s3k)
               (present-reference :overlap s3bb)
               (present-reference :overlap s4s)
               (present-reference :overlap s4v)
               (document-creation-time :before s5ex)
               (document-creation-time :before s5tr)
               (document-creation-time :before s5de)
               (document-creation-time :before s6x)
               (document-creation-time :before s7b)
               (present-reference :overlap s7bq)
               (document-creation-time :before s8set)
               (document-creation-time :before s9j)
               (s9j :after s9x)
               (document-creation-time :before s10y)
               (s10y :after s10zt)
               (document-creation-time :before s11z)
               (s11z :after s11f)
               (document-creation-time :before s12d)
               (s12d :contained s12k)
               (document-creation-time :overlap s12cz)
               (document-creation-time :overlap s13wy)
               (document-creation-time :before s13d)
               (s13d :contained s13j)
               (present-reference :overlap s14fang)
               (present-reference :overlap s14ke)
               (document-creation-time :before s14ti)
               (present-reference :overlap s15tong)
               (present-reference :overlap s16jz)
               (present-reference :overlap s17g)
               (present-reference :overlap s18z)
               (document-creation-time :before s19y)
               (present-reference :overlap s19sx)
               (document-creation-time :before s20d)
               (s20d :contained s20w)
               (document-creation-time :before s20x)
               (document-creation-time :overlap s21y)
               (document-creation-time :before s21lw)
               (present-reference :overlap s22inc)
               (document-creation-time :before s23d)
               (s23d :contained s23b)
               (document-creation-time :overlap s23y1)
               (document-creation-time :overlap s23y2)
               (present-reference :overlap s24a)
               (document-creation-time :overlap s25h))
    :modal ((root :modal author)
            (author :full-affirmative s2d)
            (author :full-affirmative s3k)
            (author :full-affirmative s3u)
            (author :full-affirmative s3bb)
            (author :full-negative s4s)
            (author :full-affirmative s4v)
            (author :full-affirmative s4bp)
            (author :full-affirmative s5ex)
            (author :full-affirmative s5tr)
            (author :full-affirmative s5de)
            (author :full-affirmative s6x)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7bq)
            (author :full-affirmative s8set)
            (author :full-negative s8c)
            (author :full-affirmative s8jj)
            (author :full-affirmative s8zx)
            (author :full-affirmative s9j)
            (author :full-affirmative s9x)
            (author :full-affirmative s10y)
            (author :full-affirmative s10zt)
            (author :full-affirmative s10ch)
            (author :full-affirmative s10yin)
            (author :full-affirmative s11z)
            (author :full-affirmative s11f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12cz)
            (author :full-affirmative s12kz)
            (author :full-affirmative s13wy)
            (author :full-affirmative s13j)
            (author :full-affirmative s14fang)
            (author :full-affirmative s14ke)
            (author :full-affirmative s14ti)
            (author :full-negative s15tong)
            (author :full-affirmative s15yy)
            (author :full-affirmative s16cy)
            (author :full-affirmative s16fu)
            (author :partial-affirmative s16jz)
            (author :partial-affirmative s17g)
            (author :full-affirmative s17z)
            (author :partial-affirmative s17b)
            (author :full-affirmative s18z)
            (author :full-affirmative s18cha)
            (author :full-affirmative s18b)
            (author :full-affirmative s18s)
            (author :full-affirmative s19y)
            (author :full-affirmative s19sx)
            (author :full-affirmative s20w)
            (author :full-affirmative s20x)
            (author :full-affirmative s21y)
            (author :full-affirmative s21lw)
            (author :full-affirmative s21wy)
            (author :full-affirmative s22inc)
            (author :full-affirmative s22wa)
            (author :full-affirmative s22wb)
            (author :full-affirmative s23b)
            (author :full-affirmative s23y1)
            (author :full-affirmative s23y2)
            (author :full-affirmative s24a)
            (author :full-affirmative s24sk)
            (author :full-affirmative s25h)
            (author :full-affirmative s25r)
            (author :full-affirmative s25pp)
            (author :full-negative s25jj))
    :coref ((s1p :same-entity s2p)
            (s1p :same-entity s3p)
            (s1p :same-entity s4p)
            (s1p :same-entity s5p)
            (s1p :same-entity s6p)
            (s1p :same-entity s7p)
            (s1p :same-entity s8p)
            (s1p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s1p :same-entity s17p)
            (s1p :same-entity s21t)
            (s1p :same-entity s22p)
            (s1p :same-entity s23t)
            (s24ch :subset-of s1p)
            (s24ch :same-entity s25b)
            (s1co :same-entity s2co)
            (s1co :same-entity s3cc)
            (s1co :same-entity s6co)
            (s1co :same-entity s8co)
            (s1co :same-entity s12co)
            (s9c :same-entity s14c)
            (s9g :same-entity s19g)
            (s7d :same-entity s8d)
            (s3w :same-entity s10nv)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊; 牌坊 :quant 一; 牌坊 :unit 种
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :part thing; identity-91 :ARG2 thing; thing; thing :quant 一; thing :unit 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 表扬-01 :ARG1 行为; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性 ... (1 more)
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 表扬-01 :ARG1 女性; 表扬-01 :reason 行为; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect habitual ... (10 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: 区分-01 :ARG0 牌坊; 牌坊 :mod and; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个; 个; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: 区分-01 :ARG2 include-91; include-91; include-91 :ARG1 and; include-91 :ARG2 牌坊; 区分-01 :aspect habitual; have-cause-91 :ARG2 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :quant 每个; 每个; 同-01 :mod 均; 同-01 :aspect state
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (8 more)
  you have, the gold does not: and-contrast; and-contrast :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 旌表 :mod 贞节; 存在-01 :era 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝 ... (13 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 各地 :part country
  you have, the gold does not: 各地 :place country; 兴建-01 :era 二代; 二代; 二代 :mod 明清
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (9 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :era 清代; 拨发-01 :aspect performance; identity-91 :ARG2 thing; thing; thing :quant 一; 一; thing :unit 种 ... (7 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; 有限-01 :aspect state ... (9 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :place country; have-cause-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 彰显-01 :ARG1 效果; 彰显-01 :ARG1 守节-01; 守节-01; 守节-01 :aspect habitual; 达到-01 :mod 最后; 达到-01 :cause have-mod-91; have-mod-91; have-mod-91 :ARG1 数目; 数目 :possessor 银两 ... (4 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 后; 实行-01 :aspect activity
  you have, the gold does not: consecutive; consecutive :op1 建立-01; 建立-01 :ARG1 country; consecutive :op2 实行-01; 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 习惯 :mod 要求-02; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 遭到-01 :cause and; 引发-01 :ARG1 解放-01; 倡议-01 :ARG1 and; and; and :op1 平等-01; 平等-01; 平等-01 :ARG1 男女 ... (2 more)
  you have, the gold does not: 习惯 :topic 贞节; 要求-02 :ARG1 习惯; 要求-02 :ARG2 恪守-00; 恪守-00; 恪守-00 :ARG0 女性; 恪守-00 :aspect state; 遭到-01 :cause 引发-01; 引发-01 :ARG1 and; 倡议-01 :ARG1 平等; 平等; 平等 :mod 男女; 遭到-01 :temporal 不久; 遭到-01 :mod 即; 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后; 后
  you have, the gold does not: consecutive; consecutive :op1 执政-01; 执政-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; consecutive :op2 废除-01; 废除-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国; 现存-01 :aspect state; and :op2 考证-01; 考证-01 :aspect process ... (1 more)
  you have, the gold does not: 考查-00 :ARG1 发现-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 存在-01 :ARG1 牌坊; 存在-01; 存在-01 :ARG0 country; country; country :name name; name; name :op1 "中国"; 存在-01 :aspect state; 考证-01 :ARG1 牌坊 ... (6 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 村 :name 柳树; 镇 :part 村; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; name; 寡妇 :mod 守节; 守节 ... (1 more)
  you have, the gold does not: and :op1 位于-01; 村 :mod 柳树; 村 :place 镇; 镇 :mod 台源; 镇 :place 县; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01; 建-01 :ARG1 牌坊; 建-01 :temporal date-entity; date-entity ... (2 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (12 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 刻-01 :ARG1 string-entity; string-entity; string-entity :value "节励松筠"; string-entity :quant 4; string-entity :unit 字; 字; 题写-01 :ARG1 string-entity ... (10 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 因应-01 :aspect state; contrast-01 :ARG2 and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91; 形式 :mod 少数; identity-91 :aspect state; contrast-01 :aspect state
  you have, the gold does not: and-contrast :op1 同-01; 同-01 :cause 因应-00; 因应-00; 因应-00 :ARG1 地区; 因应-00 :aspect performance; and-contrast :op2 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; identity-91 :aspect habitual; and-contrast :op3 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (20 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; 用-01 :ARG1 字; 用-01; 用-01 :mod 常; 常; 用-01 :aspect habitual; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or ... (23 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 准许-01 :aspect performance
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 后; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00 :ARG1 旌表 ... (3 more)
  you have, the gold does not: consecutive :op1 掌控-01; 建造-01 :ARG1 程序; 建造-01; 建造-01 :aspect habitual; 掌控-01 :aspect habitual; consecutive :op2 查访-01; consecutive :op3 报告-01; consecutive :op4 上报-01; 上报-01 :ARG0 官; consecutive :op5 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG1 旌表-00; 旌表-00
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人 ... (21 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :mod 贞节; 旌表-00 :ARG1 and; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :aspect performance; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊 ... (21 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国; 十三; 十一
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 惨死-00 :ARG1 individual-person; 惨死-00; 惨死-00 :ARG1 individual-person; 惨死-00 :place city; 惨死-00 :aspect performance; 撰写-01 :temporal 民国
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; exist-91 :aspect state; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG1 地区; 有-03 :ARG2 牌坊; 有-03 :aspect state; and :op2 位于-01; 位于-01 :ARG0 节孝坊; 节孝坊; 节孝坊 :possessor 母; 母; 母 :possessor individual-person; individual-person; individual-person :name name; name :op2 "县" ... (4 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: and :op1 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; name :op1 "大甲区"; city :part district; and :op2 节孝坊; 节孝坊 :mod individual-person; individual-person; individual-person :name name; 节孝坊 :place park ... (4 more)
  you have, the gold does not: and :op1 位于-01; 位于-01; 位于-01 :ARG0 贞孝坊; 贞孝坊 :possessor family; family; family :name name; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "大甲"; name :op2 "区"; city :part city-district; 位于-01 :aspect state; and :op2 位于-01 ... (12 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; and-contrast :source 报道; 报道; 报道 :source newspaper; name; and-contrast :year 2013
  you have, the gold does not: 根据-01; 根据-01 :ARG1 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and-contrast; 有-03 :ARG1 city; city :place province; 报道-01 :aspect performance; 根据-01 :temporal date-entity; date-entity; date-entity :year 2013; 根据-01 :aspect state
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :place 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 关怀-01 :aspect process; 关怀-01 :polarity -; and-contrast :topic 贞节牌坊
  you have, the gold does not: and-contrast :op1 认为-01; 认为-01 :ARG1 identity-91; 炫耀-01 :purpose 工具; 地位 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 炫耀-01 :aspect state; identity-91 :aspect state; and-contrast :op2 进行-01; 进行-01 :polarity -; 进行-01 :ARG0 人家; 关怀-01 :ARG0 人家; 守节-01 :ARG0 妇女 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)) ... (103 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap identity-91(s2)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (present-reference :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (country(s1) :same-entity country(s3)); (present-reference :overlap 区分-01(s4)); (present-reference :overlap 同-01(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (document-creation-time :before 追溯-02(s5)); (author :full-affirmative 记载-01(s5)); (country(s1) :same-entity country(s6)); (author :full-affirmative 兴建-01(s7)); (document-creation-time :before 设立-01(s8)); (达到-01(s8) :after 设立-01(s8)); (author :full-negative 达到-01(s8)); (author :full-affirmative have-mod-91(s8)); (author :full-affirmative 拨发-01(s8)); (author :full-affirmative 建-01(s8)); (牌坊(s1) :same-entity 牌坊(s8)) ... (53 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 牌坊 :unit 种
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 一; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 衍生-01 :aspect performance; identity-91 :cause 衍生-01; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 女性; 行为 :mod 守节; 行为 :mod 守孝; 表扬-01 :aspect habitual; 用于-01 :aspect state; identity-91 :aspect state ... (2 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: 区分-01 :ARG0 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个; 个; 同-00 :polarity -; 同-00 :mod 均 ... (1 more)
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 区分-01 :ARG2 include-91; include-91; include-91 :ARG1 and; 节烈; include-91 :ARG2 牌坊; have-cause-91 :ARG2 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :quant 每个 ... (3 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 存在-01 :temporal 秦代; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早; 最 :degree 早 ... (6 more)
  you have, the gold does not: and-contrast; and-contrast :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 旌表 :mod 贞节; 存在-01 :era 秦代; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最早; 最早; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈 ... (8 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 各地 :part country
  you have, the gold does not: 兴建-01 :era 代; 代 :quant 2; 代 :mod 明清; 各地 :place country
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :era 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 一; 一; 方法 :part 种 ... (5 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01; 建-01 :aspect process ... (5 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :place country; 设立-01 :mod 最后; have-cause-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 彰显-01 :ARG1 效果; 达到-01 :cause have-mod-91; have-mod-91; have-mod-91 :ARG1 数目; 银两 :purpose 建-01; 建-01 :aspect performance; have-mod-91 :ARG2 有限; 有限 ... (1 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 后; 实行-01 :aspect activity
  you have, the gold does not: consecutive; consecutive :op1 建立-01; 建立-01 :ARG1 country; consecutive :op2 实行-01; 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance ... (10 more)
  you have, the gold does not: but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 恪守-00; 恪守-00; 恪守-00 :ARG0 女性; 恪守-00 :ARG1 习惯; 习惯 :mod 贞节; 要求-01 :mod 不久; 要求-01 :aspect performance; 遭到-01 :cause 引发-01; 引发-01 :ARG1 and; and :op1 解放; 解放; 解放 :mod 女性 ... (5 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后; 后
  you have, the gold does not: consecutive; consecutive :op1 执政-01; 执政-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; consecutive :op2 废除-01; 废除-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国; 现存-01 :aspect state; and :op2 考证-01; 考证-01 :aspect process ... (1 more)
  you have, the gold does not: 考查-00 :ARG1 发现-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 存在-01 :ARG1 牌坊; 存在-01; 存在-01 :ARG0 country; country; country :name name; name; name :op1 "中国"; 存在-01 :mod 现; 现 ... (8 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person; individual-person; individual-person :name name; name ... (2 more)
  you have, the gold does not: and :op1 位于-01; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :quant 该; and :op2 建-01; 建-01 :ARG1 牌坊; 建-01 :affectee person; person; person :mod 寡妇; person :name name; 建-01 :temporal date-entity; date-entity ... (1 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (12 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :mod string-entity; string-entity; string-entity :value "节励松筠"; 题写-01 :ARG1 字 ... (11 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; contrast-01 :ARG2 and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91; 形式 :mod 少数; contrast-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :cause 因应-00; 因应-00; 因应-00 :ARG0 形式; 因应-00 :ARG1 地区; 地区 :mod 各; 因应-00 :aspect performance; but-91 :ARG2 and-contrast; and-contrast :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and-contrast :op2 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (16 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; 用-01 :ARG1 字; 用-01; 用-01 :mod 常; 常; 用-01 :aspect habitual; identity-91 :ARG2 and; and :op1 钦; 钦; and :op2 旌; 旌; and :op3 节 ... (13 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :aspect performance; 准许-01 :aspect performance; 兴建-01 :aspect performance
  you have, the gold does not: 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG2 兴建-01; 兴建-01 :aspect habitual; 准许-01 :aspect habitual; 得到-01 :aspect habitual
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 ... (5 more)
  you have, the gold does not: and; and :op1 掌控-01; 掌控-01 :aspect habitual; and :op2 consecutive; consecutive :op1 报告-01; 报告-01 :temporal 查访-00; 查访-00; 查访-00 :ARG0 官; 查访-00 :aspect performance; consecutive :op2 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG2 government-organization
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡 ... (24 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 北洋; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :mod 旌表; 褒扬-00 :aspect performance; 允许-01 :ARG2 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊; 建-01 :ARG2 立-00; 立-00 ... (15 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person; individual-person :name name; 惨死-01 :ARG0 name; individual-person :mod 寡妇; individual-person :place city; have-example-91 :aspect state ... (3 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee person; person; person :mod 寡妇; person :name name; 惨死-01 :ARG0 person; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal 民国
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; exist-91 :aspect state; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG1 地区; 有-03 :ARG2 牌坊; 牌坊 :part 坊; 有-03 :aspect state; and :op2 列为-01; 列为-01 :ARG1 坊; 坊; 坊 :mod 节孝; 节孝; 坊 :possessor 母; 母; 母 :possessor individual-person ... (6 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊; 节孝坊; 节孝坊 :mod individual-person; individual-person; individual-person :name name ... (4 more)
  you have, the gold does not: and :op1 坊; 坊; 坊 :mod 贞孝; 贞孝; 坊 :possessor person; person; person :name name; 位于-01 :ARG0 坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state ... (15 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :temporal 现在; and-contrast :source 报道; 报道; 报道 :source newspaper; name; and-contrast :year 2013
  you have, the gold does not: 有-03 :ARG1 city; province :part city; 有-03 :mod 现在; 有-03 :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; 报道-01 :aspect performance
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 社会 :mod 现代; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :aspect state
  you have, the gold does not: 社会 :era 现代; and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :place 社会; 社会 :mod 封建; 认为-01 :aspect performance
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 学者 :mod 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 关怀-01 :mod 真正; 关怀-01 :aspect process; 关怀-01 :polarity -; and-contrast :topic 贞节牌坊; 贞节牌坊 ... (1 more)
  you have, the gold does not: 有-03; 有-03 :ARG2 学者; 学者 :era 现代; 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 其; 其; 其 :refer-person 3rd ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (author :full-affirmative identity-91(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative identity-91(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)) ... (115 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (present-reference :overlap identity-91(s2)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (present-reference :overlap identity-91(s3)); (present-reference :overlap 表扬-01(s3)); (author :full-affirmative 用于-01(s3)); (country(s1) :same-entity country(s3)); (present-reference :overlap 同-01(s4)); (present-reference :overlap 区分-01(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (country(s1) :same-entity country(s6)); (present-reference :overlap 表扬-01(s7)); (author :full-affirmative 兴建-01(s7)); (document-creation-time :before 设立-01(s8)); (author :full-negative 达到-01(s8)); (author :full-affirmative 建-01(s8)); (牌坊(s1) :same-entity 牌坊(s8)); (country(s1) :same-entity country(s8)); (当局(s7) :same-entity 当局(s8)); (document-creation-time :before 建立-01(s9)); (document-creation-time :before 要求-01(s10)); (要求-01(s10) :after 遭到-01(s10)); (author :full-affirmative 要求-01(s10)) ... (51 more)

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
    :op1 (s1f / 访问-01
        :ARG0 (s1nw / newspaper
            :name (s1nn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / person
            :quant (s1q / 一)
            :unit (s1u / 位)
            :mod (s1kx / 考生)
            :mod (s1wk / 维基人)
            :ARG0-of (s1cj / 参加-01
                :ARG1 (s1e / 考试
                    :mod (s1ds / string-entity :value "DSE"))
                :frequency (s1fq / frequency-quantity :quant 2 :unit (次))
                :aspect performance))
        :temporal (s1kk / 开考-01
            :ARG1 s1e
            :temporal (s1d / date-entity :month 4 :day 21)
            :aspect performance)
        :aspect performance)
    :op2 (s1zy / 直言-00
        :ARG0 (s1ta / 他 :refer-person 3rd :refer-number singular)
        :ARG1 (s1bt / but-91
            :ARG1 (s1hm / have-mod-91
                :ARG1 (s1ya / 压力
                    :experiencer (s1qi / 其 :refer-person 3rd :refer-number singular)
                    :cause (s1cz / 重考-01
                        :ARG0 s1ta
                        :ARG1 s1e
                        :aspect performance))
                :ARG2 (s1da / 大 :mod (s1hen / 很))
                :aspect state)
            :ARG2 (s1hm2 / have-mod-91
                :ARG1 (s1g / 目标
                    :purpose (s1kr / 考入-01
                        :ARG0 s1qi
                        :ARG1 (s1uc / university
                            :name (s1ucn / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :ARG2 (s1jd / 坚定 :mod (s1yf / 愈发))
                :mod (s1zh / 只会)
                :temporal (s1tj / 推移-01
                    :ARG0 (s1sj / 时间)
                    :aspect performance)
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2an / name :op1 "阿耀"))
    :ARG2 (s2nw / newspaper
        :name (s2nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2fh / 发挥-01
            :ARG0 (s2ke / 科 :quant (s2yi / 一))
            :place (s2de / 考试
                :mod (s2nian / 去年)
                :mod (s2dse / string-entity :value "DSE"))
            :mod (s2sc / 失常)
            :aspect performance)
        :op2 (s2ru / 入读-01
            :ARG0 (s2ta / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2zd / university
                :name (s2zn / name :op1 "中大")
                :ARG1-of (s2xw / 希望-01
                    :ARG0 s2ta
                    :aspect state))
            :mod (s2wf / 无法)
            :aspect performance)
        :op3 (s2rz / 入读-01
            :ARG0 s2ta
            :ARG1 (s2zy / 专业
                :quant (s2yj / 一)
                :unit (s2gi / 个)
                :ARG1-of (s2gy / 感兴趣-01
                    :ARG0 s2ta
                    :polarity -
                    :mod (s2bing / 并)
                    :aspect state))
            :place (s2cd / university
                :name (s2cn / name :op1 "城大"))
            :mod (s2zn2 / 只能)
            :aspect performance)
        :op4 (s2gc / 感到-01
            :ARG0 s2ta
            :ARG1 (s2tk / 痛苦-01
                :ARG0 s2ta
                :ARG1 (s2ci / 此)
                :degree (s2sf / 十分)
                :aspect state)
            :aspect state)
        :op5 (s2xd / 下定决心-00
            :ARG0 s2ta
            :ARG1 (s2tq / 退学-01
                :ARG0 s2ta
                :temporal (s2rx / 入学-01
                    :ARG0 s2ta
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op6 (s2cz / 重考-01
            :ARG0 s2ta
            :ARG1 (s2e2 / 考试
                :mod (s2dse2 / string-entity :value "DSE"))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3z / consecutive
    :op1 (s3s / 直言-00
        :ARG0 (s3a / individual-person
            :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3bt / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3zh / 这)
                :ARG2 (s3dec / 决定-01
                    :quant (s3yi / 一)
                    :unit (s3ge / 个)
                    :mod (s3pn / 痛苦-01 :aspect state)
                    :aspect performance))
            :ARG2 (s3lr / 让-02
                :ARG0 (s3dx / 读-01
                    :ARG0 s3a
                    :ARG1 (s3zhu / 专业
                        :ARG1-of (s3xh / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3xy / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :aspect performance)
                :ARG1 s3a
                :ARG2 (s3tp / 痛苦-01
                    :ARG0 s3a
                    :aspect state)
                :degree (s3geng / 更)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s3jr / 加入-01
        :ARG0 s3a
        :ARG1 (s3dk / 队伍
            :possessor-of (s3kx / 考生
                :mod (s3ds / string-entity :value "DSE")))
        :mod (s3cx / 重新)
        :temporal (s3sd / date-entity
            :month 十
            :mod (s3tq / 退-02
                :ARG1 (s3sq / 暑气)
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4z / and
    :op1 (s4t / 提到-01
        :ARG0 (s4a / individual-person
            :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4rs / 原因
            :ARG1-of (s4cj / 坚持-01
                :ARG0 s4a
                :aspect performance))
        :aspect performance)
    :op2 (s4r1 / 表示-01
        :ARG0 s4a
        :ARG1 (s4bu / but-91
            :ARG1 (s4gg / 给-01
                :ARG0 (s4m / 人 :mod (s4xu / 许多))
                :ARG1 (s4gl / and
                    :op1 (s4lz / 鼓励 :mod (s4mo / 莫大))
                    :op2 (s4zc / 支持))
                :ARG2 (s4ta / 他 :refer-person 3rd :refer-number singular)
                :aspect performance)
            :ARG2 (s4gd / 感到-01
                :ARG0 (s4lr / 老师
                    :quant (s4sm / 一些)
                    :era (s4sj / 时代 :mod (s4zx / 中学)))
                :ARG1 (s4ce / and
                    :op1 (s4ce1 / 错愕)
                    :op2 (s4bj / 不解))
                :temporal (s4ts / 听闻-01
                    :ARG0 s4lr
                    :ARG1 (s4cs / 此事)
                    :aspect performance)
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op3 (s4r2 / 表示-01
        :ARG0 s4a
        :quote (s4q / 好玩-01
            :ARG0 (s4gm / 游戏
                :mod (s4rs2 / 人生)
                :mod (s4zr / 这场))
            :condition (s4yy / 有-03
                :ARG1 s4gm
                :ARG2 (s4dq / 大起大落)
                :mod (s4yao / 要)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5z / and
    :op1 (s5y / 染疫-00
        :ARG1 (s5a / individual-person
            :name (s5an / name :op1 "阿耀"))
        :temporal (s5dt / date-entity
            :year 2022
            :mod (s5nd / 年底))
        :aspect performance)
    :op2 (s5du / 渡过-01
        :ARG0 s5a
        :ARG1 (s5sh / festival
            :name (s5sn / name :op1 "圣诞"))
        :place (s5jz / 中心
            :mod (s5zg / 竹篙湾)
            :mod (s5jy / 检疫-01))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5ct / 坚持-01
        :ARG0 s5a
        :ARG1 (s5wb / 温书-00
            :ARG0 s5a
            :aspect performance)
        :condition (s5h / have-91
            :ARG1 s5a
            :ARG2 (s5lh / 胶囊
                :mod (s5lh1 / 连花清瘟))
            :mod (s5zy / 只有))
        :mod (s5rr / 仍然)
        :temporal (s5zd / 震荡-01
            :ARG0 (s5yq / 疫情
                :mod (s5cv / string-entity :value "COVID-19"))
            :aspect performance)
        :aspect performance)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5yd / festival
            :name (s5yn / name :op1 "元旦")
            :mod (s5qian / 前))
        :mod (s5bing / 并)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / and
    :op1 (s6hz / 缓解-01
        :ARG0 (s6ta / 他
            :refer-person 3rd
            :refer-number singular
            :mod (s6bz / 编者))
        :ARG1 (s6ya / 压力)
        :aspect performance)
    :op2 (s6luo / 落下-01
        :ARG0 (s6gg / 工作
            :place (s6wb / publication
                :name (s6wn / name :op1 "维基百科")))
        :extent (s6yp / 一点)
        :polarity -
        :mod (s6ye / 也)
        :aspect performance)
    :op3 (s6wc / 完成-01
        :ARG0 s6ta
        :ARG1 (s6gm / 计划
            :mod (s6jh / 目标)
            :topic (s6zt / 专题
                :place (s6mg / country
                    :name (s6mn / name :op1 "美国"))))
        :manner (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7z / and
    :op1 (s7wc / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7x / and
            :op1 (s7f1 / 分卷
                :mod (s7al1 / 所有)
                :mod (s7mm / 数学)
                :mod (s7ds1 / string-entity :value "DSE")
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7al2 / 所有)
                :mod (s7hx / 化学)
                :mod (s7ds2 / string-entity :value "DSE")
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7al3 / 所有)
                :mod (s7ye / 英文)
                :mod (s7ds3 / string-entity :value "DSE")
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7d / date-entity
            :month 四
            :mod (s7cu / 初))
        :aspect performance)
    :op2 (s7zu / 做-01
        :ARG0 s7a
        :ARG1 (s7sk / 试题
            :mod (s7ms / 模拟)
            :quant (s7dl / 大量))
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a2 / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8nw / newspaper
        :name (s8nn / name :op1 "维基" :op2 "新闻"))
    :quote (s8q / have-cause-91
        :ARG1 (s8id / identity-91
            :ARG1 (s8ys / 压力)
            :ARG2 (s8gs / 事
                :quant (s8yi / 一)
                :unit (s8jg / 件)
                :mod (s8hu / 坏))
            :polarity -
            :mod (s8sy / 有时))
        :ARG2 (s8tj / 推动-01
            :ARG0 s8ys
            :ARG1 (s8ren / 人
                :quant (s8yg / 一)
                :unit (s8gg / 个))
            :ARG2 (s8ai / and
                :op1 (s8fh / 发挥-01
                    :ARG0 s8ren
                    :ARG1 (s8li / 力
                        :mod (s8suo / 所有)
                        :possessor-of (s8t / 他 :refer-person 3rd :refer-number singular))
                    :aspect performance)
                :op2 (s8bg / 爆发-01
                    :ARG0 s8ren
                    :ARG1 (s8xy / 小宇宙
                        :possessor-of s8t)
                    :aspect performance))
            :mod (s8zh / 只有)
            :mod (s8cai / 才会)
            :aspect habitual)))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1kk)
               (s1d :contained s1kk)
               (s1kk :overlap s1f)
               (s1f :before s1cj)
               (s1f :overlap s1zy)
               (s1zy :overlap s1cz)
               (s1zy :overlap s1kr)
               (s1zy :overlap s1hm)
               (s1zy :overlap s1hm2)
               (s1hm2 :overlap s1tj)
               (document-creation-time :before s2b)
               (s2b :overlap s2gc)
               (s2gc :overlap s2tk)
               (s2fh :after s2ru)
               (s2ru :overlap s2rz)
               (s2ru :overlap s2xw)
               (s2ru :overlap s2gy)
               (s2rz :after s2rx)
               (s2rx :after s2xd)
               (s2xd :overlap s2tq)
               (s2tq :overlap s2cz)
               (document-creation-time :before s3s)
               (s3s :after s3jr)
               (s3s :overlap s3dec)
               (s3s :overlap s3pn)
               (s3dec :overlap s3lr)
               (s3lr :overlap s3dx)
               (s3dx :overlap s3xh)
               (s3dx :overlap s3xy)
               (s3lr :overlap s3tp)
               (s3sd :contained s3jr)
               (s3sd :overlap s3tq)
               (document-creation-time :before s4t)
               (s4t :overlap s4r1)
               (s4t :overlap s4cj)
               (s4r1 :overlap s4r2)
               (s4r1 :overlap s4gg)
               (s4gg :overlap s4gd)
               (s4gd :overlap s4ts)
               (s4r2 :overlap s4q)
               (s4q :overlap s4yy)
               (document-creation-time :before s5y)
               (s5y :after s5du)
               (s5du :overlap s5ct)
               (s5ct :overlap s5wb)
               (s5ct :overlap s5zd)
               (s5ct :after s5kf)
               (s5kf :after s5yd)
               (s5dt :contained s5y)
               (s5sh :contained s5du)
               (document-creation-time :before s6hz)
               (s6hz :overlap s6luo)
               (s6luo :overlap s6wc)
               (document-creation-time :before s7wc)
               (s7d :contained s7wc)
               (s7wc :overlap s7zu)
               (s7i1 :contained s7wc)
               (document-creation-time :before s8a2)
               (s8a2 :overlap s8tj)
               (s8tj :overlap s8fh)
               (s8tj :overlap s8bg))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1kk)
            (author :full-affirmative s1cj)
            (author :full-affirmative s1zy)
            (author :full-affirmative s1cz)
            (author :full-affirmative s1kr)
            (author :full-affirmative s1tj)
            (author :full-affirmative s1hm)
            (author :full-affirmative s1hm2)
            (author :full-affirmative s2b)
            (author :full-affirmative s2fh)
            (author :full-negative s2ru)
            (author :full-affirmative s2rz)
            (author :full-affirmative s2xw)
            (author :full-negative s2gy)
            (author :full-affirmative s2gc)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2tq)
            (author :full-affirmative s2rx)
            (author :full-affirmative s2cz)
            (author :full-affirmative s3s)
            (author :full-affirmative s3dec)
            (author :full-affirmative s3pn)
            (author :full-affirmative s3lr)
            (author :full-affirmative s3dx)
            (author :full-negative s3xh)
            (author :full-negative s3xy)
            (author :full-affirmative s3tp)
            (author :full-affirmative s3jr)
            (author :full-negative s3tq)
            (author :full-affirmative s4t)
            (author :full-affirmative s4cj)
            (author :full-affirmative s4r1)
            (author :full-affirmative s4gg)
            (author :full-affirmative s4gd)
            (author :full-affirmative s4ts)
            (author :full-affirmative s4r2)
            (author :full-affirmative s4q)
            (author :full-affirmative s4yy)
            (author :full-affirmative s5y)
            (author :full-affirmative s5du)
            (author :full-affirmative s5ct)
            (author :full-affirmative s5wb)
            (author :full-affirmative s5zd)
            (author :full-affirmative s5kf)
            (author :full-affirmative s6hz)
            (author :full-negative s6luo)
            (author :full-affirmative s6wc)
            (author :full-affirmative s7wc)
            (author :full-affirmative s7zu)
            (author :full-affirmative s8a2)
            (author :full-affirmative s8tj)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bg))
    :coref ((s1p :same-entity s1ta)
            (s1p :same-entity s2a)
            (s2a :same-entity s2ta)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s4ta)
            (s4a :same-entity s5a)
            (s5a :same-entity s6ta)
            (s6ta :same-entity s7a)
            (s7a :same-entity s8a)
            (s1nw :same-entity s2nw)
            (s1nw :same-entity s8nw)
            (s1e :same-entity s2de)
            (s1e :same-entity s2e2)
            (s1ds :same-entity s3ds)
            (s1ds :same-entity s7ds1)
            (s1ds :same-entity s7ds2)
            (s1ds :same-entity s7ds3)
            (s1uc :same-entity s2zd))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1r / and
    :op1 (s1f / 访问-01
        :ARG0 (s1nw / newspaper :name (s1nwn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / person
            :quant 1
            :unit (s1w / 位)
            :mod (s1kh / 考生)
            :mod (s1wk / 维基人)
            :ARG0-of (s1c / 参加-01
                :mod 二度
                :ARG1 (s1ks / 考试 :mod (s1dse / string-entity :value "DSE"))
                :aspect performance))
        :temporal (s1k / 开考-01
            :ARG1 (s1e / 考试 :mod (s1wp / 文凭 :mod (s1zx / 中学 :place (s1hk / city :name (s1hkn / name :op1 "香港")))))
            :temporal (s1d / date-entity :mod 今日 :month 4 :day 21)
            :aspect performance)
        :aspect performance)
    :op2 (s1b / but-91
        :ARG1 (s1z / 直言-01
            :ARG0 (s1he / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s1ch / have-mod-91
                :ARG1 (s1yl / 压力
                    :experiencer (s1qi / 其 :refer-person 3rd :refer-number singular)
                    :cause (s1cy / 重考-01
                        :ARG0 s1he
                        :ARG1 (s1ks2 / 考试 :mod (s1dse2 / string-entity :value "DSE"))
                        :aspect performance))
                :ARG2 (s1d2 / 大 :mod (s1hn / 很))
                :aspect state)
            :aspect performance)
        :ARG2 (s1ps / 坚定-01
            :ARG1 (s1mb / 目标
                :ARG1-of (s1rk / 考入-01
                    :ARG0 (s1qi2 / 其 :refer-person 3rd :refer-number singular)
                    :ARG1 (s1cu / university :name (s1cun / name :op1 "香港" :op2 "中文" :op3 "大学"))
                    :aspect performance))
            :mod 只
            :mod 愈发
            :temporal (s1ty / 推移-01 :ARG0 (s1sj / 时间) :aspect performance)
            :aspect state)))

# ::snt 2
# sentence level graph:
(s2r / 表示-01
    :ARG0 (s2a / individual-person :name (s2an / name :op1 "阿耀"))
    :ARG2 (s2nw / newspaper :name (s2nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2y / 有-03
            :ARG1 (s2ex / 考试 :mod (s2dse / string-entity :value "DSE") :temporal (s2ny / date-entity :mod 去年))
            :ARG2 (s2ke / thing :quant 1 :unit (s2ke2 / 科)
                :ARG0-of (s2fh / 发挥-01 :manner (s2sc / 失常-00) :aspect performance))
            :aspect state)
        :op2 (s2ru / 入读-01
            :ARG0 (s2t / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2zh / university :name (s2zhn / name :op1 "中大")
                :ARG1-of (s2hw / 希望-01 :ARG0 s2t :aspect state))
            :polarity -
            :mod 无法
            :aspect performance)
        :op3 (s2rl / 入读-01
            :ARG0 s2t
            :ARG1 (s2d2 / 专业 :quant 1 :unit (s2ge / 个)
                :ARG1-of (s2gx / 感兴趣-01 :ARG0 s2t :polarity - :mod 并 :aspect state))
            :place (s2cd / university :name (s2cdn / name :op1 "城大"))
            :mod 只能
            :aspect performance)
        :op4 (s2gd / 感到-01
            :ARG0 s2t
            :ARG1 (s2tk / 痛苦-01 :ARG0 s2t :degree (s2sh / 十分) :aspect state)
            :aspect performance)
        :op5 (s2xd / 下定决心-01
            :ARG0 s2t
            :temporal (s2ru2 / 入学-01 :ARG0 s2t
                :duration (s2mm / temporal-quantity :quant 1 :unit (s2mo / 月))
                :aspect performance)
            :ARG1 (s2and2 / and
                :op1 (s2tx / 退学-01 :ARG0 s2t :aspect performance)
                :op2 (s2cz / 重考-01 :ARG0 s2t
                    :ARG1 (s2ds / 考试 :mod (s2dse2 / string-entity :value "DSE"))
                    :aspect performance))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3z / 直言-01
    :ARG0 (s3a / individual-person :name (s3an / name :op1 "阿耀"))
    :ARG1 (s3r / consecutive
        :op1 (s3b / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3zh / 这)
                :ARG2 (s3jd / 决定 :mod 痛苦)
                :aspect state)
            :ARG2 (s3tk / 痛苦-01
                :ARG0 (s3t / 他 :refer-person 3rd :refer-number singular)
                :ARG1 (s3ds / 读-01
                    :ARG0 s3t
                    :ARG1 (s3zy / 专业
                        :ARG1-of (s3lh / 喜欢-01 :ARG0 s3t :polarity - :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3lh2 / 喜欢-01 :ARG0 s3t :polarity - :aspect state))
                    :aspect performance)
                :degree (s3gg / 更)
                :aspect state))
        :op2 (s3jr / 加入-01
            :ARG0 s3a
            :ARG1 (s3dy / 队伍 :mod (s3kh / 考生 :mod (s3dse / string-entity :value "DSE")))
            :mod 重新
            :temporal (s3m / date-entity :month 十
                :mod (s3tu / 退-01 :ARG1 (s3q / 暑气) :polarity - :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4p / 提到-01
        :ARG0 (s4a / individual-person :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4y / 原因
            :ARG1-of (s4k / 坚持-01 :ARG0 s4a :aspect performance))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4a
        :ARG1 (s4bt / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4rp / person :quant (s4q / 许多)
                    :mod (s4or / inclusive-disj
                        :op1 (s4tg / 同学 :place (s4cd / university :name (s4cdn / name :op1 "城大")))
                        :op2 (s4pf / 朋友 :place (s4zd / university :name (s4zdn / name :op1 "中大")))))
                :ARG1 (s4and / and
                    :op1 (s4gl / 鼓励 :mod 莫大)
                    :op2 (s4zc / 支持))
                :ARG2 (s4t / 他 :refer-person 3rd :refer-number singular)
                :aspect performance)
            :ARG2 (s4f / 感到-01
                :ARG0 (s4ls / 老师 :quant (s4yx / 一些) :era (s4sd / 时代 :mod 中学))
                :ARG1 (s4and2 / and
                    :op1 (s4ce / 错愕-01 :ARG0 s4ls :aspect state)
                    :op2 (s4bj / 不解-01 :ARG0 s4ls :aspect state))
                :temporal (s4tl / 听闻-01 :ARG0 s4ls :ARG1 (s4cs / thing :mod 此) :aspect performance)
                :aspect performance))
        :aspect performance)
    :op3 (s4q2 / 表示-01
        :ARG0 s4a
        :quote (s4gu / 好玩-01
            :ARG0 (s4gm / 游戏 :mod 人生 :mod 这场)
            :condition (s4yo / 有-03 :ARG1 s4gm :ARG2 (s4dq / 大起大落) :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5r1 / 染疫-00
        :ARG0 (s5x / individual-person :name (s5xn / name :op1 "阿耀"))
        :temporal (s5yr / date-entity :year 2022 :mod 年底)
        :condition (s5fs / and
            :op1 (s5ff / 反复-01 :ARG0 (s5yq / 疫情 :mod (s5cv / string-entity :value "COVID-19")) :aspect performance)
            :op2 (s5zd / 震荡-01 :ARG0 s5yq :aspect performance))
        :aspect performance)
    :op2 (s5dd / 渡过-01
        :ARG0 s5x
        :ARG1 (s5sd / festival :name (s5sdn / name :op1 "圣诞"))
        :place (s5jc / 中心
            :mod (s5jy / 检疫-01 :aspect state)
            :place (s5zz / location :name (s5zzn / name :op1 "竹篙湾")))
        :mod 不得不
        :aspect performance)
    :op3 (s5jc2 / 坚持-01
        :ARG0 s5x
        :ARG1 (s5wr / 温书-01 :ARG0 s5x :aspect performance)
        :mod 仍然
        :condition (s5hv / have-91 :ARG1 s5x
            :ARG2 (s5lh / 胶囊 :mod 连花清瘟)
            :mod 只有
            :aspect state)
        :aspect performance)
    :op4 (s5kf / 康复-01
        :ARG0 s5x
        :mod 并
        :temporal (s5yd / festival :name (s5ydn / name :op1 "元旦"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6l / 落下-01
        :polarity -
        :ARG0 (s6gz / 工作 :place (s6w / publication :name (s6wn / name :op1 "维基百科")))
        :mod 同时
        :mod 也
        :mod 一点
        :purpose (s6h / 缓解-01
            :ARG0 (s6t / 他 :refer-person 3rd :refer-number singular
                :ARG1-of (s6hr / have-role-91 :ARG2 s6w :ARG3 (s6ed / 编者)))
            :ARG1 (s6yl / 压力)
            :aspect performance)
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6t
        :ARG1 (s6jh / 计划 :mod 目标
            :topic (s6zt / 专题 :place (s6us / country :name (s6usn / name :op1 "美国"))))
        :manner 成功
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7w / 完成-01
        :ARG0 (s7x / individual-person :name (s7xn / name :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7f1 / 分卷 :mod 所有
                :mod (s7m / 数学 :mod (s7d1 / string-entity :value "DSE"))
                :temporal (s7y1 / date-interval :op1 (s7a1 / date-entity :year 1980) :op2 (s7a2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷 :mod 所有
                :mod (s7h / 化学 :mod (s7d2 / string-entity :value "DSE"))
                :temporal (s7y2 / date-interval :op1 (s7b1 / date-entity :year 1984) :op2 (s7b2 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷 :mod 所有
                :mod (s7e / 英文 :mod (s7d3 / string-entity :value "DSE"))
                :temporal (s7y3 / date-interval :op1 (s7c1 / date-entity :year 2012) :op2 (s7c2 / date-entity :year 2022))))
        :temporal (s7dt / date-entity :month 4 :mod 初)
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7x
        :ARG1 (s7sx / 试题 :quant (s7dl / 大量)
            :mod (s7mn / 模拟-01 :aspect state))
        :mod 还
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8r / 表示-01
    :ARG0 (s8x / individual-person :name (s8xn / name :op1 "阿耀"))
    :ARG2 (s8n / newspaper :name (s8nn / name :op1 "维基" :op2 "新闻"))
    :quote (s8c / have-cause-91
        :ARG1 (s8id / identity-91
            :ARG1 (s8ps / 压力 :mod 有时)
            :ARG2 (s8bs / 坏事 :quant 1 :unit (s8j / 件))
            :polarity -
            :aspect state)
        :ARG2 (s8tm / 推动-01
            :ARG0 s8ps
            :ARG1 (s8rp / person :quant 1 :unit (s8g / 个))
            :ARG2 (s8and / and
                :op1 (s8fh / 发挥-01 :ARG0 s8rp
                    :ARG1 (s8li / 力 :mod 所有 :possessor s8rp)
                    :aspect habitual)
                :op2 (s8bf / 爆发-01 :ARG0 s8rp
                    :ARG1 (s8xy / 小宇宙 :possessor s8rp)
                    :aspect habitual))
            :mod 只有
            :mod 才会
            :aspect habitual)))

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1d)
               (s1d :contained s1k)
               (s1k :overlap s1f)
               (s1f :overlap s1z)
               (document-creation-time :before s1c)
               (document-creation-time :before s1cy)
               (document-creation-time :overlap s1ps)
               (s1ps :overlap s1ty)
               (document-creation-time :overlap s1rk)
               (document-creation-time :before s2y)
               (s2ny :contained s2y)
               (document-creation-time :before s2r)
               (s2y :overlap s2ru)
               (s2ru :overlap s2rl)
               (s2rl :overlap s2gd)
               (s2xd :before s2ru2)
               (s2xd :after s2tx)
               (s2tx :overlap s2cz)
               (document-creation-time :before s3z)
               (document-creation-time :before s3jr)
               (s3m :contained s3jr)
               (s3ds :overlap s3tk)
               (document-creation-time :before s4p)
               (s4p :overlap s4k)
               (document-creation-time :before s4b)
               (s4f :overlap s4tl)
               (present-reference :overlap s4gu)
               (document-creation-time :before s5yr)
               (s5yr :contained s5r1)
               (s5r1 :overlap s5ff)
               (s5r1 :after s5dd)
               (s5dd :overlap s5jc2)
               (s5jc2 :overlap s5wr)
               (s5yd :before s5kf)
               (document-creation-time :before s6l)
               (s6l :overlap s6c)
               (document-creation-time :before s7dt)
               (s7dt :contained s7w)
               (s7w :overlap s7z)
               (present-reference :overlap s8tm)
               (present-reference :overlap s8id)
               (s8tm :overlap s8fh)
               (s8fh :overlap s8bf))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1k)
            (author :full-affirmative s1c)
            (author :full-affirmative s1z)
            (author :full-affirmative s1cy)
            (author :full-affirmative s1ch)
            (author :full-affirmative s1ps)
            (author :full-affirmative s1rk)
            (author :full-affirmative s1ty)
            (author :full-affirmative s2r)
            (author :full-affirmative s2y)
            (author :full-affirmative s2fh)
            (author :full-negative s2ru)
            (author :full-affirmative s2rl)
            (author :full-negative s2gx)
            (author :full-affirmative s2gd)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2ru2)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cz)
            (author :full-affirmative s3z)
            (author :full-affirmative s3id)
            (author :full-affirmative s3tk)
            (author :full-affirmative s3ds)
            (author :full-negative s3lh)
            (author :full-negative s3lh2)
            (author :full-negative s3tu)
            (author :full-affirmative s3jr)
            (author :full-affirmative s4p)
            (author :full-affirmative s4k)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4f)
            (author :full-affirmative s4ce)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tl)
            (author :full-affirmative s4q2)
            (author :full-affirmative s4gu)
            (author :full-affirmative s4yo)
            (author :full-affirmative s5r1)
            (author :full-affirmative s5ff)
            (author :full-affirmative s5zd)
            (author :full-affirmative s5dd)
            (author :full-affirmative s5jy)
            (author :full-affirmative s5jc2)
            (author :full-affirmative s5wr)
            (author :full-affirmative s5kf)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6c)
            (author :full-affirmative s7w)
            (author :full-affirmative s7z)
            (author :full-affirmative s7mn)
            (author :full-negative s8id)
            (author :full-affirmative s8tm)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bf))
    :coref ((s1p :same-entity s1he)
            (s1p :same-entity s1qi)
            (s1p :same-entity s1qi2)
            (s1p :same-entity s2a)
            (s1p :same-entity s2t)
            (s1p :same-entity s3a)
            (s1p :same-entity s3t)
            (s1p :same-entity s4a)
            (s1p :same-entity s4t)
            (s1p :same-entity s5x)
            (s1p :same-entity s6t)
            (s1p :same-entity s7x)
            (s1p :same-entity s8x)
            (s1nw :same-entity s2nw)
            (s1nw :same-entity s8n)
            (s1cu :same-entity s2zh)
            (s1cu :same-entity s4zd)
            (s2cd :same-entity s4cd)
            (s1cy :same-event s2cz)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 考试 :name name; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (32 more)
  you have, the gold does not: and; and :op1 访问-01; 访问-01 :ARG1 person; person; person :quant 一; person :unit 位; person :mod 考生; 考生; person :mod 维基人; 参加-01 :ARG0 person; 考试 :mod string-entity; string-entity; string-entity :value "DSE"; 参加-01 :frequency frequency-quantity ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 发挥-01 :place test; test; test :name name; name :op1 "DSE"; test :temporal 去年; 科 :part test; 科 :quant 1 ... (31 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 发挥-01 :ARG0 科; 科 :quant 一; 发挥-01 :place 考试; 考试; 考试 :mod 去年; 考试 :mod string-entity; string-entity; string-entity :value "DSE"; 发挥-01 :mod 失常; 入读-01 :ARG0 他; 他 ... (35 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个; 痛苦-01 :cause 决定; 直言-01 :aspect performance ... (22 more)
  you have, the gold does not: consecutive :op1 直言-00; 直言-00; 直言-00 :ARG0 individual-person; individual-person; individual-person :name name; 直言-00 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 一; 决定-01 :unit 个; 决定-01 :mod 痛苦-01; 决定-01 :aspect performance; but-91 :ARG2 让-02 ... (29 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学; 同学 :place university; university; university :name name; name; name :op1 "城大"; and :op2 朋友 ... (34 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect performance; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人 ... (31 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; name :op1 "竹篙湾"; name :op2 "检疫"; name :op3 "中心" ... (25 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 individual-person; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; 渡过-01 :place 中心; 中心; 中心 :mod 竹篙湾; 竹篙湾; 中心 :mod 检疫-01; 检疫-01 ... (23 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; and :op2 完成-01; 专题 :mod country; and :temporal 同时; 同时; and :purpose 缓解-01
  you have, the gold does not: and :op1 缓解-01; 缓解-01 :ARG0 他; 他 :mod 编者; and :op2 落下-01; 落下-01 :ARG0 工作; 工作 :place publication; publication; publication :name name; name :op1 "维基百科"; 落下-01 :extent 一点; 落下-01 :polarity -; 落下-01 :mod 也; 也; and :op3 完成-01 ... (2 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod 所有; 分卷 :mod string-entity; string-entity; string-entity :value "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity ... (37 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 爆发-01 :ARG0 小宇宙; s8x16 :possessor 小宇宙 ... (8 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :quote have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :polarity -; identity-91 :mod 有时 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 直言-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 直言-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (24 more)
  you have, the gold does not: (document-creation-time :overlap 开考-01(s1)); (date-entity(s1) :contained 开考-01(s1)); (开考-01(s1) :overlap 访问-01(s1)); (访问-01(s1) :before 参加-01(s1)); (访问-01(s1) :overlap 直言-00(s1)); (直言-00(s1) :overlap 重考-01(s1)); (直言-00(s1) :overlap 考入-01(s1)); (直言-00(s1) :overlap have-mod-91(s1)); (直言-00(s1) :overlap have-mod-91(s1)); (have-mod-91(s1) :overlap 推移-01(s1)); (author :full-affirmative 直言-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative have-mod-91(s1)); (person(s1) :same-entity 他(s1)); (表示-01(s2) :overlap 感到-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (入读-01(s2) :after 入学-01(s2)); (入学-01(s2) :after 下定决心-00(s2)); (下定决心-00(s2) :overlap 退学-01(s2)); (退学-01(s2) :overlap 重考-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)) ... (75 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 考试 :name name; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (24 more)
  you have, the gold does not: and; and :op1 访问-01; 访问-01 :ARG1 person; person; person :quant 1; person :unit 位; person :mod 考生; 考生; person :mod 维基人; 参加-01 :ARG0 person; 参加-01 :mod 二度; 考试 :mod string-entity; string-entity; string-entity :value "DSE" ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; name :op1 "DSE"; test :temporal 去年 ... (39 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; and :op1 有-03; 有-03; 有-03 :ARG1 考试; 考试; 考试 :mod string-entity; string-entity; string-entity :value "DSE"; 考试 :temporal date-entity; date-entity; date-entity :mod 去年; 有-03 :ARG2 thing ... (50 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定; 痛苦-01; 痛苦-01 :cause 读-01; 读-01 :aspect state ... (11 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 consecutive; but-91 :ARG1 identity-91; 决定 :mod 痛苦; identity-91 :aspect state; 痛苦-01 :ARG1 读-01; 读-01 :ARG0 他; 喜欢-01 :ARG0 他; 喜欢-01 :ARG0 他; 读-01 :aspect performance; 加入-01 :ARG0 individual-person; 考生 :mod string-entity ... (9 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 莫大; 表示-01 :topic 原因; 原因 :mod 坚持; 坚持; 感到-01 :ARG0 中学老师; 中学老师; 中学老师 :quant "一些" ... (26 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect performance; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 person; person :quant 许多 ... (37 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; name :op2 "检疫"; name :op3 "中心"; consecutive :temporal 震荡-01 ... (28 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; 染疫-00 :condition and; and :op1 反复-01; 反复-01; 反复-01 :ARG0 疫情; 疫情 :mod string-entity; string-entity; string-entity :value "COVID-19"; 反复-01 :aspect performance; and :op2 震荡-01 ... (29 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点; 目标; 专题 :mod country; 成功; and :temporal 同时; 同时 ... (1 more)
  you have, the gold does not: 落下-01 :polarity -; 落下-01 :ARG0 工作; 工作 :place publication; publication; publication :name name; name :op1 "维基百科"; 落下-01 :mod 同时; 落下-01 :mod 也; 落下-01 :mod 一点; 落下-01 :purpose 缓解-01; 缓解-01 :ARG0 他; have-role-91 :ARG1 他; have-role-91; have-role-91 :ARG2 publication ... (3 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (27 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod 所有; 数学 :mod string-entity; string-entity; string-entity :value "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity ... (36 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 推动-01 :ARG1 人; 人; 人 :quant 一; 一; 人 :unit 个 ... (17 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :quote have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; 压力 :mod 有时; 坏事 :quant 1; identity-91 :polarity -; have-cause-91 :ARG2 推动-01; 推动-01 :ARG1 person; person :quant 1; person :unit 个; 发挥-01 :ARG0 person ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)); (提到-01(s4) :depends-on 表示-01(s4)); (表示-01(s4) :before 给-01(s4)); (给-01(s4) :overlap 感到-01(s4)); (感到-01(s4) :after 表示-01(s4)); (author :full-affirmative 好玩-01(s4)) ... (18 more)
  you have, the gold does not: (document-creation-time :depends-on date-entity(s1)); (date-entity(s1) :contained 开考-01(s1)); (开考-01(s1) :overlap 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (document-creation-time :before 参加-01(s1)); (document-creation-time :before 重考-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (document-creation-time :overlap 考入-01(s1)); (author :full-affirmative have-mod-91(s1)); (person(s1) :same-entity 他(s1)); (person(s1) :same-entity 其(s1)); (person(s1) :same-entity 其(s1)); (document-creation-time :before 有-03(s2)); (date-entity(s2) :contained 有-03(s2)); (有-03(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 感到-01(s2)); (下定决心-01(s2) :before 入学-01(s2)); (下定决心-01(s2) :after 退学-01(s2)); (退学-01(s2) :overlap 重考-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)); (person(s1) :same-entity individual-person(s2)); (person(s1) :same-entity 他(s2)); (newspaper(s1) :same-entity newspaper(s2)) ... (54 more)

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

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1x / and
        :op1 (s1c / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (s1a2 / and
                :op1 (s1h / city :name (s1hn / name :op1 "香港"))
                :op2 (s1sz / city :name (s1szn / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1d / 多地)
            :ARG1 (s1a3 / and
                :op1 (s1sj / 浸-01
                    :ARG2 (s1sw / 水)
                    :aspect performance)
                :op2 (s1qx / 倾泻-01
                    :ARG1 (s1sl / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1k / and
        :op1 (s1q / 启动-01
            :ARG0 s1h
            :ARG1 (s1qs / 情况
                :mod (s1j / 极端))
            :duration (s1t / temporal-quantity
                :quant 16
                :unit (s1u / 小时))
            :aspect performance)
        :op2 (s1f / 形容-01
            :ARG0 (s1g / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1l / 遇-01
                :frequency (s1rt / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1ty / temporal-quantity
                        :quant 500
                        :unit (s1yy / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / 影响-01
        :ARG0 (s2y / 云带
            :mod (s2r / 残留
                :source (s2s / natural-disaster
                    :name (s2sn / name :op1 "风暴" :op2 "海葵"))))
        :ARG1 (s2g / 各区
            :place (s2h / city :name (s2hn / name :op1 "香港")))
        :aspect performance)
    :op2 (s2j / 降-03
        :ARG1 (s2b / 暴雨)
        :place s2g
        :temporal (s2d / date-entity :day 7)
        :mod (s2p / 普遍)
        :aspect performance)
    :op3 (s2k / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2dt / 大堂
                :part-of (s2st / station
                    :name (s2stn / name :op1 "黄大仙")
                    :mod (s2mr / 港铁)))
            :op2 (s2yt / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / building
            :name (s3cn / name :op1 "黄大仙" :op2 "中心")
            :mod (s3j / 邻近)
            :place (s3st / 地铁站))
        :ARG2 (s3q / 重灾区
            :mod (s3o / 另)
            :quant (s3q1 / 一)
            :unit (s3u / 个))
        :aspect state)
    :op2 (s3m / 淹没-01
        :ARG1 (s3r / 餐厅
            :place (s3d / 底层
                :mod (s3dx / 地下)))
        :temporal (s3e / date-entity :day 8)
        :aspect performance)
    :op3 (s3w / 浸泡-01
        :ARG0 (s3h / 洪水)
        :ARG1 (s3ej / 电梯
            :mod (s3fs / 扶手))
        :aspect performance)
    :op4 (s3pf / 漂浮-01
        :ARG0 (s3inc / include-91
            :ARG1 (s3zh / 桌椅)
            :ARG2 (s3za / 杂物))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4t / 暂停-01
        :ARG1 (s4sv / 服务
            :mod (s4all / 所有
                :mod (s4jh / 几乎))
            :mod (s4bt / and
                :op1 (s4bus / 巴士)
                :op2 (s4tram / 电车))
            :place (s4hk / city :name (s4hkn / name :op1 "香港")))
        :duration (s4dh / temporal-quantity
            :quant "数"
            :unit (s4hr / 小时))
        :mod (s4du / 都)
        :aspect performance)
    :op2 (s4fu / 恢复-01
        :ARG0 s4sv
        :temporal (s4pm / date-entity :dayperiod 下午)
        :aspect performance)
    :op3 (s4xq / 需要-01
        :ARG1 (s4gb / 关闭-01
            :ARG1 (s4zd / 站点
                :quant (s4d / 多)
                :unit (s4gg / 个)
                :possessor-of (s4mt / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / government-organization
            :name (s5tn / name :op1 "天文台")
            :mod (s5j / 机构
                :mod (s5q / 气象)))
        :ARG1 (s5sig / 信号
            :mod (s5wa / 警告
                :mod (s5r / 暴雨))
            :mod (s5ca / and
                :op1 (s5y / 黄色)
                :op2 (s5z / 红色)
                :op3 (s5bh / 黑色
                    :mod (s5hd / have-degree-91
                        :ARG1 (s5lv / 级别)
                        :ARG2 (s5gao / 高)
                        :ARG3 (s5zu / 最)))))
        :temporal (s5tq / temporal-quantity
            :quant 2
            :unit (s5h / 小时))
        :manner (s5sj / 相继)
        :aspect performance)
    :op2 (s5mv / 维持-01
        :ARG1 (s5hy / natural-disaster
            :name (s5hyn / name :op1 "黑雨"))
        :duration (s5mt / more-than
            :op1 (s5dq / temporal-quantity
                :quant 16
                :unit (s5hh / 小时)))
        :mod (s5yg / 一共)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6x / and
        :op1 (s6qi / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6qq / 情况
                :mod (s6jd / 极端))
            :mod (s6yo / 又)
            :mod (s6sh / 首次)
            :aspect performance)
        :op2 (s6tk / 停课-01
            :ARG0 (s6xx / 学校
                :place (s6hk / 港
                    :mod (s6qa / 全)))
            :aspect performance)
        :op3 (s6sb / 上班-00
            :ARG0 (s6bb / 上班族
                :mod (s6dd / 大部分))
            :polarity -
            :aspect performance))
    :snt2 (s6c / and
        :op1 (s6zh / 指-02
            :ARG0 (s6hm / government-organization
                :name (s6hn / name :op1 "医管局")
                :mod (s6jg / 机构
                    :mod (s6yl / 医疗
                        :mod (s6gl / 公立))))
            :ARG1 (s6sy / and
                :op1 (s6pp / 受伤-01
                    :ARG0 (s6p / 人 :quant 110)
                    :place (s6rain / 暴雨)
                    :temporal (s6wd / date-entity
                        :weekday 星期五
                        :dayperiod 下午)
                    :aspect performance)
                :op2 (s6sj / 送院-00
                    :ARG1 s6p
                    :aspect performance))
            :aspect performance)
        :op2 (s6hv / have-mod-91
            :ARG1 (s6qk / 情况
                :possessor-of (s6q4 / 人 :quant 4))
            :ARG2 (s6yan / 严重)
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 录得-01
        :ARG0 (s7t / government-organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / 雨量
            :quant 158.1
            :unit (s7mm / 毫米)
            :mod (s7rr / rate-entity-91
                :ARG1 1
                :ARG2 (s7hh / 小时)))
        :temporal (s7di / date-interval
            :op1 (s7dn / date-entity
                :weekday 星期四
                :dayperiod 晚
                :time 23h)
            :op2 (s7mn / date-entity :dayperiod 午夜))
        :aspect performance)
    :op2 (s7cx / 创下-01
        :ARG0 s7r
        :ARG1 (s7hd / have-degree-91
            :ARG1 s7r
            :ARG2 (s7g / 高)
            :ARG3 (s7zu / 最)
            :range (s7yi / 以来
                :op1 (s7jl / 纪录)
                :temporal (s7y / date-entity :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8i / 影响-01
        :ARG0 (s8r / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳")
            :mod (s8ge / 隔
                :quant (s8yy / 一)
                :mod (s8he / 河)))
        :mod (s8tg / 同样)
        :aspect performance)
    :op2 (s8wy / 位于-01
        :ARG0 (s8st / station
            :name (s8stn / name :op1 "深圳" :op2 "火车站"))
        :ARG1 (s8lh / city-district
            :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8yg / 遭遇-01
        :ARG0 (s8cr / 出入口
            :part-of s8st)
        :ARG1 (s8sj / 浸-01
            :ARG2 (s8sw / 水)
            :aspect performance)
        :mod (s8tg2 / 同样)
        :aspect performance)
    :op4 (s8kn / 困-01
        :ARG1 (s8rn / 人 :quant 100)
        :ARG2 (s8zn / 站内)
        :aspect state)
    :op5 (s8tr / 停驶-00
        :ARG1 (s8lc / 列车
            :ARG0-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (s8dd / 地 :quant "多")
                :aspect performance))
        :mod (s8yao / 要)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9l / 录得-01
        :ARG1 (s9r / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米)
            :duration (s9dd / temporal-quantity
                :quant 12
                :unit (s9hh / 小时)))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9cx / 创下-01
        :ARG0 s9r
        :ARG1 (s9hd / have-degree-91
            :ARG1 s9r
            :ARG2 (s9g / 高)
            :ARG3 (s9x / 新)
            :range (s9yi / 以来
                :op1 (s9jl / 纪录)))
        :place (s9ld / 当地)
        :mod (s9tg / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10k / 开始-01
            :ARG1 (s10pf / 排洪-01
                :ARG0 s10sz
                :aspect performance)
            :temporal (s10t / date-entity :time 00h15m)
            :aspect performance)
        :temporal (s10wd / date-entity
            :weekday 星期五
            :dayperiod 午夜)
        :aspect performance)
    :op2 (s10jd / 加大-01
        :ARG0 s10sz
        :ARG1 (s10lx / 流量
            :mod (s10pq / 排洪-01
                :ARG0 s10sz
                :aspect performance))
        :temporal (s10h / temporal-quantity
            :quant 3
            :unit (s10u / 小时))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 预告-01
        :ARG0 (s11hk / government-organization
            :name (s11hkn / name :op1 "港府"))
        :ARG1 (s11pa / 排洪-01
            :temporal (s11t0 / date-entity :time 00h00m)
            :aspect performance)
        :temporal (s11d / date-entity
            :day 7
            :time 23h44m)
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11g / 官员)
        :ARG1 (s11q / 提早-01
            :ARG1 (s11rc / 接获-01
                :ARG0 s11g
                :ARG1 (s11tz / 通知-01
                    :ARG0 (s11sz / city
                        :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11n / temporal-quantity
                :quant 45
                :unit (s11mn / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11g
        :ARG1 (s11bm / 部门 :quant "各")
        :purpose (s11zb / 准备-01
            :ARG0 s11g
            :aspect performance)
        :aspect performance)
    :op4 (s11bz / 表示-01
        :ARG0 s11hk
        :ARG1 (s11r / 有-03
            :polarity -
            :ARG1 (s11x / and
                :op1 (s11qj / 浸-01
                    :ARG1 (s11qu / 区 :quant "多")
                    :ARG2 (s11w / 水)
                    :aspect performance)
                :op2 s11pa)
            :ARG2 (s11k / 关系
                :mod (s11zj / 直接))
            :mod (s11xs / 似乎)
            :aspect state)
        :mod (s11you / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-01
        :ARG0 (s12hk / government-organization
            :name (s12hkn / name :op1 "港府"))
        :ARG1 (s12yl / 雨势
            :possessor-of (s12hk2 / city
                :name (s12hkn2 / name :op1 "香港")))
        :ARG2 (s12wy / 遇-01
            :frequency (s12rt / rate-entity-91
                :ARG1 1
                :ARG3 (s12ty / temporal-quantity
                    :quant 500
                    :unit (s12yy / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12tq / 提早-01
        :ARG0 s12hk
        :ARG1 (s12yy2 / 应对-01
            :ARG0 s12hk
            :aspect performance)
        :mod (s12dy / 大幅)
        :mod (s12nan / 难以)
        :reason (s12p / 概率
            :quant 0.002
            :mod (s12dd / 达到-01
                :ARG1 s12yl
                :frequency (s12fr / rate-entity-91
                    :ARG1 1
                    :ARG3 (s12yr / 年))
                :manner (s12an / 按照-00
                    :ARG1 (s12jz / 记载-01
                        :ARG1 (s12yl3 / 雨量)
                        :mod (s12gw / 过往)
                        :aspect performance))
                :aspect habitual))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13cg / individual-person
        :name (s13cgn / name :op1 "陈国基")
        :ARG1-of (s13ho / have-org-role-91
            :ARG2 (s13gs / government-organization
                :name (s13gsn / name :op1 "政务司"))
            :ARG3 (s13sj / 司长)))
    :quote (s13sm / and
        :op1 (s13hm / have-mod-91
            :ARG1 (s13yl / 雨势)
            :ARG2 (s13dd / 大
                :degree (s13fc / 非常)
                :degree (s13fc2 / 非常))
            :aspect state)
        :op2 (s13tl / 提及-01
            :ARG0 (s13tg / 同事)
            :ARG1 (s13id / identity-91
                :ARG1 (s13ta / 它
                    :refer-person 3rd
                    :refer-number singular)
                :ARG2 (s13yu / 遇-01
                    :frequency (s13rq / rate-entity-91
                        :ARG1 1
                        :ARG3 (s13ty / temporal-quantity
                            :quant 500
                            :unit (s13yk / 年)))
                    :aspect habitual)
                :aspect state)
            :aspect performance)
        :op3 (s13rm / have-mod-91
            :ARG1 (s13ra / 雨)
            :ARG2 (s13dn / and
                :op1 (s13db / 大
                    :mod (s13yo / 又))
                :op2 (s13ts / 突然
                    :mod (s13yo2 / 又)))
            :aspect state)
        :op4 (s13pm / have-mod-91
            :ARG1 (s13cd / 程度
                :mod (s13kc / 预测-01
                    :mod (s13ke / 可)
                    :aspect state))
            :ARG2 (s13lo / 低
                :mod (s13hn / 很))
            :aspect state)
        :op5 (s13rs / have-reason-91
            :ARG1 (s13wz / 提早-01
                :ARG0 (s13wm / person
                    :refer-person 1st
                    :refer-number plural)
                :ARG1 (s13yb / 预告-01
                    :ARG0 s13wm
                    :aspect performance)
                :mod (s13wu / 无法)
                :mod (s13dy / 大幅)
                :manner (s13ru / 应对-01
                    :ARG0 s13wm
                    :ARG1 (s13tf / natural-disaster
                        :name (s13tfn / name :op1 "台风" :op2 "苏拉"))
                    :mod (s13bf / 之前)
                    :aspect performance)
                :aspect performance)
            :ARG2 (s13res / and
                :op1 s13hm
                :op2 s13rm
                :op3 s13pm))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14a1 / and
        :op1 (s14sx / 宣布-01
            :ARG0 (s14gov / 政府)
            :ARG1 (s14qi / 启动-01
                :ARG0 s14gov
                :ARG1 (s14zt / 状况
                    :mod (s14jx / 极端))
                :aspect performance)
            :temporal (s14dw / date-entity
                :dayperiod 清晨
                :time 05h30m)
            :aspect performance)
        :op2 (s14b / but-91
            :ARG1 (s14yq / 要求-01
                :ARG0 s14gov
                :ARG1 (s14tk / 停课-01
                    :ARG0 (s14xs / 学校
                        :mod (s14so / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14hh / 呼吁-01
                :ARG0 s14gov
                :ARG1 (s14yg / 雇主)
                :ARG2 (s14cc / 参考-01
                    :ARG0 s14yg
                    :ARG1 (s14tf / 情况
                        :mod (s14tt / 台风))
                    :purpose (s14zz / 作-01
                        :ARG0 s14yg
                        :ARG1 (s14an / 安排
                            :mod (s14gz / 工作
                                :mod (s14dx / 弹性)))
                        :aspect performance)
                    :aspect performance)
                :mod (s14zl / 只)
                :aspect performance))
        :op3 (s14fd / 发-01
            :ARG0 s14gov
            :ARG1 (s14zy / 指引)
            :mod (s14ll / 另)
            :mod (s14cai / 才)
            :temporal (s14am / date-entity
                :dayperiod 早上
                :time 07h00m)
            :aspect performance)
        :op4 (s14zh / 指-02
            :ARG0 s14zy
            :ARG1 (s14yy / 要求-02
                :polarity -
                :ARG0 s14zy
                :ARG1 (s14e / 雇员
                    :subtraction (s14bj / 人员
                        :mod (s14bx / 必要)))
                :ARG2 (s14rt / 返回-01
                    :ARG1 s14e
                    :ARG4 (s14dz / 地点
                        :mod (s14gw / 工作))
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :snt2 (s14c / and
        :op1 (s14jie / 解释-01
            :ARG0 (s14dd / 当局)
            :ARG1 (s14zy2 / 指引)
            :ARG3 (s14ident / identity-91
                :ARG1 s14zy2
                :ARG2 (s14zl2 / 资料
                    :mod (s14bc / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14zhi2 / 指-02
            :ARG0 s14dd
            :ARG1 (s14xc / 行之有效-01
                :ARG0 (s14ji / 机制)
                :aspect state)
            :mod (s14you / 又)
            :aspect performance)
        :op3 (s14hy / 回应-01
            :polarity -
            :ARG0 s14dd
            :ARG1 (s14zc / 作出-01
                :polarity -
                :ARG0 s14dd
                :ARG1 (s14yq2 / 要求-01
                    :ARG0 s14dd
                    :aspect performance)
                :temporal (s14qi2 / 启动-01
                    :ARG1 (s14qq / 情况
                        :mod (s14jx2 / 极端))
                    :aspect performance)
                :mod (s14yi / 一并)
                :aspect performance)
            :ARG2 (s14wh / umr-unknown)
            :manner (s14zm / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15bb / 使用-01
        :ARG1 (s15m / monetary-quantity
            :quant 150000000
            :unit (s15hk / 港元))
        :purpose (s15jd / 搭建-01
            :ARG1 (s15sys / 系统
                :mod (s15dx / 短讯
                    :mod (s15jj / 紧急)))
            :aspect performance)
        :aspect performance)
    :op2 (s15use1 / 使用-01
        :polarity -
        :ARG1 s15sys
        :temporal (s15rain / 暴雨)
        :aspect performance)
    :op3 (s15a2 / 说-01
        :ARG0 (s15zy / individual-person
            :name (s15zyn / name :op1 "卓永兴")
            :ARG1-of (s15ho / have-org-role-91
                :ARG2 (s15zws / government-organization
                    :name (s15zwsn / name :op1 "政务司"))
                :ARG3 (s15sj / 司长
                    :mod (s15fu / 副))))
        :quote (s15q / have-reason-91
            :ARG1 (s15nec / have-mod-91
                :ARG1 (s15use2 / 使用-01
                    :polarity -
                    :ARG1 s15sys
                    :purpose (s15gg / 告知-01
                        :ARG0 s15sys
                        :ARG1 (s15qing / 情况
                            :mod (s15ru / 如此)
                            :mod (s15mx / 明显))
                        :ARG2 (s15sm / 市民)
                        :aspect performance)
                    :aspect performance)
                :ARG2 (s15bh / 必要
                    :polarity -)
                :aspect state)
            :ARG2 (s15cg / 认为-01
                :ARG0 (s15wo / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15kn / 知道-01
                    :ARG0 (s15pub / 公众
                        :mod (s15all / 所有)
                        :mod (s15qq / 清醒))
                    :ARG1 (s15xia / 下-01
                        :ARG1 (s15rain2 / 暴雨)
                        :aspect performance)
                    :mod (s15du / 都)
                    :aspect performance)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
        (s1c :overlap s1o)
        (s1o :overlap s1sj)
        (s1o :overlap s1qx)
        (s1c :after s1q)
        (s1q :overlap s1f)
        (present-reference :overlap s1l)
        (document-creation-time :before s2i)
        (s2i :overlap s2j)
        (s2j :overlap s2k)
        (s2d :contained s2j)
        (document-creation-time :overlap s3i)
        (s3e :contained s3m)
        (s3m :overlap s3w)
        (s3w :overlap s3pf)
        (document-creation-time :before s4t)
        (s4t :overlap s4fu)
        (s4pm :contained s4fu)
        (document-creation-time :overlap s4xq)
        (s4xq :overlap s4gb)
        (document-creation-time :before s5f)
        (s5f :overlap s5mv)
        (document-creation-time :before s6qi)
        (s6qi :overlap s6tk)
        (s6qi :overlap s6sb)
        (document-creation-time :before s6zh)
        (s6zh :overlap s6pp)
        (s6pp :overlap s6sj)
        (s6wd :contained s6pp)
        (document-creation-time :overlap s6hv)
        (document-creation-time :before s7l)
        (s7l :overlap s7cx)
        (s7di :contained s7l)
        (document-creation-time :before s7y)
        (document-creation-time :before s8i)
        (s8i :overlap s8yg)
        (s8yg :overlap s8sj)
        (s8yg :overlap s8kn)
        (document-creation-time :overlap s8wy)
        (s8kn :overlap s8tr)
        (s8tr :overlap s8kw)
        (document-creation-time :before s9l)
        (s9l :overlap s9cx)
        (s9d :contained s9l)
        (document-creation-time :before s10b)
        (s10wd :contained s10b)
        (s10k :after s10b)
        (s10t :contained s10k)
        (s10k :overlap s10pf)
        (s10jd :after s10k)
        (s10jd :overlap s10pq)
        (document-creation-time :before s11y)
        (s11d :contained s11y)
        (s11y :overlap s11zh)
        (s11zh :overlap s11q)
        (s11q :overlap s11rc)
        (s11rc :overlap s11tz)
        (s11zh :overlap s11lk)
        (s11lk :overlap s11zb)
        (s11zh :overlap s11bz)
        (s11t0 :contained s11pa)
        (s11bz :overlap s11r)
        (s11r :overlap s11qj)
        (document-creation-time :before s12x)
        (s12x :overlap s12tq)
        (s12tq :overlap s12yy2)
        (present-reference :overlap s12wy)
        (present-reference :overlap s12dd)
        (document-creation-time :before s12jz)
        (document-creation-time :before s13s)
        (s13s :overlap s13tl)
        (s13tl :overlap s13id)
        (present-reference :overlap s13yu)
        (s13s :overlap s13hm)
        (s13s :overlap s13rm)
        (s13s :overlap s13pm)
        (s13pm :overlap s13kc)
        (s13s :overlap s13rs)
        (s13rs :overlap s13wz)
        (s13wz :overlap s13yb)
        (s13wz :overlap s13ru)
        (document-creation-time :before s14sx)
        (s14dw :contained s14sx)
        (s14sx :overlap s14qi)
        (s14sx :overlap s14yq)
        (s14yq :overlap s14tk)
        (s14sx :overlap s14hh)
        (s14hh :overlap s14cc)
        (s14cc :overlap s14zz)
        (s14am :contained s14fd)
        (s14fd :after s14hh)
        (s14zh :overlap s14fd)
        (s14zh :overlap s14yy)
        (s14yy :overlap s14rt)
        (document-creation-time :before s14jie)
        (s14jie :overlap s14zhi2)
        (s14jie :overlap s14ident)
        (s14zhi2 :overlap s14xc)
        (s14zhi2 :overlap s14hy)
        (s14hy :overlap s14zc)
        (s14zc :overlap s14yq2)
        (s14zc :overlap s14qi2)
        (document-creation-time :before s15bb)
        (s15bb :overlap s15jd)
        (s15bb :overlap s15use1)
        (s15use1 :overlap s15a2)
        (s15a2 :overlap s15use2)
        (s15use2 :overlap s15gg)
        (s15a2 :overlap s15cg)
        (s15cg :overlap s15kn)
        (s15kn :overlap s15xia)
        (present-reference :overlap s15nec))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1o)
        (author :full-affirmative s1sj)
        (author :full-affirmative s1qx)
        (author :full-affirmative s1q)
        (author :full-affirmative s1f)
        (author :full-affirmative s1l)
        (author :full-affirmative s2i)
        (author :full-affirmative s2j)
        (author :full-affirmative s2k)
        (author :full-affirmative s3i)
        (author :full-affirmative s3m)
        (author :full-affirmative s3w)
        (author :full-affirmative s3pf)
        (author :full-affirmative s4t)
        (author :full-affirmative s4fu)
        (author :full-affirmative s4xq)
        (author :full-affirmative s4gb)
        (author :full-affirmative s5f)
        (author :full-affirmative s5mv)
        (author :full-affirmative s6qi)
        (author :full-affirmative s6tk)
        (author :full-negative s6sb)
        (author :full-affirmative s6zh)
        (author :full-affirmative s6pp)
        (author :full-affirmative s6sj)
        (author :full-affirmative s6hv)
        (author :full-affirmative s7l)
        (author :full-affirmative s7cx)
        (author :full-affirmative s8i)
        (author :full-affirmative s8wy)
        (author :full-affirmative s8yg)
        (author :full-affirmative s8sj)
        (author :full-affirmative s8kn)
        (author :full-affirmative s8tr)
        (author :full-affirmative s8kw)
        (author :full-affirmative s9l)
        (author :full-affirmative s9cx)
        (author :full-affirmative s10b)
        (author :full-affirmative s10k)
        (author :full-affirmative s10pf)
        (author :full-affirmative s10jd)
        (author :full-affirmative s10pq)
        (author :full-affirmative s11y)
        (author :full-affirmative s11pa)
        (author :full-affirmative s11zh)
        (author :full-affirmative s11q)
        (author :full-affirmative s11rc)
        (author :full-affirmative s11tz)
        (author :full-affirmative s11lk)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bz)
        (author :full-negative s11r)
        (author :full-affirmative s11qj)
        (author :full-affirmative s12x)
        (author :full-negative s12tq)
        (author :full-affirmative s12yy2)
        (author :full-affirmative s12dd)
        (author :full-affirmative s12jz)
        (author :full-affirmative s12wy)
        (author :full-affirmative s13s)
        (author :full-affirmative s13tl)
        (author :full-affirmative s13id)
        (author :full-affirmative s13yu)
        (author :full-affirmative s13hm)
        (author :full-affirmative s13rm)
        (author :full-affirmative s13pm)
        (author :full-affirmative s13kc)
        (author :full-affirmative s13rs)
        (author :full-negative s13wz)
        (author :full-affirmative s13yb)
        (author :full-affirmative s13ru)
        (author :full-affirmative s14sx)
        (author :full-affirmative s14qi)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tk)
        (author :full-affirmative s14hh)
        (author :full-affirmative s14cc)
        (author :full-affirmative s14zz)
        (author :full-affirmative s14fd)
        (author :full-affirmative s14zh)
        (author :full-negative s14yy)
        (author :full-affirmative s14rt)
        (author :full-affirmative s14jie)
        (author :full-affirmative s14ident)
        (author :full-affirmative s14zhi2)
        (author :full-affirmative s14xc)
        (author :full-negative s14hy)
        (author :full-negative s14zc)
        (author :full-affirmative s14yq2)
        (author :full-affirmative s14qi2)
        (author :full-affirmative s15bb)
        (author :full-affirmative s15jd)
        (author :full-negative s15use1)
        (author :full-affirmative s15a2)
        (author :full-affirmative s15cg)
        (author :full-affirmative s15kn)
        (author :full-affirmative s15xia)
        (author :full-affirmative s15nec)
        (author :full-negative s15use2)
        (author :full-affirmative s15gg))
    :coref ((s1g :same-entity s6g)
        (s1g :same-entity s11hk)
        (s1g :same-entity s12hk)
        (s1g :same-entity s14gov)
        (s1g :same-entity s14dd)
        (s1h :same-entity s2h)
        (s1h :same-entity s4hk)
        (s1h :same-entity s6hk)
        (s1h :same-entity s12hk2)
        (s1sz :same-entity s8sz)
        (s1sz :same-entity s10sz)
        (s1sz :same-entity s11sz)
        (s1y :same-entity s12yl)
        (s1y :same-entity s13yl)
        (s13yl :same-entity s13ta)
        (s5t :same-entity s7t)
        (s2mr :same-entity s4mt)
        (s13gs :same-entity s15zws)
        (s6q4 :subset-of s6p)
        (s10pf :same-event s11pa)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1a2 / and
        :op1 (s1c / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (s1x / and
                :op1 (s1h / city
                    :name (s1hn / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1szn / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1m / 多地)
            :ARG1 (s1y / and
                :op1 (s1j / 浸-01
                    :ARG2 (s1sh / 水)
                    :aspect performance)
                :op2 (s1q / 倾泻-01
                    :ARG1 (s1sl / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1b2 / and
        :op1 (s1b / 启动-01
            :ARG0 s1h
            :ARG1 (s1k / 情况
                :mod (s1kx / 极端))
            :duration (s1t / temporal-quantity
                :quant 16
                :unit (s1tu / 小时))
            :aspect performance)
        :op2 (s1f / 形容-01
            :ARG0 (s1g / 当局)
            :ARG1 (s1ry / 雨势)
            :ARG2 (s1yu / 遇-01
                :ARG0 s1ry
                :frequency (s1rt / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1tq / temporal-quantity
                        :quant 500
                        :unit (s1nn / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / have-cause-91
        :ARG1 (s2d / 降-03
            :ARG1 (s2rn / 暴雨)
            :mod (s2pt / 普遍)
            :temporal (s2dt / date-entity
                :day 7)
            :place (s2ar / 各区
                :part-of (s2hk / city
                    :name (s2hkn / name :op1 "香港")))
            :aspect performance)
        :ARG2 (s2y / 影响-01
            :ARG0 (s2cd / 云带
                :ARG0-of (s2cl / 残留-01
                    :source (s2sh / natural-disaster
                        :name (s2shn / name :op1 "风暴" :op2 "海葵"))
                    :aspect state))
            :ARG1 s2hk
            :aspect performance))
    :op2 (s2w / 涌入-01
        :ARG0 (s2fl / 洪水)
        :ARG1 (s2x / and
            :op1 (s2lb / 大堂
                :part-of (s2st / station
                    :name (s2stn / name :op1 "黄大仙")
                    :mod (s2mtr / 港铁)))
            :op2 (s2yt / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3id / identity-91
        :ARG1 (s3c / building
            :name (s3cn / name :op1 "黄大仙" :op2 "中心")
            :ARG1-of (s3jl / 邻近-00
                :ARG2 (s3st / 地铁站)
                :aspect state))
        :ARG2 (s3zh / 重灾区
            :quant (s3q / 一)
            :unit (s3u / 个)
            :mod (s3an / 另)))
    :op2 (s3e / 淹没-01
        :ARG0 (s3hs / 洪水)
        :ARG1 (s3ct / 餐厅
            :place (s3dx / 底层
                :mod (s3dz / 地下)))
        :temporal (s3d / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3f / 浸泡-01
        :ARG0 s3hs
        :ARG1 (s3ef / 电梯
            :mod (s3sh / 扶手))
        :aspect performance)
    :op4 (s3g / 漂浮-01
        :ARG0 (s3inc / include-91
            :ARG1 (s3zz / 桌椅)
            :ARG2 (s3zw / 杂物))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4bz / 暂停-01
        :ARG1 (s4fw / 服务
            :mod (s4and / and
                :op1 (s4bs / 巴士)
                :op2 (s4dc / 电车))
            :mod (s4all / 所有)
            :mod (s4jj / 几乎)
            :place (s4hk / city
                :name (s4hkn / name :op1 "香港")))
        :duration (s4h / temporal-quantity
            :quant (s4q / 数)
            :unit (s4hu / 小时))
        :mod (s4du / 都)
        :aspect performance)
    :op2 (s4rs / 恢复-01
        :ARG0 s4fw
        :temporal (s4pm / date-entity
            :dayperiod 下午)
        :aspect performance)
    :op3 (s4nd / 需要-01
        :ARG1 (s4cl / 关闭-01
            :ARG1 (s4zd / 站点
                :mod (s4mt / 港铁)
                :quant (s4qd / 多)
                :unit (s4g / 个))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / organization
            :name (s5tn / name :op1 "天文台")
            :mod (s5qx / 气象))
        :ARG1 (s5and / and
            :op1 (s5y / 信号
                :mod (s5yc / 黄色)
                :mod (s5yw / 警告
                    :mod (s5yr / 暴雨)))
            :op2 (s5r / 信号
                :mod (s5rc / 红色)
                :mod (s5rw / 警告
                    :mod (s5rr / 暴雨)))
            :op3 (s5b / 信号
                :mod (s5bc / 黑色
                    :ARG1-of (s5hd / have-degree-91
                        :ARG2 (s5g / 高)
                        :ARG3 (s5zu / 最)))
                :mod (s5bw / 警告
                    :mod (s5br / 暴雨))))
        :manner (s5x / 相继)
        :duration (s5tt / temporal-quantity
            :quant 2
            :unit (s5tu / 小时))
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5hy / natural-disaster
            :name (s5hyn / name :op1 "黑雨"))
        :duration (s5mt / more-than
            :op1 (s5tq / temporal-quantity
                :quant 16
                :unit (s5tu2 / 小时)))
        :mod (s5yg / 一共)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6q / 启动-01
        :ARG0 (s6zz / 政府)
        :ARG1 (s6qi / 情况
            :mod (s6jk / 极端))
        :mod (s6yo / 又)
        :mod (s6sc / 首次)
        :aspect performance)
    :op2 (s6t / 停课-01
        :ARG0 (s6xx / 学校
            :mod (s6qa / 全)
            :mod (s6gg / 港))
        :aspect performance)
    :op3 (s6sg / 上班-01
        :ARG0 (s6sb / 上班族
            :mod (s6db / 大部分))
        :polarity -
        :aspect performance)
    :op4 (s6zhi / 指-02
        :ARG0 (s6h / organization
            :mod (s6pub / 公立)
            :mod (s6ym / 医疗)
            :mod (s6jg / 机构)
            :name (s6hn / name :op1 "医管局"))
        :ARG1 (s6y / 有-03
            :ARG1 (s6dt / date-entity
                :weekday 星期五
                :dayperiod 下午)
            :ARG2 (s6p / 人
                :quant 110
                :ARG0-of (s6sh2 / 受伤-01
                    :place (s6sm / 暴雨)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op5 (s6sy / 送院-00
        :ARG1 s6p
        :aspect performance)
    :op6 (s6hm / have-mod-91
        :ARG1 (s6qq / 情况
            :possessor (s6pf / 人
                :quant 4))
        :ARG2 (s6yan / 严重)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7lu / 录得-01
        :ARG0 (s7tw / organization
            :name (s7twn / name :op1 "天文台"))
        :ARG1 (s7v / 雨量
            :quant 158.1
            :unit (s7mm / 毫米)
            :mod (s7rt / rate-entity-91
                :ARG2 (s7hr / 小时)))
        :temporal (s7dt / between
            :op1 (s7d1 / date-entity
                :weekday 星期四
                :dayperiod 晚
                :time 11h)
            :op2 (s7d2 / date-entity
                :dayperiod 午夜))
        :aspect performance)
    :op2 (s7cx / 创下-01
        :ARG0 s7v
        :ARG1 (s7hd / have-degree-91
            :ARG1 s7v
            :ARG2 (s7g / 高)
            :ARG3 (s7zu / 最)
            :range (s7lx / 以来
                :op1 (s7jl / 纪录)
                :temporal (s7yr / date-entity
                    :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8ys / 影响-01
        :ARG0 (s8rn / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳"))
        :mod (s8tg / 同样)
        :aspect performance)
    :op2 (s8wz / 位于-01
        :ARG0 (s8stn / station
            :name (s8stnn / name :op1 "深圳" :op2 "火车站"))
        :ARG1 (s8lh / city-district
            :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8yz / 遭遇-01
        :ARG0 (s8ck / 出入口
            :part-of s8stn)
        :ARG1 (s8sj / 浸-01
            :ARG2 (s8sw / 水)
            :aspect performance)
        :mod (s8tg2 / 同样)
        :aspect performance)
    :op4 (s8kn / 困-01
        :ARG1 (s8pp / 人
            :quant 100
            :mod (s8yue / 约))
        :ARG2 (s8zn / 站内)
        :aspect state)
    :op5 (s8tp / 停驶-00
        :ARG1 (s8lc / 列车
            :source s8sz
            :goal (s8dd / 地
                :quant (s8dq / 多)))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9lu / 录得-01
        :ARG1 (s9r / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米)
            :mod (s9tq / temporal-quantity
                :quant 12
                :unit (s9hr / 小时)))
        :temporal (s9d / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9cx / 创下-01
        :ARG0 s9r
        :ARG1 (s9hd / have-degree-91
            :ARG1 s9r
            :ARG2 (s9g / 高)
            :ARG3 (s9xn / 新)
            :range (s9lx / 以来
                :op1 (s9jl / 纪录)))
        :place (s9dd / 当地)
        :mod (s9tg / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city
            :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10c / consecutive
            :op1 (s10st / 开始-01
                :ARG0 s10sz
                :ARG1 (s10pa / 排洪-01
                    :ARG0 s10sz)
                :temporal (s10tm / date-entity
                    :time 0h15m)
                :aspect performance)
            :op2 (s10jd / 加大-01
                :ARG0 s10sz
                :ARG1 (s10lq / 流量
                    :mod (s10ph / 排洪-01
                        :ARG0 s10sz
                        :aspect performance))
                :temporal (s10q / temporal-quantity
                    :quant 3
                    :unit (s10hr / 小时))
                :aspect performance))
        :temporal (s10w / date-entity
            :weekday 星期五
            :dayperiod 午夜)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gw / government-organization
            :name (s11gwn / name :op1 "港府"))
        :ARG1 (s11pl / 排洪-01
            :temporal (s11zl / date-entity
                :time 0h))
        :temporal (s11dt / date-entity
            :day 7
            :time 23h44m)
        :aspect performance)
    :op2 (s11zi / 指-02
        :ARG0 (s11gy / 官员)
        :ARG1 (s11ta / 提早-00
            :ARG1 (s11jj / 接获-01
                :ARG0 s11gy
                :ARG1 (s11tz / 通知
                    :source (s11sz / city
                        :name (s11sn / name :op1 "深圳")))
                :aspect performance)
            :extent (s11mm / temporal-quantity
                :quant 45
                :unit (s11mn / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lb / 联络-01
        :ARG0 s11gy
        :ARG1 (s11bu / 部门
            :mod (s11ge / 各))
        :purpose (s11zb / 作准备-00
            :ARG1 s11bu
            :aspect performance)
        :aspect performance)
    :op4 (s11bs / 表示-01
        :ARG0 s11gy
        :ARG1 (s11gx / 关系-00
            :polarity -
            :ARG1 (s11sj / 浸-01
                :ARG1 (s11qy / 区
                    :quant (s11qq / 多))
                :aspect performance)
            :ARG2 s11pl
            :mod (s11xs / 直接)
            :mod (s11sx / 似乎)
            :aspect state)
        :mod (s11yo / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-01
        :ARG0 (s12g / government-organization
            :name (s12gn / name :op1 "港府"))
        :ARG1 (s12ry / 雨势
            :possessor (s12hk / city
                :name (s12hkn / name :op1 "香港")))
        :ARG2 (s12yu / 遇-01
            :ARG0 s12ry
            :frequency (s12rt / rate-entity-91
                :ARG1 1
                :ARG3 (s12tq / temporal-quantity
                    :quant 500
                    :unit (s12nn / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12dc / 达到-01
        :ARG0 (s12p / 概率
            :quant (s12pe / percentage-entity
                :value 0.2))
        :ARG1 (s12rr / 雨势
            :mod (s12ru / 如此))
        :frequency (s12rf / rate-entity-91
            :ARG1 1
            :ARG2 (s12nx / 年))
        :aspect performance)
    :op3 (s12ea / 提早-00
        :ARG1 (s12yd / 应对-01
            :ARG0 s12g
            :mod (s12nan / 难)
            :mod (s12da / 大幅)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13pz / individual-person
        :name (s13pn / name :op1 "陈国基")
        :ARG1-of (s13ho / have-org-role-91
            :ARG2 (s13gz / government-organization
                :name (s13gn / name :op1 "政务司"))
            :ARG3 (s13zt / 司长)))
    :quote (s13qx / and
        :op1 (s13wh / have-mod-91
            :ARG1 (s13ry / 雨势)
            :ARG2 (s13db / 大
                :degree (s13fd / 非常))
            :topic (s13dz / 大雨
                :quant (s13qz / 这)
                :unit (s13uz / 场))
            :aspect state)
        :op2 (s13tl / 提及-01
            :ARG0 (s13tg / 同事)
            :ARG1 (s13yy / 遇-01
                :ARG0 (s13ta / 它
                    :refer-person 3rd
                    :refer-number singular)
                :frequency (s13rr / rate-entity-91
                    :ARG1 1
                    :ARG3 (s13ttq / temporal-quantity
                        :quant 500
                        :unit (s13tn / 年)))
                :aspect habitual)
            :aspect performance)
        :op3 (s13wi / have-mod-91
            :ARG1 (s13yu / 雨)
            :ARG2 (s13hd / and
                :op1 (s13dd / 大)
                :op2 (s13tu / 突然))
            :aspect state)
        :op4 (s13kp / have-mod-91
            :ARG1 (s13cd / 程度
                :mod (s13kx / 预测-01
                    :mod (s13ke / 可)
                    :aspect state))
            :ARG2 (s13lw / 低
                :mod (s13hn / 很))
            :aspect state)
        :op5 (s13rs / have-reason-91
            :ARG1 (s13pz2 / 提早-00
                :ARG1 (s13yg2 / 预告-01
                    :ARG0 (s13wo / 我们
                        :refer-person 1st
                        :refer-number plural)
                    :mod (s13wu / 无法)
                    :manner (s13rj / 应对-01
                        :ARG1 (s13sl / natural-disaster
                            :name (s13sln / name :op1 "台风" :op2 "苏拉"))
                        :temporal (s13bf / 之前)
                        :aspect performance)
                    :aspect performance)
                :mod (s13da2 / 大幅)
                :aspect performance)
            :ARG2 s13kp))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14w / 宣布-01
        :ARG0 (s14g / 政府)
        :ARG1 (s14q / 启动-01
            :ARG0 s14g
            :ARG1 (s14qi / 状况
                :mod (s14jk / 极端))
            :temporal (s14d / date-entity
                :dayperiod 清晨
                :time 5h30m)
            :aspect performance)
        :aspect performance)
    :op2 (s14bt / but-91
        :ARG1 (s14yq / 要求-01
            :ARG0 s14g
            :ARG1 (s14tk / 停课-01
                :ARG0 (s14xx / 学校
                    :mod (s14sx / 所有))
                :aspect performance)
            :aspect performance)
        :ARG2 (s14hu / 呼吁-01
            :ARG0 s14g
            :ARG1 (s14yz / 雇主)
            :ARG2 (s14cn / 参考-01
                :ARG0 s14yz
                :ARG1 (s14tq / 情况
                    :mod (s14tf / 台风))
                :purpose (s14an / 作-00
                    :ARG1 (s14ap / 安排
                        :mod (s14pf / 弹性)
                        :mod (s14wk / 工作)))
                :aspect performance)
            :mod (s14zz / 只)
            :aspect performance))
    :op3 (s14dz / 发出-01
        :ARG0 s14g
        :ARG1 (s14ld / 指引)
        :temporal (s14tm / date-entity
            :dayperiod 早上
            :time 7h)
        :mod (s14lj / 另)
        :mod (s14cw / 才)
        :aspect performance)
    :op4 (s14zy / 指-02
        :ARG0 s14ld
        :ARG1 (s14yn / 要求-01
            :polarity -
            :ARG1 (s14fx / 返回-01
                :ARG0 (s14gy / 雇员
                    :mod (s14wf / 外)
                    :subtraction (s14bm / 人员
                        :mod (s14bx / 必要)))
                :goal (s14dd / 地点
                    :mod (s14gg / 工作))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op5 (s14jd / 解释-01
        :ARG0 (s14dg / 当局)
        :ARG1 (s14ys / identity-91
            :ARG1 s14ld
            :ARG2 (s14zz / 资料
                :mod (s14bc / 补充)))
        :aspect performance)
    :op6 (s14zh / 指-02
        :ARG0 s14dg
        :ARG1 (s14xv / 行之有效-01
            :ARG0 (s14jz / 机制)
            :aspect state)
        :mod (s14yo / 又)
        :aspect performance)
    :op7 (s14hr / 回应-01
        :polarity -
        :ARG0 s14dg
        :ARG1 (s14wh / umr-unknown)
        :manner (s14zm / 正面)
        :aspect performance)
    :op8 (s14zk / 作出-01
        :polarity -
        :ARG0 s14g
        :ARG1 (s14yq3 / 要求-01
            :ARG0 s14g
            :aspect performance)
        :mod (s14yi / 一并)
        :temporal s14q
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15u / 使用-01
        :polarity -
        :ARG1 (s15sy / 系统
            :mod (s15sm / 短讯
                :mod (s15jj / 紧急))
            :ARG1-of (s15bd / 搭建-01
                :ARG2 (s15mq / monetary-quantity
                    :quant 150000000
                    :unit (s15hk / 港元))
                :aspect performance))
        :place (s15ba / 暴雨)
        :aspect performance)
    :op2 (s15sp / 说-01
        :ARG0 (s15pp / individual-person
            :name (s15pn / name :op1 "卓永兴")
            :ARG1-of (s15ho / have-org-role-91
                :ARG2 (s15gz / government-organization
                    :name (s15gn / name :op1 "政务司"))
                :ARG3 (s15fz / 副司长)))
        :quote (s15cc / 认为-01
            :ARG0 (s15w / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15rs / have-reason-91
                :ARG1 (s15nb / have-mod-91
                    :polarity -
                    :ARG1 (s15yb / 用-01
                        :ARG1 s15sy
                        :purpose (s15fx / 告知-01
                            :ARG1 (s15qq / 情况
                                :mod (s15mx / 明显)
                                :mod (s15ru / 如此))
                            :ARG2 (s15cm / 市民))
                        :aspect performance)
                    :ARG2 (s15bx / 必要)
                    :aspect state)
                :ARG2 (s15kn / 知道-01
                    :ARG0 (s15pub / 公众
                        :mod (s15sj / 所有)
                        :mod (s15qg / 清醒))
                    :ARG1 (s15xia / 下-00
                        :ARG1 (s15rn / 暴雨)
                        :aspect performance)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
        (s1c :overlap s1o)
        (s1c :overlap s1j)
        (s1c :overlap s1q)
        (document-creation-time :before s1b)
        (s1b :overlap s1f)
        (present-reference :overlap s1yu)
        (document-creation-time :before s2y)
        (s2y :after s2d)
        (s2dt :contained s2d)
        (s2d :overlap s2w)
        (document-creation-time :overlap s2cl)
        (document-creation-time :overlap s3jl)
        (document-creation-time :before s3e)
        (s3d :contained s3e)
        (s3e :overlap s3f)
        (s3e :overlap s3g)
        (document-creation-time :before s4bz)
        (s4bz :after s4rs)
        (s4pm :contained s4rs)
        (document-creation-time :overlap s4nd)
        (s4nd :overlap s4cl)
        (document-creation-time :before s5f)
        (s5f :overlap s5w)
        (document-creation-time :before s6q)
        (s6q :overlap s6t)
        (s6q :overlap s6zhi)
        (s6zhi :overlap s6sg)
        (s6zhi :overlap s6sh2)
        (s6sh2 :overlap s6sy)
        (s6dt :contained s6y)
        (document-creation-time :overlap s6y)
        (document-creation-time :overlap s6hm)
        (document-creation-time :before s7lu)
        (s7dt :contained s7lu)
        (s7lu :overlap s7cx)
        (document-creation-time :before s8ys)
        (document-creation-time :overlap s8wz)
        (s8ys :overlap s8yz)
        (s8yz :overlap s8sj)
        (document-creation-time :overlap s8kn)
        (document-creation-time :overlap s8tp)
        (document-creation-time :before s9lu)
        (s9d :contained s9lu)
        (s9lu :overlap s9cx)
        (document-creation-time :before s10b)
        (s10w :contained s10b)
        (s10b :overlap s10st)
        (s10st :overlap s10pa)
        (s10st :after s10jd)
        (document-creation-time :before s11yg)
        (s11dt :contained s11yg)
        (s11yg :overlap s11pl)
        (s11yg :overlap s11zi)
        (s11zi :overlap s11ta)
        (s11ta :overlap s11jj)
        (s11zi :overlap s11lb)
        (s11lb :overlap s11zb)
        (s11zi :overlap s11bs)
        (document-creation-time :overlap s11gx)
        (s11gx :overlap s11sj)
        (document-creation-time :before s12x)
        (s12x :overlap s12dc)
        (s12x :overlap s12ea)
        (s12ea :overlap s12yd)
        (present-reference :overlap s12yu)
        (document-creation-time :before s13sy)
        (s13sy :overlap s13tl)
        (present-reference :overlap s13yy)
        (document-creation-time :overlap s13wh)
        (document-creation-time :overlap s13wi)
        (document-creation-time :overlap s13kp)
        (document-creation-time :overlap s13kx)
        (s13sy :overlap s13yg2)
        (s13yg2 :overlap s13pz2)
        (s13yg2 :overlap s13rj)
        (document-creation-time :before s14w)
        (s14w :overlap s14q)
        (s14q :overlap s14yq)
        (s14yq :overlap s14tk)
        (s14q :overlap s14hu)
        (s14q :overlap s14cn)
        (s14q :after s14dz)
        (s14dz :overlap s14zy)
        (s14zy :overlap s14yn)
        (s14zy :overlap s14fx)
        (s14zy :overlap s14jd)
        (s14jd :overlap s14zh)
        (document-creation-time :overlap s14xv)
        (s14zh :overlap s14hr)
        (s14hr :overlap s14zk)
        (s14zk :overlap s14yq3)
        (document-creation-time :before s15u)
        (s15u :overlap s15sp)
        (s15u :overlap s15bd)
        (s15sp :overlap s15cc)
        (s15cc :overlap s15kn)
        (s15sp :overlap s15yb)
        (s15sp :overlap s15fx)
        (s15sp :overlap s15xia)
        (s15sp :overlap s15nb))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1o)
        (author :full-affirmative s1j)
        (author :full-affirmative s1q)
        (author :full-affirmative s1b)
        (author :full-affirmative s1f)
        (author :full-affirmative s1yu)
        (author :full-affirmative s2d)
        (author :full-affirmative s2y)
        (author :full-affirmative s2cl)
        (author :full-affirmative s2w)
        (author :full-affirmative s3jl)
        (author :full-affirmative s3e)
        (author :full-affirmative s3f)
        (author :full-affirmative s3g)
        (author :full-affirmative s4bz)
        (author :full-affirmative s4rs)
        (author :full-affirmative s4nd)
        (author :full-affirmative s4cl)
        (author :full-affirmative s5f)
        (author :full-affirmative s5w)
        (author :full-affirmative s6q)
        (author :full-affirmative s6t)
        (author :full-negative s6sg)
        (author :full-affirmative s6zhi)
        (author :full-affirmative s6y)
        (author :full-affirmative s6sh2)
        (author :full-affirmative s6sy)
        (author :full-affirmative s6hm)
        (author :full-affirmative s7lu)
        (author :full-affirmative s7cx)
        (author :full-affirmative s8ys)
        (author :full-affirmative s8wz)
        (author :full-affirmative s8yz)
        (author :full-affirmative s8sj)
        (author :full-affirmative s8kn)
        (author :full-affirmative s8tp)
        (author :full-affirmative s9lu)
        (author :full-affirmative s9cx)
        (author :full-affirmative s10b)
        (author :full-affirmative s10st)
        (author :full-affirmative s10pa)
        (author :full-affirmative s10jd)
        (author :full-affirmative s11yg)
        (author :full-affirmative s11pl)
        (author :full-affirmative s11zi)
        (author :full-affirmative s11ta)
        (author :full-affirmative s11jj)
        (author :full-affirmative s11lb)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bs)
        (author :full-negative s11gx)
        (author :full-affirmative s11sj)
        (author :full-affirmative s12x)
        (author :full-affirmative s12dc)
        (author :full-affirmative s12ea)
        (author :full-affirmative s12yd)
        (author :full-affirmative s12yu)
        (author :full-affirmative s13sy)
        (author :full-affirmative s13tl)
        (author :full-affirmative s13yy)
        (author :full-affirmative s13wh)
        (author :full-affirmative s13wi)
        (author :full-affirmative s13kp)
        (author :full-affirmative s13kx)
        (author :full-negative s13yg2)
        (author :full-affirmative s13pz2)
        (author :full-affirmative s13rj)
        (author :full-affirmative s14w)
        (author :full-affirmative s14q)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tk)
        (author :full-affirmative s14hu)
        (author :full-affirmative s14cn)
        (author :full-affirmative s14dz)
        (author :full-affirmative s14zy)
        (author :full-negative s14yn)
        (author :full-affirmative s14fx)
        (author :full-affirmative s14jd)
        (author :full-affirmative s14zh)
        (author :full-affirmative s14xv)
        (author :full-negative s14hr)
        (author :full-negative s14zk)
        (author :full-affirmative s14yq3)
        (author :full-negative s15u)
        (author :full-affirmative s15sp)
        (author :full-affirmative s15cc)
        (author :full-affirmative s15bd)
        (author :full-affirmative s15yb)
        (author :full-affirmative s15fx)
        (author :full-negative s15nb)
        (author :full-affirmative s15kn)
        (author :full-affirmative s15xia))
    :coref ((s1h :same-entity s2hk)
        (s1h :same-entity s12hk)
        (s1r :same-entity s2rn)
        (s1sz :same-entity s8sz)
        (s8sz :same-entity s10sz)
        (s8sz :same-entity s11sz)
        (s5t :same-entity s7tw)
        (s12g :same-entity s11gw)
        (s6zz :same-entity s14g)
        (s1g :same-entity s14dg)
        (s13gz :same-entity s15gz)
        (s1ry :same-entity s12ry)
        (s12ry :same-entity s13ry)
        (s1yu :same-event s12yu)
        (s12yu :same-event s13yy)
        (s10pa :same-event s11pl)))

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
  the gold has, you do not: 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; and :op2 形容-03; 形容-03; 形容-03 :ARG0 当局; 形容-03 :ARG1 雨势 ... (3 more)
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; and :op2 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势; 形容-01 :ARG2 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1 ... (2 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster ... (11 more)
  you have, the gold does not: and :op1 影响-01; 云带 :mod 残留; 残留; 残留 :source natural-disaster; name :op1 "风暴"; name :op2 "海葵"; 影响-01 :ARG1 各区; 各区 :place city; and :op2 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 各区; 降-03 :temporal date-entity; 降-03 :mod 普遍 ... (6 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; 重灾区 :quant 1; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; 漂浮-01 :ARG0 杂物; include-91 :ARG1 and ... (4 more)
  you have, the gold does not: and :op1 identity-91; building :mod 邻近; 邻近; building :place 地铁站; 重灾区 :quant 一; 一; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; and :op4 漂浮-01; 漂浮-01 :ARG0 include-91; include-91 :ARG1 桌椅; 漂浮-01 :aspect performance
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至; 直至 :op1 下午; 下午; and-91 :op3 需要-01 ... (2 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod 所有; 服务 :mod and; and; 服务 :place city; and :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal date-entity; date-entity; date-entity :dayperiod 下午; and :op3 需要-01; 站点 :quant 多 ... (2 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 发出-01 :temporal 内; 内; 内 :quant 2; 内 :unit 小时; 维持-01 :duration 超过-01; 超过-01 ... (2 more)
  you have, the gold does not: 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 黑色 :mod have-degree-91; 发出-01 :temporal temporal-quantity; temporal-quantity :quant 2; 维持-01 :duration more-than; more-than; more-than :op1 temporal-quantity; temporal-quantity ... (3 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班-01; 上班-01 :ARG0 上班族; 上班-01 :polarity -; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02 ... (18 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :place 港; and :op3 上班-00; 上班-00; 上班-00 :ARG0 上班族; 上班-00 :polarity -; 上班-00 :aspect performance; and :snt2 and; and :op1 指-02; government-organization :mod 机构; 医疗 :mod 公立 ... (12 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; 雨量 :frequency 每小时; 每小时; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; date-entity :time 23h00m; 23h00m; range-91 :ARG2 date-entity ... (5 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 雨量 :mod rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 小时; 小时; 录得-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-entity :time 23h ... (7 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河 :quant 1; 隔-01 :aspect state; and :op2 遭遇-01; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 人 :quant 约; 约; 约 :quant 100 ... (6 more)
  you have, the gold does not: city :mod 隔; 隔; 隔 :quant 一; 一; 隔 :mod 河; and :op2 位于-01; 位于-01 :aspect state; and :op3 遭遇-01; station :part 出入口; 浸-01 :aspect performance; and :op4 困-01; 人 :quant 100; and :op5 停驶-00; 开往-01 :ARG1 city ... (4 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 have-degree-91; 创下-01 :place 当地; 创下-01 :mod 同样; 同样; 创下-01 :aspect performance
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :aspect performance; 加大-01 :temporal 后; 后; 后 :op1 temporal-quantity; 星期五; 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect performance; 开始-01 :temporal date-entity; 开始-01 :aspect performance; 加大-01 :ARG0 city; 排洪-01 :ARG0 city; 排洪-01 :aspect performance; 加大-01 :temporal temporal-quantity
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 排洪-01 :aspect activity; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; and :op2 联络-01; 联络-01 :ARG0 government-organization; 部门 :mod 各; 各 ... (18 more)
  you have, the gold does not: 排洪-01 :aspect performance; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 官员; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 官员; 部门 :quant "各"; 联络-01 :purpose 准备-01; 准备-01 ... (16 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 雨势; 雨势 :mod 如此; 如此; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 年; have-value-91 :ARG2 rate-entity-91 ... (11 more)
  you have, the gold does not: and; and :op1 形容-01; 形容-01 :aspect performance; and :op2 提早-01; 提早-01 :ARG0 government-organization; 应对-01 :ARG0 government-organization; 应对-01 :aspect performance; 提早-01 :mod 大幅; 提早-01 :mod 难以; 难以; 提早-01 :reason 概率; 概率 :quant 0.002; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 年 ... (6 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG1 and; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 大-01 :aspect state; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (38 more)
  you have, the gold does not: 说-01 :quote and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree 非常; 大 :degree 非常; 非常; have-mod-91 :aspect state; 提及-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 它; 它 ... (51 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: 清晨; 05h30m; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01 :ARG1 安排-01; 安排-01; 安排-01 :ARG1 工作-01; 工作-01; 工作-01 :aspect process; 安排-01 :mod 弹性; 安排-01 :aspect process; identity-91 :ARG1 要求-02; 返回-01 :ARG1 地点 ... (23 more)
  you have, the gold does not: 启动-01 :ARG0 政府; 情况 :mod 台风; 参考-01 :purpose 作-01; 作-01 :ARG1 安排; 安排; 安排 :mod 工作; 工作; 工作 :mod 弹性; 呼吁-01 :mod 只; 只; 发-01 :mod 才; 才; 发-01 :temporal date-entity; date-entity :time 07h00m ... (24 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; and :op2 说-01; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 必要-01 :polarity -; 必要-01 :aspect state; have-reason-91 :ARG1 必要-01 ... (6 more)
  you have, the gold does not: monetary-quantity :quant 150000000; 使用-01 :purpose 搭建-01; and :op2 使用-01; 使用-01 :aspect performance; and :op3 说-01; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :quote have-reason-91; have-reason-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 使用-01; 使用-01 ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 形容-03(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (author :full-negative 上班-01(s6)); (author :full-affirmative 严重-01(s6)); (document-creation-time :before range-91(s7)) ... (89 more)
  you have, the gold does not: (启动-01(s1) :overlap 形容-01(s1)); (author :full-affirmative 形容-01(s1)); (document-creation-time :before 影响-01(s2)); (影响-01(s2) :overlap 降-03(s2)); (降-03(s2) :overlap 涌入-01(s2)); (date-entity(s2) :contained 降-03(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (date-entity(s4) :contained 恢复-01(s4)); (document-creation-time :overlap 需要-01(s4)); (city(s1) :same-entity city(s4)); (港铁(s2) :same-entity 港铁(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-00(s6)); (指-02(s6) :overlap 受伤-01(s6)); (受伤-01(s6) :overlap 送院-00(s6)); (document-creation-time :overlap have-mod-91(s6)); (author :full-negative 上班-00(s6)); (author :full-affirmative have-mod-91(s6)); (当局(s1) :same-entity 政府(s6)); (city(s1) :same-entity 港(s6)); (人(s6) :subset-of 人(s6)); (document-creation-time :before 录得-01(s7)) ... (100 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; and :op2 形容-03; 形容-03; 形容-03 :ARG0 当局; 形容-03 :ARG1 雨势 ... (3 more)
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; and :op2 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势; 形容-01 :ARG2 遇-01; 遇-01 :ARG0 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91 ... (3 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴 ... (9 more)
  you have, the gold does not: and :op1 have-cause-91; have-cause-91; have-cause-91 :ARG1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :mod 普遍; 降-03 :temporal date-entity; 降-03 :place 各区; city :part 各区; 降-03 :aspect performance; have-cause-91 :ARG2 影响-01; 残留-01 :source natural-disaster; name :op1 "风暴"; name :op2 "海葵" ... (7 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; 重灾区 :quant 1; identity-91 :aspect state; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; 漂浮-01 :ARG0 杂物 ... (4 more)
  you have, the gold does not: and :op1 identity-91; 邻近-00 :ARG1 building; 邻近-00; 邻近-00 :ARG2 地铁站; 邻近-00 :aspect state; 重灾区 :quant 一; 一; and :op2 淹没-01; 淹没-01 :ARG0 洪水; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; and :op4 漂浮-01; 漂浮-01 :ARG0 include-91 ... (1 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至; 直至 :op1 下午 ... (4 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :mod 所有; 服务 :mod 几乎; 服务 :place city; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal date-entity; date-entity ... (5 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG1 信号; 信号 :mod 暴雨; 信号 :mod and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; 发出-01 :temporal 内; 内; 内 :quant 2 ... (5 more)
  you have, the gold does not: 发出-01 :ARG1 and; and :op1 信号; 信号 :mod 黄色; 警告 :mod 暴雨; and :op2 信号; 信号; 信号 :mod 红色; 信号 :mod 警告; 警告; 警告 :mod 暴雨; 暴雨; and :op3 信号; 信号; 信号 :mod 黑色 ... (14 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; 指-02 :ARG0 government-organization ... (24 more)
  you have, the gold does not: 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :mod 全; 学校 :mod 港; and :op3 上班-01; 上班-01 :aspect performance; and :op4 指-02; 指-02 :ARG0 organization; organization; organization :mod 公立; organization :mod 医疗; organization :mod 机构; organization :name name ... (15 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; 每小时; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; date-entity :time 23h00m; 23h00m; range-91 :ARG2 date-entity; 午夜; range-91 :temporal date-entity; date-entity ... (2 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :mod rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 小时; 小时; 录得-01 :temporal between; between; between :op1 date-entity; date-entity :time 11h; between :op2 date-entity; and :op2 创下-01; 创下-01; 创下-01 :ARG0 雨量 ... (3 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; and :op2 遭遇-01; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 人 :quant 约; 约 :quant 100 ... (8 more)
  you have, the gold does not: and :op2 位于-01; 位于-01 :aspect state; and :op3 遭遇-01; station :part 出入口; 浸-01 :aspect performance; and :op4 困-01; 人 :quant 100; 人 :mod 约; and :op5 停驶-00; 列车 :source city; 列车 :goal 地; 地 :quant 多
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :mod temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 have-degree-91; 创下-01 :place 当地; 创下-01 :mod 同样; 同样; 创下-01 :aspect performance
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; and :op2 加大-01; 流量 :aspect performance; 加大-01 :temporal 后; 后; 后 :op1 temporal-quantity; 星期五; 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 开始-01 :temporal date-entity; date-entity :time 0h15m; 开始-01 :aspect performance; consecutive :op2 加大-01; 加大-01 :ARG0 city; 排洪-01 :ARG0 city ... (2 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; 23h44m; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :temporal 提早-01; 提早-01; 提早-01 :ARG2 temporal-quantity; and :op2 联络-01; 联络-01 :ARG0 government-organization; 联络-01 :ARG2 准备-02 ... (23 more)
  you have, the gold does not: date-entity :time 0h; 指-02 :ARG1 提早-00; 提早-00; 提早-00 :ARG1 接获-01; 接获-01 :ARG0 官员; 提早-00 :extent temporal-quantity; 提早-00 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 官员; 联络-01 :purpose 作准备-00; 作准备-00; 作准备-00 :ARG1 部门; 作准备-00 :aspect performance ... (16 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: city :possessor 雨势; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 年; have-value-91 :ARG2 rate-entity-91; rate-entity-91 ... (17 more)
  you have, the gold does not: and; and :op1 形容-01; 雨势 :possessor city; 遇-01 :ARG0 雨势; 形容-01 :aspect performance; and :op2 达到-01; 达到-01 :ARG0 概率; 概率 :quant percentage-entity; percentage-entity; percentage-entity :value 0.2; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 年; 达到-01 :aspect performance; and :op3 提早-00 ... (8 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG1 and; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 大-01 :aspect state; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person ... (41 more)
  you have, the gold does not: 说-01 :quote and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree 非常; have-mod-91 :topic 大雨; 大雨 :quant 这; 这; 大雨 :unit 场; 场; have-mod-91 :aspect state; 遇-01 :ARG0 它 ... (45 more)
Sentence 14: your graph is missing or cannot be read.
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 告知-01 :aspect performance; 必要-01 :polarity -; 必要-01 :aspect state ... (5 more)
  you have, the gold does not: 搭建-01 :ARG2 monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :place 暴雨; 说-01 :quote 认为-01; 认为-01 :ARG1 have-reason-91; have-reason-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :polarity -; have-mod-91 :ARG1 用-01; 用-01; 用-01 :ARG1 系统; 用-01 :purpose 告知-01; 情况 :mod 如此; 用-01 :aspect performance ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (document-creation-time :before 指-02(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)) ... (122 more)
  you have, the gold does not: (重创-01(s1) :overlap 浸-01(s1)); (重创-01(s1) :overlap 倾泻-01(s1)); (document-creation-time :before 启动-01(s1)); (启动-01(s1) :overlap 形容-01(s1)); (author :full-affirmative 形容-01(s1)); (document-creation-time :before 影响-01(s2)); (影响-01(s2) :after 降-03(s2)); (date-entity(s2) :contained 降-03(s2)); (降-03(s2) :overlap 涌入-01(s2)); (document-creation-time :overlap 残留-01(s2)); (author :full-affirmative 降-03(s2)); (author :full-affirmative 残留-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap 邻近-00(s3)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (author :full-affirmative 邻近-00(s3)); (document-creation-time :before 暂停-01(s4)); (date-entity(s4) :contained 恢复-01(s4)); (document-creation-time :overlap 需要-01(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 指-02(s6)); (指-02(s6) :overlap 上班-01(s6)); (指-02(s6) :overlap 受伤-01(s6)); (受伤-01(s6) :overlap 送院-00(s6)) ... (106 more)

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
