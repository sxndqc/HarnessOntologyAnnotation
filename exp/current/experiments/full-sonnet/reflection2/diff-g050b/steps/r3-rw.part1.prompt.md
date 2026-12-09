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

- Each sentence gets one graph with a single root. Never add a second top-level graph, a stray `:mod (...)` outside the root, or a `multi-sentence` inside one sentence. If a sentence holds several clauses, join them with `and`, `consecutive`, `but-91` and so on. Every concept needs its own variable: write `:mod (s2x / 人道主义)`, never `:mod 人道主义`. The only bare values are numbers, strings, `-` and `umr-unknown`.
- Do not use `:domain`, `:poss`, `:location` or `:quote-of`. Do not put `:modal-strength` on graph nodes; modal strength goes only in the document-level triples.
- Concepts follow the tokens of the text exactly: one token is one concept, and two tokens are never merged into one.
  - Keep single-token compounds whole: 刻有-01, 贴出-01, 捐出-01, 收礼-01, 印有-01, 长达-01, 写道-01, 致力于-01, 不治身亡-01, 别具一格-01, 薄-01, 原居国, 每一辆, 大饥荒.
  - Words written as separate tokens stay separate concepts, related by `:mod`/`:topic`/ARGs:
    - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`
    - 精确 制导 导弹 → `(导弹 :mod (制导 :mod (精确)))`
    - 人道 主义 救援 → `(救援-01 :mod (主义 :topic (人道)))`
    - 调查 报导 组织 → `(组织 :mod (and (调查-01) (报导-01)))`
  - In names likewise: 加沙 地带 → `:op1 "加沙" :op2 "地带"`, never "加沙地带". Both runs merged tokens; this cost a lot.
- Demonstratives as written: 这场 → `(这场)`, 这次 → `(这次)`, 该 → `(该)`. Do not shorten them to 这.
- One noun with several relative clauses (X 是由 A 设计、获得授权、于…生产的金币): do not join the verbs with `and`.
  - Make the first or main verb the root, and hang the other verbs on the shared noun as `:ARG0-of` / `:ARG1-of`.
  - Relative clauses of location take `:place-of`: 遇袭地点 → `(地点 :place-of (遇袭-00))`, 第一辆汽车被击毁的位置 → `(位置 :place-of (击毁-01 …))`.
- "X 是 (由 Y 创办的) 人道主义组织" with a distinct category noun → `(identity-91 :ARG1 X :ARG2 (组织 :mod (人道主义) :ARG1-of (创办-01 :ARG0 Y)))`.
- Apposition, a descriptor noun next to a name (人道主义组织世界中央厨房, 调查报导组织啤令猫) → the named entity takes `:ARG1-of (identity-91 :ARG2 (组织 :mod …))`.
- Profession or role words before a person's name (著名厨师和餐馆老板何塞) → `(person :name … :ARG1-of (have-role-91 :ARG3 (and (厨师) (老板 :possessor (餐馆)) :mod (著名))))`.
- "X事件" (空袭事件) → 事件 is the head: `(事件 :mod (空袭-01 …))` or `(事件 :ARG1-of (identity-91 :ARG2 (空袭-01)))`. "A案是指B事件" → `(identity-91 :ARG1 (案 :ARG1-of (identity-91 :ARG2 (遇袭-00 …))) :ARG2 (事件 :mod (空袭-01 …)))`.
- Possession ("X 的 Y"): the possessed noun is the parent with `:possessor` X, or write it as X `:possessor-of` Y: `(车队 :possessor-of (世界中央厨房))`, `(国防军 :possessor-of 以色列)`.
- Part and whole: the part is the parent and the whole is its `:part-of` child, nested. Writing `:part` would mean the parent is the whole.
  - 美国西岸 → `(西岸 :part-of (country 美国))`
  - 加沙南部的医院 → `(医院 :part-of (南部 :part-of 加沙))`
  - 车队的7名工作者 → `(工作者 :part-of 车队)`
- People of a place (加沙平民) → `(平民 :place 加沙)`, not `:part`.
- Sides and areas of an object (硬币正面刻有…): the object is the argument, and the area is `:place` on the event.
  - `(刻有-01 :ARG1 (硬币) :ARG2 … :place (正面))`
  - `(有-03 :ARG1 硬币 :ARG2 花环 :place (周围))`
- Membership and office:
  - Members or officials → `have-org-role-92 :ARG2 org`: 国际法院法官 → `(法官 :ARG3-of (have-org-role-92 :ARG2 org))`; 哈马斯成员 → `(成员 :ARG1-of (have-org-role-92 :ARG2 哈马斯))`. The person is ARG1. Do not add `:ARG0`.
  - 工作人员 is written with 工作-01, not have-org-role:
    - X的工作人员 → `(人员 :ARG0-of (工作-01 :place X))`
    - 人道工作人员 → `(人员 :ARG0-of (工作-01 :mod (人道)))`
    - 外籍工作人员 → `(人员 :mod (外籍) :ARG0-of (工作-01))`
  - Kinship (妻子) → have-rel-role-92 :ARG2 the other person, with the role word as a node (`:ARG4 (妻子)`).
- Within a sentence, a later reference to the same participant (以方 after 以色列, 其, 他们, 该组织) is a re-entrancy of the earlier variable, not a new node.
  - 以色列方面 → just `(country 以色列)`; drop 方面.
- Named-entity types used by the gold:
  - 世界中央厨房 and any 联合国 body → international-organization.
  - Gaza → local-region.
  - Armed groups → armed-organization; write 以色列国防军 as `(armed-organization :name "国防军" :possessor-of (country 以色列))`. 以军 → `(军队 :possessor-of (country 以色列))`.
  - Hospital → facility. Facebook → `platform`.
  - 国会 and city councils → government-organization.
  - Railway lines → railway-line; roads → road.
  - Other NGOs and groups (啤令猫, 巴勒斯坦红新月会) → `organization`. Do not invent `association`.
  - Nationality modifiers (澳大利亚籍, 英国人道工作者) → nationality.
  - Abbreviated pairs are expanded: 美加籍 → `(and (nationality 美国) (nationality 加拿大))`.
- Names: one `:opN` per token of the text. Separator tokens such as `·` are usually written as ops (何塞 · 安德烈斯 → three ops). Quoted descriptive labels are plain concepts. A parenthetical abbreviation or English gloss → `:ARG1-of (identity-91 :ARG2 (ocha))`, lower-case and hyphenated. After 简称, use 简称-01 :ARG2 (unrwa).
- Geographic coordinates (北纬 31.4118° 东经 34.3231°) → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`, attached as `:place` of the event.
- An elided head noun (第一次 meaning 第一次的位置; 第二批) → `implicit-argument` with its modifiers: `(implicit-argument :ord (ordinal-entity :value 1))`. An elided predicate (第二次是…) → `implicit-predicate`.
- Chinese verb senses: look the word up before writing `-00`.
  - Event nouns, also when they modify a noun, take a sense: 空袭-01, 袭击-01, 援助-01, 救援-01 (救援物资 → `(物资 :mod (救援-01))`), 行动-01, 裁决-01, 事发-01, 工作-01, 武装-01 (武装成员/武装人员 → `:mod (武装-01)`), 地震-01, 攻击-01, 调查-01.
  - Other words with a -01 sense: 罹难-01, 受伤-01, 投产-01, 头戴-01, 留置-01, 失联-01, 半倒-01, 适逢-01, 散落-01, 移除-01, 指出-01, 开火-01, 投诉-01, 表示-01, 饶恕-01, 接驳-01, 脱水-01, 营养不良-01, 停驶-01, 外宿-01.
  - The gold wrote -00 for 遇袭-00, 诉-00, 葬-00, 穿着-00, 相隔-00 and 隔-00.
  - Otherwise, words missing from PropBank are often bare with no number (观测, 争议, 流通).
- Senses and argument numbers:
  - 授权 X → 授权-01 :ARG1 the action authorized.
  - 发生-01: ARG0 the event, ARG1 the place.
  - 罹难-01, 受伤-01, 身亡-01, 不治身亡-01: ARG0 is the person.
  - 死亡-01: ARG1 the dead, ARG0 the cause. 因为 X 而死亡 → `(死亡-01 :ARG0 X)`, not `:cause`. Both runs got this wrong.
  - 造成-01: ARG0 the cause, ARG1 the casualties, ARG2 further damage.
  - 诉-00 (A 诉 B 犯下 C): ARG0 A, ARG1 B, ARG2 C.
  - 要求-02: ARG0 the asker, ARG1 the person asked, ARG2 the action. With no person asked, 要求-01 :ARG1 the thing asked for (要求调查… → `要求-01 :ARG1 调查-01`).
  - 组成-01: ARG0 the whole, ARG1 the parts: `(车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))`.
  - 位于-01: ARG0 the thing, ARG1 the place. 用以-01 / 用于-01: ARG0 or ARG1 the thing, then its purpose: `(仓库 :ARG0-of (位于-01 :ARG1 city) :ARG0-of (用以-01 :ARG1 (存放-01)))`.
  - 相隔-00 / 隔-00 (A 离 B 相隔 800 米): the predicate is 相隔/隔, not 离: ARG0 A, ARG1 B, ARG2 the distance.
  - 离-02 (only when 离 is the predicate): ARG0 X, ARG1 Y, ARG2 the distance.
  - 来自-01: `person :ARG0-of (来自-01 :ARG1 country)`.
  - 运-02: ARG2 destination, ARG3 origin.
  - 作为-02: ARG0 A, ARG1 B.
  - 长达-01: ARG0 the thing, ARG1 the measure.
  - 批评-01 :ARG1 the thing criticized.
  - 方便-01: ARG0 the person helped, ARG1 the activity.
  - 有限-01 / 少-01: ARG0 / ARG1 the thing described.
- "是否 Y" (调查事件是否涉及战争罪行) → `(调查-01 :ARG1 (truth-value :polarity-of (涉及-01 …)))`, not `:polarity umr-unknown`.
- Adjectives used as predicates (有限, 少, 不同, 离谱, 薄, 严重) are the predicate itself, not have-mod-91. Adjectives modifying a noun stay `:mod`.
- Copulas and light verbs:
  - "X 是 Y" (equating two referents) → identity-91. "X 是为了 Y" → `(identity-91 :ARG1 X :purpose Y)`.
  - 进行 + an event noun → the event noun alone is the predicate. Never write 进行-01.
  - Keep 予以-01, 获-01 (获以色列指定 → `获-01 :ARG1 (指定-01 …)`), 遭到-01 (遭到袭击 → `遭到-01 :ARG1 (袭击-01)`), 发动-01, 用于-01, 用以-01 and 位于-01 as predicates.
  - 据 X 显示/报告 → 显示-01 / 报告-01 as the root, with ARG0 X and ARG1 the reported clauses.
- Clauses with a shared subject (法官通过裁决，要求以色列…) → `(and (通过-01 :ARG0 法官) (要求-02 :ARG0 法官 …))`. Do not hang the second verb as `:ARG0-of`.
- Subsets and examples:
  - 其中27人为儿童 → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 …)))`. Nested 其中 → a further include-91 inside the subset.
  - "A 等 N 位 Y" and lists with 等 → `(Y :quant N :example A)`.
- Possession and existence: "X 具有/有 Y" → have-91 :ARG1 X :ARG2 Y.
- Cause: 致使/导致 → `have-cause-91 :ARG1 result :ARG2 cause`. 因/由于…缘故 → `:cause`. 全员 is sometimes dropped and sometimes `:mod (全员)`.
- Numbers:
  - Arabic numerals stay as in the text, with the Chinese unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
  - Numbers written in characters stay concepts: 两天 → `:quant (两)`, 一小时 → `:quant (一)`, 数十 → `:quant (数十)`.
  - Number + unit + noun: put `:quant` and `:unit` directly on the noun: `(粮食 :quant 340 :unit (公吨))`, 一个车队 → `(车队 :quant 1 :unit (个))`.
  - Use a `*-quantity` concept only for a free-standing measure: distance, a money total, 7.2 级 → `(seismic-quantity :quant 7.2 :unit (级))`.
  - 约 N → `:quant (约 :op1 N)`.
  - Classifiers are `:unit`: 第一辆汽车 → `:ord (ordinal-entity :value 1 :unit (辆))`; 3 次空袭 → `:frequency 3 :unit (次)`.
- Adverbs such as 一度, 全面, 均, 只能, 已, 原本, 最终, 特别 → `:mod (word)`. 连续 → `:manner (连续)`.
- Locative and temporal nouns used like prepositions are concepts with `:op1`: 后 → `(后 :op1 X)`; 此后 → `(后 :op1 (此))`; also 前, 时, 中, 期间, 截至/至. 事发前3天 → `(temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`. A 当时 clause → that clause directly as `:temporal`.
- Dates: a date-entity is attached with `:temporal`. Clock times: `:time "7h58m09s"`. 立刻, 随即, 当时, 今后, 次年 → `:temporal (…)`.
- Discourse connectives:
  - Never use and-but or and-contrast for 但, 而, 则 or 不但…而且. The only and-but is 不是…而是.
  - 但, 虽然…但, 即使…还是 → but-91. 而/则 contrasting two parallel facts → contrast-91. The gold writes the children of both as `:op1`/`:op2` about as often as `:ARG1`/`:ARG2`.
  - 不但…而且 and plain coordination → `and`.
  - A time sequence (在A后，B，随后C; 视频发布后…随后…) → `consecutive` with the ops in time order.
- Sources and quotes: 根据 X → `:ARG1-of (have-source-91 :ARG2 X)`. Quoted content after 写道/称 → ARG1 of the reporting event.
- Pronouns: 我们 → `(person :refer-person 1st :refer-number plural)`. 咱/大家 → `:refer-person incl`.
- Do not add arguments the sentence leaves unexpressed.
- Aspect:
  - Completed past events → performance.
  - Properties, descriptions and relative-clause states → state. 面临 → state.
  - Repeated or general events → habitual. Ongoing efforts → endeavor.
  - Activity only for an ongoing, unbounded event. A title line gets no aspect.
- Negation: mark the denied event with `(author :full-negative X)`; never full-affirmative on an event you negated. `:polarity -` in the graph is usually left out, though the gold kept it on 不可饶恕. Put the full-negative on the event that is really denied (不再需要使用 → 使用-01).
- Modal triples: attach every event directly to author, including events inside reported speech, quotes, demands and purpose clauses. Never write a triple whose first element is an event.
- Temporal triples:
  - Every date-entity or temporal-quantity: `(document-creation-time :before date)`, then `(date :contained event)` for the event it dates.
  - Other past events: `(document-creation-time :before X)`. States that still hold: `(present-reference :overlap X)`.
  - The gold links many events inside each sentence: `:overlap` for co-occurring or coordinated events, `:after`/`:before` for 后/前 and sequences. `(A :after B)` means B is after A. Add these links for each sentence; leave out the ones you are unsure of.
- Coreference: keep it to roughly 5–8 links per document, for clear repeated mentions of the main event or entity: 空袭 … 这场袭击; 事发 across sentences; 该组织 → the organization; 战争爆发 … 此后.
  - Use `:subset-of` when a later mention is one of several (第二次空袭 :subset-of 这次空袭).
  - Never link a node to itself or list a triple twice.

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
(s1s / 设计-01
    :ARG0 (s1p / person
        :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
        :ARG1-of (s1h / have-org-role-92
            :ARG2 (s1m / government-organization
                :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
            :ARG3 (s1e / 雕刻师
                :mod (s1sh / 首席))))
    :ARG1 (s1j / 金币
        :mod (s1q / monetary-quantity :quant 3 :unit (s1u2 / 美元))
        :quant 1
        :unit (s1u / 种)
        :ARG1-of (s1i / identity-91
            :ARG2 (s1t / three-dollar-piece))
        :ARG0-of (s1g / 获得-01
            :ARG1 (s1a / 授权-01
                :ARG1 s1j)
            :temporal (s1d / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1pr / 生产-01
            :temporal (s1di / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2t / 头像
            :mod (s2g / 女神
                :mod (s2f / 自由)
                :ARG0-of (s2w / 头戴-01
                    :ARG1 (s2h2 / 头饰
                        :mod (s2pr / 公主
                            :mod (s2y / 原住民
                                :mod (s2m / 美洲))))
                    :aspect state)))
        :place (s2z / 正面)
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2mi / 中间
            :part-of (s2b / 背面))
        :ARG2 (s2a2 / and
            :op1 (s2v / 面值)
            :op2 (s2n / 年份))
        :aspect state)
    :op3 (s2h / have-91
        :ARG1 s2c
        :ARG2 (s2hu / 花环
            :ARG0-of (s2zu / 组成-01
                :ARG1 (s2a3 / and
                    :op1 (s2m1 / 玉米)
                    :op2 (s2m2 / 小麦)
                    :op3 (s2m3 / 棉花)
                    :op4 (s2m4 / 烟草))
                :aspect state))
        :place (s2zw / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3z / 银质)
            :quant 3
            :unit (s3u2 / 美分)))
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n2 / 需要-01
        :ARG0 (s3p / 人们)
        :ARG1 (s3u / 使用-01
            :ARG0 s3p
            :ARG1 (s3fb / 分币
                :mod (s3t / 铜质)
                :mod (s3r / 不得人心
                    :degree intensifier))
            :temporal (s3s / 时
                :op1 (s3b / 购买-01
                    :ARG0 s3p
                    :ARG1 (s3y / 邮票
                        :quant 3
                        :unit (s3u3 / 美分))
                    :aspect habitual))
            :aspect habitual)
        :temporal (s3j / 今后)
        :aspect habitual)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4p / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4n / name :op1 "国会"))
    :ARG1 (s4b / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4f / 发行-01
                :ARG1 (s4j / 金币
                    :mod (s4q / monetary-quantity :quant 3 :unit (s4u / 美元)))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4t / temporal-quantity :quant (s4l / 两) :unit (s4y / 年)))
    :mod (s4y2 / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5t / 认为-01
    :ARG0 (s5s / 来源
        :mod (s5b / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5j / 金币
            :mod (s5z / 这种))
        :purpose (s5f / 方便-01
            :ARG0 (s5p / 人们)
            :ARG1 (s5g / 购买-01
                :ARG0 s5p
                :ARG1 (s5y / 邮票)
                :manner (s5d / 大量)
                :aspect habitual)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6w / 想-04
    :ARG0 (s6l / person
        :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6b / 办法
        :mod (s6d2 / 多种)
        :ARG0-of (s6e / 确保-01
            :ARG1 (s6h / have-91
                :ARG1 (s6a / and
                    :op1 (s6x / 新币)
                    :op2 (s6j2 / 金币
                        :mod (s6q / monetary-quantity :quant 2.5 :unit (s6u / 美元))))
                :ARG2 (s6r / 区别
                    :mod (s6xz / 显著))
                :aspect state)
            :aspect state)
        :ARG1-of (s6i / identity-91
            :ARG2 (s6an / and
                :op1 (s6c / 采用-01
                    :ARG0 s6l
                    :ARG1 (s6p / 坯饼
                        :ARG0-of (s6bo / 薄-01
                            :mod (s6g2 / 更)
                            :aspect state))
                    :aspect performance)
                :op2 (s6g / 别具一格-01
                    :ARG0 (s6t / 图案
                        :ARG1-of (s6d / 设计-01
                            :ARG0 s6l
                            :aspect performance))
                    :mod (s6y / 也)
                    :aspect state))
            :aspect state))
    :temporal (s6s / 时
        :op1 (s6d3 / 设计-01
            :ARG0 s6l
            :ARG1 (s6j / 金币)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c / 出产-01
        :ARG1 (s7j / 金币
            :quant (s7m / more-than :op1 10)
            :unit (s7w / 万))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7p / 投产-01
                    :ARG1 s7j
                    :aspect performance)))
        :mod (s7j2 / 就)
        :aspect performance)
    :ARG2 (s7yo / 有限-01
        :ARG0 (s7cd / 程度
            :mod (s7l / 流通)
            :possessor s7j)
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a2 / and
        :op1 (s8a / 接受-01
            :ARG0 (s8d / 地区
                :mod (s8bu / 部分)
                :part-of (s8x / 西岸
                    :part-of (s8m / country
                        :name (s8n / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :aspect state)
        :op2 (s8u / 使用-01
            :ARG0 s8d
            :ARG1 (s8a3 / and
                :op1 (s8j / 金币)
                :op2 (s8y / 银币))
            :mod (s8zn / 只能)
            :aspect state))
    :ARG2 (s8a4 / and
        :op1 (s8bt / 不同-01
            :ARG0 (s8q / 情况
                :part-of (s8e / 东部))
            :mod (s8jr / 截然)
            :aspect state)
        :op2 (s8r / 难得-01
            :ARG1 (s8s / 一见-01
                :ARG1 (s8j2 / 金币
                    :mod (s8mq / monetary-quantity :quant 3 :unit (s8u2 / 美元)))
                :place (s8t / 交易
                    :mod (s8sp / 商品)
                    :part-of s8e)
                :aspect state)
            :temporal (s8h / 后
                :op1 (s8f / 陷入-01
                    :ARG0 (s8ec / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bo / 爆发-01
                        :ARG0 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :mod (s8te / 特别)
            :mod (s8jb / 基本上)
            :aspect state)
        :op3 (s8x2 / 出现-01
            :ARG1 (s8l / 流通-01
                :ARG0 s8j2
                :mod (s8dg / 大范围)
                :aspect state)
            :temporal (s8ci / 后
                :op1 (s8ct / 此))
            :mod (s8zy / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9s / 停产-01
        :ARG0 (s9j / 金币
            :mod (s9q / monetary-quantity :quant 3 :unit (s9u / 美元)))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name :op1 "国会"))
        :ARG1 (s9au / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9j))
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG1 (s10v / 版本
                :mod (s10n / 年份)
                :quant (s10d2 / 多种)
                :ARG2-of (s10in / include-91
                    :ARG1 (s10v2 / 版本
                        :quant (s10x / 许多))))
            :mod (s10zh / 这种硬币)
            :aspect state)
        :op2 (s10s / 少-01
            :ARG1 (s10c2 / 铸造量
                :possessor s10v2)
            :degree intensifier
            :aspect state))
    :ARG2 (s10a2 / and
        :op1 (s10i / identity-91
            :ARG1 (s10p / 品种
                :ARG0-of (s10r / 罕见-01
                    :degree intensifier
                    :aspect state))
            :ARG2 (s10b2 / 版
                :mod (s10m / 1870-S)
                :ARG1-of (s10d / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n2 / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10dy / date-entity :year 1870)
                    :aspect performance))
            :aspect state)
        :op2 (s10c / 确认-01
            :ARG1 (s10e2 / 存在-01
                :ARG1 (s10q / 枚
                    :quant 1
                    :mod (s10o / 仅有))
                :aspect state)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1di)
               (s1d :contained s1a)
               (s1di :contained s1pr)
               (s1s :after s1a)
               (document-creation-time :before s1s)
               (document-creation-time :before s2k)
               (present-reference :overlap s2k)
               (present-reference :overlap s2i)
               (present-reference :overlap s2h)
               (s2k :overlap s2w)
               (document-creation-time :before s3d)
               (s3d :contained s3a)
               (s3a :after s3f)
               (s3a :after s3n2)
               (s3n2 :overlap s3u)
               (s3u :overlap s3b)
               (document-creation-time :before s4t)
               (s4t :contained s4p)
               (s3a :after s4p)
               (s4p :overlap s4a)
               (s4a :after s4f)
               (present-reference :overlap s5t)
               (s5t :overlap s5i)
               (s5i :overlap s5f)
               (s5f :overlap s5g)
               (document-creation-time :before s6w)
               (s6w :overlap s6d3)
               (s6d3 :overlap s6c)
               (s6c :overlap s6g)
               (s6w :overlap s6e)
               (s6e :overlap s6h)
               (document-creation-time :before s7c)
               (s7p :after s7c)
               (present-reference :overlap s7yo)
               (document-creation-time :before s8a)
               (s8a :overlap s8u)
               (present-reference :overlap s8bt)
               (s8f :after s8r)
               (s8bo :before s8f)
               (s8s :overlap s8r)
               (s8ci :after s8x2)
               (document-creation-time :before s9d)
               (s9d :contained s9s)
               (document-creation-time :before s9z)
               (s9s :before s9z)
               (document-creation-time :before s10dy)
               (s10dy :contained s10d)
               (present-reference :overlap s10e)
               (present-reference :overlap s10s)
               (present-reference :overlap s10i)
               (present-reference :overlap s10c))
    :modal ((root :modal author)
            (author :full-affirmative s1s)
            (author :full-affirmative s1g)
            (author :full-affirmative s1a)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2k)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s2h)
            (author :full-affirmative s2zu)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n2)
            (author :full-negative s3u)
            (author :full-negative s3b)
            (author :full-affirmative s4p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5t)
            (author :partial-affirmative s5i)
            (author :partial-affirmative s5f)
            (author :partial-affirmative s5g)
            (author :full-affirmative s6w)
            (author :full-affirmative s6e)
            (author :full-affirmative s6h)
            (author :full-affirmative s6i)
            (author :full-affirmative s6c)
            (author :full-affirmative s6bo)
            (author :full-affirmative s6g)
            (author :full-affirmative s6d)
            (author :full-affirmative s6d3)
            (author :full-affirmative s7c)
            (author :full-affirmative s7p)
            (author :full-affirmative s7yo)
            (author :full-negative s8a)
            (author :full-affirmative s8u)
            (author :full-affirmative s8bt)
            (author :full-affirmative s8r)
            (author :full-affirmative s8s)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bo)
            (author :full-negative s8x2)
            (author :full-negative s8l)
            (author :full-affirmative s9s)
            (author :full-affirmative s9z)
            (author :full-affirmative s9au)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10i)
            (author :full-affirmative s10d)
            (author :full-affirmative s10c)
            (author :full-affirmative s10e2))
    :coref ((s1j :same-entity s2c)
            (s1j :same-entity s4j)
            (s1j :same-entity s7j)
            (s1j :same-entity s9j)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s2c :same-entity s10v)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 设计-01
    :ARG0 (s1p / person
        :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
        :ARG1-of (s1h / have-org-role-92
            :ARG2 (s1m / organization
                :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
            :ARG3 (s1r / 雕刻师
                :mod (s1s / 首席))))
    :ARG1 (s1c / 金币
        :mod (s1q / monetary-quantity :quant 3 :unit (s1u / 美元))
        :ARG1-of (s1i / identity-91
            :ARG2 (s1e / three-dollar-piece))
        :ARG0-of (s1g / 获得-01
            :ARG1 (s1z / 授权-01
                :ARG1 s1c
                :aspect performance)
            :temporal (s1d / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1k / 生产-01
            :temporal (s1d2 / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2d / 头像
            :mod (s2e / 女神
                :mod (s2f / 自由)
                :ARG0-of (s2g / 头戴-01
                    :ARG1 (s2h / 头饰
                        :possessor (s2i / 公主
                            :mod (s2j / 原住民
                                :mod (s2k / 美洲))))
                    :aspect state)))
        :place (s2l / 正面)
        :aspect state)
    :op2 (s2m / exist-91
        :ARG1 (s2n / 中间
            :part-of (s2o / 背面
                :part-of s2c))
        :ARG2 (s2p / and
            :op1 (s2q / 面值)
            :op2 (s2r2 / 年份))
        :aspect state)
    :op3 (s2r / exist-91
        :ARG1 (s2s / 周围)
        :ARG2 (s2t / 花环
            :ARG0-of (s2u / 组成-01
                :ARG1 (s2v / and
                    :op1 (s2w / 玉米)
                    :op2 (s2x / 小麦)
                    :op3 (s2y / 棉花)
                    :op4 (s2z / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3b / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3d / 银质)
            :mod (s3q / monetary-quantity :quant 3 :unit (s3u / 美分)))
        :aspect performance)
    :temporal (s3t / date-entity :year 1851)
    :purpose (s3e / 需要-01
        :ARG0 (s3r / 人们)
        :ARG1 (s3f / 使用-01
            :ARG0 s3r
            :ARG1 (s3h / 分币
                :mod (s3i / 铜质)
                :mod (s3j / 不得人心
                    :mod (s3k / 很)))
            :temporal (s3l / 时
                :op1 (s3m / 购买-01
                    :ARG0 s3r
                    :ARG1 (s3o / 邮票
                        :mod (s3p / monetary-quantity :quant 3 :unit (s3v / 美分)))
                    :aspect performance))
            :aspect performance)
        :temporal (s3w / 今后)
        :mod (s3x / 再)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4n / name :op1 "国会"))
    :ARG1 (s4b / 法案
        :ARG0-of (s4c / 授权-01
            :ARG1 (s4d / 发行-01
                :ARG1 (s4e / 金币
                    :mod (s4q / monetary-quantity :quant 3 :unit (s4u / 美元)))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4t / temporal-quantity :quant (s4w / 两) :unit (s4y / 年)))
    :mod (s4m / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 认为-01
    :ARG0 (s5b / 来源
        :mod (s5c / 部分))
    :ARG1 (s5d / identity-91
        :ARG1 (s5e / 金币
            :mod (s5f / 这种))
        :purpose (s5g / 方便-01
            :ARG0 (s5h / 人们)
            :ARG1 (s5i / 购买-01
                :ARG0 s5h
                :ARG1 (s5j / 邮票)
                :manner (s5k / 大量)
                :aspect habitual)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 想-04
        :ARG0 (s6p / person
            :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6c / 办法
            :quant (s6d / 多种)
            :ARG0-of (s6e / 确保-01
                :ARG1 (s6f / 区别-01
                    :ARG1 (s6g / 新币)
                    :ARG2 (s6i / 金币
                        :mod (s6j / monetary-quantity :quant 2.5 :unit (s6u / 美元)))
                    :mod (s6k / 显著)
                    :aspect state)
                :aspect process))
        :temporal (s6l / 时
            :op1 (s6m / 设计-01
                :ARG0 s6p
                :ARG1 (s6o / 金币)
                :aspect performance))
        :aspect performance)
    :op2 (s6q / and
        :op1 (s6r / 薄-01
            :ARG0 (s6s / 坯饼
                :ARG1-of (s6t / 采用-01
                    :ARG0 s6p
                    :aspect performance))
            :mod (s6v / 更)
            :aspect state)
        :op2 (s6w / 别具一格-01
            :ARG0 (s6x / 设计-01
                :ARG0 s6p
                :ARG1 (s6y / 图案)
                :aspect performance)
            :mod (s6z / 也)
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7a / but-91
    :ARG1 (s7b / 出产-01
        :ARG1 (s7c / 金币
            :quant (s7d / more-than
                :op1 (s7e / 万 :quant 10))
            :unit (s7f / 枚))
        :temporal (s7g / 年
            :ord (s7h / ordinal-entity :value 1)
            :temporal (s7i / 后
                :op1 (s7j / 投产-01
                    :ARG1 s7c
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7k / 有限-01
        :ARG0 (s7l / 程度
            :mod (s7m / 流通)
            :possessor s7c)
        :mod (s7n / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / but-91
    :ARG1 (s8b / and
        :op1 (s8c / 接受-01
            :ARG0 (s8d / 地区
                :mod (s8e / 部分)
                :part-of (s8f / 西岸
                    :part-of (s8g / country
                        :name (s8h / name :op1 "美国"))))
            :ARG1 (s8i / 纸币)
            :aspect state)
        :op2 (s8j / 使用-01
            :ARG0 s8d
            :ARG1 (s8k / and
                :op1 (s8l / 金币)
                :op2 (s8m / 银币))
            :mod (s8n / 只能)
            :aspect state))
    :ARG2 (s8o / and
        :op1 (s8p / 不同-01
            :ARG0 (s8q / 情况
                :part-of (s8r / 东部))
            :mod (s8s / 截然)
            :aspect state)
        :op2 (s8t / 一见-01
            :ARG1 (s8u / 金币
                :mod (s8v / monetary-quantity :quant 3 :unit (s8w / 美元)))
            :mod (s8x / 难得)
            :mod (s8y / 基本上)
            :mod (s8h2 / 特别)
            :place (s8z / 交易
                :mod (s8a2 / 商品)
                :place s8r)
            :temporal (s8b2 / 后
                :op1 (s8c2 / 陷入-01
                    :ARG0 (s8d2 / 经济)
                    :ARG1 (s8e2 / 动荡)
                    :cause (s8f2 / 爆发-01
                        :ARG1 (s8g2 / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :op3 (s8i2 / 出现-01
            :ARG1 (s8j2 / 流通
                :mod (s8k2 / 大范围))
            :temporal (s8l2 / 后
                :op1 (s8m2 / 此))
            :mod (s8n2 / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 停产-01
        :ARG0 (s9c / 金币
            :mod (s9d / monetary-quantity :quant 3 :unit (s9e / 美元)))
        :temporal (s9f / date-entity :year 1889)
        :aspect performance)
    :op2 (s9g / 中止-01
        :ARG0 (s9h / government-organization
            :name (s9i / name :op1 "国会"))
        :ARG1 (s9j / 授权-01
            :ARG1 (s9k / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9l / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10b / and
        :op1 (s10c / 存在-01
            :ARG0 (s10j / 硬币
                :mod (s10k / 这种))
            :ARG1 (s10d / 版本
                :quant (s10e / 多种)
                :mod (s10f / 年份)
                :ARG2-of (s10g / include-91
                    :ARG1 (s10h / 版本
                        :quant (s10i / 许多))))
            :aspect state)
        :op2 (s10l / 少-01
            :ARG1 (s10m / 铸造量
                :possessor s10h)
            :mod (s10n / 很)
            :aspect state))
    :ARG2 (s10o / and
        :op1 (s10p / 罕见-01
            :ARG0 (s10q / 品种
                :ARG1-of (s10r / identity-91
                    :ARG2 (s10s / 版
                        :mod (s10t / 1870-S)
                        :ARG1-of (s10u / 打造-01
                            :ARG0 (s10v / organization
                                :name (s10w / name :op1 "旧金山" :op2 "铸币局"))
                            :temporal (s10x / date-entity :year 1870)
                            :aspect performance))))
            :mod (s10y / 最为)
            :mod (s10z / 还是)
            :aspect state)
        :op2 (s10a2 / 确认-01
            :ARG1 (s10b2 / 存在-01
                :ARG1 (s10c2 / implicit-argument
                    :quant 1
                    :unit (s10d2 / 枚)
                    :mod (s10e2 / 仅有)
                    :part-of s10s)
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1g)
               (document-creation-time :before s1d2)
               (s1d2 :contained s1k)
               (document-creation-time :before s1y1)
               (document-creation-time :before s1y2)
               (document-creation-time :before s1a)
               (document-creation-time :before s1z)
               (present-reference :overlap s2b)
               (present-reference :overlap s2m)
               (present-reference :overlap s2r)
               (present-reference :overlap s2u)
               (document-creation-time :before s3t)
               (s3t :contained s3a)
               (s3a :overlap s3b)
               (s3a :after s3e)
               (s3e :overlap s3f)
               (s3f :overlap s3m)
               (document-creation-time :before s3w)
               (s3w :contained s3e)
               (document-creation-time :before s4t)
               (document-creation-time :before s4a)
               (s3a :after s4a)
               (s4a :overlap s4c)
               (s4c :overlap s4d)
               (document-creation-time :before s5a)
               (s5a :overlap s5d)
               (s5d :overlap s5g)
               (s5g :overlap s5i)
               (document-creation-time :before s6b)
               (s6b :overlap s6m)
               (s6b :overlap s6e)
               (s6e :overlap s6f)
               (s6b :overlap s6t)
               (s6r :overlap s6w)
               (document-creation-time :before s6r)
               (document-creation-time :before s6w)
               (document-creation-time :before s6x)
               (document-creation-time :before s7b)
               (s7b :before s7j)
               (document-creation-time :before s7k)
               (s7b :overlap s7k)
               (document-creation-time :before s8c)
               (s8c :overlap s8j)
               (document-creation-time :before s8p)
               (document-creation-time :before s8t)
               (s8c2 :before s8f2)
               (s8c2 :after s8t)
               (s8t :overlap s8i2)
               (document-creation-time :before s9f)
               (document-creation-time :before s9l)
               (s9f :contained s9b)
               (s9l :contained s9g)
               (s9f :after s9l)
               (s9g :overlap s9j)
               (document-creation-time :before s10x)
               (s10x :contained s10u)
               (present-reference :overlap s10c)
               (present-reference :overlap s10l)
               (present-reference :overlap s10p)
               (document-creation-time :before s10a2)
               (s10a2 :overlap s10b2))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1g)
            (author :full-affirmative s1z)
            (author :full-affirmative s1k)
            (author :full-affirmative s2b)
            (author :full-affirmative s2m)
            (author :full-affirmative s2r)
            (author :full-affirmative s2u)
            (author :full-affirmative s3a)
            (author :full-affirmative s3b)
            (author :full-negative s3e)
            (author :full-negative s3f)
            (author :full-affirmative s3m)
            (author :full-affirmative s4a)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s5a)
            (author :partial-affirmative s5d)
            (author :partial-affirmative s5g)
            (author :partial-affirmative s5i)
            (author :full-affirmative s6b)
            (author :full-affirmative s6e)
            (author :full-affirmative s6f)
            (author :full-affirmative s6m)
            (author :full-affirmative s6r)
            (author :full-affirmative s6t)
            (author :full-affirmative s6w)
            (author :full-affirmative s6x)
            (author :full-affirmative s7b)
            (author :full-affirmative s7j)
            (author :full-affirmative s7k)
            (author :full-negative s8c)
            (author :full-affirmative s8j)
            (author :full-affirmative s8p)
            (author :full-affirmative s8t)
            (author :full-affirmative s8c2)
            (author :full-affirmative s8f2)
            (author :full-negative s8i2)
            (author :full-affirmative s9b)
            (author :full-affirmative s9g)
            (author :full-affirmative s9j)
            (author :full-affirmative s9k)
            (author :full-affirmative s10c)
            (author :full-affirmative s10l)
            (author :full-affirmative s10p)
            (author :full-affirmative s10u)
            (author :full-affirmative s10a2)
            (author :full-affirmative s10b2))
    :coref ((s1c :same-entity s2c)
            (s1c :same-entity s4e)
            (s4e :same-entity s5e)
            (s5e :same-entity s7c)
            (s7c :same-entity s9c)
            (s3g :same-entity s4g)
            (s4g :same-entity s9h)
            (s1p :same-entity s6p)
            (s4d :same-event s9k)
            (s6o :same-entity s6g)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (6 more)
  you have, the gold does not: 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; name :op2 "铸币局"; have-org-role-92 :ARG3 雕刻师; 雕刻师 :mod 首席; 金币 :quant 1 ... (16 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面; and :op3 有-03; 有-03 ... (5 more)
  you have, the gold does not: 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 花环; 组成-01 :aspect state; have-91 :place 周围 ... (1 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :material 银质; 发行-01 :aspect performance; 授权-01 :time date-entity; 分币 :material 铜质; 使用-01 :aspect endeavor; 购买-01 :temporal 今后; 购买-01 :aspect activity
  you have, the gold does not: 硬币 :mod 银质; 授权-01 :temporal date-entity; 使用-01 :ARG0 人们; 分币 :mod 铜质; 不得人心 :degree intensifier; 购买-01 :aspect habitual; 使用-01 :aspect habitual; 需要-01 :temporal 今后; 需要-01 :aspect habitual
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 两; 两; temporal-quantity :unit 年 ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 金币 :mod 这; 这; 金币 :unit 种; 种; 购买-01 :mod 大量; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 金币 :mod 这种; 这种; 购买-01 :ARG0 人们; 购买-01 :manner 大量; 购买-01 :aspect habitual; 方便-01 :aspect state; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 办法 :quant 多; 多; 办法 :unit 种; 种 ... (5 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 办法 :mod 多种; 多种; 确保-01 :ARG0 办法; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 2.5; monetary-quantity :unit 美元; have-91 :ARG2 区别 ... (18 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01 ... (5 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant more-than; more-than; more-than :op1 10; 金币 :unit 万; 万; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通 ... (3 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state; 不同 :example and; and :op1 一见; 一见 ... (21 more)
  you have, the gold does not: but-91 :ARG1 and; 西岸 :part 地区; 使用-01 :ARG0 地区; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 东部 :part 情况; 东部; 东部 :part 交易; 不同-01 :mod 截然; 截然; 不同-01 :aspect state; and :op2 难得-01 ... (30 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 授权-01 :ARG1 发行-01
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; 版本 :mod 其中; 其中 ... (24 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG1 版本; 版本 :quant 多种; include-91 :ARG2 版本; include-91; include-91 :ARG1 版本; 存在-01 :mod 这种硬币; 这种硬币; 存在-01 :aspect state; 少-01 :degree intensifier; but-91 :ARG2 and; 罕见-01 :ARG0 品种; 罕见-01 ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (author :full-affirmative 购买-01(s5)); (author :full-affirmative 方便-01(s5)); (root :partial-affirmative 购买-01(s5)); (金币(s4) :same-entity 金币(s5)); (document-creation-time :before 想-01(s6)); (想-01(s6) :after identity-91(s6)) ... (32 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before date-interval(s1)); (date-entity(s1) :contained 授权-01(s1)); (date-interval(s1) :contained 生产-01(s1)); (设计-01(s1) :after 授权-01(s1)); (document-creation-time :before 设计-01(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap have-91(s2)); (刻有-01(s2) :overlap 头戴-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-01(s3)); (授权-01(s3) :after 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (使用-01(s3) :overlap 购买-01(s3)); (author :full-negative 需要-01(s3)); (author :full-negative 购买-01(s3)); (document-creation-time :before temporal-quantity(s4)); (temporal-quantity(s4) :contained 通过-01(s4)); (授权-01(s3) :after 通过-01(s4)); (通过-01(s4) :overlap 授权-01(s4)); (授权-01(s4) :after 发行-01(s4)); (author :full-affirmative 通过-01(s4)); (金币(s1) :same-entity 金币(s4)); (government-organization(s3) :same-entity government-organization(s4)); (present-reference :overlap 认为-01(s5)) ... (49 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name :op1 "铸币局"; government-organization :possessor country; country; country :name name ... (8 more)
  you have, the gold does not: 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 organization; organization; organization :name name; name :op2 "铸币局"; have-org-role-92 :ARG3 雕刻师 ... (16 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91; identity-91 :ARG2 女神; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; and :op2 identity-91; identity-91; identity-91 :ARG1 硬币; identity-91 :ARG2 and; and :op1 年份; and :op2 面值; identity-91 :place 背面 ... (8 more)
  you have, the gold does not: 头像 :mod 女神; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; and :op2 exist-91; exist-91; exist-91 :ARG1 中间; 硬币 :part 背面; exist-91 :ARG2 and; and :op1 面值; and :op2 年份; exist-91 :aspect state; and :op3 exist-91; exist-91 ... (4 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :unit 美分; 硬币 :quant 3; 硬币 :material 银质; 授权-01 :time date-entity; 分币 :material 铜质; 使用-01 :aspect endeavor; 邮票 :quant 3; 邮票 :unit 美分; 购买-01 :temporal 今后; 购买-01 :aspect activity
  you have, the gold does not: 硬币 :mod 银质; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 授权-01 :temporal date-entity; 使用-01 :ARG0 人们; 分币 :mod 铜质; 不得人心 :mod 很; 很; 邮票 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分 ... (6 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 两; 两; temporal-quantity :unit 年 ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 金币 :mod 这; 这; 金币 :unit 种; 种; 购买-01 :mod 大量; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 金币 :mod 这种; 这种; 购买-01 :ARG0 人们; 购买-01 :manner 大量; 购买-01 :aspect habitual; 方便-01 :aspect state; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; and :op2 金币; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 区别; 区别 :mod 显著 ... (13 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :ARG0 办法; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG1 新币; 区别-01 :ARG2 金币; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 2.5 ... (21 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant more-than; more-than; more-than :op1 万; 万; 万 :quant 10; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通; 流通 ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state; 不同 :example and; and :op1 一见; 一见 ... (18 more)
  you have, the gold does not: but-91 :ARG1 and; 西岸 :part 地区; 使用-01 :ARG0 地区; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 东部 :part 情况; 东部; 不同-01 :mod 截然; 截然; 不同-01 :aspect state; and :op2 一见-01; 一见-01 ... (24 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; 版本 :mod 其中; 其中; but-91 :op2 and ... (27 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; include-91 :ARG2 版本; include-91; include-91 :ARG1 版本; 存在-01 :aspect state; 少-01 :mod 很; 很; but-91 :ARG2 and ... (34 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative identity-91(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (author :full-affirmative 购买-01(s5)); (author :full-affirmative 方便-01(s5)); (root :partial-affirmative 购买-01(s5)) ... (33 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 获得-01(s1)); (document-creation-time :before date-interval(s1)); (date-interval(s1) :contained 生产-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before 设计-01(s1)); (document-creation-time :before 授权-01(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap exist-91(s2)); (present-reference :overlap exist-91(s2)); (present-reference :overlap 组成-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (授权-01(s3) :after 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (使用-01(s3) :overlap 购买-01(s3)); (document-creation-time :before 今后(s3)); (今后(s3) :contained 需要-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before temporal-quantity(s4)); (document-creation-time :before 通过-01(s4)); (授权-01(s3) :after 通过-01(s4)) ... (58 more)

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
    :ARG0 (s1d / 地震
        :mod (s1n2 / 逆冲))
    :ARG1 (s1j / 近海
        :part-of (s1c / county
            :name (s1n / name :op1 "台湾" :op2 "花莲" :op3 "县")))
    :temporal (s1t / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1sw / 上午) :time "7h58m09s")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2g / 观测)
        :possessor (s2o / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2zz / 震中)
            :ARG1 (s2gc / geographical-coordinate-entity :lat 23.77 :long 121.66)
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2zj / 震级
                :mod (s2l / 里氏)
                :possessor (s2dz / 地震))
            :ARG1 (s2sq / seismic-quantity :quant 7.2 :unit (s2ji / 级) :mod (s2ml / ML))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2sd / 深度
                :possessor (s2zy / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2qm / 千米))
            :aspect state)
        :op4 (s2b / 观测-01
            :ARG1 (s2an / and
                :op1 (s2ld / 烈度
                    :quant 6
                    :unit (s2q / 强)
                    :mod (s2mx / 最大)
                    :part-of (s2fj / 分级
                        :mod (s2dz2 / 地震)
                        :possessor s2o))
                :op2 (s2ld2 / 烈度
                    :quant 8
                    :unit (s2du / 度)
                    :part-of (s2bi / 表
                        :mod (s2dz3 / 地震)
                        :mod (s2mj / 麦加利))))
            :place (s2v / human-settlement
                :name (s2n3 / name :op1 "花莲" :op2 "县" :op3 "秀林" :op4 "乡" :op5 "和平" :op6 "村"))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3j / 警报
        :quant 2
        :unit (s3ze / 则)
        :mod (s3jb / 级
            :mod (s3gj / 国家)))
    :place (s3t / 台
        :mod (s3q / 全))
    :temporal (s3a / and
        :op1 (s3q1 / 期间
            :op1 (s3dz / 地震))
        :op2 (s3d1 / date-entity :time "7h58m18s")
        :op3 (s3d2 / date-entity :time "24s"))
    :mod (s3g / 共)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4dz / 地震
            :mod (s4gc / 该次))
        :ARG1 (s4a2 / and
            :op1 (s4l / 罹难-01
                :ARG0 (s4r1 / 人 :quant 17)
                :aspect performance)
            :op2 (s4s / 受伤-01
                :ARG0 (s4r2 / 人 :quant 1155)
                :aspect performance)
            :op3 (s4lz / 留置-01
                :ARG0 (s4r3 / 人 :quant 37)
                :aspect performance)
            :op4 (s4sl / 失联-01
                :ARG0 (s4r4 / 人 :quant 2)
                :aspect performance))
        :place (s4t / 台 :mod (s4q / 全))
        :temporal (s4js / 截至
            :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11h45m"))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4dt / 倒塌-01
            :ARG0 (s4f / 房屋 :quant (s4d2 / 多) :unit (s4dong / 栋))
            :aspect performance)
        :op2 (s4bd / 半倒-01
            :ARG0 s4f
            :aspect performance))
    :op3 (s4sd / 受到-01
        :ARG0 (s4jj / 基建
            :example (s4a3 / and
                :op1 (s4dl / 道路)
                :op2 (s4qd / 桥梁)
                :op3 (s4lsx / 流水线 :mod (s4ws / 维生))
                :op4 (s4xx / 学校))
            :mod (s4xd / 许多))
        :ARG1 (s4sh / 损毁-01
            :ARG1 s4jj
            :extent (s4cd / 程度 :mod (s4bt / 不同)))
        :aspect performance)
    :op4 (s4yz / 严重-01
        :ARG0 (s4zq / 灾情
            :part-of (s4db / 东部
                :part-of (s4tw / local-region
                    :name (s4n / name :op1 "台湾"))))
        :mod (s4zw / 最为)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 停驶-01
        :ARG0 (s5a2 / and
            :op1 (s5h / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5g / railway-line
                :name (s5n2 / name :op1 "高铁"))
            :op3 (s5j / 系统
                :mod (s5jy / 捷运)
                :mod (s5ge / 各)))
        :mod (s5yd / 一度)
        :mod (s5qm / 全面)
        :cause (s5sf / 适逢-01
            :ARG1 (s5sd / 时段 :mod (s5tq / 通勤) :mod (s5gf / 高峰))
            :temporal (s5s / 时
                :op1 (s5fs / 发生-01
                    :ARG0 (s5dz / 地震)))
            :aspect state)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5y / 业者
            :mod (s5kyun / 客运)
            :quant (s5du / 多) :unit (s5jia / 家))
        :ARG1 (s5jz / and
            :op1 (s5jb / 接驳-01 :mod (s5ls / 临时) :aspect performance)
            :op2 (s5sy / 疏运-01
                :ARG1 (s5rc / 人潮 :mod (s5tq2 / 通勤))
                :aspect performance))
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6z / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6s / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6sg / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :cause (s6y / 影响-01
        :ARG0 (s6dz / 地震)
        :ARG1 s6a
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7d / 地震
            :quant 7
            :unit (s7c / 次)
            :ARG1-of (s7da / 达-01
                :ARG0 (s7gm / 规模)
                :ARG1 (s7sq / seismic-quantity :quant (s7yy / 7.0以上))))
        :ARG1 (s7t / country :name (s7n / name :op1 "台湾"))
        :temporal (s7j / 间
            :op1 (s7tq / temporal-quantity :quant 50 :unit (s7nn / 年) :mod (s7gq / 过去)))
        :mod (s7g / 共)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7d2 / 地震
            :mod (s7zj / 最近)
            :quant 1 :unit (s7c2 / 次)
            :mod (s7zl / 震级 :mod (s7y2 / 7.0以上)))
        :ARG2 (s7h / 地震
            :mod (s7hc / earthquake
                :name (s7n2 / name :op1 "恒春"))
            :temporal (s7dd / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9r / have-role-91
                :ARG3 (s9w / 委员
                    :mod (s9l / 立法)
                    :part-of (s9x / county :name (s9n2 / name :op1 "花莲" :op2 "县"))))
            :ARG1-of (s9m / have-org-role-92
                :ARG2 (s9pa / political-party :name (s9n3 / name :op1 "中国" :op2 "国民党"))))
        :ARG1 (s9z / 状况
            :mod (s9zq / 灾情)
            :possessor (s9zj / 自家))
        :ARG2 (s9fb / platform :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-01
        :ARG0 (s9wp / 物品 :part-of (s9w2 / 屋))
        :ARG1 (s9y / 地 :quant 1)
        :aspect performance)
    :op3 (s9ws / 外宿-01
        :ARG0 (s9a2 / and
            :op1 s9p
            :op2 (s9q / person
                :name (s9n5 / name :op1 "徐榛蔚")
                :ARG1-of (s9hr / have-rel-role-92
                    :ARG2 s9p
                    :ARG4 (s9qz / 妻子))
                :ARG1-of (s9r2 / have-role-91
                    :ARG3 (s9xz / 县长 :part-of s9x))))
        :mod (s9zn / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10p / 批评-01
        :ARG0 (s10w / 网友 :mod (s10dp / 大批))
        :ARG1 (s10c / and
            :op1 (s10sl / 收礼-01
                :ARG0 (s10qp / person :name (s10n0 / name :op1 "傅崐萁"))
                :extent (s10rs / 手软))
            :op2 (s10i / identity-91
                :ARG1 (s10qq / thing)
                :ARG2 (s10m / 民脂民膏)))
        :temporal (s10h / 后
            :op1 (s10fb / 发布-01
                :ARG1 (s10v / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-01
        :ARG0 s10qp
        :ARG1 s10v
        :aspect performance)
    :op3 (s10b / 表示-01
        :ARG0 s10qp
        :ARG1 (s10a2 / and
            :op1 (s10x / 惜福-01
                :ARG0 (s10wm / person :refer-person 1st :refer-number plural)
                :temporal (s10zg / 自古以来)
                :aspect habitual)
            :op2 (s10xz / 息灾-01
                :ARG0 s10wm
                :aspect habitual)
            :op3 (s10zy / 祸延-01
                :ARG0 (s10ky / 口业 :mod (s10rh / 任何))
                :ARG1 (s10zs / 子孙)
                :aspect habitual))
        :temporal (s10s / 时
            :op1 (s10j / 接受-01
                :ARG0 s10qp
                :ARG1 (s10f / 访问-01 :ARG0 (s10mt / 媒体))
                :temporal (s10d / date-entity :day 6)
                :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11y / 议员
        :quant 28 :unit (s11w / 位)
        :example (s11p / person
            :name (s11n / name :op1 "张维倩")
            :ARG1-of (s11r / have-org-role-92
                :ARG2 (s11o / political-organization
                    :name (s11n2 / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                :ARG3 (s11zz / 总召))))
    :ARG1 (s11j / 捐出-01
        :ARG0 (s11m / 人 :mod (s11mr / 每))
        :ARG1 (s11xz / 薪资 :quant 2000 :unit (s11yu / 元))
        :extent (s11mq / monetary-quantity :quant 5.6 :unit (s11wy / 万元) :mod (s11g / 共))
        :aspect performance)
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 称-01
        :ARG0 (s12w / person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12r / have-org-role-92
                :ARG2 (s12o / 办公室
                    :mod (s12g / 国会)
                    :possessor (s12z / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12r2 / have-org-role-92
                            :ARG2 (s12pa / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 委员 :mod (s12lf / 立法)))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12je / 金额
                :possessor (s12mq / monetary-quantity :quant 5.6 :unit (s12wy / 万元)))
            :mod (s12t / 太)
            :aspect state)
        :manner (s12d / 对比-01
            :ARG0 s12w
            :ARG1 (s12j / 捐-01
                :ARG0 (s12zy / 职员
                    :mod (s12qt / 全体)
                    :part-of (s12yh / government-organization
                        :name (s12n4 / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12sx / 所得 :mod (s12xz / 薪资) :quant (s12y / 一) :unit (s12r3 / 日))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s12zhi / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言
            :possessor s12w)
        :ARG2 (s12dd / 勒索 :mod (s12dde / 道德))
        :mod (s12gf / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op3 (s12pp / 批评-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12td / 讨厌-01
            :ARG0 (s12kw / person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12r4 / have-org-role-92
                    :ARG2 s12pa
                    :ARG3 (s12zx / 主席))
                :ARG1-of (s12r5 / have-org-role-92
                    :ARG2 (s12tb / city :name (s12n6 / name :op1 "台北市"))
                    :ARG3 (s12sz / 市长)))
            :ARG1 (s12jj / 捐-01
                :ARG1 (s12sh / 薪水 :quant (s12yg / 一) :unit (s12ge / 个月))
                :condition (s12yd / 遇到-01
                    :ARG1 (s12zh / 地震
                        :example (s12zn / 灾难))))
            :ARG2 (s12q / and
                :op1 (s12tw / 贪污-01
                    :ARG0 (s12wo / person :refer-person 1st :refer-number singular)
                    :aspect state)
                :op2 (s12yo / have-91
                    :ARG1 s12wo
                    :ARG2 (s12qn / 钱 :quant (s12nm / 那么多))
                    :mode interrogative
                    :aspect state))
            :aspect habitual)
        :manner (s12yy / 引用-01
            :ARG0 s12wm
            :ARG1 (s12yl / 言论
                :possessor s12kw
                :temporal (s12rn / 任内 :op1 s12sz)
                :mod (s12gw / 过往))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-01
    :ARG0 (s13z / person
        :name (s13n / name :op1 "张启楷")
        :mod (s13b / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13m / 人 :mod (s13mg / 每个))
                :ARG1 (s13dsh / 多少)
                :temporal (s13jg / 节骨眼 :mod (s13jz / 救灾))
                :aspect habitual)
            :ARG2 (s13x / 心意 :quant 1 :unit (s13f / 份))
            :aspect state)
        :op2 (s13y / 有-01
            :ARG1 (s13w / 问题 :mod (s13ds / 多少))
            :polarity -
            :aspect state)
        :op3 (s13yx / 一心-01
            :ARG0 (s13d / person
                :refer-person incl
                :mod (s13tw / 台湾 :mod (s13r / 人)))
            :mod (s13wz / and
                :op1 (s13wzh / 物质)
                :op2 (s13jsh / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :contained s1f)
               (document-creation-time :before s2b)
               (s1f :overlap s2b)
               (document-creation-time :before s3f)
               (s3d1 :contained s3f)
               (s1f :overlap s3f)
               (document-creation-time :before s4d)
               (s4d :contained s4z)
               (document-creation-time :before s4dt)
               (document-creation-time :before s4bd)
               (s4z :overlap s4dt)
               (document-creation-time :before s5t)
               (s5t :before s5q)
               (document-creation-time :before s6f)
               (document-creation-time :before s7f)
               (document-creation-time :before s7tq)
               (document-creation-time :before s7dd)
               (s7dd :contained s7i)
               (document-creation-time :before s9d)
               (s9d :contained s9t)
               (s9t :overlap s9s)
               (s9t :overlap s9ws)
               (document-creation-time :before s10d)
               (s10fb :before s10p)
               (s10p :before s10y)
               (s10y :before s10b)
               (s10d :contained s10j)
               (document-creation-time :before s11d)
               (s11d :contained s11x)
               (s11x :after s11j)
               (document-creation-time :before s12c)
               (s12c :before s12zhi)
               (s12zhi :before s12pp)
               (document-creation-time :before s13c)
               (s13c :overlap s13j))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2b)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4lz)
            (author :full-affirmative s4sl)
            (author :full-affirmative s4dt)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4sd)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4yz)
            (author :full-affirmative s5t)
            (author :full-affirmative s5sf)
            (author :full-affirmative s5fs)
            (author :full-affirmative s5q)
            (author :full-affirmative s5jb)
            (author :full-affirmative s5sy)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7da)
            (author :full-affirmative s7i)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9ws)
            (author :full-affirmative s10p)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10sl)
            (author :full-affirmative s10i)
            (author :full-affirmative s10y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10j)
            (author :full-affirmative s10f)
            (author :full-affirmative s10x)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10zy)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s12c)
            (author :full-affirmative s12l)
            (author :full-affirmative s12d)
            (author :full-affirmative s12j)
            (author :full-affirmative s12zhi)
            (author :full-affirmative s12pp)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12td)
            (author :full-affirmative s12jj)
            (author :full-affirmative s12yd)
            (author :full-negative s12tw)
            (author :full-affirmative s12yo)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-negative s13y)
            (author :full-affirmative s13yx))
    :coref ((s1d :same-event s2dz)
            (s1d :same-event s3dz)
            (s1d :same-event s4dz)
            (s1d :same-event s5dz)
            (s1d :same-event s6dz)
            (s9p :same-entity s10qp)
            (s10fb :same-event s10v)
            (s11p :subset-of s11y)
            (s12z :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1d / 地震-01
        :mod (s1m / 逆冲)
        :aspect performance)
    :ARG1 (s1j / 近海
        :part-of (s1c / county
            :name (s1n1 / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1e / date-entity :year 2024 :month 4 :day 3 :time "7h58m09s")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2o / 观测)
        :possessor (s2q / government-organization
            :name (s2n1 / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2b / 位于-01
            :ARG0 (s2c / 震中)
            :ARG1 (s2d / geographical-coordinate-entity :lat 23.77 :long 121.66)
            :aspect state)
        :op2 (s2e / 达到-01
            :ARG0 (s2f / 震级
                :mod (s2g / 里氏)
                :possessor (s2h / 地震-01
                    :aspect performance))
            :ARG1 (s2i / seismic-quantity :quant 7.2 :unit (s2j / 级) :mod (s2k / ML))
            :aspect state)
        :op3 (s2l / identity-91
            :ARG1 (s2m / 深度 :mod (s2m2 / 震源))
            :ARG2 (s2r / distance-quantity :quant 15.5 :unit (s2s / 千米))
            :aspect state)
        :op4 (s2t / 观测-01
            :ARG1 (s2u / and
                :op1 (s2v / 烈度
                    :mod (s2w / 最大)
                    :quant 6
                    :mod (s2y / 强)
                    :part-of (s2aa / 分级
                        :mod (s2ab / 地震)
                        :possessor s2q))
                :op2 (s2ac / 烈度
                    :quant 8
                    :unit (s2ad / 度)
                    :part-of (s2ae / 表
                        :mod (s2af / 烈度)
                        :mod (s2ag / 地震)
                        :possessor (s2ah / 麦加利))))
            :place (s2p / human-settlement
                :name (s2n2 / name :op1 "和平" :op2 "村")
                :part-of (s2p2 / human-settlement
                    :name (s2n3 / name :op1 "秀林" :op2 "乡")
                    :part-of (s2p3 / county
                        :name (s2n4 / name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3j / 级 :mod (s3g / 国家))
        :ARG1-of (s3i / identity-91
            :ARG2 (s3a / and
                :op1 (s3d1 / date-entity :time "7h58m18s")
                :op2 (s3d2 / date-entity :time "7h58m24s"))))
    :place (s3t / 台 :mod (s3q / 全))
    :mod (s3m / 共)
    :temporal (s3k / 期间 :op1 (s3d / 地震-01 :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震-01
            :mod (s4g / 该)
            :mod (s4ci / 次)
            :aspect performance)
        :ARG1 (s4l / and
            :op1 (s4p1 / 人 :quant 17
                :ARG0-of (s4r1 / 罹难-01 :aspect performance))
            :op2 (s4p2 / 人 :quant 1155
                :ARG0-of (s4r2 / 受伤-01 :aspect performance))
            :op3 (s4p3 / 人 :quant 37
                :ARG1-of (s4r3 / 留置-01 :aspect performance))
            :op4 (s4p4 / 人 :quant 2
                :ARG0-of (s4r4 / 失联-01 :aspect performance)))
        :place (s4t / 台 :mod (s4q / 全))
        :temporal (s4k / 截至
            :op1 (s4dt / date-entity :year 2024 :month 4 :day 13 :time "11h45m"))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4o1 / 倒塌-01
            :ARG0 (s4hh / 房屋 :quant (s4d / 多) :unit (s4u / 栋))
            :aspect performance)
        :op2 (s4o2 / 半倒-01
            :ARG0 s4hh
            :aspect performance)
        :mod (s4ls / 另))
    :op3 (s4s / 受到-01
        :ARG0 (s4j / 基建
            :quant (s4m / 许多)
            :example (s4ex / and
                :op1 (s4x1 / 道路)
                :op2 (s4x2 / 桥梁)
                :op3 (s4x3 / 流水线 :mod (s4x4 / 维生))
                :op4 (s4x5 / 学校)))
        :ARG1 (s4ss / 损毁-01
            :ARG1 s4j
            :mod (s4pd / 程度 :mod (s4bt / 不同))
            :aspect performance)
        :aspect performance)
    :op4 (s4z / 严重-01
        :ARG0 (s4zq / 灾情
            :part-of (s4ed / 东部
                :part-of (s4tw / country
                    :name (s4n / name :op1 "台湾"))))
        :mod (s4zm / 最为)
        :mod (s4zy / 又)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 停驶-01
        :ARG0 (s5c / and
            :op1 (s5d / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5e / railway-line
                :name (s5n2 / name :op1 "高铁"))
            :op3 (s5f / 系统 :mod (s5g / 捷运) :mod (s5g2 / 各)))
        :mod (s5m1 / 一度)
        :mod (s5m2 / 全面)
        :cause (s5h / 适逢-01
            :ARG0 (s5i / 时
                :op1 (s5v / 发生-01
                    :ARG0 (s5eq / 地震-01 :aspect performance)
                    :aspect performance))
            :ARG1 (s5j / 时段 :mod (s5k / 高峰 :mod (s5l / 通勤)))
            :aspect state)
        :aspect performance)
    :op2 (s5p / 启动-01
        :ARG0 (s5q / 业者
            :quant (s5r / 多)
            :unit (s5u / 家)
            :mod (s5s / 客运)
            :mod (s5t / 后续))
        :ARG1 (s5w / 接驳-01
            :mod (s5x / 临时)
            :purpose (s5y / 疏运-01
                :ARG1 (s5z / 人潮 :mod (s5aa / 通勤))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :mod (s5ls / 另外))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6m / 均)
    :cause (s6i / 影响-01
        :ARG0 (s6e / 地震-01 :aspect performance)
        :ARG1 s6a
        :aspect performance)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7d / 地震-01
            :quant 7
            :unit (s7u / 次)
            :mod (s7s / 规模
                :ARG0-of (s7r / 达-01
                    :ARG1 (s7m / at-least :op1 7.0)
                    :aspect state))
            :aspect performance)
        :ARG1 (s7t / country :name (s7n1 / name :op1 "台湾"))
        :mod (s7g / 共)
        :temporal (s7j / 间
            :op1 (s7tq / temporal-quantity :quant 50 :unit (s7y / 年) :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e / 地震-01
            :mod (s7z / 最近)
            :quant 1
            :unit (s7u2 / 次)
            :mod (s7zj / 震级
                :ARG0-of (s7r2 / 达-01
                    :ARG1 (s7m2 / at-least :op1 7.0)
                    :aspect state))
            :aspect performance)
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春地震")
            :temporal (s7yr / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 贴出-01
        :ARG0 (s9p / person
            :name (s9n1 / name :op1 "傅崐萁")
            :ARG1-of (s9r / have-org-role-92
                :ARG2 (s9pa / political-party
                    :name (s9n2 / name :op1 "中国" :op2 "国民党")))
            :ARG1-of (s9r2 / have-role-91
                :ARG3 (s9wy / 委员
                    :mod (s9li / 立法)
                    :part-of (s9ct / county
                        :name (s9n3 / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9z / 状况
            :mod (s9zz / 灾情)
            :possessor (s9zi / 自家))
        :ARG2 (s9fb / platform :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-01
        :ARG1 (s9o / 物品 :part-of (s9w0 / 屋))
        :place (s9g / 地 :quant 1)
        :aspect performance)
    :op3 (s9w / 外宿-01
        :ARG0 s9p
        :companion (s9x / person
            :name (s9n5 / name :op1 "徐榛蔚")
            :ARG1-of (s9rr / have-rel-role-92
                :ARG2 s9p
                :ARG4 (s9qi / 妻子))
            :ARG1-of (s9r3 / have-role-91
                :ARG3 (s9xz / 县长
                    :part-of (s9c2 / county
                        :name (s9n6 / name :op1 "花莲" :op2 "县")))))
        :mod (s9m / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10b / 遭到-01
        :ARG1 (s10c / 批评-01
            :ARG0 (s10n / 网友 :mod (s10dd / 大批))
            :ARG1 (s10p / person :name (s10n1 / name :op1 "傅崐萁"))
            :ARG2 (s10e / and
                :op1 (s10s / 收礼-01
                    :ARG0 s10p
                    :extent (s10r / 手软)
                    :aspect performance)
                :op2 (s10m / identity-91
                    :ARG2 (s10mm / 民脂民膏)
                    :mod (s10md / 都)
                    :aspect state))
            :aspect performance)
        :temporal (s10h / 后
            :op1 (s10v / 发布-01
                :ARG1 (s10w / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10i / 移除-01
        :ARG0 s10p
        :ARG1 s10w
        :temporal (s10sh / 随后)
        :aspect performance)
    :op3 (s10j / 表示-01
        :ARG0 s10p
        :temporal (s10t / 时
            :op1 (s10x / 接受-01
                :ARG0 s10p
                :ARG1 (s10y / 访问-01
                    :ARG0 (s10md2 / 媒体)
                    :aspect performance)
                :aspect performance))
        :temporal (s10dt / date-entity :day 6)
        :ARG1 (s10q / and
            :op1 (s10u / 惜福-01
                :ARG0 (s10we / person :refer-person 1st :refer-number plural)
                :mod (s10yao / 要)
                :temporal (s10yl / 以来 :op1 (s10zi / 自古))
                :condition (s10dz / and
                    :op1 (s10d1 / 大灾)
                    :op2 (s10d2 / 大难))
                :purpose (s10xi / 息灾-01
                    :mod (s10cn / 才能)
                    :aspect state)
                :aspect habitual)
            :op2 (s10zu / 祸延-01
                :ARG1 (s10zz / 子孙)
                :mod (s10zd / 都)
                :mod (s10zh / 会)
                :condition (s10zo / 造-01
                    :ARG1 (s10zk / 口业 :mod (s10zr / 任何))
                    :aspect habitual)
                :aspect habitual))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG1-of (s11r / have-org-role-92
            :ARG2 (s11cl / government-organization
                :name (s11n1 / name :op1 "新北市" :op2 "议会")))
        :example (s11p / person
            :name (s11n2 / name :op1 "张维倩")
            :ARG1-of (s11r2 / have-org-role-92
                :ARG2 (s11d2 / 党团
                    :part-of (s11pp / political-party
                        :name (s11n3 / name :op1 "民主" :op2 "进步" :op3 "党")))
                :ARG3 (s11z / 总召))))
    :ARG1 (s11c / 捐出-01
        :ARG0 (s11e / 人 :mod (s11q / 每))
        :ARG1 (s11s / 薪资 :quant 2000 :unit (s11y / 元))
        :extent (s11g / 共
            :op1 (s11mq / monetary-quantity :quant 5.6 :unit (s11wy / 万元)))
        :aspect performance)
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 对比-01
        :ARG0 (s12w / person
            :name (s12n1 / name :op1 "王如意")
            :ARG1-of (s12r / have-org-role-92
                :ARG2 (s12o / 办公室
                    :mod (s12gh / 国会)
                    :possessor (s12z / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12r4 / have-org-role-92
                            :ARG2 (s12pt / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党")))
                        :ARG1-of (s12r5 / have-role-91
                            :ARG3 (s12wy / 委员 :mod (s12li / 立法)))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12c / 捐-01
            :ARG0 (s12e / 职员
                :mod (s12qt / 全体)
                :part-of (s12g / government-organization
                    :name (s12n4 / name :op1 "金门县" :op2 "议会")))
            :ARG1 (s12s / 所得
                :mod (s12sx / 薪资 :quant (s12yi / 一) :unit (s12ri / 日)))
            :aspect performance)
        :aspect performance)
    :op2 (s12d / 称-01
        :ARG0 s12w
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12j / 金额
                :mod (s12mq / monetary-quantity :quant 5.6 :unit (s12wy2 / 万元)))
            :mod (s12tt / 太)
            :aspect state)
        :aspect performance)
    :op3 (s12q / 质疑-01
        :ARG0 (s12pu / 公众)
        :ARG1 (s12f / 发言 :possessor s12w)
        :ARG2 (s12lc / 勒索 :mod (s12dg / 道德))
        :temporal (s12qh / 其后)
        :mod (s12gu / 广)
        :aspect performance)
    :op4 (s12k / 批评-01
        :ARG0 (s12n / 网民)
        :ARG1 s12f
        :instrument (s12y / 引用-01
            :ARG0 s12n
            :ARG1 (s12v / 言论
                :possessor (s12kw / person
                    :name (s12n5 / name :op1 "柯文哲")
                    :ARG1-of (s12r6 / have-org-role-92
                        :ARG2 s12pt
                        :ARG3 (s12zx / 主席)))
                :temporal (s12rn / 任内 :op1 (s12sz / 台北市长))
                :mod (s12gw / 过往)
                :topic (s12t / and
                    :op1 (s12ty / 讨厌-01
                        :ARG0 s12kw
                        :ARG1 (s12ju / 捐-01
                            :ARG1 (s12xs / 薪水 :quant 1 :unit (s12gy / 个月))
                            :condition (s12yd / 遇到-01
                                :ARG1 (s12zn / 灾难 :example (s12dz / 地震-01 :aspect performance))
                                :aspect performance)
                            :aspect habitual)
                        :mod (s12zu / 最)
                        :aspect state)
                    :op2 (s12tp / 贪污-01
                        :ARG0 (s12wo / person :refer-person 1st :refer-number singular)
                        :aspect performance)
                    :op3 (s12hv / have-91
                        :ARG1 s12wo
                        :ARG2 (s12qn / 钱 :mod (s12dy / 多) :mod (s12na / 那么))
                        :mode interrogative
                        :aspect state)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 称-01
    :ARG0 (s13p / person
        :name (s13n1 / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13b / and
        :op1 (s13c / identity-91
            :ARG1 (s13d / 捐-01
                :ARG0 (s13e / 人 :mod (s13gr / 每个))
                :ARG1 (s13f / umr-unknown)
                :aspect habitual)
            :ARG2 (s13g / 心意 :quant 1 :unit (s13fe / 份))
            :mod (s13du / 都)
            :temporal (s13h / 节骨眼
                :mod (s13zh / 这)
                :mod (s13jz / 救灾-01 :aspect activity))
            :aspect state)
        :op2 (s13i / 没有-01
            :ARG1 (s13q / 问题 :mod (s13k / 多少))
            :aspect state)
        :op3 (s13z / have-concessive-condition-91
            :ARG1 (s13m / 一心
                :ARG0 (s13n / person
                    :refer-person incl
                    :refer-number plural
                    :mod (s13tw / country :name (s13n2 / name :op1 "台湾")))
                :aspect state)
            :ARG2 (s13y / and
                :op1 (s13ww / 物质)
                :op2 (s13js / 精神))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1e :contained s1f)
               (document-creation-time :before s2x)
               (s2x :overlap s2b)
               (s2x :overlap s2e)
               (s2x :overlap s2l)
               (s2x :overlap s2t)
               (document-creation-time :before s3d1)
               (s3d1 :contained s3f)
               (document-creation-time :before s3d2)
               (s3d2 :contained s3f)
               (s3f :overlap s3d)
               (document-creation-time :before s4dt)
               (s4dt :contained s4c)
               (s4c :overlap s4r1)
               (s4c :overlap s4r2)
               (s4c :overlap s4r3)
               (s4c :overlap s4r4)
               (s4c :overlap s4o1)
               (s4c :overlap s4o2)
               (s4c :overlap s4ss)
               (present-reference :overlap s4z)
               (document-creation-time :before s5b)
               (s5b :overlap s5v)
               (s5b :after s5p)
               (document-creation-time :before s6i)
               (s6i :before s6f)
               (document-creation-time :before s7tq)
               (s7tq :contained s7f)
               (document-creation-time :before s7yr)
               (s7yr :contained s7h)
               (document-creation-time :before s9d)
               (s9d :contained s9b)
               (s9b :overlap s9s)
               (s9b :before s9w)
               (document-creation-time :before s10dt)
               (s10dt :contained s10j)
               (s10v :before s10c)
               (s10c :before s10i)
               (s10i :before s10j)
               (s10t :overlap s10x)
               (document-creation-time :before s11d)
               (s11d :contained s11a)
               (s11a :overlap s11c)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (s12d :before s12q)
               (s12q :before s12k)
               (document-creation-time :before s13a)
               (s13a :overlap s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1d)
            (author :full-affirmative s2x)
            (author :full-affirmative s2b)
            (author :full-affirmative s2e)
            (author :full-affirmative s2l)
            (author :full-affirmative s2t)
            (author :full-affirmative s2h)
            (author :full-affirmative s3f)
            (author :full-affirmative s3d)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r1)
            (author :full-affirmative s4r2)
            (author :full-affirmative s4r3)
            (author :full-affirmative s4r4)
            (author :full-affirmative s4o1)
            (author :full-affirmative s4o2)
            (author :full-affirmative s4s)
            (author :full-affirmative s4ss)
            (author :full-affirmative s4z)
            (author :full-affirmative s5b)
            (author :full-affirmative s5h)
            (author :full-affirmative s5v)
            (author :full-affirmative s5p)
            (author :full-affirmative s5w)
            (author :full-affirmative s5y)
            (author :full-affirmative s6f)
            (author :full-affirmative s6i)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s7r)
            (author :full-affirmative s7r2)
            (author :full-affirmative s9b)
            (author :full-affirmative s9s)
            (author :full-affirmative s9w)
            (author :full-affirmative s10b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10s)
            (author :full-affirmative s10m)
            (author :full-affirmative s10v)
            (author :full-affirmative s10i)
            (author :full-affirmative s10j)
            (author :full-affirmative s10x)
            (author :full-affirmative s10y)
            (author :full-affirmative s10u)
            (author :neutral-affirmative s10xi)
            (author :partial-affirmative s10zu)
            (author :neutral-affirmative s10zo)
            (author :full-affirmative s11a)
            (author :full-affirmative s11c)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12d)
            (author :full-affirmative s12l)
            (author :full-affirmative s12q)
            (author :full-affirmative s12k)
            (author :full-affirmative s12y)
            (author :full-affirmative s12ty)
            (author :neutral-affirmative s12ju)
            (author :neutral-affirmative s12yd)
            (author :full-negative s12tp)
            (author :full-affirmative s12hv)
            (author :full-affirmative s12dz)
            (author :full-affirmative s13a)
            (author :full-affirmative s13c)
            (author :full-affirmative s13d)
            (author :full-negative s13i)
            (author :full-affirmative s13m)
            (author :full-affirmative s13jz))
    :coref ((s1d :same-event s2h)
            (s1d :same-event s3d)
            (s1d :same-event s4e)
            (s1d :same-event s5eq)
            (s1d :same-event s6e)
            (s9p :same-entity s10p)
            (s12z :same-entity s13p)
            (s12w :same-entity s12w)))

Correction to the coref group above: the last triple, `(s12w :same-entity s12w)`, links a node to itself and must be dropped. The coref group should read:

    :coref ((s1d :same-event s2h)
            (s1d :same-event s3d)
            (s1d :same-event s4e)
            (s1d :same-event s5eq)
            (s1d :same-event s6e)
            (s9p :same-entity s10p)
            (s12z :same-entity s13p))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; 发生-01 :time date-entity; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :ARG1 近海; 发生-01 :temporal date-entity; date-entity :dayperiod 上午
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location ... (42 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 geographical-coordinate-entity; geographical-coordinate-entity; geographical-coordinate-entity :lat 23.77; geographical-coordinate-entity :long 121.66; 位于-01 :aspect state; 震级 :possessor 地震; seismic-quantity :mod ML; ML; identity-91 :aspect state; and :op4 观测-01 ... (22 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :temporal 期间; 发布-01 :time and; and :op1 date-entity; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24 ... (1 more)
  you have, the gold does not: 警报 :mod 级; 级; 级 :mod 国家; 国家; 发布-01 :place 台; 台; 台 :mod 全; 全; 发布-01 :temporal and; and :op1 期间; date-entity :time "7h58m18s"; and :op3 date-entity; date-entity :time "24s"; 发布-01 :mod 共 ... (1 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; 留置-01 :ARG1 人; 失联-01 :ARG1 人; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01 :ARG1 房屋 ... (18 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该次; 该次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; 留置-01 :ARG0 人; 失联-01 :ARG0 人; 造成-01 :place 台; 台; 台 :mod 全; 全; date-entity :time "11h45m"; and :op2 or; or ... (28 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: 停驶-01 :ARG1 and; and :op2 高铁; 高铁; 业者 :quant 多家; 多家; 接驳-01 :ARG1 人潮; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时; 启动-01 :mod 后续; and :cause 适逢-01; 高峰 :mod 通勤 ... (2 more)
  you have, the gold does not: 停驶-01 :ARG0 and; and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; 停驶-01 :cause 适逢-01; 时段 :mod 通勤; 适逢-01 :aspect state; 业者 :quant 多; 多; 业者 :unit 家; 家; 接驳-01 :mod 临时 ... (5 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (9 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达-01 :ARG1 地震; 达-01; 达-01 :ARG0 规模; 规模; 达-01 :ARG1 seismic-quantity; seismic-quantity :quant 7.0以上; 7.0以上; 发生-01 :ARG1 country; country; country :name name; 发生-01 :temporal 间; 间 ... (18 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; have-org-role-91 :aspect state; 贴出-01 :place platform; 贴出-01 :time date-entity ... (20 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 委员; county :part 委员; name :op2 "县"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; 状况 :possessor 自家 ... (26 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 收礼-01 :aspect performance; identity-91 :mod 都; 都; 移除-01 :ARG0 individual-person; individual-person ... (40 more)
  you have, the gold does not: 网友 :mod 大批; 大批; 收礼-01 :ARG0 person; 收礼-01 :extent 手软; identity-91 :ARG1 thing; thing; 移除-01 :ARG0 person; 表示-01 :ARG0 person; and :op1 惜福-01; 惜福-01; 惜福-01 :ARG0 person; person; 惜福-01 :temporal 自古以来; 自古以来 ... (13 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party; name; name :op1 "议会" ... (10 more)
  you have, the gold does not: 议员 :unit 位; 位; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-organization; name :op2 "议会"; name :op3 "民主"; name :op4 "进步"; name :op5 "党"; name :op6 "党团"; have-org-role-92 :ARG3 总召; 捐出-01 :ARG0 人; 人; 人 :mod 每 ... (9 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person ... (79 more)
  you have, the gold does not: and :op1 称-01; 称-01; 称-01 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party ... (78 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02; 称-02 :ARG0 person; 称-02 :ARG1 and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91 ... (10 more)
  you have, the gold does not: 称-01; 称-01 :ARG0 person; 称-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 节骨眼 :mod 救灾; 捐-01 :aspect habitual; identity-91 :ARG2 心意; identity-91 :aspect state ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)) ... (56 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (document-creation-time :before 观测-01(s2)); (发生-01(s1) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (document-creation-time :before 发布-01(s3)); (date-entity(s3) :contained 发布-01(s3)); (发生-01(s1) :overlap 发布-01(s3)); (地震(s1) :same-event 地震(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 造成-01(s4)); (document-creation-time :before 倒塌-01(s4)); (document-creation-time :before 半倒-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (author :full-affirmative 受到-01(s4)); (author :full-affirmative 严重-01(s4)); (地震(s1) :same-event 地震(s4)); (停驶-01(s5) :before 启动-01(s5)); (author :full-affirmative 疏运-01(s5)); (地震(s1) :same-event 地震(s5)); (地震(s1) :same-event 地震(s6)); (document-creation-time :before temporal-quantity(s7)); (document-creation-time :before date-entity(s7)); (date-entity(s7) :contained identity-91(s7)); (author :full-affirmative 达-01(s7)) ... (34 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震-01; 地震-01 :aspect performance; 发生-01 :ARG1 近海; name :op1 "花莲"; name :op2 "县"; country :part county; country; country :name name; name; 发生-01 :temporal date-entity
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location ... (42 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 geographical-coordinate-entity; geographical-coordinate-entity; geographical-coordinate-entity :lat 23.77; geographical-coordinate-entity :long 121.66; 位于-01 :aspect state; 震级 :possessor 地震-01; 地震-01; 地震-01 :aspect performance; seismic-quantity :mod ML; ML ... (33 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 期间 :op1 地震; 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24 ... (1 more)
  you have, the gold does not: 警报 :mod 级; 级; 级 :mod 国家; 国家; identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :time "7h58m18s"; date-entity :time "7h58m24s"; 发布-01 :place 台; 台; 台 :mod 全; 全; 发布-01 :mod 共 ... (4 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; and :op1 罹难-01; 罹难-01 :ARG1 人; and :op2 受伤-01; 受伤-01 :ARG1 人; and :op3 留置-01; and :op4 失联-01; 失联-01 :ARG1 人 ... (21 more)
  you have, the gold does not: and :op1 造成-01; 造成-01 :ARG0 地震-01; 地震-01; 地震-01 :mod 该; 该; 地震-01 :mod 次; 次; 地震-01 :aspect performance; and :op1 人; 罹难-01 :ARG0 人; and :op2 人; 受伤-01 :ARG0 人; and :op3 人; and :op4 人 ... (39 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: 停驶-01 :ARG1 and; and :op2 高铁; 高铁; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01 :ARG1 人潮; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时 ... (7 more)
  you have, the gold does not: 停驶-01 :ARG0 and; and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; 停驶-01 :cause 适逢-01; 适逢-01 :ARG0 时; 发生-01 :ARG0 地震-01; 地震-01; 地震-01 :aspect performance; 发生-01 :aspect performance; 适逢-01 :aspect state; 业者 :quant 多 ... (12 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 影响-01 :ARG0 地震; 地震; 封闭-01 :aspect performance
  you have, the gold does not: 影响-01 :ARG0 地震-01; 地震-01; 地震-01 :aspect performance; 影响-01 :ARG1 and; 封闭-01 :aspect state
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name ... (15 more)
  you have, the gold does not: 发生-01 :ARG0 地震-01; 地震-01; 地震-01 :quant 7; 地震-01 :unit 次; 地震-01 :mod 规模; 规模; 达-01 :ARG0 规模; 达-01; 达-01 :ARG1 at-least; at-least; at-least :op1 7.0; 达-01 :aspect state; 地震-01 :aspect performance; 发生-01 :ARG1 country ... (28 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; have-org-role-91 :aspect state; 贴出-01 :place platform; 贴出-01 :time date-entity ... (20 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 委员; county :part 委员; name :op2 "县"; 状况 :possessor 自家 ... (29 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01 :ARG1 and; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 批评-01 :temporal 后; 移除-01 :ARG0 individual-person; individual-person ... (34 more)
  you have, the gold does not: consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG1 批评-01; 网友 :mod 大批; 大批; 批评-01 :ARG1 person; 批评-01 :ARG2 and; 收礼-01 :ARG0 person; 收礼-01 :extent 手软; identity-91 :aspect state; 遭到-01 :temporal 后; 遭到-01 :aspect performance; 移除-01 :ARG0 person; 移除-01 :temporal 随后 ... (34 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name; 捐出-01 :manner 每人 ... (5 more)
  you have, the gold does not: 议员 :unit 位; 位; have-org-role-92 :ARG1 议员; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "议会"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 党团; political-party :part 党团; have-org-role-92 :ARG3 总召; 捐出-01 :ARG0 人 ... (11 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person ... (84 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party ... (84 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02; 称-02 :ARG0 person; 称-02 :ARG1 and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 救灾 ... (15 more)
  you have, the gold does not: 称-01; 称-01 :ARG0 person; 称-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 umr-unknown; umr-unknown; 捐-01 :aspect habitual; identity-91 :ARG2 心意 ... (31 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 疏运(s5)); (author :full-affirmative 启动-01(s5)) ... (59 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (author :full-affirmative 地震-01(s1)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 地震-01(s2)); (地震-01(s1) :same-event 地震-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 发布-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap 地震-01(s3)); (author :full-affirmative 地震-01(s3)); (地震-01(s1) :same-event 地震-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)) ... (58 more)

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
