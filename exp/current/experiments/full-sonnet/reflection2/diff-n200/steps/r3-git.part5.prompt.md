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
- Cause: 因为 / 由于 / 因 … 而 / 受 X 影响 而 → a `:cause` role on the result event, not have-cause-91: 受 地震 影响 而 封闭 → (封闭-01 :cause (影响-01 :ARG0 地震)); 神父 不能 祝福 …, 因为 上帝 不能 祝福 罪恶 → (祝福-01 … :cause (祝福-01 …)). X 导致 Y keeps the verb: 导致-01 :ARG0 X :ARG1 Y. But X 致使 Y → have-cause-91 rooted: 这场 袭击 致使 工作者 身亡 → (have-cause-91 :ARG1 (身亡-01 :ARG0 工作者) :ARG2 (袭击-01 :mod 这场)), with no 致使-01 node. 由于 X 等 缘故 → :cause (缘故 :ARG2-of (include-91 :ARG1 X)).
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
- More `consecutive` cases from doc 10 (both runs wrote and): X 发动 Y ， 以色列 随即 予以 反击 并 宣战 ， 战争 爆发 → (consecutive :op1 发动-01 :op2 (and 予以-01 宣战-01) :op3 爆发-01); 在 车队 卸下 粮食 并 离开 仓库 后 ， 汽车 被 命中 ， 人员 移动 … → (consecutive :op1 (and 卸下-01 离开-01) :op2 命中-01 :op3 (and 移动-01 呼救-01)): a 在 X 后 clause that opens a narrative sentence becomes :op1, not :temporal (后). A sentence opening with 尔后 is wrapped in consecutive, with no 尔后 node.
- X 是 指 Y … ， 当时 Z → identity-91 is the root; the 当时 clause hangs as :temporal on the event it is simultaneous with (空袭-01 :temporal (提供-01 …)), not as a second `and` op.
- Members of a group or unit: 车队 的 7 名 工作者 → (工作者 :part 车队); 国防军 的 狙击手 → (狙击手 :part armed-organization), not :possessor. Members of an organization: 哈马斯 武装 成员 → (成员 :mod (武装-01) :ARG1-of (have-org-role-92 :ARG2 哈马斯)). 工作 人员 (two tokens) → (人员 :ARG0-of (工作-01)), never 工作人员 or :mod 工作.
- Place + localizer + facility: 加沙 南部 的 医院 → (医院 :part (南部 :part (local-region "加沙"))); 加沙 地带 北部 港口 → (港口 :part (北部 :part region)); 加沙 中部 城市 代尔拜莱赫 → (city :part (中部 :part region)). Not :place 南部, not :part-of chains.
- 即使 / 虽然 X ， (Y) 还是 / 仍 Z, where both X and Z happened → but-91 :ARG1 X :ARG2 Z (have-concession-91 is also acceptable), never have-concessive-condition-91: concessive-condition only fits a hypothetical 即使 / 无论 ('even if').
- Senses from doc 10: 运回-01 (ARG1 thing moved, ARG2 destination; not 运-02), 混-03 (ARG0 entity sneaking in; not 混-00), 居-02 (ARG0 resident, ARG1 place; not 居于-00 with :place), 工作-01 (ARG0 worker). 发生-01 takes the happening event as :ARG0 (空袭 发生 → 发生-01 :ARG0 空袭-01) and the place it happens to as :ARG1. 葬 and 穿着 → 葬-00, 穿着-00.

## Edits so far (most recent last)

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
- applied modify: doc 10 gold used have-cause-91 for 致使 and kept 缘故 with include-91
- applied add: both runs again wrote and / :temporal 后 for narrative sequences in doc 10
- applied add: both runs wrote an and root for doc 10 s1; gold used identity-91 with :temporal
- applied add: doc 10 gold used :part, have-org-role-92 and 工作-01 where the runs wrote :possessor / :mod
- applied add: doc 10 gold used this pattern five times; the runs wrote :place or :part-of
- applied add: both runs wrote have-concessive-condition-91 for a factual 即使…还是 in doc 10; gold but-91
- applied add: the runs wrote wrong senses and roles for these lemmas in doc 10

The practice material is given to you in 5 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

## Practice document 11 (zh-t0011)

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
            :mod (s1m / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1q / 牌坊
            :quant 1
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :era (s1g / 古代
                :place (s1z / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG0-of (s2y / 衍生-01
            :cause (s2z / 制度
                :mod (s2j / 旌表)
                :mod (s2t / 贞节)
                :possessor (s2s / 社会
                    :era (s2f / 封建)
                    :place (s2k / country
                        :name (s2n / name :op1 "中国"))))
            :aspect state))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3i / identity-91
    :ARG1 (s3p / 牌坊
        :mod (s3m / 贞孝)
        :mod (s3m2 / 节烈))
    :ARG2 (s3j / 奖励
        :ARG0-of (s3y / 用于-01
            :ARG2 (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3s / 守节)
                    :mod (s3s2 / 守孝)
                    :possessor (s3f / 女性))
                :aspect habitual)
            :aspect state))
    :cause (s3k / 看重-01
        :ARG0 (s3c / 社会
            :place (s3z / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3g / 贞操
                :possessor (s3w / 妇女))
            :op2 (s3h / 孝义))
        :degree (s3d / 非常)
        :era (s3e / 时代
            :mod (s3fe / 封建))
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4q / 区分-01
    :ARG0 (s4p / 牌坊
        :mod (s4m / 贞孝节烈))
    :ARG1 (s4p2 / 牌坊
        :example (s4a / and
            :op1 (s4e1 / 贞节)
            :op2 (s4e2 / 贞寿)
            :op3 (s4e3 / 贞烈)
            :op4 (s4e4 / 节孝)
            :op5 (s4e5 / 节烈)))
    :mod (s4y / 亦)
    :cause (s4t / 同-01
        :polarity -
        :ARG0 (s4s / 事迹
            :mod (s4g / 生平)
            :possessor (s4r / 人士
                :quant (s4x / 每)
                :unit (s4u / 个)
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state)
    :aspect habitual)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / but-91
        :ARG1 (s5e / 存在-01
            :ARG1 (s5z / 制度
                :mod (s5j / 旌表)
                :mod (s5t / 贞节))
            :temporal (s5w / 早于
                :op1 (s5q / 秦代))
            :mod (s5y / 就)
            :aspect state)
        :ARG2 (s5r / 追溯-02
            :ARG0 (s5k / 记载
                :mod (s5zz / 早
                    :degree (s5ze / 最))
                :topic (s5p / 牌坊
                    :mod (s5m / 贞孝)
                    :mod (s5m2 / 节烈)))
            :ARG1 (s5ming / 明代)
            :aspect state))
    :op2 (s5d / 得到-01
        :ARG0 (s5p2 / 牌坊
            :mod (s5m3 / 贞孝)
            :mod (s5m4 / 节烈))
        :ARG1 (s5g / 保证-01
            :ARG0 (s5f / 法制)
            :aspect state)
        :mod (s5y2 / 亦)
        :temporal (s5n / 年间
            :op1 (s5ming2 / 明代))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 明清
        :quant 2
        :unit (s6u / 代))
    :place (s6d / 各地
        :part-of (s6z / country
            :name (s6n / name :op1 "中国")))
    :mod (s6y / 大肆)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7i / include-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod (s7g2 / 政府))
        :ARG1 (s7y / 银两
            :ARG0-of (s7u / 用以-01
                :ARG1 (s7x / 兴建-01
                    :ARG1 (s7p / 牌坊
                        :mod (s7m / 贞孝)
                        :mod (s7m2 / 节烈))
                    :aspect process)
                :aspect state))
        :era (s7q / 清代)
        :aspect performance)
    :ARG2 (s7f / 方法
        :quant 3
        :unit (s7u2 / 种)
        :purpose (s7c / 表扬-01
            :ARG0 (s7ch / 朝廷)
            :ARG1 (s7j / 旌表
                :mod (s7t / 贞节))
            :aspect habitual))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8s / 设立-01
    :ARG0 (s8g / 当局
        :era (s8q / 清代))
    :ARG1 (s8j / 节孝祠)
    :place (s8d / 各地
        :part-of (s8z / country
            :name (s8n / name :op1 "中国")))
    :mod (s8l / 最后)
    :cause (s8a / 达到-01
        :polarity -
        :ARG1 (s8e / 效果
            :mod (s8p / 彰显-01
                :ARG1 (s8o / and
                    :op1 (s8h / 守节)
                    :op2 (s8h2 / 守孝))
                :aspect state))
        :cause (s8y / 有限-01
            :ARG0 (s8u / 数目
                :mod (s8i / 银两
                    :ARG1-of (s8b / 拨发-01
                        :aspect performance)
                    :purpose (s8k / 建-01
                        :ARG1 (s8pf / 牌坊)
                        :aspect process)))
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9j / 旌表
        :mod (s9t / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9z / country
                :name (s9n2 / name :op1 "中华民国"))
            :aspect performance))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10z / 遭到-01
        :ARG0 (s10x / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10y / 要求-01
                :ARG1 (s10k / 恪守-01
                    :ARG0 (s10w / 女性)
                    :ARG1 (s10t / 贞节)
                    :aspect process)
                :aspect state))
        :ARG1 (s10c / 冲击-01
            :ARG1 s10x
            :aspect performance)
        :cause (s10a / and
            :op1 (s10j / 解放
                :mod (s10w2 / 女性))
            :op2 (s10d / 倡议
                :mod (s10p / 平等
                    :mod (s10nm / 男女)))
            :ARG1-of (s10i / 引发-01
                :ARG0 (s10u / 运动
                    :mod (s10xw / 新文化))
                :aspect performance))
        :mod (s10ji / 即)
        :temporal (s10bj / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11j / 旌表
        :mod (s11t / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect activity))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12g / government-organization
        :name (s12n / name :op1 "文物局")
        :part-of (s12c / county
            :name (s12n2 / name :op1 "衡阳县")
            :part-of (s12pv / province
                :name (s12n3 / name :op1 "湖南省")
                :part-of (s12k / country
                    :name (s12n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12p / 牌坊
        :quant 1
        :unit (s12u / 座)
        :mod (s12l / 最后)
        :mod (s12x / 现存)
        :mod (s12r / 考证-01
            :ARG1 (s12s / 时间)
            :aspect state)
        :mod (s12m / 贞孝)
        :mod (s12m2 / 节烈)
        :place (s12z / country
            :name (s12n5 / name :op1 "中国")))
    :manner (s12v / 考查-01
        :ARG0 s12g
        :aspect activity)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13d / 这)
            :unit (s13u / 座))
        :ARG1 (s13c / human-settlement
            :name (s13n / name :op1 "柳树村")
            :part-of (s13t / human-settlement
                :name (s13n2 / name :op1 "台源镇")
                :part-of (s13x / 县
                    :mod (s13g / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13v / 村民
            :mod (s13e / 当地))
        :ARG1 s13p
        :affectee (s13h / person
            :name (s13n3 / name :op1 "廖黄氏")
            :ARG0-of (s13s / 守节-01
                :aspect state)
            :ARG1-of (s13k / identity-91
                :ARG2 (s13kw / 寡妇)
                :aspect state))
        :temporal (s13y / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14b / 石匾)
        :place (s14s / 上
            :op1 (s14p / 牌坊))
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :ARG1-of (s14id / identity-91
                :ARG2 (s14e / string-entity :value "节励松筠")
                :aspect state)
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14zt / 总统
                            :mod (s14da / 大)
                            :ord (s14od / ordinal-entity
                                :value 2
                                :unit (s14u / 任)))))
                :aspect performance))
        :ARG2 (s14b2 / 石匾)
        :place (s14s2 / 上)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15t / 同-01
        :polarity -
        :ARG0 (s15x / 形式
            :mod (s15j / 建筑))
        :cause (s15d / 地区
            :quant (s15g / 各))
        :degree (s15l / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15x
            :ARG2 (s15p / 形式
                :mod (s15pl / 牌楼))
            :mod (s15y / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / 形式
                :quant (s15sh / 少数))
            :ARG2 (s15m / 形式
                :mod (s15mb / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :ARG1-of (s16c / 常用-01
                :place (s16s / 上面)
                :aspect habitual))
        :ARG2 (s16e / string-entity :value "钦旌节孝")
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16r / and
                :op1 (s16x / 资料
                    :mod (s16xi / 相)
                    :mod (s16f / 节妇))
                :op2 (s16sj / 事迹))
            :place (s16q / 其下)
            :aspect state)
        :op2 (s16k / 附-01
            :ARG1 (s16y / and
                :op1 (s16d1 / 对联
                    :mod (s16g / 相关))
                :op2 (s16d2 / 诗句))
            :place (s16l / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17x / 兴建-01
    :ARG1 (s17p / 牌坊
        :mod (s17m / 贞孝节烈))
    :condition (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17z / 准许-01
            :ARG0 (s17g / 官方)
            :aspect performance)
        :aspect performance)
    :aspect habitual)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18d / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造))
        :aspect habitual)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18z / 督抚
            :mod (s18s / 直省))
        :temporal (s18h / 后
            :op1 (s18f / 查访-01
                :aspect performance))
        :aspect habitual)
    :op3 (s18u / 上报-01
        :ARG2 (s18l / government-organization
            :name (s18n / name :op1 "礼部"))
        :aspect habitual)
    :op4 (s18q / 奏请-01
        :ARG1 (s18x / 旌表)
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19c / and
            :op1 (s19j / 建坊-00
                :ARG0 (s19o / and
                    :op1 (s19r / 人
                        :ARG1-of (s19b / 褒扬-01
                            :aspect performance)
                        :mod (s19x / 旌表
                            :mod (s19t / 贞节)))
                    :op2 (s19v / 家属)
                    :op3 (s19w / 同乡))
                :affectee s19r
                :aspect process)
            :op2 (s19k / 立-01
                :ARG0 s19o
                :ARG1 (s19e / 碑)
                :aspect process))
        :temporal (s19h / 时期
            :op1 (s19z / government-organization
                :name (s19n / name :op1 "北洋" :op2 "政府")))
        :aspect performance)
    :op2 (s19s / 撰-01
        :ARG0 (s19f / 官员
            :mod (s19d / 地方))
        :ARG1 (s19ce / 碑文)
        :mod (s19yi / 亦)
        :mod (s19qi / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20z / 撰写-01
    :ARG0 (s20h / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20o / have-org-role-92
            :ARG2 (s20g / government-organization
                :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20j / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20p / person
        :name (s20n3 / name :op1 "牛萧福贞")
        :ARG1-of (s20k / identity-91
            :ARG2 (s20w / 寡妇)
            :aspect state)
        :ARG0-of (s20s / 惨死-01
            :place (s20c / city
                :name (s20n4 / name :op1 "成都"))
            :aspect performance))
    :temporal (s20d / date-entity
        :era (s20e / 民国)
        :year 13
        :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21r / local-region
            :name (s21n / name :op1 "台金" :op2 "地区"))
        :ARG2 (s21p / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21t / 至少)
            :mod (s21m / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21b / building
            :name (s21n2 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n3 / name :op1 "金门县"))
                :aspect state)
            :ARG1-of (s21i / include-91
                :ARG2 s21p))
        :ARG2 (s21g / 古迹
            :mod (s21d / 国定))
        :mod (s21y / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22p / 牌坊
    :mod (s22q / 其他)
    :mod (s22y / 有名)
    :mod (s22m / 贞孝)
    :mod (s22m2 / 节烈)
    :ARG0-of (s22i / 包括-01
        :ARG1 (s22a / and
            :op1 (s22b / building
                :name (s22n / name :op1 "林氏贞孝坊")
                :ARG1-of (s22w / 位于-01
                    :ARG1 (s22d / city-district
                        :name (s22n2 / name :op1 "大甲区")
                        :part-of (s22c / city
                            :name (s22n3 / name :op1 "台中市")))
                    :aspect state))
            :op2 (s22b2 / building
                :name (s22n4 / name :op1 "黄氏节孝坊")
                :ARG1-of (s22w2 / 位于-01
                    :ARG1 (s22k / park
                        :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22c2 / city
                            :name (s22n6 / name :op1 "台北市")))
                    :aspect state)))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e / exist-91
        :ARG1 (s23c / city
            :name (s23n / name :op1 "厦门市")
            :part-of (s23pv / province
                :name (s23n2 / name :op1 "福建省")))
        :ARG2 (s23p / 牌坊
            :quant 11
            :unit (s23u / 座)
            :mod (s23t / 总共)
            :mod (s23m / 贞孝)
            :mod (s23m2 / 节烈))
        :mod (s23h / 还)
        :temporal (s23x / 现在)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23pv2 / province
            :name (s23n3 / name :op1 "湖南省"))
        :ARG2 (s23p2 / 牌坊
            :quant 1
            :unit (s23u2 / 座)
            :mod (s23z / 至少))
        :aspect state)
    :ARG1-of (s23s / have-source-91
        :ARG2 (s23b / 报道-01
            :ARG0 (s23w / newspaper
                :name (s23n4 / name :op1 "厦门晚报"))
            :temporal (s23d / date-entity
                :year 2013)
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24f / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24m / 贞节))
            :ARG1 (s24z / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24s2 / 社会
                    :era (s24fe / 封建)))
            :aspect state))
    :mod (s24y / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25g / 工具
                :purpose (s25x2 / 炫耀-01
                    :ARG0 (s25d / 人家
                        :mod (s25h / 大户)
                        :ARG1-of (s25f / 富有-01
                            :aspect state))
                    :ARG1 (s25t / 地位
                        :mod (s25y / 显赫)
                        :possessor s25d)
                    :aspect habitual))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25k / 关怀-01
            :polarity -
            :ARG0 s25p
            :ARG1 (s25w / 妇女
                :ARG0-of (s25s / 守节-01
                    :aspect state))
            :mod (s25z / 真正)
            :aspect state))
    :mod (s25yi / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3i)
               (s3i :overlap s3k)
               (document-creation-time :overlap s4q)
               (s4q :overlap s4t)
               (document-creation-time :before s5e)
               (s5e :before s5r)
               (s5r :overlap s5d)
               (document-creation-time :before s6x)
               (document-creation-time :before s7b)
               (s7b :before s7x)
               (document-creation-time :before s8s)
               (s8s :overlap s8a)
               (document-creation-time :before s9b)
               (s9b :before s9s)
               (document-creation-time :before s10z)
               (s10z :overlap s10c)
               (document-creation-time :before s11z)
               (s11z :before s11f)
               (document-creation-time :before s12d)
               (s12d :overlap s12f)
               (s12f :overlap s12v)
               (document-creation-time :before s13y)
               (s13y :overlap s13j)
               (document-creation-time :overlap s13w)
               (document-creation-time :before s14f)
               (s14f :before s14k)
               (s14k :after s14t)
               (document-creation-time :overlap s15t)
               (s15t :overlap s15i)
               (s15t :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16k)
               (document-creation-time :overlap s17x)
               (s17d :before s17x)
               (document-creation-time :before s18k)
               (s18k :overlap s18b)
               (s18f :before s18b)
               (s18b :before s18u)
               (s18u :before s18q)
               (document-creation-time :before s19y)
               (s19y :overlap s19s)
               (document-creation-time :before s20d)
               (s20d :overlap s20z)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21l)
               (document-creation-time :overlap s22i)
               (document-creation-time :overlap s23x)
               (s23x :overlap s23e)
               (s23x :overlap s23e2)
               (document-creation-time :before s23d)
               (s23d :overlap s23b)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s25r))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2y)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3y)
            (author :full-affirmative s4q)
            (author :full-negative s4t)
            (author :full-affirmative s5e)
            (author :full-affirmative s5r)
            (author :full-affirmative s5d)
            (author :full-affirmative s6x)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s8s)
            (author :full-negative s8a)
            (author :full-affirmative s8y)
            (author :full-affirmative s9s)
            (author :full-affirmative s9b)
            (author :full-affirmative s10z)
            (author :full-affirmative s10c)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12f)
            (author :full-affirmative s12v)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-negative s15t)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16k)
            (author :full-affirmative s17x)
            (author :full-affirmative s17d)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18u)
            (author :full-affirmative s18q)
            (author :full-affirmative s19y)
            (author :full-affirmative s19s)
            (author :full-affirmative s20z)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s22i)
            (author :full-affirmative s23e)
            (author :full-affirmative s23e2)
            (author :full-affirmative s23b)
            (author :full-affirmative s24r)
            (author :full-affirmative s25r)
            (s24r :full-affirmative s24f)
            (s24r :full-affirmative s24i)
            (s25r :full-affirmative s25i)
            (s25r :full-negative s25k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s12p :same-entity s13p)
            (s12c :same-entity s13x)
            (s13p :same-entity s14p)
            (s6p :same-entity s17p)
            (s24p :same-entity s25p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1b / 贞孝)
            :mod (s1c / 节烈))
        :ARG2 (s1q / 牌坊
            :quant 1
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1d / 产物
            :mod (s1e / 文化)
            :era (s1f / 古代
                :place (s1g / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2b / 贞孝)
        :mod (s2c / 节烈))
    :ARG2 (s2d / 产物
        :ARG0-of (s2e / 衍生-01
            :cause (s2f / 制度
                :mod (s2g / 旌表
                    :mod (s2h / 贞节))
                :place (s2j / 社会
                    :mod (s2k / 封建)
                    :place (s2o / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3i / identity-91
    :ARG1 (s3p / 牌坊
        :mod (s3b / 贞孝)
        :mod (s3c / 节烈))
    :ARG2 (s3j / 奖励
        :ARG1-of (s3y / 用于-01
            :ARG2 (s3z / 表扬-01
                :ARG1 (s3x / 行为
                    :mod (s3w / 女性)
                    :mod (s3v / 守节)
                    :mod (s3u / 守孝))
                :aspect habitual)
            :aspect state))
    :ARG1-of (s3r / have-reason-91
        :ARG2 (s3k / 看重-01
            :ARG0 (s3s / 社会
                :place (s3o / country
                    :name (s3n / name :op1 "中国")))
            :ARG1 (s3a / and
                :op1 (s3g / 贞操
                    :possessor (s3f / 妇女))
                :op2 (s3h / 孝义
                    :possessor s3f))
            :degree (s3d / 非常)
            :era (s3e / 时代
                :mod (s3m / 封建))
            :aspect state))
    :aspect state)

# ::snt 4
# sentence level graph:
(s4q / 区分-01
    :ARG1 (s4p / 牌坊
        :mod (s4b / 贞孝节烈))
    :ARG2 (s4r / 牌坊
        :example (s4a / and
            :op1 (s4c / 贞节)
            :op2 (s4d / 贞寿)
            :op3 (s4e / 贞烈)
            :op4 (s4f / 节孝)
            :op5 (s4g / 节烈)))
    :mod (s4h / 亦)
    :ARG1-of (s4r2 / have-reason-91
        :ARG2 (s4t / 同-01
            :ARG0 (s4s / 事迹
                :mod (s4m / 生平)
                :possessor (s4x / 人士
                    :quant (s4y / 每)
                    :unit (s4u / 个)
                    :ARG1-of (s4w / 表扬-01
                        :aspect performance)))
            :mod (s4j / 均)
            :polarity -
            :aspect state))
    :aspect habitual)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / but-91
        :ARG1 (s5e / 存在-01
            :ARG1 (s5z / 制度
                :mod (s5y / 旌表
                    :mod (s5x / 贞节)))
            :temporal (s5t / 早于
                :op1 (s5q / 秦代))
            :aspect state)
        :ARG2 (s5r / 追溯-02
            :ARG0 (s5j / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5m / 贞孝)
                    :mod (s5n / 节烈))
                :mod (s5k / 早
                    :degree (s5d / 最))
                :aspect state)
            :ARG1 (s5c / 明代)
            :aspect state))
    :op2 (s5g / 得到-01
        :ARG0 s5p
        :ARG1 (s5w / 保证
            :mod (s5v / 法制))
        :mod (s5h / 亦)
        :temporal (s5u / 年间
            :op1 (s5c2 / 明代))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6b / 贞孝节烈))
    :temporal (s6t / 明清
        :quant 2
        :unit (s6u / 代))
    :place (s6g / 各地
        :part-of (s6o / country
            :name (s6n / name :op1 "中国")))
    :manner (s6m / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7c / 当局
            :mod (s7d / 政府))
        :ARG1 (s7e / 银两
            :ARG0-of (s7f / 用以-01
                :ARG1 (s7g / 兴建-01
                    :ARG1 (s7p / 牌坊
                        :mod (s7q / 贞孝)
                        :mod (s7r / 节烈))
                    :aspect process)
                :aspect state))
        :aspect performance)
    :ARG2 (s7m / 方法
        :quant 1
        :unit (s7u / 种)
        :ARG1-of (s7k / include-91
            :ARG2 (s7l / 方法
                :quant 3
                :unit (s7v / 种)
                :ARG1-of (s7h / 表扬-01
                    :ARG0 (s7j / 朝廷)
                    :ARG1 (s7x / 旌表
                        :mod (s7y / 贞节))
                    :aspect habitual))))
    :era (s7z / 清代)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8s / 设立-01
    :ARG0 (s8c / 当局
        :era (s8e / 清代))
    :ARG1 (s8j / 节孝祠)
    :place (s8g / 各地
        :part-of (s8o / country
            :name (s8n / name :op1 "中国")))
    :temporal (s8l / 最后)
    :ARG1-of (s8r / have-reason-91
        :ARG2 (s8d / 达到-01
            :polarity -
            :ARG0 s8c
            :ARG1 (s8x / 效果
                :ARG0-of (s8w / 彰显-01
                    :ARG1 (s8a / and
                        :op1 (s8y / 守节)
                        :op2 (s8z / 守孝))
                    :aspect process))
            :cause (s8u / 有限-01
                :ARG0 (s8m / 数目
                    :possessor (s8b / 银两
                        :ARG0-of (s8k / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect process)))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9j / 旌表
        :mod (s9k / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9d / 建立-01
            :ARG1 (s9c / country
                :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10z / 遭到-01
        :ARG0 (s10f / 风俗
            :mod (s10g / 习惯)
            :ARG0-of (s10h / 要求-01
                :ARG1 (s10k / 恪守-01
                    :ARG0 (s10w / 女性)
                    :ARG1 (s10j / 贞节)
                    :aspect state)
                :aspect state))
        :ARG1 (s10c / 冲击-01
            :ARG0 (s10q / 倡议
                :mod (s10a / and
                    :op1 (s10r / 解放
                        :mod (s10w2 / 女性))
                    :op2 (s10p / 平等
                        :mod (s10m / 男女)))
                :ARG1-of (s10i / 引发-01
                    :ARG0 (s10y / 运动
                        :mod (s10x / 新文化))
                    :aspect performance))
            :aspect performance)
        :mod (s10e / 即)
        :temporal (s10t / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / 国民政府)
    :ARG1 (s11j / 旌表
        :mod (s11k / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 考查-01
        :ARG0 (s12o / 文物局
            :part-of (s12x / county
                :name (s12xn / name :op1 "衡阳县")
                :part-of (s12y / province
                    :name (s12yn / name :op1 "湖南省")
                    :part-of (s12z / country
                        :name (s12zn / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
        :ARG1 (s12p / 牌坊
            :mod (s12b / 贞孝)
            :mod (s12c / 节烈)
            :quant 1
            :unit (s12u / 座)
            :mod (s12l / 最后)
            :mod (s12m / 现存)
            :place (s12g / country
                :name (s12n / name :op1 "中国"))
            :mod (s12t / 时间
                :ARG1-of (s12v / 考证-01
                    :aspect state)))
        :temporal (s12d / date-entity
            :year 2015)
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 s12p
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13vn / name :op1 "柳树" :op2 "村")
            :part-of (s13z / human-settlement
                :name (s13zn / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13m / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13g / 寡妇
            :mod (s13h / 守节)
            :name (s13n / name :op1 "廖黄氏"))
        :temporal (s13t / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :mod (s14e / string-entity
                :value "节励松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14m / name :op1 "中华民国"))
                        :ARG3 (s14r / 总统
                            :mod (s14d / 大)
                            :ord (s14q / ordinal-entity
                                :value 2
                                :unit (s14u / 任)))))
                :aspect performance))
        :ARG2 s14s
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15t / 同-01
        :polarity -
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :cause (s15d / 地区
            :mod (s15e / 各))
        :mod (s15l / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15g / 形式
                :mod (s15h / 牌楼))
            :mod (s15y / 一般)
            :aspect state)
        :op2 (s15k / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15m / 形式
                :mod (s15n / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :place (s16s / 上面)
            :ARG1-of (s16c / 常用-01
                :aspect habitual))
        :ARG2 (s16y / 字
            :example (s16e / string-entity
                :value "钦旌节孝"))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16k / 记载-01
            :ARG1 (s16r / and
                :op1 (s16t / 资料)
                :op2 (s16u / 事迹)
                :mod (s16f / 节妇))
            :place (s16q / 其下)
            :aspect habitual)
        :op2 (s16w / 附-01
            :ARG1 (s16v / and
                :op1 (s16x / 对联)
                :op2 (s16h / 诗句)
                :mod (s16g / 相关))
            :place (s16p / 两侧)
            :aspect habitual)))

# ::snt 17
# sentence level graph:
(s17d / 得到-01
    :ARG0 (s17p / 牌坊
        :mod (s17b / 贞孝节烈))
    :ARG1 (s17z / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1 s17p
        :ARG2 (s17x / 兴建-01
            :ARG1 s17p
            :aspect process)
        :aspect performance)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18d / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造))
        :aspect habitual)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18z / 督抚
            :mod (s18y / 直省))
        :temporal (s18h / 后
            :op1 (s18q / 查访-01
                :ARG0 s18g
                :aspect performance))
        :aspect habitual)
    :op3 (s18f / 奏请-00
        :ARG0 s18g
        :ARG1 (s18r / 旌表)
        :temporal (s18t / 后
            :op1 (s18u / 上报-01
                :ARG2 (s18l / government-organization
                    :name (s18n / name :op1 "礼部"))
                :aspect performance))
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19r / and
            :op1 (s19p / 人
                :ARG1-of (s19b / 褒扬-01
                    :instrument (s19j / 旌表
                        :mod (s19k / 贞节))
                    :aspect performance))
            :op2 (s19f / 家属)
            :op3 (s19t / 同乡))
        :ARG2 (s19c / and
            :op1 (s19d / 建-01
                :ARG1 (s19e / 坊)
                :affectee s19p
                :aspect performance)
            :op2 (s19h / 立-00
                :ARG1 (s19i / 碑)
                :aspect performance))
        :temporal (s19s / 时期
            :op1 (s19z / 政府
                :mod (s19n / 北洋)))
        :aspect habitual)
    :op2 (s19x / 撰-00
        :ARG0 (s19o / 官员
            :mod (s19m / 地方))
        :ARG1 (s19w / 碑文)
        :mod (s19v / 亦)
        :manner (s19q / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20x / 撰写-01
    :ARG0 (s20j / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20o / have-org-role-92
            :ARG2 (s20g / government-organization
                :name (s20m / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20c / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20w / 寡妇
        :name (s20q / name :op1 "牛萧福贞")
        :ARG0-of (s20s / 惨死-01
            :place (s20u / city
                :name (s20v / name :op1 "成都"))
            :aspect performance))
    :temporal (s20d / date-entity
        :era (s20e / 民国)
        :year 13
        :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21l / 内
            :op1 (s21r / local-region
                :name (s21n / name :op1 "台金" :op2 "地区")))
        :ARG2 (s21p / 牌坊
            :mod (s21b / 贞孝)
            :mod (s21c / 节烈)
            :quant 10
            :mod (s21m / 至少)
            :unit (s21u / 座))
        :aspect state)
    :op2 (s21z / 列为-01
        :ARG1 (s21f / building
            :name (s21g / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21i / include-91
                :ARG2 s21p)
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21x / county
                    :name (s21y / name :op1 "金门县"))
                :aspect state))
        :ARG2 (s21j / 古迹
            :mod (s21k / 国定))
        :mod (s21h / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 牌坊
    :mod (s22c / 其他)
    :mod (s22d / 有名)
    :mod (s22e / 贞孝)
    :mod (s22f / 节烈)
    :ARG0-of (s22i / 包括-01
        :ARG1 (s22a / and
            :op1 (s22g / building
                :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
                :ARG0-of (s22w / 位于-01
                    :ARG1 (s22x / city-district
                        :name (s22y / name :op1 "大甲区")
                        :part-of (s22z / city
                            :name (s22m / name :op1 "台中市")))
                    :aspect state))
            :op2 (s22h / building
                :name (s22o / name :op1 "黄氏" :op2 "节孝坊")
                :ARG0-of (s22q / 位于-01
                    :ARG1 (s22r / 内
                        :op1 (s22s / park
                            :name (s22t / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                            :part-of (s22u / city
                                :name (s22v / name :op1 "台北市"))))
                    :aspect state)))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23m / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23a / and
        :op1 (s23e / exist-91
            :ARG1 (s23l / 内
                :op1 (s23c / city
                    :name (s23d / name :op1 "厦门市")
                    :part-of (s23f / province
                        :name (s23g / name :op1 "福建省"))))
            :ARG2 (s23p / 牌坊
                :mod (s23b / 贞孝)
                :mod (s23h / 节烈)
                :quant 11
                :mod (s23t / 总共)
                :unit (s23u / 座))
            :temporal (s23x / 现在)
            :mod (s23y / 还)
            :aspect state)
        :op2 (s23i / exist-91
            :ARG1 (s23j / province
                :name (s23k / name :op1 "湖南省"))
            :ARG2 (s23q / 牌坊
                :quant 1
                :mod (s23z / 至少)
                :unit (s23v / 座))
            :aspect state))
    :temporal (s23w / date-entity
        :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24m / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24j / 贞节))
            :ARG1 (s24f / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24z / 糟粕
                :possessor (s24x / 社会
                    :mod (s24y / 封建)))
            :aspect state))
    :manner (s24h / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25g / 工具
                :ARG1-of (s25h / 炫耀-01
                    :ARG0 (s25f / 人家
                        :mod (s25d / 大户)
                        :mod (s25e / 富有))
                    :ARG1 (s25t / 地位
                        :mod (s25u / 显赫)
                        :possessor s25f)
                    :aspect habitual))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25k / 关怀-01
            :polarity -
            :ARG1 (s25w / 妇女
                :mod (s25v / 守节))
            :mod (s25z / 真正)
            :aspect state))
    :mod (s25y / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (s2i :after s2e)
               (document-creation-time :overlap s3i)
               (s3i :overlap s3y)
               (s3i :overlap s3z)
               (s3i :overlap s3k)
               (document-creation-time :overlap s4q)
               (s4q :overlap s4t)
               (s4q :overlap s4w)
               (document-creation-time :before s5e)
               (s5e :overlap s5r)
               (s5e :overlap s5j)
               (s5e :overlap s5g)
               (document-creation-time :before s6x)
               (document-creation-time :before s7b)
               (s7b :before s7g)
               (s7b :overlap s7h)
               (document-creation-time :before s8s)
               (s8s :after s8d)
               (s8d :overlap s8u)
               (s8d :overlap s8w)
               (s8s :after s8k)
               (document-creation-time :before s9s)
               (s9s :after s9d)
               (document-creation-time :before s10z)
               (s10z :overlap s10c)
               (s10c :after s10i)
               (s10z :overlap s10h)
               (document-creation-time :before s11f)
               (s11f :after s11z)
               (document-creation-time :before s12d)
               (s12d :overlap s12k)
               (s12k :before s12f)
               (document-creation-time :overlap s12v)
               (document-creation-time :before s13j)
               (s13t :overlap s13j)
               (document-creation-time :overlap s13w)
               (document-creation-time :overlap s14k)
               (s14k :after s14f)
               (s14k :after s14t)
               (document-creation-time :overlap s15t)
               (s15t :overlap s15i)
               (s15t :overlap s15k)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16c)
               (document-creation-time :overlap s16k)
               (document-creation-time :overlap s16w)
               (document-creation-time :overlap s17d)
               (s17d :before s17z)
               (s17z :before s17x)
               (document-creation-time :overlap s18k)
               (s18k :overlap s18b)
               (s18b :after s18q)
               (s18b :before s18f)
               (s18f :after s18u)
               (document-creation-time :before s19y)
               (s19y :overlap s19x)
               (s19y :overlap s19d)
               (s19y :overlap s19h)
               (s19y :after s19b)
               (document-creation-time :before s20d)
               (s20d :overlap s20x)
               (s20x :after s20s)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21z)
               (document-creation-time :overlap s22i)
               (document-creation-time :overlap s22w)
               (document-creation-time :overlap s22q)
               (document-creation-time :before s23r)
               (s23w :overlap s23r)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23i)
               (document-creation-time :overlap s24r)
               (s24r :overlap s24b)
               (s24r :overlap s24i)
               (document-creation-time :overlap s25r)
               (s25r :overlap s25i)
               (s25r :overlap s25k)
               (s25i :overlap s25h))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s3i)
            (author :full-affirmative s3y)
            (author :full-affirmative s3z)
            (author :full-affirmative s3k)
            (author :full-affirmative s4q)
            (author :full-negative s4t)
            (author :full-affirmative s4w)
            (author :full-affirmative s5e)
            (author :full-affirmative s5r)
            (author :full-affirmative s5j)
            (author :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7b)
            (author :full-affirmative s7f)
            (author :full-affirmative s7g)
            (author :full-affirmative s7h)
            (author :full-affirmative s8s)
            (author :full-negative s8d)
            (author :full-affirmative s8u)
            (author :full-affirmative s8w)
            (author :full-affirmative s8k)
            (author :full-affirmative s9s)
            (author :full-affirmative s9d)
            (author :full-affirmative s10z)
            (author :full-affirmative s10c)
            (author :full-affirmative s10h)
            (author :full-affirmative s10k)
            (author :full-affirmative s10i)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12v)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-negative s15t)
            (author :full-affirmative s15i)
            (author :full-affirmative s15k)
            (author :full-affirmative s16i)
            (author :full-affirmative s16c)
            (author :neutral-affirmative s16k)
            (author :neutral-affirmative s16w)
            (author :partial-affirmative s17d)
            (author :partial-affirmative s17z)
            (author :partial-affirmative s17x)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s18f)
            (author :full-affirmative s18u)
            (author :full-affirmative s19y)
            (author :full-affirmative s19b)
            (author :full-affirmative s19d)
            (author :full-affirmative s19h)
            (author :full-affirmative s19x)
            (author :full-affirmative s20x)
            (author :full-affirmative s20s)
            (author :full-affirmative s21e)
            (author :full-affirmative s21z)
            (author :full-affirmative s21w)
            (author :full-affirmative s22i)
            (author :full-affirmative s22w)
            (author :full-affirmative s22q)
            (author :full-affirmative s23r)
            (author :full-affirmative s23e)
            (author :full-affirmative s23i)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-negative s25k)
            (author :full-affirmative s25h))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s17p)
            (s17p :same-entity s21p)
            (s21p :same-entity s22b)
            (s22b :same-entity s23p)
            (s23p :same-entity s24p)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :mod 封建
  you have, the gold does not: 衍生-01 :ARG0 产物; 衍生-01; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :era 封建; 衍生-01 :aspect state; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG0 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 守节; 行为 :mod 守孝; 行为 :possessor 女性; 表扬-01 :aspect habitual; 用于-01 :aspect state; identity-91 :cause 看重-01; 贞操 :possessor 妇女 ... (1 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 牌坊 :mod and; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: 牌坊 :example and; 区分-01 :cause 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 事迹; 事迹 :possessor 人士; 同-01 :mod 均; 同-01 :aspect state; 区分-01 :aspect habitual
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 早 ... (10 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载; 早 :degree 最; 牌坊 :mod 贞孝 ... (20 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 明清 :quant 二; 二; 各地 :part country; 兴建-01 :manner 大肆; 兴建-01 :aspect performance
  you have, the gold does not: 明清 :quant 2; country :part 各地; 兴建-01 :mod 大肆; 兴建-01 :aspect activity
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 拨发-01; 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 拨发-01 :purpose 兴建-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种 ... (7 more)
  you have, the gold does not: include-91; include-91 :ARG1 拨发-01; 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 用以-01 :ARG0 银两; 用以-01; 用以-01 :ARG1 兴建-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 用以-01 :aspect state ... (8 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 拨发-01 :purpose 建-01; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 :mod 彰显-01 ... (2 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; country :part 各地; 设立-01 :mod 最后; 设立-01 :cause 达到-01; 效果 :mod 彰显-01; 彰显-01 :aspect state; 达到-01 :cause 有限-01; 银两 :purpose 建-01; 达到-01 :aspect state
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01 :aspect state; 要求-02 :aspect performance; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and ... (7 more)
  you have, the gold does not: 要求-01 :ARG0 习惯; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 恪守-01 :aspect process; 要求-01 :aspect state; and :op1 解放; 解放; 解放 :mod 女性; and :op2 倡议; 倡议; 倡议 :mod 平等; 平等; 平等 :mod 男女 ... (4 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect activity
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod and; and ... (10 more)
  you have, the gold does not: name :op1 "文物局"; county :part government-organization; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country; country :name name ... (23 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (9 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源镇"; 县 :part human-settlement; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊 ... (14 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二 ... (6 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 上; 上 :op1 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; identity-91 :ARG1 字; identity-91; identity-91 :ARG2 string-entity; string-entity; string-entity :value "节励松筠" ... (15 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 因应-01 :aspect state; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :cause 地区; 同-01 :degree 略; 略; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and :op2 identity-91; identity-91 :ARG1 形式; 形式 :quant 少数; 形式
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01; and :op1 事迹 ... (16 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 常用-01 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; and :op1 资料; 资料 :mod 相; 相; 资料 :mod 节妇; and :op2 事迹; 记载-01 :place 其下 ... (10 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :condition 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 兴建-01 :aspect habitual
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00; 奏请-00 :ARG1 旌表 ... (4 more)
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 报告-01 :aspect habitual; consecutive :op3 上报-01; 上报-01 :aspect habitual; consecutive :op4 奏请-01; 奏请-01; 奏请-01 :ARG1 旌表; 奏请-01 :aspect habitual
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 建坊-00 :aspect performance; and :ARG2 撰-00; 撰-00 ... (11 more)
  you have, the gold does not: and :op1 允许-01; and :op1 建坊-00; 人 :mod 旌表; 建坊-00 :aspect process; and :op2 立-01; 立-01 :ARG0 and; 立-01 :ARG1 碑; 碑; 立-01 :aspect process; 允许-01 :temporal 时期; 时期; 时期 :op1 government-organization; 允许-01 :aspect performance; and :op2 撰-01 ... (6 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person; individual-person :name name ... (9 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee person; person; person :name name; identity-91 :ARG1 person; identity-91; identity-91 :ARG2 寡妇; identity-91 :aspect state; 惨死-01 :ARG0 person ... (7 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊; name :op1 "金门"
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG1 building; name; name :op1 "金门县" ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏"; 贞孝坊 :place district; district; district :name name; city :part district ... (10 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op1 "林氏贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (9 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (10 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :mod 还; exist-91 :temporal 现在; exist-91 :aspect state; and :op2 exist-91; exist-91; exist-91 :ARG1 province; exist-91 :ARG2 牌坊; exist-91 :aspect state ... (10 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01 ... (2 more)
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 富有-01 :ARG1 人家; 富有-01; 富有-01 :aspect state; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 贞节牌坊; 守节-01 :ARG0 妇女; 守节-01 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (author :full-affirmative identity-91(s7)); (牌坊(s1) :same-entity 牌坊(s7)) ... (120 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (区分-01(s4) :overlap 同-01(s4)); (author :full-negative 同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :before 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (拨发-01(s7) :before 兴建-01(s7)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (设立-01(s8) :overlap 达到-01(s8)); (author :full-negative 达到-01(s8)); (document-creation-time :before 建立-01(s9)); (建立-01(s9) :before 实行-01(s9)); (document-creation-time :before 遭到-01(s10)); (遭到-01(s10) :overlap 冲击-01(s10)); (执政-01(s11) :before 废除-01(s11)); (document-creation-time :before date-entity(s12)); (date-entity(s12) :overlap 发现-01(s12)) ... (43 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度
  you have, the gold does not: 衍生-01 :ARG0 产物; 衍生-01; 衍生-01 :cause 制度; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 女性; 行为 :mod 守节; 行为 :mod 守孝; 表扬-01 :aspect habitual; 用于-01 :aspect state; have-reason-91 :ARG1 identity-91; have-reason-91 ... (4 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01 :ARG0 牌坊; 牌坊 :mod and; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: 区分-01 :ARG2 牌坊; 牌坊 :example and; have-reason-91 :ARG1 区分-01; have-reason-91; have-reason-91 :ARG2 同-01; 同-01; 同-01 :ARG0 事迹; 事迹 :possessor 人士; 同-01 :mod 均; 同-01 :polarity -; 同-01 :aspect state; 区分-01 :aspect habitual
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊 ... (11 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 旌表 :mod 贞节; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝 ... (14 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 明清 :quant 二; 二; 各地 :part country
  you have, the gold does not: 明清 :quant 2; country :part 各地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 拨发-01 :purpose 兴建-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 ... (5 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 用以-01 :ARG0 银两; 用以-01; 用以-01 :ARG1 兴建-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 用以-01 :aspect state; 拨发-01 :aspect performance; identity-91 :ARG2 方法 ... (13 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01 ... (6 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; country :part 各地; 设立-01 :temporal 最后; have-reason-91 :ARG1 设立-01; have-reason-91; have-reason-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 彰显-01 :ARG0 效果; 彰显-01 :aspect process; 达到-01 :cause 有限-01; 数目 :possessor 银两; 建-01 :ARG0 银两; 达到-01 :aspect state
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect habitual
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 遭到-01 :ARG0 习惯; 习惯 :mod 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance ... (10 more)
  you have, the gold does not: 遭到-01 :ARG0 风俗; 风俗 :mod 习惯; 要求-01 :ARG0 风俗; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 要求-01 :aspect state; 冲击-01 :ARG0 倡议; 倡议; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等 ... (6 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 国民政府; 废除-01 :temporal 后; 后 :op1 执政-01
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod and ... (11 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 文物局; 文物局; county :part 文物局; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province ... (24 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (7 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (8 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二 ... (9 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :mod string-entity; string-entity; string-entity :value "节励松筠"; 题写-01 :ARG1 字; have-org-role-92 :ARG1 individual-person; have-org-role-92 ... (10 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :cause 地区; 地区 :mod 各; 同-01 :mod 略; 略; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and :op2 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01; and :op1 事迹 ... (16 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; identity-91 :ARG2 字; 字; 字 :example string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; and :op1 资料; and :op2 事迹; and :mod 节妇; 记载-01 :place 其下 ... (10 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00 :aspect performance; 上报-01 :mod 在; 在
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 报告-01 :aspect habitual; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :temporal 后; 后; 后 :op1 上报-01; 奏请-00 :aspect habitual
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 立-01 ... (16 more)
  you have, the gold does not: and :op1 允许-01; 褒扬-01 :instrument 旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect performance; and :op2 立-00; 立-00; 立-00 :ARG1 碑; 碑; 立-00 :aspect performance ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person; individual-person :name name ... (9 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee 寡妇; 寡妇 :name name; 惨死-01 :ARG0 寡妇; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国 ... (2 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊; name :op1 "金门"
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 内; 内 :op1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; include-91 :ARG1 building; include-91 ... (6 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (7 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (10 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (8 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :ARG1 内; 内; 内 :op1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建; 认为-01 :manner 普遍
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 炫耀-01 :ARG1 工具; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative identity-91(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)) ... (105 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (identity-91(s2) :after 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 用于-01(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (identity-91(s3) :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (区分-01(s4) :overlap 同-01(s4)); (区分-01(s4) :overlap 表扬-01(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :overlap 追溯-02(s5)); (存在-01(s5) :overlap 记载-01(s5)); (存在-01(s5) :overlap 得到-01(s5)); (author :full-affirmative 记载-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (拨发-01(s7) :before 兴建-01(s7)); (拨发-01(s7) :overlap 表扬-01(s7)); (author :full-affirmative 用以-01(s7)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)) ... (77 more)

## Practice document 12 (zh-t0003)

The document, one sentence per line: the sentence number, a tab, its words.

1	城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。
2	该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 地区 的 列治文山 设有 分部 。
3	该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以 有线 电视 、 宽带 电视 和 卫星 电视 接收 ， 后者 于 启播 初期 则 在 贝尔 公司 的 宽带 电视 系统 播放 。
4	与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。
5	城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。
6	该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。
7	世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 。
8	该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。
9	世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙 之父 ） 于 多伦多 创办 的 加拿大 中文 电视 有限 公司 （ 简称 「 中文 电视 」 ） 。
10	而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 中文 电视 的 牌照 上 加入 条款 ， 限制 该台 于 启播 两年 内 不能 于卑诗省 落地 ， 令 世界 电视 得以 维持 其 省内 唯一 中文 电视台 的 地位 。
11	温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 资产 ， 并 同时 以 380 万元 收购 国泰 电视 。
12	两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌照 改组 为 城市 电视 ， 而 原属 中文 电视 的 全国性 电视 牌照 则 改组 为 新 时代 电视 。
13	改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 制作 一些 本地 节目 。
14	新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。
15	罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。
16	然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。
17	有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 普通话 频道 ， 对象 由 讲 粤语 的 香港 移民 转移 为 讲 普通话 的 中国 移民 和 台湾 移民 ， 并 改为 播放 中国 大陆 和 台湾 电视台 制作 的 节目 。
18	粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。
19	城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。
20	申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。
21	该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时代坊 商场 ， 全面 采用 了 数码制式 的 摄影 用具 。
22	城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放 普通话 节目 。
23	申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。
24	新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 5 月 23 日以 「 城市 2 高清 台 」 的 名义 启播 。
25	城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。
26	为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。
27	除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。
28	城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并 于 当晚 11 : 30 （ 星期六 11 : 40 、 星期日 11 : 50 ） 回放 。
29	节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。
30	此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 种类 的 节目 ， 包括 《 在 加 学 英语 》 、 《 城市 大 视界 》 、 《 专家 来 开讲 》 、 《 枫华 博览 》 、 《 都市 有约 》 、 《 新 枫采 》 、 《 家国 纵横 》 和 《 两岸 三地 加国 情 》 。
31	城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1m / 收费)
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :temporal (s1s / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1e / 设-01
        :ARG0 s1c
        :ARG1 (s1j / 时段
            :mod (s1p / 节目
                :medium (s1x / and
                    :op1 (s1l2 / language
                        :name (s1n4 / name :op1 "韩语"))
                    :op2 (s1l3 / language
                        :name (s1n5 / name :op1 "越南语")))))
        :aspect habitual))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :ARG1-of (s2o / have-org-role-92
                :ARG2 (s2t / 台
                    :mod (s2m2 / 该)))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2m / 大)
                :ARG3 (s2z / 最)))
        :ARG2 (s2k / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2s / 子公司
                    :possessor (s2j / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2h2 / 总部
            :possessor s2k)
        :ARG3 (s2c / city
            :name (s2n3 / name :op1 "列治文")
            :part-of (s2r / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2p / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设有-01
        :ARG0 s2k
        :ARG1 (s2b / 分部)
        :ARG2 (s2c2 / city
            :name (s2n6 / name :op1 "列治文山")
            :part-of (s2r2 / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设有-01
        :ARG0 (s3t / 台
            :mod (s3m0 / 该))
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3n / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3c
        :ARG2 (s3d / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :ARG0-of (s3b1 / 播放-01
                    :medium (s3q1 / 标清)
                    :aspect habitual)
                :ARG1-of (s3i2 / identity-91
                    :ARG2 (s3tai / 台
                        :ord (s3o / ordinal-entity :value 1))))
            :op2 (s3p / broadcast-program
                :name (s3n2 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG0-of (s3b2 / 播放-01
                    :medium (s3q2 / 高清)
                    :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :place (s3g / 全国)
        :medium (s3e / and
            :op1 (s3e1 / 电视
                :mod (s3y / 有线))
            :op2 (s3e2 / 电视
                :mod (s3k / 宽带))
            :op3 (s3e3 / 电视
                :mod (s3w / 卫星)))
        :aspect habitual)
    :op4 (s3b3 / 播放-01
        :ARG0 s3p
        :medium (s3x / 系统
            :mod (s3v / 电视
                :mod (s3k2 / 宽带))
            :possessor (s3bc / company
                :name (s3n3 / name :op1 "贝尔")))
        :temporal (s3f / 初期
            :op1 (s3q / 启-01
                :ARG1 (s3q3 / 播-01
                    :aspect performance)
                :aspect performance))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4e / and
            :op1 (s4m / 频道
                :mod (s4z / 主)
                :possessor (s4x / company
                    :name (s4n / name :op1 "新" :op2 "时代" :op3 "电视")
                    :ARG1-of (s4i / identity-91
                        :ARG2 (s4g / 姊妹台
                            :possessor (s4c / company
                                :name (s4n2 / name :op1 "城市" :op2 "电视"))))))
            :op2 (s4q / 频道
                :quant 2
                :unit (s4u / 条)
                :possessor s4c))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4q
        :place (s4y / 全国)
        :mod (s4w / 各自)
        :medium (s4s / 讯号
            :mod (s4t / 同一))
        :aspect habitual)
    :op3 (s4b / 设-01
        :polarity -
        :ARG0 s4c
        :ARG1 (s4f / and
            :op1 (s4v1 / 版
                :mod (s4r1 / country-region
                    :name (s4n3 / name :op1 "加东")))
            :op2 (s4v2 / 版
                :mod (s4r2 / country-region
                    :name (s4n4 / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5z / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5v / city
            :name (s5n3 / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6m / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod (s6e / 电视
                :mod (s6s / 收费))
            :mod (s6d2 / 地区性)
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6o / government-organization
                    :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6i / identity-91
                        :ARG2 (s6o2 / government-organization
                            :name (s6n3 / name :op1 "CRTC")))))
            )
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6b / 播-01
            :aspect performance)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7f / 范围
            :mod (s7g / 广播)
            :possessor (s7c / company
                :name (s7n / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7c
        :ARG1 (s7h / 社群
            :mod (s7z / 族裔
                :mod (s7m / 少数))
            :place (s7i / 内
                :op1 s7p))
        :medium (s7y / 语言
            :example (s7e / and
                :op1 (s7y1 / language
                    :name (s7n3 / name :op1 "粤语"))
                :op2 (s7y2 / language
                    :name (s7n4 / name :op1 "国语"))
                :op3 (s7y3 / language
                    :name (s7n5 / name :op1 "旁遮普语"))))
        :aspect habitual)
    :op3 (s7b / 设-01
        :ARG1 (s7h2 / 总部
            :possessor s7c)
        :ARG3 (s7r / road
            :name (s7n6 / name :op1 "温哥华市甘比街"))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :polarity -
        :ARG1 (s8b / 播放-01
            :ARG0 (s8t / 台
                :mod (s8m / 该))
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8s / 收费
            :mod (s8h / 户
                :mod (s8f / 定义)))
        :aspect state)
    :op3 (s8c / 取消-01
        :ARG1 (s8x / 限制
            :mod (s8z / 此))
        :temporal (s8e / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9d / 电视
                :mod (s9s / 收费)
                :mod (s9z / 中文))
            :mod (s9q / 全国性))
        :ARG2 (s9o / government-organization
            :name (s9n2 / name :op1 "CRTC"))
        :temporal (s9y / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批-01
        :ARG0 (s9g / 当局)
        :ARG1 (s9r / 予-01
            :ARG1 (s9l2 / 牌照
                :mod (s9t / 此))
            :ARG2 (s9c / company
                :name (s9n3 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9f / 创办-01
                    :ARG0 (s9m / individual-person
                        :name (s9n4 / name :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-92
                            :ARG2 (s9m2 / individual-person
                                :name (s9n5 / name :op1 "章小蕙"))
                            :ARG3 (s9fa / 父)))
                    :place (s9d2 / city
                        :name (s9n6 / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9j / 简称-01
                    :ARG2 (s9c2 / company
                        :name (s9n7 / name :op1 "中文" :op2 "电视"))
                    :aspect state))
            :aspect performance)
        :temporal (s9y2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10r / have-reason-91
        :ARG1 (s10c / and
            :op1 (s10k / 认为-01
                :ARG0 (s10d / 当局)
                :ARG1 (s10s / 支持-01
                    :ARG0 (s10l / local-region
                        :name (s10n / name :op1 "温哥华" :op2 "地区"))
                    :ARG1 (s10t / 电视台
                        :quant 2
                        :unit (s10u / 间)
                        :mod (s10z / 中文)
                        :ARG0-of (s10j2 / 竞争-01
                            :mod (s10x / 相互)
                            :aspect state))
                    :aspect state)
                :aspect state)
            :op2 (s10i / 加入-02
                :ARG0 s10d
                :ARG1 (s10o / 条款
                    :ARG0-of (s10q / 限制-02
                        :ARG1 (s10t2 / 台
                            :mod (s10m / 该))
                        :ARG2 (s10v / 落地-01
                            :polarity -
                            :ARG0 s10t2
                            :place (s10p / province
                                :name (s10n2 / name :op1 "卑诗省"))
                            :temporal (s10w / 内
                                :op1 (s10tq / temporal-quantity
                                    :quant 2
                                    :unit (s10y / 年)
                                    :mod (s10h / 后
                                        :op1 (s10qb / 启-01
                                            :ARG1 (s10bo / 播-01
                                                :aspect performance)
                                            :aspect performance))))
                            :aspect process)
                        :ARG2-of (s10hr / have-reason-91
                            :ARG1 (s10wc / 维持-01
                                :ARG0 (s10sj / company
                                    :name (s10n3 / name :op1 "世界" :op2 "电视"))
                                :ARG1 (s10st / 地位
                                    :mod (s10tv / 电视台
                                        :mod (s10zw / 中文)
                                        :mod (s10oy / 唯一)
                                        :place (s10ne / 内
                                            :op1 s10p)))
                                :aspect process))
                        :aspect state))
                :ARG2 (s10pl / 牌照
                    :possessor (s10zc / company
                        :name (s10n4 / name :op1 "中文" :op2 "电视")))
                :aspect performance))
        :ARG2 (s10jn / 见-01
            :ARG0 s10d
            :ARG1 (s10cz / 处于-00
                :ARG1 (s10by / 业
                    :mod (s10gb / 广播)
                    :mod (s10ca / company
                        :name (s10n5 / name :op1 "加拿大" :op2 "中文" :op3 "电视")))
                :ARG2 (s10jd / 阶段
                    :mod (s10qs / 起步))
                :temporal (s10dn / 当年)
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 宣布-01
        :ARG0 (s11e / and
            :op1 (s11c / company
                :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
                :possessor (s11f / individual-person
                    :name (s11n2 / name :op1 "冯永发")
                    :ARG1-of (s11i / identity-91
                        :ARG2 (s11b / 商人
                            :mod (s11h / 华裔)
                            :place (s11v / city
                                :name (s11n3 / name :op1 "温哥华")))))
                :mod (s11q / 旗下))
            :op2 (s11d / company
                :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11s / 斥资-01
            :ARG0 s11e
            :ARG2 (s11m / monetary-quantity
                :quant 9250000
                :unit (s11u / 加元))
            :ARG1 (s11g / 收购-01
                :ARG0 s11e
                :ARG1 (s11z / 资产
                    :possessor (s11w / company
                        :name (s11n5 / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :aspect process)
        :temporal (s11y / date-entity :year 1992)
        :aspect performance)
    :op2 (s11g2 / 收购-01
        :ARG0 s11c
        :ARG1 (s11t / company
            :name (s11n6 / name :op1 "国泰" :op2 "电视"))
        :instrument (s11m2 / monetary-quantity
            :quant 3800000
            :unit (s11u2 / 元))
        :temporal (s11ts / 同时)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12g / 获-01
        :ARG0 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :ARG1 (s12p / 批准-01
            :ARG0 (s12c / government-organization
                :name (s12n / name :op1 "CRTC"))
            :ARG1 s12j
            :aspect performance)
        :temporal (s12d / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12f / 分别)
        :aspect performance)
    :op2 (s12r / 改组-01
        :ARG1 (s12l / 牌照
            :mod (s12e / 电视
                :mod (s12q / 地区性))
            :ARG0-of (s12s / 属-02
                :ARG1 (s12t / company
                    :name (s12n2 / name :op1 "国泰" :op2 "电视"))
                :mod (s12y / 原)))
        :end-state (s12c2 / company
            :name (s12n3 / name :op1 "城市" :op2 "电视"))
        :temporal (s12sw / 随后)
        :mod (s12yi / 亦)
        :aspect performance)
    :op3 (s12r2 / 改组-01
        :ARG1 (s12l2 / 牌照
            :mod (s12e2 / 电视
                :mod (s12q2 / 全国性))
            :ARG0-of (s12s2 / 属-02
                :ARG1 (s12t2 / company
                    :name (s12n4 / name :op1 "中文" :op2 "电视"))
                :mod (s12y2 / 原)))
        :end-state (s12c3 / company
            :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13l / 限于-02
            :ARG0 (s13c / company
                :name (s13n / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13i / 以内
                :op1 (s13p / province
                    :name (s13n2 / name :op1 "卑诗省")))
            :ARG2 (s13g / 广播-01
                :ARG0 s13c
                :aspect habitual)
            :ARG1-of (s13j / 继续-01
                :aspect state)
            :temporal (s13h / 后
                :op1 (s13r / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13d / identity-91
            :ARG1 (s13y / 语言
                :mod (s13s / 服务)
                :mod (s13z / 主要))
            :ARG2 (s13e / and
                :op1 (s13y1 / language
                    :name (s13n3 / name :op1 "粤语"))
                :op2 (s13y2 / language
                    :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13o / 播放-01
            :ARG0 s13c
            :ARG1 (s13m / 节目
                :possessor (s13at / company
                    :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13k / 开始-01
                :aspect performance)
            :aspect habitual))
    :ARG2 (s13x / 制作-01
        :ARG0 s13c
        :ARG1 (s13bn / 节目
            :quant (s13q / 一些)
            :mod (s13bd / 本地))
        :mod (s13ye / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14c / company
        :name (s14n / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14c
        :ARG1 (s14t / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14f / 发展-05
            :manner (s14z / 集中)
            :ARG1 (s14x / company
                :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect process)
        :aspect process)
    :temporal (s14d / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15n / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15z / 转型-01
            :ARG0 (s15t / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 电视台
                :mod (s15u / 有线))
            :end-state (s15f / 频道
                :mod (s15g / 广播
                    :mod (s15d / 地面)))
            :aspect process)
        :op2 (s15j / 加入-02
            :ARG1 (s15v / 电视节目
                :medium (s15l / language
                    :quant 11
                    :unit (s15k / 种)))
            :aspect process))
    :temporal (s15s / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG2 (s16a / and
        :op1 (s16c / 改变-01
            :ARG0 (s16x / company
                :name (s16n / name :op1 "新" :op2 "时代"))
            :ARG1 (s16i / 初衷)
            :temporal (s16h / 后来)
            :aspect performance)
        :op2 (s16s / 表示-01
            :ARG0 s16x
            :ARG1 (s16w / 无意-01
                :ARG0 s16x
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16l / 牌照
                        :possessor (s16t / company
                            :name (s16n2 / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16g / 听证会
                :mod (s16o / government-organization
                    :name (s16n3 / name :op1 "CRTC")))
            :aspect performance)
        :op3 (s16k / 告吹-01
            :ARG0 (s16j / 计划)
            :ARG1-of (s16r / have-reason-91
                :ARG2 s16s)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17g / 改革-01
        :ARG0 (s17c / company
            :name (s17n / name :op1 "城市" :op2 "电视"))
        :ARG1-of (s17r / have-reason-91
            :ARG2 (s17j / 见-01
                :ARG1 (s17z / 增加-01
                    :ARG1 (s17m / 移民
                        :ARG0-of (s17l / 来自-01
                            :ARG1 (s17e / and
                                :op1 (s17k1 / country
                                    :name (s17n2 / name :op1 "中国"))
                                :op2 (s17k2 / country-region
                                    :name (s17n3 / name :op1 "台湾")))
                            :aspect state)
                        :ARG0-of (s17q / 操-00
                            :ARG1 (s17y / language
                                :name (s17n4 / name :op1 "普通话"))
                            :aspect state))
                    :mod (s17zj / 逐渐)
                    :aspect process)
                :aspect state))
        :mod (s17zd / 再度)
        :temporal (s17t / date-entity :year 1998 :month 6 :day 1)
        :aspect performance)
    :op2 (s17f / 转型-01
        :ARG0 s17c
        :end-state (s17p / 频道
            :quant 1
            :unit (s17u / 个)
            :mod (s17q2 / 全)
            :medium (s17y2 / language
                :name (s17n5 / name :op1 "普通话")))
        :aspect performance)
    :op3 (s17x / 转移-01
        :ARG1 (s17d / 对象)
        :source (s17m2 / 移民
            :mod (s17h / country-region
                :name (s17n6 / name :op1 "香港"))
            :ARG0-of (s17v / 讲-01
                :ARG1 (s17y3 / language
                    :name (s17n7 / name :op1 "粤语"))
                :aspect habitual))
        :end-state (s17e2 / and
            :op1 (s17m3 / 移民
                :mod (s17k3 / country
                    :name (s17n8 / name :op1 "中国"))
                :ARG0-of (s17v2 / 讲-01
                    :ARG1 (s17y4 / language
                        :name (s17n9 / name :op1 "普通话"))
                    :aspect habitual))
            :op2 (s17m4 / 移民
                :mod (s17k4 / country-region
                    :name (s17n10 / name :op1 "台湾"))
                :ARG0-of (s17v3 / 讲-01
                    :ARG1 y4
                    :aspect habitual)))
        :aspect performance)
    :op4 (s17w / 改为-01
        :ARG1 s17c
        :ARG2 (s17b / 播放-01
            :ARG0 s17c
            :ARG1 (s17jm / 节目
                :ARG1-of (s17zz / 制作-01
                    :ARG0 (s17tv / 电视台
                        :place (s17pl / and
                            :op1 (s17r1 / country-region
                                :name (s17n11 / name :op1 "中国" :op2 "大陆"))
                            :op2 (s17r2 / country-region
                                :name (s17n12 / name :op1 "台湾"))))
                    :aspect performance))
            :aspect habitual)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18x / company
            :name (s18n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18t / 电视)
            :possessor (s18i / 移民
                :mod (s18y / 粤语)
                :mod (s18h / country-region
                    :name (s18n2 / name :op1 "香港"))))
        :aspect performance)
    :op2 (s18w / 调往-01
        :ARG1 (s18j / 节目
            :quant (s18q / 小部分)
            :possessor (s18c / company
                :name (s18n3 / name :op1 "亚洲" :op2 "电视")
                :place (s18h2 / country-region
                    :name (s18n4 / name :op1 "香港"))))
        :ARG2 s18x
        :purpose (s18b / 播放-01
            :ARG0 s18x
            :ARG1 s18j
            :aspect habitual)
        :mod (s18yi / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19s / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :ARG2 (s19q / 电视
            :mod (s19qa / 全国性)
            :mod (s19qb / 收费))
        :source (s19r / 电视
            :mod (s19ra / 地区性)
            :mod (s19rb / 收费))
        :aspect process)
    :ARG2 (s19o / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20b / 播放-01
        :ARG0 (s20c / company
            :name (s20n / name :op1 "城市" :op2 "电视"))
        :place (s20g / 全国)
        :ARG1-of (s20k / 开始-01
            :aspect performance)
        :temporal (s20d2 / date-entity :year 2001 :season (s20z / 秋季))
        :mod (s20y / 亦)
        :aspect habitual))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21h / 总部
            :possessor (s21t / 台
                :mod (s21m / 该))
            :place (s21v / city
                :name (s21n / name :op1 "温哥华")
                :part-of (s21r / country-region
                    :name (s21n2 / name :op1 "加西"))))
        :companion (s21x / company
            :name (s21n3 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :source (s21j / 旧址
            :place (s21l / road
                :name (s21n4 / name :op1 "百老汇西街")
                :part-of (s21c / city
                    :name (s21n5 / name :op1 "温哥华" :op2 "市"))))
        :goal (s21b / building
            :name (s21n6 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21s / 属-02
                :ARG0 (s21g / company
                    :name (s21n7 / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21z / 同)))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21k / 采用-01
        :ARG0 s21h
        :ARG1 (s21y / 用具
            :mod (s21w / 摄影)
            :mod (s21zs / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22s / 申请-01
        :ARG0 (s22c / company
            :name (s22n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22g / 创办-01
            :ARG1 (s22p / 频道
                :quant 1
                :unit (s22u / 条)
                :mod (s22l / 另)
                :mod (s22q / 全国性)
                :mod (s22d / 电视
                    :mod (s22e / 收费)))
            :aspect process)
        :ARG2 (s22o / government-organization
            :name (s22n2 / name :op1 "CRTC"))
        :manner (s22m / 名义
            :mod (s22t / broadcast-program
                :name (s22n3 / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22y / date-entity :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22p
        :ARG1 (s22j / 节目
            :medium (s22k / language
                :name (s22n4 / name :op1 "普通话")))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :polarity -
        :ARG0 (s23t / 台
            :mod (s23m / 该))
        :ARG1 (s23o / 播-01
            :aspect performance)
        :mod (s23y / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24c / company
            :name (s24n / name :op1 "新" :op2 "时代"))
        :ARG1 (s24g / 创办-01
            :ARG1 (s24t / broadcast-program
                :name (s24n2 / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (s24z / 遂)
        :mod (s24r / 重新)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 (s24s2 / 申请-01
            :aspect performance)
        :mod (s24zz / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG1 (s24o / 播-01
            :aspect performance)
        :manner (s24m / 名义
            :mod (s24t2 / broadcast-program
                :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :mod (s24za / 再)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01
        :ARG0 (s25p / 频道
            :mod (s25z / 主)
            :possessor (s25c / company
                :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25t / 电视剧
            :quant 3
            :unit (s25u / 套))
        :temporal (s25x / 现时)
        :frequency (s25f / 每天)
        :mod (s25m / 重点)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25t
        :ARG2 (s25e / and
            :op1 (s25r1 / country-region
                :name (s25n2 / name :op1 "中国" :op2 "大陆"))
            :op2 (s25r2 / country-region
                :name (s25n3 / name :op1 "台湾")))
        :mod (s25y / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26b / 播放-01
    :ARG1 (s26t / 电视剧
        :mod (s26m / 该)
        :quant 3
        :unit (s26u / 文件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26q / temporal-quantity
            :quant 1
            :unit (s26d / 天)))
    :mod (s26y / 亦)
    :purpose (s26j / 迎合-01
        :ARG1 (s26g / 观众
            :mod (s26s / 时区
                :mod (s26z / 不同)))
        :aspect process)
    :purpose (s26p / 配合-01
        :ARG1 (s26f / 覆盖-01
            :ARG0 (s26c / 台
                :mod (s26mm / 该))
            :ARG1 (s26a / 岸
                :quant 2
                :mod (s26e / 东西))
            :medium (s26x / 讯号
                :mod (s26dy / 单一))
            :aspect state)
        :aspect process)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27z / 自制-01
        :ARG0 (s27c / company
            :name (s27n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27p / 电视节目)
        :mod (s27y / 亦)
        :purpose (s27m / 满足-01
            :ARG2 (s27t / 条款
                :mod (s27k / 制作
                    :mod (s27b / 本地))
                :ARG1-of (s27d / 定下-00
                    :ARG0 (s27o / government-organization
                        :name (s27n2 / name :op1 "CRTC"))
                    :aspect performance))
            :aspect process)
        :aspect habitual)
    :ARG2 (s27g / 购入-00
        :ARG0 s27c
        :ARG1 (s27p2 / 电视节目)
        :source (s27h / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28n / 新闻节目
            :ARG1-of (s28z / 自制-01
                :ARG0 (s28c / company
                    :name (s28n2 / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :ARG1-of (s28i / identity-91
                :ARG2 (s28s / show
                    :name (s28n3 / name :op1 "晚间" :op2 "新闻"))))
        :temporal (s28x / 现时)
        :frequency (s28f / 每晚)
        :time (s28h / h19m30)
        :aspect habitual)
    :op2 (s28d / identity-91
        :ARG1 (s28l / 长度
            :mod (s28j / 节目)
            :temporal (s28w / 工作日))
        :ARG2 (s28q / temporal-quantity
            :quant 1
            :unit (s28u / 小时))
        :aspect state)
    :op3 (s28e / identity-91
        :ARG1 (s28l2 / 长度
            :mod (s28j2 / 节目)
            :temporal (s28w2 / 周末))
        :ARG2 (s28q2 / temporal-quantity
            :quant 0.5
            :unit (s28u2 / 小时))
        :aspect state)
    :op4 (s28g / 回放-00
        :ARG1 s28n
        :temporal (s28t / and
            :op1 (s28t1 / date-entity
                :dayperiod (s28dp / 晚)
                :time (s28h2 / h23m30))
            :op2 (s28t2 / date-entity
                :weekday (s28wd / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28t3 / date-entity
                :weekday (s28wd2 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29z / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29s / 直播室
            :place (s29b / building
                :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29e / and
            :op1 (s29p1 / individual-person
                :name (s29n2 / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person
                :name (s29n3 / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person
                :name (s29n4 / name :op1 "成松子")))
        :ARG1 (s29h / 主播)
        :manner (s29l / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company
            :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30x / 新闻节目
            :possessor (s30e / and
                :op1 (s30t1 / company
                    :name (s30n2 / name :op1 "中央" :op2 "电视台")
                    :place (s30k / country
                        :name (s30n3 / name :op1 "中国")))
                :op2 (s30t2 / company
                    :name (s30n4 / name :op1 "TVBS")
                    :place (s30r / country-region
                        :name (s30n5 / name :op1 "台湾")))))
        :instrument (s30j / 技术
            :mod (s30w / 卫星))
        :mod (s30y / 亦)
        :aspect habitual)
    :op2 (s30b / 播出-01
        :ARG1 s30x
        :temporal (s30s / 时间
            :mod (s30l / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30g / 节目
            :mod (s30u / 种类
                :mod (s30q / 其它))
            :ARG0-of (s30h / 包括-01
                :ARG1 (s30d / and
                    :op1 (s30p1 / broadcast-program
                        :name (s30m1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30p2 / broadcast-program
                        :name (s30m2 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30p3 / broadcast-program
                        :name (s30m3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30p4 / broadcast-program
                        :name (s30m4 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30p5 / broadcast-program
                        :name (s30m5 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30p6 / broadcast-program
                        :name (s30m6 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30p7 / broadcast-program
                        :name (s30m7 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30p8 / broadcast-program
                        :name (s30m8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30yy / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j / 介乎-01
        :ARG0 (s31s / 时段
            :mod (s31p / 节目
                :medium (s31l / language
                    :name (s31n / name :op1 "韩语")))
            :possessor (s31c / company
                :name (s31n2 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31r / range
            :op1 (s31d1 / date-entity
                :time (s31h1 / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31k / 介乎-01
        :ARG0 (s31b / 播放-01
            :ARG1 (s31p2 / 节目
                :medium (s31l2 / language
                    :name (s31n3 / name :op1 "越南语")))
            :aspect habitual)
        :ARG1 (s31r2 / range
            :op1 (s31d3 / date-entity
                :time (s31h3 / h01m30))
            :op2 (s31d4 / date-entity
                :time (s31h4 / h04m00)))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1e)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2e)
               (s2i :overlap s2f)
               (document-creation-time :overlap s3s)
               (s3s :overlap s3i)
               (s3s :overlap s3r)
               (s3s :overlap s3b1)
               (s3s :overlap s3b2)
               (s3s :overlap s3b3)
               (s3b3 :after s3q)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4p)
               (s4d :overlap s4b)
               (document-creation-time :overlap s5z)
               (document-creation-time :before s6c)
               (s6c :before s6g)
               (s6d :overlap s6g)
               (document-creation-time :before s6d)
               (s6g :before s6q)
               (document-creation-time :before s7l)
               (s7l :overlap s7s)
               (s7l :overlap s7b)
               (document-creation-time :before s8y)
               (s8y :overlap s8l)
               (document-creation-time :before s8e)
               (s8e :overlap s8c)
               (document-creation-time :before s9y)
               (s9y :overlap s9a)
               (document-creation-time :before s9y2)
               (s9y2 :overlap s9p)
               (s9a :before s9p)
               (s9p :before s9f)
               (document-creation-time :before s10k)
               (s10k :overlap s10s)
               (s10k :overlap s10jn)
               (s10k :before s10i)
               (s10i :overlap s10q)
               (s10q :before s10v)
               (s10q :before s10wc)
               (document-creation-time :before s11y)
               (s11y :overlap s11x)
               (s11x :before s11s)
               (s11x :overlap s11g2)
               (document-creation-time :before s12d1)
               (s12d1 :overlap s12p)
               (s12p :before s12r)
               (s12r :overlap s12r2)
               (document-creation-time :before s13r)
               (s13r :before s13l)
               (s13l :overlap s13d)
               (s13l :overlap s13o)
               (s13l :overlap s13x)
               (document-creation-time :before s14d)
               (s14d :overlap s14p)
               (s14p :before s14s)
               (document-creation-time :before s15p)
               (s15p :before s15z)
               (s15z :overlap s15j)
               (document-creation-time :before s16c)
               (s16c :overlap s16s)
               (s16s :before s16k)
               (document-creation-time :before s17t)
               (s17t :overlap s17f)
               (s17f :overlap s17x)
               (s17f :overlap s17w)
               (s17g :overlap s17f)
               (s17z :before s17g)
               (document-creation-time :before s18d)
               (s18d :overlap s18w)
               (document-creation-time :before s19d)
               (s19d :overlap s19s)
               (document-creation-time :before s20d)
               (s20d :overlap s20p)
               (document-creation-time :before s20d2)
               (s20d2 :overlap s20b)
               (document-creation-time :before s21d)
               (s21d :overlap s21q)
               (s21q :before s21k)
               (document-creation-time :before s22y)
               (s22y :overlap s22s)
               (s22s :before s22b)
               (document-creation-time :before s23d)
               (s23d :overlap s23p)
               (s23p :before s23q)
               (document-creation-time :before s24d)
               (s24d :overlap s24s)
               (document-creation-time :before s24d2)
               (s24d2 :overlap s24p)
               (document-creation-time :before s24d3)
               (s24d3 :overlap s24q)
               (document-creation-time :overlap s25b)
               (s25b :overlap s25g)
               (document-creation-time :overlap s26b)
               (s26b :overlap s26j)
               (s26b :overlap s26p)
               (document-creation-time :overlap s27z)
               (s27z :overlap s27g)
               (document-creation-time :overlap s28b)
               (s28b :overlap s28d)
               (s28b :overlap s28e)
               (s28b :before s28g)
               (document-creation-time :overlap s29z)
               (s29z :before s29d)
               (document-creation-time :overlap s30i)
               (s30i :overlap s30b)
               (s30i :overlap s30z)
               (document-creation-time :overlap s31j)
               (s31j :overlap s31k))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3b1)
            (author :full-affirmative s3b2)
            (author :full-affirmative s3b3)
            (author :full-affirmative s3q)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4b)
            (author :neutral-affirmative s5z)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7b)
            (author :full-negative s8y)
            (author :full-affirmative s8l)
            (author :full-affirmative s8c)
            (author :full-affirmative s9a)
            (author :full-affirmative s9p)
            (author :full-affirmative s9f)
            (author :full-affirmative s10k)
            (author :partial-negative s10s)
            (author :full-affirmative s10jn)
            (author :full-affirmative s10i)
            (author :full-affirmative s10q)
            (author :full-negative s10v)
            (author :full-affirmative s10wc)
            (author :full-affirmative s11x)
            (author :full-affirmative s11s)
            (author :full-affirmative s11g2)
            (author :full-affirmative s12p)
            (author :full-affirmative s12r)
            (author :full-affirmative s12r2)
            (author :full-affirmative s13r)
            (author :full-affirmative s13l)
            (author :full-affirmative s13d)
            (author :full-affirmative s13o)
            (author :full-affirmative s13x)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s15p)
            (author :full-affirmative s15z)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16s)
            (author :full-affirmative s16w)
            (author :full-affirmative s16k)
            (author :full-affirmative s17g)
            (author :full-affirmative s17z)
            (author :full-affirmative s17f)
            (author :full-affirmative s17x)
            (author :full-affirmative s17w)
            (author :full-affirmative s18d)
            (author :full-affirmative s18w)
            (author :full-affirmative s19s)
            (author :full-affirmative s20p)
            (author :full-affirmative s20b)
            (author :full-affirmative s21q)
            (author :full-affirmative s21k)
            (author :full-affirmative s22s)
            (author :full-affirmative s22b)
            (author :full-affirmative s23p)
            (author :full-negative s23q)
            (author :full-affirmative s24s)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s25b)
            (author :full-affirmative s25g)
            (author :full-affirmative s26b)
            (author :full-affirmative s26j)
            (author :full-affirmative s27z)
            (author :full-affirmative s27g)
            (author :full-affirmative s28b)
            (author :full-affirmative s28d)
            (author :full-affirmative s28e)
            (author :full-affirmative s28g)
            (author :full-affirmative s29z)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s31j)
            (author :full-affirmative s31k))
    :coref ((s1c :same-entity s2t)
            (s1c :same-entity s3t)
            (s1c :same-entity s4c)
            (s1c :same-entity s5c)
            (s1c :same-entity s6t)
            (s1c :same-entity s8t)
            (s5w :same-entity s7c)
            (s7c :same-entity s9w)
            (s1c :same-entity s13c)
            (s1c :same-entity s17c)
            (s1c :same-entity s20c)
            (s1c :same-entity s21t)
            (s6o :same-entity s9o)
            (s9o :same-entity s12c)
            (s1c :same-entity s23t)
            (s1c :same-entity s26c)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / identity-91
        :ARG1 (s1c / company
            :name (s1d / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1e / 电视台
            :quant 1
            :unit (s1f / 间)
            :mod (s1g / 收费)
            :place (s1h / country
                :name (s1i / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1j / 广播-01
        :ARG0 s1c
        :temporal (s1k / 时段
            :quant (s1l / 大部分))
        :medium (s1m / language
            :name (s1n / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1o / 设-01
        :ARG0 s1c
        :ARG1 (s1p / 时段
            :mod (s1q / 节目
                :medium (s1r / and
                    :op1 (s1s / language
                        :name (s1t / name :op1 "韩语"))
                    :op2 (s1u / language
                        :name (s1v / name :op1 "越南语")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / identity-91
        :ARG1 (s2c / 股东
            :ARG1-of (s2d / have-org-role-92
                :ARG2 (s2e / 台
                    :mod (s2f / 该)))
            :ARG1-of (s2g / have-degree-91
                :ARG2 (s2h / 大)
                :ARG3 (s2i / 最)))
        :ARG2 (s2j / company
            :name (s2k / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2l / identity-91
                :ARG2 (s2m / 子公司
                    :possessor (s2n / company
                        :name (s2o / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2p / 设-01
        :ARG1 (s2q / 总部
            :possessor s2j)
        :ARG3 (s2r / city
            :name (s2s / name :op1 "列治文")
            :part-of (s2t / local-region
                :name (s2u / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2v / province
                    :name (s2w / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2x / 设有-01
        :ARG0 s2j
        :ARG1 (s2y / 分部)
        :ARG2 (s2z / city
            :name (s2a2 / name :op1 "列治文山")
            :part-of (s2b2 / local-region
                :name (s2c2 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2d2 / province
                    :name (s2e2 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 设有-01
        :ARG0 (s3c / 台
            :mod (s3d / 该))
        :ARG1 (s3e / 频道
            :quant 2
            :unit (s3f / 条)
            :ARG1-of (s3g / identity-91
                :ARG2 (s3h / and
                    :op1 (s3i / 频道
                        :mod (s3j / 主)
                        :ARG1-of (s3k / 播放-01
                            :medium (s3l / 标清)
                            :aspect habitual)
                        :ARG1-of (s3m / identity-91
                            :ARG2 (s3n / 台
                                :ord (s3o / ordinal-entity :value 1))))
                    :op2 (s3p / broadcast-program
                        :name (s3q / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG1-of (s3r / 播放-01
                            :medium (s3s / 高清)
                            :aspect habitual)))))
        :temporal (s3t / 现时)
        :mod (s3u / 分别)
        :aspect state)
    :op2 (s3v / 接收-01
        :ARG1 s3i
        :place (s3w / 全国)
        :medium (s3x / and
            :op1 (s3y / 电视
                :mod (s3z / 有线))
            :op2 (s3a2 / 电视
                :mod (s3b2 / 宽带))
            :op3 (s3c2 / 电视
                :mod (s3d2 / 卫星)))
        :aspect habitual)
    :op3 (s3e2 / 播放-01
        :ARG1 s3p
        :temporal (s3f2 / 初期
            :op1 (s3g2 / 启-01
                :ARG1 (s3h2 / 播-01
                    :aspect performance)
                :aspect performance))
        :place (s3i2 / 系统
            :mod (s3j2 / 电视
                :mod (s3k2 / 宽带))
            :possessor (s3l2 / company
                :name (s3m2 / name :op1 "贝尔" :op2 "公司")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 不同-01
        :ARG0 (s4c / and
            :op1 (s4d / 频道
                :mod (s4e / 主)
                :possessor (s4f / company
                    :name (s4g / name :op1 "新" :op2 "时代" :op3 "电视")
                    :ARG1-of (s4h / identity-91
                        :ARG2 (s4i / 姊妹台
                            :possessor (s4j / company
                                :name (s4k / name :op1 "城市" :op2 "电视"))))))
            :op2 (s4l / 频道
                :quant 2
                :unit (s4m / 条)
                :possessor s4j))
        :aspect state)
    :op2 (s4n / 播放-01
        :ARG1 s4l
        :place (s4o / 全国)
        :mod (s4p / 各自)
        :medium (s4q / 讯号
            :mod (s4r / 同一))
        :aspect habitual)
    :op3 (s4s / 设-01
        :polarity -
        :ARG1 (s4t / and
            :op1 (s4u / 版
                :mod (s4v / country-region
                    :name (s4w / name :op1 "加东")))
            :op2 (s4x / 版
                :mod (s4y / country-region
                    :name (s4z / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 追溯-02
    :ARG0 (s5b / 历史
        :possessor (s5c / company
            :name (s5d / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5e / company
        :name (s5f / name :op1 "世界" :op2 "电视")
        :place (s5g / city
            :name (s5h / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 创办-01
        :ARG0 (s6c / individual-person
            :name (s6d / name :op1 "刘天均"))
        :ARG1 (s6e / 台
            :mod (s6f / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6e
        :ARG1 (s6h / 牌照
            :mod (s6i / 地区性)
            :mod (s6j / 电视
                :mod (s6k / 收费))
            :ARG1-of (s6l / 发放-01
                :ARG0 (s6m / government-organization
                    :name (s6n / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6o / identity-91
                        :ARG2 (s6p / government-organization
                            :name (s6q / name :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6r / date-entity :year 1982)
        :aspect performance)
    :op3 (s6s / 启-01
        :ARG1 (s6t / 播-01
            :aspect performance)
        :temporal (s6u / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 限于-01
        :ARG0 (s7c / 范围
            :mod (s7d / 广播)
            :possessor (s7e / company
                :name (s7f / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7g / province
            :name (s7h / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7i / 服务-01
        :ARG0 s7e
        :ARG1 (s7j / 社群
            :mod (s7k / 族裔
                :mod (s7l / 少数))
            :place (s7m / 省内))
        :medium (s7n / 语言
            :example (s7o / and
                :op1 (s7p / language
                    :name (s7q / name :op1 "粤语"))
                :op2 (s7r / language
                    :name (s7s / name :op1 "国语"))
                :op3 (s7t / language
                    :name (s7u / name :op1 "旁遮普语"))))
        :aspect habitual)
    :op3 (s7v / 设-01
        :ARG1 (s7w / 总部
            :possessor s7e)
        :ARG3 (s7x / road
            :name (s7y / name :op1 "温哥华" :op2 "市甘比街"))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 允许-01
        :polarity -
        :ARG1 (s8c / 播放-01
            :ARG0 (s8d / 台
                :mod (s8e / 该))
            :ARG1 (s8f / 广告)
            :aspect process)
        :temporal (s8g / 当年)
        :aspect state)
    :op2 (s8h / 来自-01
        :ARG0 (s8i / 收入)
        :ARG1 (s8j / 收费
            :mod (s8k / 定义户))
        :aspect state)
    :op3 (s8l / 取消-01
        :ARG1 (s8m / 限制
            :mod (s8n / 此))
        :temporal (s8o / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9b / 申请-01
        :ARG0 (s9c / company
            :name (s9d / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9e / 牌照
            :mod (s9f / 全国性)
            :mod (s9g / 电视
                :mod (s9h / 中文)
                :mod (s9i / 收费)))
        :ARG2 (s9j / government-organization
            :name (s9k / name :op1 "CRTC"))
        :temporal (s9l / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9m / 批-01
        :ARG0 (s9n / 当局)
        :ARG1 (s9o / 予-01
            :ARG1 (s9p / 牌照
                :mod (s9q / 此))
            :ARG2 (s9r / company
                :name (s9s / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9t / 创办-01
                    :ARG0 (s9u / individual-person
                        :name (s9v / name :op1 "章建国")
                        :ARG1-of (s9w / have-rel-role-92
                            :ARG2 (s9x / individual-person
                                :name (s9y / name :op1 "章小蕙"))
                            :ARG3 (s9z / 父)))
                    :place (s9a2 / city
                        :name (s9b2 / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9c2 / 简称-01
                    :ARG2 (s9d2 / company
                        :name (s9e2 / name :op1 "中文" :op2 "电视"))))
            :aspect performance)
        :temporal (s9f2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 认为-01
        :ARG0 (s10c / 当局)
        :ARG1 (s10d / 支持-01
            :ARG0 (s10e / 地区
                :mod (s10f / city
                    :name (s10g / name :op1 "温哥华")))
            :ARG1 (s10h / 电视台
                :mod (s10i / 中文)
                :quant 2
                :unit (s10j / 间)
                :ARG0-of (s10k / 竞争-01
                    :mod (s10l / 相互)
                    :aspect state))
            :aspect state)
        :ARG1-of (s10m / have-reason-91
            :ARG2 (s10n / 见-01
                :ARG1 (s10o / 处于-01
                    :ARG0 (s10p / 业正
                        :mod (s10q / 广播)
                        :mod (s10r / 电视
                            :mod (s10s / 中文)
                            :place (s10t / country
                                :name (s10u / name :op1 "加拿大"))))
                    :ARG1 (s10v / 阶段
                        :mod (s10w / 起步))
                    :temporal (s10x / 当年)
                    :aspect state)))
        :aspect state)
    :op2 (s10y / 加入-02
        :ARG0 s10c
        :ARG1 (s10z / 条款
            :ARG0-of (s10a2 / 限制-01
                :ARG1 (s10b2 / 落地-01
                    :polarity -
                    :ARG0 (s10c2 / 台
                        :mod (s10d2 / 该))
                    :place (s10e2 / province
                        :name (s10f2 / name :op1 "卑诗省"))
                    :temporal (s10g2 / 内
                        :op1 (s10h2 / temporal-quantity
                            :quant 2
                            :unit (s10i2 / 年)))
                    :start (s10j2 / 启-01
                        :ARG1 (s10k2 / 播-01
                            :aspect performance)
                        :aspect performance)
                    :aspect process)
                :ARG2-of (s10l2 / have-reason-91
                    :ARG1 (s10m2 / 维持-01
                        :ARG0 (s10n2 / company
                            :name (s10o2 / name :op1 "世界" :op2 "电视"))
                        :ARG1 (s10p2 / 地位
                            :possessor s10n2
                            :mod (s10q2 / 电视台
                                :mod (s10r2 / 中文)
                                :mod (s10s2 / 唯一)
                                :place (s10t2 / 省内)))
                        :aspect state))
                :aspect performance))
        :ARG2 (s10u2 / 牌照
            :possessor (s10v2 / company
                :name (s10w2 / name :op1 "中文" :op2 "电视")))
        :ARG1-of (s10x2 / have-reason-91
            :ARG2 s10b)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 宣布-01
        :ARG0 (s11c / and
            :op1 (s11d / company
                :name (s11e / name :op1 "新" :op2 "时代" :op3 "集团")
                :mod (s11f / 旗下)
                :possessor (s11g / individual-person
                    :name (s11h / name :op1 "冯永发")
                    :ARG1-of (s11i / identity-91
                        :ARG2 (s11j / 商人
                            :mod (s11k / 华裔)
                            :place (s11l / city
                                :name (s11m / name :op1 "温哥华"))))))
            :op2 (s11n / company
                :name (s11o / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11p / 斥资-01
            :ARG0 s11c
            :ARG1 (s11q / 收购-01
                :ARG0 s11c
                :ARG1 (s11r / 资产
                    :possessor (s11s / company
                        :name (s11t / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :ARG2 (s11u / monetary-quantity
                :quant 9250000
                :unit (s11v / 加元))
            :aspect process)
        :temporal (s11w / date-entity :year 1992)
        :aspect performance)
    :op2 (s11x / 收购-01
        :ARG0 s11c
        :ARG1 (s11y / company
            :name (s11z / name :op1 "国泰" :op2 "电视"))
        :instrument (s11a2 / monetary-quantity
            :quant 3800000
            :unit (s11b2 / 元))
        :temporal (s11c2 / 同时)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 获-01
        :ARG0 (s12c / 交易
            :quant 2
            :unit (s12d / 项))
        :ARG1 (s12e / 批准-01
            :ARG0 (s12f / government-organization
                :name (s12g / name :op1 "CRTC"))
            :aspect performance)
        :mod (s12h / 分别)
        :temporal (s12i / and
            :op1 (s12j / date-entity :year 1993 :month 10)
            :op2 (s12k / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12l / and
        :op1 (s12m / 改组-01
            :ARG1 (s12n / 牌照
                :mod (s12o / 地区性)
                :mod (s12p / 电视)
                :ARG0-of (s12q / 属-02
                    :ARG1 (s12r / company
                        :name (s12s / name :op1 "国泰" :op2 "电视"))
                    :mod (s12t / 原)))
            :end-state (s12u / company
                :name (s12v / name :op1 "城市" :op2 "电视"))
            :mod (s12w / 亦)
            :temporal (s12x / 随后)
            :aspect performance)
        :op2 (s12y / 改组-01
            :ARG1 (s12z / 牌照
                :mod (s12a2 / 全国性)
                :mod (s12b2 / 电视)
                :ARG0-of (s12c2 / 属-02
                    :ARG1 (s12d2 / company
                        :name (s12e2 / name :op1 "中文" :op2 "电视"))
                    :mod (s12f2 / 原)))
            :end-state (s12g2 / company
                :name (s12h2 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13c / 限于-02
            :ARG0 (s13d / company
                :name (s13e / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13f / 以内
                :op1 (s13g / province
                    :name (s13h / name :op1 "卑诗省")))
            :ARG2 (s13i / 广播-01
                :aspect habitual)
            :ARG1-of (s13j / 继续-01
                :aspect state)
            :temporal (s13k / 后
                :op1 (s13l / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13m / identity-91
            :ARG1 (s13n / 语言
                :mod (s13o / 服务)
                :mod (s13p / 主要))
            :ARG2 (s13q / and
                :op1 (s13r / language
                    :name (s13s / name :op1 "粤语"))
                :op2 (s13t / language
                    :name (s13u / name :op1 "普通话")))
            :aspect state)
        :op3 (s13v / 播放-01
            :ARG0 s13d
            :ARG1 (s13w / 节目
                :possessor (s13x / company
                    :name (s13y / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13z / 开始-01
                :aspect performance)
            :aspect process))
    :ARG2 (s13a2 / 制作-01
        :ARG0 s13d
        :ARG1 (s13b2 / 节目
            :mod (s13c2 / 本地)
            :quant (s13d2 / 一些))
        :mod (s13e2 / 也)
        :aspect process))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14b / company
        :name (s14c / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14d / 售-01
        :ARG1 (s14e / company
            :name (s14f / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14g / company
            :name (s14h / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14i / 发展-05
            :ARG1 (s14j / company
                :name (s14k / name :op1 "新" :op2 "时代" :op3 "电视"))
            :manner (s14l / 集中)
            :aspect process)
        :aspect process)
    :temporal (s14m / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 计划-01
        :ARG0 (s15c / company
            :name (s15d / name :op1 "罗渣士"))
        :ARG1 (s15e / 转型-01
            :ARG0 (s15f / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15g / 电视台
                :mod (s15h / 有线))
            :end-state (s15i / 频道
                :mod (s15j / 广播
                    :mod (s15k / 地面)))
            :aspect process)
        :temporal (s15l / 当时)
        :aspect endeavor)
    :op2 (s15m / 加入-02
        :ARG0 s15c
        :ARG1 (s15n / 电视节目
            :medium (s15o / 语言
                :quant 11
                :unit (s15p / 种)))
        :ARG2 s15f
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG2 (s16b / and
        :op1 (s16c / 改变-01
            :ARG0 (s16d / company
                :name (s16e / name :op1 "新" :op2 "时代"))
            :ARG1 (s16f / 初衷)
            :temporal (s16g / 后来)
            :aspect performance)
        :op2 (s16h / 表示-01
            :ARG0 s16d
            :ARG1 (s16i / 无意-01
                :ARG0 s16d
                :ARG1 (s16j / 放弃-01
                    :ARG0 s16d
                    :ARG1 (s16k / 牌照
                        :possessor (s16l / company
                            :name (s16m / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16n / 听证会
                :mod (s16o / government-organization
                    :name (s16p / name :op1 "CRTC")))
            :aspect performance)
        :op3 (s16q / 告吹-00
            :ARG1 (s16r / 计划-01
                :aspect endeavor)
            :ARG1-of (s16s / have-reason-91
                :ARG2 s16h)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 改革-01
        :ARG1 (s17c / company
            :name (s17d / name :op1 "城市" :op2 "电视"))
        :mod (s17e / 再度)
        :ARG1-of (s17f / have-reason-91
            :ARG2 (s17g / 见-01
                :ARG1 (s17h / 增加-01
                    :ARG1 (s17i / 移民
                        :ARG0-of (s17j / 来自-01
                            :ARG1 (s17k / and
                                :op1 (s17l / country
                                    :name (s17m / name :op1 "中国"))
                                :op2 (s17n / country-region
                                    :name (s17o / name :op1 "台湾"))))
                        :ARG0-of (s17p / 操-01
                            :ARG1 (s17q / language
                                :name (s17r / name :op1 "普通话"))))
                    :manner (s17s / 逐渐)
                    :aspect process)
                :aspect state))
        :aspect performance)
    :op2 (s17t / 转型-01
        :ARG0 s17c
        :end-state (s17u / 频道
            :quant 1
            :unit (s17v / 个)
            :mod (s17w / 全)
            :medium (s17x / language
                :name (s17y / name :op1 "普通话")))
        :temporal (s17z / date-entity :year 1998 :month 6 :day 1)
        :aspect performance)
    :op3 (s17a2 / 转移-01
        :ARG1 (s17b2 / 对象)
        :source (s17c2 / 移民
            :mod (s17d2 / country-region
                :name (s17e2 / name :op1 "香港"))
            :ARG0-of (s17f2 / 讲-01
                :ARG1 (s17g2 / language
                    :name (s17h2 / name :op1 "粤语"))
                :aspect habitual))
        :end-state (s17i2 / and
            :op1 (s17j2 / 移民
                :mod (s17k2 / country
                    :name (s17l2 / name :op1 "中国"))
                :ARG0-of (s17m2 / 讲-01
                    :ARG1 (s17n2 / language
                        :name (s17o2 / name :op1 "普通话"))
                    :aspect habitual))
            :op2 (s17p2 / 移民
                :mod (s17q2 / country-region
                    :name (s17r2 / name :op1 "台湾"))
                :ARG0-of (s17s2 / 讲-01
                    :ARG1 (s17t2 / language
                        :name (s17u2 / name :op1 "普通话"))
                    :aspect habitual)))
        :aspect performance)
    :op4 (s17v2 / 改为-01
        :ARG1 s17c
        :ARG2 (s17w2 / 播放-01
            :ARG0 s17c
            :ARG1 (s17x2 / 节目
                :ARG1-of (s17y2 / 制作-01
                    :ARG0 (s17z2 / 电视台
                        :place (s17a3 / and
                            :op1 (s17b3 / country-region
                                :name (s17c3 / name :op1 "中国" :op2 "大陆"))
                            :op2 (s17d3 / country-region
                                :name (s17e3 / name :op1 "台湾"))))
                    :aspect performance))
            :aspect habitual)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 顶替-01
        :ARG0 (s18c / company
            :name (s18d / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18e / 市场
            :mod (s18f / 电视)
            :possessor (s18g / 移民
                :mod (s18h / language
                    :name (s18i / name :op1 "粤语"))
                :mod (s18j / country-region
                    :name (s18k / name :op1 "香港"))))
        :aspect performance)
    :op2 (s18l / 调往-01
        :ARG1 (s18m / 节目
            :quant (s18n / 部分
                :mod (s18o / 小))
            :possessor (s18p / company
                :name (s18q / name :op1 "亚洲" :op2 "电视")
                :place (s18r / country-region
                    :name (s18s / name :op1 "香港"))))
        :ARG2 s18c
        :mod (s18t / 亦)
        :purpose (s18u / 播放-01
            :ARG0 s18c
            :ARG1 s18m
            :aspect process)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19b / company
        :name (s19c / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19d / 改为-01
        :ARG1 (s19e / 牌照
            :possessor s19b)
        :source (s19f / 电视
            :mod (s19g / 地区性)
            :mod (s19h / 收费))
        :ARG2 (s19i / 电视
            :mod (s19j / 全国性)
            :mod (s19k / 收费))
        :aspect process)
    :ARG2 (s19l / government-organization
        :name (s19m / name :op1 "CRTC"))
    :temporal (s19n / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 批-01
        :ARG1 (s20c / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20e / 播放-01
        :ARG0 (s20f / company
            :name (s20g / name :op1 "城市" :op2 "电视"))
        :place (s20h / 全国)
        :ARG1-of (s20i / 开始-01
            :aspect performance)
        :mod (s20j / 亦)
        :temporal (s20k / date-entity
            :year 2001
            :season (s20l / 秋季))
        :aspect process))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 迁至-01
        :ARG1 (s21c / 总部
            :possessor (s21d / 台
                :mod (s21e / 该))
            :mod (s21f / country-region
                :name (s21g / name :op1 "加西"))
            :mod (s21h / city
                :name (s21i / name :op1 "温哥华")))
        :companion (s21j / company
            :name (s21k / name :op1 "新" :op2 "时代" :op3 "电视"))
        :source (s21l / 旧址
            :place (s21m / road
                :name (s21n / name :op1 "百老汇" :op2 "西街")
                :part-of (s21o / city
                    :name (s21p / name :op1 "温哥华" :op2 "市"))))
        :ARG2 (s21q / building
            :name (s21r / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21s / 属-02
                :ARG0 (s21t / company
                    :name (s21u / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21v / 同)))
        :temporal (s21w / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21x / 采用-01
        :ARG0 s21d
        :ARG1 (s21y / 用具
            :mod (s21z / 摄影)
            :mod (s21a2 / 数码制式))
        :mod (s21b2 / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 申请-01
        :ARG0 (s22c / company
            :name (s22d / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22e / 创办-01
            :ARG1 (s22f / 频道
                :quant 1
                :unit (s22g / 条)
                :mod (s22h / 另)
                :mod (s22i / 全国性)
                :mod (s22j / 电视
                    :mod (s22k / 收费)))
            :aspect process)
        :ARG2 (s22l / government-organization
            :name (s22m / name :op1 "CRTC"))
        :manner (s22n / 名义
            :possessor (s22o / broadcast-program
                :name (s22p / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22q / date-entity :year 2008)
        :aspect performance)
    :op2 (s22r / 播放-01
        :ARG0 s22f
        :ARG1 (s22s / 节目
            :medium (s22t / language
                :name (s22u / name :op1 "普通话")))
        :mod (s22v / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23b / 批-01
        :ARG1 (s23c / 申请-01
            :aspect performance)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23e / 启-01
        :polarity -
        :ARG0 (s23f / 台
            :mod (s23g / 该))
        :ARG1 (s23h / 播-01
            :aspect performance)
        :mod (s23i / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 申请-01
        :ARG0 (s24c / company
            :name (s24d / name :op1 "新" :op2 "时代"))
        :ARG1 (s24e / 创办-01
            :ARG1 (s24f / broadcast-program
                :name (s24g / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (s24h / 遂)
        :mod (s24i / 重新)
        :temporal (s24j / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24k / 批-01
        :ARG1 (s24l / 申请-01
            :aspect performance)
        :mod (s24m / 再次)
        :temporal (s24n / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24o / 启-01
        :ARG1 (s24p / 播-01
            :aspect performance)
        :mod (s24q / 再)
        :manner (s24r / 名义
            :possessor (s24s / broadcast-program
                :name (s24t / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :temporal (s24u / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01
        :ARG0 (s25c / 频道
            :mod (s25d / 主)
            :possessor (s25e / company
                :name (s25f / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25g / 电视剧
            :quant 3
            :unit (s25h / 套))
        :temporal (s25i / 现时)
        :frequency (s25j / 每天)
        :mod (s25k / 重点)
        :aspect habitual)
    :op2 (s25l / 购自-01
        :ARG1 s25g
        :ARG2 (s25m / and
            :op1 (s25n / country-region
                :name (s25o / name :op1 "中国" :op2 "大陆"))
            :op2 (s25p / country-region
                :name (s25q / name :op1 "台湾")))
        :mod (s25r / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / 播放-01
    :ARG1 (s26b / 电视剧
        :mod (s26c / 该)
        :quant 3
        :unit (s26d / 文件))
    :mod (s26e / 亦)
    :frequency (s26f / rate-entity-91
        :ARG1 2
        :ARG2 (s26g / temporal-quantity
            :quant 1
            :unit (s26h / 天)))
    :purpose (s26i / and
        :op1 (s26j / 配合-01
            :ARG1 (s26k / 覆盖-01
                :ARG0 (s26l / 台
                    :mod (s26m / 该))
                :ARG1 (s26n / 两岸
                    :mod (s26o / 东西))
                :medium (s26p / 讯号
                    :mod (s26q / 单一))
                :aspect state)
            :aspect process)
        :op2 (s26r / 迎合-01
            :ARG1 (s26s / 观众
                :mod (s26t / 时区
                    :mod (s26u / 不同)))
            :aspect process))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27b / 自制-01
        :ARG0 (s27c / company
            :name (s27d / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27e / 电视节目)
        :mod (s27f / 亦)
        :purpose (s27g / 满足-01
            :ARG1 (s27h / 条款
                :mod (s27i / 制作
                    :mod (s27j / 本地))
                :ARG1-of (s27k / 定下-01
                    :ARG0 (s27l / government-organization
                        :name (s27m / name :op1 "CRTC"))
                    :aspect performance))
            :aspect process)
        :aspect habitual)
    :ARG2 (s27n / 购入-01
        :ARG0 s27c
        :ARG1 (s27o / 电视节目)
        :source (s27p / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28c / 新闻节目
            :mod (s28d / 自制)
            :possessor (s28e / company
                :name (s28f / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28g / identity-91
                :ARG2 (s28h / show
                    :name (s28i / name :op1 "晚间" :op2 "新闻"))))
        :temporal (s28j / 现时)
        :temporal (s28k / date-entity
            :time (s28l / h19m30))
        :frequency (s28m / 每晚)
        :aspect habitual)
    :op2 (s28n / identity-91
        :ARG1 (s28o / 长度
            :mod (s28p / 节目)
            :temporal (s28q / 工作日))
        :ARG2 (s28r / temporal-quantity
            :quant 1
            :unit (s28s / 小时))
        :aspect state)
    :op3 (s28t / identity-91
        :ARG1 (s28u / 长度
            :mod (s28v / 节目)
            :temporal (s28w / 周末))
        :ARG2 (s28x / temporal-quantity
            :quant 0.5
            :unit (s28y / 小时))
        :aspect state)
    :op4 (s28z / 回放-00
        :ARG1 s28c
        :temporal (s28a2 / date-entity
            :time (s28b2 / h23m30))
        :temporal (s28c2 / date-entity
            :weekday (s28d2 / 星期六)
            :time (s28e2 / h23m40))
        :temporal (s28f2 / date-entity
            :weekday (s28g2 / 星期日)
            :time (s28h2 / h23m50))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 制作-01
        :ARG1 (s29c / 节目)
        :place (s29d / 直播室
            :place (s29e / building
                :name (s29f / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29g / 担任-01
        :ARG0 (s29h / and
            :op1 (s29i / individual-person
                :name (s29j / name :op1 "邱荣"))
            :op2 (s29k / individual-person
                :name (s29l / name :op1 "叶一滔"))
            :op3 (s29m / individual-person
                :name (s29n / name :op1 "成松子")))
        :ARG1 (s29o / 主播)
        :manner (s29p / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 引入-01
        :ARG0 (s30c / company
            :name (s30d / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30e / 新闻节目
            :possessor (s30f / and
                :op1 (s30g / company
                    :name (s30h / name :op1 "中央" :op2 "电视台")
                    :place (s30i / country
                        :name (s30j / name :op1 "中国")))
                :op2 (s30k / company
                    :name (s30l / name :op1 "TVBS")
                    :place (s30m / country-region
                        :name (s30n / name :op1 "台湾")))))
        :instrument (s30o / 技术
            :mod (s30p / 卫星))
        :mod (s30q / 亦)
        :aspect habitual)
    :op2 (s30r / 播出-01
        :ARG1 s30e
        :temporal (s30s / 时间
            :mod (s30t / 下列))
        :aspect habitual)
    :op3 (s30u / 自制-01
        :ARG0 s30c
        :ARG1 (s30v / 节目
            :mod (s30w / 种类
                :mod (s30x / 其它))
            :ARG0-of (s30y / 包括-01
                :ARG1 (s30z / and
                    :op1 (s30a2 / broadcast-program
                        :name (s30b2 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30c2 / broadcast-program
                        :name (s30d2 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30e2 / broadcast-program
                        :name (s30f2 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30g2 / broadcast-program
                        :name (s30h2 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30i2 / broadcast-program
                        :name (s30j2 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30k2 / broadcast-program
                        :name (s30l2 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30m2 / broadcast-program
                        :name (s30n2 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30o2 / broadcast-program
                        :name (s30p2 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30q2 / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 介乎-01
        :ARG0 (s31c / 时段
            :mod (s31d / 节目
                :medium (s31e / language
                    :name (s31f / name :op1 "韩语"))
                :possessor (s31g / company
                    :name (s31h / name :op1 "城市" :op2 "电视"))))
        :ARG1 (s31i / range
            :op1 (s31j / date-entity
                :time (s31k / h10m00))
            :op2 (s31l / date-entity
                :time (s31m / h12m00)))
        :aspect state)
    :op2 (s31n / 介乎-01
        :ARG0 (s31o / 节目
            :medium (s31p / language
                :name (s31q / name :op1 "越南语"))
            :ARG1-of (s31r / 播放-01
                :aspect habitual))
        :ARG1 (s31s / range
            :op1 (s31t / date-entity
                :time (s31u / h01m30))
            :op2 (s31v / date-entity
                :time (s31w / h04m00)))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1b)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s1o)
               (document-creation-time :overlap s2b)
               (document-creation-time :overlap s2p)
               (document-creation-time :overlap s2x)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3v)
               (document-creation-time :overlap s3e2)
               (s3e2 :before s3g2)
               (document-creation-time :overlap s4b)
               (document-creation-time :overlap s4n)
               (document-creation-time :overlap s4s)
               (document-creation-time :overlap s5a)
               (document-creation-time :before s6r)
               (s6r :overlap s6g)
               (s6g :before s6b)
               (s6r :overlap s6s)
               (document-creation-time :before s7b)
               (s7b :overlap s7i)
               (s7b :overlap s7v)
               (document-creation-time :before s8g)
               (s8g :overlap s8b)
               (s8b :overlap s8h)
               (document-creation-time :before s8o)
               (s8o :overlap s8l)
               (document-creation-time :before s9l)
               (s9l :overlap s9b)
               (document-creation-time :before s9f2)
               (s9f2 :overlap s9m)
               (s9m :after s9b)
               (s9m :after s9t)
               (document-creation-time :before s10x)
               (s10x :overlap s10b)
               (s10b :overlap s10d)
               (s10b :overlap s10y)
               (s10y :before s10b2)
               (document-creation-time :before s11w)
               (s11w :overlap s11b)
               (s11b :after s11p)
               (s11b :overlap s11x)
               (document-creation-time :before s12j)
               (s12j :overlap s12b)
               (s12b :before s12m)
               (s12m :overlap s12y)
               (document-creation-time :before s13l)
               (s13l :before s13c)
               (s13c :overlap s13m)
               (s13c :overlap s13v)
               (s13c :overlap s13a2)
               (document-creation-time :before s14m)
               (s14m :overlap s14a)
               (s14a :after s14d)
               (document-creation-time :before s15b)
               (s15b :before s15e)
               (s15b :overlap s15m)
               (document-creation-time :before s16c)
               (s16c :before s16h)
               (s16h :overlap s16i)
               (s16h :before s16q)
               (document-creation-time :before s17z)
               (s17z :overlap s17t)
               (s17z :overlap s17b)
               (s17t :overlap s17a2)
               (s17t :overlap s17v2)
               (s17b :after s17g)
               (document-creation-time :before s18b)
               (s18b :overlap s18l)
               (document-creation-time :before s19n)
               (s19n :overlap s19a)
               (s19a :after s19d)
               (document-creation-time :before s20d)
               (s20d :overlap s20b)
               (document-creation-time :before s20k)
               (s20k :overlap s20e)
               (document-creation-time :before s21w)
               (s21w :overlap s21b)
               (s21b :overlap s21x)
               (document-creation-time :before s22q)
               (s22q :overlap s22b)
               (s22b :after s22e)
               (document-creation-time :overlap s22r)
               (document-creation-time :before s23d)
               (s23d :overlap s23b)
               (s23b :before s23e)
               (document-creation-time :before s24j)
               (s24j :overlap s24b)
               (document-creation-time :before s24n)
               (s24n :overlap s24k)
               (document-creation-time :before s24u)
               (s24u :overlap s24o)
               (document-creation-time :overlap s25b)
               (document-creation-time :before s25l)
               (document-creation-time :overlap s26a)
               (document-creation-time :overlap s26k)
               (document-creation-time :overlap s26r)
               (document-creation-time :overlap s27b)
               (document-creation-time :overlap s27n)
               (document-creation-time :overlap s27g)
               (document-creation-time :overlap s28b)
               (document-creation-time :overlap s28n)
               (document-creation-time :overlap s28t)
               (document-creation-time :overlap s28z)
               (document-creation-time :overlap s29b)
               (document-creation-time :overlap s29g)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30r)
               (document-creation-time :overlap s30u)
               (document-creation-time :overlap s31b)
               (document-creation-time :overlap s31n))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-affirmative s1o)
            (author :full-affirmative s2b)
            (author :full-affirmative s2p)
            (author :full-affirmative s2x)
            (author :full-affirmative s3b)
            (author :neutral-affirmative s3v)
            (author :full-affirmative s3e2)
            (author :full-affirmative s3g2)
            (author :full-affirmative s4b)
            (author :full-affirmative s4n)
            (author :full-negative s4s)
            (author :neutral-affirmative s5a)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6s)
            (author :full-affirmative s7b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7v)
            (author :full-negative s8b)
            (author :full-negative s8c)
            (author :full-affirmative s8h)
            (author :full-affirmative s8l)
            (author :full-affirmative s9b)
            (author :full-affirmative s9m)
            (author :full-affirmative s9t)
            (author :full-affirmative s10b)
            (author :partial-negative s10d)
            (author :full-affirmative s10n)
            (author :full-affirmative s10y)
            (author :full-negative s10b2)
            (author :full-affirmative s10m2)
            (author :full-affirmative s11b)
            (author :full-affirmative s11p)
            (author :full-affirmative s11q)
            (author :full-affirmative s11x)
            (author :full-affirmative s12b)
            (author :full-affirmative s12m)
            (author :full-affirmative s12y)
            (author :full-affirmative s13c)
            (author :full-affirmative s13m)
            (author :full-affirmative s13v)
            (author :full-affirmative s13a2)
            (author :full-affirmative s13l)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14i)
            (author :full-affirmative s15b)
            (author :full-affirmative s15e)
            (author :full-affirmative s15m)
            (author :full-affirmative s16c)
            (author :full-affirmative s16h)
            (author :full-affirmative s16i)
            (author :full-affirmative s16j)
            (author :full-affirmative s16q)
            (author :full-affirmative s17b)
            (author :full-affirmative s17g)
            (author :full-affirmative s17h)
            (author :full-affirmative s17t)
            (author :full-affirmative s17a2)
            (author :full-affirmative s17v2)
            (author :full-affirmative s18b)
            (author :full-affirmative s18l)
            (author :full-affirmative s19a)
            (author :full-affirmative s19d)
            (author :full-affirmative s20b)
            (author :full-affirmative s20e)
            (author :full-affirmative s21b)
            (author :full-affirmative s21x)
            (author :full-affirmative s22b)
            (author :full-affirmative s22e)
            (author :full-affirmative s22r)
            (author :full-affirmative s23b)
            (author :full-negative s23e)
            (author :full-affirmative s24b)
            (author :full-affirmative s24e)
            (author :full-affirmative s24k)
            (author :full-affirmative s24o)
            (author :full-affirmative s25b)
            (author :full-affirmative s25l)
            (author :full-affirmative s26a)
            (author :full-affirmative s26k)
            (author :full-affirmative s26r)
            (author :full-affirmative s27b)
            (author :full-affirmative s27g)
            (author :full-affirmative s27n)
            (author :full-affirmative s28b)
            (author :full-affirmative s28n)
            (author :full-affirmative s28t)
            (author :full-affirmative s28z)
            (author :full-affirmative s29b)
            (author :full-affirmative s29g)
            (author :full-affirmative s30b)
            (author :full-affirmative s30r)
            (author :full-affirmative s30u)
            (author :full-affirmative s31b)
            (author :full-affirmative s31n))
    :coref ((s1c :same-entity s2e)
            (s1c :same-entity s6e)
            (s1c :same-entity s8d)
            (s6p :same-entity s9j)
            (s5e :same-entity s7e)
            (s7e :same-entity s9c)
            (s1c :same-entity s13d)
            (s3p :same-entity s24s)
            (s22o :same-entity s24f)
            (s1c :same-entity s23f)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i2 / identity-91
        :ARG1 (s1c / company
            :name (s1n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s1x / 电视台
            :mod (s1x2 / 收费-01
                :aspect state)
            :quant 1
            :unit (s1x3 / 间)
            :place (s1c2 / country
                :name (s1n2 / name
                    :op1 "加拿大")))
        :aspect state)
    :op2 (s1x4 / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name
                :op1 "普通话"))
        :temporal (s1x10 / 时段
            :mod (s1x11 / 大部分))
        :aspect habitual)
    :op3 (s1x5 / 设-01
        :ARG1 (s1a2 / and
            :op1 (s1x6 / 时段
                :mod (s1x7 / 节目)
                :medium (s1l2 / language
                    :name (s1n4 / name
                        :op1 "韩语")))
            :op2 (s1x8 / 时段
                :mod (s1x9 / 节目)
                :medium (s1l3 / language
                    :name (s1n5 / name
                        :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i2 / identity-91
        :ARG1 (s2x / 股东
            :ARG2-of (s2h2 / have-org-role-91
                :ARG1 (s2x3 / 台
                    :mod (s2x4 / 该)))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2x2 / 大)
                :ARG3 (s2x9 / 最)))
        :ARG2 (s2c / company
            :name (s2n / name
                :op1 "新"
                :op2 "时代"
                :op3 "传媒"
                :op4 "集团")
            :ARG1-of (s2i3 / identity-91
                :ARG2 (s2x10 / 公司
                    :mod (s2x11 / 子)
                    :part (s2c5 / company
                        :name (s2n9 / name
                            :op1 "新"
                            :op2 "时代"
                            :op3 "集团")))))
        :aspect state)
    :op2 (s2x5 / 设-01
        :ARG1 (s2x6 / 总部)
        :ARG3 (s2c3 / city
            :name (s2n3 / name
                :op1 "列治文")
            :part-of (s2l / local-region
                :name (s2n4 / name
                    :op1 "大"
                    :op2 "温哥华"
                    :op3 "地区")
                :part-of (s2p / province
                    :name (s2n7 / name
                        :op1 "卑诗省"))))
        :aspect performance)
    :op3 (s2x7 / 设-01
        :ARG1 (s2x8 / 分部)
        :ARG3 (s2c4 / city
            :name (s2n5 / name
                :op1 "列治文山")
            :part-of (s2l2 / local-region
                :name (s2n6 / name
                    :op1 "大"
                    :op2 "多伦多"
                    :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name
                        :op1 "安大略省"))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 设有-01
        :ARG0 (s3x3 / 台
            :mod (s3x4 / 该))
        :ARG1 (s3x5 / 频道
            :quant 2
            :unit (s3x6 / 条)
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3a2 / and
                    :op1 (s3x12 / 频道
                        :mod (s3x13 / 主)
                        :ARG1-of (s3i5 / identity-91
                            :ARG2 (s3x11 / 台
                                :ord (s3o2 / ordinal-entity
                                    :value 1)))
                        :ARG0-of (s3x9 / 播放-01
                            :manner (s3x10 / 标清)
                            :aspect habitual))
                    :op2 (s3b2 / broadcast-program
                        :name (s3n / name
                            :op1 "城市"
                            :op2 "2"
                            :op3 "高清"
                            :op4 "台")
                        :ARG0-of (s3x7 / 播放-01
                            :aspect habitual
                            :manner (s3x8 / 高清))))
                :aspect state))
        :temporal (s3x2 / 现时)
        :aspect state)
    :op2 (s3x14 / 接收-01
        :ARG1 s3x12
        :place (s3x15 / 全国)
        :medium (s3o / or
            :op1 (s3x16 / 电视
                :mod (s3x17 / 有线))
            :op2 (s3x18 / 电视
                :mod (s3x19 / 宽带))
            :op3 (s3x20 / 电视
                :mod (s3x21 / 卫星)))
        :aspect habitual)
    :op3 (s3x22 / 播放-01
        :ARG1 s3b2
        :temporal (s3x23 / 初期
            :op1 (s3x24 / 启-01
                :ARG1 (s3x29 / 播-01
                    :aspect habitual)
                :aspect performance))
        :medium (s3x25 / 系统
            :mod (s3x26 / 电视
                :mod (s3x27 / 宽带))
            :possessor (s3x28 / 公司
                :name (s3n2 / name
                    :op1 "贝尔")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 不同-01
        :ARG0 (s4a2 / and
            :op1 (s4x5 / 频道
                :part (s4c / company
                    :name (s4n / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "电视"))
                :mod (s4x6 / 主)
                :ARG1-of (s4i3 / identity-91
                    :ARG2 (s4x4 / 姊妹台
                        :possessor s4c2)))
            :op2 (s4x7 / 频道
                :quant 2
                :unit (s4x8 / 条)
                :part-of (s4c2 / company
                    :name (s4n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :aspect state)
    :op2 (s4x2 / 播放-01
        :ARG0 s4x7
        :place (s4x9 / 全国)
        :medium (s4x10 / 讯号
            :mod (s4x11 / 同一))
        :aspect habitual)
    :op3 (s4x3 / 设-01
        :ARG0 s4x7
        :ARG1 (s4a3 / and
            :op1 (s4x12 / 版
                :mod (s4c3 / country-region
                    :name (s4n3 / name
                        :op1 "加东")))
            :op2 (s4x13 / 版
                :mod (s4c4 / country-region
                    :name (s4n4 / name
                        :op1 "加西"))))
        :aspect state
        :polarity -))

# ::snt 5
# sentence level graph:
(s5x / 追溯-02
    :ARG0 (s5x2 / 历史
        :mod (s5c / company
            :name (s5n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s5c2 / company
        :name (s5n3 / name
            :op1 "世界"
            :op2 "电视")
        :mod (s5c3 / city
            :name (s5n2 / name
                :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 创办-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "刘天均"))
        :ARG1 (s6x2 / 台
            :mod (s6x3 / 该))
        :aspect performance)
    :op2 (s6x4 / 获-01
        :ARG0 s6x2
        :ARG1 (s6x5 / 牌照
            :mod (s6x6 / 电视
                :mod (s6x7 / 收费))
            :mod (s6x8 / 地区性)
            :ARG1-of (s6x9 / 发放-01
                :ARG0 (s6g / government-organization
                    :name (s6n2 / name
                        :op1 "加拿大"
                        :op2 "视讯"
                        :op3 "委员会")
                    :ARG1-of (s6i3 / identity-91
                        :ARG2 (s6o2 / organization
                            :name (s6n3 / name
                                :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6x10 / 启-02
        :ARG0 s6x2
        :ARG1 (s6x11 / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7x4 / 广播-01
            :ARG0 (s7c / company
                :name (s7n / name
                    :op1 "世界"
                    :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province
            :name (s7n2 / name
                :op1 "卑诗省"))
        :aspect state)
    :op2 (s7x2 / 服务-01
        :ARG0 s7c
        :ARG1 (s7x5 / 社群
            :part (s7x6 / 族裔
                :mod (s7x7 / 少数))
            :place (s7x8 / 省内))
        :medium (s7x9 / 语言
            :ARG2-of (s7i2 / include-91
                :ARG1 (s7a2 / and
                    :op1 (s7l / language
                        :name (s7n3 / name
                            :op1 "粤语"))
                    :op2 (s7l2 / language
                        :name (s7n4 / name
                            :op1 "国语"))
                    :op3 (s7l3 / language
                        :name (s7n5 / name
                            :op1 "旁遮普语"))
                    :op4 (s7x10 / 等))))
        :aspect habitual)
    :op3 (s7x3 / 设-01
        :ARG1 (s7x11 / 总部)
        :ARG3 (s7r / road
            :name (s7n6 / name
                :op1 "甘比街")
            :place (s7c2 / city
                :name (s7n7 / name
                    :op1 "温哥华"
                    :op2 "市")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 允许-01
        :ARG1 (s8x2 / 台
            :mod (s8x3 / 该))
        :ARG2 (s8x4 / 播放-01
            :ARG0 s8x2
            :ARG1 (s8x5 / 广告)
            :aspect process)
        :polarity -
        :temporal (s8x6 / 当年)
        :aspect state)
    :op2 (s8x7 / 来自-01
        :ARG0 (s8x8 / 收入)
        :ARG1 (s8x9 / 收费-01
            :ARG3 (s8x10 / 定义户))
        :aspect state)
    :op3 (s8x11 / 取消-01
        :ARG1 (s8x12 / 限制
            :mod (s8x13 / 此))
        :temporal (s8d / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 申请-01
        :ARG0 (s9c / company
            :name (s9n / name
                :op1 "世界"
                :op2 "电视"))
        :ARG1 (s9x2 / 牌照
            :mod (s9x3 / 电视
                :medium (s9l2 / language
                    :name (s9n2 / name
                        :op1 "中文"))
                :ARG0-of (s9x16 / 收费-01))
            :mod (s9x8 / 全国性))
        :ARG2 (s9g / government-organization
            :name (s9n3 / name
                :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9x6 / 批-01
        :ARG0 (s9x7 / 当局)
        :ARG1 (s9x4 / 予-01
            :ARG0 s9x7
            :ARG1 (s9x5 / 牌照
                :mod (s9x9 / 此))
            :ARG2 (s9c2 / company
                :name (s9n4 / name
                    :op1 "加拿大"
                    :op2 "中文"
                    :op3 "电视"
                    :op4 "有限"
                    :op5 "公司")
                :ARG1-of (s9x10 / 创办-01
                    :ARG0 (s9i2 / individual-person
                        :name (s9n6 / name
                            :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-91
                            :ARG2 (s9i3 / individual-person
                                :name (s9n7 / name
                                    :op1 "章小蕙"))
                            :ARG3 (s9x11 / 父)))
                    :place (s9p / province
                        :name (s9n5 / name
                            :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9x13 / 简称-01
                    :ARG2 (s9n8 / name
                        :op1 (s9x14 / 中文)
                        :op2 (s9x15 / 电视))
                    :aspect state))
            :temporal (s9d2 / date-entity
                :year (s9x12 / 1984))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10a2 / and
        :op1 (s10x13 / 加入-02
            :ARG0 s10x12
            :ARG1 (s10x14 / 条款)
            :ARG2 (s10x15 / 牌照
                :mod (s10x16 / 电视
                    :medium (s10l4 / language
                        :name (s10n5 / name
                            :op1 "中文"))))
            :aspect performance)
        :op2 (s10x18 / 限制-02
            :ARG0 s10x12
            :ARG1 s10c
            :ARG2 (s10x20 / 落地-01
                :ARG0 s10c
                :place (s10p / province
                    :name (s10n6 / name
                        :op1 "卑诗省"))
                :aspect performance
                :range (s10x24 / 内
                    :op1 (s10t / temporal-quantity
                        :quant 2
                        :unit (s10x25 / 年))))
            :aspect state)
        :ARG2-of (s10h2 / have-reason-91
            :ARG1 (s10x7 / 维持-01
                :ARG1 (s10c2 / company
                    :name (s10n7 / name
                        :op1 "世界"
                        :op2 "电视"))
                :ARG2 (s10x10 / 地位
                    :mod (s10x11 / 电视台
                        :medium (s10l3 / language
                            :name (s10n4 / name
                                :op1 "中文"))
                        :mod (s10x17 / 唯一)
                        :place (s10x21 / 省内))
                    :possessor s10c)
                :aspect activity)))
    :ARG2 (s10a / and
        :op1 (s10x8 / 见-01
            :ARG0 (s10x12 / 当局)
            :ARG1 (s10x9 / 处于-01
                :ARG0 (s10c / company
                    :name (s10n3 / name
                        :op1 "加拿大"
                        :op2 "中文"
                        :op3 "电视"
                        :op4 "广播"))
                :ARG1 (s10x22 / 阶段
                    :temporal-of (s10x23 / 起步-01
                        :ARG0 s10c
                        :aspect state))
                :aspect state)
            :aspect state)
        :op2 (s10x / 认为-01
            :ARG0 s10x12
            :ARG1 (s10x2 / 支持-01
                :ARG0 (s10l / local-region
                    :name (s10n2 / name
                        :op1 "温哥华"
                        :op2 "地区"))
                :ARG1 (s10x3 / 电视台
                    :ARG0-of (s10x4 / 竞争-01
                        :mod (s10x5 / 相互)
                        :aspect endeavor)
                    :unit (s10x6 / 间)
                    :quant 2
                    :medium (s10l2 / language
                        :name (s10n / name
                            :op1 "中文")))
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11a2 / and
        :op1 (s11c / company
            :name (s11n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "集团")
            :mod (s11x2 / 旗下)
            :possessor (s11i2 / individual-person
                :name (s11n2 / name
                    :op1 "冯永发")
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11x3 / 商人
                        :mod (s11x4 / 华裔)
                        :place (s11c2 / city
                            :name (s11n / name
                                :op1 "温哥华"))))))
        :op2 (s11c5 / company
            :name (s11n6 / name
                :op1 "电视"
                :op2 "广播"
                :op3 "国际"
                :op4 "有限"
                :op5 "公司")))
    :ARG1 (s11a / and
        :op1 (s11x5 / 斥资-01
            :ARG1 (s11x7 / 收购-01
                :ARG1 (s11x8 / 资产
                    :possessor (s11c3 / company
                        :name (s11n4 / name
                            :op1 "中文"
                            :op2 "电视")))
                :aspect process)
            :ARG2 (s11m / monetary-quantity
                :unit (s11x6 / 加元)
                :quant 9250000)
            :aspect performance)
        :op2 (s11x9 / 收购-01
            :ARG1 (s11c4 / company
                :name (s11n5 / name
                    :op1 "国泰"
                    :op2 "电视"))
            :aspect performance
            :temporal (s11x10 / 同时)
            :instrument (s11m2 / monetary-quantity
                :quant 3800000)))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x5 / 批准-01
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "CRTC"))
        :ARG1 (s12x2 / 交易
            :unit (s12x3 / 项)
            :quant 2)
        :mod (s12x4 / 分别)
        :temporal (s12a2 / and
            :op1 (s12d2 / date-entity
                :month 10
                :year 1993)
            :op2 (s12d / date-entity
                :month 12
                :year 1993))
        :aspect performance)
    :op2 (s12x6 / 改组-01
        :ARG0 (s12x9 / 台
            :quant 2)
        :temporal (s12x7 / 随后)
        :mod (s12x8 / 亦)
        :aspect performance)
    :op3 (s12x10 / 改组-01
        :ARG1 (s12x11 / 牌照
            :mod (s12x12 / 电视)
            :mod (s12x13 / 地区性)
            :ARG0-of (s12x14 / 属-02
                :ARG1 (s12c / company
                    :name (s12n2 / name
                        :op1 "国泰"
                        :op2 "电视"))
                :mod (s12x15 / 原)
                :aspect state))
        :aspect performance
        :end-state (s12c3 / company
            :name (s12n4 / name
                :op1 "城市"
                :op2 "电视")))
    :op4 (s12x16 / 改组-01
        :ARG1 (s12x17 / 牌照
            :mod (s12x18 / 电视)
            :mod (s12x19 / 全国性)
            :ARG0-of (s12x20 / 属-02
                :ARG1 (s12c2 / company
                    :name (s12n3 / name
                        :op1 "中文"
                        :op2 "电视"))
                :mod (s12x21 / 原)
                :aspect state))
        :end-state (s12c4 / company
            :name (s12n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x19 / 继续-01
        :ARG1 (s13x20 / 限于-02
            :ARG0 (s13c3 / company
                :name (s13n5 / name
                    :op1 "城市"
                    :op2 "电视"))
            :ARG1 (s13x5 / 以内
                :op1 (s13p / province
                    :name (s13n2 / name
                        :op1 "卑诗省")))
            :ARG2 (s13x21 / 广播-01
                :ARG0 s13c3
                :aspect habitual)
            :aspect state)
        :aspect state
        :temporal (s13x17 / 后
            :op1 (s13x18 / 改组-01
                :aspect performance)))
    :op2 (s13i2 / identity-91
        :ARG1 (s13x2 / 语言
            :medium-of (s13x6 / 服务-01
                :aspect habitual)
            :mod (s13x7 / 主要))
        :ARG2 (s13a2 / and
            :op1 (s13l / language
                :name (s13n3 / name
                    :op1 "粤语"))
            :op2 (s13l2 / language
                :name (s13n / name
                    :op1 "普通话")))
        :aspect state)
    :op3 (s13x9 / 开始-01
        :ARG0 (s13c / company)
        :ARG1 (s13x10 / 播放-01
            :ARG0 s13c
            :ARG1 (s13x11 / 节目
                :possessor (s13c2 / company
                    :name (s13n4 / name
                        :op1 "亚洲"
                        :op2 "电视")))
            :aspect habitual)
        :aspect state)
    :op4 (s13b / but-91
        :ARG1 (s13x12 / 制作-01
            :ARG0 s13c
            :ARG1 (s13x14 / 节目
                :place (s13x15 / 本地)
                :quant (s13x16 / 一些))
            :mod (s13x13 / 也)
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 计划-01
    :ARG0 (s14c3 / company
        :name (s14n3 / name
            :op1 "新"
            :op2 "时代集团"))
    :ARG1 (s14x2 / 售-01
        :ARG0 s14c3
        :ARG1 (s14c / company
            :name (s14n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s14c2 / company
            :name (s14n2 / name
                :op1 "罗渣士"
                :op2 "通讯"
                :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor
    :purpose (s14x5 / 发展-05
        :ARG0 s14c3
        :ARG1 (s14c4 / company
            :name (s14n4 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect process
        :manner (s14x4 / 集中)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 计划-01
        :ARG0 (s15c / company
            :name (s15n / name
                :op1 "罗渣士"))
        :ARG1 (s15a2 / and
            :op1 (s15x7 / 转型-01
                :ARG0 (s15t / thing
                    :refer-person 3rd
                    :refer-number singular)
                :source (s15x11 / 电视台
                    :mod (s15x12 / 有线))
                :end-state (s15x8 / 频道
                    :mod (s15x9 / 广播
                        :mod (s15x10 / 地面)))
                :aspect process)
            :op2 (s15x2 / 加入-02
                :ARG0 s15c
                :ARG2 (s15x3 / 节目
                    :medium (s15x4 / 语言
                        :unit (s15x5 / 种)
                        :quant 11)
                    :mod (s15x6 / 电视))
                :aspect process))
        :aspect endeavor
        :temporal (s15x13 / 当时)))

# ::snt 16
# sentence level graph:
(s16h / have-reason-91
    :ARG1 (s16x9 / 告吹-00
        :ARG0 (s16x10 / 计划)
        :aspect state)
    :ARG2 (s16a / and
        :op1 (s16x / 改变-01
            :ARG0 (s16c / company
                :name (s16n / name
                    :op1 "新"
                    :op2 "时代"))
            :ARG1 (s16x2 / 初衷)
            :temporal (s16x3 / 后来)
            :aspect performance)
        :op2 (s16x4 / 表示-01
            :ARG0 s16c
            :ARG1 (s16x5 / 无意-01
                :ARG0 s16c
                :ARG1 (s16x6 / 放弃-01
                    :ARG0 s16c
                    :ARG1 (s16x7 / 牌照
                        :possessor (s16c2 / company
                            :name (s16n2 / name
                                :op1 "城市"
                                :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16x8 / 听证会
                :place (s16g / government-organization
                    :name (s16n3 / name
                        :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17x6 / 改革-01
            :ARG1 (s17c3 / company
                :name (s17n4 / name
                    :op1 "城市"
                    :op2 "电视"))
            :mod (s17x10 / 再度)
            :aspect performance)
        :op2 (s17x7 / 转型-01
            :ARG0 s17c3
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :end-state (s17x11 / 频道
                :quant 1
                :unit (s17x12 / 个)
                :mod (s17x13 / 全)
                :medium (s17l2 / language
                    :name (s17n5 / name
                        :op1 "普通话")))
            :aspect performance)
        :op3 (s17x8 / 转移-01
            :ARG1 (s17x14 / 对象)
            :ARG2 (s17x15 / 移民
                :mod (s17c4 / country-region
                    :name (s17n6 / name
                        :op1 "香港"))
                :ARG0-of (s17x16 / 讲-01
                    :ARG1 (s17l3 / language
                        :name (s17n7 / name
                            :op1 "粤语"))
                    :aspect state))
            :ARG3 (s17a4 / and
                :op1 (s17x17 / 移民
                    :mod (s17c5 / country
                        :name (s17n8 / name
                            :op1 "中国")))
                :op2 (s17x18 / 移民
                    :mod (s17c6 / country-region
                        :name (s17n9 / name
                            :op1 "台湾")))
                :ARG0-of (s17x19 / 讲-01
                    :ARG1 (s17l4 / language
                        :name (s17n10 / name
                            :op1 "普通话"))
                    :aspect state))
            :aspect performance)
        :op4 (s17x9 / 改为-01
            :ARG2 (s17x20 / 播放-01
                :ARG1 (s17x21 / 节目
                    :ARG1-of (s17x22 / 制作-01
                        :ARG0 (s17a5 / and
                            :op1 (s17x23 / 电视台
                                :place (s17c7 / country-region
                                    :name (s17n11 / name
                                        :op1 "中国"
                                        :op2 "大陆")))
                            :op2 (s17x24 / 电视台
                                :place (s17c8 / country-region
                                    :name (s17n12 / name
                                        :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17x / 增加-01
        :ARG1 (s17x3 / 移民
            :ARG0-of (s17a2 / and)
            :ARG0-of (s17x5 / 操-01
                :ARG1 (s17l / language
                    :name (s17n / name
                        :op1 "普通话"))
                :reason (s17x4 / 来自-01
                    :ARG0 s17x3
                    :ARG1 (s17a3 / and
                        :op1 (s17c / country
                            :name (s17n2 / name
                                :op1 "中国"))
                        :op2 (s17c2 / country-region
                            :name (s17n3 / name
                                :op1 "台湾")))
                    :aspect state)
                :aspect state))
        :manner (s17x2 / 逐渐)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 顶替-01
        :ARG1 (s18c / company
            :name (s18n / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :ARG2 (s18x3 / 市场
            :mod (s18x4 / 电视)
            :mod (s18x5 / 移民
                :mod (s18c2 / city
                    :name (s18n2 / name
                        :op1 "香港"))
                :medium (s18l / language
                    :name (s18n3 / name
                        :op1 "粤语"))))
        :aspect performance)
    :op2 (s18x2 / 调往-01
        :ARG1 (s18x6 / 节目
            :quant (s18x7 / 部分
                :mod (s18x8 / 小))
            :possessor (s18c3 / company
                :name (s18n4 / name
                    :op1 "香港"
                    :op2 "亚洲"
                    :op3 "电视")))
        :ARG2 (s18c4 / company
            :name (s18n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG0-of (s18x10 / 播放-01
                :ARG1 s18x6
                :aspect habitual))
        :mod (s18x9 / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19x / 申请-01
    :ARG0 (s19c / company
        :name (s19n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s19x2 / 改为-01
        :ARG1 (s19x9 / 牌照
            :possessor s19c)
        :ARG2 (s19x4 / 牌照
            :mod (s19x5 / 电视
                :place (s19x6 / 全国性)
                :mod (s19x7 / 收费)))
        :aspect process
        :source (s19x8 / 电视
            :place (s19x10 / 地区性)
            :mod (s19x11 / 收费)))
    :ARG2 (s19g / government-organization
        :name (s19n2 / name
            :op1 "CRTC")
        :ARG2 (s19x3 / 牌照))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x2 / 批-01
        :ARG1 (s20x3 / 申请)
        :aspect performance
        :temporal (s20d / date-entity
            :month 5
            :year 2001))
    :op2 (s20x4 / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s20x5 / 播放-01
            :ARG0 s20c
            :place (s20x6 / 全国)
            :aspect habitual)
        :mod (s20x7 / 亦)
        :temporal (s20d2 / date-entity
            :year 2001
            :season (s20x8 / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 迁至-01
        :ARG1 (s21x2 / 总部
            :place (s21c / city
                :name (s21n / name
                    :op1 "温哥华")
                :place (s21c2 / country-region
                    :name (s21n2 / name
                        :op1 "加西")))
            :possessor (s21x3 / 该台))
        :ARG2 (s21b / building
            :name (s21n4 / name
                :op1 "列治文"
                :op2 "时代坊"
                :op3 "商场"))
        :companion (s21c3 / company
            :name (s21n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG1-of (s21x4 / 属-02
                :ARG0 (s21c4 / company
                    :name (s21n5 / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "集团"))
                :aspect state
                :mod (s21x5 / 同)))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :source (s21x6 / 旧址
            :place (s21r / road
                :name (s21n6 / name
                    :op1 "百老汇"
                    :op2 "西街")
                :place (s21c5 / city
                    :name (s21n7 / name
                        :op1 "温哥华"
                        :op2 "市"))))
        :aspect performance)
    :op2 (s21x7 / 采用-01
        :ARG1 (s21x8 / 用具
            :instrument-of (s21x9 / 摄影)
            :mod (s21x10 / 数码制式))
        :mod (s21x11 / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 申请-01
    :ARG0 (s22c / company
        :name (s22n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s22x4 / 创办-01
        :ARG1 (s22x5 / 频道
            :mod (s22x6 / 电视
                :mod (s22x7 / 收费))
            :mod (s22x8 / 全国性)
            :mod (s22x9 / 另一条)
            :ARG0-of (s22x2 / 播放-01
                :ARG1 (s22x11 / 节目
                    :medium (s22l / language
                        :name (s22n4 / name
                            :op1 "普通话")))
                :aspect habitual
                :mod (s22x10 / 主要)))
        :aspect process)
    :ARG2 (s22g / government-organization
        :name (s22n2 / name
            :op1 "CRTC"))
    :aspect performance
    :mod (s22x3 / 名义
        :name (s22n / name
            :op1 (s22t / talentvision-ii)))
    :temporal (s22d / date-entity
        :year 2008))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23x2 / 批-01
        :ARG1 (s23x3 / 申请)
        :aspect performance
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23x / 曾))
    :ARG2 (s23x4 / 启-01
        :ARG0 (s23x6 / 该台)
        :ARG1 (s23x5 / 播-01
            :aspect process)
        :mod (s23x7 / 一直)
        :aspect performance
        :polarity -))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 申请-01
        :ARG0 (s24c / company
            :name (s24n2 / name
                :op1 "新"
                :op2 "时代"))
        :ARG1 (s24x2 / 创办-01
            :ARG0 s24c
            :ARG1 (s24b / broadcast-program
                :name (s24n / name
                    :op1 "Talentvision"
                    :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :mod (s24x3 / 重新)
        :aspect performance
        :mod (s24x12 / 遂))
    :op2 (s24x13 / 批-01
        :aspect performance
        :mod (s24x6 / 再次)
        :temporal (s24d2 / date-entity
            :month 2
            :year 2013))
    :op3 (s24x7 / 启-01
        :ARG1 (s24x8 / 播-01
            :aspect habitual)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :mod (s24x9 / 名义
            :name (s24n3 / name
                :op1 (s24x10 / 城市2)
                :op2 (s24x11 / 高清台)))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 播放-01
    :ARG0 (s25x2 / 频道
        :mod (s25x3 / 主)
        :possessor (s25c / company
            :name (s25n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s25x6 / 电视剧
        :quant 3
        :unit (s25x7 / 套)
        :ARG1-of (s25x9 / 购自-01
            :ARG2 (s25a / and
                :op1 (s25c3 / country-region
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "大陆"))
                :op2 (s25c2 / country-region
                    :name (s25n2 / name
                        :op1 "台湾")))
            :aspect performance
            :mod (s25x10 / 主要)))
    :temporal (s25x4 / 现时)
    :frequency (s25x5 / 每天)
    :mod (s25x8 / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26x / 播放-01
    :ARG2 (s26x11 / 电视剧
        :quant 3
        :unit (s26x12 / 件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26x2 / 天)))
    :purpose (s26x3 / 配合-01
        :ARG1 (s26x4 / 该台
            :ARG0-of (s26x5 / 覆盖-01
                :ARG1 (s26x6 / 岸
                    :quant 2
                    :example (s26a / and
                        :op1 (s26x7 / 东)
                        :op2 (s26x8 / 西)))
                :medium (s26x9 / 讯号
                    :mod (s26x10 / 单一))
                :aspect state))
        :aspect performance)
    :mod (s26x13 / 亦)
    :purpose (s26x14 / 迎合-01
        :ARG1 (s26x15 / 观众
            :place (s26x16 / 时区
                :mod (s26x17 / 不同)))
        :aspect performance)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27x / 自制-01
        :ARG0 (s27c / company
            :name (s27n2 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s27x8 / 节目
            :mod (s27x9 / 电视))
        :purpose (s27x2 / 满足-01
            :ARG2 (s27x3 / 条款
                :ARG1-of (s27x4 / 定下-01
                    :ARG0 (s27g / government-organization
                        :name (s27n / name
                            :op1 "CRTC"))
                    :aspect performance)
                :mod (s27x5 / 制作-01
                    :place (s27x6 / 本地)
                    :aspect performance))
            :aspect performance)
        :mod (s27x7 / 亦)
        :aspect performance)
    :ARG2 (s27x10 / 购入-01
        :ARG1 (s27x12 / 节目
            :mod (s27x13 / 电视))
        :place (s27x11 / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 播放-01
        :ARG1 (s28s / show
            :name (s28n / name
                :op1 "晚间"
                :op2 "新闻")
            :ARG1-of (s28i4 / identity-91
                :ARG2 (s28x3 / 节目
                    :mod (s28x4 / 新闻)
                    :ARG1-of (s28x5 / 自制-01
                        :ARG0 (s28c / company
                            :name (s28n2 / name
                                :op1 "城市"
                                :op2 "电视"))
                        :aspect performance))))
        :temporal (s28x6 / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d / date-entity
                :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28i2 / identity-91
        :ARG1 (s28x7 / 长度
            :duration-of (s28x8 / 节目))
        :ARG2 (s28t / temporal-quantity
            :quant 1
            :unit (s28x10 / 小时))
        :temporal (s28x9 / 工作日)
        :aspect state)
    :op3 (s28i3 / identity-91
        :ARG1 s28x7
        :ARG2 (s28t2 / temporal-quantity
            :quant 0.5
            :unit (s28x11 / 小时))
        :temporal (s28x12 / 周末)
        :aspect state)
    :op4 (s28x2 / 回放-00
        :ARG1 s28s
        :temporal (s28a2 / and
            :op1 (s28d2 / date-entity
                :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity
                :weekday (s28x13 / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity
                :weekday (s28x14 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29x / 制作-01
        :ARG0 (s29x2 / 直播室
            :place (s29b / building
                :name (s29n / name
                    :op1 "时代坊")
                :place (s29c / city
                    :name (s29n2 / name
                        :op1 "列治文"))))
        :ARG1 (s29x3 / 节目)
        :aspect performance)
    :op2 (s29x4 / 担任-01
        :ARG0 (s29a2 / and
            :op1 (s29i2 / individual-person
                :name (s29n3 / name
                    :op1 "邱荣"))
            :op2 (s29i3 / individual-person
                :name (s29n4 / name
                    :op1 "叶一滔"))
            :op3 (s29i4 / individual-person
                :name (s29n5 / name
                    :op1 "成松子")))
        :ARG1 (s29x6 / 主播)
        :manner (s29x5 / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30x / 引入-01
        :ARG0 (s30c5 / company
            :name (s30n5 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s30a2 / and
            :op1 (s30x2 / 节目
                :mod (s30x3 / 新闻)
                :possessor (s30c / company
                    :name (s30n / name
                        :op1 "中央"
                        :op2 "电视台")
                    :place (s30c2 / country
                        :name (s30n2 / name
                            :op1 "中国"))))
            :op2 (s30x4 / 节目
                :mod (s30x5 / 新闻)
                :possessor (s30c3 / company
                    :name (s30n3 / name
                        :op1 "TVBS")
                    :place (s30c4 / country-region
                        :name (s30n4 / name
                            :op1 "台湾")))))
        :instrument (s30x6 / 技术
            :mod (s30x7 / 卫星))
        :mod (s30x8 / 亦)
        :aspect performance)
    :op2 (s30x9 / 自制-01
        :ARG0 s30c5
        :ARG1 (s30x10 / 节目
            :mod (s30x11 / 种类
                :mod (s30x12 / 其它))
            :ARG0-of (s30x14 / 包括-01
                :ARG1 (s30a3 / and
                    :op1 (s30b8 / broadcast-program
                        :name (s30n13 / name
                            :op1 "《"
                            :op2 "在"
                            :op3 "加"
                            :op4 "学"
                            :op5 "英语"
                            :op6 "》"))
                    :op2 (s30b7 / broadcast-program
                        :name (s30n12 / name
                            :op1 "《"
                            :op2 "城市"
                            :op3 "大"
                            :op4 "视界"
                            :op5 "》"))
                    :op3 (s30b6 / broadcast-program
                        :name (s30n11 / name
                            :op1 "《"
                            :op2 "专家"
                            :op3 "来"
                            :op4 "开讲"
                            :op5 "》"))
                    :op4 (s30b5 / broadcast-program
                        :name (s30n10 / name
                            :op1 "《"
                            :op2 "枫华"
                            :op3 "博览"
                            :op4 "》"))
                    :op5 (s30b4 / broadcast-program
                        :name (s30n9 / name
                            :op1 "《"
                            :op2 "都市"
                            :op3 "有约"
                            :op4 "》"))
                    :op6 (s30b3 / broadcast-program
                        :name (s30n8 / name
                            :op1 "《"
                            :op2 "新"
                            :op3 "枫采"
                            :op4 "》"))
                    :op7 (s30b2 / broadcast-program
                        :name (s30n7 / name
                            :op1 "《"
                            :op2 "家国"
                            :op3 "纵横"
                            :op4 "》"))
                    :op8 (s30b / broadcast-program
                        :name (s30n6 / name
                            :op1 "《"
                            :op2 "两岸"
                            :op3 "三地"
                            :op4 "加国"
                            :op5 "情"
                            :op6 "》")))
                :aspect state))
        :mod (s30x13 / 亦)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 介乎-01
        :ARG0 (s31x2 / 时段
            :temporal-of (s31x3 / 节目
                :medium (s31l / language
                    :name (s31n / name
                        :op1 "韩语"))
                :possessor (s31c / company
                    :name (s31n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :ARG1 (s31r / range
            :op1 (s31d / date-entity
                :time (s31h / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31x4 / 介乎-01
        :ARG0 (s31x5 / 节目
            :ARG1-of (s31x6 / 播放-01
                :aspect habitual)
            :medium (s31l2 / language
                :name (s31n3 / name
                    :op1 "越南语")))
        :ARG1 (s31r2 / range
            :op1 (s31d4 / date-entity
                :time (s31h3 / h01m30))
            :op2 (s31d3 / date-entity
                :time (s31h4 / h04m00))))
    :aspect state)

# document level relations:
(d / document
    :temporal ((s1i2 :overlap s1x2)
        (s1x2 :overlap s1x4)
        (s1x4 :overlap s1x5)
        (document-creation-time :overlap s1i2)
        (s1i2 :overlap s2i2)
        (s2i2 :overlap s2x5)
        (s2x5 :overlap s2x7)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (s3x :overlap s3x9)
        (s3x :overlap s3x7)
        (s3x :overlap s3x14)
        (s3x14 :before s3x22)
        (s3x22 :overlap s3x24)
        (s3x24 :overlap s3x29)
        (document-creation-time :overlap s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x3)
        (document-creation-time :overlap s5x)
        (document-creation-time :before s6x)
        (s6x :after s6x4)
        (s6d :overlap s6x4)
        (s6x4 :overlap s6x10)
        (s6d :overlap s6x10)
        (s6x10 :overlap s6x11)
        (document-creation-time :overlap s6d)
        (document-creation-time :before s7x)
        (s7x :overlap s7x4)
        (s7x :overlap s7x2)
        (s7x2 :overlap s7x3)
        (s8x6 :after s8d)
        (s6d :overlap s8x6)
        (document-creation-time :before s8x6)
        (s8x6 :overlap s8x)
        (s8x :overlap s8x4)
        (s8x :overlap s8x7)
        (s8d :overlap s8x11)
        (document-creation-time :before s8d)
        (s9d :overlap s9x)
        (s9d2 :overlap s9x6)
        (s9x6 :overlap s9x4)
        (s9x4 :before s9x10)
        (s9x4 :overlap s9x13)
        (document-creation-time :before s9d)
        (document-creation-time :before s10x13)
        (s10x13 :overlap s10x18)
        (s10x18 :overlap s10x20)
        (s10x20 :overlap s10x7)
        (s10x13 :before s10x8)
        (s10x8 :overlap s10x9)
        (s10x9 :overlap s10x23)
        (s10x8 :overlap s10x)
        (s10x :overlap s10x2)
        (s10x2 :overlap s10x4)
        (s11x :overlap s11x5)
        (s11x5 :overlap s11x7)
        (s11x :overlap s11x9)
        (s12a2 :overlap s12x5)
        (s12x5 :after s12x6)
        (s12x6 :overlap s12x10)
        (s12x6 :overlap s12x16)
        (document-creation-time :before s12d)
        (document-creation-time :before s12d2)
        (s13x19 :overlap s13x20)
        (s13x19 :before s13x18)
        (s13x19 :overlap s13i2)
        (s13i2 :overlap s13x6)
        (s13i2 :overlap s13x9)
        (s13x9 :overlap s13x10)
        (s13x9 :overlap s13x12)
        (s14d :overlap s14x)
        (s14x :overlap s14x2)
        (s14x2 :overlap s14x5)
        (document-creation-time :before s14d)
        (s14x :overlap s15x)
        (s15x :overlap s15x7)
        (s15x :overlap s15x2)
        (s14d :overlap s15x13)
        (s15x :after s16x9)
        (s16x9 :before s16x)
        (s16x :overlap s16x4)
        (s16x4 :overlap s16x5)
        (s16x5 :overlap s16x6)
        (document-creation-time :before s17d)
        (s17x6 :overlap s17x7)
        (s17x7 :overlap s17d)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x16)
        (s17x8 :overlap s17x19)
        (s17x8 :overlap s17x9)
        (s17x9 :overlap s17x20)
        (s17x20 :before s17x22)
        (s17x9 :before s17x)
        (s17x :overlap s17x5)
        (s17x :overlap s17x4)
        (s18x :overlap s18x2)
        (s18x2 :overlap s18x10)
        (s19d :overlap s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s19d)
        (s20d :overlap s20x2)
        (s20d2 :overlap s20x4)
        (s20x4 :overlap s20x5)
        (document-creation-time :before s20d)
        (s21d :overlap s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (document-creation-time :before s21d)
        (s22d :overlap s22x)
        (s22x :overlap s22x2)
        (document-creation-time :overlap s22d)
        (s23d :overlap s23x2)
        (s23x2 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (document-creation-time :overlap s23d)
        (s24d :overlap s24x)
        (s24x :overlap s24x2)
        (s24d2 :overlap s24x13)
        (s24d3 :overlap s24x7)
        (s24x7 :overlap s24x8)
        (document-creation-time :overlap s24d)
        (document-creation-time :depends-on s25x4)
        (s25x5 :overlap s25x)
        (s25x :before s25x9)
        (s25x :overlap s26x)
        (s26x :overlap s26x3)
        (s26x3 :overlap s26x5)
        (s26x :overlap s26x14)
        (document-creation-time :before s27x)
        (s27x :overlap s27x2)
        (s27x :overlap s27x5)
        (s27x :overlap s27x10)
        (document-creation-time :before s28x)
        (s28x :before s28x5)
        (s28x :overlap s28i2)
        (s28x :overlap s28i3)
        (s28x :overlap s28x2)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x9)
        (s30x9 :overlap s30x14)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2h)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2i2)
        (root :modal author)
        (author :full-affirmative s3x10)
        (author :full-affirmative s3x12)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x14)
        (author :full-affirmative s3x29)
        (author :full-affirmative s3x24)
        (author :full-affirmative s3x22)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x7)
        (author :full-affirmative s3i4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x2)
        (author :full-negative s4x3)
        (root :modal author)
        (author :neutral-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x10)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x11)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-negative s8x)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x11)
        (s8x2 :full-affirmative s8x)
        (s8x :unspecified s8x4)
        (author :full-negative s8x2)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x8)
        (author :full-affirmative s10x4)
        (author :partial-negative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x13)
        (author :full-negative s10x20)
        (author :partial-negative s10x7)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x9)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x5)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x16)
        (root :modal author)
        (author :full-affirmative s13x21)
        (author :full-affirmative s13x20)
        (author :full-affirmative s13x19)
        (author :full-affirmative s13x18)
        (author :full-affirmative s13x6)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x12)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (root :modal author)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x5)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (s16x10 :full-affirmative s16x5)
        (s16x5 :unspecified s16x6)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (root :modal author)
        (author :full-affirmative s17c3)
        (s17c3 :full-affirmative s17x9)
        (s17x9 :unspecified s17x20)
        (author :full-affirmative s17c3)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x2)
        (root :modal author)
        (author :full-affirmative s19x2)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x4)
        (root :modal author)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x7)
        (root :modal author)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x6)
        (s23x6 :full-affirmative s23x4)
        (s23x4 :unspecified s23x5)
        (author :full-negative s23x6)
        (root :modal author)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (s24c :full-affirmative s24x7)
        (s24x7 :unspecified s24x8)
        (author :full-affirmative s24c)
        (root :modal author)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x10)
        (root :modal author)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x)
        (author :full-affirmative s28i2)
        (author :full-affirmative s28i3)
        (author :full-affirmative s28x2)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x14)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x6)
        (author :full-affirmative s31a))
    :coref ((s1c :same-entity s2x3)
        (s2x3 :same-entity s3x3)
        (s3x3 :same-entity s4c2)
        (s4c2 :same-entity s5c)
        (s5c :same-entity s6x2)
        (s6x2 :same-entity s7c)
        (s2p :same-entity s7p)
        (s5c3 :same-entity s7c2)
        (s8x :same-event s8x12)
        (s7c :same-entity s8x2)
        (s5c2 :same-entity s9c)
        (s9x2 :same-entity s9x5)
        (s6o2 :same-entity s9g)
        (s9g :same-entity s9x7)
        (s9c2 :same-entity s10c)
        (s9c :same-entity s10c2)
        (s9g :same-entity s10x12)
        (s5c3 :same-entity s11c2)
        (s10c :same-entity s11c3)
        (s11x4 :subset-of s12x2)
        (s11x9 :subset-of s12x2)
        (s11c2 :subset-of s12x9)
        (s11c4 :subset-of s12x9)
        (s6o2 :same-entity s12g)
        (s12x10 :same-event s13x18)
        (s12c3 :same-entity s13c3)
        (s10p :same-entity s13p)
        (s12c4 :same-entity s14c4)
        (s11c :same-entity s14c3)
        (s12c3 :same-entity s14c)
        (s14c2 :same-entity s15c)
        (s14c :same-entity s15t)
        (s14c3 :same-entity s16c)
        (s15t :same-entity s16c2)
        (s9g :same-entity s16g)
        (s16c2 :same-entity s17c3)
        (s12c4 :same-entity s18c)
        (s18c :same-entity s18c4)
        (s13c2 :same-entity s18c3)
        (s16g :same-entity s19g)
        (s16c2 :same-entity s19c)
        (s19x :same-event s20x3)
        (s19c :same-entity s20c)
        (s20c :same-entity s21x3)
        (s16c :same-entity s21c4)
        (s18c4 :same-entity s21c3)
        (s21x3 :same-entity s22c)
        (s19g :same-entity s22g)
        (s22x :same-event s23x3)
        (s22c :same-entity s23x6)
        (s21c4 :same-entity s24c)
        (s23x6 :same-entity s25c)
        (s25c :same-entity s26x4)
        (s26x4 :same-entity s27c)
        (s19g :same-entity s27g)
        (s27c :same-entity s28c)
        (s27c :same-entity s30c5)
        (s30c5 :same-entity s31c)))

### Differences between run 1 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设-01 :aspect habitual
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city; 设-01 :aspect performance
  you have, the gold does not: have-org-role-92 :ARG1 股东; have-org-role-92; have-org-role-92 :ARG2 台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; 总部 :possessor company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 播放-01 :manner 标清; 播放-01 :manner 高清; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; or :op2 电视; or :op3 电视; and :op3 播放-01; 播放-01 :ARG1 broadcast-program; 播-01 :aspect habitual; 系统 :possessor 公司; 公司; 公司 :name name
  you have, the gold does not: and :op2 identity-91; 播放-01 :medium 标清; 播放-01 :medium 高清; and :op3 接收-01; 接收-01 :medium and; and; and :op1 电视; and :op2 电视; and :op3 电视; and :op4 播放-01; 播放-01 :ARG0 broadcast-program; 系统 :possessor company; company; company :name name ... (1 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; company :part 频道; 设-01 :ARG0 频道
  you have, the gold does not: 频道 :possessor company; identity-91 :ARG1 company; 频道 :possessor company; 播放-01 :mod 各自; 各自; 设-01 :ARG0 company
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: identity-91 :ARG2 organization; organization; organization :name name; 发放-01 :aspect performance; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: identity-91 :ARG2 government-organization; government-organization; government-organization :name name; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :aspect performance; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 社群 :place 省内; 省内; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; 等; name :op1 "甘比街"; road :place city ... (5 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 社群 :mod 族裔; 社群 :place 内; 内; 内 :op1 province; 语言 :example and; 总部 :possessor company; name :op1 "温哥华市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 允许-01 :ARG2 播放-01; 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 允许-01 :ARG1 播放-01; 播放-01 :aspect habitual; 来自-01 :ARG1 收费; 收费; 收费 :mod 户; 户; 户 :mod 定义; 定义
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; 简称-01 :ARG2 name ... (6 more)
  you have, the gold does not: 电视 :mod 收费; 收费; 电视 :mod 中文; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 company; company; company :name name; name :op2 "电视" ... (1 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: and :op1 加入-02; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内; have-reason-91 :ARG2 and; 维持-01 :ARG1 company ... (29 more)
  you have, the gold does not: and :op1 have-reason-91; and :op1 认为-01; 电视台 :mod 中文; 中文; 竞争-01 :aspect state; and :op2 加入-02; 限制-02 :ARG0 条款; 限制-02 :ARG1 台; 台; 台 :mod 该; 该; 落地-01 :polarity -; 落地-01 :ARG0 台; 落地-01 :temporal 内 ... (36 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG1 and; and :op1 斥资-01; 斥资-01 :aspect performance; 收购-01 :aspect performance
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG1 斥资-01; 斥资-01 :ARG0 and; 收购-01 :ARG0 and; 斥资-01 :aspect process; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; monetary-quantity :unit 元; 元; 收购-01 :aspect process
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01 :mod 分别; 批准-01 :temporal and; 改组-01 :ARG0 台; 台; 台 :quant 2; 牌照 :mod 地区性; 属-02 :aspect state; and :op4 改组-01; 改组-01; 牌照 :mod 全国性; 属-02 :aspect state; 改组-01 :aspect performance
  you have, the gold does not: and :op1 获-01; 获-01; 获-01 :ARG0 交易; 获-01 :ARG1 批准-01; 获-01 :temporal and; 获-01 :mod 分别; 获-01 :aspect performance; 电视 :mod 地区性; 电视 :mod 全国性
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01 :temporal 后; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; and :op3 开始-01; 开始-01 :ARG0 company; company; 开始-01 :aspect state; and :op4 but-91; but-91 :ARG1 制作-01; 节目 :place 本地; 制作-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-02; 限于-02 :temporal 后; 语言 :mod 服务; 服务; and :op3 播放-01; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :purpose 发展-05; 发展-05 :ARG0 company
  you have, the gold does not: 售-01 :purpose 发展-05
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 语言; 语言 :unit 种; 语言 :quant 11; 节目 :mod 电视; 电视
  you have, the gold does not: 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :medium language; language; language :quant 11; language :unit 种
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG2 and; 听证会 :mod government-organization; and :op3 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; have-reason-91 :ARG1 告吹-01; have-reason-91 :ARG2 表示-01; 告吹-01 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91 :ARG1 and; 改革-01 :ARG1 company; 转型-01 :temporal date-entity; 转移-01 :ARG2 移民; 讲-01 :aspect state; 转移-01 :ARG3 and; 讲-01 :ARG0 and; 讲-01 :aspect state; 制作-01 :ARG0 and; and :op1 电视台; 电视台 :place country-region; and :op2 电视台; 电视台; 电视台 :place country-region ... (10 more)
  you have, the gold does not: 改革-01 :ARG0 company; have-reason-91 :ARG1 改革-01; have-reason-91 :ARG2 见-01; 见-01; 见-01 :ARG1 增加-01; 操-00 :ARG0 移民; 操-00; 操-00 :ARG1 language; 操-00 :aspect state; 增加-01 :mod 逐渐; 增加-01 :aspect process; 见-01 :aspect state; 改革-01 :temporal date-entity; 转移-01 :source 移民 ... (14 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; language; language :name name; name :op1 "粤语"; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name :op2 "亚洲"; name :op3 "电视" ... (6 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 粤语; 粤语; 移民 :mod country-region; country-region; country-region :name name; 节目 :quant 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视"; company :place country-region; country-region; country-region :name name; 调往-01 :purpose 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 地区性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; and :op2 开始-01; 开始-01 :ARG0 company; 开始-01 :mod 亦; 开始-01 :temporal date-entity
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; and :op2 播放-01; 播放-01 :temporal date-entity; 播放-01 :mod 亦
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: city :place country-region; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; 属-02 :ARG1 company; 属-02 :aspect state; name :op1 "百老汇"; name :op2 "西街"; road :place city; 摄影 :instrument 用具
  you have, the gold does not: 总部 :possessor 台; 台; 台 :mod 该; 该; country-region :part city; name :op1 "百老汇西街"; city :part road; 迁至-01 :goal building; 属-02 :ARG1 building; 采用-01 :ARG0 总部; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 申请-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"; and :op2 播放-01
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 批-01 :mod 曾; 曾; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :aspect performance; 启-01 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :ARG0 company; and :op2 批-01; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: consecutive; consecutive :op1 申请-01; consecutive :op2 批-01; 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; consecutive :op3 启-01; 播-01 :aspect performance; 启-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2" ... (4 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  you have, the gold does not: and :op1 播放-01; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 岸 :example and; and; and :op1 东; 东; and :op2 西; 西; 配合-01 :aspect performance; 观众 :place 时区 ... (1 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 观众 :mod 时区; 迎合-01 :aspect process; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 岸 :mod 东西; 东西 ... (1 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance ... (8 more)
  you have, the gold does not: 自制-01 :ARG1 电视节目; 电视节目; 条款 :mod 制作; 制作; 制作 :mod 本地; 定下-00 :ARG1 条款; 定下-00; 定下-00 :ARG0 government-organization; 定下-00 :aspect performance; 满足-01 :aspect process; 自制-01 :aspect habitual; subtract-91 :ARG2 购入-00; 购入-00; 购入-00 :ARG0 company ... (4 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; date-entity :time h19m30; 节目 :duration 长度; identity-91 :temporal 工作日; identity-91 :temporal 周末; 回放-00 :ARG1 show ... (1 more)
  you have, the gold does not: 播放-01 :ARG1 新闻节目; 新闻节目; 自制-01 :ARG1 新闻节目; identity-91 :ARG1 新闻节目; identity-91 :ARG2 show; 播放-01 :frequency 每晚; 每晚; 播放-01 :time h19m30; 长度 :mod 节目; 长度 :temporal 工作日; 长度; 长度 :mod 节目; 长度 :temporal 周末; 回放-00 :ARG1 新闻节目 ... (2 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; and :op2 节目; 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; 引入-01 :aspect performance; and :op2 自制-01; 节目; name :op1 "《" ... (39 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; and :op2 company; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect habitual ... (24 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG0 节目; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 时段 :possessor company; 介乎-01 :ARG0 播放-01; 介乎-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (台(s2) :same-entity 台(s3)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (company(s4) :same-entity company(s5)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 发放-01(s6)); (author :full-affirmative 播-01(s6)); (author :full-affirmative 启-02(s6)); (company(s5) :same-entity 台(s6)) ... (196 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap identity-91(s3)); (设有-01(s3) :overlap 播放-01(s3)); (播放-01(s3) :after 启-01(s3)); (company(s1) :same-entity 台(s3)); (不同-01(s4) :overlap 设-01(s4)); (company(s1) :same-entity company(s4)); (company(s1) :same-entity company(s5)); (创办-01(s6) :before 获-01(s6)); (document-creation-time :before date-entity(s6)); (获-01(s6) :before 启-01(s6)); (author :full-affirmative 启-01(s6)); (company(s1) :same-entity 台(s6)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (company(s1) :same-entity 台(s8)); (document-creation-time :before date-entity(s9)); (申请-01(s9) :before 批-01(s9)); (批-01(s9) :before 创办-01(s9)); (company(s7) :same-entity company(s9)); (government-organization(s6) :same-entity government-organization(s9)); (document-creation-time :before 认为-01(s10)); (认为-01(s10) :overlap 见-01(s10)) ... (68 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city; 设-01 :aspect performance
  you have, the gold does not: have-org-role-92 :ARG1 股东; have-org-role-92; have-org-role-92 :ARG2 台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; 总部 :possessor company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 播放-01 :ARG0 频道; 播放-01 :manner 标清; 播放-01 :ARG0 broadcast-program; 播放-01 :manner 高清; identity-91 :aspect state; 接收-01 :medium or; or; or :op1 电视; or :op2 电视; or :op3 电视; 播-01 :aspect habitual; 播放-01 :medium 系统; 系统 :possessor 公司; 公司 ... (1 more)
  you have, the gold does not: 播放-01 :ARG1 频道; 播放-01 :medium 标清; 播放-01 :medium 高清; 设有-01 :mod 分别; 分别; 接收-01 :medium and; and; and :op1 电视; and :op2 电视; and :op3 电视; 播放-01 :ARG1 broadcast-program; 播-01 :aspect performance; 播放-01 :place 系统; 系统 :possessor company ... (3 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; company :part 频道; 播放-01 :ARG0 频道; 设-01 :ARG0 频道
  you have, the gold does not: 频道 :possessor company; identity-91 :ARG1 company; 频道 :possessor company; 播放-01 :ARG1 频道; 播放-01 :mod 各自; 各自
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: identity-91 :ARG2 organization; organization; organization :name name; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: identity-91 :ARG2 government-organization; government-organization; government-organization :name name; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :aspect performance; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; 等; name :op1 "甘比街"; road :place city; city; city :name name ... (2 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 社群 :mod 族裔; 语言 :example and; 总部 :possessor company; name :op2 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 允许-01 :ARG2 播放-01; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户
  you have, the gold does not: 允许-01 :ARG1 播放-01; 来自-01 :ARG1 收费; 收费; 收费 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; 简称-01 :ARG2 name ... (7 more)
  you have, the gold does not: 电视 :mod 中文; 电视 :mod 收费; 收费; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 company; company; company :name name; name :op2 "电视" ... (1 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 牌照 :mod 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内 ... (34 more)
  you have, the gold does not: and :op1 认为-01; 支持-01 :ARG0 地区; 地区; 地区 :mod city; city; city :name name; 电视台 :mod 中文; 中文; 竞争-01 :aspect state; have-reason-91 :ARG1 认为-01; have-reason-91 :ARG2 见-01; 处于-01 :ARG0 业正; 业正; 业正 :mod 广播 ... (40 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG1 and; and :op1 斥资-01; 斥资-01 :aspect performance; 收购-01 :aspect performance
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG1 斥资-01; 斥资-01 :ARG0 and; 收购-01 :ARG0 and; 斥资-01 :aspect process; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 and; monetary-quantity :unit 元; 元; 收购-01 :aspect process
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01 :ARG1 交易; 批准-01 :mod 分别; 批准-01 :temporal and; 改组-01 :ARG0 台; 台; 台 :quant 2; and :op3 改组-01; 属-02 :aspect state; and :op4 改组-01; 改组-01; 属-02 :aspect state; 改组-01 :aspect performance
  you have, the gold does not: and :op1 获-01; 获-01; 获-01 :ARG0 交易; 获-01 :ARG1 批准-01; 获-01 :mod 分别; 获-01 :temporal and; 获-01 :aspect performance; and :op2 and; and; and :op1 改组-01
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 广播-01 :ARG0 company; 继续-01 :temporal 后; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; and :op3 开始-01; 开始-01 :ARG0 company; company; 播放-01 :aspect habitual; 开始-01 :aspect state; and :op4 but-91; but-91 :ARG1 制作-01; 节目 :place 本地 ... (1 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-02; 限于-02 :temporal 后; 语言 :mod 服务; 服务; and :op3 播放-01; 开始-01 :aspect performance; 播放-01 :aspect process; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect process
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 售-01 :ARG0 company; 计划-01 :purpose 发展-05; 发展-05 :ARG0 company
  you have, the gold does not: 售-01 :purpose 发展-05
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 电视
  you have, the gold does not: 计划-01 :ARG1 转型-01; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :medium 语言; 加入-02 :ARG2 thing
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG2 and; 听证会 :mod government-organization; and :op3 告吹-00; 告吹-00 :ARG1 计划-01; 计划-01; 计划-01 :aspect endeavor; have-reason-91 :ARG2 表示-01; 告吹-00 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91 :ARG1 and; 转移-01 :ARG2 移民; 讲-01 :aspect state; 转移-01 :ARG3 and; 讲-01 :ARG0 and; 讲-01 :aspect state; 制作-01 :ARG0 and; and :op1 电视台; 电视台 :place country-region; and :op2 电视台; 电视台; 电视台 :place country-region; have-reason-91 :ARG2 增加-01; and :ARG0 移民 ... (5 more)
  you have, the gold does not: have-reason-91 :ARG1 改革-01; have-reason-91 :ARG2 见-01; 见-01; 见-01 :ARG1 增加-01; 增加-01 :aspect process; 见-01 :aspect state; 转移-01 :source 移民; 讲-01 :aspect habitual; 转移-01 :end-state and; 讲-01 :ARG0 移民; 讲-01 :aspect habitual; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language ... (11 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; name :op2 "亚洲"; name :op3 "电视"; company; company :name name; name :op1 "新"; name :op2 "时代"; name :op3 "电视" ... (1 more)
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 移民 :mod language; 移民 :mod country-region; country-region; country-region :name name; name :op1 "亚洲"; name :op2 "电视"; company :place country-region; country-region; country-region :name name; 调往-01 :purpose 播放-01; 播放-01 :aspect process
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 改为-01 :ARG2 电视; 电视 :mod 全国性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; and :op2 开始-01; 开始-01 :ARG0 company; 播放-01 :aspect habitual; 开始-01 :mod 亦; 开始-01 :temporal date-entity
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; and :op2 播放-01; 播放-01 :mod 亦; 播放-01 :temporal date-entity; 播放-01 :aspect process
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; 总部 :possessor 该台; 该台; 属-02 :ARG1 company; 属-02 :aspect state; road :place city; 摄影 :instrument 用具
  you have, the gold does not: 总部 :possessor 台; 台; 台 :mod 该; 该; 总部 :mod country-region; 总部 :mod city; city :part road; 属-02 :ARG1 building; 采用-01 :ARG0 台; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 申请-01 :manner 名义; 名义 :possessor broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"; and :op2 播放-01
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 批-01 :mod 曾; 曾; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :aspect performance; 启-01 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG0 company; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播-01 :aspect performance; 启-01 :mod 再; 再; 启-01 :manner 名义; 名义 :possessor broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  you have, the gold does not: and :op1 播放-01; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西 ... (5 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸; 两岸 ... (6 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :ARG1 节目; 节目; 节目 :mod 电视 ... (3 more)
  you have, the gold does not: 自制-01 :ARG1 电视节目; 电视节目; 满足-01 :ARG1 条款; 条款 :mod 制作; 制作; 制作 :mod 本地; 满足-01 :aspect process; 自制-01 :aspect habitual; 购入-01 :ARG0 company; 购入-01 :ARG1 电视节目; 电视节目; 购入-01 :source 海外; 购入-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; 节目 :duration 长度; identity-91 :temporal 工作日 ... (7 more)
  you have, the gold does not: 播放-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :mod 自制; 自制; 新闻节目 :possessor company; identity-91 :ARG1 新闻节目; identity-91 :ARG2 show; 播放-01 :temporal date-entity; 播放-01 :frequency 每晚; 每晚; 长度 :mod 节目; 长度 :temporal 工作日; 长度; 长度 :mod 节目 ... (5 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; and :op2 节目; 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; 引入-01 :aspect performance; and :op2 自制-01; 节目; name :op1 "《" ... (39 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; and :op2 company; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect habitual ... (24 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 介乎-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (台(s2) :same-entity 台(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (company(s4) :same-entity company(s5)); (document-creation-time :before 创办-01(s6)) ... (201 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (播放-01(s3) :before 启-01(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (document-creation-time :before date-entity(s6)); (获-01(s6) :before 创办-01(s6)); (date-entity(s6) :overlap 启-01(s6)); (author :full-affirmative 启-01(s6)); (company(s1) :same-entity 台(s6)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (author :full-negative 播放-01(s8)); (company(s1) :same-entity 台(s8)); (document-creation-time :before date-entity(s9)); (批-01(s9) :after 申请-01(s9)); (批-01(s9) :after 创办-01(s9)); (government-organization(s6) :same-entity government-organization(s9)); (company(s7) :same-entity company(s9)); (document-creation-time :before 当年(s10)); (当年(s10) :overlap 认为-01(s10)); (认为-01(s10) :overlap 加入-02(s10)) ... (72 more)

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
