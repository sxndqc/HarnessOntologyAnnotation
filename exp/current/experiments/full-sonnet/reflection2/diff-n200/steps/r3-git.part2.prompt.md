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

- **Use PropBank numbered arguments.** Look up every predicate and use the `:ARG0`/`:ARG1`/`:ARG2` numbers PropBank gives. Never put `:actor`, `:theme`, `:undergoer`, `:experiencer`, `:recipient`, `:goal` or `:source` on a predicate whose roleset numbers that participant.
- **Senses: always run the lookup, and use `-01` (or the right sense) whenever PropBank has the lemma.** Run 2 again wrote -00 for lemmas that have -01:
  - 限于-01 (ARG0 theme, ARG1 range) and 限于-02 (ARG0 thing limited, ARG1 theme, ARG2 predicate)
  - 服务-01, 来自-01 (ARG0 the thing, ARG1 the source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01
  - 加入-02 (ARG0 agent, ARG1 theme, ARG2 what it is added into), 设-01 (ARG1 thing set up, ARG3 location)
  - 追溯-02 (ARG0 thing, ARG1 what it goes back to), 属-02 (ARG0 owner, ARG1 what belongs)
  - From earlier documents: 指出-01, 开火-01, 投诉-01, 饶恕-01, 行动-01, 援助-01, 空袭-01, 袭击-01, 废除-01, 执政-01, 同-01.
  - Use `-00` only after the lookup comes back empty: 遇袭-00, 送院-00, 停驶-00, 相隔-00, 建坊-00, 回放-00, 告吹-00.
  - Use the lemma as written when PropBank has it: 改为-01 (not 改-01; ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 不治身亡-01, 致力于-01.
- **A verb compound that PropBank lacks, but whose verb part it has, becomes that verb.**
  - 获批 → 批-01 (:ARG1 申请)
  - 批予 → (批-01 :ARG1 (予-01 :ARG2 recipient))
  - 售予 → 售-01 :ARG2 buyer
  - 掉往 / 调往 → 调往-01
  - 启播 → (启-01 :ARG1 (播-01))
  - Do not split single noun tokens.
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Examples:
  - 大-01 :ARG0 雨势; 有限-01 :ARG0 数目; 同-01 :ARG0 形式; 不同-01 :ARG0 (and :op1 X :op2 Y).
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - Exception: 高-02 takes :ARG1.
  - 位于-01 :ARG0 entity :ARG1 place. 浸泡-01 :ARG1 thing soaked :ARG2 water. 下 暴雨 → 下-05 :ARG0 暴雨.
- **Copulas and possession.**
  - 是 / 为 / 即 / 是指 (X is Y) → `identity-91` :ARG1 X :ARG2 Y. Never `have-role-91`; both runs wrote it for 城市 电视 是 … 电视台.
  - An appositive or a parenthetical gloss also goes through identity-91: (company "新 时代 传媒 集团" :ARG1-of (identity-91 :ARG2 (公司 :mod 子 :part company "新 时代 集团"))); 主 频道 （1 台） → :ARG1-of (identity-91 :ARG2 (台 :ord (ordinal-entity :value 1))).
- 拥有 / 具有 → `have-91`. 某地 有 N 座 X → exist-91. When the location is a part of an object (X 的 正面 / 背面 / 周围 有 Y), the gold used have-91 :ARG1 X :ARG2 Y :place (正面); 中国 民间 有 一种 习俗 → have-91 :ARG1 习俗 :place (民间). - Part-locations (正面, 背面, 周围, 中间, 下方) go under `:place` on the event, and the whole object stays the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 硬币 :ARG2 Y :place (正面)). Do not make 正面 :part-of 硬币 the argument.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`:** 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -. For 不同: one thing that 有 / 略有 不同 → 同-01 :polarity -, but 与 X 不同 (two things compared) → 不同-01 :ARG0 (and X Y). 不 一样 → 一样-01 :polarity - (not 同-01); 和 X 相同 → 相同-01. Exception: 无意 has its own roleset, 无意-01.
- **One graph per sentence line: never `multi-sentence`, never `and-but`, never a second top-level node.** Run 1 wrote multi-sentence again (sentence 30); run 2 wrote and-but in 6 sentences. A line with a colon or several clauses gets one `and` root with every clause under it.
- **Never write `:poss`, `:domain`, `:location`, `:modal-strength`, `between`, `date-interval`, `relative-position`, or English concepts such as before / after / night inside sentence graphs.** Write `:possessor` for a possessor, usually from the possessed thing: (牌照 :possessor company), (资产 :possessor company).
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:manner (x / 轮流)`, `:quant (x / 一些)`, `:season (x / 秋季)`, `:ARG3 (x / 父)`. Bare `:mod 最大`, `:manner 全面`, `:unit 年` or `:ARG3 姊妹台` are errors. Only numbers, `-`/`+`, quoted name strings and attribute values may stand bare.
- **Never join space-separated tokens into one concept, and never split a single token.**
- 有线 电视 → (电视 :mod 有线); 卫星 技术 → (技术 :mod 卫星); 少数 族裔 → (族裔 :mod 少数); 地面 广播 频道 → (频道 :mod (广播 :mod 地面)); 收费 电视 牌照 → (牌照 :mod (电视 :mod 收费)). Run 1 still joined 广播 范围, 摄影 用具, 节目 长度, 新文化 运动 and 最 早: each is two nodes (范围 :mod 广播), (运动 :mod 新文化), (长度 … 节目), (早 :degree 最).
  - The single token 新闻节目 stays one node; so do 该台 and 贞孝节烈.
  - Earlier cases: 人道 援助 → (援助-01 :mod 人道); 种族 灭绝 罪 → (罪 :mod (灭绝-01 :ARG1 种族)); 明清 二代 → (明清 :quant 二 :unit 代).
- **Classifiers become `:unit` on the counted noun, with the number as `:quant`.** Never drop the classifier; both runs dropped nearly all of them again.
- 一间 电视台 → :quant 1 :unit (间); 两条 频道 → :quant 2 :unit (条); 两项 交易 → :unit (项); 三套 电视剧 → :unit (套); 11 种 语言 → :unit (种); 一个 频道 → :unit (个); 两间 电视台; 7 名 工作者; 这座 牌坊 → :quant (这) :unit (座); 每个 人士 → (人士 :quant (每) :unit (个)); 一种 → :quant 一 :unit (种), never a 一种 node.
- Ordinals keep their classifier: 第三次 袭击 → `:ord (ordinal-entity :value 3 :unit (次))`. - A demonstrative or number fused with its classifier is split: 这种 金币 → (金币 :mod (这) :unit (种)); 多种 办法 → (办法 :quant (多) :unit (种)).
  - 连续 3 次 空袭 → `:frequency 3 :unit (次)`.
- **Numbers and measures.**
- Arabic digits stay numbers. A simple Chinese numeral is written in digits: 一 河 → :quant 1; 两 小时 → 2; 三 小时 → 3; 四 人 → 4; 六 名 → 6; 一百 → 100; 五百 年 → 500. Numbers with 万 / 亿 and vague amounts stay as written: "一亿五千万", 1760万, 4万多, 数十, 数, 几. Do not multiply them out.
  - 约 X → `:quant (约 :op1 X)`. 至少 X → :mod (至少). 超过 X → :mod (超过). Do not use more-than, less-than or at-least.
  - A measure on a noun goes straight on it: (粮食 :quant 100 :unit (公吨)).
  - A quantity concept (distance-quantity, temporal-quantity, monetary-quantity) is used only when the measure is itself an argument or a duration: 斥资 925 万 加元 → (斥资-01 :ARG2 (monetary-quantity …)). 7.2 级 → seismic-quantity.
- **`:medium` for languages and channels.**
  - 以 普通话 广播 → :medium (language "普通话").
  - 中文 电视(台) → (电视台 :medium (language :name "中文")); 越南语 节目 → (节目 :medium language).
  - 以 同一 讯号 / 以 有线 电视 接收 / 在 X 的 宽带 电视 系统 播放 → :medium.
  - Do not write `:manner` or `:instrument` for these, nor `:mod language`.
- **Discourse connectives.**
- 但 / 但是 / 不过 / 然而 / 却 → `but-91` (:ARG1 the first clause, :ARG2 the clause after 但). 虽然 … 但 → but-91 too. Contrastive 而 / 则 between parallel clauses → contrast-91, or just `and`. Two actors set against each other without a connective → contrast-91: 微软 、 Google 等 巨擎 陆续 投入 竞逐 ， 苹果 … 就 没有 新 产品 发布 → (contrast-91 :ARG1 投入-01 :ARG2 (发布-01 :polarity -)).
- Cause: 因为 / 由于 / 因 … 而 / 受 X 影响 而 → a `:cause` role on the result event, not have-cause-91: 受 地震 影响 而 封闭 → (封闭-01 :cause (影响-01 :ARG0 地震)); 神父 不能 祝福 …, 因为 上帝 不能 祝福 罪恶 → (祝福-01 … :cause (祝福-01 …)). When 导致 / 致使 is the verb of the clause (X 导致 Y), keep the verb: 导致-01 :ARG0 X :ARG1 Y.
- Reason or motivation for an agent's decision or a speaker's conclusion: 有见于, 见 …, 因此, 所以, 即 … 难以 …, 计划 因此 告吹 → `have-reason-91` (:ARG1 result, :ARG2 reason). Example: X ， 所以 没有 必要 Y → (必要-01 :polarity - :ARG1-of (have-reason-91 :ARG2 X)). Do not write have-cause-91 for 所以.
  - 令 X 得以 Y (result) → `:ARG2-of (have-reason-91 :ARG1 Y)`.
  - 除了 X 外 , (亦) Y → `(subtract-91 :ARG1 Y :ARG2 X)`. Not have-condition-91, not :pure-addition.
  - 以 / 为 + purpose → `:purpose`. 以 集中 发展 X → :purpose (发展-05 :manner (集中)).
- Sequences (随即, 然后, 于是, …后 …) → `consecutive`. This also applies with no connective, when the clauses report events one after another: 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 → (consecutive :op1 停产-01 :op2 中止-01); 染疫 ， 不得不 于 检疫 中心 渡过 圣诞 → consecutive. Use `and` only for clauses with no time order.
- 包括 A、B … → `(X :ARG0-of (包括-01 :ARG1 (and …)))`. A、B 等 X (examples of a category) → `(X :example (and A B))`, with no node for 等: 微软 、 Google 等 科技 巨擎 → (巨擎 :mod (科技) :example (and company company)). Never write `include-91` for 等, and never an `等` node or op (both runs still did, 4 times): 张维倩 等 28 位 议员 → (议员 :quant 28 :unit (位) :example (person …)); 道路 、 桥梁 、 学校 等 基建 → (and :op1 道路 :op2 桥梁 :op3 学校) or :example.
  - 其中 N → include-91 (:ARG1 subset, :ARG2 superset). 如 / 例如 → have-example-91.
- **Change of state, reorganization, conversion:**
  - 改组 为 Y / 转型 为 Y → `:end-state Y`, and 从 X → `:source X`. Example: (改组-01 :ARG1 牌照 :end-state company).
  - 原 属 X 的 牌照 → (牌照 :ARG0-of (属-02 :ARG1 X :mod (原))). 同属 X 的 Y → (Y :ARG1-of (属-02 :ARG0 X :mod (同))).
- **Localizers and time frames stay as Chinese concept nodes, with what they govern under `:op1`.**
- 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 启播 初期 → (初期 :op1 (启-01 …)); 两年 内 → (内 :op1 (temporal-quantity :quant 2 :unit (年))); 此后 → (后 :op1 此). 在/当 X 时 → :temporal (时 :op1 X); 近年 来 → :temporal (来 :op1 (近年)). Do not put the event directly under :temporal.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 当年 / 现时 / 当时 / 随后 / 后来 / 同时 → `:temporal (x / 当年)`.
- **Date-entities and times.**
- Clock time is a concept node with its own variable, written h + hours + m + minutes (+ s + seconds): `:time (s3t / h19m30)`, `:time (s1t / h07m58s09)`. Never "19:30", and never `:time (h19m30)` without a variable.
  - Day period, weekday and season are Chinese concept nodes: `:weekday (星期六)`, `:season (秋季)`, `:dayperiod (晚)`.
- 介乎 / between 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (s31d / date-entity :time (s31h / h10m00)) :op2 (s31d2 / date-entity :time (s31h2 / h12m00))))`: every hNNmNN node has its own variable. Evening times go to 24-hour form: 每晚 7 : 30 → h19m30, 当晚 11 : 30 → h23m30.
  - 每天 → `:frequency (每天)`. With a count (每天 播放 两次) → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
- Historical periods and ages → `:era`, on the event or on the entity, never :temporal or :mod: 在 清代 → :era (清代); 清代 当局 → (当局 :era (清代)); 封建 时代 → :era (时代 :mod 封建); 中国 古代 的 产物 → (产物 :era (古代 :place country)); 封建 社会 → (社会 :era (封建)).
- **Named entities.** One `:opN` per word token of the name. Quote marks “ ” and the middle dot · are NOT name tokens: 詹姆斯 · 巴顿 · 朗埃克 → :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克"; “ Apple Vision Pro ” → "Apple" "Vision" "Pro". Only the 《 》 title marks of program titles were kept once. Never glue tokens into one string. A word written as one token stays one :op ("新" "时代集团"). A trailing generic word that is part of the name is kept: "大" "温哥华" "地区", "温哥华" "市", "列治文" "时代坊" "商场". A model name plus its generic noun is one product name: (product :name (name :op1 "M2" :op2 "处理器")), "Mac" "电脑", "连花清瘟" "胶囊". Do not write 处理器 :mod M2.
- **Named-entity types used by the gold:**
  - TV stations, channels-as-companies and media groups (城市 电视, 世界 电视, 新 时代 电视, 新 时代 集团, 亚洲 电视, 国泰 电视, TVBS, 中央 电视台, 贝尔) → `company`. Never write `business`, or `电视台` / `集团` / `公司` with a `:name`.
  - Commissions and authorities (CRTC, 加拿大 视讯 委员会, 港府, 医管局) → `government-organization`. A parenthesized abbreviation is a node of its own, linked by identity-91.
  - A named program or channel (城市 2 高清 台, Talentvision II, 在 加 学 英语) → `broadcast-program`; a newscast may be `show`.
  - 台湾, 中国 大陆 ("中国" "大陆"), 香港, 加东, 加西 → `country-region`. 中国, 加拿大 → country. Cities → city. Provinces → province. 大 温哥华 地区 → local-region :part-of province, and the city :part-of the region.
  - Streets → `road`. Malls and buildings → `building`. Hospitals → facility.
  - Persons → `individual-person`. Languages → `language`.
- From earlier documents: 世界中央厨房 and 联合国 X → international-organization; 加沙 → local-region; 哈马斯 / 国防军 → armed-organization; 缅军 → military; storms → natural-disaster; wars → war. A named attack or operation by one side (阿克萨 洪水 行动) → event.
- **Roles and relations.** Use have-org-role-92 for a person or office in an organization, and have-rel-role-92 for kin, colleague, sister station and the like.
  - X 之父 → (X :ARG1-of (have-rel-role-92 :ARG2 child :ARG3 (父))).
- have-org-role-92 always hangs from the person as `:ARG1-of`, with :ARG2 the organization and :ARG3 the title: 政务司 司长 陈国基 → (individual-person :name … :ARG1-of (have-org-role-92 :ARG2 (government-organization :name (name :op1 "政务司")) :ARG3 (司长))); 副 司长 → :ARG3 (副司长); 该台 的 股东 → (股东 :ARG1-of (have-org-role-92 :ARG2 台)).
  - 姊妹台 → identity-91 :ARG2 (姊妹台 :possessor X).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
  - Never use :ARG0-of on these rolesets.
- **Pronouns and demonstratives:** 该台 → (台 :mod 该) or the token 该台. 之 / 它 → (thing :refer-person 3rd :refer-number singular). 他们 → person 3rd plural. Do not write `电视台 :refer-person 3rd`.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs (创办-01 under 申请 has no ARG0 unless one is written).
- **Adverbs written in the sentence become `:mod` concepts:** 亦, 又, 仍, 已, 遂, 再次, 重新, 再度, 一直, 分别, 主要, 重点, 全面, 还. Modal auxiliaries (应, 应该, 可, 可以, 能, 能够, 不能, 必须, 要, 会, 将, 才能) get NO node: write only the event, with `:polarity -` for 不 / 不能 / 不应 / 无法 (无法 提早 预告 → 预告-01 :polarity -), and let the doc-level modal triple carry the modality. Tense and aspect adverbs 正 / 正在 / 曾 / 已经 and particles 了 / 着 / 过 get no node either: the :aspect and the temporal triples carry them. The runs still wrote :mod 正, 正在, 曾, 必须, 能够, 可. Only a modal that is the main predicate becomes a roleset (不 宜 提供 → 宜-01 :ARG1 提供-01).
  - 很 / 非常 → `:degree`.
  - 最 大 / 最 高 → `(have-degree-91 :ARG1 X :ARG2 (大) :ARG3 (最))`.
- **Clause-level adjectives are events with a sense, not have-mod-91.** X 为 一 小时 (a length) → identity-91.
- A heading line is a bare noun node with no sense and no aspect.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.** Never use an event as conceiver (run 2 wrote s8y :full-negative s8p, s14p :partial-affirmative s14s, s16i :full-negative s16f).
  - Negated events → `(author :full-negative X)`.
  - Events under 计划 / 申请 / 要求 / 表示 → `(author :full-affirmative X)`.
  - `neutral-affirmative` only for an explicit 可 / 可能 / 可以 on that very event (前者 可 … 接收; 历史 可 追溯).
  - 难以 → partial-negative.
- **Aspect:**
  - Single completed past acts → performance.
  - Ongoing past situations → state or activity.
  - Customs, broadcasts and schedules (每天 播放, 主要 播放) → habitual.
  - Plans and attempts (计划) → endeavor; the planned event → process.
- **Temporal dependency:**
  - Past events: `(document-creation-time :before X)`. Never `(document-creation-time :after …)`; run 1 wrote it for every date.
- A dated event: `(document-creation-time :before DATE)` plus `(DATE :overlap EVENT)`, which the gold used for dates in doc 12, not :contained. Chain the other events of the sentence to the main one with :overlap / :before / :after.
  - Present states and general facts → `(document-creation-time :overlap X)`.
  - Order clauses in the same sentence with :overlap / :after / :before, one parent per event.
- **Coreference: link only a few clear repeated mentions of a named entity or of a pronoun / 该 X to its antecedent.** Gold news documents of 15–16 sentences (a storm report, a war report) had 2 and 5 links, while the runs wrote 17–28. Never chain a generic noun (暴雨, 政府, 当局) or an event through the document.
- Exception, long encyclopedic articles about one station or monument, with many 该台 / 这座 X mentions: the gold linked the topic entity in almost every sentence (26 links in 25 sentences; 57 in 31). Link each later mention of the topic to the first mention, and the second main organizations (CRTC, the parent company) when they recur; write `:subset-of` from each of two deals to 两项 交易. Short articles do not get this: a 10-sentence coin article had only 3 gold links, a product news story 1, a social-issue report 0. There, link only a 这种 X / 该 X back to its antecedent and a named person to a later pronoun. Never link a product to a differently described object (装置 → 显示器 → 头盔), and never link inside one sentence.
  - Never coref inside one sentence, never coref a node to itself, never coref a name node, and do not chain generic common nouns (节目, 牌照, 移民).
- **Reported speech:** the content of 称 / 表示 / 认为 / 指出 goes under :ARG1. 根据 / 据 X → `:ARG1-of (have-source-91 :ARG2 X)` on the reported clause. Do not make 根据 or 说 the root.
- More named-entity types used by the gold: 维基 新闻 (a news outlet) → `newspaper`, not company. Holidays (圣诞, 元旦) → `festival` with a name.
- **Prices.** X 定价 N 美元 / 价格 为 N 美元, said of a product → (X :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant N :unit (美元)))) on the product node. Do not make a separate and-clause with 定价-01 or identity-91.
- Material adjectives (银质, 铜质, 金质, 木制) → `:material`: (硬币 :material (银质)), not :mod.
- **Coref, count:** the gold linked only 0–4 pairs in each 8–18-sentence news document, and only 8 in a 29-sentence war report, while the runs wrote 60+. Write at most about one link per 3–4 sentences. Link: a 该 X / 这场 X back to its antecedent (该 组织 → 世界 中央 厨房), and repeated mentions of the one central event (这场 袭击 → 空袭, 事发 → 空袭, 本次 空袭 → 空袭), with :subset-of from a single strike to the strikes as a whole. Never chain the main organization, the country, a place or a convoy through every sentence; never link a generic noun (地震, 神父, 学生, 政府, 车队), an entity to an event, or two nodes in the same sentence.
- **A fronted framing clause is subordinate, not an `and` sibling.** The main clause is the root: 随着 X ， Y → (Y :temporal (随着 :op1 X)); 面对 X ， Y → (Y :condition (面对-01 :ARG1 X)) or :temporal; 因 地震 发生 时 适逢 高峰 → (适逢-01 :ARG1 高峰 :temporal (时 :op1 (发生-01 …))).
- 据 X 显示 / 报告 / 称 , Y → keep the verb as the root: (显示-01 :ARG0 X :ARG1 Y), 据 联合国 观察员 报告 , Y → (报告-01 :ARG0 (观察员 …) :ARG1 Y), not have-source-91. Use have-source-91 only for a bare 根据 / 据 X (的 说法) with no verb.
- 梵蒂冈 (as speaker or issuer) → `country`, not government-organization. A pope or bishop: (person :ARG1-of (have-org-role-92 :ARG2 (religious-organization …) :ARG3 (教宗))), not 教宗 as :mod.
- 无需 / 不必 / 不用 + V → the verb with `:polarity -` and no 需要 node: 大部分 上班族 无需 上班 → (上班-01 :ARG0 上班族 :polarity -). 没有 必要 as the predicate stays 必要-01 :polarity -.
- 开始 / 继续 + V: the main verb is the head and the aspectual verb hangs from it as `:ARG1-of`: 缅军 开始 面临 问题 → (面临-01 :ARG0 缅军 :ARG1 问题 :ARG1-of (开始-01)); 行动 继续 进行 → (进行-01 :ARG1 war :ARG1-of (继续-01)). Do not make 开始 the root or a :mod.
- More senses the runs wrote as -00 although PropBank has them: 用于-01 (ARG1 thing used, ARG2 use), 用以-01 (ARG0 thing, ARG1 use: 用以 存放 粮食 的 仓库 → (仓库 :ARG0-of (用以-01 :ARG1 (存放-01))), not :purpose), 以为-01 (ARG0 thinker, ARG1 belief), 犯下-01, 移送-01 (ARG2 destination), 运-02 (ARG2 destination, ARG3 origin), 作为-02 (ARG0 thing, ARG1 what it serves as), 按照-01, 混入-01 (ARG0 enterer, ARG1 what is entered), 简称-01 (ARG1 thing, ARG2 abbreviation), 营养不良-01, 脱水-01, 予以-01, 遭到-01, 获-01. 不治 身亡 → 不治身亡-01 (not 身亡-01 plus 治 :polarity -).
- Light verbs: 予以 / 遭到 / 获 + event keep their own roleset with the event as :ARG1: 予以 反击 → (予以-01 :ARG0 X :ARG1 (反击-01)); 遭到 袭击 → (遭到-01 :ARG0 victim :ARG1 (袭击-01)); 获 以色列 指定 → (获-01 :ARG0 道路 :ARG1 (指定-01 :ARG0 country)). But 进行 + V is dropped: 进行 影像 分析 → (分析-01 :ARG1 影像); 对 X 进行 袭击 → (袭击-01 :ARG1 X).
- A role noun with its organization and no named person stays the head, with the noun as :ARG3: 联合国 国际法院 法官 → (法官 :ARG3-of (have-org-role-92 :ARG2 (international-organization …))); 联合国 观察员 → (观察员 :ARG3-of (have-org-role-92 :ARG2 org)). Never :ARG2-of with the organization as ARG1, never :part-of.
- Nationality: X 籍 → (nationality :name (name :op1 "X")): 澳大利亚 籍 的 工作者 → (工作者 :mod (nationality :name "澳大利亚")); 美加 籍 / 美国 和 加拿大 双重 国籍 → and of two nationality nodes. Never a joined concept such as 澳大利亚籍. 巴勒斯坦 人 → (person :mod (country :name "巴勒斯坦")).
- 遇难者 中 1 人 为 …, 1 人 来自 …, 3 人 来自 … → one (include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 …) :ARG2 (遇难者)), each person with its own clause under it; not :part-of on each person. 是否 → (truth-value :polarity-of X), not :polarity umr-unknown: 调查 事件 是否 涉及 罪行 → (调查-01 :ARG1 (truth-value :polarity-of (涉及-01 …))).
- 以军 → (军队 :possessor (country :name "以色列")), not a name "以军" and not a bare 以军 node. 以方 / 他们 referring back to a country or army in the same sentence re-use that variable. 以色列 国防军 → (armed-organization :name (name :op1 "国防军")) with country 以色列 as its possessor. 至 DATE → :temporal (至 :op1 (date-entity …)).
- More senses that PropBank has: 达不到 → 达到-01 :polarity -; 落地-01 (ARG0 thing landing), 查访-01, 上报-01 (ARG1 info, ARG2 reported to), 惨死-01 (ARG0), 褒扬-01 (ARG1 praised), 准许-01 (ARG0 allower), 附-01, 常用-01, 播出-01, 区分-01 (ARG0 the thing divided, ARG1 the kinds; the gold did not use -02), 转型-01 (ARG0 the thing transformed, :source / :end-state; not -03). 限于 + a verb → 限于-02 (:ARG0 thing, :ARG1 range, :ARG2 the verb): 限于 卑诗省 以内 广播 → (限于-02 :ARG0 company :ARG1 (以内 …) :ARG2 (广播-01)). 有见于 / 见 X → keep 见-01 :ARG0 agent :ARG1 X inside the have-reason-91 :ARG2.
- 获 X 发放 Y: 该台 于 1982 年 获 CRTC 发放 牌照 → (获-01 :ARG0 台 :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 CRTC))). Do not make 发放 the root.
- A 但 / 然而 that opens a sentence and contrasts with the previous sentence → but-91 with only :ARG2. Never put a variable from another sentence into a graph (run 1 wrote but-91 :ARG1 s9a).
- Money and fractions inside a quantity concept are multiplied out when 万 is its own token: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)); 半小时 → (temporal-quantity :quant 0.5 :unit (小时)). Never a (万 :quant 925) node. When 万元 is written as one token, keep it as the unit: 14 万元 → (monetary-quantity :quant 14 :unit (万元)); 50 万元 → :quant 50 :unit (万元).
- Name marks 「 」 are not name tokens: 「 Talentvision II 」 → :op1 "Talentvision" :op2 "II". A place written before an organization name goes under :place: 中国 中央 电视台 → (company :name (name :op1 "中央" :op2 "电视台") :place (country "中国")); 台湾 TVBS → (company "TVBS" :place (country-region "台湾")).
- More senses that PropBank has (runs wrote -00): 头戴-01 (ARG0 wearer, ARG1 thing worn on the head), 不得人心-01 (ARG0 thing described), 推移-01 (ARG0 time: 时间 推移), 入学-01 (ARG0), 震荡-01 (ARG0 thing shaken). 发挥失常 is not in PropBank → (发挥-01 :ARG0 X :manner (失常)). 开考 and 重考 are not in PropBank → -00.
- Definitional cleft X 是 (由) Y V … 的 (一种) Z: make the verb of the relative clause the root, with X as its argument, and drop the repeated head noun. 3 美元 金币 是 由 … 朗埃克 设计 ， … 获得 授权 ， … 生产 的 一种 金币 → (设计-01 :ARG0 person :ARG1 (金币 :ARG0-of 获得-01 :ARG1-of 生产-01)). Do not write identity-91 between 金币 and 一种 金币.
- A national legislature or government is a named government-organization: 国会 → (government-organization :name (name :op1 "国会")); 联邦 国会 → name "联邦" "国会"; 中国 政府 → (government-organization :name (name :op1 "政府") :mod (country :name "中国")). 地方 政府 (unnamed local governments) may stay (政府 :mod 地方).

## Edits so far (most recent last)

- applied modify: the old example had no variables and both runs copied it; run 1 also wrote evening times as h07m30
- applied add: both runs wrote -00 or the wrong sense for these in docs 11 and 12
- applied add: both runs made 发放-01 the root; the gold uses 获-01
- applied add: cross-sentence variable in run 1; the gold has but-91 with only ARG2
- applied modify: the doc 12 gold used 不同-01 for 与 X 不同; the old line contradicted the 不同-01 note
- applied modify: doc 11 gold used :era throughout; both runs wrote :temporal or :mod
- applied modify: run 1 joined space-separated tokens again
- applied modify: the runs left 每个 and 一种 unsplit
- applied add: the doc 12 gold multiplied these out; the runs wrote odd 万 nodes and a bare 半小时
- applied add: run 1 kept 「 」 as name tokens; run 2 glued 台湾 into the TVBS name
- applied modify: the doc 12 gold linked every date with :overlap; the runs used :contained
- applied modify: docs 11 and 12 golds have dense links to the topic entity; doc 11 runs under-linked
- applied add: the runs wrote -00 for lemmas PropBank has and kept 发挥失常 as one -00 predicate
- applied modify: the gold used consecutive for chronological clauses; both runs wrote and
- applied modify: the gold used contrast-91 for an implicit contrast; both runs wrote and
- applied modify: the gold kept the single token 万元 as the unit; the runs split it into 140000 元
- applied modify: run 2 turned 不 一样 into 同-01; the gold kept 一样-01
- applied add: the gold rooted doc 1 s1 in 设计-01; both runs wrote identity-91 between two 金币 nodes
- applied add: the gold in docs 1 and 3 used government-organization for 国会 and 政府; the runs wrote common nouns
- applied modify: the gold for docs 1-3 had 3, 1 and 0 links; the runs wrote 4-9 under the dense-link exception

The practice material is given to you in 5 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 5 (zh-t0013)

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
        :mod (s1n / 逆冲))
    :place (s1j / 近海
        :possessor (s1c / county
            :name (s1n2 / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country-region
                :name (s1n3 / name :op1 "台湾"))))
    :temporal (s1e / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod (s1u / 上午)
        :time (s1h / h07m58s09))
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
            :ARG0 (s2zx / 震中)
            :ARG1 (s2b / and
                :op1 (s2bei / 北纬
                    :quant 23.77
                    :unit (s2d1 / 度))
                :op2 (s2dong / 东经
                    :quant 121.66
                    :unit (s2d2 / 度)))
            :aspect state)
        :op2 (s2da / 达到-01
            :ARG0 (s2zj / 震级
                :mod (s2li / 里氏)
                :possessor (s2dz / 地震))
            :ARG1 (s2sq / seismic-quantity
                :quant 7.2
                :scale (s2ml / ML))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2sd / 深度
                :mod (s2sy / 震源))
            :ARG2 (s2dq / distance-quantity
                :quant 15.5
                :unit (s2qm / 千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :ARG1 (s2and / and
                :op1 (s2dz2 / 地震
                    :ARG1-of (s2h2 / have-degree-91
                        :ARG2 (s2zd / 烈度)
                        :ARG3 (s2zz / 最)
                        :ARG5 (s2fj / 地震分级
                            :possessor s2o))
                    :mod (s2q / 6强))
                :op2 (s2lu / 烈度
                    :quant 8
                    :mod (s2mj / 麦加利 :op1 (s2bt / 表))
                    :ARG1-of (s2id / identity-91
                        :ARG2 (s2v / VIII))))
            :place (s2p / 村
                :name (s2n5 / name :op1 "和平" :op2 "村")
                :part-of (s2xl / 乡
                    :name (s2n6 / name :op1 "秀林" :op2 "乡")
                    :part-of (s2hl / county
                        :name (s2n7 / name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3t / 台
        :mod (s3q / 全))
    :ARG1 (s3j / 警报
        :quant 2
        :unit (s3z / 则)
        :mod (s3g / 国家级))
    :temporal (s3a / 期间
        :op1 (s3d / 地震))
    :temporal (s3and / and
        :op1 (s3d1 / date-entity
            :time (s3h1 / h07m58s18))
        :op2 (s3d2 / date-entity
            :time (s3h2 / h07m58s24)))
    :mod (s3fb / 分别)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4d / 地震
            :mod (s4g / 该)
            :unit (s4c / 次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01
                :ARG0 (s4p1 / person
                    :quant 17
                    :unit (s4u1 / 人)))
            :op2 (s4s / 受伤-01
                :ARG0 (s4p2 / person
                    :quant 1155
                    :unit (s4u2 / 人)))
            :op3 (s4li / 留置-01
                :ARG1 (s4p3 / person
                    :quant 37
                    :unit (s4u3 / 人)))
            :op4 (s4sl / 失联-00
                :ARG0 (s4p4 / person
                    :quant 2
                    :unit (s4u4 / 人))))
        :place (s4t / 台
            :mod (s4q / 全))
        :temporal (s4j / 截至
            :op1 (s4e / date-entity
                :year 2024
                :month 4
                :day 13
                :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4dt / 倒塌-01
            :ARG0 (s4f / 房屋
                :quant (s4d1 / 多)
                :unit (s4dong / 栋))
            :aspect performance)
        :op2 (s4bd / 半倒-01
            :ARG0 s4f
            :aspect performance))
    :op3 (s4sh / 受到-02
        :ARG0 (s4ji / 基建
            :example (s4a2 / and
                :op1 (s4dl / 道路
                    :quant (s4xd / 许多))
                :op2 (s4qq / 桥梁)
                :op3 (s4wx / 流水线
                    :mod (s4wei / 维生))
                :op4 (s4xx / 学校)))
        :ARG1 (s4sun / 损毁-01
            :ARG1 s4ji
            :aspect performance)
        :ARG2 (s4cd / 程度
            :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4zy / 严重-01
        :ARG0 (s4zq / 灾情
            :possessor (s4db / 东部
                :part-of (s4tw / country-region
                    :name (s4n / name :op1 "台湾"))))
        :degree (s4zw / 最为)
        :ARG1-of (s4qz / include-91
            :ARG2 (s4zb / 灾情))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 停驶-00
        :ARG0 (s5b / and
            :op1 (s5x1 / 台铁北回线)
            :op2 (s5x2 / 高铁)
            :op3 (s5x3 / 捷运系统
                :mod (s5g / 各)))
        :cause (s5s / 适逢-00
            :ARG1 (s5sd / 时段
                :mod (s5tq / 通勤)
                :mod (s5gf / 高峰))
            :temporal (s5si / 时
                :op1 (s5fs / 发生-01
                    :ARG0 (s5dz / 地震))))
        :mod (s5yd / 一度)
        :mod (s5qm / 全面)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5k / 业者
            :mod (s5ky / 客运)
            :quant (s5dj / 多)
            :unit (s5jj / 家))
        :ARG1 (s5jz / 接驳
            :mod (s5ls / 临时)
            :purpose (s5sy / 疏运-00
                :ARG1 (s5r / 人潮
                    :mod (s5tqn / 通勤))))
        :mod (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6z / 中横公路)
        :op2 (s6s / 苏花公路)
        :op3 (s6g / 苏花改))
    :cause (s6y / 影响-01
        :ARG0 (s6d / 地震))
    :mod (s6j / 均)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7d / 地震
            :quant 7
            :unit (s7c / 次)
            :ARG1-of (s7da / 达到-01
                :ARG0 (s7gm / 规模)
                :ARG1 (s7sq / seismic-quantity
                    :quant 7.0
                    :scale (s7m / 级))
                :mod (s7yu / 以上)))
        :place (s7tw / country-region
            :name (s7n / name :op1 "台湾"))
        :temporal (s7jq / 间
            :op1 (s7tq / temporal-quantity
                :quant 50
                :unit (s7nn / 年)
                :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7z / 地震
            :mod (s7zj / 最近)
            :quant 1
            :unit (s7c2 / 次)
            :mod (s7zl / 震级 :mod (s7y2 / 以上)))
        :ARG2 (s7h / 地震
            :name (s7n2 / name :op1 "恒春")
            :temporal (s7d2 / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9o / have-org-role-92
                :ARG2 (s9l / government-organization
                    :name (s9nl / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9lw / 立法委员))
            :mod (s9gm / nationality
                :name (s9ng / name :op1 "中国" :op2 "国民党")))
        :ARG1 (s9z / 状况
            :mod (s9zq / 灾情)
            :possessor p9self)
        :ARG2 (s9fb / product
            :name (s9nf / name :op1 "Facebook"))
        :temporal (s9d / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9s / 散落-00
        :ARG0 (s9w / 物品
            :place (s9wz / 屋中))
        :ARG1 (s9y / 地
            :quant 1)
        :aspect performance)
    :op3 (s9w2 / 外宿-00
        :ARG0 (s9a2 / and
            :op1 (s9p3 / person
                :refer-person 3rd
                :refer-number singular)
            :op2 (s9q / individual-person
                :name (s9n3 / name :op1 "徐榛蔚")
                :ARG1-of (s9r / have-rel-role-92
                    :ARG2 s9p3
                    :ARG3 (s9qz / 妻子))
                :ARG1-of (s9o2 / have-org-role-92
                    :ARG2 (s9l2 / government-organization
                        :name (s9nl2 / name :op1 "花莲" :op2 "县"))
                    :ARG3 (s9xz / 县长))))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10p / 批评-01
        :ARG0 (s10w / 网友
            :mod (s10d / 大批))
        :ARG1 (s10v / 视频)
        :ARG2 (s10q / and
            :op1 (s10q1 / 收礼收到手软)
            :op2 (s10q2 / 民脂民膏))
        :temporal (s10h / 后
            :op1 (s10fb / 发布-01
                :ARG1 s10v))
        :aspect performance)
    :op2 (s10y / 移除-00
        :ARG0 (s10f / individual-person
            :name (s10n / name :op1 "傅崐萁"))
        :ARG1 s10v
        :temporal (s10sh / 随后)
        :aspect performance)
    :op3 (s10b / 表示-01
        :ARG0 s10f
        :ARG1 (s10c / and
            :op1 (s10x / 惜福-00
                :ARG0 (s10wm / person
                    :refer-person 1st
                    :refer-number plural)
                :temporal (s10zg / 自古以来
                    :op1 (s10zz / 大灾大难)))
            :op2 (s10xz / 息灾-00
                :ARG1-of (s10cc / have-reason-91
                    :ARG2 s10x))
            :op3 (s10hy / 祸延-00
                :ARG0 (s10ky / 口业
                    :mod (s10rh / 任何))
                :ARG1 (s10zs / 子孙)))
        :ARG2 (s10mt / 媒体)
        :temporal (s10d3 / date-entity :day 6)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11y / 议员
        :quant 28
        :unit (s11w / 位)
        :example (s11z / individual-person
            :name (s11n / name :op1 "张维倩")
            :ARG1-of (s11o / have-org-role-92
                :ARG2 (s11d / political-organization
                    :name (s11nd / name :op1 "民主" :op2 "进步" :op3 "党")
                    :part-of (s11yh / 议会
                        :possessor (s11xb / city
                            :name (s11nx / name :op1 "新北市"))))
                :ARG3 (s11zh / 总召))))
    :ARG1 (s11j / 捐-01
        :ARG0 s11y
        :ARG1 (s11xs / 薪资
            :quant 2000
            :unit (s11yu / 元)
            :mod (s11mr / 每人))
        :ARG1-of (s11sum / sum-of
            :op1 (s11mq / monetary-quantity
                :quant 56000
                :unit (s11ye / 元)))
        :aspect performance)
    :temporal (s11d2 / date-entity
        :month 4
        :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 称-02
        :ARG0 (s12w / individual-person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12o / have-org-role-92
                :ARG2 (s12g / individual-person
                    :name (s12n2 / name :op1 "张启楷")
                    :ARG1-of (s12o2 / have-org-role-92
                        :ARG2 (s12p / political-party
                            :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                        :ARG3 (s12lw / 立法委员)))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12t / 离谱-01
            :ARG0 (s12je / 金额
                :mod (s12m / monetary-quantity
                    :quant 56000
                    :unit (s12yu / 万元)))
            :degree (s12tai / 太)
            :aspect state)
        :ARG1-of (s12dui / 对比-01
            :ARG0 s12w
            :ARG1 (s12jm / 捐-01
                :ARG0 (s12zy / 职员
                    :mod (s12qt / 全体)
                    :part-of (s12yh / 议会
                        :possessor (s12jmx / county
                            :name (s12n4 / name :op1 "金门县"))))
                :ARG1 (s12sr / 薪资所得
                    :quant 1
                    :unit (s12ri / 日))
                :aspect performance))
        :aspect performance)
    :op2 (s12z / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言
            :possessor s12w)
        :ARG2 (s12ls / 勒索
            :mod (s12dd / 道德))
        :temporal (s12qh / 其后)
        :mod (s12gf / 广)
        :aspect performance)
    :op3 (s12y / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12k / individual-person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12o3 / have-org-role-92
                    :ARG2 s12p
                    :ARG3 (s12zx / 主席)))
            :temporal (s12rq / 任内
                :op1 (s12tb / 台北市长))
            :ARG1-of (s12bp / 批评-01)
            :topic (s12td / 讨厌-01
                :ARG0 s12k
                :ARG1 (s12jt / 捐-01
                    :ARG1 (s12xs / 薪水
                        :quant 1
                        :unit (s12yg / 个月))
                    :condition (s12yd / 遇到-01
                        :ARG1 (s12zh / 灾难
                            :example (s12dz / 地震))))
                :degree (s12zu / 最)
                :ARG1-of (s12q / have-reason-91
                    :ARG2 (s12nw / and
                        :op1 (s12tz / 贪污-00
                            :ARG0 s12k
                            :polarity -)
                        :op2 (s12qq / 钱
                            :quant (s12nm / 那么多))))))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person
        :name (s13n / name :op1 "张启楷")
        :mod (s13br / 本人))
    :ARG1 (s13a / and
        :op1 (s13x / 心意
            :mod (s13yf / 一份)
            :possessor (s13r / 人
                :quant (s13m / 每个))
            :temporal (s13jg / 节骨眼
                :mod (s13jz / 救灾)))
        :op2 (s13w / 问题
            :polarity -
            :mod (s13ds / 多少))
        :op3 (s13y / 一心
            :ARG0 (s13t / 台湾人
                :mod (s13z2 / 咱)
                :mod (s13dj / 大家))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1e :overlap s1f)
               (document-creation-time :before s2x)
               (s1f :overlap s2x)
               (s2x :overlap s2w)
               (s2x :overlap s2da)
               (s2x :overlap s2i)
               (s2x :overlap s2ob)
               (s1f :before s3f)
               (s3f :overlap s3d1)
               (document-creation-time :before s4z)
               (s4e :overlap s4z)
               (s4z :after s4l)
               (s4z :overlap s4dt)
               (s4z :overlap s4bd)
               (s4z :overlap s4sun)
               (s4z :overlap s4zy)
               (document-creation-time :before s5t)
               (s1f :overlap s5t)
               (s5t :before s5q)
               (document-creation-time :before s6f)
               (s1f :overlap s6f)
               (document-creation-time :before s7f)
               (s7f :before s7i)
               (document-creation-time :before s9t)
               (s9d :overlap s9t)
               (s9t :overlap s9s)
               (s9t :before s9w2)
               (document-creation-time :before s10p)
               (s9t :before s10p)
               (s10p :before s10y)
               (s10y :before s10b)
               (s10d3 :overlap s10b)
               (document-creation-time :before s11x)
               (s11d2 :overlap s11x)
               (s11x :overlap s11j)
               (document-creation-time :before s12c)
               (s11x :before s12c)
               (s12c :before s12z)
               (s12z :before s12y)
               (document-creation-time :before s13c)
               (s12c :overlap s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2w)
            (author :full-affirmative s2da)
            (author :full-affirmative s2i)
            (author :full-affirmative s2ob)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4li)
            (author :full-affirmative s4sl)
            (author :full-affirmative s4dt)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4sun)
            (author :full-affirmative s4zy)
            (author :full-affirmative s5t)
            (author :full-affirmative s5q)
            (author :full-affirmative s5s)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9w2)
            (author :full-affirmative s10p)
            (author :full-affirmative s10y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10x)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10hy)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s12c)
            (author :full-affirmative s12t)
            (author :full-affirmative s12z)
            (author :full-affirmative s12y)
            (author :full-affirmative s12jm)
            (author :full-affirmative s12td)
            (author :full-affirmative s12jt)
            (author :full-negative s12tz)
            (author :full-affirmative s13c)
            (author :full-affirmative s13x)
            (author :full-negative s13w)
            (author :full-affirmative s13y))
    :coref ((s1d :same-entity s4d)
            (s9p :same-entity s10f)
            (s12g :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1d / 地震
        :mod (s1n / 逆冲))
    :ARG1 (s1j / 近海
        :part-of (s1c / county
            :name (s1n2 / name :op1 "花莲" :op2 "县")
            :place (s1t / country-region
                :name (s1n3 / name :op1 "台湾"))))
    :temporal (s1e / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod (s1u / 上午)
        :time (s1h / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2g / 观测)
        :possessor (s2o / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2b / 位于-01
            :ARG0 (s2c / 震中)
            :ARG1 (s2d / and
                :op1 (s2e / 北纬
                    :quant 23.77
                    :unit (s2f / 度))
                :op2 (s2h / 东经
                    :quant 121.66
                    :unit (s2i / 度)))
            :aspect state)
        :op2 (s2j / 达到-01
            :ARG0 (s2k / 震级
                :mod (s2l / 里氏)
                :possessor (s2m / 地震))
            :ARG1 (s2p / seismic-quantity
                :quant 7.2
                :scale (s2q / ML))
            :aspect state)
        :op3 (s2r2 / identity-91
            :ARG1 (s2r / 深度
                :possessor (s2s / 震源))
            :ARG2 (s2t / distance-quantity
                :quant 15.5
                :unit (s2u / 千米))
            :aspect state)
        :op4 (s2v / 观测-01
            :ARG1 (s2w / and
                :op1 (s2y / 烈度
                    :mod (s2ab / 最大)
                    :mod (s2ac / 6强)
                    :place (s2ad / 分级
                        :mod (s2ae / 地震)
                        :possessor s2o))
                :op2 (s2af / 烈度
                    :quant 8
                    :unit (s2ag / 度)
                    :mod (s2ah / VIII)
                    :place (s2ai / 表
                        :mod (s2aj / 烈度)
                        :mod (s2ak / 麦加利))))
            :place (s2al / human-settlement
                :name (s2am / name :op1 "和平" :op2 "村")
                :part-of (s2an / human-settlement
                    :name (s2ao / name :op1 "秀林" :op2 "乡")
                    :part-of (s2ap / county
                        :name (s2aq / name :op1 "花莲" :op2 "县"))))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3j / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3k / 级
            :mod (s3l / 国家)))
    :place (s3q / 全台)
    :mod (s3g / 共)
    :temporal (s3t / 期间
        :op1 (s3d / 地震))
    :temporal (s3a / and
        :op1 (s3b / date-entity
            :dayperiod (s3c / 上午)
            :time (s3h / h07m58s18))
        :op2 (s3e / date-entity
            :time (s3i / h07m58s24)))
    :mod (s3m / 分别)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 造成-01
        :ARG0 (s4c / 地震
            :mod (s4d / 该))
        :ARG1 (s4e / and
            :op1 (s4f / 罹难-01
                :ARG0 (s4g / person
                    :quant 17)
                :aspect performance)
            :op2 (s4h / 受伤-01
                :ARG0 (s4i / person
                    :quant 1155)
                :aspect performance)
            :op3 (s4j / 留置-01
                :ARG1 (s4k / person
                    :quant 37)
                :aspect state)
            :op4 (s4l / 失联-00
                :ARG0 (s4m / person
                    :quant 2)
                :aspect state))
        :place (s4n / 全台)
        :temporal (s4o / 截至
            :op1 (s4p / date-entity
                :year 2024
                :month 4
                :day 13
                :time (s4q / h11m45)))
        :aspect performance)
    :op2 (s4r / 倒塌-01
        :ARG0 (s4s / 房屋
            :quant (s4t / 多)
            :unit (s4u / 栋))
        :mod (s4v / 另有)
        :aspect performance)
    :op3 (s4w / 损毁-01
        :ARG1 (s4x / and
            :op1 (s4y / 道路)
            :op2 (s4z / 桥梁)
            :op3 (s4aa / 流水线
                :mod (s4ab / 维生))
            :op4 (s4ac / 学校)
            :mod (s4ad / 许多))
        :degree (s4ae / 程度
            :mod (s4af / 不同))
        :aspect performance)
    :op4 (s4ag / 严重-01
        :ARG0 (s4ah / 灾情
            :possessor (s4ai / 东部
                :part-of (s4aj / country-region
                    :name (s4ak / name :op1 "台湾"))))
        :degree (s4al / 最为)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 停驶-00
        :ARG1 (s5c / and
            :op1 (s5d / 北回线
                :mod (s5e / 台铁))
            :op2 (s5f / 高铁)
            :op3 (s5g / 系统
                :mod (s5h / 捷运)
                :mod (s5i / 各)))
        :mod (s5j / 一度)
        :mod (s5k / 全面)
        :cause (s5l / 适逢-01
            :ARG1 (s5m / 时段
                :mod (s5n / 高峰)
                :mod (s5o / 通勤))
            :temporal (s5p / 时
                :op1 (s5q / 发生-01
                    :ARG0 (s5r / 地震)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op2 (s5s / 启动-01
        :ARG0 (s5t / 业者
            :mod (s5u / 客运)
            :quant (s5v / 多)
            :unit (s5w / 家))
        :ARG1 (s5x / 接驳
            :mod (s5y / 临时))
        :purpose (s5z / 疏运-00
            :ARG1 (s5aa / 人潮
                :mod (s5ab / 通勤))
            :aspect process)
        :temporal (s5ac / 后续)
        :aspect performance)
    :mod (s5ad / 另外))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6b / 中横公路)
        :op2 (s6c / 苏花公路)
        :op3 (s6d / 苏花改))
    :mod (s6g / 均)
    :cause (s6h / 影响-01
        :ARG0 (s6i / 地震)
        :aspect performance)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 发生-01
        :ARG0 (s7c / 地震
            :quant 7
            :unit (s7d / 次)
            :mod (s7e / 规模
                :ARG0-of (s7f / 达到-01
                    :ARG1 (s7g / seismic-quantity
                        :quant 7.0
                        :mod (s7h / 以上))
                    :aspect state)))
        :ARG1 (s7i / country-region
            :name (s7j / name :op1 "台湾"))
        :mod (s7k / 共)
        :temporal (s7l / 间
            :op1 (s7m / temporal-quantity
                :quant 50
                :unit (s7n / 年)
                :mod (s7o / 过去)))
        :aspect performance)
    :op2 (s7p / identity-91
        :ARG1 (s7q / 地震
            :mod (s7r / 最近)
            :quant 1
            :unit (s7s / 次)
            :mod (s7t / 震级
                :ARG0-of (s7u / 达到-01
                    :ARG1 (s7v / seismic-quantity
                        :quant 7.0
                        :mod (s7w / 以上))
                    :aspect state)))
        :ARG2 (s7x / earthquake
            :name (s7y / name :op1 "恒春" :op2 "地震")
            :temporal (s7z / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 贴-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :mod (s9pp / political-party
                :name (s9pn / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9r / have-org-role-92
                :ARG2 (s9c / county
                    :name (s9cn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9l / 立法委员)))
        :ARG1 (s9s / 状况
            :mod (s9t / 灾情)
            :possessor (s9u / 自家))
        :ARG2 (s9f / product
            :name (s9fn / name :op1 "Facebook"))
        :temporal (s9d / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9e / 散落-00
        :ARG1 (s9g / 物品)
        :place (s9h / 屋中)
        :extent (s9i / 一地)
        :aspect performance)
    :op3 (s9j / 外宿-00
        :ARG0 (s9k / and
            :op1 s9p
            :op2 (s9q / individual-person
                :name (s9qn / name :op1 "徐榛蔚")
                :ARG1-of (s9rr / have-rel-role-92
                    :ARG2 s9p
                    :ARG3 (s9w / 妻子))
                :ARG1-of (s9o / have-org-role-92
                    :ARG2 s9c
                    :ARG3 (s9x / 县长))))
        :mod (s9m / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 批评-01
        :ARG0 (s10c / 网友
            :mod (s10d / 大批))
        :ARG1 (s10e / and
            :op1 (s10f / 收礼-00
                :extent (s10g / 手软-00
                    :aspect state)
                :aspect habitual)
            :op2 (s10h / identity-91
                :ARG1 (s10i / thing)
                :ARG2 (s10j / 民脂民膏)
                :aspect state)
            :example-of (s10k / 等))
        :temporal (s10l / 后
            :op1 (s10m / 发布-01
                :ARG1 (s10n / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10o / 移除-00
        :ARG0 (s10p / individual-person
            :name (s10q / name :op1 "傅崐萁"))
        :ARG1 s10n
        :temporal (s10r / 随后)
        :aspect performance)
    :op3 (s10s / 接受-01
        :ARG0 s10p
        :ARG1 (s10t / 访问-01
            :ARG0 (s10u / 媒体)
            :aspect performance)
        :temporal (s10v / date-entity
            :day 6)
        :aspect performance)
    :op4 (s10w / 表示-01
        :ARG0 s10p
        :ARG1 (s10x / and
            :op1 (s10y / 惜福-00
                :ARG0 (s10z / person
                    :refer-person 1st
                    :refer-number plural)
                :temporal (s10aa / 以来
                    :op1 (s10ab / 自古))
                :temporal (s10ac / 时
                    :op1 (s10ad / 大灾大难))
                :purpose (s10ae / 息灾-00
                    :aspect process)
                :aspect process)
            :op2 (s10af / 祸延-00
                :ARG0 (s10ag / 口业
                    :mod (s10ah / 任何))
                :ARG1 (s10ai / 子孙)
                :condition (s10aj / 造-01
                    :ARG1 s10ag
                    :aspect process)
                :aspect habitual))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11b / 议员
        :quant 28
        :unit (s11c / 位)
        :example (s11d / individual-person
            :name (s11e / name :op1 "张维倩")
            :ARG1-of (s11f / have-org-role-92
                :ARG2 (s11g / political-organization
                    :name (s11h / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                :ARG3 (s11i / 总召))))
    :ARG1 (s11j / 捐出-01
        :ARG0 s11b
        :ARG1 (s11k / 薪资
            :quant 2000
            :unit (s11l / 元))
        :extent (s11m / monetary-quantity
            :quant 56000
            :unit (s11n / 元))
        :aspect performance)
    :temporal (s11o / date-entity
        :month 4
        :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 对比-01
        :ARG0 (s12c / individual-person
            :name (s12d / name :op1 "王如意")
            :ARG1-of (s12e / have-org-role-92
                :ARG2 (s12f / 办公室
                    :mod (s12g / 国会)
                    :possessor (s12h / individual-person
                        :name (s12i / name :op1 "张启楷")
                        :ARG1-of (s12j / have-org-role-92
                            :ARG2 (s12k / political-party
                                :name (s12l / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12m / 立法委员))))
                :ARG3 (s12n / 主任)))
        :ARG1 (s12o / and
            :op1 (s12p / 金额
                :quant 56000
                :unit (s12q / 万元))
            :op2 (s12r / 捐-01
                :ARG0 (s12s / 职员
                    :mod (s12t / 全体)
                    :possessor (s12u / 议会
                        :possessor (s12v / county
                            :name (s12w / name :op1 "金门县"))))
                :ARG1 (s12x / 所得
                    :mod (s12y / 薪资)
                    :quant 1
                    :unit (s12z / 日))
                :aspect performance))
        :aspect performance)
    :op2 (s12aa / 称-02
        :ARG0 s12c
        :ARG1 (s12ab / 离谱-01
            :ARG0 s12p
            :degree (s12ac / 太)
            :aspect state)
        :aspect performance)
    :op3 (s12ad / 质疑-01
        :ARG0 (s12ae / 公众)
        :ARG1 (s12af / identity-91
            :ARG1 (s12ag / 发言
                :possessor s12c)
            :ARG2 (s12ah / 勒索
                :mod (s12ai / 道德))
            :aspect state)
        :mod (s12aj / 广)
        :temporal (s12ak / 其后)
        :aspect performance)
    :op4 (s12al / 引用-01
        :ARG0 (s12am / 网民)
        :ARG1 (s12an / 言论
            :possessor (s12ao / individual-person
                :name (s12ap / name :op1 "柯文哲")
                :ARG1-of (s12aq / have-org-role-92
                    :ARG2 s12k
                    :ARG3 (s12ar / 主席)))
            :temporal (s12as / 任内
                :op1 (s12at / 台北市长))
            :mod (s12au / 过往))
        :purpose (s12av / 批评-01
            :ARG0 s12am
            :ARG1 (s12aw / 讨厌-01
                :ARG0 s12ao
                :ARG1 (s12ax / 捐-01
                    :ARG1 (s12ay / 薪水
                        :quant 1
                        :unit (s12az / 月))
                    :temporal (s12ba / 遇到-01
                        :ARG1 (s12bb / 灾难
                            :example (s12bc / 地震))))
                :degree (s12bd / 最)
                :ARG1-of (s12be / have-example-91
                    :ARG2 (s12bf / and
                        :op1 (s12bg / 贪污-01
                            :ARG0 (s12bh / person
                                :refer-person 1st
                                :refer-number singular)
                            :polarity -
                            :aspect state)
                        :op2 (s12bi / have-91
                            :ARG1 s12bh
                            :ARG2 (s12bj / 钱
                                :quant (s12bk / 那么多))
                            :mode interrogative
                            :aspect state))))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 称-02
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "张启楷")
        :mod (s13d / 本人))
    :ARG1 (s13e / and
        :op1 (s13f / identity-91
            :ARG1 (s13g / 捐-01
                :ARG0 (s13h / person
                    :mod (s13i / 每个))
                :ARG1 (s13j / 多少)
                :temporal (s13k / 节骨眼
                    :mod (s13l / 救灾)
                    :mod (s13m / 这))
                :aspect habitual)
            :ARG2 (s13n / 心意
                :quant 1
                :unit (s13o / 份))
            :aspect state)
        :op2 (s13p / 问题
            :polarity -
            :mod (s13q / 多少))
        :op3 (s13r / 一心-01
            :ARG0 (s13s / person
                :mod (s13t / 咱)
                :mod (s13u / country-region
                    :name (s13v / name :op1 "台湾"))
                :mod (s13w / 大家))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1e :overlap s1f)
               (document-creation-time :before s2x)
               (s1f :overlap s2x)
               (s2x :overlap s2b)
               (s2x :overlap s2j)
               (s2x :overlap s2r2)
               (s2x :overlap s2v)
               (document-creation-time :before s3f)
               (s1f :overlap s3f)
               (s3b :overlap s3f)
               (document-creation-time :before s4b)
               (s4p :overlap s4b)
               (s4b :overlap s4f)
               (s4b :overlap s4h)
               (s4b :overlap s4j)
               (s4b :overlap s4l)
               (s4b :overlap s4r)
               (s4b :overlap s4w)
               (s4b :overlap s4ag)
               (document-creation-time :before s5b)
               (s1f :before s5b)
               (s5b :overlap s5l)
               (s5l :overlap s5q)
               (s5b :before s5s)
               (s5s :before s5z)
               (document-creation-time :before s6f)
               (s1f :before s6f)
               (s6f :overlap s6h)
               (document-creation-time :before s7b)
               (s7b :before s7p)
               (document-creation-time :before s7p)
               (document-creation-time :before s9b)
               (s9d :overlap s9b)
               (s9b :overlap s9e)
               (s9b :overlap s9j)
               (document-creation-time :before s10b)
               (s10m :before s10b)
               (s10b :before s10o)
               (s10o :before s10s)
               (s10v :overlap s10s)
               (s10s :overlap s10w)
               (s10w :overlap s10y)
               (s10w :overlap s10af)
               (document-creation-time :before s11a)
               (s11o :overlap s11a)
               (s11a :overlap s11j)
               (document-creation-time :before s12b)
               (s11a :before s12b)
               (s12b :overlap s12aa)
               (s12aa :before s12ad)
               (s12ad :before s12al)
               (s12al :overlap s12av)
               (document-creation-time :before s13a)
               (s12aa :before s13a)
               (s13a :overlap s13f))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2b)
            (author :full-affirmative s2j)
            (author :full-affirmative s2r2)
            (author :full-affirmative s2v)
            (author :full-affirmative s3f)
            (author :full-affirmative s4b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4h)
            (author :full-affirmative s4j)
            (author :full-affirmative s4l)
            (author :full-affirmative s4r)
            (author :full-affirmative s4w)
            (author :full-affirmative s4ag)
            (author :full-affirmative s5b)
            (author :full-affirmative s5l)
            (author :full-affirmative s5q)
            (author :full-affirmative s5s)
            (author :full-affirmative s5z)
            (author :full-affirmative s6f)
            (author :full-affirmative s6h)
            (author :full-affirmative s7b)
            (author :full-affirmative s7f)
            (author :full-affirmative s7p)
            (author :full-affirmative s7u)
            (author :full-affirmative s9b)
            (author :full-affirmative s9e)
            (author :full-affirmative s9j)
            (author :full-affirmative s10b)
            (author :full-affirmative s10f)
            (author :full-affirmative s10h)
            (author :full-affirmative s10m)
            (author :full-affirmative s10o)
            (author :full-affirmative s10s)
            (author :full-affirmative s10t)
            (author :full-affirmative s10w)
            (author :full-affirmative s10y)
            (author :full-affirmative s10ae)
            (author :full-affirmative s10af)
            (author :full-affirmative s10aj)
            (author :full-affirmative s11a)
            (author :full-affirmative s11j)
            (author :full-affirmative s12b)
            (author :full-affirmative s12r)
            (author :full-affirmative s12aa)
            (author :full-affirmative s12ab)
            (author :full-affirmative s12ad)
            (author :full-affirmative s12af)
            (author :full-affirmative s12al)
            (author :full-affirmative s12av)
            (author :full-affirmative s12aw)
            (author :full-affirmative s12ax)
            (author :full-affirmative s12ba)
            (author :full-negative s12bg)
            (author :full-affirmative s12bi)
            (author :full-affirmative s13a)
            (author :full-affirmative s13f)
            (author :full-affirmative s13g)
            (author :full-negative s13p)
            (author :full-affirmative s13r))
    :coref ((s1d :same-entity s4c)
            (s9p :same-entity s10p)
            (s12h :same-entity s13b)
            (s11m :same-entity s12p)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 近海 :possessor county; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (45 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (40 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 发布-01 :temporal and; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24; h07m58s24; 发布-01 :mod 分别; 分别
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 人 :quant 17; 罹难-01 :aspect performance; 受伤-01 :ARG1 人; 人 :quant 1155; 受伤-01 :aspect performance; 留置-01 :ARG1 人; 人 :quant 37; 留置-01 :aspect performance ... (27 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :unit 次; 次; 罹难-01 :ARG0 person; person; person :quant 17; person :unit 人; 受伤-01 :ARG0 person; person; person :quant 1155; person :unit 人; 留置-01 :ARG1 person ... (49 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; and :op3 系统; 系统; 系统 :mod 捷运; 捷运; 系统 :mod 各 ... (23 more)
  you have, the gold does not: and :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op1 台铁北回线; 台铁北回线; and :op3 捷运系统; 捷运系统; 捷运系统 :mod 各; 停驶-00 :cause 适逢-00; 适逢-00; 适逢-00 :ARG1 时段; 时段 :mod 通勤; 适逢-00 :temporal 时; 停驶-00 :mod 一度 ... (12 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: and :op1 road; road; road :name name; name; name :op1 "中横公路"; and :op2 road; road; road :name name; name; name :op1 "苏花公路"; and :op3 road; road; road :name name; name ... (3 more)
  you have, the gold does not: and :op1 中横公路; 中横公路; and :op2 苏花公路; 苏花公路; and :op3 苏花改; 苏花改; 封闭-01 :aspect state
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; 1; 地震 :mod seismic-quantity ... (8 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 seismic-quantity; seismic-quantity :scale 级; 级; 达到-01 :mod 以上; 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :temporal 间 ... (16 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county ... (35 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "县"; have-org-role-92 :ARG3 立法委员; 立法委员; individual-person :mod nationality; nationality; nationality :name name ... (44 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance ... (60 more)
  you have, the gold does not: and :op1 批评-01; 网友 :mod 大批; 大批; 批评-01 :ARG1 视频; 批评-01 :ARG2 and; and :op1 收礼收到手软; 收礼收到手软; and :op2 民脂民膏; and :op2 移除-00; 移除-00; 移除-00 :ARG0 individual-person; 移除-00 :ARG1 视频; 移除-00 :temporal 随后; 随后 ... (21 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; political-organization :part political-party; name :op1 "议会"; political-organization :possessor city ... (12 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-organization; 议会 :part political-organization; 议会; 议会 :possessor city; have-org-role-92 :ARG3 总召; 宣布-01 :ARG1 捐-01; 捐-01 ... (14 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization ... (93 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name; have-org-role-92 :ARG3 立法委员; 立法委员; have-org-role-92 :ARG3 主任; 主任; 金额 :mod monetary-quantity ... (65 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少 ... (21 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 心意; 心意 :mod 一份; 一份; 心意 :possessor 人; 人; 人 :quant 每个; 每个; 心意 :temporal 节骨眼; 节骨眼 :mod 救灾; and :op2 问题 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 停驶-01(s5)); (author :full-affirmative 接驳-01(s5)) ... (67 more)
  you have, the gold does not: (发生-01(s1) :overlap 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (发生-01(s1) :before 发布-01(s3)); (发布-01(s3) :overlap date-entity(s3)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :after 罹难-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 严重-01(s4)); (地震(s1) :same-entity 地震(s4)); (document-creation-time :before 停驶-00(s5)); (发生-01(s1) :overlap 停驶-00(s5)); (停驶-00(s5) :before 启动-01(s5)); (author :full-affirmative 停驶-00(s5)); (author :full-affirmative 适逢-00(s5)); (发生-01(s1) :overlap 封闭-01(s6)); (发生-01(s7) :before identity-91(s7)); (document-creation-time :before 贴-01(s9)); (date-entity(s9) :overlap 贴-01(s9)) ... (30 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :ARG1 近海; name :op1 "花莲"; name :op2 "县"; county :place country-region; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (42 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (38 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 警报 :mod 级; 级; 级 :mod 国家; 国家; 发布-01 :place 全台; 全台; 发布-01 :mod 共; 共; 发布-01 :temporal and; date-entity :dayperiod 上午; 上午; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24 ... (3 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 人; 人 :quant 17; 受伤-01 :ARG1 人; 人; 人 :quant 1155; 留置-01 :ARG1 人; 人; 人 :quant 37 ... (29 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 罹难-01 :ARG0 person; person; person :quant 17; 受伤-01 :ARG0 person; person; person :quant 1155; 留置-01 :ARG1 person; person; person :quant 37; 留置-01 :aspect state; and :op4 失联-00 ... (29 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 业者 :quant 多家; 多家 ... (16 more)
  you have, the gold does not: and :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; and :op1 北回线; 北回线; 北回线 :mod 台铁; 台铁; 停驶-00 :mod 一度; 停驶-00 :mod 全面; 停驶-00 :cause 适逢-01; 时段 :mod 通勤; 发生-01 :aspect performance; 适逢-01 :aspect state; 停驶-00 :aspect performance ... (14 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: and :op1 road; road; road :name name; name; name :op1 "中横公路"; and :op2 road; road; road :name name; name; name :op1 "苏花公路"; and :op3 road; road; road :name name; name ... (2 more)
  you have, the gold does not: and :op1 中横公路; 中横公路; and :op2 苏花公路; 苏花公路; and :op3 苏花改; 苏花改; 封闭-01 :aspect state
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; 1; 地震 :mod seismic-quantity ... (1 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :mod 规模; 规模; 达到-01 :ARG0 规模; 达到-01; 达到-01 :ARG1 seismic-quantity; seismic-quantity :mod 以上; 达到-01 :aspect state; 发生-01 :ARG1 country-region; country-region; country-region :name name; 发生-01 :mod 共; 共 ... (17 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法 ... (30 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :ARG0 individual-person; individual-person :mod political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县"; have-org-role-92 :ARG3 立法委员; 立法委员; 贴-01 :ARG1 状况; 状况 :possessor 自家 ... (31 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; identity-91 :mod 都 ... (43 more)
  you have, the gold does not: and :op1 批评-01; 网友 :mod 大批; 大批; and :op1 收礼-00; 收礼-00; 收礼-00 :extent 手软-00; 手软-00; 手软-00 :aspect state; 收礼-00 :aspect habitual; identity-91 :ARG1 thing; thing; identity-91 :aspect state; 等 :example and; 等 ... (30 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党" ... (16 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-organization; name :op2 "议会"; name :op3 "民主"; name :op4 "进步"; name :op5 "党"; name :op6 "党团"; have-org-role-92 :ARG3 总召 ... (10 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization ... (80 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party ... (76 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; person :mod "每个"; person :unit 个; 个; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91; have-91 ... (11 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; person :mod 每个; 每个; 节骨眼 :mod 救灾; 节骨眼 :mod 这; 这; 捐-01 :aspect habitual; identity-91 :ARG2 心意 ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 停驶-01(s5)) ... (58 more)
  you have, the gold does not: (发生-01(s1) :overlap 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (document-creation-time :before 发布-01(s3)); (发生-01(s1) :overlap 发布-01(s3)); (date-entity(s3) :overlap 发布-01(s3)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 严重-01(s4)); (地震(s1) :same-entity 地震(s4)); (document-creation-time :before 停驶-00(s5)); (发生-01(s1) :before 停驶-00(s5)); (停驶-00(s5) :overlap 适逢-01(s5)); (适逢-01(s5) :overlap 发生-01(s5)); (停驶-00(s5) :before 启动-01(s5)); (启动-01(s5) :before 疏运-00(s5)) ... (51 more)

## Practice document 6 (zh-t0014)

The document, one sentence per line: the sentence number, a tab, its words.

1	天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。
2	不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手势 。
3	教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。
4	梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的 一部分 ， 也 不 应 与 民事 结合 或 婚礼 联系 起来 。
5	教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在 各种 情况 下 可能 通过 简单 的 祝福 寻求 上帝 帮助 的 人 。 ”
6	梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出 决定 。
7	梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。
8	教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 仍然 坚定 。
9	根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。
10	梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。
11	在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然 天主教堂 没有 改变 其 基本 立场 ， 但 这 表明 天主教堂 在 这个 问题 上 的 立场 有 了 一定 的 缓和 。
12	方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。
13	例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-92
                :ARG2 (s1o / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1r / 教宗)))
        :ARG1 (s1z / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1j / 结合
                :possessor (s1t / 伴侣
                    :mod (s1x / 同性)))
            :aspect process)
        :aspect performance)
    :op2 (s1c / 认为-01
        :ARG0 s1p
        :ARG1 (s1k / 受到-01
            :polarity -
            :ARG1 (s1d / 考究-01
                :mod (s1m / 道德)
                :aspect process)
            :temporal (s1w / 时
                :op1 (s1g / 获得-01
                    :ARG1 (s1u / and
                        :op1 (s1e / 恩典)
                        :op2 (s1l / 慈爱))
                    :ARG2 (s1gd / 上帝)
                    :aspect process))
            :aspect process)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2c / 重申-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2a / and
            :op1 (s2i / identity-91
                :ARG1 (s2h / 婚姻)
                :ARG2 (s2z / 之间
                    :op1 (s2a2 / and
                        :op1 (s2m / 男 :quant 1)
                        :op2 (s2f / 女 :quant 1)))
                :mod (s2o / 只)
                :aspect state)
            :op2 (s2j / 进行-01
                :polarity -
                :ARG1 (s2y / 仪式
                    :mod (s2k / 祝福))
                :companion (s2l / 结合
                    :mod (s2q / 民事))
                :temporal (s2t / 同时)
                :aspect process)
            :op3 (s2u / 出现-01
                :polarity -
                :ARG1 (s2v / and
                    :op1 (s2w / 服饰
                        :mod (s2x / 婚礼))
                    :op2 (s2e / 手势
                        :mod s2x))
                :mod (s2d / 亦)
                :aspect process))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-92
                :ARG3 (s3r / 教宗)))
        :ARG1 (s3c / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3z / 祝福-01
                :ARG0 s3s
                :ARG1 (s3t / 伴侣
                    :mod (s3x / 同性))
                :condition (s3q / 情况
                    :quant (s3r2 / 某些))
                :aspect process)
            :aspect process)
        :aspect performance)
    :op2 (s3d / 具有-01
        :ARG0 (s3e / 这)
        :ARG1 (s3f / 意义
            :mod (s3g / 重要))
        :affectee (s3k / 社区
            :mod (s3i / 同性恋)
            :part-of (s3j / religious-organization
                :name (s3n2 / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4c / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4d / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4z / 祝福-01
                :ARG0 s4s
                :ARG1 (s4g / and
                    :op1 (s4t / 伴侣
                        :mod (s4x / 同性))
                    :op2 (s4u / 伴侣
                        :mod (s4v / 传统
                            :polarity -)))
                :condition (s4q / 情况
                    :quant (s4r / 某些))
                :aspect process)
            :aspect process)
        :ARG2 (s4h / and
            :op1 (s4i / 成为-01
                :polarity -
                :ARG0 (s4j / 这)
                :ARG1 (s4k / 一部分
                    :part-of (s4l / 仪式
                        :mod (s4m / 教堂)
                        :mod (s4o / 正式)))
                :aspect state)
            :op2 (s4w / 联系-02
                :polarity -
                :ARG0 s4j
                :ARG1 (s4y / or
                    :op1 (s4e / 结合
                        :mod (s4f / 民事))
                    :op2 (s4g2 / 婚礼))
                :mod (s4p / 也)
                :aspect process)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h2 / have-org-role-92
                :ARG3 (s5r0 / 教宗)))
        :ARG1 (s5f / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5g / 发布-01
                :ARG0 (s5c / country
                    :name (s5n3 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5h / 宣布-01
        :ARG0 s5p
        :ARG1 (s5i / 变化
            :mod (s5j / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5k / and
        :quote s5h
        :op1 (s5l / 阻止-01
            :polarity -
            :ARG0 (s5m / person
                :refer-number plural)
            :ARG1 (s5n2 / 接触-01
                :ARG0 (s5o / and
                    :op1 (s5q / 教会)
                    :op2 (s5r / 人
                        :ARG0-of (s5s / 寻求-01
                            :ARG1 (s5t / 帮助
                                :possessor (s5v / 上帝))
                            :instrument (s5w / 祝福
                                :mod (s5x / 简单))
                            :condition (s5y / 情况
                                :quant (s5z / 各种))
                            :aspect process)))
                :aspect process)
            :aspect process)
        :op2 (s5aa / 禁止-01
            :polarity -
            :ARG0 s5m
            :ARG1 s5n2
            :aspect process)))

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6c / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6d / 成为-01
            :ARG0 (s6e / 这)
            :ARG1 (s6f / 标志
                :topic (s6g / and
                    :op1 (s6h / 欢迎-01
                        :ARG0 (s6i / 上帝)
                        :ARG1 (s6j / 人
                            :mod (s6k / 所有))
                        :aspect process)
                    :op2 (s6l / 接纳-01
                        :ARG0 (s6m / 天主)
                        :ARG1 (s6o / 人
                            :mod (s6q / 所有))
                        :aspect process)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6r / 指出-01
        :ARG0 (s6s / 文件
            :mod (s6t / 该))
        :ARG1 (s6u / 做出-01
            :ARG0 (s6v / 神父)
            :ARG1 (s6w / 决定)
            :manner (s6x / 基础
                :mod (s6y / 逐案))
            :aspect process)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7c / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG1 (s7h / 婚姻)
        :ARG2 (s7z / 之间
            :op1 (s7d / and
                :op1 (s7m / 男 :quant 1)
                :op2 (s7f / 女 :quant 1)))
        :mod (s7o / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-92
            :ARG2 (s8o / religious-organization
                :name (s8n2 / name :op1 "教义" :op2 "部"))
            :ARG3 (s8r / 部长))
        :ARG1-of (s8h2 / have-org-role-92
            :ARG3 (s8r2 / 总主教))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / individual-person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))
            :aspect state))
    :ARG1 (s8b / 坚定-01
        :ARG1 (s8s / 声明
            :mod (s8t / 新))
        :mod (s8u / 仍然)
        :topic (s8v / 教义
            :mod (s8w / 传统)
            :topic (s8x / 婚姻)
            :possessor (s8y / 教会))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :polarity -
    :ARG1 (s9p / 人
        :mod (s9m / 那些)
        :ARG0-of (s9r / 接受-01
            :ARG1 (s9z / 祝福)
            :aspect state))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (s9e / and
            :op1 (s9f / 完美
                :mod (s9g / 道德))
            :op2 (s9h / 分析
                :mod (s9i / 道德)
                :mod (s9j / 彻底)))
        :temporal (s9k / 事先)
        :aspect process)
    :ARG1-of (s9s / have-source-91
        :ARG2 (s9t / 声明
            :quant (s9u / 这)
            :unit (s9v / 份)))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10c / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity
        :year 2021)
    :ARG1 (s10b / 祝福-01
        :polarity -
        :ARG0 (s10s / 神父)
        :ARG1 (s10m / 婚姻
            :mod (s10x / 同性))
        :cause (s10e / 祝福-01
            :polarity -
            :ARG0 (s10g / 上帝)
            :ARG1 (s10z / 罪恶)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / identity-91
        :ARG1 (s11c / 祝福)
        :ARG2 (s11d / 仪式
            :mod (s11e / 礼拜)
            :mod (s11f / or
                :op1 (s11g / 祈祷)
                :op2 (s11h / 祈求))
            :quant 1
            :unit (s11i / 种))
        :place (s11j / 天主教堂)
        :aspect state)
    :op2 (s11k / 执行-01
        :ARG0 (s11l / 神父)
        :ARG1 s11c
        :mod (s11m / 通常)
        :aspect habitual)
    :op3 (s11n / 请求-01
        :ARG1 (s11o / 上帝)
        :ARG2 (s11p / 表示-01
            :ARG0 s11o
            :ARG1 (s11q / 仁慈)
            :ARG2 (s11r / or
                :op1 (s11s / 人
                    :ARG1-of (s11t / 祝福-01
                        :aspect state))
                :op2 (s11u / 人民))
            :aspect process)
        :aspect process)
    :op4 (s11v / but-91
        :ARG1 (s11w / 改变-01
            :polarity -
            :ARG0 s11j
            :ARG1 (s11x / 立场
                :mod (s11y / 基本)
                :possessor s11j)
            :aspect performance)
        :ARG2 (s11z / 表明-01
            :ARG2 (s11aa / 这)
            :ARG1 (s11ab / 缓和-01
                :ARG1 (s11ac / 立场
                    :possessor s11j
                    :topic (s11ad / 问题
                        :quant (s11ae / 这)
                        :unit (s11af / 个)))
                :quant (s11ag / 一定)
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12r / 教宗)
        :temporal (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12c / 试图-01
        :ARG0 s12p
        :ARG1 (s12e / 吸引-02
            :ARG0 s12p
            :ARG1 (s12f / 群体
                :mod (s12g / 少数
                    :mod (s12h / 性)))
            :ARG2 (s12i / 进入-01
                :ARG0 s12f
                :ARG1 (s12j / 教会)
                :aspect process)
            :manner (s12k / 改变-01
                :ARG0 s12p
                :ARG1 (s12l / 教义
                    :mod (s12m / 道德)
                    :quant (s12o / 某些))
                :aspect process)
            :aspect process)
        :mod (s12q / 一直)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / 教导-01
        :ARG0 (s13c / 教会)
        :ARG1 (s13d / 同性恋者)
        :ARG2 (s13e / identity-91
            :polarity -
            :ARG1 (s13f / 吸引
                :mod (s13g / 同性))
            :ARG2 (s13h / 罪)
            :aspect state)
        :aspect habitual)
    :ARG2 (s13i / identity-91
        :ARG1 (s13j / 性行为
            :mod (s13l / 同性))
        :ARG2 s13h
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :before s1c)
               (s1b :overlap s1z)
               (s1c :overlap s1k)
               (s1k :overlap s1w)
               (s1w :overlap s1g)
               (document-creation-time :before s2c)
               (s2c :overlap s2i)
               (s2c :overlap s2j)
               (s2c :overlap s2u)
               (s2j :overlap s2t)
               (document-creation-time :before s3b)
               (s3b :after s3c)
               (s3c :overlap s3z)
               (s3b :overlap s3d)
               (document-creation-time :before s4a)
               (s4a :after s4d)
               (s4d :overlap s4z)
               (s4a :after s4i)
               (s4a :after s4w)
               (document-creation-time :before s5d)
               (s5d :overlap s5b)
               (s5b :overlap s5h)
               (s5b :after s5g)
               (s5h :overlap s5l)
               (s5h :overlap s5aa)
               (s5l :overlap s5n2)
               (s5n2 :overlap s5s)
               (document-creation-time :before s6b)
               (s6b :overlap s6d)
               (s6d :overlap s6h)
               (s6d :overlap s6l)
               (document-creation-time :before s6r)
               (s6r :overlap s6u)
               (document-creation-time :before s7a)
               (s7a :overlap s7b)
               (document-creation-time :before s8a)
               (s8a :overlap s8b)
               (document-creation-time :overlap s9a)
               (s9a :before s9d)
               (document-creation-time :overlap s9r)
               (document-creation-time :before s10d)
               (s10d :overlap s10a)
               (s10a :overlap s10b)
               (s10b :overlap s10e)
               (document-creation-time :overlap s11b)
               (document-creation-time :overlap s11k)
               (document-creation-time :overlap s11n)
               (s11n :after s11p)
               (s11p :overlap s11t)
               (document-creation-time :overlap s11w)
               (document-creation-time :overlap s11z)
               (s11z :overlap s11ab)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (document-creation-time :overlap s12c)
               (s12c :overlap s12e)
               (s12e :overlap s12i)
               (s12e :overlap s12k)
               (document-creation-time :overlap s13b)
               (document-creation-time :overlap s13e)
               (document-creation-time :overlap s13i))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :neutral-affirmative s1z)
            (author :full-affirmative s1c)
            (author :full-negative s1k)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s2c)
            (author :full-affirmative s2i)
            (author :full-negative s2j)
            (author :full-negative s2u)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3z)
            (author :full-affirmative s3d)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s4d)
            (author :neutral-affirmative s4z)
            (author :full-negative s4i)
            (author :full-negative s4w)
            (author :full-affirmative s5b)
            (author :full-affirmative s5g)
            (author :full-affirmative s5h)
            (author :full-negative s5l)
            (author :full-negative s5aa)
            (author :neutral-affirmative s5n2)
            (author :neutral-affirmative s5s)
            (author :full-affirmative s6b)
            (author :partial-affirmative s6d)
            (author :full-affirmative s6h)
            (author :full-affirmative s6l)
            (author :full-affirmative s6r)
            (author :partial-affirmative s6u)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8b)
            (author :full-negative s9a)
            (author :full-negative s9d)
            (author :full-affirmative s9r)
            (author :full-affirmative s10a)
            (author :full-negative s10b)
            (author :full-negative s10e)
            (author :full-affirmative s11b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11n)
            (author :neutral-affirmative s11p)
            (author :full-affirmative s11t)
            (author :full-negative s11w)
            (author :full-affirmative s11z)
            (author :full-affirmative s11ab)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-affirmative s12i)
            (author :full-affirmative s12k)
            (author :full-affirmative s13b)
            (author :full-negative s13e)
            (author :full-affirmative s13i))
    :coref ((s1p :same-entity s2p)
            (s4c :same-entity s6c)
            (s5f :same-entity s6s)
            (s8s :same-entity s9t)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-92
                :ARG2 (s1o / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1u / 结合-01
                :ARG1 (s1q / 伴侣
                    :mod (s1t / 同性)))
            :aspect process)
        :aspect performance)
    :op2 (s1d / 认为-01
        :ARG0 s1p
        :ARG1 (s1e / 受到-01
            :polarity -
            :ARG1 (s1k / 考究-01
                :mod (s1m / 道德)
                :aspect process)
            :temporal (s1w / 时
                :op1 (s1g / 获得-01
                    :ARG1 (s1x / and
                        :op1 (s1y / 恩典
                            :possessor (s1z / 上帝))
                        :op2 (s1y2 / 慈爱
                            :possessor s1z))
                    :aspect process))
            :aspect process)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2c / 重申-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2a / and
            :op1 (s2i / identity-91
                :ARG1 (s2m / 婚姻)
                :ARG2 (s2z / 之间
                    :op1 (s2a2 / and
                        :op1 (s2x / 男
                            :quant 1)
                        :op2 (s2y / 女
                            :quant 1)))
                :aspect state)
            :op2 (s2d / 进行-01
                :polarity -
                :ARG1 (s2r / 仪式
                    :mod (s2k / 祝福))
                :temporal (s2t / 同时
                    :op1 (s2u / 结合-01
                        :mod (s2v / 民事)))
                :aspect process)
            :op3 (s2e / 出现-01
                :polarity -
                :mod (s2f / 亦)
                :ARG1 (s2g / and
                    :op1 (s2h / 服饰
                        :mod (s2w / 婚礼))
                    :op2 (s2j / 手势
                        :mod s2w))
                :aspect process))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-92
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3c / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3d / 祝福-01
                :ARG0 s3s
                :ARG1 (s3q / 伴侣
                    :mod (s3t / 同性))
                :condition (s3e / 情况
                    :quant (s3f / 某些))
                :aspect process)
            :aspect process)
        :aspect performance)
    :op2 (s3g / 具有-01
        :ARG0 (s3x / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s3y / 意义
            :mod (s3z / 重要))
        :affectee (s3w / 社区
            :mod (s3m / 同性恋)
            :part-of (s3o / religious-organization
                :name (s3n2 / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4v / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4c / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4d / 祝福-01
                :ARG0 s4s
                :ARG1 (s4e / and
                    :op1 (s4q / 伴侣
                        :mod (s4t / 同性))
                    :op2 (s4q2 / 伴侣
                        :mod (s4u / 传统
                            :polarity -)))
                :condition (s4f / 情况
                    :quant (s4g / 某些))
                :aspect process)
            :aspect process)
        :ARG2 (s4h / and
            :op1 (s4i / 成为-01
                :polarity -
                :ARG0 (s4x / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s4j / 一部分
                    :part-of (s4k / 仪式
                        :mod (s4l / 正式)
                        :mod (s4m / 教堂)))
                :aspect state)
            :op2 (s4o / 联系-02
                :polarity -
                :ARG0 s4x
                :ARG1 (s4r / or
                    :op1 (s4y / 结合-01
                        :mod (s4z / 民事))
                    :op2 (s4w / 婚礼))
                :aspect process)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-92
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5f / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5r / 发布-01
                :ARG0 (s5v / country
                    :name (s5n2 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5c / 宣布-01
        :ARG0 s5p
        :ARG1 (s5e / 变化
            :mod (s5g / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5i / 阻止-01
        :polarity -
        :ARG0 (s5q / person
            :name (s5n3 / name :op1 "人们"))
        :ARG1 (s5k / 接触-01
            :ARG0 (s5l / and
                :op1 (s5m / 教会)
                :op2 (s5o / 人
                    :ARG0-of (s5s / 寻求-01
                        :ARG1 (s5t / 帮助-01
                            :ARG0 (s5w / 上帝))
                        :manner (s5x / 祝福
                            :mod (s5y / 简单))
                        :condition (s5z / 情况
                            :mod (s5z2 / 各种))
                        :aspect process)))
            :aspect process)
        :aspect process)
    :op4 (s5i2 / 禁止-01
        :polarity -
        :ARG0 s5q
        :ARG1 s5k
        :aspect process))

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6v / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6x / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s6d / 标志
                :topic (s6e / and
                    :op1 (s6f / 欢迎-01
                        :ARG0 (s6g / 上帝)
                        :ARG1 (s6h / 人
                            :quant (s6i / 所有))
                        :aspect state)
                    :op2 (s6j / 接纳-01
                        :ARG0 (s6k / 天主)
                        :ARG1 (s6l / 人
                            :quant (s6m / 所有))
                        :aspect state)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6o / 指出-01
        :ARG0 (s6q / 文件
            :mod (s6r / 该))
        :ARG1 (s6s / 做出-01
            :ARG0 (s6t / 神父)
            :ARG1 (s6u / 决定)
            :manner (s6w / 基础
                :mod (s6y / 逐案))
            :aspect process)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7v / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG1 (s7c / 婚姻)
        :ARG2 (s7d / 之间
            :op1 (s7e / and
                :op1 (s7f / 男
                    :quant 1)
                :op2 (s7g / 女
                    :quant 1)))
        :mod (s7h / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-92
            :ARG2 (s8o / government-organization
                :name (s8n2 / name :op1 "教义" :op2 "部"))
            :ARG3 (s8j / 部长))
        :ARG1-of (s8h2 / have-org-role-92
            :ARG3 (s8k / 总主教))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / individual-person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8b / 坚定-01
        :ARG1 (s8c / 声明
            :mod (s8d / 新))
        :mod (s8e / 仍然)
        :topic (s8f / 方面
            :op1 (s8g / 教义
                :mod (s8l / 传统)
                :topic (s8m / 婚姻)
                :possessor (s8r / 教会)))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :polarity -
    :ARG1 (s9b / 人
        :mod (s9c / 那些)
        :ARG0-of (s9d / 接受-01
            :ARG1 (s9e / 祝福)
            :aspect process))
    :ARG2 (s9f / 达到-01
        :ARG0 s9b
        :ARG1 (s9g / and
            :op1 (s9h / 完美
                :mod (s9i / 道德))
            :op2 (s9j / 分析-01
                :mod (s9k / 彻底)
                :mod s9i
                :aspect process))
        :temporal (s9l / 事先)
        :aspect process)
    :ARG1-of (s9m / have-source-91
        :ARG2 (s9n / 声明
            :mod (s9o / 这份)))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10v / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity
        :year 2021)
    :ARG1 (s10b / 祝福-01
        :polarity -
        :ARG0 (s10s / 神父)
        :ARG1 (s10m / 婚姻
            :mod (s10t / 同性))
        :cause (s10c / 祝福-01
            :polarity -
            :ARG0 (s10g / 上帝)
            :ARG1 (s10z / 罪恶)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / identity-91
        :ARG1 (s11c / 祝福-01
            :aspect process)
        :ARG2 (s11d / 仪式
            :quant 1
            :unit (s11e / 种)
            :mod (s11f / 礼拜)
            :mod (s11g / or
                :op1 (s11h / 祈祷)
                :op2 (s11i / 祈求)))
        :place (s11j / 天主教堂)
        :aspect state)
    :op2 (s11k / 执行-01
        :ARG0 (s11l / 神父)
        :ARG1 s11c
        :frequency (s11m / 通常)
        :aspect habitual)
    :op3 (s11n / 请求-01
        :ARG0 s11l
        :ARG1 (s11o / 上帝)
        :ARG2 (s11p / 表示-01
            :ARG0 s11o
            :ARG1 (s11q / 仁慈)
            :ARG2 (s11r / or
                :op1 (s11s / 人
                    :ARG1-of (s11t / 祝福-01
                        :aspect process))
                :op2 (s11u / 人民))
            :aspect process)
        :aspect habitual)
    :op4 (s11v / but-91
        :ARG1 (s11w / 改变-01
            :polarity -
            :ARG0 s11j
            :ARG1 (s11x / 立场
                :mod (s11y / 基本)
                :possessor s11j)
            :aspect performance)
        :ARG2 (s11z / 表明-01
            :ARG0 (s11aa / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s11ab / 缓和-01
                :ARG1 (s11ac / 立场
                    :possessor s11j
                    :topic (s11ad / 问题
                        :mod (s11ae / 这个)))
                :mod (s11af / 一定)
                :aspect process)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12c / 教宗)
        :temporal (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12e / 试图-01
        :ARG0 s12p
        :mod (s12f / 一直)
        :ARG1 (s12g / 吸引-01
            :ARG1 (s12h / 群体
                :mod (s12i / 少数
                    :mod (s12j / 性)))
            :manner (s12k / 改变-01
                :ARG1 (s12l / 教义
                    :mod (s12m / 道德)
                    :quant (s12o / 某些))
                :aspect process)
            :purpose (s12q / 进入-01
                :ARG1 s12h
                :ARG2 (s12r / 教会)
                :aspect process)
            :aspect process)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / 教导-01
        :ARG0 (s13c / 教会)
        :ARG1 (s13d / and
            :op1 (s13e / 同性恋者)
            :op2 (s13f / 吸引
                :mod (s13g / 同性)))
        :ARG2 (s13h / identity-91
            :polarity -
            :ARG1 s13d
            :ARG2 (s13i / 罪)
            :aspect state)
        :aspect habitual)
    :ARG2 (s13j / identity-91
        :ARG1 (s13k / 性行为
            :mod (s13l / 同性))
        :ARG2 s13i
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1d)
               (s1d :overlap s1g)
               (document-creation-time :before s2c)
               (document-creation-time :before s3b)
               (s3b :after s3c)
               (document-creation-time :before s4a)
               (document-creation-time :before s5d)
               (s5d :overlap s5b)
               (s5b :before s5c)
               (document-creation-time :before s6b)
               (s6b :before s6o)
               (document-creation-time :before s7a)
               (document-creation-time :before s8a)
               (document-creation-time :before s9a)
               (document-creation-time :before s10d)
               (s10d :overlap s10a)
               (document-creation-time :overlap s11b)
               (document-creation-time :overlap s11k)
               (document-creation-time :overlap s11w)
               (document-creation-time :overlap s11z)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (s12b :before s12e)
               (document-creation-time :overlap s13b))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1d)
            (author :neutral-affirmative s1c)
            (author :full-negative s1e)
            (author :full-affirmative s2c)
            (author :full-negative s2d)
            (author :full-negative s2e)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3g)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s4c)
            (author :full-negative s4i)
            (author :full-negative s4o)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-negative s5i)
            (author :full-negative s5i2)
            (author :neutral-affirmative s5s)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6o)
            (author :full-affirmative s6s)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8b)
            (author :full-negative s9a)
            (author :full-affirmative s10a)
            (author :full-negative s10b)
            (author :full-negative s10c)
            (author :full-affirmative s11b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11n)
            (author :full-negative s11w)
            (author :full-affirmative s11z)
            (author :full-affirmative s11ab)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s13b)
            (author :full-negative s13h)
            (author :full-affirmative s13j))
    :coref ((s1p :same-entity s3p)
            (s1p :same-entity s5p)
            (s4v :same-entity s6v)
            (s1p :same-entity s12p)
            (s5f :same-entity s6q)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a3 / and
    :op1 (s1x / 批准-01
        :ARG0 (s1p2 / person
            :name (s1n / name
                :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name
                        :op1 (s1x17 / 天主教)))
                :ARG3 (s1x18 / 教宗)))
        :ARG1 (s1x2 / 祝福-01
            :ARG0 (s1x6 / 神父)
            :ARG1 (s1x3 / 结合-01
                :ARG1 (s1x4 / 伴侣
                    :mod (s1x5 / 同性)))
            :aspect performance)
        :aspect performance)
    :op2 (s1x7 / 认为-01
        :ARG0 s1p2
        :ARG1 (s1x9 / 受到-01
            :ARG1 (s1x10 / 考究
                :topic (s1x11 / 道德))
            :polarity -
            :aspect state
            :temporal (s1x8 / 获得-01
                :ARG1 (s1a / and
                    :op1 (s1x13 / 恩典
                        :possessor-of (s1x14 / 上帝))
                    :op2 (s1x12 / 慈爱
                        :possessor-of (s1s / s1x16)))
                :aspect performance))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2x / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name
                :op1 "方济各"))
        :ARG1 (s2c / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2x2 / 之间
                    :op1 (s2a / and
                        :op1 (s2x16 / 男
                            :quant (s2x17 / 一))
                        :op2 (s2x7 / 女
                            :quant (s2x15 / 一))))
                :ARG2 (s2x19 / 婚姻)
                :mod (s2x14 / 只能)
                :aspect state)
            :ARG2 (s2a4 / and
                :op1 (s2x3 / 进行-01
                    :ARG0 (s2x8 / 仪式
                        :mod (s2x9 / 祝福))
                    :temporal (s2x4 / 同时)
                    :ARG0 (s2x5 / 结合
                        :mod (s2x6 / 民事))
                    :polarity -
                    :aspect state)
                :op2 (s2x10 / 出现-01
                    :ARG0 s2x8
                    :ARG1 (s2a2 / and
                        :op1 (s2x12 / 服饰
                            :mod (s2x13 / 婚礼))
                        :op2 (s2x11 / 手势
                            :mod s2x13))
                    :aspect state
                    :polarity -)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name
            :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3x2 / 教宗)))
    :ARG1 (s3x3 / 允许-01
        :ARG1 (s3x4 / 祝福-01
            :ARG0 (s3x5 / 神父)
            :ARG1 (s3x6 / 伴侣
                :mod (s3x7 / 同性))
            :condition (s3x8 / 情况
                :mod (s3x9 / 某些))
            :aspect performance)
        :ARG0-of (s3x10 / 具有-01
            :ARG1 (s3x15 / 意义
                :mod (s3x16 / 重要))
            :aspect state
            :affectee (s3x11 / 社区
                :part (s3x12 / 天主教会
                    :place (s3x13 / 罗马))
                :mod (s3x14 / 同性恋)))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4c2 / country
        :name (s4n / name
            :op1 (s4x2 / 梵蒂冈)))
    :ARG1 (s4a / and
        :op1 (s4x3 / 允许-01
            :ARG1 (s4x4 / 祝福-01
                :ARG0 (s4x5 / 神父)
                :ARG1 (s4a2 / and
                    :op1 (s4x6 / 伴侣
                        :mod (s4x7 / 同性))
                    :op2 (s4x8 / 伴侣
                        :mod (s4x9 / 非
                            :mod (s4x10 / 传统))))
                :condition (s4x11 / 情况
                    :mod (s4x12 / 某些))
                :aspect habitual)
            :aspect habitual)
        :op2 (s4b / but-91
            :ARG1 (s4x13 / 成为-01
                :ARG1 (s4x14 / 部分
                    :quant 1
                    :mod (s4x15 / 教堂
                        :mod (s4x16 / 正式)
                        :ARG1-of (s4x17 / 仪式-01)))
                :aspect habitual)
            :ARG2 (s4c / contact-01
                :ARG1 (s4a3 / or
                    :op1 (s4x18 / 结合-01
                        :ARG1 (s4x19 / 民事)
                        :aspect habitual)
                    :op2 (s4x20 / 婚礼))
                :aspect habitual))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 批准-02
        :ARG0 (s5p / person
            :name (s5n2 / name
                :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5x25 / 教宗)))
        :ARG1 (s5x22 / 文件
            :ARG1-of (s5x23 / 发布-01
                :ARG0 (s5c / country
                    :name (s5n / name
                        :op1 "梵蒂冈")))
            :unit (s5x24 / 份)
            :quant 1)
        :aspect performance
        :temporal (s5d / date-entity
            :day 18
            :month 12))
    :op2 (s5x2 / 宣布-01
        :ARG0 s5p
        :ARG1 (s5a2 / and
            :op1 (s5x20 / 变化
                :mod (s5x21 / 这)
                :quant 1))
        :aspect performance)
    :op3 (s5i2 / implicit-predicate
        :ARG0 s5p
        :ARG1 (s5o / or
            :op1 (s5x4 / 阻止-02
                :ARG0 (s5x16 / 人们)
                :ARG1 (s5x15 / 教会)
                :ARG2 (s5x5 / 接触-01
                    :ARG0 (s5s3 / s5x15)
                    :ARG0 (s5x6 / 人
                        :ARG0-of (s5x7 / 寻求-01
                            :ARG1 (s5x13 / 帮助-01
                                :ARG0 (s5x14 / 上帝))
                            :mod (s5x8 / 在-下
                                :op1 (s5x18 / 情况
                                    :mod (s5x17 / 各种)))
                            :manner (s5x9 / 通过-04
                                :ARG1 (s5x11 / 祝福
                                    :mod (s5x12 / 简单-的))
                                :mod (s5x10 / 可能)))))
                :aspect state
                :polarity -
                :quote s5i2)
            :op2 (s5x3 / 禁止-01
                :ARG0 (s5s2 / s5x27)
                :ARG1 (s5s / s5x29)
                :aspect state
                :polarity -
                :quote s5i2))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6x / 表示-01
        :ARG0 (s6c / country
            :name (s6n / name
                :op1 (s6x2 / 梵蒂冈)))
        :ARG1 (s6x3 / 成为-01
            :ARG0 (s6x19 / 这)
            :ARG1 (s6x4 / 标志
                :mod (s6a / and
                    :op1 (s6x5 / 欢迎-01
                        :ARG0 (s6x6 / 上帝)
                        :ARG1 (s6x7 / 人
                            :quant (s6x8 / 所有)))
                    :op2 (s6x9 / 接纳-01
                        :ARG0 (s6x10 / 天主)
                        :ARG1 s6x7)))
            :aspect state)
        :aspect state)
    :ARG2 (s6x11 / 指出-01
        :ARG0 (s6x12 / 文件
            :mod (s6x13 / 该))
        :ARG1 (s6x14 / 决定-01
            :ARG0 (s6x15 / 神父)
            :place (s6x17 / 基础
                :mod (s6x18 / 逐案))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7c / country
        :name (s7n / name
            :op1 (s7x2 / 梵蒂冈)))
    :ARG1 (s7x3 / 视-01
        :ARG0 s7c
        :ARG1 (s7x4 / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7x5 / 之间
                :op1 (s7a / and
                    :op1 (s7x6 / 男
                        :quant (s7x9 / 一))
                    :op2 (s7x7 / 女
                        :quant (s7x10 / 一)))))
        :mod (s7x8 / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name
                    :op1 (s8x2 / 教义-部)))
            :ARG3 (s8a2 / and
                :op1 (s8x3 / 部长)
                :op2 (s8x4 / 总-主教)))
        :ARG1-of (s8i2 / identity-91
            :ARG2 (s8p2 / person
                :name (s8n3 / name
                    :op1 (s8v / víctor)
                    :op2 (s8m / manuel)
                    :op3 (s8f / fernández)))))
    :ARG1 (s8a / 坚定-01
        :ARG1 (s8d / 声明
            :mod (s8d2 / 新))
        :topic (s8y / 教义
            :mod (s8y2 / 传统)
            :topic (s8x5 / 婚姻)
            :possessor-of (s8x6 / 教会))
        :aspect state
        :mod (s8x7 / 仍然)))

# ::snt 9
# sentence level graph:
(s9x / 要求-02
    :ARG1 (s9x4 / 人
        :ARG0-of (s9x5 / 接受-01
            :ARG1 (s9x6 / 祝福)
            :aspect performance)
        :mod (s9x7 / 那些))
    :ARG2 (s9a / and
        :op1 (s9x8 / 达到-01
            :ARG0 s9x4
            :ARG1 (s9x13 / 完美
                :place (s9x14 / 道德))
            :temporal (s9x9 / 事先)
            :aspect performance)
        :op2 (s9i2 / implicit-predicate
            :ARG1 (s9x10 / 分析
                :mod (s9x11 / 道德)
                :mod (s9x12 / 彻底))
            :aspect performance))
    :place (s9x2 / 声明
        :mod (s9x3 / 这份))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c / country
        :name (s10n / name
            :op1 (s10x2 / 梵蒂冈)))
    :ARG1 (s10x3 / 祝福-01
        :ARG0 (s10x4 / 神父)
        :ARG1 (s10x5 / 婚姻
            :mod (s10x6 / 同性))
        :polarity -
        :aspect performance
        :cause (s10x7 / 祝福-01
            :ARG0 (s10x8 / 上帝)
            :ARG1 (s10x9 / 罪恶)
            :polarity -
            :aspect performance
            :quote (s10q / quote
                :content "祝福罪恶")))
    :temporal (s10d / date-entity
        :year 2021))

# ::snt 11
# sentence level graph:
(s11m / and
    :snt1 (s11a / and
        :op1 (s11i2 / identity-91
            :ARG1 (s11x15 / 祝福
                :place (s11x16 / 教堂
                    :mod (s11x17 / 天主)))
            :ARG2 (s11x / 仪式
                :mod (s11x2 / 礼拜)
                :mod (s11o2 / or
                    :op1 (s11x5 / 祈祷)
                    :op2 (s11x4 / 祈求)))
            :aspect state)
        :op2 (s11x3 / 执行-01
            :ARG0 (s11x8 / 神父)
            :ARG1 s11x15
            :mod (s11x7 / 通常))
        :op3 (s11x6 / 请求-01
            :ARG0 (s11s4 / s11x8)
            :ARG1 (s11x11 / 上帝)
            :ARG2 (s11x10 / 表示-01
                :ARG0 s11x11
                :ARG1 (s11x9 / 仁慈)
                :ARG2 (s11o / or
                    :op1 (s11x13 / 人)
                    :op2 (s11x12 / 人民)
                    :ARG1-of (s11x14 / 祝福-01
                        :ARG0 s11x11)))))
    :snt2 (s11b / but-91
        :ARG1 (s11x26 / 改变-01
            :ARG0 (s11x24 / 教堂
                :mod (s11x25 / 天主))
            :ARG1 (s11x22 / 立场
                :mod (s11x23 / 基本)
                :possessor-of (s11s3 / s11x24))
            :polarity -
            :aspect state)
        :ARG2 (s11x27 / 表明-01
            :ARG0 (s11x28 / 这)
            :ARG1 (s11e / exist-91
                :ARG1 (s11x29 / 立场
                    :topic (s11x19 / 问题
                        :mod (s11x20 / 这个))
                    :possessor-of (s11s / s11x24))
                :ARG2 (s11x30 / 缓和
                    :mod (s11x31 / 一定-的)))
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name
                :op1 "方济各"))
        :ARG1 (s12x4 / 教宗)
        :time (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12x2 / 试图-01
        :ARG0 s12p
        :ARG1 (s12x3 / 吸引-01
            :ARG1 (s12x5 / 群体
                :mod (s12s / 性
                    :mod (s12s2 / 少数))
                :ARG0-of (s12e / 进入-01
                    :ARG1 (s12x6 / 教会)
                    :aspect performance))
            :manner (s12c2 / 改变-01
                :ARG1 (s12d2 / 教义
                    :mod (s12m / 道德)
                    :mod (s12q / 某些))
                :aspect performance)
            :aspect habitual)
        :temporal (s12t / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG2 (s13x / 教导-01
        :ARG0 (s13x7 / 教会)
        :ARG2 (s13c / contrast-91
            :ARG1 (s13i2 / identity-91
                :ARG1 (s13a / and
                    :op1 (s13x5 / 者
                        :mod (s13x6 / 同性恋))
                    :op2 (s13x3 / 吸引
                        :mod (s13x4 / 同性)))
                :ARG2 (s13x2 / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i3 / identity-91
                :ARG1 (s13x8 / 性行为
                    :mod (s13x9 / 同性))
                :ARG2 (s13x10 / 罪)
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :modal ((root :modal author)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (author :full-negative s1x9)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)))

### Differences between run 1 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; 认为-01 :ARG0 person ... (9 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 祝福-01 :ARG1 结合; 结合; 结合 :possessor 伴侣; 祝福-01 :aspect process; 认为-01 :ARG0 individual-person; 受到-01 :ARG1 考究-01 ... (9 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻; exist-91 :mod 只能 ... (10 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state; and :op2 进行-01 ... (7 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 情况 :mod 某些; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马 ... (1 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 情况 :quant 某些; 祝福-01 :aspect process; 允许-01 :aspect process; and :op2 具有-01 ... (8 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 情况 :mod 某些; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分 ... (15 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 情况 :quant 某些; 祝福-01 :aspect process; 允许-01 :aspect process; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :polarity -; 成为-01 :ARG0 这 ... (20 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化; and :op3 implicit-predicate ... (38 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化 ... (27 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 标志 :mod and; 人 :quant 所有; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 标志 :topic and; 人 :mod 所有; 欢迎-01 :aspect process; 人; 人 :mod 所有; 所有; 接纳-01 :aspect process; 表示-01 :aspect performance; 指出-01 :ARG1 做出-01; 做出-01; 做出-01 :ARG0 神父; 做出-01 :ARG1 决定; 决定 ... (3 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (12 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; religious-organization; religious-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-92 :ARG3 部长; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 总主教 ... (11 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance; 要求-02 :place 声明; 声明 :mod 这份; 这份; 要求-02 :aspect performance
  you have, the gold does not: 接受-01 :aspect state; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 达到-01 :aspect process; have-source-91 :ARG1 要求-02; have-source-91; have-source-91 :ARG2 声明; 声明 :quant 这; 这; 声明 :unit 份; 份 ... (1 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect process; 祝福-01 :aspect process; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; and :snt2 but-91; 改变-01 :ARG0 教堂; 教堂; 教堂 :mod 天主 ... (16 more)
  you have, the gold does not: 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place 天主教堂; 天主教堂; 执行-01 :aspect habitual; 祝福-01 :ARG1 人; 祝福-01 :aspect state; 表示-01 :aspect process; 请求-01 :aspect process; and :op4 but-91; 改变-01 :ARG0 天主教堂; 立场 :possessor 天主教堂; 改变-01 :aspect performance ... (12 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 教义 :mod 某些; 改变-01 :aspect performance ... (3 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01; 进入-01 :aspect process; 吸引-02 :manner 改变-01 ... (6 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; contrast-91 :ARG2 identity-91; 罪 ... (1 more)
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 同性恋者; 同性恋者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引; 教导-01 :aspect habitual; but-91 :ARG2 identity-91
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (document-creation-time :before 认为-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 时(s1)); (时(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 考究-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (进行-01(s2) :overlap 同时(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :after 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)) ... (104 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :aspect performance; 认为-01 :ARG0 person; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德 ... (6 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 祝福-01 :aspect process; 认为-01 :ARG0 individual-person; 受到-01 :ARG1 考究-01; 考究-01; 考究-01 :mod 道德; 考究-01 :aspect process ... (7 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻; exist-91 :mod 只能 ... (12 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :aspect state; and :op2 进行-01; 进行-01 :ARG1 仪式; 同时 :op1 结合-01 ... (7 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 情况 :mod 某些; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马 ... (1 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 情况 :quant 某些; 祝福-01 :aspect process; 允许-01 :aspect process; and :op2 具有-01 ... (10 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 情况 :mod 某些; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分 ... (13 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 情况 :quant 某些; 祝福-01 :aspect process; 允许-01 :aspect process; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :polarity -; 成为-01 :ARG0 thing ... (18 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化; and :op3 implicit-predicate; implicit-predicate ... (33 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化 ... (21 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 标志 :topic and; 欢迎-01 :aspect state; 人; 人 :quant 所有; 所有; 接纳-01 :aspect state; 表示-01 :aspect performance; 指出-01 :ARG1 做出-01; 做出-01 ... (6 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (13 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "教义"; name :op2 "部"; have-org-role-92 :ARG3 部长; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 总主教 ... (13 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 道德; 分析 :mod 彻底; implicit-predicate :aspect performance ... (2 more)
  you have, the gold does not: 接受-01 :aspect process; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :mod 彻底; 分析-01 :mod 道德; 分析-01 :aspect process; 达到-01 :aspect process; have-source-91 :ARG1 要求-02; have-source-91; have-source-91 :ARG2 声明 ... (1 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect process; 祝福-01 :aspect process; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝 ... (19 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect process; 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place 天主教堂; 天主教堂; 执行-01 :ARG1 祝福-01; 执行-01 :frequency 通常; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01; 祝福-01 :aspect process ... (17 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 群体 :mod 性; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 教义 :mod 某些; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直 ... (1 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :mod 一直; 群体 :mod 少数; 少数 :mod 性; 教义 :quant 某些; 改变-01 :aspect process; 吸引-01 :purpose 进入-01; 进入-01 :ARG1 群体; 进入-01 :ARG2 教会; 进入-01 :aspect process ... (2 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; 同性恋; contrast-91 :ARG2 identity-91; 罪; 教导-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 and; and :op1 同性恋者; 同性恋者; 教导-01 :ARG2 identity-91; 教导-01 :aspect habitual; but-91 :ARG2 identity-91
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-affirmative 获得-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (document-creation-time :before 重申-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :after 允许-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s1) :same-entity individual-person(s3)); (document-creation-time :before 表示-01(s4)); (root :modal author); (author :full-affirmative 表示-01(s4)); (author :neutral-affirmative 允许-01(s4)); (author :full-negative 成为-01(s4)); (author :full-negative 联系-02(s4)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 批准-01(s5)); (批准-01(s5) :before 宣布-01(s5)); (root :modal author); (author :full-affirmative 批准-01(s5)); (author :full-affirmative 宣布-01(s5)) ... (53 more)

## Practice document 7 (zh-t0015)

The document, one sentence per line: the sentence number, a tab, its words.

1	随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。
2	面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。
3	随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。
4	面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。
5	部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。
6	有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。
7	冬至 广州 温 3.3 °C 至 12 °C 。
8	广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。
9	面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。
10	教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。
11	强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。
12	广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 宜 提供 学生 热饮 以 避寒 ，
13	宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。
14	专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。
15	而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。
16	教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。
17	泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。
18	专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 下跌-02
        :ARG0 (s1c / 气温
            :place (s1d / city
                :name (s1e / name :op1 "广州" :op2 "市")))
        :ARG1 (s1f / temperature-quantity
            :quant 3.3
            :unit (s1g / 度))
        :manner (s1h / 急骤)
        :temporal (s1i / 随着
            :op1 (s1j / 袭击-01
                :ARG0 (s1k / 寒潮
                    :mod (s1l / 罕见)
                    :ARG1-of (s1m / 带来-01
                        :ARG0 (s1n / 当日
                            :mod (s1o / 冬至))
                        :aspect performance))
                :ARG1 (s1p / province
                    :name (s1q / name :op1 "广东"))
                :aspect performance))
        :aspect performance)
    :op2 (s1r / 打破-01
        :ARG0 s1b
        :ARG1 (s1s / 纪录
            :temporal (s1t / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 引发-01
    :ARG0 (s2b / 强制-01
        :ARG0 (s2c / 学校)
        :ARG1 (s2d / 学生)
        :ARG2 (s2e / 穿-01
            :ARG0 s2d
            :ARG1 (s2f / 校服)
            :temporal (s2g / 下
                :op1 (s2h / 寒潮))
            :aspect activity)
        :aspect state)
    :ARG1 (s2i / 关注-01
        :mod (s2j / 广泛)
        :aspect state)
    :condition (s2k / 面对-01
        :ARG1 (s2l / 学生
            :ARG0-of (s2m / 返校-01
                :place (s2n / 环境
                    :mod (s2o / 严寒))
                :mod (s2p / 首次)
                :aspect performance))
        :aspect state)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3b / 地
        :example (s3c / and
            :op1 (s3d / province
                :name (s3e / name :op1 "广东"))
            :op2 (s3f / city
                :name (s3g / name :op1 "广州"))))
    :ARG1 (s3h / 温
        :temporal (s3i / 今年)
        :ARG1-of (s3j / have-degree-91
            :ARG2 (s3k / 低)
            :ARG3 (s3l / 最)))
    :temporal (s3m / 随着
        :op1 (s3n / 带来-01
            :ARG0 (s3o / 积雪)
            :ARG1 (s3p / 寒潮
                :mod (s3q / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 发出-01
        :ARG0 (s4c / 部门
            :mod (s4d / 教育)
            :place (s4e / 地
                :quant (s4f / 多)))
        :ARG1 (s4g / 提醒-01
            :aspect performance)
        :aspect performance)
    :op2 (s4h / 要求-02
        :ARG0 s4c
        :ARG1 (s4i / 学校)
        :ARG2 (s4j / 强迫-01
            :polarity -
            :ARG0 s4i
            :ARG1 (s4k / 学生)
            :ARG2 (s4l / 穿-01
                :ARG0 s4k
                :ARG1 (s4m / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s4n / 重视-01
        :ARG0 s4c
        :ARG1 (s4o / 安全
            :possessor s4k)
        :aspect state)
    :condition (s4p / 面对-01
        :ARG1 (s4q / 学生
            :ARG0-of (s4r / 返校-01
                :place (s4s / 天气
                    :mod (s4t / 寒冷))
                :mod (s4u / 首次)
                :aspect performance))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :polarity -
            :ARG0 (s5d / 小学
                :quant (s5e / 部分))
            :ARG2 (s5f / 穿-01
                :ARG1 (s5g / 校服)
                :place (s5h / 外)
                :aspect process)
            :aspect habitual)
        :op2 (s5i / 提供-01
            :ARG0 (s5j / 校)
            :ARG1 (s5k / 保暖服)
            :aspect habitual))
    :ARG2 (s5l / 投诉-01
        :ARG0 (s5m / 家长
            :mod (s5n / 中学生))
        :ARG1 (s5o / and
            :op1 (s5p / 强制-01
                :ARG0 (s5q / 初中)
                :ARG2 (s5r / 穿-01
                    :ARG1 (s5s / 校服
                        :mod (s5t / 外套))
                    :aspect process)
                :aspect habitual)
            :op2 (s5u / 保暖-01
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6b / 学生
        :ARG0-of (s6c / 发-01
            :ARG1 (s6d / 视频)
            :aspect performance))
    :ARG1 (s6e / and
        :op1 (s6f / 要求-02
            :ARG0 (s6g / 学校)
            :ARG2 (s6h / 着-01
                :ARG1 (s6i / 校服
                    :mod (s6j / 外套))
                :place (s6k / 外)
                :aspect process)
            :aspect state)
        :op2 (s6l / 酷似-01
            :ARG0 (s6m / 学生
                :quant (s6n / 许多))
            :ARG1 (s6o / 轮胎人)
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / 温
    :place (s7b / city
        :name (s7c / name :op1 "广州"))
    :temporal (s7d / 冬至)
    :ARG1-of (s7e / have-value-91
        :ARG2 (s7f / value-interval
            :op1 (s7g / temperature-quantity
                :quant 3.3
                :unit (s7h / °C))
            :op2 (s7i / temperature-quantity
                :quant 12
                :unit (s7j / °C)))))

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8b / government-organization
        :name (s8c / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8d / 强制-01
        :polarity -
        :ARG2 (s8e / 要求-02
            :ARG1 (s8f / 学生)
            :ARG2 (s8g / 穿-01
                :ARG0 s8f
                :ARG1 (s8h / 校服)
                :manner (s8i / 统一)
                :purpose (s8j / 返校-01
                    :ARG0 s8f
                    :aspect process)
                :aspect process)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 回应-01
    :ARG0 (s9b / government-organization
        :name (s9c / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG2 (s9d / and
        :op1 (s9e / 提醒-01
            :ARG0 s9b
            :ARG1 (s9f / 学校)
            :ARG2 (s9g / 重视-01
                :ARG0 s9f
                :ARG1 (s9h / 安全)
                :aspect state)
            :aspect performance)
        :op2 (s9i / 强制-01
            :polarity -
            :ARG2 (s9j / 要求-02
                :ARG1 (s9k / 校服)
                :aspect process)
            :aspect process)
        :op3 (s9l / 促进-01
            :ARG0 s9b
            :ARG1 (s9m / 做好-01
                :ARG0 (s9n / 学生)
                :ARG1 (s9o / and
                    :op1 (s9p / 防寒-00
                        :aspect process)
                    :op2 (s9q / 保暖-01
                        :aspect process))
                :aspect process)
            :aspect process))
    :condition (s9r / 面对-01
        :ARG1 (s9s / 情况
            :mod (s9t / 此))
        :aspect state)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 专家
        :mod (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / 壮观-01
            :ARG0 (s10f / 幅度
                :mod (s10g / 下跌-01
                    :ARG0 (s10h / 气温
                        :place (s10i / 地区
                            :mod (s10j / 南方))
                        :temporal (s10k / 今年))
                    :aspect process))
            :aspect state)
        :op2 (s10l / 感冒-01
            :ARG0 (s10m / 返校生
                :mod (s10n / 首批))
            :aspect process))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG2 (s11d / 校服)
            :aspect process)
        :ARG1 (s11e / 安全)
        :aspect process)
    :op2 (s11f / 指引-01
        :ARG0 (s11g / 部门
            :mod (s11h / 教育))
        :ARG1 (s11i / 学校)
        :manner (s11k / 生命
            :mod (s11l / 至上))
        :aspect performance)
    :op3 (s11p / 着重-01
        :ARG0 s11i
        :ARG1 (s11m / 体验-01
            :ARG0 (s11n / 学生)
            :ARG1 (s11o / 安全)
            :aspect state)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / government-organization
        :name (s12c / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity
        :day 22)
    :ARG1 (s12e / 提醒-01
        :ARG0 s12b
        :ARG1 (s12f / 学校
            :quant (s12g / 各))
        :temporal (s12h / 时
            :op1 (s12i / 通知-01
                :ARG1 (s12j / 返校-01
                    :aspect process)
                :aspect process))
        :ARG2 (s12k / and
            :op1 (s12l / 提醒-01
                :ARG0 s12f
                :ARG1 (s12m / 学生)
                :ARG2 (s12n / 注意-01
                    :ARG0 s12m
                    :ARG1 (s12o / 保暖-01
                        :aspect process)
                    :aspect process)
                :aspect process)
            :op2 (s12p / 强制-01
                :polarity -
                :ARG0 s12f
                :ARG2 (s12q / 要求-02
                    :ARG1 s12m
                    :ARG2 (s12r / 穿-01
                        :ARG0 s12m
                        :ARG1 (s12s / 校服)
                        :aspect process)
                    :aspect process)
                :aspect process)
            :op3 (s12t / 提供-01
                :ARG0 s12f
                :ARG1 (s12u / 热饮)
                :ARG2 s12m
                :purpose (s12v / 避寒-00
                    :aspect process)
                :aspect process))
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :ARG0 (s13b / 学校
        :quant (s13c / 多)
        :unit (s13d / 所)
        :place (s13e / city
            :name (s13f / name :op1 "宁波")))
    :mod (s13g / 同样)
    :ARG1 (s13h / 穿-01
        :polarity -
        :ARG0 (s13i / 学生)
        :ARG1 (s13j / 校服)
        :purpose (s13k / 上下课-00
            :aspect process)
        :temporal (s13l / 近期)
        :aspect process)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / 异常-01
            :ARG0 (s14e / 速度
                :mod (s14f / 降温-01
                    :place (s14g / 地区
                        :mod (s14h / 南方))
                    :aspect process))
            :temporal (s14i / 今年)
            :aspect state)
        :op2 (s14j / 感冒-01
            :ARG0 (s14k / 学生
                :ord (s14l / ordinal-entity
                    :value 1
                    :unit (s14m / 批))
                :ARG0-of (s14n / 体验-01
                    :ARG1 (s14o / 寒冬)
                    :aspect activity))
            :aspect process))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 导致-01
    :ARG0 (s15b / 习惯-01
        :ARG0 (s15c / 中学
            :quant (s15d / 部分))
        :ARG1 (s15e / 强制-01
            :ARG2 (s15f / 校服)
            :aspect habitual)
        :temporal (s15g / 过去)
        :aspect habitual)
    :ARG1 (s15h / 保暖-01
        :polarity -
        :ARG0 (s15i / 学生)
        :place (s15j / 天气
            :mod (s15k / 严寒))
        :aspect state)
    :aspect process)

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16b / 部门
        :mod (s16c / 教育))
    :ARG1 (s16d / 学校)
    :ARG2 (s16e / identity-91
        :ARG1 (s16f / 安全
            :possessor (s16g / 学生))
        :ARG2 (s16h / 任务
            :mod (s16i / 首要))
        :temporal (s16j / 下
            :op1 (s16k / 安排-01
                :aspect process))
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / government-organization
            :name (s17d / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17e / 通知-01
            :aspect performance)
        :mod (s17f / 也)
        :aspect performance)
    :op2 (s17g / 禁止-01
        :ARG0 s17c
        :ARG1 (s17h / 强迫-01
            :ARG0 (s17i / 校方)
            :ARG1 (s17j / 学生)
            :ARG2 (s17k / 穿-01
                :ARG0 s17j
                :ARG1 (s17l / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s17m / 保障-01
        :ARG0 s17g
        :ARG1 (s17n / 做足-01
            :ARG0 s17j
            :ARG1 (s17o / 防护)
            :manner (s17p / 及时)
            :temporal (s17q / 情况
                :mod (s17r / 经历-01
                    :polarity -
                    :ARG0 s17j
                    :ARG1 (s17s / 寒潮)
                    :duration (s17t / 久)
                    :aspect state))
            :aspect process)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / and
        :op1 (s18d / or
            :op1 (s18e / 延后-01
                :ARG0 (s18f / 学校)
                :ARG1 (s18g / 日期
                    :mod (s18h / 返校))
                :manner (s18i / 适度)
                :aspect process)
            :op2 (s18j / 安排-01
                :ARG0 s18f
                :ARG1 (s18k / 返校-01
                    :manner (s18l / 分批)
                    :aspect process)
                :aspect process))
        :op2 (s18m / 有利于-01
            :ARG0 s18d
            :ARG1 (s18n / 适应-01
                :ARG0 (s18o / 学生)
                :aspect process)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1n)
               (s1n :overlap s1j)
               (s1j :overlap s1m)
               (s1j :overlap s1b)
               (s1b :overlap s1r)
               (document-creation-time :overlap s1t)
               (document-creation-time :before s2a)
               (s2a :overlap s2b)
               (s2b :overlap s2e)
               (s2a :overlap s2i)
               (s2k :before s2m)
               (s2a :overlap s2k)
               (document-creation-time :overlap s3i)
               (s3i :overlap s3a)
               (s3a :overlap s3n)
               (document-creation-time :before s4b)
               (s4b :overlap s4h)
               (s4h :after s4j)
               (s4j :overlap s4l)
               (s4b :overlap s4n)
               (s4b :overlap s4p)
               (s4p :before s4r)
               (document-creation-time :overlap s5c)
               (s5c :overlap s5f)
               (document-creation-time :overlap s5i)
               (document-creation-time :before s5l)
               (s5l :overlap s5p)
               (s5p :overlap s5r)
               (s5p :overlap s5u)
               (document-creation-time :before s6a)
               (s6a :overlap s6c)
               (s6a :overlap s6f)
               (s6f :overlap s6h)
               (s6f :overlap s6l)
               (document-creation-time :before s7d)
               (document-creation-time :before s8a)
               (s8a :after s8d)
               (s8d :overlap s8e)
               (s8e :overlap s8g)
               (s8g :after s8j)
               (document-creation-time :before s9a)
               (s9a :overlap s9e)
               (s9e :overlap s9g)
               (s9a :overlap s9i)
               (s9i :overlap s9j)
               (s9a :overlap s9l)
               (s9l :overlap s9m)
               (s9m :overlap s9p)
               (s9m :overlap s9q)
               (s9a :overlap s9r)
               (document-creation-time :before s10a)
               (s10a :overlap s10e)
               (s10e :overlap s10g)
               (document-creation-time :overlap s10k)
               (s10a :after s10l)
               (document-creation-time :overlap s11b)
               (s11b :overlap s11c)
               (document-creation-time :before s11f)
               (s11f :overlap s11p)
               (s11p :overlap s11m)
               (document-creation-time :before s12d)
               (s12d :overlap s12a)
               (s12a :overlap s12e)
               (s12e :overlap s12h)
               (s12h :overlap s12i)
               (s12i :after s12j)
               (s12e :after s12l)
               (s12l :overlap s12n)
               (s12n :overlap s12o)
               (s12e :after s12p)
               (s12p :overlap s12q)
               (s12q :overlap s12r)
               (s12e :after s12t)
               (s12t :after s12v)
               (document-creation-time :before s13a)
               (document-creation-time :overlap s13l)
               (s13l :overlap s13h)
               (s13h :overlap s13k)
               (document-creation-time :before s14a)
               (s14a :overlap s14d)
               (s14d :overlap s14f)
               (document-creation-time :overlap s14i)
               (s14a :overlap s14n)
               (s14a :after s14j)
               (document-creation-time :before s15g)
               (s15g :overlap s15b)
               (s15b :overlap s15e)
               (s15b :after s15a)
               (s15a :overlap s15h)
               (document-creation-time :before s16a)
               (s16a :after s16e)
               (s16e :overlap s16k)
               (document-creation-time :before s17b)
               (s17b :overlap s17e)
               (s17b :overlap s17g)
               (s17g :overlap s17h)
               (s17h :overlap s17k)
               (s17g :after s17m)
               (s17m :overlap s17n)
               (s17n :overlap s17r)
               (document-creation-time :before s18a)
               (s18a :after s18e)
               (s18a :after s18j)
               (s18j :overlap s18k)
               (s18a :overlap s18m)
               (s18m :overlap s18n))
    :modal ((root :modal author)
            (author :full-affirmative s1j)
            (author :full-affirmative s1m)
            (author :full-affirmative s1b)
            (author :full-affirmative s1r)
            (author :full-affirmative s2a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2k)
            (author :full-affirmative s2m)
            (author :full-affirmative s3a)
            (author :full-affirmative s3n)
            (author :full-affirmative s4b)
            (author :full-affirmative s4h)
            (author :full-negative s4j)
            (author :full-negative s4l)
            (author :full-affirmative s4n)
            (author :full-affirmative s4p)
            (author :full-affirmative s4r)
            (author :full-negative s5c)
            (author :full-negative s5f)
            (author :full-affirmative s5i)
            (author :full-affirmative s5l)
            (author :full-affirmative s5p)
            (author :full-affirmative s5r)
            (author :partial-negative s5u)
            (author :full-affirmative s6a)
            (author :full-affirmative s6c)
            (author :full-affirmative s6f)
            (author :full-affirmative s6h)
            (author :full-affirmative s6l)
            (author :full-negative s8d)
            (author :full-affirmative s8a)
            (author :full-negative s8e)
            (author :full-negative s8g)
            (author :full-negative s8j)
            (author :full-affirmative s9a)
            (author :full-affirmative s9e)
            (author :full-affirmative s9g)
            (author :full-negative s9i)
            (author :full-negative s9j)
            (author :full-affirmative s9l)
            (author :full-affirmative s9m)
            (author :full-affirmative s9p)
            (author :full-affirmative s9q)
            (author :full-affirmative s9r)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10g)
            (author :partial-affirmative s10l)
            (author :neutral-affirmative s11b)
            (author :neutral-affirmative s11c)
            (author :full-affirmative s11f)
            (author :full-affirmative s11p)
            (author :full-affirmative s11m)
            (author :full-affirmative s12a)
            (author :full-affirmative s12e)
            (author :full-affirmative s12i)
            (author :full-affirmative s12j)
            (author :full-affirmative s12l)
            (author :full-affirmative s12n)
            (author :full-affirmative s12o)
            (author :full-negative s12p)
            (author :full-negative s12q)
            (author :full-negative s12r)
            (author :neutral-affirmative s12t)
            (author :neutral-affirmative s12v)
            (author :full-affirmative s13a)
            (author :neutral-affirmative s13h)
            (author :neutral-affirmative s13k)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14f)
            (author :full-affirmative s14n)
            (author :partial-affirmative s14j)
            (author :full-affirmative s15b)
            (author :full-affirmative s15e)
            (author :neutral-affirmative s15a)
            (author :partial-negative s15h)
            (author :full-affirmative s16a)
            (author :full-affirmative s16e)
            (author :full-affirmative s16k)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s17g)
            (author :full-negative s17h)
            (author :full-negative s17k)
            (author :partial-affirmative s17m)
            (author :partial-affirmative s17n)
            (author :full-negative s17r)
            (author :full-affirmative s18a)
            (author :neutral-affirmative s18e)
            (author :neutral-affirmative s18j)
            (author :neutral-affirmative s18k)
            (author :partial-affirmative s18m)
            (author :partial-affirmative s18n))
    :coref ((s8b :same-entity s9b)
            (s9b :same-entity s12b)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1z / 至-00
        :ARG0 (s1q / 气温
            :place (s1c / city
                :name (s1n / name :op1 "广州" :op2 "市")))
        :ARG1 (s1t / temperature-quantity
            :quant 3.3
            :unit (s1u / 度))
        :manner (s1m / 急骤)
        :aspect performance)
    :op2 (s1b / 打破-01
        :ARG0 s1q
        :ARG1 (s1j / 纪录
            :temporal (s1k / 近年))
        :aspect performance)
    :temporal (s1s / 随着
        :op1 (s1x / 袭击-01
            :ARG0 (s1h / 寒潮
                :mod (s1r / 罕见)
                :ARG1-of (s1d / 带来-01
                    :ARG0 (s1e / 当日
                        :mod (s1w / 冬至))
                    :aspect performance))
            :ARG1 (s1g / province
                :name (s1n2 / name :op1 "广东"))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2y / 引发-01
    :ARG0 (s2q / 强制-01
        :ARG0 (s2s / 学校
            :quant (s2v / 有))
        :ARG1 (s2t / 学生)
        :ARG2 (s2c / 穿-01
            :ARG0 s2t
            :ARG1 (s2x / 校服)
            :temporal (s2l / 下
                :op1 (s2h / 寒潮))
            :aspect activity)
        :aspect state)
    :ARG1 (s2g / 关注
        :mod (s2w / 广泛))
    :condition (s2m / 面对-01
        :ARG1 (s2t2 / 学生
            :ARG0-of (s2f / 返校-01
                :mod (s2o / 首次)
                :place (s2e / 环境
                    :mod (s2k / 严寒))
                :aspect performance)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3y / 迎来-01
    :ARG0 (s3d / 地
        :example (s3c / city
            :name (s3n / name :op1 "广州")
            :part-of (s3p / province
                :name (s3n2 / name :op1 "广东"))))
    :ARG1 (s3w / 温
        :mod (s3l / 低
            :degree (s3z / 最))
        :temporal (s3j / 今年))
    :temporal (s3s / 随着
        :op1 (s3b / 带来-01
            :ARG0 (s3i / 积雪)
            :ARG1 (s3h / 寒潮
                :mod (s3m / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4t / 提醒-01
        :ARG0 (s4d / 部门
            :mod (s4e / 教育)
            :place (s4p / 地
                :quant (s4q / 多)))
        :aspect performance)
    :op2 (s4y / 要求-02
        :ARG0 s4d
        :ARG1 (s4s / 学校)
        :ARG2 (s4f / 强迫-01
            :polarity -
            :ARG1 (s4x / 学生)
            :ARG2 (s4c / 穿-01
                :ARG0 s4x
                :ARG1 (s4g / 校服)
                :aspect activity)
            :aspect process)
        :aspect performance)
    :op3 (s4z / 重视-01
        :ARG0 s4d
        :ARG1 (s4n / 安全
            :possessor (s4x2 / 学生))
        :aspect state)
    :condition (s4m / 面对-01
        :ARG1 (s4w / 学生
            :ARG0-of (s4r / 返校-01
                :mod (s4o / 首次)
                :place (s4k / 天气
                    :mod (s4l / 寒冷))
                :aspect performance))))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5q / 强制-01
            :polarity -
            :ARG0 (s5x / 小学
                :quant (s5y / 部分))
            :ARG2 (s5w / 外穿-00
                :ARG1 (s5v / 校服)
                :aspect activity)
            :aspect state)
        :op2 (s5t / 提供-01
            :ARG0 (s5u / 校
                :quant (s5h / 有))
            :ARG1 (s5k / 保暖服)
            :aspect state))
    :ARG2 (s5c / 投诉-01
        :ARG0 (s5j / 家长
            :mod (s5z / 中学生))
        :ARG1 (s5f / 强制-01
            :ARG0 (s5g / 初中)
            :ARG1 (s5e / 外套)
            :ARG2 (s5p / 穿-01
                :ARG1 (s5v2 / 校服)
                :aspect activity)
            :aspect state)
        :mod (s5m / 也)
        :aspect performance)
    :ARG2 (s5n / 保暖-01
        :mod (s5d / 难)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6b / 表示-01
    :ARG0 (s6s / 学生
        :quant (s6v / 有)
        :ARG0-of (s6f / 发-01
            :ARG1 (s6d / 视频)
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6y / 要求-02
            :ARG0 (s6x / 学校)
            :ARG2 (s6z / 着-00
                :ARG1 (s6e / 外套
                    :mod (s6g / 校服))
                :place (s6w / 外)
                :aspect state)
            :aspect state)
        :op2 (s6k / 酷似-01
            :ARG0 (s6t / 学生
                :quant (s6q / 许多))
            :ARG1 (s6r / 人
                :mod (s6l / 轮胎))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7w / 温
    :place (s7c / city
        :name (s7n / name :op1 "广州"))
    :temporal (s7d / 冬至)
    :ARG1-of (s7h / have-value-91
        :ARG2 (s7i / value-interval
            :op1 (s7q / temperature-quantity
                :quant 3.3
                :unit (s7u / °C))
            :op2 (s7q2 / temperature-quantity
                :quant 12
                :unit (s7u2 / °C)))))

# ::snt 8
# sentence level graph:
(s8y / 强调-01
    :ARG0 (s8g / government-organization
        :name (s8n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8q / 要求-02
        :polarity -
        :ARG0 s8g
        :ARG1 (s8x / 学生)
        :ARG2 (s8c / 穿-01
            :ARG0 s8x
            :ARG1 (s8f / 校服)
            :manner (s8t / 统一)
            :purpose (s8r / 返校-01
                :ARG0 s8x
                :aspect performance)
            :aspect activity)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9y / 回应-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG2 (s9a / and
        :op1 (s9t / 提醒-01
            :ARG0 s9g
            :ARG1 (s9s / 学校)
            :ARG2 (s9z / 重视-01
                :ARG0 s9s
                :ARG1 (s9n2 / 安全)
                :aspect state)
            :aspect performance)
        :op2 (s9q / 要求-02
            :polarity -
            :ARG0 s9g
            :ARG1 (s9f / 校服)
            :aspect process)
        :op3 (s9p / 促进-01
            :ARG0 s9g
            :ARG1 (s9d / 做好-00
                :ARG0 (s9x / 学生)
                :ARG1 (s9b / and
                    :op1 (s9w / 防寒-00)
                    :op2 (s9v / 保暖-01))
                :aspect process)
            :aspect process))
    :condition (s9m / 面对-01
        :ARG1 (s9k / 情况
            :mod (s9c / 此)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10y / 指出-01
    :ARG0 (s10e / 专家
        :mod (s10d / 教育))
    :ARG1 (s10a / and
        :op1 (s10z / 壮观-00
            :ARG0 (s10f / 幅度
                :mod (s10x / 下跌-01
                    :ARG0 (s10q / 气温
                        :place (s10r / 地区
                            :mod (s10n / 南方)))
                    :aspect performance)
                :temporal (s10j / 今年))
            :aspect state)
        :op2 (s10g / 感冒-01
            :ARG0 (s10s / 返校生
                :mod (s10p / 首批))
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 影响-01
        :ARG0 (s11q / 强制-01
            :ARG1 (s11x / 校服)
            :aspect state)
        :ARG1 (s11n / 安全)
        :aspect state)
    :op2 (s11z / 指引-01
        :ARG0 (s11d / 部门
            :mod (s11e / 教育))
        :ARG1 (s11s / 学校)
        :ARG2 (s11t / 至上-00
            :ARG0 (s11l / 生命)
            :aspect state)
        :aspect performance)
    :op3 (s11w / 着重-01
        :ARG0 s11d
        :ARG1 (s11v / 体验-01
            :ARG0 (s11u / 学生)
            :ARG1 (s11n2 / 安全)
            :aspect state)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12y / 表示-01
    :ARG0 (s12g / government-organization
        :name (s12n / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity
        :day 22)
    :ARG1 (s12a / and
        :op1 (s12t / 提醒-01
            :ARG1 (s12s / 学校
                :mod (s12m / 各))
            :temporal (s12h / 时
                :op1 (s12k / 通知-01
                    :ARG1 (s12r / 返校-01
                        :aspect process)
                    :aspect process))
            :ARG2 (s12t2 / 提醒-01
                :ARG1 (s12x / 学生)
                :ARG2 (s12z / 注意-01
                    :ARG0 s12x
                    :ARG1 (s12b / 保暖-01)
                    :aspect process)
                :aspect process)
            :aspect process)
        :op2 (s12q / 要求-02
            :polarity -
            :ARG1 s12x
            :ARG2 (s12c / 穿-01
                :ARG0 s12x
                :ARG1 (s12f / 校服)
                :aspect activity)
            :aspect process)
        :op3 (s12p / 提供-01
            :ARG1 (s12w / 热饮)
            :ARG2 (s12x2 / 学生)
            :purpose (s12v / 避寒-00
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13y / 呼吁-01
    :ARG0 (s13s / 学校
        :quant (s13q / 多)
        :unit (s13u / 所)
        :place (s13c / city
            :name (s13n / name :op1 "宁波")))
    :ARG2 (s13c2 / 穿-01
        :polarity -
        :ARG0 (s13x / 学生)
        :ARG1 (s13f / 校服)
        :purpose (s13p / 上下课-00)
        :temporal (s13j / 近期)
        :aspect process)
    :mod (s13t / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14y / 指出-01
    :ARG0 (s14e / 专家)
    :ARG1 (s14a / and
        :op1 (s14z / 异常-00
            :ARG0 (s14f / 速度
                :mod (s14x / 降温-01
                    :ARG1 (s14r / 地区
                        :mod (s14n / 南方))
                    :aspect performance)
                :temporal (s14j / 今年))
            :aspect state)
        :op2 (s14g / 感冒-01
            :ARG0 (s14s / 学生
                :ord (s14o / ordinal-entity
                    :value 1
                    :unit (s14u / 批))
                :ARG0-of (s14t / 体验-01
                    :ARG1 (s14h / 寒冬)
                    :aspect performance))
            :aspect state))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15y / 习惯-01
        :ARG0 (s15s / 中学
            :quant (s15q / 部分))
        :ARG1 (s15f / 强制-01
            :ARG1 (s15x / 校服)
            :aspect habitual)
        :temporal (s15j / 过去)
        :aspect state)
    :op2 (s15b / 保暖-01
        :polarity -
        :ARG0 (s15t / 学生)
        :place (s15w / 天气
            :mod (s15k / 严寒))
        :ARG1-of (s15r / have-reason-91
            :ARG2 s15f)
        :aspect state))

# ::snt 16
# sentence level graph:
(s16y / 提醒-01
    :ARG0 (s16d / 部门
        :mod (s16e / 教育))
    :ARG1 (s16s / 学校)
    :ARG2 (s16i / identity-91
        :ARG1 (s16n / 安全
            :possessor (s16x / 学生))
        :ARG2 (s16r / 任务
            :mod (s16o / 首要))
        :temporal (s16l / 下
            :op1 (s16a / 安排-01
                :ARG0 s16s
                :aspect process)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17y / 下达-01
        :ARG0 (s17g / government-organization
            :name (s17n / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17t / 通知-01
            :aspect performance)
        :mod (s17m / 也)
        :aspect performance)
    :op2 (s17j / 禁止-01
        :ARG0 s17g
        :ARG1 (s17q / 强迫-01
            :ARG0 (s17s / 校方)
            :ARG1 (s17x / 学生)
            :ARG2 (s17c / 穿-01
                :ARG0 s17x
                :ARG1 (s17f / 校服)
                :aspect activity)
            :aspect process)
        :aspect performance)
    :op3 (s17b / 保障-01
        :ARG0 s17j
        :ARG1 (s17d / 做足-00
            :ARG0 s17x
            :ARG1 (s17p / 防护)
            :manner (s17k / 及时)
            :temporal (s17l / 下
                :op1 (s17h / 情况
                    :ARG1-of (s17e / 经历-01
                        :polarity -
                        :ARG0 s17x
                        :ARG1 (s17r / 寒潮)
                        :duration (s17w / 久)
                        :aspect state)))
            :aspect process)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18y / 建议-01
    :ARG0 (s18e / 专家)
    :ARG1 (s18z / 有利于-01
        :ARG0 (s18o / or
            :op1 (s18d / 延后-01
                :ARG0 (s18s / 学校)
                :ARG1 (s18r / 日期
                    :mod (s18f / 返校-01
                        :aspect process))
                :manner (s18m / 适度)
                :aspect process)
            :op2 (s18a / 安排-02
                :ARG0 s18s
                :ARG2 (s18g / 返校-01
                    :manner (s18b / 分批)
                    :aspect process)
                :aspect process))
        :ARG1 (s18t / 适应-01
            :ARG0 (s18x / 学生)
            :aspect process)
        :aspect process)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :overlap s1z)
               (s1x :overlap s1b)
               (s1d :before s1x)
               (document-creation-time :before s2y)
               (s2y :after s2q)
               (s2q :overlap s2c)
               (document-creation-time :before s3y)
               (s3b :before s3y)
               (document-creation-time :before s4t)
               (s4t :overlap s4y)
               (s4y :overlap s4z)
               (document-creation-time :before s5c)
               (document-creation-time :overlap s5q)
               (document-creation-time :overlap s5t)
               (s5c :overlap s5f)
               (s5c :overlap s5n)
               (document-creation-time :before s6b)
               (s6b :overlap s6y)
               (s6b :overlap s6k)
               (document-creation-time :overlap s7w)
               (document-creation-time :before s8y)
               (s8y :overlap s8q)
               (document-creation-time :before s9y)
               (s9y :overlap s9t)
               (s9y :overlap s9q)
               (s9y :overlap s9p)
               (document-creation-time :before s10y)
               (s10y :overlap s10z)
               (s10y :overlap s10g)
               (document-creation-time :overlap s11y)
               (document-creation-time :before s11z)
               (s11z :overlap s11w)
               (document-creation-time :before s12d)
               (s12d :overlap s12y)
               (s12y :overlap s12t)
               (s12t :after s12k)
               (s12y :overlap s12q)
               (s12y :overlap s12p)
               (document-creation-time :before s13y)
               (s13y :overlap s13c2)
               (document-creation-time :before s14y)
               (s14y :overlap s14z)
               (s14y :overlap s14g)
               (document-creation-time :before s15y)
               (s15y :overlap s15f)
               (s15y :overlap s15b)
               (document-creation-time :before s16y)
               (s16y :overlap s16i)
               (document-creation-time :before s17y)
               (s17y :overlap s17j)
               (s17j :before s17b)
               (document-creation-time :before s18y)
               (s18y :overlap s18z))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1z)
            (author :full-affirmative s1b)
            (author :full-affirmative s1d)
            (author :full-affirmative s2y)
            (author :full-affirmative s2q)
            (author :full-affirmative s2c)
            (author :full-affirmative s2f)
            (author :full-affirmative s3y)
            (author :full-affirmative s3b)
            (author :full-affirmative s4t)
            (author :full-affirmative s4y)
            (author :full-negative s4f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4r)
            (author :full-negative s5q)
            (author :full-affirmative s5t)
            (author :full-affirmative s5c)
            (author :full-affirmative s5f)
            (author :partial-negative s5n)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s6k)
            (author :full-affirmative s7w)
            (author :full-affirmative s8y)
            (author :full-negative s8q)
            (author :full-affirmative s9y)
            (author :full-affirmative s9t)
            (author :full-negative s9q)
            (author :full-affirmative s9p)
            (author :full-affirmative s10y)
            (author :full-affirmative s10z)
            (author :partial-affirmative s10g)
            (author :partial-affirmative s11y)
            (author :full-affirmative s11z)
            (author :full-affirmative s11w)
            (author :full-affirmative s12y)
            (author :full-affirmative s12t)
            (author :full-affirmative s12t2)
            (author :full-negative s12q)
            (author :full-affirmative s12p)
            (author :full-affirmative s13y)
            (author :neutral-affirmative s13c2)
            (author :full-affirmative s14y)
            (author :full-affirmative s14z)
            (author :partial-affirmative s14g)
            (author :full-affirmative s15y)
            (author :partial-negative s15b)
            (author :full-affirmative s16y)
            (author :full-affirmative s16i)
            (author :full-affirmative s17y)
            (author :full-affirmative s17j)
            (author :full-affirmative s17b)
            (author :full-affirmative s18y)
            (author :partial-affirmative s18d)
            (author :partial-affirmative s18a)
            (author :partial-affirmative s18z))
    :coref ((s8g :same-entity s9g)
            (s8g :same-entity s12g)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 急骤-01
    :ARG1 (s1x3 / 气温
        :ARG1-of (s1x4 / 至-02
            :ARG2 (s1x5 / 度
                :quant 3.3
                :cause-of (s1x6 / 打破-01
                    :ARG1 (s1x7 / 纪录
                        :mod (s1x8 / 近年))
                    :aspect performance))
            :aspect state)
        :place (s1c / city
            :name (s1n2 / name
                :op1 "广州市")))
    :aspect performance
    :temporal (s1x2 / 随着
        :op1 (s1x10 / 袭击-01
            :ARG1 (s1x11 / 寒潮
                :ARG1-of (s1x12 / 带来-01
                    :ARG0 (s1x14 / 冬至
                        :temporal (s1x15 / 当日))
                    :aspect performance)
                :mod (s1x16 / 罕见))
            :ARG2 (s1p / province
                :name (s1n / name
                    :op1 "广东"))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x21 / 强制-01
        :ARG0 (s2x4 / 学校
            :quant (s2x2 / 有))
        :ARG1 s2x20
        :ARG2 (s2x8 / 穿-01
            :ARG1 (s2x9 / 校服)
            :aspect state)
        :aspect performance
        :force (s2x7 / 寒潮))
    :op2 (s2x15 / 引发-01
        :ARG1 (s2x10 / 关注-01
            :extent (s2x3 / 广泛)
            :aspect performance)
        :aspect performance)
    :condition (s2x / 面对-01
        :ARG1 (s2x20 / 学生
            :ARG0-of (s2x14 / 返校-01
                :place (s2x17 / 环境
                    :mod (s2x18 / 寒
                        :extent (s2x19 / 严)))
                :aspect performance)
            :unit (s2x12 / 次
                :ord (s2x13 / 首)))
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 迎来-01
    :ARG0 (s3h / have-li-91
        :op1 (s3c / city
            :name (s3n / name
                :op1 "广州")
            :part (s3p / province
                :name (s3n2 / name
                    :op1 "广东"))))
    :ARG1 (s3x2 / 温
        :temporal (s3x4 / 今年)
        :mod (s3x10 / 低
            :degree (s3x11 / 最)))
    :temporal (s3x5 / 随着
        :op1 (s3x6 / 带来-01
            :ARG0 (s3x7 / 积雪)
            :ARG1 (s3x8 / 寒潮
                :source (s3x9 / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 发出-01
    :ARG0 (s4x2 / 部门
        :unit (s4x3 / 地
            :quant (s4x4 / 多))
        :mod (s4x5 / 教育))
    :ARG1 (s4x6 / 提醒)
    :temporal (s4x16 / 面对-01
        :ARG1 (s4x8 / 学生
            :ARG0-of (s4x19 / 返校-01
                :mod (s4x10 / 天气
                    :mod (s4x11 / 寒冷))
                :unit (s4x17 / 次
                    :ord (s4x18 / 首))
                :aspect process))
        :aspect activity)
    :purpose (s4x7 / 要求-02
        :ARG1 (s4x21 / 学校)
        :ARG2 (s4a / and
            :op1 (s4x14 / 强迫-01
                :ARG1 s4x8
                :ARG2 (s4x15 / 穿-01
                    :ARG1 (s4x20 / 校服))
                :polarity -
                :aspect habitual)
            :op2 (s4x12 / 重视-01
                :ARG2 (s4x13 / 安全
                    :possessor s4x8)
                :aspect habitual))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5x18 / 强制-01
            :ARG0 (s5x4 / 小学
                :mod (s5x5 / 部分))
            :ARG1 (s5x19 / 穿-01
                :ARG1 (s5x2 / 校服))
            :polarity -
            :aspect habitual)
        :op2 (s5x6 / 提供-01
            :ARG0 (s5x7 / 学校
                :quant (s5x21 / 有))
            :ARG1 (s5x / 服
                :mod (s5x3 / 保暖))
            :aspect process))
    :ARG2 (s5x14 / 投诉-01
        :ARG0 (s5x16 / 家长
            :mod (s5x17 / 中学生)
            :quant (s5x20 / 有))
        :ARG1 (s5x9 / 强制-01
            :ARG0 (s5x8 / 初中)
            :ARG1 (s5x10 / 穿-01
                :ARG1 (s5x11 / 外套
                    :ARG0-of (s5x12 / 保暖-01
                        :aspect state
                        :polarity -)
                    :ARG0-of (s5i2 / identity-91
                        :ARG1 (s5x22 / 校服)))
                :aspect process))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x14 / 发-01
    :ARG0 (s6x2 / 学生
        :quant (s6x8 / 有))
    :ARG1 (s6x16 / 视频)
    :purpose (s6x17 / 表示-01
        :ARG1 (s6x9 / 要求-01
            :ARG0 (s6x13 / 学校)
            :ARG1 (s6x / 着-01
                :ARG1 (s6x11 / 外套
                    :mod (s6x12 / 校服))
                :manner (s6x10 / 外)
                :aspect state)
            :cause-of (s6x18 / 酷似-01
                :ARG0 (s6x6 / 学生
                    :quant (s6x7 / 许多))
                :ARG1 (s6x4 / 人
                    :mod (s6x5 / 轮胎))
                :aspect state)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 温
        :place (s7c / city
            :name (s7n / name
                :op1 "广州"))
        :temporal (s7x3 / 冬至))
    :ARG2 (s7r / range-entity
        :op1 (s7d2 / degree-entity
            :unit "°C"
            :value 3.3)
        :op2 (s7d3 / degree-entity
            :unit "°C"
            :value 12))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 强调-01
    :ARG0 (s8x2 / 教育局
        :place (s8x3 / 市
            :name (s8n / name
                :op1 "广州")))
    :ARG1 (s8x4 / 要求-01
        :ARG1 (s8x6 / 穿-01
            :ARG0 (s8x7 / 学生)
            :ARG1 (s8x8 / 校服)
            :mod (s8x5 / 统一)
            :purpose (s8x9 / 返校-01
                :aspect process)
            :aspect state)
        :mod (s8x11 / 强制))
    :aspect performance
    :ARG0 (s8g / government-organization
        :name (s8n2 / name
            :op1 "广州市"
            :op2 "教育局")))

# ::snt 9
# sentence level graph:
(s9x / 回应-01
    :ARG0 (s9x2 / 教育局
        :place (s9c2 / city
            :name (s9n2 / name
                :op1 "广州"
                :op2 "市")))
    :ARG2 (s9x19 / 提醒-01
        :ARG0 s9x2
        :ARG1 (s9x4 / 学校)
        :ARG2 (s9a3 / and
            :op1 (s9x20 / 重视-01
                :ARG0 s9x4
                :ARG1 (s9x22 / 安全)
                :aspect habitual)
            :op2 (s9a4 / and-but
                :op1 (s9x7 / 要求-02
                    :ARG1 (s9x6 / 校服)
                    :aspect habitual
                    :manner (s9x3 / 强制)
                    :polarity -)
                :op2 (s9x8 / 促进-01
                    :ARG0 s9x2
                    :ARG1 (s9x5 / 做好-01
                        :ARG0 (s9x14 / 学生)
                        :ARG1 (s9a2 / and
                            :op1 (s9x13 / 防寒)
                            :op2 (s9x12 / 保暖))
                        :aspect habitual))))
        :mod (s9x10 / 已)
        :aspect performance)
    :condition (s9x16 / 面对-01
        :ARG1 (s9x17 / 情况
            :quant (s9x18 / 此)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 专家
        :mod (s10x3 / 教育))
    :ARG1 (s10x15 / 下跌-01
        :ARG1 (s10x5 / 气温
            :place (s10x7 / 地区
                :direction (s10x8 / 南方))
            :temporal (s10x14 / 今年))
        :ARG2 (s10x9 / 幅度
            :extent (s10x10 / 壮观))
        :aspect performance
        :cause-of (s10x4 / 感冒-01
            :ARG0 (s10x12 / 返校生
                :unit (s10x6 / 批
                    :ord (s10x17 / 首)))
            :ARG0-of (s10x13 / 易-01
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a3 / and
    :op1 (s11o / or
        :op1 (s11x20 / 强制-01
            :ARG1 (s11x / 校服)
            :aspect habitual)
        :op2 (s11x21 / 影响-01
            :ARG1 (s11x23 / 安全)
            :aspect process)
        :mode interrogative)
    :op2 (s11x24 / 指引-01
        :ARG0 (s11x6 / 部门
            :mod (s11x7 / 教育))
        :ARG1 (s11x8 / 学校)
        :ARG2 (s11a2 / and
            :op1 (s11h / have-manner-91
                :ARG1 (s11x19 / 生命-至上)
                :aspect habitual)
            :op2 (s11x15 / 着重-01
                :ARG0 (s11i2 / implicit-argument)
                :ARG2 (s11x16 / 安全
                    :mod (s11x17 / 体验-01
                        :ARG0 (s11x18 / 学生)
                        :aspect process))
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 表示-01
        :ARG0 (s12x2 / 教育局
            :place (s12l / city
                :name (s12n / name
                    :op1 "广州")))
        :ARG1 (s12a1 / and
            :op1 (s12x3 / 提醒-01
                :ARG0 s12x2
                :ARG1 (s12x4 / 学校
                    :quant (s12x5 / 各))
                :ARG2 (s12x8 / 提醒-01
                    :ARG0 s12x2
                    :ARG1 (s12x9 / 学生
                        :ARG0-of (s12x10 / 注意-01
                            :ARG1 (s12x11 / 保暖-01
                                :aspect state)
                            :aspect activity))
                    :temporal (s12x17 / 通知-01
                        :ARG0 s12x4
                        :ARG1 (s12x7 / 返校-01
                            :ARG0 (s12i2 / implicit-argument))
                        :aspect activity)
                    :aspect habitual)
                :aspect performance)
            :op2 (s12x13 / 要求-01
                :ARG0 s12x2
                :ARG1 (s12x14 / 穿-01
                    :ARG0 s12x9
                    :ARG1 (s12x15 / 校服)
                    :aspect state)
                :manner (s12x16 / 强制)
                :polarity -
                :aspect habitual)
            :degree intensifier)
        :temporal (s12d / date-entity
            :day 22)
        :aspect performance)
    :op2 (s12x6 / 宜-01
        :ARG1 (s12x12 / 提供-01
            :ARG0 (s12i3 / implicit-argument)
            :ARG1 (s12x18 / 饮
                :mod (s12x20 / 热))
            :ARG2 (s12x19 / 学生)
            :purpose (s12x22 / 避寒-01
                :ARG0 (s12i4 / implicit-argument)
                :aspect state)
            :aspect habitual)
        :aspect state)
    :degree (s12e / equal))

# ::snt 13
# sentence level graph:
(s13x9 / 呼吁-01
    :ARG0 (s13x / 学校
        :unit (s13x10 / 所)
        :quant (s13x3 / 多)
        :place (s13c / city
            :name (s13n / name
                :op1 "宁波")))
    :ARG1 (s13x4 / 可以-01
        :ARG0 (s13x6 / 必-01
            :ARG1 (s13x7 / 穿-01
                :ARG0 (s13x13 / 学生)
                :ARG1 (s13x11 / 校服)
                :aspect habitual
                :temporal (s13x8 / 上下课
                    :aspect habitual))
            :polarity -)
        :temporal (s13x5 / 近期))
    :mod (s13x20 / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x / 指出-01
    :ARG0 (s14x2 / 专家)
    :ARG1 (s14x16 / 异常-01
        :ARG1 (s14x4 / 速度
            :mod (s14x5 / 降温-01
                :ARG0 (s14x7 / 地区
                    :mod (s14x8 / 南方))
                :aspect performance))
        :aspect state
        :cause-of (s14x17 / 容易-01
            :ARG0 (s14x9 / 学生
                :unit (s14x11 / 批
                    :ord (s14x12 / 第一))
                :ARG1-of (s14x13 / 体验-01
                    :ARG1 (s14x14 / 寒冬)))
            :ARG1 (s14x10 / 感冒-01
                :aspect state)
            :aspect habitual)
        :temporal (s14x3 / 年
            :quant (s14x6 / 今))))

# ::snt 15
# sentence level graph:
(s15c / or-91
    :op1 (s15x / 习惯-01
        :ARG0 (s15x2 / 中学
            :quant (s15x13 / 部分))
        :ARG1 (s15x4 / 强制-01
            :ARG1 (s15i2 / implicit-predicate
                :ARG1 (s15x3 / 校服))
            :aspect habitual)
        :temporal (s15x6 / 过去)
        :aspect habitual)
    :op2 (s15x7 / 令-01
        :ARG0 s15x2
        :ARG1 (s15x5 / 学生)
        :ARG2 (s15x8 / 保暖-01
            :place (s15x11 / 天气
                :mod (s15x12 / 寒
                    :extent (s15x9 / 严)))
            :polarity -
            :aspect performance)
        :aspect habitual))

# ::snt 16
# sentence level graph:
(s16x / 提醒-01
    :ARG0 (s16x2 / 部门
        :mod (s16x3 / 教育))
    :ARG1 (s16x12 / 安排-01
        :ARG0 (s16x5 / 学校)
        :mod (s16h / have-manner-91
            :op1 (s16i2 / identity-91
                :ARG1 (s16x9 / 安全-01
                    :ARG0-of (s16x13 / 学生)
                    :aspect state)
                :ARG2 (s16x14 / 任务
                    :extent (s16x15 / 首要))
                :aspect state)
            :aspect habitual)
        :aspect activity)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 下达-01
    :ARG0 (s17x2 / 教育局
        :place (s17l / 泉州))
    :ARG1 (s17x3 / 通知
        :content (s17x4 / 禁止-01
            :ARG1 (s17x5 / 强迫-01
                :ARG0 (s17x6 / 校方)
                :ARG1 (s17x7 / 学生
                    :ARG0-of (s17x8 / 穿-01
                        :ARG1 (s17x9 / 校服)
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :mod (s17x10 / 也)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 建议-01
    :ARG0 (s18x2 / 专家)
    :ARG1 (s18a / and
        :op1 (s18x3 / 延后-01
            :ARG0 (s18x7 / 学校)
            :ARG1 (s18x4 / 日期
                :mod (s18x5 / 返校))
            :manner (s18x6 / 适度)
            :aspect performance)
        :op2 (s18x8 / 安排-01
            :ARG0 s18x7
            :ARG1 (s18x9 / 返校
                :mod (s18x10 / 分批))
            :aspect performance))
    :purpose (s18x11 / 适应-01
        :ARG0 (s18x12 / 学生)
        :beneficiary s18x12
        :aspect habitual)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1x :before s1x10)
        (document-creation-time :before s1x)
        (s1x :overlap s1x6)
        (s2x21 :after s2x15)
        (s2x :depends-on s2x14)
        (s2x15 :depends-on s2x10)
        (s1x :depends-on s3x)
        (s3x :overlap s3x6)
        (document-creation-time :before s4x)
        (s4x :after s4x19)
        (s4x :overlap s4x16)
        (s4x7 :after s4x14)
        (s4x7 :after s4x12)
        (s4x14 :after s4x15)
        (s2a :depends-on s5b)
        (s5b :depends-on s5x18)
        (s5x18 :depends-on s5x19)
        (s5b :depends-on s5x6)
        (s5x6 :overlap s5x8)
        (s5x14 :before s5x9)
        (s5x9 :depends-on s5x10)
        (s5x10 :contained s5x12)
        (s2a :depends-on s6x14)
        (s6x14 :depends-on s6x17)
        (s6x14 :before s6x9)
        (s6x9 :depends-on s6x)
        (s6x :depends-on s6x18)
        (s2a :after s8x)
        (s8x :depends-on s8x4)
        (s8x4 :depends-on s8x6)
        (s2a :after s9x)
        (document-creation-time :before s9x)
        (s9x19 :depends-on s9x20)
        (s9x20 :overlap s9a4)
        (s9a4 :depends-on s9x7)
        (s9a4 :depends-on s9x8)
        (s1x :after s10x)
        (s10x :before s10x15)
        (s10x15 :after s10x4)
        (s10x4 :depends-on s10x13)
        (document-creation-time :before s12a)
        (s12x :depends-on s12x13)
        (s12x8 :overlap s12x17)
        (s12x :depends-on s12x3)
        (s12x3 :after s12x8)
        (s12x8 :depends-on s12x10)
        (s12x10 :depends-on s12x11)
        (s12x3 :after s12x17)
        (s12x17 :after s12x7)
        (s12a :overlap s13x9)
        (s13x9 :depends-on s13x4)
        (s13x4 :depends-on s13x6)
        (s13x6 :depends-on s13x7)
        (document-creation-time :before s14x)
        (s14x :overlap s14x16)
        (s14x16 :before s14x5)
        (s14x16 :after s14x17)
        (s14x17 :depends-on s14x10)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x7)
        (s15x7 :depends-on s15x8)
        (document-creation-time :before s16x)
        (s16x :after s16x12)
        (s16x12 :depends-on s16h)
        (document-creation-time :before s17x)
        (s17x :depends-on s17x4)
        (s17x4 :depends-on s17x5)
        (s17x5 :depends-on s17x8)
        (s16x :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :depends-on s18x3)
        (s18x :depends-on s18x8)
        (s18x :after s18x11))
    :modal ((author :full-affirmative s1x6)
        (author :full-affirmative s1x4)
        (root :modal author)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x10)
        (author :full-affirmative s2x15)
        (root :modal author)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x14)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x19)
        (author :full-affirmative s4x16)
        (author :full-negative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x21)
        (author :full-negative s5x18)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (author :full-affirmative s5x12)
        (author :full-affirmative s5x10)
        (author :full-affirmative s5x14)
        (author :full-negative s5x18)
        (root :modal author)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x14)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x18)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x9)
        (root :modal author)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-negative s8x4)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s9x19)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s9x20)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x5)
        (author :full-affirmative s9x20)
        (root :modal author)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x20)
        (author :full-affirmative s11x21)
        (author :full-affirmative s11h)
        (author :full-affirmative s11x17)
        (author :full-affirmative s11x15)
        (author :full-affirmative s11x24)
        (author :full-affirmative s11x24)
        (root :modal author)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x14)
        (author :full-negative s12x13)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x22)
        (author :full-affirmative s12x12)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x6)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (author :full-negative s13x6)
        (root :modal author)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x5)
        (author :full-negative s13x8)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x4)
        (author :full-affirmative s14x17)
        (root :modal author)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x16)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x10)
        (root :modal author)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x7)
        (root :modal author)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16i2)
        (author :full-affirmative s16h)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x8)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x))
    :coref ((s1x :same-entity s3x8)
        (s6x6 :subset-of s6x2)
        (s11x8 :same-entity s11i2)
        (s12x9 :same-entity s12x19)))

### Differences between run 1 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 袭击-01 :ARG1 寒潮; 带来-01 :ARG0 冬至 ... (2 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :ARG0 气温; name :op1 "广州"; name :op2 "市"; 下跌-02 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 下跌-02 :manner 急骤; 急骤; 下跌-02 :temporal 随着; 袭击-01 :ARG0 寒潮 ... (7 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :aspect performance; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严 ... (6 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :temporal 下; 下; 下 :op1 寒潮; 穿-01 :aspect activity; 强制-01 :aspect state; 关注-01 :mod 广泛; 关注-01 :aspect state; 引发-01 :condition 面对-01; 学生; 环境 :mod 严寒; 严寒; 返校-01 :mod 首次 ... (2 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 province; and :op2 city; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and; and :op1 强迫-01 ... (4 more)
  you have, the gold does not: and :op1 发出-01; 部门 :place 地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :aspect performance; and :op2 要求-02; 要求-02 :ARG0 部门; 要求-02 :ARG2 强迫-01; 强迫-01 :ARG0 学校; 穿-01 :ARG0 学生; 穿-01 :aspect process; 强迫-01 :aspect process; and :op3 重视-01; 重视-01 :ARG0 部门 ... (9 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 强制-01 :ARG1 穿-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有; 有; 投诉-01 :ARG1 强制-01 ... (6 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :place 外; 外; 提供-01 :ARG0 校; 校; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect habitual; 投诉-01 :ARG1 and; and; and :op1 强制-01; 强制-01 :ARG2 穿-01; 穿-01 :ARG1 校服 ... (4 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :ARG1 外套; 外套 :mod 校服; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 酷似-01 :ARG1 人; 人 ... (4 more)
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 着-01; 着-01 :ARG1 校服; 校服 :mod 外套; 着-01 :place 外; 着-01 :aspect process; 要求-02 :aspect state; and :op2 酷似-01; 酷似-01 :ARG1 轮胎人 ... (2 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: have-value-91 :ARG1 温; have-value-91; have-value-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; name; name :op1 "广州市" ... (1 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :polarity -; 强制-01 :ARG2 要求-02; 要求-02; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 穿-01 :aspect process; 要求-02 :aspect process; 强制-01 :aspect process
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02 :aspect habitual ... (13 more)
  you have, the gold does not: 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; and :op2 强制-01; 强制-01; 强制-01 :polarity -; 强制-01 :ARG2 要求-02; 要求-02 :aspect process ... (13 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-01; 壮观-01; 壮观-01 :ARG0 幅度; 幅度 :mod 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 下跌-01 :aspect process; 壮观-01 :aspect state; and :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :aspect process
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :ARG1 校服; 强制-01 :aspect habitual; or :op2 影响-01; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (7 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :ARG2 校服; 强制-01 :aspect process; 指引-01 :manner 生命; 生命; 生命 :mod 至上; 至上; and :op3 着重-01; 着重-01 :ARG0 学校; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 体验-01 :aspect state; 着重-01 :aspect state
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 表示-01 :ARG1 and; and; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 保暖-01 :aspect state; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01 ... (34 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 表示-01 :ARG1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :temporal 时; 时; 时 :op1 通知-01; 返校-01 :aspect process; 通知-01 :aspect process; 提醒-01 :ARG2 and; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01 ... (22 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期; 呼吁-01 :mod 同样 ... (1 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :mod 同样; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :purpose 上下课-00; 上下课-00; 上下课-00 :aspect process; 穿-01 :temporal 近期; 穿-01 :aspect process; 呼吁-02 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual ... (4 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 异常-01 :ARG0 速度; 降温-01 :place 地区; 降温-01 :aspect process; 异常-01 :temporal 今年; 今年; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 批 ... (4 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 天气 :mod 寒; 寒; 寒 :extent 严; 严 ... (2 more)
  you have, the gold does not: 导致-01; 导致-01 :ARG0 习惯-01; 强制-01 :ARG2 校服; 导致-01 :ARG1 保暖-01; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; 导致-01 :aspect process
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; identity-91 :temporal 下; 下; 下 :op1 安排-01; 安排-01 :aspect process
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; 下达-01 :ARG1 通知-01; 通知-01; 通知-01 :aspect performance; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01 ... (25 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: and :op1 延后-01; 延后-01 :aspect performance; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 or; or; or :op1 延后-01; 延后-01 :aspect process; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect process; 安排-01 :aspect process; and :op2 有利于-01; 有利于-01; 有利于-01 :ARG0 or; 有利于-01 :ARG1 适应-01 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)); (投诉-01(s5) :before 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (穿-01(s5) :contained 保暖-01(s5)); (author :full-affirmative 学校(s5)) ... (98 more)
  you have, the gold does not: (document-creation-time :before 当日(s1)); (当日(s1) :overlap 袭击-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (袭击-01(s1) :overlap 下跌-02(s1)); (下跌-02(s1) :overlap 打破-01(s1)); (document-creation-time :overlap 近年(s1)); (author :full-affirmative 下跌-02(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :overlap 强制-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (引发-01(s2) :overlap 关注-01(s2)); (面对-01(s2) :before 返校-01(s2)); (引发-01(s2) :overlap 面对-01(s2)); (document-creation-time :overlap 今年(s3)); (今年(s3) :overlap 迎来-01(s3)); (发出-01(s4) :overlap 要求-02(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (发出-01(s4) :overlap 重视-01(s4)); (面对-01(s4) :before 返校-01(s4)); (author :full-negative 穿-01(s4)); (document-creation-time :overlap 强制-01(s5)); (强制-01(s5) :overlap 穿-01(s5)); (document-creation-time :overlap 提供-01(s5)); (document-creation-time :before 投诉-01(s5)); (投诉-01(s5) :overlap 强制-01(s5)); (强制-01(s5) :overlap 穿-01(s5)); (强制-01(s5) :overlap 保暖-01(s5)); (author :full-negative 穿-01(s5)) ... (113 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 袭击-01 :ARG1 寒潮; 带来-01 :ARG0 冬至 ... (2 more)
  you have, the gold does not: and; and :op1 至-00; 至-00; 至-00 :ARG0 气温; name :op1 "广州"; name :op2 "市"; 至-00 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 至-00 :manner 急骤; 急骤; 至-00 :aspect performance; and :op2 打破-01 ... (7 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :aspect performance; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严 ... (6 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :temporal 下; 下; 下 :op1 寒潮; 穿-01 :aspect activity; 强制-01 :aspect state; 引发-01 :ARG1 关注; 关注; 关注 :mod 广泛; 引发-01 :condition 面对-01; 学生; 返校-01 :mod 首次; 首次 ... (2 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example city; province :part city; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 发出-01; 发出-01 :ARG0 部门; 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02 ... (7 more)
  you have, the gold does not: and :op1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 部门 :place 地; 提醒-01 :aspect performance; and :op2 要求-02; 要求-02 :ARG0 部门; 要求-02 :ARG2 强迫-01; 穿-01 :ARG0 学生; 穿-01 :aspect activity; 强迫-01 :aspect process; and :op3 重视-01; 重视-01 :ARG0 部门; 重视-01 :ARG1 安全 ... (8 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有; 有; 强制-01 :ARG1 穿-01 ... (8 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 外穿-00; 外穿-00; 外穿-00 :ARG1 校服; 外穿-00 :aspect activity; 强制-01 :aspect state; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect state; 强制-01 :ARG1 外套; 强制-01 :ARG2 穿-01 ... (7 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 着-00; 着-00; 着-00 :ARG1 外套; 着-00 :place 外; 着-00 :aspect state; 要求-02 :aspect state; and :op2 酷似-01; 表示-01 :aspect performance
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: have-value-91 :ARG1 温; have-value-91; have-value-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; name ... (2 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :ARG0 government-organization; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect activity; 要求-02 :aspect process
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02 :aspect habitual ... (16 more)
  you have, the gold does not: 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; and :op2 要求-02; 要求-02 :ARG0 government-organization; 要求-02 :aspect process; and :op3 促进-01; 促进-01 :ARG0 government-organization ... (11 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (1 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-00; 壮观-00; 壮观-00 :ARG0 幅度; 幅度 :mod 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 幅度 :temporal 今年; 壮观-00 :aspect state; and :op2 感冒-01; 返校生 :mod 首批; 首批
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (7 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :aspect state; 影响-01 :aspect state; 指引-01 :ARG2 至上-00; 至上-00; 至上-00 :ARG0 生命; 生命; 至上-00 :aspect state; and :op3 着重-01; 着重-01 :ARG0 部门; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 体验-01 :aspect state ... (1 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG0 教育局; 保暖-01 :aspect state; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 通知-01 :ARG0 学校 ... (33 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 学校 :mod 各; 提醒-01 :temporal 时; 时; 时 :op1 通知-01; 返校-01 :aspect process; 通知-01 :aspect process; 提醒-01 :ARG2 注意-01; 注意-01 :aspect process; 提醒-01 :aspect process; 提醒-01 :aspect process ... (14 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期
  you have, the gold does not: 呼吁-01 :ARG2 穿-01; 穿-01 :polarity -; 穿-01 :purpose 上下课-00; 上下课-00; 穿-01 :temporal 近期; 穿-01 :aspect process
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 容易-01 :aspect habitual ... (4 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-00; 异常-00; 异常-00 :ARG0 速度; 降温-01 :ARG1 地区; 速度 :temporal 今年; 今年; 异常-00 :aspect state; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (4 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 天气 :mod 寒; 寒; 寒 :extent 严 ... (3 more)
  you have, the gold does not: and; and :op1 习惯-01; 强制-01 :ARG1 校服; 习惯-01 :aspect state; and :op2 保暖-01; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; have-reason-91 :ARG1 保暖-01; have-reason-91; have-reason-91 :ARG2 强制-01; 保暖-01 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; identity-91 :temporal 下; 下; 下 :op1 安排-01; 安排-01 :aspect process
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; 下达-01 :ARG1 通知-01; 通知-01; 通知-01 :aspect performance; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01 ... (27 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :aspect performance; and :op2 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01 ... (2 more)
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :ARG0 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect process; 延后-01 :aspect process; or :op2 安排-02; 安排-02; 安排-02 :ARG0 学校; 安排-02 :ARG2 返校-01; 返校-01 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 面对-01(s4)); (author :full-affirmative 发出-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)) ... (117 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 至-00(s1)); (袭击-01(s1) :overlap 打破-01(s1)); (带来-01(s1) :before 袭击-01(s1)); (author :full-affirmative 至-00(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :after 强制-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (document-creation-time :before 迎来-01(s3)); (带来-01(s3) :before 迎来-01(s3)); (document-creation-time :before 提醒-01(s4)); (提醒-01(s4) :overlap 要求-02(s4)); (要求-02(s4) :overlap 重视-01(s4)); (author :full-affirmative 提醒-01(s4)); (document-creation-time :before 投诉-01(s5)); (document-creation-time :overlap 强制-01(s5)); (document-creation-time :overlap 提供-01(s5)); (投诉-01(s5) :overlap 强制-01(s5)); (投诉-01(s5) :overlap 保暖-01(s5)); (author :full-affirmative 强制-01(s5)); (author :partial-negative 保暖-01(s5)); (document-creation-time :before 表示-01(s6)); (表示-01(s6) :overlap 要求-02(s6)); (表示-01(s6) :overlap 酷似-01(s6)); (author :full-affirmative 要求-02(s6)); (document-creation-time :overlap 温(s7)); (author :full-affirmative 温(s7)); (document-creation-time :before 强调-01(s8)) ... (43 more)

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
