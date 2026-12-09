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

- Look up every predicate in PropBank (zh) before you choose a sense. Do not invent `-00` when a frame exists: 废除-01, 执政-01, 区分-01, 同-01, 恪守-01, 达到-01 and 引发-01 all exist. When a predicate has a frame, use its numbered `:ARGn` roles. Never put `:actor`, `:theme` or `:undergoer` on it. Use participant roles only for a word with no PropBank entry (`-00`), and for circumstances (`:temporal`, `:place`, `:manner`, ...). If the lemma has several senses and nothing decides between them, prefer `-01`.
- Concepts follow the token boundaries of the input. One spaced token is one concept: write 贞孝 and 节烈 as two `:mod` nodes, 极端 as a `:mod` of 情况, 扶手 as a `:mod` of 电梯, 地下 as a `:mod` of 底层. Do not glue tokens into one concept (no 极端情况, 五百年一遇, 几乎所有). A token that is already written as one word stays one concept (贞孝节烈, 节孝祠, 下定决心).
- Every lexical modifier is its own node with a variable, e.g. `:mod (x / 普遍)`. Never write a bare Chinese word as an attribute value (`:degree 非常` and `:mod 仍` are wrong).
  - Degree words (非常, 很, 十分, 更) become `:degree (x / 非常)` nodes.
  - Superlatives use `have-degree-91`: 最高 = `:ARG1-of (h / have-degree-91 :ARG2 (高) :ARG3 (最))`.
- Keep the adverbs and modal words of the sentence as `:mod` nodes. The gold keeps 亦, 仍, 又, 也, 还, 都, 均, 同样, 已经, 只, 相继, 其实, 必须, 才能, 无法, 只能, 不得不, 可 (必须 and 无法 are not turned into modal strength). "X 后" is `:temporal X` with X carrying `:mod (后)`. "直至 X" is `(直至 :op1 X)`.
- For a numeral with a classifier, write the numeral word as `:quant` and the classifier as `:unit`. Examples: 一种 = `:quant (一) :unit (种)`; 一座 = `:quant (一) :unit (座)`; 一位 = `:quant (一) :unit (位)`; 这座 = `:quant (这) :unit (座)`; 每个 = `:quant (每) :unit (个)`; 10 座 = `:quant 10 :unit (座)`. Arabic digits stay numbers.
- 是 / 为 between two nominals is `identity-91`. This includes "X 为 Y 的一种" (ARG2 = Y with `:quant 一 :unit 种`) and "…是…其中一种": do not use `include-91` for these. 包括 is the verb 包括-01, not `include-91`. "如 …" (for example) is `(have-example-91 :ARG1 (implicit-predicate) :ARG2 <event>)`.
- 因为/由于 X，所以 Y (also "由于 X 而 Y") is `(have-cause-91 :ARG1 Y :ARG2 X)` at the top. Do not put `:cause` on Y. A causal noun phrase like "因为…制度而衍生的产物" in a copula sentence becomes `identity-91 :cause (制度 …)`.
- Contrast:
  - 但 / 但是 / 虽然…但 is `but-91` (`:ARG1` main, `:ARG2` contrastive clause), not `and-but`.
  - 而 / 则 contrasting two parallel clauses is `and-contrast`.
  - 然后 / 于是 / 最后 sequences are `consecutive`.
- A line with two sentences (two 。) gets top `and` with `:snt1` / `:snt2` children, not `multi-sentence`.
- Negated predicates:
  - 不同 / 有不同 = `同-01 :polarity -`.
  - 无需上班 = `上班-01 :polarity -`.
  - 没有/并未 + V = V `:polarity -`.
  - In the modal list, a negated event gets `full-negative`.
- Named entities:
  - A named human is `individual-person` (廖黄氏, 徐世昌, 黄绶, 陈国基, 卓永兴).
  - 维基新闻 / 厦门晚报 are `newspaper`; 港府 and 政务司 are `government-organization`.
  - Typhoons and storms (苏拉, 海葵) are `natural-disaster`; 圣诞 and 元旦 are `festival`.
  - Office: `:ARG1-of (have-org-role-92 :ARG2 org :ARG3 title)`. The holder is ARG1, never ARG0.
- Pronouns (他, 其, 我们, 它) stay as their own nodes, e.g. `(x / 他 :refer-person 3rd :refer-number singular)`, or `person` with `:refer-person` for 我 / 我们. Do not replace them with a re-entrancy to the named antecedent.
- Possession: use `:possessor`, never `:poss` (`:poss` is not a UMR role). The gold writes the possessor under the possessed noun as `:possessor-of`, e.g. 女子的自由 = `(自由 :possessor-of (女子))`, 妇女贞操和孝义 = `(and … :possessor-of (妇女))`.
- Historical periods modifying a noun or event (古代, 封建, 清代, 封建时代) are written `:era` in the gold: 产物 `:era` 古代, 当局 `:era` 清代, 看重-01 `:era` 时代.
- Date entities:
  - Times go in the form `:time 23h44m`, `05h30m`, `00h15m`. Never write `23:44` or `0:15`: the colon breaks the graph.
  - Weekday and day period stay in Chinese: `:weekday 星期五 :dayperiod 下午`.
  - Convert a Republican-era year only if asked. Otherwise write it the way the gold did: `民国` with `:year 十三 :month 十一`.
- Aspect:
  - Completed bounded events, including construction and mass construction (兴建, 束缚 as a fact), are `performance`, not `activity`.
  - 是 / identity and lasting properties are `state`.
  - Habits (常用) are `habitual`.
- Document-level temporal triples:
  - A past event is `(document-creation-time :before X)`. `(document-creation-time :after X)` would put X in the future, so never use `:after` for the past.
  - Generic present facts are `(document-creation-time :overlap X)`.
  - Give every event a temporal parent, preferring DCT for main events. Relate subordinate events to their main event.
- Document-level modal triples:
  - The gold usually hangs events in reported speech directly under `author :full-affirmative` (or `:full-negative`), not under the speech verb.
  - For direct quotes (“…”) after 说 / 表示, the content node may carry `:quote` back to the speech verb, as in doc 3 sentence 13.
- Coreference goes only in the document-level `:coref` list. Never write `:subset-of` or `:same-entity` inside a sentence graph. Link a repeated entity (牌坊, 制度, 暴雨, a person) to its first mention.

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
            :era (s1g / 古代)
            :place (s1z / country
                :name (s1n / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m1 / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2y / 衍生-01
            :aspect performance))
    :cause (s2s / 制度
        :mod (s2m3 / 贞节)
        :mod (s2m4 / 旌表)
        :place (s2sh / 社会
            :mod (s2m5 / 封建)
            :mod (s2z / country
                :name (s2n / name :op1 "中国"))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m1 / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :actor (s3f / 女性)
                    :mod (s3a2 / and
                        :op1 (s3m3 / 守节)
                        :op2 (s3m4 / 守孝)))
                :aspect performance))
        :mod (s3m5 / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :mod (s3z / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3g / 贞操)
            :op2 (s3h / 孝义)
            :possessor-of (s3w / 妇女))
        :era (s3e / 封建时代)
        :degree (s3d / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4c / have-cause-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m1 / 贞孝节烈))
        :ARG2 (s4a / and
            :op1 (s4p1 / 牌坊 :mod (s4m2 / 贞节))
            :op2 (s4p2 / 牌坊 :mod (s4m3 / 贞寿))
            :op3 (s4p3 / 牌坊 :mod (s4m4 / 贞烈))
            :op4 (s4p4 / 牌坊 :mod (s4m5 / 节孝))
            :op5 (s4p5 / 牌坊 :mod (s4m6 / 节烈))
            :mod (s4m7 / 等))
        :mod (s4m8 / 亦)
        :mod (s4m9 / 会)
        :aspect performance)
    :ARG2 (s4t / 同-01
        :polarity -
        :ARG1 (s4s / 事迹
            :mod (s4m10 / 生平)
            :possessor-of (s4r / 人士
                :quant (s4q / 每)
                :unit (s4u / 个)
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)))
        :mod (s4m11 / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and-contrast
    :op1 (s5b / but-91
        :ARG1 (s5e / 存在-01
            :ARG1 (s5s / 制度
                :mod (s5m1 / 旌表)
                :mod (s5m2 / 贞节))
            :temporal (s5q / 秦代
                :mod (s5m3 / 早于))
            :mod (s5m4 / 就)
            :mod (s5m5 / 已经)
            :aspect state)
        :ARG2 (s5z / 追溯-02
            :ARG0 (s5j / 记载
                :topic (s5p / 牌坊
                    :mod (s5m6 / 贞孝)
                    :mod (s5m7 / 节烈))
                :ARG1-of (s5h / have-degree-91
                    :ARG2 (s5o / 早)
                    :ARG3 (s5u / 最)))
            :ARG1 (s5r / 明代)
            :mod (s5m8 / 则)
            :aspect state))
    :op2 (s5g / 保证-01
        :ARG0 (s5f / 法制)
        :ARG1 (s5p2 / 牌坊
            :mod (s5m9 / 贞孝)
            :mod (s5m10 / 节烈))
        :temporal (s5n / 明代年间)
        :mod (s5m11 / 亦)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m1 / 贞孝节烈))
    :temporal (s6t / 二代
        :mod (s6m2 / 明清))
    :place (s6l / 各地
        :place (s6z / country
            :name (s6n / name :op1 "中国")))
    :manner (s6m / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod (s7m1 / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m2 / 贞孝)
                :mod (s7m3 / 节烈))
            :aspect performance)
        :aspect performance)
    :ARG2 (s7m / 方法
        :quant (s7q / 一)
        :unit (s7u / 种)
        :mod (s7m4 / 其中)
        :part-of (s7m5 / 方法
            :quant (s7q2 / 三)
            :unit (s7u2 / 种)
            :purpose (s7b2 / 表扬-01
                :ARG0 (s7c / 朝廷)
                :ARG1 (s7s / 旌表
                    :mod (s7m6 / 贞节))
                :aspect performance)))
    :era (s7e / 清代)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c1 / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8g / 当局
            :era (s8e / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8l / 各地
            :place (s8z / country
                :name (s8n / name :op1 "中国")))
        :mod (s8m1 / 最后)
        :aspect performance)
    :ARG2 (s8c2 / have-cause-91
        :ARG1 (s8d / 达到-01
            :polarity -
            :ARG0 s8g
            :ARG1 (s8x / 效果
                :mod (s8m2 / 彰显)
                :mod (s8m3 / 守节)
                :mod (s8m4 / 守孝))
            :aspect state)
        :ARG2 (s8y / 有限
            :ARG1 (s8h / 数目
                :mod (s8b / 拨发
                    :mod (s8k / 建
                        :ARG1 (s8p / 牌坊)))
                :possessor-of (s8q / 银两))
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9m1 / 北洋))
    :ARG1 (s9x / 旌表
        :mod (s9m2 / 贞节))
    :mod (s9m3 / 仍)
    :temporal (s9j / 建立-01
        :ARG1 (s9z / country
            :name (s9n / name :op1 "中华民国"))
        :mod (s9m4 / 后)
        :aspect performance)
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10c / 冲击-01
    :ARG0 (s10a / and
        :op1 (s10g2 / 解放
            :mod (s10f2 / 女性))
        :op2 (s10p / 平等
            :mod (s10m1 / 男女))
        :mod (s10d / 倡议)
        :ARG1-of (s10i / 引发-01
            :ARG0 (s10y2 / 运动
                :mod (s10m2 / 新文化))
            :aspect performance))
    :ARG1 (s10f / 风俗习惯
        :ARG0-of (s10y / 要求-01
            :ARG1 (s10g / 恪守-01
                :ARG0 (s10w / 女性)
                :ARG1 (s10x / 贞节)
                :aspect state)
            :aspect state))
    :temporal (s10t / 不久)
    :mod (s10m3 / 即)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11x / 旌表
        :mod (s11m1 / 贞节))
    :temporal (s11z / 执政-01
        :ARG0 s11g
        :mod (s11m2 / 后)
        :aspect performance)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12o / government-organization
        :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
    :ARG1 (s12p / 牌坊
        :quant (s12q / 一)
        :unit (s12u / 座)
        :mod (s12m1 / 贞孝)
        :mod (s12m2 / 节烈)
        :mod (s12m3 / 现存)
        :place (s12c / country
            :name (s12cn / name :op1 "中国"))
        :ARG1-of (s12k2 / 考证-01
            :ARG2 (s12s / 时间)
            :mod (s12m4 / 可)
            :aspect state)
        :ARG1-of (s12h / have-degree-91
            :ARG2 (s12l / 最后)
            :ARG3 (s12z / 最)))
    :manner (s12k / 考查-01
        :ARG0 s12o
        :aspect performance)
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13m1 / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13c / 村民
            :mod (s13m2 / 当地))
        :ARG1 s13p
        :affectee (s13l / individual-person
            :name (s13n3 / name :op1 "廖黄氏")
            :mod (s13g / 寡妇
                :mod (s13m3 / 守节)))
        :temporal (s13d / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14p / 放-01
        :ARG1 (s14h / 石匾)
        :place (s14b / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant (s14q / 四)
            :mod (s14s / string-entity :value "节励松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14m1 / 大)
                            :ord (s14r / 第二任))))
                :aspect performance))
        :ARG2 (s14h2 / 石匾)
        :mod (s14m2 / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15t / 同-01
        :polarity -
        :ARG1 (s15f / 形式
            :mod (s15m1 / 建筑))
        :cause (s15r / 地区
            :quant (s15q / 各))
        :degree (s15d / 略)
        :aspect state)
    :ARG2 (s15a / and-contrast
        :op1 (s15i1 / identity-91
            :ARG1 s15f
            :ARG2 (s15x / 形式
                :mod (s15m2 / 牌楼))
            :mod (s15m3 / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15y / 形式
                :mod (s15m4 / 墓碑))
            :mod (s15m5 / 则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant (s16q / 四)
            :mod (s16m1 / 大)
            :mod (s16m2 / 上面)
            :mod (s16m3 / 常用))
        :ARG2 (s16s / string-entity
            :value "钦旌节孝"
            :mod (s16m4 / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16t / 事迹
                :mod (s16m5 / 节妇)
                :mod (s16m6 / 资料))
            :place (s16l / 其下)
            :mod (s16m7 / 可能)
            :aspect state)
        :op2 (s16f / 附-01
            :ARG1 (s16d / and
                :op1 (s16d1 / 对联)
                :op2 (s16d2 / 诗句)
                :mod (s16m8 / 相关))
            :place (s16c / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17x / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17m1 / 贞孝节烈))
        :mod (s17m2 / 才能)
        :aspect performance)
    :ARG2 (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17z / 准许-01
            :ARG0 (s17g / 官方)
            :aspect performance)
        :mod (s17m3 / 必须)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18c / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18m1 / 地方))
        :ARG1 (s18p / 程序
            :mod (s18m2 / 建造))
        :aspect state)
    :op2 (s18n / consecutive
        :op1 (s18b / 报告-01
            :ARG0 s18g
            :ARG2 (s18d / 督抚
                :mod (s18m3 / 直省))
            :temporal (s18s / 查访-01
                :ARG0 s18g
                :mod (s18m4 / 后)
                :aspect performance)
            :aspect performance)
        :op2 (s18q / 奏请-01
            :ARG0 s18g
            :ARG1 (s18x / 旌表)
            :temporal (s18u / 上报-01
                :ARG0 s18g
                :ARG2 (s18l / 礼部)
                :aspect performance)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19c / and
            :op1 (s19j / 建-01
                :ARG0 (s19r / and
                    :op1 (s19b2 / 人
                        :ARG1-of (s19b / 褒扬-01
                            :aspect performance)
                        :mod (s19m1 / 贞节旌表))
                    :op2 (s19k / 家属
                        :possessor s19b2)
                    :op3 (s19t / 同乡
                        :possessor s19b2))
                :ARG1 (s19f / 坊)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19r
                :ARG1 (s19e / 碑)
                :aspect performance))
        :temporal (s19s / 时期
            :mod (s19m2 / 北洋)
            :mod (s19m3 / 政府))
        :aspect performance)
    :op2 (s19z / 撰-01
        :ARG0 (s19o / 官员
            :mod (s19m4 / 地方))
        :ARG1 (s19i / 碑文)
        :manner (s19q / 亲)
        :mod (s19m5 / 亦)
        :mod (s19m6 / 会)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20e / have-example-91
    :ARG1 (s20p / implicit-predicate)
    :ARG2 (s20z / 撰写-01
        :ARG0 (s20h / individual-person
            :name (s20n / name :op1 "黄绶")
            :ARG1-of (s20o / have-org-role-92
                :ARG2 (s20j / government-organization
                    :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20c / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20x / individual-person
            :name (s20n3 / name :op1 "牛萧福贞")
            :mod (s20w / 寡妇
                :ARG1-of (s20s / 惨死-00
                    :place (s20l / city
                        :name (s20n4 / name :op1 "成都"))
                    :aspect performance)))
        :temporal (s20d / date-entity
            :era (s20er / 民国)
            :year 十三
            :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21l / 地区
            :name (s21n / name :op1 "台金"))
        :ARG2 (s21p / 牌坊
            :quant (s21q / at-least :op1 10)
            :unit (s21u / 座)
            :mod (s21m1 / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21r / 列为-01
        :ARG1 (s21f / building
            :name (s21n2 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n3 / name :op1 "金门" :op2 "县"))
                :aspect state)
            :mod (s21m3 / 其中))
        :ARG2 (s21g / 古迹
            :mod (s21m4 / 国定))
        :degree (s21d / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG1 (s22p / 牌坊
        :mod (s22m1 / 其他)
        :mod (s22m2 / 有名)
        :mod (s22m3 / 贞孝)
        :mod (s22m4 / 节烈))
    :ARG2 (s22a / and
        :op1 (s22f1 / building
            :name (s22n1 / name :op1 "林氏" :op2 "贞孝坊")
            :ARG1-of (s22w1 / 位于-01
                :ARG1 (s22c1 / city-district
                    :name (s22n2 / name :op1 "台中市" :op2 "大甲区"))
                :aspect state))
        :op2 (s22f2 / building
            :name (s22n3 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG1-of (s22w2 / 位于-01
                :ARG1 (s22c2 / park
                    :name (s22n4 / name :op1 "台北市" :op2 "二二八" :op3 "和平" :op4 "纪念" :op5 "公园"))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23b / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23n1 / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23a / and-contrast
        :op1 (s23e1 / exist-91
            :ARG1 (s23c / city
                :name (s23n2 / name :op1 "福建省" :op2 "厦门市"))
            :ARG2 (s23p / 牌坊
                :quant 11
                :unit (s23u / 座)
                :mod (s23m1 / 贞孝)
                :mod (s23m2 / 节烈)
                :mod (s23m3 / 总共))
            :temporal (s23t / 现在)
            :mod (s23m4 / 还)
            :aspect state)
        :op2 (s23e2 / exist-91
            :ARG1 (s23h / province
                :name (s23n3 / name :op1 "湖南省"))
            :ARG2 (s23p2 / 牌坊
                :quant (s23q / at-least :op1 1)
                :unit (s23u2 / 座))
            :mod (s23m5 / 则)
            :aspect state))
    :temporal (s23d / date-entity :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s0 / 社会
        :mod (s24m1 / 现代)
        :mod (s24m2 / 普遍))
    :ARG1 (s24a / and
        :op1 (s24s / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24m3 / 贞节))
            :ARG1 (s24z / 自由
                :possessor-of (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24f / 社会
                    :mod (s24m4 / 封建)))
            :aspect state))
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x0 / 学者
        :mod (s25m1 / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25t / 工具
                :purpose (s25x / 炫耀-01
                    :ARG0 (s25d / 人家
                        :mod (s25m2 / 大户)
                        :mod (s25m3 / 富有))
                    :ARG1 (s25h / 地位
                        :mod (s25m4 / 显赫)
                        :possessor (s25q / 其
                            :refer-person 3rd
                            :refer-number singular))
                    :aspect activity))
            :mod (s25m5 / 其实)
            :aspect state)
        :op2 (s25g / 关怀-01
            :polarity -
            :ARG0 s25p
            :ARG1 (s25w / 妇女
                :mod (s25m6 / 守节))
            :mod (s25m7 / 真正)
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3c)
               (s3c :overlap s3i)
               (s3c :overlap s3k)
               (s3i :overlap s3b)
               (document-creation-time :overlap s4c)
               (s4c :overlap s4d)
               (s4c :overlap s4t)
               (document-creation-time :before s5e)
               (document-creation-time :before s5z)
               (document-creation-time :before s5g)
               (document-creation-time :before s6x)
               (document-creation-time :before s7i)
               (s7i :overlap s7b)
               (s7b :before s7x)
               (document-creation-time :before s8s)
               (s8s :after s8d)
               (document-creation-time :before s9s)
               (s9j :before s9s)
               (document-creation-time :before s10c)
               (document-creation-time :before s11f)
               (s11z :before s11f)
               (document-creation-time :before s12f)
               (s12k :before s12f)
               (document-creation-time :before s13w)
               (document-creation-time :before s13j)
               (document-creation-time :before s14p)
               (document-creation-time :before s14k)
               (s14t :before s14k)
               (document-creation-time :overlap s15b)
               (s15b :overlap s15t)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16f)
               (document-creation-time :overlap s17h)
               (s17d :before s17x)
               (document-creation-time :before s18c)
               (s18s :before s18b)
               (s18b :before s18q)
               (s18u :before s18q)
               (document-creation-time :before s19y)
               (s19y :before s19j)
               (s19y :before s19l)
               (document-creation-time :before s19z)
               (document-creation-time :before s20z)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21r)
               (document-creation-time :overlap s22b)
               (document-creation-time :before s23b)
               (document-creation-time :overlap s23e1)
               (document-creation-time :overlap s23e2)
               (document-creation-time :overlap s24r)
               (s24r :overlap s24s)
               (s24r :overlap s24i)
               (document-creation-time :overlap s25r)
               (s25r :overlap s25i)
               (s25r :overlap s25g))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2y)
            (author :full-affirmative s3c)
            (author :full-affirmative s3k)
            (author :full-affirmative s3b)
            (author :full-affirmative s4d)
            (author :full-negative s4t)
            (author :full-affirmative s4b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5z)
            (author :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7b2)
            (author :full-affirmative s8s)
            (author :full-negative s8d)
            (author :full-affirmative s8y)
            (author :full-affirmative s9s)
            (author :full-affirmative s9j)
            (author :full-affirmative s10c)
            (author :full-affirmative s10y)
            (author :full-affirmative s10g)
            (author :full-affirmative s10i)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12k2)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14p)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-negative s15t)
            (author :full-affirmative s15i1)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :partial-affirmative s16j)
            (author :full-affirmative s16f)
            (author :full-affirmative s17h)
            (author :full-affirmative s17x)
            (author :full-affirmative s17d)
            (author :full-affirmative s17z)
            (author :full-affirmative s18c)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s18s)
            (author :full-affirmative s18u)
            (author :full-affirmative s19y)
            (author :full-affirmative s19j)
            (author :full-affirmative s19l)
            (author :full-affirmative s19z)
            (author :full-affirmative s19b)
            (author :full-affirmative s20z)
            (author :full-affirmative s20s)
            (author :full-affirmative s21e)
            (author :full-affirmative s21r)
            (author :full-affirmative s21w)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w1)
            (author :full-affirmative s22w2)
            (author :full-affirmative s23b)
            (author :full-affirmative s23e1)
            (author :full-affirmative s23e2)
            (author :full-affirmative s24r)
            (author :full-affirmative s24s)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-negative s25g)
            (author :full-affirmative s25x))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s17p)
            (s13p :same-entity s14b)
            (s14h :same-entity s14h2)
            (s24p :same-entity s25p)
            (s12p :subset-of s1p)
            (s21p :subset-of s1p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1m1 / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1q / 牌坊
            :quant (s1u / 一)
            :unit (s1u2 / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :era (s1e / 古代)
            :place (s1z / country
                :name (s1n / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2a / 贞孝)
        :mod (s2b / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 s2s
            :aspect performance))
    :cause (s2s / 制度
        :mod (s2m1 / 贞节)
        :mod (s2m2 / 旌表)
        :possessor (s2w / 社会
            :era (s2e / 封建)
            :place (s2z / country
                :name (s2n / name :op1 "中国"))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3a / 贞孝)
            :mod (s3b / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3x / 表扬-01
                :ARG1 (s3y / 行为
                    :mod (s3y1 / 守节)
                    :mod (s3y2 / 守孝)
                    :actor (s3f / 女性))
                :aspect habitual))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3c / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3d / and
            :op1 (s3e / 贞操)
            :op2 (s3g / 孝义)
            :possessor-of (s3w / 妇女))
        :temporal (s3t / 时代
            :mod (s3m / 封建))
        :degree (s3dg / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4a / 贞孝节烈))
        :ARG2 (s4l / 牌坊
            :mod (s4m / and
                :op1 (s4m1 / 贞节)
                :op2 (s4m2 / 贞寿)
                :op3 (s4m3 / 贞烈)
                :op4 (s4m4 / 节孝)
                :op5 (s4m5 / 节烈))
            :mod (s4d / 等))
        :mod (s4y / 亦)
        :mod (s4hu / 会)
        :aspect habitual)
    :ARG2 (s4t / 同-01
        :polarity -
        :ARG1 (s4s / 事迹
            :mod (s4sh / 生平)
            :possessor (s4r / 人士
                :quant (s4k / 每)
                :unit (s4k2 / 个)
                :ARG1-of (s4e / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5z1 / 旌表)
            :mod (s5z2 / 贞节))
        :temporal (s5q / 秦代
            :mod (s5q1 / 早于))
        :mod (s5m1 / 就)
        :mod (s5m2 / 已经)
        :aspect state)
    :ARG2 (s5c / and-contrast
        :op1 (s5t / 追溯-02
            :ARG0 (s5j / 记载
                :topic (s5p / 牌坊
                    :mod (s5p1 / 贞孝)
                    :mod (s5p2 / 节烈))
                :ARG1-of (s5h / have-degree-91
                    :ARG2 (s5h1 / 早)
                    :ARG3 (s5h2 / 最)))
            :ARG1 (s5d / 明代)
            :mod (s5m3 / 则)
            :aspect state)
        :op2 (s5g / 保证-01
            :ARG0 (s5f / 法制)
            :ARG1 s5p
            :mod (s5y / 亦)
            :mod (s5de / 得到)
            :temporal (s5n / 年间
                :mod (s5n1 / 明代))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6a / 贞孝节烈))
    :temporal (s6t / 代
        :mod (s6t1 / 明清)
        :quant (s6t2 / 二))
    :place (s6d / 各地
        :part-of (s6c / country
            :name (s6n / name :op1 "中国")))
    :manner (s6m / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod (s7g1 / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7c / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7p1 / 贞孝)
                :mod (s7p2 / 节烈))
            :aspect performance)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7f / 方法
        :quant (s7f1 / 一)
        :unit (s7f2 / 种)
        :mod (s7f3 / 其中)
        :part-of (s7m / 方法
            :quant (s7m1 / 三)
            :unit (s7m2 / 种)
            :mod (s7e / 表扬-01
                :ARG0 (s7ch / 朝廷)
                :ARG1 (s7x / 旌表
                    :mod (s7x1 / 贞节))
                :aspect habitual)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8g / 当局
            :era (s8e / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8d1 / 各地
            :part-of (s8c / country
                :name (s8n / name :op1 "中国")))
        :mod (s8l / 最后)
        :aspect performance)
    :ARG2 (s8d / 达不到-00
        :actor s8g
        :theme (s8x / 效果
            :mod (s8f / 彰显-01
                :ARG1 (s8k / and
                    :op1 (s8k1 / 守节)
                    :op2 (s8k2 / 守孝))
                :aspect state))
        :cause (s8y / 数目
            :mod (s8y1 / 有限)
            :possessor (s8z / 银两
                :ARG1-of (s8a / 拨发-01
                    :purpose (s8b / 建-01
                        :ARG1 (s8p / 牌坊)
                        :aspect performance)
                    :aspect performance)))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9x / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9r / 旌表
        :mod (s9r1 / 贞节))
    :mod (s9m / 仍)
    :temporal (s9e / 建立-01
        :ARG1 (s9c / country
            :name (s9n2 / name :op1 "中华民国"))
        :mod (s9h / 后)
        :aspect performance)
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10c / 冲击-01
        :ARG0 (s10q / 倡议
            :mod (s10a / and
                :op1 (s10a1 / 解放
                    :mod (s10a2 / 女性))
                :op2 (s10a3 / 平等
                    :mod (s10a4 / 男女)))
            :ARG1-of (s10v / 引发-01
                :ARG0 (s10y / 运动
                    :mod (s10y1 / 新文化))
                :aspect performance))
        :ARG1 (s10f / 习惯
            :mod (s10f1 / 风俗)
            :ARG0-of (s10k / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10r / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10z / 贞节)
                    :aspect activity)
                :aspect state))
        :temporal (s10t / 不久)
        :mod (s10m / 即)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11r / 旌表
        :mod (s11r1 / 贞节))
    :temporal (s11e / 执政-01
        :ARG0 s11g
        :mod (s11h / 后)
        :aspect state)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
        :ARG1 (s12p / 牌坊
            :mod (s12p1 / 贞孝)
            :mod (s12p2 / 节烈)
            :quant (s12q / 一)
            :unit (s12u / 座)
            :mod (s12m / 现存)
            :place (s12c / country
                :name (s12cn / name :op1 "中国"))
            :ARG1-of (s12h / have-degree-91
                :ARG2 (s12h1 / 后)
                :ARG3 (s12h2 / 最))
            :ARG1-of (s12z / 考证-00
                :mod (s12ke / 可)
                :theme (s12s / 时间)
                :aspect state))
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 s12p
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015))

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
                    :mod (s13g / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13h / individual-person
            :name (s13n3 / name :op1 "廖黄氏")
            :mod (s13i / 寡妇
                :mod (s13k / 守节)))
        :temporal (s13t / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14f / 放-01
        :ARG1 (s14h / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14l / 刻-01
        :ARG1 (s14z / 四字
            :mod (s14s / string-entity
                :value "节励松筠")
            :ARG1-of (s14y / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14da / 大)
                            :quant (s14db / 第二)
                            :unit (s14dc / 任))))
                :aspect performance))
        :ARG2 s14h
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 同-01
        :polarity -
        :ARG1 (s15f / 形式
            :mod (s15f1 / 建筑))
        :cause (s15r / 地区
            :mod (s15r1 / 各))
        :mod (s15m / 略)
        :aspect state)
    :ARG2 (s15c / and-contrast
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15g / 形式
                :mod (s15g1 / 牌楼))
            :mod (s15y / 一般)
            :aspect state)
        :op2 (s15j / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15o / 形式
                :mod (s15o1 / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant (s16q / 四)
            :mod (s16d / 大)
            :place (s16u / 上面)
            :ARG1-of (s16c / 常用-00
                :aspect habitual))
        :ARG2 (s16s / string-entity
            :value "钦旌节孝"
            :mod (s16e / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16k / 事迹
                :mod (s16k1 / 资料)
                :mod (s16k2 / 相)
                :possessor (s16k3 / 节妇))
            :place (s16w / 其下)
            :mod (s16m / 可能)
            :aspect state)
        :op2 (s16l / 附-00
            :undergoer (s16r / 诗句
                :mod (s16r1 / 对联)
                :mod (s16r2 / 相关))
            :place (s16x / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17x / 兴建-01
    :ARG1 (s17p / 牌坊
        :mod (s17a / 贞孝节烈))
    :condition (s17z / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1 s17p
        :mod (s17d / 得到)
        :aspect performance)
    :mod (s17m1 / 必须)
    :mod (s17m2 / 才能)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18z / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18g1 / 地方))
        :ARG1 (s18p / 程序
            :mod (s18p1 / 建造))
        :aspect state)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18d / 督抚
            :mod (s18d1 / 直省))
        :temporal (s18e / 查访-00
            :mod (s18h / 后)
            :aspect performance)
        :aspect performance)
    :op3 (s18q / 奏请-00
        :actor s18g
        :theme (s18r / 旌表)
        :temporal (s18u / 上报-00
            :goal (s18l / government-organization
                :name (s18n / name :op1 "礼部"))
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19p / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19e / and
            :op1 (s19r1 / 人
                :mod (s19z1 / 贞节)
                :mod (s19z2 / 旌表)
                :ARG1-of (s19r / 褒扬-00
                    :aspect performance))
            :op2 (s19f / 家属)
            :op3 (s19t / 同乡))
        :ARG2 (s19m / and
            :op1 (s19j / 建-01
                :ARG0 s19e
                :ARG1 (s19k / 坊)
                :affectee (s19o / 其
                    :refer-person 3rd)
                :aspect performance)
            :op2 (s19l / 立-00
                :actor s19e
                :undergoer (s19b / 碑)
                :aspect performance))
        :temporal (s19s / 时期
            :mod (s19n / government-organization
                :name (s19n1 / name :op1 "北洋" :op2 "政府")))
        :aspect performance)
    :op2 (s19w / 撰-00
        :actor (s19x / 官员
            :mod (s19x1 / 地方))
        :undergoer (s19c / 碑文)
        :mod (s19y / 亦)
        :mod (s19h / 会)
        :mod (s19q / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20x / have-example-91
    :ARG1 (s20i / implicit-predicate)
    :ARG2 (s20w / 撰写-01
        :ARG0 (s20h / individual-person
            :name (s20n / name :op1 "黄绶")
            :ARG1-of (s20r / have-org-role-92
                :ARG2 (s20o / government-organization
                    :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20k / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20p / individual-person
            :name (s20n3 / name :op1 "牛萧福贞")
            :mod (s20q / 寡妇)
            :ARG1-of (s20d / 惨死-00
                :place (s20c / city
                    :name (s20n4 / name :op1 "成都"))
                :aspect performance))
        :temporal (s20t / date-entity
            :era 民国
            :year 十三
            :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21r / 地区
            :mod (s21r1 / 台金))
        :ARG2 (s21p / 牌坊
            :quant (s21q / at-least :op1 10)
            :unit (s21u / 座)
            :mod (s21p1 / 贞孝)
            :mod (s21p2 / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21j / building
            :name (s21n / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n2 / name :op1 "金门县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21g1 / 国定))
        :mod (s21m / 更)
        :mod (s21m2 / 其中)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22i / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22p1 / 其他)
        :mod (s22p2 / 有名)
        :mod (s22p3 / 贞孝)
        :mod (s22p4 / 节烈))
    :ARG1 (s22a / and
        :op1 (s22b / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22c / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22n2 / name :op1 "大甲区")
                    :part-of (s22e / city
                        :name (s22n3 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22f / building
            :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22g / 位于-01
                :ARG1 (s22h / park
                    :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22j / city
                        :name (s22n6 / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23n1 / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23c / and-contrast
        :op1 (s23e / exist-91
            :ARG1 (s23f / city
                :name (s23n2 / name :op1 "厦门市")
                :part-of (s23h / province
                    :name (s23n3 / name :op1 "福建省")))
            :ARG2 (s23p / 牌坊
                :quant 11
                :unit (s23u / 座)
                :mod (s23m / 总共)
                :mod (s23p1 / 贞孝)
                :mod (s23p2 / 节烈))
            :temporal (s23t / 现在)
            :mod (s23m2 / 还)
            :aspect state)
        :op2 (s23g / exist-91
            :ARG1 (s23i / province
                :name (s23n4 / name :op1 "湖南省"))
            :ARG2 (s23q / 牌坊
                :quant (s23a / at-least :op1 1)
                :unit (s23u2 / 座))
            :aspect state))
    :temporal (s23d / date-entity
        :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24s1 / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24p1 / 贞节))
            :ARG1 (s24f / 自由
                :possessor-of (s24w / 女子))
            :aspect performance)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24j / 糟粕
                :possessor (s24k / 社会
                    :mod (s24k1 / 封建)))
            :aspect state))
    :mod (s24m / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25s / 学者
        :mod (s25s1 / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25t / 工具
                :purpose (s25x / 炫耀-00
                    :actor (s25h / 人家
                        :mod (s25h1 / 大户)
                        :mod (s25h2 / 富有))
                    :theme (s25d / 地位
                        :possessor (s25o / 其
                            :refer-person 3rd)
                        :mod (s25d1 / 显赫))
                    :aspect activity))
            :mod (s25m / 其实)
            :aspect state)
        :op2 (s25g / 关怀-00
            :polarity -
            :actor s25h
            :undergoer (s25w / 妇女
                :mod (s25w1 / 守节))
            :mod (s25m2 / 真正)
            :mod (s25m3 / 进行)
            :aspect activity))
    :mod (s25y / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2d)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3k)
               (s3i :overlap s3x)
               (document-creation-time :overlap s4q)
               (s4q :after s4t)
               (s4q :overlap s4e)
               (document-creation-time :before s5e)
               (document-creation-time :before s5t)
               (document-creation-time :before s5g)
               (document-creation-time :before s6x)
               (document-creation-time :before s7i)
               (s7i :overlap s7b)
               (s7b :after s7c)
               (s7i :overlap s7e)
               (document-creation-time :before s8s)
               (s8s :after s8d)
               (s8d :overlap s8f)
               (s8d :before s8a)
               (s8a :after s8b)
               (document-creation-time :before s9x)
               (s9x :after s9e)
               (document-creation-time :before s10c)
               (s10c :after s10v)
               (s10c :overlap s10k)
               (s10c :overlap s10r)
               (document-creation-time :before s11x)
               (s11x :after s11e)
               (document-creation-time :before s12k)
               (s12k :before s12f)
               (s12d :contained s12k)
               (document-creation-time :overlap s12z)
               (document-creation-time :overlap s13w)
               (document-creation-time :before s13j)
               (s13t :contained s13j)
               (document-creation-time :before s14f)
               (s14f :before s14l)
               (s14l :after s14y)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15j)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16c)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16l)
               (document-creation-time :overlap s17x)
               (s17x :after s17z)
               (document-creation-time :before s18z)
               (s18z :overlap s18b)
               (s18b :before s18q)
               (s18e :before s18b)
               (s18q :after s18u)
               (document-creation-time :before s19p)
               (s19p :overlap s19j)
               (s19p :overlap s19l)
               (s19p :overlap s19r)
               (document-creation-time :before s19w)
               (document-creation-time :before s20w)
               (s20t :contained s20w)
               (s20w :after s20d)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21l)
               (document-creation-time :overlap s21w)
               (document-creation-time :overlap s22i)
               (document-creation-time :overlap s22c)
               (document-creation-time :overlap s22g)
               (document-creation-time :before s23r)
               (s23d :contained s23r)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23g)
               (document-creation-time :overlap s24r)
               (s24r :overlap s24b)
               (s24r :overlap s24i)
               (document-creation-time :overlap s25r)
               (s25r :overlap s25i)
               (s25i :overlap s25x)
               (s25r :overlap s25g))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3x)
            (author :full-affirmative s3k)
            (author :full-affirmative s4q)
            (author :full-negative s4t)
            (author :full-affirmative s4e)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7c)
            (author :full-affirmative s7e)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8f)
            (author :full-affirmative s8a)
            (author :full-affirmative s8b)
            (author :full-affirmative s9x)
            (author :full-affirmative s9e)
            (author :full-affirmative s10c)
            (author :full-affirmative s10v)
            (author :full-affirmative s10k)
            (author :full-affirmative s10r)
            (author :full-affirmative s11x)
            (author :full-affirmative s11e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12z)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14l)
            (author :full-affirmative s14y)
            (author :full-negative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15j)
            (author :full-affirmative s16i)
            (author :full-affirmative s16c)
            (author :partial-affirmative s16j)
            (author :full-affirmative s16l)
            (author :full-affirmative s17x)
            (author :full-affirmative s17z)
            (author :full-affirmative s18z)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s18e)
            (author :full-affirmative s18u)
            (author :full-affirmative s19p)
            (author :full-affirmative s19j)
            (author :full-affirmative s19l)
            (author :full-affirmative s19r)
            (author :full-affirmative s19w)
            (author :full-affirmative s20w)
            (author :full-affirmative s20d)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s21w)
            (author :full-affirmative s22i)
            (author :full-affirmative s22c)
            (author :full-affirmative s22g)
            (author :full-affirmative s23r)
            (author :full-affirmative s23e)
            (author :full-affirmative s23g)
            (author :full-affirmative s24r)
            (s24r :full-affirmative s24b)
            (s24r :full-affirmative s24i)
            (author :full-affirmative s25r)
            (s25r :full-affirmative s25i)
            (s25r :full-affirmative s25x)
            (s25r :full-negative s25g))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s2s :same-entity s5z)
            (s7g :same-entity s8g)
            (s7s :same-entity s8s)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s5p :same-entity s17p)
            (s21j :subset-of s21p)
            (s22b :subset-of s22p)
            (s22f :subset-of s22p)
            (s23p :same-entity s21p)
            (s24p :same-entity s25p)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 旌表 :mod 贞节; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; 制度 :mod 贞节; 社会 :mod country; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; 看重-01 :era 时代; 时代; 时代 :mod 封建; 封建; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 表扬-01 :ARG2 女性
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :actor 女性; identity-91 :mod 则; 则; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 社会 :mod country; 看重-01 :era 封建时代; 封建时代
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00 ... (4 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈; and :op4 牌坊; 牌坊 ... (16 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早; 最 :degree 早; 追溯-02 :ARG2 明代 ... (12 more)
  you have, the gold does not: and-contrast; and-contrast :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 秦代 :mod 早于; 早于; 存在-01 :mod 就; 就; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈 ... (23 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 二代; 二代; 二代 :mod 明清; 各地 :place country
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 一; 一; 方法 :unit 种; 种; 方法 :mod 其中 ... (7 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01 ... (15 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :place country; 设立-01 :mod 最后; have-cause-91 :ARG2 have-cause-91; have-cause-91; have-cause-91 :ARG1 达到-01; 达到-01 :ARG0 当局; 效果 :mod 彰显; 彰显; 效果 :mod 守节; 效果 :mod 守孝; 达到-01 :aspect state; have-cause-91 :ARG2 有限 ... (9 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 建立-01 :ARG0 country
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 建立-01 :ARG1 country
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯; 习惯 :mod 风俗; 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 冲击-01 :ARG1 习惯 ... (17 more)
  you have, the gold does not: 冲击-01 :ARG0 and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; and :mod 倡议; 倡议; 引发-01 :ARG1 and; 冲击-01 :ARG1 风俗习惯; 风俗习惯; 要求-01 :ARG0 风俗习惯; 要求-01 ... (6 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 执政-01 :ARG0 国民政府; 国民政府
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod 最后; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国 ... (5 more)
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 现存; 现存; 牌坊 :place country; country; country :name name; name; name :op1 "中国"; 考证-01 :ARG1 牌坊; 考证-01 :ARG2 时间; 考证-01 :aspect state ... (13 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (3 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (6 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (10 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 刻-01 :ARG1 字; 字; 字 :quant 四; 四; 字 :mod string-entity; string-entity; string-entity :value "节励松筠" ... (12 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 因应-01 :aspect state; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :ARG1 形式; 同-01 :cause 地区; 同-01 :degree 略; 略; but-91 :ARG2 and-contrast; and-contrast :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and-contrast :op2 identity-91; identity-91 :mod 则; 则
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (18 more)
  you have, the gold does not: and :op1 identity-91; 字 :mod 上面; 字 :mod 常用; 常用; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 节妇; 事迹 :mod 资料 ... (12 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 查访-01 :ARG1 程序; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name; name :op1 "礼部"; 上报-01 :purpose 奏请-00; 奏请-00; 奏请-00 :ARG1 旌表 ... (3 more)
  you have, the gold does not: and; and :op1 掌控-01; and :op2 consecutive; consecutive :op1 报告-01; consecutive :op2 奏请-01; 奏请-01; 奏请-01 :ARG0 官; 奏请-01 :ARG1 旌表; 奏请-01 :temporal 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 礼部; 礼部; 奏请-01 :aspect performance
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (22 more)
  you have, the gold does not: and :op1 允许-01; and :op1 建-01; 建-01; 建-01 :ARG0 and; 人 :mod 贞节旌表; 贞节旌表; 家属 :possessor 人; 同乡 :possessor 人; 建-01 :ARG1 坊; 坊; 建-01 :aspect performance; and :op2 立-01; 立-01 :ARG0 and; 立-01 :ARG1 碑 ... (18 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国; 民国 :year 十三; 十三 ... (2 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 惨死-00 :ARG1 寡妇; 惨死-00; 惨死-00 :place city; 惨死-00 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国; date-entity :year 十三 ... (1 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name ... (1 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; 地区 :name name; name :op1 "台金"; exist-91 :ARG2 牌坊; 牌坊 :quant at-least; at-least; at-least :op1 10; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG1 building; name ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 包括-01 :ARG0 牌坊; 包括-01 :ARG1 and; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name ... (18 more)
  you have, the gold does not: 包括-01 :ARG1 牌坊; 包括-01 :ARG2 and; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op2 "大甲区"; 位于-01 :aspect state; and :op2 building ... (11 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; name :op1 "厦门市"; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (14 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and-contrast; and-contrast :op1 exist-91; exist-91; exist-91 :ARG1 city; name :op2 "厦门市"; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and-contrast :op2 exist-91; exist-91; exist-91 :ARG1 province ... (11 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍
  you have, the gold does not: 社会 :mod 普遍; and :op1 束缚-01; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊; 认为-01 :mod 亦; 亦
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 炫耀-01 :aspect activity; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 贞节牌坊; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (author :full-affirmative 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)) ... (109 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap have-cause-91(s3)); (have-cause-91(s3) :overlap identity-91(s3)); (have-cause-91(s3) :overlap 看重-01(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (author :full-affirmative have-cause-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap have-cause-91(s4)); (have-cause-91(s4) :overlap 区分-02(s4)); (have-cause-91(s4) :overlap 同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (document-creation-time :before 保证-01(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s4) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (identity-91(s7) :overlap 拨发-01(s7)); (拨发-01(s7) :before 兴建-01(s7)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (设立-01(s8) :after 达到-01(s8)); (author :full-negative 达到-01(s8)) ... (52 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 旌表 :mod 贞节; 制度 :place 社会; 社会 :mod 封建
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :era 封建; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 守节; 行为 :mod 守孝; 行为 :actor 女性; 表扬-01 :aspect habitual; identity-91 :mod 则; 则; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 看重-01 :temporal 时代
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :mod 等; 等; 区分-02 :mod 亦; 区分-02 :mod 会; 会; 区分-02 :aspect habitual; have-cause-91 :ARG2 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG1 事迹 ... (3 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早; 最 :degree 早; 追溯-02 :ARG2 明代 ... (11 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 秦代 :mod 早于; 早于; 存在-01 :mod 就; 就; but-91 :ARG2 and-contrast; and-contrast; and-contrast :op1 追溯-02; 追溯-02 :ARG0 记载; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈 ... (21 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 明清 :unit 代; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 代; 代 :mod 明清; 代 :quant 二; country :part 各地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三" ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 一; 一; 方法 :unit 种; 种 ... (10 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; 有限-01 :aspect state ... (7 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; country :part 各地; 设立-01 :mod 最后; have-cause-91 :ARG2 达不到-00; 达不到-00; 达不到-00 :actor 当局; 达不到-00 :theme 效果; 效果 :mod 彰显-01; 彰显-01 :aspect state; 达不到-00 :cause 数目; 数目 :mod 有限; 有限; 数目 :possessor 银两 ... (2 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 建立-01 :ARG0 country
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 建立-01 :ARG1 country; name
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01 ... (10 more)
  you have, the gold does not: but-91 :ARG2 冲击-01; 冲击-01 :ARG0 倡议; 倡议; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议; 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 恪守-01 :aspect activity ... (4 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 执政-01 :ARG0 government-organization; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod 最后; 最后; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国; 现存-01 :aspect state ... (6 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; 考查-01 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 现存; 现存; 牌坊 :place country; country; country :name name; name ... (17 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (3 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (6 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (6 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 四字 :mod string-entity; string-entity; string-entity :value "节励松筠"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统 ... (5 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :ARG1 形式; 同-01 :cause 地区; 地区 :mod 各; 同-01 :mod 略; 略; but-91 :ARG2 and-contrast; and-contrast :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and-contrast :op2 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (19 more)
  you have, the gold does not: and :op1 identity-91; 字 :place 上面; 常用-00 :ARG1 字; 常用-00; 常用-00 :aspect habitual; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 资料 ... (14 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01; 得到-01 :aspect performance; 得到-01 :mod 必须
  you have, the gold does not: 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :mod 得到; 得到; 兴建-01 :mod 必须
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization; 上报-01 :purpose 奏请-00 ... (4 more)
  you have, the gold does not: consecutive :op1 掌控-01; consecutive :op2 报告-01; 报告-01 :temporal 查访-00; 查访-00; 查访-00 :mod 后; 查访-00 :aspect performance; consecutive :op3 奏请-00; 奏请-00 :actor 官; 奏请-00 :theme 旌表; 奏请-00 :temporal 上报-00; 上报-00; 上报-00 :goal government-organization; 上报-00 :aspect performance
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表 :mod 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡 ... (17 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 贞节; 人 :mod 旌表; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :aspect performance; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :affectee 其; 其 ... (19 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国; 民国; 民国 :year 十三 ... (3 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 惨死-00 :ARG1 individual-person; 惨死-00; 惨死-00 :place city; 惨死-00 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国; date-entity :year 十三 ... (1 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊; name :op1 "金门"
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant at-least; at-least; at-least :op1 10; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG0 building; name :op1 "金门县"; 列为-01 :mod 更; 更 ... (2 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (8 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (9 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03; 有-03 :ARG1 province ... (10 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and-contrast; and-contrast :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and-contrast :op2 exist-91; exist-91; exist-91 :ARG1 province ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01; 炫耀-01 :ARG0 人家; 炫耀-01 :ARG1 地位; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01; 关怀-01 :ARG1 妇女; 关怀-01 :mod 并未; 并未; 关怀-01 :mod 真正 ... (5 more)
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-00; 炫耀-00; 炫耀-00 :actor 人家; 炫耀-00 :theme 地位; 地位 :possessor 其; 其; 其 :refer-person 3rd; 炫耀-00 :aspect activity; identity-91 :aspect state; and :op2 关怀-00; 关怀-00 ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (author :full-affirmative 得到-01(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)) ... (107 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (identity-91(s2) :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :after 同-01(s4)); (区分-02(s4) :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (document-creation-time :before 保证-01(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (identity-91(s7) :overlap 拨发-01(s7)); (identity-91(s7) :overlap 表扬-01(s7)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (设立-01(s8) :after 达不到-00(s8)); (达不到-00(s8) :overlap 彰显-01(s8)) ... (78 more)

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
        :theme (s1e / 考试
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "DSE"))
        :temporal (s1t / 今日)
        :temporal (s1d / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / and
            :op1 (s1s / 考生
                :quant (s1q / 一)
                :unit (s1u / 位)
                :ARG0-of (s1j / 参加-01
                    :ARG1 (s1e2 / DSE)
                    :mod (s1m / 二度)
                    :aspect performance))
            :op2 (s1r / 维基人))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 (s1h / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :ARG1 (s1y / 压力
                :cause (s1ch / 重考-00
                    :theme (s1e3 / DSE)
                    :aspect activity)
                :affectee (s1h2 / 其
                    :refer-person 3rd
                    :refer-number singular)
                :mod (s1g / 大
                    :degree (s1x / 很)))
            :ARG2 (s1m2 / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor-of (s1h3 / 其
                        :refer-person 3rd
                        :refer-number singular)
                    :mod (s1k2 / 考入-01
                        :ARG0 s1h3
                        :ARG1 (s1u2 / university
                            :name (s1n3 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :temporal (s1sh / 推移-00
                    :theme (s1ti / 时间)
                    :aspect process)
                :mod (s1zh / 只)
                :mod (s1hu / 会)
                :degree (s1yf / 愈发)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2hm / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥-01
            :ARG0 (s2ke / 科
                :quant (s2yi / 一))
            :manner (s2sc / 失常)
            :temporal (s2d / DSE
                :temporal (s2qn / 去年))
            :aspect performance)
        :op2 (s2r1 / 入读-01
            :ARG0 (s2h / 他
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s2zd / university
                :name (s2n3 / name :op1 "中大")
                :ARG1-of (s2xw / 希望-01
                    :ARG0 s2h
                    :aspect state))
            :mod (s2wf / 无法)
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2h
            :ARG1 (s2zy / 专业
                :quant (s2yg / 一个)
                :part-of (s2cd / university
                    :name (s2n4 / name :op1 "城大"))
                :ARG1-of (s2gx / 感兴趣-01
                    :ARG0 s2h
                    :polarity -
                    :mod (s2bg / 并)
                    :aspect state))
            :mod (s2zn / 只能)
            :aspect performance)
        :op4 (s2gd / 感到-01
            :ARG0 s2h
            :ARG1 (s2tk / 痛苦-01
                :ARG0 s2h
                :degree (s2sf / 十分)
                :aspect state)
            :cause (s2cs / 此)
            :aspect state)
        :op5 (s2xd / 下定-01
            :ARG0 s2h
            :ARG1 (s2jx / 决心
                :topic (s2c2 / and
                    :op1 (s2tx / 退学-01
                        :ARG0 s2h
                        :aspect performance)
                    :op2 (s2cz / 重考-00
                        :theme (s2d2 / DSE)
                        :aspect performance)))
            :mod (s2zh / 最后)
            :temporal (s2ru / 入学-00
                :mod (s2hou / 后)
                :extent (s2yue / 月
                    :quant (s2yk / 一个))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3zh / 这)
                :ARG2 (s3d / 决定-01
                    :quant (s3yg / 一)
                    :unit (s3ge / 个)
                    :mod (s3t / 痛苦)
                    :aspect state)
                :aspect state)
            :ARG2 (s3r / 让-01
                :ARG0 (s3du / 读-01
                    :ARG0 (s3h / 他
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG1 (s3zy / 专业
                        :ARG1-of (s3x1 / 喜欢-01
                            :polarity -
                            :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3x2 / 喜欢-01
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :ARG1 (s3tk / 痛苦-01
                    :ARG0 s3h
                    :aspect state)
                :degree (s3geng / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3h
        :ARG1 (s3dw / 队伍
            :possessor-of (s3ks / 考生
                :mod (s3d2 / DSE)))
        :temporal (s3sy / date-entity
            :month 10
            :ARG1-of (s3tui / 退-01
                :ARG0 (s3sq / 暑气)
                :polarity -
                :aspect state))
        :mod (s3cx / 重新)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a0 / and
    :op1 (s4t / 提到-01
        :ARG0 (s4a / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG1 (s4yy / 原因
            :topic (s4jc / 坚持-01
                :ARG0 s4a
                :aspect state))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4a
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4r / 人
                    :mod (s4xd / 许多)
                    :example (s4or / inclusive-disj
                        :op1 (s4tx / 同学
                            :temporal (s4cd / university
                                :name (s4n2 / name :op1 "城大")))
                        :op2 (s4py / 朋友
                            :place (s4zd / university
                                :name (s4n3 / name :op1 "中大")))))
                :ARG1 (s4an / and
                    :op1 (s4gl / 鼓励-01)
                    :op2 (s4zc / 支持-01)
                    :mod (s4md / 莫大))
                :ARG2 (s4h / 他
                    :refer-person 3rd
                    :refer-number singular)
                :mod (s4do / 都)
                :aspect performance)
            :ARG2 (s4gd / 感到-01
                :ARG0 (s4ls / 老师
                    :quant (s4yx / 一些)
                    :era (s4sd / 中学时代))
                :ARG1 (s4an2 / and
                    :op1 (s4ce / 错愕)
                    :op2 (s4bj / 不解))
                :temporal (s4tw / 听闻-01
                    :ARG0 s4ls
                    :ARG1 (s4sh / 事
                        :mod (s4cs / 此))
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op3 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4hw / have-condition-91
            :ARG1 (s4hh / 好玩-00
                :theme (s4yo / 游戏
                    :quant (s4zhe / 这)
                    :unit (s4ch / 场)
                    :mod (s4rs / 人生))
                :mod (s4cai / 才)
                :aspect state)
            :ARG2 (s4you / 有-01
                :ARG1 (s4dq / 大起大落)
                :mod (s4yao / 要)
                :aspect state))
        :cause (s4dc / 此)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a0 / and
    :op1 (s5r / 染疫-00
        :actor (s5a / individual-person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5d / date-entity
            :year 2022
            :mod (s5nd / 年底))
        :cause (s5z / 震荡-00
            :actor (s5y / 疫情
                :mod (s5cv / COVID-19))
            :mod (s5fs / 反复)
            :aspect process)
        :aspect performance)
    :op2 (s5du / 渡过-01
        :ARG0 s5a
        :ARG1 (s5sd / festival
            :name (s5n2 / name :op1 "圣诞"))
        :place (s5jc / facility
            :name (s5n3 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5jz / 坚持-01
        :ARG0 s5a
        :ARG1 (s5ws / 温书-00
            :aspect activity)
        :condition (s5qk / 情况
            :ARG1-of (s5yo / 有-01
                :ARG2 (s5jn / 胶囊
                    :mod (s5lh / 连花清瘟))
                :mod (s5zy / 只)
                :aspect state))
        :mod (s5rr / 仍然)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5yd / festival
            :name (s5n4 / name :op1 "元旦")
            :mod (s5qi / 前))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-01
        :ARG0 (s6h / 他
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6hr / have-role-91
                :ARG2 (s6bz / 编者
                    :mod (s6wj / organization
                        :name (s6n / name :op1 "维基百科")))))
        :ARG1 (s6gz / 工作
            :place (s6wj2 / organization
                :name (s6n2 / name :op1 "维基百科")))
        :polarity -
        :mod (s6ye / 也)
        :extent (s6yd / 一点)
        :purpose (s6hj / 缓解-01
            :ARG0 s6h
            :ARG1 (s6yl / 压力)
            :aspect performance)
        :mod (s6tsh / 同时)
        :aspect performance)
    :op2 (s6w / 完成-01
        :ARG0 s6h
        :ARG1 (s6jh / 计划
            :mod (s6mb / 目标)
            :place (s6zt / 专题
                :mod (s6mg / country
                    :name (s6n3 / name :op1 "美国"))))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a0 / and
    :op1 (s7w / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7c / and
            :op1 (s7f1 / 分卷
                :mod (s7sy1 / 所有)
                :mod (s7sx / 数学)
                :mod (s7d1 / DSE)
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7sy2 / 所有)
                :mod (s7hx / 化学)
                :mod (s7d2 / DSE)
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7sy3 / 所有)
                :mod (s7yw / 英文)
                :mod (s7d3 / DSE)
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7sy / date-entity
            :month 4
            :mod (s7ch / 初))
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7a
        :ARG1 (s7st / 试题
            :mod (s7mn / 模拟)
            :quant (s7dl / 大量))
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8hc / have-cause-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8yl / 压力)
            :ARG2 (s8sh / 事
                :quant (s8yi / 一)
                :unit (s8jn / 件)
                :mod (s8hu / 坏))
            :polarity -
            :temporal (s8ys / 有时)
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8yl
            :ARG1 (s8r / 人
                :quant (s8yr / 一)
                :unit (s8g / 个))
            :ARG2 (s8an / and
                :op1 (s8fh / 发挥-01
                    :ARG0 s8r
                    :ARG1 (s8l / 力
                        :mod (s8sy / 所有)
                        :possessor-of (s8h / 他
                            :refer-person 3rd
                            :refer-number singular))
                    :aspect activity)
                :op2 (s8bf / 爆发-01
                    :ARG0 s8r
                    :ARG1 (s8xy / 小宇宙
                        :possessor-of (s8h2 / 他
                            :refer-person 3rd
                            :refer-number singular))
                    :aspect activity))
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :aspect process))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1t)
               (s1t :overlap s1d)
               (s1t :contained s1k)
               (document-creation-time :before s1v)
               (document-creation-time :before s1z)
               (s1z :overlap s1ch)
               (s1z :overlap s1m2)
               (document-creation-time :before s2b)
               (s2b :after s2f)
               (s2f :after s2r1)
               (s2r1 :overlap s2r2)
               (s2r2 :after s2gd)
               (s2gd :after s2xd)
               (s2xd :after s2tx)
               (s2tx :overlap s2cz)
               (document-creation-time :before s3z)
               (s3z :overlap s3b)
               (s3z :after s3j)
               (document-creation-time :before s4b)
               (document-creation-time :before s4t)
               (s4b :overlap s4g)
               (s4b :overlap s4gd)
               (s4gd :overlap s4tw)
               (document-creation-time :before s4b2)
               (document-creation-time :before s5r)
               (s5r :after s5du)
               (s5du :overlap s5jz)
               (s5jz :after s5kf)
               (document-creation-time :before s6l)
               (s6l :overlap s6hj)
               (s6l :overlap s6w)
               (document-creation-time :before s7w)
               (s7w :overlap s7z)
               (document-creation-time :before s8b)
               (document-creation-time :overlap s8i)
               (s8i :overlap s8t))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (author :full-affirmative s1j)
            (author :full-affirmative s1ch)
            (author :full-affirmative s1m2)
            (author :neutral-affirmative s1k2)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2r1)
            (author :full-affirmative s2r2)
            (author :full-negative s2gx)
            (author :full-affirmative s2xw)
            (author :full-affirmative s2gd)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cz)
            (author :full-affirmative s2ru)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3d)
            (author :full-affirmative s3r)
            (author :full-affirmative s3du)
            (author :full-affirmative s3tk)
            (author :full-negative s3x1)
            (author :full-negative s3x2)
            (author :full-affirmative s3j)
            (author :full-negative s3tui)
            (author :full-affirmative s4t)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4gl)
            (author :full-affirmative s4zc)
            (author :full-affirmative s4gd)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hh)
            (author :neutral-affirmative s4you)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5du)
            (author :full-affirmative s5jz)
            (author :full-affirmative s5ws)
            (author :full-affirmative s5yo)
            (author :full-affirmative s5kf)
            (author :full-negative s6l)
            (author :full-affirmative s6hj)
            (author :full-affirmative s6w)
            (author :full-affirmative s7w)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-affirmative s8i)
            (author :full-affirmative s8t)
            (author :partial-affirmative s8fh)
            (author :partial-affirmative s8bf))
    :coref ((s1s :same-entity s1h)
            (s1h :same-entity s1h2)
            (s1h :same-entity s1h3)
            (s1e :same-entity s1e2)
            (s1e2 :same-entity s1e3)
            (s1w :same-entity s2w)
            (s1h :same-entity s2a)
            (s1y :same-entity s6yl)
            (s2a :same-entity s3a)
            (s2d :same-entity s2d2)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7a)
            (s7a :same-entity s8a)
            (s2w :same-entity s8w)
            (s2zd :same-entity s4zd)
            (s2cd :same-entity s4cd)
            (s3d2 :same-entity s2d2)
            (s6wj :same-entity s6wj2)
            (s1y :same-entity s8yl)
            (s2tk :same-event s3tk)
            (s2cz :same-event s3j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :theme (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试"))
        :temporal (s1j / 今日)
        :temporal (s1d / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1f / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1g / and
            :op1 (s1c / 考生
                :ARG0-of (s1b / 参加-01
                    :ARG1 (s1x / event
                        :name (s1n3 / name :op1 "DSE"))
                    :frequency (s1u / 二度)
                    :aspect performance))
            :op2 (s1m / 维基人)
            :quant (s1q / 一)
            :unit (s1l / 位))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 (s1h / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1o / but-91
            :ARG1 (s1v / have-mod-91
                :ARG1 (s1p / 压力
                    :possessor (s1r / 其
                        :refer-person 3rd
                        :refer-number singular)
                    :topic (s1s / 重考-00
                        :theme s1x
                        :aspect performance))
                :ARG2 (s1y / 大
                    :degree (s1de / 很))
                :aspect state)
            :ARG2 (s1i / 坚定-01
                :ARG1 (s1t / 目标
                    :possessor s1r
                    :topic (s1k2 / 考入-01
                        :ARG0 s1r
                        :ARG1 (s1u2 / university
                            :name (s1n4 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :temporal (s1ti / 推移-00
                    :theme (s1tm / 时间)
                    :aspect process)
                :mod (s1o2 / 只)
                :mod (s1hu / 会)
                :degree (s1yf / 愈发)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2e / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2h / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥-01
            :ARG0 (s2t / 他
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s2k / 科
                :quant (s2o / 一)
                :part-of (s2d / event
                    :name (s2n3 / name :op1 "DSE")
                    :temporal (s2q / 去年)))
            :manner (s2sh / 失常)
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 s2t
            :ARG1 (s2z / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2t
                    :aspect state))
            :mod (s2wf / 无法)
            :aspect performance)
        :op3 (s2s / 入读-01
            :ARG0 s2t
            :ARG1 (s2u / university
                :name (s2n5 / name :op1 "城大")
                :part (s2m / 专业
                    :quant (s2qq / 一个)
                    :ARG1-of (s2g / 感兴趣-01
                        :ARG0 s2t
                        :polarity -
                        :mod (s2b2 / 并)
                        :aspect state)))
            :mod (s2zn / 只能)
            :aspect performance)
        :op4 (s2p / 感到-01
            :ARG0 s2t
            :ARG1 (s2y / 痛苦-01
                :ARG0 s2t
                :degree (s2sf / 十分)
                :aspect state)
            :cause (s2th / 此)
            :aspect state)
        :op5 (s2d2 / 下定-01
            :ARG0 s2t
            :ARG1 (s2j / 决心
                :topic (s2b / and
                    :op1 (s2tx / 退学-01
                        :ARG0 s2t
                        :aspect performance)
                    :op2 (s2kk / 重考-00
                        :theme s2d
                        :aspect performance)))
            :temporal (s2r2 / 入学-00
                :mod (s2af / 后)
                :duration (s2mo / 月
                    :quant (s2yg / 一个))
                :aspect performance)
            :mod (s2l / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3d / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / 这)
                :ARG2 (s3dc / 决定-01
                    :quant (s3q / 一个)
                    :mod (s3pk / 痛苦))
                :aspect state)
            :ARG2 (s3r / 让-02
                :ARG0 (s3du / 读-01
                    :ARG0 (s3h / 他
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3l / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3l2 / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :ARG1 s3h
                :ARG2 (s3p / 痛苦-01
                    :ARG0 s3h
                    :aspect state)
                :degree (s3g / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3h
        :ARG1 (s3qd / 队伍
            :mod (s3k / 考生
                :mod (s3x / event
                    :name (s3n2 / name :op1 "DSE"))))
        :temporal (s3o / date-entity
            :month 10
            :mod (s3tt / 退-00
                :polarity -
                :theme (s3sq / 暑气)
                :aspect state))
        :mod (s3rx / 重新)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4t / and
    :op1 (s4e / 表示-01
        :ARG0 (s4a / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG3 (s4y / 原因
            :mod (s4j / 坚持-01
                :ARG0 s4a
                :aspect activity))
        :temporal (s4m / 提到-01
            :ARG0 s4a
            :ARG1 s4y
            :aspect performance)
        :ARG1 (s4b / but-91
            :ARG1 (s4nd / and
                :op1 (s4g / 鼓励-01
                    :ARG0 (s4p / 人
                        :quant (s4xu / 许多)
                        :example (s4o / or
                            :op1 (s4tg / 同学
                                :place (s4cd / university
                                    :name (s4n2 / name :op1 "城大")))
                            :op2 (s4py / 朋友
                                :place (s4zd / university
                                    :name (s4n3 / name :op1 "中大")))))
                    :affectee (s4h / 他
                        :refer-person 3rd
                        :refer-number singular)
                    :mod (s4md / 莫大)
                    :aspect performance)
                :op2 (s4s / 支持-01
                    :ARG0 s4p
                    :affectee s4h
                    :aspect performance)
                :mod (s4du / 都))
            :ARG2 (s4k / 感到-01
                :ARG0 (s4l / 老师
                    :quant (s4yx / 一些)
                    :era (s4i / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4q / and
                    :op1 (s4z / 错愕-00
                        :experiencer s4l
                        :aspect state)
                    :op2 (s4bj / 不解-00
                        :experiencer s4l
                        :aspect state))
                :temporal (s4w / 听闻-01
                    :ARG0 s4l
                    :ARG1 (s4v / 此事)
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op2 (s4f / 表示-01
        :ARG0 s4a
        :ARG3 (s4d / 此)
        :ARG1 (s4x / 好玩-01
            :ARG0 (s4gm / 游戏
                :mod (s4rs / 人生)
                :quant (s4zh / 这)
                :unit (s4cg / 场))
            :condition (s4hv / have-91
                :ARG1 s4gm
                :ARG2 (s4dq / 大起大落)
                :mod (s4yao / 要)
                :aspect state)
            :mod (s4cai / 才)
            :aspect state
            :quote s4f)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / and
    :op1 (s5r / 染疫-00
        :undergoer (s5a / individual-person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5d / date-entity
            :year 2022
            :mod (s5ye / 年底))
        :temporal (s5v / 震荡-00
            :theme (s5y / 疫情
                :mod (s5cv / COVID-19))
            :mod (s5fa / 反复)
            :aspect activity)
        :aspect performance)
    :op2 (s5g / 渡过-01
        :ARG0 s5a
        :ARG1 (s5x / festival
            :name (s5n2 / name :op1 "圣诞"))
        :place (s5z / building
            :name (s5n3 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5a
        :ARG1 (s5w / 温书-01
            :ARG0 s5a
            :aspect activity)
        :mod (s5rr / 仍然)
        :condition (s5q / 情况
            :ARG1-of (s5h / have-91
                :ARG2 (s5i / 胶囊
                    :mod (s5lh / 连花清瘟))
                :mod (s5zy / 只有)
                :aspect state))
        :aspect activity)
    :op4 (s5k / 康复-01
        :ARG0 s5a
        :temporal (s5ny / festival
            :name (s5n4 / name :op1 "元旦")
            :mod (s5qn / 前))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / and
    :op1 (s6l / 落下-03
        :polarity -
        :ARG0 (s6h / 他
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6o / have-org-role-92
                :ARG2 (s6w / organization
                    :name (s6n / name :op1 "维基百科"))
                :ARG3 (s6e / 编者)))
        :ARG1 (s6g / 工作
            :place s6w)
        :mod (s6ye / 也)
        :degree (s6yd / 一点)
        :mod (s6tx / 同时)
        :purpose (s6j / 缓解-01
            :ARG0 s6h
            :ARG1 (s6p / 压力)
            :aspect process)
        :aspect performance)
    :op2 (s6f / 完成-01
        :ARG0 s6h
        :ARG1 (s6m / 计划
            :mod (s6t / 目标)
            :possessor s6h
            :topic (s6z / 专题
                :mod (s6u / country
                    :name (s6n2 / name :op1 "美国"))))
        :manner (s6s / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / and
    :op1 (s7f / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7d / and
            :op1 (s7e / 分卷
                :quant (s7so / 所有)
                :mod (s7sx / 数学)
                :mod (s7x / event
                    :name (s7n2 / name :op1 "DSE"))
                :temporal (s7i / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7e2 / 分卷
                :quant (s7so2 / 所有)
                :mod (s7hx / 化学)
                :mod (s7x2 / event
                    :name (s7n3 / name :op1 "DSE"))
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7e3 / 分卷
                :quant (s7so3 / 所有)
                :mod (s7yw / 英文)
                :mod (s7x3 / event
                    :name (s7n4 / name :op1 "DSE"))
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7t / date-entity
            :month 4
            :mod (s7ch / 初))
        :aspect performance)
    :op2 (s7m / 做-01
        :ARG0 s7a
        :ARG1 (s7s / 试题
            :quant (s7dl / 大量)
            :mod (s7mn / 模拟))
        :mod (s7hh / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8e / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8p / 压力)
            :ARG2 (s8t / 事
                :quant (s8yj / 一件)
                :mod (s8hd / 坏))
            :polarity -
            :frequency (s8ys / 有时)
            :mod (s8b / 并)
            :aspect state)
        :ARG2 (s8d / 推动-01
            :ARG0 (s8p2 / 压力)
            :ARG1 (s8r / 人
                :quant (s8yg / 一个))
            :ARG2 (s8an / and
                :op1 (s8f / 发挥-01
                    :ARG0 (s8h / 他
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG1 (s8l / 力
                        :quant (s8so / 所有)
                        :possessor s8h)
                    :aspect performance)
                :op2 (s8bf / 爆发-01
                    :ARG0 s8h
                    :ARG1 (s8xy / 小宇宙
                        :possessor s8h)
                    :aspect performance))
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :aspect performance)
        :aspect state
        :quote s8e)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1j)
               (s1j :contained s1k)
               (document-creation-time :before s1f)
               (document-creation-time :before s1z)
               (document-creation-time :overlap s1v)
               (document-creation-time :before s2e)
               (document-creation-time :before s2f)
               (document-creation-time :before s2r)
               (document-creation-time :before s2s)
               (document-creation-time :before s2d2)
               (s2d2 :before s2r2)
               (document-creation-time :before s3d)
               (document-creation-time :before s3j)
               (document-creation-time :before s4e)
               (document-creation-time :before s4f)
               (s4e :overlap s4m)
               (document-creation-time :before s5r)
               (document-creation-time :before s5g)
               (document-creation-time :before s5j)
               (document-creation-time :before s5k)
               (document-creation-time :before s6l)
               (document-creation-time :before s6f)
               (document-creation-time :before s7f)
               (document-creation-time :before s7m)
               (document-creation-time :before s8e)
               (document-creation-time :overlap s8i))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1f)
            (author :full-affirmative s1z)
            (author :full-affirmative s1b)
            (author :full-affirmative s1v)
            (author :full-affirmative s1s)
            (author :partial-affirmative s1i)
            (author :neutral-affirmative s1k2)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s2r)
            (author :full-affirmative s2s)
            (author :full-affirmative s2x)
            (author :full-negative s2g)
            (author :full-affirmative s2p)
            (author :full-affirmative s2y)
            (author :full-affirmative s2d2)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2kk)
            (author :full-affirmative s2r2)
            (author :full-affirmative s3d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3r)
            (author :full-affirmative s3du)
            (author :full-negative s3l)
            (author :full-negative s3l2)
            (author :full-affirmative s3p)
            (author :full-affirmative s3j)
            (author :full-negative s3tt)
            (author :full-affirmative s4e)
            (author :full-affirmative s4j)
            (author :full-affirmative s4m)
            (author :full-affirmative s4g)
            (author :full-affirmative s4s)
            (author :full-affirmative s4k)
            (author :full-affirmative s4z)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4w)
            (author :full-affirmative s4f)
            (author :full-affirmative s4x)
            (author :full-affirmative s4hv)
            (author :full-affirmative s5r)
            (author :full-affirmative s5v)
            (author :full-affirmative s5g)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5h)
            (author :full-affirmative s5k)
            (author :full-negative s6l)
            (author :full-affirmative s6j)
            (author :full-affirmative s6f)
            (author :full-affirmative s7f)
            (author :full-affirmative s7m)
            (author :full-affirmative s8e)
            (author :full-affirmative s8c)
            (author :full-negative s8i)
            (author :full-affirmative s8d)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf))
    :coref ((s1c :same-entity s1h)
            (s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s7a)
            (s7a :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1x :same-entity s2d)
            (s2d :same-entity s3x)
            (s1p :same-entity s6p)
            (s6p :same-entity s8p)
            (s8p :same-entity s8p2)
            (s1s :same-entity s2kk)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 参加-01 :ARG1 考试; 参加-01 :frequency 2 ... (21 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :theme 考试; name :op5 "DSE"; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 and; and; and :op1 考生; 考生; 考生 :quant 一 ... (32 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; name :op1 "DSE"; test :temporal 去年; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91 ... (32 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 科; 科 :quant 一; 发挥-01 :temporal DSE; DSE :temporal 去年; 入读-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 入读-01 :ARG1 university; 希望-01 :ARG1 university ... (41 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 ... (13 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 一; 决定-01 :unit 个; 决定-01 :mod 痛苦; 痛苦; 决定-01 :aspect state; identity-91 :aspect state ... (18 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; and :op2 朋友; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持; 支持 ... (22 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人 ... (43 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情 ... (24 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :actor individual-person; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :actor 疫情; 疫情 :mod COVID-19; COVID-19; 震荡-00 :mod 反复; 震荡-00 :aspect process; and :op2 渡过-01 ... (23 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 计划 :topic 专题; 完成-01 :manner 成功; and :temporal 同时; and :purpose 缓解-01
  you have, the gold does not: have-role-91 :ARG1 他; have-role-91; have-role-91 :ARG2 编者; 编者 :mod organization; organization; organization :name name; name :op1 "维基百科"; 工作 :place organization; organization; organization :name name; name; name :op1 "维基百科"; 落下-01 :polarity -; 落下-01 :mod 也 ... (8 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod 至-01; 至-01 ... (16 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity; date-entity :year 2022; 分卷 :mod 所有; 分卷 :temporal date-interval ... (28 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 发挥-01 :aspect performance; 爆发-01 :ARG0 小宇宙 ... (6 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :polarity -; have-cause-91 :ARG2 推动-01 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)) ... (28 more)
  you have, the gold does not: (document-creation-time :overlap 今日(s1)); (今日(s1) :overlap date-entity(s1)); (今日(s1) :contained 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (直言-01(s1) :overlap 重考-00(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 重考-00(s1)); (author :neutral-affirmative 考入-01(s1)); (考生(s1) :same-entity 他(s1)); (他(s1) :same-entity 其(s1)); (他(s1) :same-entity 其(s1)); (考试(s1) :same-entity DSE(s1)); (DSE(s1) :same-entity DSE(s1)); (表示-01(s2) :after 发挥-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :after 感到-01(s2)); (感到-01(s2) :after 下定-01(s2)); (下定-01(s2) :after 退学-01(s2)); (退学-01(s2) :overlap 重考-00(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 希望-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定-01(s2)); (author :full-affirmative 重考-00(s2)) ... (60 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (22 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :theme event; event; event :name name; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 and; and; and :op1 考生; 考生 ... (34 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG0 person ... (32 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 发挥-01 :ARG1 科; 科 :quant 一; event :part 科; event; event :name name; event :temporal 去年 ... (44 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定 ... (17 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 一个; 一个; 决定-01 :mod 痛苦; 痛苦; identity-91 :aspect state; but-91 :ARG2 让-02 ... (25 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG1 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持 ... (29 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG3 原因; 原因 :mod 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect activity; 表示-01 :temporal 提到-01; 提到-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-01 ... (56 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情 ... (26 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :undergoer individual-person; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; 染疫-00 :temporal 震荡-00; 震荡-00; 震荡-00 :theme 疫情; 疫情 :mod COVID-19; COVID-19; 震荡-00 :mod 反复; 震荡-00 :aspect activity; and :op2 渡过-01 ... (26 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance; and :temporal 同时; and :purpose 缓解-01; 缓解-01 :aspect performance
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :polarity -; 落下-03 :ARG0 他; have-org-role-92 :ARG1 他; have-org-role-92; have-org-role-92 :ARG2 organization; organization; organization :name name; name :op1 "维基百科"; have-org-role-92 :ARG3 编者; 落下-03 :ARG1 工作; 工作 :place organization; 落下-03 :mod 也 ... (9 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (43 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 人 :quant 一 ... (13 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一件; 一件; 事 :mod 坏; 坏; identity-91 :polarity -; identity-91 :frequency 有时 ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)) ... (30 more)
  you have, the gold does not: (document-creation-time :depends-on 今日(s1)); (今日(s1) :contained 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (document-creation-time :overlap have-mod-91(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative 重考-00(s1)); (author :partial-affirmative 坚定-01(s1)); (author :neutral-affirmative 考入-01(s1)); (考生(s1) :same-entity 他(s1)); (document-creation-time :before 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 下定-01(s2)); (下定-01(s2) :before 入学-00(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定-01(s2)); (author :full-affirmative 重考-00(s2)); (author :full-affirmative 入学-00(s2)); (考生(s1) :same-entity individual-person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (event(s1) :same-entity event(s2)); (重考-00(s1) :same-entity 重考-00(s2)) ... (46 more)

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
    :snt1 (s1b / and
        :op1 (s1c / 重创-01
            :ARG0 (s1d / 暴雨)
            :ARG1 (s1e / and
                :op1 (s1f / city
                    :name (s1g / name :op1 "香港"))
                :op2 (s1h / city
                    :name (s1i / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1j / 出现-01
            :ARG0 (s1k / 地
                :quant (s1l / 多))
            :ARG1 (s1m / and
                :op1 (s1n / 水浸-00
                    :aspect process)
                :op2 (s1o / 倾泻-00
                    :undergoer (s1p / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1q / and
        :op1 (s1r / 启动-01
            :ARG0 s1f
            :ARG1 (s1u / 情况
                :mod (s1v / 极端)
                :mod (s1w / 为期
                    :quant 16
                    :unit (s1x / 小时)))
            :aspect performance)
        :op2 (s1y / 形容-03
            :ARG0 (s1z / 当局)
            :ARG1 (s1a2 / 雨势
                :place s1f)
            :ARG2 (s1b2 / 遇
                :mod (s1c2 / 五百年)
                :quant (s1d2 / 一)
                :aspect state)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-03
        :ARG1 (s2c / 暴雨)
        :place (s2d / 区
            :mod (s2e / 各)
            :part-of (s2f / city
                :name (s2g / name :op1 "香港")))
        :temporal (s2h / date-entity
            :day 7
            :mod (s2i / 起))
        :mod (s2j / 普遍)
        :ARG1-of (s2k / 影响-01
            :ARG0 (s2l / 云带
                :mod (s2m / 残留-00
                    :actor (s2n / natural-disaster
                        :name (s2o / name :op1 "海葵"))
                    :aspect state))
            :ARG1 s2d
            :aspect process)
        :aspect process)
    :op2 (s2p / 涌入-01
        :ARG0 (s2q / 洪水)
        :ARG1 (s2r / and
            :op1 (s2s / 大堂
                :part-of (s2u / station
                    :name (s2v / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2w / 月台
                :part-of s2u))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :ARG1-of (s3e / 邻近-00
                :undergoer (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant (s3i / 一)
            :unit (s3j / 个))
        :aspect state)
    :op2 (s3k / 淹没-01
        :ARG1 (s3l / 餐厅
            :mod (s3m / 底层
                :mod (s3n / 地下)))
        :temporal (s3o / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3q / 洪水)
        :ARG1 (s3r / 电梯
            :mod (s3s / 扶手))
        :aspect state)
    :op4 (s3t / 漂浮-01
        :ARG0 (s3u / 杂物
            :example (s3v / 桌椅))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有)
            :mod (s4h / 几乎)
            :place (s4i / city
                :name (s4j / name :op1 "香港")))
        :mod (s4k / 都)
        :duration (s4l / temporal-quantity
            :quant (s4m / 数)
            :unit (s4n / 小时))
        :temporal (s4o / 直至
            :op1 (s4p / 恢复-01
                :ARG0 s4c
                :temporal (s4q / 下午)
                :aspect performance))
        :aspect performance)
    :op2 (s4r / 需要-01
        :ARG0 (s4s / 站点
            :quant (s4t / 多)
            :unit (s4u / 个)
            :mod (s4v / 港铁))
        :ARG1 (s4w / 关闭-01
            :ARG1 s4s
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / government-organization
            :name (s5d / name :op1 "天文台")
            :mod (s5e / 气象)
            :mod (s5f / 机构))
        :ARG1 (s5g / 信号
            :mod (s5h / 暴雨)
            :mod (s5i / 警告)
            :mod (s5j / and
                :op1 (s5k / 黄色)
                :op2 (s5l / 红色)
                :op3 (s5m / 黑色
                    :mod (s5n / 级别
                        :ARG1-of (s5o / have-degree-91
                            :ARG2 (s5p / 高)
                            :ARG3 (s5q / 最))))))
        :duration (s5r / temporal-quantity
            :quant (s5s / 两)
            :unit (s5t / 小时)
            :mod (s5u / 内))
        :mod (s5v / 相继)
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5x / 黑雨)
        :duration (s5y / 超过
            :op1 (s5z / temporal-quantity
                :quant 16
                :unit (s5a2 / 小时)))
        :mod (s5b2 / 一共)
        :aspect performance))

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
                :mod (s6k / 全)
                :mod (s6l / 港))
            :aspect performance)
        :op3 (s6m / 上班-01
            :polarity -
            :actor (s6n / 上班族
                :quant (s6o / 大部分))
            :aspect state))
    :snt2 (s6p / 指-02
        :ARG0 (s6q / government-organization
            :name (s6r / name :op1 "医管局")
            :mod (s6s / 公立)
            :mod (s6t / 医疗)
            :mod (s6u / 机构))
        :ARG1 (s6v / and
            :op1 (s6w / 受伤-01
                :ARG0 (s6x / 人
                    :quant 110)
                :temporal (s6y / date-entity
                    :weekday 星期五
                    :dayperiod 下午)
                :place (s6z / 暴雨)
                :aspect performance)
            :op2 (s6a2 / 送院-00
                :undergoer s6x
                :aspect performance)
            :op3 (s6b2 / have-mod-91
                :ARG1 (s6c2 / 情况
                    :possessor-of (s6d2 / 人
                        :quant (s6e2 / 四)))
                :ARG2 (s6f2 / 严重)
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / government-organization
            :name (s7d / name :op1 "天文台"))
        :ARG1 (s7e / 雨量
            :quant (s7f / distance-quantity
                :quant 158.1
                :unit (s7g / 毫米))
            :mod (s7h / 每)
            :mod (s7i / 小时))
        :temporal (s7j / date-interval
            :op1 (s7k / date-entity
                :weekday 星期四
                :dayperiod 晚
                :time 23h00m)
            :op2 (s7l / date-entity
                :dayperiod 午夜))
        :aspect performance)
    :op2 (s7m / 创下-01
        :ARG0 s7e
        :ARG1 (s7n / have-degree-91
            :ARG1 s7e
            :ARG2 (s7o / 高)
            :ARG3 (s7p / 最))
        :temporal (s7q / 以来
            :op1 (s7r / date-entity
                :year 1884)
            :mod (s7s / 纪录-00
                :aspect state))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-00
                :actor (s8g / 河
                    :quant (s8h / 一))
                :aspect state))
        :mod (s8i / 同样)
        :aspect process)
    :op2 (s8j / 遭遇-01
        :ARG0 (s8k / 出入口
            :part-of (s8l / station
                :name (s8m / name :op1 "深圳" :op2 "火车站")
                :ARG1-of (s8n / 位于-00
                    :place (s8o / city-district
                        :name (s8p / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8q / 水浸-00
            :aspect process)
        :mod (s8r / 同样)
        :aspect performance)
    :op3 (s8s / 困-01
        :ARG1 (s8t / 人
            :quant (s8u / 一百
                :mod (s8v / 约)))
        :place (s8w / 站内)
        :aspect state)
    :op4 (s8x / 停驶-00
        :actor (s8y / 列车
            :ARG1-of (s8z / 开往-00
                :source s8d
                :goal (s8a2 / 地
                    :quant (s8b2 / 多))
                :aspect performance))
        :mod (s8c2 / 要)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant (s9d / distance-quantity
                :quant 465.5
                :unit (s9e / 毫米))
            :duration (s9f / temporal-quantity
                :quant 12
                :unit (s9g / 小时)))
        :temporal (s9h / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9i / 创下-01
        :ARG0 s9c
        :ARG1 (s9j / 新高
            :temporal (s9k / 以来
                :op1 (s9l / 纪录-00
                    :aspect state)))
        :place (s9m / 当地)
        :mod (s9n / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / and
        :op1 (s10e / 开始-01
            :ARG0 s10b
            :ARG1 (s10f / 排洪-01
                :ARG0 s10b
                :aspect process)
            :mod (s10g / 会)
            :temporal (s10h / date-entity
                :time 00h15m)
            :aspect performance)
        :op2 (s10i / 加大-01
            :ARG0 s10b
            :ARG1 (s10j / 流量
                :mod (s10k / 排洪))
            :temporal (s10l / 后
                :op1 (s10m / temporal-quantity
                    :quant (s10n / 三)
                    :unit (s10o / 小时)))
            :aspect performance))
    :temporal (s10p / date-entity
        :weekday 星期五
        :dayperiod 午夜)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-01
            :temporal (s11f / date-entity
                :time 00h00m)
            :aspect process)
        :temporal (s11g / date-entity
            :day 7
            :time 23h44m)
        :aspect performance)
    :op2 (s11h / 指-02
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 接获-01
                :ARG0 s11c
                :ARG1 (s11l / 通知
                    :source (s11m / city
                        :name (s11n / name :op1 "深圳")))
                :manner (s11o / 提早
                    :quant (s11p / temporal-quantity
                        :quant 45
                        :unit (s11q / 分钟)))
                :aspect performance)
            :op2 (s11r / 联络-01
                :ARG0 s11c
                :ARG1 (s11s / 部门
                    :mod (s11t / 各))
                :ARG2 (s11u / 准备-00
                    :aspect process)
                :aspect performance))
        :aspect performance)
    :op3 (s11v / 表示-01
        :ARG0 s11i
        :ARG1 (s11w / 关系-00
            :polarity -
            :ARG1 (s11x / 水浸-00
                :place (s11y / 区
                    :quant (s11z / 多))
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
            :place (s12f / city
                :name (s12g / name :op1 "香港")))
        :ARG2 (s12h / 遇
            :mod (s12i / 五百)
            :mod (s12j / 年)
            :quant (s12k / 一)
            :aspect state)
        :aspect performance)
    :op2 (s12l / have-quant-91
        :ARG1 (s12m / 概率
            :mod (s12n / 达到-01
                :ARG0 (s12o / 雨势
                    :mod (s12p / 如此))
                :ARG1 s12o
                :frequency (s12q / 每年)
                :manner (s12r / 按照
                    :op1 (s12s / 雨量
                        :mod (s12t / 记载)
                        :mod (s12u / 过往)))
                :aspect performance))
        :ARG2 (s12v / 千分之二)
        :aspect state)
    :op3 (s12w / 应对-01
        :ARG0 s12c
        :mod (s12x / 难)
        :mod (s12y / 大幅)
        :manner (s12z / 提早)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / have-cause-91
        :ARG1 (s13i / 预告-01
            :ARG0 (s13j / person
                :refer-person 1st
                :refer-number plural)
            :mod (s13k / 无法)
            :mod (s13l / 大幅)
            :mod (s13m / 提早)
            :manner (s13n / 应对-01
                :ARG0 s13j
                :ARG1 (s13o / natural-disaster
                    :name (s13p / name :op1 "台风" :op2 "苏拉"))
                :temporal (s13q / 之前))
            :aspect performance)
        :ARG2 (s13r / and
            :op1 (s13s / have-mod-91
                :ARG1 (s13t / 雨势)
                :ARG2 (s13u / 大
                    :degree (s13v / 非常)
                    :degree (s13w / 非常))
                :topic (s13x / 雨
                    :quant (s13y / 这)
                    :unit (s13z / 场))
                :aspect state)
            :op2 (s13a2 / 提及-00
                :actor (s13b2 / 同事)
                :theme (s13c2 / 遇
                    :mod (s13d2 / 五百)
                    :mod (s13e2 / 年)
                    :quant (s13f2 / 一)
                    :actor (s13g2 / 它
                        :refer-person 3rd
                        :refer-number singular)
                    :aspect state)
                :aspect performance)
            :op3 (s13h2 / and
                :op1 (s13i2 / have-mod-91
                    :ARG1 s13x
                    :ARG2 (s13j2 / 大
                        :mod (s13k2 / 又))
                    :aspect state)
                :op2 (s13l2 / have-mod-91
                    :ARG1 s13x
                    :ARG2 (s13m2 / 突然
                        :mod (s13n2 / 又))
                    :aspect state))
            :op4 (s13o2 / have-mod-91
                :ARG1 (s13p2 / 程度
                    :mod (s13q2 / 预测-01
                        :mod (s13r2 / 可)
                        :aspect process))
                :ARG2 (s13s2 / 低
                    :degree (s13t2 / 很))
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / but-91
        :ARG1 (s14c / and
            :op1 (s14d / 宣布-01
                :ARG0 (s14e / government-organization
                    :name (s14f / name :op1 "政府"))
                :ARG1 (s14g / 启动-01
                    :ARG1 (s14h / 状况
                        :mod (s14i / 极端))
                    :aspect performance)
                :temporal (s14j / date-entity
                    :dayperiod 清晨
                    :time 05h30m)
                :aspect performance)
            :op2 (s14k / 要求-02
                :ARG0 s14e
                :ARG1 (s14l / 学校
                    :quant (s14m / 所有))
                :ARG2 (s14n / 停课-01
                    :ARG0 s14l
                    :aspect performance)
                :aspect performance))
        :ARG2 (s14o / 呼吁-01
            :ARG0 s14e
            :ARG1 (s14p / 雇主)
            :ARG2 (s14q / 参考-01
                :ARG0 s14p
                :ARG1 (s14r / 情况
                    :mod (s14s / 台风))
                :purpose (s14t / 安排-01
                    :ARG0 s14p
                    :mod (s14u / 弹性)
                    :mod (s14v / 工作)
                    :aspect performance)
                :mod (s14w / 要)
                :aspect activity)
            :mod (s14x / 只)
            :temporal (s14y / 直至
                :op1 (s14z / 另发-00
                    :actor s14e
                    :theme (s14a2 / 指引
                        :ARG1-of (s14b2 / 指-02
                            :ARG1 (s14c2 / 要求-02
                                :polarity -
                                :ARG1 (s14d2 / 雇员
                                    :subtraction (s14e2 / 人员
                                        :mod (s14f2 / 必要)))
                                :ARG2 (s14g2 / 返回-01
                                    :ARG1 s14d2
                                    :ARG2 (s14h2 / 地点
                                        :mod (s14i2 / 工作))
                                    :aspect performance)
                                :mod (s14j2 / 应)
                                :aspect performance)
                            :aspect performance))
                    :temporal (s14k2 / date-entity
                        :dayperiod 早上
                        :time 07h00m
                        :mod (s14l2 / 许))
                    :mod (s14m2 / 才)
                    :aspect performance))
            :aspect performance))
    :snt2 (s14n2 / and
        :op1 (s14o2 / 解释-01
            :ARG0 (s14p2 / 当局)
            :ARG3 (s14q2 / identity-91
                :ARG1 s14a2
                :ARG2 (s14r2 / 资料
                    :mod (s14s2 / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14t2 / 指-02
            :ARG0 s14p2
            :ARG1 (s14u2 / 行之有效-00
                :ARG1 (s14v2 / 机制)
                :aspect state)
            :mod (s14w2 / 又)
            :aspect performance)
        :op3 (s14x2 / 回应-01
            :polarity -
            :ARG0 s14p2
            :ARG1 (s14y2 / 要求-02
                :polarity -
                :reason (s14z2 / umr-unknown)
                :temporal (s14a3 / 启动-01
                    :ARG1 (s14b3 / 情况
                        :mod (s14c3 / 极端))
                    :aspect performance)
                :mod (s14d3 / 一并)
                :aspect performance)
            :mod (s14e3 / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 紧急)
            :mod (s15e / 短讯)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / 使用-01
                    :ARG1 (s15h / monetary-quantity
                        :quant (s15i / 一亿五千万)
                        :unit (s15j / 港元))
                    :aspect performance)
                :aspect performance))
        :temporal (s15k / 暴雨)
        :aspect performance)
    :op2 (s15l / 说-01
        :ARG0 (s15m / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15o / have-org-role-92
                :ARG2 (s15p / government-organization
                    :name (s15q / name :op1 "政务司"))
                :ARG3 (s15r / 司长
                    :mod (s15s / 副))))
        :ARG1 (s15t / have-cause-91
            :ARG1 (s15u / 必要-00
                :polarity -
                :ARG1 (s15v / 使用-01
                    :ARG1 s15c
                    :purpose (s15w / 发信-00
                        :purpose (s15x / 告知-01
                            :ARG1 (s15y / 情况
                                :mod (s15z / 明显
                                    :degree (s15a2 / 如此)))
                            :ARG2 (s15b2 / 市民)
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :ARG2 (s15c2 / 认为-01
                :ARG0 (s15d2 / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15e2 / 知道-01
                    :ARG0 (s15f2 / 公众
                        :quant (s15g2 / 所有)
                        :mod (s15h2 / 清醒)
                        :mod (s15i2 / 都))
                    :ARG1 (s15j2 / 降-03
                        :ARG1 (s15k2 / 暴雨)
                        :aspect process)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1j)
               (s1j :overlap s1n)
               (s1j :overlap s1o)
               (document-creation-time :before s1r)
               (document-creation-time :before s1y)
               (s1y :overlap s1b2)
               (document-creation-time :before s2b)
               (s2b :contained s2h)
               (s2b :overlap s2k)
               (document-creation-time :before s2p)
               (document-creation-time :before s3k)
               (s3k :contained s3o)
               (s3k :overlap s3p)
               (s3k :overlap s3t)
               (document-creation-time :overlap s3b)
               (document-creation-time :before s4b)
               (s4b :before s4p)
               (s4p :overlap s4q)
               (document-creation-time :before s4r)
               (s4r :before s4w)
               (document-creation-time :before s5b)
               (s5b :before s5w)
               (document-creation-time :before s6c)
               (s6c :before s6i)
               (s6c :overlap s6m)
               (document-creation-time :before s6p)
               (s6p :after s6w)
               (s6w :before s6a2)
               (s6w :contained s6y)
               (s6w :overlap s6b2)
               (document-creation-time :before s7b)
               (s7b :contained s7j)
               (s7b :before s7m)
               (document-creation-time :before s8b)
               (s8b :overlap s8j)
               (s8b :overlap s8s)
               (s8b :overlap s8x)
               (s8x :overlap s8z)
               (document-creation-time :before s9b)
               (s9b :contained s9h)
               (s9b :before s9i)
               (document-creation-time :before s10a)
               (s10a :contained s10p)
               (s10a :before s10e)
               (s10e :overlap s10h)
               (s10e :before s10i)
               (s10i :overlap s10l)
               (document-creation-time :before s11b)
               (s11b :contained s11g)
               (s11b :before s11e)
               (s11e :overlap s11f)
               (document-creation-time :before s11h)
               (s11h :after s11k)
               (s11k :before s11r)
               (document-creation-time :before s11v)
               (document-creation-time :before s12b)
               (s12b :overlap s12h)
               (document-creation-time :overlap s12l)
               (document-creation-time :before s12w)
               (document-creation-time :before s13a)
               (s13a :overlap s13i)
               (s13a :overlap s13s)
               (s13a :overlap s13a2)
               (document-creation-time :before s14d)
               (s14d :contained s14j)
               (s14d :before s14g)
               (s14d :overlap s14k)
               (s14k :before s14n)
               (s14d :overlap s14o)
               (s14o :before s14z)
               (s14z :overlap s14k2)
               (s14z :before s14b2)
               (s14b2 :before s14c2)
               (document-creation-time :before s14o2)
               (s14o2 :overlap s14t2)
               (s14o2 :overlap s14x2)
               (document-creation-time :before s15b)
               (s15b :after s15f)
               (document-creation-time :before s15l)
               (s15l :overlap s15c2)
               (s15c2 :overlap s15e2))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1j)
            (author :full-affirmative s1n)
            (author :full-affirmative s1o)
            (author :full-affirmative s1r)
            (author :full-affirmative s1y)
            (author :full-affirmative s1b2)
            (author :full-affirmative s2b)
            (author :full-affirmative s2k)
            (author :full-affirmative s2p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3k)
            (author :full-affirmative s3p)
            (author :full-affirmative s3t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4p)
            (author :full-affirmative s4r)
            (author :full-affirmative s4w)
            (author :full-affirmative s5b)
            (author :full-affirmative s5w)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s6w)
            (author :full-affirmative s6a2)
            (author :full-affirmative s6b2)
            (author :full-affirmative s7b)
            (author :full-affirmative s7m)
            (author :full-affirmative s8b)
            (author :full-affirmative s8j)
            (author :full-affirmative s8s)
            (author :full-affirmative s8x)
            (author :full-affirmative s8z)
            (author :full-affirmative s9b)
            (author :full-affirmative s9i)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10f)
            (author :full-affirmative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11r)
            (author :full-affirmative s11v)
            (author :full-negative s11w)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12l)
            (author :full-affirmative s12n)
            (author :full-affirmative s12w)
            (author :full-affirmative s13a)
            (author :full-affirmative s13i)
            (author :full-affirmative s13s)
            (author :full-affirmative s13a2)
            (author :full-affirmative s13c2)
            (author :full-affirmative s13i2)
            (author :full-affirmative s13l2)
            (author :full-affirmative s13o2)
            (author :full-affirmative s14d)
            (author :full-affirmative s14g)
            (author :full-affirmative s14k)
            (author :full-affirmative s14n)
            (author :full-affirmative s14o)
            (author :full-affirmative s14q)
            (author :full-affirmative s14z)
            (author :full-affirmative s14b2)
            (author :partial-negative s14c2)
            (author :full-affirmative s14o2)
            (author :full-affirmative s14q2)
            (author :full-affirmative s14t2)
            (author :full-affirmative s14u2)
            (author :full-negative s14x2)
            (author :full-negative s14y2)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15l)
            (author :full-affirmative s15c2)
            (author :full-affirmative s15e2)
            (author :full-affirmative s15j2)
            (author :full-negative s15u))
    :coref ((s1f :same-entity s2f)
            (s1d :same-entity s2c)
            (s1a2 :same-entity s1h)
            (s1h :same-entity s12e)
            (s1d :same-entity s13t)
            (s2f :same-entity s4i)
            (s1h :same-entity s12h)
            (s12h :same-entity s13c2)
            (s1r :same-event s6c)
            (s6c :same-event s14g)
            (s14g :same-event s14a3)
            (s3q :same-entity s2q)
            (s8c :same-entity s2c)
            (s5c :same-entity s7c)
            (s10b :same-entity s8d)
            (s8d :same-entity s11m)
            (s10f :same-event s11e)
            (s11a2 :same-event s11e)
            (s12c :same-entity s11c)
            (s13b :same-entity s14e)
            (s14p2 :same-entity s14e)
            (s14a2 :same-entity s14a2)
            (s11x :same-event s8q)
            (s7e :same-entity s9c)
            (s13o :same-entity s1d)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1a2 / and
        :op1 (s1c / 重创-01
            :ARG0 (s1b / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1h / city
                    :name (s1n1 / name :op1 "香港"))
                :op2 (s1z / city
                    :name (s1n2 / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1d / 多地)
            :ARG1 (s1a4 / and
                :op1 (s1f / 水浸-00
                    :aspect process)
                :op2 (s1l / 倾泻-00
                    :undergoer (s1m / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a5 / and
        :op1 (s1q / 启动-01
            :ARG0 s1h
            :ARG1 (s1j / 情况
                :mod (s1k / 极端)
                :duration (s1u / temporal-quantity
                    :quant 16
                    :unit (s1v / 小时)))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1g / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1w / 遇
                :mod (s1fy / 五百年)
                :quant (s1o1 / 一)
                :aspect state)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2d / 降-03
        :ARG1 (s2b / 暴雨)
        :place (s2r / 各区
            :part-of (s2h / city
                :name (s2n / name :op1 "香港")))
        :temporal (s2t / date-entity
            :day 7
            :mod (s2q / 起))
        :mod (s2p / 普遍)
        :cause (s2y / 影响-01
            :ARG0 (s2c / 云带
                :mod (s2m / 残留)
                :part-of (s2s / natural-disaster
                    :name (s2n2 / name :op1 "海葵")
                    :mod (s2w / 风暴)))
            :aspect state)
        :aspect process)
    :op2 (s2e / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2g / and
            :op1 (s2l / 大堂
                :part-of (s2z / station
                    :name (s2n3 / name :op1 "黄大仙")
                    :mod (s2k / company
                        :name (s2n4 / name :op1 "港铁"))))
            :op2 (s2y2 / 月台
                :part-of s2z))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / building
            :name (s3n / name :op1 "黄大仙" :op2 "中心")
            :ARG1-of (s3l / 邻近-00
                :ARG2 (s3m / 地铁站)
                :aspect state))
        :ARG2 (s3z / 重灾区
            :mod (s3o / 另)
            :quant (s3q / 一个))
        :aspect state)
    :op2 (s3e / 淹没-01
        :ARG1 (s3r / 餐厅
            :mod (s3d / 底层
                :mod (s3g / 地下)))
        :temporal (s3t / date-entity :day 8)
        :aspect performance)
    :op3 (s3j / 浸泡-01
        :ARG0 (s3f / 洪水)
        :ARG1 (s3x / 电梯
            :mod (s3y / 扶手))
        :aspect state)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3w / 杂物
            :example (s3k / 桌椅))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 暂停-01
        :ARG1 (s4v / 服务
            :mod (s4b / and
                :op1 (s4b1 / 巴士)
                :op2 (s4b2 / 电车))
            :mod (s4q / 所有
                :mod (s4j / 几乎))
            :place (s4h / city
                :name (s4n / name :op1 "香港")))
        :mod (s4d / 都)
        :duration (s4u / temporal-quantity
            :quant (s4o / 数)
            :unit (s4x / 小时))
        :temporal (s4z / 直至
            :op1 (s4r / 恢复-01
                :ARG0 s4v
                :temporal (s4w / 下午)
                :aspect performance))
        :aspect performance)
    :op2 (s4g / 需要-02
        :ARG0 (s4k / 站点
            :mod (s4c2 / company
                :name (s4n2 / name :op1 "港铁"))
            :quant (s4m / 多个))
        :ARG2 (s4c / 关闭-01
            :ARG1 s4k
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5o / government-organization
            :name (s5n / name :op1 "天文台")
            :mod (s5q / 气象)
            :mod (s5j / 机构))
        :ARG1 (s5x / 信号
            :mod (s5w / 警告)
            :mod (s5b / 暴雨)
            :mod (s5c / and
                :op1 (s5c1 / 黄色)
                :op2 (s5c2 / 红色)
                :op3 (s5c3 / 黑色
                    :mod (s5l / 级别
                        :ARG1-of (s5h / have-degree-91
                            :ARG2 (s5g / 高)
                            :ARG3 (s5z / 最))))))
        :duration (s5d / 两小时)
        :mod (s5r / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5k / 黑雨)
        :ARG2 (s5m / more-than
            :op1 (s5u / temporal-quantity
                :quant 16
                :unit (s5t / 小时)))
        :mod (s5y / 一共)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6s / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6j / 情况
                :mod (s6k / 极端))
            :mod (s6y / 又)
            :mod (s6f / 首次)
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6x / 学校
                :mod (s6q / 港
                    :mod (s6z / 全)))
            :aspect performance)
        :op3 (s6u / 上班-01
            :polarity -
            :ARG0 (s6r / 上班族
                :quant (s6d / 大部分))
            :aspect state))
    :snt2 (s6c / 指-02
        :ARG0 (s6m / government-organization
            :name (s6n / name :op1 "医管局")
            :mod (s6o / 公立)
            :mod (s6p2 / 医疗)
            :mod (s6l / 机构))
        :ARG1 (s6a2 / and
            :op1 (s6e / 受伤-01
                :ARG0 (s6p / person
                    :quant 110)
                :temporal (s6w / date-entity
                    :weekday 星期五
                    :dayperiod 下午)
                :cause (s6h / 暴雨)
                :aspect performance)
            :op2 (s6g2 / 送院-00
                :undergoer s6p
                :aspect performance)
            :op3 (s6i / 严重-01
                :ARG0 (s6v / 情况
                    :possessor (s6w2 / person
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7r / 录得-01
        :ARG0 (s7o / government-organization
            :name (s7n / name :op1 "天文台"))
        :ARG1 (s7y / 雨量
            :quant (s7u / distance-quantity
                :quant 158.1
                :unit (s7v / 毫米))
            :mod (s7e / 小时
                :quant (s7k / 每)))
        :temporal (s7i2 / date-interval
            :op1 (s7d / date-entity
                :weekday 星期四
                :dayperiod 晚
                :time 23h00m)
            :op2 (s7d2 / date-entity
                :dayperiod 午夜))
        :aspect performance)
    :op2 (s7c / 创下-01
        :ARG0 s7y
        :ARG1 (s7g / 高
            :ARG1-of (s7h / have-degree-91
                :ARG3 (s7z / 最))
            :mod (s7i / 纪录)
            :temporal (s7t / date-entity
                :year 1884
                :mod (s7w / 以来)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8b / 暴雨)
        :ARG1 (s8c / city
            :name (s8n / name :op1 "深圳")
            :mod (s8g / 隔
                :mod (s8h / 河
                    :quant (s8o / 一))))
        :mod (s8m / 同样)
        :aspect state)
    :op2 (s8e / 遭遇-01
        :ARG0 (s8i / 出入口
            :part-of (s8t / station
                :name (s8n2 / name :op1 "深圳" :op2 "火车站")
                :place (s8l / city-district
                    :name (s8n3 / name :op1 "罗湖"))))
        :ARG1 (s8f / 水浸-00
            :aspect process)
        :mod (s8m2 / 同样)
        :aspect performance)
    :op3 (s8k / 困-01
        :ARG1 (s8p / person
            :quant 100
            :mod (s8x / 约))
        :ARG2 (s8z / 站内)
        :aspect state)
    :op4 (s8d / 停驶-00
        :ARG1 (s8r / 列车
            :ARG0-of (s8v / 开往-01
                :ARG1 s8c
                :ARG2 (s8w / 地
                    :quant (s8q / 多))
                :aspect activity))
        :mod (s8u / 要)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9r / 录得-01
        :ARG1 (s9y / 降雨量
            :quant (s9u / distance-quantity
                :quant 465.5
                :unit (s9v / 毫米))
            :duration (s9d / temporal-quantity
                :quant 12
                :unit (s9h / 小时)))
        :temporal (s9t / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9y
        :ARG1 (s9g / 新高
            :temporal (s9w / 以来
                :op1 (s9i / 纪录)))
        :place (s9p / 当地)
        :mod (s9m / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10e / 表示-01
    :ARG0 (s10c / city
        :name (s10n / name :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10b / 开始-01
            :ARG1 (s10p / 排洪-01
                :ARG0 s10c
                :aspect activity)
            :temporal (s10t / date-entity :time 00h15m)
            :mod (s10m / 会)
            :aspect performance)
        :op2 (s10j / 加大-01
            :ARG0 s10c
            :ARG1 (s10l / 流量
                :mod (s10p2 / 排洪-01
                    :ARG0 s10c
                    :aspect activity))
            :temporal (s10h / temporal-quantity
                :quant 三
                :unit (s10u / 小时)
                :mod (s10w / 后))
            :aspect performance))
    :temporal (s10f / date-entity
        :weekday 星期五
        :dayperiod 午夜)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11p / 预告-01
        :ARG0 (s11g2 / government-organization
            :name (s11n / name :op1 "港府"))
        :ARG1 (s11h / 排洪-01
            :temporal (s11z0 / date-entity :time 00h00m)
            :aspect activity)
        :temporal (s11d / date-entity
            :day 7
            :time 23h44m)
        :aspect performance)
    :op2 (s11o / 指-02
        :ARG0 (s11f / 官员)
        :ARG1 (s11b / and
            :op1 (s11r / 接获-01
                :ARG0 s11f
                :ARG1 (s11q / 通知-01
                    :ARG0 (s11c / city
                        :name (s11n2 / name :op1 "深圳"))
                    :aspect performance)
                :manner (s11x / 提早-01
                    :ARG2 (s11u / temporal-quantity
                        :quant 45
                        :unit (s11v / 分钟))
                    :aspect performance)
                :aspect performance)
            :op2 (s11l / 联络-01
                :ARG0 s11f
                :ARG1 (s11k / 部门
                    :mod (s11j / 各))
                :purpose (s11z / 准备-01
                    :aspect activity)
                :aspect performance))
        :aspect performance)
    :op3 (s11t / 表示-01
        :ARG0 s11f
        :ARG1 (s11y / 关系-00
            :polarity -
            :ARG1 (s11w / 水浸-00
                :place (s11i / 区
                    :quant (s11m / 多))
                :aspect process)
            :ARG2 (s11e / 排洪-01
                :aspect activity)
            :mod (s11s / 直接)
            :mod (s11s2 / 似乎)
            :aspect state)
        :mod (s11y2 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12g / government-organization
            :name (s12n / name :op1 "港府"))
        :ARG1 (s12y0 / 雨势
            :possessor (s12h0 / city
                :name (s12n2 / name :op1 "香港")))
        :ARG2 (s12y / 遇
            :frequency (s12t / temporal-quantity
                :quant 500
                :unit (s12u / 年))
            :quant (s12o / 一)
            :aspect state)
        :aspect performance)
    :op2 (s12i / identity-91
        :ARG1 (s12p / 概率
            :mod (s12k / 达到-01
                :ARG0 (s12r / 雨势
                    :mod (s12q / 如此))
                :frequency (s12f / 每年)
                :manner (s12m / 按照
                    :op1 (s12l / 雨量
                        :mod (s12j / 记载)
                        :mod (s12e / 过往)))
                :aspect performance))
        :ARG2 (s12z / 千分之二)
        :aspect state)
    :op3 (s12h / 应对-01
        :ARG0 s12g
        :mod (s12d / 难)
        :mod (s12c / 以)
        :manner (s12b / 提早-01
            :degree (s12v / 大幅)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13p / individual-person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13o / have-org-role-92
            :ARG2 (s13g / government-organization
                :name (s13n2 / name :op1 "政务司"))
            :ARG3 (s13d / 司长)))
    :ARG1 (s13c / and
        :op1 (s13h1 / have-mod-91
            :ARG1 (s13y / 雨势)
            :ARG2 (s13b / 大
                :degree (s13f / 非常)
                :degree (s13f2 / 非常))
            :topic (s13r / 大雨
                :quant (s13q / 这)
                :unit (s13u / 场))
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13t / 它)
            :ARG2 (s13w / 遇
                :frequency (s13x / temporal-quantity
                    :quant 500
                    :unit (s13z / 年))
                :quant (s13o1 / 一))
            :manner (s13j / 提及-00
                :ARG0 (s13k / 同事)
                :aspect performance)
            :aspect state)
        :op3 (s13a / and
            :op1 (s13h2 / have-mod-91
                :ARG1 (s13v / 雨)
                :ARG2 (s13b2 / 大)
                :aspect state)
            :op2 (s13h3 / have-mod-91
                :ARG1 s13v
                :ARG2 (s13b3 / 突然)
                :aspect state))
        :op4 (s13e / have-cause-91
            :ARG1 (s13m / 预告-01
                :ARG0 (s13we / person
                    :refer-person 1st
                    :refer-number plural)
                :mod (s13wu / 无法)
                :manner (s13ti / 提早-01
                    :degree (s13dm / 大幅)
                    :aspect performance)
                :compared-to (s13ru / 如
                    :op1 (s13yd / 应对-01
                        :ARG0 s13we
                        :ARG1 (s13tf / natural-disaster
                            :name (s13n3 / name :op1 "苏拉")
                            :mod (s13tf2 / 台风))
                        :temporal (s13zh / 之前)
                        :aspect performance))
                :aspect performance)
            :ARG2 (s13h4 / have-mod-91
                :ARG1 (s13cd / 程度
                    :mod (s13yc / 预测-01
                        :mod (s13ke / 可)
                        :aspect activity))
                :ARG2 (s13lw / 低
                    :degree (s13hn / 很))
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / but-91
        :ARG1 (s14a1 / and
            :op1 (s14x / 宣布-01
                :ARG0 (s14g / 政府)
                :ARG1 (s14y / 启动-01
                    :ARG0 s14g
                    :ARG1 (s14z / 状况
                        :mod (s14j / 极端))
                    :aspect performance)
                :temporal (s14t / date-entity
                    :dayperiod 清晨
                    :time 05h30m)
                :aspect performance)
            :op2 (s14r / 要求-02
                :ARG0 s14g
                :ARG1 (s14s / 学校
                    :quant (s14q / 所有))
                :ARG2 (s14k / 停课-01
                    :ARG0 s14s
                    :aspect performance)
                :aspect performance))
        :ARG2 (s14a2 / and
            :op1 (s14c / 呼吁-01
                :ARG0 s14g
                :ARG1 (s14e / 雇主)
                :ARG2 (s14p / 参考-01
                    :ARG0 s14e
                    :ARG1 (s14f / 情况
                        :mod (s14h / 台风))
                    :purpose (s14w / 作-01
                        :ARG0 s14e
                        :ARG1 (s14v / 安排
                            :mod (s14u / 工作)
                            :mod (s14d / 弹性))
                        :aspect performance)
                    :aspect activity)
                :mod (s14o / 只)
                :aspect performance)
            :op2 (s14i / 发-00
                :ARG0 s14g
                :ARG1 (s14m / 指引
                    :ARG1-of (s14n / 指-02
                        :ARG1 (s14l / 要求-02
                            :polarity -
                            :mod (s14ya / 应)
                            :ARG0 s14g
                            :ARG1 (s14gu / 雇员
                                :mod (s14wa / 外
                                    :op1 (s14ry / 人员
                                        :mod (s14bi / 必要))))
                            :ARG2 (s14fa / 返回-01
                                :ARG0 s14gu
                                :ARG1 (s14di / 地点
                                    :mod (s14gz / 工作))
                                :aspect performance)
                            :aspect performance)
                        :aspect performance))
                :mod (s14ca / 另)
                :mod (s14ci / 才)
                :temporal (s14zi / 直至
                    :op1 (s14ti / date-entity
                        :dayperiod 早上
                        :time 07h00m
                        :mod (s14xu / 许)))
                :aspect performance)))
    :snt2 (s14aa / and
        :op1 (s14jj / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG3 (s14ii / identity-91
                :ARG1 (s14zy / 指引)
                :ARG2 (s14zl / 资料
                    :mod (s14bc / 补充)))
            :aspect performance)
        :op2 (s14zz / 指-02
            :ARG0 s14dj
            :ARG1 (s14xx / 行之有效-01
                :ARG0 (s14jz / 机制)
                :aspect state)
            :mod (s14yy / 又)
            :aspect performance)
        :op3 (s14hh / 回应-01
            :polarity -
            :ARG0 s14dj
            :ARG2 (s14rr / have-reason-91
                :ARG1 (s14yq / 要求-02
                    :polarity -
                    :ARG0 s14dj
                    :temporal (s14qq / 启动-01
                        :ARG1 (s14jq / 情况
                            :mod (s14jx / 极端))
                        :aspect performance)
                    :mod (s14yb / 一并)
                    :aspect performance)
                :ARG2 (s14uk / umr-unknown))
            :manner (s14zm / 正面)
            :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15u / 使用-01
        :polarity -
        :ARG1 (s15s / 系统
            :mod (s15j / 紧急)
            :mod (s15d / 短讯)
            :ARG1-of (s15b / 搭建-00
                :instrument (s15m / monetary-quantity
                    :quant (s15q / 一亿五千万)
                    :unit (s15h / 港元))
                :aspect performance))
        :temporal (s15r / 暴雨)
        :aspect performance)
    :op2 (s15c / 说-01
        :ARG0 (s15p / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15o / have-org-role-92
                :ARG2 (s15g / government-organization
                    :name (s15n2 / name :op1 "政务司"))
                :ARG3 (s15v / 司长
                    :mod (s15w / 副))))
        :ARG1 (s15e / have-cause-91
            :ARG1 (s15h2 / have-mod-91
                :polarity -
                :ARG1 (s15f / 发信-00
                    :instrument s15s
                    :purpose (s15k / 告知-01
                        :ARG2 (s15l / 市民)
                        :ARG1 (s15x / 情况
                            :mod (s15y / 明显)
                            :degree (s15z / 如此))
                        :aspect performance)
                    :aspect performance)
                :ARG2 (s15t / 必要)
                :aspect state)
            :ARG2 (s15i / 认为-01
                :ARG0 (s15we / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15kn / 知道-01
                    :ARG0 (s15pu / 公众
                        :quant (s15al / 所有)
                        :mod (s15cl / 清醒))
                    :ARG1 (s15dr / 降-03
                        :ARG1 (s15bs / 暴雨))
                    :mod (s15dm / 都)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s2t)
               (document-creation-time :depends-on s3t)
               (document-creation-time :depends-on s6w)
               (document-creation-time :depends-on s7i2)
               (document-creation-time :depends-on s9t)
               (document-creation-time :depends-on s10f)
               (document-creation-time :depends-on s11d)
               (document-creation-time :depends-on s14t)
               (document-creation-time :before s1c)
               (document-creation-time :before s1o)
               (document-creation-time :before s1f)
               (document-creation-time :before s1l)
               (document-creation-time :before s1q)
               (document-creation-time :before s1x)
               (document-creation-time :overlap s1w)
               (s1c :overlap s1o)
               (s1q :after s1c)
               (document-creation-time :before s2d)
               (s2t :contained s2d)
               (s2d :overlap s2y)
               (s2d :overlap s2e)
               (document-creation-time :before s3e)
               (s3t :contained s3e)
               (s3e :overlap s3j)
               (s3e :overlap s3p)
               (s3e :overlap s3l)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s4s)
               (s4s :before s4r)
               (document-creation-time :before s4g)
               (s4g :before s4c)
               (document-creation-time :before s5f)
               (s5f :overlap s5v)
               (document-creation-time :before s6s)
               (document-creation-time :before s6t)
               (document-creation-time :before s6u)
               (document-creation-time :before s6c)
               (s6w :contained s6e)
               (s6e :before s6g2)
               (s6c :after s6e)
               (document-creation-time :overlap s6i)
               (document-creation-time :before s7r)
               (s7i2 :contained s7r)
               (s7r :overlap s7c)
               (document-creation-time :before s8y)
               (document-creation-time :before s8e)
               (document-creation-time :before s8f)
               (document-creation-time :before s8k)
               (document-creation-time :before s8d)
               (s8y :overlap s8e)
               (s8e :overlap s8k)
               (s8k :overlap s8d)
               (s8v :before s8d)
               (document-creation-time :before s9r)
               (s9t :contained s9r)
               (s9r :overlap s9c)
               (document-creation-time :before s10e)
               (s10f :contained s10e)
               (s10e :after s10b)
               (s10t :depends-on s10f)
               (s10b :overlap s10t)
               (s10b :before s10j)
               (s10h :depends-on s10t)
               (s10h :contained s10j)
               (s10p :overlap s10b)
               (s10p2 :overlap s10j)
               (document-creation-time :before s11p)
               (s11d :contained s11p)
               (s11p :after s11h)
               (s11p :after s11r)
               (s11r :overlap s11q)
               (s11r :before s11l)
               (s11l :before s11z)
               (document-creation-time :before s11o)
               (document-creation-time :before s11t)
               (document-creation-time :overlap s11y)
               (document-creation-time :before s11w)
               (document-creation-time :before s12x)
               (document-creation-time :overlap s12y)
               (document-creation-time :overlap s12i)
               (document-creation-time :overlap s12k)
               (document-creation-time :before s12h)
               (s12h :overlap s12b)
               (document-creation-time :before s13s)
               (document-creation-time :overlap s13h1)
               (document-creation-time :overlap s13i)
               (document-creation-time :overlap s13h2)
               (document-creation-time :overlap s13h3)
               (document-creation-time :before s13m)
               (s13m :overlap s13ti)
               (s13m :after s13yd)
               (s13j :before s13s)
               (document-creation-time :overlap s13h4)
               (s13yc :overlap s13h4)
               (document-creation-time :before s14x)
               (s14t :contained s14x)
               (s14x :before s14y)
               (document-creation-time :before s14r)
               (s14r :before s14k)
               (document-creation-time :before s14c)
               (s14c :overlap s14p)
               (s14p :before s14w)
               (document-creation-time :before s14i)
               (s14ti :contained s14i)
               (s14i :before s14n)
               (s14n :overlap s14l)
               (s14l :before s14fa)
               (document-creation-time :before s14jj)
               (document-creation-time :before s14zz)
               (document-creation-time :overlap s14xx)
               (document-creation-time :before s14hh)
               (s14hh :overlap s14yq)
               (s14yq :overlap s14qq)
               (document-creation-time :before s15u)
               (s15u :overlap s15r)
               (document-creation-time :before s15b)
               (s15b :before s15u)
               (document-creation-time :before s15c)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15kn)
               (s15kn :overlap s15dr)
               (document-creation-time :overlap s15h2)
               (document-creation-time :before s15f)
               (s15f :before s15k))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1o)
            (author :full-affirmative s1f)
            (author :full-affirmative s1l)
            (author :full-affirmative s1q)
            (author :full-affirmative s1x)
            (s1x :full-affirmative s1w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2y)
            (author :full-affirmative s2e)
            (author :full-affirmative s3i)
            (author :full-affirmative s3l)
            (author :full-affirmative s3e)
            (author :full-affirmative s3j)
            (author :full-affirmative s3p)
            (author :full-affirmative s4s)
            (author :full-affirmative s4r)
            (author :full-affirmative s4g)
            (author :partial-affirmative s4c)
            (author :full-affirmative s5f)
            (author :full-affirmative s5v)
            (author :full-affirmative s6s)
            (author :full-affirmative s6t)
            (author :full-negative s6u)
            (author :full-affirmative s6c)
            (author :full-affirmative s6e)
            (author :full-affirmative s6g2)
            (author :full-affirmative s6i)
            (author :full-affirmative s7r)
            (author :full-affirmative s7c)
            (author :full-affirmative s8y)
            (author :full-affirmative s8e)
            (author :full-affirmative s8f)
            (author :full-affirmative s8k)
            (author :full-affirmative s8v)
            (author :partial-affirmative s8d)
            (author :full-affirmative s9r)
            (author :full-affirmative s9c)
            (author :full-affirmative s10e)
            (author :full-affirmative s10b)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s10p2)
            (author :full-affirmative s11p)
            (author :full-affirmative s11h)
            (author :full-affirmative s11o)
            (author :full-affirmative s11r)
            (author :full-affirmative s11q)
            (author :full-affirmative s11x)
            (author :full-affirmative s11l)
            (author :full-affirmative s11z)
            (author :full-affirmative s11t)
            (author :full-negative s11y)
            (author :full-affirmative s11w)
            (author :full-affirmative s11e)
            (author :full-affirmative s12x)
            (author :full-affirmative s12y)
            (author :full-affirmative s12i)
            (author :full-affirmative s12k)
            (author :full-negative s12h)
            (author :full-affirmative s12b)
            (author :full-affirmative s13s)
            (author :full-affirmative s13h1)
            (author :full-affirmative s13i)
            (author :full-affirmative s13h2)
            (author :full-affirmative s13h3)
            (author :full-affirmative s13j)
            (author :full-negative s13m)
            (author :full-negative s13ti)
            (author :full-affirmative s13yd)
            (author :full-affirmative s13h4)
            (author :full-affirmative s13yc)
            (author :full-affirmative s14x)
            (author :full-affirmative s14y)
            (author :full-affirmative s14r)
            (author :full-affirmative s14k)
            (author :full-affirmative s14c)
            (author :full-affirmative s14p)
            (author :full-affirmative s14w)
            (author :full-affirmative s14i)
            (author :full-affirmative s14n)
            (author :full-negative s14l)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14jj)
            (author :full-affirmative s14zz)
            (author :full-affirmative s14xx)
            (author :full-negative s14hh)
            (author :full-negative s14yq)
            (author :full-affirmative s14qq)
            (author :full-negative s15u)
            (author :full-affirmative s15b)
            (author :full-affirmative s15c)
            (author :full-affirmative s15i)
            (author :full-affirmative s15kn)
            (author :full-affirmative s15dr)
            (author :full-negative s15h2)
            (author :full-negative s15f)
            (author :full-negative s15k))
    :coref ((s1h :same-entity s2h)
            (s2h :same-entity s4h)
            (s1h :same-entity s12h0)
            (s1z :same-entity s8c)
            (s8c :same-entity s10c)
            (s10c :same-entity s11c)
            (s1b :same-entity s2b)
            (s2b :same-entity s6h)
            (s2b :same-entity s13r)
            (s2b :same-entity s15bs)
            (s1j :same-entity s6j)
            (s6j :same-entity s14jq)
            (s1y :same-entity s12y0)
            (s1y :same-entity s13y)
            (s1w :same-entity s12y)
            (s12y :same-entity s13w)
            (s1f :same-event s8f)
            (s8f :same-event s11w)
            (s1g :same-entity s12g)
            (s1g :same-entity s14dj)
            (s2z :same-entity s3c)
            (s6g :same-entity s14g)
            (s6s :same-event s14y)
            (s10p :same-event s11h)
            (s10p :same-event s11e)
            (s14m :same-entity s14zy)
            (s6t :same-event s14k)
            (s5o :same-entity s7o)
            (s6x :same-entity s14s)
            (s14y :same-event s14qq)
            (s13yd :same-event s12h)
            (s13m :same-event s12b)
            (s6k :same-entity s14j)
            (s2c :same-entity s2s))
)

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
  the gold has, you do not: 地 :part and; 地 :mod 多; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; and :op2 倾泻-01; 倾泻-01; 倾泻-01 :ARG1 山泥; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity ... (11 more)
  you have, the gold does not: 地 :quant 多; and :op1 水浸-00; 水浸-00; 水浸-00 :aspect process; and :op2 倾泻-00; 倾泻-00; 倾泻-00 :undergoer 山泥; 倾泻-00 :aspect process; 启动-01 :ARG0 city; 情况 :mod 为期; 为期; 为期 :quant 16; 为期 :unit 小时; 雨势 :place city ... (7 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵 ... (14 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :mod 各; 各; city :part 区; 降-03 :temporal date-entity; date-entity :mod 起; 降-03 :mod 普遍; 影响-01 :ARG1 降-03; 云带 :mod 残留-00; 残留-00 ... (13 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; 重灾区 :quant 1; and-91 :op2 淹没-01; 餐厅 :place 底层; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91 ... (4 more)
  you have, the gold does not: and :op1 identity-91; 邻近-00 :ARG1 building; 邻近-00; 邻近-00 :undergoer 地铁站; 邻近-00 :aspect state; 重灾区 :quant 一; 一; and :op2 淹没-01; 餐厅 :mod 底层; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; and :op4 漂浮-01; 杂物 :example 桌椅
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至 :op1 下午; and-91 :op3 需要-01 ... (2 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :mod 几乎; 服务 :place city; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; 直至 :op1 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 下午 ... (5 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 发出-01 :temporal 内; 内 :quant 2; 内 :unit 小时; 发出-01 :manner 相继; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name ... (7 more)
  you have, the gold does not: 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 气象; government-organization :mod 机构; 机构; 黑色 :mod 级别; 发出-01 :duration temporal-quantity; temporal-quantity :quant 两; 两; temporal-quantity :mod 内; 发出-01 :mod 相继; 维持-01 :ARG1 黑雨; 黑雨 ... (8 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班-01 :ARG0 上班族; 上班族 :mod 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; identity-91 :ARG1 government-organization ... (19 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :mod 全; 学校 :mod 港; and :op3 上班-01; 上班-01 :actor 上班族; 上班族 :quant 大部分; and :snt2 指-02; government-organization :mod 公立; government-organization :mod 医疗; government-organization :mod 机构; and :op1 受伤-01 ... (12 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; 雨量 :quant 158.1; 雨量 :unit 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91 ... (9 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 158.1; distance-quantity :unit 毫米; 雨量 :mod 每; 每; 雨量 :mod 小时; 小时; 录得-01 :temporal date-interval ... (13 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :aspect performance; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; 遭遇-01 :ARG1 浸-01; 浸-01; 浸-01 :ARG2 水; 水 ... (17 more)
  you have, the gold does not: 隔-00 :ARG1 city; 隔-00; 隔-00 :actor 河; 河 :quant 一; 一; 隔-00 :aspect state; 影响-01 :aspect process; station :part 出入口; 位于-00 :ARG1 station; 位于-00; 位于-00 :place city-district; 位于-00 :aspect state; 遭遇-01 :ARG1 水浸-00; 水浸-00 ... (17 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :quant 465.5; 降雨量 :unit 毫米; 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; exist-91 :ARG2 纪录 ... (2 more)
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 465.5; distance-quantity :unit 毫米; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高 ... (9 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; temporal-quantity :quant 3; 星期五; 午夜
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect process; 开始-01 :mod 会; 会; 开始-01 :temporal date-entity; 开始-01 :aspect performance; 加大-01 :ARG0 city; 流量 :mod 排洪; 排洪; temporal-quantity :quant 三 ... (1 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 排洪-01 :aspect activity; 23h44m; 接获-01 :temporal 提早-01; 提早-01; 提早-01 :ARG2 temporal-quantity; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15; s11x15; 准备-02 :aspect process; 指-02 :aspect state; 表示-01 :ARG0 government-organization; 表示-01 :ARG1 exist-91 ... (16 more)
  you have, the gold does not: 排洪-01 :aspect process; 接获-01 :manner 提早; 提早; 提早 :quant temporal-quantity; 联络-01 :ARG2 准备-00; 准备-00; 准备-00 :aspect process; 指-02 :aspect performance; 表示-01 :ARG0 官员; 表示-01 :ARG1 关系-00; 关系-00; 关系-00 :polarity -; 关系-00 :ARG1 水浸-00; 水浸-00 ... (12 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 500; temporal-quantity :unit 年; 遇-01 :aspect habitual ... (29 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :place city; 形容-03 :ARG2 遇; 遇; 遇 :mod 五百; 五百; 遇 :mod 年; 遇 :quant 一; 一; 遇 :aspect state ... (24 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92 ... (54 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 预告-01; person :refer-person 1st; 预告-01 :mod 无法; 无法; 预告-01 :mod 大幅; 预告-01 :mod 提早; 提早; 预告-01 :manner 应对-01 ... (63 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 宣布-01 :ARG0 政府; 政府; 清晨; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; 呼吁-01 :ARG0 政府; 雇主 ... (50 more)
  you have, the gold does not: and :snt1 but-91; but-91 :ARG1 and; 宣布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; and :op2 要求-02; 要求-02 :ARG0 government-organization; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; 呼吁-01 :ARG0 government-organization ... (49 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统 ... (10 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument 使用-01; monetary-quantity :quant 一亿五千万; 一亿五千万; 使用-01 :aspect performance; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :ARG1 have-cause-91; have-cause-91 ... (24 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (author :full-affirmative 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)) ... (132 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (出现-01(s1) :overlap 水浸-00(s1)); (出现-01(s1) :overlap 倾泻-00(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (形容-03(s1) :overlap 遇(s1)); (author :full-affirmative 水浸-00(s1)); (author :full-affirmative 倾泻-00(s1)); (author :full-affirmative 遇(s1)); (雨势(s1) :same-entity city(s1)); (document-creation-time :before 降-03(s2)); (降-03(s2) :contained date-entity(s2)); (降-03(s2) :overlap 影响-01(s2)); (document-creation-time :before 涌入-01(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :contained date-entity(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :overlap identity-91(s3)); (洪水(s3) :same-entity 洪水(s2)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (恢复-01(s4) :overlap 下午(s4)); (document-creation-time :before 需要-01(s4)); (需要-01(s4) :before 关闭-01(s4)); (city(s2) :same-entity city(s4)) ... (99 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; and :op2 倾泻-01; 倾泻-01; 倾泻-01 :ARG1 山泥; 倾泻-01 :aspect process ... (10 more)
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; and :op1 水浸-00; 水浸-00; 水浸-00 :aspect process; and :op2 倾泻-00; 倾泻-00; 倾泻-00 :undergoer 山泥; 倾泻-00 :aspect process; 启动-01 :ARG0 city; 形容-03 :ARG2 遇; 遇; 遇 :mod 五百年; 五百年 ... (3 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster ... (11 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 各区; city :part 各区; 降-03 :temporal date-entity; date-entity :mod 起; 降-03 :mod 普遍; 降-03 :cause 影响-01; 云带 :mod 残留; 残留; natural-disaster :part 云带; name :op1 "海葵"; natural-disaster :mod 风暴 ... (11 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; 重灾区 :quant 1; 重灾区 :unit 个; 个; and-91 :op2 淹没-01; 餐厅 :place 底层; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; and-91 :op4 漂浮-01 ... (6 more)
  you have, the gold does not: and :op1 identity-91; 邻近-00 :ARG1 building; 邻近-00; 邻近-00 :ARG2 地铁站; 邻近-00 :aspect state; 重灾区 :quant 一个; 一个; and :op2 淹没-01; 餐厅 :mod 底层; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; and :op4 漂浮-01; 杂物 :example 桌椅
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至 :op1 下午; and-91 :op3 需要-01; 需要-01 ... (7 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :mod 所有; 服务 :place city; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; 直至 :op1 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 下午; and :op2 需要-02 ... (11 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 发出-01 :temporal 内; 内; 内 :quant 2; 内 :unit 小时; 发出-01 :manner 相继; 维持-01 :ARG1 natural-disaster; natural-disaster ... (8 more)
  you have, the gold does not: 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 气象; government-organization :mod 机构; 机构; 黑色 :mod 级别; 发出-01 :duration 两小时; 两小时; 发出-01 :mod 相继; 维持-01 :ARG1 黑雨; 黑雨; 维持-01 :ARG2 more-than; more-than ... (3 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 机构 ... (19 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :mod 港; and :op3 上班-01; 上班族 :quant 大部分; and :snt2 指-02; government-organization :mod 公立; government-organization :mod 医疗; government-organization :mod 机构; and :op1 受伤-01; 受伤-01 :ARG0 person; person ... (9 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; 雨量 :quant 158.1; 雨量 :unit 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91 :ARG2 高; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity ... (10 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 158.1; distance-quantity :unit 毫米; 雨量 :mod 小时; 小时; 小时 :quant 每; 每; 录得-01 :temporal date-interval ... (12 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :aspect performance; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; 遭遇-01 :ARG1 浸-01; 浸-01; 浸-01 :ARG2 水; 水 ... (14 more)
  you have, the gold does not: city :mod 隔; 隔; 隔 :mod 河; 河 :quant 一; 一; 影响-01 :aspect state; station :part 出入口; station :place city-district; 遭遇-01 :ARG1 水浸-00; 水浸-00; 水浸-00 :aspect process; and :op3 困-01; 困-01 :ARG1 person; person ... (9 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :quant 465.5; 降雨量 :unit 毫米; 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 465.5; distance-quantity :unit 毫米; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高 ... (6 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :temporal date-entity; 00h15m; 流量 :aspect performance; 加大-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity :quant 3; 星期五; 午夜
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 开始-01 :temporal date-entity; 开始-01 :mod 会; 会; 开始-01 :aspect performance; 加大-01 :ARG0 city; 排洪-01 :ARG0 city; 排洪-01 :aspect activity; 加大-01 :temporal temporal-quantity; temporal-quantity :quant 三; temporal-quantity :mod 后
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 23h44m; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 联络-01 :ARG0 government-organization; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15; s11x15; 准备-02 :aspect process; 指-02 :aspect state ... (18 more)
  you have, the gold does not: 接获-01 :ARG0 官员; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 通知-01 :aspect performance; 接获-01 :manner 提早-01; 提早-01 :aspect performance; 联络-01 :ARG0 官员; 联络-01 :purpose 准备-01; 准备-01; 准备-01 :aspect activity; 指-02 :aspect performance; 表示-01 :ARG0 官员; 表示-01 :ARG1 关系-00 ... (16 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91 ... (26 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇; 遇; 遇 :frequency temporal-quantity; 遇 :quant 一; 一; 遇 :aspect state; 形容-03 :aspect performance; and :op2 identity-91 ... (24 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 大-01 :aspect state ... (49 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree 非常; 大 :degree 非常; 非常; have-mod-91 :topic 大雨; 大雨 :quant 这 ... (61 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 清晨; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01 ... (39 more)
  you have, the gold does not: and :snt1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; but-91 :ARG2 and; and :op1 呼吁-01; 情况 :mod 台风; 参考-01 :purpose 作-01; 作-01 :ARG1 安排 ... (46 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :ARG1 系统; 搭建-01; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01 ... (15 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-00 :ARG1 系统; 搭建-00; 搭建-00 :instrument monetary-quantity; monetary-quantity :quant 一亿五千万; 一亿五千万; 搭建-00 :aspect performance; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副 ... (24 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (author :full-affirmative 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)) ... (124 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 水浸-00(s1)); (document-creation-time :before 倾泻-00(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :overlap 遇(s1)); (启动-01(s1) :after 重创-01(s1)); (author :full-affirmative 水浸-00(s1)); (author :full-affirmative 倾泻-00(s1)); (形容-03(s1) :full-affirmative 遇(s1)); (document-creation-time :depends-on date-entity(s2)); (document-creation-time :before 降-03(s2)); (date-entity(s2) :contained 降-03(s2)); (降-03(s2) :overlap 影响-01(s2)); (降-03(s2) :overlap 涌入-01(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (云带(s2) :same-entity natural-disaster(s2)); (document-creation-time :depends-on date-entity(s3)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (淹没-01(s3) :overlap 邻近-00(s3)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative 邻近-00(s3)); (station(s2) :same-entity building(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)) ... (158 more)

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
