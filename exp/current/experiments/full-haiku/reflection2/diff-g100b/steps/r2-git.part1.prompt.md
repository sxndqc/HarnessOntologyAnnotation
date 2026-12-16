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

- Put `:aspect` on every event in the graph. Never put `:modal-strength` in the graph. Give modality at document level instead: `(author :full-affirmative X)` for each asserted event, and `:full-negative` for an event with `:polarity -`. Never give a modal triple to a root `and`/`consecutive`, a person, a name or another non-event.
- Write a full, well-formed graph for every sentence, to the last one. A run that degrades into fragments, or into empty or unparsable graphs, loses whole sentences. Use only roles from the spec. Never write invented or PropBank-style labels: no `:ARGM-ADV`, `:tool`, `:destination`, `:benefactive`, `:audience`, `:same-event-marker`, `:location`, `:poss`, `:time` outside date-entity, and nothing ending in `?` (`:purpose?`, `:ARG2?`). Never write `...`. Define every variable with a concept at its first use, and close every `(`.
- Time values: write clock times as one quoted string, `:time "07:58:09"`. A bare 07:58:09 breaks the parse. 上午 → `:dayperiod 上午` or `:mod 上午`.
- Concepts are the Chinese tokens of the sentence as written: 后, 之前, 从小, 多次, 更多, 孩子, 之间. Never translate them, even for units or roles: write 美元, not dollar; 天, not day; 妻子, not wife; 月, 年. Do not merge space-separated tokens into one concept: 团长 :mod 副, 总监 :mod 音乐, 赛季 :mod 团体, 形式 :mod 队制, 广告 :mod 电视, 发布会 :topic 香水. Do not split one token either. A name keeps its tokens: "海蒂·克隆" is one `:op1`; 中横公路 → `(road :name (name :op1 "中横公路"))`.
- Predicate senses: look the lemma up before writing -00. Senses checked so far:
  - 进行 = 进行-01 (an activity being carried out; gold also used -04).
  - 来到-01 (ARG0 comer, ARG1 place) and 前往-01 (ARG0, ARG1 goal); not `:goal`.
  - 回到-01, 胜出-01, 包含-01 (ARG0 the whole, ARG1 the part included), 用作-01 (ARG1 thing used, ARG2 use).
  - 协助-02 (ARG0 helper, ARG1 person helped, ARG2 task).
  - 有别 = 有别-01 (ARG0); 作为-01 (ARG1 thing used, ARG2 used as).
  - 认为 = 认为-01 (ARG1 the content clause); 认为-02 only for "regard X as Y".
  - 通过 a test = 通过-03, 通过 a law = 通过-01. 接触-00, 吹奏-00. 成长-01 (performance). 提案-01 with ARG0 the proposer.
- Modal verbs that are words of the sentence become concepts. 须/必须/要 (obligation) → `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`, the obligated event inside it. At document level write `(author :full-affirmative 须-node)` and `(须-node :unspecified event)`. 可/可以 (may) is not a concept: give its event `(author :neutral-affirmative event)`. 会 (future or habitual) adds nothing: the event stays full-affirmative. 不应/不可/不能 → `:polarity -` on the event.
- Quantities:
  - A classifier becomes `:unit` on its noun: `(设计师 :quant 16 :unit 位)`, also 款, 名, 个, 辆, 部, 套, 则, 次, 所, 处, 份.
  - An ordinal with a measure word: `(ordinal-entity :value 11 :unit 季/届)`.
  - Money: `(monetary-quantity :quant 1000 :unit 美元)`. Units stay as written: 5.6 万元 → `:quant 5.6 :unit 万元`.
  - 一些/许多/所有/几十/十余/多家 go in `:quant`; 每/每位 go in `:mod`.
  - Years and days: `temporal-quantity :unit 年/天`; age `:unit 岁`.
- "X 有 N 美元 的 预算 和 M 天 的 时间 完成 作品" → `(have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 monetary-quantity)) :op2 (时间 :ARG1-of (identity-91 :ARG2 temporal-quantity))) :purpose (完成-01 :ARG0 X :ARG1 作品))`. Do not use `:duration` here, and do not attach the money with `:mod`.
- People and names:
  - A named person is `individual-person`. An overt 他 is `(individual-person :refer-person 3rd :refer-number singular)`; 我们 is `:refer-person 1st :refer-number plural`; 咱 is `incl`.
  - A dropped subject is `(sX / implicit-argument)`.
  - Magazines (美丽佳人) → `magazine`. 台湾 → `region`. Roads → `road`. Companies → `company`. Teams (梦之队) → `organization`. 解放军 → `armed-organization`. 中国 → `country`. 学院/大学 → `university`/`school`. 美术馆 → `museum`. Programmes → `show`. Festivals → `festival`. Honours → `award`.
- Office or role nouns: write the role noun as the node, as in `(总监 :ARG3-of (have-org-role-91 :ARG2 organization))`, or put the role on the person: `(person :ARG1-of (have-org-role-91 :ARG2 org :ARG3 教宗))`. The gold writes `-91` here, not `-92`. For a spouse: `(徐榛蔚 … :ARG1-of (have-rel-role-91 :ARG2 husband-node :ARG4 妻子))`.
- Copulas 是/为 (本季 为 团体赛季, 主持人 为 X, 本集 为 回顾) → `identity-91 :ARG1 subject :ARG2 predicate`, with `:aspect state`. Never `have-role-91` or `是-01` for these. A noun apposed to a name (超级名模 海蒂·克隆, 知名演员 X) → `(individual-person :ARG1-of (identity-91 :ARG2 名模))`. "X 人" (person from X) → `(人 :place …)`.
- Existence and properties:
  - 有 meaning "there is Y at X" → `exist-91 :ARG1 location :ARG2 theme`, with 只 in `:mod` and `:polarity -` for 没有.
  - 婚姻 是 一男一女 之间 → `(exist-91 :ARG1 (之间 :op1 (and :op1 男 :op2 女)) :ARG2 婚姻)`.
  - An adjective predicate (人数不均, 不统一) → `have-mod-91`.
- Relative clauses: the modified noun stays the node in its slot, and the verb hangs from it with `:ARGn-of`.
  - 由惠普公司提供的软件 → `(软件 :ARG1-of (提供-01 :ARG0 company))`.
  - 胜出的模特儿 → `(模特儿 :ARG0-of 胜出-01)`.
  - Never put the verb in a list where the noun should be.
  - 机会 to do V → `(机会 :ARG1-of (identity-91 :ARG2 V))`.
  - In "X 的 Y", X is `:possessor` (a person or an organization) or `:mod`/`:topic` (a thing). Never point `:ARG1-of` at a plain noun.
- Clause links:
  - 因…而 / 由于 / 因为 / 鉴于…关系 → `:reason` or `have-reason-91 :ARG1 result :ARG2 reason`. A physical cause (受地震影响而封闭) may be `:cause`.
  - 虽然…但 / 但 / 不过 / 却 between clauses → `but-91 :ARG1 first clause :ARG2 the 但 clause`, or `contrast-91`. Never `and-contrast`, never `have-concession-91`.
  - Narrative sequences (并, 之后, 后来, 从此, 随后, 结果) → `consecutive`. Use `and` only for parallel facts.
  - Sentence-initial 例如 → `(have-example-91 :ARG2 main event)`. Do not invent an ARG1.
- Temporal clauses take their event as `:op1` of the Chinese word, attached with `:temporal`: `(后 :op1 回到-01)`, `(期间 :op1 工作-01)`, `(时 :op1 发生-01)`, `(截至 :op1 date-entity)`. 四个月内 → `(内 :op1 temporal-quantity)`. Other time expressions:
  - 1968 年 底 → `(底 :part-of date-entity)`.
  - 翌年, 事先, 早前, 过往 → their own concepts, under `:temporal`.
  - A span: `(间 :op1 date :op2 date)` or `between`.
- Adverbs: 先后, 曾, 才, 也, 还, 甚至, 连续, 同样, 并, 都, 却, 仍然, 分别, 只好, 不仅 → `:mod` on the event. 再次 → `:frequency`. 亲自 → `:manner`. 一直 → `:temporal` or `:mod`.
- Lists ending in 等: `head-noun :example (and :op1 … :opN 等)`. 例如/如 → `:example`.
- Purpose and causatives:
  - 到 X 招生 → `到-01 :ARG1 X :purpose 招生-01`.
  - 以 X 为灵感/作为材料, 设计… → `(作为-01 / 为-02 … :purpose 设计-01)`.
  - 运用 X 设计 Y → `运用-01 :purpose 设计-01`.
  - 前往 X 汲取灵感 → `前往-01 :purpose 汲取-01`.
  - 让 → `让-02 :ARG1 causee :ARG2 event`. 呼吁 → `呼吁-01 :ARG2 action`.
  - For a design made for someone (为 X 设计), attach X as `:affectee`.
- Aspect:
  - A single act is `performance`, even a contest entry (争取 头衔) or a scheduled event.
  - Repeated acts over years are `habitual`.
  - Holding a post, possession, identity and 享受 are `state`.
  - A learning process is `process`.
  - Don't call a single event `activity`.
- Reported speech (表示, 称, 认为, 宣布, 指出): the content clause is ARG1. Do not write `:quote` from the content back to the reporting verb. Put modality of the content with the speaker or the reporting event as conceiver if you like: `(表示-node :full-affirmative content-event)`.
- Document-level temporal:
  - For a narrative or report in past tense (a reality show season, news), link every sentence's main event `(document-creation-time :before main-event)`. Use `:overlap` only for a state still true.
  - Do not use `present-reference`/`future-reference` for events. They are only for vague time words like 如今.
  - Link each date-entity to its event: `(date :overlap event)`. Link an absolute date to `root` with `:contained`.
  - Link the other events of a sentence to its main event with `:overlap`/`:before`/`:after`.
  - Every event needs a temporal parent, so do not stop after a few links.
- Coreference: chain every entity mentioned again across sentences: people (pronouns and implicit-argument nodes included), organizations, places (纽约), magazines, 本季, teams, 评审.
  - Always earlier `:same-entity` later, sentence by sentence.
  - Use entity variables only, never a name node, an event or a root.
  - An event mentioned again (地震 as event, 通过) is `:same-event`.
  - A subgroup (剩下的十强设计师 of all 设计师) is `:subset-of`.

The practice material is given to you in 3 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0005)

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
(s1a / and
    :op1 (s1g / 毕业-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "于海")
            :ARG1-of (identity-91 :ARG2 (s1j / 指挥家 :mod 军旅)))
        :ARG1 (s1x / and
            :op1 (s1xs / school :name (s1xn / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1xu / university :name (s1xun / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op2 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1m / armed-organization :name (s1mn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2x / implicit-argument)
        :ARG1 (s2l / and
            :op1 (s2e / 演奏员)
            :op2 (s2c / 指挥)
            :op3 (s2q / 队长 :mod (s2yd / 乐队))
            :op4 (s2v / 团长 :mod (s2f / 副))
            :op5 (s2t / 团长))
        :temporal (s2d / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2h / 任-01
        :ARG0 s2x
        :ARG1 (s2z / 总监 :mod 音乐 :part-of (s2o / armed-organization :name (s2on / name :op1 "解放军" :op2 "军乐团")))
        :mod (s2n / 现)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3r / and
            :op1 (s3w1 / 委员 :mod (s3z1 / 政协 :mod 全国 :mod (ordinal-entity :value 11 :unit 届)))
            :op2 (s3w2 / 委员 :mod (s3z2 / 文联 :mod 全国))
            :op3 (s3w3 / 主席 :mod (s3z3 / 学会 :mod 管乐 :mod (s3z4 / 音协 :mod 中国)))
            :op4 (s3w4 / 理事 :mod (s3z5 / 协会 :mod 音乐家 :mod 中国)))
        :mod (s3t / 同时)
        :mod (s3al / 也)
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3p
        :ARG1 (s3tj / 津贴 :mod 政府 :mod 特殊
            :ARG1-of (s3y / 颁发-01
                :ARG0 (s3g / government-organization :name (s3gn / name :op1 "国务院"))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91
    :ARG1 (s4h / have-mod-91
        :ARG1 (s4p / individual-person :name (s4n / name :op1 "于海"))
        :ARG2 (s4k / 知名)
        :aspect state)
    :ARG2 (s4t / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥 :mod (s4y / 演奏 :ARG1 (s4g / 国歌)) :topic (s4a / 活动 :mod 庆典 :mod 重大 :mod 国家))
        :frequency (s4m / 多次)
        :aspect habitual)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5pr / 提案-01 :ARG0 s5p :ARG1 (s5l / 立法-01 :ARG1 (s5gs / 国歌)))
        :temporal (s5h / 后 :op1 (s5e / 当选-01
            :ARG0 s5p
            :ARG1 (s5g / 委员 :mod (s5gp / 政协 :mod 全国))
            :temporal (s5z / 自 :op1 (s5d / date-entity :year 2008))
            :aspect performance))
        :duration (s5dd / temporal-quantity :quant 10 :unit 年)
        :mod (s5lx / 连续)
        :mod (s5du / 都)
        :place (s5hm / 会议 :mod (s5zp / 政协 :mod 全国))
        :aspect performance)
    :op2 (s5i / identity-91
        :ARG1 s5p
        :ARG2 (s5b / 建议人 :mod 主要 :topic s5l)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city :name (s6cn / name :op1 "日照"))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6h / city :name (s6hn / name :op1 "高密"))
        :aspect performance)
    :op3 (s6k / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6x / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7e / 参加-01
        :ARG0 (s7p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s7t / 宣传队 :mod 学校)
        :temporal (s7g / 年级 :mod 小学 :ord (ordinal-entity :value 3))
        :aspect performance)
    :op2 (s7l / 开始-01
        :ARG0 s7p
        :ARG1 (s7x / 学习-01
            :ARG0 s7p
            :mod (s7z / 自)
            :ARG1 (s7mz / and :op1 (s7zd / 竹笛) :op2 (s7kk / 口琴) :op3 (s7er / 二胡) :op4 (s7yq / 乐器 :mod 民族))
            :aspect process)
        :mod (s7bing / 并)
        :aspect performance)
    :op3 (s7y / 演奏-01
        :ARG0 s7p
        :ARG1 (s7rs / and :op1 (s7lz / 语录歌) :op2 (s7pd / 片段 :mod 样板戏))
        :instrument (s7ql / 乐器 :quant 一些)
        :temporal (s7ds / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8l / 学习-01
        :ARG0 (s8p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s8m / 音乐)
        :temporal (s8yn / 幼年)
        :manner (s8sx / 摸索-00 :ARG0 s8p)
        :mod (s8zhu / 主要)
        :aspect process)
    :op2 (s8t / 尽显-00
        :ARG1 (s8tt / 天赋 :mod 音乐 :possessor s8p)
        :temporal (s8zh / 之后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9p / individual-person :name (s9n / name :op1 "于海") :age (temporal-quantity :quant 13 :unit 岁))
        :ARG1 (s9ag / 年龄)
        :temporal (s9d / 底 :part-of (s9yr / date-entity :year 1968))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :purpose (s9c / 参加-01
            :ARG0 s9p
            :ARG1 (s9e / armed-organization :name (s9en / name :op1 "工程兵")))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10g / 通过-03
        :ARG0 (s10p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s10t / and :op1 (s10tj / 体检-01 :ARG0 s10p) :op2 (s10z / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10r / have-reason-91
        :ARG1 (s10l / 录取-01 :ARG1 s10p :polarity - :aspect performance)
        :ARG2 (s10rq / 要求 :mod (s10ag / 年龄) :mod (s10wj / 未满))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 到-01
        :ARG0 (s11o / armed-organization :name (s11on / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11p / province :name (s11pn / name :op1 "山东"))
        :purpose (s11z / 招生-01 :ARG0 s11o)
        :temporal (s11dt / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11g / city :name (s11gn / name :op1 "高密") :mod 整个)
        :ARG2 (s11n / 名额 :quant 8 :unit 个)
        :mod (s11only / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / have-reason-91
        :ARG1 (s12x / 入选-01
            :ARG0 (s12p / individual-person :name (s12n / name :op1 "于海"))
            :polarity -
            :aspect performance)
        :ARG2 (s12c / 导致-01
            :ARG0 (s12k / 咳嗽)
            :ARG1 (s12e / exist-91 :ARG1 (s12lg / 肺部) :ARG2 (s12ca / 钙化点) :aspect state))
        :aspect state)
    :ARG2 (s12g / and
        :op1 (s12v / 空缺-00 :ARG0 (s12rs / 临县) :ARG1 (s12m / 名额 :quant 1 :unit 个))
        :op2 (s12rc / 接到-01
            :ARG0 s12p
            :ARG1 (s12tz / 通知 :mod (s12l / 让-02
                :ARG1 s12p
                :ARG2 (s12tj / 体检-01 :ARG0 s12p :frequency (s12f / 再次) :aspect performance)
                :aspect performance))
            :temporal (s12dd / 后 :op1 (s12dq / temporal-quantity :quant 数 :unit 天))
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / consecutive
    :op1 (s13e / 通过-03
        :ARG0 (s13p / individual-person :refer-person 3rd :refer-number singular :age (temporal-quantity :quant 15 :unit 岁))
        :ARG1 (s13t / 体检-01 :ARG0 s13p)
        :temporal (s13l / 后来)
        :mod (s13ang / 顺利)
        :aspect performance)
    :op2 (s13c / 考入-01
        :ARG0 s13p
        :ARG1 (s13m / armed-organization :name (s13mn / name :op1 "解放军" :op2 "军乐团"))
        :manner (s13k / 凭借-01 :ARG0 s13p :ARG1 (s13y / and :op1 (s13ny / 努力) :op2 (s13tf / 天赋)))
        :mod (s13cc / 成功)
        :mod (s13b / 并)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 开始-01
    :ARG0 (s14p / individual-person :name (s14n / name :op1 "于海"))
    :ARG1 (s14l / 学习-01 :ARG0 s14p :ARG1 (s14m / 音乐) :mod (s14z / 正式) :aspect process)
    :temporal (s14h / 之后 :op1 (s14c / 考入-01
        :ARG0 s14p
        :ARG1 (s14x / armed-organization :name (s14xn / name :op1 "解放军" :op2 "军乐团"))
        :aspect performance))
    :mod (s14a2 / 才)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 接触-00
    :ARG0 (s15p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s15w / 乐器 :mod 西洋)
    :polarity -
    :mod (s15wan / 完全)
    :mod (s15g / 过)
    :temporal (s15h / 之前 :op1 (s15l / 离开-01 :ARG0 s15p :ARG1 (s15j / 家乡) :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16p / individual-person :refer-person 3rd :refer-number singular)
    :ARG2 (s16b / 吹奏-00 :ARG0 s16p :ARG1 (s16i / 单簧管) :aspect performance)
    :temporal (s16h / 后 :op1 (s16j / 进入-01
        :ARG0 s16p
        :ARG1 (s16k / organization :name (s16kn / name :op1 "军乐团"))
        :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17r / have-reason-91
        :ARG1 (s17e / exist-91
            :ARG1 (s17k / 学员 :possessor (s17o / armed-organization :name (s17on / name :op1 "解放军" :op2 "军乐团")))
            :ARG2 (s17t / 时间 :mod 学习 :mod 专业 :duration (temporal-quantity :quant 1 :unit 小时))
            :mod (s17mt / 每天)
            :mod (s17zh / 只)
            :aspect state)
        :ARG2 (s17y / 处于-00 :ARG1 (s17h / 时期 :mod 文化大革命) :temporal (s17dn / 当年))
        :aspect state)
    :ARG2 (s17u / and
        :op1 (s17r2 / 利用-01
            :ARG0 (s17p / individual-person :refer-person 3rd :refer-number singular)
            :ARG1 (s17bk / 时间 :mod 休息 :possessor (s17ot / 别人))
            :aspect performance)
        :op2 (s17pr / 练习-01
            :ARG0 s17p
            :ARG1 (s17b2 / 单簧管)
            :mod (s17tt / 偷偷)
            :mod (s17ye / 也)
            :aspect performance)
        :op3 (s17ld / 学习-01
            :ARG0 s17p
            :ARG1 (s17lg / and :op1 (s17sc / 视唱) :op2 (s17lj / 练耳) :op3 (s17lt / 音乐 :mod 理论))
            :aspect process)))

# ::snt 18
# sentence level graph:
(s18a / 掌握-01
    :ARG0 (s18p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领 :mod 乐器 :mod 西洋)
    :manner (s18k / 凭借-01 :ARG0 s18p :ARG1 (s18h / and :op1 (s18q / 勤奋) :op2 (s18w / 悟性)))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19x / 脱颖而出-01
        :ARG0 (s19p / individual-person :name (s19n / name :op1 "于海"))
        :temporal (s19k / 考核 :mod 之后 :mod 中)
        :aspect performance)
    :op2 (s19b / 进入-01
        :ARG0 s19p
        :ARG1 (s19j / 阶段 :mod 学习 :mod 正规 :mod 紧张 :mod (s19yx / 院校))
        :temporal (s19z / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20r / 任-01
        :ARG0 (s20p / individual-person :name (s20n / name :op1 "于海"))
        :ARG1 (s20l / and :op1 (s20e / 演奏员) :op2 (s20c / 指挥) :op3 (s20q / 队长 :mod 乐队) :op4 (s20v / 团长 :mod 副))
        :temporal (s20d / 间
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :mod (s20x / 先后)
        :aspect state)
    :op2 (s20o / 出任-01
        :ARG0 s20p
        :ARG1 (s20t / 团长 :ARG3-of (have-org-role-91 :ARG1 s20p :ARG2 (s20og / armed-organization :name (s20ogn / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20dt / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20f / 担任-01
        :ARG0 s20p
        :polarity -
        :temporal (s20u / 至 :op1 (s20d3 / date-entity :year 2010 :month 7))
        :mod (s20bu / 不再)
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 自办-01
        :ARG0 (s21p / individual-person :name (s21n / name :op1 "于海"))
        :ARG1 (s21x / 学会 :mod 管乐 :mod (s21y / association :name (s21yn / name :op1 "中国" :op2 "音乐家" :op3 "协会")))
        :temporal (s21d / date-entity :year 2004)
        :mod (s21bing / 并)
        :aspect performance)
    :op2 (s21j / 推举-01
        :ARG1 s21p
        :ARG2 (s21z / 主席 :mod 首任)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 举办-01
    :ARG0 (s22i / implicit-argument)
    :ARG1 (s22e / 展演-00
        :mod (s22t / 团队 :mod 管乐 :mod 优秀 :mod 非职业)
        :mod 中国
        :ord (ordinal-entity :value 1 :unit 届))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 放-01
        :ARG0 (s23p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23jl / 精力 :mod 更多)
        :ARG2 (s23m / and
            :op1 (s23t / 推广-01 :ARG0 s23p :ARG1 (s23g / 管乐))
            :op2 (s23n / 普及-01 :ARG0 s23p :ARG1 s23g))
        :temporal (s23h / 后 :op1 (s23dt / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23c / 举办-01
        :ARG0 s23p
        :ARG1 (s23r / 讲座 :mod 音乐 :mod 普及)
        :place (s23s / school :mod 高校 :mod 各大)
        :mod (s23x / 先后)
        :aspect performance)
    :op3 (s23d / 带队-00
        :ARG0 s23p
        :ARG1 (s23e / 演出-01
            :ARG0 s23p
            :place (s23f / and :op1 (s23y / 部队) :op2 (s23z / 学校) :op3 (s23w / 机关) :op4 (s23v / 厂矿))
            :aspect habitual)
        :mod (s23ol / 经常)
        :aspect habitual)
    :op4 (s23q / 欢迎-01
        :ARG1 s23p
        :mod (s23u / 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :ARG0 (s24p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24c / and :op1 (s24d / 执委 :mod (s24e / 评审 :mod 资格)) :op2 (s24f / 主任 :mod 副))
        :mod (s24g / 还)
        :aspect state)
    :op2 (s24h / 担任-01
        :ARG0 s24p
        :ARG1 (s24i / 评委 :quant 许多 :mod (s24j / 比赛 :mod 音乐 :mod 全国性))
        :aspect state)
    :op3 (s24k / 前往-01
        :ARG0 s24p
        :ARG1 (s24l / country :name (s24ln / name :op1 "国外"))
        :frequency (s24m / 多次)
        :purpose (s24n / 担任-01 :ARG0 s24p :ARG1 (s24o / 评委 :mod (s24q / 大赛 :mod 国际 :mod 管乐)))
        :aspect performance)
    :op4 (s24r / 聘-01
        :ARG0 (s24s / government-organization :name (s24sn / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24t / 常委 :mod (s24u / committee :mod 全国 :mod 艺术 :mod 教育))
        :temporal (s24v / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / identity-91
        :ARG1 (s25p / individual-person :name (s25n / name :op1 "于海"))
        :ARG2 (s25c / 兼职教授
            :possessor (s25d / and
                :op1 (s25e / university :name (s25en / name :op1 "北京" :op2 "大学"))
                :op2 (s25f / university :name (s25fn / name :op1 "中国" :op3 "人民" :op4 "大学"))
                :op3 (s25g / school :name (s25gn / name :op1 "中央" :op2 "音乐" :op3 "学院")))
            :quant (s25h / 十余所))
        :mod (s25i / 也)
        :aspect state)
    :op2 (s25j / 策划-01
        :ARG0 s25p
        :ARG1 (s25k / and
            :op1 (s25l / 节 :mod 军乐 :mod 国际 :mod 南昌)
            :op2 (s25m / 节 :mod 管乐 :mod 上海)
            :op3 (s25n2 / 夏令营 :mod 管乐 :mod 青少年 :mod 青岛 :mod 中国))
        :mod (s25q / 等)
        :ARG1-of (s25r / 活动 :mod 大型)
        :mod (s25bing / 并)
        :aspect performance)
    :op3 (s25s / 担任-01
        :ARG0 s25p
        :ARG1 (s25t / 总监 :mod 艺术)
        :mod (s25bing2 / 并)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26b / 当选-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "于海"))
        :ARG1 (s26c / 委员 :mod (s26d / 政协 :mod 全国 :mod (ordinal-entity :value 11 :unit 届)))
        :temporal (s26e / date-entity :year 2008)
        :aspect performance)
    :op2 (s26f / 进入-01
        :ARG0 s26p
        :ARG1 (s26g / 政界)
        :temporal (s26h / 从此)
        :aspect performance)
    :op3 (s26i / 参政-00
        :ARG0 s26p
        :aspect performance)
    :op4 (s26j / 连任-00
        :ARG0 s26p
        :temporal (s26k / date-entity :year 2013)
        :mod (s26l / 并)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 提出-01
    :ARG0 (s27p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s27pr / 提案-01 :ARG0 s27p :ARG1 (s27l / 立法-01 :ARG1 (s27gs / 国歌)))
    :temporal (s27h / 后 :op1 (s27e / 当选-01
        :ARG0 s27p
        :ARG1 (s27g / 委员 :mod (s27gp / 政协 :mod 全国))
        :temporal (s27z / 自 :op1 (s27d / date-entity :year 2008))
        :aspect performance))
    :duration (s27dd / temporal-quantity :quant 10 :unit 年)
    :mod (s27lx / 连续)
    :mod (s27du / 都)
    :place (s27hm / 会议 :mod (s27zp / 政协 :mod 全国))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28a / 表示-01
    :ARG0 (s28p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28b / 出现-01
        :ARG0 (s28u / 使用-01 :ARG1 (s28gw / 国歌))
        :ARG1 (s28c / 乱象 :quant 一些
            :example (and
                :op1 (s28d / 改变-01 :ARG1 (s28sp / 速度 :possessor (s28gg / 国歌)) :mod 随意)
                :op2 (s28e / 嬉笑-00 :temporal (s28f / 演唱-01 :ARG1 (s28gh / 国歌)))
                :op3 (s28g / 播放-01 :ARG1 (s28gi / 国歌) :place (s28ho / 活动 :mod 婚丧 :mod 商业))))
        :temporal (s28t / 近年来)
        :aspect performance)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29a / 作出-01
    :ARG0 (s29p / 人 :quant 一些)
    :ARG1 (s29x / 行为
        :mod (s29m / and :op1 (s29n / 不尊重) :op2 (s29o / 亵渎) :op3 (s29q / 侮辱))
        :example (s29e / 篡改-01
            :ARG0 (s29pp / 人 :quant 一些)
            :ARG1 (s29ss / and :op1 (s29s1 / 歌 :mod 二奶) :op2 (s29s2 / 歌 :mod 炒股) :op3 (s29s3 / 等)))
        :topic (s29gy / 国歌))
    :mod (s29af / 甚至)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 经历-00
        :ARG0 (s30g / 国歌)
        :ARG1 (s30c / 变动 :quant 几次)
        :temporal (s30h / 上 :part-of (s30i / 历史))
        :aspect performance)
    :op2 (s30d / 统一-01
        :ARG1 (s30e / 版本 :mod 乐谱)
        :polarity -
        :aspect state)
    :op3 (s30f / 统一-01
        :ARG1 (s30j / 标准)
        :polarity -
        :temporal (s30k / 方面 :mod (s30l / 唱奏 :mod 速度 :mod 力度))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / 看到-01
    :ARG0 (s31p / individual-person :name (s31n / name :op1 "于海"))
    :ARG1 (s31x / 发现-01
        :ARG0 (s31o / 老音乐家 :quant 一位 :age (temporal-quantity :quant 70 :unit 岁))
        :ARG1 (s31y / 新闻 :mod 媒体报道 :topic (s31z / 错误 :quant 几十处))
        :aspect performance)
    :temporal (s31t / 时 :op1 (s31tx / 提交-01
        :ARG1 (s31dr / 草案 :name (s31drn / name :op1 "国歌法"))
        :ARG2 (s31cm / committee :name (s31cmn / name :op1 "全国" :op2 "人大" :op3 "常委会"))
        :temporal (s31ym / date-entity :year 2017 :month 6)
        :aspect performance))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / 发表-01
    :ARG0 (s32p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s32w / 文章)
    :publication (s32n / newspaper :name (s32nn / name :op1 "中国" :op2 "艺术" :op3 "报"))
    :temporal (s32t / 时 :op1 (s32b / 表示-01
        :ARG0 s32p
        :ARG1 (s32c / 存在-00
            :ARG1 (s32q / 问题)
            :topic (s32i / 意识 :mod 教育 :possessor (s32g / 国歌) :mod 当时))
        :mod (s32al / 还)
        :aspect performance))
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / have-reason-91
    :ARG1 (s33b / 须-01
        :ARG0 (s33p / individual-person :name (s33n / name :op1 "于海"))
        :ARG1 (s33c / 立法-01 :ARG1 (s33g / 国歌) :ARG0 s33p :aspect performance)
        :aspect state)
    :ARG2 (s33d / 认为-01
        :ARG0 s33p
        :ARG1 (s33e / identity-91
            :ARG1 (s33gg / 国歌)
            :ARG2 (s33f / and
                :op1 (s33h / 声音 :mod 第一 :mod 国家)
                :op2 (s33i / 标志 :topic (s33j / 声音 :mod 国家)))
            :aspect state)
        :mod (s33k / 为此)
        :aspect performance)
    :ARG2-of (s33l / 理应-00 :ARG1 (s33m / 保护-01 :ARG0 (s33fa / 法律) :ARG1 s33gg :aspect state))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / 希望-01
    :ARG0 (s34p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s34b / 反映-02
        :ARG0 (s34g / 国歌)
        :ARG1 (s34c / and
            :op1 (s34d / 精神 :mod 民族)
            :op2 (s34e / 情结 :mod 爱国 :mod 主义)
            :op3 (s34f / 故事 :mod 中国))
        :direction (s34h / 出来)
        :aspect performance)
    :mod (s34i / 通过-05
        :ARG0 s34p
        :ARG1 (s34j / 立法-01 :ARG1 (s34k / 国歌) :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35a / 通过-01
    :ARG0 (s35c / government-organization :name (s35cn / name :op1 "全国人民代表大会常务委员会"))
    :ARG1 (s35l / law :name (s35ln / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :manner (s35e / 表决-01
        :ARG0 s35c
        :ARG1 s35l
        :mod (s35m / 会议 :mod 全体 :ord (ordinal-entity :value 3 :unit 次)))
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / 宣布-01
    :ARG1 (s36b / 通过-01
        :ARG1 (s36l / law :name (s36ln / name :op1 "国歌" :op2 "法")))
    :temporal (s36h / 后)
    :aspect performance)
    
(s36p / 写下-00
    :ARG0 (s36pp / individual-person :name (s36n / name :op1 "于海"))
    :ARG1 (s36f / 感慨
        :ARG1 (s36g / and
            :op1 (s36o / exist-91 :ARG1 (s36gs / 国歌) :ARG2 (s36ca / 故事 :mod 中国) :aspect state)
            :op2 (s36p2 / exist-91 :ARG1 (s36gs2 / 国歌) :ARG2 (s36ms / 精神 :mod 民族) :aspect state)
            :op3 (s36q / 喝彩-00
                :ARG0 (s36we / individual-person :refer-person 1st :refer-number plural)
                :ARG1 (s36r / 立法-01 :ARG1 (s36gs3 / 国歌) :mod 终于 :aspect performance)
                :aspect performance)))
    :mod (s36also / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 呼吁-01
    :ARG0 (s37p / individual-person :name (s37n / name :op1 "于海"))
    :ARG2 (s37b / 须-01
        :ARG0 s37p
        :ARG1 (s37c / 让-02
            :ARG1 (s37d / 孩子 :quant 更多)
            :ARG2 (s37e / 喜欢-01 :ARG0 s37d :ARG1 (s37f / 艺术 :mod 管乐) :aspect state)
            :aspect performance)
        :aspect state)
    :mod (s37g / 也)
    :mod (s37h / 曾)
    :place (s37i / 会 :mod 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 获评-00
        :ARG1 (s38p / individual-person :name (s38n / name :op1 "于海"))
        :ARG2 (s38c / award :name (s38cn / name :op1 "第四届" :op2 "北京" :op3 "十大" :op4 "杰出" :op5 "青年"))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38e / 评选-01
        :ARG0 (s38f / newspaper :name (s38fn / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38g / 人物 :mod 年度 :mod 音乐 :mod 中国 :temporal (s38h / date-entity :year 2009))
        :ARG2 s38p
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / 授予-01
    :ARG0 (s39o / armed-organization :name (s39on / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39w / award :name (s39wn / name :op1 "德艺双馨" :op2 "的" :op3 "名师" :op4 "名家"))
    :ARG2 (s39p / individual-person :name (s39pn / name :op1 "于海"))
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 出版-01
        :ARG1 (s40n / newspaper :name (s40nn / name :op1 "解放军" :op2 "报"))
        :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
        :aspect performance)
    :op2 (s40c / 评价-01
        :ARG0 s40n
        :ARG1 (s40p / individual-person :name (s40pn / name :op1 "于海"))
        :ARG2 (s40t / 题 :mod (s40tn / 军中 :mod 第一 :mod 青年 :mod 指挥))
        :aspect performance)
    :op3 (s40e / 称-01
        :ARG0 s40n
        :ARG1 (s40f / and
            :op1 (s40g / 动作 :mod 指挥 :mod 朴实 :mod 大方)
            :op2 (s40h / 严谨 :mod 适度)
            :op3 (s40i / 有-00 :ARG1 (s40j / 刚) :ARG2 (s40k / 柔)))
        :aspect performance)
    :op4 (s40l / 誉为-00
        :ARG0 (s40m / 乐评界)
        :ARG1 s40p
        :ARG2 (s40q / 指挥家 :mod 军旅 :mod 国内 :mod (s40r / 人气 :mod 最具))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1g)
               (document-creation-time :before s1k)
               (s1k :overlap s1d)
               (root :contained s1d)
               (document-creation-time :before s2r)
               (document-creation-time :overlap s2h)
               (document-creation-time :before s3x)
               (document-creation-time :before s4t)
               (document-creation-time :before s5t)
               (s5t :overlap s5e)
               (document-creation-time :before s6b)
               (s6b :overlap s6g)
               (document-creation-time :before s7e)
               (s7e :overlap s7l)
               (s7l :overlap s7y)
               (document-creation-time :before s8l)
               (document-creation-time :before s9x)
               (s9x :overlap s9d)
               (document-creation-time :before s10g)
               (s10g :overlap s10l)
               (document-creation-time :before s11d)
               (s11dt :overlap s11d)
               (root :contained s11dt)
               (document-creation-time :before s12b)
               (s12b :overlap s12rc)
               (document-creation-time :before s13e)
               (s13e :overlap s13c)
               (document-creation-time :before s14a)
               (s14a :overlap s14c)
               (document-creation-time :before s15a)
               (s15a :overlap s15l)
               (document-creation-time :before s16a)
               (s16a :overlap s16j)
               (document-creation-time :before s17a)
               (s17a :overlap s17pr)
               (document-creation-time :before s18a)
               (document-creation-time :before s19a)
               (s19a :overlap s19b)
               (document-creation-time :before s20r)
               (s20r :overlap s20o)
               (s20o :overlap s20f)
               (document-creation-time :before s21b)
               (s21d :overlap s21b)
               (root :contained s21d)
               (document-creation-time :before s22a)
               (s22y :overlap s22a)
               (document-creation-time :before s23b)
               (document-creation-time :before s24b)
               (s24v :overlap s24r)
               (root :contained s24v)
               (document-creation-time :before s25j)
               (document-creation-time :before s26a)
               (s26e :overlap s26b)
               (root :contained s26e)
               (document-creation-time :before s27a)
               (document-creation-time :before s28a)
               (s28t :overlap s28b)
               (document-creation-time :before s29a)
               (document-creation-time :before s30b)
               (document-creation-time :before s31a)
               (s31ym :overlap s31tx)
               (root :contained s31ym)
               (document-creation-time :before s32a)
               (document-creation-time :before s33d)
               (document-creation-time :before s34a)
               (document-creation-time :before s35a)
               (s35d :overlap s35a)
               (root :contained s35d)
               (document-creation-time :before s36b)
               (document-creation-time :before s37a)
               (document-creation-time :before s38a)
               (s38d :overlap s38c)
               (root :contained s38d)
               (document-creation-time :before s39a)
               (s39d :overlap s39a)
               (root :contained s39d)
               (document-creation-time :before s40b)
               (s40d :overlap s40b)
               (root :contained s40d))
    :modal ((root :modal author)
            (author :full-affirmative s1g)
            (author :full-affirmative s1k)
            (author :full-affirmative s2r)
            (author :full-affirmative s2h)
            (author :full-affirmative s3x)
            (author :full-affirmative s3i)
            (author :full-affirmative s4t)
            (author :full-affirmative s4h)
            (author :full-affirmative s5t)
            (author :full-affirmative s5i)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s7e)
            (author :full-affirmative s7l)
            (author :neutral-affirmative s7y)
            (author :full-affirmative s8l)
            (author :full-affirmative s8t)
            (author :full-affirmative s9x)
            (author :full-affirmative s9b)
            (author :full-affirmative s10g)
            (author :full-negative s10l)
            (author :full-affirmative s11d)
            (author :full-affirmative s11e)
            (author :full-affirmative s12x)
            (author :full-negative s12x)
            (author :full-affirmative s12rc)
            (author :full-affirmative s13e)
            (author :full-affirmative s13c)
            (author :full-affirmative s14a)
            (author :full-affirmative s14c)
            (author :full-negative s15a)
            (author :full-affirmative s16a)
            (author :full-affirmative s16j)
            (author :full-affirmative s17r2)
            (author :full-affirmative s18a)
            (author :full-affirmative s19x)
            (author :full-affirmative s19b)
            (author :full-affirmative s20r)
            (author :full-affirmative s20o)
            (author :full-negative s20f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s22a)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s24b)
            (author :full-affirmative s24h)
            (author :full-affirmative s24k)
            (author :full-affirmative s24r)
            (author :full-affirmative s25b)
            (author :full-affirmative s25j)
            (author :full-affirmative s25s)
            (author :full-affirmative s26b)
            (author :full-affirmative s26f)
            (author :full-affirmative s26i)
            (author :full-affirmative s26j)
            (author :full-affirmative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28a)
            (author :full-affirmative s29a)
            (author :full-affirmative s30b)
            (author :full-affirmative s31a)
            (author :full-affirmative s31x)
            (author :full-affirmative s32a)
            (author :full-affirmative s33a)
            (author :full-affirmative s33d)
            (author :full-affirmative s34a)
            (author :full-affirmative s35a)
            (author :full-affirmative s36b)
            (author :full-affirmative s36p)
            (author :full-affirmative s37a)
            (author :full-affirmative s38a)
            (author :full-affirmative s38e)
            (author :full-affirmative s39a)
            (author :full-affirmative s40a)
            (author :full-affirmative s40c)
            (author :full-affirmative s40e)
            (author :full-affirmative s40l)
            (s37b :unspecified s37c)
            (s33b :unspecified s33c)
            (author :full-affirmative s37b))
    :coref ((s1p :same-entity s2x)
            (s2x :same-entity s3p)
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
            (s21p :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s31p)
            (s31p :same-entity s32p)
            (s32p :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36pp)
            (s36pp :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s39p)
            (s39p :same-entity s40p)
            (s1m :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13m)
            (s13m :same-entity s14x)
            (s14x :same-entity s20og)
            (s35l :same-entity s36l)
            (s5gs :same-entity s27gs)
            (s27gs :same-entity s33gg)
            (s33gg :same-entity s36gs)
            (s36gs :same-entity s36gs2)
            (s36gs2 :same-entity s36gs3)
            (s40n :same-entity s32nn)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1g / 毕业-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "于海")
            :place (s1r / city :name (s1rn / name :op1 "日照"))
            :ARG1-of (s1i / identity-91 :ARG2 (s1z / 指挥家 :mod 军旅) :aspect state))
        :ARG1 (s1x / and
            :op1 (s1u / university :name (s1n2 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1v / university :name (s1n3 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op2 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1m / armed-organization :name (s1n4 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2p / implicit-argument :refer-person 3rd :refer-number singular)
        :ARG1 (s2j / and
            :op1 演奏员
            :op2 指挥
            :op3 (队长 :mod 乐队)
            :op4 (团长 :mod 副)
            :op5 团长)
        :temporal (s2i / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2c / 担任-01
        :ARG0 s2p
        :ARG1 (s2m / 总监 :mod 音乐 :part-of (s2o / 军乐团 :mod 解放军))
        :mod 现
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3z / and
            :op1 (委员 :mod 政协 :mod 全国 :ord (s3o / ordinal-entity :value 11 :unit 届))
            :op2 (委员 :mod 政协 :mod 全国 :ord (s3o2 / ordinal-entity :value 12 :unit 届))
            :op3 (委员 :mod 文联 :mod 全国)
            :op4 (主席 :mod 学会 :mod 管乐 :mod 音协)
            :op5 (理事 :mod 协会 :mod 音乐家))
        :mod 同时
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3p
        :ARG1 (s3t / 津贴
            :mod 政府
            :mod 特殊
            :ARG1-of (s3f / 颁发-01 :ARG0 (s3g / organization :name (s3gn / name :op1 "国务院"))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4p / individual-person :name (s4n / name :op1 "于海"))
    :cause (s4c / 指挥-01
        :ARG0 s4p
        :ARG1 (s4g / 国歌 :mod 演奏)
        :mod (s4z / 多次 )
        :ARG1-of (s4d / 担任-01 :ARG0 s4p :ARG1 (s4q / 指挥 :mod 演奏 :mod 国歌)
            :manner (s4e / 庆典 :mod 国家 :mod 重大 :ARG1-of (s4a / 活动-00)))
        :aspect habitual)
    :mod 因 
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 当选-01
        :ARG0 (s5p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5c / 委员 :mod 政协 :mod 全国)
        :temporal (s5d / 后 :op1 (s5e / date-entity :year 2008)) 
        :aspect performance)
    :op2 (s5f / 提出-01
        :ARG0 s5p
        :ARG1 (s5g / 提案
            :topic (s5h / 立法 :ARG1 (s5i / 国歌)))
        :mod 连续
        :frequency (s5j / 十年 :quant 10 :unit 年)
        :aspect habitual)
    :op3 (s5k / 成为-01
        :ARG1 s5p
        :ARG2 (s5l / 人 :mod 建议 :mod 主要 :ARG1-of (s5m / 建议-01 :ARG0 s5p))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person :name (s6n / name :op1 "于海"))
        :place (s6r / city :name (s6rn / name :op1 "日照"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :aspect performance)
    :op2 (s6c / 成长-01
        :ARG0 s6p
        :place (s6g / city :name (s6gn / name :op1 "高密"))
        :aspect performance)
    :op3 (s6e / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6f / 文艺)
        :temporal (s6h / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7c / 参加-01
    :ARG0 (s7p / implicit-argument :refer-person 3rd :refer-number singular)
    :ARG1 (s7t / 宣传队 :part-of (s7s / 学校))
    :temporal (s7k / 时 :op1 (s7x / 小学 :ord (s7q / ordinal-entity :range (s7r / 年级 :quant 三 :unit 年级)))
    :conj (s7n / and)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 摸索-00
        :ARG0 (s8q / individual-person :refer-person 3rd :refer-number singular)
        :mod 自己
        :temporal (s8t / 幼年)
        :aspect activity)
    :op2 (s8f / 尽显-00
        :ARG1 (s8d / 天赋 :mod 音乐 :poss s8q)
        :temporal (s8w / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9v / 虚报-01
    :ARG0 (s9p / individual-person :name (s9n / name :op1 "于海") :age (s9ag / temporal-quantity :quant 13 :unit 岁))
    :ARG1 (s9a / 年龄)
    :ARG2 (s9b / 报名-01
        :ARG0 s9p
        :ARG1 (s9c / 参加-01 :ARG0 s9p :ARG1 (s9e / military :name (s9m / name :op1 "工程兵"))))
    :temporal (s9d / date-entity :year 1968 :part-of (s9f / 底))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10k / 通过-03
        :ARG0 (s10p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s10t / and :op1 体检 :op2 政审)
        :mod 全部
        :aspect performance)
    :ARG2 (s10b / 录取-01
        :ARG0 (s10x / organization)
        :ARG1 s10p
        :polarity -
        :cause (s10c / 未满-00 :ARG1 s10p :ARG2 (s10y / 年龄 :ARG1-of (s10z / 要求-01)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 到-01
        :ARG1 (s11c / 山东)
        :ARG0 (s11d / armed-organization :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :purpose (s11e / 招生-01 :ARG0 s11d)
        :temporal (s11f / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11g / 有-01
        :ARG0 (s11h / 高密)
        :ARG1 (s11i / 名额 :quant 8 :unit 个 :mod 整个 :mod 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12k / 导致-01
        :ARG0 (s12x / 咳嗽-01 :ARG0 (s12p / individual-person :name (s12n / name :op1 "于海")))
        :ARG1 (s12c / 有-01 :ARG0 (s12o / 肺部) :ARG1 (s12d / 钙化点))
        :aspect state)
    :ARG2 (s12e / and
        :op1 (s12f / 空缺-00 :ARG1 (s12g / 名额 :quant 1 :unit 个 :mod 临县))
        :op2 (s12h / 接到-01 :ARG0 s12p :ARG1 (s12i / 通知 :ARG1-of (s12j / 体检-01 :ARG0 s12p :mod 再次)) :temporal (s12l / 后 :op1 (s12m / date-entity :quant 数天)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 通过-03
        :ARG0 (s13p / individual-person :refer-person 3rd :refer-number singular :age (s13q / temporal-quantity :quant 15 :unit 岁))
        :ARG1 (s13c / 体检-01 :ARG0 s13p)
        :mod 顺利
        :temporal (s13d / 后来)
        :aspect performance)
    :op2 (s13e / 考入-01
        :ARG0 s13p
        :ARG1 (s13f / armed-organization :name (s13g / name :op1 "解放军" :op2 "军乐团"))
        :mod 成功
        :manner (s13h / 凭借-01 :ARG0 s13p :ARG1 (s13i / and :op1 努力 :op2 天赋))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14c / 学习-01
    :ARG0 (s14p / individual-person :name (s14n / name :op1 "于海"))
    :ARG1 音乐
    :temporal (s14t / 之后 :op1 (s14e / 考入-01 :ARG0 s14p :ARG1 (s14m / armed-organization :name (s14mn / name :op1 "解放军" :op2 "军乐团"))))
    :mod 才
    :mod 正式
    :aspect process)

# ::snt 15
# sentence level graph:
(s15a / 接触-00
    :ARG0 (s15p / implicit-argument :refer-person 3rd :refer-number singular)
    :ARG1 (s15i / 乐器 :mod 西洋)
    :temporal (s15t / 之前 :op1 (s15l / 离开-01 :ARG0 s15p :ARG1 (s15h / 家乡)))
    :mod 完全
    :polarity -
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / 吹奏-00
    :ARG0 (s16p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s16i / 单簧管)
    :temporal (s16t / 后 :op1 (s16e / 进入-01 :ARG0 s16p :ARG1 (s16g / armed-organization :name (s16gn / name :op1 "军乐团"))))
    :ARG1-of (s16d / 分配-01 :ARG0 (s16o / individual-person :name (s16on / name :op1 "老师")) :ARG2 s16p)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 处于-01
        :ARG0 (s17p / 文化大革命 :mod 当年)
        :ARG1 (s17c / 时期 :mod 文化 :mod 大革命)
        :cause (s17d / 每天 :mod 只有 :quant (s17q / less-than :op1 1 :unit 小时))
        :aspect state)
    :op2 (s17e / 练习-01
        :ARG0 (s17f / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 单簧管
        :mod 也
        :mod 偷偷
        :temporal (s17g / 时间 :mod 休息 :poss (s17h / individual-person :refer-number plural))
        :aspect habitual)
    :op3 (s17i / 学习-01
        :ARG0 s17f
        :ARG1 (s17j / and :op1 视唱 :op2 练耳 :op3 理论 :mod 音乐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / 掌握-01
    :ARG0 (s18p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18l / 要领 :mod 乐器 :mod 西洋)
    :manner (s18m / and :op1 勤奋 :op2 悟性)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / 脱颖而出-00
    :ARG1 (s19p / individual-person :name (s19n / name :op1 "于海"))
    :temporal (s19t / 之后 :op1 (s19c / 考核 :mod 之后))
    :ARG2 (s19e / 进入-01 :ARG0 s19p :ARG1 (s19f / 学习阶段 :mod 院校 :mod 正规 :mod 紧张))
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 任-01
        :ARG0 (s20p / individual-person :name (s20n / name :op1 "于海"))
        :ARG1 (s20c / and
            :op1 演奏员
            :op2 指挥
            :op3 (队长 :mod 乐队)
            :op4 (团长 :mod 副))
        :temporal (s20i / 间
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :mod 先后
        :aspect state)
    :op2 (s20e / 出任-01
        :ARG0 s20p
        :ARG1 (s20f / 团长 :mod 中国 :mod 人民 :mod 解放军 :part-of (s20g / armed-organization :name (s20gn / name :op1 "军乐团")))
        :temporal (s20h / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20j / 担任-01
        :ARG0 s20p
        :polarity -
        :temporal (s20k / 至 :op1 (s20l / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 自办-00
        :ARG0 (s21p / implicit-argument :refer-person 3rd :refer-number singular)
        :ARG1 (s21o / organization :name (s21on / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21c / 推举-01
        :ARG1 s21p
        :ARG2 (s21f / 主席 :mod 首任)
        :mod 被
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 举办-01
    :ARG0 (s22p / implicit-argument :refer-person 3rd :refer-number singular)
    :ARG1 (s22e / 展演-00
        :mod (s22f / 团队 :mod 管乐 :mod 优秀 :mod 非职业 :mod 首届 :mod 中国))
    :temporal (s22d / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 放到-00
        :ARG0 (s23p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23e / 精力 :mod 更多)
        :ARG2 (s23f / 推广-01 :ARG1 管乐)
        :temporal (s23t / 后 :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect habitual)
    :op2 (s23g / 举办-01
        :ARG0 s23p
        :ARG1 (s23h / 讲座 :mod 普及 :mod 音乐)
        :location (s23i / 高校 :mod 各大)
        :mod 先后
        :aspect habitual)
    :op3 (s23j / 带队-01
        :ARG0 s23p
        :ARG1 (s23k / 部队 :mod 全国 :mod 各地)
        :frequency (s23l / 经常)
        :aspect habitual)
    :op4 (s23m / 演出-01
        :ARG0 s23p
        :ARG1 (s23n / 演出)
        :mod 还
        :aspect habitual)
    :op5 (s23q / 受到-01
        :ARG1 (s23r / 欢迎 :mod 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :ARG0 (s24p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24c / 执委 :mod 资格 :mod 评审 :mod (s24z / 艺术系列 :mod 解放军) :mod (s24y / 专业 :mod 音乐))
        :ARG2 (s24d / 副 :mod 主任)
        :aspect state)
    :op2 (s24e / 担任-01
        :ARG0 s24p
        :ARG1 (s24f / 评委 :mod 比赛 :mod 许多 :mod 全国性 :mod 音乐)
        :aspect habitual)
    :op3 (s24g / 担任-01
        :ARG0 s24p
        :ARG1 (s24h / 评委 :mod 大赛 :mod 管乐 :mod 国际)
        :frequency (s24i / 多次)
        :location (s24j / 国外)
        :aspect habitual)
    :op4 (s24k / 聘-01
        :ARG0 (s24l / organization :name (s24ln / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24m / 常委 :part-of (s24o / 委员会 :mod 艺术教育 :mod 全国))
        :temporal (s24n / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 教授-00
        :ARG0 (s25p / individual-person :name (s25n / name :op1 "于海"))
        :ARG1 (s25c / and :op1 (大学 :name (s25x / name :op1 "北京" :op2 "大学")) :op2 (大学 :name (s25y / name :op1 "中国" :op2 "人民" :op3 "大学")) :op3 (大学 :name (s25z / name :op1 "中央" :op2 "音乐" :op3 "学院")) :op4 (大学 :mod 十余所))
        :mod 兼职
        :aspect state)
    :op2 (s25d / 策划-01
        :ARG0 s25p
        :ARG1 (s25e / and :op1 (节 :mod 军乐 :mod 国际 :mod 南昌) :op2 (节 :mod 管乐 :mod 上海) :op3 (夏令营 :mod 管乐 :mod 青少年 :mod 青岛 :mod 中国))
        :mod 也
        :aspect performance)
    :op3 (s25f / 担任-01
        :ARG0 s25p
        :ARG1 (s25g / 总监 :mod 艺术)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 当选-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "于海"))
        :ARG1 (s26c / 委员 :mod 政协 :mod 全国 :ord (s26o / ordinal-entity :value 11 :unit 届))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26e / 进入-01
        :ARG0 s26p
        :ARG1 (s26f / 政界)
        :temporal (s26g / 从此)
        :mod 参政
        :aspect performance)
    :op3 (s26h / 连任-01
        :ARG0 s26p
        :temporal (s26i / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / 当选-01
        :ARG0 (s27p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s27c / 委员 :mod 政协 :mod 全国)
        :temporal (s27d / 后 :op1 (s27e / date-entity :year 2008))
        :aspect performance)
    :op2 (s27f / 提出-01
        :ARG0 s27p
        :ARG1 (s27g / 提案 :topic (s27h / 立法 :ARG1 (s27i / 国歌)))
        :mod 连续
        :frequency (s27j / 十年 :quant 10 :unit 年)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / 表示-01
    :ARG0 (s28p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28b / 出现-01
        :ARG1 (s28c / 乱象 :quant (s28q / 一些) :mod 近年来)
        :ARG0 (s28d / 国歌 :mod 使用)
        :aspect performance)
    :ARG2 (s28e / 会上)
    :location (s28f / 会 :mod 会上)
    :example (s28g / and
        :op1 (s28h / 改变-01 :ARG0 (s28i / implicit-argument :refer-person 3rd :refer-number plural) :ARG1 (s28j / 速度 :poss (s28k / 国歌)) :ARG2 (s28l / 情绪 :poss s28k) :mod 随意 :aspect performance)
        :op2 (s28m / 嬉笑-01 :ARG0 (s28n / implicit-argument :refer-person 3rd :refer-number plural) :temporal (s28o / 时 :op1 (s28p2 / 演唱-01 :ARG1 s28k)) :aspect performance)
        :op3 (s28r / 打闹-01 :ARG0 s28n :aspect performance)
        :op4 (s28s / 播放-01 :ARG0 s28n :ARG1 s28k :location (s28t / 活动 :mod 商业 :mod 婚丧) :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 作出-01
        :ARG0 (s29p / person :mod 一些 :quant (s29q / 一些))
        :ARG1 (s29c / 行为 :mod 不尊重 :mod 亵渎 :mod 侮辱 :topic 国歌)
        :mod 甚至
        :aspect performance)
    :op2 (s29d / 篡改-01
        :ARG0 (s29e / person :mod 一些 :quant (s29f / 一些))
        :ARG1 (s29g / 歌 :mod 二奶)
        :example (s29h / and :op1 (s29i / 歌 :mod 炒股) :op2 (s29j / 等)) :topic s29g
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 经历-01
        :ARG0 (s30p / 国歌)
        :ARG1 (s30c / 变动 :quant (s30q / 几次) :mod 历史上)
        :aspect performance)
    :op2 (s30d / 统一-01
        :ARG0 (s30e / 版本 :mod 乐谱)
        :polarity -
        :aspect state)
    :op3 (s30f / 统一-01
        :ARG0 (s30g / 标准)
        :ARG1 (s30h / 速度 :mod 唱奏 :mod 力度 :mod 方面)
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 提交-01
        :ARG0 (s31c / 《 国歌法 》 :mod 草案)
        :ARG2 (s31d / 常委会 :mod 人大 :mod 全国)
        :mod 初审
        :temporal (s31t / date-entity :year 2017 :month 6)
        :aspect performance)
    :op2 (s31e / 看到-01
        :ARG0 (s31f / individual-person :name (s31n / name :op1 "于海"))
        :ARG1 (s31g / 发现-01
            :ARG0 (s31h / 老 :mod 音乐家 :quant 一位 :age (s31i / temporal-quantity :quant 70 :unit 岁))
            :ARG1 (s31j / 新闻 :topic (s31k / 报道 :ARG0 (s31l / 媒体) :ARG1 (s31m / 引用 :ARG1 (s31n2 / 版本 :mod 曲谱 :mod 国歌) :quant (s31o / 几十处) :mod 错误))))
        :aspect performance)
    :op3 (s31p / 表示-01
        :ARG0 s31f
        :ARG1 (s31q / 现象 :mod 这些 :polarity -)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 发表-01
        :ARG0 (s32p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s32c / 文章 :location (s32d / 报 :mod 艺术 :mod 中国))
        :temporal (s32t / 时)
        :mod 还
        :aspect performance)
    :op2 (s32e / 表示-01
        :ARG0 s32p
        :ARG1 (s32f / 问题 :topic (s32g / 意识 :mod 教育 :poss (s32h / 国歌)) :mod 存在 :mod 也)
        :temporal (s32i / 当时)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33b / 认为-01
        :ARG0 (s33p / individual-person :name (s33n / name :op1 "于海"))
        :ARG1 (s33c / 声音 :mod 第一 :mod 国家 :topic (s33d / 标志 :mod 声音 :mod 国家) :ARG1-of (s33e / identity-91 :ARG2 (s33f / 国歌)))
        :aspect state)
    :op2 (s33g / 受到-01
        :ARG0 (s33h / 国歌)
        :ARG1 (s33i / 保护 :ARG0 (s33j / 法律))
        :mod 理应
        :aspect state)
    :consecutive-cause (s33k / 须-01
        :ARG0 s33p
        :ARG1 (s33l / 立法-01 :ARG0 s33p :ARG1 (s33m / 法律 :topic 国歌) :aspect performance)
        :aspect state))

# ::snt 34
# sentence level graph:
(s34a / 希望-01
    :ARG0 (s34p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s34b / 反映-02
        :ARG0 (s34c / 立法-01 :ARG0 s34p :aspect performance)
        :ARG1 (s34d / and :op1 (精神 :mod 民族) :op2 (情结 :mod 爱国 :mod 主义) :op3 (故事 :mod 中国))
        :direction (s34e / 出来 :mod 渗透)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35a / 表决-01
    :ARG0 (s35p / committee :name (s35n / name :op1 "第十二届" :op2 "全国" :op3 "人民" :op4 "代表" :op5 "大会" :op6 "常务" :op7 "委员会"))
    :ARG1 (s35c / 法 :name (s35d / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :temporal (s35t / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 宣布-01
        :ARG1 (s36c / 通过-01 :ARG1 (s36d / 法律 :topic 国歌))
        :aspect performance)
    :op2 (s36e / 写下-01
        :ARG0 (s36p / individual-person :name (s36n / name :op1 "于海"))
        :ARG1 (s36f / 感慨 :ARG0-of (s36g / 表示-01 :ARG1 (s36h / and :op1 (s36i / 有-01 :ARG0 (s36j / 国歌) :ARG1 (s36k / 故事 :mod 中国)) :op2 (s36l / 有-01 :ARG0 (s36m / 国歌) :ARG1 (s36o / 精神 :mod 民族)))))
        :mod 也
        :aspect performance)
    :op3 (s36q / 喝彩-00
        :ARG0 s36p
        :ARG1 (s36r / 立法 :ARG1 (s36s / 国歌 :poss (s36t / we)))
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37a / 呼吁-01
    :ARG0 (s37p / individual-person :name (s37n / name :op1 "于海"))
    :ARG2 (s37c / 喜欢-01
        :ARG0 (s37d / 孩子 :quant (s37q / 更 多))
        :ARG1 (s37e / 艺术 :mod 管乐)
        :aspect state)
    :mod 也
    :mod 曾
    :location (s37f / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 获评-00
        :ARG1 (s38p / individual-person :name (s38n / name :op1 "于海"))
        :ARG2 (s38c / 奖 :name (s38cn / name :op1 "第四届" :op2 "北京" :op3 "十大" :op4 "杰出" :op5 "青年"))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38e / 评选-01
        :ARG0 (s38f / newspaper :name (s38fn / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38g / 人物 :mod 年度 :mod 音乐 :mod 中国 :mod 2009)
        :ARG2 s38p
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / 授予-01
    :ARG0 (s39p / organization :name (s39n / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39c / 名师 :mod 名家 :mod 德艺双馨)
    :ARG2 (s39d / implicit-argument :refer-person 3rd :refer-number singular)
    :temporal (s39t / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 出版-01
        :ARG0 (s40p / newspaper :name (s40pn / name :op1 "解放军报"))
        :ARG1 (s40q / 报 :topic (s40r / 第一 :mod 青年 :mod 军中))
        :temporal (s40t / date-entity :year 1995 :month 11 :day 20)
        :aspect performance)
    :op2 (s40c / 评价-01
        :ARG0 s40p
        :ARG1 (s40d / 指挥 :mod 青年 :mod 军中 :topic (s40e / 于海 :name (s40en / name :op1 "于海")))
        :ARG2 (s40f / 称-02
            :ARG0 s40p
            :ARG1 (s40g / 指挥 :poss (s40h / individual-person :refer-person 3rd :refer-number singular) :mod 动作 :mod 朴实 :mod 大方 :mod 适度 :mod 严谨 :mod 柔中 :mod 刚中 :mod 柔 :mod 有 :mod 刚)
            :aspect performance)
        :aspect performance)
    :op3 (s40i / 誉为-01
        :ARG0 (s40j / 乐评界)
        :ARG1 s40e
        :ARG2 (s40k / 指挥 :mod 军旅 :mod 影响力 :mod 人气 :mod 最具 :mod 国内)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
               (document-creation-time :before s2r)
               (document-creation-time :overlap s2c)
               (document-creation-time :before s5b)
               (document-creation-time :before s6b)
               (document-creation-time :before s9v)
               (document-creation-time :before s10k)
               (document-creation-time :before s11b)
               (document-creation-time :before s12k)
               (document-creation-time :before s13a)
               (document-creation-time :before s14c)
               (document-creation-time :before s15a)
               (document-creation-time :before s16a)
               (document-creation-time :before s17b)
               (document-creation-time :before s18a)
               (document-creation-time :before s19a)
               (document-creation-time :before s20b)
               (document-creation-time :before s21a)
               (document-creation-time :before s22a)
               (document-creation-time :before s23b)
               (document-creation-time :before s24b)
               (document-creation-time :before s25b)
               (document-creation-time :before s26b)
               (document-creation-time :before s27b)
               (document-creation-time :before s28a)
               (document-creation-time :before s29a)
               (document-creation-time :before s30b)
               (document-creation-time :before s31b)
               (document-creation-time :before s32b)
               (document-creation-time :before s33a)
               (document-creation-time :before s34a)
               (document-creation-time :before s35a)
               (document-creation-time :before s36b)
               (document-creation-time :before s37a)
               (document-creation-time :before s38b)
               (document-creation-time :before s39a)
               (document-creation-time :before s40b)
               (s1d :overlap s1k)
               (s2i :overlap s2r)
               (s11f :overlap s11b)
               (s13d :after s13a)
               (s20b :before s20e)
               (s26d :overlap s26b)
               (s31t :overlap s31b)
               (s35t :overlap s35a)
               (s39t :overlap s39a)
               (s40t :overlap s40b)
               (root :contained s40t))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1g)
            (author :full-affirmative s2r)
            (author :full-affirmative s2c)
            (author :full-affirmative s3a)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s9v)
            (author :full-affirmative s10k)
            (author :full-negative s10b)
            (author :full-affirmative s11b)
            (author :full-affirmative s12k)
            (author :full-affirmative s13a)
            (author :full-affirmative s14c)
            (author :full-negative s15a)
            (author :full-affirmative s16a)
            (author :full-affirmative s17b)
            (author :full-affirmative s18a)
            (author :full-affirmative s19a)
            (author :full-affirmative s20b)
            (author :full-negative s20j)
            (author :full-affirmative s21a)
            (author :full-affirmative s22a)
            (author :full-affirmative s23b)
            (author :full-affirmative s24b)
            (author :full-affirmative s25b)
            (author :full-affirmative s26b)
            (author :full-affirmative s27b)
            (author :full-affirmative s28a)
            (author :full-affirmative s29a)
            (author :full-negative s30d)
            (author :full-affirmative s31b)
            (author :full-affirmative s32b)
            (author :full-affirmative s33a)
            (author :full-affirmative s34a)
            (author :full-affirmative s35a)
            (author :full-affirmative s36b)
            (author :full-affirmative s37a)
            (author :full-affirmative s38b)
            (author :full-affirmative s39a)
            (author :full-affirmative s40b)
            (s33k :unspecified s33l))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8q)
            (s8q :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17f)
            (s17f :same-entity s18p)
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
            (s28p :same-entity s31f)
            (s31f :same-entity s32p)
            (s32p :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s40h)
            (s5b :same-event s26b)
            (s5f :same-event s27f)
            (s5b :same-event s27b)
            (s28n :subset-of s28d)
            (s11d :same-entity s13g)
            (s13g :same-entity s20g)
            (s28k :same-entity s35d)))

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
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 人; 人; 人 :place city; city; city :name name; name :op1 "日照"; city :place province; province; province :name name; name :op1 "山东"; identity-91 :aspect state ... (48 more)
  you have, the gold does not: and :op1 毕业-01; None :ARG1 individual-person; None; None :ARG2 指挥家; 指挥家 :mod 军旅; and :op1 school; school; school :name name; and :op2 考入-01; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长; consecutive :op5 团长; have-org-role-91 :ARG3 团长 ... (10 more)
  you have, the gold does not: 任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; 任-01 :temporal 间; and :op2 任-01; 任-01; 任-01 :ARG0 implicit-argument; 任-01 :ARG1 总监; armed-organization :part 总监; 任-01 :mod 现 ... (2 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op2 "政协"; political-organization :ord and; and; and :op1 ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11 ... (36 more)
  you have, the gold does not: 委员 :mod 政协; 政协; 政协 :mod 全国; 政协 :mod None; None; None :value 11; None :unit 届; 委员 :mod 文联; 文联; 文联 :mod 全国; 主席 :mod 学会; 学会; 学会 :mod 管乐; 学会 :mod 音协 ... (10 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91 :ARG1 知名-01; 知名-01; 知名-01 :ARG0 individual-person; 知名-01 :aspect state; 指挥 :mod 演奏-01; 演奏-01; 演奏-01 :ARG1 国歌; 演奏-01 :aspect performance; 指挥 :place 活动; 活动 :topic 庆典; 庆典; 庆典 :mod 重大; 重大; 庆典 :mod 国家 ... (4 more)
  you have, the gold does not: have-reason-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 individual-person; have-mod-91 :ARG2 知名; 知名; have-mod-91 :aspect state; 指挥 :mod 演奏; 演奏; 演奏 :ARG1 国歌; 指挥 :topic 活动; 活动 :mod 庆典; 活动 :mod 重大; 活动 :mod 国家; 担任-01 :aspect habitual ... (1 more)
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; name; name :op1 "全国"; name :op2 "政协"; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 government-organization ... (25 more)
  you have, the gold does not: and; and :op1 提出-01; 立法-01 :ARG1 国歌; 委员 :mod 政协; 政协; 政协 :mod 全国; 当选-01 :temporal 自; 自; 自 :op1 date-entity; 提出-01 :mod 连续; 提出-01 :mod 都; 都; 会议 :mod 政协; 政协 ... (10 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: city :place province; province; province :name name; name :op1 "山东"; 成长-01 :ARG0 出生-01; name
  you have, the gold does not: 成长-01 :ARG0 individual-person
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 宣传队 :possessor 学校; 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学 ... (19 more)
  you have, the gold does not: 宣传队 :mod 学校; 参加-01 :temporal 年级; 年级 :mod 小学; 年级 :ord None; None; None :value 3; 参加-01 :aspect performance; 开始-01 :ARG1 学习-01; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :mod 自; 自; 学习-01 :ARG1 and; and :op4 乐器 ... (6 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; 为主-01; 为主-01 :ARG0 and; individual-person :mod 幼年; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 为主-01 :ARG1 摸索-02; 摸索-02 ... (7 more)
  you have, the gold does not: 学习-01 :temporal 幼年; 学习-01 :manner 摸索-00; 摸索-00; 摸索-00 :ARG0 individual-person; 学习-01 :mod 主要; 主要; 学习-01 :aspect process; and :op2 尽显-00; 尽显-00 :ARG1 天赋; 尽显-00 :aspect performance
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 13; temporal-quantity :unit 岁; 岁; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程; 参加-01 :aspect performance
  you have, the gold does not: individual-person :age None; None; None :quant 13; None :unit 岁; 报名-01 :ARG0 individual-person; 参加-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "工程兵"
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: and :op1 体检; 体检; but-91 :ARG2 录取-01; 录取-01 :reason 满-02; 满-02; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 满-02 :aspect state; 满-02 :polarity -
  you have, the gold does not: and :op1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 录取-01; have-reason-91 :ARG2 要求; 要求 :mod 年龄; 要求 :mod 未满; 未满; have-reason-91 :aspect state
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: 招生-01 :aspect performance; 整个; 个
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91 :ARG1 接到-01; 让-02 :ARG0 通知; 体检-01 :ARG1 individual-person; 数; 天; have-reason-91 :ARG2 空缺-01; 空缺-01; 空缺-01 :place 县; 县; 县 :mod 临; 临; 空缺-01 :aspect state ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG2 导致-01; 导致-01; 导致-01 :ARG0 咳嗽; 咳嗽; 导致-01 :ARG1 exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; but-91 :ARG2 and; and; and :op1 空缺-00; 空缺-00; 空缺-00 :ARG0 临县 ... (9 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; temporal-quantity; temporal-quantity :quant 15; temporal-quantity :unit 岁; 岁; 满-02 :temporal 当时; 当时; 满-02 :aspect state; 满-02 :polarity -; 通过-03 :ARG1 体检; 体检; 通过-03 :manner 顺利 ... (4 more)
  you have, the gold does not: individual-person :age None; None; None :quant 15; None :unit 岁; 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 通过-03 :temporal 后来; 后来; 通过-03 :mod 顺利; 考入-01 :manner 凭借-01; 考入-01 :mod 并; 并
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :mod 正式; 正式; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 西洋
  you have, the gold does not: 接触-00 :mod 完全; 完全; 接触-00 :mod 过; 过
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: 分配-01 :ARG1 individual-person; 分配-01 :ARG2 吹奏-00; 吹奏-00 :aspect performance; 进入-01 :ARG1 organization; organization; organization :name name; name; name :op1 "军乐团"
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; temporal-quantity ... (33 more)
  you have, the gold does not: have-reason-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; 学员 :possessor armed-organization; exist-91 :ARG2 时间; 时间 :mod 学习; 时间 :mod 专业; 时间 :duration None; None; None :quant 1; None :unit 小时; exist-91 :mod 每天; exist-91 :mod 只; 只 ... (24 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 乐器; 乐器 :mod 西洋; 西洋; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 要领 :mod 西洋; 掌握-01 :manner 凭借-01; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 考核 :temporal 之后; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 学习-01 :aspect process; 正规; 紧张
  you have, the gold does not: 脱颖而出-01 :temporal 考核; 考核 :mod 之后; 考核 :mod 中; 阶段 :mod 学习; 阶段 :mod 院校; 进入-01 :temporal 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; name :op1 "解放军"; name :op2 "军乐团"; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队; 乐队; 团长 :ARG3 have-org-role-91; 副 ... (18 more)
  you have, the gold does not: and :op1 任-01; and; 队长 :mod 乐队; 任-01 :temporal 间; 间; 间 :op1 date-entity; 间 :op2 date-entity; and :op2 出任-01; None :ARG3 团长; None; None :ARG1 individual-person; None :ARG2 armed-organization; 出任-01 :aspect performance; and :op3 担任-01 ... (4 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; name :op4 "管乐"; name :op5 "学会"; consecutive :op2 推举-01; 推举-01 :ARG1 implicit-argument; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-01; 自办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 自办-01 :ARG1 学会; 学会; 学会 :mod 管乐; 学会 :mod association; name; 自办-01 :mod 并; 并; and :op2 推举-01 ... (1 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG1 show; show; show :name name; name; name :op1 "中国"; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: 举办-01 :ARG1 展演-00; 展演-00; 展演-00 :mod 团队; 团队; 团队 :mod 管乐; 团队 :mod 优秀; 团队 :mod 非职业; 展演-00 :mod 中国; 展演-00 :ord None; None; None :value 1; None :unit 届
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01; 放到-01 :ARG0 individual-person; 放到-01 :ARG1 精力; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; 推广-01 :aspect performance; 普及-01 :aspect performance; 放到-01 :aspect performance; 普及-01 :cause 讲座; 普及-01; 普及-01 :ARG0 individual-person; 普及-01 :ARG1 音乐 ... (28 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG0 individual-person; 放-01 :ARG1 精力; 精力 :mod 更多; 放-01 :ARG2 and; 放-01 :temporal 后; 放-01 :aspect performance; 讲座 :mod 音乐; 讲座 :mod 普及; 举办-01 :place school; school; school :mod 高校; school :mod 各大 ... (13 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op2 "艺术"; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审" ... (34 more)
  you have, the gold does not: 执委 :mod 评审; 评审; 评审 :mod 资格; 担任-01 :mod 还; 还; 担任-01 :aspect state; 评委 :quant 许多; 评委 :mod 比赛; 比赛 :mod 音乐; 担任-01 :aspect state; and :op3 前往-01; 前往-01; 前往-01 :ARG0 individual-person; 前往-01 :ARG1 country ... (15 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: identity-91 :ARG2 教授; 教授; 教授 :mod 兼职; 兼职; 教授 :place 大学; 大学; 大学 :unit 所; 所; 大学 :example and; and :op1 school; and :op2 school; school; school :name name; name :op2 "人民" ... (37 more)
  you have, the gold does not: identity-91 :ARG2 兼职教授; 兼职教授; 兼职教授 :possessor and; and :op1 university; university; university :name name; and :op2 university; university; university :name name; name :op3 "人民"; name :op4 "大学"; 兼职教授 :quant 十余所; 十余所; identity-91 :mod 也 ... (23 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11; 全国; 进入-01 :purpose 参政-01; 参政-01; 参政-01 :ARG0 individual-person; 参政-01 :aspect activity; consecutive :op3 连任-01 ... (4 more)
  you have, the gold does not: 委员 :mod 政协; 政协 :mod None; None; None :value 11; None :unit 届; consecutive :op3 参政-00; 参政-00; 参政-00 :ARG0 individual-person; 参政-00 :aspect performance; consecutive :op4 连任-00; 连任-00; 连任-00 :ARG0 individual-person; 连任-00 :temporal date-entity; 连任-00 :mod 并 ... (2 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 年; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 全国; 当选-01 :temporal date-entity
  you have, the gold does not: 立法-01 :ARG1 国歌; 委员 :mod 政协; 当选-01 :temporal 自; 自; 自 :op1 date-entity; 提出-01 :mod 都; 都; 提出-01 :place 会议; 会议; 会议 :mod 政协; 政协; 政协 :mod 全国
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 使用-01 :aspect performance; 一些; 乱象 :example and; and; and :op1 改变-01; 改变-01 :ARG1 and; and; and :op1 速度; 速度 :mod 国歌; and :op2 情绪; 情绪; 情绪 :mod 国歌; 改变-01 :manner 随意; 随意 ... (24 more)
  you have, the gold does not: 乱象 :example None; None; None :op1 改变-01; 改变-01 :ARG1 速度; 速度 :possessor 国歌; 国歌; 改变-01 :mod 随意; None :op2 嬉笑-00; 嬉笑-00 :temporal 演唱-01; 国歌; None :op3 播放-01; 国歌; 播放-01 :place 活动; 活动 :mod 婚丧 ... (2 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 一些; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; or :op3 侮辱; 侮辱 :mod 甚至; 一些; 篡改-01 :ARG1 国歌; 篡改-01 :aspect performance; 篡改-01 :end-state have-example-91; have-example-91 ... (6 more)
  you have, the gold does not: 行为 :mod and; and :op1 不尊重; 不尊重; and :op2 亵渎; and :op3 侮辱; 篡改-01 :ARG1 and; and; 歌 :mod 二奶; 歌 :mod 炒股; 行为 :topic 国歌; 作出-01 :mod 甚至
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: and :op1 经历-01; 经历-01; 经历-01 :ARG0 国歌; 经历-01 :ARG1 变动; 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; 经历-01 :aspect performance; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; 乐谱 ... (22 more)
  you have, the gold does not: and :op1 经历-00; 经历-00; 经历-00 :ARG0 国歌; 经历-00 :ARG1 变动; 变动 :quant 几次; 经历-00 :temporal 上; 上; 历史 :part 上; 经历-00 :aspect performance; and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state ... (9 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; 看到-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 发现-01 :ARG0 音乐家; 音乐家; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位; 音乐家 :quant 1 ... (52 more)
  you have, the gold does not: 看到-01 :ARG1 发现-01; 发现-01 :ARG0 老音乐家; 老音乐家; 老音乐家 :quant 一位; 老音乐家 :age None; None; None :quant 70; None :unit 岁; 发现-01 :ARG1 新闻; 新闻 :mod 媒体报道; 新闻 :topic 错误; 错误 :quant 几十处; 发现-01 :aspect performance; 看到-01 :temporal 时 ... (7 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 当时; 存在-01 :aspect state; 表示-01 :temporal 发表-01; 发表-01 :place newspaper; 表示-01 :aspect state
  you have, the gold does not: 发表-01 :publication newspaper; 发表-01 :temporal 时; 时; 时 :op1 表示-01; 表示-01 :ARG1 存在-00; 存在-00; 存在-00 :ARG1 问题; 存在-00 :topic 意识; 意识 :possessor 国歌; 意识 :mod 当时; 表示-01 :mod 还; 还; 表示-01 :aspect performance
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 保护-01 ... (23 more)
  you have, the gold does not: have-reason-91 :ARG1 须-01; 须-01; 须-01 :ARG0 individual-person; 须-01 :ARG1 立法-01; 立法-01 :ARG1 国歌; 立法-01 :ARG0 individual-person; 立法-01 :aspect performance; 须-01 :aspect state; have-reason-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 identity-91; 国歌; identity-91 :ARG2 and ... (10 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 民族; 主义; 主义 :topic 爱国; 爱国; 故事 :topic country; country; country :name name; name; name :op1 "中国"; 渗透-01 :ARG0 and; 渗透-01; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01 ... (1 more)
  you have, the gold does not: 反映-02 :ARG0 国歌; 情结 :mod 爱国; 故事 :mod 中国; 反映-02 :direction 出来; 出来; 希望-01 :mod 通过-05; 通过-05; 通过-05 :ARG0 individual-person; 通过-05 :ARG1 立法-01; 立法-01 :ARG1 国歌; 国歌; 立法-01 :aspect performance; 通过-05 :aspect performance
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op3 "代表"; name :op4 "大会"; name :op5 "常务"; name :op6 "委员会" ... (16 more)
  you have, the gold does not: 通过-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "全国人民代表大会常务委员会"; 通过-01 :temporal date-entity; 通过-01 :manner 表决-01; 表决-01 :ARG0 government-organization; 表决-01 :ARG1 law; 表决-01 :mod 会议; 会议 :mod 全体; 会议 :ord None; None; None :value 3; None :unit 次
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: 写下-01; 写下-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "于海"; 写下-01 :ARG1 感慨; 感慨; identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and; and :op1 exist-91; exist-91; exist-91 :ARG1 中 ... (42 more)
  you have, the gold does not: 通过-01 :ARG1 law; law; law :name name; name :op1 "国歌"; name :op2 "法"; 宣布-01 :temporal 后
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01 :ARG2 让-02; 更多; 管乐; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上
  you have, the gold does not: 呼吁-01 :ARG2 须-01; 须-01; 须-01 :ARG0 individual-person; 须-01 :ARG1 让-02; 让-02 :aspect performance; 须-01 :aspect state; 呼吁-01 :mod 也; 也; 呼吁-01 :mod 曾; 曾; 呼吁-01 :place 会; 会; 会 :mod 会上
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 4; 评为-01 :aspect performance ... (12 more)
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :ARG1 individual-person; 获评-00 :ARG2 award; name :op1 "第四届"; name :op2 "北京"; name :op3 "十大"; name :op4 "杰出"; name :op5 "青年"; 获评-00 :temporal date-entity; 获评-00 :aspect performance; 评选-01 :ARG0 newspaper; newspaper; newspaper :name name ... (2 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家; 名家; 名家 :mod 德艺双馨 ... (2 more)
  you have, the gold does not: 授予-01 :ARG0 armed-organization; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 award; award; award :name name; name; name :op1 "德艺双馨"; name :op2 "的"; name :op3 "名师"; name :op4 "名家"; 授予-01 :ARG2 individual-person; individual-person; individual-person :name name ... (2 more)
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; name :op1 "解放军报"; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中 ... (82 more)
  you have, the gold does not: and :op1 出版-01; name :op1 "解放军"; name :op2 "报"; and :op2 评价-01; 评价-01; 评价-01 :ARG0 newspaper; 评价-01 :ARG1 individual-person; 评价-01 :ARG2 题; 题 :mod 军中; 军中 :mod 第一; 军中 :mod 青年; 军中 :mod 指挥; 评价-01 :aspect performance; and :op3 称-01 ... (22 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (author :full-affirmative 知名-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)) ... (245 more)
  you have, the gold does not: (document-creation-time :before 毕业-01(s1)); (document-creation-time :before 考入-01(s1)); (考入-01(s1) :overlap date-entity(s1)); (root :contained date-entity(s1)); (document-creation-time :before 任-01(s2)); (document-creation-time :overlap 任-01(s2)); (author :full-affirmative 任-01(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :before 享受-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before 担任-01(s4)); (author :full-affirmative have-mod-91(s4)); (document-creation-time :before 提出-01(s5)); (提出-01(s5) :overlap 当选-01(s5)); (author :full-affirmative identity-91(s5)); (document-creation-time :before 出生-01(s6)); (出生-01(s6) :overlap 成长-01(s6)); (document-creation-time :before 学习-01(s8)); (document-creation-time :before 虚报-01(s9)); (虚报-01(s9) :overlap 底(s9)); (document-creation-time :before 通过-03(s10)); (通过-03(s10) :overlap 录取-01(s10)); (document-creation-time :before 到-01(s11)); (root :contained date-entity(s11)); (armed-organization(s2) :same-entity armed-organization(s11)); (document-creation-time :before but-91(s12)); (but-91(s12) :overlap 接到-01(s12)); (author :full-affirmative 入选-01(s12)) ... (67 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: and :op1 identity-91; identity-91 :ARG2 人; 人; 人 :place city; city :place province; province; province :name name; name :op1 "山东"; and :op2 identity-91; identity-91; identity-91 :ARG1 individual-person; have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅 ... (37 more)
  you have, the gold does not: and :op1 毕业-01; individual-person :place city; 指挥家 :mod 军旅; and :op2 考入-01; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "解放军"; name :op2 "军乐团"; consecutive :op2 指挥; 指挥 ... (24 more)
  you have, the gold does not: implicit-argument :refer-person 3rd; implicit-argument :refer-number singular; 任-01 :ARG1 and; and; and :op1 演奏员; and :op2 指挥; and :op3 None; None; None :mod 乐队; and :op4 None; None; None :mod 副; and :op5 None; 任-01 :temporal 间 ... (9 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 委员; 委员; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op2 "政协"; political-organization :ord and; and; and :op1 ordinal-entity; 届; and :op2 ordinal-entity ... (39 more)
  you have, the gold does not: and :op1 None; None; None :mod 政协; None :mod 全国; None :ord ordinal-entity; None :mod 政协; None :mod 全国; None :ord ordinal-entity; None :mod 文联; None :mod 全国; and :op2 None; and :op3 None; and :op4 None; None ... (9 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 演奏-01; 演奏-01 :ARG1 国歌; 演奏-01 :aspect performance; 指挥 :place 活动; 活动; 活动 :topic 庆典; 重大; 国家; 担任-01 :frequency 多次; 担任-01 :mod 曾 ... (2 more)
  you have, the gold does not: 知名-01 :cause 指挥-01; 指挥-01; 指挥-01 :ARG0 individual-person; 指挥-01 :ARG1 国歌; 国歌 :mod 演奏; 指挥-01 :mod 多次; 担任-01 :ARG1 指挥-01; 指挥 :mod 演奏; 指挥 :mod 国歌; 担任-01 :manner 庆典; 活动-00 :ARG1 庆典; 活动-00; 指挥-01 :aspect habitual; 知名-01 :mod 因
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :place 会议; 会议; 会议 :mod government-organization; government-organization ... (33 more)
  you have, the gold does not: and; and :op1 当选-01; 委员 :mod 政协; 委员 :mod 全国; 当选-01 :temporal 后; 后 :op1 date-entity; and :op2 提出-01; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法; 立法; 立法 :ARG1 国歌; 提出-01 :mod 连续; 提出-01 :frequency 十年 ... (9 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: city :place province; province; province :name name; name :op1 "山东"; 成长-01 :ARG0 出生-01; name
  you have, the gold does not: 成长-01 :ARG0 individual-person
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and :op1 参加-01; 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; between :op2 年级; 年级 ... (47 more)
  you have, the gold does not: 参加-01 :ARG0 implicit-argument; implicit-argument; implicit-argument :refer-person 3rd; implicit-argument :refer-number singular; 学校 :part 宣传队; 参加-01 :temporal 时; 时; 时 :op1 小学; 小学 :ord ordinal-entity; ordinal-entity :range 年级; 年级 :quant 三; 年级 :unit 年级; 时 :conj and; 时 :aspect performance
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; 为主-01; 为主-01 :ARG0 and; and :op1 学习-01; 学习-01; 学习-01 :ARG0 individual-person; individual-person :mod 幼年; 学习-01 :ARG1 音乐; 音乐; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person ... (12 more)
  you have, the gold does not: and :op1 摸索-00; 摸索-00; 摸索-00 :ARG0 individual-person; 摸索-00 :mod 自己; 摸索-00 :temporal 幼年; 摸索-00 :aspect activity; and :op2 尽显-00; 尽显-00 :ARG1 天赋; 天赋 :poss individual-person
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and; and :op1 虚报-01; 岁; 虚报-01 :temporal 底; date-entity :part 底; and :op2 报名-01; 报名-01 :ARG0 s9i2; s9i2; 报名-01 :aspect performance; 报名-01 :purpose 参加-01; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程 ... (1 more)
  you have, the gold does not: 虚报-01 :ARG2 报名-01; 报名-01 :ARG0 individual-person; 报名-01 :ARG1 参加-01; 参加-01 :ARG1 military; military; military :name name; name; name :op1 "工程兵"; 虚报-01 :temporal date-entity; 底 :part date-entity
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 体检; 政审; 全部; 录取-01 :reason 满-02; 满-02; 满-02 :ARG0 年龄; 满-02 :ARG1 要求; 要求; 满-02 :aspect state; 满-02 :polarity -
  you have, the gold does not: 录取-01 :ARG0 organization; organization; 录取-01 :cause 未满-00; 未满-00; 未满-00 :ARG1 individual-person; 未满-00 :ARG2 年龄; 要求-01 :ARG1 年龄; 要求-01
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: 到-01 :ARG1 province; province; province :name name; name; name :op1 "山东"; 招生-01 :aspect performance; and :op2 exist-91; exist-91; exist-91 :ARG1 city; city; city :name name; name; name :op1 "高密"; city :mod 整个 ... (6 more)
  you have, the gold does not: 到-01 :ARG1 山东; 山东; and :op2 有-01; 有-01; 有-01 :ARG0 高密; 高密; 有-01 :ARG1 名额; 名额 :mod 整个; 名额 :mod 只; 有-01 :aspect state
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 再次; 体检-01 :aspect performance; 后 :op1 temporal-quantity; temporal-quantity ... (27 more)
  you have, the gold does not: but-91; but-91 :ARG1 导致-01; 导致-01; 导致-01 :ARG0 咳嗽-01; 导致-01 :ARG1 有-01; 有-01; 有-01 :ARG0 肺部; 有-01 :ARG1 钙化点; 导致-01 :aspect state; but-91 :ARG2 and; and; and :op1 空缺-00; 空缺-00; 空缺-00 :ARG1 名额 ... (12 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 满-02 :ARG0 individual-person; 满-02; 满-02 :ARG1 temporal-quantity; 岁; 满-02 :temporal 当时; 当时; 满-02 :aspect state; 满-02 :polarity -; 通过-03 :ARG1 体检; 体检; 通过-03 :manner 顺利; 顺利 ... (8 more)
  you have, the gold does not: and :op1 通过-03; individual-person :age temporal-quantity; 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 通过-03 :mod 顺利; 通过-03 :temporal 后来; 后来; and :op2 考入-01; 考入-01 :manner 凭借-01; and
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; 考入-01 :aspect performance; consecutive :op2 开始-01; 开始-01; 开始-01 :ARG0 individual-person; 开始-01 :ARG1 学习-01; 音乐; 开始-01 :mod 才; 才; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 学习-01 :mod 才; 学习-01 :mod 正式
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 西洋; 离开-01 :ARG0 individual-person; 离开-01 :aspect performance; 接触-00 :aspect performance
  you have, the gold does not: 接触-00 :ARG0 implicit-argument; implicit-argument; implicit-argument :refer-person 3rd; implicit-argument :refer-number singular; 离开-01 :ARG0 implicit-argument; 接触-00 :mod 完全; 接触-00 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG0 老师; 老师; 吹奏-00 :aspect habitual; 分配-01 :temporal 后; 进入-01 :ARG1 军乐团; 军乐团; 进入-01 :aspect performance; 分配-01 :aspect performance
  you have, the gold does not: 吹奏-00 :temporal 后; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "军乐团"; 分配-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "老师"; 吹奏-00 :aspect performance
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; name; name :op1 "解放军"; name :op2 "军乐团"; have-91 :ARG1 时间 ... (50 more)
  you have, the gold does not: and :op1 处于-01; 处于-01 :ARG0 文化大革命; 文化大革命; 文化大革命 :mod 当年; 时期 :mod 文化; 时期 :mod 大革命; 处于-01 :cause 每天; 每天 :mod 只有; 每天 :quant less-than; less-than; less-than :op1 1; less-than :unit 小时; and :op2 练习-01; 练习-01 :mod 也 ... (14 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 乐器; 乐器 :mod 西洋; 西洋; have-91 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :ARG1 and; 勤奋; 悟性; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 要领 :mod 西洋; 掌握-01 :manner and
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive; consecutive :op1 脱颖而出-01; 脱颖而出-01; 脱颖而出-01 :ARG0 individual-person; 脱颖而出-01 :ARG1 考核; 考核 :temporal 之后; 脱颖而出-01 :aspect performance; consecutive :op2 进入-01; 进入-01 :ARG1 阶段; 阶段; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :place 院校 ... (7 more)
  you have, the gold does not: 脱颖而出-00; 脱颖而出-00 :ARG1 individual-person; 脱颖而出-00 :temporal 之后; 之后 :op1 考核; 考核 :mod 之后; 脱颖而出-00 :ARG2 进入-01; 进入-01 :ARG1 学习阶段; 学习阶段; 学习阶段 :mod 院校; 学习阶段 :mod 正规; 学习阶段 :mod 紧张; 脱颖而出-00 :aspect performance
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; name :op1 "解放军"; name :op2 "军乐团"; 指挥; have-org-role-91 :ARG3 指挥; and :op3 队长; 队长; have-org-role-91 :ARG3 队长; have-org-role-91 ... (32 more)
  you have, the gold does not: and :op1 任-01; and; and :op3 None; None; None :mod 乐队; and :op4 None; None; None :mod 副; 任-01 :temporal 间; 间; 间 :op1 date-entity; 间 :op2 date-entity; and :op2 出任-01; 出任-01 :ARG1 s20x团长 ... (10 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; 自办-01 :ARG1 association; association; association :name name; 自办-01 :temporal date-entity; 自办-01 :aspect performance; consecutive :op2 推举-01; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-00; 自办-00; 自办-00 :ARG0 implicit-argument; implicit-argument :refer-person 3rd; implicit-argument :refer-number singular; 自办-00 :ARG1 organization; organization; organization :name name; 自办-00 :temporal date-entity; 自办-00 :aspect performance; and :op2 推举-01; 推举-01 :mod 被
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG1 show; show; show :name name; name; name :op1 "中国"; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: implicit-argument :refer-person 3rd; implicit-argument :refer-number singular; 举办-01 :ARG1 展演-00; 展演-00; 展演-00 :mod 团队; 团队; 团队 :mod 管乐; 团队 :mod 优秀; 团队 :mod 非职业; 团队 :mod 首届; 团队 :mod 中国
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01; 放到-01 :ARG0 individual-person; 放到-01 :ARG1 精力; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; and; and :op1 推广-01; 推广-01 :ARG0 individual-person; 管乐; 推广-01 :aspect performance; and :op2 普及-01; 普及-01 ... (39 more)
  you have, the gold does not: and :op1 放到-00; 放到-00; 放到-00 :ARG0 individual-person; 放到-00 :ARG1 精力; 精力 :mod 更多; 放到-00 :ARG2 推广-01; 放到-00 :temporal 后; 放到-00 :aspect habitual; 讲座 :mod 普及; 讲座 :mod 音乐; 举办-01 :location 高校; 举办-01 :mod 先后; 举办-01 :aspect habitual; 带队-01 :ARG1 部队 ... (11 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG1 and; and; and :op1 执委; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op2 "艺术"; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业" ... (45 more)
  you have, the gold does not: 担任-01 :ARG1 执委; 执委 :mod 资格; 执委 :mod 评审; 执委 :mod 艺术系列; 艺术系列; 艺术系列 :mod 解放军; 执委 :mod 专业; 专业; 专业 :mod 音乐; 担任-01 :ARG2 副; 副 :mod 主任; 担任-01 :aspect state; 评委 :mod 比赛; 评委 :mod 许多 ... (18 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授; 教授 :mod 兼职; 兼职; 教授 :place 大学; 大学; 大学 :unit 所; 所; 大学 :example and; and :op1 school; school ... (45 more)
  you have, the gold does not: and :op1 教授-00; 教授-00; 教授-00 :ARG0 individual-person; 教授-00 :ARG1 and; and :op1 None; None; None :name name; None :name name; None :name name; None :mod 十余所; and :op2 None; and :op3 None; and :op4 None; 教授-00 :mod 兼职 ... (17 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 届; 政协 :mod 全国; 全国; consecutive :op2 进入-01; 进入-01 :purpose 参政-01; 参政-01; 参政-01 :ARG0 individual-person ... (3 more)
  you have, the gold does not: and; and :op1 当选-01; 委员 :mod 政协; 委员 :mod 全国; 委员 :ord ordinal-entity; and :op2 进入-01; 进入-01 :mod 参政; and :op3 连任-01; 连任-01 :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 10; temporal-quantity :unit 年; 年; 连续 ... (10 more)
  you have, the gold does not: and; and :op1 当选-01; 委员 :mod 政协; 委员 :mod 全国; 当选-01 :temporal 后; 后 :op1 date-entity; and :op2 提出-01; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法; 立法; 立法 :ARG1 国歌; 提出-01 :frequency 十年; 十年 ... (3 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 出现-01 :ARG0 使用-01; 使用-01; 使用-01 :ARG1 国歌; 使用-01 :aspect performance; 乱象 :example and; 改变-01 :ARG1 and; and; and :op1 速度; 速度 :mod 国歌; and :op2 情绪; 情绪 :mod 国歌; 改变-01 :manner 随意; 随意; and :op2 and ... (24 more)
  you have, the gold does not: 乱象 :mod 近年来; 出现-01 :ARG0 国歌; 国歌 :mod 使用; 出现-01 :aspect performance; 表示-01 :ARG2 会上; 会上; 表示-01 :location 会; 会 :mod 会上; 表示-01 :example and; 改变-01 :ARG0 implicit-argument; implicit-argument; implicit-argument :refer-person 3rd; implicit-argument :refer-number plural; 改变-01 :ARG1 速度 ... (24 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01 :ARG0 人; 人; 人 :quant 一些; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; 亵渎; or :op3 侮辱; 侮辱; 侮辱 :mod 甚至; 甚至 ... (16 more)
  you have, the gold does not: and :op1 作出-01; 作出-01 :ARG0 person; person; person :mod 一些; person :quant 一些; 行为 :mod 不尊重; 行为 :mod 亵渎; 行为 :mod 侮辱; 行为 :topic 国歌; 作出-01 :mod 甚至; and :op2 篡改-01; 篡改-01 :ARG0 person; person; person :mod 一些 ... (8 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; 历史; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; 乐谱; have-mod-91 :ARG1 统一; 统一; have-mod-91 :aspect state; have-mod-91 :polarity - ... (18 more)
  you have, the gold does not: 变动 :quant 几次; 几次; 变动 :mod 历史上; and :op2 统一-01; 统一-01; 统一-01 :ARG0 版本; 统一-01 :polarity -; 统一-01 :aspect state; and :op3 统一-01; 统一-01; 统一-01 :ARG0 标准; 统一-01 :ARG1 速度; 速度 :mod 力度; 速度 :mod 方面 ... (2 more)
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and; and :op1 看到-01; 看到-01; 看到-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "于海"; 看到-01 :ARG1 新闻; 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 发现-01 ... (75 more)
  you have, the gold does not: empty
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 存在-01 :aspect state; 表示-01 :temporal 发表-01; 发表-01 :place newspaper; newspaper; newspaper :name name ... (4 more)
  you have, the gold does not: and; and :op1 发表-01; 文章 :location 报; 报; 报 :mod 艺术; 报 :mod 中国; 发表-01 :temporal 时; 时; 发表-01 :mod 还; and :op2 表示-01; 表示-01 :ARG1 问题; 问题 :topic 意识; 意识 :poss 国歌; 问题 :mod 存在 ... (2 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; 保护-01; 保护-01 :ARG1 国歌; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00 ... (31 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 声音; 声音 :mod 第一; 声音 :topic 标志; 标志 :mod 国家; identity-91 :ARG1 声音; identity-91 :ARG2 国歌; 认为-01 :aspect state; and :op2 受到-01; 受到-01 :ARG0 国歌; 国歌; 受到-01 :ARG1 保护 ... (14 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: and :op1 精神; 精神; 精神 :mod 民族; 民族; and :op2 情结; 情结; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; and :op3 故事; 故事; 故事 :topic country; country ... (10 more)
  you have, the gold does not: 反映-02 :ARG0 立法-01; 立法-01 :ARG0 individual-person; 立法-01 :aspect performance; and :op1 None; None; None :mod 民族; and :op2 None; None; None :mod 爱国; None :mod 主义; and :op3 None; None; None :mod 中国; 反映-02 :direction 出来 ... (2 more)
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; 会议; 会议 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 29; ordinal-entity :unit 次; 次; 会议 :part political-organization; political-organization; political-organization :name name; name :op1 "全国"; name :op3 "代表"; name :op4 "大会"; name :op5 "常务" ... (20 more)
  you have, the gold does not: 表决-01 :ARG0 committee; committee; committee :name name; name :op1 "第十二届"; name :op2 "全国"; name :op3 "人民"; name :op4 "代表"; name :op5 "大会"; name :op6 "常务"; name :op7 "委员会"; 表决-01 :ARG1 法; 法; 法 :name name
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: identity-91 :ARG1 感慨; identity-91; identity-91 :ARG2 and; and :op1 exist-91; exist-91; exist-91 :ARG1 中; 中; 中 :op1 国歌; exist-91 :ARG2 故事; 故事 :topic country; country; country :name name; name; name :op1 "中国" ... (29 more)
  you have, the gold does not: and :op1 宣布-01; 通过-01 :ARG1 法律; 法律; 法律 :topic 国歌; and :op2 写下-01; 表示-01 :ARG0 感慨; 表示-01; 表示-01 :ARG1 and; and; and :op1 有-01; 有-01; 有-01 :ARG0 国歌; 有-01 :ARG1 故事; 故事 :mod 中国 ... (15 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "于海"; 呼吁-01 :ARG2 让-02; 让-02; 让-02 :ARG1 孩子; 孩子; 孩子 :quant 更多; 更多; 让-02 :ARG2 喜欢-01; 喜欢-01 ... (10 more)
  you have, the gold does not: empty
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; award; award :name name; name :op1 "北京"; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届 ... (17 more)
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :ARG1 individual-person; 获评-00 :ARG2 奖; 奖; 奖 :name name; name :op1 "第四届"; name :op2 "北京"; name :op3 "十大"; name :op4 "杰出"; name :op5 "青年"; 获评-00 :temporal date-entity; 获评-00 :aspect performance; 评选-01 :ARG0 newspaper ... (5 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; and; and :op1 名师; 德艺双馨; and :op2 名家; 名家; 名家 :mod 德艺双馨
  you have, the gold does not: 授予-01 :ARG0 organization; organization; organization :name name; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 名师; 名师 :mod 名家; implicit-argument :refer-person 3rd; implicit-argument :refer-number singular
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; 出版-01 :ARG1 newspaper; 评价-02 :ARG1 individual-person; individual-person :name name; 评价-02 :aspect performance; 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 青年; 指挥 :place 军中 ... (90 more)
  you have, the gold does not: and :op1 出版-01; 出版-01 :ARG0 newspaper; 出版-01 :ARG1 报; 报; 报 :topic 第一; 第一; 第一 :mod 青年; 第一 :mod 军中; and :op2 评价-01; 评价-01; 评价-01 :ARG0 newspaper; 评价-01 :ARG1 指挥; 指挥 :mod 军中; 指挥 :topic 于海 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative implicit-predicate(s1)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (author :full-affirmative 颁发-01(s3)); (author :full-affirmative 享受-01(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (author :full-affirmative 担任-01(s4)); (author :full-affirmative 知名-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)) ... (294 more)
  you have, the gold does not: (document-creation-time :before 考入-01(s1)); (document-creation-time :before 任-01(s2)); (document-creation-time :overlap 担任-01(s2)); (author :full-affirmative 担任-01(s2)); (author :full-affirmative and(s3)); (document-creation-time :before 当选-01(s5)); (document-creation-time :before 出生-01(s6)); (individual-person(s6) :same-entity implicit-argument(s7)); (implicit-argument(s7) :same-entity individual-person(s8)); (document-creation-time :before 虚报-01(s9)); (document-creation-time :before 通过-03(s10)); (document-creation-time :before 到-01(s11)); (document-creation-time :before 导致-01(s12)); (author :full-affirmative 导致-01(s12)); (document-creation-time :before and(s13)); (后来(s13) :after and(s13)); (author :full-affirmative and(s13)); (armed-organization(s11) :same-entity name(s13)); (document-creation-time :before 学习-01(s14)); (individual-person(s14) :same-entity implicit-argument(s15)); (document-creation-time :before 吹奏-00(s16)); (implicit-argument(s15) :same-entity individual-person(s16)); (document-creation-time :before 处于-01(s17)); (individual-person(s16) :same-entity individual-person(s17)); (document-creation-time :before 掌握-01(s18)); (individual-person(s17) :same-entity individual-person(s18)); (document-creation-time :before 脱颖而出-00(s19)); (author :full-affirmative 脱颖而出-00(s19)) ... (34 more)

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
