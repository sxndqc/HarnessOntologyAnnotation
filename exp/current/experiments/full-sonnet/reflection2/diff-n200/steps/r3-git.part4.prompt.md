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
- 拥有 / 具有 → `have-91`, even though the lookup returns 拥有-01: never write 拥有-01. 某地 有 N 座 X → exist-91. When the location is a part of an object (X 的 正面 / 背面 / 周围 有 Y), the gold used have-91 :ARG1 X :ARG2 Y :place (正面); 中国 民间 有 一种 习俗 → have-91 :ARG1 习俗 :place (民间). - Part-locations (正面, 背面, 周围, 中间, 下方) go under `:place` on the event, and the whole object stays the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 硬币 :ARG2 Y :place (正面)). Do not make 正面 :part-of 硬币 the argument.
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
- 无需 / 不必 / 不用 + V → the verb with `:polarity -` and no 需要 node: 大部分 上班族 无需 上班 → (上班-01 :ARG0 上班族 :polarity -). 没有 必要 as the predicate stays 必要-01 :polarity -, with the needed event as :ARG0 (必要-01 has only ARG0): 没有 必要 用 系统 告知 市民 → (必要-01 :polarity - :ARG0 (告知-01 :ARG2 市民 :instrument 系统)).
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
- More senses PropBank has (runs wrote -00 or another sense): 倾泻-01 (山泥 倾泻 → :ARG1 山泥), 邻近-01 (ARG0 thing, ARG1 what it is near), 隔-01 (一 河 之 隔 的 深圳 → (city :ARG0-of (隔-01 :ARG1 河))), 排洪-01, 加大-01 (ARG1 thing increased), 准备-02, 参考-01 (ARG0 agent, ARG1 reference), 严重-01 (ARG0), 低落-01 (ARG0 士气), 精良-01 (ARG0), 困-01 (ARG1 trapped, ARG2 place), 提早-01 (ARG2 amount: 提早 45 分钟), 遇-01. 降 暴雨 → 降-01 :ARG1 暴雨 (place as :place), not 下-05 and not 降-03.
- N 年 一 遇 / once every N years → (遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant N :unit (年))) :aspect habitual); 每年 → :frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年))). 形容 X 是 / 为 Y → (形容-03 :ARG1 X :ARG2 Y), with no identity-91 inside.
- 首次 / 第一次 → :ord (ordinal-entity :value 1 :unit (次)), not :mod 首次.
- More `consecutive` cases (both runs again wrote and): 反对派 开始 联合 起来 ， 向 军政府 发起 进攻 → (consecutive :op1 联合-01 :op2 发起-01); 行动 继续 进行 ， X 于 2024 年 2 月 落入 Y 之 手 → (consecutive :op1 进行-01 :op2 落入-01). Whenever the second clause happens after the first, use consecutive. 浸泡: 洪水 浸泡 著 电梯 → (浸泡-01 :ARG1 电梯 :ARG2 洪水), never :ARG0 洪水.

## Edits so far (most recent last)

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
- applied add: both runs wrote -00 or wrong senses for these lemmas in doc 8
- applied add: runs wrote bare temporal-quantity, 五百年 nodes or identity-91; gold used rate-entity-91 and 形容 ARG2
- applied add: both runs wrote :mod 首次; gold and guidelines use :ord
- applied modify: runs used :ARG1 for 必要-01; PropBank and gold use :ARG0
- applied modify: both runs wrote 拥有-01 in doc 9; gold have-91
- applied add: doc 9 gold used consecutive twice; both runs wrote and and again wrote 浸泡 :ARG0

The practice material is given to you in 5 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

## Practice document 10 (zh-t0018)

The document, one sentence per line: the sentence number, a tab, its words.

1	世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的 3 次 无人机 空袭 事件 ， 当时 该 车队 正在 加沙 地带 中部 城市 代尔拜莱赫 提供 人道 粮食 援助 。
2	这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。
3	事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 人道 援助者 进行 袭击 ” 的 行为 是 不可 饶恕 的 ， 世界 各国 领袖 表示 震惊 并 谴责 空袭 事件 。
4	虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意外 ” 。
5	2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆发 。
6	此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。
7	至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 有 173 名 工作 人员 在 行动 中 身亡 。
8	事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援 物资 能够 不受 任何 阻碍 地 进入 加沙 ， 保证 加沙 地带 的 基本 生活 所需 水电 供应 ， 并 展开 人道主义 救援 。
9	临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”
10	据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。
11	世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲突 影响 的 灾民 和 难民 提供 食品 援助 。
12	事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工作 人员 的 安全 。
13	空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。
14	尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 救援 粮食 的 仓库 。
15	在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆 车 上 逃跑 并 用 无线电 向 上级 呼救 。
16	第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。
17	幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7 名 人道 工作者 全员 身亡 。
18	整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。
19	根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在 仓库 中 ， 而 世界 中央 厨房 的 车队 则 按照 事先 获得 以军 批准 的 路线 离开 仓库 ， 但 负责 确保 世界 中央 厨房 车队 行驶 路线 安全 的 部门 “为了确保交通路线安全”， 还是 向 无人机 操作员 下达 了 攻击 命令 。
20	世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （ deconflicted zone ） ” 对 车队 发动 了 袭击 。
21	调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北纬 31.4118 ° 东经 34.3231 ° [ 坐标 1 ] ， 第二次 是 北纬 31.4168 ° 东经 34.3290 ° [ 坐标 2 ] ， 而 第三次 是 北纬 31.4005 ° 东经 34.3115 ° [ 坐标 3 ] 。
22	第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。
23	根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ accessible road for humanitarian aid ） ” ， 第 三次 遇袭 地点 则 在 这条 公路 的 旁边 。
24	世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 ， 但 最终 全员 不治 身亡 。
25	遗体 被 运 至 加沙 南部 的 医院 。
26	4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。
27	遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大 双重 国籍 ， 另外 3 人 来自 英国 ， 其中 两名 遇难 的 英国 人 道工作者 曾 在 英国 皇家 海军 陆战队 服役 。
28	澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们 要求 展开 独立 调查 并 要求 美国 停止 为 以色列 提供 武器 。
29	世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 加沙 运送 救援 粮食 的 货船 船队 于 4 月 3 日 折返回 塞浦路斯 ， 该 船队 运载 的 约 240 公吨 粮食 即是 援助 粮 中 的 第二 批 ， 而 第一 批次 的 100 公吨 即是 本次 空袭 事件 前 经 加沙 北部 港口 卸下 的 那 一 批 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / 案
            :mod (s1y / 遇袭-00
                :ARG1 (s1v / 车队
                    :possessor (s1w / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :mod (s1h / 人道主义)))
                :place (s1g / local-region
                    :name (s1n5 / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1e / 事件
            :quant 3
            :unit (s1u / 次)
            :mod (s1k / 空袭-01
                :ARG0 (s1d / armed-organization
                    :name (s1n3 / name :op1 "国防军")
                    :possessor (s1o / country
                        :name (s1n4 / name :op1 "以色列")))
                :ARG1 s1v
                :instrument (s1r / 无人机)
                :mod (s1l / 连续)
                :temporal (s1t / date-entity
                    :year 2024
                    :month 4
                    :day 1
                    :dayperiod (s1p / 晚))
                :aspect performance))
        :aspect state)
    :op2 (s1pv / 提供-01
        :ARG0 s1v
        :ARG1 (s1ay / 援助-01
            :mod (s1rd / 人道)
            :ARG1 (s1f / 粮食)
            :aspect activity)
        :place (s1cy / city
            :name (s1n6 / name :op1 "代尔拜莱赫")
            :mod (s1m / 中部)
            :part-of (s1g2 / local-region
                :name (s1n7 / name :op1 "加沙" :op2 "地带")))
        :temporal (s1dw / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2z / 致使-01
    :ARG0 (s2a / 袭击
        :quant (s2d / 这)
        :unit (s2u / 场))
    :ARG1 (s2w / 工作者
        :quant 7
        :unit (s2u2 / 名)
        :mod (s2h / 人道)
        :possessor (s2v / 车队))
    :ARG2 (s2s / 身亡-01
        :ARG0 s2w
        :mod (s2q / 全员)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3w / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3w
            :ARG1 (s3h / 行动-01
                :mod (s3y / 援助-01
                    :mod (s3rd / 人道))
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带"))
                :possessor s3w)
            :aspect performance)
        :temporal (s3t / 后
            :op1 (s3f / 发生-01
                :ARG1 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3w
        :ARG1 (s3r / 饶恕-01
            :polarity -
            :ARG1 (s3b / 行为
                :mod (s3c / and
                    :op1 (s3z / 作为-02
                        :ARG0 (s3l / 粮食)
                        :ARG1 (s3k / 武器
                            :mod (s3m / 战争))
                        :aspect activity)
                    :op2 (s3q / 袭击-01
                        :ARG1 (s3o / 援助者
                            :mod (s3rd2 / 人道))
                        :aspect activity)))
            :aspect state)
        :aspect performance)
    :op3 (s3bz / 表示-01
        :ARG0 (s3ld / 领袖
            :possessor (s3gc / 各国
                :mod (s3sj / 世界)))
        :ARG1 (s3zj / 震惊-00
            :aspect state)
        :aspect performance)
    :op4 (s3xz / 谴责-01
        :ARG0 s3ld
        :ARG1 (s3ks / 事件
            :mod (s3kx / 空袭-01
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country
                :name (s4n / name :op1 "以色列"))
            :ARG1 (s4z / 责任)
            :mod (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 s4i
        :ARG1 (s4q / identity-91
            :ARG1 (s4k / 空袭-01
                :quant (s4zc / 这)
                :unit (s4u / 次)
                :aspect performance)
            :ARG2 (s4y / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4dz / 导致-01
                    :ARG0 (s4w / 以为-01
                        :ARG0 s4i
                        :ARG1 (s4h / 混入-01
                            :ARG0 (s4m / 成员
                                :mod (s4wz / 武装)
                                :possessor (s4hm / armed-organization
                                    :name (s4n2 / name :op1 "哈马斯")))
                            :ARG1 (s4v / 车队)
                            :aspect performance)
                        :mod (s4wu / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5x / event
            :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5y / 予以-01
        :ARG0 (s5i / country
            :name (s5n3 / name :op1 "以色列"))
        :ARG1 (s5r / 反击-01
            :ARG0 s5i
            :aspect performance)
        :mod (s5s / 随即)
        :aspect performance)
    :op3 (s5z / 宣战-01
        :ARG0 s5i
        :ARG1 s5h
        :aspect performance)
    :op4 (s5w / 爆发-01
        :ARG1 (s5k / war
            :name (s5n4 / name :op1 "以色列" :op2 "哈马斯" :op3 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region
        :name (s6n / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6j / 饥荒
        :mod (s6d / 大)
        :mod (s6r / 人为))
    :temporal (s6t / 后
        :op1 (s6c / 此))
    :cause (s6f / 封锁-01
        :ARG0 (s6i / country
            :name (s6n2 / name :op1 "以色列"))
        :ARG1 s6g
        :aspect activity)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7s / 身亡-01
    :ARG0 (s7w / 工作人员
        :quant 173
        :unit (s7u / 名)
        :possessor (s7o / international-organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7j / 简称-01
                :ARG2 (s7a / international-organization
                    :name (s7n2 / name :op1 "UNRWA")))
            :ARG0-of (s7t / 提供-01
                :ARG1 (s7y / 援助-01
                    :mod (s7h / 人道主义))
                :ARG2 (s7p / 平民
                    :place (s7g / local-region
                        :name (s7n3 / name :op1 "加沙")))
                :aspect activity)))
    :temporal (s7d / 至
        :op1 (s7e / date-entity
            :year 2024
            :month 4
            :day 2))
    :temporal (s7z / 中
        :op1 (s7x / 行动-01
            :aspect performance))
    :mod (s7i / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8y / 要求-01
    :ARG0 (s8f / 法官
        :ARG3-of (s8r / have-org-role-92
            :ARG2 (s8o / international-organization
                :name (s8n / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8c / 参与-01
            :ARG1 (s8s / 审理-01
                :ARG1 (s8k / 诉-00
                    :ARG0 (s8a / country
                        :name (s8n2 / name :op1 "南非"))
                    :ARG1 (s8x / 犯下-01
                        :ARG0 (s8i / country
                            :name (s8n3 / name :op1 "以色列"))
                        :ARG1 (s8z / 罪
                            :mod (s8m / 灭绝-01
                                :ARG1 (s8zz / 种族)))
                        :aspect performance)
                    :aspect activity)
                :aspect activity)
            :aspect activity))
    :ARG1 (s8b / and
        :op1 (s8b1 / 保证-01
            :ARG0 s8i
            :ARG1 (s8j / 进入-01
                :ARG1 (s8w / 物资
                    :mod (s8jy / 救援))
                :goal (s8g / local-region
                    :name (s8n4 / name :op1 "加沙"))
                :manner (s8zl / 阻碍-01
                    :polarity -
                    :quant (s8rh / 任何)
                    :aspect process)
                :aspect process)
            :aspect process)
        :op2 (s8b2 / 保证-01
            :ARG0 s8i
            :ARG1 (s8gy / 供应-01
                :ARG1 (s8sd / 水电
                    :mod (s8jb / 基本)
                    :purpose (s8sh / 生活))
                :place (s8gd / local-region
                    :name (s8n5 / name :op1 "加沙" :op2 "地带"))
                :aspect process)
            :aspect process)
        :op3 (s8b3 / 展开-01
            :ARG0 s8i
            :ARG1 (s8jj / 救援
                :mod (s8rd / 人道主义))
            :aspect process))
    :ARG2 s8i
    :temporal (s8t / temporal-quantity
        :quant 3
        :unit (s8u / 天)
        :mod (s8q / 前
            :op1 (s8e / 事发-01
                :aspect performance)))
    :aspect performance
    :ARG1-of (s8tt / 通过-01
        :ARG0 s8f
        :ARG1 (s8cp / 裁决
            :mod (s8ls / 临时))
        :manner (s8yz / 一致)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9c / 裁决
        :mod (s9l / 临时))
    :ARG1 (s9b / but-91
        :ARG1 (s9m / 面临-01
            :polarity -
            :ARG0 (s9g / local-region
                :name (s9n / name :op1 "加沙"))
            :ARG1 (s9w2 / 危机
                :mod (s9j / 大饥荒))
            :aspect state)
        :ARG2 (s9f / 发生-01
            :ARG1 (s9j2 / 大饥荒)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10g / 观察员
        :ARG3-of (s10r / have-org-role-92
            :ARG2 (s10o / international-organization
                :name (s10n / name :op1 "联合国"))))
    :ARG1 (s10a / and
        :op1 (s10s / 死亡-01
            :ARG0 (s10p / 人
                :quant 31
                :place (s10l / local-region
                    :name (s10n2 / name :op1 "加沙")))
            :cause (s10c / or
                :op1 (s10y / 营养不良-01
                    :aspect state)
                :op2 (s10t / 脱水-01
                    :aspect state))
            :aspect performance)
        :op2 (s10i / include-91
            :ARG1 (s10q / person
                :quant 27
                :ARG1-of (s10d / identity-91
                    :ARG2 (s10k / 儿童)))
            :ARG2 s10p))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11w / international-organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11z / 组织
            :mod (s11h / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11n2 / name :op1 "何塞" :op2 "安德烈斯")
                    :ARG1-of (s11d / identity-91
                        :ARG2 (s11b / and
                            :op1 (s11cs / 厨师
                                :mod (s11zm / 著名))
                            :op2 (s11bl / 老板
                                :mod (s11cg / 餐馆)))))
                :aspect performance))
        :aspect state)
    :op2 (s11f / 致力于-01
        :ARG0 s11w
        :ARG1 (s11t / 提供-01
            :ARG1 (s11y / 援助-01
                :mod (s11sp / 食品))
            :ARG2 (s11e / and
                :op1 (s11zm2 / 灾民)
                :op2 (s11nm / 难民)
                :ARG1-of (s11yx / 影响-01
                    :ARG0 (s11o / or
                        :op1 (s11zh / 灾害
                            :mod (s11zr / 自然))
                        :op2 (s11cc / 冲突
                            :mod (s11wz / 武装)))
                    :aspect state))
            :place (s11gd / 各地
                :mod (s11sj / 世界))
            :aspect habitual)
        :aspect habitual))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :possessor (s12d / armed-organization
                :name (s12n / name :op1 "国防军")
                :possessor (s12o / country
                    :name (s12n2 / name :op1 "以色列"))))
        :ARG1 (s12q / 汽车
            :possessor (s12w / international-organization
                :name (s12n3 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / temporal-quantity
            :quant 2
            :unit (s12u / 天)
            :mod (s12r / 前
                :op1 (s12e / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s12c / 投诉-01
        :ARG0 s12w
        :ARG2 s12o
        :mod (s12l / 立刻)
        :aspect performance)
    :op3 (s12y / 要求-01
        :ARG0 s12w
        :ARG1 (s12b / 保障-01
            :ARG1 (s12z / 安全
                :possessor (s12g / 工作人员
                    :mod (s12h / 人道)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13w / international-organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13y / 约
            :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13v / 用于-01
            :ARG2 (s13j / 救援
                :mod (s13rd / 人道主义))))
    :source (s13h / 货船
        :place (s13p / 港口
            :mod (s13b / 北部)
            :part-of (s13g / local-region
                :name (s13n2 / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13t / temporal-quantity
        :quant 1
        :unit (s13u2 / 小时)
        :mod (s13q / 前
            :op1 (s13e / 发生-01
                :ARG1 (s13k / 空袭)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14z / 组织
            :mod (s14g / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14j / 救援))
            :aspect activity))
    :ARG1 (s14c / 仓库
        :place (s14d / city
            :name (s14n / name :op1 "代尔拜莱赫"))
        :ARG0-of (s14e / 用以-01
            :ARG1 (s14f / 存放-01
                :ARG1 (s14l / 粮食
                    :mod (s14j2 / 救援))
                :aspect activity)))
    :companion (s14v / 车队
        :ARG0-of (s14s / 护送-01
            :ARG1 s14h
            :aspect activity)
        :ARG1-of (s14zu / 组成-01
            :ARG0 (s14qc / 汽车
                :quant 3
                :unit (s14u2 / 辆))
            :aspect state))
    :temporal (s14t / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15m / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15x / 小型)
            :mod (s15j / 精确制导)
            :possessor (s15w / 无人机
                :possessor (s15y / 军队
                    :possessor (s15i / country
                        :name (s15n / name :op1 "以色列")))))
        :ARG1 (s15q / 汽车
            :ord (s15o / ordinal-entity
                :value 1)
            :unit (s15u / 辆))
        :mod (s15s / 首先)
        :aspect performance)
    :op2 (s15c / 移动-01
        :ARG0 (s15r / 人员
            :ARG0-of (s15z / 存活-01
                :aspect performance))
        :goal (s15e / 车
            :ord (s15o2 / ordinal-entity
                :value 2)
            :unit (s15u2 / 辆))
        :aspect performance)
    :op3 (s15t / 逃跑-01
        :ARG0 s15r
        :aspect performance)
    :op4 (s15h / 呼救-01
        :ARG0 s15r
        :instrument (s15k / 无线电)
        :ARG2 (s15g / 上级)
        :aspect performance)
    :temporal (s15b / 后
        :op1 (s15f / and
            :op1 (s15v / 卸下-01
                :ARG0 (s15cd / 车队)
                :ARG1 (s15l / 粮食)
                :aspect performance)
            :op2 (s15lk / 离开-01
                :ARG0 s15cd
                :ARG1 (s15ck / 仓库)
                :aspect performance))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16m / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity
                :value 2)
            :unit (s16u / 辆))
        :mod (s16y / 也)
        :temporal (s16b / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16t / temporal-quantity
                    :quant 数十
                    :unit (s16s / 秒钟))
                :aspect performance))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16w / 位置
            :mod (s16j / 击毁-01
                :ARG1 (s16q / 汽车
                    :ord (s16o2 / ordinal-entity
                        :value 1)
                    :unit (s16u2 / 辆))
                :aspect performance))
        :ARG2 (s16k / distance-quantity
            :quant (s16z / 约
                :op1 900)
            :unit (s16m2 / 米)
            :mod (s16r / 仅有))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17m / 移动-01
        :ARG0 (s17x / 幸存者)
        :goal (s17c / 汽车
            :ord (s17o / ordinal-entity
                :value 3)
            :unit (s17u / 辆))
        :purpose (s17t / 逃命-01
            :ARG1-of (s17j / 继续-01
                :aspect process)
            :aspect activity)
        :aspect performance)
    :ARG2 (s17a / and
        :op1 (s17z / 遭到-01
            :ARG0 s17x
            :ARG1 (s17y / 袭击-01
                :ARG0 (s17w / 无人机)
                :ord (s17o2 / ordinal-entity
                    :value 3
                    :unit (s17u2 / 次))
                :aspect performance)
            :temporal (s17h / 后
                :op1 (s17q / 驶离-01
                    :ARG0 s17x
                    :ARG1 (s17d / 地点
                        :mod (s17r / 袭击-01
                            :ARG1 (s17e / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2)
                                :unit (s17u3 / 辆))
                            :aspect performance))
                    :extent (s17k / distance-quantity
                        :quant (s17v / 约
                            :op1 1.6)
                        :unit (s17g / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17s / 身亡-01
            :ARG0 (s17f / 工作者
                :quant 7
                :unit (s17u4 / 名)
                :mod (s17rd / 人道)
                :possessor (s17cd / 车队))
            :mod (s17qy / 全员)
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18z / 长达-01
        :ARG0 (s18j / 距离
            :mod (s18t / 整个)
            :mod (s18e / 逃离-01
                :ARG1 (s18zs / 追杀-01
                    :aspect activity)
                :aspect activity))
        :ARG1 (s18k / distance-quantity
            :quant 2.43
            :unit (s18g / 公里))
        :aspect state)
    :op2 (s18m / 命中-01
        :ARG1 (s18c / 车
            :quant (s18q / 每)
            :unit (s18u / 辆))
        :mod (s18jq / 几乎)
        :mod (s18jc / 精确)
        :temporal (s18zj / 中
            :op1 (s18gc / 过程))
        :aspect performance)
    :op3 (s18m2 / 命中-01
        :ARG1 (s18c2 / 车
            :ord (s18o / ordinal-entity
                :value 2)
            :unit (s18u2 / 辆))
        :mod (s18zj2 / 直接)
        :mod (s18gg / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19d / 得到-01
            :ARG0 (s19y / 军队
                :possessor (s19i / country
                    :name (s19n / name :op1 "以色列")))
            :ARG1 (s19q / 情报
                :ARG0-of (s19c / 称-01
                    :ARG1 (s19f / 发现-01
                        :ARG0 s19y
                        :ARG1 (s19h / 混-00
                            :ARG0 (s19r / 人员
                                :quant 1
                                :unit (s19u / 名)
                                :mod (s19w / 武装)
                                :ARG0-of (s19c2 / 持有-01
                                    :ARG1 (s19g / 枪械)
                                    :aspect state))
                            :place (s19hc / 货车
                                :mod (s19gy / 该))
                            :aspect state)
                        :temporal (s19dd / 当时)
                        :aspect performance)
                    :aspect performance))
            :ARG1-of (s19sh / have-source-91
                :ARG2 s19y)
            :aspect performance)
        :op2 (s19t / 停留-01
            :ARG0 (s19e / and
                :op1 s19r
                :op2 s19hc)
            :place (s19k / 仓库)
            :aspect state)
        :op3 (s19l / 离开-01
            :ARG0 (s19v / 车队
                :possessor (s19o / international-organization
                    :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19k
            :manner (s19m / 按照-01
                :ARG1 (s19p / 路线
                    :ARG1-of (s19z / 批-01
                        :ARG0 s19y
                        :mod (s19sx / 事先)
                        :aspect performance)))
            :aspect performance))
    :ARG2 (s19x / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19qb / 确保-01
                    :ARG1 (s19aq / 安全
                        :possessor (s19xl / 路线
                            :possessor s19v))
                    :aspect process)
                :aspect state))
        :ARG1 (s19mm / 命令
            :mod (s19gj / 攻击))
        :ARG2 (s19cz / 操作员
            :mod (s19wj / 无人机))
        :purpose (s19qq / 确保-01
            :ARG1 (s19aa / 安全
                :possessor (s19jt / 交通路线))
            :aspect process)
        :mod (s19hs / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20w / international-organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20h / have-concessive-condition-91
        :ARG1 (s20f / 发动-01
            :ARG0 (s20y / 军队
                :possessor (s20i / country
                    :name (s20n2 / name :op1 "以色列")))
            :ARG1 (s20x / 袭击-01
                :ARG1 (s20c / 车队)
                :aspect performance)
            :place (s20d / 地带
                :mod (s20q / 去冲突)
                :ARG1-of (s20k / 控制-01
                    :ARG0 s20y
                    :aspect state)
                :ARG1-of (s20e / identity-91
                    :ARG2 (s20zz / zone
                        :mod (s20dc / deconflicted))))
            :mod (s20hs / 还是)
            :aspect performance)
        :ARG2 (s20p / 印有-01
            :ARG1 (s20b / 标志
                :possessor (s20t / 团体
                    :mod (s20g / 该)))
            :place (s20a / and
                :op1 (s20ds / 车顶
                    :possessor (s20qc / 汽车
                        :possessor s20c))
                :op2 (s20cm / 侧面
                    :possessor s20qc))
            :manner (s20qx / 清楚)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21n / name :op1 "啤令猫")
            :mod (s21d / 调查)
            :mod (s21b / 报导))
        :ARG1 (s21y / 影像)
        :aspect performance)
    :op2 (s21r / 报导-01
        :ARG0 s21o
        :ARG1 (s21j / 具有-01
            :ARG0 (s21k / 空袭
                :quant (s21z / 这)
                :unit (s21u / 次))
            :ARG1 (s21t / 特征
                :possessor (s21kj / 空袭
                    :mod (s21jz / 精准)
                    :possessor (s21i / country
                        :name (s21n2 / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (s21c1 / identity-91
        :ARG1 (s21c / 坐标
            :mod (s21q / 全球定位)
            :possessor (s21k1 / 空袭
                :ord (s21o1 / ordinal-entity
                    :value 1
                    :unit (s21u1 / 次))))
        :ARG2 (s21l / and
            :op1 (s21bw / 北纬
                :quant 31.4118
                :unit (s21du / °))
            :op2 (s21dj / 东经
                :quant 34.3231
                :unit (s21du2 / °))
            :ARG1-of (s21g1 / identity-91
                :ARG2 (s21zb1 / 坐标
                    :quant 1)))
        :aspect state)
    :op4 (s21c2 / identity-91
        :ARG1 (s21k2 / 空袭
            :ord (s21o2 / ordinal-entity
                :value 2
                :unit (s21u3 / 次)))
        :ARG2 (s21l2 / and
            :op1 (s21bw2 / 北纬
                :quant 31.4168
                :unit (s21du3 / °))
            :op2 (s21dj2 / 东经
                :quant 34.3290
                :unit (s21du4 / °))
            :ARG1-of (s21g2 / identity-91
                :ARG2 (s21zb2 / 坐标
                    :quant 2)))
        :aspect state)
    :op5 (s21c3 / identity-91
        :ARG1 (s21k3 / 空袭
            :ord (s21o3 / ordinal-entity
                :value 3
                :unit (s21u5 / 次)))
        :ARG2 (s21l3 / and
            :op1 (s21bw3 / 北纬
                :quant 31.4005
                :unit (s21du5 / °))
            :op2 (s21dj3 / 东经
                :quant 34.3115
                :unit (s21du6 / °))
            :ARG1-of (s21g3 / identity-91
                :ARG2 (s21zb3 / 坐标
                    :quant 3)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG1 (s22w / 位置
            :possessor (s22k / 空袭
                :ord (s22o / ordinal-entity
                    :value 2
                    :unit (s22u / 次))))
        :ARG2 (s22k1 / 空袭
            :ord (s22o1 / ordinal-entity
                :value 1
                :unit (s22u1 / 次)))
        :extent (s22d / distance-quantity
            :quant 800
            :unit (s22m / 米))
        :aspect state)
    :op2 (s22g / 隔-00
        :ARG1 (s22k3 / 空袭
            :ord (s22o3 / ordinal-entity
                :value 3
                :unit (s22u3 / 次)))
        :ARG2 (s22w2 / 位置
            :possessor (s22k2 / 空袭
                :ord (s22o2 / ordinal-entity
                    :value 2
                    :unit (s22u2 / 次))))
        :extent (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22m2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23h / 获-01
        :ARG0 (s23d / 道路
            :place-of? (s23dz / 地点
                :mod (s23y / 遇袭-00
                    :quant 2
                    :unit (s23u / 次)
                    :mod (s23t / 头)
                    :aspect performance)))
        :ARG1 (s23z / 指定-01
            :ARG0 (s23i / country
                :name (s23n / name :op1 "以色列"))
            :ARG1 s23d
            :ARG2 (s23r / road
                :name (s23n2 / name :op1 "人道主义" :op2 "援助" :op3 "可用" :op4 "道路")
                :ARG1-of (s23e / identity-91
                    :ARG2 (s23r2 / road
                        :name (s23n3 / name :op1 "accessible" :op2 "road" :op3 "for" :op4 "humanitarian" :op5 "aid"))))
            :aspect performance)
        :ARG1-of (s23s / have-source-91
            :ARG2 (s23o / international-organization
                :name (s23n4 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23g / identity-91
                    :ARG2 (s23o2 / international-organization
                        :name (s23n5 / name :op1 "OCHA")))))
        :aspect performance)
    :op2 (s23w / 位于-01
        :ARG0 (s23k / 地点
            :mod (s23y2 / 遇袭-00
                :ord (s23o3 / ordinal-entity
                    :value 3
                    :unit (s23u2 / 次))
                :aspect performance))
        :ARG1 (s23p / 旁边
            :op1 (s23l / 公路
                :quant (s23zc / 这)
                :unit (s23u3 / 条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24r / organization
            :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24h / 人道)
            :possessor (s24o / international-organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24c / 穿着-01
                :ARG1 (s24z / 装备
                    :mod (s24y / 保护))
                :aspect state))
        :ARG2 (s24k / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24d / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect process)
        :aspect performance)
    :ARG2 (s24s / 不治身亡-01
        :ARG0 s24w
        :mod (s24j / 最终)
        :mod (s24qy / 全员)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25w / 遗体)
    :ARG2 (s25h / 医院
        :place (s25n / 南部
            :part-of (s25g / local-region
                :name (s25n2 / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运-02
        :ARG1 (s26w / 遗体
            :possessor (s26g / 工作人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26j / 外籍)))
        :ARG2 (s26q / 原居国)
        :path (s26e / country
            :name (s26n / name :op1 "埃及"))
        :temporal (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :ARG2 (s26z / 葬-01
        :ARG1 (s26k / 雇员
            :mod (s26b / country
                :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26r / local-region
            :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / include-91
        :ARG1 (s27b / and
            :op1 (s27p1 / 人
                :quant 1
                :ARG1-of (s27d1 / identity-91
                    :ARG2 (s27pp / person
                        :mod (s27bl / country
                            :name (s27n / name :op1 "巴勒斯坦"))
                        :ARG0-of (s27ju / 居于-00
                            :place (s27ct / city
                                :name (s27n2 / name :op1 "拉法" :op2 "市")
                                :part-of (s27nb / 南部
                                    :part-of (s27g / local-region
                                        :name (s27n3 / name :op1 "加沙"))))
                            :aspect state))))
            :op2 (s27p2 / 人
                :quant 1
                :ARG0-of (s27l2 / 来自-01
                    :ARG1 (s27c2 / country
                        :name (s27n4 / name :op1 "波兰"))
                    :aspect state))
            :op3 (s27p3 / 人
                :quant 1
                :ARG0-of (s27l3 / 来自-01
                    :ARG1 (s27c3 / country
                        :name (s27n5 / name :op1 "澳大利亚"))
                    :aspect state))
            :op4 (s27p4 / 人
                :quant 1
                :ARG1-of (s27h4 / have-91
                    :ARG2 (s27gj / 国籍
                        :mod (s27sc / 双重)
                        :mod (s27an / and
                            :op1 (s27na1 / nationality
                                :name (s27n6 / name :op1 "美国"))
                            :op2 (s27na2 / nationality
                                :name (s27n7 / name :op1 "加拿大"))))
                    :aspect state))
            :op5 (s27p5 / 人
                :quant 3
                :mod (s27ly / 另外)
                :ARG0-of (s27l5 / 来自-01
                    :ARG1 (s27c5 / country
                        :name (s27n8 / name :op1 "英国"))
                    :aspect state)))
        :ARG2 (s27z / 遇难者))
    :op2 (s27f / 服役-01
        :ARG0 (s27w / 工作者
            :quant 2
            :unit (s27u / 名)
            :mod (s27y / 遇难)
            :mod (s27c6 / country
                :name (s27n9 / name :op1 "英国"))
            :mod (s27h / 人道))
        :place (s27m / military
            :name (s27n10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect state))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28y / 要求-01
        :ARG0 (s28j / 家属
            :possessor (s28w / 工作者
                :mod (s28na / nationality
                    :name (s28n / name :op1 "澳大利亚"))
                :mod (s28h / 人道)))
        :ARG1 (s28d / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28s / 涉及-01
                    :ARG0 (s28e / 事件)
                    :ARG1 (s28z / 罪行
                        :mod (s28zz / 战争))
                    :aspect state))
            :aspect process)
        :aspect performance)
    :op2 (s28c / contrast-91
        :ARG1 s28y
        :ARG2 (s28jj / 拒绝-01
            :ARG0 (s28j2 / 家属
                :possessor (s28w2 / 工作者
                    :mod (s28na2 / nationality
                        :name (s28n2 / name :op1 "美加"))
                    :mod (s28h2 / 人道)))
            :ARG1 (s28jr / 接受-01
                :ARG0 s28j2
                :ARG1 (s28dq / 道歉-01
                    :ARG0 (s28i / country
                        :name (s28n3 / name :op1 "以色列")))
                :aspect performance)
            :aspect performance))
    :op3 (s28y2 / 要求-01
        :ARG0 s28j2
        :ARG1 (s28zk / 展开-01
            :ARG1 (s28dc / 调查-01
                :mod (s28dl / 独立)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op4 (s28y3 / 要求-02
        :ARG0 s28j2
        :ARG1 (s28m / country
            :name (s28n4 / name :op1 "美国"))
        :ARG2 (s28tz / 停止-01
            :ARG0 s28m
            :ARG1 (s28tg / 提供-01
                :ARG0 s28m
                :ARG1 (s28wq / 武器)
                :ARG2 s28i
                :aspect activity)
            :aspect process)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29j / 计划-01
        :ARG0 (s29w / international-organization
            :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29x / 协调-01
            :ARG1 (s29g / 供应-01
                :ARG1 (s29f / 粮食
                    :quant 340
                    :unit (s29u / 公吨))
                :ARG2 (s29p / 平民
                    :place (s29gz / local-region
                        :name (s29n2 / name :op1 "加沙")))
                :aspect process)
            :aspect process)
        :aspect endeavor)
    :ARG2 (s29a / and
        :op1 (s29z / 折返-01
            :ARG0 (s29cd / 船队
                :mod (s29cm / 货船)
                :ord (s29o / ordinal-entity
                    :value 2
                    :unit (s29u2 / 队))
                :ARG0-of (s29q / 前往-01
                    :ARG1 s29gz
                    :purpose (s29y / 运送-01
                        :ARG1 (s29j2 / 粮食
                            :mod (s29yj / 救援))
                        :aspect process)
                    :aspect activity))
            :goal (s29c / country
                :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29t / date-entity
                :month 4
                :day 3)
            :temporal (s29h / 后
                :op1 (s29s / 宣布-01
                    :ARG0 s29w
                    :ARG1 (s29zt / 暂停-01
                        :ARG0 s29w
                        :ARG1 (s29xd / 行动-01
                            :mod (s29rd / 人道主义)
                            :place s29gz)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29i1 / identity-91
            :ARG1 (s29f2 / 粮食
                :quant (s29ya / 约
                    :op1 240)
                :unit (s29u3 / 公吨)
                :ARG1-of (s29yz / 运载-01
                    :ARG0 (s29cd2 / 船队
                        :mod (s29gd / 该))
                    :aspect activity))
            :ARG2 (s29pb / 批
                :ord (s29o2 / ordinal-entity
                    :value 2)
                :part-of (s29yl / 粮
                    :mod (s29yy / 援助)))
            :aspect state)
        :op3 (s29i2 / identity-91
            :ARG1 (s29pc / 批次
                :ord (s29o3 / ordinal-entity
                    :value 1)
                :quant 100
                :unit (s29u4 / 公吨))
            :ARG2 (s29pd / 批
                :mod (s29na / 那)
                :ARG1-of (s29xz / 卸下-01
                    :path (s29gb / 港口
                        :mod (s29bu / 北部)
                        :part-of (s29gq / local-region
                            :name (s29n4 / name :op1 "加沙")))
                    :temporal (s29qc / 前
                        :op1 (s29kz / 事件
                            :mod (s29kx / 空袭-01
                                :aspect performance)))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1y)
               (s1t :overlap s1k)
               (s1k :overlap s1pv)
               (document-creation-time :before s2s)
               (s2s :after s1k)
               (document-creation-time :before s3x)
               (s3x :after s2s)
               (s3x :overlap s3p)
               (s3x :before s3i)
               (s3i :overlap s3bz)
               (document-creation-time :before s4c)
               (s4c :before s4j)
               (s5d :overlap s5f)
               (document-creation-time :before s5f)
               (s5f :before s5y)
               (s5y :overlap s5z)
               (s5z :before s5w)
               (document-creation-time :before s6m)
               (s6m :after s5w)
               (document-creation-time :before s7s)
               (document-creation-time :before s8y)
               (s8y :after s8tt)
               (s8y :before s1k)
               (document-creation-time :before s9w)
               (document-creation-time :before s10b)
               (document-creation-time :overlap s11i)
               (document-creation-time :before s12k)
               (s12k :before s12c)
               (document-creation-time :before s13x)
               (s13x :before s1k)
               (s14t :after s13x)
               (document-creation-time :before s14q)
               (document-creation-time :before s15m)
               (s15b :before s15m)
               (s15m :before s15c)
               (s15c :before s15t)
               (s15t :before s15h)
               (document-creation-time :before s16m)
               (s16m :after s15m)
               (document-creation-time :before s17m)
               (s17m :before s17z)
               (s17z :before s17s)
               (document-creation-time :before s18z)
               (document-creation-time :before s19d)
               (document-creation-time :before s19x)
               (document-creation-time :before s20z)
               (s20z :after s20f)
               (document-creation-time :before s21f)
               (document-creation-time :overlap s22x)
               (document-creation-time :before s23h)
               (document-creation-time :overlap s23w)
               (document-creation-time :before s24m)
               (s24m :before s24s)
               (document-creation-time :before s25y)
               (s26d :overlap s26y)
               (document-creation-time :before s26y)
               (document-creation-time :before s26z)
               (document-creation-time :before s27f)
               (document-creation-time :overlap s27i)
               (document-creation-time :before s28y)
               (document-creation-time :before s28jj)
               (document-creation-time :before s28y2)
               (document-creation-time :before s29j)
               (s29t :overlap s29z)
               (s29s :before s29z)
               (document-creation-time :before s29s))
    :modal ((root :modal author)
            (author :full-affirmative s1y)
            (author :full-affirmative s1k)
            (author :full-affirmative s1pv)
            (author :full-affirmative s2z)
            (author :full-affirmative s2s)
            (author :full-affirmative s3x)
            (author :full-affirmative s3p)
            (author :full-affirmative s3i)
            (author :full-negative s3r)
            (author :full-affirmative s3bz)
            (author :full-affirmative s3xz)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s5f)
            (author :full-affirmative s5y)
            (author :full-affirmative s5z)
            (author :full-affirmative s5w)
            (author :full-affirmative s6m)
            (author :full-affirmative s6f)
            (author :full-affirmative s7s)
            (author :full-affirmative s8y)
            (author :full-affirmative s8tt)
            (author :full-affirmative s8b1)
            (author :full-affirmative s8b2)
            (author :full-affirmative s8b3)
            (author :full-affirmative s9w)
            (author :full-negative s9m)
            (author :full-affirmative s9f)
            (author :full-affirmative s10b)
            (author :full-affirmative s10s)
            (author :full-affirmative s11i)
            (author :full-affirmative s11f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12c)
            (author :full-affirmative s12y)
            (author :full-affirmative s13x)
            (author :full-affirmative s14q)
            (author :full-affirmative s15m)
            (author :full-affirmative s15c)
            (author :full-affirmative s15t)
            (author :full-affirmative s15h)
            (author :full-affirmative s16m)
            (author :full-affirmative s16l)
            (author :full-affirmative s17m)
            (author :full-affirmative s17z)
            (author :full-affirmative s17s)
            (author :full-affirmative s18z)
            (author :full-affirmative s18m)
            (author :full-affirmative s18m2)
            (author :full-affirmative s19d)
            (author :full-affirmative s19x)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s21f)
            (author :full-affirmative s21r)
            (author :full-affirmative s22x)
            (author :full-affirmative s22g)
            (author :full-affirmative s23h)
            (author :full-affirmative s23w)
            (author :full-affirmative s24m)
            (author :full-affirmative s24s)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26z)
            (author :full-affirmative s27f)
            (author :full-affirmative s27i)
            (author :full-affirmative s28y)
            (author :full-affirmative s28jj)
            (author :full-affirmative s28y2)
            (author :full-affirmative s28y3)
            (author :full-affirmative s29j)
            (author :full-affirmative s29z)
            (author :full-affirmative s29s))
    :coref ((s1v :same-entity s2w)
            (s1e :same-event s2a)
            (s1w :same-entity s3w)
            (s1e :same-event s4k)
            (s14z :same-entity s13w)
            (s1k :same-event s21k)
            (s15d :subset-of s1k)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / 案
            :mod (s1y / 遇袭-00
                :ARG1 (s1v / 车队
                    :possessor (s1h / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :ARG1-of (s1i2 / identity-91
                            :ARG2 (s1z / 组织
                                :mod (s1m / 人道主义)))))
                :place (s1g / local-region
                    :name (s1n2 / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1e / 事件
            :mod (s1s / 空袭-01
                :ARG0 (s1f / armed-organization
                    :name (s1n3 / name :op1 "国防军")
                    :possessor (s1o / country
                        :name (s1n4 / name :op1 "以色列")))
                :ARG1 s1v
                :mod (s1l / 连续)
                :frequency 3
                :unit (s1u / 次)
                :temporal (s1d / date-entity
                    :year 2024
                    :month 4
                    :day 1
                    :dayperiod (s1w / 晚))
                :aspect performance))
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1v
        :ARG1 (s1x / 援助-01
            :mod (s1r / 人道)
            :ARG1 (s1ld / 粮食))
        :place (s1ct / city
            :name (s1n5 / name :op1 "代尔拜莱赫")
            :part-of (s1md / 中部
                :part-of (s1g2 / local-region
                    :name (s1n6 / name :op1 "加沙" :op2 "地带"))))
        :temporal (s1t / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2z / 致使-01
    :ARG0 (s2a / 袭击-01
        :mod (s2t / 这场)
        :aspect performance)
    :ARG1 (s2w / 工作者
        :quant 7
        :unit (s2u / 名)
        :mod (s2r / 人道)
        :possessor (s2v / 车队))
    :ARG2 (s2s / 身亡-01
        :ARG0 s2w
        :mod (s2q / 全员)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3x / 行动
                :mod (s3y / 援助-01
                    :mod (s3r / 人道))
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect process)
        :temporal (s3q / 后
            :op1 (s3h / 发生-01
                :ARG1 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3o
        :ARG1 (s3f / 饶恕-01
            :polarity -
            :ARG1 (s3b / 行为
                :mod (s3d / and
                    :op1 (s3w / 作为-02
                        :ARG0 (s3l / 粮食)
                        :ARG1 (s3m / 武器
                            :mod (s3k / 战争))
                        :aspect activity)
                    :op2 (s3j / 袭击-01
                        :ARG1 (s3i / 援助者
                            :mod (s3r2 / 人道))
                        :aspect activity)))
            :aspect state)
        :aspect performance)
    :op3 (s3c / 表示-01
        :ARG0 (s3ld / 领袖
            :mod (s3gj / 各国)
            :mod (s3sj / 世界))
        :ARG1 (s3zj / 震惊-01
            :ARG0 s3ld
            :aspect state)
        :aspect performance)
    :op4 (s3g2 / 谴责-01
        :ARG0 s3ld
        :ARG1 (s3ks / 事件
            :mod (s3kk / 空袭-01
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4o / country
                :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :mod (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4o
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 s4o
        :ARG1 (s4i / identity-91
            :ARG1 (s4s / 空袭-01
                :mod (s4t / 这次)
                :aspect performance)
            :ARG2 (s4y / 意外
                :mod (s4u / 不幸)
                :ARG1-of (s4k / 导致-01
                    :ARG0 (s4m / 以为-01
                        :ARG0 s4o
                        :ARG1 (s4h / 混入-01
                            :ARG0 (s4x / 成员
                                :mod (s4w / 武装)
                                :mod (s4q / armed-organization
                                    :name (s4n2 / name :op1 "哈马斯")))
                            :ARG2 (s4v / 车队)
                            :aspect performance)
                        :mod (s4e / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5y / 予以-01
        :ARG0 (s5c / country
            :name (s5n3 / name :op1 "以色列"))
        :ARG1 (s5r / 反击-01
            :ARG0 s5c
            :ARG1 s5e
            :aspect performance)
        :mod (s5s / 随即)
        :aspect performance)
    :op3 (s5w / 宣战-01
        :ARG0 s5c
        :ARG1 s5h
        :aspect performance)
    :op4 (s5b / 爆发-01
        :ARG1 (s5z / war
            :name (s5n4 / name :op1 "以色列" :op2 "哈马斯" :op3 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region
        :name (s6n / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6j / 饥荒
        :mod (s6d / 大)
        :mod (s6r / 人为))
    :cause (s6f / 封锁-01
        :ARG0 (s6c / country
            :name (s6n2 / name :op1 "以色列"))
        :ARG1 s6g
        :aspect activity)
    :temporal (s6h / 后
        :op1 (s6t / 此))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7s / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7u / 名)
        :mod (s7w / 工作)
        :possessor (s7o / international-organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG0-of (s7t / 提供-01
                :ARG1 (s7y / 援助-01
                    :mod (s7m / 人道主义))
                :ARG2 (s7c / 平民
                    :possessor (s7g / local-region
                        :name (s7n2 / name :op1 "加沙")))
                :aspect activity)
            :ARG1-of (s7j / 简称-01
                :ARG2 (s7a / organization
                    :name (s7n3 / name :op1 "UNRWA")))))
    :place (s7x / 行动)
    :temporal (s7z / 至
        :op1 (s7d / date-entity
            :year 2024
            :month 4
            :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8t / 通过-01
        :ARG0 (s8j / 法官
            :ARG3-of (s8o / have-org-role-92
                :ARG2 (s8i / international-organization
                    :name (s8n / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8s / 审理-01
                :ARG1 (s8k / 诉-00
                    :ARG0 (s8c / country
                        :name (s8n2 / name :op1 "南非"))
                    :ARG1 (s8e / country
                        :name (s8n3 / name :op1 "以色列"))
                    :ARG2 (s8f / 犯下-01
                        :ARG0 s8e
                        :ARG1 (s8z / 罪
                            :mod (s8m / 灭绝-01
                                :ARG1 (s8r / 种族)
                                :aspect process))
                        :aspect performance)
                    :aspect activity)
                :aspect activity))
        :ARG1 (s8l / 裁决
            :mod (s8q / 临时))
        :manner (s8y / 一致)
        :temporal (s8w / temporal-quantity
            :quant 3
            :unit (s8u / 天)
            :mod (s8b / 前
                :op1 (s8h / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s8d / 要求-02
        :ARG0 s8l
        :ARG1 s8e
        :ARG2 (s8x / and
            :op1 (s8g / 保证-01
                :ARG0 s8e
                :ARG1 (s8v / 进入-01
                    :ARG1 (s8wz / 物资
                        :mod (s8jy / 救援))
                    :ARG2 (s8gz / local-region
                        :name (s8n4 / name :op1 "加沙"))
                    :manner (s8zz / 阻碍-01
                        :polarity -
                        :mod (s8rr / 任何)
                        :aspect process)
                    :aspect process)
                :aspect process)
            :op2 (s8g2 / 保证-01
                :ARG0 s8e
                :ARG1 (s8gy / 供应-01
                    :ARG1 (s8sd / 水电
                        :mod (s8sx / 所需
                            :mod (s8sh / 生活
                                :mod (s8jb / 基本))))
                    :place (s8dq / local-region
                        :name (s8n5 / name :op1 "加沙" :op2 "地带"))
                    :aspect process)
                :aspect process)
            :op3 (s8z2 / 展开-01
                :ARG0 s8e
                :ARG1 (s8jj / 救援-01
                    :mod (s8rd / 人道主义))
                :aspect process))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9x / 写道-01
    :ARG2 (s9l / 裁决
        :mod (s9q / 临时))
    :ARG1 (s9a / and
        :op1 (s9m / 面临-01
            :polarity -
            :ARG0 (s9g / local-region
                :name (s9n / name :op1 "加沙"))
            :ARG1 (s9w / 危机
                :mod (s9j / 大饥荒))
            :aspect state)
        :op2 (s9f / 发生-01
            :ARG1 (s9j2 / 大饥荒)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10g / 观察员
        :ARG3-of (s10o / have-org-role-92
            :ARG2 (s10i / international-organization
                :name (s10n / name :op1 "联合国"))))
    :ARG1 (s10a / and
        :op1 (s10s / 死亡-01
            :ARG0 (s10p / 人
                :quant 31)
            :place (s10c / local-region
                :name (s10n2 / name :op1 "加沙"))
            :cause (s10r / or
                :op1 (s10y / 营养不良-01
                    :aspect state)
                :op2 (s10t / 脱水-01
                    :aspect state))
            :aspect performance)
        :op2 (s10k / include-91
            :ARG1 (s10q / 人
                :quant 27
                :ARG1-of (s10d / identity-91
                    :ARG2 (s10e / 儿童)
                    :aspect state))
            :ARG2 s10p))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / international-organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11z / 组织
            :mod (s11m / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11n2 / name :op1 "何塞" :op2 "安德烈斯")
                    :ARG1-of (s11i2 / identity-91
                        :ARG2 (s11y / and
                            :op1 (s11c2 / 厨师
                                :mod (s11d / 著名))
                            :op2 (s11l / 老板
                                :mod (s11r / 餐馆)))))
                :aspect performance))
        :aspect state)
    :op2 (s11t / 致力于-01
        :ARG0 s11o
        :ARG1 (s11g / 提供-01
            :ARG0 s11o
            :ARG1 (s11e / 援助-01
                :mod (s11f / 食品))
            :ARG2 (s11x / and
                :op1 (s11j / 灾民)
                :op2 (s11k / 难民))
            :place (s11u / 地
                :mod (s11s / 世界)
                :quant (s11q / 各))
            :aspect activity)
        :aspect activity))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :possessor (s12f / armed-organization
                :name (s12n / name :op1 "国防军")
                :possessor (s12c / country
                    :name (s12n2 / name :op1 "以色列"))))
        :ARG1 (s12q / 汽车
            :possessor (s12o / international-organization
                :name (s12n3 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12w / temporal-quantity
            :quant 2
            :unit (s12u / 天)
            :mod (s12b / 前
                :op1 (s12h / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s12t / 投诉-01
        :ARG0 s12o
        :ARG2 s12c
        :mod (s12l / 立刻)
        :aspect performance)
    :op3 (s12y / 要求-02
        :ARG0 s12o
        :ARG1 s12c
        :ARG2 (s12z / 保障-01
            :ARG1 (s12d / 安全
                :possessor (s12r / 人员
                    :mod (s12m / 人道)
                    :mod (s12g / 工作)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13y / 约
            :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13z / 用于-01
            :ARG2 (s13j / 救援-01
                :mod (s13z2 / 主义
                    :mod (s13r / 人道)))))
    :source (s13h / 货船
        :place (s13p / 港口
            :part-of (s13b / 北部
                :part-of (s13d / local-region
                    :name (s13n2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13w / temporal-quantity
        :quant 1
        :unit (s13t / 小时)
        :mod (s13q / 前
            :op1 (s13f / 发生-01
                :ARG1 (s13k / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / 组织
            :mod (s14t / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14j / 救援))
            :aspect activity)
        :manner (s14s / 护送-01
            :ARG0 (s14c / 车队
                :quant 1
                :unit (s14u2 / 个)
                :ARG1-of (s14z / 组成-01
                    :ARG0 (s14a / 汽车
                        :quant 3
                        :unit (s14u3 / 辆))
                    :aspect state))
            :aspect activity))
    :ARG1 (s14k / 仓库
        :ARG0-of (s14l / 位于-01
            :ARG1 (s14d / city
                :name (s14n / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG0-of (s14m / 用以-01
            :ARG1 (s14e / 存放-01
                :ARG1 (s14g / 粮食
                    :mod (s14r / 救援))
                :aspect activity)
            :aspect state))
    :temporal (s14b / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15m / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15x / 小型)
            :mod (s15z / 制导
                :mod (s15j / 精确))
            :possessor (s15w / 无人机
                :possessor (s15q / 军队
                    :possessor (s15c / country
                        :name (s15n / name :op1 "以色列")))))
        :ARG1 (s15v / 汽车
            :ord (s15o / ordinal-entity
                :value 1
                :unit (s15u / 辆)))
        :mod (s15s / 首先)
        :temporal (s15h / 后
            :op1 (s15t / and
                :op1 (s15k / 卸下-01
                    :ARG0 (s15c2 / 车队)
                    :ARG1 (s15g / 粮食)
                    :aspect performance)
                :op2 (s15l / 离开-01
                    :ARG0 s15c2
                    :ARG1 (s15p / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15y / 移动-01
        :ARG1 (s15r / 人员
            :ARG1-of (s15e / 存活-01
                :aspect performance))
        :ARG2 (s15v2 / 车
            :ord (s15o2 / ordinal-entity
                :value 2
                :unit (s15u2 / 辆)))
        :aspect performance)
    :op3 (s15f / 逃跑-01
        :ARG0 s15r
        :aspect performance)
    :op4 (s15i / 呼救-01
        :ARG0 s15r
        :ARG1 (s15b / 上级)
        :instrument (s15wl / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16m / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16v / 车
            :ord (s16o / ordinal-entity
                :value 2
                :unit (s16u / 辆)))
        :mod (s16y / 也)
        :temporal (s16h / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16v
                :duration (s16t / temporal-quantity
                    :quant 数十
                    :unit (s16s / 秒钟))
                :aspect activity))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16v
        :ARG1 (s16w / 位置
            :place-of (s16j / 击毁-01
                :ARG1 (s16c / 汽车
                    :ord (s16o2 / ordinal-entity
                        :value 1
                        :unit (s16u2 / 辆)))
                :aspect performance))
        :ARG2 (s16q / distance-quantity
            :quant (s16r / 约
                :op1 900)
            :unit (s16m2 / 米))
        :mod (s16z / 仅)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17m / 移动-01
            :ARG1 (s17s / 幸存者)
            :ARG2 (s17v / 汽车
                :ord (s17o / ordinal-entity
                    :value 3
                    :unit (s17u / 辆)))
            :purpose (s17t / 逃命-01
                :ARG1-of (s17k / 继续-01
                    :aspect process)
                :aspect activity)
            :aspect performance)
        :ARG2 (s17y / 遭到-01
            :ARG0 s17s
            :ARG1 (s17r / 袭击-01
                :ARG0 (s17w / 无人机)
                :ord (s17o2 / ordinal-entity
                    :value 3
                    :unit (s17u2 / 次))
                :aspect performance)
            :temporal (s17h / 后
                :op1 (s17d / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17p / 地点
                        :place-of (s17r2 / 袭击-01
                            :ARG1 (s17v2 / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2
                                    :unit (s17u3 / 辆)))
                            :aspect performance))
                    :extent (s17q / distance-quantity
                        :quant (s17c / 约
                            :op1 1.6)
                        :unit (s17g / 公里))
                    :aspect performance))
            :aspect performance))
    :op2 (s17z / 身亡-01
        :ARG0 (s17j / 工作者
            :quant 7
            :unit (s17u4 / 名)
            :mod (s17x / 人道)
            :possessor (s17f / 车队))
        :mod (s17e / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18z / 整个)
            :ARG0-of (s18e / 逃离-01
                :ARG1 (s18r / 追杀-01
                    :aspect activity)
                :aspect activity))
        :ARG1 (s18q / distance-quantity
            :quant 2.43
            :unit (s18u / 公里))
        :aspect state)
    :op2 (s18m / 命中-01
        :ARG1 (s18v / 车
            :quant (s18x / 每)
            :unit (s18u2 / 辆)
            :mod (s18j / 几乎))
        :manner (s18p / 精确)
        :aspect performance)
    :op3 (s18m2 / 命中-01
        :ARG1 (s18v2 / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18u3 / 辆)))
        :mod (s18g / 更)
        :manner (s18z2 / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :ARG1-of (s19s / have-source-91
            :ARG2 (s19j / 军队
                :possessor (s19c / country
                    :name (s19n / name :op1 "以色列"))))
        :op1 (s19d / 得到-01
            :ARG0 s19j
            :ARG1 (s19q / 情报
                :ARG1-of (s19w / 称-01
                    :ARG0 s19j
                    :ARG2 (s19f / 发现-01
                        :ARG0 s19j
                        :ARG1 (s19h / 混-00
                            :ARG1 (s19r / 人员
                                :quant 1
                                :unit (s19u / 名)
                                :mod (s19m / 武装)
                                :ARG0-of (s19c2 / 持有-01
                                    :ARG1 (s19g / 枪械)
                                    :aspect state))
                            :place (s19k / 货车
                                :mod (s19t / 该))
                            :aspect state)
                        :temporal (s19e / 当时)
                        :aspect performance)))
            :aspect performance)
        :op2 (s19y / 停留-01
            :ARG1 (s19z / and
                :op1 s19r
                :op2 s19k)
            :place (s19p / 仓库)
            :aspect state)
        :op3 (s19l / 离开-01
            :ARG0 (s19v / 车队
                :possessor (s19o / international-organization
                    :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19p
            :manner (s19x / 按照-01
                :ARG1 (s19ld / 路线
                    :ARG1-of (s19pi / 批-01
                        :ARG0 s19j
                        :mod (s19sx / 事先)
                        :aspect performance))
                :aspect state)
            :aspect performance))
    :ARG2 (s19i / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19qs / 确保-01
                    :ARG1 (s19aq / 安全
                        :possessor (s19rl / 路线
                            :possessor s19v))
                    :aspect process)
                :aspect state))
        :ARG1 (s19ml / 命令
            :mod (s19gj / 攻击-01
                :aspect process))
        :ARG2 (s19cz / 操作员
            :mod (s19wr / 无人机))
        :mod (s19hs / 还是)
        :purpose (s19qa / 确保-01
            :ARG1 (s19ab / 安全
                :possessor (s19lc / 路线
                    :mod (s19jt / 交通)))
            :aspect process)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / international-organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20h / have-concessive-condition-91
        :ARG1 (s20f / 发动-01
            :ARG0 (s20j / 军队
                :possessor (s20c / country
                    :name (s20n2 / name :op1 "以色列")))
            :ARG1 (s20r / 袭击-01
                :ARG1 (s20v / 车队)
                :aspect performance)
            :place (s20d / 地带
                :mod (s20q / 去冲突)
                :ARG1-of (s20k / 控制-01
                    :ARG0 s20j
                    :aspect state)
                :ARG1-of (s20i / identity-91
                    :ARG2 (s20l / location
                        :name (s20n3 / name :op1 "deconflicted" :op2 "zone"))))
            :aspect performance)
        :ARG2 (s20y / 印有-01
            :ARG0 (s20b / 标志
                :possessor (s20t / 团体
                    :mod (s20g / 该)))
            :ARG1 (s20a / and
                :op1 (s20d1 / 车顶
                    :part-of (s20qc / 汽车
                        :part-of s20v))
                :op2 (s20d2 / 侧面
                    :part-of s20qc))
            :manner (s20w / 清楚)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21n / name :op1 "啤令猫")
            :ARG1-of (s21i / identity-91
                :ARG2 (s21z / 组织
                    :mod (s21d / 报导)
                    :mod (s21q / 调查))))
        :ARG1 (s21y / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21j / 具有-01
            :ARG0 (s21k / 空袭-01
                :mod (s21t / 这次)
                :aspect performance)
            :ARG1 (s21c / 特征
                :possessor (s21p / 空袭-01
                    :mod (s21m / 精准)
                    :possessor (s21cc / country
                        :name (s21n2 / name :op1 "以色列"))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s21s / identity-91
        :ARG1 (s21x / 坐标
            :mod (s21g / 全球定位)
            :possessor (s21e / 空袭-01
                :ord (s21o1 / ordinal-entity
                    :value 1
                    :unit (s21u / 次))
                :aspect performance))
        :ARG2 (s21v / and
            :op1 (s21w / 北纬
                :quant 31.4118
                :unit (s21u1 / °))
            :op2 (s21w2 / 东经
                :quant 34.3231
                :unit (s21u2 / °)))
        :aspect state)
    :op4 (s21s2 / identity-91
        :ARG1 (s21x2 / 坐标
            :possessor (s21e2 / 空袭-01
                :ord (s21o2 / ordinal-entity
                    :value 2
                    :unit (s21u3 / 次))
                :aspect performance))
        :ARG2 (s21v2 / and
            :op1 (s21w3 / 北纬
                :quant 31.4168
                :unit (s21u4 / °))
            :op2 (s21w4 / 东经
                :quant 34.3290
                :unit (s21u5 / °)))
        :aspect state)
    :op5 (s21s3 / identity-91
        :ARG1 (s21x3 / 坐标
            :possessor (s21e3 / 空袭-01
                :ord (s21o3 / ordinal-entity
                    :value 3
                    :unit (s21u6 / 次))
                :aspect performance))
        :ARG2 (s21v3 / and
            :op1 (s21w5 / 北纬
                :quant 31.4005
                :unit (s21u7 / °))
            :op2 (s21w6 / 东经
                :quant 34.3115
                :unit (s21u8 / °)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-01
        :ARG0 (s22b / and
            :op1 (s22p / 位置
                :place-of (s22f / 发生-01
                    :ARG1 (s22k / 空袭-01
                        :ord (s22o / ordinal-entity
                            :value 2
                            :unit (s22u / 次))
                        :aspect performance)
                    :aspect performance))
            :op2 (s22k2 / 空袭-01
                :ord (s22o2 / ordinal-entity
                    :value 1
                    :unit (s22u2 / 次))
                :aspect performance))
        :ARG1 (s22q / distance-quantity
            :quant 800
            :unit (s22m / 米))
        :aspect state)
    :op2 (s22y / 相隔-01
        :ARG0 (s22k3 / 空袭-01
            :ord (s22o3 / ordinal-entity
                :value 3
                :unit (s22u3 / 次))
            :aspect performance)
        :ARG1 (s22q2 / distance-quantity
            :quant 1.6
            :unit (s22g / 公里))
        :ARG2 (s22p2 / 位置
            :possessor (s22k4 / 空袭-01
                :ord (s22o4 / ordinal-entity
                    :value 2
                    :unit (s22u4 / 次))
                :aspect performance))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :ARG1-of (s23s / have-source-91
        :ARG2 (s23o / international-organization
            :name (s23n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (s23i / identity-91
                :ARG2 (s23z / organization
                    :name (s23n2 / name :op1 "OCHA")))))
    :op1 (s23h / 获-01
        :ARG0 (s23r / 道路
            :mod (s23d / 地点
                :mod (s23y / 遇袭-00
                    :quant 2
                    :mod (s23t / 头)
                    :aspect performance)))
        :ARG1 (s23k / 指定-01
            :ARG0 (s23c / country
                :name (s23n3 / name :op1 "以色列"))
            :ARG1 s23r
            :ARG2 (s23q / road
                :name (s23n4 / name :op1 "人道主义" :op2 "援助" :op3 "可用" :op4 "道路"))
            :aspect performance)
        :aspect performance)
    :op2 (s23p / have-place-91
        :ARG1 (s23d2 / 地点
            :mod (s23y2 / 遇袭-00
                :ord (s23o / ordinal-entity
                    :value 3
                    :unit (s23u / 次))
                :aspect performance))
        :ARG2 (s23b / 旁边
            :op1 (s23g / 公路
                :mod (s23m / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24o / organization
            :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24r / 人道)
            :possessor (s24i / international-organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24c / 穿着-01
                :ARG1 (s24z / 装备
                    :mod (s24p / 保护))
                :aspect state))
        :ARG2 (s24h / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24y / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect process)
        :aspect performance)
    :ARG2 (s24t / 不治身亡-01
        :ARG0 s24w
        :mod (s24f / 最终)
        :mod (s24e / 全员)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25z / 遗体)
    :ARG2 (s25h / 医院
        :place (s25s / 南部
            :part-of (s25g / local-region
                :name (s25n / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26y / 运-02
        :ARG1 (s26z / 遗体
            :possessor (s26w / 工作人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26f / 外籍)))
        :ARG2 (s26h / 原居国)
        :path (s26e / country
            :name (s26n / name :op1 "埃及"))
        :temporal (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :op2 (s26g / 葬-00
        :ARG1 (s26p / 雇员
            :mod (s26c / country
                :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27k / include-91
        :ARG1 (s27x / and
            :op1 (s27p1 / person
                :quant 1
                :mod (s27c1 / country
                    :name (s27n1 / name :op1 "巴勒斯坦"))
                :ARG0-of (s27j / 居-00
                    :place (s27t / city
                        :name (s27n2 / name :op1 "拉法" :op2 "市")
                        :part-of (s27s / 南部
                            :part-of (s27g / local-region
                                :name (s27n3 / name :op1 "加沙"))))
                    :mod (s27y / 原)
                    :aspect state))
            :op2 (s27l2 / 来自-01
                :ARG0 (s27p2 / person
                    :quant 1)
                :ARG1 (s27c2 / country
                    :name (s27n4 / name :op1 "波兰"))
                :aspect state)
            :op3 (s27l3 / 来自-01
                :ARG0 (s27p3 / person
                    :quant 1)
                :ARG1 (s27c3 / country
                    :name (s27n5 / name :op1 "澳大利亚"))
                :aspect state)
            :op4 (s27h / 具有-01
                :ARG0 (s27p4 / person
                    :quant 1)
                :ARG1 (s27z / 国籍
                    :mod (s27d / 双重)
                    :mod (s27b / and
                        :op1 (s27n6 / nationality
                            :name (s27n7 / name :op1 "美国"))
                        :op2 (s27n8 / nationality
                            :name (s27n9 / name :op1 "加拿大"))))
                :aspect state)
            :op5 (s27l5 / 来自-01
                :ARG0 (s27p5 / person
                    :quant 3
                    :mod (s27r / 另外))
                :ARG1 (s27c5 / country
                    :name (s27n10 / name :op1 "英国"))
                :aspect state))
        :ARG2 (s27v / 遇难者))
    :op2 (s27f / 服役-01
        :ARG0 (s27w / 工作者
            :quant 2
            :unit (s27u / 名)
            :mod (s27m / 遇难-01)
            :mod (s27c6 / country
                :name (s27n11 / name :op1 "英国"))
            :mod (s27rr / 人道))
        :place (s27mm / military
            :name (s27n12 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect state)
    :op3 (s27q / include-91
        :ARG1 s27w
        :ARG2 s27p5))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28r / 要求-02
        :ARG0 (s28f / 家属
            :possessor (s28w / 工作者
                :mod (s28g / 人道)
                :mod (s28n / nationality
                    :name (s28n1 / name :op1 "澳大利亚"))))
        :ARG2 (s28d / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28s / 涉及-01
                    :ARG0 (s28e / 事件)
                    :ARG1 (s28z / 罪行
                        :mod (s28y / 战争))
                    :aspect state))
            :aspect process)
        :aspect performance)
    :op2 (s28j / 拒绝-01
        :ARG0 (s28f2 / 家属
            :possessor (s28w2 / 工作者
                :mod (s28g2 / 人道)
                :mod (s28b / and
                    :op1 (s28n2 / nationality
                        :name (s28n3 / name :op1 "美国"))
                    :op2 (s28n4 / nationality
                        :name (s28n5 / name :op1 "加拿大")))))
        :ARG1 (s28k / 接受-01
            :ARG0 s28f2
            :ARG1 (s28dq / 道歉-01
                :ARG0 (s28i / country
                    :name (s28n6 / name :op1 "以色列"))
                :aspect performance)
            :aspect process)
        :aspect performance)
    :op3 (s28q / 要求-02
        :ARG0 s28f2
        :ARG2 (s28zz / 展开-01
            :ARG1 (s28dd / 调查-01
                :mod (s28du / 独立)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op4 (s28q2 / 要求-02
        :ARG0 s28f2
        :ARG1 (s28us / country
            :name (s28n7 / name :op1 "美国"))
        :ARG2 (s28ts / 停止-01
            :ARG1 (s28ti / 提供-01
                :ARG0 s28us
                :ARG1 (s28wq / 武器)
                :ARG2 s28i
                :aspect activity)
            :aspect process)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29p / 计划-01
            :ARG0 (s29o / international-organization
                :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29x / 协调-01
                :ARG0 s29o
                :ARG1 (s29g / 供应-01
                    :ARG1 (s29f / 粮食
                        :quant 340
                        :unit (s29u / 公吨))
                    :ARG2 (s29c / 平民
                        :place (s29l / local-region
                            :name (s29n2 / name :op1 "加沙")))
                    :aspect process)
                :aspect process)
            :aspect endeavor)
        :ARG2 (s29z / 折返-01
            :ARG1 (s29s / 船队
                :ord (s29o2 / ordinal-entity
                    :value 2
                    :unit (s29u2 / 队))
                :ARG0-of (s29q / 前往-01
                    :ARG1 s29l
                    :purpose (s29y / 运送-01
                        :ARG1 (s29h / 粮食
                            :mod (s29j / 救援))
                        :aspect process)
                    :aspect activity))
            :ARG2 (s29k / country
                :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29d / date-entity
                :month 4
                :day 3)
            :temporal (s29t / 后
                :op1 (s29w / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29r / 暂停-01
                        :ARG0 s29o
                        :ARG1 (s29m / 行动
                            :mod (s29i / 人道主义)
                            :place s29l)
                        :aspect process)
                    :aspect performance))
            :aspect performance))
    :op2 (s29e / identity-91
        :ARG1 (s29f2 / 粮食
            :quant (s29v / 约
                :op1 240)
            :unit (s29u3 / 公吨)
            :ARG1-of (s29ym / 运载-01
                :ARG0 (s29s2 / 船队
                    :mod (s29t2 / 该))
                :aspect activity))
        :ARG2 (s29pi / 批
            :ord (s29o3 / ordinal-entity
                :value 2)
            :part-of (s29ya / 粮
                :mod (s29zz / 援助)))
        :aspect state)
    :op3 (s29e2 / identity-91
        :ARG1 (s29pc / 批次
            :ord (s29o4 / ordinal-entity
                :value 1)
            :quant 100
            :unit (s29u4 / 公吨))
        :ARG2 (s29pd / 批
            :mod (s29na / 那)
            :ARG1-of (s29xx / 卸下-01
                :path (s29gg / 港口
                    :part-of (s29bk / 北部
                        :part-of s29l))
                :temporal (s29qq / 前
                    :op1 (s29kk / 空袭-01
                        :mod (s29bb / 本次)
                        :aspect performance))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1s)
               (document-creation-time :before s1s)
               (s1s :overlap s1p)
               (s1s :overlap s1y)
               (s1s :before s2a)
               (s2a :overlap s2s)
               (s2a :overlap s2z)
               (s2a :before s3h)
               (s3h :before s3s)
               (s3s :after s3p)
               (s3s :before s3z)
               (s3z :overlap s3f)
               (s3z :overlap s3c)
               (s3c :overlap s3g2)
               (s3g2 :overlap s3kk)
               (s3s :before s4c)
               (s4c :overlap s4d)
               (s4c :before s4j)
               (s4j :overlap s4i)
               (s4j :overlap s4s)
               (s4s :after s4m)
               (s4m :overlap s4h)
               (s4m :overlap s4k)
               (document-creation-time :before s5d)
               (s5d :overlap s5f)
               (s5f :before s5y)
               (s5y :overlap s5r)
               (s5y :before s5w)
               (s5w :before s5b)
               (document-creation-time :before s6m)
               (s5b :before s6m)
               (s6m :overlap s6f)
               (document-creation-time :before s7d)
               (s7d :contained s7s)
               (s7t :overlap s7s)
               (document-creation-time :before s8t)
               (s8t :after s8h)
               (s8t :before s8d)
               (s8d :before s8g)
               (s8d :before s8g2)
               (s8d :before s8z2)
               (s8g :before s8v)
               (s8g2 :before s8gy)
               (s8t :overlap s8s)
               (s8s :overlap s8k)
               (s8k :overlap s8f)
               (s8f :before s8t)
               (s8e :overlap s8m)
               (document-creation-time :before s9x)
               (s9x :overlap s9m)
               (s9x :overlap s9f)
               (document-creation-time :before s10b)
               (s10b :after s10s)
               (s10s :overlap s10y)
               (s10s :overlap s10t)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11t)
               (s11t :overlap s11g)
               (s11c :before s11i)
               (document-creation-time :before s12k)
               (s12k :after s12h)
               (s12k :before s12t)
               (s12t :before s12y)
               (s12y :overlap s12z)
               (document-creation-time :before s13x)
               (s13x :after s13f)
               (s13f :overlap s13k)
               (s13x :before s14q)
               (s14q :overlap s14y)
               (s14q :overlap s14s)
               (s14q :overlap s14z)
               (s14q :overlap s14l)
               (s14q :overlap s14e)
               (s14q :before s15m)
               (s15m :after s15k)
               (s15k :before s15l)
               (s15m :before s15y)
               (s15y :before s15f)
               (s15f :overlap s15i)
               (s15m :before s16m)
               (s16m :after s16x)
               (s16m :overlap s16j)
               (s16m :overlap s16l)
               (s16m :before s17m)
               (s17m :overlap s17t)
               (s17m :before s17y)
               (s17y :after s17d)
               (s17y :overlap s17r)
               (s17y :overlap s17z)
               (s17z :overlap s17r2)
               (s17r :overlap s18l)
               (s18l :overlap s18e)
               (s18l :overlap s18m)
               (s18m :overlap s18m2)
               (document-creation-time :before s19i)
               (s19i :after s19d)
               (s19d :overlap s19f)
               (s19d :overlap s19h)
               (s19d :overlap s19y)
               (s19y :overlap s19l)
               (s19l :overlap s19pi)
               (s19i :overlap s19qa)
               (s19i :overlap s19fz)
               (document-creation-time :before s20z)
               (s20z :after s20f)
               (s20f :overlap s20r)
               (s20f :overlap s20y)
               (s20f :overlap s20k)
               (document-creation-time :before s21f)
               (s21f :before s21b)
               (s21b :overlap s21j)
               (s21b :overlap s21k)
               (s21b :overlap s21s)
               (s21s :overlap s21e)
               (s21s :overlap s21s2)
               (s21s :overlap s21s3)
               (document-creation-time :before s22x)
               (s22x :overlap s22y)
               (s22x :overlap s22f)
               (document-creation-time :before s23h)
               (s23h :overlap s23k)
               (s23h :overlap s23p)
               (s23h :overlap s23y)
               (document-creation-time :before s24m)
               (s24m :before s24t)
               (s24m :overlap s24q)
               (s24m :overlap s24c)
               (s24t :after s24m)
               (document-creation-time :before s25y)
               (s24t :before s25y)
               (document-creation-time :before s26d)
               (s26d :overlap s26y)
               (s26y :overlap s26g)
               (s25y :before s26y)
               (document-creation-time :before s27k)
               (s27k :overlap s27j)
               (s27k :overlap s27l2)
               (s27k :overlap s27l3)
               (s27k :overlap s27h)
               (s27k :overlap s27l5)
               (s27k :after s27f)
               (document-creation-time :before s28r)
               (s28r :overlap s28d)
               (s28r :overlap s28s)
               (s28r :before s28j)
               (s28j :overlap s28k)
               (s28j :overlap s28q)
               (s28q :overlap s28zz)
               (s28q :overlap s28q2)
               (s28q2 :overlap s28ts)
               (s28ts :overlap s28ti)
               (s28k :overlap s28dq)
               (document-creation-time :before s29d)
               (s29d :overlap s29z)
               (s29z :after s29w)
               (s29w :after s29p)
               (s29p :overlap s29x)
               (s29x :overlap s29g)
               (s29w :overlap s29r)
               (s29z :overlap s29q)
               (s29q :overlap s29y)
               (s29q :overlap s29ym)
               (s29z :overlap s29e)
               (s29z :after s29xx)
               (s29xx :before s29kk)
               (s29z :overlap s29e2))
    :modal ((root :modal author)
            (author :full-affirmative s1s)
            (author :full-affirmative s1y)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s2a)
            (author :full-affirmative s2z)
            (author :full-affirmative s2s)
            (author :full-affirmative s3s)
            (author :full-affirmative s3p)
            (author :full-affirmative s3h)
            (author :full-affirmative s3z)
            (author :full-negative s3f)
            (author :full-affirmative s3w)
            (author :full-affirmative s3j)
            (author :full-affirmative s3c)
            (author :full-affirmative s3zj)
            (author :full-affirmative s3g2)
            (author :full-affirmative s3kk)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s4i)
            (author :full-affirmative s4s)
            (author :full-affirmative s4k)
            (author :full-affirmative s4m)
            (author :full-affirmative s4h)
            (author :full-affirmative s5f)
            (author :full-affirmative s5y)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6f)
            (author :full-affirmative s7s)
            (author :full-affirmative s7t)
            (author :full-affirmative s7j)
            (author :full-affirmative s8t)
            (author :full-affirmative s8s)
            (author :full-affirmative s8k)
            (author :full-affirmative s8f)
            (author :full-affirmative s8m)
            (author :full-affirmative s8h)
            (author :full-affirmative s8d)
            (author :full-affirmative s8g)
            (author :full-affirmative s8g2)
            (author :full-affirmative s8z2)
            (author :full-affirmative s8v)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8jj)
            (author :full-negative s8zz)
            (author :full-affirmative s9x)
            (author :full-negative s9m)
            (author :full-affirmative s9f)
            (author :full-affirmative s10b)
            (author :full-affirmative s10s)
            (author :full-affirmative s10y)
            (author :full-affirmative s10t)
            (author :full-affirmative s10k)
            (author :full-affirmative s10d)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11t)
            (author :full-affirmative s11g)
            (author :full-affirmative s12k)
            (author :full-affirmative s12t)
            (author :full-affirmative s12y)
            (author :full-affirmative s12h)
            (author :full-affirmative s12z)
            (author :full-affirmative s13x)
            (author :full-affirmative s13f)
            (author :full-affirmative s13k)
            (author :full-affirmative s13z)
            (author :full-affirmative s13j)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14s)
            (author :full-affirmative s14z)
            (author :full-affirmative s14l)
            (author :full-affirmative s14m)
            (author :full-affirmative s14e)
            (author :full-affirmative s15m)
            (author :full-affirmative s15k)
            (author :full-affirmative s15l)
            (author :full-affirmative s15y)
            (author :full-affirmative s15e)
            (author :full-affirmative s15f)
            (author :full-affirmative s15i)
            (author :full-affirmative s16m)
            (author :full-affirmative s16x)
            (author :full-affirmative s16j)
            (author :full-affirmative s16l)
            (author :full-affirmative s17m)
            (author :full-affirmative s17t)
            (author :full-affirmative s17k)
            (author :full-affirmative s17y)
            (author :full-affirmative s17r)
            (author :full-affirmative s17d)
            (author :full-affirmative s17r2)
            (author :full-affirmative s17z)
            (author :full-affirmative s18l)
            (author :full-affirmative s18e)
            (author :full-affirmative s18r)
            (author :full-affirmative s18m)
            (author :full-affirmative s18m2)
            (author :full-affirmative s19i)
            (author :full-affirmative s19d)
            (author :full-affirmative s19w)
            (author :full-affirmative s19f)
            (author :full-affirmative s19h)
            (author :full-affirmative s19c2)
            (author :full-affirmative s19y)
            (author :full-affirmative s19l)
            (author :full-affirmative s19x)
            (author :full-affirmative s19pi)
            (author :full-affirmative s19fz)
            (author :full-affirmative s19qs)
            (author :full-affirmative s19gj)
            (author :full-affirmative s19qa)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s20r)
            (author :full-affirmative s20k)
            (author :full-affirmative s20y)
            (author :full-affirmative s21f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s21k)
            (author :full-affirmative s21p)
            (author :full-affirmative s21s)
            (author :full-affirmative s21e)
            (author :full-affirmative s21s2)
            (author :full-affirmative s21e2)
            (author :full-affirmative s21s3)
            (author :full-affirmative s21e3)
            (author :full-affirmative s22x)
            (author :full-affirmative s22f)
            (author :full-affirmative s22k)
            (author :full-affirmative s22k2)
            (author :full-affirmative s22y)
            (author :full-affirmative s22k3)
            (author :full-affirmative s22k4)
            (author :full-affirmative s23h)
            (author :full-affirmative s23y)
            (author :full-affirmative s23k)
            (author :full-affirmative s23p)
            (author :full-affirmative s23y2)
            (author :full-affirmative s24m)
            (author :full-affirmative s24c)
            (author :full-affirmative s24q)
            (author :full-affirmative s24t)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26g)
            (author :full-affirmative s27k)
            (author :full-affirmative s27j)
            (author :full-affirmative s27l2)
            (author :full-affirmative s27l3)
            (author :full-affirmative s27h)
            (author :full-affirmative s27l5)
            (author :full-affirmative s27f)
            (author :full-affirmative s27m)
            (author :full-affirmative s27q)
            (author :full-affirmative s28r)
            (author :full-affirmative s28d)
            (author :unspecified s28s)
            (author :full-affirmative s28j)
            (author :full-affirmative s28k)
            (author :full-affirmative s28dq)
            (author :full-affirmative s28q)
            (author :full-affirmative s28zz)
            (author :full-affirmative s28dd)
            (author :full-affirmative s28q2)
            (author :full-affirmative s28ts)
            (author :full-affirmative s28ti)
            (author :full-affirmative s29p)
            (author :full-affirmative s29x)
            (author :full-affirmative s29g)
            (author :full-affirmative s29z)
            (author :full-affirmative s29q)
            (author :full-affirmative s29y)
            (author :full-affirmative s29w)
            (author :full-affirmative s29r)
            (author :full-affirmative s29e)
            (author :full-affirmative s29ym)
            (author :full-affirmative s29e2)
            (author :full-affirmative s29xx)
            (author :full-affirmative s29kk))
    :coref ((s1h :same-entity s3o)
            (s3o :same-entity s11o)
            (s1s :same-event s2a)
            (s2a :same-event s3kk)
            (s2a :same-event s4s)
            (s4s :same-event s21k)
            (s14o :same-entity s1h)
            (s17f :same-entity s1v)
            (s21k :same-event s29kk)
            (s24w :same-entity s2w)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1x14 / 案
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x15 / 遇袭-00
                :ARG0 (s1x16 / 车队
                    :possessor-of (s1i6 / international-organization
                        :name (s1n7 / name
                            :op1 "世界"
                            :op2 "中央"
                            :op3 "厨房")))
                :place (s1l / local-region
                    :name (s1n / name
                        :op1 "加沙"))
                :aspect performance)))
    :ARG2 (s1x4 / 事件
        :mod (s1x / 空袭-01
            :ARG0 (s1a / armed-organization
                :name (s1n3 / name
                    :op1 "国防军")
                :possessor-of (s1c / country
                    :name (s1n2 / name
                        :op1 "以色列")))
            :ARG1 (s1x2 / 车队
                :possessor-of (s1i4 / international-organization
                    :name (s1n4 / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")
                    :ARG1-of (s1i5 / identity-91
                        :ARG2 (s1x6 / 组织
                            :mod (s1x7 / 人道主义)))))
            :instrument (s1x5 / 无人机)
            :frequency 3
            :manner (s1x3 / 连续)
            :temporal (s1t / temporal-quantity
                :year 2024
                :month 4
                :day 1
                :dayperiod (s1x8 / 晚))
            :temporal (s1x9 / 提供-01
                :ARG0 s1i4
                :ARG1 (s1x10 / 援助-01
                    :ARG1 (s1x11 / 粮食)
                    :mod (s1x12 / 人道)
                    :aspect process)
                :place (s1c2 / city
                    :name (s1n5 / name
                        :op1 "代尔拜莱赫")
                    :part (s1x13 / 中部
                        :part (s1l2 / local-region
                            :name (s1n6 / name
                                :op1 "加沙"
                                :op2 "地带"))))
                :aspect activity)
            :aspect performance
            :unit (s1x17 / 次)))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2x4 / 身亡-01
        :ARG0 (s2x6 / 工作者
            :mod (s2x7 / 人道)
            :quant 7
            :unit "名"
            :part (s2x8 / 车队))
        :aspect performance)
    :ARG2 (s2x2 / 袭击-01
        :mod (s2x / 这场)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3i2 / international-organization
            :name (s3n / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房")
            :polarity -)
        :ARG1 (s3x2 / 暂停-01
            :ARG1 (s3x3 / 行动-01
                :mod (s3x4 / 人道)
                :mod (s3x18 / 援助-01)
                :place (s3l / local-region
                    :name (s3n2 / name
                        :op1 "加沙"
                        :op2 "地带"))
                :possessor s3i2)
            :aspect performance)
        :aspect performance)
    :op2 (s3x5 / 指出-01
        :ARG0 s3i2
        :ARG1 (s3x6 / 饶恕-01
            :ARG1 (s3x7 / 行为
                :ARG1-of (s3i3 / identity-91
                    :ARG2 (s3a2 / and
                        :op1 (s3x8 / 作为-02
                            :ARG0 (s3x9 / 粮食)
                            :ARG1 (s3x10 / 武器
                                :mod (s3x20 / 战争))
                            :aspect state)
                        :op2 (s3x21 / 袭击-01
                            :ARG1 (s3x22 / 援助者
                                :mod (s3x23 / 人道))
                            :aspect performance))))
            :aspect state
            :polarity -)
        :aspect performance)
    :op3 (s3a3 / and
        :op1 (s3x11 / 表示-01
            :ARG0 (s3x12 / 领袖
                :possessor-of (s3x13 / 国
                    :mod (s3x14 / 各)
                    :part (s3x26 / 世界)))
            :aspect performance)
        :op2 (s3x15 / 谴责-01
            :ARG0 s3x12
            :ARG1 (s3x24 / 事件
                :ARG1-of (s3i4 / identity-91
                    :ARG2 (s3x25 / 空袭-01
                        :aspect performance)))
            :aspect performance))
    :temporal (s3x16 / 后
        :op1 (s3x17 / 发生-01
            :ARG0 s3x24
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4c / contrast-01
    :op1 (s4a / and
        :op1 (s4x / 承认-01
            :ARG0 (s4c2 / country
                :name (s4n / name
                    :op1 "以色列"))
            :ARG1 (s4x2 / 责任)
            :temporal (s4x3 / 立刻)
            :aspect performance)
        :op2 (s4x4 / 道歉-01
            :ARG0 s4c2
            :aspect performance))
    :op2 (s4x5 / 坚持-01
        :ARG0 s4c2
        :ARG1 (s4i2 / identity-91
            :ARG1 (s4x10 / 空袭-01
                :mod (s4x11 / 这次)
                :aspect performance)
            :ARG2 (s4x6 / 意外
                :mod (s4x12 / 不幸)
                :ARG1-of (s4x13 / 导致-01
                    :ARG0 (s4x14 / 以为-01
                        :ARG0 s4c2
                        :ARG1 (s4x15 / 混入-01
                            :ARG0 (s4x17 / 成员
                                :mod (s4x18 / 武装-01
                                    :aspect performance)
                                :ARG1-of (s4h / have-org-role-92
                                    :ARG2 (s4x19 / 哈马斯)))
                            :ARG1 (s4x20 / 车队)
                            :aspect performance)
                        :manner (s4x16 / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c2 / consecutive
    :op1 (s5x / 发动-01
        :ARG0 (s5a2 / armed-organization
            :name (s5n4 / name
                :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5n3 / name
                :op1 "阿克萨"
                :op2 "洪水"
                :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5x5 / 予以-01
            :ARG0 (s5c / country
                :name (s5n2 / name
                    :op1 "以色列"))
            :ARG1 (s5x6 / 反击-01
                :aspect performance)
            :aspect performance)
        :op2 (s5x4 / 宣战-01
            :ARG0 s5c
            :ARG1 s5a
            :aspect performance))
    :op3 (s5x2 / 爆发-01
        :ARG1 (s5w / war
            :name (s5n / name
                :op1 "以色列"
                :op2 "—"
                :op3 "哈马斯"
                :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 面临-01
    :ARG0 (s6l / local-region
        :name (s6n2 / name
            :op1 "加沙"
            :op2 "地带"))
    :ARG1 (s6x4 / 饥荒
        :mod (s6x5 / 大)
        :mod (s6x6 / 人为))
    :aspect state
    :cause (s6x2 / 缘故
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6x3 / 封锁-01
                :ARG0 (s6c2 / country
                    :name (s6n / name
                        :op1 "以色列"))
                :ARG1 s6l
                :aspect performance)))
    :temporal (s6x7 / 后
        :op1 (s6x8 / 此)))

# ::snt 7
# sentence level graph:
(s7x / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7x4 / 名)
        :ARG0-of (s7x5 / 工作-01
            :aspect habitual
            :place (s7i2 / international-organization
                :name (s7n2 / name
                    :op1 "联合国"
                    :op2 "近东"
                    :op3 "巴勒斯坦"
                    :op4 "难民"
                    :op5 "救济"
                    :op6 "和"
                    :op7 "工程"
                    :op8 "处")
                :ARG1-of (s7x6 / 简称-01
                    :ARG2 (s7u / unrwa)
                    :aspect state)
                :ARG0-of (s7x7 / 提供-01
                    :ARG1 (s7x9 / 援助-01
                        :mod (s7x11 / 人道主义))
                    :ARG2 (s7x8 / 平民
                        :place (s7l / local-region
                            :name (s7n / name
                                :op1 "加沙")))
                    :aspect activity))))
    :mod (s7a / 已)
    :aspect performance
    :temporal (s7x2 / 至
        :op1 (s7d / date-entity
            :year 2024
            :month 4
            :day 2))
    :temporal (s7x3 / 行动-01
        :aspect activity))

# ::snt 8
# sentence level graph:
(s8a2 / and
    :op1 (s8x / 通过-01
        :ARG0 (s8x22 / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8i2 / international-organization
                    :name (s8n5 / name
                        :op1 "联合国"
                        :op2 "国际法院")))
            :ARG0-of (s8x23 / 参与-01
                :ARG1 (s8x24 / 审理-01
                    :ARG1 (s8x25 / 诉-00
                        :ARG0 (s8c / country
                            :name (s8n3 / name
                                :op1 "南非"))
                        :ARG1 (s8c2 / country
                            :name (s8n4 / name
                                :op1 "以色列"))
                        :ARG2 (s8x7 / 犯下-01
                            :ARG0 s8c2
                            :ARG1 (s8x26 / 罪
                                :mod (s8x27 / 灭绝-01
                                    :ARG1 (s8x28 / 种族)
                                    :aspect performance))
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8x21 / 裁决-01
            :aspect performance)
        :mod (s8x31 / 一致)
        :aspect performance)
    :op2 (s8x30 / 要求-02
        :ARG0 s8x22
        :ARG1 s8c2
        :ARG2 (s8a / and
            :op1 (s8x11 / 保证-01
                :ARG1 (s8x12 / 进入-01
                    :ARG0 (s8x16 / 物资
                        :mod (s8x17 / 救援-01
                            :aspect performance))
                    :ARG1 (s8l / local-region
                        :name (s8n2 / name
                            :op1 "加沙"))
                    :ARG1-of (s8x14 / 阻碍-01
                        :mod (s8x15 / 任何)
                        :polarity -
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :op2 (s8x5 / 保证-01
                :ARG1 (s8x6 / 供应-01
                    :ARG1 (s8x8 / 水电
                        :ARG1-of (s8x9 / 需-01
                            :ARG0 (s8x10 / 生活
                                :mod (s8x13 / 基本))
                            :aspect state))
                    :ARG2 s8l
                    :aspect activity)
                :aspect state)
            :op3 (s8x2 / 展开-01
                :ARG1 (s8x3 / 救援-01
                    :mod (s8x4 / 人道主义))
                :aspect activity))
        :aspect performance)
    :temporal (s8t / temporal-quantity
        :quant 3
        :unit (s8x19 / 天)
        :mod (s8x18 / 前
            :op1 (s8x20 / 事发-01)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9x / 写道-01
    :ARG1 (s9a / and-but
        :op1 (s9x7 / 面临-01
            :ARG0 (s9l / local-region
                :name (s9n / name
                    :op1 "加沙"))
            :ARG1 (s9x5 / 危机
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9x6 / 大饥荒)))
            :aspect activity)
        :op2 (s9x4 / 发生-01
            :ARG0 (s9x8 / 大饥荒)
            :ARG1 s9l
            :aspect activity)
        :quote s9x)
    :ARG2 (s9x2 / 裁决-01
        :mod (s9x3 / 临时)
        :aspect performance)
    :aspect state)

# ::snt 10
# sentence level graph:
(s10x11 / 报告-01
    :ARG0 (s10x12 / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10i2 / international-organization
                :name (s10n / name
                    :op1 "联合国"))))
    :ARG1 (s10x / 死亡-01
        :ARG0 (s10o / or
            :op1 (s10x3 / 营养不良-01)
            :op2 (s10x2 / 脱水-01))
        :ARG1 (s10x6 / 人
            :quant 31
            :ARG2-of (s10i3 / include-91
                :ARG1 (s10x4 / 人
                    :quant 27
                    :ARG1-of (s10i4 / identity-91
                        :ARG2 (s10x5 / 儿童)
                        :aspect state))))
        :place (s10l / local-region
            :name (s10n2 / name
                :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a2 / and
    :op1 (s11i2 / identity-91
        :ARG1 (s11i3 / international-organization
            :name (s11n2 / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房"))
        :ARG2 (s11x / 组织
            :ARG1-of (s11x16 / 创办-01
                :ARG0 (s11p / person
                    :name (s11n / name
                        :op1 "何塞"
                        :op2 "·"
                        :op3 "安德烈斯")
                    :ARG1-of (s11h / have-role-91
                        :ARG3 (s11a / and
                            :op1 (s11x17 / 厨师)
                            :op2 (s11x18 / 老板
                                :possessor (s11x21 / 餐馆))
                            :mod (s11x22 / 著名))))
                :aspect performance)
            :mod (s11x20 / 人道主义))
        :aspect state)
    :op2 (s11x2 / 致力于-01
        :ARG0 s11i3
        :ARG1 (s11x3 / 提供-01
            :ARG1 (s11x14 / 援助-01
                :ARG1 (s11x15 / 食品)
                :aspect performance)
            :ARG2 (s11a3 / and
                :op1 (s11x4 / 难民)
                :op2 (s11x6 / 灾民)
                :ARG1-of (s11x5 / 影响-01
                    :ARG0 (s11a4 / and
                        :op1 (s11x9 / 灾害
                            :mod (s11x10 / 自然))
                        :op2 (s11x7 / 冲突
                            :mod (s11x8 / 武装)))
                    :place (s11x11 / 各地
                        :part (s11x12 / 世界))
                    :aspect state))
            :aspect performance)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 开火-01
        :ARG0 (s12x2 / 狙击手
            :part (s12m / armed-organization
                :name (s12n / name
                    :op1 "国防军")
                :possessor-of (s12c2 / country
                    :name (s12n4 / name
                        :op1 "以色列"))))
        :ARG1 (s12x3 / 汽车
            :possessor-of (s12i2 / international-organization
                :name (s12n2 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房")))
        :aspect performance
        :temporal (s12t / temporal-quantity
            :mod (s12x8 / 前
                :op1 (s12x9 / 事发-01
                    :aspect performance))
            :unit (s12x10 / 天)
            :quant (s12x11 / 两)))
    :op2 (s12a2 / and
        :op1 (s12x4 / 投诉-01
            :ARG0 s12i2
            :ARG2 (s12c / country
                :name (s12n3 / name
                    :op1 "以色列"))
            :aspect performance)
        :op2 (s12x5 / 要求-01
            :ARG0 s12i2
            :ARG1 s12c
            :ARG2 (s12x6 / 保障-01
                :ARG1 (s12x7 / 安全
                    :possessor-of (s12x12 / 人员
                        :ARG0-of (s12x13 / 工作-01
                            :mod (s12x14 / 人道)
                            :aspect state)))
                :aspect state)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13i2 / international-organization
        :name (s13n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s13x5 / 粮食
        :quant (s13x2 / 约
            :op1 100)
        :unit (s13x6 / 公吨)
        :ARG1-of (s13x3 / 用于-01
            :ARG2 (s13x4 / 救援-01
                :aspect performance
                :mod (s13x7 / 主义
                    :topic (s13x8 / 人道)))
            :aspect state))
    :source (s13x10 / 货船
        :place (s13x11 / 港口
            :part (s13x9 / 北部
                :part (s13c / country-region
                    :name (s13n2 / name
                        :op1 "加沙"
                        :op2 "地带")))))
    :aspect performance
    :temporal (s13t / temporal-quantity
        :mod (s13x16 / 前
            :op1 (s13x15 / 发生-01
                :ARG0 (s13x12 / 空袭-01
                    :aspect performance)
                :aspect performance))
        :quant (s13x17 / 一)
        :unit (s13x18 / 小时)))

# ::snt 14
# sentence level graph:
(s14c2 / consecutive
    :op1 (s14x / 前往-01
        :ARG0 (s14x15 / 货车
            :unit (s14x16 / 辆)
            :quant 1
            :possessor-of (s14x17 / 组织
                :mod (s14x18 / 该))
            :ARG0-of (s14x19 / 运送-01
                :ARG1 (s14x20 / 物资
                    :mod (s14x21 / 救援-01
                        :aspect process))
                :aspect activity))
        :ARG1 (s14x8 / 仓库
            :ARG0-of (s14x9 / 位于-01
                :ARG1 (s14c / city
                    :name (s14n / name
                        :op1 "代尔拜莱赫"))
                :aspect state)
            :ARG0-of (s14x10 / 用以-01
                :ARG1 (s14x11 / 存放-01
                    :ARG1 (s14x12 / 粮食
                        :mod (s14x13 / 救援-01
                            :aspect process))
                    :aspect activity)
                :aspect state))
        :aspect activity
        :manner (s14x2 / 护送-01
            :ARG0 (s14x3 / 车队
                :quant 1
                :unit (s14x4 / 个)
                :ARG0-of (s14x5 / 组成-01
                    :ARG1 (s14x6 / 汽车
                        :unit (s14x7 / 辆)
                        :quant 3)
                    :aspect state))
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / and
        :op1 (s15x3 / 卸下-01
            :ARG0 (s15x5 / 车队)
            :ARG1 (s15x4 / 粮食)
            :aspect performance)
        :op2 (s15x / 离开-01
            :ARG0 s15x5
            :ARG1 (s15x2 / 仓库)
            :aspect performance))
    :op2 (s15x6 / 命中-01
        :ARG0 (s15x7 / 导弹
            :mod (s15x8 / 无人机)
            :mod (s15x9 / 小型)
            :mod (s15x11 / 制导
                :mod (s15x10 / 精确))
            :possessor-of (s15x20 / 军队
                :possessor-of (s15c2 / country
                    :name (s15n2 / name
                        :op1 "以色列"))))
        :ARG1 (s15x12 / 汽车
            :ord (s15o / ordinal-entity
                :value 1
                :unit (s15x13 / 辆))
            :part s15x5)
        :aspect performance)
    :op3 (s15a2 / and
        :op1 (s15x15 / 移动-01
            :ARG0 (s15x16 / 人员
                :ARG0-of (s15x14 / 存活-01
                    :aspect state))
            :goal (s15x17 / 车
                :ord (s15o2 / ordinal-entity
                    :value 2
                    :unit (s15x18 / 辆))
                :part s15x5)
            :aspect performance
            :purpose (s15x19 / 逃跑-01
                :aspect activity))
        :op2 (s15x21 / 呼救-01
            :ARG0 s15x16
            :ARG1 (s15x23 / 上级)
            :instrument (s15x22 / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 命中-01
        :ARG0 (s16x16 / 导弹)
        :ARG1 (s16x14 / 车
            :ord (s16o / ordinal-entity
                :unit (s16x15 / 辆)
                :value 2))
        :aspect performance
        :temporal (s16x6 / 后
            :op1 (s16x7 / 行驶-01
                :aspect endeavor
                :duration (s16t / temporal-quantity
                    :quant (s16x8 / 数十)
                    :unit (s16x9 / 秒钟)))))
    :op2 (s16x2 / 离-02
        :ARG0 s16x14
        :ARG1 (s16x3 / 位置
            :place-of (s16x10 / 击毁-01
                :ARG1 (s16x17 / 汽车
                    :ord (s16o2 / ordinal-entity
                        :unit (s16x18 / 辆)
                        :value 1))
                :aspect performance))
        :ARG2 (s16d / distance-quantity
            :quant (s16x5 / 约
                :op1 900)
            :unit (s16x4 / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17c / contrast-91
    :op1 (s17m / 移动-01
        :ARG0 (s17x21 / 幸存者)
        :ARG2 (s17c2 / 汽车
            :ord (s17o / ordinal-entity
                :value 3
                :unit (s17x13 / 辆)))
        :purpose (s17x14 / 继续-01
            :ARG1 (s17x15 / 逃命-01
                :aspect endeavor)
            :aspect activity)
        :aspect performance)
    :op2 (s17c4 / consecutive
        :op1 (s17x16 / 遭到-01
            :ARG0 s17c2
            :ARG1 (s17x / 袭击-01
                :ARG0 (s17x12 / 无人机)
                :ord (s17o2 / ordinal-entity
                    :unit (s17x6 / 次)
                    :value 3)
                :aspect performance)
            :temporal (s17x7 / 后
                :op1 (s17x8 / 驶离-01
                    :ARG2 (s17x9 / 地点
                        :place-of (s17x10 / 袭击-01
                            :ARG1 (s17x11 / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2
                                    :unit (s17x17 / 辆)))
                            :aspect performance))
                    :extent (s17d / distance-quantity
                        :unit (s17x18 / 公里)
                        :quant (s17x19 / 约
                            :op1 1.6))
                    :aspect performance))
            :aspect performance)
        :op2 (s17x2 / 身亡-01
            :ARG0 (s17x3 / 工作者
                :quant 7
                :unit (s17x4 / 名)
                :part (s17x5 / 车队)
                :mod (s17x20 / 人道))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 长达-01
        :ARG0 (s18x2 / 距离
            :mod (s18x4 / 整个)
            :extent-of (s18x3 / 逃离-01
                :ARG1 (s18x15 / 追杀-01
                    :aspect activity)
                :aspect performance))
        :ARG1 (s18d / distance-quantity
            :quant 2.43
            :unit (s18x5 / 公里))
        :aspect state)
    :op2 (s18x6 / 命中-01
        :ARG1 (s18x7 / 车
            :mod (s18x8 / 每一辆
                :mod (s18x16 / 几乎)))
        :manner (s18x10 / 精确)
        :aspect performance
        :temporal (s18x13 / 中
            :op1 (s18x17 / 过程)))
    :op3 (s18x11 / 命中-01
        :ARG1 (s18x12 / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18x9 / 辆)))
        :manner (s18x14 / 直接)
        :aspect performance
        :mode expressive))

# ::snt 19
# sentence level graph:
(s19c / contrast-91
    :op1 (s19x5 / 得到-01
        :ARG0 (s19x2 / 军队
            :possessor-of (s19c3 / country
                :name (s19n3 / name
                    :op1 "以色列")))
        :ARG1 (s19x6 / 情报
            :ARG1-of (s19i2 / identity-91
                :ARG2 (s19x7 / 发现-01
                    :ARG1 (s19a / and
                        :op1 (s19x9 / 混-03
                            :ARG0 (s19x12 / 人员
                                :unit (s19x13 / 名)
                                :quant 1
                                :ARG0-of (s19x14 / 持有-01
                                    :ARG1 (s19x15 / 枪械)
                                    :aspect state)
                                :mod (s19x16 / 武装-01
                                    :aspect performance))
                            :place (s19x10 / 货车
                                :mod (s19x11 / 该))
                            :aspect state)
                        :op2 (s19x17 / 停留-01
                            :ARG0 (s19a2 / and
                                :op1 s19x12
                                :op2 s19x10)
                            :ARG1 (s19x18 / 仓库)
                            :aspect state))
                    :temporal (s19x8 / 当时)
                    :aspect performance)
                :aspect state))
        :ARG1-of (s19i3 / identity-91
            :ARG2 (s19x / 说法
                :ARG1-of (s19h / have-source-91
                    :ARG2 s19x2)))
        :aspect performance)
    :op2 (s19b / but-91
        :op1 (s19x3 / 离开-01
            :ARG0 (s19x19 / 车队
                :possessor-of (s19i4 / international-organization
                    :name (s19n / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")))
            :ARG1 s19x18
            :manner (s19x25 / 按照-01
                :ARG1 (s19x20 / 路线
                    :ARG0-of (s19x21 / 获得-01
                        :ARG1 (s19x24 / 批准-01
                            :aspect performance)
                        :ARG2 s19x2
                        :temporal (s19x22 / 事先)
                        :aspect performance))
                :aspect performance)
            :aspect performance)
        :op2 (s19x4 / 下达-01
            :ARG0 (s19x26 / 部门
                :ARG0-of (s19x29 / 负责-01
                    :ARG1 (s19x30 / 确保-01
                        :ARG1 (s19x23 / 安全-01
                            :ARG0 (s19x31 / 路线
                                :path-of (s19x32 / 行驶-01
                                    :ARG1 s19x19
                                    :aspect activity))
                            :aspect state)
                        :aspect performance)
                    :aspect state))
            :ARG1 (s19x27 / 命令
                :mod (s19x28 / 攻击-01
                    :aspect performance))
            :ARG2 (s19x38 / 操作员
                :mod (s19x39 / 无人机))
            :aspect performance
            :purpose (s19x34 / 确保-01
                :ARG1 (s19x35 / 安全-01
                    :ARG0 (s19x36 / 路线
                        :mod (s19x37 / 交通))
                    :aspect state)
                :aspect performance))))

# ::snt 20
# sentence level graph:
(s20x / 指出-01
    :ARG0 (s20i2 / international-organization
        :name (s20n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20x2 / 印有-01
            :ARG0 (s20x12 / 标志
                :possessor-of (s20x13 / 团体
                    :mod (s20x22 / 该)))
            :ARG1 (s20a / and
                :op1 (s20x11 / 车顶)
                :op2 (s20x10 / 侧面)
                :possessor-of (s20x20 / 汽车
                    :part-of (s20x21 / 车队)))
            :manner (s20x23 / 清楚)
            :aspect state)
        :ARG2 (s20x3 / 发动-01
            :ARG0 (s20x19 / 军队
                :possessor-of (s20c / country
                    :name (s20n2 / name
                        :op1 "以色列")))
            :ARG1 (s20x17 / 袭击-01
                :ARG1 (s20x18 / 车队)
                :aspect performance)
            :aspect performance
            :place (s20x14 / 去冲突地带
                :ARG1-of (s20x4 / 控制-01
                    :ARG0 s20x19
                    :aspect state)
                :ARG1-of (s20i3 / identity-91
                    :ARG2 (s20d / deconflicted-zone)))))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x2 / 分析-01
        :ARG0 (s21o2 / organization
            :name (s21n2 / name
                :op1 "啤令猫")
            :ARG1-of (s21i2 / identity-91
                :ARG2 (s21x7 / 组织
                    :mod (s21a2 / and
                        :op1 (s21x8 / 调查-01
                            :aspect process)
                        :op2 (s21x9 / 报导-01
                            :aspect process)))))
        :ARG1 (s21x3 / 影像)
        :aspect performance)
    :op2 (s21x4 / 报导-01
        :ARG0 s21o2
        :ARG1 (s21e / exist-91
            :ARG1 (s21x / 空袭-01
                :mod (s21x5 / 这次)
                :ARG2-of (s21i3 / include-91
                    :ARG1 (s21a3 / and
                        :op1 (s21x12 / 空袭-01
                            :ord (s21o / ordinal-entity
                                :value 1)
                            :place (s21g / geographical-coordinate-entity
                                :lat 31.4118
                                :long 34.3231)
                            :aspect performance)
                        :op2 (s21i5 / implicit-predicate
                            :ord (s21o3 / ordinal-entity
                                :value 2)
                            :place (s21g2 / geographical-coordinate-entity
                                :lat 31.4168
                                :long 34.3290)
                            :aspect performance)
                        :op3 (s21i6 / implicit-predicate
                            :ord (s21o4 / ordinal-entity
                                :value 3)
                            :place (s21g3 / geographical-coordinate-entity
                                :lat 31.4005
                                :long 34.3115)
                            :aspect performance)))
                :aspect performance)
            :ARG2 (s21x6 / 特征
                :possessor-of (s21c2 / country
                    :name (s21n / name
                        :op1 "以色列"))
                :ARG1-of (s21i4 / identity-91
                    :ARG2 (s21x10 / 空袭-01
                        :manner (s21x11 / 精准)
                        :aspect process))))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG0 (s22x6 / 位置
            :place-of (s22x7 / 空袭-01
                :aspect performance
                :ord (s22o / ordinal-entity
                    :value 2)))
        :ARG1 (s22i2 / implicit-argument
            :ord (s22o2 / ordinal-entity
                :value 1))
        :ARG2 (s22d / distance-quantity
            :quant 800
            :unit "米")
        :aspect state)
    :op2 (s22x5 / 隔-00
        :ARG0 (s22i3 / implicit-argument
            :place-of (s22x4 / 空袭-01
                :aspect performance
                :ord (s22o3 / ordinal-entity
                    :value 3)))
        :ARG1 s22x6
        :ARG2 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22x2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a3 / and
    :op1 (s23x4 / 获-01
        :ARG0 (s23x10 / 道路
            :place-of (s23x12 / 地点
                :place-of (s23x13 / 遇袭-00
                    :ARG1-of (s23h / have-frequency-91
                        :ARG2 2
                        :ord (s23o2 / ordinal-entity
                            :value 1))
                    :aspect performance)))
        :ARG1 (s23x5 / 指定-01
            :ARG0 (s23c / country
                :name (s23n / name
                    :op1 "以色列"))
            :ARG1 (s23x11 / 道路)
            :ARG2 (s23x6 / 道路
                :ARG1-of (s23i5 / identity-91
                    :ARG2 (s23a2 / accessible-road-for-humanitarian-aid))
                :ARG0-of (s23x7 / 可用-01
                    :purpose (s23x8 / 援助-01
                        :aspect performance
                        :mod (s23x9 / 人道主义))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s23h2 / have-place-91
        :ARG1 (s23x3 / 地点
            :place-of (s23x14 / 遇袭-00
                :aspect performance
                :ord (s23o3 / ordinal-entity
                    :value 3)))
        :ARG2 (s23x / 旁边
            :possessor-of (s23x2 / 道路))
        :aspect state)
    :ARG1-of (s23h3 / have-source-91
        :ARG2 (s23i3 / international-organization
            :name (s23n2 / name
                :op1 "联合国"
                :op2 "人道"
                :op3 "事务"
                :op4 "协调"
                :op5 "厅")
            :ARG1-of (s23i4 / identity-91
                :ARG2 (s23o / ocha)))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :op1 (s24x / 移送-01
        :ARG0 (s24o / organization
            :name (s24n3 / name
                :op1 "巴勒斯坦"
                :op2 "红"
                :op3 "新月"
                :op4 "会"))
        :ARG1 (s24x6 / 工作者
            :ARG0-of (s24x9 / 穿着-00
                :ARG1 (s24x10 / 装备
                    :purpose (s24x11 / 保护-01)
                    :aspect process)
                :aspect perfective)
            :quant 7
            :part (s24i2 / international-organization
                :name (s24n4 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :unit (s24x12 / 名)
            :mod (s24x7 / 人道))
        :ARG2 (s24f / facility
            :name (s24n2 / name
                :op1 "舒哈达"
                :op2 "阿克萨"
                :op3 "医院")
            :part (s24c / city
                :name (s24n / name
                    :op1 "代尔拜莱赫")))
        :aspect performance
        :purpose (s24x5 / 抢救-01
            :aspect performance))
    :op2 (s24x2 / 不治身亡-01
        :ARG0 s24x6
        :mod (s24x3 / 全员)
        :aspect performance
        :mod (s24x4 / 最终)))

# ::snt 25
# sentence level graph:
(s25x / 运-02
    :ARG1 (s25x2 / 遗体)
    :ARG2 (s25x3 / 医院
        :part (s25x4 / 南部
            :part (s25l / local-region
                :name (s25n / name
                    :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c4 / contrast-91
    :op1 (s26x / 运回-01
        :ARG1 (s26x2 / 遗体
            :possessor-of (s26x4 / 人员
                :ARG0-of (s26x5 / 工作-01
                    :aspect performance)
                :mod (s26x6 / 外籍)
                :quant 6
                :unit (s26x7 / 名)))
        :ARG2 (s26x8 / 原居国)
        :path (s26c / country
            :name (s26n / name
                :op1 "埃及"))
        :time (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :op2 (s26x3 / 葬-00
        :ARG0 (s26x9 / 雇员
            :mod (s26c3 / country
                :name (s26n3 / name
                    :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n4 / name
                :op1 "加沙"
                :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27i2 / include-91
    :ARG1 (s27a2 / and
        :op1 (s27p / person
            :mod (s27c / country
                :name (s27n / name
                    :op1 "巴勒斯坦"))
            :quant 1
            :ARG0-of (s27x2 / 居-02
                :ARG1 (s27c8 / city
                    :name (s27n9 / name
                        :op1 "拉法")
                    :part (s27x3 / 南部
                        :part (s27l / local-region
                            :name (s27n10 / name
                                :op1 "加沙"))))
                :mod (s27x4 / 原)
                :aspect state))
        :op2 (s27p2 / person
            :quant 1
            :ARG0-of (s27x5 / 来自-01
                :ARG1 (s27c3 / country
                    :name (s27n3 / name
                        :op1 "波兰"))
                :aspect state))
        :op3 (s27p3 / person
            :quant 1
            :ARG0-of (s27x6 / 来自-01
                :ARG1 (s27c4 / country
                    :name (s27n4 / name
                        :op1 "澳大利亚"))
                :aspect state))
        :op4 (s27p4 / person
            :quant 1
            :ARG1-of (s27h / have-91
                :ARG2 (s27x7 / 国籍
                    :mod (s27x8 / 双重)
                    :ARG2-of (s27i3 / include-91
                        :ARG1 (s27a3 / and
                            :op1 (s27n8 / nationality
                                :name (s27n6 / name
                                    :op1 "美国"))
                            :op2 (s27n12 / nationality
                                :name (s27n5 / name
                                    :op1 "加拿大")))))
                :aspect state))
        :op5 (s27p5 / person
            :quant 3
            :ARG0-of (s27x9 / 来自-01
                :ARG1 (s27c7 / country
                    :name (s27n7 / name
                        :op1 "英国"))
                :aspect state)
            :mod (s27x10 / 另外)
            :ARG2-of (s27i4 / include-91
                :ARG1 (s27x11 / 工作者
                    :mod (s27x12 / 人道)
                    :quant 2
                    :ARG0-of (s27x13 / 服役-01
                        :place (s27m / armed-organization
                            :name (s27n11 / name
                                :op1 "英国"
                                :op2 "皇家"
                                :op3 "海军"
                                :op4 "陆战队"))
                        :aspect performance)))))
    :ARG2 (s27x / 遇难者))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 要求-01
        :ARG0 (s28f / 家属
            :possessor-of (s28w / 工作者
                :mod (s28h / 人道)
                :mod (s28n6 / nationality
                    :name (s28n / name
                        :op1 "澳大利亚"))))
        :ARG1 (s28i / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28x3 / 涉及-01
                    :ARG0 (s28x4 / 事件)
                    :ARG1 (s28x6 / 罪行
                        :mod (s28x7 / 战争))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s28a5 / and
        :op1 (s28x5 / 拒绝-01
            :ARG0 (s28x10 / 家属
                :possessor-of (s28x11 / 工作者
                    :mod (s28x12 / 人道)
                    :mod (s28a3 / and
                        :op1 (s28n3 / nationality
                            :name (s28n7 / name
                                :op1 "美国"))
                        :op2 (s28n8 / nationality
                            :name (s28n9 / name
                                :op1 "加拿大")))))
            :ARG1 (s28x8 / 接受-01
                :ARG0 (s28x9 / 道歉-01
                    :ARG0 (s28c / country
                        :name (s28n2 / name
                            :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28a2 / and
            :op1 (s28x19 / 要求-02
                :ARG0 s28x10
                :ARG2 (s28x16 / 展开-01
                    :ARG1 (s28x17 / 调查-01
                        :mod (s28x18 / 独立))
                    :aspect activity)
                :aspect performance)
            :op2 (s28x2 / 要求-02
                :ARG0 s28x10
                :ARG1 (s28c2 / country
                    :name (s28n5 / name
                        :op1 "美国"))
                :ARG2 (s28x13 / 停止-01
                    :ARG0 s28c2
                    :ARG1 (s28x14 / 提供-01
                        :ARG1 (s28x15 / 武器)
                        :ARG2 (s28c3 / country
                            :name (s28n4 / name
                                :op1 "以色列"))
                        :aspect habitual)
                    :aspect performance)
                :aspect performance))))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29x / 计划-01
            :ARG0 (s29i2 / international-organization
                :name (s29n / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :ARG1 (s29c3 / consecutive
                :op1 (s29x2 / 协调-01
                    :aspect endeavor)
                :op2 (s29x3 / 供应-01
                    :ARG1 (s29x5 / 粮食
                        :quant 340
                        :unit "公吨")
                    :ARG2 (s29x4 / 平民
                        :ARG2-of (s29e / exist-91
                            :ARG1 (s29l / local-region
                                :name (s29n2 / name
                                    :op1 "加沙"))))
                    :aspect endeavor))
            :mod (s29x15 / 原本)
            :aspect performance)
        :ARG2 (s29x8 / 折返-01
            :ARG0 (s29x10 / 船队
                :mod (s29x12 / 货船)
                :ARG0-of (s29x17 / 运送-01
                    :ARG1 (s29x11 / 粮食
                        :mod (s29x6 / 救援-01
                            :aspect process))
                    :goal (s29l2 / local-region
                        :name (s29n3 / name
                            :op1 "加沙"))
                    :aspect endeavor))
            :ARG1 (s29c2 / country
                :name (s29n4 / name
                    :op1 "塞浦路斯"))
            :temporal (s29d / date-entity
                :month 4
                :day 3)
            :temporal (s29x9 / 后
                :op1 (s29x13 / 宣布-01
                    :ARG0 s29i2
                    :ARG1 (s29x14 / 暂停-01
                        :ARG1 (s29x21 / 行动-01
                            :mod (s29x22 / 人道主义)
                            :place s29l2)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29c / contrast-91
        :ARG1 (s29i3 / identity-91
            :ARG1 (s29x23 / 粮食
                :quant (s29x24 / 约
                    :op1 240)
                :ARG1-of (s29x25 / 运载-01
                    :ARG0 s29x10
                    :aspect performance))
            :ARG2 (s29x26 / 粮
                :ARG1-of (s29x27 / 援助-01
                    :aspect process)
                :ARG2-of (s29i5 / include-91
                    :ARG1 (s29i6 / implicit-argument
                        :ord (s29o / ordinal-entity
                            :value 2
                            :unit (s29x28 / 批)))))
            :aspect state)
        :ARG2 (s29i4 / identity-91
            :ARG1 (s29i7 / implicit-argument
                :ord (s29o2 / ordinal-entity
                    :value 1
                    :unit (s29x29 / 批次))
                :quant 100
                :unit (s29x30 / 公吨)
                :ARG1-of (s29i8 / include-91
                    :ARG2 s29x26))
            :ARG2 (s29i9 / implicit-argument
                :quant 1
                :unit (s29x31 / 批)
                :ARG1-of (s29x32 / 卸下-01
                    :place (s29x33 / 港口
                        :part (s29x34 / 北部
                            :part s29l2))
                    :temporal (s29x35 / 前
                        :op1 (s29x36 / 事件
                            :ARG1-of (s29i10 / identity-91
                                :ARG2 (s29x37 / 空袭-01
                                    :mod (s29x38 / 本次)
                                    :aspect performance))))
                    :aspect performance)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :contained s1x15)
        (s1x15 :overlap s1x)
        (s1x :overlap s1x9)
        (s1x9 :overlap s1x10)
        (s2x2 :after s2x4)
        (document-creation-time :before s2x2)
        (s3x17 :after s3x)
        (s3x17 :after s3x11)
        (document-creation-time :before s3x17)
        (s3x2 :overlap s3x3)
        (s3x :after s3x2)
        (s3x17 :overlap s3x21)
        (s3x17 :overlap s3x8)
        (s3x :overlap s3x5)
        (s3x5 :overlap s3x6)
        (s3x11 :overlap s3x15)
        (document-creation-time :before s4x)
        (s4x15 :overlap s4x18)
        (s4x :overlap s4x4)
        (s4x4 :overlap s4x5)
        (s4x5 :before s4x14)
        (s4x14 :after s4x15)
        (s4x14 :after s4x13)
        (s4x13 :overlap s4x10)
        (s5x :after s5x5)
        (s5x5 :overlap s5x6)
        (s5x6 :overlap s5x4)
        (s5x4 :overlap s5x2)
        (document-creation-time :before s5d)
        (s5d :contained s5x)
        (document-creation-time :before s6x8)
        (s6x8 :overlap s6x3)
        (s6x8 :after s6x)
        (document-creation-time :before s7d)
        (s7d :before s7x7)
        (s7x7 :overlap s7x9)
        (s7x9 :overlap s7x5)
        (s7x5 :overlap s7x3)
        (s7x5 :after s7x)
        (s8x23 :overlap s8x24)
        (s8x30 :after s8x11)
        (s8x11 :overlap s8x17)
        (s8x11 :after s8x12)
        (s8x11 :overlap s8x5)
        (s8x5 :overlap s8x9)
        (s8x5 :after s8x6)
        (s8x5 :overlap s8x2)
        (s8x2 :overlap s8x3)
        (s8t :before s8x23)
        (s8x24 :before s8x25)
        (s8x25 :before s8x7)
        (s8x7 :overlap s8x27)
        (s8x :overlap s8x21)
        (s8x21 :overlap s8x30)
        (document-creation-time :before s8x20)
        (s8t :contained s8x)
        (document-creation-time :before s9x)
        (s9x :overlap s9x4)
        (s9x :overlap s9x7)
        (document-creation-time :before s10x11)
        (s10x11 :before s10x3)
        (s10x3 :overlap s10x2)
        (s10x2 :after s10x)
        (document-creation-time :before s11x16)
        (s11x16 :after s11x2)
        (s11x2 :overlap s11x3)
        (s11x16 :overlap s11x5)
        (s11x3 :overlap s11x14)
        (s12x :after s12x4)
        (s12x4 :overlap s12x5)
        (s12x5 :after s12x6)
        (document-creation-time :before s12x9)
        (s12x9 :before s12t)
        (s12t :contained s12x)
        (s12x6 :overlap s12x13)
        (s13t :contained s13x)
        (document-creation-time :before s13t)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x4)
        (s13x :after s14x2)
        (s14x2 :overlap s14x)
        (s14x :overlap s14x19)
        (document-creation-time :before s14x19)
        (s14x19 :overlap s14x21)
        (s14x19 :overlap s14x10)
        (s14x10 :overlap s14x11)
        (s14x21 :overlap s14x13)
        (s15x3 :after s15x)
        (s15x :after s15x6)
        (s15x15 :after s15x19)
        (s14x :after s15x3)
        (s15x6 :after s15x14)
        (s15x14 :overlap s15x15)
        (s15x19 :overlap s15x21)
        (s15x19 :overlap s16x7)
        (s16x7 :contained s16x)
        (s16x7 :before s16x10)
        (s17m :after s17x8)
        (s16x :overlap s17x10)
        (s17x8 :after s17x16)
        (s17x16 :after s17x)
        (s17x :after s17x2)
        (s17x15 :after s17x2)
        (s16x :after s17m)
        (s16x :overlap s17x15)
        (s17m :overlap s17x15)
        (document-creation-time :before s18x3)
        (s18x3 :overlap s18x15)
        (s18x15 :overlap s18x6)
        (s18x6 :overlap s18x11)
        (document-creation-time :before s19x5)
        (s19x3 :overlap s19x29)
        (s19x29 :overlap s19x30)
        (s19x30 :overlap s19x32)
        (s19x32 :overlap s19x23)
        (s19x30 :overlap s19x34)
        (s19x34 :overlap s19x35)
        (s19x3 :overlap s19x4)
        (s19x3 :after s19x28)
        (s19x5 :before s19x7)
        (s19x7 :before s19x14)
        (s19x14 :overlap s19x9)
        (s19x14 :overlap s19x16)
        (s19x9 :overlap s19x17)
        (s19x17 :after s19x25)
        (s19x25 :before s19x21)
        (s19x21 :before s19x24)
        (document-creation-time :before s20x)
        (s20x :overlap s20x2)
        (s20x2 :overlap s20x4)
        (s20x4 :overlap s20x3)
        (s20x3 :overlap s20x17)
        (s21x2 :after s21x4)
        (s21x2 :before s21x)
        (s21x :overlap s21e)
        (document-creation-time :overlap s21x8)
        (s21x8 :overlap s21x9)
        (s21x9 :overlap s21x2)
        (s21x :overlap s21x12)
        (s21x :overlap s21i5)
        (s21x :overlap s21i6)
        (s21x :overlap s21x10)
        (document-creation-time :before s22x7)
        (s22x7 :after s22x4)
        (s23x13 :before s23x10)
        (s23x10 :overlap s23x5)
        (s23x13 :after s23x3)
        (document-creation-time :before s23x13)
        (s23x5 :overlap s23x8)
        (s23x5 :after s23x7)
        (document-creation-time :before s24x9)
        (s24x9 :overlap s24x)
        (s24x :after s24x5)
        (s24x5 :after s24x2)
        (document-creation-time :before s25x)
        (document-creation-time :before s26d)
        (s26d :contained s26x)
        (s26x :after s26x3)
        (s26d :before s26x5)
        (document-creation-time :before s27x2)
        (document-creation-time :before s27x13)
        (present-reference :overlap s27x5)
        (present-reference :overlap s27x6)
        (present-reference :overlap s27h)
        (present-reference :overlap s27x9)
        (document-creation-time :before s28x)
        (s28x :before s28x3)
        (document-creation-time :before s28x5)
        (s28x5 :overlap s28x8)
        (s28x8 :before s28x9)
        (s28x :after s28i)
        (s28x19 :after s28x16)
        (s28x16 :overlap s28x17)
        (s28x19 :overlap s28x2)
        (s28x5 :overlap s28x19)
        (s28x2 :after s28x13)
        (s28x13 :overlap s28x14)
        (document-creation-time :before s29x)
        (s29x :after s29x2)
        (s29x2 :after s29x3)
        (s29x :after s29x13)
        (s29x13 :after s29x14)
        (s29x13 :before s29x17)
        (s29x3 :overlap s29x6)
        (s29x13 :after s29d)
        (s29d :contained s29x8)
        (s29x17 :overlap s29x25)
        (s29x6 :overlap s29x27)
        (s29x13 :before s29x37)
        (s29x37 :before s29x32))
    :modal ((root :modal author)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1i2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x2)
        (root :modal author)
        (author :full-negative s3i2)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x21)
        (author :full-negative s3x6)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x25)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x17)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x18)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x13)
        (author :full-affirmative s4i2)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x10)
        (root :modal author)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x27)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x25)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x23)
        (author :full-affirmative s8x21)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x17)
        (author :full-negative s8x14)
        (author :full-affirmative s8x12)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x30)
        (author :full-affirmative s8x18)
        (root :modal author)
        (root :modal author)
        (author :full-negative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x16)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x13)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x12)
        (author :full-affirmative s13x15)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x21)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x9)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x11)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s15x3)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x15)
        (author :full-affirmative s15x19)
        (author :full-affirmative s15x21)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s17x15)
        (author :full-affirmative s17x14)
        (author :full-affirmative s17m)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x10)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s18x15)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s19x14)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x9)
        (author :full-affirmative s19x17)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19i2)
        (author :full-affirmative s19x5)
        (author :full-affirmative s19x24)
        (author :full-affirmative s19x21)
        (author :full-affirmative s19x25)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x32)
        (author :full-affirmative s19x23)
        (author :full-affirmative s19x30)
        (author :full-affirmative s19x29)
        (author :full-affirmative s19x28)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x35)
        (author :full-affirmative s19x34)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20x4)
        (author :full-affirmative s20x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21i5)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s23x13)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x4)
        (author :full-affirmative s23x14)
        (author :full-affirmative s23h2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x9)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s25x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27h)
        (author :full-affirmative s27x9)
        (author :full-affirmative s27x13)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28i)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x19)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x6)
        (author :full-affirmative s29x17)
        (author :full-affirmative s29x14)
        (author :full-affirmative s29x13)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x25)
        (author :full-affirmative s29x27)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29x37)
        (author :full-affirmative s29x32)
        (root :modal author))
    :coref ((s1x :same-event s2x2)
        (s5x2 :same-event s6x8)
        (s4x10 :same-event s8x20)
        (s8x20 :same-event s12x9)
        (s13i2 :same-entity s14x17)
        (s21x :subset-of s22x7)
        (s21x :subset-of s22x4)
        (s21x :same-event s29x37)))

### Differences between run 1 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; identity-91 :ARG1 international-organization ... (19 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; international-organization :mod 人道主义; 事件 :quant 3; 事件 :unit 次; armed-organization :possessor country; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4 ... (9 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 这场; 这场; 袭击-01 :aspect performance
  you have, the gold does not: 致使-01; 致使-01 :ARG0 袭击; 袭击; 袭击 :quant 这; 这; 袭击 :unit 场; 场; 致使-01 :ARG1 工作者; 工作者 :unit 名; 名; 工作者 :possessor 车队; 致使-01 :ARG2 身亡-01; 身亡-01 :mod 全员; 全员 ... (1 more)
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :aspect state; 袭击-01 :aspect performance; and :op3 and; and; and :op1 表示-01; 国 :possessor 领袖; 国; 国 :mod 各; 各 ... (7 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 援助-01 :mod 人道; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 行为 :mod and; 作为-02 :aspect activity; 袭击-01 :aspect activity; and :op3 表示-01; 领袖 :possessor 各国; 各国; 各国 :mod 世界; 表示-01 :ARG1 震惊-00; 震惊-00; 震惊-00 :aspect state ... (3 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 空袭-01 :mod 这次; 这次; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯; 以为-01 :manner 误
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; 空袭-01 :quant 这; 这; 空袭-01 :unit 次; 次; 成员 :mod 武装; 武装; 成员 :possessor armed-organization; armed-organization; armed-organization :name name; name ... (2 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; consecutive :op2 and; and :op1 予以-01; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: and :op1 发动-01; and :op2 予以-01; 反击-01 :ARG0 country; 予以-01 :mod 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG1 armed-organization; and :op4 爆发-01; name :op2 "哈马斯"; name :op3 "战争"
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: 面临-01 :cause 封锁-01; 封锁-01 :aspect activity; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01 :ARG0 人员; 人员; 人员 :quant 173; 人员 :unit 名; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 身亡-01 :ARG0 工作人员; 工作人员; 工作人员 :quant 173; 工作人员 :unit 名; 工作人员 :possessor international-organization; 简称-01 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UNRWA"; name; 身亡-01 :temporal 中; 中; 中 :op1 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 灭绝-01 :aspect performance; 诉-00 :aspect performance; 审理-01 :aspect performance; 参与-01 :aspect performance; 通过-01 :ARG1 裁决-01; 裁决-01; 裁决-01 :aspect performance; 通过-01 :mod 一致; and :op2 要求-02; 要求-02; 要求-02 :ARG0 法官 ... (28 more)
  you have, the gold does not: 要求-01; 要求-01 :ARG0 法官; 诉-00 :ARG1 犯下-01; 诉-00 :aspect activity; 审理-01 :aspect activity; 参与-01 :aspect activity; 要求-01 :ARG1 and; 保证-01 :ARG0 country; 进入-01 :ARG1 物资; 物资 :mod 救援; 救援; 进入-01 :goal local-region; 进入-01 :manner 阻碍-01; 阻碍-01 :quant 任何 ... (29 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时 ... (2 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 but-91; but-91; but-91 :ARG1 面临-01; 面临-01 :polarity -; 危机 :mod 大饥荒; 面临-01 :aspect state; but-91 :ARG2 发生-01; 发生-01 :ARG1 大饥荒; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; 死亡-01 :ARG1 人; include-91 :ARG1 人; 人; 人 :quant 27; identity-91 :ARG1 人; identity-91 :aspect state; 死亡-01 :place local-region
  you have, the gold does not: 报告-01 :ARG1 and; and; and :op1 死亡-01; 死亡-01 :ARG0 人; 人 :place local-region; 死亡-01 :cause or; 营养不良-01 :aspect state; 脱水-01 :aspect state; and :op2 include-91; include-91 :ARG1 person; person; person :quant 27; identity-91 :ARG1 person
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民 ... (8 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "安德烈斯"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or ... (6 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01 :ARG1 country ... (8 more)
  you have, the gold does not: 狙击手 :possessor armed-organization; armed-organization :possessor country; 汽车 :possessor international-organization; temporal-quantity :quant 2; and :op2 投诉-01; 投诉-01 :mod 立刻; 立刻; and :op3 要求-01; 要求-01 :ARG1 保障-01; 安全 :possessor 工作人员; 工作人员; 工作人员 :mod 人道; 保障-01 :aspect process
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG2 救援-01; 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01; 空袭-01 ... (3 more)
  you have, the gold does not: 用于-01 :ARG2 救援; 救援; 救援 :mod 人道主义; 人道主义; 港口 :mod 北部; local-region :part 港口; local-region; local-region :name name; temporal-quantity :quant 1; 发生-01 :ARG1 空袭; 空袭
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 用以-01 :aspect state ... (8 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 仓库 :place city; 粮食 :mod 救援; 救援; 前往-01 :companion 车队; 护送-01 :ARG1 货车; 护送-01 :aspect activity; 组成-01 :ARG1 车队; 组成-01 :ARG0 汽车; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确; 军队 :possessor 导弹; country :possessor 军队; ordinal-entity :unit 辆; 汽车 :part 车队; consecutive :op3 and; and :op1 移动-01 ... (7 more)
  you have, the gold does not: and :op1 命中-01; 导弹 :mod 精确制导; 精确制导; 导弹 :possessor 无人机; 无人机 :possessor 军队; 军队 :possessor country; 汽车 :unit 辆; 命中-01 :mod 首先; 首先; and :op2 移动-01; 存活-01 :aspect performance; 车 :unit 辆; and :op3 逃跑-01; 逃跑-01 :ARG0 人员 ... (6 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: ordinal-entity :unit 辆; 行驶-01 :aspect endeavor; 数十; 击毁-01 :place 位置; ordinal-entity :unit 辆
  you have, the gold does not: 车 :unit 辆; 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :aspect performance; 位置 :mod 击毁-01; 汽车 :unit 辆; distance-quantity :mod 仅有; 仅有
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; ordinal-entity :unit 辆; 移动-01 :purpose 继续-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 驶离-01 :ARG2 地点; 袭击-01 :place 地点; ordinal-entity :unit 辆 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :goal 汽车; 汽车 :unit 辆; 移动-01 :purpose 逃命-01; 继续-01 :aspect process; 逃命-01 :aspect activity; but-91 :ARG2 and; and; and :op1 遭到-01; 遭到-01 :ARG0 幸存者; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点; 地点 :mod 袭击-01 ... (5 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :manner 精确; ordinal-entity :unit 辆; 命中-01 :manner 直接; 命中-01 :mode expressive
  you have, the gold does not: 距离 :mod 逃离-01; 逃离-01 :aspect activity; 车 :quant 每; 每; 车 :unit 辆; 命中-01 :mod 几乎; 命中-01 :mod 精确; 车 :unit 辆; 辆; 命中-01 :mod 直接; 命中-01 :mod 更; 更
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; country :possessor 军队; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车 ... (41 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 军队 :possessor country; 称-01 :ARG0 情报; 称-01; 称-01 :ARG1 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 混-00; 混-00; 混-00 :ARG0 人员; 人员 :mod 武装; 武装; 混-00 :place 货车; 混-00 :aspect state ... (25 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 车队 :part 汽车; but-91 :ARG2 发动-01; country :possessor 军队; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 have-concessive-condition-91; have-concessive-condition-91; have-concessive-condition-91 :ARG1 发动-01; 军队 :possessor country; 发动-01 :place 地带; 地带; 地带 :mod 去冲突; 去冲突; 控制-01 :ARG1 地带; identity-91 :ARG1 地带; identity-91 :ARG2 zone; zone; zone :mod deconflicted; deconflicted ... (9 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; 空袭-01 ... (37 more)
  you have, the gold does not: organization :mod 调查; 调查; organization :mod 报导; 报导; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭; 空袭; 空袭 :quant 这; 这; 空袭 :unit 次; 次; 具有-01 :ARG1 特征; 特征 :possessor 空袭 ... (79 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 隔-00 :ARG0 implicit-argument; implicit-argument; 空袭-01 :place implicit-argument; 空袭-01 ... (4 more)
  you have, the gold does not: 相隔-00 :ARG1 位置; 位置 :possessor 空袭; 空袭; 空袭 :ord ordinal-entity; ordinal-entity :unit 次; 次; 相隔-00 :ARG2 空袭; 空袭; 空袭 :ord ordinal-entity; ordinal-entity :unit 次; 次; 相隔-00 :extent distance-quantity; distance-quantity :unit 米; 米 ... (15 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; 指定-01 :ARG2 道路; 道路; identity-91 :ARG1 道路; identity-91 :ARG2 accessible-road-for-humanitarian-aid; accessible-road-for-humanitarian-aid; 可用-01 :ARG0 道路 ... (19 more)
  you have, the gold does not: 道路 :place-of? 地点; 地点 :mod 遇袭-00; 遇袭-00 :quant 2; 遇袭-00 :unit 次; 次; 遇袭-00 :mod 头; 头; 指定-01 :ARG2 road; road; road :name name; name :op1 "人道主义"; name :op2 "援助"; name :op3 "可用"; name :op4 "道路" ... (31 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01
  you have, the gold does not: but-91 :ARG1 移送-01; 工作者 :possessor international-organization; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; facility :place city; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; 抢救-01 :aspect process; but-91 :ARG2 不治身亡-01
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 医院 :place 南部; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 运回-01 :ARG2 原居国; 运回-01 :path country; 运回-01 :time date-entity ... (6 more)
  you have, the gold does not: contrast-91 :ARG1 运-02; 运-02; 运-02 :ARG1 遗体; 遗体 :possessor 工作人员; 工作人员; 工作人员 :quant 6; 工作人员 :unit 名; 工作人员 :mod 外籍; 运-02 :ARG2 原居国; 运-02 :path country; 运-02 :temporal date-entity; 运-02 :aspect performance; contrast-91 :ARG2 葬-01; 葬-01 ... (3 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person; person; person :quant 1; 来自-01 :ARG0 person ... (23 more)
  you have, the gold does not: and :op1 include-91; and :op1 人; 人; 人 :quant 1; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; 居于-00 :ARG0 person; 居于-00; 居于-00 :place city; name :op2 "市"; 南部 :part city; local-region :part 南部; 居于-00 :aspect state ... (33 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: 工作者 :possessor 家属; 调查-01 :aspect performance; and :op2 and; and; and :op1 拒绝-01; 工作者 :possessor 家属; 工作者 :mod and; and; and :op1 nationality; and :op2 nationality; nationality; nationality :name name; name :op1 "加拿大"; 接受-01 :ARG0 道歉-01 ... (18 more)
  you have, the gold does not: 家属 :possessor 工作者; 调查-01 :aspect process; and :op2 contrast-91; contrast-91; contrast-91 :ARG1 要求-01; contrast-91 :ARG2 拒绝-01; 家属 :possessor 工作者; 工作者 :mod nationality; name :op1 "美加"; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 家属 ... (8 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本; 原本; 计划-01 :aspect performance ... (45 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :place local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01 ... (37 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-affirmative 空袭-01(s3)); (author :full-affirmative 发生-01(s3)); (混入-01(s4) :overlap 武装-01(s4)) ... (319 more)
  you have, the gold does not: (document-creation-time :before 遇袭-00(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (document-creation-time :before 身亡-01(s2)); (身亡-01(s2) :after 空袭-01(s1)); (author :full-affirmative 致使-01(s2)); (车队(s1) :same-entity 工作者(s2)); (事件(s1) :same-event 袭击(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :after 身亡-01(s2)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :before 指出-01(s3)); (指出-01(s3) :overlap 表示-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (承认-01(s4) :before 坚持-01(s4)); (事件(s1) :same-event 空袭-01(s4)); (date-entity(s5) :overlap 发动-01(s5)); (document-creation-time :before 发动-01(s5)); (发动-01(s5) :before 予以-01(s5)); (予以-01(s5) :overlap 宣战-01(s5)); (宣战-01(s5) :before 爆发-01(s5)); (document-creation-time :before 面临-01(s6)); (面临-01(s6) :after 爆发-01(s5)); (document-creation-time :before 身亡-01(s7)); (document-creation-time :before 要求-01(s8)); (要求-01(s8) :after 通过-01(s8)); (要求-01(s8) :before 空袭-01(s1)); (author :full-affirmative 要求-01(s8)); (document-creation-time :overlap identity-91(s11)) ... (41 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; identity-91; 空袭-01 :instrument 无人机 ... (14 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; armed-organization :possessor country; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; and :op2 提供-01 ... (5 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 致使-01; 致使-01 :ARG0 袭击-01; 致使-01 :ARG1 工作者; 工作者 :unit 名; 名; 工作者 :possessor 车队; 致使-01 :ARG2 身亡-01; 身亡-01 :mod 全员; 全员; 致使-01 :aspect performance
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 暂停-01 :aspect performance; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :aspect state; 袭击-01 :aspect performance; and :op3 and ... (13 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 暂停-01 :ARG1 行动; 行动; 行动 :mod 援助-01; 援助-01 :mod 人道; 行动 :place local-region; 暂停-01 :aspect process; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 行为 :mod and; 作为-02 :aspect activity; 袭击-01 :aspect activity; and :op3 表示-01; 领袖 :mod 各国 ... (9 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队; 以为-01 :manner 误; 坚持-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; 成员 :mod 武装; 武装; 成员 :mod armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 混入-01 :ARG2 车队; 以为-01 :mod 误; 坚持-01 :aspect performance
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; consecutive :op2 and; and :op1 予以-01; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: and :op1 发动-01; and :op2 予以-01; 反击-01 :ARG0 country; 反击-01 :ARG1 event; 予以-01 :mod 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG1 armed-organization; and :op4 爆发-01; name :op2 "哈马斯"; name :op3 "战争"
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: 面临-01 :cause 封锁-01; 封锁-01 :aspect activity; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 平民 :place local-region; 身亡-01 :mod 已; 已; 身亡-01 :temporal 行动-01; 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 人员 :mod 工作; 工作; 人员 :possessor international-organization; 平民 :possessor local-region; 简称-01 :ARG2 organization; organization; organization :name name; name; name :op1 "UNRWA"; 身亡-01 :place 行动; 行动
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 灭绝-01 :aspect performance; 诉-00 :aspect performance; 审理-01 :aspect performance; 参与-01 :aspect performance; 通过-01 :ARG1 裁决-01; 裁决-01; 裁决-01 :aspect performance; 通过-01 :mod 一致; 要求-02 :ARG0 法官; 进入-01 :ARG0 物资; 物资 :mod 救援-01 ... (17 more)
  you have, the gold does not: 审理-01 :ARG0 法官; 灭绝-01 :aspect process; 诉-00 :aspect activity; 审理-01 :aspect activity; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 通过-01 :manner 一致; 通过-01 :temporal temporal-quantity; 事发-01 :aspect performance; 要求-02 :ARG0 裁决; 保证-01 :ARG0 country; 进入-01 :ARG1 物资 ... (21 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时 ... (2 more)
  you have, the gold does not: 写道-01 :ARG2 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 and; and; and :op1 面临-01; 面临-01 :polarity -; 危机 :mod 大饥荒; 面临-01 :aspect state; and :op2 发生-01; 发生-01 :ARG1 大饥荒; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; 死亡-01 :ARG1 人
  you have, the gold does not: 报告-01 :ARG1 and; and; and :op1 死亡-01; 死亡-01 :ARG0 人; 死亡-01 :cause or; 营养不良-01 :aspect state; 脱水-01 :aspect state; and :op2 include-91
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民 ... (18 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "安德烈斯"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 提供-01 :place 地 ... (6 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01 ... (10 more)
  you have, the gold does not: 狙击手 :possessor armed-organization; armed-organization :possessor country; 汽车 :possessor international-organization; temporal-quantity :quant 2; and :op2 投诉-01; 投诉-01 :mod 立刻; 立刻; and :op3 要求-02; 要求-02; 要求-02 :ARG0 international-organization; 要求-02 :ARG1 country; 要求-02 :ARG2 保障-01; 安全 :possessor 人员; 人员 :mod 人道 ... (4 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :aspect performance; 主义 :topic 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01; temporal-quantity :quant 一; 一
  you have, the gold does not: 主义 :mod 人道; 北部 :part 港口; local-region :part 北部; local-region; local-region :name name; temporal-quantity :quant 1; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 前往-01 :aspect activity; 前往-01 :manner 护送-01; 组成-01 :ARG0 车队; 组成-01 :ARG1 汽车; 护送-01 :aspect performance
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 货车 :manner 护送-01; 组成-01 :ARG1 车队; 组成-01 :ARG0 汽车; 护送-01 :aspect activity; 粮食 :mod 救援; 救援; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 军队 :possessor 导弹; country :possessor 军队; 汽车 :part 车队; consecutive :op3 and; and :op1 移动-01; 移动-01 :ARG0 人员; 存活-01 :ARG0 人员; 存活-01 :aspect state; 移动-01 :goal 车; 车 :part 车队 ... (3 more)
  you have, the gold does not: and :op1 命中-01; 导弹 :possessor 无人机; 无人机 :possessor 军队; 军队 :possessor country; 命中-01 :mod 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 and; and :op2 移动-01; 移动-01 :ARG1 人员; 存活-01 :ARG1 人员; 存活-01 :aspect performance; 移动-01 :ARG2 车 ... (4 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor; 数十
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :aspect activity; 离-02 :mod 仅; 仅
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :purpose 继续-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 驶离-01 :ARG2 地点; consecutive :op2 身亡-01; 工作者 :part 车队
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :purpose 逃命-01; 继续-01 :aspect process; 逃命-01 :aspect activity; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点; and :op2 身亡-01; 工作者 :possessor 车队 ... (2 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; 过程; 命中-01 :mode expressive
  you have, the gold does not: 逃离-01 :ARG0 距离; 逃离-01 :aspect activity; 车 :quant 每; 每; 车 :unit 辆; 车 :mod 几乎; 辆; 命中-01 :mod 更; 更
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; country :possessor 军队; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车 ... (37 more)
  you have, the gold does not: but-91 :ARG1 and; have-source-91 :ARG1 and; 军队 :possessor country; and :op1 得到-01; 称-01 :ARG1 情报; 称-01; 称-01 :ARG0 军队; 称-01 :ARG2 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 混-00; 混-00; 混-00 :ARG1 人员; 人员 :mod 武装; 武装 ... (25 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 汽车 :possessor and; but-91 :ARG2 发动-01; country :possessor 军队; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; identity-91 :ARG1 去冲突地带; identity-91 :ARG2 deconflicted-zone; deconflicted-zone
  you have, the gold does not: 指出-01 :ARG1 have-concessive-condition-91; have-concessive-condition-91; have-concessive-condition-91 :ARG1 发动-01; 军队 :possessor country; 发动-01 :place 地带; 地带; 地带 :mod 去冲突; 去冲突; 控制-01 :ARG1 地带; identity-91 :ARG1 地带; identity-91 :ARG2 location; location; location :name name; name ... (6 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and; and :op1 空袭-01 ... (26 more)
  you have, the gold does not: 组织 :mod 报导; 报导; 组织 :mod 调查; 调查; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :possessor 空袭-01; 空袭-01 :mod 精准; 空袭-01 :possessor country; 具有-01 :aspect state; and :op3 identity-91; identity-91 :ARG1 坐标 ... (64 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument ... (4 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 and; and; and :op1 位置; 发生-01 :place 位置; 发生-01; 发生-01 :ARG1 空袭-01; ordinal-entity :unit 次; 次; 发生-01 :aspect performance; and :op2 空袭-01; ordinal-entity :unit 次; 次 ... (24 more)
Sentence 23: your graph is missing or cannot be read.
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; name :op3 "新月"; name :op4 "会"; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance ... (1 more)
  you have, the gold does not: but-91 :ARG1 移送-01; name :op3 "新月会"; 工作者 :possessor international-organization; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; facility :place city; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; 抢救-01 :aspect process ... (1 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 医院 :place 南部; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 运回-01 :ARG2 原居国; 运回-01 :path country ... (4 more)
  you have, the gold does not: and; and :op1 运-02; 运-02; 运-02 :ARG1 遗体; 遗体 :possessor 工作人员; 工作人员; 工作人员 :quant 6; 工作人员 :unit 名; 工作人员 :mod 外籍; 运-02 :ARG2 原居国; 运-02 :path country; 运-02 :temporal date-entity; 运-02 :aspect performance; and :op2 葬-00 ... (1 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 居-02 :aspect state; and :op2 person; and :op3 person; and :op4 person; have-91 :ARG1 person; have-91; have-91 :ARG2 国籍; include-91 :ARG2 国籍 ... (8 more)
  you have, the gold does not: and :op1 include-91; 居-00 :ARG0 person; 居-00; 居-00 :place city; name :op2 "市"; 南部 :part city; local-region :part 南部; 居-00 :mod 原; 居-00 :aspect state; and :op2 来自-01; and :op3 来自-01; and :op4 具有-01; 具有-01; 具有-01 :ARG0 person ... (20 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 要求-01 :ARG1 调查-01; 调查-01 :aspect performance; 要求-01 :aspect performance; and :op2 and; and :op1 拒绝-01; 工作者 :possessor 家属; and; 接受-01 :ARG0 道歉-01; 接受-01 :aspect performance; and :op2 and ... (10 more)
  you have, the gold does not: 家属 :possessor 工作者; 要求-02 :ARG2 调查-01; 调查-01 :aspect process; and :op2 拒绝-01; 家属 :possessor 工作者; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; 接受-01 :aspect process; and :op3 要求-02; 调查-01 :aspect process; 展开-01 :aspect process; and :op4 要求-02; 要求-02; 要求-02 :ARG0 家属 ... (4 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本; 原本; 计划-01 :aspect performance; 折返-01 :ARG0 船队 ... (55 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :place local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; 折返-01 :ARG1 船队; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01 ... (42 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (author :full-negative international-organization(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 空袭-01(s4)); (发动-01(s5) :after 予以-01(s5)) ... (221 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (document-creation-time :before 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (空袭-01(s1) :before 袭击-01(s2)); (袭击-01(s2) :overlap 身亡-01(s2)); (袭击-01(s2) :overlap 致使-01(s2)); (author :full-affirmative 致使-01(s2)); (袭击-01(s2) :before 发生-01(s3)); (发生-01(s3) :before 宣布-01(s3)); (宣布-01(s3) :before 指出-01(s3)); (指出-01(s3) :overlap 表示-01(s3)); (谴责-01(s3) :overlap 空袭-01(s3)); (author :full-affirmative 震惊-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (袭击-01(s2) :same-event 空袭-01(s3)); (宣布-01(s3) :before 承认-01(s4)); (承认-01(s4) :before 坚持-01(s4)); (坚持-01(s4) :overlap identity-91(s4)); (坚持-01(s4) :overlap 空袭-01(s4)); (空袭-01(s4) :after 以为-01(s4)); (以为-01(s4) :overlap 混入-01(s4)); (以为-01(s4) :overlap 导致-01(s4)); (袭击-01(s2) :same-event 空袭-01(s4)); (date-entity(s5) :overlap 发动-01(s5)); (发动-01(s5) :before 予以-01(s5)); (予以-01(s5) :before 宣战-01(s5)); (宣战-01(s5) :before 爆发-01(s5)) ... (160 more)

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
