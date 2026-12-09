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
- **Negation written inside a word becomes the positive predicate plus `:polarity -`:** 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -. For 不同: one thing that 有 / 略有 不同 → 同-01 :polarity -, but 与 X 不同 (two things compared) → 不同-01 :ARG0 (and X Y). Exception: 无意 has its own roleset, 无意-01.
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
  - 但 / 但是 / 不过 / 然而 / 却 → `but-91` (:ARG1 the first clause, :ARG2 the clause after 但). 虽然 … 但 → but-91 too. Contrastive 而 / 则 between parallel clauses → contrast-91, or just `and`.
- Cause: 因为 / 由于 / 因 … 而 / 受 X 影响 而 → a `:cause` role on the result event, not have-cause-91: 受 地震 影响 而 封闭 → (封闭-01 :cause (影响-01 :ARG0 地震)); 神父 不能 祝福 …, 因为 上帝 不能 祝福 罪恶 → (祝福-01 … :cause (祝福-01 …)). When 导致 / 致使 is the verb of the clause (X 导致 Y), keep the verb: 导致-01 :ARG0 X :ARG1 Y.
- Reason or motivation for an agent's decision or a speaker's conclusion: 有见于, 见 …, 因此, 所以, 即 … 难以 …, 计划 因此 告吹 → `have-reason-91` (:ARG1 result, :ARG2 reason). Example: X ， 所以 没有 必要 Y → (必要-01 :polarity - :ARG1-of (have-reason-91 :ARG2 X)). Do not write have-cause-91 for 所以.
  - 令 X 得以 Y (result) → `:ARG2-of (have-reason-91 :ARG1 Y)`.
  - 除了 X 外 , (亦) Y → `(subtract-91 :ARG1 Y :ARG2 X)`. Not have-condition-91, not :pure-addition.
  - 以 / 为 + purpose → `:purpose`. 以 集中 发展 X → :purpose (发展-05 :manner (集中)).
  - Sequences (随即, 然后, 于是, …后 …) → `consecutive`.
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
- Exception, encyclopedic articles about one topic (a station, a kind of monument): the gold linked the topic entity in almost every sentence (26 links in 25 sentences; 57 in 31). Link each later mention of the topic, including 该台 / 这座 X, to the first mention. Also link the second main organizations (CRTC, the parent company) when they recur, and write `:subset-of` from each of two deals to 两项 交易. Still no links between generic nouns or inside one sentence.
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
- Money and fractions inside a quantity concept are multiplied out: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)); 380 万元 → :quant 3800000; 半小时 → (temporal-quantity :quant 0.5 :unit (小时)). Never a (万 :quant 925) node.
- Name marks 「 」 are not name tokens: 「 Talentvision II 」 → :op1 "Talentvision" :op2 "II". A place written before an organization name goes under :place: 中国 中央 电视台 → (company :name (name :op1 "中央" :op2 "电视台") :place (country "中国")); 台湾 TVBS → (company "TVBS" :place (country-region "台湾")).

## Edits so far (most recent last)

- applied add: run 1 swapped ARG1/ARG2 and run 2 used :part-of; the gold has ARG3-of with ARG2 org
- applied modify: the gold made 报告-01 the root in doc 10; both runs wrote have-source-91
- applied modify: the gold in doc 10 has no node for 正/正在/曾/必须/能够/可; the runs wrote all of them
- applied add: both runs joined tokens into 澳大利亚籍/美加籍; the gold used nationality
- applied add: the gold used include-91 and truth-value; both runs used :part-of and umr-unknown
- applied add: the gold decomposed 以军 and re-used the country variable for 以方; the runs did neither
- applied modify: the gold typed 阿克萨 洪水 行动 as event; both runs wrote war
- applied modify: doc 10 gold had 8 links, mostly central-event links; both runs chained every named entity (about 65 links)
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

The practice material is given to you in 5 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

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
        :unit (s1u / 美元))
    :ARG2 (s1c2 / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                :ARG1-of (s1r / have-org-role-92
                    :ARG2 (s1o / government-organization
                        :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1h / 首席雕刻师)))
            :aspect performance)
        :ARG0-of (s1g / 获得-01
            :ARG1 (s1a / 授权-01
                :aspect performance)
            :temporal (s1d1 / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1s / 生产-01
            :temporal (s1j / 间
                :op1 (s1z / 至
                    :op1 (s1d2 / date-entity :year 1854)
                    :op2 (s1d3 / date-entity :year 1889)))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2t / 头像
            :possessor (s2g / 女神
                :mod (s2z / 自由)
                :ARG0-of (s2w / 头戴-01
                    :ARG1 (s2x / 头饰
                        :possessor (s2gz / 公主
                            :mod (s2yz / 原住民
                                :mod (s2m / 美洲))))
                    :aspect state)))
        :place (s2f / 正面)
        :aspect state)
    :op2 (s2e / have-91
        :ARG1 s2c
        :ARG2 (s2and / and
            :op1 (s2mz / 面值)
            :op2 (s2n / 年份))
        :place (s2zj / 中间
            :op1 (s2b / 背面))
        :aspect state)
    :op3 (s2e2 / have-91
        :ARG1 s2c
        :ARG2 (s2hh / 花环
            :ARG0-of (s2zc / 组成-01
                :ARG1 (s2and2 / and
                    :op1 (s2y / 玉米)
                    :op2 (s2xm / 小麦)
                    :op3 (s2mh / 棉花)
                    :op4 (s2yc / 烟草))
                :aspect state))
        :place (s2zw / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / 国会
        :mod (s3l / 联邦))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3y / 银质)
            :quant 3
            :unit (s3u / 美分))
        :aspect process)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n / 需要-04
        :polarity -
        :ARG0 (s3p / 人们)
        :ARG1 (s3s / 使用-01
            :ARG0 s3p
            :ARG1 (s3m / 分币
                :material (s3t / 铜质)
                :ARG0-of (s3b / 不得人心-01
                    :degree (s3h / 很)
                    :aspect state))
            :aspect process)
        :mod (s3z / 再)
        :temporal (s3w / 时
            :op1 (s3q / 购买-01
                :ARG0 s3p
                :ARG1 (s3e / 邮票
                    :quant 3
                    :unit (s3u2 / 美分))
                :aspect process))
        :temporal (s3j / 今后)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4z / 授权-01
            :ARG1 (s4i / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect process)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4n / 年)))
    :mod (s4y / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :quant (s5b / 部分))
    :ARG1 (s5f / 方便-01
        :ARG0 (s5c / 金币
            :mod (s5z / 这)
            :unit (s5u / 种))
        :ARG1 (s5p / 人们)
        :ARG2 (s5g / 购买-01
            :ARG0 s5p
            :ARG1 (s5y / 邮票)
            :manner (s5d / 大量)
            :aspect process)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 想-04
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6b / 办法
            :quant (s6d / 多)
            :unit (s6u / 种)
            :ARG0-of (s6q / 确保-01
                :ARG1 (s6v / 显著-01
                    :ARG0 (s6r / 区别-01
                        :ARG0 (s6c / 新币)
                        :ARG1 (s6c2 / 金币
                            :quant 2.5
                            :unit (s6u2 / 美元))
                        :aspect state)
                    :aspect state)
                :aspect process))
        :temporal (s6t / 时
            :op1 (s6s / 设计-01
                :ARG0 s6p
                :ARG1 (s6g / 金币)
                :aspect process))
        :aspect performance)
    :op2 (s6h / 薄-01
        :ARG0 (s6k / 坯饼
            :ARG1-of (s6j / 采用-01
                :ARG0 s6p
                :aspect performance))
        :degree (s6m / 更)
        :aspect state)
    :op3 (s6i / 别具一格-01
        :ARG0 (s6l / 图案
            :ARG1-of (s6s2 / 设计-01
                :ARG0 s6p
                :aspect performance))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c / 出产-01
        :ARG1 (s7m / 金币
            :quant 10万
            :unit (s7u / 枚)
            :mod (s7o / 超过))
        :temporal (s7y / 年
            :ord (s7r / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 (s7g / 金币)
                    :aspect performance)))
        :mod (s7j / 就)
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7d / 程度
            :mod (s7q / 流通-01
                :ARG0 s7g
                :aspect state))
        :degree (s7f / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8d / 地区
                :quant (s8q / 部分)
                :part-of (s8w / 西岸
                    :part-of (s8u / country
                        :name (s8n / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :aspect state)
        :op2 (s8s / 使用-01
            :ARG0 s8d
            :ARG1 (s8e / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :mod (s8o / 只)
            :aspect state))
    :ARG2 (s8c / and
        :op1 (s8x / 不同-01
            :ARG0 (s8k / 情况
                :mod (s8dd / 东部))
            :degree (s8m / 截然)
            :aspect state)
        :op2 (s8l / 难得一见-01
            :ARG0 (s8f / 金币
                :quant 3
                :unit (s8u2 / 美元))
            :place (s8t / 交易
                :mod (s8h / 商品)
                :mod (s8dz / 东部))
            :mod (s8bb / 基本上)
            :mod (s8te / 特别)
            :temporal (s8af / 后
                :op1 (s8v / 陷入-01
                    :ARG0 (s8ec / 经济)
                    :ARG1 (s8dg / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :op3 (s8ch / 出现-01
            :polarity -
            :ARG1 (s8lt / 流通-01
                :ARG0 s8f
                :mod (s8fw / 大范围)
                :aspect state)
            :temporal (s8ci / 后
                :op1 (s8ts / 此))
            :mod (s8zz / 再也)
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9s / 授权-01
            :ARG1 (s9i / 发行-01
                :ARG1 s9c
                :aspect process)
            :aspect performance)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG0 (s10c / 硬币
                :mod (s10z / 这)
                :unit (s10u2 / 种))
            :ARG1 (s10v / 版本
                :mod (s10n / 年份)
                :quant (s10d / 多)
                :unit (s10u / 种))
            :aspect state)
        :op2 (s10s / 少-01
            :ARG1 (s10l / 铸造量
                :possessor (s10w / 版本
                    :quant (s10x / 许多)
                    :ARG1-of (s10i / include-91
                        :ARG2 s10v)))
            :degree (s10h / 很)
            :aspect state))
    :ARG2 (s10m / and
        :op1 (s10y / identity-91
            :ARG1 (s10p / 品种
                :ARG0-of (s10r / 罕见-01
                    :degree (s10g / 最为)
                    :aspect state))
            :ARG2 (s10k / product
                :name (s10nn / name :op1 "1870-S" :op2 "版")
                :ARG1-of (s10f / 打造-01
                    :ARG0 (s10o / government-organization
                        :name (s10n2 / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10dd / date-entity :year 1870)
                    :aspect performance))
            :aspect state)
        :op2 (s10q / 确认-01
            :ARG1 (s10ee / 存在-01
                :ARG1 (s10aa / 版
                    :quant 1
                    :unit (s10u3 / 枚)
                    :mod (s10ab / 仅))
                :aspect state)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s1d)
               (document-creation-time :before s1d1)
               (s1d1 :overlap s1g)
               (s1g :overlap s1a)
               (document-creation-time :before s1j)
               (s1j :overlap s1s)
               (document-creation-time :before s2k)
               (s2k :overlap s2w)
               (s2k :overlap s2e)
               (s2k :overlap s2e2)
               (s2e2 :overlap s2zc)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :overlap s3f)
               (s3a :after s3n)
               (s3n :overlap s3s)
               (s3n :overlap s3q)
               (s3s :overlap s3b)
               (document-creation-time :before s4a)
               (s4a :after s3a)
               (s4a :overlap s4z)
               (s4z :overlap s4i)
               (document-creation-time :overlap s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5g)
               (document-creation-time :before s6x)
               (s6x :overlap s6s)
               (s6x :overlap s6q)
               (s6q :overlap s6v)
               (s6v :overlap s6r)
               (s6x :overlap s6h)
               (s6h :overlap s6j)
               (s6x :overlap s6i)
               (s6i :overlap s6s2)
               (document-creation-time :before s7t)
               (s7t :before s7c)
               (document-creation-time :before s7l)
               (s7l :overlap s7q)
               (document-creation-time :before s8v)
               (s8v :overlap s8bf)
               (s8v :before s8l)
               (s8v :before s8ch)
               (s8ch :overlap s8lt)
               (document-creation-time :before s8j)
               (s8j :overlap s8s)
               (document-creation-time :before s8x)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (s9t :before s9z)
               (s9z :overlap s9s)
               (s9s :overlap s9i)
               (document-creation-time :overlap s10e)
               (s10e :overlap s10s)
               (document-creation-time :overlap s10y)
               (s10y :overlap s10r)
               (document-creation-time :before s10dd)
               (s10dd :overlap s10f)
               (s10y :overlap s10q)
               (s10q :overlap s10ee))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s1a)
            (author :full-affirmative s1s)
            (author :full-affirmative s2k)
            (author :full-affirmative s2w)
            (author :full-affirmative s2e)
            (author :full-affirmative s2e2)
            (author :full-affirmative s2zc)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-affirmative s3s)
            (author :full-affirmative s3q)
            (author :full-affirmative s3b)
            (author :full-affirmative s4a)
            (author :full-affirmative s4z)
            (author :full-affirmative s4i)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s6q)
            (author :full-affirmative s6v)
            (author :full-affirmative s6r)
            (author :full-affirmative s6s)
            (author :full-affirmative s6h)
            (author :full-affirmative s6j)
            (author :full-affirmative s6i)
            (author :full-affirmative s6s2)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7q)
            (author :full-negative s8j)
            (author :full-affirmative s8s)
            (author :full-affirmative s8x)
            (author :full-affirmative s8l)
            (author :full-affirmative s8v)
            (author :full-affirmative s8bf)
            (author :full-negative s8ch)
            (author :full-negative s8lt)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9i)
            (author :full-affirmative s10e)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10y)
            (author :full-affirmative s10f)
            (author :full-affirmative s10q)
            (author :full-affirmative s10ee))
    :coref ((s1c :same-entity s5c)
            (s1c :same-entity s9c)
            (s1p :same-entity s6p)
            (s2c :same-entity s10c)
            (s3g :same-entity s4g)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1g / 金币
        :quant 3
        :unit (s1u / 美元))
    :ARG2 (s1g2 / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                :ARG1-of (s1h / have-org-role-92
                    :ARG2 (s1o / government-organization
                        :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1r / 雕刻师
                        :mod (s1m / 首席))))
            :aspect performance)
        :ARG0-of (s1a / 获得-01
            :ARG1 (s1z / 授权-01
                :aspect performance)
            :temporal (s1t / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1s / 生产-01
            :temporal (s1j / 间
                :op1 (s1k / 至
                    :op1 (s1t2 / date-entity :year 1854)
                    :op2 (s1t3 / date-entity :year 1889)))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2h / 头像
            :possessor (s2g / 女神
                :mod (s2m / 自由)
                :ARG0-of (s2w / 头戴-00
                    :ARG1 (s2t / 头饰
                        :mod (s2q / 公主
                            :mod (s2y / 原住民
                                :mod (s2z / 美洲))))
                    :aspect state)))
        :place (s2f / 正面)
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2d / 中间
            :part-of (s2b / 背面))
        :ARG2 (s2n / and
            :op1 (s2v / 面值)
            :op2 (s2e / 年份))
        :aspect state)
    :op3 (s2x / have-91
        :ARG1 s2c
        :ARG2 (s2r / 花环
            :ARG0-of (s2o / 组成-01
                :ARG1 (s2u / and
                    :op1 (s2c1 / 玉米)
                    :op2 (s2c2 / 小麦)
                    :op3 (s2c3 / 棉花)
                    :op4 (s2c4 / 烟草))
                :aspect state))
        :place (s2l / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3c / 国会
        :mod (s3l / 联邦))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3k / 硬币
            :material (s3y / 银质)
            :quant 3
            :unit (s3m / 美分))
        :aspect process)
    :temporal (s3t / date-entity :year 1851)
    :purpose (s3u / 使用-01
        :ARG0 (s3p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s3q / 分币
            :material (s3z / 铜质)
            :ARG1-of (s3b2 / 不得人心-00
                :degree (s3d / 很)
                :aspect state))
        :polarity -
        :temporal (s3j / 今后)
        :temporal (s3s / 时
            :op1 (s3g / 购买-01
                :ARG0 s3p
                :ARG1 (s3e / 邮票
                    :quant 3
                    :unit (s3m2 / 美分))
                :aspect activity))
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4p / 通过-01
    :ARG0 (s4c / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4i / 发行-01
                :ARG1 (s4g / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect process)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4n / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :mod (s5b / 部分))
    :ARG1 (s5f / 方便-02
        :ARG0 (s5g / 金币
            :mod (s5z / 这)
            :unit (s5u / 种))
        :ARG1 (s5m / 购买-01
            :ARG0 (s5p / person
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s5e / 邮票)
            :manner (s5d / 大量)
            :aspect activity)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 想-04
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6b / 办法
            :quant (s6d / 多)
            :unit (s6u / 种)
            :purpose (s6q / 确保-01
                :ARG1 (s6r / 区别-01
                    :ARG0 (s6x / 币
                        :mod (s6y / 新))
                    :ARG1 (s6j / 金币
                        :quant 2.5
                        :unit (s6m / 美元))
                    :mod (s6k / 显著)
                    :aspect state)
                :aspect process))
        :temporal (s6s / 时
            :op1 (s6e / 设计-01
                :ARG0 s6p
                :ARG1 (s6g / 金币)
                :aspect activity))
        :aspect performance)
    :op2 (s6o / 薄-01
        :ARG0 (s6h / 坯饼
            :ARG1-of (s6c / 采用-01
                :aspect state))
        :degree (s6z / 更)
        :aspect state)
    :op3 (s6v / 别具一格-01
        :ARG0 (s6i / 图案
            :ARG1-of (s6w / 设计-01
                :aspect performance))
        :mod (s6l / 也)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c / 出产-01
        :ARG1 (s7g / 金币
            :quant 10万
            :unit (s7u / 枚)
            :mod (s7m / 超过))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 s7g
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7d / 程度
            :mod (s7f / 流通-01
                :ARG0 s7g
                :aspect habitual))
        :degree (s7z / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :ARG0 (s8d / 地区
                :mod (s8m / 部分)
                :part-of (s8w / 西岸
                    :mod (s8c / country
                        :name (s8n / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :polarity -
            :aspect state)
        :op2 (s8s / 使用-01
            :ARG0 s8d
            :ARG1 (s8e / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :aspect state))
    :ARG2 (s8c2 / and
        :op1 (s8t / 不同-01
            :ARG0 (s8q / 情况
                :mod (s8o / 东部))
            :degree (s8x / 截然)
            :aspect state)
        :op2 (s8r / 难得一见-01
            :ARG0 (s8g2 / 金币
                :quant 3
                :unit (s8u / 美元))
            :place (s8p / 中
                :op1 (s8k / 交易
                    :mod (s8l / 商品)
                    :place s8o))
            :mod (s8h / 基本上)
            :mod (s8i / 特别)
            :temporal (s8f / 后
                :op1 (s8v / 陷入-01
                    :ARG0 (s8jj / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :op3 (s8c3 / 出现-01
            :ARG1 (s8cl / 流通-01
                :ARG0 s8g2
                :mod (s8dm / 大范围)
                :aspect process)
            :polarity -
            :temporal (s8ci / 后
                :op1 (s8ct / 此))
            :mod (s8zz / 再也)
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9g / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9c / 国会)
        :ARG1 (s9s / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9g
                :aspect process)
            :aspect state)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG0 (s10c / 硬币
                :mod (s10z / 这)
                :unit (s10u / 种))
            :ARG1 (s10v / 版本
                :quant (s10d / 多)
                :unit (s10u2 / 种)
                :mod (s10n / 年份))
            :aspect state)
        :op2 (s10i / include-91
            :ARG1 (s10v2 / 版本
                :quant (s10m / 许多))
            :ARG2 s10v)
        :op3 (s10s / 少-01
            :ARG0 (s10l / 铸造量
                :possessor s10v2)
            :degree (s10h / 很)
            :mod (s10du / 都)
            :aspect state))
    :ARG2 (s10a2 / and
        :op1 (s10r / 罕见-01
            :ARG0 (s10p / 品种
                :ARG1-of (s10k / 打造-01
                    :ARG0 (s10o / government-organization
                        :name (s10n2 / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10t / date-entity :year 1870)
                    :aspect performance)
                :ARG1-of (s10x / identity-91
                    :ARG2 (s10pr / product
                        :name (s10n3 / name :op1 "1870-S" :op2 "版"))))
            :degree (s10g / 最为)
            :aspect state)
        :op2 (s10q / 确认-01
            :ARG1 (s10w / 存在-01
                :ARG1 (s10y / 硬币
                    :quant 1
                    :unit (s10u3 / 枚)
                    :mod (s10j / 仅有))
                :aspect state)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s1t)
               (s1t :overlap s1a)
               (s1a :before s1d)
               (document-creation-time :before s1j)
               (s1j :overlap s1s)
               (document-creation-time :overlap s2k)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2x)
               (document-creation-time :before s3t)
               (s3t :overlap s3a)
               (s3a :after s3f)
               (s3f :after s3u)
               (s3u :overlap s3g)
               (document-creation-time :before s4h)
               (s4h :overlap s4p)
               (s4p :after s4a)
               (s4a :after s4i)
               (document-creation-time :overlap s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5m)
               (document-creation-time :before s6t)
               (s6t :overlap s6s)
               (s6s :overlap s6e)
               (s6t :after s6q)
               (s6t :overlap s6o)
               (s6t :overlap s6v)
               (document-creation-time :before s7y)
               (s7y :overlap s7c)
               (s7h :before s7t)
               (document-creation-time :overlap s7l)
               (document-creation-time :before s8j)
               (s8j :overlap s8s)
               (document-creation-time :before s8t)
               (document-creation-time :before s8f)
               (s8f :before s8v)
               (s8v :after s8bf)
               (s8f :overlap s8r)
               (s8ci :after s8f)
               (s8ci :overlap s8c3)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (s9t :before s9y)
               (s9y :overlap s9z)
               (document-creation-time :overlap s10e)
               (document-creation-time :overlap s10i)
               (document-creation-time :overlap s10s)
               (document-creation-time :before s10t)
               (s10t :overlap s10k)
               (document-creation-time :overlap s10r)
               (document-creation-time :overlap s10q))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1a)
            (author :full-affirmative s1z)
            (author :full-affirmative s1s)
            (author :full-affirmative s2k)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s2x)
            (author :full-affirmative s2o)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3u)
            (author :full-affirmative s3b2)
            (author :full-affirmative s3g)
            (author :full-affirmative s4p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4i)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5m)
            (author :full-affirmative s6t)
            (author :full-affirmative s6q)
            (author :full-affirmative s6r)
            (author :full-affirmative s6e)
            (author :full-affirmative s6o)
            (author :full-affirmative s6c)
            (author :full-affirmative s6v)
            (author :full-affirmative s6w)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-negative s8j)
            (author :full-affirmative s8s)
            (author :full-affirmative s8t)
            (author :full-affirmative s8r)
            (author :full-affirmative s8v)
            (author :full-affirmative s8bf)
            (author :full-negative s8c3)
            (author :full-affirmative s8cl)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10i)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10k)
            (author :full-affirmative s10q)
            (author :full-affirmative s10w))
    :coref ((s1g2 :same-entity s2c)
            (s1g2 :same-entity s4g)
            (s4g :same-entity s5g)
            (s1p :same-entity s6p)
            (s1g2 :same-entity s9g)
            (s2c :same-entity s10c)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (12 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92 ... (19 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91; identity-91 :ARG2 女神; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; and :op2 identity-91; identity-91; identity-91 :ARG1 硬币; identity-91 :ARG2 and; and :op1 年份; and :op2 面值; identity-91 :place 背面 ... (9 more)
  you have, the gold does not: 头像 :possessor 女神; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; and :op2 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 and; and :op1 面值; and :op2 年份; have-91 :place 中间; 中间 :op1 背面; have-91 :aspect state; and :op3 have-91 ... (6 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 发行-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01; 分币 :mod 不得人心; 不得人心 ... (4 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 发行-01 :aspect process; 授权-01 :temporal date-entity; 授权-01 :purpose 需要-04; 需要-04; 需要-04 :polarity -; 需要-04 :ARG0 人们; 需要-04 :ARG1 使用-01; 使用-01 :ARG0 人们; 不得人心-01 :ARG0 分币; 不得人心-01 ... (10 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 发行-01 :aspect process; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年; 通过-01 :mod 又; 又 ... (1 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量; 方便-01 :aspect habitual
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-01; 方便-01 :ARG0 金币; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :manner 大量; 方便-01 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; and :op2 金币; exist-91 :ARG2 区别; 区别; 区别 :mod 显著 ... (13 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 确保-01 :ARG0 办法; 确保-01 :ARG1 显著-01; 显著-01; 显著-01 :ARG0 区别-01; 区别-01; 区别-01 :ARG0 新币; 区别-01 :ARG1 金币; 区别-01 :aspect state ... (18 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01; 流通-01 :part 程度
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 10万; 金币 :unit 枚; 金币 :mod 超过; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币 ... (1 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; 使用-01 :mod 只能; 只能; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state ... (24 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :quant 部分; 西岸 :part 地区; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :mod 东部; 东部; 不同-01 :degree 截然 ... (31 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect process
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; 版本 :mod 其中; 其中; but-91 :op2 and; 品种 :mod 罕见; 罕见; 罕见 :degree intensifier ... (13 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多; 多; 版本 :unit 种; 种; 存在-01 :aspect state; include-91 :ARG1 版本; include-91; include-91 :ARG2 版本; 少-01 :degree 很; 很 ... (24 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (author :full-affirmative identity-91(s2)); (金币(s1) :same-entity 硬币(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (38 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 设计-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :overlap 授权-01(s1)); (document-creation-time :before 间(s1)); (间(s1) :overlap 生产-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (刻有-01(s2) :overlap 头戴-01(s2)); (刻有-01(s2) :overlap have-91(s2)); (刻有-01(s2) :overlap have-91(s2)); (have-91(s2) :overlap 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (授权-01(s3) :after 需要-04(s3)); (需要-04(s3) :overlap 使用-01(s3)); (需要-04(s3) :overlap 购买-01(s3)); (使用-01(s3) :overlap 不得人心-01(s3)); (author :full-negative 需要-04(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative 不得人心-01(s3)) ... (62 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece; three-dollar-piece; 金币 :mod monetary-quantity ... (10 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92 ... (19 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值 ... (8 more)
  you have, the gold does not: 头像 :possessor 女神; 头戴-00 :ARG0 女神; 头戴-00; 头戴-00 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-00 :aspect state; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 have-91; have-91; have-91 :ARG1 硬币 ... (4 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 发行-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 人们; 需要-01 :ARG1 使用-01; 分币 :mod 不得人心 ... (4 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 发行-01 :aspect process; 授权-01 :temporal date-entity; 授权-01 :purpose 使用-01; 使用-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 不得人心-00 :ARG1 分币; 不得人心-00; 不得人心-00 :degree 很 ... (6 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 发行-01 :aspect process; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年 ... (1 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 购买-01 :manner 大量; 购买-01 :aspect activity; 方便-02 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; and :op2 金币; exist-91 :ARG2 区别; 区别; 区别 :mod 显著 ... (12 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG0 币; 币; 币 :mod 新; 新; 区别-01 :ARG1 金币; 区别-01 :mod 显著 ... (18 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01; 流通-01 :part 程度
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 10万; 金币 :unit 枚; 金币 :mod 超过; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币; 流通-01 :aspect habitual
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; country :part 西岸; 使用-01 :mod 只能; 只能; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state ... (24 more)
  you have, the gold does not: but-91 :ARG1 and; 西岸 :part 地区; 西岸 :mod country; 接受-01 :polarity -; 使用-01 :ARG0 地区; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :mod 东部; 东部; 不同-01 :degree 截然; 截然; 不同-01 :aspect state ... (30 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect process; 授权-01 :aspect state
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; and :op2 少-01; 少-01 :ARG1 铸造量; 版本 :mod 其中; 其中; but-91 :op2 and; and :op1 identity-91 ... (17 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多; 多; 版本 :unit 种; 种; 存在-01 :aspect state; and :op2 include-91; include-91; include-91 :ARG1 版本; include-91 :ARG2 版本; and :op3 少-01 ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (author :full-affirmative 方便-01(s5)); (root :partial-affirmative 购买-01(s5)) ... (36 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :before 设计-01(s1)); (document-creation-time :before 间(s1)); (间(s1) :overlap 生产-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :overlap have-91(s2)); (author :full-affirmative 头戴-00(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (发行-01(s3) :after 使用-01(s3)); (使用-01(s3) :overlap 购买-01(s3)); (author :full-affirmative 不得人心-00(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before 后(s4)); (后(s4) :overlap 通过-01(s4)); (通过-01(s4) :after 授权-01(s4)); (授权-01(s4) :after 发行-01(s4)); (author :full-affirmative 通过-01(s4)); (金币(s1) :same-entity 金币(s4)); (document-creation-time :overlap 认为-01(s5)); (认为-01(s5) :overlap 方便-02(s5)) ... (50 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / 装置
        :mod (s1m / 首款)
        :mod (s1x / 现实
            :mod (s1y / 增强))
        :possessor s1c
        :ARG1-of (s1i / identity-91
            :ARG2 (s1p / product
                :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1q / monetary-quantity
                :quant 3499
                :unit (s1u / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2e / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一)
            :place (s2x / 西岸
                :part-of (s2y / country
                    :name (s2n3 / name :op1 "美国")))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 搭载-01
        :ARG0 (s3m / 显示器
            :mod (s3q / 头戴))
        :ARG1 (s3d / and
            :op1 (s3s / 传感器
                :quant 5
                :unit (s3u / 个))
            :op2 (s3j / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3c / 配置-01
        :ARG1 (s3r / 荧幕
            :quant 1
            :unit (s3u3 / 面)
            :mod (s3g / 4K))
        :ARG2 (s3e / 眼睛
            :quant 2
            :unit (s3u4 / 个))
        :mod (s3h2 / 各)
        :aspect state)
    :op3 (s3h / have-91
        :ARG1 (s3k / 头盔)
        :ARG2 (s3r2 / 荧幕
            :quant 1
            :unit (s3u5 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3y / 眼部
                    :possessor (s3p / 用家))
                :aspect habitual))
        :place (s3f / 正面)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 同-01
        :ARG0 (s4k / 控制-01
            :ARG1 (s4h / 头盔)
            :instrument (s4i / and
                :op1 (s4e / 眼球)
                :op2 (s4d / 手部)
                :op3 (s4v / 语音))
            :aspect habitual)
        :ARG1 (s4r / 传闻
            :temporal (s4q / 早前))
        :aspect state)
    :op2 (s4l / 连线-01
        :ARG0 s4h
        :aspect habitual)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4m / product
            :name (s4n / name :op1 "Mac" :op2 "电脑")
            :possessor (s4c / company
                :name (s4n2 / name :op1 "苹果")))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5m / product
            :name (s5n / name :op1 "M2" :op2 "处理器")
            :possessor (s5c / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 (s5g / 公司)
        :ARG1 (s5j / 减少-01
            :ARG0 (s5r / product
                :name (s5n3 / name :op1 "R1" :op2 "处理器")
                :ARG1-of (s5y / 研发-01
                    :mod (s5x / 新)
                    :manner (s5w / 专门)
                    :aspect performance))
            :ARG1 (s5z / 不适
                :temporal (s5t / 时
                    :op1 (s5o / 操作-01
                        :ARG0 (s5u / 用家)
                        :aspect activity)))
            :aspect process)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6s / 上市-01
        :ARG0 (s6d / 显示器
            :mod (s6m / 头戴)
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6q / monetary-quantity
                    :quant 3499
                    :unit (s6u / 美元))))
        :temporal (s6i / 初
            :op1 (s6y / 明年))
        :place (s6p / country
            :name (s6n2 / name :op1 "美国"))
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7s / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7d / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7b / and
                    :op1 (s7v / 现实
                        :mod (s7w / 虚拟)
                        :ARG1-of (s7i / identity-91
                            :ARG2 (s7vr / VR)))
                    :op2 (s7x / 现实
                        :mod (s7y / 增强)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7ar / AR))))))
        :temporal (s7t / 目前)
        :aspect state)
    :op2 (s7c / consecutive
        :op1 (s7e / 售卖-01
            :ARG0 s7m
            :ARG1 (s7q / product
                :name (s7n3 / name :op1 "Quest" :op2 "Pro")
                :mod (s7g / 高端级)
                :possessor s7m
                :ARG1-of (s7h2 / have-value-91
                    :ARG2 (s7mq / monetary-quantity
                        :quant 1500
                        :unit (s7u / 美元))))
            :temporal (s7r / 时
                :op1 (s7l / 推出-01
                    :ARG1 s7q
                    :place (s7p / country
                        :name (s7n4 / name :op1 "美国"))
                    :mod (s7j / 刚)
                    :aspect performance))
            :aspect performance)
        :op2 (s7f / 降价-01
            :ARG1 s7q
            :goal (s7mq2 / monetary-quantity
                :quant 999
                :unit (s7u2 / 美元))
            :aspect performance))
    :op3 (s7d2 / 定价-01
        :ARG0 (s7pr / 产品
            :mod (s7ne / 最新)
            :unit (s7k2 / 款)
            :ARG1-of (s7i3 / identity-91
                :ARG2 (s7q3 / product
                    :name (s7n5 / name :op1 "Quest" :op2 "3")))
            :ARG0-of (s7ag / 针对-01
                :ARG1 (s7mk / 市场
                    :mod (s7pu / 普及))
                :aspect state))
        :ARG1 (s7mq3 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-01
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :ARG1-of (s8v / have-value-91
                :ARG2 (s8q / monetary-quantity
                    :quant 184
                    :unit (s8u / 美元)))
            :temporal (s8t / 当日))
        :temporal (s8b / 后
            :op1 (s8l / 推出-01
                :ARG1 (s8p / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8r / 报-01
        :ARG1 s8g
        :ARG2 (s8q2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8s / 收市
            :temporal (s8w / date-entity
                :weekday (s8x / 星期一)))
        :aspect performance)
    :op3 (s8f / 跌-01
        :ARG1 s8g
        :extent (s8e / percentage-entity :value 0.8)
        :mod (s8m / 较
            :op1 (s8y / 前一日))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (s9k / 科技)
            :example (s9e / and
                :op1 (s9m / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))))
        :ARG1 (s9c / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9d / 对话)
                :mod (s9r / 智能
                    :mod (s9q / 人工)))
            :aspect activity)
        :manner (s9l / 陆续)
        :aspect activity)
    :op2 (s9f / 发布-01
        :ARG0 (s9s / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9x / 产品
            :mod (s9y / 新)
            :mod (s9z / 相关))
        :place (s9h / 大会
            :mod (s9i / 开发商))
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10c / company
                :name (s10n / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :mod (s10w / 吋
                    :quant 15)
                :part-of (s10l / product
                    :name (s10n2 / name :op1 "MacBook" :op2 "Air")
                    :mod (s10x / 笔记本
                        :mod (s10y / 电脑))))
            :mod (s10z / 还)
            :mod (s10f / 首次)
            :aspect performance)
        :ARG2 (s10u / 更新-01
            :ARG1 (s10o / 操作系统
                :mod (s10p / 平台
                    :mod (s10q / 各个)))
            :mod (s10r / 年度)
            :aspect performance))
    :op2 (s10s / 同-01
        :ARG0 (s10m / product
            :name (s10n3 / name :op1 "MacBook" :op2 "Air")
            :mod (s10k / 新版))
        :ARG1 (s10g / product
            :name (s10n4 / name :op1 "Mac")
            :mod (s10h / 其他)
            :mod (s10i / 新)
            :ARG1-of (s10j / 发布-01
                :temporal (s10d / date-entity
                    :weekday (s10e / 星期一))
                :aspect performance))
        :aspect state)
    :op3 (s10re / 研发-01
        :ARG0 s10c
        :ARG1 (s10pr / 处理器
            :quant (s10al / 全部)
            :part-of s10m)
        :mod (s10zi / 自主)
        :substitute (s10ti / 提供-01
            :ARG0 (s10in / company
                :name (s10n5 / name :op1 "英特尔"))
            :ARG1 s10pr
            :aspect performance)
        :aspect performance)
    :op4 (s10fa / 下挫-01
        :ARG0 (s10gu / 股价
            :possessor s10in)
        :extent (s10pe / percentage-entity :value 4.6)
        :temporal (s10da / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (document-creation-time :before s2d)
               (s2d :overlap s2f)
               (document-creation-time :before s3b)
               (s3b :overlap s3c)
               (s3b :overlap s3h)
               (document-creation-time :overlap s4s)
               (s4s :overlap s4k)
               (s4k :overlap s4l)
               (s4k :overlap s4o)
               (document-creation-time :overlap s5p)
               (document-creation-time :before s5b)
               (s5b :overlap s5j)
               (s5j :overlap s5o)
               (document-creation-time :before s6z)
               (document-creation-time :after s6s)
               (document-creation-time :overlap s7z)
               (document-creation-time :before s7s)
               (document-creation-time :before s7e)
               (s7e :overlap s7l)
               (s7e :before s7f)
               (document-creation-time :overlap s7d2)
               (document-creation-time :before s8l)
               (s8l :before s8d)
               (s8d :before s8r)
               (s8r :overlap s8f)
               (document-creation-time :overlap s9t)
               (document-creation-time :before s9f)
               (document-creation-time :before s10t)
               (s10t :overlap s10u)
               (document-creation-time :before s10j)
               (document-creation-time :overlap s10s)
               (s10j :overlap s10re)
               (s10re :overlap s10fa))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s2f)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3h)
            (author :neutral-affirmative s3z)
            (author :full-affirmative s4s)
            (author :neutral-affirmative s4k)
            (author :full-affirmative s4l)
            (author :full-affirmative s4o)
            (author :full-affirmative s5p)
            (author :full-affirmative s5b)
            (author :neutral-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5o)
            (author :full-affirmative s6z)
            (author :full-affirmative s6s)
            (author :full-affirmative s7z)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d2)
            (author :full-affirmative s7ag)
            (author :full-affirmative s8d)
            (author :full-affirmative s8l)
            (author :full-affirmative s8r)
            (author :full-affirmative s8f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9c)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10u)
            (author :full-affirmative s10s)
            (author :full-affirmative s10j)
            (author :full-affirmative s10re)
            (author :full-affirmative s10ti)
            (author :full-affirmative s10fa))
    :coref ((s1c :same-entity s2c)
            (s1p :same-entity s2p)
            (s2p :same-entity s8p)
            (s3m :same-entity s3k)
            (s3k :same-entity s4h)
            (s4h :same-entity s5h)
            (s6d :same-entity s3m)
            (s5g :same-entity s5c)
            (s7m :same-entity s7q)))

Correction to the coref group: please use the following in place of the list above, since `s7q` is the headset and not Meta, and `s7m` should not be linked to it.

    :coref ((s1c :same-entity s2c)
            (s1p :same-entity s2p)
            (s2p :same-entity s8p)
            (s3k :same-entity s4h)
            (s4h :same-entity s5h)
            (s5c :same-entity s5g)
            (s7m :same-entity s10in))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / 装置
        :mod (s1o / 首款)
        :mod (s1x / 现实
            :mod (s1e / 增强))
        :possessor s1c
        :ARG1-of (s1i / identity-91
            :ARG2 (s1p / product
                :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro")))
        :ARG1-of (s1v / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1u / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2e / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一)
            :timezone (s2z / 时间
                :place (s2r / 西岸
                    :part-of (s2y / country
                        :name (s2n3 / name :op1 "美国"))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3t / 头戴))
        :ARG1 (s3e / and
            :op1 (s3f / 传感器
                :quant 5
                :unit (s3g / 个))
            :op2 (s3h / 镜头
                :quant 12
                :unit (s3i / 个)))
        :aspect state)
    :op2 (s3c / 配置-01
        :ARG1 (s3j / 荧幕
            :quant 1
            :unit (s3k / 面)
            :mod (s3l / 4K))
        :ARG2 (s3m / 眼睛
            :quant 2
            :unit (s3n / 个)
            :mod (s3o / 各))
        :aspect state)
    :op3 (s3p / have-91
        :ARG1 (s3q / 头盔)
        :ARG2 (s3r / 荧幕
            :quant 1
            :unit (s3s / 面)
            :ARG0-of (s3u / 展示-01
                :ARG1 (s3v / 眼部
                    :possessor (s3w / 用家))
                :aspect activity))
        :place (s3x / 正面)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 相同-01
        :ARG0 (s4w / and
            :op1 (s4t / 传闻
                :temporal (s4e / 早前))
            :op2 (s4c / 控制-01
                :ARG1 (s4h / 头盔)
                :instrument (s4i / and
                    :op1 (s4j / 眼球)
                    :op2 (s4k / 手部)
                    :op3 (s4l / 语音))
                :aspect state))
        :aspect state)
    :op2 (s4m / 连线-01
        :ARG0 s4h
        :aspect activity)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4p / product
            :name (s4n / name :op1 "Mac" :op2 "电脑")
            :possessor (s4q / company
                :name (s4n2 / name :op1 "苹果")))
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5m / product
            :name (s5n / name :op1 "M2" :op2 "处理器")
            :possessor (s5c / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 (s5g / 公司)
        :ARG1 (s5r / 减少-01
            :ARG0 (s5q / product
                :name (s5n3 / name :op1 "R1" :op2 "处理器")
                :ARG1-of (s5y / 研发-01
                    :mod (s5z / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5u / 不适
                :possessor (s5v / 用家)
                :temporal (s5k / 时
                    :op1 (s5o / 操作-01
                        :ARG0 s5v
                        :aspect activity)))
            :aspect process)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6s / 上市-01
        :ARG0 (s6d / 显示器
            :mod (s6t / 头戴)
            :ARG1-of (s6v / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :quant 3499
                    :unit (s6u / 美元))))
        :temporal (s6i / 初
            :op1 (s6y / 明年))
        :place (s6k / country
            :name (s6n2 / name :op1 "美国"))
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7o / 收购-01
                :ARG1 (s7q / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7y / date-entity
                    :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7b / and
                    :op1 (s7c / 现实
                        :mod (s7e / 虚拟)
                        :mod (s7f / VR))
                    :op2 (s7g / 现实
                        :mod (s7i / 增强)
                        :mod (s7j / AR)))))
        :temporal (s7l / 目前)
        :aspect state)
    :op2 (s7s / 售卖-01
        :ARG1 (s7p / 头盔
            :mod (s7w / 级
                :mod (s7x / 高端))
            :possessor s7m
            :ARG1-of (s7z / identity-91
                :ARG2 (s7r / product
                    :name (s7n3 / name :op1 "Quest" :op2 "Pro")))
            :ARG1-of (s7v / have-value-91
                :ARG2 (s7m2 / monetary-quantity
                    :quant 1500
                    :unit (s7u / 美元))))
        :place (s7pl / country
            :name (s7n4 / name :op1 "美国"))
        :temporal (s7t / 时
            :op1 (s7e2 / 推出-01
                :ARG1 s7p
                :mod (s7g2 / 刚)
                :aspect performance))
        :aspect performance)
    :op3 (s7j2 / 降价-01
        :ARG1 s7p
        :goal (s7m3 / monetary-quantity
            :quant 999
            :unit (s7u2 / 美元))
        :temporal (s7h2 / 其后)
        :aspect performance)
    :op4 (s7f2 / 定价-01
        :ARG0 (s7q2 / 产品
            :ARG0-of (s7z2 / 针对-01
                :ARG1 (s7k2 / 市场
                    :mod (s7p2 / 普及))
                :aspect state)
            :mod (s7x2 / 最新)
            :mod (s7k3 / 款)
            :ARG1-of (s7i2 / identity-91
                :ARG2 (s7r2 / product
                    :name (s7n5 / name :op1 "Quest" :op2 "3"))))
        :ARG1 (s7m4 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8f / 下跌-01
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :ARG1-of (s8v / have-value-91
                :ARG2 (s8m / monetary-quantity
                    :quant 184
                    :unit (s8u / 美元)))
            :temporal (s8e / 当日))
        :temporal (s8k / 后
            :op1 (s8t / 推出-01
                :ARG1 (s8p / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG0 s8g
        :ARG1 (s8m2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8s / 收市
            :temporal (s8d / date-entity
                :weekday (s8w / 星期一)))
        :aspect performance)
    :op3 (s8z / 跌-01
        :ARG0 s8g
        :ARG1 (s8r / percentage-entity
            :value 0.8)
        :ARG2 (s8y / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (s9k / 科技)
            :example (s9e / and
                :op1 (s9m / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))))
        :ARG1 (s9c / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9d / 对话)
                :mod (s9i / 智能
                    :mod (s9r / 人工))))
        :mod (s9l / 陆续)
        :aspect activity)
    :op2 (s9f / 发布-01
        :polarity -
        :ARG0 (s9s / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9x / 产品
            :mod (s9y / 相关)
            :mod (s9z / 新))
        :place (s9h / 大会
            :mod (s9o / 开发商))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10u / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10c / company
                :name (s10n3 / name :op1 "苹果"))
            :ARG1 (s10b / 版本
                :quant 15
                :unit (s10d / 吋)
                :part-of (s10e / 电脑
                    :mod (s10f / 个人)
                    :mod (s10g / 笔记本)
                    :mod (s10h / 型
                        :mod (s10i / 轻薄))
                    :ARG1-of (s10j / identity-91
                        :ARG2 (s10p / product
                            :name (s10n4 / name :op1 "MacBook" :op2 "Air")))))
            :mod (s10m1 / 还)
            :mod (s10m2 / 首次)
            :aspect performance)
        :ARG2 (s10k / 更新-01
            :ARG1 (s10l / 操作系统
                :mod (s10m3 / 各个)
                :mod (s10m4 / 平台))
            :mod (s10m5 / 年度)
            :aspect performance))
    :op2 (s10s / 同-01
        :ARG0 (s10n / product
            :name (s10n5 / name :op1 "MacBook" :op2 "Air")
            :mod (s10m6 / 新版))
        :ARG1 (s10q / 产品
            :mod (s10m7 / 其他)
            :mod (s10r / product
                :name (s10n6 / name :op1 "Mac"))
            :ARG1-of (s10f2 / 发布-01
                :temporal (s10w / date-entity
                    :weekday (s10w2 / 星期一))
                :mod (s10m8 / 新)
                :aspect performance))
        :aspect state)
    :op3 (s10v / 研发-01
        :ARG0 s10c
        :ARG1 (s10x / 处理器
            :mod (s10m9 / 全部)
            :part-of s10n)
        :mod (s10m10 / 自主)
        :substitute (s10y / instead-of-91
            :ARG1 s10v
            :ARG2 (s10z / 提供-01
                :ARG0 (s10i2 / company
                    :name (s10n7 / name :op1 "英特尔")
                    :ARG1-of (s10j2 / identity-91
                        :ARG2 (s10k2 / 制造商
                            :mod (s10m11 / 处理器))))
                :ARG1 s10x
                :aspect performance))
        :aspect performance)
    :op4 (s10d2 / 下挫-01
        :ARG0 (s10g2 / 股价
            :possessor s10i2
            :temporal (s10e2 / 当日))
        :ARG1 (s10r2 / percentage-entity
            :value 4.6)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (document-creation-time :before s2d)
               (s2d :overlap s2f)
               (document-creation-time :overlap s3b)
               (s3b :overlap s3c)
               (s3b :overlap s3p)
               (s3p :overlap s3u)
               (document-creation-time :overlap s4c)
               (s4c :overlap s4s)
               (s4c :overlap s4m)
               (s4c :overlap s4o)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5p)
               (document-creation-time :before s5b)
               (s5b :overlap s5r)
               (s5r :overlap s5o)
               (s5o :overlap s5k)
               (document-creation-time :before s6z)
               (document-creation-time :after s6s)
               (document-creation-time :after s6i)
               (document-creation-time :overlap s7l)
               (document-creation-time :overlap s7d)
               (document-creation-time :before s7y)
               (s7y :overlap s7o)
               (document-creation-time :before s7s)
               (s7s :overlap s7e2)
               (s7s :overlap s7t)
               (s7s :before s7j2)
               (s7j2 :overlap s7h2)
               (document-creation-time :before s7f2)
               (document-creation-time :before s8t)
               (s8t :before s8f)
               (s8t :overlap s8k)
               (s8f :overlap s8e)
               (document-creation-time :before s8d)
               (s8d :overlap s8s)
               (s8d :overlap s8b)
               (s8b :overlap s8z)
               (s8z :overlap s8y)
               (document-creation-time :before s9t)
               (document-creation-time :before s9f)
               (document-creation-time :before s10t)
               (s10t :overlap s10k)
               (document-creation-time :before s10w)
               (s10w :overlap s10f2)
               (s10f2 :overlap s10s)
               (s10t :overlap s10v)
               (s10v :overlap s10z)
               (document-creation-time :before s10e2)
               (s10e2 :overlap s10d2))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s2f)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3p)
            (author :neutral-affirmative s3u)
            (author :full-affirmative s4s)
            (author :neutral-affirmative s4c)
            (author :neutral-affirmative s4m)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5p)
            (author :full-affirmative s5y)
            (author :full-affirmative s5b)
            (author :neutral-affirmative s5r)
            (author :full-affirmative s5o)
            (author :full-affirmative s6z)
            (author :full-affirmative s6s)
            (author :full-affirmative s7d)
            (author :full-affirmative s7o)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e2)
            (author :full-affirmative s7j2)
            (author :full-affirmative s7f2)
            (author :full-affirmative s7z2)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8b)
            (author :full-affirmative s8z)
            (author :full-affirmative s9t)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10k)
            (author :full-affirmative s10s)
            (author :full-affirmative s10f2)
            (author :full-affirmative s10v)
            (author :full-affirmative s10z)
            (author :full-affirmative s10d2))
    :coref ((s1c :same-entity s2c)
            (s1d :same-entity s2p)
            (s2p :same-entity s8p)
            (s5c :same-entity s5g)
            (s3d :same-entity s6d)
            (s3q :same-entity s4h)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实
  you have, the gold does not: 装置 :mod 现实; 现实 :mod 增强; 装置 :possessor company
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :place 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG2 眼睛; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect habitual; have-91 :place 正面
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01; 相同-01 :ARG1 传闻; 传闻 :mod 早前; 相同-01 :aspect state; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; 控制-01 :aspect state; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product ... (5 more)
  you have, the gold does not: and :op1 同-01; 同-01; 同-01 :ARG0 控制-01; 控制-01 :instrument and; 控制-01 :aspect habitual; 同-01 :ARG1 传闻; 传闻 :temporal 早前; 同-01 :aspect state; and :op2 连线-01; 连线-01 :ARG0 头盔; 连线-01 :aspect habitual; and :op3 操作-01; 操作-01 :ARG0 头盔; 操作-01 :aspect habitual
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 减少-01 :aspect state; 表示-01 :aspect state
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 product; product :possessor company; 研发-01 :ARG1 product; 研发-01; 研发-01 :mod 新; 研发-01 :manner 专门; 研发-01 :aspect performance; 操作-01 :aspect activity; 减少-01 :aspect process; 表示-01 :aspect performance
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 上市-01 :aspect performance; 指-02 :aspect state
  you have, the gold does not: 上市-01 :aspect process; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; name :op1 "VR"; identity-91 :ARG2 product; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 售卖-01 :ARG1 头盔; 头盔; 头盔 :mod name; 头盔 :mod 高端; 高端; 头盔 :mod 级 ... (32 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; identity-91 :ARG2 VR; VR; identity-91 :ARG2 AR; AR; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01; 售卖-01 :ARG1 product; product :mod 高端级; 高端级 ... (34 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :ARG0 股价; 跌-01 :ARG1 percentage-entity; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (3 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; have-value-91 :ARG1 高位; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG2 monetary-quantity ... (14 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; and; 竞逐-01 :aspect activity; 投入-01 :manner 陆续; 投入-01 :aspect activity; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 电脑 :mod 笔记本; 笔记本 :mod 个人; 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 推出-01 :condition 除开-01; 除开-01 ... (35 more)
  you have, the gold does not: and :op1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 版本 :mod 吋; 吋 :quant 15; product :part 版本; product :mod 笔记本; 笔记本 :mod 电脑; 推出-01 :mod 还; 还; 推出-01 :mod 首次; subtract-91 :ARG2 更新-01; 更新-01 :ARG1 操作系统 ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative 搭载-01(s3)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :neutral-affirmative 连线-01(s4)); (author :neutral-affirmative 操作-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)); (售卖-01(s7) :after 定价-01(s7)) ... (24 more)
  you have, the gold does not: (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (document-creation-time :before 搭载-01(s3)); (author :neutral-affirmative 展示-01(s3)); (显示器(s3) :same-entity 头盔(s3)); (document-creation-time :overlap 同-01(s4)); (同-01(s4) :overlap 控制-01(s4)); (控制-01(s4) :overlap 操作-01(s4)); (author :full-affirmative 同-01(s4)); (author :neutral-affirmative 控制-01(s4)); (author :full-affirmative 连线-01(s4)); (author :full-affirmative 操作-01(s4)); (头盔(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (减少-01(s5) :overlap 操作-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (头盔(s4) :same-entity 头盔(s5)); (公司(s5) :same-entity company(s5)); (company(s5) :same-entity 公司(s5)); (document-creation-time :after 上市-01(s6)); (显示器(s6) :same-entity 显示器(s3)); (document-creation-time :overlap 主导-01(s7)) ... (23 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实
  you have, the gold does not: 装置 :mod 现实; 现实 :mod 增强; 装置 :possessor company
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :place 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :mod 各; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect activity; have-91 :place 正面
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 传闻 :mod 早前; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and :op1 连线-01; 连线-01 :ARG1 product; 连线-01 :aspect state; and :op2 操作-01; 操作-01 :instrument s4x17; s4x17; 操作-01 :aspect state
  you have, the gold does not: 相同-01 :ARG0 and; and :op1 传闻; 传闻 :temporal 早前; 控制-01 :instrument and; and :op2 连线-01; 连线-01 :ARG0 头盔; 连线-01 :aspect activity; and :op3 操作-01; 操作-01 :ARG0 头盔; 操作-01 :aspect activity
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 减少-01 :aspect state; 表示-01 :aspect state
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 product; product :possessor company; 研发-01 :ARG1 product; 研发-01; 研发-01 :mod 专门; 研发-01 :mod 新; 研发-01 :aspect performance; 不适 :possessor 用家; 操作-01 :aspect activity; 减少-01 :aspect process; 表示-01 :aspect performance
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 上市-01 :aspect performance; 指-02 :aspect state
  you have, the gold does not: 上市-01 :aspect process; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; 售卖-01 :ARG0 company; 头盔 :mod name; 头盔 :mod 高端; name; 售卖-01 :value money-quantity; money-quantity ... (23 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 主导-01 :aspect state; 级 :mod 高端; 头盔 :possessor company; identity-91 :ARG1 头盔; have-value-91 :ARG1 头盔; have-value-91; have-value-91 :ARG2 monetary-quantity ... (26 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元; 收市 :weekday 星期一 ... (2 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; have-value-91 :ARG1 高位; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG0 股价 ... (11 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; and; 投入-01 :aspect activity; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统; 系统 :mod 操作 ... (23 more)
  you have, the gold does not: and :op1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 电脑 :part 版本; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄; identity-91 :ARG1 电脑; identity-91; identity-91 :ARG2 product; 推出-01 :mod 还 ... (37 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative 搭载-01(s3)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)); (document-creation-time :before 收购-01(s7)) ... (21 more)
  you have, the gold does not: (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (装置(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (have-91(s3) :overlap 展示-01(s3)); (author :neutral-affirmative 展示-01(s3)); (document-creation-time :overlap 控制-01(s4)); (控制-01(s4) :overlap 相同-01(s4)); (控制-01(s4) :overlap 操作-01(s4)); (document-creation-time :overlap 早前(s4)); (author :neutral-affirmative 控制-01(s4)); (头盔(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (减少-01(s5) :overlap 操作-01(s5)); (操作-01(s5) :overlap 时(s5)); (author :full-affirmative 研发-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s5) :same-entity 公司(s5)); (document-creation-time :after 上市-01(s6)); (document-creation-time :after 初(s6)); (显示器(s3) :same-entity 显示器(s6)); (document-creation-time :overlap 目前(s7)); (document-creation-time :overlap 主导-01(s7)); (document-creation-time :before date-entity(s7)) ... (30 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :temporal (s1d / date-entity :year 2023 :month 2)
    :ARG0 (s1g / 政府
        :possessor (s1c / country :name (s1n / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1m / 中央)
        :ord (s1o / ordinal-entity :value 1)
        :mod (s1d2 / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1z / 振兴-01
                    :ARG1 (s1x / 乡村)
                    :aspect process))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :ARG1 (s1y / 整治-01
                :ARG1 (s1p / 问题
                    :mod (s1l / 彩礼
                        :mod (s1k / 天价)
                        :place (s1v / 农村)))
                :aspect process)
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :temporal (s2q / 前 :op1 (s2t / 此))
    :mod (s2a / 也)
    :ARG0 (s2g / 政府
        :mod (s2d / 地方)
        :quant (s2b / 部分))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2s / 收取-01
                :ARG1 (s2c / 彩礼 :mod (s2k / 天价))
                :aspect process)
            :aspect performance)
        :ARG0-of (s2y / 要求-02
            :ARG2 (s2m / 摒弃-01
                :ARG1 (s2x / 习俗
                    :mod (s2z / 这)
                    :unit (s2u / 种)
                    :mod (s2l / 落后))
                :aspect process)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3j / 记者
        :ARG3-of (s3o / have-org-role-92
            :ARG2 (s3w / newspaper :name (s3n / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3y / person :refer-person 2nd :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG1 (s3q / 情况
            :mod (s3s / 实际)
            :topic (s3c / 彩礼
                :place (s3k / country :name (s3m / name :op1 "中国"))))
        :aspect process)
    :medium (s3z / 专题
        :mod (s3a / 本期)
        :mod (s3b / 新闻))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4h / have-91
    :ARG1 (s4x / 习俗
        :quant 1
        :unit (s4u / 种)
        :topic (s4g / 给予-01
            :ARG0 (s4a / 新郎)
            :ARG1 (s4o / or
                :op1 (s4c / 财产 :quant (s4q / 一部分))
                :op2 (s4j / 首饰))
            :ARG2 (s4b / 新娘)
            :temporal (s4t / 时
                :op1 (s4m / 结婚-01
                    :ARG0 (s4v / 男女)
                    :aspect habitual))
            :purpose (s4z / 作为-02
                :ARG0 s4o
                :ARG1 (s4p / 聘礼
                    :mod (s4k / 结婚-01 :aspect state))
                :aspect state)
            :aspect habitual)
        :ARG1-of (s4r / 称为-01
            :ARG2 (s4e / thing :name (s4n / name :op1 "彩礼"))
            :aspect state))
    :place (s4y / 民间
        :place (s4l / country :name (s4w / name :op1 "中国")))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5f / 夫妻
        :quant 2
        :unit (s5r / 人))
    :temporal (s5h / 后 :op1 (s5i / 婚))
    :mod (s5t / 通常)
    :purpose (s5y / 用于-01
        :ARG1 s5c
        :ARG2 (s5g / 购置-01
            :ARG1 (s5o / or
                :op1 (s5a / 家具)
                :op2 (s5b / 用品 :mod (s5s / 生活)))
            :aspect habitual)
        :aspect habitual)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :polarity -
        :ARG0 (s6c / 彩礼
            :place (s6d / 地区 :mod (s6b / 不同)))
        :mod (s6t / 通常)
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6f / 女方)
        :ARG1 (s6m / 金额)
        :temporal (s6q / 前 :op1 (s6k / 结婚-01 :aspect habitual))
        :mod (s6e / 也)
        :manner (s6v / 视-01
            :ARG0 s6f
            :ARG1 (s6x / 条件 :possessor (s6n / 男方))
            :aspect habitual)
        :aspect habitual)
    :op3 (s6g / 出现-01
        :ARG0 (s6r / 地区
            :quant (s6u / 大部分)
            :part-of (s6w / country :name (s6o / name :op1 "中国")))
        :ARG1 (s6h / 习俗
            :mod (s6z / 这)
            :unit (s6l / 种))
        :mod (s6p / 均)
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG2 (s7d / 导致-01
        :ARG0 (s7a / and
            :op1 (s7e / 出现-01
                :ARG0 (s7c / country :name (s7n / name :op1 "中国"))
                :ARG1 (s7x / 现象
                    :mod (s7w / 萎缩-01
                        :ARG0 (s7p / 人口)
                        :aspect process))
                :aspect state)
            :op2 (s7j / 均匀-01
                :polarity -
                :ARG0 (s7r / 比例 :mod (s7m / 男女))
                :aspect state))
        :ARG1 (s7k / 困难-01
            :ARG0 (s7g / 结婚-01
                :place s7c
                :aspect habitual)
            :degree (s7z / 极为)
            :aspect state)
        :temporal (s7t / 来 :op1 (s7y / 近年))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况 :mod (s8z / 这些))
        :ARG2 (s8f / 飙升-01
            :ARG0 (s8x / 费用 :mod (s8l / 彩礼))
            :aspect process)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8v / 平均)
            :place (s8r / 地区 :quant (s8b / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 140000
            :unit (s8y / 元)
            :ARG0-of (s8j / 惊人-01 :aspect state))
        :aspect performance)
    :op3 (s8e / 出现-01
        :ARG1 (s8k / 情况
            :topic (s8h / and
                :op1 (s8g / 要求-02
                    :ARG0 (s8n / 家属 :possessor (s8o / 女方))
                    :ARG1 (s8w / 男方)
                    :ARG2 (s8s / 给予-01
                        :ARG0 s8w
                        :ARG1 (s8t / 钱
                            :mod (s8u / 彩礼)
                            :quant 500000
                            :unit (s8i / 元)
                            :mod (s8a1 / 至少))
                        :aspect process)
                    :aspect performance)
                :op2 (s8b1 / 拒绝-01
                    :ARG0 s8n
                    :ARG1 (s8c1 / 结婚-01
                        :ARG0 (s8d1 / 双方 :mod (s8e1 / 男女))
                        :aspect process)
                    :condition (s8f1 / 否则)
                    :aspect performance)))
        :mod (s8g1 / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府
            :possessor (s9c / country :name (s9n / name :op1 "中国")))
        :ARG1 (s9l / 彩礼)
        :ARG2 (s9x / 陋习)
        :aspect state)
    :op2 (s9k / 治理-02
        :ARG0 s9g
        :ARG1 s9l
        :mod (s9b / 便)
        :manner (s9z / 逐步)
        :ARG1-of (s9s / 开始-01
            :temporal (s9h / 后
                :op1 (s9j / 进入-01
                    :ARG1 (s9d / date-entity :year 2000)
                    :aspect performance))
            :aspect performance)
        :aspect process)
    :op3 (s9f / 发布-01
        :temporal (s9d2 / date-entity :year 2023 :month 2)
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9m / 中央)
            :ord (s9o / ordinal-entity :value 1)
            :mod (s9d3 / date-entity :year 2023)
            :ARG0-of (s9t / 提及-01
                :mod (s9e / 就)
                :ARG1 (s9y / 整治-01
                    :ARG1 (s9p / 问题
                        :mod (s9q / 彩礼
                            :mod (s9r / 天价)
                            :place (s9u / 农村)))
                    :aspect process)
                :aspect performance))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 健全-01
        :ARG1 (s10c / 体系
            :mod (s10d / 治理-02
                :ARG1 (s10e / 乡村)
                :aspect process)
            :ARG1-of (s10f / 领导-01
                :ARG0 (s10g / 党组织)
                :aspect state))
        :aspect process)
    :op2 (s10h / 加强-01
        :ARG1 (s10i / 建设-01
            :ARG1 (s10j / 文明
                :mod (s10k / 精神)
                :place (s10l / 农村))
            :aspect process)
        :aspect process)
    :op3 (s10m / 带头-01
        :ARG0 (s10n / and
            :op1 (s10o / 党员)
            :op2 (s10p / 干部))
        :ARG1 (s10q / 示范-01
            :ARG0 s10n
            :aspect process)
        :aspect process)
    :op4 (s10r / 开展-01
        :ARG0 s10n
        :manner (s10s / 扎实)
        :ARG1 (s10t / 治理-02
            :mod (s10u / 专项)
            :ARG1 (s10v / 问题
                :mod (s10w / 突出)
                :place (s10x / 领域
                    :mod (s10y / 重点)
                    :example (s10z / and
                        :op1 (s10a2 / 彩礼 :mod (s10b2 / 高价))
                        :op2 (s10c2 / 大操大办))))
            :aspect process)
        :aspect process)
    :op5 (s10d2 / 推进-01
        :ARG1 (s10e2 / 改革-01
            :ARG1 (s10f2 / 习俗
                :mod (s10g2 / 丧葬)
                :place (s10h2 / 农村))
            :aspect process)
        :aspect process)
    :ARG1-of (s10i2 / have-source-91
        :ARG2 (s10j2 / 意见
            :possessor (s10k2 / government-organization
                :name (s10l2 / name :op1 "中共" :op2 "中央" :op3 "国务院"))
            :topic (s10m2 / 工作
                :mod (s10n2 / 重点)
                :mod (s10o2 / 推进-01
                    :ARG1 (s10p2 / 振兴-01
                        :ARG1 (s10q2 / 乡村)
                        :aspect process)
                    :manner (s10r2 / 全面)
                    :aspect process)
                :temporal (s10s2 / date-entity :year 2023)))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 发布-01
        :ARG0 (s11c / 政府 :mod (s11d / 地方))
        :ARG1 (s11e / 文件)
        :temporal (s11f / 前 :op1 (s11g / 此))
        :mod (s11h / 也)
        :aspect performance)
    :op2 (s11i / 举行-01
        :ARG0 s11c
        :ARG1 (s11j / 活动 :mod (s11k / 相关))
        :aspect performance)
    :op3 (s11l / 禁止-01
        :ARG0 s11c
        :ARG1 (s11m / 收取-01
            :ARG0 (s11n / 女方)
            :ARG1 (s11o / 彩礼 :mod (s11p / 天价))
            :aspect process)
        :aspect performance)
    :op4 (s11q / 举办-01
        :ARG0 s11c
        :ARG1 (s11r / 婚礼 :mod (s11s / 集体))
        :place (s11t / 体育馆)
        :aspect performance)
    :op5 (s11u / 要求-02
        :ARG0 s11c
        :ARG1 s11n
        :ARG2 (s11v / 签署-01
            :ARG0 s11n
            :ARG1 (s11w / 承诺书 :mod (s11x / 公开))
            :purpose (s11y / 抵制-01
                :ARG1 (s11z / 彩礼 :mod (s11a2 / 天价))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG2 (s12a / and
        :op1 (s12c / 得到-01
            :polarity -
            :ARG0 (s12d / 举措
                :mod (s12e / 这)
                :quant 1)
            :ARG1 (s12f / 肯定-01 :aspect state)
            :aspect performance)
        :op2 (s12g / 回复-03
            :ARG0 (s12h / 网民 :quant (s12i / 大部分))
            :place (s12j / 下方
                :op1 (s12k / 留言 :mod (s12l / 相关)))
            :aspect performance)
        :op3 (s12m / 认为-01
            :ARG0 s12h
            :ARG1 (s12n / and
                :op1 (s12o / identity-91
                    :ARG1 s12d
                    :ARG2 (s12p / 本末倒置)
                    :aspect state)
                :op2 (s12q / 管理-01
                    :ARG1 (s12r / 思想
                        :mod (s12s / 重男轻女)
                        :ARG1-of (s12t / 存在-01
                            :ARG0 (s12u / 民众)
                            :aspect state))
                    :mod (s12v / 先)
                    :aspect process))
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1t)
               (s1q :overlap s1z)
               (s1t :after s1y)
               (document-creation-time :before s2f)
               (s1f :before s2f)
               (s2f :overlap s2q)
               (s2f :overlap s2j)
               (s2f :overlap s2y)
               (s2j :overlap s2s)
               (s2y :after s2m)
               (document-creation-time :overlap s3d)
               (s3d :overlap s3l)
               (document-creation-time :overlap s4h)
               (s4h :overlap s4g)
               (s4h :overlap s4r)
               (s4g :overlap s4t)
               (s4t :overlap s4m)
               (s4g :overlap s4z)
               (s4z :overlap s4k)
               (document-creation-time :overlap s5j)
               (s5j :overlap s5h)
               (s5j :overlap s5y)
               (s5y :overlap s5g)
               (document-creation-time :overlap s6y)
               (document-creation-time :overlap s6j)
               (document-creation-time :overlap s6g)
               (s6j :overlap s6v)
               (s6j :overlap s6q)
               (s6j :after s6k)
               (document-creation-time :overlap s7d)
               (s7d :overlap s7e)
               (s7d :overlap s7j)
               (s7d :overlap s7k)
               (s7d :overlap s7t)
               (s7k :overlap s7g)
               (s7e :overlap s7w)
               (document-creation-time :overlap s8c)
               (s8c :overlap s8f)
               (document-creation-time :overlap s8d)
               (document-creation-time :overlap s8e)
               (s8e :overlap s8g)
               (s8g :after s8s)
               (s8g :after s8b1)
               (s8b1 :overlap s8c1)
               (document-creation-time :overlap s9v)
               (document-creation-time :overlap s9k)
               (document-creation-time :before s9j)
               (s9j :overlap s9d)
               (s9j :before s9s)
               (s9k :overlap s9s)
               (s9s :overlap s9h)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9f)
               (s9f :overlap s9t)
               (s9t :after s9y)
               (document-creation-time :overlap s10b)
               (s10b :overlap s10d)
               (s10b :overlap s10f)
               (s10b :overlap s10h)
               (s10h :overlap s10i)
               (s10b :overlap s10m)
               (s10m :overlap s10q)
               (s10b :overlap s10r)
               (s10r :overlap s10t)
               (s10b :overlap s10d2)
               (s10d2 :overlap s10e2)
               (s10b :overlap s10o2)
               (s10o2 :overlap s10p2)
               (document-creation-time :before s11b)
               (s1f :before s11b)
               (s11b :overlap s11f)
               (s11b :overlap s11i)
               (s11b :overlap s11l)
               (s11l :overlap s11m)
               (s11l :overlap s11q)
               (s11q :overlap s11u)
               (s11u :after s11v)
               (s11v :overlap s11y)
               (document-creation-time :before s12c)
               (s12c :overlap s12g)
               (s12g :overlap s12m)
               (s12m :overlap s12o)
               (s12m :overlap s12q)
               (s12q :overlap s12t))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1y)
            (author :full-affirmative s1z)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2y)
            (author :full-affirmative s2s)
            (author :full-affirmative s2m)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4h)
            (author :full-affirmative s4g)
            (author :full-affirmative s4m)
            (author :full-affirmative s4z)
            (author :full-affirmative s4k)
            (author :full-affirmative s4r)
            (author :full-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-negative s6y)
            (author :full-affirmative s6j)
            (author :full-affirmative s6v)
            (author :full-affirmative s6k)
            (author :full-affirmative s6g)
            (author :full-affirmative s7d)
            (author :full-affirmative s7e)
            (author :full-affirmative s7w)
            (author :full-negative s7j)
            (author :full-affirmative s7k)
            (author :full-affirmative s7g)
            (author :full-affirmative s8c)
            (author :full-affirmative s8f)
            (author :full-affirmative s8d)
            (author :full-affirmative s8j)
            (author :full-affirmative s8e)
            (author :full-affirmative s8g)
            (author :full-affirmative s8s)
            (author :full-affirmative s8b1)
            (author :full-affirmative s8c1)
            (author :full-affirmative s9v)
            (author :full-affirmative s9k)
            (author :full-affirmative s9s)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d)
            (author :full-affirmative s10f)
            (author :full-affirmative s10h)
            (author :full-affirmative s10i)
            (author :full-affirmative s10m)
            (author :full-affirmative s10q)
            (author :full-affirmative s10r)
            (author :full-affirmative s10t)
            (author :full-affirmative s10d2)
            (author :full-affirmative s10e2)
            (author :full-affirmative s10o2)
            (author :full-affirmative s10p2)
            (author :full-affirmative s11b)
            (author :full-affirmative s11i)
            (author :full-affirmative s11l)
            (author :full-affirmative s11m)
            (author :full-affirmative s11q)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-affirmative s11y)
            (author :full-negative s12c)
            (author :full-affirmative s12f)
            (author :full-affirmative s12g)
            (author :full-affirmative s12m)
            (author :full-affirmative s12o)
            (author :full-affirmative s12q)
            (author :full-affirmative s12t))
    :coref ((s1g :same-entity s9g)
            (s1f :same-event s9f)
            (s1w :same-entity s9w)
            (s4x :same-entity s6h)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / 政府
        :mod (s1c / country
            :name (s1n / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1z / 中央)
        :mod (s1y / 一号)
        :mod (s1d2 / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1v / 振兴-01
                    :ARG1 (s1x / 乡村)
                    :aspect process))
            :aspect performance)
        :ARG0-of (s1t2 / 提及-01
            :ARG1 (s1u / 整治-01
                :ARG1 (s1p / 问题
                    :mod (s1b / 彩礼
                        :mod (s1a / 天价))
                    :place (s1o / 农村))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2g / 政府
        :mod (s2d / 地方)
        :quant (s2e / 部分))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2s / 收取-01
                :ARG1 (s2b / 彩礼
                    :mod (s2a / 天价))
                :aspect process)
            :aspect performance)
        :ARG0-of (s2y / 要求-02
            :ARG2 (s2m / 摒弃-01
                :ARG1 (s2x / 习俗
                    :mod (s2z / 这)
                    :mod (s2l / 落后))
                :aspect process)
            :aspect performance))
    :temporal (s2t / 此前)
    :mod (s2k / 也)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-01
    :ARG0 (s3j / 记者
        :ARG3-of (s3o / have-org-role-92
            :ARG2 (s3n / newspaper
                :name (s3m / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3p / person
        :refer-person 2nd
        :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG0 s3p
        :ARG1 (s3q / 情况
            :mod (s3r / 实际)
            :topic (s3b / 彩礼
                :place (s3c / country
                    :name (s3cn / name :op1 "中国"))))
        :aspect process)
    :medium (s3z / 专题
        :mod (s3x / 新闻)
        :mod (s3y / 本期))
    :aspect activity)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :quant 1
            :unit (s4u / 种))
        :place (s4m / 民间
            :mod (s4c / country
                :name (s4cn / name :op1 "中国")))
        :aspect state)
    :op2 (s4g / 给予-01
        :ARG0 (s4n / 新郎)
        :ARG1 (s4o / and
            :op1 (s4p / 财产
                :quant (s4q / 一部分))
            :op2 (s4r / 首饰))
        :ARG2 (s4s / 新娘)
        :temporal (s4t / 时
            :op1 (s4j / 结婚-01
                :ARG0 (s4k / 男女)
                :aspect habitual))
        :purpose (s4z / 作为-02
            :ARG1 (s4y / 聘礼
                :mod (s4w / 结婚-01
                    :aspect state))
            :aspect process)
        :aspect habitual)
    :op3 (s4v / 称为-01
        :ARG1 s4x
        :ARG2 (s4b / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5b / 彩礼)
    :ARG2 (s5f / 夫妻
        :quant 2
        :unit (s5r / 人))
    :temporal (s5h / 后
        :op1 (s5m / 结婚-01
            :aspect performance))
    :mod (s5t / 通常)
    :purpose (s5y / 用于-01
        :ARG1 s5b
        :ARG2 (s5g / 购置-01
            :ARG1 (s5a / and
                :op1 (s5c / 家具)
                :op2 (s5d / 用品
                    :mod (s5e / 生活)))
            :aspect process)
        :aspect process)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6s / 同-01
        :polarity -
        :ARG0 (s6b / 彩礼
            :place (s6d / 地区
                :mod (s6e / 不同)))
        :mod (s6t / 通常)
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6n / 女方)
        :ARG1 (s6m / 金额)
        :manner (s6v / 视-01
            :ARG0 s6n
            :ARG1 (s6c / 条件
                :possessor (s6o / 男方))
            :aspect activity)
        :temporal (s6q / 前
            :op1 (s6k / 结婚-01
                :aspect state))
        :mod (s6y / 也)
        :aspect habitual)
    :op3 (s6c2 / 出现-01
        :ARG0 (s6r / 地区
            :quant (s6g / 大部分)
            :mod (s6z / country
                :name (s6zn / name :op1 "中国")))
        :ARG1 (s6x / 习俗
            :mod (s6h / 这))
        :mod (s6i / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG2 (s7d / 导致-01
        :ARG0 (s7a / and
            :op1 (s7e / 出现-01
                :ARG0 (s7c / country
                    :name (s7cn / name :op1 "中国"))
                :ARG1 (s7x / 现象
                    :mod (s7w / 萎缩-01
                        :ARG1 (s7p / 人口)
                        :aspect process))
                :aspect state)
            :op2 (s7j / 均匀-01
                :polarity -
                :ARG0 (s7r / 比例
                    :mod (s7m / 男女))
                :aspect state))
        :ARG1 (s7k / 困难-01
            :ARG0 (s7l / 结婚-01
                :place s7c
                :aspect process)
            :degree (s7g / 极为)
            :aspect state)
        :temporal (s7t / 来
            :op1 (s7y / 近年))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8z / 这些))
        :ARG2 (s8f / 飙升-01
            :ARG0 (s8g / 费用
                :mod (s8b / 彩礼))
            :aspect process)
        :aspect state)
    :op2 (s8d / 达到-01
        :ARG0 (s8e / 彩礼
            :mod (s8p / 平均)
            :place (s8r / 地区
                :quant (s8s / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 140000
            :unit (s8u / 元)
            :mod (s8v / 惊人))
        :aspect performance)
    :op3 (s8h / 出现-01
        :ARG1 (s8i / 情况
            :topic (s8j / and
                :op1 (s8k / 要求-02
                    :ARG0 (s8l / 家属
                        :possessor (s8n / 女方))
                    :ARG1 (s8o / 男方)
                    :ARG2 (s8w / 给予-01
                        :ARG0 s8o
                        :ARG1 (s8x / 钱
                            :mod (s8y / 彩礼)
                            :quant 500000
                            :unit (s8t / 元)
                            :mod (s8aa / 至少))
                        :aspect process)
                    :aspect performance)
                :op2 (s8ab / 拒绝-01
                    :ARG0 s8l
                    :ARG1 (s8ac / 结婚-01
                        :ARG0 (s8ad / 男女双方)
                        :aspect process)
                    :mod (s8ae / 否则)
                    :aspect performance)))
        :mod (s8af / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府
            :mod (s9c / country
                :name (s9cn / name :op1 "中国")))
        :ARG1 (s9b / 彩礼)
        :ARG2 (s9x / 陋习)
        :aspect state)
    :op2 (s9z / 治理-02
        :ARG0 s9g
        :ARG1 s9b
        :ARG1-of (s9k / 开始-01
            :aspect performance)
        :manner (s9m / 逐步)
        :temporal (s9h / 后
            :op1 (s9j / 进入-01
                :ARG1 (s9d / date-entity :year 2000)
                :aspect performance))
        :mod (s9n / 便)
        :aspect activity)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9y / 中央)
            :mod (s9o / 一号)
            :mod (s9q / date-entity :year 2023)
            :ARG0-of (s9t / 提及-01
                :ARG1 (s9u / 整治-01
                    :ARG1 (s9p / 问题
                        :mod (s9r / 彩礼
                            :mod (s9s / 天价))
                        :place (s9e / 农村))
                    :aspect process)
                :mod (s9i / 就)
                :aspect performance))
        :temporal (s9l / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 健全-01
        :ARG1 (s10c / 体系
            :mod (s10d / 治理-01
                :ARG1 (s10e / 乡村)
                :aspect process)
            :ARG1-of (s10f / 领导-01
                :ARG0 (s10g / 党组织)
                :aspect activity))
        :aspect process)
    :op2 (s10h / 加强-01
        :ARG1 (s10i / 建设-01
            :ARG1 (s10j / 文明
                :mod (s10k / 精神))
            :place (s10l / 农村)
            :aspect process)
        :aspect process)
    :op3 (s10m / 示范-01
        :ARG0 (s10n / and
            :op1 (s10o / 党员)
            :op2 (s10p / 干部))
        :manner (s10q / 带头)
        :aspect activity)
    :op4 (s10r / 开展-01
        :ARG0 s10n
        :ARG1 (s10s / 治理-02
            :ARG1 (s10t / 问题
                :mod (s10u / 突出)
                :place (s10v / 领域
                    :mod (s10w / 重点))
                :example (s10x / and
                    :op1 (s10y / 彩礼
                        :mod (s10z / 高价))
                    :op2 (s10aa / 大操大办)))
            :mod (s10ab / 专项)
            :aspect process)
        :manner (s10ac / 扎实)
        :aspect process)
    :op5 (s10ad / 推进-01
        :ARG1 (s10ae / 改革-01
            :ARG1 (s10af / 习俗
                :mod (s10ag / 丧葬)
                :mod (s10ah / 农村))
            :aspect process)
        :aspect process)
    :op6 (s10ai / 意见
        :possessor (s10aj / government-organization
            :name (s10ak / name :op1 "中共" :op2 "中央" :op3 "国务院"))
        :topic (s10al / 做好-01
            :ARG1 (s10am / 工作
                :mod (s10an / 重点)
                :topic (s10ao / 推进-01
                    :ARG1 (s10ap / 振兴-01
                        :ARG1 (s10aq / 乡村)
                        :aspect process)
                    :manner (s10ar / 全面)
                    :aspect process))
            :temporal (s10as / date-entity :year 2023)
            :aspect process)))

# ::snt 11
# sentence level graph:
(s11a / and
    :temporal (s11t / 此前)
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11d / 地方))
        :ARG1 (s11w / 文件
            :ARG0-of (s11j / 禁止-01
                :ARG1 (s11s / 收取-01
                    :ARG0 (s11n / 女方)
                    :ARG1 (s11b / 彩礼
                        :mod (s11c / 天价))
                    :aspect process)
                :aspect performance))
        :mod (s11k / 也)
        :aspect performance)
    :op2 (s11h / 举行-01
        :ARG0 s11g
        :ARG1 (s11x / 活动
            :mod (s11y / 相关))
        :aspect performance)
    :op3 (s11i / 举办-01
        :ARG0 s11g
        :ARG1 (s11z / 婚礼
            :mod (s11l / 集体))
        :place (s11m / 体育馆)
        :aspect performance)
    :op4 (s11o / 要求-02
        :ARG0 s11g
        :ARG1 s11n
        :ARG2 (s11p / 签署-01
            :ARG0 s11n
            :ARG1 (s11q / 承诺书
                :mod (s11r / 公开))
            :purpose (s11u / 抵制-01
                :ARG1 (s11v / 彩礼
                    :mod (s11aa / 天价))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG2 (s12a / and
        :op1 (s12d / 得到-01
            :polarity -
            :ARG0 (s12e / 举措
                :mod (s12f / 这)
                :quant 1)
            :ARG1 (s12g / 肯定)
            :aspect performance)
        :op2 (s12h / 回复-03
            :ARG0 (s12i / 网民
                :quant (s12j / 大部分)
                :ARG0-of (s12k / 认为-01
                    :ARG1 (s12l / and
                        :op1 (s12m / identity-91
                            :ARG1 s12e
                            :ARG2 (s12n / 本末倒置))
                        :op2 (s12o / 管理-01
                            :ARG1 (s12p / 思想
                                :mod (s12q / 重男轻女)
                                :ARG1-of (s12r / 存在-01
                                    :ARG0 (s12s / 民众)
                                    :aspect state))
                            :mod (s12t / 先)
                            :aspect process))
                    :aspect state))
            :place (s12u / 下方
                :op1 (s12v / 留言
                    :mod (s12w / 相关)))
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1t2)
               (s1q :overlap s1v)
               (s1t2 :after s1u)
               (s1f :before s2t)
               (document-creation-time :before s2f)
               (s2t :overlap s2f)
               (s2f :overlap s2j)
               (s2f :overlap s2y)
               (s2j :after s2s)
               (s2y :after s2m)
               (document-creation-time :overlap s3d)
               (s3d :overlap s3l)
               (document-creation-time :overlap s4h)
               (s4h :overlap s4g)
               (s4g :overlap s4j)
               (s4g :overlap s4z)
               (s4h :overlap s4v)
               (document-creation-time :overlap s5j)
               (s5m :after s5j)
               (s5j :after s5g)
               (s5j :overlap s5y)
               (document-creation-time :overlap s6s)
               (document-creation-time :overlap s6j)
               (s6j :overlap s6v)
               (s6k :before s6j)
               (document-creation-time :overlap s6c2)
               (document-creation-time :overlap s7t)
               (s7t :overlap s7d)
               (s7d :overlap s7e)
               (s7d :overlap s7j)
               (s7d :overlap s7k)
               (s7k :overlap s7l)
               (document-creation-time :before s8c)
               (s8c :overlap s8f)
               (document-creation-time :before s8d)
               (document-creation-time :before s8h)
               (s8h :overlap s8k)
               (s8k :after s8w)
               (s8k :after s8ab)
               (s8ab :after s8ac)
               (document-creation-time :overlap s9v)
               (document-creation-time :overlap s9z)
               (s9z :overlap s9k)
               (s9j :after s9z)
               (document-creation-time :before s9d)
               (s9d :overlap s9j)
               (document-creation-time :before s9l)
               (s9l :overlap s9f)
               (s9f :overlap s9t)
               (s9t :after s9u)
               (document-creation-time :overlap s10as)
               (document-creation-time :after s10b)
               (document-creation-time :after s10h)
               (document-creation-time :after s10m)
               (document-creation-time :after s10r)
               (document-creation-time :after s10ad)
               (s10al :overlap s10ao)
               (s10ao :overlap s10ap)
               (s9f :before s11t)
               (document-creation-time :before s11f)
               (s11t :overlap s11f)
               (s11f :overlap s11h)
               (s11h :before s11i)
               (s11i :before s11o)
               (s11f :overlap s11j)
               (s11j :after s11s)
               (s11o :after s11p)
               (s11p :after s11u)
               (document-creation-time :before s12d)
               (document-creation-time :before s12h)
               (s12h :overlap s12k)
               (s12k :overlap s12m)
               (s12k :overlap s12o)
               (s12o :overlap s12r))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t2)
            (author :full-affirmative s1u)
            (author :full-affirmative s1v)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s2m)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4h)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4z)
            (author :full-affirmative s4w)
            (author :full-affirmative s4v)
            (author :full-affirmative s5j)
            (author :full-affirmative s5m)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-negative s6s)
            (author :full-affirmative s6j)
            (author :full-affirmative s6v)
            (author :full-affirmative s6k)
            (author :full-affirmative s6c2)
            (author :full-affirmative s7e)
            (author :full-negative s7j)
            (author :full-affirmative s7d)
            (author :full-affirmative s7k)
            (author :full-affirmative s7l)
            (author :full-affirmative s7w)
            (author :full-affirmative s8c)
            (author :full-affirmative s8f)
            (author :full-affirmative s8d)
            (author :full-affirmative s8h)
            (author :full-affirmative s8k)
            (author :full-affirmative s8w)
            (author :full-affirmative s8ab)
            (author :full-negative s8ac)
            (author :full-affirmative s9v)
            (author :full-affirmative s9z)
            (author :full-affirmative s9k)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9u)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d)
            (author :full-affirmative s10f)
            (author :full-affirmative s10h)
            (author :full-affirmative s10i)
            (author :full-affirmative s10m)
            (author :full-affirmative s10r)
            (author :full-affirmative s10s)
            (author :full-affirmative s10ad)
            (author :full-affirmative s10ae)
            (author :full-affirmative s10al)
            (author :full-affirmative s10ao)
            (author :full-affirmative s10ap)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11s)
            (author :full-affirmative s11h)
            (author :full-affirmative s11i)
            (author :full-affirmative s11o)
            (author :full-affirmative s11p)
            (author :full-affirmative s11u)
            (author :full-negative s12d)
            (author :full-affirmative s12h)
            (author :full-affirmative s12k)
            (author :full-affirmative s12m)
            (author :full-affirmative s12o)
            (author :full-affirmative s12r))
    :coref ((s1g :same-entity s9g)
            (s1w :same-entity s9w)
            (s1u :same-event s9u)
            (s4x :same-entity s6x)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 整治-01 :mod 要; 要; 整治-01 :aspect performance ... (5 more)
  you have, the gold does not: 发布-01 :temporal date-entity; 发布-01 :ARG0 政府; 政府; 政府 :possessor country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 强调-01 :ARG0 文件; 振兴-01 :aspect process; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 彩礼 :place 农村; 整治-01 :aspect process ... (1 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state ... (11 more)
  you have, the gold does not: 发布-01 :temporal 前; 前; 前 :op1 此; 此; 发布-01 :mod 也; 也; 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 禁止-01 :ARG0 文件; 收取-01 :aspect process; 禁止-01 :aspect performance; 要求-02 :ARG0 文件 ... (8 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd"; 带-01 :mod 将 ... (4 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; have-org-role-92 :ARG3 记者; have-org-role-92; have-org-role-92 :ARG2 newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 彩礼 :place country; 带-03 :medium 专题; 专题 :mod 本期; 带-03 :aspect process
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and; and :op1 have-91; 称为-01 :ARG2 name; name :ARG2 彩礼; 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; 民间 :mod country; and :op2 给予-01; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and; and :op1 财产 ... (4 more)
  you have, the gold does not: 习俗 :topic 给予-01; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; 给予-01 :ARG2 新娘; 结婚-01 :aspect habitual; 给予-01 :purpose 作为-02; 作为-02; 作为-02 :ARG0 or; 作为-02 :ARG1 聘礼; 聘礼 :mod 结婚-01; 结婚-01; 结婚-01 :aspect state ... (8 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :temporal 后; 后; 后 :op1 婚; 婚; 交还-01 :mod 通常; 通常; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 or; or ... (3 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; and-91 :op3 出现-01; 习俗 :mod 这种; 这种; 出现-01 :place 地区 ... (2 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 一样-01 :mod 通常; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect habitual; 条件 :possessor 男方; 决定-01 :aspect habitual; and :op3 出现-01; 出现-01 :ARG0 地区 ... (8 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; 出现-01 :aspect performance; 均匀-01 :ARG1 比例; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country; country ... (7 more)
  you have, the gold does not: but-91; but-91 :ARG2 导致-01; 导致-01 :ARG0 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口; 萎缩-01 :aspect process; 出现-01 :aspect state; 均匀-01 :polarity -; 均匀-01 :ARG0 比例; 导致-01 :ARG1 困难-01; 困难-01 :ARG0 结婚-01; 结婚-01 ... (6 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属 ... (17 more)
  you have, the gold does not: 促使-01 :ARG2 飙升-01; 费用 :mod 彩礼; 飙升-01 :aspect process; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 惊人-01 :ARG0 monetary-quantity; 惊人-01; 惊人-01 :aspect state; 出现-01 :ARG1 情况; 情况 :topic and ... (27 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000 ... (14 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :possessor country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; 治理-02 :ARG0 政府; 治理-02 :ARG1 彩礼; 治理-02 :mod 便; 便; 开始-01 :ARG1 治理-02; 开始-01 ... (25 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; and :op3 and; and :op1 带头-01; 带头-01 :ARG1 示范; 示范; and :op2 开展-01; 开展-01 :ARG0 s10a3; s10a3 ... (33 more)
  you have, the gold does not: 体系 :mod 治理-02; 治理-02; 治理-02 :ARG1 乡村; 治理-02 :aspect process; 领导-01 :ARG1 体系; 建设-01 :ARG1 文明; 文明 :place 农村; 建设-01 :aspect process; and :op3 带头-01; 带头-01 :ARG1 示范-01; 示范-01; 示范-01 :ARG0 and; 示范-01 :aspect process; and :op4 开展-01 ... (23 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01 ... (7 more)
  you have, the gold does not: 发布-01 :temporal 前; 前; 前 :op1 此; 此; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府 ... (7 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01 :ARG1 肯定; 肯定; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance; 回复-01 :place 下方 ... (10 more)
  you have, the gold does not: and :op1 得到-01; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :aspect state; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance; and :op3 认为-01; 认为-01; 认为-01 :ARG0 网民; 认为-01 :ARG1 and ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)) ... (55 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (强调-01(s1) :overlap 振兴-01(s1)); (提及-01(s1) :after 整治-01(s1)); (发布-01(s1) :before 发布-01(s2)); (发布-01(s2) :overlap 前(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (发布-01(s2) :overlap 要求-02(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (要求-02(s2) :after 摒弃-01(s2)); (author :full-affirmative 要求-02(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (document-creation-time :overlap have-91(s4)); (have-91(s4) :overlap 给予-01(s4)); (have-91(s4) :overlap 称为-01(s4)); (给予-01(s4) :overlap 时(s4)); (时(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-02(s4)); (作为-02(s4) :overlap 结婚-01(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (author :full-affirmative 结婚-01(s4)); (document-creation-time :overlap 交还-01(s5)); (交还-01(s5) :overlap 后(s5)); (交还-01(s5) :overlap 用于-01(s5)) ... (79 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity ... (3 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod country; 强调-01 :ARG0 文件; 振兴-01 :aspect process; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :place 农村; 整治-01 :aspect process; 提及-01 :aspect performance; 发布-01 :temporal date-entity
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state ... (10 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 禁止-01 :ARG0 文件; 收取-01 :aspect process; 禁止-01 :aspect performance; 要求-02 :ARG0 文件; 要求-02; 要求-02 :ARG2 摒弃-01; 习俗 :mod 这; 这; 摒弃-01 :aspect process; 要求-02 :aspect performance ... (3 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd"; 带-01 :mod 将; 将; 带-01 :topic 专题 ... (2 more)
  you have, the gold does not: have-org-role-92 :ARG3 记者; have-org-role-92; have-org-role-92 :ARG2 newspaper; name :op2 "新闻"; 带-01 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-01 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :place country; 带-01 :medium 专题; 专题 :mod 本期; 带-01 :aspect activity
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; 给予-01 :purpose 聘礼; 聘礼 :mod 结婚; 结婚
  you have, the gold does not: have-91 :aspect state; 给予-01 :ARG1 and; 给予-01 :ARG2 新娘; 结婚-01 :aspect habitual; 给予-01 :purpose 作为-02; 作为-02; 作为-02 :ARG1 聘礼; 聘礼 :mod 结婚-01; 结婚-01; 结婚-01 :aspect state; 作为-02 :aspect process; and :op3 称为-01; 称为-01 :ARG2 彩礼; 称为-01 :aspect state
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; 购置-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 交还-01 :mod 通常; 通常; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 and ... (2 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01; 一样-01 :ARG1 彩礼; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01; 习俗 :mod 这种 ... (4 more)
  you have, the gold does not: and; and :op1 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 彩礼; 同-01 :mod 通常; 同-01 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 视-01 :aspect activity; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect state; 决定-01 :aspect habitual ... (8 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; 出现-01 :aspect performance; 均匀-01 :ARG1 比例; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country; country ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG2 导致-01; 导致-01 :ARG0 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG1 人口; 萎缩-01 :aspect process; 出现-01 :aspect state; 均匀-01 :polarity -; 均匀-01 :ARG0 比例; 导致-01 :ARG1 困难-01; 困难-01 :ARG0 结婚-01; 结婚-01 ... (7 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 促使-01 :aspect performance; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方 ... (18 more)
  you have, the gold does not: 促使-01 :ARG2 飙升-01; 费用 :mod 彩礼; 飙升-01 :aspect process; 促使-01 :aspect state; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :ARG1 情况; 情况 :topic and; and; and :op1 要求-02 ... (25 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000 ... (13 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :mod country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; 治理-02 :ARG0 政府; 治理-02 :ARG1 彩礼; 开始-01 :ARG1 治理-02; 开始-01; 开始-01 :aspect performance; 治理-02 :temporal 后 ... (23 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 建设-01 :mod 文明; and :op3 and; and :op1 带头-01; 带头-01; 带头-01 :ARG0 and; 带头-01 :ARG1 示范; 示范; 带头-01 :aspect process ... (30 more)
  you have, the gold does not: 体系 :mod 治理-01; 治理-01 :ARG1 乡村; 领导-01 :ARG1 体系; 领导-01 :aspect activity; 建设-01 :ARG1 文明; 建设-01 :aspect process; and :op3 示范-01; 示范-01; 示范-01 :ARG0 and; 示范-01 :manner 带头; 带头; 示范-01 :aspect activity; and :op4 开展-01; 开展-01 :ARG0 and ... (19 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; and :op3 禁止-01; 禁止-01 :ARG0 政府; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01 ... (7 more)
  you have, the gold does not: 禁止-01 :ARG0 文件; 收取-01 :ARG0 女方; 收取-01 :aspect process; 禁止-01 :aspect performance; 发布-01 :mod 也; 也; and :op3 举办-01; 举办-01 :ARG0 政府; and :op4 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方 ... (4 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance; 回复-01 :place 下方; 下方 :part 留言; 回复-01 :aspect performance ... (9 more)
  you have, the gold does not: and :op1 得到-01; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 认为-01 :ARG0 网民; 认为-01; 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 举措; identity-91 :ARG2 本末倒置; 思想 :mod 重男轻女; 存在-01 :ARG0 民众; 管理-01 :mod 先 ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :neutral-affirmative 男女(s4)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)); (前(s6) :contained 决定-01(s6)); (决定-01(s6) :after 出现-01(s6)); (present-reference :overlap 一样-01(s6)); (author :full-negative 一样-01(s6)); (author :partial-affirmative 出现-01(s6)) ... (54 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (强调-01(s1) :overlap 振兴-01(s1)); (提及-01(s1) :after 整治-01(s1)); (发布-01(s1) :before 此前(s2)); (此前(s2) :overlap 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (发布-01(s2) :overlap 要求-02(s2)); (要求-02(s2) :after 摒弃-01(s2)); (author :full-affirmative 要求-02(s2)); (document-creation-time :overlap 带-01(s3)); (document-creation-time :overlap have-91(s4)); (have-91(s4) :overlap 给予-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-02(s4)); (have-91(s4) :overlap 称为-01(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (author :full-affirmative 结婚-01(s4)); (document-creation-time :overlap 交还-01(s5)); (结婚-01(s5) :after 交还-01(s5)); (交还-01(s5) :overlap 用于-01(s5)); (author :full-affirmative 结婚-01(s5)); (author :full-affirmative 用于-01(s5)); (document-creation-time :overlap 同-01(s6)); (document-creation-time :overlap 决定-01(s6)); (决定-01(s6) :overlap 视-01(s6)) ... (68 more)

## Practice document 4 (zh-t0012)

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
        :ARG1 (s1e / event
            :name (s1en / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1d / event
                    :name (s1dn / name :op1 "DSE"))))
        :temporal (s1t / 今日
            :ARG1-of (s1i2 / identity-91
                :ARG2 (s1dt / date-entity :month 4 :day 21)))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1n / newspaper
            :name (s1nn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant 1
            :unit (s1u / 位)
            :ARG1-of (s1i3 / identity-91
                :ARG2 (s1w / 维基人))
            :ARG0-of (s1p / 参加-01
                :ARG1 s1d
                :mod (s1m / 二度)
                :aspect performance))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1y / 压力
                    :possessor s1c
                    :cause (s1r / 重考-00
                        :ARG1 s1d
                        :aspect state))
                :degree (s1vh / 很)
                :aspect state)
            :ARG2 (s1j / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1c
                    :topic (s1x / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1uv / university
                            :name (s1uvn / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :temporal (s1q / 随着
                    :op1 (s1ti / 推移
                        :op1 (s1tm / 时间)))
                :mod (s1yf / 愈发)
                :mod (s1oy / 只)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2an / name :op1 "阿耀")
        :mod (s2h / 化名))
    :ARG2 (s2n / newspaper
        :name (s2nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥失常-00
            :ARG0 (s2k / 科
                :quant 1
                :part-of (s2d / event
                    :name (s2dn / name :op1 "DSE")
                    :temporal (s2y / 去年)))
            :aspect performance)
        :op2 (s2r / 入读-01
            :polarity -
            :ARG0 s2a
            :ARG1 (s2u / university
                :name (s2un / name :op1 "中大")
                :ARG1-of (s2w / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :aspect performance)
        :op3 (s2e / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / 专业
                :quant 1
                :unit (s2i / 个)
                :part-of (s2cu / university
                    :name (s2cn / name :op1 "城大"))
                :ARG1-of (s2ix / 感兴趣-01
                    :polarity -
                    :ARG0 s2a
                    :aspect state))
            :mod (s2o / 只)
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2a
            :ARG1 (s2t / 痛苦-01
                :ARG0 s2a
                :degree (s2sf / 十分)
                :aspect state)
            :cause (s2ci / 此)
            :aspect state)
        :op5 (s2x / 下定决心-01
            :ARG0 s2a
            :ARG1 (s2a2 / and
                :op1 (s2tx / 退学-01
                    :ARG0 s2a
                    :aspect performance)
                :op2 (s2tk / 重考-00
                    :ARG1 (s2d2 / event
                        :name (s2dn2 / name :op1 "DSE"))
                    :aspect process))
            :mod (s2zh / 最后)
            :temporal (s2q / temporal-quantity
                :quant 1
                :unit (s2mo / 月)
                :mod (s2hou / 后
                    :op1 (s2ru / 入学-00
                        :ARG0 s2a
                        :aspect performance)))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3th / 这)
                :ARG2 (s3d / 决定-01
                    :quant 1
                    :unit (s3u / 个)
                    :ARG0-of (s3p / 痛苦-01
                        :aspect state)
                    :aspect performance)
                :aspect state)
            :ARG2 (s3r / 让-02
                :ARG0 (s3e / 读-01
                    :ARG0 s3a
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3l / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3l2 / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :aspect activity)
                :ARG1 s3a
                :ARG2 (s3p2 / 痛苦-01
                    :ARG0 s3a
                    :degree (s3g / 更)
                    :aspect state)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3a
        :ARG1 (s3q / 队伍
            :possessor (s3k / 考生
                :mod (s3d2 / event
                    :name (s3dn / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3dt / date-entity
            :month 10
            :mod (s3tu / 退-01
                :polarity -
                :ARG1 (s3sq / 暑气)
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4c / and
    :op1 (s4b / 表示-01
        :ARG0 (s4a / individual-person
            :name (s4an / name :op1 "阿耀"))
        :ARG3 (s4v / 提到-01
            :ARG0 s4a
            :ARG1 (s4y / 原因
                :topic (s4j / 坚持-01
                    :ARG0 s4a
                    :aspect activity))
            :aspect performance)
        :ARG1 (s4bt / but-91
            :ARG1 (s4g / and
                :op1 (s4e1 / 鼓励-02
                    :ARG0 (s4r / 人
                        :quant (s4q / 许多)
                        :example (s4o / or
                            :op1 (s4cl / 同学
                                :temporal (s4sh / 时
                                    :op1 (s4u1 / university
                                        :name (s4n1 / name :op1 "城大"))))
                            :op2 (s4pe / 朋友
                                :place (s4u2 / university
                                    :name (s4n2 / name :op1 "中大")))))
                    :ARG1 s4a
                    :mod (s4md / 莫大)
                    :aspect performance)
                :op2 (s4e2 / 支持-01
                    :ARG0 s4r
                    :ARG1 s4a
                    :aspect performance))
            :ARG2 (s4k / 感到-01
                :ARG0 (s4t / 老师
                    :quant (s4tq / 一些)
                    :era (s4er / 时代
                        :mod (s4ms / 中学)))
                :ARG1 (s4g2 / and
                    :op1 (s4cu / 错愕-01
                        :ARG0 s4t
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4t
                        :aspect state))
                :temporal (s4tm / 时
                    :op1 (s4tw / 听闻-01
                        :ARG0 s4t
                        :ARG1 (s4th / 事
                            :mod (s4cs / 此))
                        :aspect performance))
                :aspect state))
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4h / 好玩-00
            :ARG0 (s4gm / 游戏
                :quant (s4zc / 这)
                :unit (s4cg / 场)
                :mod (s4rs / 人生))
            :condition (s4yo / 有-01
                :ARG0 s4gm
                :ARG1 (s4dq / 大起大落)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5r / 染疫-00
        :ARG0 (s5p / individual-person
            :name (s5pn / name :op1 "阿耀"))
        :temporal (s5y / 年底
            :op1 (s5d / date-entity :year 2022))
        :cause (s5z / 震荡-00
            :ARG1 (s5i / 疫情
                :mod (s5c / disease
                    :name (s5cn / name :op1 "COVID-19")))
            :mod (s5f / 反复)
            :aspect activity)
        :aspect performance)
    :op2 (s5d2 / 渡过-01
        :ARG0 s5p
        :ARG1 (s5x / festival
            :name (s5xn / name :op1 "圣诞"))
        :place (s5k / facility
            :name (s5kn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温书-01
            :ARG0 s5p
            :aspect activity)
        :mod (s5s / 仍然)
        :condition (s5e / 有-01
            :ARG1 (s5pr / product
                :name (s5prn / name :op1 "连花清瘟" :op2 "胶囊"))
            :mod (s5o / 只)
            :aspect state)
        :aspect activity)
    :op4 (s5h / 康复-01
        :ARG0 s5p
        :temporal (s5q / 前
            :op1 (s5y2 / festival
                :name (s5yn / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-03
        :polarity -
        :ARG0 (s6p / person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6z / 作为-02
                :ARG1 (s6e / 编者
                    :mod (s6wk / publication
                        :name (s6wn / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6w / 工作
            :place s6wk)
        :degree (s6dg / 一点)
        :mod (s6y / 也)
        :temporal (s6tt / 同时)
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6ys / 压力)
            :aspect process)
        :aspect state)
    :op2 (s6c / 完成-01
        :ARG0 s6p
        :ARG1 (s6m / 计划
            :mod (s6mb / 目标)
            :possessor s6p
            :place (s6zt / 专题
                :mod (s6u / country
                    :name (s6un / name :op1 "美国"))))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7pn / name :op1 "阿耀"))
        :ARG1 (s7g / and
            :op1 (s7f1 / 分卷
                :quant (s7q1 / 所有)
                :mod (s7m1 / 数学)
                :mod (s7d / event
                    :name (s7dn / name :op1 "DSE"))
                :temporal (s7y1 / 至
                    :op1 (s7y1a / date-entity :year 1980)
                    :op2 (s7y1b / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7q2 / 所有)
                :mod (s7m2 / 化学)
                :mod s7d
                :temporal (s7y2 / 至
                    :op1 (s7y2a / date-entity :year 1984)
                    :op2 (s7y2b / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7q3 / 所有)
                :mod (s7m3 / 英文)
                :mod s7d
                :temporal (s7y3 / 至
                    :op1 (s7y3a / date-entity :year 2012)
                    :op2 (s7y3b / date-entity :year 2022))))
        :temporal (s7t / 初
            :op1 (s7mo / date-entity :month 4))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7p
        :ARG1 (s7sj / 试题
            :mod (s7mn / 模拟)
            :quant (s7dl / 大量))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8n / newspaper
        :name (s8nn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8i / identity-91
        :polarity -
        :ARG1 (s8p / 压力
            :mod (s8o / 只有))
        :ARG2 (s8s / 事
            :quant 1
            :unit (s8u / 件)
            :mod (s8bd / 坏))
        :temporal (s8y / 有时)
        :cause (s8t / 推动-01
            :ARG0 s8p
            :ARG1 (s8r / 人
                :quant 1
                :unit (s8g / 个))
            :ARG2 (s8c / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8r
                    :ARG1 (s8l / 力
                        :quant (s8q / 所有)
                        :possessor s8r)
                    :aspect process)
                :op2 (s8e / 爆发-01
                    :ARG0 s8r
                    :ARG1 (s8x / 小宇宙
                        :possessor s8r)
                    :aspect process))
            :aspect habitual)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1t)
               (s1t :overlap s1k)
               (document-creation-time :before s1v)
               (s1v :overlap s1z)
               (document-creation-time :before s1p)
               (s1z :overlap s1g)
               (s1z :overlap s1j)
               (s1g :overlap s1r)
               (s1j :after s1x)
               (document-creation-time :before s2b)
               (document-creation-time :before s2f)
               (s2f :after s2r)
               (s2r :overlap s2e)
               (s2r :overlap s2g)
               (s2e :after s2ru)
               (s2ru :after s2x)
               (s2x :overlap s2tx)
               (s2x :overlap s2tk)
               (document-creation-time :before s3z)
               (s3z :before s3j)
               (s3dt :overlap s3j)
               (s3z :overlap s3i)
               (s3z :overlap s3r)
               (s3r :overlap s3e)
               (document-creation-time :before s4b)
               (s4b :overlap s4v)
               (s4b :after s4b2)
               (document-creation-time :before s4e1)
               (s4e1 :overlap s4e2)
               (document-creation-time :before s4k)
               (s4k :overlap s4tw)
               (s4k :overlap s4cu)
               (s4k :overlap s4bj)
               (document-creation-time :overlap s4j)
               (document-creation-time :overlap s4h)
               (s4h :overlap s4yo)
               (document-creation-time :before s5r)
               (s5d :overlap s5r)
               (s5r :after s5d2)
               (s5d2 :overlap s5j)
               (s5j :overlap s5w)
               (s5j :overlap s5e)
               (s5j :after s5h)
               (document-creation-time :before s6l)
               (s6l :overlap s6h)
               (s6l :overlap s6z)
               (s6l :overlap s6c)
               (document-creation-time :before s7c)
               (s7mo :overlap s7c)
               (s7c :overlap s7z)
               (document-creation-time :before s8b)
               (document-creation-time :overlap s8i)
               (document-creation-time :overlap s8t)
               (s8t :overlap s8f)
               (s8t :overlap s8e))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1p)
            (author :full-affirmative s1z)
            (author :full-affirmative s1g)
            (author :full-affirmative s1r)
            (author :full-affirmative s1j)
            (author :partial-affirmative s1x)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2e)
            (author :full-negative s2ix)
            (author :full-affirmative s2g)
            (author :full-affirmative s2t)
            (author :full-affirmative s2x)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2tk)
            (author :full-affirmative s2ru)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3r)
            (author :full-affirmative s3e)
            (author :full-affirmative s3p2)
            (author :full-negative s3l)
            (author :full-negative s3l2)
            (author :full-affirmative s3j)
            (author :full-negative s3tu)
            (author :full-affirmative s4b)
            (author :full-affirmative s4v)
            (author :full-affirmative s4j)
            (author :full-affirmative s4e1)
            (author :full-affirmative s4e2)
            (author :full-affirmative s4k)
            (author :full-affirmative s4cu)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4h)
            (author :full-affirmative s4yo)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5d2)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5e)
            (author :full-affirmative s5h)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6z)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8e))
    :coref ((s1c :same-entity s2a)
            (s1n :same-entity s2n)
            (s2n :same-entity s8n)
            (s1d :same-entity s2d2)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k0 / 开考-00
        :ARG1 (s1x / event
            :name (s1n0 / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (identity-91
                :ARG2 (s1x2 / event
                    :name (s1n1 / name :op1 "DSE"))))
        :temporal (s1d / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1n / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1k / 考生
            :quant 1
            :unit (s1u0 / 位)
            :ARG0-of (s1c / 参加-01
                :ARG1 s1x2
                :frequency (s1f / 二度)
                :aspect state)
            :ARG1-of (identity-91
                :ARG2 (s1w / 维基人)))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1k
        :ARG1 (s1b / but-91
            :ARG1 (s1y / 大-01
                :ARG0 (s1p3 / 压力
                    :possessor s1k
                    :cause (s1r / 重考-00
                        :ARG1 s1x2
                        :aspect process))
                :degree (s1h / 很)
                :aspect state)
            :ARG2 (s1g / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1k
                    :topic (s1e / 考入-01
                        :ARG0 s1k
                        :ARG1 (s1u / university
                            :name (s1n3 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :temporal (s1t / 随着
                    :op1 (s1j / 推移-00
                        :ARG1 (s1tm / 时间)
                        :aspect process))
                :mod (s1m1 / 只)
                :mod (s1m2 / 愈发)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2s / 表示-01
    :ARG0 (s2p / individual-person
        :name (s2n / name :op1 "阿耀"))
    :ARG2 (s2n2 / newspaper
        :name (s2n3 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2a / and
        :op1 (s2f / 发挥失常-00
            :ARG0 s2p
            :ARG1 (s2k / 科
                :quant 1
                :part-of (s2x / event
                    :name (s2n4 / name :op1 "DSE")
                    :temporal (s2t / 去年)))
            :aspect performance)
        :op2 (s2r1 / 入读-01
            :polarity -
            :ARG0 s2p
            :ARG1 (s2u / university
                :name (s2n5 / name :op1 "中大")
                :ARG1-of (s2w / 希望-01
                    :ARG0 s2p
                    :aspect state))
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2p
            :ARG1 (s2z / 专业
                :quant 1
                :unit (s2u2 / 个)
                :part-of (s2c2 / university
                    :name (s2n6 / name :op1 "城大"))
                :ARG1-of (s2i / 感兴趣-01
                    :polarity -
                    :ARG0 s2p
                    :aspect state))
            :aspect performance)
        :op4 (s2h / 痛苦-01
            :ARG0 s2p
            :ARG1 (s2c3 / 此)
            :degree (s2d2 / 十分)
            :aspect state)
        :op5 (s2d / 下定-01
            :ARG0 s2p
            :ARG1 (s2j / 决心
                :topic (s2a2 / and
                    :op1 (s2q / 退学-01
                        :ARG0 s2p
                        :aspect process)
                    :op2 (s2c / 重考-00
                        :ARG1 s2x
                        :aspect process)))
            :temporal (s2m / temporal-quantity
                :quant 1
                :unit (s2u3 / 月)
                :mod (s2af / 后
                    :op1 (s2e / 入学-01
                        :aspect performance)))
            :mod (s2l / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3s / 直言-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "阿耀"))
    :ARG1 (s3c / consecutive
        :op1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t0 / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG2 (s3d / 决定-01
                    :quant 1
                    :unit (s3u / 个)
                    :mod (s3m / 痛苦)
                    :aspect state))
            :ARG2 (s3h / 痛苦-01
                :ARG0 s3p
                :cause (s3r / 读-01
                    :ARG0 s3p
                    :ARG1 (s3z / 专业
                        :ARG1-of (s3l1 / 喜欢-01
                            :polarity -
                            :ARG0 s3p
                            :aspect state))
                    :place (s3x / 学校
                        :ARG1-of (s3l2 / 喜欢-01
                            :polarity -
                            :ARG0 s3p
                            :aspect state))
                    :aspect state)
                :degree (s3g / 更)
                :aspect state))
        :op2 (s3j / 加入-01
            :ARG0 s3p
            :ARG1 (s3q / 队伍
                :possessor (s3k / 考生
                    :mod (s3e / event
                        :name (s3n2 / name :op1 "DSE"))))
            :mod (s3cx / 重新)
            :temporal (s3dt / date-entity
                :month 10
                :mod (s3tu / 退-01
                    :polarity -
                    :ARG1 (s3sq / 暑气)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 表示-01
        :ARG0 (s4p / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG3 (s4r / 原因
            :topic (s4j / 坚持-01
                :ARG0 s4p
                :aspect state)
            :ARG1-of (s4t / 提到-01
                :ARG0 s4p
                :aspect performance))
        :ARG1 (s4b / but-91
            :ARG1 (s4a2 / and
                :op1 (s4g / 鼓励-02
                    :ARG0 (s4h / 人
                        :quant (s4q / 许多)
                        :example (s4o / or
                            :op1 (s4t2 / 同学
                                :place (s4c1 / university
                                    :name (s4n2 / name :op1 "城大")))
                            :op2 (s4f / 朋友
                                :place (s4c2 / university
                                    :name (s4n3 / name :op1 "中大")))))
                    :ARG1 (s4p2 / person
                        :refer-person 3rd
                        :refer-number singular)
                    :degree (s4d1 / 莫大)
                    :aspect performance)
                :op2 (s4z / 支持-01
                    :ARG0 s4h
                    :ARG1 s4p2
                    :degree (s4d2 / 莫大)
                    :aspect performance))
            :ARG2 (s4a3 / and
                :op1 (s4c / 错愕-01
                    :ARG0 (s4l / 老师
                        :quant (s4q2 / 一些)
                        :era (s4e / 时代
                            :mod (s4m / 中学)))
                    :aspect state)
                :op2 (s4u / 不解-01
                    :ARG0 s4l
                    :aspect state)
                :temporal (s4tm / 时
                    :op1 (s4w / 听闻-01
                        :ARG0 s4l
                        :ARG1 (s4x / 事
                            :mod (s4th / 此))
                        :aspect performance))))
        :aspect performance)
    :op2 (s4s2 / 表示-01
        :ARG0 s4p
        :ARG1 (s4v / 好玩-01
            :ARG0 (s4y / 游戏
                :mod (s4rs / 人生)
                :quant (s4zh / 这)
                :unit (s4ch / 场))
            :condition (s4hv / have-91
                :ARG1 s4y
                :ARG2 (s4dq / 大起大落)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5i / 染疫-00
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5q / 年底
            :op1 (s5d / date-entity :year 2022))
        :cause (s5z / 震荡-00
            :ARG1 (s5e / 疫情
                :mod (s5ds / disease
                    :name (s5n2 / name :op1 "COVID-19")))
            :manner (s5fa / 反复)
            :aspect activity)
        :aspect performance)
    :op2 (s5d2 / 渡过-01
        :ARG0 s5p
        :ARG1 (s5c / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5f / facility
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温书-01
            :ARG0 s5p
            :aspect activity)
        :mod (s5r / 仍然)
        :condition (s5s / 情况
            :mod (s5o / 只有)
            :topic (s5pr / product
                :name (s5n5 / name :op1 "连花清瘟" :op2 "胶囊")))
        :aspect activity)
    :op4 (s5k / 康复-01
        :ARG0 s5p
        :temporal (s5b / 前
            :op1 (s5y / festival
                :name (s5n6 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-03
        :polarity -
        :ARG0 (s6p / person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6w2 / 作为-02
                :ARG1 (s6e / 编者
                    :mod (s6o / organization
                        :name (s6n / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6g / 工作
            :place (s6o2 / organization
                :name (s6n2 / name :op1 "维基百科")))
        :mod (s6y / 一点)
        :purpose (s6h / 缓解-01
            :ARG1 (s6pr / 压力)
            :aspect process)
        :temporal (s6t / 同时)
        :aspect state)
    :op2 (s6c / 完成-01
        :ARG0 s6p
        :ARG1 (s6j / 计划
            :mod (s6m / 目标)
            :topic (s6z / 专题
                :mod (s6c2 / country
                    :name (s6n3 / name :op1 "美国"))))
        :manner (s6s / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7b / and
            :op1 (s7f1 / 分卷
                :quant (s7q1 / 所有)
                :mod (s7m1 / 数学)
                :mod (s7x / event
                    :name (s7n2 / name :op1 "DSE"))
                :temporal (s7r1 / 至
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7q2 / 所有)
                :mod (s7m2 / 化学)
                :mod s7x
                :temporal (s7r2 / 至
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7q3 / 所有)
                :mod (s7m3 / 英文)
                :mod s7x
                :temporal (s7r3 / 至
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7t / 初
            :op1 (s7mo / date-entity :month 4))
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7d / 做-01
        :ARG0 s7p
        :ARG1 (s7s / 试题
            :quant (s7l / 大量)
            :mod (s7mn / 模拟))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8s / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8i / identity-91
        :polarity -
        :ARG1 (s8y / 压力)
        :ARG2 (s8t / 事
            :quant 1
            :unit (s8u / 件)
            :mod (s8b / 坏))
        :frequency (s8f / 有时)
        :cause (s8d / 推动-01
            :ARG0 s8y
            :ARG1 (s8r / 人
                :quant 1
                :unit (s8u2 / 个))
            :ARG2 (s8a / and
                :op1 (s8h / 发挥-01
                    :ARG0 s8r
                    :ARG1 (s8l / 力
                        :quant (s8q / 所有)
                        :possessor s8r)
                    :aspect process)
                :op2 (s8e / 爆发-01
                    :ARG0 s8r
                    :ARG1 (s8x / 小宇宙
                        :possessor s8r)
                    :aspect process))
            :mod (s8o / 只有)
            :aspect habitual)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1d)
               (s1d :overlap s1k0)
               (s1k0 :overlap s1v)
               (s1v :overlap s1z)
               (s1z :overlap s1y)
               (s1z :overlap s1g)
               (s1y :overlap s1r)
               (s1g :overlap s1e)
               (document-creation-time :before s2s)
               (document-creation-time :before s2t)
               (s2t :overlap s2f)
               (s2f :before s2r1)
               (s2r1 :overlap s2r2)
               (s2r2 :overlap s2i)
               (s2r2 :overlap s2w)
               (s2r2 :before s2h)
               (s2h :before s2e)
               (s2e :before s2d)
               (s2d :before s2q)
               (s2q :before s2c)
               (s2s :overlap s2d)
               (document-creation-time :before s3s)
               (s3s :overlap s3i)
               (s3i :overlap s3d)
               (s3d :overlap s3h)
               (s3h :overlap s3r)
               (s3r :overlap s3l1)
               (s3r :overlap s3l2)
               (s3h :before s3j)
               (document-creation-time :before s3dt)
               (s3dt :overlap s3j)
               (s3dt :overlap s3tu)
               (document-creation-time :before s4s)
               (s4s :overlap s4t)
               (s4s :overlap s4j)
               (s4j :overlap s4g)
               (s4g :overlap s4z)
               (s4s :before s4c)
               (s4c :overlap s4u)
               (s4w :before s4c)
               (s4s :before s4s2)
               (s4s2 :overlap s4v)
               (document-creation-time :before s5d)
               (s5d :overlap s5i)
               (s5i :overlap s5z)
               (s5i :before s5d2)
               (s5d2 :overlap s5j)
               (s5j :overlap s5w)
               (s5d2 :before s5k)
               (document-creation-time :before s6l)
               (s6l :overlap s6h)
               (s6l :overlap s6w2)
               (s6l :overlap s6c)
               (document-creation-time :before s7mo)
               (s7mo :overlap s7c)
               (document-creation-time :before s7r1)
               (document-creation-time :before s7r2)
               (document-creation-time :before s7r3)
               (s7c :overlap s7d)
               (document-creation-time :before s8s)
               (document-creation-time :overlap s8i)
               (s8i :overlap s8d)
               (s8d :overlap s8h)
               (s8d :overlap s8e))
    :modal ((root :modal author)
            (author :full-affirmative s1k0)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (author :full-affirmative s1y)
            (author :full-affirmative s1c)
            (author :full-affirmative s1r)
            (author :full-affirmative s1g)
            (author :full-affirmative s1e)
            (author :full-affirmative s1j)
            (author :full-affirmative s2s)
            (author :full-affirmative s2f)
            (author :full-negative s2r1)
            (author :full-affirmative s2w)
            (author :full-affirmative s2r2)
            (author :full-negative s2i)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2q)
            (author :full-affirmative s2c)
            (author :full-affirmative s2e)
            (author :full-affirmative s3s)
            (author :full-affirmative s3d)
            (author :full-affirmative s3h)
            (author :full-affirmative s3r)
            (author :full-negative s3l1)
            (author :full-negative s3l2)
            (author :full-negative s3tu)
            (author :full-affirmative s3j)
            (author :full-affirmative s4s)
            (author :full-affirmative s4t)
            (author :full-affirmative s4j)
            (author :full-affirmative s4g)
            (author :full-affirmative s4z)
            (author :full-affirmative s4c)
            (author :full-affirmative s4u)
            (author :full-affirmative s4w)
            (author :full-affirmative s4s2)
            (author :full-affirmative s4v)
            (author :full-affirmative s4hv)
            (author :full-affirmative s5i)
            (author :full-affirmative s5z)
            (author :full-affirmative s5d2)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5k)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6w2)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s8s)
            (author :full-negative s8i)
            (author :full-affirmative s8d)
            (author :full-affirmative s8h)
            (author :full-affirmative s8e))
    :coref ((s1k :same-entity s2p)
            (s1x2 :same-entity s2x)
            (s1n :same-entity s2n2)
            (s2p :same-entity s6p)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (32 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; identity-91 :ARG1 event; identity-91; identity-91 :ARG2 event; event; event :name name; 开考-00 :temporal 今日; identity-91 :ARG1 今日; identity-91 ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test; test :name name; test :temporal 去年 ... (38 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; and :op1 发挥失常-00; 发挥失常-00; 发挥失常-00 :ARG0 科; event :part 科; event; event :name name; event :temporal 去年; 发挥失常-00 :aspect performance; 入读-01 :polarity -; 入读-01 :ARG0 individual-person ... (45 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01 ... (18 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 1; 决定-01 :unit 个; 痛苦-01 :ARG0 决定-01; 决定-01 :aspect performance; identity-91 :aspect state; but-91 :ARG2 让-02 ... (26 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; and :op2 朋友; 给-01 :ARG1 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大 ... (33 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG3 提到-01; 提到-01 :ARG0 individual-person; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect activity; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-02; 鼓励-02 ... (53 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19 ... (19 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :mod 反复; 震荡-00 :aspect activity ... (20 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (6 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :polarity -; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG0 person; 作为-02; 作为-02 :ARG1 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科" ... (16 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年 ... (23 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal 至; 至; 至 :op1 date-entity; date-entity ... (34 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (15 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 identity-91; identity-91 :polarity -; 压力 :mod 只有; 只有; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :cause 推动-01 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)) ... (28 more)
  you have, the gold does not: (document-creation-time :overlap 今日(s1)); (今日(s1) :overlap 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (document-creation-time :before 参加-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (大-01(s1) :overlap 重考-00(s1)); (坚定-01(s1) :after 考入-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (author :partial-affirmative 考入-01(s1)); (document-creation-time :before 发挥失常-00(s2)); (发挥失常-00(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 感到-01(s2)); (入读-01(s2) :after 入学-00(s2)); (入学-00(s2) :after 下定决心-01(s2)); (下定决心-01(s2) :overlap 退学-01(s2)); (下定决心-01(s2) :overlap 重考-00(s2)); (author :full-affirmative 发挥失常-00(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)); (author :full-affirmative 重考-00(s2)); (author :full-affirmative 入学-00(s2)); (考生(s1) :same-entity individual-person(s2)) ... (61 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人 ... (34 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; None :ARG1 event; None; None :ARG2 event; event; event :name name; None :ARG1 考生; None :ARG2 维基人; 开考-00 :temporal date-entity ... (37 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test; test :name name ... (35 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; and :op1 发挥失常-00; 发挥失常-00; 发挥失常-00 :ARG0 individual-person; 发挥失常-00 :ARG1 科; event :part 科; event; event :name name; event :temporal 去年; 发挥失常-00 :aspect performance; 入读-01 :polarity -; 入读-01 :ARG0 individual-person ... (32 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 痛苦-01 :cause 决定 ... (17 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 consecutive; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 1; 决定-01 :unit 个; 决定-01 :mod 痛苦 ... (21 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG1 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持; 支持 ... (33 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG3 原因; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; 提到-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-02; 鼓励-02 ... (52 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19 ... (20 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :manner 反复; 震荡-00 :aspect activity ... (20 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (4 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :polarity -; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG0 person; 作为-02; 作为-02 :ARG1 编者; 编者 :mod organization; organization; organization :name name; name :op1 "维基百科" ... (14 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年 ... (23 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal 至; 至; 至 :op1 date-entity; date-entity ... (36 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (16 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :frequency 有时; identity-91 :cause 推动-01; 人 :quant 1 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (26 more)
  you have, the gold does not: (document-creation-time :overlap date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (大-01(s1) :overlap 重考-00(s1)); (坚定-01(s1) :overlap 考入-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 推移-00(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :overlap 发挥失常-00(s2)); (发挥失常-00(s2) :before 入读-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (入读-01(s2) :before 痛苦-01(s2)); (痛苦-01(s2) :before 入学-01(s2)); (入学-01(s2) :before 下定-01(s2)); (下定-01(s2) :before 退学-01(s2)); (退学-01(s2) :before 重考-00(s2)); (表示-01(s2) :overlap 下定-01(s2)); (author :full-affirmative 发挥失常-00(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 下定-01(s2)) ... (66 more)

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
