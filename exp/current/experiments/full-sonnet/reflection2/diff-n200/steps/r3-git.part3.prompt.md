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
- Sequences (随即, 随后, 然后, 于是, …后 …) → `consecutive`. This also applies with no connective, when the clauses report events one after another: 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 → (consecutive :op1 停产-01 :op2 中止-01); 染疫 ， 不得不 于 检疫 中心 渡过 圣诞 → consecutive; 视频 发布 后 遭 批评 ， 随后 X 将 视频 移除 ， 并 于 6 日 表示 … → (consecutive :op1 批评-01 :op2 移除-00 :op3 表示-01). Use `and` only for clauses with no time order.
- 包括 A、B … → `(X :ARG0-of (包括-01 :ARG1 (and …)))`. A、B 等 X (examples of a category) → `(X :example (and A B))`, with no node for 等: 微软 、 Google 等 科技 巨擎 → (巨擎 :mod (科技) :example (and company company)). Never write `include-91` for 等, and never an `等` node or op (both runs still did, 4 times): 张维倩 等 28 位 议员 → (议员 :quant 28 :unit (位) :example (person …)); 道路 、 桥梁 、 学校 等 基建 → (and :op1 道路 :op2 桥梁 :op3 学校) or :example.
- 其中 N → include-91 (:ARG1 subset, :ARG2 superset). 如 / 例如 → have-example-91; a sentence that opens with 例如 is rooted in it: 例如 ， 教会 教导 … → (have-example-91 :ARG2 (教导-01 …)).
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
- Streets and named highways → `road` (中横公路 → (road :name (name :op1 "中横公路")); 苏花公路, 苏花改 likewise). Named rail lines → `railway-line`: 台铁 北回线 → (railway-line :name (name :op1 "台铁" :op2 "北回线")). Malls and buildings → `building`. Hospitals → facility.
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
- More senses that PropBank has as written (runs wrote the bare verb or -00): 贴出-01 (ARG0 agent, ARG1 thing posted, ARG2 place), 捐出-01 (ARG0 donor, ARG1 donation), 收礼-01, 做好-01, 散落-01 (ARG0 thing scattered), 异常-01 (ARG0 thing described), 易-01, 容易-01. 移除, 外宿, 失联 and 急骤 are not in PropBank → -00.
- 易 / 容易 + verb is a predicate, not a modal: 首批 返校生 易 感冒 → (易-01 :ARG0 返校生 :ARG1 (感冒-01)); 学生 容易 感冒 → (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
- Existential 有 before a subject ("some") → `:quant (有)` on that noun: 有 学校 强制 … → (学校 :quant (有)); 有 学生 发 视频; 有 中学生 家长 投诉 → (家长 :quant (有)).
- 强制 要求 (+ 不 / 不要 / 非) → one 要求 predicate with `:manner (强制)` and `:polarity -`, never 强制-01 wrapping 要求: 不 强制 要求 校服 → (要求-02 :ARG1 校服 :manner (强制) :polarity -). 强制 alone with an object stays 强制-01.
- A bureau named only by its place (广州 市 教育局, 泉州 教育局) → (教育局 :place (city :name (name :op1 "广州"))), not a government-organization with the place in its name.
- 婚姻 是 / 视 婚姻 为 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 婚姻), not identity-91.
- Two parallel statements set against each other (X 不 是 罪 ， 但 Y 却 是; X 只能 …, 而 Y 不应 …) → `contrast-91` :ARG1 X :ARG2 Y, also inside reported content. Use but-91 for 但 / 不过 that opposes a whole claim to an earlier one.
- Aspect of rules, policies and permissions (what schools must or may not do, what priests may do in general: 强迫, 重视, 允许 祝福) → `habitual`, not process. Use process only for one specific planned event.
- X ， (他) 只好 Y → Y is the head and X its `:reason`, with no 只好 node: 屋中 物品 散落 一 地 ， 他 只好 外宿 → (外宿-00 :ARG0 … :reason (散落-01 …)).

## Edits so far (most recent last)

- applied add: the runs wrote -00 for lemmas PropBank has and kept 发挥失常 as one -00 predicate
- applied modify: the gold used consecutive for chronological clauses; both runs wrote and
- applied modify: the gold used contrast-91 for an implicit contrast; both runs wrote and
- applied modify: the gold kept the single token 万元 as the unit; the runs split it into 140000 元
- applied modify: run 2 turned 不 一样 into 同-01; the gold kept 一样-01
- applied add: the gold rooted doc 1 s1 in 设计-01; both runs wrote identity-91 between two 金币 nodes
- applied add: the gold in docs 1 and 3 used government-organization for 国会 and 政府; the runs wrote common nouns
- applied modify: the gold for docs 1-3 had 3, 1 and 0 links; the runs wrote 4-9 under the dense-link exception
- applied modify: both runs wrote doc 5 roads and rail lines as common nouns or glued tokens
- applied add: the runs wrote 贴-01, 捐-01, 收礼-00, 做好-00 and 异常-00 in docs 5 and 7
- applied add: both runs dropped 易 / 容易 in doc 7; the gold kept the predicate
- applied add: the gold used :quant 有 four times in doc 7; run 1 dropped it
- applied add: both runs nested 要求 under 强制-01; the gold used a manner modifier three times
- applied add: the doc 7 gold used 教育局 :place city in four sentences
- applied add: the doc 6 gold used exist-91 twice; both runs wrote identity-91
- applied modify: both runs dropped sentence-initial 例如; the gold rooted the sentence in have-example-91
- applied add: the doc 6 gold used contrast-91 for 而 and 但…却; the runs wrote and or but-91
- applied add: the gold used habitual for rule content in docs 6 and 7; the runs wrote process
- applied add: both runs wrote an and-list with 只好 :mod; the gold used :reason
- applied modify: both runs again wrote and for the doc 5 sequence

The practice material is given to you in 5 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 8 (zh-t0016)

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
    :op1 (s1b / 重创-01
        :ARG0 (s1c / 暴雨)
        :ARG1 (s1d / and
            :op1 (s1e / city
                :name (s1f / name :op1 "香港"))
            :op2 (s1g / city
                :name (s1h / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1i / 出现-01
        :ARG0 (s1j / 地
            :quant (s1k / 多))
        :ARG1 (s1l / and
            :op1 (s1m / 水浸)
            :op2 (s1n / 倾泻-00
                :ARG1 (s1o / 山泥)
                :aspect performance))
        :aspect performance)
    :op3 (s1p / 启动-01
        :ARG0 s1e
        :ARG1 (s1q / 情况
            :mod (s1r / 极端)
            :duration (s1s / temporal-quantity
                :quant 16
                :unit (s1t / 小时)))
        :aspect performance)
    :op4 (s1u / 形容-01
        :ARG0 (s1v / 当局)
        :ARG1 (s1w / 雨势
            :ARG1-of (s1x / 遇-00
                :frequency (s1y / temporal-quantity
                    :quant 500
                    :unit (s1z / 年))
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 下-05
        :ARG0 (s2c / 暴雨)
        :place (s2d / 区
            :mod (s2e / 各)
            :part-of (s2f / city
                :name (s2g / name :op1 "香港")))
        :temporal (s2h / 起
            :op1 (s2i / date-entity
                :day 7))
        :mod (s2j / 普遍)
        :cause (s2k / 影响-01
            :ARG0 (s2l / 云带
                :mod (s2m / 残留)
                :part-of (s2n / natural-disaster
                    :name (s2o / name :op1 "海葵")))
            :aspect state)
        :aspect performance)
    :op2 (s2p / 涌入-01
        :ARG0 (s2q / 洪水)
        :ARG1 (s2r / and
            :op1 (s2s / 大堂
                :part-of (s2t / station
                    :name (s2u / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2v / 月台
                :part-of s2t))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3e / 邻近-00
                :ARG1 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant 1
            :unit (s3i / 个))
        :aspect state)
    :op2 (s3j / 淹没-01
        :ARG1 (s3k / 餐厅
            :place (s3l / 底层
                :mod (s3m / 地下)))
        :temporal (s3n / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3o / 浸泡-01
        :ARG0 (s3p / 洪水)
        :ARG1 (s3q / 电梯
            :mod (s3r / 扶手))
        :aspect activity)
    :op4 (s3s / 漂浮-01
        :ARG0 (s3t / 杂物
            :example (s3u / 桌椅))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有
                :mod (s4h / 几乎))
            :place (s4i / city
                :name (s4j / name :op1 "香港")))
        :duration (s4k / temporal-quantity
            :quant (s4l / 数)
            :unit (s4m / 小时))
        :temporal (s4n / 直至
            :op1 (s4o / 恢复-01
                :ARG0 s4c
                :temporal (s4p / 下午)
                :aspect performance))
        :aspect performance)
    :op2 (s4q / 关闭-01
        :ARG1 (s4r / 站点
            :quant (s4s / 多)
            :unit (s4t / 个)
            :possessor (s4u / company
                :name (s4v / name :op1 "港铁")))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / government-organization
            :name (s5d / name :op1 "天文台")
            :ARG1-of (s5e / identity-91
                :ARG2 (s5f / 机构
                    :mod (s5g / 气象))))
        :ARG1 (s5h / 信号
            :mod (s5i / 警告
                :mod (s5j / 暴雨))
            :mod (s5k / and
                :op1 (s5l / 黄色)
                :op2 (s5m / 红色)
                :op3 (s5n / 黑色
                    :mod (s5o / 级别
                        :mod (s5p / 高
                            :degree (s5q / 最))))))
        :temporal (s5r / 内
            :op1 (s5s / temporal-quantity
                :quant 2
                :unit (s5t / 小时)))
        :mod (s5u / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5w / 黑雨)
        :duration (s5x / temporal-quantity
            :quant 16
            :unit (s5y / 小时)
            :mod (s5z / 超过))
        :mod (s5aa / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 启动-01
        :ARG0 (s6c / 政府)
        :ARG1 (s6d / 情况
            :mod (s6e / 极端))
        :mod (s6f / 又)
        :mod (s6g / 首次)
        :aspect performance)
    :op2 (s6h / 停课-01
        :ARG0 (s6i / 学校
            :place (s6j / 港
                :mod (s6k / 全)))
        :aspect performance)
    :op3 (s6l / 上班-01
        :polarity -
        :ARG0 (s6m / 上班族
            :quant (s6n / 大部分))
        :aspect state)
    :op4 (s6o / 指-02
        :ARG0 (s6p / government-organization
            :name (s6q / name :op1 "医管局")
            :ARG1-of (s6r / identity-91
                :ARG2 (s6s / 机构
                    :mod (s6t / 公立)
                    :mod (s6u / 医疗))))
        :ARG1 (s6v / and
            :op1 (s6w / 受伤-01
                :ARG0 (s6x / person
                    :quant 110)
                :temporal (s6y / date-entity
                    :weekday (s6z / 星期五)
                    :dayperiod (s6aa / 下午))
                :temporal (s6ab / 中
                    :op1 (s6ac / 暴雨))
                :aspect performance)
            :op2 (s6ad / 送院-00
                :ARG1 s6x
                :aspect performance)
            :op3 (s6ae / 严重-00
                :ARG0 (s6af / 情况
                    :possessor (s6ag / person
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / government-organization
            :name (s7d / name :op1 "天文台"))
        :ARG1 (s7e / 雨量
            :quant 158.1
            :unit (s7f / 毫米)
            :mod (s7g / 小时
                :quant (s7h / 每)))
        :temporal (s7i / date-entity
            :weekday (s7j / 星期四)
            :dayperiod (s7k / 晚)
            :time (s7l / h23m00))
        :temporal (s7m / 至
            :op1 (s7n / date-entity
                :dayperiod (s7o / 午夜)))
        :aspect performance)
    :op2 (s7p / 创下-01
        :ARG0 s7e
        :ARG1 (s7q / 最高
            :temporal (s7r / 以来
                :op1 (s7s / have-91
                    :ARG2 (s7t / 纪录)
                    :temporal (s7u / date-entity
                        :year 1884)
                    :aspect state)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-00
                :ARG2 (s8g / 河
                    :quant 1)
                :aspect state))
        :mod (s8h / 同样)
        :aspect performance)
    :op2 (s8i / 遭遇-01
        :ARG0 (s8j / 出入口
            :part-of (s8k / station
                :name (s8l / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8m / 位于-01
                    :ARG1 (s8n / city-district
                        :name (s8o / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8p / 水浸)
        :mod (s8q / 同样)
        :aspect performance)
    :op3 (s8r / 困-00
        :ARG1 (s8s / person
            :quant (s8t / 约
                :op1 100))
        :place (s8u / 站内)
        :aspect performance)
    :op4 (s8v / 停驶-00
        :ARG1 (s8w / 列车
            :ARG0-of (s8x / 开往-01
                :ARG1 s8d
                :ARG2 (s8y / 地
                    :quant (s8z / 多))
                :aspect process))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant 465.5
            :unit (s9d / 毫米)
            :duration (s9e / temporal-quantity
                :quant 12
                :unit (s9f / 小时)))
        :temporal (s9g / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9h / 创下-01
        :ARG0 s9c
        :ARG1 (s9i / 新高
            :temporal (s9j / 以来
                :op1 (s9k / have-91
                    :ARG2 (s9l / 纪录)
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
        :op1 (s10e / 排洪-01
            :ARG0 s10b
            :ARG1-of (s10f / 开始-01
                :aspect performance)
            :temporal (s10g / date-entity
                :time (s10h / h00m15))
            :aspect process)
        :op2 (s10i / 加大-00
            :ARG0 s10b
            :ARG1 (s10j / 流量
                :mod (s10k / 排洪-01
                    :aspect process))
            :temporal (s10l / 后
                :op1 (s10m / temporal-quantity
                    :quant 3
                    :unit (s10n / 小时)))
            :aspect process))
    :temporal (s10o / date-entity
        :weekday (s10p / 星期五)
        :dayperiod (s10q / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-01
            :temporal (s11f / date-entity
                :time (s11g / h00m00))
            :aspect process)
        :temporal (s11h / date-entity
            :day 7
            :time (s11i / h23m44))
        :aspect performance)
    :op2 (s11j / 指-02
        :ARG0 (s11k / 官员)
        :ARG1 (s11l / and
            :op1 (s11m / 接获-01
                :ARG0 s11c
                :ARG1 (s11n / 通知-00
                    :ARG0 (s11o / city
                        :name (s11p / name :op1 "深圳")))
                :manner (s11q / 提早
                    :quant (s11r / temporal-quantity
                        :quant 45
                        :unit (s11s / 分钟)))
                :aspect performance)
            :op2 (s11t / 联络-01
                :ARG0 s11c
                :ARG1 (s11u / 部门
                    :mod (s11v / 各))
                :ARG2 (s11w / 准备-00
                    :aspect process)
                :aspect performance))
        :aspect performance)
    :op3 (s11x / 表示-01
        :ARG0 s11k
        :ARG1 (s11y / 关系-00
            :polarity -
            :ARG1 (s11z / 水浸
                :place (s11aa / 区
                    :quant (s11ab / 多)))
            :ARG2 (s11ac / 排洪-01
                :aspect process)
            :mod (s11ad / 直接)
            :mod (s11ae / 似乎)
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-01
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 雨势
            :possessor (s12f / city
                :name (s12g / name :op1 "香港"))
            :ARG1-of (s12h / 遇-00
                :frequency (s12i / temporal-quantity
                    :quant 500
                    :unit (s12j / 年))
                :aspect state))
        :aspect performance)
    :op2 (s12k / 概率
        :quant (s12l / 千分之二)
        :mod (s12m / 达到-01
            :ARG0 (s12n / 雨势
                :mod (s12o / 如此))
            :frequency (s12p / 每年)
            :aspect state)
        :ARG1-of (s12q / 按照-01
            :ARG1 (s12r / 雨量
                :mod (s12s / 记载)
                :mod (s12t / 过往))
            :aspect state))
    :op3 (s12u / 应对-01
        :manner (s12v / 提早
            :degree (s12w / 大幅))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / and
        :op1 (s13i / 大-01
            :ARG0 (s13j / 雨势)
            :degree (s13k / 非常)
            :topic (s13l / 雨
                :mod (s13m / 大)
                :quant (s13n / 这)
                :unit (s13o / 场))
            :aspect state)
        :op2 (s13p / 提及-01
            :ARG0 (s13q / 同事)
            :ARG1 (s13r / 遇-00
                :ARG1 s13j
                :frequency (s13s / temporal-quantity
                    :quant 500
                    :unit (s13t / 年))
                :aspect state)
            :aspect performance)
        :op3 (s13u / and
            :op1 (s13v / 大-01
                :ARG0 (s13w / 雨)
                :mod (s13x / 又)
                :aspect state)
            :op2 (s13y / 突然-01
                :ARG0 s13w
                :mod (s13z / 又)
                :aspect state))
        :op4 (s13aa / 预告-01
            :polarity -
            :ARG0 (s13ab / person
                :refer-person 1st
                :refer-number plural)
            :manner (s13ac / 提早
                :degree (s13ad / 大幅))
            :manner (s13ae / 如
                :op1 (s13af / 应对-01
                    :ARG0 s13ab
                    :ARG1 (s13ag / natural-disaster
                        :name (s13ah / name :op1 "苏拉")
                        :temporal (s13ai / 之前))
                    :aspect performance))
            :ARG1-of (s13aj / have-reason-91
                :ARG2 (s13ak / 低-00
                    :ARG0 (s13al / 程度
                        :mod (s13am / 预测-01
                            :aspect process))
                    :degree (s13an / 很)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 宣布-01
        :ARG0 (s14c / 政府)
        :ARG1 (s14d / 启动-01
            :ARG1 (s14e / 状况
                :mod (s14f / 极端))
            :aspect performance)
        :temporal (s14g / date-entity
            :dayperiod (s14h / 清晨)
            :time (s14i / h05m30))
        :aspect performance)
    :op2 (s14j / but-91
        :ARG1 (s14k / 要求-02
            :ARG0 s14c
            :ARG1 (s14l / 学校
                :quant (s14m / 所有))
            :ARG2 (s14n / 停课-01
                :aspect process)
            :aspect performance)
        :ARG2 (s14o / 呼吁-01
            :ARG0 s14c
            :ARG1 (s14p / 雇主)
            :ARG2 (s14q / 参考-00
                :ARG0 s14p
                :ARG1 (s14r / 情况
                    :mod (s14s / 台风))
                :purpose (s14t / 安排
                    :mod (s14u / 工作)
                    :mod (s14v / 弹性))
                :aspect process)
            :mod (s14w / 只)
            :aspect performance))
    :op3 (s14x / 另发-00
        :ARG0 s14c
        :ARG1 (s14y / 指引
            :ARG0-of (s14z / 指-02
                :ARG1 (s14aa / 要求-02
                    :polarity -
                    :ARG1 (s14ab / 雇员
                        :ARG1-of (s14ac / subtract-91
                            :ARG2 (s14ad / 人员
                                :mod (s14ae / 必要))))
                    :ARG2 (s14af / 返回-00
                        :ARG1 s14ab
                        :ARG2 (s14ag / 地点
                            :mod (s14ah / 工作))
                        :aspect process)
                    :aspect process)
                :aspect performance))
        :temporal (s14ai / 直至
            :op1 (s14aj / date-entity
                :dayperiod (s14ak / 早上)
                :time (s14al / h07m00)))
        :mod (s14am / 才)
        :aspect performance)
    :op4 (s14an / 解释-01
        :ARG0 (s14ao / 当局)
        :ARG1 (s14ap / identity-91
            :ARG1 s14y
            :ARG2 (s14aq / 资料
                :mod (s14ar / 补充))
            :aspect state)
        :aspect performance)
    :op5 (s14as / 指-02
        :ARG0 s14ao
        :ARG1 (s14at / 行之有效-00
            :ARG0 (s14au / 机制)
            :aspect state)
        :aspect performance)
    :op6 (s14av / 回应-01
        :polarity -
        :ARG0 s14ao
        :ARG1 (s14aw / 要求-02
            :polarity -
            :mod (s14ax / 一并)
            :cause (s14ay / umr-unknown)
            :temporal (s14az / 时
                :op1 (s14ba / 启动-01
                    :ARG1 (s14bb / 情况
                        :mod (s14bc / 极端))
                    :aspect performance))
            :aspect process)
        :aspect performance))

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
                        :quant 150000000
                        :unit (s15i / 港元))
                    :aspect performance)
                :aspect performance))
        :temporal (s15j / 中
            :op1 (s15k / 暴雨))
        :aspect performance)
    :op2 (s15l / 说-01
        :ARG0 (s15m / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15o / have-org-role-92
                :ARG2 (s15p / government-organization
                    :name (s15q / name :op1 "政务司"))
                :ARG3 (s15r / 副司长)))
        :ARG1 (s15s / 认为-01
            :ARG0 (s15t / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15u / 必要-01
                :polarity -
                :ARG1 (s15v / 发信-00
                    :instrument (s15w / 系统
                        :mod (s15x / 紧急)
                        :mod (s15y / 短讯))
                    :purpose (s15z / 告知-01
                        :ARG1 (s15aa / 情况
                            :mod (s15ab / 明显)
                            :mod (s15ac / 如此))
                        :ARG2 (s15ad / 市民)
                        :aspect process)
                    :aspect process)
                :ARG1-of (s15ae / have-reason-91
                    :ARG2 (s15af / 知道-01
                        :ARG0 (s15ag / 公众
                            :quant (s15ah / 所有)
                            :mod (s15ai / 清醒))
                        :ARG1 (s15aj / 下-05
                            :ARG0 (s15ak / 暴雨)
                            :aspect performance)
                        :aspect state))
                :aspect state)
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :before s1i)
               (document-creation-time :before s1p)
               (document-creation-time :before s1u)
               (s1u :overlap s1x)
               (document-creation-time :before s2b)
               (document-creation-time :before s2i)
               (s2i :overlap s2b)
               (s2b :overlap s2k)
               (s2b :overlap s2p)
               (document-creation-time :before s3b)
               (document-creation-time :before s3j)
               (document-creation-time :before s3n)
               (s3n :overlap s3j)
               (s3b :overlap s3e)
               (s3j :overlap s3o)
               (s3j :overlap s3s)
               (document-creation-time :before s4b)
               (s4b :before s4o)
               (document-creation-time :before s4p)
               (s4p :overlap s4o)
               (s4b :overlap s4q)
               (document-creation-time :before s5b)
               (document-creation-time :before s5v)
               (s5b :overlap s5v)
               (document-creation-time :before s6b)
               (s6b :overlap s6h)
               (s6b :overlap s6l)
               (document-creation-time :before s6o)
               (document-creation-time :before s6y)
               (s6y :overlap s6w)
               (s6o :before s6w)
               (s6w :overlap s6ad)
               (s6w :overlap s6ae)
               (document-creation-time :before s7b)
               (document-creation-time :before s7i)
               (s7i :overlap s7b)
               (s7i :overlap s7n)
               (s7b :overlap s7p)
               (document-creation-time :before s7u)
               (s7u :overlap s7s)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8b :overlap s8r)
               (s8b :overlap s8v)
               (s8v :overlap s8x)
               (s8b :overlap s8f)
               (document-creation-time :overlap s8m)
               (document-creation-time :before s9b)
               (document-creation-time :before s9g)
               (s9g :overlap s9b)
               (s9b :overlap s9h)
               (s9h :before s9k)
               (document-creation-time :before s10a)
               (document-creation-time :before s10o)
               (s10o :overlap s10a)
               (s10a :after s10e)
               (s10e :overlap s10g)
               (s10e :overlap s10f)
               (s10e :after s10i)
               (s10i :overlap s10k)
               (document-creation-time :before s11b)
               (document-creation-time :before s11h)
               (s11h :overlap s11b)
               (s11b :after s11e)
               (s11e :overlap s11f)
               (document-creation-time :before s11j)
               (s11j :before s11m)
               (s11m :after s11t)
               (s11t :overlap s11w)
               (document-creation-time :before s11x)
               (s11x :overlap s11y)
               (s11y :overlap s11ac)
               (document-creation-time :before s12b)
               (s12b :overlap s12h)
               (document-creation-time :overlap s12m)
               (document-creation-time :overlap s12q)
               (s12b :overlap s12u)
               (document-creation-time :before s13a)
               (s13a :overlap s13i)
               (s13a :overlap s13p)
               (s13p :overlap s13r)
               (s13a :overlap s13v)
               (s13a :overlap s13y)
               (s13a :overlap s13aa)
               (s13aa :before s13af)
               (s13aa :overlap s13ak)
               (s13ak :overlap s13am)
               (document-creation-time :before s13ai)
               (s13ai :overlap s13af)
               (document-creation-time :before s14b)
               (document-creation-time :before s14g)
               (s14g :overlap s14b)
               (s14b :overlap s14d)
               (s14b :overlap s14k)
               (s14k :overlap s14n)
               (s14b :overlap s14o)
               (s14o :overlap s14q)
               (s14b :overlap s14x)
               (document-creation-time :before s14aj)
               (s14aj :overlap s14x)
               (s14x :overlap s14z)
               (s14z :overlap s14aa)
               (s14aa :overlap s14af)
               (document-creation-time :before s14an)
               (s14an :overlap s14ap)
               (document-creation-time :before s14as)
               (s14as :overlap s14at)
               (document-creation-time :before s14av)
               (s14av :overlap s14aw)
               (s14aw :overlap s14ba)
               (document-creation-time :before s15b)
               (s15b :before s15f)
               (s15f :overlap s15g)
               (document-creation-time :before s15l)
               (s15l :overlap s15s)
               (s15s :overlap s15u)
               (s15u :overlap s15v)
               (s15v :overlap s15z)
               (s15u :overlap s15af)
               (s15af :overlap s15aj))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s1n)
            (author :full-affirmative s1p)
            (author :full-affirmative s1u)
            (author :full-affirmative s1x)
            (author :full-affirmative s2b)
            (author :full-affirmative s2k)
            (author :full-affirmative s2p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3j)
            (author :full-affirmative s3o)
            (author :full-affirmative s3s)
            (author :full-affirmative s4b)
            (author :full-affirmative s4o)
            (author :full-affirmative s4q)
            (author :full-affirmative s5b)
            (author :full-affirmative s5v)
            (author :full-affirmative s6b)
            (author :full-affirmative s6h)
            (author :full-negative s6l)
            (author :full-affirmative s6o)
            (author :full-affirmative s6w)
            (author :full-affirmative s6ad)
            (author :full-affirmative s6ae)
            (author :full-affirmative s7b)
            (author :full-affirmative s7p)
            (author :full-affirmative s7s)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s8i)
            (author :full-affirmative s8m)
            (author :full-affirmative s8r)
            (author :full-affirmative s8v)
            (author :full-affirmative s8x)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s9k)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10f)
            (author :full-affirmative s10i)
            (author :full-affirmative s10k)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11j)
            (author :full-affirmative s11m)
            (author :full-affirmative s11t)
            (author :full-affirmative s11w)
            (author :full-affirmative s11x)
            (author :full-negative s11y)
            (author :full-affirmative s11ac)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12m)
            (author :full-affirmative s12q)
            (author :partial-negative s12u)
            (author :full-affirmative s13a)
            (author :full-affirmative s13i)
            (author :full-affirmative s13p)
            (author :full-affirmative s13r)
            (author :full-affirmative s13v)
            (author :full-affirmative s13y)
            (author :full-negative s13aa)
            (author :full-affirmative s13af)
            (author :full-affirmative s13ak)
            (author :full-affirmative s13am)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s14k)
            (author :full-affirmative s14n)
            (author :full-affirmative s14o)
            (author :full-affirmative s14q)
            (author :full-affirmative s14x)
            (author :full-affirmative s14z)
            (author :full-negative s14aa)
            (author :full-affirmative s14af)
            (author :full-affirmative s14an)
            (author :full-affirmative s14ap)
            (author :full-affirmative s14as)
            (author :full-affirmative s14at)
            (author :full-negative s14av)
            (author :full-negative s14aw)
            (author :full-affirmative s14ba)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15g)
            (author :full-affirmative s15l)
            (author :full-affirmative s15s)
            (author :full-negative s15u)
            (author :full-affirmative s15v)
            (author :full-affirmative s15z)
            (author :full-affirmative s15af)
            (author :full-affirmative s15aj))
    :coref ((s1e :same-entity s4i)
            (s1g :same-entity s8d)
            (s8d :same-entity s10b)
            (s1w :same-entity s12e)
            (s12e :same-entity s13j)
            (s11c :same-entity s12c)
            (s5c :same-entity s7c)
            (s13e :same-entity s15p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 重创-01
        :ARG0 (s1c / 暴雨)
        :ARG1 (s1d / and
            :op1 (s1e / city
                :name (s1f / name :op1 "香港"))
            :op2 (s1g / city
                :name (s1h / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1i / 出现-01
        :ARG0 (s1j / 多地)
        :ARG1 (s1l / and
            :op1 (s1m / 水浸)
            :op2 (s1n / 倾泻-00
                :ARG0 (s1o / 山泥)
                :aspect performance))
        :aspect performance)
    :op3 (s1p / 启动-01
        :ARG0 s1e
        :ARG1 (s1q / 情况
            :mod (s1r / 极端)
            :duration (s1s / temporal-quantity
                :quant 16
                :unit (s1t / 小时)))
        :aspect performance)
    :op4 (s1u / 形容-01
        :ARG0 (s1v / 当局)
        :ARG1 (s1w / 雨势
            :mod (s1x / 遇-00
                :quant 1
                :frequency (s1y / 五百年)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-03
        :ARG0 (s2c / 区
            :mod (s2d / 各)
            :part-of (s2e / city
                :name (s2f / name :op1 "香港")))
        :ARG1 (s2g / 暴雨)
        :cause (s2h / 影响-01
            :ARG0 (s2i / 云带
                :mod (s2j / 残留)
                :part-of (s2k / natural-disaster
                    :name (s2l / name :op1 "海葵")))
            :aspect state)
        :temporal (s2m / 起
            :op1 (s2n / date-entity :day 7))
        :mod (s2o / 普遍)
        :aspect activity)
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
            :ARG0-of (s3e / 邻近-00
                :ARG1 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 灾区
            :mod (s3h / 另)
            :quant 1
            :unit (s3i / 个)
            :mod (s3j / 重))
        :aspect state)
    :op2 (s3k / 淹没-01
        :ARG1 (s3l / 餐厅
            :place (s3m / 底层
                :mod (s3n / 地下)))
        :temporal (s3o / date-entity :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3q / 洪水)
        :ARG1 (s3r / 电梯
            :mod (s3s / 扶手))
        :aspect activity)
    :op4 (s3t / 漂浮-01
        :ARG0 (s3u / 杂物
            :example (s3v / 桌椅))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有
                :mod (s4h / 几乎))
            :place (s4i / city
                :name (s4j / name :op1 "香港")))
        :duration (s4k / temporal-quantity
            :quant (s4l / 数)
            :unit (s4m / 小时))
        :aspect performance)
    :op2 (s4n / 恢复-01
        :ARG0 s4c
        :temporal (s4o / 下午)
        :aspect performance)
    :op3 (s4p / 关闭-01
        :ARG1 (s4q / 站点
            :quant (s4r / 多个)
            :possessor (s4s / company
                :name (s4t / name :op1 "港铁")))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / 天文台
            :ARG1-of (s5d / identity-91
                :ARG2 (s5e / 机构
                    :mod (s5f / 气象))))
        :ARG1 (s5g / 信号
            :mod (s5h / 警告
                :mod (s5i / 暴雨))
            :mod (s5j / and
                :op1 (s5k / 黄色)
                :op2 (s5l / 红色)
                :op3 (s5m / 黑色
                    :mod (s5n / 级别
                        :mod (s5o / 高
                            :degree (s5p / 最))))))
        :temporal (s5q / 内
            :op1 (s5r / temporal-quantity
                :quant 2
                :unit (s5s / 小时)))
        :manner (s5t / 相继)
        :aspect performance)
    :op2 (s5u / 维持-01
        :ARG1 (s5v / 黑雨)
        :ARG2 (s5w / temporal-quantity
            :quant 16
            :unit (s5x / 小时)
            :mod (s5y / 超过))
        :mod (s5z / 一共)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 启动-01
        :ARG0 (s6c / 政府)
        :ARG1 (s6d / 情况
            :mod (s6e / 极端))
        :mod (s6f / 又)
        :mod (s6g / 首次)
        :aspect performance)
    :op2 (s6h / 停课-01
        :ARG0 (s6i / 学校
            :place (s6j / 港
                :mod (s6k / 全)))
        :aspect performance)
    :op3 (s6l / 上班-01
        :ARG0 (s6m / 上班族
            :quant (s6n / 大部分))
        :polarity -
        :aspect performance)
    :op4 (s6o / 指-02
        :ARG0 (s6p / government-organization
            :name (s6q / name :op1 "医管局")
            :ARG1-of (s6r / identity-91
                :ARG2 (s6s / 机构
                    :mod (s6t / 医疗)
                    :mod (s6u / 公立))))
        :ARG1 (s6v / and
            :op1 (s6w / 受伤-01
                :ARG0 (s6x / person
                    :quant 110)
                :temporal (s6y / date-entity
                    :weekday (s6z / 星期五)
                    :dayperiod (s6aa / 下午))
                :cause (s6ab / 中
                    :op1 (s6ac / 暴雨))
                :aspect performance)
            :op2 (s6ad / 送院-00
                :ARG1 s6x
                :aspect performance)
            :op3 (s6ae / 严重-01
                :ARG0 (s6af / 情况
                    :possessor (s6ag / person
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / 天文台)
        :ARG1 (s7d / 雨量
            :quant 158.1
            :unit (s7e / 毫米)
            :frequency (s7f / 小时
                :mod (s7g / 每)))
        :temporal (s7h / date-entity
            :weekday (s7i / 星期四)
            :dayperiod (s7j / 晚)
            :time (s7k / h23m00))
        :temporal (s7l / 至
            :op1 (s7m / date-entity
                :dayperiod (s7n / 午夜)))
        :aspect performance)
    :op2 (s7o / 创下-01
        :ARG0 s7d
        :ARG1 (s7p / 最高
            :temporal (s7q / 以来
                :op1 (s7r / date-entity :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-00
                :ARG2 (s8g / 河
                    :quant 1)
                :aspect state))
        :mod (s8h / 同样)
        :aspect state)
    :op2 (s8i / 遭遇-01
        :ARG0 (s8j / 出入口
            :part-of (s8k / building
                :name (s8l / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8m / 位于-01
                    :ARG1 (s8n / city-district
                        :name (s8o / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8p / 水浸)
        :mod (s8q / 同样)
        :aspect performance)
    :op3 (s8r / 困-01
        :ARG1 (s8s / person
            :quant (s8t / 约
                :op1 100))
        :ARG2 (s8u / 内
            :op1 s8k)
        :aspect state)
    :op4 (s8v / 停驶-00
        :ARG0 (s8w / 列车
            :ARG0-of (s8x / 开往-01
                :ARG1 s8d
                :ARG2 (s8y / 地
                    :quant (s8z / 多))
                :aspect habitual))
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant 465.5
            :unit (s9d / 毫米)
            :mod (s9e / temporal-quantity
                :quant 12
                :unit (s9f / 小时)))
        :temporal (s9g / date-entity :day 8)
        :aspect performance)
    :op2 (s9h / 创下-01
        :ARG0 s9c
        :ARG1 (s9i / 新高
            :temporal (s9j / 以来))
        :place (s9k / 当地)
        :mod (s9l / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / and
        :op1 (s10e / 排洪-00
            :ARG0 s10b
            :ARG1-of (s10f / 开始-01
                :temporal (s10g / date-entity
                    :time (s10h / h00m15)))
            :aspect process)
        :op2 (s10i / 加大-00
            :ARG0 s10b
            :ARG1 (s10j / 流量
                :mod (s10k / 排洪))
            :temporal (s10l / 后
                :op1 (s10m / temporal-quantity
                    :quant 3
                    :unit (s10n / 小时)))
            :aspect process))
    :temporal (s10o / date-entity
        :weekday (s10p / 星期五)
        :dayperiod (s10q / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-00
            :temporal (s11f / 零时)
            :aspect process)
        :temporal (s11g / date-entity
            :day 7
            :time (s11h / h23m44))
        :aspect performance)
    :op2 (s11i / 指-02
        :ARG0 (s11j / 官员)
        :ARG1 (s11k / 接获-01
            :ARG0 s11j
            :ARG1 (s11l / 通知
                :ARG0 (s11m / city
                    :name (s11n / name :op1 "深圳")))
            :manner (s11o / 提早-00
                :extent (s11p / temporal-quantity
                    :quant 45
                    :unit (s11q / 分钟)))
            :aspect performance)
        :aspect performance)
    :op3 (s11r / 联络-01
        :ARG0 s11j
        :ARG1 (s11s / 部门
            :mod (s11t / 各))
        :purpose (s11u / 准备-00
            :aspect process)
        :aspect performance)
    :op4 (s11v / 表示-01
        :ARG0 s11j
        :ARG1 (s11w / 关系-00
            :polarity -
            :ARG0 (s11x / 水浸
                :place (s11y / 区
                    :quant (s11z / 多)))
            :ARG1 (s11aa / 排洪)
            :mod (s11ab / 直接)
            :mod (s11ac / 似乎)
            :aspect state)
        :mod (s11ad / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-01
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / identity-91
            :ARG1 (s12f / 雨势
                :place (s12g / city
                    :name (s12h / name :op1 "香港")))
            :ARG2 (s12i / 遇-00
                :quant 1
                :frequency (s12j / 五百年)
                :aspect state)
            :aspect state)
        :aspect performance)
    :op2 (s12k / identity-91
        :ARG1 (s12l / 概率
            :mod (s12m / 达到-01
                :ARG0 s12f
                :ARG1 (s12n / 雨势
                    :mod (s12o / 如此))
                :frequency (s12p / 每年)
                :ARG1-of (s12q / 按照-01
                    :ARG0 (s12r / 雨量
                        :mod (s12s / 记载)
                        :mod (s12t / 过往)))
                :aspect habitual))
        :ARG2 (s12u / 千分之二)
        :aspect state)
    :op3 (s12v / 应对-01
        :ARG1 s12f
        :manner (s12w / 提早
            :degree (s12x / 大幅))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / and
        :op1 (s13i / 大-01
            :ARG0 (s13j / 雨势)
            :degree (s13k / 非常)
            :aspect state)
        :op2 (s13l / identity-91
            :ARG1 (s13m / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG2 (s13n / 遇-00
                :quant 1
                :frequency (s13o / 五百年)
                :aspect state)
            :aspect state)
        :op3 (s13p / and
            :op1 (s13q / 大-01
                :ARG0 (s13r / 雨)
                :aspect state)
            :op2 (s13s / 突然-01
                :ARG0 s13r
                :aspect state))
        :op4 (s13t / 预告-01
            :ARG0 (s13u / person
                :refer-person 1st
                :refer-number plural)
            :polarity -
            :manner (s13v / 提早
                :degree (s13w / 大幅))
            :manner (s13x / 应对-01
                :ARG0 s13u
                :ARG1 (s13y / natural-disaster
                    :name (s13z / name :op1 "台风" :op2 "苏拉"))
                :temporal (s13aa / 之前)
                :aspect performance)
            :ARG1-of (s13ab / have-reason-91
                :ARG2 (s13ac / 低-01
                    :ARG0 (s13ad / 程度
                        :mod (s13ae / 预测-01
                            :aspect process))
                    :degree (s13af / 很)
                    :aspect state))
            :aspect process))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 宣布-01
        :ARG0 (s14c / 政府)
        :ARG1 (s14d / 启动-01
            :ARG1 (s14e / 状况
                :mod (s14f / 极端))
            :aspect performance)
        :temporal (s14g / date-entity
            :dayperiod (s14h / 清晨)
            :time (s14i / h05m30))
        :aspect performance)
    :op2 (s14j / but-91
        :ARG1 (s14k / 要求-02
            :ARG0 s14c
            :ARG1 (s14l / 学校
                :quant (s14m / 所有))
            :ARG2 (s14n / 停课-01
                :ARG0 s14l
                :aspect process)
            :aspect performance)
        :ARG2 (s14o / 呼吁-01
            :ARG0 s14c
            :ARG1 (s14p / 雇主)
            :ARG2 (s14q / 参考-00
                :ARG0 s14p
                :ARG1 (s14r / 情况
                    :mod (s14s / 台风))
                :purpose (s14t / 安排
                    :mod (s14u / 工作)
                    :mod (s14v / 弹性))
                :aspect process)
            :mod (s14w / 只)
            :aspect performance))
    :op3 (s14x / 另发-00
        :ARG0 s14c
        :ARG1 (s14y / 指引)
        :temporal (s14z / 直至
            :op1 (s14aa / date-entity
                :dayperiod (s14ab / 早上)
                :time (s14ac / h07m00)))
        :mod (s14ad / 才)
        :aspect performance)
    :op4 (s14ae / 指-02
        :ARG0 s14y
        :ARG1 (s14af / 要求-02
            :polarity -
            :ARG1 (s14ag / 雇员
                :ARG1-of (s14ah / subtract-91
                    :ARG2 (s14ai / 人员
                        :mod (s14aj / 必要))))
            :ARG2 (s14ak / 返回-01
                :ARG1 s14ag
                :ARG4 (s14al / 地点
                    :mod (s14am / 工作))
                :aspect process)
            :aspect process)
        :aspect performance)
    :op5 (s14an / 解释-01
        :ARG0 (s14ao / 当局)
        :ARG3 (s14ap / identity-91
            :ARG1 s14y
            :ARG2 (s14aq / 资料
                :mod (s14ar / 补充))
            :aspect state)
        :aspect performance)
    :op6 (s14as / 指-02
        :ARG0 s14ao
        :ARG1 (s14at / 行之有效-01
            :ARG0 (s14au / 机制)
            :aspect state)
        :mod (s14av / 又)
        :aspect performance)
    :op7 (s14aw / 回应-01
        :polarity -
        :ARG0 s14ao
        :ARG1 (s14ax / 要求-02
            :polarity -
            :mod (s14ay / 一并)
            :temporal (s14az / 时
                :op1 (s14ba / 启动-01
                    :ARG1 (s14bb / 情况
                        :mod (s14bc / 极端))
                    :aspect performance))
            :reason (s14bd / umr-unknown)
            :aspect performance)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 短讯
                :mod (s15e / 紧急))
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / 使用-01
                    :ARG1 (s15h / monetary-quantity
                        :quant 150000000
                        :unit (s15i / 港元))
                    :aspect performance)
                :aspect performance))
        :temporal (s15j / 中
            :op1 (s15k / 暴雨))
        :aspect state)
    :op2 (s15l / 说-01
        :ARG0 (s15m / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15o / have-org-role-92
                :ARG2 (s15p / government-organization
                    :name (s15q / name :op1 "政务司"))
                :ARG3 (s15r / 副司长)))
        :ARG1 (s15s / and
            :op1 (s15t / 认为-01
                :ARG0 (s15u / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15v / 知道-01
                    :ARG0 (s15w / 公众
                        :mod (s15x / 清醒)
                        :quant (s15y / 所有))
                    :ARG1 (s15z / 下-05
                        :ARG0 (s15aa / 暴雨)
                        :aspect performance)
                    :aspect state)
                :aspect state)
            :op2 (s15ab / 必要-01
                :polarity -
                :ARG1 (s15ac / 发信-00
                    :instrument s15c
                    :purpose (s15ad / 告知-01
                        :ARG2 (s15ae / 市民)
                        :ARG1 (s15af / 情况
                            :mod (s15ag / 明显
                                :degree (s15ah / 如此)))
                        :aspect performance)
                    :aspect performance)
                :ARG1-of (s15ai / have-reason-91
                    :ARG2 s15v)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1i)
               (s1i :overlap s1n)
               (s1b :overlap s1p)
               (s1b :overlap s1u)
               (document-creation-time :before s2b)
               (s2b :overlap s2p)
               (s2b :overlap s2h)
               (document-creation-time :before s3k)
               (s3k :overlap s3p)
               (s3k :overlap s3t)
               (document-creation-time :overlap s3b)
               (document-creation-time :before s4b)
               (s4b :before s4n)
               (s4b :overlap s4p)
               (document-creation-time :before s5b)
               (s5b :overlap s5u)
               (document-creation-time :before s6b)
               (s6b :overlap s6h)
               (s6b :overlap s6l)
               (document-creation-time :before s6o)
               (s6o :after s6w)
               (s6w :before s6ad)
               (s6w :overlap s6ae)
               (document-creation-time :before s7b)
               (s7b :overlap s7o)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8i :overlap s8r)
               (s8r :before s8v)
               (document-creation-time :before s9b)
               (s9b :overlap s9h)
               (document-creation-time :before s10a)
               (s10a :after s10e)
               (s10e :before s10i)
               (document-creation-time :before s11b)
               (s11b :after s11k)
               (s11b :overlap s11i)
               (s11i :before s11r)
               (s11i :overlap s11v)
               (document-creation-time :before s12b)
               (s12b :overlap s12k)
               (s12b :overlap s12v)
               (document-creation-time :before s13a)
               (s13a :overlap s13i)
               (s13a :overlap s13l)
               (s13a :overlap s13q)
               (s13a :overlap s13t)
               (document-creation-time :before s14b)
               (s14b :overlap s14d)
               (s14b :overlap s14k)
               (s14k :overlap s14o)
               (s14b :before s14x)
               (s14x :overlap s14ae)
               (document-creation-time :before s14an)
               (s14an :overlap s14as)
               (s14an :overlap s14aw)
               (document-creation-time :before s15b)
               (s15b :overlap s15l)
               (s15l :overlap s15t)
               (s15l :overlap s15ab))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s1n)
            (author :full-affirmative s1p)
            (author :full-affirmative s1u)
            (author :full-affirmative s2b)
            (author :full-affirmative s2h)
            (author :full-affirmative s2p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3k)
            (author :full-affirmative s3p)
            (author :full-affirmative s3t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4n)
            (author :partial-affirmative s4p)
            (author :full-affirmative s5b)
            (author :full-affirmative s5u)
            (author :full-affirmative s6b)
            (author :full-affirmative s6h)
            (author :full-negative s6l)
            (author :full-affirmative s6o)
            (author :full-affirmative s6w)
            (author :full-affirmative s6ad)
            (author :full-affirmative s6ae)
            (author :full-affirmative s7b)
            (author :full-affirmative s7o)
            (author :full-affirmative s8b)
            (author :full-affirmative s8i)
            (author :full-affirmative s8m)
            (author :full-affirmative s8r)
            (author :full-affirmative s8v)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11i)
            (author :full-affirmative s11k)
            (author :full-affirmative s11r)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-negative s11w)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12k)
            (author :partial-negative s12v)
            (author :full-affirmative s13a)
            (author :full-affirmative s13i)
            (author :full-affirmative s13l)
            (author :full-affirmative s13q)
            (author :full-affirmative s13s)
            (author :full-negative s13t)
            (author :full-affirmative s13x)
            (author :full-affirmative s13ac)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s14k)
            (author :full-affirmative s14n)
            (author :full-affirmative s14o)
            (author :full-affirmative s14q)
            (author :full-affirmative s14x)
            (author :full-affirmative s14ae)
            (author :full-negative s14af)
            (author :full-affirmative s14ak)
            (author :full-affirmative s14an)
            (author :full-affirmative s14ap)
            (author :full-affirmative s14as)
            (author :full-affirmative s14at)
            (author :full-negative s14aw)
            (author :full-negative s14ax)
            (author :full-affirmative s14ba)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15g)
            (author :full-affirmative s15l)
            (author :full-affirmative s15t)
            (author :full-affirmative s15v)
            (author :full-affirmative s15z)
            (author :full-negative s15ab)
            (author :full-affirmative s15ad))
    :coref ((s1q :same-entity s6d)
            (s1w :same-entity s12f)
            (s12f :same-entity s13j)
            (s1g :same-entity s8d)
            (s8d :same-entity s10b)
            (s11c :same-entity s12c)))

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
  the gold has, you do not: and :snt1 and; 地 :part and; 地 :mod 多; and; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; and :op2 倾泻-01; 倾泻-01; 倾泻-01 :ARG1 山泥; 倾泻-01 :aspect process; and :snt2 and ... (13 more)
  you have, the gold does not: 地 :quant 多; and :op1 水浸; 水浸; and :op2 倾泻-00; 倾泻-00; 倾泻-00 :ARG1 山泥; 倾泻-00 :aspect performance; and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势; 遇-00 :ARG1 雨势 ... (4 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵 ... (13 more)
  you have, the gold does not: and :op1 下-05; 下-05; 下-05 :ARG0 暴雨; 下-05 :place 区; 区; 区 :mod 各; 各; city :part 区; 下-05 :temporal 起; 下-05 :mod 普遍; 下-05 :cause 影响-01; 云带 :mod 残留; 残留; natural-disaster :part 云带 ... (10 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and ... (4 more)
  you have, the gold does not: and :op1 identity-91; 邻近-00 :ARG0 building; 邻近-00; 邻近-00 :ARG1 地铁站; 邻近-00 :aspect state; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; temporal-quantity :quant "数"; 暂停-01 :mod 都; 都; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至 :op1 下午 ... (7 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :place city; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; 直至 :op1 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 下午; and :op2 关闭-01 ... (7 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 最; 内 :quant 2; 内 :unit 小时; 发出-01 :manner 相继 ... (10 more)
  you have, the gold does not: 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; identity-91 :ARG1 government-organization; identity-91 :ARG2 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 黑色 :mod 级别; 级别 :mod 高; 高 :degree 最; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 发出-01 :mod 相继 ... (10 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; and; and :op1 consecutive; consecutive ... (16 more)
  you have, the gold does not: 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; and :op4 指-02; and :op1 受伤-01; 受伤-01 :ARG0 person; person; person :quant 110; 受伤-01 :temporal date-entity; 受伤-01 :temporal 中; 中 ... (10 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录 ... (10 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 雨量 :mod 小时; 小时; 小时 :quant 每; 每; 录得-01 :temporal date-entity; date-entity :time h23m00; h23m00; 录得-01 :temporal 至; 至 ... (13 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 隔-01 :aspect state; 出入口 :part station; 遭遇-01 :ARG1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 困-01 ... (12 more)
  you have, the gold does not: 隔-00 :ARG1 city; 隔-00; 隔-00 :ARG2 河; 隔-00 :aspect state; station :part 出入口; 位于-01 :aspect state; 遭遇-01 :ARG1 水浸; 水浸; and :op3 困-00; 困-00; 困-00 :ARG1 person; person; person :quant 约; 约 :op1 100 ... (7 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来 :op1 纪录; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :temporal 以来; 以来 :op1 have-91; have-91 ... (6 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 排洪-01 :aspect activity; date-entity :time 00h15m; 00h15m; and :op2 加大-01; 加大-01; 加大-01 :ARG1 流量; 流量 :aspect performance; 加大-01 :aspect performance; 加大-01 :temporal 后
  you have, the gold does not: 排洪-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 开始-01; 开始-01 :aspect performance; date-entity :time h00m15; h00m15; 排洪-01 :aspect process; and :op2 加大-00; 加大-00; 加大-00 :ARG0 city; 加大-00 :ARG1 流量; 排洪-01 :aspect process; 加大-00 :temporal 后; 加大-00 :aspect process
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 提早-01; 提早-01 :ARG2 temporal-quantity; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15 ... (21 more)
  you have, the gold does not: date-entity :time h00m00; h00m00; 排洪-01 :aspect process; date-entity :time h23m44; h23m44; 接获-01 :ARG1 通知-00; 通知-00; 通知-00 :ARG0 city; 接获-01 :manner 提早; 提早; 提早 :quant temporal-quantity; 联络-01 :ARG2 准备-00; 准备-00; 准备-00 :aspect process ... (16 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率 ... (24 more)
  you have, the gold does not: and; and :op1 形容-01; 雨势 :possessor city; 遇-00 :ARG1 雨势; 遇-00; 遇-00 :frequency temporal-quantity; 遇-00 :aspect state; 形容-01 :aspect performance; and :op2 概率; 概率 :quant 千分之二; 达到-01 :ARG0 雨势; 达到-01 :frequency 每年; 每年; 达到-01 :aspect state ... (12 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person ... (34 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 大-01 :degree 非常; 大-01 :topic 雨; 雨; 雨 :mod 大; 大; 雨 :quant 这; 这; 雨 :unit 场; 场; 提及-01 :ARG1 遇-00 ... (31 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; date-entity :time 05h30m; 05h30m; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 停课-01 :ARG0 学校; 学校 :mod 所有; 停课-01 :aspect performance; 要求-01 :aspect performance; 呼吁-01 :ARG2 参考-01; 参考-01 ... (65 more)
  you have, the gold does not: date-entity :time h05m30; h05m30; but-91 :ARG1 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 停课-01 :aspect process; 要求-02 :aspect performance; 呼吁-01 :ARG2 参考-00; 参考-00; 参考-00 :ARG0 雇主; 参考-00 :ARG1 情况; 情况 :mod 台风 ... (52 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 告知-01 :aspect performance; 公众 :mod 所有
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument 使用-01; monetary-quantity :quant 150000000; 使用-01 :temporal 中; 中; 中 :op1 暴雨; 使用-01 :aspect performance; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 副司长; 必要-01 :ARG1 发信-00; 发信-00; 发信-00 :instrument 系统 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)) ... (118 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-01(s1)); (形容-01(s1) :overlap 遇-00(s1)); (author :full-affirmative 倾泻-00(s1)); (author :full-affirmative 形容-01(s1)); (author :full-affirmative 遇-00(s1)); (document-creation-time :before 下-05(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 下-05(s2)); (下-05(s2) :overlap 影响-01(s2)); (下-05(s2) :overlap 涌入-01(s2)); (author :full-affirmative 下-05(s2)); (document-creation-time :before identity-91(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (identity-91(s3) :overlap 邻近-00(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (author :full-affirmative 邻近-00(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (document-creation-time :before 下午(s4)); (下午(s4) :overlap 恢复-01(s4)); (暂停-01(s4) :overlap 关闭-01(s4)); (city(s1) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)) ... (120 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; and; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; and :op2 倾泻-01; 倾泻-01 ... (20 more)
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; and :op1 水浸; 水浸; and :op2 倾泻-00; 倾泻-00; 倾泻-00 :ARG0 山泥; 倾泻-00 :aspect performance; and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势 ... (7 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵 ... (13 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG0 区; 区; 区 :mod 各; 各; city :part 区; 降-03 :ARG1 暴雨; 降-03 :cause 影响-01; 云带 :mod 残留; 残留; natural-disaster :part 云带; name :op1 "海葵"; 影响-01 :aspect state ... (10 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; identity-91 :ARG2 重灾区; 重灾区; 重灾区 :mod 另; 重灾区 :quant 1; 重灾区 :unit 个; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水 ... (9 more)
  you have, the gold does not: and :op1 identity-91; 邻近-00 :ARG0 building; 邻近-00; 邻近-00 :ARG1 地铁站; 邻近-00 :aspect state; identity-91 :ARG2 灾区; 灾区; 灾区 :mod 另; 灾区 :quant 1; 灾区 :unit 个; 灾区 :mod 重; 重; and :op2 淹没-01; and :op3 浸泡-01 ... (5 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; temporal-quantity :quant "数"; 暂停-01 :mod 都; 都; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至 ... (10 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :place city; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 下午; and :op3 关闭-01; 站点 :quant 多个 ... (6 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 最; 内 :quant 2 ... (10 more)
  you have, the gold does not: 发出-01 :ARG0 天文台; 天文台; identity-91 :ARG1 天文台; identity-91 :ARG2 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 黑色 :mod 级别; 级别 :mod 高; 高 :degree 最; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 黑雨; 黑雨 ... (7 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; and; and :op1 consecutive ... (14 more)
  you have, the gold does not: 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; 上班-01 :aspect performance; and :op4 指-02; and :op1 受伤-01; 受伤-01 :ARG0 person; person; person :quant 110; 受伤-01 :temporal date-entity; 受伤-01 :cause 中 ... (8 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来 ... (13 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 天文台; 天文台; 雨量 :frequency 小时; 小时; 小时 :mod 每; 每; 录得-01 :temporal date-entity; date-entity :time h23m00; h23m00; 录得-01 :temporal 至; 至; 至 :op1 date-entity ... (8 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 隔-01 :aspect state; 影响-01 :aspect performance; 出入口 :part station; station; station :name name; 位于-01 :ARG0 station; 遭遇-01 :ARG1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process ... (16 more)
  you have, the gold does not: 隔-00 :ARG1 city; 隔-00; 隔-00 :ARG2 河; 隔-00 :aspect state; 影响-01 :aspect state; building :part 出入口; building; building :name name; 位于-01 :ARG0 building; 位于-01 :aspect state; 遭遇-01 :ARG1 水浸; 水浸; and :op3 困-01; 困-01 :ARG1 person ... (12 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :mod temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :temporal 以来; 创下-01 :place 当地; 创下-01 :mod 同样 ... (2 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; and :op2 加大-01; 加大-01; 加大-01 :ARG1 流量; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 加大-01 :aspect performance; 加大-01 :temporal 后
  you have, the gold does not: and :op1 排洪-00; 排洪-00; 排洪-00 :ARG0 city; 开始-01 :ARG1 排洪-00; 开始-01; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 排洪-00 :aspect process; and :op2 加大-00; 加大-00; 加大-00 :ARG0 city; 加大-00 :ARG1 流量; 流量 :mod 排洪 ... (3 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG1 排洪-01; 排洪-01; 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 通知 :source city ... (30 more)
  you have, the gold does not: 预告-01 :ARG1 排洪-00; 排洪-00; 排洪-00 :temporal 零时; 零时; 排洪-00 :aspect process; date-entity :time h23m44; h23m44; 指-02 :ARG1 接获-01; 接获-01 :ARG0 官员; 通知 :ARG0 city; 接获-01 :manner 提早-00; 提早-00; 提早-00 :extent temporal-quantity; 指-02 :aspect performance ... (22 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 500; temporal-quantity :unit 年; 年; 遇-01 :aspect habitual; 形容-01 :aspect state ... (28 more)
  you have, the gold does not: and; and :op1 形容-01; 形容-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 雨势; 雨势 :place city; identity-91 :ARG2 遇-00; 遇-00; 遇-00 :quant 1; 遇-00 :frequency 五百年; 五百年; 遇-00 :aspect state; identity-91 :aspect state; 形容-01 :aspect performance ... (21 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; and :op2 提及-01; 提及-01; 提及-01 :ARG0 同事 ... (38 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 大-01 :degree 非常; and :op2 identity-91; identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 遇-00; 遇-00; 遇-00 :quant 1 ... (21 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; date-entity :time 05h30m; 05h30m; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 停课-01 :aspect performance; 要求-01 :aspect performance; 呼吁-01 :ARG2 参考-01; 参考-01; 参考-01 :ARG0 雇主 ... (57 more)
  you have, the gold does not: date-entity :time h05m30; h05m30; but-91 :ARG1 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 停课-01 :aspect process; 要求-02 :aspect performance; 呼吁-01 :ARG2 参考-00; 参考-00; 参考-00 :ARG0 雇主; 参考-00 :ARG1 情况; 情况 :mod 台风 ... (48 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 公众 :mod 所有
  you have, the gold does not: 搭建-01 :instrument 使用-01; monetary-quantity :quant 150000000; 使用-01 :temporal 中; 中; 中 :op1 暴雨; 使用-01 :aspect state; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 副司长; 说-01 :ARG1 and; and; and :op1 认为-01; 认为-01 :ARG1 知道-01 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)) ... (120 more)
  you have, the gold does not: (出现-01(s1) :overlap 倾泻-00(s1)); (重创-01(s1) :overlap 启动-01(s1)); (重创-01(s1) :overlap 形容-01(s1)); (author :full-affirmative 倾泻-00(s1)); (author :full-affirmative 形容-01(s1)); (document-creation-time :before 降-03(s2)); (降-03(s2) :overlap 涌入-01(s2)); (降-03(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-03(s2)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative 邻近-00(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (暂停-01(s4) :overlap 关闭-01(s4)); (author :partial-affirmative 关闭-01(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (指-02(s6) :after 受伤-01(s6)); (受伤-01(s6) :before 送院-00(s6)); (受伤-01(s6) :overlap 严重-01(s6)); (情况(s1) :same-entity 情况(s6)); (document-creation-time :before 录得-01(s7)); (录得-01(s7) :overlap 创下-01(s7)); (author :full-affirmative 创下-01(s7)) ... (48 more)

## Practice document 9 (zh-t0017)

The document, one sentence per line: the sentence number, a tab, its words.

1	2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 因 2021 年 军事 政变 和 随后 对 反 政变 抗议 活动 的 暴力 镇压 而 大幅 升级 。
2	截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。
3	一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。
4	截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 160 万 人 在 境内 流离失所 ， 超过 55,000 座 民用 建筑 被 摧毁 。
5	联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。
6	政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。
7	到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。
8	在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。
9	2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。
10	独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 主要 人口 中心 。
11	截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分之二 。
12	2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。
13	2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 联盟 在 该 国 西部 发动 大规模 叛军 攻势 ， 即 1027 行动 ； 在 2023 年 11 月 28 日 之前 ， 该 行动 成功 占领 了 80 个 基地 、 220 个 军政府 阵地 和 几个 城镇 。
14	2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 钦 邦 北部 重新 爆发 冲突 。
15	起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 收复 ）， 并 于 2024 年 1 月 上旬 占领 了 果敢 自治区 首府 老街 。
16	1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :mod (s1k / country
                :name (s1n1 / name :op1 "缅甸"))
            :temporal (s1z / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1a2 / and
            :op1 (s1r / 革命
                :mod (s1sp / 春季)
                :mod (s1k2 / country
                    :name (s1n2 / name :op1 "缅甸")))
            :op2 (s1b / 保卫战
                :mod (s1rm / 人民)))
        :mod (s1y / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant 1
            :unit (s1u / 场)
            :mod (s1ch / 持续)
            :ARG0-of (s1ba / 伴随-01
                :ARG1 (s1lz / 内乱
                    :mod (s1k3 / country
                        :name (s1n3 / name :op1 "缅甸"))
                    :mod (s1cq / 长期))
                :aspect state))
        :aspect state)
    :op3 (s1s / 升级-01
        :ARG0 s1lz
        :degree (s1df / 大幅)
        :cause (s1ca / and
            :op1 (s1cp / 政变
                :mod (s1my / 军事)
                :temporal (s1d2 / date-entity :year 2021))
            :op2 (s1z2 / 镇压-01
                :ARG1 (s1ac / 活动
                    :mod (s1pr / 抗议)
                    :mod (s1fz / 反政变))
                :mod (s1bl / 暴力)
                :temporal (s1sh / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2w / 不战而降-00
    :ARG0 (s2s / 士兵
        :quant "数千"
        :unit (s2u / 名)
        :ARG0-of (s2i / 包括-01
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :ARG3-of (s2r / have-org-role-92
                    :ARG2 (s2o / armed-organization
                        :name (s2n / name :op1 "缅甸国防军")
                        :ARG1-of (s2d2 / identity-91
                            :ARG2 (s2z / 政权
                                :mod (s2h / 该))))))
            :aspect state))
    :temporal (s2t / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant 1
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3n / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3z / 装备精良-00
            :ARG1 s3j
            :aspect state)
        :op3 (s3y / 拥有-01
            :ARG0 s3j
            :ARG1 (s3b / and
                :op1 (s3l / 盟友
                    :mod (s3e / 外部))
                :op2 (s3s / 资源
                    :mod (s3c / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国")
        :ARG1-of (s4i / identity-91
            :ARG2 (s4u2 / international-organization
                :name (s4n2 / name :op1 "UN"))))
    :ARG1 (s4a / and
        :op1 (s4x / 需要-01
            :ARG0 (s4p / 人
                :quant "1760万"
                :place (s4c / country
                    :name (s4n3 / name :op1 "缅甸")))
            :ARG1 (s4y / 援助-01
                :mod (s4h / 人道))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4p2 / 人
                :quant "160万")
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4d / 摧毁-01
            :ARG1 (s4b / 建筑
                :mod (s4m / 民用)
                :mod (s4o / 超过)
                :quant 55000
                :unit (s4u3 / 座))
            :aspect performance)
        :temporal (s4s / 以来
            :op1 (s4z / 政变
                :temporal (s4dd / date-entity :year 2021 :month 2))))
    :temporal (s4t / 截至
        :op1 (s4d2 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5e / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调厅")
        :ARG1-of (s5i / identity-91
            :ARG2 (s5u2 / international-organization
                :name (s5n2 / name :op1 "UNOCHA"))))
    :ARG1 (s5t / 逃往-01
        :ARG0 (s5p / 人
            :quant "4万多")
        :ARG1 (s5g / 邻国
            :example (s5a / and
                :op1 (s5c1 / country
                    :name (s5n3 / name :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n4 / name :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n5 / name :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 联合-03
        :ARG1 (s6f / 反对派)
        :place (s6z / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :ARG1-of (s6k / 开始-01
            :aspect performance)
        :aspect process)
    :op2 (s6d / 发起-01
        :ARG0 s6f
        :ARG1 (s6j / 进攻-01
            :ARG1 (s6m / 军政府)
            :aspect process)
        :aspect performance)
    :temporal (s6t / 里
        :op1 (s6q / temporal-quantity
            :quant (s6x / 几个)
            :unit (s6u / 月)
            :mod (s6h / 后
                :op1 (s6c / 政变)))))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7f / 反对派)
    :ARG1 (s7l / 领土
        :mod (s7d / 大片)
        :mod (s7x / 稀少-01
            :ARG0 (s7r / 人口)
            :aspect state))
    :temporal (s7t / date-entity :year 2022)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8d / 导致-01
    :ARG0 (s8x / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance)
    :ARG1 (s8q / 驱逐-01
        :ARG1 (s8p / 人
            :quant "数万")
        :aspect performance)
    :place (s8a / and
        :op1 (s8c / 村庄)
        :op2 (s8t / 城镇)
        :quant (s8m / 许多))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-92
            :ARG2 (s9g / government-organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9h / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG1 (s9z / 镇区
                :quant (s9q / 三分之一)
                :mod (s9o / 超过))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9s / 之际
        :op1 (s9y / 周年
            :quant 2
            :mod (s9b / 政变)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10g / 高-01
            :ARG0 (s10s / 数字
                :mod (s10r / 实际))
            :degree (s10e / 得多)
            :aspect state)
        :op2 (s10k / 控制-01
            :ARG0 (s10m / military
                :name (s10n / name :op1 "缅军"))
            :ARG1 (s10q / 镇区
                :quant 72
                :unit (s10u / 个)
                :mod (s10y / 只)
                :ARG1-of (s10i / include-91
                    :ARG2 (s10q2 / 镇区
                        :quant 330
                        :unit (s10u2 / 个))))
            :mod (s10x / 仍)
            :concession (s10b / 包括-01
                :ARG0 (s10q3 / 镇区
                    :mod (s10t / 这些))
                :ARG1 (s10c / 中心
                    :mod (s10p / 人口)
                    :mod (s10v / 主要)
                    :quant (s10w / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11k / 控制-01
    :ARG0 (s11m / military
        :name (s11n / name :op1 "缅军"))
    :ARG1 (s11l / 领土
        :quant (s11p / percentage-entity
            :value 40
            :mod (s11b / 不到))
        :possessor (s11c / 国
            :mod (s11h / 该)))
    :temporal (s11t / 截至
        :op1 (s11d / date-entity :year 2023 :month 10))
    :concession (s11j / 坚称-01
        :ARG0 s11m
        :ARG1 (s11k2 / 控制-01
            :ARG0 s11m
            :ARG1 (s11x / 乡镇
                :quant (s11y / 约
                    :op1 "三分之二")
                :possessor s11c)
            :aspect state)
        :aspect performance)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12g / armed-organization
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12s / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12r / 地区
            :quant (s12q / 大部分)
            :part-of s12s)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12b / and
            :op1 (s12c / 地区
                :mod (s12d2 / 城市))
            :op2 (s12v / 沿线
                :op1 (s12w / 边境
                    :mod (s12m / 印缅))))
        :ARG2 (s12f / 分子
            :mod (s12k / 顽固)
            :quant (s12y / 少数))
        :mod (s12j / 仅)
        :aspect state)
    :temporal (s12d / date-entity :year 2023)
    :temporal (s12h / 下半年))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13m / 面临-01
        :ARG0 (s13j / military
            :name (s13n / name :op1 "缅军"))
        :ARG1 (s13p / 问题
            :mod (s13l / 人力))
        :ARG1-of (s13k / 开始-01
            :aspect performance)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :temporal (s13e / 恰逢
            :op1 (s13f / 发动-01
                :ARG0 (s13b / and
                    :op1 (s13o1 / armed-organization
                        :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                        :ARG1-of (s13i / identity-91
                            :ARG2 (s13o2 / armed-organization
                                :name (s13n3 / name :op1 "PDF"))))
                    :op2 (s13o3 / armed-organization
                        :name (s13n4 / name :op1 "三兄弟" :op2 "联盟")))
                :ARG1 (s13g / 攻势
                    :mod (s13h / 叛军)
                    :mod (s13z / 大规模)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13x / event
                            :name (s13n5 / name :op1 "1027" :op2 "行动"))))
                :place (s13w / 西部
                    :part-of (s13c / 国
                        :mod (s13y / 该)))
                :aspect performance))
        :aspect state)
    :op2 (s13q / 普遍-01
        :ARG0 (s13r / and
            :op1 (s13s / 开小差-01
                :aspect habitual)
            :op2 (s13t / 低落-01
                :ARG0 (s13u / 士气)
                :aspect state))
        :degree (s13v / 极为)
        :aspect state)
    :op3 (s13v2 / 占领-01
        :ARG0 s13x
        :ARG1 (s13aa / and
            :op1 (s13ab / 基地
                :quant 80
                :unit (s13ac / 个))
            :op2 (s13ad / 阵地
                :mod (s13ae / 军政府)
                :quant 220
                :unit (s13af / 个))
            :op3 (s13ag / 城镇
                :quant (s13ah / 几)))
        :mod (s13ai / 成功)
        :temporal (s13aj / 之前
            :op1 (s13ak / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG0 (s14c / 反攻
        :quant (s14y / 一系列)
        :ARG0-of (s14i / 包括-01
            :ARG1 (s14a / and
                :op1 (s14x / event
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14w / 围困-01
                        :ARG1 (s14l / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14i2 / identity-91
                                :ARG2 (s14h / 首府
                                    :mod (s14z / 州))))
                        :aspect process))
                :op2 (s14b / 爆发-01
                    :ARG0 (s14u / 部队
                        :mod (s14m / 反军政府))
                    :ARG1 (s14j / 冲突)
                    :mod (s14r / 重新)
                    :place (s14p / and
                        :op1 (s14s / state
                            :name (s14n3 / name :op1 "若开邦"))
                        :op2 (s14q / 北部
                            :part-of (s14s2 / state
                                :name (s14n4 / name :op1 "钦邦"))))
                    :aspect performance))
            :aspect state))
    :temporal (s14t / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15c / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15f / 反军政府))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :ARG1-of (s15i / identity-91
                :ARG2 (s15z / 城镇
                    :mod (s15x / 县级)))
            :part-of (s15d / 地区
                :name (s15n2 / name :op1 "实皆"))
            :ARG1-of (s15r / 收复-01
                :ARG0 (s15u / 部队
                    :mod (s15j / 军政府))
                :temporal (s15h / 后)
                :aspect performance))
        :temporal (s15t1 / date-entity :year 2023 :month 11)
        :temporal (s15sx / 上旬)
        :aspect performance)
    :op2 (s15o / 占领-01
        :ARG0 s15w
        :ARG1 (s15l / city
            :name (s15n3 / name :op1 "老街")
            :ARG1-of (s15i2 / identity-91
                :ARG2 (s15s / 首府
                    :part-of (s15k / local-region
                        :name (s15n4 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15t2 / date-entity :year 2024 :month 1)
        :temporal (s15sy / 上旬)
        :aspect performance)
    :temporal (s15v / 之下
        :op1 (s15m / 攻势
            :ARG0-of (s15q / 起自-00
                :ARG1 (s15e / event
                    :name (s15n5 / name :op1 "1027" :op2 "行动"))
                :aspect state))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16j / 进行-02
        :ARG1 (s16e / event
            :name (s16n / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16k / 继续-01
            :aspect process)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16b / 北部
                    :part-of (s16s / state
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect process)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16c / city
                :name (s16n3 / name :op1 "谬杭")))
        :ARG1 (s16o / 手
            :possessor (s16u / 部队
                :mod (s16r / armed-organization
                    :name (s16n4 / name :op1 "若开军"))))
        :temporal (s16d2 / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (s1i :overlap s1ba)
               (document-creation-time :before s1s)
               (s1s :overlap s1z2)
               (document-creation-time :before s1d)
               (document-creation-time :before s1d2)
               (document-creation-time :before s2d)
               (s2d :overlap s2w)
               (s2w :overlap s2i)
               (document-creation-time :before s3w)
               (s3w :overlap s3q)
               (s3q :overlap s3z)
               (s3q :overlap s3y)
               (document-creation-time :before s4d2)
               (s4d2 :overlap s4e)
               (s4e :after s4x)
               (s4x :overlap s4l)
               (s4x :overlap s4d)
               (document-creation-time :before s4dd)
               (document-creation-time :before s5e)
               (s5e :before s5t)
               (document-creation-time :before s6l)
               (s6l :overlap s6d)
               (s6d :overlap s6j)
               (document-creation-time :before s6k)
               (document-creation-time :before s7t)
               (s7t :overlap s7c)
               (s7c :overlap s7x)
               (document-creation-time :before s8d)
               (s8d :before s8x)
               (s8d :overlap s8q)
               (document-creation-time :before s9d)
               (s9d :overlap s9c)
               (s9c :overlap s9l)
               (s9l :overlap s9k)
               (document-creation-time :before s10z)
               (s10z :overlap s10g)
               (s10z :overlap s10k)
               (s10k :overlap s10b)
               (document-creation-time :before s11d)
               (s11d :overlap s11k)
               (s11k :overlap s11j)
               (s11j :overlap s11k2)
               (document-creation-time :before s12d)
               (s12d :overlap s12o)
               (s12o :overlap s12e)
               (document-creation-time :before s13d)
               (s13d :overlap s13m)
               (s13m :overlap s13k)
               (s13m :overlap s13f)
               (s13m :overlap s13q)
               (s13q :overlap s13s)
               (s13q :overlap s13t)
               (s13m :before s13v2)
               (s13v2 :before s13ak)
               (document-creation-time :before s14d1)
               (document-creation-time :before s14d2)
               (s14d1 :overlap s14f)
               (s14f :overlap s14w)
               (s14f :overlap s14b)
               (document-creation-time :before s15t1)
               (s15t1 :overlap s15c)
               (s15c :before s15r)
               (document-creation-time :before s15t2)
               (s15t2 :overlap s15o)
               (document-creation-time :before s15q)
               (s15c :overlap s15q)
               (document-creation-time :before s16t)
               (s16t :before s16j)
               (document-creation-time :before s16d2)
               (s16d2 :overlap s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1ba)
            (author :full-affirmative s1s)
            (author :full-affirmative s1z2)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3z)
            (author :full-affirmative s3y)
            (author :full-affirmative s4e)
            (author :full-affirmative s4x)
            (author :full-affirmative s4l)
            (author :full-affirmative s4d)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s6l)
            (author :full-affirmative s6k)
            (author :full-affirmative s6d)
            (author :full-affirmative s6j)
            (author :full-affirmative s7c)
            (author :full-affirmative s7x)
            (author :full-affirmative s8d)
            (author :full-affirmative s8x)
            (author :full-affirmative s8q)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s10z)
            (author :neutral-affirmative s10g)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k2)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s13m)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f)
            (author :full-affirmative s13q)
            (author :full-affirmative s13s)
            (author :full-affirmative s13t)
            (author :full-affirmative s13v2)
            (author :full-affirmative s14f)
            (author :full-affirmative s14w)
            (author :full-affirmative s14b)
            (author :full-affirmative s15c)
            (author :full-affirmative s15r)
            (author :full-affirmative s15o)
            (author :full-affirmative s15q)
            (author :full-affirmative s16j)
            (author :full-affirmative s16k)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s13x :same-entity s15e)
            (s15e :same-entity s16e)
            (s3m :same-entity s10m)
            (s10m :same-entity s11m)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :place (s1p0 / country
                :name (s1n / name :op1 "缅甸"))
            :temporal (s1d / date-entity :year 2021)
            :temporal (s1j / 至今)
            :aspect activity)
        :ARG2 (s1a2 / and
            :op1 (s1g / 革命
                :mod (s1h / 春季)
                :place s1p0)
            :op2 (s1b / 保卫战
                :mod (s1r / 人民)))
        :mod (s1y / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant 1
            :unit (s1u / 场)
            :mod (s1ch / 持续)
            :ARG0-of (s1p / 伴随-01
                :ARG1 (s1lu / 内乱
                    :mod (s1cq / 长期)
                    :place s1p0
                    :aspect activity)
                :aspect state)
            :aspect activity)
        :aspect state)
    :op3 (s1s / 升级-01
        :ARG0 s1lu
        :cause (s1a3 / and
            :op1 (s1z / 政变-01
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1k / 镇压-01
                :ARG1 (s1hd / 活动
                    :mod (s1kg / 抗议
                        :mod (s1f / 反 :op1 s1z)))
                :manner (s1bl / 暴力)
                :temporal (s1sv / 随后)
                :aspect performance))
        :degree (s1df / 大幅)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 不战而降-00
    :ARG0 (s2s / 士兵
        :quant 数千
        :unit (s2u / 名)
        :ARG0-of (s2i / 包括-01
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :possessor (s2o / armed-organization
                    :name (s2n / name :op1 "缅甸国防军")
                    :ARG1-of (s2i2 / identity-91
                        :ARG2 (s2r / 政权 :mod (s2h / 该)))))
            :aspect state))
    :temporal (s2t / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant 1
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3n / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3z / 装备精良-00
            :ARG0 s3j
            :aspect state)
        :op3 (s3y / 拥有-01
            :ARG0 s3j
            :ARG1 (s3b / and
                :op1 (s3e / 盟友 :mod (s3x / 外部))
                :op2 (s3c / 资源 :mod (s3k / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国")
        :ARG1-of (s4i / identity-91
            :ARG2 (s4u2 / international-organization
                :name (s4n2 / name :op1 "UN"))))
    :ARG1 (s4a / and
        :op1 (s4d / 需要-01
            :ARG0 (s4p / 人 :quant "1760万")
            :ARG1 (s4y / 援助-01
                :mod (s4h / 人道))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4p2 / 人 :quant "160万")
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4m / 摧毁-01
            :ARG1 (s4b / 建筑
                :quant 55000
                :unit (s4z / 座)
                :mod (s4x / 超过)
                :mod (s4k / 民用))
            :aspect performance)
        :place (s4c0 / country
            :name (s4n3 / name :op1 "缅甸"))
        :temporal (s4t / 以来
            :op1 (s4c / 政变-01
                :temporal (s4d2 / date-entity :year 2021 :month 2)
                :aspect performance)))
    :temporal (s4t2 / 截至
        :op1 (s4d3 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调厅")
        :ARG1-of (s5i / identity-91
            :ARG2 (s5u2 / international-organization
                :name (s5n2 / name :op1 "UNOCHA"))))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / 人 :quant "4万多")
        :ARG1 (s5c / 邻国
            :example (s5a / and
                :op1 (s5c1 / country :name (s5n3 / name :op1 "孟加拉"))
                :op2 (s5c2 / country :name (s5n4 / name :op1 "印度"))
                :op3 (s5c3 / country :name (s5n5 / name :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6u / 联合-03
        :ARG1 (s6o / 反对派)
        :place (s6z / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :ARG1-of (s6k / 开始-01
            :aspect performance)
        :temporal (s6l / 里
            :op1 (s6m / 月
                :quant (s6q / 几)
                :unit (s6e / 个)
                :temporal (s6h / 后
                    :op1 (s6c / 政变-01
                        :aspect performance))))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6j / 进攻-00
            :ARG1 (s6r / 军政府)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7l / 领土
        :mod (s7d / 大片)
        :mod (s7x / 稀少-01
            :ARG0 (s7p / 人口)
            :aspect state))
    :temporal (s7t / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8d / 导致-01
    :ARG0 (s8x / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance)
    :ARG1 (s8q / 驱逐-01
        :ARG1 (s8p / 人 :quant 数万)
        :aspect performance)
    :place (s8a / and
        :op1 (s8c / 村庄 :quant (s8m / 许多))
        :op2 (s8t / 城镇))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-92
            :ARG2 (s9g / government-organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG0 s9p
            :ARG1 (s9t / 镇区
                :quant "三分之一"
                :mod (s9x / 超过))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9y / 之际
        :op1 (s9j / 周年
            :quant 2
            :mod (s9c2 / 政变-01
                :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-01
            :ARG0 (s10s / 数字 :mod (s10r / 实际))
            :degree (s10m / 多)
            :aspect state)
        :op2 (s10v / have-concession-91
            :ARG1 (s10k / 控制-01
                :ARG0 (s10j / military
                    :name (s10n / name :op1 "缅军"))
                :ARG1 (s10t / 镇区
                    :quant 72
                    :unit (s10u / 个)
                    :mod (s10y / 只)
                    :ARG1-of (s10i / include-91
                        :ARG2 (s10t2 / 镇区
                            :quant 330
                            :unit (s10u2 / 个))))
                :aspect state)
            :ARG2 (s10b / 包括-01
                :ARG0 (s10t3 / 镇区 :mod (s10e / 这))
                :ARG1 (s10c / 中心
                    :mod (s10p / 人口)
                    :mod (s10q / 主要)
                    :quant (s10l / 所有))
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11v / have-concession-91
    :ARG1 (s11k / 控制-01
        :ARG0 (s11m / military
            :name (s11n / name :op1 "缅军"))
        :ARG1 (s11l / 领土
            :quant (s11q / percentage-entity
                :value 40
                :mod (s11b / 不到))
            :possessor (s11c / 国 :mod (s11g / 该)))
        :temporal (s11t / 截至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11j / 坚称-01
        :ARG0 s11m
        :ARG1 (s11k2 / 控制-01
            :ARG0 s11m
            :ARG1 (s11x / 乡镇
                :quant (s11a / 约 :op1 "三分之二")
                :ARG1-of (s11i / include-91
                    :ARG2 (s11x2 / 乡镇
                        :quant 330
                        :unit (s11u / 个)
                        :possessor s11c)))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12z / 占领-01
        :ARG0 (s12f / armed-organization
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12s / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :quant (s12q / 大部分)
            :part-of (s12b / 邦 :mod (s12g / 该)))
        :temporal (s12t / date-entity :year 2023)
        :temporal (s12h / 下半年)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12p / and
            :op1 (s12c / 地区 :mod (s12y / 城市))
            :op2 (s12l / 沿线
                :op1 (s12r / 边境 :mod (s12m / 印缅))))
        :ARG2 (s12k / 顽固分子 :quant (s12o / 少数))
        :mod (s12j / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13m / 面临-01
        :ARG0 (s13j / military
            :name (s13n / name :op1 "缅军"))
        :ARG1 (s13p / 问题 :mod (s13r / 人力))
        :ARG1-of (s13k / 开始-01
            :aspect performance)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect state)
    :op2 (s13c / 普遍-01
        :ARG0 (s13e / and
            :op1 (s13x1 / 开小差-00
                :aspect habitual)
            :op2 (s13s / 低落-00
                :ARG0 (s13q / 士气)
                :aspect state))
        :degree (s13g / 极为)
        :aspect state)
    :op3 (s13f / 发动-01
        :ARG0 (s13b / and
            :op1 (s13pd / armed-organization
                :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13pd2 / armed-organization
                        :name (s13n3 / name :op1 "PDF"))))
            :op2 (s13l / armed-organization
                :name (s13n4 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13g2 / 攻势
            :mod (s13y / 叛军)
            :mod (s13z / 大规模)
            :place (s13w / 西部
                :op1 (s13o / 国 :mod (s13h / 该)))
            :ARG1-of (s13i2 / identity-91
                :ARG2 (s13h2 / event
                    :name (s13n5 / name :op1 "1027" :op2 "行动"))))
        :mod (s13t / 恰逢)
        :aspect performance)
    :op4 (s13o2 / 占领-01
        :ARG0 s13h2
        :ARG1 (s13b2 / and
            :op1 (s13jd / 基地
                :quant 80
                :unit (s13u1 / 个))
            :op2 (s13zd / 阵地
                :quant 220
                :unit (s13u2 / 个)
                :mod (s13jz / 军政府))
            :op3 (s13cz / 城镇 :quant (s13ji / 几)))
        :mod (s13cg / 成功)
        :temporal (s13zq / 之前
            :op1 (s13d3 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG1 (s14c / 反攻
        :quant (s14y / 一系列)
        :ARG0-of (s14b / 包括-01
            :ARG1 (s14a / and
                :op1 (s14h / event
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14w / 围困-01
                        :ARG1 (s14l / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14i / identity-91
                                :ARG2 (s14s / 首府 :mod (s14z / 州))))
                        :aspect activity))
                :op2 (s14p / 爆发-01
                    :ARG1 (s14k / 冲突-01
                        :ARG0 (s14j / 部队
                            :mod (s14q / 反
                                :op1 (s14r / 军政府)))
                        :aspect activity)
                    :place (s14e / and
                        :op1 (s14st / state
                            :name (s14n3 / name :op1 "若开邦"))
                        :op2 (s14b2 / 北部
                            :op1 (s14st2 / state
                                :name (s14n4 / name :op1 "钦邦"))))
                    :mod (s14x / 重新)
                    :aspect performance)))
        :aspect performance)
    :temporal (s14d / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15f / 反
                :op1 (s15j / 军政府)))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :mod (s15xj / 县级)
            :part-of (s15r / local-region
                :name (s15n2 / name :op1 "实皆" :op2 "地区"))
            :ARG1-of (s15h / 收复-01
                :ARG0 (s15b / 部队 :mod s15j)
                :temporal (s15l / 后)
                :aspect performance))
        :cause (s15z0 / 之下
            :op1 (s15g2 / 攻势
                :ARG0-of (s15q0 / 起自-00
                    :ARG1 (s15e / event
                        :name (s15n3 / name :op1 "1027" :op2 "行动")))))
        :temporal (s15d / date-entity :year 2023 :month 11)
        :temporal (s15s / 上旬)
        :aspect performance)
    :op2 (s15z / 占领-01
        :ARG0 s15w
        :ARG1 (s15c / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15i / identity-91
                :ARG2 (s15p / 首府
                    :possessor (s15q / country-partition
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15d2 / date-entity :year 2024 :month 1)
        :temporal (s15s2 / 上旬)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16j / 进行-01
        :ARG1 (s16x / event
            :name (s16n / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16k / 继续-01
            :aspect state)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16b / 北部
                    :op1 (s16s / state
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16m / city
                :name (s16n3 / name :op1 "谬杭")))
        :ARG1 (s16u / 手
            :possessor (s16r / 部队
                :possessor (s16z / armed-organization
                    :name (s16n4 / name :op1 "若开军"))))
        :temporal (s16y / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1w)
               (document-creation-time :overlap s1c)
               (s1c :overlap s1i)
               (s1c :overlap s1p)
               (document-creation-time :before s1d2)
               (s1d2 :overlap s1z)
               (s1z :before s1k)
               (s1k :before s1s)
               (document-creation-time :before s2d)
               (s2d :overlap s2b)
               (s2b :overlap s2i)
               (document-creation-time :before s3w)
               (s3w :overlap s3q)
               (s3w :overlap s3z)
               (s3w :overlap s3y)
               (document-creation-time :before s4d3)
               (s4d3 :overlap s4e)
               (s4e :overlap s4a)
               (document-creation-time :before s4d2)
               (s4d2 :overlap s4c)
               (s4c :before s4d)
               (s4c :before s4l)
               (s4c :before s4m)
               (document-creation-time :before s5b)
               (s5b :after s5f)
               (document-creation-time :before s6c)
               (s6c :before s6u)
               (s6u :overlap s6k)
               (s6u :before s6f)
               (document-creation-time :before s7y)
               (s7y :overlap s7k)
               (document-creation-time :before s8d)
               (s8x :before s8q)
               (document-creation-time :before s9d)
               (s9d :overlap s9c)
               (s9c :overlap s9c2)
               (s9c :after s9l)
               (s9l :overlap s9k)
               (document-creation-time :before s10z)
               (s10z :overlap s10h)
               (s10z :overlap s10k)
               (s10k :overlap s10b)
               (document-creation-time :before s11d)
               (s11d :overlap s11k)
               (s11k :overlap s11j)
               (s11j :overlap s11k2)
               (document-creation-time :before s12t)
               (s12t :overlap s12z)
               (s12z :overlap s12e)
               (document-creation-time :before s13d)
               (s13d :overlap s13m)
               (s13m :overlap s13k)
               (s13m :overlap s13c)
               (s13c :overlap s13x1)
               (s13c :overlap s13s)
               (s13m :overlap s13f)
               (document-creation-time :before s13d3)
               (s13d3 :after s13o2)
               (document-creation-time :before s14d1)
               (document-creation-time :before s14d2)
               (s14d1 :overlap s14f)
               (s14f :overlap s14b)
               (s14f :overlap s14w)
               (s14f :overlap s14p)
               (s14p :overlap s14k)
               (document-creation-time :before s15d)
               (s15d :overlap s15x)
               (s15x :before s15h)
               (document-creation-time :before s15d2)
               (s15d2 :overlap s15z)
               (s15x :before s15z)
               (document-creation-time :before s16y)
               (s16y :overlap s16l)
               (document-creation-time :before s16t)
               (s16t :before s16j)
               (s16j :overlap s16k))
    :modal ((root :modal author)
            (author :full-affirmative s1w)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s1lu)
            (author :full-affirmative s1s)
            (author :full-affirmative s1z)
            (author :full-affirmative s1k)
            (author :full-affirmative s2b)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3z)
            (author :full-affirmative s3y)
            (author :full-affirmative s4e)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4m)
            (author :full-affirmative s4c)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s6u)
            (author :full-affirmative s6k)
            (author :full-affirmative s6f)
            (author :full-affirmative s6j)
            (author :full-affirmative s6c)
            (author :full-affirmative s7k)
            (author :full-affirmative s7x)
            (author :full-affirmative s8d)
            (author :full-affirmative s8x)
            (author :full-affirmative s8q)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s9c2)
            (author :full-affirmative s10z)
            (author :full-affirmative s10h)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k2)
            (author :full-affirmative s12z)
            (author :full-affirmative s12e)
            (author :full-affirmative s13m)
            (author :full-affirmative s13k)
            (author :full-affirmative s13c)
            (author :full-affirmative s13x1)
            (author :full-affirmative s13s)
            (author :full-affirmative s13f)
            (author :full-affirmative s13o2)
            (author :full-affirmative s14f)
            (author :full-affirmative s14c)
            (author :full-affirmative s14b)
            (author :full-affirmative s14w)
            (author :full-affirmative s14p)
            (author :full-affirmative s14k)
            (author :full-affirmative s15x)
            (author :full-affirmative s15h)
            (author :full-affirmative s15z)
            (author :full-affirmative s16j)
            (author :full-affirmative s16k)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s4u :same-entity s5u)
            (s6o :same-entity s7o)
            (s3m :same-entity s10j)
            (s10j :same-entity s11m)
            (s13h2 :same-entity s15e)
            (s15e :same-entity s16x)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1w / war
            :name (s1n4 / name
                :op1 "缅甸"
                :op2 "内战")
            :ARG1-of (s1x10 / 称为-01
                :ARG2 (s1a2 / and
                    :op1 (s1x19 / 缅甸春季革命)
                    :op2 (s1x4 / 人民保卫战))
                :aspect state
                :mod (s1x / 也))
            :temporal (s1x7 / 至今-01
                :op1 (s1d / date-entity
                    :year 2021)))
        :ARG2 (s1x2 / 内战
            :ARG0-of (s1x3 / 持续-01
                :aspect activity)
            :unit (s1x8 / 场)
            :quant 1
            :ARG1-of (s1x5 / 伴随-01
                :ARG0 (s1x14 / 内乱
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "缅甸"))
                    :mod (s1x17 / 长期))
                :aspect activity)))
    :ARG2 (s1h / have-cause-91
        :ARG1 (s1x24 / 升级-02
            :ARG0 (s1x18 / 内乱
                :place (s1c2 / country
                    :name (s1n2 / name
                        :op1 "缅甸")))
            :extent (s1x25 / 大幅)
            :aspect performance)
        :ARG2 (s1a5 / and
            :op1 (s1x15 / 政变-01
                :mod (s1x16 / 军事)
                :year 2021
                :aspect performance)
            :op2 (s1x11 / 镇压-01
                :ARG1 (s1x13 / 活动
                    :mod (s1x21 / 抗议)
                    :topic (s1x26 / 反政变))
                :manner (s1x12 / 暴力)
                :aspect performance
                :mod (s1x9 / 随后)))))

# ::snt 2
# sentence level graph:
(s2x / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2x2 / 士兵
            :unit (s2x3 / 名)
            :quant (s2x4 / 数千))
        :op2 (s2h / have-org-role-91
            :ARG1 (s2o / organization
                :name (s2n / name
                    :op1 "缅甸"
                    :op2 "国防军")
                :possessor-of (s2x9 / 政权
                    :mod (s2x6 / 该
                        :refer-person 3rd
                        :refer-number singular)))
            :ARG2 (s2x8 / 将军
                :quant 6
                :unit (s2x7 / 名)))
        :mod (s2x5 / 包括))
    :aspect performance
    :temporal (s2x11 / 截至
        :op1 (s2d2 / date-entity
            :year 2024
            :month 2)))

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3x2 / 观察家
        :unit (s3x3 / 群)
        :quant 1)
    :ARG1 (s3a / and
        :op1 (s3a3 / and
            :op1 (s3x13 / 强大-01
                :ARG0 (s3x5 / 军队
                    :part (s3m2 / military
                        :name (s3n2 / name
                            :op1 "缅军")))
                :aspect state)
            :op2 (s3x14 / 精良-01
                :ARG0-of (s3x15 / 装备)
                :aspect state)
            :mod (s3x4 / 仍然))
        :op2 (s3h2 / have-91
            :ARG0 s3x5
            :ARG1 (s3a2 / and
                :op1 (s3x8 / 盟友
                    :mod (s3x9 / 外部))
                :op2 (s3x10 / 资源
                    :mod (s3x11 / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (s4i2 / international-organization
        :name (s4n / name
            :op1 "联合国"
            :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x2 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4x20 / 1760万)
                :unit (s4x21 / 人))
            :ARG1 (s4x11 / 援助
                :mod (s4x12 / 人道))
            :aspect state)
        :op2 (s4x3 / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4x9 / 160万)
                :unit (s4x10 / 人))
            :place (s4x15 / 境内)
            :aspect state)
        :op3 (s4x4 / 摧毁-01
            :ARG1 (s4x16 / 建筑
                :mod (s4x17 / 民用)
                :unit (s4x18 / 座)
                :quant (s4x5 / 55000
                    :mod (s4x6 / 超过)))
            :aspect performance))
    :temporal (s4x7 / 自
        :time (s4d / date-entity
            :year 2021
            :month 2)
        :temporal-of (s4x8 / 政变-01))
    :temporal (s4x19 / 截至
        :time (s4d2 / date-entity
            :year 2023
            :month 3))
    :aspect performance
    :place (s4c2 / country
        :name (s4n2 / name
            :op1 "缅甸")))

# ::snt 5
# sentence level graph:
(s5x / 表示-01
    :ARG0 (s5i2 / international-organization
        :name (s5n / name
            :op1 "联合国"
            :op2 "人道"
            :op3 "事务"
            :op4 "协调"
            :op5 "厅"
            :op6 "（"
            :op7 "UNOCHA"
            :op8 "）"))
    :ARG1 (s5x2 / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5x4 / 4万多)
            :unit (s5x3 / 人)
            :mod (s5x6 / 已)
            :aspect performance)
        :ARG1 (s5x5 / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name
                        :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name
                        :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name
                        :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

# ::snt 7
# sentence level graph:
(s7x / 控制-01
    :ARG0 (s7x2 / 反对派)
    :ARG1 (s7x3 / 领土
        :mod (s7b / but-91
            :op1 (s7x7 / 大片)
            :op2 (s7x8 / 稀少-01
                :ARG0-of (s7x9 / 人口))))
    :aspect performance
    :temporal (s7x4 / 到
        :op1 (s7d / date-entity
            :year 2022)))

# ::snt 8
# sentence level graph:
(s8x / 导致-01
    :ARG1 (s8x2 / 袭击-01
        :ARG0 (s8x9 / 军政府)
        :place (s8a / and
            :op1 (s8x4 / 村庄)
            :op2 (s8x5 / 城镇)
            :quant (s8x3 / 许多))
        :aspect performance)
    :ARG2 (s8x6 / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8x10 / 数万)
            :unit (s8x11 / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9i / individual-person
        :name (s9n / name
            :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / organization
                :name (s9n2 / name
                    :op1 "国家"
                    :op2 "行政"
                    :op3 "委员会"))
            :ARG3 (s9x2 / 主席)))
    :ARG1 (s9x6 / 失去-01
        :ARG1 (s9x3 / 控制-01
            :ARG1 (s9x7 / 镇区
                :quant (s9x11 / 三分之一
                    :mod (s9x12 / 超过)))
            :aspect performance
            :manner (s9x5 / 稳定))
        :aspect performance)
    :temporal (s9d / date-entity
        :year 2023
        :month 2
        :temporal-of (s9x8 / 政变-01
            :quant 2
            :unit (s9x13 / 周年)
            :mod (s9x4 / 际)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 观察员
        :mod (s10x3 / 独立))
    :ARG1 (s10a / and
        :op1 (s10x4 / 高-02
            :ARG1 (s10x5 / 数字
                :mod (s10x6 / 实际))
            :degree (s10x9 / 得多)
            :aspect state
            :mod (s10x8 / 要)
            :mod (s10x7 / 可能))
        :op2 (s10x10 / 控制-01
            :ARG0 (s10x11 / 缅军)
            :ARG1 (s10x12 / 镇区
                :quant 72
                :unit (s10x13 / 个)
                :mod (s10x16 / 只有)
                :part (s10i2 / implicit-argument
                    :quant 330
                    :unit (s10x14 / 个)))
            :concession (s10x17 / 包括-01
                :ARG1 (s10x18 / 镇区
                    :quant (s10x19 / 这些))
                :ARG2 (s10x20 / 中心
                    :quant (s10x21 / 所有)
                    :mod (s10x22 / 主要)
                    :mod (s10x23 / 人口))
                :aspect state)
            :aspect activity
            :mod (s10x15 / 仍))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11x / 控制-01
        :ARG0 (s11x4 / 缅军)
        :ARG1 (s11x10 / 领土
            :quant (s11x11 / 不到-01
                :ARG0 (s11p / percentage-entity
                    :value 40))
            :possessor-of (s11x12 / 该国
                :refer-number singular))
        :aspect performance
        :temporal (s11x9 / 截至
            :op1 (s11d2 / date-entity
                :year 2023
                :month 10)))
    :ARG2 (s11x2 / 坚称-01
        :ARG0 (s11p2 / person
            :refer-person 3rd
            :refer-number plural
            :mod (s11x7 / 自己))
        :ARG1 (s11x3 / 控制-02
            :ARG1 (s11x5 / 乡镇
                :unit (s11x13 / 个)
                :possessor s11x12
                :quant (s11x6 / 三分之二
                    :ratio-of 330))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name
                :op1 "钦兰"
                :op2 "国防军")
            :possessor-of (s12x4 / 钦邦))
        :ARG1 (s12x5 / 地区
            :quant (s12x6 / 大部分)
            :possessor-of (s12x7 / 该邦
                :refer-number singular))
        :temporal (s12x17 / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x14 / 分子
            :mod (s12x15 / 顽固)
            :quant (s12x16 / 少数))
        :place (s12a2 / and
            :op1 (s12x3 / 城市
                :mod (s12x8 / 地区))
            :op2 (s12x11 / 边境
                :mod (s12x13 / 沿线)
                :possessor-of (s12c2 / country-region
                    :name (s12n3 / name
                        :op1 "印缅"))))
        :aspect state
        :mod (s12x2 / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13a2 / and
        :op1 (s13x / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name
                    :op1 "缅军"))
            :ARG1 (s13x2 / 问题
                :mod (s13x3 / 人力))
            :ARG1-of (s13x4 / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity
                :year 2023
                :month 10)
            :aspect state)
        :op2 (s13x5 / 普遍-01
            :degree (s13x6 / 极为)
            :ARG0-of (s13x7 / 情况
                :mod (s13a3 / and
                    :op1 (s13x8 / 开小差-00)
                    :op2 (s13x9 / 低落-01
                        :ARG0 (s13x10 / 士气))))
            :aspect state)
        :temporal (s13x29 / 恰逢
            :op1 (s13x11 / 发动-01
                :ARG0 (s13a4 / and
                    :op1 (s13m3 / military
                        :name (s13n4 / name
                            :op1 "人民"
                            :op2 "防卫军"
                            :op3 "PDF"))
                    :op2 (s13m2 / military
                        :name (s13n3 / name
                            :op1 "三兄弟"
                            :op2 "联盟")))
                :ARG1 (s13x15 / 攻势
                    :mod (s13x16 / 大规模)
                    :mod (s13x30 / 叛军)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n2 / name
                                :op1 "1027"
                                :op2 "行动"))))
                :aspect activity
                :place (s13x13 / 该国
                    :part-of (s13x14 / 西部)
                    :refer-number singular))))
    :op2 (s13x17 / 占领-01
        :ARG1 (s13a5 / and
            :op1 (s13x23 / 基地
                :quant 80
                :unit (s13x24 / 个))
            :op2 (s13x21 / 阵地
                :quant 220
                :unit (s13x22 / 个)
                :possessor-of (s13x28 / 军政府))
            :op3 (s13x25 / 城镇
                :unit (s13x26 / 个)
                :quant (s13x27 / 几)))
        :duration (s13x18 / 行动
            :mod (s13x19 / 该
                :refer-number singular))
        :manner (s13x20 / 成功)
        :temporal (s13x12 / 之前
            :op1 (s13d3 / date-entity
                :year 2023
                :month 11
                :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14x4 / 一系列)
        :place (s14a3 / and
            :op1 (s14m2 / military
                :name (s14n5 / name
                    :op1 "若开"
                    :op2 "邦"))
            :op2 (s14s2 / state
                :name (s14n6 / name
                    :op1 "钦"
                    :op2 "邦")))
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14a2 / and
                :op1 (s14w / war
                    :name (s14n4 / name
                        :op1 "1111"
                        :op2 "行动")
                    :place (s14c / city
                        :name (s14n2 / name
                            :op1 "垒固")
                        :mod (s14x8 / 首府)
                        :part (s14s3 / state
                            :name (s14n7 / name
                                :op1 "围困"
                                :op2 "州"))))
                :op2 (s14x2 / 爆发-01
                    :ARG0 (s14x6 / 部队
                        :mod (s14x7 / 反军政府))
                    :ARG1 (s14x5 / 冲突)
                    :aspect performance
                    :ARG0-of (s14x3 / 重新-01)))))
    :aspect performance
    :temporal (s14d / date-entity
        :year 2023
        :month (s14a4 / and
            :op1 10
            :op2 11)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15m / military
            :name (s15n4 / name
                :op1 "反"
                :op2 "军政府"
                :op3 "武装"))
        :ARG1 (s15l / 城镇
            :name (s15n / name
                :op1 "高林")
            :place (s15d / 地区
                :name (s15x4 / 实皆))
            :level (s15x3 / 县级)
            :ARG1-of (s15x5 / 收复-01
                :ARG0 (s15x7 / 部队
                    :possessor-of (s15m2 / military
                        :name (s15n2 / name
                            :op1 "军政府")))
                :temporal (s15x6 / 后)))
        :temporal (s15t / date-entity
            :year 2023
            :month 11
            :part-of (s15x8 / 上旬))
        :aspect performance
        :start (s15o / 攻势
            :mod (s15w / war
                :name (s15n5 / name
                    :op1 "1027"
                    :op2 "行动"))
            :mod (s15x9 / 起自)))
    :op2 (s15x2 / 占领-01
        :ARG1 (s15c / 首府
            :name (s15n3 / name
                :op1 "老街")
            :place (s15z / 自治区
                :name (s15x10 / 果敢)))
        :time (s15t2 / date-entity
            :year 2024
            :month 1
            :part-of (s15x11 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i2)
        (document-creation-time :before s1x15)
        (s1x15 :after s1x11)
        (document-creation-time :overlap s2x)
        (document-creation-time :before s3x)
        (document-creation-time :overlap s3x13)
        (document-creation-time :overlap s3x14)
        (document-creation-time :before s4x)
        (document-creation-time :before s4x2)
        (document-creation-time :before s4x3)
        (document-creation-time :before s4x4)
        (document-creation-time :before s5x)
        (document-creation-time :before s5x2)
        (document-creation-time :before s7x)
        (document-creation-time :before s8x)
        (document-creation-time :before s8x2)
        (document-creation-time :before s8x6)
        (s8x2 :after s8x6)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x6)
        (s6x13 :before s9x8)
        (document-creation-time :before s10x)
        (document-creation-time :overlap s10x4)
        (document-creation-time :overlap s10x17)
        (document-creation-time :before s11x2)
        (document-creation-time :before s11x)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x8)
        (document-creation-time :before s13x)
        (document-creation-time :before s13x5)
        (document-creation-time :before s13x11)
        (document-creation-time :before s13x17)
        (s13d :after s13x17)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x2)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x2)
        (s15x :after s15x2)
        (document-creation-time :before s16x2)
        (document-creation-time :before s16x7)
        (s15x2 :after s16x7))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x21)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x5)
        (root :modal author)
        (author :full-negative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :neutral-affirmative s10x4)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x10)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x3)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x8)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x5)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x17)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x2)
        (root :modal author)
        (author :full-affirmative s16x2)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x9))
    :coref ((s6x2 :same-entity s7x2)
        (s8x9 :same-entity s6x16)
        (s4c2 :same-entity s11x9)
        (s4c2 :same-entity s11x12)
        (s11p2 :subset-of s11x7)))

### Differences between run 1 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战 ... (24 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :mod country; and :op2 保卫战; 保卫战; 保卫战 :mod 人民 ... (28 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; 士兵 :quant 数千; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op1 "缅甸"; name :op2 "国防军"; 政权 :possessor organization ... (7 more)
  you have, the gold does not: 不战而降-00; 不战而降-00 :ARG0 士兵; 士兵 :quant "数千"; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; have-org-role-92 :ARG3 将军; have-org-role-92; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name :op1 "缅甸国防军"; identity-91 :ARG1 armed-organization; identity-91 ... (4 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; and :op2 装备精良-00; 装备精良-00; 装备精良-00 :ARG1 军队; 装备精良-00 :aspect state; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (9 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UN"; 需要-01 :ARG0 人; 人 :quant "1760万"; 人 :place country; name; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 流离失所-01 :ARG0 人 ... (8 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op4 "协调"; name :op5 "厅"; name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance
  you have, the gold does not: name :op4 "协调厅"; identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UNOCHA"; 逃往-01 :ARG0 人; 人 :quant "4万多"; name
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 进攻-01 :aspect performance; consecutive :duration temporal-quantity; temporal-quantity :temporal 后; 后 :op1 政变-01; 政变-01 ... (5 more)
  you have, the gold does not: and; and :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 开始-01 :ARG1 联合-03; 联合-03 :aspect process; and :op2 发起-01; 进攻-01 :aspect process; and :temporal 里; 里 :op1 temporal-quantity; temporal-quantity :quant 几个; 几个 ... (5 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :aspect performance; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少-01; 稀少-01 :ARG0 人口; 稀少-01 :aspect state; 控制-01 :temporal date-entity; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :place and; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant "数万"; 导致-01 :place and
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际 ... (1 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 individual-person; 镇区 :mod 超过; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 2 ... (2 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有; 镇区 :part implicit-argument ... (7 more)
  you have, the gold does not: and :op1 高-01; 高-01; 高-01 :ARG0 数字; 高-01 :degree 得多; 高-01 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :mod 只; 只; include-91 :ARG1 镇区; include-91 ... (9 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person ... (15 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :quant percentage-entity; percentage-entity :mod 不到; 不到; 领土 :possessor 国; 国; 国 :mod 该; 该; 控制-01 :concession 坚称-01; 坚称-01 :ARG0 military ... (11 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 占领-01 :temporal 下半年; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区 ... (6 more)
  you have, the gold does not: 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; armed-organization :place state; state; state :name name; name :op1 "钦邦"; state :part 地区; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :op1 边境; 边境 :mod 印缅 ... (6 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; 情况 :ARG0 普遍-01; 情况; 情况 :mod and; and :op1 开小差-00; 开小差-00; and :temporal 恰逢; and :op1 military; military; military :name name; name :op3 "PDF"; and :op2 military; military; military :name name ... (18 more)
  you have, the gold does not: 面临-01 :temporal 恰逢; and :op1 armed-organization; armed-organization; armed-organization :name name; identity-91 :ARG1 armed-organization; identity-91 :ARG2 armed-organization; armed-organization; armed-organization :name name; name :op1 "PDF"; and :op2 armed-organization; armed-organization; armed-organization :name name; identity-91; identity-91 :ARG2 event ... (17 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻 :place and; and :op1 military; military; military :name name; name :op1 "若开"; name :op2 "邦"; and :op2 state; name :op1 "钦"; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war ... (14 more)
  you have, the gold does not: 发生-01 :ARG0 反攻; 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; and :op1 event; event; event :name name; 围困-01 :ARG0 event; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 首府 :mod 州 ... (19 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; 收复-01 :ARG1 城镇; military :possessor 部队 ... (18 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反军政府; 反军政府; 夺取-01 :ARG1 city; city; city :name name; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 城镇; 城镇 :mod 县级; 地区 :part city; 地区 :name name; name :op1 "实皆" ... (28 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county ... (8 more)
  you have, the gold does not: and; and :op1 进行-02; 进行-02; 进行-02 :ARG1 event; event; event :name name; 继续-01 :ARG1 进行-02; 继续-01 :aspect process; 进行-02 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦" ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (反对派(s6) :same-entity 反对派(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)) ... (25 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (identity-91(s1) :overlap 伴随-01(s1)); (document-creation-time :before 升级-01(s1)); (升级-01(s1) :overlap 镇压-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 不战而降-00(s2)); (不战而降-00(s2) :overlap 包括-01(s2)); (author :full-affirmative 不战而降-00(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (强大-01(s3) :overlap 装备精良-00(s3)); (强大-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 装备精良-00(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (估计-01(s4) :after 需要-01(s4)); (需要-01(s4) :overlap 流离失所-01(s4)); (需要-01(s4) :overlap 摧毁-01(s4)); (document-creation-time :before date-entity(s4)); (表示-01(s5) :before 逃往-01(s5)); (document-creation-time :before 联合-03(s6)); (联合-03(s6) :overlap 发起-01(s6)); (发起-01(s6) :overlap 进攻-01(s6)) ... (65 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战 ... (27 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal date-entity; 内战 :temporal 至今; 至今; 内战 :aspect activity; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :place country; and :op2 保卫战; 保卫战 ... (26 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op1 "缅甸"; name :op2 "国防军"; 政权 :possessor organization; 该 :refer-person 3rd ... (6 more)
  you have, the gold does not: 不战而降-00; 不战而降-00 :ARG0 士兵; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; 将军 :possessor armed-organization; armed-organization; armed-organization :name name; name :op1 "缅甸国防军"; identity-91 :ARG1 armed-organization; identity-91; identity-91 :ARG2 政权; 包括-01 :aspect state; 不战而降-00 :temporal 截至 ... (1 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; and :op2 装备精良-00; 装备精良-00; 装备精良-00 :ARG0 军队; 装备精良-00 :aspect state; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (8 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UN"; 需要-01 :ARG0 人; 人 :quant "1760万"; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 流离失所-01 :ARG0 人; 人 :quant "160万"; 建筑 :mod 超过 ... (8 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op4 "协调"; name :op5 "厅"; name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance
  you have, the gold does not: name :op4 "协调厅"; identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UNOCHA"; 逃往-01 :ARG0 人; 人 :quant "4万多"; name
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 发起-01 :ARG1 进攻-01; 进攻-01; 进攻-01 :ARG1 军政府; 进攻-01 :aspect performance; consecutive :duration temporal-quantity ... (6 more)
  you have, the gold does not: and; and :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 开始-01 :ARG1 联合-03; 联合-03 :temporal 里; 里 :op1 月; 月; 月 :quant 几; 月 :unit 个; 个; 月 :temporal 后 ... (7 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :aspect performance
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少-01; 稀少-01 :ARG0 人口; 稀少-01 :aspect state; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; 导致-01 :place and; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 镇区 :quant 三分之一; 三分之一; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年 ... (2 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 镇区 :quant "三分之一"; 镇区 :mod 超过; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际 ... (4 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有 ... (13 more)
  you have, the gold does not: and :op1 高-01; 高-01; 高-01 :ARG0 数字; 高-01 :degree 多; 多; 高-01 :aspect state; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军" ... (15 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己 ... (10 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :quant percentage-entity; percentage-entity :mod 不到; 不到; 领土 :possessor 国; 国; 国 :mod 该; 该; 控制-01 :aspect state; 坚称-01 :ARG0 military ... (15 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; 分子; 分子 :mod 顽固; 顽固; 分子 :quant 少数 ... (9 more)
  you have, the gold does not: 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; armed-organization :place state; state; state :name name; name :op1 "钦邦"; 邦 :part 地区; 邦; 邦 :mod 该; 该; 占领-01 :temporal date-entity; date-entity; date-entity :year 2023 ... (10 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; 情况 :ARG0 普遍-01; 情况; 情况 :mod and; and :op2 低落-01; 低落-01; 低落-01 :ARG0 士气; and :temporal 恰逢; 恰逢 :op1 发动-01; and :op1 military; military; military :name name; name :op3 "PDF"; and :op2 military ... (20 more)
  you have, the gold does not: 普遍-01 :ARG0 and; 开小差-00 :aspect habitual; and :op2 低落-00; 低落-00; 低落-00 :ARG0 士气; 低落-00 :aspect state; and :op3 发动-01; and :op1 armed-organization; armed-organization; armed-organization :name name; identity-91 :ARG1 armed-organization; identity-91 :ARG2 armed-organization; armed-organization; armed-organization :name name ... (19 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 反攻 :place and; and :op1 military; military; military :name name; name :op1 "若开"; name :op2 "邦"; and :op2 state; name :op1 "钦"; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war; war ... (18 more)
  you have, the gold does not: 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; and :op1 event; event; event :name name; 围困-01 :ARG0 event; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 首府 :mod 州; 州 ... (26 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (20 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 反; 反 :op1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name; name :op1 "实皆" ... (27 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01 :ARG1 war; war; war :name name; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name; 落入-01 :ARG1 military; military ... (4 more)
  you have, the gold does not: and; and :op1 进行-01; 进行-01 :ARG1 event; event; event :name name; 继续-01 :aspect state; 停火-01 :place 北部; 北部 :op1 state; state; state :name name; name :op1 "掸邦"; and :op2 落入-01; 地区 :example city; city ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)) ... (22 more)
  you have, the gold does not: (document-creation-time :overlap 内战(s1)); (document-creation-time :overlap 称为-01(s1)); (称为-01(s1) :overlap identity-91(s1)); (称为-01(s1) :overlap 伴随-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 政变-01(s1)); (政变-01(s1) :before 镇压-01(s1)); (镇压-01(s1) :before 升级-01(s1)); (author :full-affirmative 内战(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 内乱(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 不战而降-00(s2)); (不战而降-00(s2) :overlap 包括-01(s2)); (author :full-affirmative 不战而降-00(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 装备精良-00(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 装备精良-00(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (估计-01(s4) :overlap and(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 政变-01(s4)); (政变-01(s4) :before 需要-01(s4)) ... (76 more)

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
