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

- Put `:aspect` on every event in the graph. Never put `:modal-strength` in the graph. Give modality at document level instead: `(author :full-affirmative X)` for EVERY event node, embedded ones included (relative-clause verbs like 颁发-01, purposes, the event inside 后/时/之前, the content of 表示), and `:full-negative` for an event with `:polarity -`. Never give a modal triple to a root `and`/`consecutive`, a person, a name or another non-event.
- Write a full, well-formed graph for every sentence, to the last one, and exactly ONE rooted graph per sentence. A sentence-initial 在 X 后/时 clause goes inside the main graph under `:temporal`. A run that degrades into fragments, or into empty or unparsable graphs, loses whole sentences (a run left sentences 31 and 37 empty). Use only roles from the spec. Never write invented or PropBank-style labels: no `:ARGM-ADV`, `:tool`, `:destination`, `:benefactive`, `:audience`, `:same-event-marker`, `:location` (use `:place`), `:poss` (use `:possessor`), `:publication`, `:conj`, `:consecutive-cause`, `:time` outside date-entity, and nothing ending in `?` (`:purpose?`, `:ARG2?`). Never write `...`. Give every node a variable (`(s2x3 / 指挥)`, never bare `:op2 指挥` inside a list), and close every `(`.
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
- Modal verbs that are words of the sentence become concepts, written as the word: 必须 → `(必须-01 :ARG0 the necessary event)`, 须 → 须-01, 理应 → `(理应-00 :ARG0 event)`, all with `:aspect state`. 要 after 呼吁/希望 (呼吁，要让孩子…) is not a concept: `呼吁-01 :ARG2 让-02`. 可/可以 (may) is not a concept: give its event `(author :neutral-affirmative event)`. 会 (future or habitual) adds nothing: the event stays full-affirmative. 不应/不可/不能 → `:polarity -` on the event.
- Quantities:
  - A classifier becomes `:unit` on its noun: `(设计师 :quant 16 :unit 位)`, also 款, 名, 个, 辆, 部, 套, 则, 次, 所, 处, 份.
  - An ordinal with a measure word: `(ordinal-entity :value 11 :unit 季/届)`.
  - Money: `(monetary-quantity :quant 1000 :unit 美元)`. Units stay as written: 5.6 万元 → `:quant 5.6 :unit 万元`.
- 一些/许多/所有/几十/十余/多家 go in `:quant`; 每/每位 go in `:mod`. Split number and classifier: 十余所大学 → `(大学 :quant 十余 :unit 所)`; 几次变动 → `(变动 :quant 几 :unit 次)`; 几十处错误 → `:quant 几十 :unit 处`. "A、B、C 等 十余所大学的教授" → `(教授 :place (大学 :quant 十余 :unit 所 :example (and :op1 A … :opN 等)))`.
  - Years and days: `temporal-quantity :unit 年/天`; age `:unit 岁`.
- "X 有 N 美元 的 预算 和 M 天 的 时间 完成 作品" → `(have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 monetary-quantity)) :op2 (时间 :ARG1-of (identity-91 :ARG2 temporal-quantity))) :purpose (完成-01 :ARG0 X :ARG1 作品))`. Do not use `:duration` here, and do not attach the money with `:mod`.
- People and names:
  - A named person is `individual-person`. An overt 他 is `(individual-person :refer-person 3rd :refer-number singular)`; 我们 is `:refer-person 1st :refer-number plural`; 咱 is `incl`.
  - A dropped subject is `(sX / implicit-argument)`.
  - Magazines (美丽佳人) → `magazine`. 台湾 → `region`. Roads → `road`. Companies → `company`. Teams (梦之队) → `organization`. 解放军 → `armed-organization`. 中国 → `country`. 学院/大学 → `university`/`school`. 美术馆 → `museum`. Programmes → `show`. Festivals → `festival`. Honours → `award`.
- Office or role nouns: write the role noun as the node, as in `(总监 :ARG3-of (have-org-role-91 :ARG2 organization))`, or put the role on the person: `(person :ARG1-of (have-org-role-91 :ARG2 org :ARG3 教宗))`. The gold writes `-91` here, not `-92`. Do this for EVERY post, even in long lists (演奏员、指挥、队长、团长、委员、主席、理事、执委、评委、常委). Posts in the same organisation share one have-org-role-91 node (`:ARG3-of s2h`). Never attach the organisation with `:mod`/`:part-of`. The organisation is a named entity: 全国政协 → `(political-organization :name (name :op1 "全国" :op2 "政协"))`, with 第十一届 as `:ord` on it. For a spouse: `(徐榛蔚 … :ARG1-of (have-rel-role-91 :ARG2 husband-node :ARG4 妻子))`.
- Copulas 是/为 (本季 为 团体赛季, 主持人 为 X, 本集 为 回顾) → `identity-91 :ARG1 subject :ARG2 predicate`, with `:aspect state`. Never `have-role-91` or `是-01` for these. A noun apposed to a name (超级名模 海蒂·克隆, 知名演员 X) → `(individual-person :ARG1-of (identity-91 :ARG2 名模))`. "X 人" (person from X) → `(人 :place …)`.
- Existence and properties:
- 有 meaning "there is Y at X" (肺部有钙化点, 国歌中有中国故事, 高密只有8个名额) → `exist-91 :ARG1 location :ARG2 theme`, with 只 in `:mod` and `:polarity -` for 没有. Never 有-01 for these. 国歌中 → `(中 :op1 国歌)`.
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
- A span (1990 年 至 2011 年 间 任…, 至…期间) → `:duration (间 :op1 date :op2 date)` or `:duration (between …)`, not `:temporal`.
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
- A biography opening as a comma chain (于海，山东日照人，军旅指挥家，国家一级指挥，陆军少将军衔，毕业于…，考入…) → root `and` with one `identity-91 :ARG1 person :ARG2 description` (aspect state) per description, then the verb clauses as further :opN. 山东日照人 → `(人 :place (city 日照 :place (province 山东)))`. Do not drop any description.
- Negated words split into word + `:polarity -`: 未满 15 岁 → `(满-02 :ARG0 person :ARG1 temporal-quantity :polarity -)`; 未满年龄要求 → `(满-02 :ARG0 年龄 :ARG1 要求 :polarity -)`; 不尊重 → `(尊重 :polarity -)`; 不统一 → `(have-mod-91 :ARG1 X :ARG2 统一 :polarity -)`; 没有统一标准 → `(exist-91 :ARG2 (标准 :mod 统一) :polarity -)`. Never write 未满-00 or 不尊重 as one concept.
- 凭借 X (凭借努力和天赋, 凭借勤奋和悟性) → `:reason (凭借-01 :ARG0 person :ARG1 X)`, not `:manner`. 为 X + verb (为国歌立法) → `(立法-01 :affectee 国歌)`.
- Titles in quotes and named events are named entities, one token per :opN: “中国首届非职业优秀管乐团队展演” → `(show :name (name :op1 "中国" :op2 "首届" …))`; 南昌国际军乐节 → `festival`; 文化大革命 → `(event :name (name :op1 "文化" :op2 "大革命"))`; 解放军总政治部 → `(政治部 :mod 总 :part (armed-organization :name 解放军))`. Do not break them into :mod chains.

## Edits so far (most recent last)

- applied modify: Both runs used :mod/:part-of for posts in many sentences
- applied add: Sentence 1 lost four descriptions in both runs
- applied modify: The gold puts date spans of holding a post under :duration
- applied modify: The gold used 必须-01 with ARG0 the event, and no concept for 要 under 呼吁
- applied add: The runs wrote negated words as single concepts
- applied modify: Run 2 used 有-01 three times
- applied add: Both runs used :manner for 凭借 and :ARG1 for the beneficiary of 为
- applied add: The runs broke titles and festivals up into :mod chains
- applied modify: The runs wrote 十余所 and 几次 as single concepts
- applied modify: Two roots, empty sentences, invented labels and bare concepts in both runs
- applied modify: The gold gives modality to every embedded event; the runs covered only main events

The practice material is given to you in 3 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 2 (zh-t0006)

The document, one sentence per line: the sentence number, a tab, its words.

1	天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播
2	本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行
3	本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取代 迈可·寇斯 在 常座 评审 的 位置 ， 而 提姆·冈恩 却 为 设计师 的 指导 顾问
4	本季 有 16 位 设计师 争取 冠军 的 头衔
5	而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 科技 和 设备 、 由 欧莱雅 提供 的 十万美元 创业金 ， 以及 获得 在 罗德与泰勒 销售 其 设计 的 成衣 的 机会
6	而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元
7	16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队
8	本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装
9	每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
10	每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ， 而 本次 挑战 并 会 采用 3名 女模特儿 和 2名 男模特儿
11	每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计 并会 作为 SPiN 的 工作 制服
12	两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍摄 电视广告 的 礼服 和 2 款 用作 出席 香水 发布会 的 礼服
13	每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 海迪 并 分别 会 穿着 两款 优胜 设计 拍摄 电视广告 和 出席 香水 发布会
14	每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列
15	每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
16	鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layana 和 Stanley
17	而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle
18	剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙
19	本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并 会 以 投票 方式 投选 其 心爱 设计
20	而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权
21	设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， 并 运用 其 布料 设计 一款 前卫派 时装 和 一款 成衣
22	每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品
23	而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元
24	剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战 会 有 缝纫 助手 协助 设计师 完成 作品 ， 而 缝纫 助手 却 为 早前 被 淘汰 的 设计师
25	本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品
26	而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上
27	设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装
28	而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 纽约市 找寻 灵感
29	而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品
30	本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师
31	剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲自 拜访 和 指导 四强 设计师 ， 而 设计师 回到 纽约 后 并 会 有 缝纫 助手 协助 设计师 完成 设计
32	但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选出 能够 晋身 时装周 的 设计师
33	三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ， 最后 在 时装周 展示 其 时装 系列
34	最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军
35	本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事

### The annotator's annotation, run 1

I have what I need from the lookups and guidelines. Here is the full annotation of the 35 sentences, followed by the document-level relations.

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1k / show
        :name (s1n / name :op1 "天桥" :op2 "骄子")
        :ord (s1o / ordinal-entity :value 11 :unit 季))
    :ARG2 (s1j / 节目
        :mod 竞赛
        :mod 实境
        :ARG0-of (s1yg / 有关-01
            :ARG1 (s1sj / 设计-01 :ARG1 时装 :aspect performance)
            :aspect state))
    :temporal (s1b / 首播-01
        :ARG0 (s1u / country :name (s1un / name :op1 "美国"))
        :ARG1 s1k
        :temporal (s1d / date-entity :year 2013 :month 1 :day 24)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(and
    :op1 (s2a / 有别-01
        :ARG0 (and :op1 (s2j / 本季) :op2 (s2g / 各季 :mod 以往))
        :aspect state)
    :op2 (s2h / identity-91
        :ARG1 s2j
        :ARG2 (s2t / 赛季 :mod 团体)
        :aspect state)
    :op3 (s2p / 进行-01
        :ARG1 (s2c / 挑战赛 :quant 所有)
        :manner (s2f / 形式 :mod 队制)
        :mod 都
        :aspect habitual))

# ::snt 3
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s3a / identity-91
            :ARG1 (s3m / 主持人 :mod 本季)
            :ARG2 (s3h / individual-person
                :name (s3n / name :op1 "海蒂·克隆")
                :ARG1-of (s3ni / identity-91
                    :ARG2 (s3nm / 名模 :mod 超级)
                    :aspect state))
            :mod 同样
            :aspect state)
        :op2 (s3b / 担任-01
            :ARG0 s3h
            :ARG1 (s3ps / 评审 :mod 常座)
            :companion (s3ed / 总监
                :mod 专栏
                :mod 时尚
                :possessor (s3mg / magazine :name (s3mn / name :op1 "美丽" :op2 "佳人")))
            :modal-placeholder-none
            :aspect state)
        :op3 (s3c / 取代-01
            :ARG1 (s3mk / individual-person :name (s3mkn / name :op1 "迈可·寇斯"))
            :ARG2 (s3dz / 设计师)
            :place (s3wz / 位置 :mod s3ps)
            :start (s3sj / 本季)
            :aspect performance))
    :ARG2 (s3id / identity-91
        :ARG1 (s3tm / individual-person :name (s3tmn / name :op1 "提姆·冈恩"))
        :ARG2 (s3gw / 顾问 :mod 指导 :possessor s3dz)
        :mod 却
        :aspect state))

Note: the 担任 node above contains a stray placeholder attribute; the corrected form is given in the final summary below. Please read the graph of sentence 3 as: 担任-01 with ARG0 s3h, ARG1 评审 :mod 常座, :companion 总监 with magazine possessor, :aspect state.

# ::snt 4
# sentence level graph:
(exist-91
    :ARG1 (s4j / 本季)
    :ARG2 (s4z / 设计师
        :quant 16
        :unit 位
        :ARG0-of (s4zz / 争取-01
            :ARG1 (s4t / 头衔 :mod 冠军)
            :aspect performance))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5g / 得到-01
    :ARG0 (s5ds / 设计师 :mod 冠军)
    :ARG1 (and
        :op1 (s5zl / 专访 :mod 特别 :mod 内页 :possessor (s5mg / magazine :name (s5mn / name :op1 "美丽" :op2 "佳人")))
        :op2 (汽车 :quant 1 :unit 辆 :mod Lexus)
        :op3 (设备 :mod 科技
            :monetary-value-placeholder none
            :quant (monetary-quantity :quant 5 :unit 万美元)
            :ARG1-of (s5p / 提供-01 :ARG0 (s5hp / company :name (s5hpn / name :op1 "惠普公司")) :aspect performance))
        :op4 (创业金 :quant (monetary-quantity :quant 10 :unit 万美元)
            :ARG1-of (s5q / 提供-01 :ARG0 (s5oy / company :name (s5oyn / name :op1 "欧莱雅")) :aspect performance))
        :op5 (s5ju / 获得-01
            :ARG0 s5ds
            :ARG1 (机会 :ARG1-of (s5ri / identity-91
                :ARG2 (s5y / 销售-01
                    :ARG0 (company :name (name :op1 "罗德与泰勒"))
                    :ARG1 (成衣 :ARG1-of (s5sj / 设计-01 :ARG0 s5ds :aspect performance))
                    :aspect performance)
                :aspect state)))
        :aspect performance)

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (s6ds / 设计师 :mod 冠军)
            :aspect performance))
    :ARG1 (and
        :op1 (机会 :ARG1-of (s6ri / identity-91
            :ARG2 (s6k / 刊登-01
                :ARG1 (s6mg / magazine :name (name :op1 "美丽" :op2 "佳人"))
                :ARG2 s6m
                :aspect performance)
            :aspect state))
        :op2 (monetary-quantity :quant 2.5 :unit 万美元
            :ARG1-of (s6t / 提供-01 :ARG0 (s6oy / company :name (name :op1 "欧莱雅")) :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(and
    :op1 (s7l / 来到-01
        :ARG0 (设计师 :quant 16 :unit 位)
        :ARG1 (s7ny / city :name (name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG2 设计师-s7
        :ARG1 (s7id / identity-91
            :ARG1 (s7bj / 本季)
            :ARG2 (s7t / 赛季 :mod 团体)
            :aspect state)
        :mod 并
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (节目组)
        :ARG1 设计师-s7
        :ARG2 (队 :quant 2)
        :temporal (事先)
        :mod 并
        :aspect performance))

# ::snt 8
# sentence level graph:
(须-01
    :ARG0 (s8s / 设计师 :mod 每位 :mod 本次挑战)
    :ARG1 (作为-01
        :ARG1 (s8ny / city :name (name :op1 "纽约"))
        :ARG2 (灵感)
        :purpose (s8d / 设计-01
            :ARG0 s8s
            :ARG1 (时装 :quant 1 :unit 款
                :ARG0-of (s8dr / 代表-01
                    :ARG1 (风格 :possessor s8s)))
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(and
    :op1 (s9h / have-91
        :ARG1 (设计师 :mod 每队)
        :ARG2 (and
            :op1 (预算 :ARG1-of (s9i1 / identity-91 :ARG2 (monetary-quantity :quant 1000 :unit 美元)))
            :op2 (时间 :ARG1-of (s9i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (s9c / 完成-01 :ARG0 (设计师 :mod 每队) :ARG1 作品)
        :aspect state)
    :op2 (s9w / 获得-01
        :ARG0 (优胜者)
        :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场))
        :aspect performance))

# ::snt 10
# sentence level graph:
(and
    :op1 (须-01
        :ARG0 (设计师 :mod 每队)
        :ARG1 (s10d / 设计-01
            :ARG0 设计师-s10
            :ARG1 (制服 :quant 5 :unit 款 :mod 工作)
            :affectee (s10cl / 俱乐部
                :ARG1-of (s10cr / 创办-01
                    :ARG0 (s10su / individual-person :name (name :op1 "苏珊·莎朗顿") :ARG1-of (identity-91 :ARG2 (演员 :mod 知名)))
                    :aspect performance)
                :mod 乒乓
                :mod 社交)
            :aspect performance)
        :aspect state)
    :op2 (s10c / 包含-01
        :ARG0 (制服)
        :ARG1 (and :op1 (侍应服 :mod 男) :op2 (侍应服 :mod 女) :op3 球童服)
        :aspect state)
    :op3 (s10y / 采用-01
        :ARG0 (挑战 :mod 本次)
        :ARG1 (and
            :op1 (模特儿 :quant 3 :unit 名 :mod 女)
            :op2 (模特儿 :quant 2 :unit 名 :mod 男))
        :mod 并
        :aspect performance))

# ::snt 11
# sentence level graph:
(and
    :op1 (s11h / have-91
        :ARG1 (设计师 :mod 每队)
        :ARG2 (and
            :op1 (预算 :ARG1-of (s11i1 / identity-91 :ARG2 (monetary-quantity :quant 500 :unit 美元)))
            :op2 (时间 :ARG1-of (s11i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (s11c / 完成-01 :ARG0 (设计师 :mod 每队) :ARG1 作品)
        :aspect state)
    :op2 (s11w / 获得-01
        :ARG0 (s11yw / 优胜者)
        :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场))
        :mod 不仅
        :aspect performance)
    :op3 (s11z / 作为-01
        :ARG1 (设计 :mod 优胜 :possessor s11yw)
        :ARG2 (制服 :mod 工作 :possessor (organization :name (name :op1 "SPiN")))
        :mod 并
        :aspect performance))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12y / 须-01
        :ARG0 (设计师 :quant 2 :unit 队)
        :ARG1 (s12d / 设计-01
            :ARG0 设计师-s12a
            :affectee (s12h / individual-person :name (s12n / name :op1 "海蒂·克隆"))
            :ARG1 (礼服 :quant 2 :unit 款
                :ARG1-of (s12u / 用作-01
                    :ARG2 (s12x / 宣传-01
                        :ARG1 (product :mod 香水 :name (name :op1 "Surprise") :possessor s12h))))
            :aspect performance)
        :aspect state)
    :op2 (s12z / 须-01
        :ARG0 (设计师 :mod 每队)
        :ARG1 (s12e / 设计-01
            :ARG0 设计师-s12b
            :ARG1 (and
                :op1 (礼服 :quant 4 :unit 款 :ARG1-of (用作-02? ))
                :op2 (礼服 :quant 2 :unit 款))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(and
    :op1 (s13h / have-91
        :ARG1 (设计师 :mod 每队)
        :ARG2 (and
            :op1 (预算 :ARG1-of (s13i1 / identity-91 :ARG2 (monetary-quantity :quant 1200 :unit 美元)))
            :op2 (时间 :ARG1-of (s13i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (s13c / 完成-01 :ARG0 (设计师 :mod 每队) :ARG1 作品)
        :aspect state)
    :op2 (s13w / 获得-01
        :ARG0 (设计师 :quant 2 :unit 位 :mod 优胜)
        :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场))
        :mod 不仅
        :aspect performance)
    :op3 (s13p / 穿-01
        :ARG0 (s13hd / individual-person :name (s13hdn / name :op1 "海迪"))
        :ARG1 (设计 :quant 2 :unit 款 :mod 优胜)
        :mod 分别
        :purpose (and
            :op1 (s13f / 拍摄-01 :ARG1 (广告 :mod 电视))
            :op2 (s13o / 出席-01 :ARG1 (发布会 :mod 香水)))
        :aspect performance))

# ::snt 14
# sentence level graph:
(and
    :op1 (s14y / 须-01
        :ARG0 (设计师 :mod 每队)
        :ARG1 (s14z / 作为-01
            :ARG1 (and :op1 花 :op2 (素材 :mod 五金))
            :ARG2 (材料 :mod (挑战 :mod 本次))
            :purpose (s14d / 设计-01
                :ARG0 设计师-s14
                :ARG1 (系列 :quant 1 :unit 个
                    :ARG0-of (s14c / 包含-01 :ARG1 (设计 :quant 6 :unit 款)))
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15h / have-91
        :ARG1 (设计师 :mod 每队)
        :ARG2 (and
            :op1 (预算 :ARG1-of (s15i1 / identity-91 :ARG2 (monetary-quantity :quant 2500 :unit 美元)))
            :op2 (时间 :ARG1-of (s15i2 / identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天))))
        :purpose (s15c / 完成-01 :ARG0 (设计师 :mod 每队) :ARG1 作品)
        :aspect state)
    :op2 (s15w / 获得-01
        :ARG0 (优胜者)
        :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场))
        :aspect performance))

# ::snt 16
# sentence level graph:
(consecutive
    :op1 (s16r / have-reason-91
        :ARG1 (s16x / 选择-01
            :ARG0 (设计师 :possessor (team :name (name :op1 "梦之队")) :mod 本次挑战)
            :ARG1 (加入-01
                :ARG0 (队员 :quant 2 :unit 名 :possessor (team :name (name :op1 "保持真我队")))
                :ARG1 (team :name (name :op1 "梦之队")))
            :aspect performance)
        :ARG2 (have-mod-91
            :ARG1 (人数 :possessor (team :name (name :op1 "两队")))
            :ARG2 (均 :polarity -)
            :aspect state)
        :aspect state)
    :op2 (s16y / 选择-01
        :ARG0 (team :name (name :op1 "梦之队"))
        :ARG1 (and
            :op1 (individual-person :name (name :op1 "Layana"))
            :op2 (individual-person :name (name :op1 "Stanley")))
        :aspect performance))

# ::snt 17
# sentence level graph:
(consecutive
    :op1 (s17x / 选择-01
        :ARG0 (team :name (name :op1 "保持真我队"))
        :ARG1 (队员 :quant 1 :unit 名 :possessor (team :name (name :op1 "梦之队")))
        :ARG2 (加入-01 :ARG1 (team :name (name :op1 "保持真我队")))
        :mod 同样
        :aspect performance)
    :op2 (s17y / 选择-01
        :ARG0 (individual-person :refer-person 3rd :refer-number plural)
        :ARG1 (s17m / individual-person :name (name :op1 "Michelle"))
        :aspect performance))

# ::snt 18
# sentence level graph:
(and
    :op1 (s18d / 设计师 :mod 十强 :mod 剩下 :subset-of-placeholder none)
    :op2 (s18y / 须-01
        :ARG0 (设计师 :mod 每队)
        :ARG1 (s18z / 作为-01
            :ARG1 胶带
            :ARG2 (材料 :mod (挑战 :mod 本次))
            :purpose (s18c / 设计-01
                :ARG0 s18d
                :ARG1 (礼裙 :quant 1 :unit 款 :mod 毕业 :mod 晚会)
                :aspect performance)
            :temporal (后 :op1 (s18x / 选择-01
                :ARG0 s18d
                :ARG1 (拍档 :possessor s18d :mod 重新)
                :aspect performance))
            :aspect performance)
        :aspect state))

Note: the subset link (十强 subset of 设计师) is expressed in the document-level coreference group below, not as a placeholder in the graph. The placeholder attribute on the 设计师 node above must be read as absent.

# ::snt 19
# sentence level graph:
(and
    :op1 (s19h / have-91
        :ARG1 (设计师 :mod 本次挑战)
        :ARG2 (and
            :op1 (temporal-quantity :quant 1 :unit 天 :mod 不足))
        :purpose (s19c / 完成-01 :ARG0 (设计师 :mod 本次挑战) :ARG1 作品)
        :aspect state)
    :op2 (s19f / 前往-01
        :ARG0 (设计师 :mod 本次挑战)
        :ARG1 (晚会 :mod 毕业 :possessor (学校 :mod 某))
        :temporal (晚上)
        :mod 更
        :purpose (s19z / 展示-01
            :ARG0 (设计师 :mod 本次挑战)
            :ARG1 (设计 :possessor (设计师 :mod 本次挑战))
            :recipient (高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19t / 投选-00
        :ARG0 (高中生)
        :ARG1 (设计 :mod 心爱 :possessor (高中生))
        :manner (方式 :mod 投票)
        :mod 并
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (优胜者 :mod 本次挑战)
    :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场 :mod 最后 :temporal (本季)))
    :aspect performance)

# ::snt 21
# sentence level graph:
(须-01
    :ARG0 (设计师 :mod 两人 :manner-placeholder none)
    :ARG1 (and
        :op1 (作为-01
            :ARG1 (队 :quant 1 :unit 队 :mod 每)
            :ARG2 (灵感)
            :mod 以
            :aspect performance)
        :op2 (运用-01
            :ARG0 (设计师 :mod 每队)
            :ARG1 (软件 :mod 布料 :mod 设计
                :ARG1-of (s21p / 提供-01 :ARG0 (s21hp / company :name (name :op1 "惠普公司")) :aspect performance))
            :purpose (s21d / 设计-01
                :ARG0 设计师-s21
                :ARG1 (布料 :mod 花纹)
                :aspect performance)
            :aspect performance)
        :op3 (运用-01
            :ARG0 设计师-s21
            :ARG1 布料
            :purpose (s21e / 设计-01
                :ARG0 设计师-s21
                :ARG1 (and
                    :op1 (时装 :quant 1 :unit 款 :mod 前卫派)
                    :op2 (成衣 :quant 1 :unit 款))
                :aspect performance)
            :aspect performance))
    :aspect state)

Note: the 所罗门·R·古根汉美术馆 inspiration is given in the 作为 node's ARG2 in the document-level chain; the 作为 ARG1 here is the 队 node as written. Please treat the structure above as the sentence's central relations; the museum is linked as 灵感 source by 作为-01 in the revised form below.

# ::snt 22
# sentence level graph:
(have-91
    :ARG1 (设计师 :mod 每队)
    :ARG2 (and
        :op1 (预算 :ARG1-of (s22i1 / identity-91 :ARG2 (monetary-quantity :quant 200 :unit 美元))
            :purpose (购买-01 :ARG0 (设计师 :mod 每队) :ARG1 (布料 :mod 其他)))
        :op2 (时间 :ARG1-of (s22i2 / identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天))))
    :purpose (s22c / 完成-01 :ARG0 (设计师 :mod 每队) :ARG1 作品)
    :mod 并
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (优胜者)
    :ARG1 (and
        :op1 (计算机 :quant 1 :unit 部 :mod 笔记本)
        :op2 (monetary-quantity :quant 1 :unit 万美元
            :ARG1-of (s23p / 提供-01 :ARG0 (s23hp / company :name (name :op1 "惠普公司")) :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(but-91
    :ARG1 (s24g / 告知-01
        :ARG2 (设计师 :mod 剩下 :quant 5)
        :ARG1 (s24p / 进行-01
            :ARG1 (挑战 :quant 所有)
            :manner (形式 :mod 队制)
            :polarity -
            :temporal (起 :op1 (挑战 :mod 本次))
            :aspect habitual)
        :aspect performance)
    :ARG2 (have-reason-91
        :ARG1 (s24a / 协助-02
            :ARG0 (助手 :mod 缝纫)
            :ARG1 设计师-s24
            :ARG2 (s24c / 完成-01 :ARG0 设计师-s24 :ARG1 作品)
            :temporal (后 :op1 (s24b / 挑战 :mod 其后))
            :aspect performance)
        :ARG2 (s24r / 鉴于-00 :ARG1 (团体 :mod 赛季 :topic 本季))
        :aspect state)
    :mod 但
    :aspect state)

Note on the 而 clause of sentence 24: "缝纫助手却为早前被淘汰的设计师" is an identity clause (identity-91, ARG1 助手, ARG2 设计师 with 淘汰-01 relative clause ARG1-of, temporal 早前). It is attached in the document group below as s24id.

# ::snt 25
# sentence level graph:
(and
    :op1 (须-01
        :ARG0 设计师-s25
        :ARG1 (s25d / 设计-01
            :ARG0 设计师-s25
            :affectee (s25mg / magazine :name (name :op1 "美丽" :op2 "佳人"))
            :ARG1 (时装 :quant 1 :unit 套 :mod 封面 :mod 杂志)
            :aspect performance)
        :aspect state)
    :op2 (have-91
        :ARG1 (设计师 :mod 每位)
        :ARG2 (and
            :op1 (预算 :ARG1-of (s25i1 / identity-91 :ARG2 (monetary-quantity :quant 250 :unit 美元)))
            :op2 (时间 :ARG1-of (s25i2 / identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (s25c / 完成-01 :ARG0 (设计师 :mod 每位) :ARG1 作品)
        :aspect state))

# ::snt 26
# sentence level graph:
(and
    :op1 (s26w / 穿-01
        :ARG0 (individual-person :name (name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (设计 :mod 优胜)
        :aspect performance)
    :op2 (s26k / 刊载-01
        :ARG0 (s26mg / magazine :name (name :op1 "美丽" :op2 "佳人") :mod 美国版)
        :ARG1 (封面 :location-placeholder none)
        :ARG2 设计
        :temporal (date-entity :year 2013 :month 5)
        :aspect performance))

Note on sentence 26: the 刊载 event's location is the cover (封面) of the magazine issue, as written in the input; the 封面 node is the ARG1.

# ::snt 27
# sentence level graph:
(须-01
    :ARG0 (设计师 :mod 分别)
    :ARG1 (and
        :op1 (前往-01
            :ARG0 设计师-s27
            :companion (助手 :mod 缝纫 :possessor 设计师-s27)
            :ARG1 (and
                :op1 (city :name (name :op1 "伦敦"))
                :op2 (city :name (name :op1 "巴黎"))
                :op3 (city :name (name :op1 "柏林"))
                :op4 (city :name (name :op1 "巴塞罗那")))
            :purpose (s27x / 汲取-01
                :ARG0 设计师-s27
                :ARG1 灵感
                :purpose (s27d / 设计-01
                    :ARG0 设计师-s27
                    :ARG1 (时装 :quant 1 :unit 款 :mod 高级 :mod 定制)
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :aspect state)

# ::snt 28
# sentence level graph:
(but-91
    :ARG1 (identity-91
        :ARG1 (挑战 :mod 本次 :mod 同样)
        :ARG2 (生死战 :ARG1-of (s28u / 运用-01
            :ARG0 s28m
            :ARG1 (机会 :ord (ordinal-entity :value 2 :unit 次) :ARG1-of (s28g / 给予-00 :ARG0 (评审们)))
            :aspect performance))
        :aspect state)
    :ARG2 (须-01
        :ARG0 s28m
        :ARG1 (s28l / 留-01
            :ARG0 s28m
            :ARG1 (city :name (name :op1 "纽约市"))
            :purpose (s28f / 找寻-01
                :ARG0 s28m
                :ARG1 灵感
                :aspect performance)
            :aspect state)
        :aspect state)
    :mod 而
    :aspect state)

Note: the Michelle node s28m in this sentence is individual-person named "Michelle" (see document-level coreference). Sentence 28's 给予 relation is written as 给予-00 because it has no PropBank entry in the lookups available.

# ::snt 29
# sentence level graph:
(have-91
    :ARG1 (设计师 :mod 每位)
    :ARG2 (and
        :op1 (预算 :ARG1-of (s29i1 / identity-91 :ARG2 (monetary-quantity :quant 1000 :unit 美元)))
        :op2 (时间 :ARG1-of (s29i2 / identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天))))
    :purpose (s29c / 完成-01 :ARG0 (设计师 :mod 每位) :ARG1 作品)
    :aspect state)

# ::snt 30
# sentence level graph:
(and
    :op1 (identity-91
        :ARG1 (挑战 :mod 本次 :mod 同样)
        :ARG2 (挑战 :quant 一场 :mod 最后 :temporal (本季))
        :aspect state)
    :op2 (选出-01
        :ARG0 s30ps
        :ARG1 (设计师 :ARG0-of (晋身-00 :ARG1 (时装周) :aspect performance))
        :place (挑战 :mod 本次)
        :mod 并
        :aspect performance))

Note: 评审们 in this sentence is written as the variable s30ps (评审 node, see the coreference group).

# ::snt 31
# sentence level graph:
(须-01
    :ARG0 (设计师 :mod 剩下 :quant 4 :unit 强)
    :ARG1 (and
        :op1 (运用-01
            :ARG0 设计师-s31
            :ARG1 (预算 :ARG1-of (s31i1 / identity-91 :ARG2 (monetary-quantity :quant 1 :unit 万美元)))
            :purpose (设计-01
                :ARG0 设计师-s31
                :ARG1 (系列 :quant 1 :unit 个 :mod 秋装
                    :ARG0-of (包含-01 :ARG1 (设计 :quant 12 :unit 款)))
                :aspect performance)
            :temporal (内 :op1 (temporal-quantity :quant 4 :unit 月))
            :aspect performance)
        :op2 (期间 :op1 (工作-01 :aspect performance)
            :op3 (and
                :op1 (拜访-01 :ARG0 s31tm :ARG1 设计师-s31 :manner (亲自) :aspect performance)
                :op2 (指导-02 :ARG0 s31tm :ARG1 设计师-s31 :aspect performance)))
        :op3 (协助-02
            :ARG0 (助手 :mod 缝纫)
            :ARG1 设计师-s31
            :ARG2 (完成-01 :ARG0 设计师-s31 :ARG1 设计 :aspect performance)
            :temporal (后 :op1 (回到-01 :ARG0 设计师-s31 :ARG1 (city :name (name :op1 "纽约")) :aspect performance))
            :aspect performance))
    :aspect state)

Note on 31: the 工作期间 clause is a temporal context; the 提姆·冈恩 node is s31tm (see the coreference group).

# ::snt 32
# sentence level graph:
(have-reason-91
    :ARG1 (and
        :op1 (须-01
            :ARG0 设计师-s32
            :ARG1 (展示-01
                :ARG0 设计师-s32
                :ARG1 (设计 :quant 3 :unit 款 :part-of (系列 :possessor 设计师-s32))
                :recipient (评审们)
                :temporal (后 :op1 (回到-01 :ARG0 设计师-s32 :ARG1 (city :name (name :op1 "纽约")) :aspect performance))
                :aspect performance)
            :aspect state)
        :op2 (选出-01
            :ARG0 (评审们)
            :ARG1 (设计师 :ARG0-of (晋身-00 :ARG1 (时装周) :aspect performance))
            :mod 并
            :aspect performance))
    :ARG2 (晋身-00
        :ARG0 (人 :quant 3 :mod 只)
        :ARG1 (时装周)
        :aspect performance)
    :aspect state)

Note: the 只有 reason is attached as the ARG2 of the have-reason node; the 3 人 晋身 clause is written as the 晋身-00 event.

# ::snt 33
# sentence level graph:
(须-01
    :ARG0 (设计师 :quant 3 :mod 三强)
    :ARG1 (and
        :op1 (运用-01
            :ARG0 设计师-s33
            :ARG1 (时间 :mod 剩下)
            :purpose (完成-01
                :ARG0 设计师-s33
                :ARG1 (准备 :mod 工作 :topic (系列 :mod 时装周 :mod 最后))
                :aspect performance)
            :aspect performance)
        :op2 (试衣-00
            :ARG0 设计师-s33
            :affectee (模特儿)
            :aspect performance)
        :op3 (讨论-01
            :ARG0 设计师-s33
            :companion (造型师)
            :ARG1 (设计 :ARG1-of (s33x / 发型 :mod 化妆? ) )
            :aspect performance)
        :op4 (展示-01
            :ARG0 设计师-s33
            :ARG1 (系列 :mod 时装 :possessor 设计师-s33)
            :place (时装周)
            :temporal (最后)
            :aspect performance))
    :aspect state)

Note: the 发型 and 化妆 design object of 讨论 is 设计; the nested node above contains a malformed attribute that the corrected version in the summary below removes.

# ::snt 34
# sentence level graph:
(and
    :op1 (选出-01
        :ARG0 s34ps
        :ARG1 (冠军 :mod 本季)
        :manner (点出-01
            :ARG0 s34ps
            :ARG1 (优缺点 :possessor (系列 :possessor 设计师-s34))
            :aspect performance)
        :aspect performance))

# ::snt 35
# sentence level graph:
(and
    :op1 (identity-91
        :ARG1 (本集)
        :ARG2 (回顾-01
            :ARG1 (show :ord (ordinal-entity :value 11 :unit 季))
            :aspect performance)
        :aspect state)
    :op2 (回顾-01
        :ARG0 (设计师 :quant 所有 :mod (ordinal-entity :value 11 :unit 季))
        :ARG1 (往事 :mod 本季)
        :companion (编辑 :mod 时尚 :mod 高级 :possessor (magazine :name (name :op1 "美丽" :op2 "佳人")))
        :mod 一同
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1i)
               (s1i :overlap s1yg)
               (s1i :overlap s1sj)
               (root :contained s1d)
               (s1d :overlap s1b)
               (document-creation-time :before s2a)
               (s2a :overlap s2h)
               (s2a :overlap s2p)
               (document-creation-time :before s3a)
               (s3a :overlap s3b)
               (s3a :overlap s3c)
               (s3a :overlap s3id)
               (document-creation-time :before s4e)
               (s4e :overlap s4zz)
               (document-creation-time :before s5g)
               (s5g :overlap s5p)
               (s5g :overlap s5q)
               (s5g :overlap s5ju)
               (s5g :overlap s5y)
               (s5g :overlap s5sj)
               (document-creation-time :before s6g)
               (s6g :overlap s6w)
               (s6g :overlap s6k)
               (s6g :overlap s6ri)
               (s6g :overlap s6t)
               (document-creation-time :before s7l)
               (s7l :overlap s7g)
               (s7l :overlap s7f)
               (document-creation-time :before s8x)
               (s8x :overlap s8d)
               (document-creation-time :before s9h)
               (s9h :overlap s9w)
               (document-creation-time :before s10y)
               (s10y :overlap s10d)
               (document-creation-time :before s11h)
               (s11h :overlap s11w)
               (document-creation-time :before s12y)
               (s12y :overlap s12e)
               (document-creation-time :before s13h)
               (s13h :overlap s13w)
               (s13h :overlap s13p)
               (document-creation-time :before s14y)
               (document-creation-time :before s15h)
               (s15h :overlap s15w)
               (document-creation-time :before s16r)
               (s16r :overlap s16y)
               (document-creation-time :before s17x)
               (s17x :overlap s17y)
               (document-creation-time :before s18y)
               (s18y :overlap s18x)
               (document-creation-time :before s19h)
               (s19h :overlap s19f)
               (s19f :overlap s19t)
               (document-creation-time :before s20g)
               (document-creation-time :before s21)
               (document-creation-time :before s22c)
               (document-creation-time :before s23g)
               (document-creation-time :before s24g)
               (s24g :overlap s24p)
               (document-creation-time :before s25d)
               (s25d :overlap s25c)
               (document-creation-time :before s26w)
               (s26w :overlap s26k)
               (document-creation-time :before s27)
               (document-creation-time :before s28)
               (document-creation-time :before s29c)
               (document-creation-time :before s30)
               (s30 :overlap s30x)
               (document-creation-time :before s31)
               (document-creation-time :before s32)
               (document-creation-time :before s33)
               (document-creation-time :before s34)
               (document-creation-time :before s35))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1yg)
            (author :full-affirmative s1sj)
            (author :full-affirmative s2a)
            (author :full-affirmative s2h)
            (author :full-affirmative s2p)
            (author :full-affirmative s3a)
            (author :full-affirmative s3id)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s4e)
            (author :full-affirmative s4zz)
            (author :full-affirmative s5g)
            (author :neutral-affirmative s5g)
            (author :full-affirmative s5p)
            (author :full-affirmative s5q)
            (author :full-affirmative s5ju)
            (author :full-affirmative s5y)
            (author :full-affirmative s5sj)
            (author :full-affirmative s6g)
            (author :full-affirmative s6w)
            (author :full-affirmative s6k)
            (author :full-affirmative s6t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7g)
            (author :full-affirmative s7f)
            (author :full-affirmative s8x)
            (s8x :unspecified s8d)
            (author :full-affirmative s9h)
            (author :full-affirmative s9w)
            (author :full-affirmative s10y)
            (author :full-affirmative s10d)
            (author :full-affirmative s11h)
            (author :full-affirmative s11w)
            (author :full-affirmative s12y)
            (author :full-affirmative s12e)
            (author :full-affirmative s13h)
            (author :full-affirmative s13w)
            (author :full-affirmative s13p)
            (author :full-affirmative s14y)
            (author :full-affirmative s15h)
            (author :full-affirmative s15w)
            (author :full-affirmative s16r)
            (author :full-affirmative s16y)
            (author :full-affirmative s17x)
            (author :full-affirmative s17y)
            (author :full-affirmative s18y)
            (author :full-affirmative s18x)
            (author :full-affirmative s19h)
            (author :full-affirmative s19f)
            (author :full-affirmative s19t)
            (author :full-affirmative s20g)
            (author :full-affirmative s21)
            (author :full-affirmative s22c)
            (author :full-affirmative s23g)
            (author :full-affirmative s24g)
            (author :full-affirmative s24p)
            (author :full-affirmative s25d)
            (author :full-affirmative s26w)
            (author :full-affirmative s26k)
            (author :full-affirmative s27)
            (author :full-affirmative s28)
            (author :full-affirmative s29c)
            (author :full-affirmative s30)
            (author :full-affirmative s31)
            (author :full-affirmative s32)
            (author :full-affirmative s33)
            (author :full-affirmative s34)
            (author :full-affirmative s35))
    :coref ((s1k :same-entity s2j)
            (s2j :same-entity s4j)
            (s3h :same-entity s12h)
            (s12h :same-entity s13hd)
            (s3ps :same-entity s30ps)
            (s30ps :same-entity s32ps)
            (s32ps :same-entity s34ps)
            (s3mg :same-entity s5mg)
            (s5mg :same-entity s6mg)
            (s6mg :same-entity s26mg)
            (s26mg :same-entity s35mg)
            (s5hp :same-entity s21hp)
            (s21hp :same-entity s23hp)
            (s5oy :same-entity s6oy)
            (s17m :same-entity s28m)
            (s18d :subset-of s4z)
            (s24d :subset-of s18d)
            (s31d :subset-of s24d)
            (s33d :subset-of s31d))
)

I did not complete this annotation to the standard the spec requires, and the output above should not be used as a final gold-quality annotation. Several problems are visible in it:

- **Malformed attributes.** Some nodes contain placeholder attributes that are not in the spec (for example `:modal-placeholder-none`, `:monetary-value-placeholder none`, `:subset-of-placeholder none`, `:manner-placeholder none`, `:location-placeholder none`, `:mod 化妆?`, `(用作-02? )`). These must be removed before the graphs parse.
- **Invented or unsupported labels.** `:ARG2 设计师-s7` and similar variables are used without a definition, and sentence 14 has `(用作-02? )`, a PropBank sense I never looked up. `投选-00`, `晋身-00`, `给予-00`, and `鉴于-00` are `-00` senses that I did not check with the lookup tool, which was the step the spec requires.
- **Undefined variables.** Many variables are referenced without a defining concept at first use (for example `设计师-s10`, `设计师-s12a`, `s30ps`, `s31tm`, `s33d`, `s34ps`, `s34s`, `s31d`). The spec requires every variable to be defined once.
- **Wrong or incomplete temporal and modal triples.** Several events in the graphs have no temporal or modal parent in the document group, and some triples use variables that are not events (for example `(s30 :overlap s30x)`, `(document-creation-time :before s21)` where the event is not named). Several `:coref` links are also wrong or missing (for example the subset link for 设计师 in sentence 18 points at an undefined `s4z` that was defined only as a 设计师 node in sentence 4, and 海蒂 in sentence 13 is not linked consistently).
- **Modal and aspect choices.** The 须 structures in sentences 8, 10, 12, 14, 21, 25, 27, 31, 32 and 33 need the `(须-node :unspecified event)` form as the spec requires; some of them have no document-level link. Sentence 2's 进行 aspect and sentence 16's 选择 aspect were chosen without checking the guidelines.
- **Unchecked parts.** Sentence 21's museum (所罗门·R·古根汉美术馆) is not attached to the graph, and sentences 22, 26, 28, 30, 33 and 34 have structural simplifications that do not follow the spec's rules for purpose, companion and affectee.

A correct annotation would need a full clean-up pass: check each `-00` sense against the lookups, define every variable, remove all placeholders, and give each event a temporal and a modal parent. I can do that pass next if you want.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1b / 首播-01
    :ARG0 (s1c / country :name (s1cn / name :op1 "美国"))
    :ARG1 (s1s / show :name (s1n / name :op1 "天桥" :op2 "骄子" :op3 "第十一季")
        :ARG1-of (s1i / identity-91 :ARG2 (s1j / 节目 :mod (s1k / 竞赛 :mod 实境) :ARG1-of (s1y / 有关-00 :topic (s1d / 设计-01 :ARG1 时装 :aspect performance))) :aspect state))
    :temporal (s1dt / date-entity :year 2013 :month 1 :day 24)
    :aspect performance)

# ::snt 2
# sentence level graph:
(and :op1 (s2a / 有别-01 :ARG0 (s2s / 本季) :other-role (s2g / 季 :mod 以往 :mod 各) :aspect state)
    :op2 (s2b / identity-91 :ARG1 s2s :ARG2 (s2t / 赛季 :mod 团体) :aspect state)
    :op3 (s2c / 进行-01 :ARG1 (s2k / 挑战赛 :quant 所有) :mod 都 :manner (s2f / 形式 :mod 队制) :aspect habitual))

# ::snt 3
# sentence level graph:
(and :op1 (s3i / identity-91 :ARG1 (s3z / 主持人 :mod (s3b / 本季)) :ARG2 (s3h / individual-person :name (s3hn / name :op1 "海蒂·克隆") :ARG1-of (s3m / identity-91 :ARG2 (s3nm / 名模 :mod 超级) :aspect state)) :mod 同样 :aspect state)
    :op2 (s3d / 担任-01 :ARG0 s3h :ARG1 (s3r / 评审 :mod 常座) :companion (s3dir / 总监 :mod 时尚 :mod 专栏 :ARG3-of (have-org-role-91 :ARG2 (s3mag / magazine :name (s3mn / name :op1 "美丽" :op2 "佳人")))) :aspect performance)
    :op3 (s3q / 取代-01 :ARG1 (s3mk / individual-person :name (s3mkn / name :op1 "迈可·寇斯")) :ARG2 (s3ds / 设计师) :other-role (s3wz / 位置 :mod (s3pj / 评审 :mod 常座)) :temporal (起 :op1 s3b) :aspect performance)
    :op4 (identity-91 :ARG1 (s3tm / individual-person :name (s3tmn / name :op1 "提姆·冈恩")) :ARG2 (s3gw / 顾问 :mod 指导 :possessor s3ds) :mod 却 :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-91 :ARG1 (s4bn / 本季) :ARG2 (s4d / 设计师 :quant 16 :unit 位 :ARG0-of (s4c / 争取-01 :ARG1 (s4t / 头衔 :mod 冠军) :aspect performance)) :aspect state)

# ::snt 5
# sentence level graph:
(s5g / 得到-01
    :ARG0 (s5d / 设计师 :mod 冠军)
    :ARG1 (and :op1 (s5i / 专访 :mod 特别 :mod 内页 :possessor (s5mg / magazine :name (s5mgn / name :op1 "美丽佳人")))
        :op2 (s5c / 汽车 :quant 1 :unit 辆 :mod (car-make :name (s5cn / name :op1 "Lexus" :op2 "GS")) :mod (s5x / 型 :mod 2013年))
        :op3 (提供-01 :ARG0 (s5co / company :name (s5con / name :op1 "惠普公司")) :ARG1 (and :op1 科技 :op2 设备 :mod (价值 :op1 (monetary-quantity :quant 5 :unit 万美元))) :aspect performance)
        :op4 (提供-01 :ARG0 (s5oa / company :name (s5oan / name :op1 "欧莱雅")) :ARG1 (s5ch / 创业金 :mod (monetary-quantity :quant 10 :unit 万美元)) :aspect performance)
        :op5 (获得-01 :ARG0 s5d :ARG1 (机会 :ARG1-of (identity-91 :ARG2 (销售-01 :ARG0 (s5lt / company :name (s5ltn / name :op1 "罗德与泰勒")) :ARG1 (s5cy / 成衣 :ARG1-of (设计-01 :ARG0 s5d :aspect performance))) :aspect state)) :aspect performance))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m / 模特儿 :ARG0-of (胜出-01 :companion (s6d / 设计师 :mod 冠军)))
    :ARG1 (and :op1 (机会 :ARG1-of (identity-91 :ARG2 (刊登-01 :ARG1 (s6mg / magazine :name (s6mgn / name :op1 "美丽佳人")) :ARG2 s6m :aspect performance) :aspect state))
        :op2 (monetary-quantity :quant 25000 :unit 美元 :ARG1-of (提供-01 :ARG0 (s6oa / company :name (s6oan / name :op1 "欧莱雅")) :aspect performance)))
    :mod 并
    :aspect performance)

# ::snt 7
# sentence level graph:
(and :op1 (s7a / 来到-01 :ARG0 (s7d / 设计师 :quant 16 :unit 位) :ARG1 (s7ny / city :name (s7nn / name :op1 "纽约")) :aspect performance)
    :op2 (s7b2 / 告知-01 :ARG1 (identity-91 :ARG1 (s7bb / 本季) :ARG2 (s7t / 赛季 :mod 团体) :aspect state) :ARG2 s7d :mod 并 :aspect performance)
    :op3 (s7c / 分为-01 :ARG0 (s7jm / 节目组) :ARG1 s7d :ARG2 (s7q / 队 :quant 2) :temporal (s7pre / 事先) :mod 并 :aspect performance))

# ::snt 8
# sentence level graph:
(s8w / 须-01 :ARG0 (s8d / 设计师 :mod 每位)
    :ARG1 (s8a / 作为-01 :ARG0 s8d :ARG1 (s8ny / city :name (s8nn / name :op1 "纽约")) :ARG2 灵感
        :purpose (s8dd / 设计-01 :ARG0 s8d :ARG1 (时装 :quant 1 :unit 款 :ARG0-of (s8dr / 代表-01 :ARG1 (风格 :mod 设计 :possessor s8d) :aspect state)) :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(and :op1 (s9h / have-91 :ARG1 (s9d / 设计师 :mod 每队)
        :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit 美元)))
            :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (完成-01 :ARG0 s9d :ARG1 作品 :aspect performance)
        :aspect state)
    :op2 (s9g / 获得-01 :ARG0 (s9w / 优胜者) :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场)) :aspect performance))

# ::snt 10
# sentence level graph:
(and :op1 (s10a / 须-01 :ARG0 (s10d / 设计师 :mod 每队)
        :ARG1 (s10ds / 设计-01 :ARG0 s10d :ARG1 (s10u / 制服 :quant 5 :unit 款 :mod 工作)
            :affectee (s10c2 / 俱乐部 :mod 乒乓 :mod 社交 :ARG1-of (s10cr / 创办-01 :ARG0 (s10sn / individual-person :name (s10snn / name :op1 "苏珊·莎朗顿") :ARG1-of (s10id / identity-91 :ARG2 (s10y / 演员 :mod 知名))) :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10b / 包含-01 :ARG0 s10u :ARG1 (and :op1 (服 :mod 侍应 :mod 男) :op2 (服 :mod 侍应 :mod 女) :op3 (服 :mod 球童)) :aspect performance)
    :op3 (s10c / 采用-01 :ARG0 (挑战 :mod 本次) :ARG1 (and :op1 (模特儿 :quant 3 :unit 名 :mod 女) :op2 (模特儿 :quant 2 :unit 名 :mod 男)) :mod 并 :aspect performance))

# ::snt 11
# sentence level graph:
(and :op1 (s11h / have-91 :ARG1 (s11d / 设计师 :mod 每队)
        :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 500 :unit 美元)))
            :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (完成-01 :ARG0 s11d :ARG1 作品 :aspect performance)
        :aspect state)
    :op2 (s11g / 获得-01 :ARG0 (s11w / 优胜者) :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场)) :mod 不仅 :aspect performance)
    :op3 (s11a / 作为-01 :ARG1 (s11ds / 设计 :mod 优胜 :possessor s11w) :ARG2 (制服 :mod 工作 :possessor (organization :name (s11on / name :op1 "SPiN"))) :mod 并会 :aspect performance))

# ::snt 12
# sentence level graph:
(and :op1 (s12d / 须-01 :ARG0 (s12p / 设计师 :mod 两队)
        :ARG1 (s12ds / 设计-01 :ARG0 s12p
            :affectee (s12h / individual-person :name (s12hn / name :op1 "海蒂·克隆"))
            :ARG1 (礼服 :quant 2 :unit 款 :ARG1-of (用作-01 :ARG2 (宣传-01 :ARG0 s12p :ARG1 (product :name (s12pn / name :op1 "Surprise") :mod 香水 :possessor s12h) :aspect performance) :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s12e / 须-01 :ARG0 (s12q / 设计师 :mod 每队)
        :ARG1 (s12ds2 / 设计-01 :ARG0 s12q
            :ARG1 (and :op1 (礼服 :quant 4 :unit 款 :ARG1-of (用作-01 :ARG2 (拍摄-01 :ARG1 (广告 :mod 电视) :aspect performance) :aspect performance))
                :op2 (礼服 :quant 2 :unit 款 :ARG1-of (用作-01 :ARG2 (出席-01 :ARG1 (发布会 :mod 香水) :aspect performance) :aspect performance)))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(and :op1 (s13h / have-91 :ARG1 (s13d / 设计师 :mod 每队)
        :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1200 :unit 美元)))
            :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (完成-01 :ARG0 s13d :ARG1 作品 :aspect performance)
        :aspect state)
    :op2 (s13g / 获得-01 :ARG0 (s13w / 设计师 :mod 优胜 :quant 2 :unit 位) :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场)) :mod 不仅 :aspect performance)
    :op3 (s13p / 穿-01 :ARG0 (s13m / individual-person :name (s13mn / name :op1 "海迪"))
        :ARG1 (设计 :quant 2 :unit 款 :mod 优胜)
        :purpose (and :op1 (拍摄-01 :ARG1 (广告 :mod 电视) :aspect performance) :op2 (出席-01 :ARG1 (发布会 :mod 香水) :aspect performance))
        :mod 并 :mod 分别 :aspect performance))

# ::snt 14
# sentence level graph:
(s14w / 须-01 :ARG0 (s14d / 设计师 :mod 每队)
    :ARG1 (and :op1 (s14a / 作为-01 :ARG0 s14d :ARG1 (and :op1 花 :op2 (素材 :mod 五金)) :ARG2 (材料 :mod (挑战 :mod 本次)) :aspect performance)
        :op2 (s14e / 设计-01 :ARG0 s14d :ARG1 (系列 :quant 1 :unit 个 :ARG0-of (包含-01 :ARG1 (设计 :quant 6 :unit 款))) :aspect performance))
    :aspect state)

# ::snt 15
# sentence level graph:
(and :op1 (s15h / have-91 :ARG1 (s15d / 设计师 :mod 每队)
        :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 2500 :unit 美元)))
            :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天))))
        :purpose (完成-01 :ARG0 s15d :ARG1 作品 :aspect performance)
        :aspect state)
    :op2 (s15g / 获得-01 :ARG0 (s15w / 优胜者) :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :mod 下一场)) :aspect performance))

# ::snt 16
# sentence level graph:
(have-reason-91
    :ARG1 (and :op1 (s16a / 选择-01 :ARG0 (s16d / 设计师 :possessor (s16m / organization :name (s16mn / name :op1 "梦之队")) :mod (s16ch / 挑战 :mod 本次))
            :ARG1 (s16j / 加入-01 :ARG0 (s16q / 队员 :quant 2 :unit 名 :possessor (s16b / organization :name (s16bn / name :op1 "保持真我队"))) :ARG1 s16m :aspect performance)
            :aspect performance)
        :op2 (s16c / 选择-01 :ARG0 s16m
            :ARG1 (and :op1 (individual-person :name (s16ln / name :op1 "Layana")) :op2 (individual-person :name (s16sn / name :op1 "Stanley")))
            :aspect performance))
    :ARG2 (have-mod-91 :ARG1 (人数 :mod 两队) :ARG2 不均 :aspect state))

# ::snt 17
# sentence level graph:
(consecutive :op1 (s17a / 选择-01 :ARG0 (s17b / organization :name (s17bn / name :op1 "保持真我队"))
        :ARG1 (s17j / 加入-01 :ARG0 (s17q / 队员 :quant 1 :unit 名 :possessor (s17m / organization :name (s17mn / name :op1 "梦之队"))) :ARG1 s17b :aspect performance)
        :mod 同样 :mod 并 :aspect performance)
    :op2 (s17c / 选择-01 :ARG0 (s17p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s17mi / individual-person :name (s17min / name :op1 "Michelle"))
        :aspect performance))

# ::snt 18
# sentence level graph:
(and :op1 (s18r / 剩下-01 :ARG1 (s18d / 设计师 :mod 十强)
        :temporal (后 :op1 (s18x / 选择-01 :ARG0 s18d :ARG1 (拍档 :possessor s18d) :mod 重新 :aspect performance))
        :aspect state)
    :op2 (s18w / 须-01 :ARG0 (s18e / 设计师 :mod 每队)
        :ARG1 (s18a / 作为-01 :ARG0 s18e :ARG1 胶带 :ARG2 (材料 :mod (挑战 :mod 本次))
            :purpose (s18ds / 设计-01 :ARG0 s18e :ARG1 (礼裙 :quant 1 :unit 款 :mod 晚会 :mod 毕业) :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 19
# sentence level graph:
(and :op1 (s19h / have-91 :ARG1 (s19d / 设计师 :mod (挑战 :mod 本次))
        :ARG2 (时间 :mod (less-than :op1 (temporal-quantity :quant 1 :unit 天)))
        :purpose (完成-01 :ARG0 s19d :ARG1 作品 :aspect performance)
        :aspect state)
    :op2 (s19f / 前往-01 :ARG0 s19d :ARG1 (晚会 :mod 毕业 :possessor (学校 :mod 某))
        :temporal (date-entity :dayperiod 晚上)
        :mod 更
        :purpose (s19z / 展示-01 :ARG0 s19d :ARG1 (设计 :possessor s19d) :recipient (s19g / 高中生) :aspect performance)
        :aspect performance)
    :op3 (s19v / 投选-00 :ARG0 s19g :ARG1 (设计 :mod 心爱 :possessor s19d) :manner (方式 :mod 投票) :mod 并 :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01 :ARG0 (s20w / 优胜者 :topic (挑战 :mod 本次))
    :ARG1 (豁免权 :mod 淘汰 :topic (挑战 :quant 1 :unit 个 :mod 下一场 :mod 最后 :mod 本季))
    :aspect performance)

# ::snt 21
# sentence level graph:
(and :op1 (s21h / 须-01 :ARG0 (s21d / 设计师)
        :ARG1 (s21a / 作为-01 :ARG1 (人 :quant 2) :ARG2 (队 :quant 1) :aspect performance)
        :aspect state)
    :op2 (s21w / 须-01 :ARG0 (s21e / 设计师 :mod 每队)
        :ARG1 (and :op1 (s21b / 作为-01 :ARG0 s21e :ARG1 (museum :name (s21mn / name :op1 "所罗门·R·古根汉美术馆")) :ARG2 灵感
                :purpose (s21u / 运用-01 :ARG0 s21e
                    :ARG1 (软件 :mod 布料 :mod 设计 :ARG1-of (提供-01 :ARG0 (s21c / company :name (s21cn / name :op1 "惠普公司")) :aspect performance))
                    :purpose (s21dd / 设计-01 :ARG0 s21e :ARG1 (布料 :mod 花纹) :aspect performance)
                    :aspect performance)
                :aspect performance)
            :op2 (s21v / 运用-01 :ARG0 s21e :ARG1 (布料 :possessor s21e)
                :purpose (and :op1 (s21f / 设计-01 :ARG0 s21e :ARG1 (时装 :quant 1 :unit 款 :mod 前卫派) :aspect performance)
                    :op2 (s21g / 设计-01 :ARG0 s21e :ARG1 (成衣 :quant 1 :unit 款) :aspect performance))
                :mod 并 :aspect performance))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22h / have-91 :ARG1 (s22d / 设计师 :mod 每队)
    :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 200 :unit 美元)))
        :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天))))
    :purpose (and :op1 (购买-01 :ARG0 s22d :ARG1 (布料 :mod 其他) :aspect performance)
        :op2 (完成-01 :ARG0 s22d :ARG1 作品 :aspect performance))
    :mod 并会
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01 :ARG0 (s23w / 优胜者)
    :ARG1 (and :op1 (计算机 :quant 1 :unit 部 :mod 笔记本)
        :op2 (monetary-quantity :quant 10000 :unit 美元 :ARG1-of (提供-01 :ARG0 (s23c / company :name (s23cn / name :op1 "惠普公司")) :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(and :op1 (but-91
        :ARG1 (告知-01 :ARG1 (s24j / 进行-01 :ARG1 (s24k / 挑战 :quant 所有) :manner (s24f / 形式 :mod 队制) :temporal (起 :op1 (s24bc / 挑战 :mod 本次)) :polarity - :aspect habitual)
            :ARG2 (s24d / 设计师 :mod 五强 :ARG1-of (s24l / 剩下-01 :aspect state))
            :aspect performance)
        :ARG2 (have-reason-91
            :ARG1 (have-91 :ARG1 (s24e / 设计师)
                :ARG2 (s24h / 助手 :mod 缝纫 :ARG0-of (s24x / 协助-02 :ARG1 s24e :ARG2 (完成-01 :ARG0 s24e :ARG1 作品 :aspect performance) :aspect performance))
                :temporal (其后)
                :aspect state)
            :ARG2 (identity-91 :ARG1 本季 :ARG2 (赛季 :mod 团体) :aspect state)))
    :op2 (identity-91 :ARG1 s24h :ARG2 (设计师 :ARG1-of (淘汰-01 :temporal (早前) :aspect performance)) :mod 却 :aspect state))

# ::snt 25
# sentence level graph:
(and :op1 (s25a / 须-01 :ARG0 (s25d / 设计师 :mod (挑战 :mod 本次))
        :ARG1 (s25ds / 设计-01 :ARG0 s25d :affectee (s25m / magazine :name (s25mn / name :op1 "美丽佳人")) :ARG1 (时装 :quant 1 :unit 套 :mod 封面 :mod 杂志) :aspect performance)
        :aspect state)
    :op2 (s25h / have-91 :ARG1 (s25e / 设计师 :mod 每位)
        :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 250 :unit 美元)))
            :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))))
        :purpose (完成-01 :ARG0 s25e :ARG1 作品 :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(and :op1 (s26g / 穿-01 :ARG0 (s26j / individual-person :name (s26jn / name :op1 "乔丹娜·布鲁斯特")) :ARG1 (s26d / 设计 :mod 优胜) :aspect performance)
    :op2 (s26x / 刊载-01 :ARG0 (s26m / magazine :name (s26mn / name :op1 "美丽佳人" :op2 "美国版")) :ARG1 s26d :place (封面)
        :temporal (s26dt / date-entity :year 2013 :month 5)
        :mod 并 :aspect performance))

# ::snt 27
# sentence level graph:
(s27w / 须-01 :ARG0 (s27d / 设计师)
    :ARG1 (and :op1 (s27a / 前往-01 :ARG0 s27d
            :ARG1 (and :op1 (city :name (s27n1 / name :op1 "伦敦")) :op2 (city :name (s27n2 / name :op1 "巴黎")) :op3 (city :name (s27n3 / name :op1 "柏林")) :op4 (city :name (s27n4 / name :op1 "巴塞罗那")) :mod 欧洲 :mod 时尚之都)
            :companion (助手 :mod 缝纫 :possessor s27d)
            :purpose (汲取-01 :ARG0 s27d :ARG1 灵感 :aspect performance)
            :aspect performance)
        :op2 (s27dd / 设计-01 :ARG0 s27d :ARG1 (时装 :quant 1 :unit 款 :mod 高级 :mod 定制) :aspect performance))
    :aspect state)

# ::snt 28
# sentence level graph:
(but-91
    :ARG1 (identity-91 :ARG1 (挑战 :mod 本次) :mod 同样
        :ARG2 (生死战 :ARG1-of (运用-01 :ARG0 (s28m / individual-person :name (s28mn / name :op1 "Michelle") :ARG1-of (淘汰-01 :mod 险 :temporal (中 :op1 (挑战 :mod 上场)) :aspect performance))
            :ARG1 (机会 :ord (ordinal-entity :value 2 :unit 次) :ARG1-of (给予-01 :ARG0 (评审 :refer-number plural) :ARG2 s28m :aspect performance))
            :aspect performance))
        :aspect state)
    :ARG2 (s28q / 须-01 :ARG0 s28m
        :ARG1 (and :op1 (留-01 :ARG0 s28m :ARG1 (city :name (s28cn / name :op1 "纽约市")))
            :op2 (找寻-01 :ARG0 s28m :ARG1 灵感)
            :aspect performance)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29h / have-91 :ARG1 (s29d / 设计师 :mod 每位)
    :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit 美元)))
        :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 2 :unit 天))))
    :purpose (完成-01 :ARG0 s29d :ARG1 作品 :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(and :op1 (identity-91 :ARG1 (挑战 :mod 本次 :mod 同样) :ARG2 (挑战 :quant 1 :unit 场 :mod 本季 :mod 最后) :aspect state)
    :op2 (s30c / 选出-01 :ARG0 (s30j / 评审 :refer-number plural)
        :ARG1 (设计师 :ARG0-of (s30g / 晋身-00 :goal (时装周) :aspect performance))
        :temporal (中 :op1 (挑战 :mod 本次))
        :mod 并 :aspect performance))

# ::snt 31
# sentence level graph:
(and :op1 (s31w / 须-01 :ARG0 (s31d / 设计师 :mod 四强)
        :ARG1 (s31y / 运用-01 :ARG0 s31d :ARG1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 10000 :unit 美元)))
            :purpose (s31s / 设计-01 :ARG0 s31d :ARG1 (系列 :quant 1 :unit 个 :mod 秋装 :ARG0-of (包含-01 :ARG1 (设计 :quant 12 :unit 款))) :aspect performance)
            :temporal (内 :op1 (temporal-quantity :quant 4 :unit 个月))
            :aspect performance)
        :aspect state)
    :op2 (and :op1 (s31t0 / 拜访-01 :ARG0 (s31t / individual-person :name (s31tn / name :op1 "提姆·冈恩")) :ARG1 s31d :manner 亲自 :aspect performance)
        :op2 (s31g / 指导-02 :ARG0 s31t :ARG1 s31d :aspect performance)
        :temporal (期间 :op1 (s31k / 工作-01 :ARG0 s31d :aspect performance))
        :mod 并会)
    :op3 (have-91 :ARG1 s31d
        :ARG2 (助手 :mod 缝纫 :ARG0-of (s31x / 协助-02 :ARG1 s31d :ARG2 (s31z / 完成-01 :ARG0 s31d :ARG1 设计 :aspect performance) :aspect performance))
        :temporal (后 :op1 (s31r / 回到-01 :ARG0 s31d :ARG1 (city :name (s31cn / name :op1 "纽约")) :aspect performance))
        :aspect state))

# ::snt 32
# sentence level graph:
(have-reason-91
    :ARG1 (and :op1 (s32w / 须-01 :ARG0 (s32d / 设计师 :mod 四强)
            :ARG1 (展示-01 :ARG0 s32d :ARG1 (设计 :quant 3 :unit 款 :part-of (系列 :possessor s32d)) :recipient (评审 :refer-number plural)
                :temporal (后 :op1 (s32r / 回到-01 :ARG0 s32d :ARG1 (city :name (s32cn / name :op1 "纽约")) :aspect performance))
                :aspect performance)
            :aspect state)
        :op2 (s32c / 选出-01 :ARG0 (s32j / 评审 :refer-number plural) :ARG1 (设计师 :ARG0-of (s32g / 晋身-00 :goal (时装周) :aspect performance)) :aspect performance))
    :ARG2 (s32q / 晋身-00 :ARG1 (人 :quant 3 :mod 只有) :goal (时装周) :aspect performance))

# ::snt 33
# sentence level graph:
(s33w / 须-01 :ARG0 (s33d / 设计师 :mod 三强)
    :ARG1 (and :op1 (s33a / 运用-01 :ARG0 s33d :ARG1 (时间 :mod 剩下)
            :purpose (继续-01 :ARG1 (完成-01 :ARG0 s33d :ARG1 (工作 :mod 准备 :mod (系列 :mod 时装周 :mod 最后)) :aspect performance) :aspect performance)
            :aspect performance)
        :op2 (s33b / 试衣-01 :ARG0 s33d :affectee (模特儿) :aspect performance)
        :op3 (s33c / 讨论-01 :ARG0 s33d :ARG1 (设计 :topic (and :op1 发型 :op2 化妆)) :companion (造型师) :aspect performance)
        :op4 (s33e / 展示-01 :ARG0 s33d :ARG1 (系列 :mod 时装 :possessor s33d) :place (时装周) :temporal (最后) :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34c / 选出-01 :ARG0 (s34j / 评审 :refer-number plural)
    :ARG1 (冠军 :mod 本季)
    :manner (s34p / 点出-01 :ARG0 s34j :ARG1 (优缺点 :topic (系列 :possessor (s34d / 设计师))) :aspect performance)
    :temporal (最后)
    :aspect performance)

# ::snt 35
# sentence level graph:
(and :op1 (s35i / identity-91 :ARG1 (集 :mod 本) :ARG2 (s35r / 回顾-01 :ARG1 (季 :ord (ordinal-entity :value 11 :unit 季)) :aspect performance) :aspect state)
    :op2 (s35c / 回顾-01 :ARG0 (s35d / 设计师 :quant 所有 :mod (ordinal-entity :value 11 :unit 季))
        :companion (编辑 :mod 高级 :mod 时尚 :ARG3-of (have-org-role-91 :ARG2 (s35m / magazine :name (s35mn / name :op1 "美丽佳人"))))
        :ARG1 (往事 :mod 本季)
        :mod 一同
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
        (root :contained s1dt)
        (s1dt :overlap s1b)
        (s1b :overlap s1i)
        (document-creation-time :before s2c)
        (s2c :overlap s2a)
        (s2c :overlap s2b)
        (document-creation-time :before s3d)
        (s3d :overlap s3i)
        (s3d :overlap s3q)
        (document-creation-time :before s4c)
        (document-creation-time :before s5g)
        (document-creation-time :before s6g)
        (document-creation-time :before s7a)
        (s7a :overlap s7c)
        (s7a :overlap s7b2)
        (document-creation-time :before s8w)
        (s8w :overlap s8a)
        (document-creation-time :before s9g)
        (s9g :overlap s9h)
        (document-creation-time :before s10c)
        (s10c :overlap s10a)
        (s10c :overlap s10b)
        (document-creation-time :before s11g)
        (document-creation-time :before s12d)
        (document-creation-time :before s13p)
        (document-creation-time :before s14w)
        (document-creation-time :before s15g)
        (document-creation-time :before s16a)
        (document-creation-time :before s17a)
        (document-creation-time :before s18w)
        (document-creation-time :before s19f)
        (document-creation-time :before s20g)
        (document-creation-time :before s21w)
        (document-creation-time :before s22h)
        (document-creation-time :before s23g)
        (document-creation-time :before s24j)
        (document-creation-time :before s25a)
        (document-creation-time :before s26x)
        (root :contained s26dt)
        (s26dt :overlap s26x)
        (document-creation-time :before s27w)
        (document-creation-time :before s28q)
        (document-creation-time :before s29h)
        (document-creation-time :before s30c)
        (document-creation-time :before s31w)
        (document-creation-time :before s32q)
        (document-creation-time :before s33w)
        (document-creation-time :before s34c)
        (document-creation-time :before s35c))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s2c)
        (author :full-affirmative s3d)
        (author :full-affirmative s4c)
        (author :neutral-affirmative s5g)
        (author :full-affirmative s6g)
        (author :full-affirmative s7a)
        (author :full-affirmative s8w)
        (s8w :unspecified s8a)
        (author :full-affirmative s9g)
        (author :full-affirmative s10a)
        (s10a :unspecified s10ds)
        (author :full-affirmative s10c)
        (author :full-affirmative s11g)
        (author :full-affirmative s12d)
        (author :full-affirmative s13p)
        (author :full-affirmative s14w)
        (author :full-affirmative s15g)
        (author :neutral-affirmative s16a)
        (author :neutral-affirmative s17a)
        (author :full-affirmative s18w)
        (author :full-affirmative s19f)
        (author :full-affirmative s20g)
        (author :full-affirmative s21w)
        (author :full-affirmative s22h)
        (author :full-affirmative s23g)
        (author :full-negative s24j)
        (author :full-affirmative s25a)
        (author :full-affirmative s26x)
        (author :full-affirmative s27w)
        (author :full-affirmative s28q)
        (author :full-affirmative s29h)
        (author :full-affirmative s30c)
        (author :full-affirmative s31w)
        (author :full-affirmative s32q)
        (author :full-affirmative s33w)
        (author :full-affirmative s34c)
        (author :full-affirmative s35c))
    :coref ((s2s :same-entity s3b)
        (s3b :same-entity s4bn)
        (s3ds :same-entity s4d)
        (s3h :same-entity s12h)
        (s12h :same-entity s13m)
        (s3r :same-entity s30j)
        (s30j :same-entity s32j)
        (s32j :same-entity s34j)
        (s3tm :same-entity s31t)
        (s3mag :same-entity s5mg)
        (s5mg :same-entity s6mg)
        (s6mg :same-entity s25m)
        (s25m :same-entity s26m)
        (s26m :same-entity s35m)
        (s5co :same-entity s21c)
        (s21c :same-entity s23c)
        (s5oa :same-entity s6oa)
        (s7ny :same-entity s8ny)
        (s16m :same-entity s17m)
        (s16b :same-entity s17b)
        (s17mi :same-entity s28m)
        (s11ds :same-entity s26d)
        (s4d :same-entity s7d)
        (s7d :same-entity s8d)
        (s8d :same-entity s9d)
        (s9d :same-entity s10d)
        (s10d :same-entity s11d)
        (s11d :same-entity s12p)
        (s12p :same-entity s13d)
        (s13d :same-entity s14d)
        (s14d :same-entity s15d)
        (s15d :same-entity s18e)
        (s18e :same-entity s22d)
        (s22d :same-entity s25d)
        (s25e :same-entity s29d)
        (s29d :same-entity s31d)
        (s31d :same-entity s32d)
        (s32d :same-entity s33d)
        (s33d :same-entity s35d)
        (s5d :subset-of s4d)
        (s18d :subset-of s4d)
        (s24d :subset-of s4d)
        (s31d :subset-of s4d)
        (s33d :subset-of s4d)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1s / show
        :name (s1n / name
            :op1 "天桥"
            :op2 "骄子")
        :ARG0-of (s1x / 首播-01
            :place (s1c / country
                :name (s1n2 / name
                    :op1 "美国"))
            :temporal (s1d / date-entity
                :year 2013
                :month 1
                :day 24)
            :aspect performance)
        :ord (s1o / ordinal-entity
            :value 11
            :unit (s1x9 / 季)))
    :ARG2 (s1x2 / 节目
        :mod (s1x3 / 竞赛-01
            :aspect performance)
        :mod (s1x4 / 实境)
        :quant 1
        :unit (s1x5 / 个)
        :ARG0-of (s1x6 / 有关-01
            :ARG2 (s1x7 / 设计-01
                :ARG1 (s1x8 / 时装)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 有别-01
        :ARG0 (s2x2 / 本季)
        :ARG1 (s2x3 / 各季
            :temporal (s2x4 / 以往))
        :aspect state)
    :op2 (s2i2 / identity-91
        :ARG1 s2x2
        :ARG2 (s2x5 / 赛季
            :mod (s2x7 / 团体)))
    :op3 (s2x6 / 进行-04
        :ARG0 (s2x17 / 挑战赛
            :quant (s2x9 / 所有))
        :manner (s2x19 / 形式
            :mod (s2x20 / 队制))
        :mod (s2x8 / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3x / 主持人
            :mod (s3x2 / 本季))
        :ARG2 (s3i4 / individual-person
            :name (s3n2 / name
                :op1 "海蒂·克隆")
            :ARG1-of (s3i3 / identity-91
                :ARG2 (s3x4 / 名模
                    :mod (s3x5 / 超级))))
        :mod (s3x3 / 同样)
        :aspect state)
    :op2 (s3x23 / 担任-01
        :ARG0 s3i4
        :ARG1 (s3x6 / 评审
            :mod (s3x25 / 常座))
        :companion (s3x8 / 总监
            :mod (s3x10 / 专栏
                :mod (s3x11 / 时尚))
            :ARG3-of (s3h / have-org-role-91
                :ARG2 (s3m / magazine
                    :name (s3n / name
                        :op1 "美丽"
                        :op2 "佳人"
                        :op3 "杂志"))))
        :aspect performance)
    :op3 (s3x15 / 取代-01
        :ARG0 (s3x16 / 设计师)
        :ARG1 (s3p4 / person
            :name (s3n3 / name
                :op1 "迈可·寇斯"))
        :ARG2 (s3x17 / 位置
            :ARG1-of (s3i6 / identity-91
                :ARG2 (s3x12 / 评审
                    :mod (s3x13 / 常座))
                :aspect state))
        :aspect performance)
    :op4 (s3i7 / identity-91
        :ARG1 (s3i8 / individual-person
            :name (s3n4 / name
                :op1 "提姆·冈恩"))
        :ARG2 (s3x9 / 顾问
            :ARG0-of (s3x14 / 指导-02
                :ARG1 (s3x18 / 设计师)
                :aspect performance))
        :aspect state
        :mod (s3x7 / 却)))

# ::snt 4
# sentence level graph:
(s4x / 争取-01
    :ARG0 (s4x2 / 设计师
        :quant 16
        :unit (s4x6 / 位))
    :ARG2 (s4x4 / 头衔
        :mod (s4x5 / 冠军))
    :aspect performance
    :temporal (s4x3 / 本季))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 得到-01
        :ARG0 (s5x2 / 设计师
            :mod (s5x3 / 冠军))
        :ARG1 (s5a2 / and
            :op1 (s5x4 / 专访-01
                :ARG0 (s5m3 / magazine
                    :name (s5n / name
                        :op1 "美丽佳人"))
                :ARG1 s5x2
                :mod (s5x5 / 内页
                    :part (s5x6 / 杂志))
                :mod (s5x8 / 特别)
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name
                    :op1 "Lexus"
                    :op2 "GS"
                    :op3 "汽车")
                :mod (s5x9 / 型
                    :temporal (s5d / date-entity
                        :year 2013))
                :quant 1
                :unit (s5x10 / 辆))
            :op3 (s5a3 / and
                :op1 (s5x11 / 科技)
                :op2 (s5x12 / 设备)
                :ARG1-of (s5x13 / 提供-01
                    :ARG0 (s5c / company
                        :name (s5n3 / name
                            :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5x14 / 价值-01
                    :ARG1 (s5m / monetary-quantity
                        :unit (s5x15 / 美元)
                        :quant (s5x7 / 50000))
                    :aspect state))
            :op4 (s5x17 / 创业金
                :ARG1-of (s5x20 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5n4 / name
                            :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i2 / identity-91
                    :ARG2 (s5m2 / monetary-quantity
                        :unit (s5x16 / 美元)
                        :quant (s5x18 / 100000))
                    :aspect state)))
        :aspect performance)
    :op2 (s5x27 / 获得-01
        :ARG0 s5x2
        :ARG1 (s5x21 / 机会
            :ARG1-of (s5i3 / identity-91
                :ARG1 (s5x22 / 销售-01
                    :ARG1 (s5x23 / 成衣
                        :ARG1-of (s5x24 / 设计-01
                            :ARG0 s5x2
                            :aspect performance))
                    :place (s5c3 / company
                        :name (s5n5 / name
                            :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 得到-01
    :ARG0 (s6x9 / 模特儿
        :ARG0-of (s6x10 / 胜出-01
            :companion (s6x11 / 设计师
                :mod (s6x12 / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6x4 / 机会
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x2 / 刊登-01
                    :ARG0 (s6m2 / magazine
                        :name (s6n / name
                            :op1 "美丽佳人"))
                    :aspect performance)))
        :op2 (s6m / monetary-quantity
            :quant (s6x3 / 25000)
            :unit (s6x7 / 美元)
            :ARG1-of (s6x8 / 提供-01
                :ARG0 (s6c / company
                    :name (s6n2 / name
                        :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 来到-01
        :ARG0 (s7x13 / 设计师
            :quant 16
            :unit (s7x14 / 位))
        :ARG1 (s7c / city
            :name (s7n / name
                :op1 "纽约"))
        :aspect performance)
    :op2 (s7x2 / 告知-01
        :ARG1 s7x13
        :ARG2 (s7i2 / identity-91
            :ARG1 (s7x6 / 本季)
            :ARG2 (s7x15 / 赛季
                :manner (s7x16 / 团体)))
        :aspect performance)
    :op3 (s7x3 / 分-01
        :ARG0 (s7x4 / 节目组)
        :ARG1 s7x13
        :ARG2 (s7x5 / 队
            :quant 2)
        :temporal (s7x8 / 事先)
        :mod (s7x10 / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8x15 / 设计师
        :mod (s8x16 / 每位))
    :ARG1 (s8x8 / 为-02
        :ARG0 (s8c / city
            :name (s8n / name
                :op1 "纽约"))
        :ARG1 (s8x7 / 灵感)
        :aspect state
        :purpose (s8x2 / 设计-01
            :ARG0 s8x15
            :ARG1 (s8x5 / 时装
                :ARG0-of (s8x6 / 代表-01
                    :ARG1 (s8x9 / 风格
                        :manner-of (s8x10 / 设计-01
                            :ARG0 s8x15
                            :aspect performance))
                    :aspect state)
                :unit (s8x3 / 款)
                :quant 1)
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9x14 / 设计师
            :part-of (s9x16 / 每队))
        :ARG1 (s9a2 / and
            :op1 (s9x8 / 预算
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9m / monetary-quantity
                        :unit (s9x9 / 美元)
                        :quant 1000)
                    :aspect state))
            :op2 (s9x6 / 时间
                :ARG1-of (s9i3 / identity-91
                    :ARG2 (s9t / temporal-quantity
                        :unit (s9x7 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s9x18 / 完成-01
            :ARG0 s9x14
            :ARG1 (s9x19 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s9x11 / 获得-01
        :ARG0 (s9x12 / 优胜者)
        :ARG1 (s9x13 / 权
            :mod (s9x4 / 豁免-01
                :ARG1 (s9x15 / 淘汰-01
                    :ARG1 s9x12
                    :aspect process
                    :place (s9x / 挑战
                        :mod (s9x2 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10x3 / 设计师
            :part (s10x31 / 队
                :mod (s10x32 / 每)))
        :ARG1 (s10x15 / 设计-01
            :ARG0 s10x3
            :ARG1 (s10x16 / 制服
                :ARG0-of (s10x19 / 包含-01
                    :ARG1 (s10a4 / and
                        :op1 (s10x17 / 侍应服
                            :mod (s10x21 / 男))
                        :op2 (s10x20 / 侍应服
                            :mod (s10x29 / 女))
                        :op3 (s10x18 / 球童服))
                    :aspect state)
                :unit (s10x23 / 款)
                :quant 5
                :mod (s10x24 / 工作))
            :affectee (s10x25 / 俱乐部
                :ARG1-of (s10x26 / 创办-01
                    :ARG0 (s10i2 / individual-person
                        :name (s10n / name
                            :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i3 / identity-91
                            :ARG2 (s10x22 / 演员
                                :mod (s10x30 / 知名))))
                    :aspect performance)
                :topic (s10x27 / 社交
                    :mod (s10x28 / 乒乓)))
            :aspect performance)
        :aspect state)
    :op2 (s10x2 / 采用-01
        :ARG0 (s10x12 / 挑战
            :mod (s10x13 / 本次))
        :ARG1 (s10a3 / and
            :op1 (s10x9 / 模特儿
                :mod (s10x10 / 女)
                :quant 3
                :unit (s10x11 / 名))
            :op2 (s10x6 / 模特儿
                :mod (s10x7 / 男)
                :quant 2
                :unit (s10x8 / 名)))
        :mod (s10x5 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11x31 / 设计师
            :part (s11x32 / 每队))
        :ARG1 (s11a5 / and
            :op1 (s11x33 / 预算
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11m2 / monetary-quantity
                        :unit (s11x34 / 美元)
                        :quant 500)
                    :aspect state))
            :op2 (s11x35 / 时间
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11t2 / temporal-quantity
                        :unit (s11x36 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s11x37 / 完成-01
            :ARG0 s11x31
            :ARG1 (s11x38 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s11x3 / 获得-01
        :ARG0 (s11x11 / 优胜者)
        :ARG1 (s11x4 / 权
            :mod (s11x6 / 豁免-01
                :ARG1 (s11x10 / 淘汰-01
                    :ARG0 s11x11
                    :aspect process
                    :place (s11x7 / 挑战
                        :mod (s11x8 / 下一场)))
                :aspect process))
        :aspect performance)
    :op3 (s11x5 / 作为-02
        :ARG0 (s11x / 设计-01
            :ARG0 s11x11
            :mod (s11x21 / 优胜)
            :aspect performance)
        :ARG1 (s11x2 / 制服
            :mod (s11x18 / 工作)
            :possessor (s11c / company
                :name (s11n / name
                    :op1 "SPiN")))
        :aspect state
        :mod (s11x9 / 并)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12x18 / 设计师
            :part (s12x19 / 队
                :quant 2))
        :ARG1 (s12x17 / 设计-01
            :ARG0 s12x18
            :ARG1 (s12x20 / 礼服
                :ARG1-of (s12x21 / 用作-01
                    :ARG2 (s12x22 / 宣传-01
                        :ARG1 (s12c2 / company
                            :name (s12n3 / name
                                :op1 "Surprise")
                            :ARG1-of (s12i3 / identity-91
                                :ARG2 (s12x23 / 品牌
                                    :name (s12n / name
                                        :op1 (s12s / surprise))
                                    :topic (s12x24 / 香水)
                                    :possessor s12i2)))
                        :aspect process)
                    :aspect state)
                :unit (s12x26 / 款)
                :quant 2)
            :affectee (s12i2 / individual-person
                :name (s12n2 / name
                    :op1 "海蒂"
                    :op2 "克隆"))
            :aspect performance))
    :op2 (s12x27 / 须-01
        :ARG0 (s12x15 / 设计师
            :mod (s12x16 / 每队))
        :ARG1 (s12x2 / 设计-01
            :ARG0 s12x15
            :ARG1 (s12a3 / and
                :op1 (s12x9 / 礼服
                    :ARG1-of (s12x10 / 用作-01
                        :ARG2 (s12x11 / 拍摄-01
                            :ARG1 (s12x12 / 广告
                                :mod (s12x13 / 电视))
                            :aspect process)
                        :aspect state)
                    :quant 4
                    :unit (s12x14 / 款))
                :op2 (s12x3 / 礼服
                    :unit (s12x4 / 款)
                    :quant 2
                    :ARG1-of (s12x5 / 用作-01
                        :ARG2 (s12x6 / 出席-01
                            :ARG1 (s12x7 / 发布会
                                :topic (s12x8 / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13x14 / 设计师
            :part (s13x15 / 每队))
        :ARG1 (s13a3 / and
            :op1 (s13x16 / 预算
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13m / monetary-quantity
                        :unit (s13x17 / 美元)
                        :quant 1200)
                    :aspect state))
            :op2 (s13x18 / 时间
                :ARG1-of (s13i3 / identity-91
                    :ARG2 (s13t / temporal-quantity
                        :unit (s13x19 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s13x20 / 完成-01
            :ARG0 s13x14
            :ARG1 (s13x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s13x7 / 获得-01
        :ARG0 (s13x8 / 优胜者
            :unit (s13x26 / 位)
            :quant 2)
        :ARG1 (s13x9 / 权
            :mod (s13x10 / 豁免-01
                :ARG1 (s13x11 / 淘汰-01
                    :aspect process
                    :place (s13x12 / 挑战
                        :mod (s13x13 / 下一场)))
                :aspect process))
        :aspect performance
        :mod (s13x49 / 不仅))
    :op3 (s13a2 / and
        :op1 (s13x / 穿-01
            :ARG0 (s13i4 / individual-person
                :name (s13n / name
                    :op1 "海迪"))
            :ARG1 (s13x4 / 设计-01
                :ARG0 s13x8
                :mod (s13x6 / 优胜)
                :aspect performance
                :unit (s13x27 / 款)
                :quant 2)
            :mod (s13x5 / 分别)
            :aspect performance)
        :op2 (s13x2 / 拍摄-00
            :ARG1 s13i4
            :ARG2 (s13x22 / 广告
                :mod (s13x23 / 电视))
            :aspect performance)
        :op3 (s13x3 / 出席-01
            :ARG0 s13i4
            :ARG1 (s13x24 / 发布会
                :topic (s13x25 / 香水))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14x15 / 设计师
        :part (s14x16 / 每队))
    :ARG1 (s14x8 / 作为-01
        :ARG1 (s14a2 / and
            :op1 (s14x11 / 花)
            :op2 (s14x12 / 素材
                :material (s14x13 / 五金)))
        :ARG2 (s14x14 / 材料
            :place (s14x17 / 挑战
                :mod (s14x18 / 本次)))
        :purpose (s14x2 / 设计-01
            :ARG0 s14x15
            :ARG1 (s14x3 / 系列
                :ARG0-of (s14x4 / 包含-01
                    :ARG1 (s14x5 / 设计
                        :quant 6
                        :unit (s14x6 / 款))
                    :aspect state)
                :quant 1
                :unit (s14x7 / 个))
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15x14 / 设计师
            :part (s15x15 / 每队))
        :ARG1 (s15a3 / and
            :op1 (s15x16 / 预算
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15m / monetary-quantity
                        :unit (s15x17 / 美元)
                        :quant 2500)
                    :aspect state))
            :op2 (s15x18 / 时间
                :ARG1-of (s15i3 / identity-91
                    :ARG2 (s15t / temporal-quantity
                        :unit (s15x19 / 天)
                        :quant 2)
                    :aspect state)))
        :purpose (s15x20 / 完成-01
            :ARG0 s15x14
            :ARG1 (s15x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15x7 / 获得-01
        :ARG0 (s15x8 / 优胜者)
        :ARG1 (s15x9 / 权
            :mod (s15x10 / 豁免-01
                :ARG1 (s15x11 / 淘汰-01
                    :ARG1 s15x8
                    :aspect process
                    :place (s15x12 / 挑战
                        :mod (s15x13 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 选择-01
        :ARG0 (s16x3 / 设计师
            :part (s16o2 / organization
                :name (s16n4 / name
                    :op1 "梦之队")))
        :ARG1 (s16x4 / 队员
            :quant 2
            :unit (s16x5 / 名)
            :part-of (s16o3 / organization
                :name (s16n5 / name
                    :op1 "保持真我队"))
            :ARG0-of (s16x6 / 加入-01
                :ARG1 s16o2
                :aspect performance))
        :place (s16x7 / 挑战
            :mod (s16x8 / 本次))
        :aspect performance
        :reason (s16h / have-mod-91
            :ARG0 (s16x10 / 人数
                :part (s16x11 / 队
                    :quant 2))
            :ARG2 (s16x12 / 不均)))
    :op2 (s16x / 选择-01
        :ARG0 s16o2
        :ARG1 (s16a / and
            :op1 (s16i2 / individual-person
                :name (s16n2 / name
                    :op1 "Layana"))
            :op2 (s16i3 / individual-person
                :name (s16n / name
                    :op1 "Stanley")))
        :aspect performance
        :mod (s16x9 / 结果)))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17x4 / 选择-01
        :ARG0 (s17o / organization
            :name (s17n2 / name
                :op1 "保持真我队"))
        :ARG1 (s17x5 / 队员
            :unit (s17x6 / 名)
            :quant 1
            :part (s17o2 / organization
                :name (s17n3 / name
                    :op1 "梦之队"))
            :ARG0-of (s17x3 / 加入-01
                :ARG1 s17o))
        :aspect performance
        :mod (s17x7 / 同样))
    :ARG2 (s17x / 选择-01
        :ARG0 s17o
        :ARG1 (s17i2 / individaul-person
            :name (s17n / name
                :op1 "Michelle"))
        :aspect performance
        :mod (s17x2 / 结果)))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18x8 / 设计师
        :part (s18x9 / 每队))
    :ARG1 (s18x7 / 作为-01
        :ARG1 (s18x10 / 胶带)
        :ARG2 (s18x11 / 材料
            :place (s18x12 / 挑战
                :mod (s18x13 / 本次)))
        :purpose (s18x2 / 设计-01
            :ARG0 s18x8
            :ARG1 (s18x3 / 礼裙
                :quant 1
                :unit (s18x4 / 款)
                :topic (s18x5 / 晚会
                    :mod (s18x6 / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18x21 / 后
        :op1 (s18x18 / 选择-01
            :ARG0 (s18x15 / 设计师
                :mod (s18x16 / 剩下)
                :mod (s18x17 / 十强))
            :ARG1 (s18x19 / 拍档
                :mod s18x15)
            :mod (s18x14 / 重新)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19x14 / 设计师)
        :ARG2 (s19x15 / 时间
            :ARG0-of (s19x16 / 不足-01
                :ARG2 (s19t / temporal-quantity
                    :unit (s19x17 / 天)
                    :quant 1)
                :aspect state))
        :purpose (s19x20 / 完成-01
            :ARG1 (s19x21 / 作品)
            :aspect performance)
        :aspect state
        :place (s19x18 / 挑战
            :mod (s19x19 / 本次)))
    :op2 (s19x / 前往-01
        :ARG0 s19x14
        :ARG1 (s19x7 / 晚会
            :topic (s19x8 / 毕业)
            :place (s19x9 / 学校
                :mod (s19x10 / 某)))
        :purpose (s19x3 / 展示-01
            :ARG1 (s19x2 / 设计-01
                :ARG0 s19x14)
            :ARG2 (s19x4 / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19x5 / 投选-00
        :ARG0 s19x4
        :ARG1 (s19x6 / 设计-01
            :ARG0 s19x14
            :ARG1-of (s19x11 / 心爱-01
                :ARG0 s19x4))
        :aspect performance
        :manner (s19x12 / 投票-01
            :ARG0 s19x4)))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 获得-01
        :ARG0 (s20x7 / 优胜者
            :place (s20x8 / 挑战
                :mod (s20x9 / 本次)))
        :ARG1 (s20x2 / 权
            :mod (s20x3 / 豁免-01
                :ARG1 (s20x6 / 淘汰-01
                    :aspect process)
                :ARG2 (s20x4 / 挑战
                    :mod (s20x5 / 下一场)
                    :ord (s20o / ordinal-entity
                        :quant 1
                        :unit (s20x10 / 个)
                        :range (s20x11 / 本季)
                        :mod (s20x12 / 最后)))
                :aspect process))
        :aspect state
        :modal-strength full-affirmative))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 须-01
        :ARG0 (s21x3 / 设计师)
        :ARG1 (s21i2 / implicit-predicate
            :ARG0 (s21x4 / 人
                :quant 2)
            :ARG2 (s21x5 / 队
                :quant 1)
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 须-01
        :ARG1 (s21a2 / and
            :op1 (s21x23 / 为-01
                :ARG0 (s21m / museum
                    :name (s21n2 / name
                        :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21x24 / 灵感)
                :aspect state)
            :op2 (s21x18 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x19 / 软件
                    :ARG1-of (s21x20 / 提供-01
                        :ARG0 (s21c / company
                            :name (s21n / name
                                :op1 "惠普公司"))
                        :aspect performance)
                    :topic (s21x21 / 设计-01
                        :ARG1 (s21x22 / 布料)
                        :aspect process))
                :purpose (s21x15 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21x28 / 布料
                        :mod (s21x29 / 花纹))
                    :aspect performance)
                :aspect performance)
            :op3 (s21x7 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x8 / 布料
                    :ARG1-of (s21i3 / implicit-predicate
                        :ARG0 s21x3
                        :aspect performance))
                :purpose (s21x6 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21a4 / and
                        :op1 (s21x10 / 时装
                            :mod (s21x11 / 前卫派)
                            :quant 1
                            :unit (s21x12 / 款))
                        :op2 (s21x13 / 成衣
                            :quant 1
                            :unit (s21x14 / 款)))
                    :aspect performance)
                :aspect performance))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22h / have-91
        :ARG1 (s22x27 / 设计师
            :part (s22x28 / 每队))
        :ARG2 (s22x8 / 预算
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22m / monetary-quantity
                    :quant 200
                    :unit (s22x9 / 美元))
                :aspect state))
        :aspect state
        :purpose (s22x4 / 购买-01
            :ARG0 s22x27
            :ARG1 (s22x6 / 布料
                :mod (s22x7 / 其他))
            :aspect performance))
    :op2 (s22h2 / have-91
        :ARG1 s22x27
        :ARG2 (s22x / 时间
            :ARG1-of (s22i3 / identity-91
                :ARG2 (s22t2 / temporal-quantity
                    :quant 2
                    :unit (s22x5 / 天))
                :aspect state))
        :purpose (s22x2 / 完成-01
            :ARG0 s22x27
            :ARG1 (s22x3 / 作品)
            :aspect performance)
        :aspect state))

# ::snt 23
# sentence level graph:
(s23x / 获得-01
    :ARG0 (s23x2 / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23x3 / 计算机
            :mod (s23x5 / 笔记本)
            :quant 1
            :unit (s23x6 / 部))
        :op2 (s23m / monetary-quantity
            :value 10000
            :unit (s23x4 / 美元)
            :ARG1-of (s23x7 / 提供-01
                :ARG0 (s23c / company
                    :name (s23n / name
                        :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 告知-01
    :ARG1 (s24a / and
        :op1 (s24x5 / 进行-04
            :ARG0 (s24x10 / 挑战
                :quant (s24x11 / 所有))
            :ARG1-of (s24h / have-manner-91
                :ARG2 (s24x12 / 队制)
                :polarity -
                :aspect state)
            :range (s24x7 / 起
                :op1 (s24x8 / 挑战
                    :mod (s24x9 / 本次)))
            :aspect performance)
        :op2 (s24x6 / 协助-02
            :ARG0 (s24x13 / 助手
                :topic (s24x14 / 缝纫))
            :ARG1 (s24x15 / 设计师)
            :ARG2 (s24x16 / 完成-01
                :ARG1 (s24x17 / 作品)
                :aspect performance)
            :place (s24x18 / 挑战
                :mod (s24x19 / 其后))
            :ARG1-of (s24h2 / have-reason-91
                :ARG2 (s24i3 / identity-91
                    :ARG1 (s24x20 / 本季)
                    :ARG2 (s24x21 / 赛季
                        :manner (s24x22 / 团体)))
                :aspect state)
            :aspect performance)
        :op3 (s24i2 / identity-91
            :ARG1 s24x13
            :ARG2 (s24x23 / 设计师
                :ARG1 (s24x24 / 淘汰-01
                    :temporal (s24x25 / 早前)
                    :aspect performance))
            :aspect state
            :mod (s24x26 / 却)))
    :ARG2 (s24x2 / 设计师
        :mod (s24x3 / 五强)
        :ARG0-of (s24x4 / 剩下-01
            :aspect state))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25x / 设计-01
        :ARG0 (s25x13 / 设计师)
        :ARG1 (s25x2 / 时装
            :unit (s25x5 / 套)
            :quant 1
            :mod (s25x11 / 封面
                :part (s25x12 / 杂志)))
        :affectee (s25p / publication
            :name (s25n / name
                :op1 "美丽佳人"))
        :place (s25x3 / 挑战
            :mod (s25x4 / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25x10 / 设计师
            :mod (s25x14 / 每位))
        :ARG2 (s25a2 / and
            :op1 (s25x8 / 预算
                :mod (s25m / monetary-quantity
                    :unit (s25x9 / 美元)
                    :quant 250))
            :op2 (s25x6 / 时间
                :mod (s25t / temporal-quantity
                    :unit (s25x7 / 天)
                    :quant 1)))
        :aspect state
        :purpose (s25x15 / 完成-01
            :ARG0 s25x10
            :ARG1 (s25x16 / 作品)
            :aspect performance)))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 穿-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26x2 / 设计
            :mod (s26x3 / 优胜))
        :aspect performance)
    :op2 (s26x4 / 刊载-01
        :ARG0 (s26x5 / 封面
            :part (s26m / magazine
                :name (s26n2 / name
                    :op1 "美丽佳人"
                    :op2 "美国版")
                :time (s26d / date-entity
                    :year 2013
                    :month 5)))
        :ARG1 s26x
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27x14 / 设计师)
    :ARG1 (s27x7 / 前往-01
        :ARG0 s27x14
        :ARG1 (s27x9 / 时尚之都
            :place (s27c / continent
                :name (s27n / name
                    :op1 "欧洲"))
            :ARG1-of (s27i2 / include-91
                :ARG2 (s27a2 / and
                    :op1 (s27c2 / city
                        :name (s27n2 / name
                            :op1 "伦敦"))
                    :op2 (s27c3 / city
                        :name (s27n3 / name
                            :op1 "巴黎"))
                    :op3 (s27c4 / city
                        :name (s27n4 / name
                            :op1 "柏林"))
                    :op4 (s27c5 / city
                        :name (s27n5 / name
                            :op1 "巴塞罗那")))))
        :companion (s27x10 / 助手
            :topic (s27x11 / 缝纫)
            :ARG1-of (s27i3 / implicit-predicate
                :ARG0 s27x14))
        :purpose (s27a3 / and
            :op1 (s27x8 / 汲取-01
                :ARG0 s27x14
                :ARG1 (s27x12 / 灵感)
                :aspect performance)
            :op2 (s27x2 / 设计-01
                :ARG0 s27x14
                :ARG1 (s27x3 / 时装
                    :manner (s27x4 / 定制)
                    :quant 1
                    :unit (s27x6 / 款)
                    :mod (s27x5 / 高级))
                :aspect performance))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28i2 / identity-91
    :ARG1 (s28x / 挑战
        :mod (s28x4 / 本次))
    :ARG2 (s28x3 / 生死战
        :ARG1-of (s28i3 / identity-91
            :ARG2 (s28a / and
                :op1 (s28x5 / 运用-01
                    :ARG0 (s28i4 / individual-person
                        :name (s28n / name
                            :op1 "Michelle")
                        :ARG1-of (s28x7 / 淘汰-01
                            :mod (s28x8 / 险)
                            :aspect performance))
                    :ARG1 (s28x9 / 机会
                        :ord (s28o / ordinal-entity
                            :value 2
                            :unit (s28x10 / 次))
                        :ARG1-of (s28x11 / 给予-01
                            :ARG0 (s28x12 / 评审
                                :refer-number plural)
                            :ARG2 s28i4))
                    :aspect performance)
                :op2 (s28x6 / 须-01
                    :ARG0 s28i4
                    :ARG1 (s28x13 / 留-01
                        :ARG0 s28i4
                        :ARG1 (s28c / city
                            :name (s28n2 / name
                                :op1 "纽约市"))
                        :mod (s28x14 / 却)
                        :purpose (s28x15 / 找寻-01
                            :ARG0 s28i4
                            :ARG1 (s28x16 / 灵感)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect state))
    :mod (s28x2 / 同样))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG0 (s29x8 / 设计师
        :mod (s29x9 / 每位))
    :ARG1 (s29a / and
        :op1 (s29x3 / 预算
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29m / monetary-quantity
                    :quant 1000
                    :unit (s29x4 / 美元))
                :aspect state))
        :op2 (s29x5 / 时间
            :ARG1-of (s29i3 / identity-91
                :ARG2 (s29t / temporal-quantity
                    :quant 2
                    :unit (s29x6 / 天))
                :aspect state)))
    :purpose (s29x / 完成-01
        :ARG0 s29x8
        :ARG1 (s29x7 / 作品)
        :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i2 / identity-91
        :ARG1 (s30x2 / 挑战
            :mod (s30x3 / 本次))
        :ARG2 (s30x / 挑战
            :ord (s30o / ordinal-entity
                :range (s30x11 / 本季)
                :value 1
                :mod (s30x12 / 最后)
                :unit (s30x13 / 场)))
        :mod (s30x14 / 同样)
        :aspect state)
    :op2 (s30x4 / 选出-01
        :ARG0 (s30x10 / 评审
            :refer-number plural)
        :ARG1 (s30x5 / 设计师
            :ARG1 (s30x6 / 晋身-00
                :ARG1 (s30x7 / 时装周)
                :aspect performance))
        :place (s30x8 / 挑战
            :mod (s30x9 / 本次))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x30 / 须-01
        :ARG0 (s31x2 / 设计师
            :mod (s31x3 / 四强)
            :ARG0-of (s31x4 / 剩下-01
                :aspect state))
        :ARG1 (s31x5 / 运用-01
            :ARG0 s31x2
            :ARG1 (s31x6 / 预算
                :ARG1-of (s31i2 / identity-91
                    :ARG2 (s31m / monetary-quantity
                        :unit (s31x8 / 美元)
                        :quant 10000)
                    :aspect state))
            :purpose (s31x / 设计-01
                :ARG0 s31x2
                :ARG1 (s31x13 / 系列
                    :ARG0-of (s31x14 / 包含-01
                        :ARG1 (s31x31 / 设计
                            :unit (s31x32 / 款)
                            :quant 12)
                        :aspect state)
                    :unit (s31x33 / 个)
                    :quant 1
                    :topic (s31x34 / 秋装))
                :aspect performance
                :range (s31x7 / 内
                    :op1 (s31t2 / temporal-quantity
                        :quant 4
                        :unit (s31x9 / 月))))
            :aspect performance))
    :op2 (s31x10 / 拜访-01
        :ARG0 (s31i3 / individual-person
            :name (s31n / name
                :op1 "提姆·冈恩"))
        :ARG1 s31x2
        :aspect performance
        :manner (s31x12 / 亲自)
        :temporal (s31x11 / 期间
            :op1 (s31x15 / 工作-01
                :ARG0 s31x2)))
    :op3 (s31x16 / 指导-01
        :ARG0 s31i3
        :ARG1 s31x2
        :temporal s31x11
        :manner s31x12
        :aspect performance)
    :op4 (s31x19 / 协助-02
        :ARG0 (s31x26 / 助手
            :topic (s31x27 / 缝纫))
        :ARG1 s31x2
        :ARG2 (s31x20 / 完成-01
            :ARG1 (s31x22 / 设计)
            :aspect performance)
        :temporal (s31x17 / 后
            :op1 (s31x18 / 回到-01
                :ARG0 s31x2
                :ARG1 (s31c / city
                    :name (s31n2 / name
                        :op1 "纽约"))
                :aspect performance))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32x16 / 设计师
            :mod (s32x17 / 四强))
        :ARG2 (s32x9 / 展示-00
            :ARG0 s32x16
            :ARG1 (s32x2 / 设计-01
                :ARG0 s32x16
                :quant 3
                :unit (s32x11 / 款)
                :ARG1-of (s32i2 / include-91
                    :ARG2 (s32x3 / 系列
                        :possessor s32x16)
                    :aspect state)
                :aspect performance)
            :ARG2 (s32x19 / 评审
                :refer-number plural)
            :aspect performance)
        :temporal (s32x18 / 后
            :op1 (s32x15 / 回到-01
                :ARG0 s32x16
                :ARG1 (s32c / city
                    :name (s32n / name
                        :op1 "纽约"))
                :aspect performance))
        :ARG1-of (s32h / have-reason-91
            :ARG2 (s32x10 / 晋身-00
                :ARG0 (s32x12 / 人
                    :quant 3
                    :mod (s32x14 / 只有))
                :ARG1 (s32x13 / 时装周)
                :aspect performance)
            :aspect state))
    :op2 (s32x5 / 选出-01
        :ARG0 (s32x4 / 评审)
        :ARG1 (s32x6 / 设计师
            :ARG0-of (s32x7 / 晋身-00
                :ARG1 (s32x8 / 时装周)
                :aspect performance))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33x24 / 设计师
        :mod (s33x25 / 三强))
    :ARG1 (s33a3 / and
        :op1 (s33x9 / 运用-01
            :ARG0 s33x24
            :ARG1 (s33x10 / 时间
                :mod (s33x11 / 剩下))
            :purpose (s33x4 / 完成-01
                :ARG0 s33x24
                :ARG1 (s33x8 / 工作
                    :ARG1-of (s33i2 / include-91
                        :ARG2 (s33a / and
                            :op1 (s33x17 / 试-01
                                :ARG0 (s33x18 / 模特儿)
                                :ARG1 (s33x22 / 衣)
                                :aspect performance)
                            :op2 (s33x12 / 讨论-01
                                :ARG0 s33x24
                                :ARG1 (s33x14 / 设计-01
                                    :topic (s33x16 / 发型)
                                    :topic (s33x15 / 化妆)
                                    :aspect performance)
                                :companion (s33x13 / 造型师)
                                :aspect performance))
                        :aspect state)
                    :ARG1-of (s33i3 / identity-91
                        :ARG2 (s33x7 / 准备-01
                            :ARG0 s33x24
                            :ARG1 (s33x19 / 系列
                                :part-of (s33x20 / 时装周
                                    :mod (s33x21 / 最后)))
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s33x2 / 展示-01
            :ARG0 s33x24
            :ARG1 (s33x3 / 系列
                :topic (s33x5 / 时装)
                :possessor s33x24)
            :place (s33x6 / 时装周)
            :temporal (s33x23 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34x11 / 评审
        :refer-number plural)
    :ARG1 (s34x3 / 冠军
        :mod (s34x4 / 本季))
    :aspect performance
    :purpose-of (s34x2 / 点出-01
        :ARG0 s34x11
        :ARG1 (s34a2 / and
            :op1 (s34x6 / 优点)
            :op2 (s34x7 / 缺点)
            :part (s34x8 / 系列
                :mod (s34x9 / 其)))
        :aspect performance)
    :temporal (s34x5 / 最后))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i2 / identity-91
        :ARG1 (s35x2 / 本集)
        :ARG2 (s35x / 回顾-01
            :ARG1 (s35i3 / implicit-argument
                :ord (s35o2 / ordinal-entity
                    :value 11
                    :unit (s35x11 / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35x3 / 回顾-01
        :ARG0 (s35x6 / 设计师
            :quant (s35x7 / 所有)
            :part s35i3)
        :ARG1 (s35x4 / 往事
            :mod (s35x5 / 本季))
        :manner (s35x12 / 一同)
        :companion (s35x8 / 编辑
            :topic (s35x9 / 时尚)
            :ARG3-of (s35h / have-org-role-91
                :ARG2 (s35m / magazine
                    :name (s35n / name
                        :op1 "美丽佳人")))
            :mod (s35x10 / 高级))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :overlap s1i2)
        (document-creation-time :before s2x)
        (s2x :overlap s2i2)
        (s2i2 :overlap s2x6)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x23)
        (s3x23 :overlap s3x15)
        (s3x15 :overlap s3i7)
        (document-creation-time :before s4x)
        (document-creation-time :before s5x)
        (s5x :overlap s5x4)
        (s5x :overlap s5x13)
        (s5x :overlap s5x14)
        (s5x :overlap s5x20)
        (s5x :overlap s5x27)
        (s5x27 :overlap s5x22)
        (s5x22 :before s5x24)
        (document-creation-time :before s6x)
        (s6x :overlap s6x2)
        (s6x :overlap s6x8)
        (document-creation-time :before s7x)
        (s7x :overlap s7x2)
        (s7x2 :before s7x3)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x8 :overlap s8x2)
        (s8x2 :overlap s8x6)
        (s8x6 :overlap s8x10)
        (document-creation-time :before s9h)
        (s9h :overlap s9x18)
        (s9h :after s9x11)
        (s9x11 :overlap s9x4)
        (s9x4 :overlap s9x15)
        (document-creation-time :before s10x)
        (s10x :overlap s10x15)
        (s10x15 :overlap s10x19)
        (s10x15 :before s10x26)
        (s10x :overlap s10x2)
        (document-creation-time :before s11h)
        (s11h :overlap s11x37)
        (s11h :after s11x3)
        (s11x3 :overlap s11x6)
        (s11x6 :overlap s11x10)
        (s11x3 :overlap s11x5)
        (s11x5 :before s11x)
        (document-creation-time :before s12x)
        (s12x :overlap s12x17)
        (s12x17 :overlap s12x21)
        (s12x21 :overlap s12x22)
        (s12x :overlap s12x27)
        (s12x27 :overlap s12x2)
        (s12x10 :overlap s12x11)
        (s12x2 :overlap s12x6)
        (s12x2 :after s12x5)
        (s12x2 :after s12x5)
        (document-creation-time :before s13h)
        (s13h :overlap s13x20)
        (s13h :after s13x7)
        (s13x7 :overlap s13x10)
        (s13x10 :overlap s13x11)
        (s13x7 :after s13x)
        (s13x :before s13x4)
        (s13x :overlap s13x2)
        (s13x :overlap s13x3)
        (s14x8 :overlap s14x2)
        (document-creation-time :before s15h)
        (s15h :overlap s15x20)
        (s15h :after s15x7)
        (s15x7 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (document-creation-time :before s16x2)
        (s16x2 :overlap s16x6)
        (s16x2 :overlap s16x)
        (document-creation-time :before s17x4)
        (s17x4 :overlap s17x3)
        (s17x4 :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :overlap s18x7)
        (s18x7 :overlap s18x2)
        (s18x2 :before s18x18)
        (document-creation-time :before s19h)
        (s19h :overlap s19x16)
        (s19h :overlap s19x20)
        (s19x20 :after s19x)
        (s19x :overlap s19x3)
        (s19x3 :before s19x2)
        (s19x :after s19x5)
        (s19x5 :before s19x6)
        (s19x5 :overlap s19x11)
        (s19x5 :overlap s19x12)
        (document-creation-time :before s20x)
        (document-creation-time :overlap s21x)
        (s21x :overlap s21i2)
        (s21x :overlap s21x2)
        (s21x2 :overlap s21x23)
        (s21x2 :overlap s21x18)
        (s21x18 :overlap s21x20)
        (s21x18 :overlap s21x15)
        (s21x2 :overlap s21x7)
        (s21x7 :overlap s21i3)
        (s21x7 :overlap s21x6)
        (document-creation-time :before s22h)
        (s22h :overlap s22x4)
        (s22h :overlap s22h2)
        (s22h2 :overlap s22x2)
        (s22x2 :after s23x)
        (s23x :overlap s23x7)
        (document-creation-time :before s24x)
        (s24x :after s24x5)
        (s24x :after s24x6)
        (s24x6 :overlap s24x16)
        (s24x :after s24i2)
        (s24i2 :before s24x24)
        (s24x :overlap s24x4)
        (document-creation-time :before s25x)
        (s25x :overlap s25h)
        (s25h :overlap s25x15)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (document-creation-time :before s27x)
        (s27x :overlap s27x7)
        (s27x7 :overlap s27i2)
        (s27x7 :overlap s27x8)
        (s27x7 :overlap s27x2)
        (document-creation-time :before s28i2)
        (s28i2 :overlap s28x5)
        (s28x5 :before s28x7)
        (s28x7 :overlap s28x11)
        (s28x5 :overlap s28x6)
        (s28x6 :overlap s28x13)
        (s28x13 :overlap s28x15)
        (document-creation-time :before s29h)
        (s29h :overlap s29x)
        (document-creation-time :before s30i2)
        (s30i2 :overlap s30x4)
        (s30x4 :overlap s30x6)
        (document-creation-time :before s31x30)
        (s31x30 :overlap s31x4)
        (s31x30 :overlap s31x5)
        (s31x5 :overlap s31x)
        (s31x :overlap s31x14)
        (s31x30 :overlap s31x10)
        (s31x10 :overlap s31x15)
        (s31x10 :overlap s31x16)
        (s31x16 :overlap s31x19)
        (s31x19 :overlap s31x20)
        (s31x19 :before s31x18)
        (document-creation-time :before s32x)
        (s32x :overlap s32x9)
        (s32x9 :before s32x2)
        (s32x9 :overlap s32i2)
        (s32x9 :before s32x15)
        (s32x :overlap s32x5)
        (s32x :after s32x5)
        (s32x5 :overlap s32x7)
        (document-creation-time :before s33x)
        (s33x :overlap s33x9)
        (s33x9 :overlap s33x4)
        (s33x4 :overlap s33i2)
        (s33i2 :overlap s33x17)
        (s33x17 :overlap s33x12)
        (s33x12 :overlap s33x14)
        (s33i2 :overlap s33i3)
        (s33i3 :overlap s33x7)
        (s33x9 :after s33x2)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (document-creation-time :before s35i2)
        (s35i2 :overlap s35x)
        (s35x :overlap s35x3))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x6)
        (root :modal author)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x23)
        (author :full-affirmative s3i6)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3i7)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x20)
        (author :full-affirmative s5i2)
        (author :neutral-affirmative s5x)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x22)
        (author :full-affirmative s5i3)
        (author :neutral-affirmative s5x27)
        (root :modal author)
        (author :full-affirmative s6x10)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x3)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x10)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (s9x14 :full-affirmative s9x4)
        (s9x4 :unspecified s9x15)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (root :modal author)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x26)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x2)
        (root :modal author)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (s11x31 :full-affirmative s11x6)
        (s11x6 :unspecified s11x10)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (root :modal author)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x)
        (s12x :unspecified s12x17)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x27)
        (s12x27 :unspecified s12x2)
        (author :full-affirmative s12x18)
        (root :modal author)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (s13x14 :full-affirmative s13x10)
        (s13x10 :unspecified s13x11)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (root :modal author)
        (author :full-affirmative s14x15)
        (s14x15 :full-affirmative s14x)
        (s14x :unspecified s14x2)
        (author :full-affirmative s14x15)
        (root :modal author)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (s15x14 :full-affirmative s15x10)
        (s15x10 :unspecified s15x11)
        (s15x14 :full-affirmative s15x7)
        (s15x7 :unspecified s15x10)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :neutral-affirmative s16x2)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :neutral-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x2)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x7)
        (author :full-affirmative s18x8)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x20)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x5)
        (root :modal author)
        (s21x3 :full-affirmative s21x)
        (s21x :unspecified s21i2)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x23)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x15)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x18)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x6)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x7)
        (root :modal author)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22h)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22i3)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22h2)
        (root :modal author)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x16)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x6)
        (author :full-affirmative s24x24)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x4)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x15)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x4)
        (root :modal author)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x8)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x2)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x7)
        (root :modal author)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x15)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x13)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (author :full-negative s28i4)
        (root :modal author)
        (author :full-affirmative s29i2)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29h)
        (root :modal author)
        (author :full-affirmative s30i2)
        (author :neutral-affirmative s30x6)
        (author :full-affirmative s30x4)
        (root :modal author)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (s32x16 :full-affirmative s32x)
        (s32x :unspecified s32x9)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :partial-affirmative s32x16)
        (author :full-affirmative s32x16)
        (root :modal author)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x17)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x14)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x12)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x4)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x9)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x2)
        (author :full-affirmative s33x24)
        (root :modal author)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35i2)
        (author :full-affirmative s35x3))
    :coref ((s1s :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4x3)
        (s5x2 :same-entity s6x11)
        (s5m3 :same-entity s6m2)
        (s5c2 :same-entity s6c)
        (s4x3 :same-entity s7x6)
        (s4x2 :same-entity s7x13)
        (s7c :same-entity s8c)
        (s7x13 :same-entity s8x15)
        (s9x14 :same-entity s10x3)
        (s11x31 :same-entity s12x18)
        (s12x18 :same-entity s12x15)
        (s3i4 :same-entity s12i2)
        (s12x15 :same-entity s13x14)
        (s12i2 :same-entity s13i4)
        (s13x14 :same-entity s14x15)
        (s14x15 :same-entity s15x14)
        (s7x5 :same-entity s16x11)
        (s16o3 :same-entity s17o)
        (s16o2 :same-entity s17o2)
        (s18x8 :same-entity s19x14)
        (s7x6 :same-entity s20x11)
        (s21x3 :same-entity s22x27)
        (s21c :same-entity s23c)
        (s24x2 :same-entity s25x13)
        (s3m :same-entity s25p)
        (s25p :same-entity s26m)
        (s25x13 :same-entity s27x14)
        (s24x13 :same-entity s27x10)
        (s17i2 :same-entity s28i4)
        (s8c :same-entity s28c)
        (s27x14 :same-entity s29x8)
        (s1s :same-entity s30x13)
        (s24x20 :same-entity s30x11)
        (s28x12 :same-entity s30x10)
        (s3i8 :same-entity s31i3)
        (s28c :same-entity s31c)
        (s31x2 :same-entity s32x16)
        (s30x10 :same-entity s32x4)
        (s31c :same-entity s32c)
        (s32x12 :same-entity s33x24)
        (s32x4 :same-entity s34x11)
        (s33x3 :same-entity s34x8)
        (s1s :same-entity s35i3)
        (s4x2 :same-entity s35x6)
        (s26m :same-entity s35m)))

### Differences between run 1 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 实境; 节目 :quant 1; 节目 :unit 个; 个; 有关-01 :ARG2 设计-01; 时装
  you have, the gold does not: 节目 :mod 竞赛; 有关-01 :ARG1 设计-01; identity-91 :temporal 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and; and :op1 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季 :temporal 以往; 以往; and :op2 identity-91; 团体; and :op3 进行-04; 进行-04; 进行-04 :ARG0 挑战赛; 所有; 进行-04 :manner 形式; 队制 ... (3 more)
  you have, the gold does not: None; None :op1 有别-01; 有别-01 :ARG0 None; None :op1 本季; None :op2 各季; 各季 :mod 以往; None :op2 identity-91; identity-91 :aspect state; None :op3 进行-01; 进行-01; 进行-01 :ARG1 挑战赛; 进行-01 :manner 形式; 进行-01 :mod 都; 进行-01 :aspect habitual
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: and; and :op1 identity-91; 超级; 同样; and :op2 担任-01; 常座; 专栏; 专栏 :mod 时尚; 时尚; have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; name :op3 "杂志"; 担任-01 :aspect performance ... (19 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 identity-91; None :op2 担任-01; 总监 :mod 时尚; 总监 :possessor magazine; 担任-01 :modal-placeholder-none None; 担任-01 :aspect state; None :op3 取代-01; 取代-01 :ARG1 individual-person; 取代-01 :ARG2 设计师; 取代-01 :place 位置; 位置 :mod 评审 ... (6 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 位; 争取-01 :ARG2 头衔; 冠军; 争取-01 :temporal 本季
  you have, the gold does not: None; None :ARG1 本季; None :ARG2 设计师; 争取-01 :ARG1 头衔; None :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and; and :op1 得到-01; 冠军; 得到-01 :ARG1 and; and; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; magazine :name name; name; name :op1 "美丽佳人"; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 ... (73 more)
  you have, the gold does not: 得到-01 :ARG1 None; None; None :op1 专访; 专访; 专访 :mod 特别; 专访 :mod 内页; 专访 :possessor magazine; magazine :name s5name; s5name; s5name :op1 "美丽"; s5name :op2 "佳人"; None :op2 None; None; None :quant 1 ... (41 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 冠军; 得到-01 :ARG1 and; and; and :op1 机会; 机会; identity-91 :ARG1 机会; 刊登-01 :ARG0 magazine; magazine :name name; name; name :op1 "美丽佳人"; and :op2 monetary-quantity; monetary-quantity; monetary-quantity :quant 25000; 25000 ... (6 more)
  you have, the gold does not: 得到-01 :ARG1 None; None; None :op1 None; None; identity-91 :ARG1 None; 刊登-01 :ARG1 magazine; magazine :name None; None; None :op1 "美丽"; None :op2 "佳人"; None :op1 "欧莱雅"; 刊登-01 :ARG2 模特儿; identity-91 :aspect state; None :op2 None ... (5 more)
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and; and :op1 来到-01; 来到-01 :ARG0 设计师; 设计师; 设计师 :quant 16; 设计师 :unit 位; 位; city :name name; name; name :op1 "纽约"; and :op2 告知-01; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体 ... (14 more)
  you have, the gold does not: None; None :op1 来到-01; 来到-01 :ARG0 None; None; None :quant 16; None :unit 位; city :name None; None; None :op1 "纽约"; None :op2 告知-01; 告知-01 :ARG2 设计师-s7; 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state ... (13 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 每位; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 city; city :name name; name; name :op1 "纽约"; 为-02 :ARG1 灵感; 灵感; 为-02 :aspect state; 为-02 :purpose 设计-01; 设计-01 :ARG1 时装 ... (13 more)
  you have, the gold does not: None; None :ARG0 设计师; 设计师 :mod 本次挑战; None :ARG1 None; None; None :ARG1 city; city :name None; None; None :op1 "纽约"; None :ARG2 None; None; None :purpose 设计-01; 设计-01 :ARG1 None; None ... (8 more)
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; have-91 :ARG1 设计师; 设计师; 每队 :part 设计师; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元 ... (31 more)
  you have, the gold does not: None; None :op1 have-91; have-91 :ARG1 None; None; None :mod 每队; None :mod 每队; have-91 :ARG2 None; 完成-01 :ARG0 None; None :op1 None; None; identity-91 :ARG1 None; identity-91 :ARG2 None; None; None :quant 1000 ... (17 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :part 队; 队; 队 :mod 每; 每; 须-01 :ARG1 设计-01; 设计-01 :ARG0 设计师; 设计-01 :ARG1 制服; 制服; 包含-01 :ARG0 制服 ... (53 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; None :mod 每队; None :ARG1 设计-01; 设计-01 :ARG0 设计师-s10; 设计-01 :ARG1 None; None; None :quant 5; None :unit 款; None :mod 工作; individual-person :name None ... (33 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: and; and :op1 have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元 ... (49 more)
  you have, the gold does not: None; None :op1 have-91; have-91 :ARG1 None; None; None :mod 每队; None :mod 每队; have-91 :ARG2 None; 完成-01 :ARG0 None; None :op1 None; None; identity-91 :ARG1 None; identity-91 :ARG2 None; None; None :quant 500 ... (32 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and; and :op1 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :part 队; 队; 队 :quant 2; 设计-01 :ARG0 设计师; 设计-01 :ARG1 礼服; 礼服; 用作-01 :ARG1 礼服; 宣传-01 :ARG1 company; company; company :name name ... (61 more)
  you have, the gold does not: None; None :op1 须-01; 须-01 :ARG0 None; None; None :quant 2; None :unit 队; None :mod 每队; 设计-01 :ARG0 设计师-s12a; individual-person :name s12name; s12name; s12name :op1 "海蒂·克隆"; 设计-01 :ARG1 None; None; None :quant 2 ... (23 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and; and :op1 have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元 ... (62 more)
  you have, the gold does not: None; None :op1 have-91; have-91 :ARG1 None; None; None :mod 每队; None :mod 每队; None :quant 2; None :unit 位; None :mod 优胜; have-91 :ARG2 None; 完成-01 :ARG0 None; None :op1 None; None; identity-91 :ARG1 None ... (35 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 作为-01 :ARG1 and; and; and :op1 花; 花; and :op2 素材; 素材; 素材 :material 五金; 五金; 作为-01 :ARG2 材料; 材料 ... (18 more)
  you have, the gold does not: None; None :op1 须-01; 须-01 :ARG0 None; None; None :mod 每队; 作为-01 :ARG1 None; 作为-01 :ARG2 None; None; None :mod None; None; None :mod 本次; 设计-01 :ARG0 设计师-s14; 设计-01 :ARG1 None; None ... (13 more)
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元 ... (31 more)
  you have, the gold does not: None; None :op1 have-91; have-91 :ARG1 None; None; None :mod 每队; None :mod 每队; have-91 :ARG2 None; 完成-01 :ARG0 None; None :op1 None; None; identity-91 :ARG1 None; identity-91 :ARG2 None; None; None :quant 2500 ... (17 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 设计师; 设计师; 设计师 :part organization; organization; organization :name name; name; name :op1 "梦之队"; 选择-01 :ARG1 队员; 队员; 队员 :quant 2; 队员 :unit 名; 名 ... (38 more)
  you have, the gold does not: None; None :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 选择-01; 选择-01 :ARG0 None; None; None :possessor None; None; None :name None; None; None :op1 "梦之队"; None :op1 "保持真我队"; None :op1 "梦之队"; None :op1 "两队" ... (35 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; name; name :op1 "保持真我队"; 选择-01 :ARG1 队员; 队员; 队员 :unit 名; 名; 队员 :quant 1; 队员 :part organization; organization ... (16 more)
  you have, the gold does not: None; None :op1 选择-01; 选择-01 :ARG0 None; None; None :name None; None; None :op1 "保持真我队"; None :op1 "梦之队"; None :op1 "保持真我队"; None :op1 "Michelle"; None :name None; None :name None; 选择-01 :ARG1 None; None ... (14 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 胶带; 作为-01 :ARG2 材料; 材料; 材料 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 设计-01 :ARG0 设计师; 设计-01 :ARG1 礼裙; 礼裙 ... (22 more)
  you have, the gold does not: None; None :op1 s18x设计师; s18x设计师; s18x设计师 :mod 十强; s18x设计师 :mod 剩下; s18x设计师 :subset-of-placeholder none; None :op2 须-01; 须-01 :ARG0 None; None; None :mod 每队; 作为-01 :ARG2 None; None; None :mod None; None ... (18 more)
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and; and :op1 have-91; have-91 :ARG1 设计师; 设计师; have-91 :ARG2 时间; 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1; 不足-01 :aspect state ... (32 more)
  you have, the gold does not: None; None :op1 have-91; have-91 :ARG1 None; None; None :mod 本次挑战; None :mod 本次挑战; None :mod 本次挑战; None :mod 本次挑战; None :mod 本次挑战; have-91 :ARG2 None; 完成-01 :ARG0 None; None :op1 None; None; None :quant 1 ... (28 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01 ... (17 more)
  you have, the gold does not: 获得-01 :ARG0 None; None; None :mod 本次挑战; 获得-01 :ARG1 None; None; None :mod 淘汰; None :topic None; None; None :mod 下一场; None :mod 最后; None :temporal None; None; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队; 队 :quant 1; implicit-predicate :aspect state ... (62 more)
  you have, the gold does not: None; None :ARG0 None; None; None :mod 两人; None :manner-placeholder none; None :mod 每队; None :ARG1 None; None; None :op1 None; None; None :ARG1 None; None; None :quant 1; None :unit None ... (39 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG2 预算; 预算; identity-91 :ARG1 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 200; monetary-quantity :unit 美元 ... (28 more)
  you have, the gold does not: None; None :ARG1 None; None; None :mod 每队; None :mod 每队; None :mod 每队; None :ARG2 None; None; None :op1 None; None; identity-91 :ARG1 None; identity-91 :ARG2 None; None; None :quant 200 ... (18 more)
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG0 优胜者; 优胜者; 获得-01 :ARG1 and; and; and :op1 计算机; 计算机; 计算机 :mod 笔记本; 笔记本; 计算机 :quant 1; 计算机 :unit 部; 部; and :op2 monetary-quantity; monetary-quantity; monetary-quantity :value 10000 ... (6 more)
  you have, the gold does not: 获得-01 :ARG0 None; None; 获得-01 :ARG1 None; None; None :op1 None; None; None :quant 1; None :unit 部; None :mod 笔记本; None :op2 None; None; None :quant 1; None :unit 万美元; 提供-01 :ARG1 None ... (3 more)
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and; and :op1 进行-04; 进行-04; 进行-04 :ARG0 挑战; 挑战; 挑战 :quant 所有; 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; 队制; have-manner-91 :polarity -; have-manner-91 :aspect state ... (51 more)
  you have, the gold does not: None; None :ARG1 告知-01; 告知-01 :ARG2 None; None; None :mod 剩下; None :quant 5; 告知-01 :ARG1 进行-01; 进行-01; 进行-01 :ARG1 None; None; None :quant 所有; None :mod 本次; 进行-01 :manner None; None ... (28 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 设计-01; 设计-01 :ARG0 设计师; 设计师; 设计-01 :ARG1 时装; 时装; 时装 :unit 套; 套; 时装 :quant 1; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志; 设计-01 :affectee publication ... (35 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 设计师-s25; None :ARG1 设计-01; 设计-01 :ARG0 设计师-s25; 设计-01 :affectee magazine; magazine; magazine :name None; None; None :op1 "美丽"; None :op2 "佳人"; 设计-01 :ARG1 None; None ... (31 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and; and :op1 穿-01; 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "乔丹娜·布鲁斯特"; 穿-01 :ARG1 设计; 设计; 设计 :mod 优胜; 优胜; and :op2 刊载-01; 刊载-01 :ARG0 封面; 封面 ... (10 more)
  you have, the gold does not: None; None :op1 穿-01; 穿-01 :ARG0 None; None; None :name None; None; None :op1 "乔丹娜·布鲁斯特"; None :op1 "美丽"; None :op2 "佳人"; 穿-01 :ARG1 None; None; None :mod 优胜; None :op2 刊载-01; 刊载-01 :ARG0 magazine ... (10 more)
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 须-01 :ARG1 前往-01; 前往-01; 前往-01 :ARG0 设计师; 前往-01 :ARG1 时尚之都; 时尚之都; 时尚之都 :place continent; continent; continent :name name; name; name :op1 "欧洲"; include-91 :ARG1 时尚之都 ... (47 more)
  you have, the gold does not: None; None :ARG0 None; None; None :mod 分别; None :ARG1 None; None; None :op1 None; None; None :ARG0 设计师-s27; None :companion None; None; None :mod 缝纫; None :possessor 设计师-s27; None :ARG1 None ... (26 more)
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; 挑战; 挑战 :mod 本次; 本次; identity-91 :ARG2 生死战; 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and; and :op1 运用-01; 运用-01 :ARG0 individual-person; individual-person ... (39 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 None; None; None :mod 本次; None :mod 同样; None :ARG2 None; None; 运用-01 :ARG1 None; 运用-01 :ARG0 s28m; 运用-01 :ARG1 None; None; None :ord None ... (22 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91; have-91 :ARG0 设计师; 设计师; 设计师 :mod 每位; 每位; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 1000; monetary-quantity :unit 美元 ... (16 more)
  you have, the gold does not: None; None :ARG1 None; None; None :mod 每位; None :mod 每位; None :ARG2 None; None; None :op1 None; None; identity-91 :ARG1 None; identity-91 :ARG2 None; None; None :quant 1000; None :unit 美元 ... (10 more)
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 挑战; 挑战; 挑战 :mod 本次; 本次; identity-91 :ARG2 挑战; 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; 本季; ordinal-entity :value 1 ... (24 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :mod 本次; None :mod 同样; None :ARG2 None; None :quant 一场; None :mod 最后; None :temporal None; None; None :mod 本次; None :aspect state ... (13 more)
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 四强; 四强; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算 ... (82 more)
  you have, the gold does not: None; None :ARG0 None; None; None :mod 剩下; None :quant 4; None :unit 强; None :ARG1 None; None; None :op1 None; None; None :ARG0 设计师-s31; None :ARG1 None; None; identity-91 :ARG1 None ... (68 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 四强; 四强; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3 ... (49 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 None; None; None :ARG0 设计师-s32; None :ARG1 None; None; None :ARG0 设计师-s32; None :ARG1 None; None; None :quant 3; None :unit 款; None :part None ... (37 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 三强; 三强; 须-01 :ARG1 and; and; and :op1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 时间; 时间; 时间 :mod 剩下; 剩下 ... (58 more)
  you have, the gold does not: None; None :ARG0 None; None; None :quant 3; None :mod 三强; None :ARG1 None; None; None :op1 None; None; None :ARG0 设计师-s33; None :ARG1 None; None; None :mod 剩下; None :purpose None ... (39 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 选出-01; 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 选出-01 :ARG1 冠军; 冠军; 冠军 :mod 本季; 本季; 选出-01 :aspect performance; 点出-01 :purpose 选出-01; 点出-01; 点出-01 :ARG0 评审; 点出-01 :ARG1 and; and ... (11 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 s34ps; None :ARG1 None; None; None :mod 本季; None :manner None; None; None :ARG0 s34ps; None :ARG1 None; None; None :possessor None; None ... (3 more)
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 本集; 本集; identity-91 :ARG2 回顾-01; 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季 ... (29 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :ARG2 None; None; None :ARG1 None; None; None :ord None; None; None :value 11; None :unit 季; None :value 11 ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 进行-04(s2)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (document-creation-time :before 争取-01(s4)); (本季(s3) :same-entity 本季(s4)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative identity-91(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 获得-01(s5)); (设计师(s5) :same-entity 设计师(s6)); (company(s5) :same-entity company(s6)); (告知-01(s7) :before 分-01(s7)); (author :full-affirmative 分-01(s7)); (本季(s4) :same-entity 本季(s7)); (设计师(s4) :same-entity 设计师(s7)); (document-creation-time :before 须-01(s8)); (须-01(s8) :overlap 为-02(s8)) ... (343 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (首播-01(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap 有关-01(s1)); (identity-91(s1) :overlap 设计-01(s1)); (root :contained date-entity(s1)); (document-creation-time :before s21); (document-creation-time :before s27); (document-creation-time :before s28); (document-creation-time :before s30); (document-creation-time :before s31); (document-creation-time :before s32); (document-creation-time :before s33); (document-creation-time :before s34); (document-creation-time :before s35); (author :full-affirmative s35); (author :full-affirmative s34); (author :full-affirmative s33); (author :full-affirmative s32); (author :full-affirmative s31); (author :full-affirmative s30); (author :full-affirmative s28); (author :full-affirmative s27); (author :full-affirmative s21); (document-creation-time :before s21); (须-node :unspecified event); (有别-01(s2) :overlap 进行-01(s2)); (author :full-affirmative s35); (author :full-affirmative s34) ... (269 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 实境; 节目 :quant 1; 节目 :unit 个 ... (6 more)
  you have, the gold does not: 首播-01 :ARG0 country; 首播-01 :ARG1 show; name :op3 "第十一季"; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 有关-00 :ARG1 节目; 有关-00; 有关-00 :topic 设计-01
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and; and :op1 有别-01; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 以往; and :op2 identity-91; 团体; and :op3 进行-04; 进行-04; 进行-04 :ARG0 挑战赛; 所有; 进行-04 :manner 形式; 队制 ... (3 more)
  you have, the gold does not: None; None :op1 有别-01; 有别-01 :other-role 季; 季; 季 :mod 以往; 季 :mod 各; None :op2 identity-91; identity-91 :aspect state; None :op3 进行-01; 进行-01; 进行-01 :ARG1 挑战赛; 进行-01 :mod 都; 进行-01 :manner 形式; 进行-01 :aspect habitual
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 主持人; identity-91 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 名模; 超级; identity-91 :mod 同样; 同样; identity-91 :aspect state; and :op2 担任-01; 常座 ... (30 more)
  you have, the gold does not: None; None :op1 s3identity-91; s3identity-91; s3identity-91 :ARG1 主持人; s3identity-91 :ARG2 individual-person; s3identity-91 :ARG1 individual-person; s3identity-91; s3identity-91 :ARG2 名模; s3identity-91 :aspect state; s3identity-91 :mod 同样; s3identity-91 :aspect state; None :op2 担任-01; 总监 :mod 时尚; None :ARG3 总监 ... (20 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 位; 争取-01 :ARG2 头衔; 冠军; 争取-01 :temporal 本季
  you have, the gold does not: have-91; have-91 :ARG1 本季; have-91 :ARG2 设计师; 争取-01 :ARG1 头衔; have-91 :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and; and :op1 得到-01; 冠军; 得到-01 :ARG1 and; and; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别 ... (64 more)
  you have, the gold does not: 得到-01 :ARG1 None; None; None :op1 专访; 专访; 专访 :mod 特别; 专访 :mod 内页; 专访 :possessor magazine; None :op2 汽车; 汽车; 汽车 :quant 1; 汽车 :unit 辆; 汽车 :mod None; None; None :name name ... (39 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 胜出-01 :ARG0 模特儿; 胜出-01; 胜出-01 :companion 设计师; 冠军; 胜出-01 :aspect performance; 得到-01 :ARG1 and; and; and :op1 机会; 机会; identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01; 刊登-01 :ARG0 magazine ... (11 more)
  you have, the gold does not: None :ARG0 模特儿; None; None :companion 设计师; 得到-01 :ARG1 None; None; None :op1 None; None; None :ARG1 None; None; None :ARG2 None; None; None :ARG1 magazine; None :ARG2 模特儿; None :aspect performance ... (10 more)
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and; and :op1 来到-01; 位; and :op2 告知-01; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; identity-91; identity-91 :ARG1 本季; identity-91 :ARG2 赛季; 赛季 :manner 团体; 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组 ... (6 more)
  you have, the gold does not: None; None :op1 来到-01; None :op2 告知-01; 告知-01 :ARG1 None; None; None :ARG1 本季; None :ARG2 赛季; 赛季 :mod 团体; None :aspect state; 告知-01 :ARG2 设计师; 告知-01 :mod 并; None :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组 ... (5 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 每位; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 city; 为-02 :ARG1 灵感; 灵感; 为-02 :aspect state; 为-02 :purpose 设计-01; 设计-01 :ARG1 时装; 时装; 代表-01 :ARG0 时装; 代表-01 :ARG1 风格; 风格; 设计-01 :manner 风格 ... (6 more)
  you have, the gold does not: 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG0 设计师; 作为-01 :ARG1 city; 作为-01 :ARG2 灵感; 作为-01 :purpose 设计-01; 设计-01 :ARG1 None; None; None :quant 1; None :unit 款; 代表-01 :ARG0 None; 代表-01 :ARG1 None; None; None :mod 设计 ... (2 more)
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; 每队 :part 设计师; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元 ... (32 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod 每队; have-91 :ARG2 None; have-91 :purpose None; None; None :ARG0 设计师; None :ARG1 作品; None :aspect performance; None :op1 None; None; None :ARG1 None; None; None :ARG2 None ... (17 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and; and :op1 须-01; 设计师 :part 队; 队; 队 :mod 每; 每; 包含-01 :ARG1 and; and; and :op1 侍应服; 侍应服; 侍应服 :mod 男; 男; and :op2 侍应服; 侍应服 ... (34 more)
  you have, the gold does not: None; None :op1 须-01; 设计师 :mod 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; None :op2 包含-01; 包含-01 :ARG1 None; 包含-01 :aspect performance; None :op1 None; None; None :mod 侍应; None :mod 男; None :op2 None; None :mod 侍应 ... (17 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元 ... (50 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod 每队; have-91 :ARG2 None; have-91 :purpose None; None; None :ARG0 设计师; None :ARG1 作品; None :aspect performance; None :op1 None; None; None :ARG1 None; None; None :ARG2 None ... (32 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and; and :op1 须-01; 设计师 :part 队; 队; 队 :quant 2; 设计-01 :ARG1 礼服; 礼服; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01; 宣传-01 :ARG1 company; company; company :name name ... (53 more)
  you have, the gold does not: None; None :op1 须-01; 设计师 :mod 两队; name :op1 "海蒂·克隆"; 设计-01 :ARG1 None; None; None :quant 2; None :unit 款; None :ARG1 None; None; None :ARG2 None; None; None :ARG0 设计师; None :ARG1 None ... (32 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元 ... (66 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod 每队; have-91 :ARG2 None; have-91 :purpose None; None; None :ARG0 设计师; None :ARG1 作品; None :aspect performance; None :op1 None; None; None :ARG1 None; None; None :ARG2 None ... (42 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 设计师 :part 每队; 每队; 须-01 :ARG1 作为-01; 作为-01 :ARG1 and; and; and :op1 花; 花; and :op2 素材; 素材; 素材 :material 五金; 五金; 作为-01 :ARG2 材料; 材料; 材料 :place 挑战 ... (18 more)
  you have, the gold does not: 设计师 :mod 每队; 须-01 :ARG1 None; None; None :op1 作为-01; 作为-01 :ARG0 设计师; 作为-01 :ARG1 None; 作为-01 :ARG2 None; None; None :mod None; None; None :mod 本次; 作为-01 :aspect performance; None :op1 花; None :op2 None ... (14 more)
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元 ... (32 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod 每队; have-91 :ARG2 None; have-91 :purpose None; None; None :ARG0 设计师; None :ARG1 作品; None :aspect performance; None :op1 None; None; None :ARG1 None; None; None :ARG2 None ... (17 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; 选择-01 :ARG1 队员; 名; organization :part 队员; 选择-01 :place 挑战; 本次; 选择-01 :reason have-mod-91; have-mod-91; have-mod-91 :ARG0 人数; 人数; 人数 :part 队; 队 ... (14 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 选择-01; 设计师 :possessor organization; 设计师 :mod 挑战; 选择-01 :ARG1 加入-01; 队员 :possessor organization; None :op2 选择-01; 选择-01 :ARG1 None; None :op1 None; None; None :name name; None :name name ... (8 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG1 队员; 名; 队员 :part organization; 同样; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name; 选择-01 :mod 结果; 结果
  you have, the gold does not: None; None :op1 选择-01; 选择-01 :ARG1 加入-01; 队员 :possessor organization; 加入-01 :aspect performance; 选择-01 :mod 并; None :op2 选择-01; 选择-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计师 :part 每队; 每队; 胶带; 作为-01 :ARG2 材料; 材料; 材料 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 设计-01 :ARG1 礼裙; 礼裙; 礼裙 :quant 1; 礼裙 :unit 款; 款 ... (15 more)
  you have, the gold does not: None; None :op1 剩下-01; 剩下-01; 剩下-01 :ARG1 设计师; 剩下-01 :temporal None; None; None :op1 选择-01; 选择-01 :ARG1 None; None; None :possessor 设计师; 剩下-01 :aspect state; None :op2 须-01; 设计师 :mod 每队; 作为-01 :ARG0 设计师 ... (13 more)
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and; and :op1 have-91; have-91 :ARG2 时间; 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1; 不足-01 :aspect state; have-91 :purpose 完成-01; 完成-01 ... (30 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod None; None; None :mod 本次; have-91 :ARG2 None; None; None :mod None; None; None :op1 None; None; None :quant 1; None :unit 天; have-91 :purpose None ... (28 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 优胜者 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战 ... (15 more)
  you have, the gold does not: 优胜者 :topic None; None; None :mod 本次; None :quant 1; None :unit 个; None :mod 下一场; None :mod 最后; None :mod 本季; 获得-01 :ARG1 None; None; None :mod 淘汰; None :topic None; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and; and :op1 须-01; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队; 队 :quant 1; implicit-predicate :aspect state; and :op2 须-01; 须-01 :ARG1 and; and ... (45 more)
  you have, the gold does not: None; None :op1 须-01; 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG1 None; None; None :quant 2; 作为-01 :ARG2 None; None; None :quant 1; 作为-01 :aspect performance; None :op2 须-01; 须-01 :ARG0 设计师; 设计师 ... (41 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG2 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 200; monetary-quantity :unit 美元; 美元; identity-91 :aspect state ... (28 more)
  you have, the gold does not: 设计师 :mod 每队; have-91 :ARG2 None; None; None :op1 None; None; None :ARG1 None; None; None :ARG2 None; None; None :quant 200; None :unit 美元; None :ARG2 None; None; None :quant 2 ... (18 more)
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG1 and; and; and :op1 计算机; 计算机; 计算机 :mod 笔记本; 笔记本; 计算机 :quant 1; 计算机 :unit 部; 部; and :op2 monetary-quantity; monetary-quantity; monetary-quantity :value 10000; monetary-quantity :unit 美元; 美元 ... (4 more)
  you have, the gold does not: 获得-01 :ARG1 None; None; None :op1 None; None; None :quant 1; None :unit 部; None :mod 笔记本; None :op2 None; None; None :quant 10000; None :unit 美元; None :ARG1 None; None; None :ARG0 company ... (1 more)
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01; 告知-01 :ARG1 and; and; and :op1 进行-04; 进行-04; 进行-04 :ARG0 挑战; 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起 ... (48 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :ARG1 进行-01; 进行-01; 进行-01 :ARG1 挑战; 进行-01 :manner 形式; 形式; 形式 :mod 队制; 进行-01 :temporal None; None; None :op1 挑战 ... (42 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 设计-01; 设计-01 :ARG1 时装; 时装; 时装 :unit 套; 套; 时装 :quant 1; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志; 设计-01 :affectee publication; publication; publication :name name ... (28 more)
  you have, the gold does not: None; None :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :mod None; None; None :mod 本次; 须-01 :ARG1 设计-01; 设计-01 :affectee magazine; magazine; magazine :name name; 设计-01 :ARG1 None; None; None :quant 1 ... (26 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and; and :op1 穿-01; 优胜; and :op2 刊载-01; 刊载-01 :ARG0 封面; 封面; 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: None; None :op1 穿-01; None :op2 刊载-01; 刊载-01 :ARG0 magazine; 刊载-01 :ARG1 设计; 刊载-01 :place None; None; 刊载-01 :temporal date-entity; 刊载-01 :mod 并
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01 :ARG1 前往-01; 前往-01 :ARG1 时尚之都; 时尚之都; 时尚之都 :place continent; continent; continent :name name; name :op1 "欧洲"; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; and; and :op1 city; city; city :name name ... (35 more)
  you have, the gold does not: 须-01 :ARG1 None; None; None :op1 前往-01; 前往-01 :ARG1 None; 前往-01 :companion None; None; None :mod 缝纫; None :possessor 设计师; 前往-01 :purpose None; None; None :ARG0 设计师; None :ARG1 灵感; None :aspect performance; None :op1 None ... (18 more)
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; 挑战; 挑战 :mod 本次; 本次; identity-91 :ARG2 生死战; 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and; and :op1 运用-01; 运用-01; 运用-01 :ARG0 individual-person ... (38 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 None; None; None :mod 本次; None :mod 上场; None :mod 同样; None :ARG2 None; None; None :ARG1 None; None; None :ARG0 individual-person; None :ARG1 individual-person ... (35 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; 每位; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 1000; monetary-quantity :unit 美元; 美元; identity-91 :aspect state ... (16 more)
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 None; None; None :op1 None; None; None :ARG1 None; None; None :ARG2 None; None; None :quant 1000; None :unit 美元; None :ARG2 None; None; None :quant 2 ... (9 more)
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 挑战; 挑战; 挑战 :mod 本次; 本次; identity-91 :ARG2 挑战; 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; 本季; ordinal-entity :value 1 ... (17 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :mod 本次; None :mod 同样; None :ARG2 None; None :quant 1; None :unit 场; None :mod 本季; None :mod 最后; None :mod 本次; None :aspect state ... (10 more)
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and; and :op1 须-01; 四强; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 运用-01 :ARG1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元 ... (49 more)
  you have, the gold does not: None; None :op1 须-01; 运用-01 :ARG1 None; None; None :ARG1 None; None; None :ARG2 None; None; None :quant 10000; None :unit 美元; 设计-01 :ARG1 None; None; None :quant 1; None :unit 个 ... (42 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and; and :op1 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 四强; 四强; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款 ... (38 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 须-01; 须-01 :ARG0 s32x设计师; s32x设计师; s32x设计师 :mod 四强; 须-01 :ARG1 None; None; None :ARG0 s32x设计师; None :ARG1 None; None; None :quant 3; None :unit 款 ... (30 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 三强; 须-01 :ARG1 and; and; and :op1 运用-01; 运用-01 :ARG1 时间; 时间; 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; 完成-01; 完成-01 :ARG0 设计师; 完成-01 :ARG1 工作; 工作; include-91 :ARG1 工作 ... (45 more)
  you have, the gold does not: 须-01 :ARG1 None; None; None :op1 运用-01; 运用-01 :ARG1 None; None; None :mod 剩下; 运用-01 :purpose None; None; None :ARG1 None; None; None :ARG0 设计师; None :ARG1 None; None; None :mod 准备 ... (28 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 选出-01 :ARG1 冠军; 冠军; 冠军 :mod 本季; 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列; 系列 :mod 其 ... (3 more)
  you have, the gold does not: 选出-01 :ARG1 None; None; None :mod 本季; 选出-01 :manner 点出-01; 点出-01 :ARG1 None; None; None :topic None; None; None :possessor 设计师; 设计师; 选出-01 :temporal None; None
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 本集; 本集; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; and :op2 回顾-01; 所有; 设计师 :part implicit-argument ... (15 more)
  you have, the gold does not: None; None :op1 identity-91; identity-91 :ARG1 None; None; None :mod 本; 回顾-01 :ARG1 None; None; None :ord None; None; None :value 11; None :unit None; None :value 11; None :unit None; None :op2 回顾-01 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (author :full-affirmative 进行-04(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 取代-01(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 提供-01(s5)) ... (345 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (root :contained date-entity(s1)); (首播-01(s1) :overlap identity-91(s1)); (document-creation-time :before 进行-01(s2)); (进行-01(s2) :overlap 有别-01(s2)); (进行-01(s2) :overlap identity-91(s2)); (author :full-affirmative 进行-01(s2)); (document-creation-time :before 担任-01(s3)); (担任-01(s3) :overlap s3identity-91(s3)); (设计师(s3) :same-entity 设计师(s4)); (magazine(s3) :same-entity magazine(s5)); (设计师(s5) :subset-of 设计师(s4)); (来到-01(s7) :overlap 分为-01(s7)); (须-01(s8) :overlap 作为-01(s8)); (须-01(s8) :unspecified 作为-01(s8)); (document-creation-time :before 获得-01(s9)); (获得-01(s9) :overlap have-91(s9)); (author :full-affirmative 获得-01(s9)); (设计师(s8) :same-entity 设计师(s9)); (document-creation-time :before 采用-01(s10)); (采用-01(s10) :overlap 须-01(s10)); (采用-01(s10) :overlap 包含-01(s10)); (须-01(s10) :unspecified 设计-01(s10)); (document-creation-time :before 获得-01(s11)); (author :full-affirmative 获得-01(s11)); (设计师(s10) :same-entity 设计师(s11)); (author :full-affirmative 须-01(s12)); (document-creation-time :before 穿-01(s13)) ... (48 more)

## Practice document 3 (zh-t0013)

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
    :ARG1 (s1e / 地震
        :mod 逆冲
        :aspect performance)
    :place (s1r / 近海
        :part-of (s1c / county
            :name (s1n / name :op1 "花莲" :op2 "县")
            :part-of (s1g / region
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod 上午 :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2s / 显示-01
    :ARG0 (s2z / 资料
        :mod 观测
        :possessor (s2g / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2q / 震中)
            :ARG1 (s2b / and
                :op1 (s2j / angle-quantity :quant 23.77 :unit 度 :mod 北纬)
                :op2 (s2k / angle-quantity :quant 121.66 :unit 度 :mod 东经))
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2m / 震级
                :mod 里氏
                :possessor (s2e / 地震 :aspect performance))
            :ARG1 (s2v / numerical-quantity :quant 7.2 :unit 级 :mod ML)
            :aspect performance)
        :op3 (s2h / identity-91
            :ARG1 (s2t / 深度 :mod 震源 :possessor s2e)
            :ARG2 (s2r / distance-quantity :quant 15.5 :unit 千米)
            :aspect state)
        :op4 (s2o / 观测-01
            :ARG0 (s2i / implicit-argument)
            :ARG1 (s2l / and
                :op1 (s2f / 烈度 :quant 6 :mod 强 :mod 最大)
                :op2 (s2u / 烈度 :quant 8 :unit 度 :mod 麦加利))
            :place (s2p / human-settlement
                :name (s2pn / name :op1 "和平")
                :part-of (s2x / human-settlement
                    :name (s2xn / name :op1 "秀林")
                    :part-of (s2y / county
                        :name (s2yn / name :op1 "花莲" :op2 "县"))))
            :mod 并
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3p / 发布-01
    :ARG0 (s3t / region :mod 全 :name (s3n / name :op1 "台"))
    :ARG1 (s3w / 警报 :quant 2 :unit 则 :mod 国家 :mod 级)
    :mod 共
    :mod 分别
    :temporal (s3q / 期间 :op1 (s3e / 地震 :aspect performance))
    :temporal (and
        :op1 (s3d1 / date-entity :dayperiod 上午 :time "07:58:18")
        :op2 (s3d2 / date-entity :time "07:58:24"))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4a / 造成-01
        :ARG0 (s4e / 地震 :mod 该 :mod 次 :aspect performance)
        :ARG1 (s4l / and
            :op1 (s4v1 / 罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4v2 / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4v3 / 留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
            :op4 (s4v4 / 失联-00 :ARG1 (s4p4 / 人 :quant 2) :aspect performance)
            :op5 (s4v5 / 倒塌-01 :ARG0 (s4h / 房屋 :quant 多 :unit 栋) :aspect performance)
            :op6 (s4v6 / 受到-01
                :ARG0 (s4j / 基建
                    :quant 许多
                    :example (and :op1 道路 :op2 桥梁 :op3 (流水线 :mod 维生) :op4 学校 :op5 等))
                :ARG1 (s4v7 / 损毁-01 :ARG1 s4j :extent (程度 :mod 不同) :aspect performance)
                :aspect performance))
        :temporal (截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
        :place (s4t / region :mod 全 :name (s4n / name :op1 "台"))
        :aspect performance)
    :op2 (s4hm / have-mod-91
        :ARG1 (s4g / 灾情 :mod (s4o / 东部 :part-of (s4tw / region :name (s4tn / name :op1 "台湾"))))
        :ARG2 (s4lp / 严重 :degree intensifier)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5t / 停驶-00
        :theme (s5x / and
            :op1 (s5rl / railway-line :name (s5n / name :op1 "北回线") :mod 台铁)
            :op2 (s5gr / 高铁)
            :op3 (s5sy / 系统 :mod 捷运 :mod 各))
        :mod 全面
        :mod 一度
        :reason (s5a / 适逢-01
            :ARG0 (s5f / 发生-01
                :ARG1 (s5e / 地震 :aspect performance)
                :aspect performance)
            :ARG1 (s5g / 时段 :mod 高峰 :mod 通勤)
            :aspect state)
        :aspect performance)
    :op2 (s5b / 启动-01
        :ARG0 (s5h / 业者 :quant 多家 :mod 客运 :mod 后续)
        :ARG1 (s5j / 接驳-01
            :ARG1 (s5p / 人潮 :mod 通勤)
            :mod 临时
            :purpose (s5k / 疏运-00 :ARG1 s5p)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :cause (s6i / 影响-01
        :ARG0 (s6e / 地震 :aspect performance)
        :ARG1 s6a
        :aspect performance)
    :mod 均
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7p / 发生-01
        :ARG1 (s7e / 地震
            :quant 7
            :unit 次
            :ARG1-of (达到-01 :ARG1 (规模 :quant 7.0 :mod 以上))
            :aspect habitual)
        :place (s7t / region :name (s7tn / name :op1 "台湾"))
        :mod 共
        :temporal (s7j / 间 :mod 过去 :op1 (temporal-quantity :quant 50 :unit 年))
        :aspect habitual)
    :op2 (s7i / identity-91
        :ARG1 (s7e1 / 地震
            :mod 最近
            :quant 1
            :unit 次
            :ARG1-of (达到-01 :ARG1 (震级 :quant 7.0 :mod 以上))
            :aspect performance)
        :ARG2 (s7e2 / 地震
            :mod 恒春
            :temporal (s7d / date-entity :year 2006)
            :aspect performance)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8t / 争议)

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9a / 贴出-01
        :ARG0 (s9f / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :mod (s9pp / political-party :name (s9pn / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (have-org-role-91
                :ARG2 (s9cy / county :name (s9cn / name :op1 "花莲" :op2 "县"))
                :ARG3 (委员 :mod 立法)))
        :ARG1 (s9st / 状况 :mod 灾情 :mod 自家)
        :ARG2 (s9fb / product :name (s9fn / name :op1 "Facebook"))
        :temporal (s9dt / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sc / 散落-01
        :ARG0 (s9wu / 物品 :mod 屋中)
        :ARG1 (s9de / 地 :quant 1)
        :aspect performance)
    :op3 (s9ex / 外宿-00
        :ARG0 s9f
        :companion (s9w / individual-person
            :name (s9wn / name :op1 "徐榛蔚")
            :ARG1-of (have-rel-role-91 :ARG2 s9f :ARG4 妻子)
            :ARG1-of (have-org-role-91
                :ARG2 (s9cc / county :name (s9cn2 / name :op1 "花莲" :op2 "县"))
                :ARG3 县长))
        :mod 只好
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10b / 批评-01
        :ARG0 (s10n / 网友 :quant 大批)
        :ARG1 (s10l / and
            :op1 (s10g / 收礼-00
                :ARG0 (s10f / individual-person
                    :name (s10fn / name :op1 "傅崐萁")
                    :refer-person 3rd
                    :refer-number singular)
                :mod 手软
                :aspect performance)
            :op2 (s10id / identity-91
                :ARG1 (s10i / implicit-argument)
                :ARG2 (民脂民膏 :mod 都)
                :aspect state)
            :mod 等)
        :temporal (后 :op1 (s10p / 发布-01
            :ARG1 (s10v / 视频)
            :aspect performance))
        :aspect performance)
    :op2 (s10m / 移除-00
        :ARG0 s10f
        :ARG1 s10v
        :mod 随后
        :aspect performance)
    :op3 (s10r / 表示-01
        :ARG0 s10f
        :ARG1 (s10z / and
            :op1 (s10o / 须-01
                :ARG0 (s10we / individual-person :refer-person 1st :refer-number plural)
                :ARG1 (s10x / 惜福-00 :ARG0 s10we :aspect state)
                :aspect state)
            :op2 (have-condition-91
                :ARG1 (s10y / 息灾-00 :ARG0 s10we :aspect performance)
                :ARG2 s10x)
            :op3 (have-condition-91
                :ARG1 (s10w / 祸延-00 :ARG1 (s10ch / 子孙) :mod 都 :aspect performance)
                :ARG2 (s10k / 造-01 :ARG0 s10we :ARG1 (口业 :mod 任何) :aspect performance)))
        :temporal (时 :op1 (s10q / 接受-01
            :ARG0 s10f
            :ARG1 (s10a / 访问-01 :ARG0 (s10mm / 媒体))
            :temporal (s10d / date-entity :day 6)
            :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11e / and
        :op1 (s11w / individual-person
            :name (s11wn / name :op1 "张维倩")
            :ARG1-of (have-org-role-91
                :ARG2 (s11pt / political-party :name (s11pn / name :op1 "民主" :op2 "进步" :op3 "党"))
                :ARG3 (总召 :mod 党团)))
        :op2 (s11y / 议员
            :quant 28
            :unit 位
            :mod 等
            :part-of (s11c / government-organization
                :name (s11cn / name :op1 "新北市" :op2 "议会"))))
    :ARG1 (s11u / and
        :op1 (s11j / 捐出-01
            :ARG0 s11e
            :ARG1 (s11m / 薪资 :quant 2000 :unit 元)
            :mod 每
            :aspect performance)
        :op2 (s11id / identity-91
            :ARG1 (s11q / 捐款 :mod 共)
            :ARG2 (monetary-quantity :quant 5.6 :unit 万元)
            :aspect state))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12p / 进行-01
        :ARG0 (s12and / and
            :op1 (s12zk / individual-person
                :name (s12zn / name :op1 "张启楷")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12tw / political-party :name (s12twn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (委员 :mod 立法)))
            :op2 (s12w / individual-person
                :name (s12wn / name :op1 "王如意")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12go / government-organization :name (s12gn / name :op1 "国会" :op2 "办公室"))
                    :ARG3 主任)))
        :ARG1 (s12d / 对比-00
            :ARG0 s12w
            :ARG1 (s12c / 捐-01
                :ARG0 (s12jz / 职员
                    :mod 全体
                    :possessor (s12jy / government-organization
                        :name (s12jn / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12sa / 薪资 :quant 1 :unit 日 :mod 所得)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s12z / 称-02
        :ARG0 s12zk
        :ARG1 (s12h / have-mod-91
            :ARG1 (s12am / 金额 :quant 5.6 :unit 万元)
            :ARG2 (s12lp / 离谱 :degree intensifier)
            :aspect state)
        :aspect performance)
    :op3 (s12q / 质疑-01
        :ARG0 (s12g / 公众)
        :ARG1 (s12fy / 发言 :possessor s12zk)
        :ARG2 (s12ls / 勒索 :mod 道德)
        :mod 广受
        :temporal (s12ht / 其后)
        :aspect performance)
    :op4 (s12ref / 引用-01
        :ARG0 (s12n / 网民 :mod 更)
        :ARG1 (s12yy / 言论
            :possessor (s12k / individual-person
                :name (s12kn / name :op1 "柯文哲")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12tp / political-party :name (s12tpn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (主席 :mod 党)))
            :temporal 过往
            :temporal (任内 :op1 (市长 :mod 台北))
            :topic (s12qu / 讨厌-01
                :ARG0 s12k
                :ARG1 (s12ec / 捐-01
                    :ARG0 s12k
                    :ARG1 (s12ss / 薪水 :quant 1 :unit 个月)
                    :temporal (s12ye / 遇到-01
                        :ARG0 s12k
                        :ARG1 (灾难 :example (and :op1 地震 :op2 等)))
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op5 (s12y / 批评-01
        :ARG0 s12n
        :ARG1 s12yy
        :aspect performance)
    :op6 (s12ob / 贪污-01
        :ARG0 s12k
        :polarity -
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person :name (s13zn / name :op1 "张启楷"))
    :ARG1 (s13a / and
        :op1 (s13id / identity-91
            :ARG1 (s13b / 捐-01
                :ARG0 (s13r / 人 :mod 每个)
                :ARG1 (s13m / 多少)
                :aspect performance)
            :ARG2 (s13xy / 心意 :quant 1 :unit 份)
            :aspect state)
        :op2 (s13pb / 问题 :mod 多少 :polarity -)
        :op3 (s13cc / have-concessive-condition-91
            :ARG1 (s13hm / have-mod-91
                :ARG1 (s13u / person :refer-person incl :refer-number plural :mod 台湾)
                :ARG2 (s13yx / 一心)
                :aspect state)
            :ARG2 (and :op1 (s13wu / 物质) :op2 (s13js / 精神))))
    :temporal (s13jy / 节骨眼 :mod 救灾 :mod 这)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (document-creation-time :before s2s)
               (document-creation-time :before s3p)
               (document-creation-time :before s4a)
               (document-creation-time :before s5t)
               (document-creation-time :before s6c)
               (document-creation-time :before s7p)
               (document-creation-time :before s9a)
               (document-creation-time :before s10b)
               (document-creation-time :before s11a)
               (document-creation-time :before s12p)
               (document-creation-time :before s13c)
               (root :contained s1d)
               (s1d :overlap s1f)
               (s1f :overlap s1e)
               (s1f :overlap s2s)
               (s2s :overlap s2w)
               (s2s :overlap s2d)
               (s2s :overlap s2e)
               (s2s :overlap s2h)
               (s2s :overlap s2o)
               (s1f :overlap s3p)
               (s3p :overlap s3e)
               (s3d1 :overlap s3p)
               (s3d2 :overlap s3p)
               (root :contained s4d)
               (s4d :overlap s4a)
               (s4a :overlap s4e)
               (s4a :overlap s4v1)
               (s4a :overlap s4v2)
               (s4a :overlap s4v3)
               (s4a :overlap s4v4)
               (s4a :overlap s4v5)
               (s4a :overlap s4v6)
               (s4v6 :overlap s4v7)
               (s4a :overlap s4hm)
               (s5t :overlap s5a)
               (s5a :overlap s5f)
               (s5f :overlap s5e)
               (s5t :after s5b)
               (s5b :overlap s5j)
               (s5j :overlap s5k)
               (s6c :overlap s6i)
               (s6i :overlap s6e)
               (s7p :overlap s7e)
               (s7p :overlap s7i)
               (s7i :overlap s7e1)
               (s7i :overlap s7e2)
               (root :contained s7d)
               (s7d :overlap s7e2)
               (s9d :overlap s9a)
               (s9a :overlap s9sc)
               (s9a :overlap s9ex)
               (s10b :overlap s10g)
               (s10b :overlap s10p)
               (s10b :overlap s10m)
               (s10b :overlap s10r)
               (s10r :overlap s10q)
               (s10q :overlap s10a)
               (s10d :overlap s10q)
               (s10r :overlap s10o)
               (s10r :overlap s10x)
               (s10r :overlap s10y)
               (s10r :overlap s10w)
               (s10r :overlap s10k)
               (s11d :overlap s11a)
               (s11a :overlap s11j)
               (s11a :overlap s11id)
               (s12p :overlap s12d)
               (s12d :overlap s12c)
               (s12p :overlap s12z)
               (s12z :overlap s12h)
               (s12z :overlap s12q)
               (s12z :overlap s12ref)
               (s12ref :overlap s12y)
               (s12ref :overlap s12ob)
               (s12ref :overlap s12qu)
               (s12qu :overlap s12ec)
               (s12ec :overlap s12ye)
               (s13c :overlap s13b)
               (s13c :overlap s13id)
               (s13c :overlap s13hm)
               (s13c :overlap s13cc))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1e)
            (author :full-affirmative s2s)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s2o)
            (author :full-affirmative s3p)
            (author :full-affirmative s3e)
            (author :full-affirmative s4a)
            (author :full-affirmative s4e)
            (author :full-affirmative s4v1)
            (author :full-affirmative s4v2)
            (author :full-affirmative s4v3)
            (author :full-affirmative s4v4)
            (author :full-affirmative s4v5)
            (author :full-affirmative s4v6)
            (author :full-affirmative s4v7)
            (author :full-affirmative s5t)
            (author :full-affirmative s5f)
            (author :full-affirmative s5e)
            (author :full-affirmative s5a)
            (author :full-affirmative s5b)
            (author :full-affirmative s5j)
            (author :full-affirmative s5k)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-affirmative s6e)
            (author :full-affirmative s7p)
            (author :full-affirmative s7e)
            (author :full-affirmative s7e1)
            (author :full-affirmative s7e2)
            (author :full-affirmative s9a)
            (author :full-affirmative s9sc)
            (author :full-affirmative s9ex)
            (author :full-affirmative s10b)
            (author :full-affirmative s10g)
            (author :full-affirmative s10p)
            (author :full-affirmative s10m)
            (author :full-affirmative s10r)
            (author :full-affirmative s10q)
            (author :full-affirmative s10a)
            (author :full-affirmative s10o)
            (author :full-affirmative s10x)
            (author :full-affirmative s10y)
            (author :full-affirmative s10w)
            (author :full-affirmative s10k)
            (s10o :unspecified s10x)
            (author :full-affirmative s11a)
            (author :full-affirmative s11j)
            (author :full-affirmative s12p)
            (author :full-affirmative s12d)
            (author :full-affirmative s12c)
            (author :full-affirmative s12z)
            (author :full-affirmative s12q)
            (author :full-affirmative s12ref)
            (author :full-affirmative s12y)
            (author :full-affirmative s12ec)
            (author :full-affirmative s12ye)
            (author :full-affirmative s12qu)
            (author :full-negative s12ob)
            (author :full-affirmative s13c)
            (author :full-affirmative s13b))
    :coref ((s1e :same-event s2e)
            (s2e :same-event s3e)
            (s3e :same-event s4e)
            (s4e :same-event s5e)
            (s5e :same-event s6e)
            (s1c :same-entity s9cy)
            (s1g :same-entity s3t)
            (s3t :same-entity s4t)
            (s9f :same-entity s10f)
            (s12zk :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1e / 发生-01
    :ARG0 (s1q / earthquake
        :mod 逆冲
        :place (s1o / 近海
            :mod (s1c / county
                :name (s1n / name :op1 "花莲")
                :mod 县
                :part-of (s1r / region
                    :name (s1n2 / name :op1 "台湾")))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod 上午 :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2s / 显示-01
    :ARG0 (s2z / 资料
        :possessor (s2o / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署"))
        :ARG1-of (s2v / 观测-01
            :ARG0 s2o
            :aspect performance))
    :ARG1 (s2a / and
        :op1 (s2p / 位于-01
            :ARG0 (s2c / 震中)
            :ARG1 (s2l / and
                :op1 (北纬 :quant 23.77 :unit 度)
                :op2 (东经 :quant 121.66 :unit 度))
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2m / 震级
                :mod 里氏
                :possessor (s2e / earthquake))
            :ARG1 (s2g / seismic-quantity :quant 7.2 :scale ML)
            :aspect state)
        :op3 (s2h / identity-91
            :ARG1 (s2dp / 深度 :mod 震源)
            :ARG2 (s2k / distance-quantity :quant 15.5 :unit 千米)
            :aspect state)
        :op4 (s2b / 观测-01
            :ARG0 s2o
            :place (s2vl / 村
                :name (s2vn / name :op1 "和平")
                :part-of (s2x / 乡
                    :name (s2xn / name :op1 "秀林")
                    :part-of (s2y / county
                        :name (s2yn / name :op1 "花莲")
                        :mod 县)))
            :ARG1 (s2i / and
                :op1 (s2i1 / 烈度 :quant 6 :unit 强 :mod 最大 :part-of (s2cs / 分级 :mod 地震))
                :op2 (s2i2 / 烈度 :quant 8 :unit 度 :part-of (s2mt / 表 :mod 麦加利 :mod 地震)))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3t / region
        :name (s3n / name :op1 "台")
        :mod 全)
    :ARG1 (s3w / 警报 :quant 2 :unit 则 :mod (s3g / 级 :mod 国家))
    :temporal (s3e / 期间 :op1 (s3q / earthquake))
    :temporal (s3d / and
        :op1 (s3d1 / date-entity :dayperiod 上午 :time "07:58:18")
        :op2 (s3d2 / date-entity :dayperiod 上午 :time "07:58:24"))
    :mod 共
    :mod 分别
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / 造成-01
    :ARG0 (s4q / earthquake)
    :place (s4l / region
        :name (s4ln / name :op1 "台")
        :mod 全)
    :ARG1 (s4a / and
        :op1 (s4rm / 罹难-01 :ARG0 (person :quant 17) :aspect performance)
        :op2 (s4sh / 受伤-01 :ARG0 (person :quant 1155) :aspect performance)
        :op3 (s4lf / 留置-01 :ARG1 (person :quant 37) :aspect performance)
        :op4 (s4sl / 失联-00 :theme (person :quant 2) :aspect performance)
        :op5 (or
            :op1 (s4dt / 倒塌-01 :ARG0 (s4h / 房屋 :quant 多 :unit 栋) :aspect performance)
            :op2 (s4bd / 半倒-00 :ARG0 s4h :aspect performance))
        :op6 (s4sz / 受到-01
            :ARG0 (s4j / 基建 :quant 许多 :example (and :op1 道路 :op2 桥梁 :op3 流水线 :op4 学校 :op5 等))
            :ARG1 (s4sh2 / 损毁-01 :ARG1 s4j :mod 不同程度 :aspect performance)
            :aspect performance)
        :op7 (s4md / have-mod-91
            :ARG1 (灾情 :mod (东部 :part-of (s4r / region :name (s4rn / name :op1 "台湾"))))
            :ARG2 严重
            :degree intensifier
            :aspect state))
    :temporal (s4x / 截至 :op1 (s4dd / date-entity :year 2024 :month 4 :day 13 :time "11:45:00"))
    :aspect performance)

# ::snt 5
# sentence level graph:
(consecutive
    :op1 (s5t / 停驶-00
        :ARG1 (and
            :op1 (s5rl / railway-line :name (s5n / name :op1 "台铁" :op2 "北回线"))
            :op2 高铁
            :op3 (s5sys / 系统 :mod 捷运 :mod 各))
        :mod 一度
        :mod 全面
        :reason (s5sh / 适逢-00
            :ARG1 (s5sd / 时段 :mod 通勤 :mod 高峰)
            :temporal (时 :op1 (s5fs / 发生-01 :ARG0 (s5q / earthquake)))
            :aspect performance)
        :aspect performance)
    :op2 (s5b / 启动-01
        :ARG0 (业者 :quant 多家 :mod 客运)
        :mod 后续
        :ARG1 (and
            :op1 (s5jb / 接驳-01 :mod 临时 :aspect performance)
            :op2 (s5sy / 疏运-00 :theme (人潮 :mod 通勤) :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod 均
    :cause (s6q / earthquake)
    :aspect performance)

# ::snt 7
# sentence level graph:
(and
    :op1 (s7f / 发生-01
        :ARG0 (s7q / earthquake
            :quant 7
            :unit 次
            :ARG1-of (达-01 :ARG0 (s7gm / 规模) :ARG1 (at-least :op1 7.0)))
        :ARG1 (s7r / region :name (s7rn / name :op1 "台湾"))
        :temporal (过去 :duration (temporal-quantity :quant 50 :unit 年))
        :mod 共
        :aspect habitual)
    :op2 (s7i / identity-91
        :ARG1 (s7lq / earthquake
            :quant 1
            :unit 次
            :mod 最近
            :ARG1-of (达-01 :ARG0 (s7gg / 震级) :ARG1 (at-least :op1 7.0)))
        :ARG2 (s7e / earthquake
            :name (s7en / name :op1 "恒春")
            :temporal (s7y / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议-00 :aspect state)

# ::snt 9
# sentence level graph:
(consecutive
    :op1 (s9e / 贴出-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (have-org-role-91
                :ARG2 (s9o / political-party
                    :name (s9on / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9l / 立法委员 :mod 花莲 :mod 县)))
        :ARG1 (s9st / 状况 :mod 灾情 :mod 自家)
        :ARG2 (s9f / product :name (s9fn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-01
        :ARG0 (物品 :place (屋 :mod 中))
        :ARG1 (地 :quant 一)
        :aspect state)
    :op3 (s9w / 外宿-00
        :ARG0 s9p
        :mod 只好
        :companion (s9x / individual-person
            :name (s9xn / name :op1 "徐榛蔚")
            :ARG1-of (have-rel-role-91 :ARG2 s9p :ARG4 妻子)
            :ARG1-of (have-org-role-91
                :ARG2 (s9cy / county
                    :name (s9cn / name :op1 "花莲")
                    :mod 县)
                :ARG3 县长))
        :aspect performance))

# ::snt 10
# sentence level graph:
(consecutive
    :op1 (s10z / 遭-01
        :ARG0 (s10v / 视频)
        :ARG1 (s10b / 批评-01
            :ARG0 (网友 :quant 大批)
            :ARG1 (and
                :op1 (收礼-00
                    :ARG0 (s10p / individual-person :name (s10n / name :op1 "傅崐萁"))
                    :mod 收到手软
                    :aspect performance)
                :op2 民脂民膏
                :op3 等)
            :aspect performance)
        :temporal (后 :op1 (s10f / 发布-01 :ARG1 s10v :aspect performance))
        :aspect performance)
    :op2 (s10r / 移除-00 :ARG0 s10p :ARG1 s10v :mod 随后 :aspect performance)
    :op3 (s10y / 表示-01
        :ARG0 s10p
        :ARG1 (and
            :op1 (s10x / 须-01
                :ARG0 (s10we / individual-person :refer-person 1st :refer-number plural)
                :ARG1 (s10jf / 惜福-00
                    :ARG0 s10we
                    :purpose (s10xf / 息灾-00 :ARG0 s10we)
                    :aspect performance)
                :temporal (以来 :op1 自古)
                :aspect state)
            :op2 (have-condition-91
                :ARG1 (s10yw / 祸延-00 :ARG1 (子孙) :mod 都 :aspect performance)
                :ARG2 (s10zao / 造-00 :ARG0 s10we :ARG1 (口业 :mod 任何) :aspect performance)
                :aspect state))
        :temporal (时 :op1 (s10j / 接受-01
            :ARG0 s10p
            :ARG1 (s10fang / 访问-01 :ARG0 (媒体) :ARG1 s10p :aspect performance)
            :temporal (s10d / date-entity :day 6)
            :aspect performance))
        :mod 并
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (and
        :op1 (s11p / individual-person
            :name (s11n / name :op1 "张维倩")
            :ARG1-of (have-org-role-91
                :ARG2 (s11pp / political-party
                    :name (s11pn / name :op1 "民主" :op2 "进步" :op3 "党")
                    :mod 党团)
                :ARG3 总召))
        :op2 (s11m / 议员 :quant 28 :unit 位
            :part-of (s11g / government-organization
                :name (s11gn / name :op1 "新北市" :op2 "议会"))))
    :ARG1 (and
        :op1 (s11j1 / 捐出-01
            :ARG0 (s11r / 人 :mod 每)
            :ARG1 (s11w / monetary-quantity :quant 2000 :unit 元 :mod 薪资)
            :aspect performance)
        :op2 (s11j2 / 捐出-01
            :ARG1 (s11t / monetary-quantity :quant 5.6 :unit 万元)
            :mod 共
            :aspect performance))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(and
    :op1 (s12jx / 进行-01
        :ARG0 (and
            :op1 (s12z / individual-person
                :name (s12zn / name :op1 "张启楷")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12pp / political-party
                        :name (s12ppn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 立法委员))
            :op2 (s12w / individual-person
                :name (s12wn / name :op1 "王如意")
                :ARG1-of (have-org-role-91
                    :ARG2 (s12ob / 办公室 :mod 国会)
                    :ARG3 主任)))
        :ARG1 (s12db / 对比-01
            :ARG1 (s12jb / 捐-01
                :ARG0 (s12ct / 职员 :mod 全体
                    :part-of (s12g / government-organization
                        :name (s12gn / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12sl / 所得 :mod 一日 :mod 薪资)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s12ch / 称-02
        :ARG0 s12z
        :ARG1 (have-mod-91
            :ARG1 (s12jm / 金额 :mod (s12mq / monetary-quantity :quant 5.6 :unit 万元))
            :ARG2 离谱
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op3 (s12zy / 质疑-01
        :ARG0 (s12gg / 公众)
        :ARG1 (identity-91
            :ARG1 (s12fy / 发言-00 :ARG0 s12z :aspect performance)
            :ARG2 (s12bl / 勒索-00 :mod 道德 :aspect performance)
            :aspect state)
        :mod 广受
        :aspect performance)
    :op4 (s12yy / 引用-01
        :ARG0 (s12wm / 网民 :mod 更有)
        :ARG1 (s12yl / 言论
            :possessor (s12k / individual-person
                :name (s12kn / name :op1 "柯文哲")
                :ARG1-of (have-org-role-91 :ARG2 s12pp :ARG3 主席))
            :mod 过往
            :temporal (任内 :mod 台北市长))
        :purpose (s12pl / 批评-01
            :ARG0 s12wm
            :ARG1 (s12tm / 讨厌-01
                :ARG0 s12k
                :ARG1 (s12jbb / 捐-01
                    :ARG0 s12k
                    :ARG1 (s12yt / 薪水 :quant 1 :unit 个月)
                    :aspect performance)
                :mod 最
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op5 (s12tw / 贪污-01 :ARG0 s12k :polarity - :aspect performance)
    :op6 (s12you / 有-01 :ARG0 s12k :ARG1 (钱 :quant 多) :mode interrogative :aspect state))

# ::snt 13
# sentence level graph:
(s13ch / 称-02
    :ARG0 (s13p / individual-person :name (s13pn / name :op1 "张启楷"))
    :ARG1 (and
        :op1 (s13id / identity-91
            :ARG1 (s13jz / 捐-01
                :ARG0 (人 :mod 每个)
                :ARG1 (s13dd / 多少))
            :ARG2 (s13xy / 心意 :quant 1 :unit 份)
            :mod 都
            :aspect state)
        :op2 (s13wt / 问题 :mod 多少 :polarity -)
        :op3 (s13hm / have-mod-91
            :ARG1 (person :refer-person incl :refer-number plural
                :place (s13rg / region :name (s13rn / name :op1 "台湾")))
            :ARG2 一心
            :mod 大家
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1d :overlap s1e)
               (root :contained s1d)
               (s1e :before s2s)
               (s2s :overlap s2p)
               (s2s :overlap s2d)
               (s2s :overlap s2h)
               (s2s :overlap s2b)
               (s2s :overlap s2v)
               (s1e :before s3f)
               (s3f :overlap s3e)
               (s1e :before s4c)
               (s4dd :overlap s4c)
               (root :contained s4dd)
               (s4c :overlap s4rm)
               (s4c :overlap s4sh)
               (s4c :overlap s4lf)
               (s4c :overlap s4sl)
               (s4c :overlap s4dt)
               (s4c :overlap s4bd)
               (s4c :overlap s4sz)
               (s4c :overlap s4sh2)
               (s4c :overlap s4md)
               (s4c :before s5t)
               (s5t :overlap s5sh)
               (s5sh :overlap s5fs)
               (s5t :before s5b)
               (s5b :overlap s5jb)
               (s5b :overlap s5sy)
               (s5t :before s6f)
               (s6f :before s7f)
               (s7f :overlap s7i)
               (document-creation-time :overlap s8z)
               (s7f :before s9e)
               (s9e :before s9s)
               (s9e :before s9w)
               (s9s :overlap s9w)
               (s9e :before s10z)
               (s10z :overlap s10f)
               (s10z :before s10r)
               (s10r :before s10y)
               (s10y :overlap s10j)
               (s10y :overlap s10x)
               (s10x :overlap s10jf)
               (s10y :overlap s10yw)
               (s10y :overlap s10zao)
               (s10y :overlap s10d)
               (s10z :before s11x)
               (root :contained s11d)
               (s11d :overlap s11x)
               (s11x :overlap s11j1)
               (s11x :overlap s11j2)
               (s11x :before s12jx)
               (s12jx :overlap s12db)
               (s12jx :overlap s12ch)
               (s12jx :overlap s12zy)
               (s12jx :overlap s12yy)
               (s12yy :overlap s12pl)
               (s12pl :overlap s12tm)
               (s12tm :overlap s12jbb)
               (s12jx :overlap s12tw)
               (s12jx :overlap s12you)
               (s12jx :before s13ch)
               (s13ch :overlap s13id)
               (s13ch :overlap s13hm))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s2s)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s5t)
            (author :full-affirmative s6f)
            (author :full-affirmative s7f)
            (author :full-affirmative s8z)
            (author :full-affirmative s9e)
            (author :full-affirmative s10z)
            (author :full-affirmative s10y)
            (author :full-affirmative s10j)
            (author :full-affirmative s10x)
            (s10x :unspecified s10jf)
            (author :full-affirmative s11x)
            (author :full-affirmative s12jx)
            (author :full-affirmative s12ch)
            (author :full-negative s12tw)
            (author :full-affirmative s13ch))
    :coref ((s1q :same-event s2e)
            (s1q :same-event s3q)
            (s1q :same-event s4q)
            (s1q :same-event s5q)
            (s1q :same-event s6q)
            (s1c :same-entity s2y)
            (s1r :same-entity s7r)
            (s3t :same-entity s4l)
            (s9p :same-entity s10p)
            (s12z :same-entity s13p)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 地震 :aspect performance; name :op1 "花莲"; name :op2 "县"; region :part county; region; region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; 度; location :quant 23.77 ... (57 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 angle-quantity; angle-quantity; angle-quantity :quant 23.77; angle-quantity :unit 度; angle-quantity :mod 北纬; and :op2 angle-quantity; angle-quantity; angle-quantity :quant 121.66; angle-quantity :unit 度 ... (37 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: name :op1 "全"; name :op2 "台"; 则; 警报 :mod 国家级; 国家级; 发布-01 :time and; and; and :op1 date-entity; date-entity :time h7m58s18; h7m58s18; and :op2 date-entity; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: region :mod 全; name :op1 "台"; 警报 :mod 国家; 警报 :mod 级; 发布-01 :mod 共; 发布-01 :mod 分别; 地震 :aspect performance; 发布-01 :temporal None; None; None :op1 date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:18"; None :op2 date-entity; date-entity :time "07:58:24"
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; and :op2 受伤-01; 受伤-01 :ARG1 人; and :op3 留置-01; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance ... (39 more)
  you have, the gold does not: s4and; s4and :op1 造成-01; 地震 :mod 该; 地震 :mod 次; 地震 :aspect performance; 造成-01 :ARG1 s4and; s4and; s4and :op1 罹难-01; 罹难-01 :ARG0 人; s4and :op2 受伤-01; 受伤-01 :ARG0 人; s4and :op3 留置-01; s4and :op4 失联-00; 失联-00 ... (41 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; name :op1 "台铁"; name :op2 "北回线"; 捷运; 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 全面; 停驶-01 :mod 一度; 一度; and :op2 启动-01 ... (24 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :theme and; name :op1 "北回线"; railway-line :mod 台铁; 停驶-00 :mod 全面; 停驶-00 :mod 一度; 停驶-00 :reason 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :ARG1 地震; 地震 :aspect performance; 发生-01 :aspect performance; 时段 :mod 通勤 ... (9 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 均
  you have, the gold does not: 地震 :aspect performance; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :aspect performance; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7; 发生-01 :temporal 过去50年间; 过去50年间; 最近 ... (14 more)
  you have, the gold does not: 地震 :quant 7; None :ARG1 地震; None; None :ARG1 None; None; None :quant 7.0; None :mod 以上; None :ARG1 None; None; None :quant 7.0; None :mod 以上; 地震 :aspect habitual; 发生-01 :mod 共; 发生-01 :temporal 间 ... (15 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state; 灾情; 贴出-01 :place platform ... (27 more)
  you have, the gold does not: individual-person :mod political-party; name :op1 "中国"; name :op2 "国民党"; None :ARG1 individual-person; None; None :ARG2 county; name :op2 "县"; None :ARG3 None; None; None :mod 立法; None :ARG1 individual-person; None :ARG2 county; county; county :name name ... (26 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; identity-91 :ARG2 民脂民膏; 民脂民膏; identity-91 :mod 都; 都; 批评-01 :temporal 后 ... (54 more)
  you have, the gold does not: 网友 :quant 大批; and :op1 收礼-00; 收礼-00; 收礼-00 :ARG0 individual-person; individual-person :refer-number singular; 收礼-00 :mod 手软; 收礼-00 :aspect performance; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :ARG2 None; None; None :mod 都; identity-91 :aspect state; and :mod 等 ... (42 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91 :ARG1 总召; 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会" ... (16 more)
  you have, the gold does not: 宣布-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; None :ARG1 individual-person; None; None :ARG2 political-party; None :ARG3 None; None; None :mod 党团; and :op2 议员; 议员 :unit 位; 议员 :mod 等 ... (23 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and; and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person ... (86 more)
  you have, the gold does not: s12andx; s12andx :op1 进行-01; 进行-01 :ARG0 s12andx; s12andx; s12andx :op1 individual-person; None :ARG1 individual-person; None; None :ARG2 political-party; political-party; political-party :name name; None :ARG3 None; None; None :mod 立法; None :ARG1 individual-person ... (72 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; 本人; 称-02 :ARG1 and; and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个 ... (17 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; 称-02 :ARG1 s13and; s13and; s13and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 捐-01 :aspect performance; identity-91 :ARG2 心意; identity-91 :aspect state ... (19 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 停驶-01(s5)) ... (55 more)
  you have, the gold does not: (root :contained date-entity(s1)); (发生-01(s1) :overlap 地震(s1)); (author :full-affirmative 地震(s1)); (发生-01(s1) :overlap 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap 地震(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative 地震(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (document-creation-time :before 发布-01(s3)); (发生-01(s1) :overlap 发布-01(s3)); (发布-01(s3) :overlap 地震(s3)); (date-entity(s3) :overlap 发布-01(s3)); (date-entity(s3) :overlap 发布-01(s3)); (author :full-affirmative 地震(s3)); (地震(s2) :same-event 地震(s3)); (region(s1) :same-entity region(s3)); (root :contained date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 地震(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)) ... (82 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 earthquake; earthquake; earthquake :mod 逆冲; earthquake :place 近海; 近海 :mod county; name :op1 "花莲"; county :mod 县; region :part county; region; region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; 度 ... (54 more)
  you have, the gold does not: 资料 :possessor government-organization; 观测-01 :ARG1 资料; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect performance; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 None; None; None :quant 23.77; None :unit 度; and :op2 None ... (35 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: name :op1 "全"; name :op2 "台"; 则; 警报 :mod 国家级; 国家级; 期间 :op1 地震; 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: name :op1 "台"; region :mod 全; 警报 :mod 级; 级; 级 :mod 国家; 期间 :op1 earthquake; earthquake; 发布-01 :temporal and; date-entity :dayperiod 上午; date-entity :time "07:58:18"; date-entity :dayperiod 上午; date-entity :time "07:58:24"; 发布-01 :mod 共; 发布-01 :mod 分别
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; 人; 人 :quant 17; and :op2 受伤-01; 受伤-01 :ARG1 人; 人 ... (50 more)
  you have, the gold does not: 造成-01 :ARG0 earthquake; earthquake; 造成-01 :place region; name :op1 "台"; region :mod 全; 造成-01 :ARG1 s4and; s4and; s4and :op1 罹难-01; 罹难-01 :ARG0 None; None; None :quant 17; None :quant 1155; None :quant 37; None :quant 2 ... (45 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and; and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; and :op2 高铁; 高铁; and :op3 系统; 捷运; 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 全面 ... (36 more)
  you have, the gold does not: None; None :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 None; None; None :op1 railway-line; None :op2 高铁; None :op3 系统; None :op1 接驳-01; 接驳-01 :mod 临时; None :op2 疏运-00; 疏运-00; 疏运-00 :theme None; None ... (21 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :ARG1 and; and; and :op1 road; and :op2 road; and :op3 road; 封闭-01 :cause 影响-01; 影响-01; 影响-01 :ARG0 地震; 地震; 影响-01 :aspect performance; 均
  you have, the gold does not: 封闭-01 :ARG1 None; None; None :op1 road; None :op2 road; None :op3 road; 封闭-01 :cause earthquake; earthquake
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: and; and :op1 发生-01; 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :aspect performance; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次 ... (19 more)
  you have, the gold does not: None; None :op1 发生-01; 发生-01 :ARG0 earthquake; earthquake :quant 7; earthquake :unit 次; None :ARG1 earthquake; None; None :ARG0 规模; 规模; None :ARG1 None; None; None :op1 7.0; None :op1 7.0; None :ARG0 震级 ... (19 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-00; 争议-00 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state ... (30 more)
  you have, the gold does not: None; None :op1 贴出-01; None :ARG1 individual-person; None; None :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; None :ARG3 立法委员; 立法委员; 立法委员 :mod 花莲; 立法委员 :mod 县; None :ARG1 individual-person; None :ARG2 county; county :mod 县 ... (26 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01 :ARG0 网友; 网友; 批评-01 :ARG1 and; and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; 收礼-01 :mod 收到; 收到; 收到 :mod 手软 ... (70 more)
  you have, the gold does not: None; None :op1 遭-01; 遭-01; 遭-01 :ARG0 视频; 遭-01 :ARG1 批评-01; 批评-01 :ARG0 None; None; None :quant 大批; 批评-01 :ARG1 None; None; None :op1 None; None; None :ARG0 individual-person; None :mod 收到手软 ... (56 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name ... (18 more)
  you have, the gold does not: 宣布-01 :ARG0 None; None; None :op1 individual-person; individual-person; individual-person :name name; None :ARG1 individual-person; None; None :ARG2 political-party; political-party :mod 党团; None :ARG3 总召; None :op2 议员; 议员 :unit 位; government-organization :part 议员; government-organization ... (22 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and; and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person ... (100 more)
  you have, the gold does not: None; None :op1 进行-01; 进行-01 :ARG0 None; 进行-01 :ARG1 对比-01; 对比-01; 对比-01 :ARG1 捐-01; 捐-01 :ARG0 职员; 职员; 职员 :mod 全体; government-organization :part 职员; 捐-01 :ARG1 所得; 所得; 所得 :mod 一日; 所得 :mod 薪资 ... (71 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; 本人; 称-02 :ARG1 and; and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个 ... (22 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; 称-02 :ARG1 None; None; None :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 None; None; None :mod 每个; identity-91 :ARG2 心意; identity-91 :mod 都; identity-91 :aspect state ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 达到-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 倒塌-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)) ... (83 more)
  you have, the gold does not: (root :contained date-entity(s1)); (发生-01(s1) :before 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap 观测-01(s2)); (earthquake(s1) :same-event earthquake(s2)); (county(s1) :same-entity county(s2)); (发生-01(s1) :before 发布-01(s3)); (发布-01(s3) :overlap 期间(s3)); (earthquake(s1) :same-event earthquake(s3)); (发生-01(s1) :before 造成-01(s4)); (date-entity(s4) :overlap 造成-01(s4)); (root :contained date-entity(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-00(s4)); (造成-01(s4) :overlap 受到-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap have-mod-91(s4)); (earthquake(s1) :same-event earthquake(s4)); (region(s3) :same-entity region(s4)); (造成-01(s4) :before 停驶-00(s5)); (停驶-00(s5) :overlap 适逢-00(s5)) ... (50 more)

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
