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
- **Negation written inside a word becomes the positive predicate plus `:polarity -`:** 不同 → 同-01 :polarity -; 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -. Exception: 无意 has its own roleset, 无意-01.
- **One graph per sentence line: never `multi-sentence`, never `and-but`, never a second top-level node.** Run 1 wrote multi-sentence again (sentence 30); run 2 wrote and-but in 6 sentences. A line with a colon or several clauses gets one `and` root with every clause under it.
- **Never write `:poss`, `:domain`, `:location`, `:modal-strength`, `between`, `date-interval`, `relative-position`, or English concepts such as before / after / night inside sentence graphs.** Write `:possessor` for a possessor, usually from the possessed thing: (牌照 :possessor company), (资产 :possessor company).
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:manner (x / 轮流)`, `:quant (x / 一些)`, `:season (x / 秋季)`, `:ARG3 (x / 父)`. Bare `:mod 最大`, `:manner 全面`, `:unit 年` or `:ARG3 姊妹台` are errors. Only numbers, `-`/`+`, quoted name strings and attribute values may stand bare.
- **Never join space-separated tokens into one concept, and never split a single token.**
  - 有线 电视 → (电视 :mod 有线); 卫星 技术 → (技术 :mod 卫星); 少数 族裔 → (族裔 :mod 少数); 地面 广播 频道 → (频道 :mod (广播 :mod 地面)); 收费 电视 牌照 → (牌照 :mod (电视 :mod 收费)).
  - The single token 新闻节目 stays one node; so do 该台 and 贞孝节烈.
  - Earlier cases: 人道 援助 → (援助-01 :mod 人道); 种族 灭绝 罪 → (罪 :mod (灭绝-01 :ARG1 种族)); 明清 二代 → (明清 :quant 二 :unit 代).
- **Classifiers become `:unit` on the counted noun, with the number as `:quant`.** Never drop the classifier; both runs dropped nearly all of them again.
  - 一间 电视台 → :quant 1 :unit (间); 两条 频道 → :quant 2 :unit (条); 两项 交易 → :unit (项); 三套 电视剧 → :unit (套); 11 种 语言 → :unit (种); 一个 频道 → :unit (个); 两间 电视台; 7 名 工作者; 这座 牌坊 → :quant (这) :unit (座).
- Ordinals keep their classifier: 第三次 袭击 → `:ord (ordinal-entity :value 3 :unit (次))`. - A demonstrative or number fused with its classifier is split: 这种 金币 → (金币 :mod (这) :unit (种)); 多种 办法 → (办法 :quant (多) :unit (种)).
  - 连续 3 次 空袭 → `:frequency 3 :unit (次)`.
- **Numbers and measures.**
  - Arabic digits stay numbers. A number written in Chinese characters stays a concept node: 一 小时 → :quant (一); "一亿五千万"; 4万多; 数十. Do not multiply out.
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
- Cause: 因为 / 由于 / 因 … 而 → `have-cause-91` (:ARG1 result, :ARG2 cause). When 导致 / 致使 is the verb of the clause (X 导致 Y), keep the verb: 导致-01 :ARG0 X :ARG1 Y.
  - Reason or motivation for an agent's decision: 有见于, 见 …, 因此 (after a decision), 计划 因此 告吹 → `have-reason-91` (:ARG1 result, :ARG2 reason). This document's gold used have-reason-91 throughout.
  - 令 X 得以 Y (result) → `:ARG2-of (have-reason-91 :ARG1 Y)`.
  - 除了 X 外 , (亦) Y → `(subtract-91 :ARG1 Y :ARG2 X)`. Not have-condition-91, not :pure-addition.
  - 以 / 为 + purpose → `:purpose`. 以 集中 发展 X → :purpose (发展-05 :manner (集中)).
  - Sequences (随即, 然后, 于是, …后 …) → `consecutive`.
- 包括 A、B … → `(X :ARG0-of (包括-01 :ARG1 (and …)))`. A、B 等 X (examples of a category) → `(X :example (and A B))`, with no node for 等: 微软 、 Google 等 科技 巨擎 → (巨擎 :mod (科技) :example (and company company)).
  - 其中 N → include-91 (:ARG1 subset, :ARG2 superset). 如 / 例如 → have-example-91.
- **Change of state, reorganization, conversion:**
  - 改组 为 Y / 转型 为 Y → `:end-state Y`, and 从 X → `:source X`. Example: (改组-01 :ARG1 牌照 :end-state company).
  - 原 属 X 的 牌照 → (牌照 :ARG0-of (属-02 :ARG1 X :mod (原))). 同属 X 的 Y → (Y :ARG1-of (属-02 :ARG0 X :mod (同))).
- **Localizers and time frames stay as Chinese concept nodes, with what they govern under `:op1`.**
- 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 启播 初期 → (初期 :op1 (启-01 …)); 两年 内 → (内 :op1 (temporal-quantity :quant 2 :unit (年))); 此后 → (后 :op1 此). 在/当 X 时 → :temporal (时 :op1 X); 近年 来 → :temporal (来 :op1 (近年)). Do not put the event directly under :temporal.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 当年 / 现时 / 当时 / 随后 / 后来 / 同时 → `:temporal (x / 当年)`.
- **Date-entities and times.**
  - Clock time is a concept written h + hours + m + minutes: `:time (h19m30)`, `:time (h01m30)`. Never "19:30".
  - Day period, weekday and season are Chinese concept nodes: `:weekday (星期六)`, `:season (秋季)`, `:dayperiod (晚)`.
  - 介乎 / between 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (h10m00)) :op2 (date-entity :time (h12m00))))`.
  - 每天 → `:frequency (每天)`. With a count (每天 播放 两次) → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
  - Historical periods → `:era (清代)`.
- **Named entities.** One `:opN` per word token of the name. Quote marks “ ” and the middle dot · are NOT name tokens: 詹姆斯 · 巴顿 · 朗埃克 → :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克"; “ Apple Vision Pro ” → "Apple" "Vision" "Pro". Only the 《 》 title marks of program titles were kept once. Never glue tokens into one string. A word written as one token stays one :op ("新" "时代集团"). A trailing generic word that is part of the name is kept: "大" "温哥华" "地区", "温哥华" "市", "列治文" "时代坊" "商场". A model name plus its generic noun is one product name: (product :name (name :op1 "M2" :op2 "处理器")), "Mac" "电脑", "连花清瘟" "胶囊". Do not write 处理器 :mod M2.
- **Named-entity types used by the gold:**
  - TV stations, channels-as-companies and media groups (城市 电视, 世界 电视, 新 时代 电视, 新 时代 集团, 亚洲 电视, 国泰 电视, TVBS, 中央 电视台, 贝尔) → `company`. Never write `business`, or `电视台` / `集团` / `公司` with a `:name`.
  - Commissions and authorities (CRTC, 加拿大 视讯 委员会, 港府, 医管局) → `government-organization`. A parenthesized abbreviation is a node of its own, linked by identity-91.
  - A named program or channel (城市 2 高清 台, Talentvision II, 在 加 学 英语) → `broadcast-program`; a newscast may be `show`.
  - 台湾, 中国 大陆 ("中国" "大陆"), 香港, 加东, 加西 → `country-region`. 中国, 加拿大 → country. Cities → city. Provinces → province. 大 温哥华 地区 → local-region :part-of province, and the city :part-of the region.
  - Streets → `road`. Malls and buildings → `building`. Hospitals → facility.
  - Persons → `individual-person`. Languages → `language`.
  - From earlier documents: 世界中央厨房 and 联合国 X → international-organization; 加沙 → local-region; 哈马斯 / 国防军 → armed-organization; 缅军 → military; storms → natural-disaster; wars and operations → war.
- **Roles and relations.** Use have-org-role-92 for a person or office in an organization, and have-rel-role-92 for kin, colleague, sister station and the like.
  - X 之父 → (X :ARG1-of (have-rel-role-92 :ARG2 child :ARG3 (父))).
  - 该台 的 股东 → (股东 :ARG2-of (have-org-role-92 :ARG1 台)).
  - 姊妹台 → identity-91 :ARG2 (姊妹台 :possessor X).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
  - Never use :ARG0-of on these rolesets.
- **Pronouns and demonstratives:** 该台 → (台 :mod 该) or the token 该台. 之 / 它 → (thing :refer-person 3rd :refer-number singular). 他们 → person 3rd plural. Do not write `电视台 :refer-person 3rd`.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs (创办-01 under 申请 has no ARG0 unless one is written).
- **Adverbs and modal words written in the sentence become `:mod` concepts:** 亦, 也, 又, 都, 仍, 已, 曾, 遂, 再次, 重新, 再度, 一直, 分别, 主要, 重点, 全面, 还, 将, 要, 必须, 可, 可能.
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
  - A dated event: `(document-creation-time :before DATE)` plus `(DATE :contained EVENT)` or `(DATE :overlap EVENT)`.
  - Present states and general facts → `(document-creation-time :overlap X)`.
  - Order clauses in the same sentence with :overlap / :after / :before, one parent per event.
- **Coreference: chain each repeated mention of the document's recurring entities (the topic organization, other named companies, the commission, places) and events (申请 … 获批 申请) to its previous mention.**
  - In a long document about one company this gives about 50–60 links. The gold also linked 该台 to the named station, and wrote `:subset-of` from each of two deals to 两项 交易.
  - Never coref inside one sentence, never coref a node to itself, never coref a name node, and do not chain generic common nouns (节目, 牌照, 移民).
- **Reported speech:** the content of 称 / 表示 / 认为 / 指出 goes under :ARG1. 根据 / 据 X → `:ARG1-of (have-source-91 :ARG2 X)` on the reported clause. Do not make 根据 or 说 the root.
- More named-entity types used by the gold: 维基 新闻 (a news outlet) → `newspaper`, not company. Holidays (圣诞, 元旦) → `festival` with a name.
- **Prices.** X 定价 N 美元 / 价格 为 N 美元, said of a product → (X :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant N :unit (美元)))) on the product node. Do not make a separate and-clause with 定价-01 or identity-91.
- Material adjectives (银质, 铜质, 金质, 木制) → `:material`: (硬币 :material (银质)), not :mod.
- **Coref in short documents:** the gold linked only 1–4 pairs in each 8–12-sentence document. Link only the clearly same individual or named entity (the person interviewed, the product, the coin) once or twice. Do not chain a generic noun repeated in every sentence (彩礼, 头盔, 政府). Do not link different events (推出 / 发布), an entity to an event, or two nodes in the same sentence.

## Edits so far (most recent last)

- applied modify: both runs wrote · and quote marks as name tokens; product names were split into noun + mod
- applied add: 维基 新闻 was company in both runs, newspaper in two golds; holidays were left as plain nouns
- applied modify: the runs made the part (正面) the argument via exist-91 or :part-of; the gold kept the object and put the part under :place
- applied add: both runs made the price a separate clause; the gold attached have-value-91 to the item in two sentences
- applied modify: the gold used :example without 等 in two documents; include-91 with an 等 op was marked wrong
- applied modify: the runs left out the 时 / 来 localizer nodes that the gold keeps
- applied add: the gold used :material; both runs wrote :mod
- applied modify: the gold split 这种 / 多种; the runs kept one concept and lost the classifier
- applied modify: the gold kept 导致-01 as the predicate, and PropBank has 导致-01 (ARG0 cause, ARG1 result)
- applied add: the runs produced 14–28 links where the gold had 1–4, including cross-type and in-sentence links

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
        :part-of (s1c / county
            :name (s1n1 / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country-region
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1e / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1u / 上午) :time (s1h / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2w / 位于-01
        :ARG0 (s2z / 震中)
        :ARG1 (s2b / and
            :op1 (s2l / 北纬 :quant 23.77 :unit (s2d / 度))
            :op2 (s2l2 / 东经 :quant 121.66 :unit (s2d2 / 度)))
        :aspect state)
    :op2 (s2r / 达到-01
        :ARG0 (s2m / 震级
            :mod (s2li / 里氏)
            :possessor (s2e / 地震))
        :ARG1 (s2s / seismic-quantity :quant 7.2 :scale (s2ml / ML))
        :aspect state)
    :op3 (s2i / identity-91
        :ARG1 (s2sd / 深度 :possessor (s2y / 震源))
        :ARG2 (s2q / distance-quantity :quant 15.5 :unit (s2k / 千米))
        :aspect state)
    :op4 (s2o / 观测-01
        :ARG1 (s2c / and
            :op1 (s2n / 烈度 :quant 6 :mod (s2g / 强)
                :ARG1-of (s2hd / have-degree-91 :ARG2 (s2da / 大) :ARG3 (s2zu / 最)))
            :op2 (s2n2 / 烈度 :quant 8 :unit (s2du / 度)
                :part-of (s2bi / 表
                    :mod (s2lt / 烈度)
                    :possessor (s2mp / person :name (s2n4 / name :op1 "麦加利")))))
        :place (s2v / human-settlement
            :name (s2n5 / name :op1 "和平" :op2 "村")
            :part-of (s2x / human-settlement
                :name (s2n6 / name :op1 "秀林" :op2 "乡")
                :part-of (s2cu / county
                    :name (s2n7 / name :op1 "花莲" :op2 "县"))))
        :aspect performance)
    :ARG1-of (s2hs / have-source-91
        :ARG2 (s2ds / 资料
            :mod (s2ob / 观测)
            :possessor (s2ag / government-organization
                :name (s2n3 / name :op1 "中央" :op2 "气象署")))))

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3z / 则)
        :mod (s3j / 级 :mod (s3g / 国家)))
    :place (s3t / 台 :mod (s3q / 全))
    :mod (s3gg / 共)
    :mod (s3fb / 分别)
    :temporal (s3qi / 期间 :op1 (s3e / 地震))
    :temporal (s3a / and
        :op1 (s3t1 / date-entity :dayperiod (s3u / 上午) :time (s3h1 / h07m58s18))
        :op2 (s3t2 / date-entity :time (s3h2 / h07m58s24)))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4d / 地震 :mod (s4gy / 该))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01 :ARG0 (s4p / person :quant 17) :aspect performance)
            :op2 (s4r / 受伤-01 :ARG0 (s4p2 / person :quant 1155) :aspect performance)
            :op3 (s4n / 留置-01 :ARG1 (s4p3 / person :quant 37) :aspect performance)
            :op4 (s4m / 失联-00 :ARG0 (s4p4 / person :quant 2) :aspect performance))
        :place (s4t / 台 :mod (s4q / 全))
        :temporal (s4j / 截至
            :op1 (s4dt / date-entity :year 2024 :month 4 :day 13 :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4x / and
        :op1 (s4x1 / 倒塌-01
            :ARG0 (s4hs / 房屋 :quant (s4du / 多) :unit (s4dn / 栋))
            :aspect performance)
        :op2 (s4x2 / 半倒-00 :ARG0 s4hs :aspect performance))
    :op3 (s4v / 损毁-01
        :ARG1 (s4i / 基建
            :ARG2-of (s4in / include-91
                :ARG1 (s4e / and
                    :op1 (s4o1 / 道路)
                    :op2 (s4o2 / 桥梁)
                    :op3 (s4o3 / 流水线 :mod (s4wz / 维生))
                    :op4 (s4o4 / 学校)
                    :op5 (s4o5 / 等))))
        :extent (s4ex / 程度 :ARG0-of (s4sm / 同-01 :polarity - :aspect state))
        :aspect performance)
    :op4 (s4h2 / have-degree-91
        :ARG1 (s4ze / 灾情
            :place (s4dg / 东部 :part-of (s4tw / country-region :name (s4n1 / name :op1 "台湾"))))
        :ARG2 (s4sz / 严重-01 :aspect state)
        :ARG3 (s4zw / 最为)
        :mod (s4yo / 又)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5h / have-cause-91
        :ARG1 (s5t / 停驶-00
            :ARG0 (s5b / and
                :op1 (s5n / 北回线 :mod (s5tt / 台铁))
                :op2 (s5g / 高铁)
                :op3 (s5s2 / 系统 :mod (s5jy / 捷运) :quant (s5ge / 各)))
            :mod (s5yd / 一度)
            :manner (s5qm / 全面)
            :aspect performance)
        :ARG2 (s5s / 适逢-01
            :ARG0 (s5f / 发生-01 :ARG0 (s5e / 地震) :aspect performance)
            :ARG1 (s5r / 时段 :mod (s5gf / 高峰 :mod (s5tx / 通勤)))
            :aspect state))
    :op2 (s5q / 启动-01
        :ARG0 (s5y / 业者 :mod (s5kk / 客运) :quant (s5du / 多) :unit (s5jj / 家))
        :ARG1 (s5j / 接驳-00 :mod (s5ls / 临时) :aspect process)
        :purpose (s5z / 疏运-00 :ARG1 (s5rc / 人潮 :mod (s5tx2 / 通勤)) :aspect process)
        :temporal (s5hx / 后续)
        :aspect performance)
    :mod (s5lw / 另外))

# ::snt 6
# sentence level graph:
(s6c / have-cause-91
    :ARG1 (s6f / 封闭-01
        :ARG1 (s6a / and
            :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
            :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
            :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
        :mod (s6j / 均)
        :aspect state)
    :ARG2 (s6y / 影响-01
        :ARG0 (s6e / 地震)
        :ARG1 s6a
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7d / 地震
            :quant 7
            :unit (s7c / 次)
            :mod (s7g / 规模
                :ARG0-of (s7r / 达到-01
                    :ARG1 (s7m / 以上 :op1 7.0)
                    :aspect state)))
        :ARG1 (s7t / country-region :name (s7n1 / name :op1 "台湾"))
        :mod (s7gg / 共)
        :temporal (s7p / 间
            :op1 (s7q / temporal-quantity :quant 50 :unit (s7y / 年) :mod (s7pa / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e / 地震
            :mod (s7zj / 最近)
            :quant (s7o / 一)
            :unit (s7c2 / 次)
            :mod (s7z / 震级 :mod (s7ab / 以上 :op1 7.0)))
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7yr / date-entity :year 2006))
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
            :ARG1-of (s9o2 / have-org-role-92
                :ARG2 (s9pp / political-party :name (s9n2 / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9l / 立法委员
                    :place (s9c / county :name (s9n3 / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9q / 状况 :mod (s9zq / 灾情) :possessor (s9x / 自家))
        :ARG2 (s9f / product :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9dt / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-00
        :ARG1 (s9w / 物品 :part-of (s9wu / 屋))
        :place (s9y / 地 :quant (s9yi / 一))
        :aspect state)
    :op3 (s9o / 外宿-00
        :ARG0 s9p
        :companion (s9wf / individual-person
            :name (s9n5 / name :op1 "徐榛蔚")
            :ARG1-of (s9rr / have-rel-role-92 :ARG2 s9p :ARG3 (s9ro / 妻子))
            :ARG1-of (s9og / have-org-role-92 :ARG2 s9c :ARG3 (s9xz / 县长)))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10p / 批评-01
        :ARG0 (s10w / 网友 :mod (s10d / 大批))
        :ARG1 (s10c / and
            :op1 (s10s / 收礼-00
                :ARG0 (s10f / individual-person :name (s10n / name :op1 "傅崐萁"))
                :extent (s10r / 手软-00 :aspect state)
                :aspect habitual)
            :op2 (s10i / identity-91
                :ARG1 (s10th / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s10m / 民脂民膏)
                :mod (s10du / 都)
                :aspect state)
            :op3 (s10e / 等))
        :temporal (s10h / 后
            :op1 (s10v / 发布-01 :ARG1 (s10vi / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-00
        :ARG0 s10f
        :ARG1 s10vi
        :temporal (s10sy / 随后)
        :aspect performance)
    :op3 (s10b / 表示-01
        :ARG0 s10f
        :ARG1 (s10q / and
            :op1 (s10x / have-condition-91
                :ARG1 (s10xe / 息灾-00 :mod (s10cn / 才能) :aspect process)
                :ARG2 (s10sf / 惜福-00
                    :ARG0 (s10wo / person :refer-person 1st :refer-number plural)
                    :mod (s10yy / 要)
                    :temporal (s10za / 以来 :op1 (s10zg / 自古))
                    :mod (s10dz / 大灾大难)
                    :aspect process))
            :op2 (s10hy / 祸延-00
                :ARG0 (s10zo / 造-00 :ARG1 (s10ky / 口业 :mod (s10rh / 任何)) :aspect process)
                :ARG1 (s10zs / 子孙)
                :mod (s10du2 / 都)
                :mod (s10hu / 会)
                :aspect process))
        :temporal (s10sj / 时
            :op1 (s10j / 接受-01
                :ARG0 s10f
                :ARG1 (s10fa / 访问-01 :ARG0 (s10me / 媒体) :aspect performance)
                :temporal (s10dt / date-entity :day 6)
                :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG2-of (s11i / include-91
            :ARG1 (s11b / and
                :op1 (s11p / individual-person
                    :name (s11n / name :op1 "张维倩")
                    :ARG1-of (s11og / have-org-role-92
                        :ARG2 (s11d / 党团
                            :mod (s11dp / political-party :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党"))
                            :part-of (s11cc / 议会 :mod (s11ci / city :name (s11n3 / name :op1 "新北" :op2 "市"))))
                        :ARG3 (s11z / 总召)))
                :op2 (s11e / 等))))
    :ARG1 (s11c / 捐出-01
        :ARG0 (s11r / 每人)
        :ARG1 (s11s / 薪资
            :quant 2000
            :unit (s11y / 元)
            :mod (s11g / 共 :op1 (s11q / monetary-quantity :quant 5.6 :unit (s11w / 万元))))
        :aspect process)
    :temporal (s11dt / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 称-02
        :ARG0 (s12w / individual-person
            :name (s12n1 / name :op1 "王如意")
            :ARG1-of (s12og / have-org-role-92
                :ARG2 (s12o / 办公室
                    :mod (s12gh / 国会)
                    :possessor (s12z / individual-person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12og2 / have-org-role-92
                            :ARG2 (s12dd / political-party :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 立法委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12g / 金额 :mod (s12mq / monetary-quantity :quant 5.6 :unit (s12wy / 万元)))
            :degree (s12tt / 太)
            :aspect state)
        :manner (s12d / 对比-01
            :ARG0 s12w
            :ARG1 (s12j / and
                :op1 s12g
                :op2 (s12dn / 捐-01
                    :ARG0 (s12zy / 职员
                        :mod (s12qt / 全体)
                        :part-of (s12hy / 议会 :mod (s12jm / county :name (s12n4 / name :op1 "金门" :op2 "县"))))
                    :ARG1 (s12sd / 所得 :mod (s12xz / 薪资) :quant (s12yr / 一) :unit (s12ri / 日))
                    :aspect performance)
                :op3 (s12dg / 等))
            :aspect performance)
        :aspect performance)
    :op2 (s12q / 质疑-01
        :ARG0 (s12pu / 公众)
        :ARG1 (s12m / identity-91
            :ARG1 (s12f / 发言 :possessor s12w)
            :ARG2 (s12e / 勒索 :mod (s12dm / 道德))
            :aspect state)
        :mod (s12gu / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op3 (s12ci / 引用-01
        :ARG0 (s12n / 网民)
        :ARG1 (s12y / 言论
            :possessor (s12k / individual-person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12og3 / have-org-role-92 :ARG2 s12dd :ARG3 (s12zx / 主席)))
            :temporal (s12rn / 任内
                :op1 (s12ts / have-org-role-92 :ARG1 s12k :ARG3 (s12sz / 台北市长)))
            :mod (s12gw / 过往))
        :purpose (s12p / 批评-01
            :ARG0 s12n
            :ARG1 (s12qq / and
                :op1 (s12t / 讨厌-01
                    :ARG0 s12k
                    :degree (s12zu / 最)
                    :ARG1 (s12hc / have-condition-91
                        :ARG1 (s12ju / 捐-01
                            :ARG0 (s12x / person)
                            :ARG1 (s12sx / 薪水 :quant (s12ge / 一) :unit (s12yg / 个月))
                            :mod (s12yj / 要)
                            :aspect habitual)
                        :ARG2 (s12yu / 遇到-01
                            :ARG1 (s12zn / 灾难 :example (s12dz / 地震))
                            :aspect performance))
                    :aspect state)
                :op2 (s12g2 / 贪污-01
                    :polarity -
                    :ARG0 (s12me / person :refer-person 1st :refer-number singular)
                    :mod (s12yo / 又)
                    :aspect performance)
                :op3 (s12hv / have-91
                    :polarity -
                    :ARG1 s12me
                    :ARG2 (s12qn / 钱 :quant (s12nm / 那么多))
                    :mod (s12zm / 怎么)
                    :aspect state))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13p / individual-person
        :name (s13n / name :op1 "张启楷")
        :mod (s13bz / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13d / 捐-01
                :ARG0 (s13r / 人 :mod (s13mg / 每个))
                :ARG1 (s13m / 多少)
                :aspect habitual)
            :ARG2 (s13x / 心意 :quant (s13yi / 一) :unit (s13fn / 份))
            :mod (s13du / 都)
            :temporal (s13j / 节骨眼 :mod (s13jz / 救灾) :mod (s13zh / 这))
            :aspect state)
        :op2 (s13e / exist-91
            :polarity -
            :ARG2 (s13q / 问题 :mod (s13m2 / 多少))
            :aspect state)
        :op3 (s13y / 一心-00
            :ARG0 (s13t / person
                :mod (s13tw / country-region :name (s13n2 / name :op1 "台湾"))
                :refer-person 1st
                :refer-number plural
                :mod (s13dj / 大家))
            :mod (s13bg / 不管 :op1 (s13an / and :op1 (s13wz / 物质) :op2 (s13js / 精神)))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1e :contained s1f)
               (s1f :overlap s2w)
               (s2w :overlap s2r)
               (s2r :overlap s2i)
               (s2i :overlap s2o)
               (s1e :contained s3t1)
               (s1e :contained s3t2)
               (s3t1 :overlap s3f)
               (document-creation-time :before s4dt)
               (s4dt :contained s4c)
               (s4c :overlap s4l)
               (s4l :overlap s4r)
               (s4r :overlap s4n)
               (s4n :overlap s4m)
               (s4m :overlap s4x1)
               (s4x1 :overlap s4x2)
               (s4x2 :overlap s4v)
               (s4v :overlap s4sz)
               (s1f :overlap s5f)
               (s5f :overlap s5s)
               (s5s :overlap s5t)
               (s5t :after s5q)
               (s5q :overlap s5j)
               (s5j :overlap s5z)
               (s1f :after s6y)
               (s6y :after s6f)
               (document-creation-time :before s7f)
               (s7f :overlap s7r)
               (document-creation-time :before s7yr)
               (s7yr :overlap s7i)
               (document-creation-time :before s9dt)
               (s9dt :contained s9t)
               (s9t :after s9s)
               (s9s :overlap s9o)
               (s9t :overlap s10v)
               (s10v :after s10p)
               (s10p :after s10y)
               (document-creation-time :before s10dt)
               (s10y :after s10j)
               (s10j :overlap s10b)
               (s10b :overlap s10sf)
               (s10sf :overlap s10xe)
               (s10xe :overlap s10hy)
               (s10hy :overlap s10zo)
               (document-creation-time :before s11dt)
               (s11dt :contained s11a)
               (s11a :after s11c)
               (document-creation-time :before s12c)
               (s12c :overlap s12d)
               (s12d :overlap s12dn)
               (s12c :after s12q)
               (s12q :after s12ci)
               (s12ci :overlap s12p)
               (document-creation-time :before s12t)
               (s12t :overlap s12ju)
               (s12ju :overlap s12yu)
               (s12t :overlap s12g2)
               (s12g2 :overlap s12hv)
               (document-creation-time :before s13c)
               (s13c :overlap s13d)
               (s13d :overlap s13e)
               (s13e :overlap s13y))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2w)
            (author :full-affirmative s2r)
            (author :full-affirmative s2i)
            (author :full-affirmative s2o)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s4l)
            (author :full-affirmative s4r)
            (author :full-affirmative s4n)
            (author :full-affirmative s4m)
            (author :full-affirmative s4x1)
            (author :full-affirmative s4x2)
            (author :full-affirmative s4v)
            (author :full-negative s4sm)
            (author :full-affirmative s4sz)
            (author :full-affirmative s5f)
            (author :full-affirmative s5s)
            (author :full-affirmative s5t)
            (author :full-affirmative s5q)
            (author :full-affirmative s5j)
            (author :full-affirmative s5z)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7r)
            (author :full-affirmative s7i)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9o)
            (author :full-affirmative s10p)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10i)
            (author :full-affirmative s10v)
            (author :full-affirmative s10y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10j)
            (author :full-affirmative s10fa)
            (author :full-affirmative s10xe)
            (author :full-affirmative s10sf)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10zo)
            (author :full-affirmative s11a)
            (author :full-affirmative s11c)
            (author :full-affirmative s12c)
            (author :full-affirmative s12l)
            (author :full-affirmative s12d)
            (author :full-affirmative s12dn)
            (author :full-affirmative s12q)
            (author :full-affirmative s12m)
            (author :full-affirmative s12ci)
            (author :full-affirmative s12p)
            (author :full-affirmative s12t)
            (author :full-affirmative s12ju)
            (author :full-affirmative s12yu)
            (author :full-negative s12g2)
            (author :full-negative s12hv)
            (author :full-affirmative s13c)
            (author :full-affirmative s13d)
            (author :full-affirmative s13i)
            (author :full-negative s13e)
            (author :full-affirmative s13y))
    :coref ((s1d :same-entity s2e)
            (s2e :same-entity s3e)
            (s3e :same-entity s4d)
            (s4d :same-entity s5e)
            (s5e :same-entity s6e)
            (s1f :same-event s5f)
            (s1c :same-entity s2cu)
            (s2cu :same-entity s9c)
            (s1t :same-entity s4tw)
            (s4tw :same-entity s7t)
            (s7t :same-entity s13tw)
            (s9p :same-entity s10f)
            (s9t :same-event s10v)
            (s12z :same-entity s13p)
            (s11q :same-entity s12mq)
            (s12c :same-event s12f)
            (s12k :same-entity s12me)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1d / 地震
        :mod (s1n / 逆冲))
    :ARG1 (s1j / 近海
        :part-of (s1c / county
            :name (s1n2 / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country-region
                :name (s1n3 / name :op1 "台湾"))))
    :temporal (s1e / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod (s1u / 上午)
        :time (h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2w / 位于-01
        :ARG0 (s2z / 震中)
        :ARG1 (s2b / and
            :op1 (s2l1 / 北纬
                :quant 23.77
                :unit (s2u1 / 度))
            :op2 (s2l2 / 东经
                :quant 121.66
                :unit (s2u2 / 度)))
        :aspect state)
    :op2 (s2d / 达到-01
        :ARG0 (s2m / 震级
            :mod (s2li / 里氏)
            :possessor (s2e / 地震))
        :ARG1 (s2s / seismic-quantity
            :quant 7.2
            :scale (s2ml / ML))
        :aspect state)
    :op3 (s2i / identity-91
        :ARG1 (s2dp / 深度
            :part-of (s2y / 震源))
        :ARG2 (s2q / distance-quantity
            :quant 15.5
            :unit (s2u3 / 千米))
        :aspect state)
    :op4 (s2o / 观测-01
        :ARG1 (s2an / and
            :op1 (s2i1 / 烈度
                :quant (s2n6 / 6强)
                :mod (s2zd / 最大)
                :part-of (s2f / 分级
                    :mod (s2eq2 / 地震)
                    :part-of (s2cwa / government-organization
                        :name (s2n5 / name :op1 "中央" :op2 "气象署"))))
            :op2 (s2i2 / 烈度
                :quant 8
                :part-of (s2tb / 表
                    :mod (s2mj / 地震)
                    :mod (s2mk / 烈度)
                    :possessor (s2mc / thing
                        :name (s2n7 / name :op1 "麦加利")))
                :ARG1-of (s2id / identity-91
                    :ARG2 (s2r / 度
                        :quant (s2v8 / VIII)))))
        :place (s2v / human-settlement
            :name (s2n8 / name :op1 "和平" :op2 "村")
            :part-of (s2x / human-settlement
                :name (s2n9 / name :op1 "秀林" :op2 "乡")
                :part-of (s2c / county
                    :name (s2n10 / name :op1 "花莲" :op2 "县"))))
        :mod (s2al / 并)
        :aspect performance)
    :ARG1-of (s2h / have-source-91
        :ARG2 (s2da / 资料
            :mod (s2ob / 观测)
            :possessor s2cwa)))

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3a / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3j / 级
            :mod (s3g / 国家))
        :ARG1-of (s3i / identity-91
            :ARG2 (s3an / and
                :op1 (s3d / date-entity
                    :dayperiod (s3dp / 上午)
                    :time (h07m58s18))
                :op2 (s3d2 / date-entity
                    :time (h07m58s24)))))
    :place (s3t / 台
        :mod (s3q / 全))
    :mod (s3c / 共)
    :temporal (s3p / 期间
        :op1 (s3e / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4m / 该)
            :unit (s4cl / 次))
        :ARG1 (s4b / and
            :op1 (s4d1 / 罹难-01
                :ARG0 (s4p1 / person
                    :quant 17
                    :unit (s4u1 / 人))
                :aspect performance)
            :op2 (s4d2 / 受伤-01
                :ARG0 (s4p2 / person
                    :quant 1155
                    :unit (s4u2 / 人))
                :aspect performance)
            :op3 (s4d3 / 留置-00
                :ARG1 (s4p3 / person
                    :quant 37
                    :unit (s4u3 / 人))
                :aspect state)
            :op4 (s4d4 / 失联-00
                :ARG0 (s4p4 / person
                    :quant 2
                    :unit (s4u4 / 人))
                :aspect state))
        :place (s4t / 台
            :mod (s4q / 全))
        :temporal (s4j / 截至
            :op1 (s4dt / date-entity
                :year 2024
                :month 4
                :day 13
                :time (h11m45)))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4f1 / 倒塌-01
            :ARG0 (s4h1 / 房屋
                :quant (s4n1 / 多)
                :unit (s4u5 / 栋))
            :aspect performance)
        :op2 (s4f2 / 半倒-00
            :ARG0 s4h1
            :aspect performance))
    :op3 (s4s / 损毁-01
        :ARG1 (s4i / 基建
            :ARG2-of (s4in / include-91
                :ARG1 (s4l / and
                    :op1 (s4r / 道路 :quant (s4n2 / 许多))
                    :op2 (s4br / 桥梁)
                    :op3 (s4li / 流水线 :mod (s4wz / 维生))
                    :op4 (s4sc / 学校)
                    :op5 (s4de / 等))))
        :extent (s4g / 程度
            :ARG0-of (s4sm / 同-01
                :polarity -
                :aspect state))
        :aspect performance)
    :op4 (s4h / have-degree-91
        :ARG1 (s4z / 灾情
            :possessor (s4ea / 东部
                :part-of (s4tw / country-region
                    :name (s4n3 / name :op1 "台湾")))
            :mod (s4qz / 其中))
        :ARG2 (s4y / 严重-01
            :ARG0 s4z
            :aspect state)
        :ARG3 (s4zu / 最为)))

# ::snt 5
# sentence level graph:
(s5h / have-cause-91
    :ARG1 (s5a / and
        :op1 (s5t / 停驶-00
            :ARG0 (s5b / and
                :op1 (s5l1 / railway-line
                    :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
                :op2 (s5l2 / railway-line
                    :name (s5n2 / name :op1 "高铁"))
                :op3 (s5l3 / 系统
                    :mod (s5mj / 捷运)
                    :mod (s5g / 各)))
            :mod (s5yd / 一度)
            :mod (s5qm / 全面)
            :aspect performance)
        :op2 (s5s / 启动-01
            :ARG0 (s5y / 业者
                :quant (s5n3 / 多)
                :unit (s5u / 家)
                :mod (s5ky / 客运))
            :ARG1 (s5j / 接驳-00
                :mod (s5ls / 临时)
                :purpose (s5sy / 疏运-00
                    :ARG1 (s5r / 人潮
                        :mod (s5tg / 通勤))
                    :aspect process))
            :temporal (s5hx / 后续)
            :aspect performance))
    :ARG2 (s5k / 适逢-01
        :ARG0 (s5f / 发生-01
            :ARG0 (s5e / 地震)
            :aspect performance)
        :ARG1 (s5sd / 时段
            :mod (s5gf / 高峰
                :mod (s5tx / 通勤)))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6h / have-cause-91
    :ARG1 (s6f / 封闭-01
        :ARG1 (s6a / and
            :op1 (s6r1 / road
                :name (s6n1 / name :op1 "中横公路"))
            :op2 (s6r2 / road
                :name (s6n2 / name :op1 "苏花公路"))
            :op3 (s6r3 / road
                :name (s6n3 / name :op1 "苏花改")))
        :mod (s6j / 均)
        :aspect state)
    :ARG2 (s6y / 影响-01
        :ARG0 (s6e / 地震)
        :ARG1 s6a
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7d / 地震
            :quant 7
            :unit (s7u / 次)
            :ARG0-of (s7g / 达到-01
                :ARG1 (s7s / seismic-quantity
                    :quant 7.0
                    :mod (s7yy / 以上))
                :aspect state)
            :mod (s7gm / 规模))
        :ARG1 (s7t / country-region
            :name (s7n / name :op1 "台湾"))
        :mod (s7c / 共)
        :temporal (s7j / 间
            :op1 (s7q / temporal-quantity
                :quant 50
                :unit (s7y / 年)
                :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7d2 / 地震
            :ord (s7o / ordinal-entity
                :value (s7zj / 最近)
                :unit (s7u2 / 次))
            :mod (s7zl / 震级
                :quant (s7ab / 以上
                    :op1 7.0)))
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7dt / date-entity :year 2006))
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
                :ARG2 (s9pa / political-party
                    :name (s9n2 / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9lw / 立法委员))
            :ARG1-of (s9o2 / have-org-role-92
                :ARG2 (s9co / county
                    :name (s9n3 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9lw2 / 委员)))
        :ARG1 (s9z / 状况
            :mod (s9zq / 灾情)
            :possessor (s9zj / 自家))
        :ARG2 (s9fb / product
            :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9e / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9s / 散落-00
        :ARG1 (s9wp / 物品
            :place (s9w / 屋))
        :place (s9d / 地
            :quant (s9y / 一))
        :aspect state)
    :op3 (s9w2 / 外宿-00
        :ARG0 (s9c / and
            :op1 (s9h / 他
                :refer-person 3rd
                :refer-number singular)
            :op2 (s9q / individual-person
                :name (s9n5 / name :op1 "徐榛蔚")
                :ARG1-of (s9r / have-rel-role-92
                    :ARG2 s9p
                    :ARG3 (s9qz / 妻子))
                :ARG1-of (s9o3 / have-org-role-92
                    :ARG2 (s9co2 / county
                        :name (s9n6 / name :op1 "花莲" :op2 "县"))
                    :ARG3 (s9xz / 县长))))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10b / 批评-02
        :ARG0 (s10w / 网友
            :mod (s10dp / 大批))
        :ARG1 (s10p / individual-person
            :name (s10n / name :op1 "傅崐萁"))
        :ARG2 (s10a / and
            :op1 (s10s / 收-01
                :ARG1 (s10l / 礼)
                :extent (s10r / 软-01
                    :ARG0 (s10h / 手)
                    :aspect state)
                :aspect habitual)
            :op2 (s10i / identity-91
                :ARG1 (s10t / thing)
                :ARG2 (s10m / 民脂民膏)
                :mod (s10d / 都)
                :aspect state))
        :temporal (s10hh / 后
            :op1 (s10f / 发布-01
                :ARG1 (s10v / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-00
        :ARG0 s10p
        :ARG1 (s10v2 / 视频)
        :temporal (s10sh / 随后)
        :aspect performance)
    :op3 (s10x / 表示-01
        :ARG0 s10p
        :ARG1 (s10q / and
            :op1 (s10xf / 惜福-00
                :ARG0 (s10wm / person
                    :refer-person 1st
                    :refer-number plural)
                :mod (s10yao / 要)
                :purpose (s10xz / 息灾-00
                    :mod (s10cn / 才能)
                    :aspect process)
                :temporal (s10zg / 自古以来
                    :mod (s10dz / 灾难
                        :mod (s10da / 大)))
                :aspect process)
            :op2 (s10hy / 祸延-00
                :ARG0 (s10zk / 造-01
                    :ARG1 (s10kk / 口业
                        :mod (s10rh / 任何))
                    :aspect process)
                :ARG1 (s10zs / 子孙)
                :mod (s10du / 都)
                :mod (s10hi / 会)
                :aspect process))
        :ARG2 (s10me / 媒体)
        :temporal (s10sj / 接受-01
            :ARG0 s10p
            :ARG1 (s10fw / 访问-01
                :ARG0 s10me
                :aspect performance)
            :temporal (s10e / date-entity :day 6)
            :aspect performance)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11y / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG2-of (s11in / include-91
            :ARG1 (s11a / and
                :op1 (s11p / individual-person
                    :name (s11n / name :op1 "张维倩")
                    :ARG1-of (s11o / have-org-role-92
                        :ARG2 (s11dt / 党团
                            :part-of (s11pa / political-party
                                :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党")
                                :part-of (s11cc / government-organization
                                    :name (s11n3 / name :op1 "新北市" :op2 "议会"))))
                        :ARG3 (s11zz / 总召)))
                :op2 (s11de / 等))))
    :ARG1 (s11j / 捐-01
        :ARG0 s11y
        :ARG1 (s11s / 薪资
            :quant 2000
            :unit (s11yu / 元)
            :mod (s11mr / 每人))
        :ARG1-of (s11g / have-quant-91
            :ARG2 (s11mq / monetary-quantity
                :quant 5.6
                :unit (s11wy / 万元))
            :mod (s11gg / 共))
        :aspect performance)
    :temporal (s11e / date-entity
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
                :ARG2 (s12of / 国会办公室
                    :possessor (s12z / individual-person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12o2 / have-org-role-92
                            :ARG2 (s12pa / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 立法委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12je / 金额
                :possessor (s12mq / monetary-quantity
                    :quant 5.6
                    :unit (s12wy / 万元)))
            :degree (s12tai / 太)
            :mod (s12zd / 真的)
            :aspect state)
        :manner (s12d / 对比-00
            :ARG0 s12w
            :ARG2 (s12j / 捐-01
                :ARG0 (s12zy / 职员
                    :mod (s12qt / 全体)
                    :part-of (s12yh / government-organization
                        :name (s12n4 / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12sx / 薪资所得
                    :mod (s12yr / 一日))
                :aspect habitual)
            :aspect performance)
        :aspect performance)
    :op2 (s12q / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12i / identity-91
            :ARG1 (s12fy / 发言
                :possessor s12w)
            :ARG2 (s12ls / 勒索
                :mod (s12dd / 道德))
            :aspect state)
        :degree (s12gs / 广受)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op3 (s12p / 批评-02
        :ARG0 (s12wm / 网民
            :mod (s12gy / 更有))
        :ARG1 s12w
        :ARG2 (s12cn / and
            :op1 (s12td / 讨厌-01
                :ARG0 (s12kw / individual-person
                    :name (s12n5 / name :op1 "柯文哲")
                    :ARG1-of (s12o3 / have-org-role-92
                        :ARG2 s12pa
                        :ARG3 (s12zx / 主席)))
                :ARG1 (s12ju / 捐-01
                    :ARG1 (s12xs / 薪水
                        :quant (s12yg / 一)
                        :unit (s12gy2 / 个月))
                    :ARG1-of (s12hc / have-condition-91
                        :ARG2 (s12yd / 遇到-01
                            :ARG1 (s12zn / 灾难
                                :ARG2-of (s12in / include-91
                                    :ARG1 (s12an / and
                                        :op1 (s12dz / 地震)
                                        :op2 (s12de / 等))))
                            :aspect performance))
                    :aspect habitual)
                :mod (s12zui / 最)
                :aspect state)
            :op2 (s12wt / 贪污-00
                :ARG0 (s12wo / person
                    :refer-person 1st
                    :refer-number singular)
                :polarity -
                :mod (s12yo / 又)
                :aspect state)
            :op3 (s12hv / have-91
                :ARG1 s12wo
                :ARG2 (s12qi / 钱
                    :quant (s12nm / 那么多))
                :manner (s12zm / 怎么)
                :mode interrogative
                :aspect state)
            :quote s12yl)
        :manner (s12yy / 引用-01
            :ARG0 s12wm
            :ARG1 (s12yl / 言论
                :possessor s12kw
                :temporal (s12rn / 任内
                    :op1 (s12tb / 台北市长)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person
        :name (s13n / name :op1 "张启楷")
        :mod (s13br / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13r / 人
                    :mod (s13mg / 每个))
                :ARG1 (s13dd / umr-unknown)
                :aspect habitual)
            :ARG2 (s13xy / 心意
                :quant (s13yy / 一)
                :unit (s13f / 份))
            :mod (s13du / 都)
            :temporal (s13jg / 节骨眼
                :mod (s13jz / 救灾)
                :mod (s13zg / 这))
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13wt / 问题
                :topic (s13ds / 多少))
            :polarity -
            :aspect state)
        :op3 (s13y / 一心-00
            :ARG0 (s13tw / 人
                :mod (s13tg / 台湾)
                :mod (s13dj / 大家)
                :refer-person 1st
                :refer-number plural)
            :concession (s13bg / and
                :op1 (s13wz / 物质)
                :op2 (s13js / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1e :contained s1f)
               (document-creation-time :before s2o)
               (document-creation-time :overlap s2w)
               (document-creation-time :overlap s2d)
               (document-creation-time :overlap s2i)
               (s1f :overlap s2w)
               (document-creation-time :before s3dp)
               (s3d :contained s3f)
               (document-creation-time :before s3d)
               (document-creation-time :before s3d2)
               (document-creation-time :before s4dt)
               (s4dt :contained s4c)
               (s4c :overlap s4d1)
               (s4c :overlap s4d2)
               (s4c :overlap s4d3)
               (s4c :overlap s4d4)
               (document-creation-time :before s4f1)
               (document-creation-time :before s4f2)
               (document-creation-time :before s4s)
               (document-creation-time :overlap s4y)
               (document-creation-time :before s5f)
               (s5f :overlap s5k)
               (s5k :overlap s5t)
               (s5t :before s5s)
               (s5s :overlap s5sy)
               (document-creation-time :before s6y)
               (s6y :before s6f)
               (document-creation-time :before s7f)
               (document-creation-time :before s7q)
               (s7q :contained s7f)
               (document-creation-time :before s7s)
               (document-creation-time :overlap s7i)
               (document-creation-time :before s9e)
               (s9e :contained s9t)
               (s9t :overlap s9s)
               (s9t :overlap s9w2)
               (document-creation-time :before s10b)
               (s10f :before s10b)
               (s10b :before s10y)
               (s10y :before s10x)
               (s10e :contained s10x)
               (s10x :overlap s10sj)
               (document-creation-time :before s10e)
               (document-creation-time :before s10s)
               (document-creation-time :overlap s10i)
               (document-creation-time :before s11e)
               (s11e :contained s11x)
               (s11x :before s11j)
               (document-creation-time :before s12c)
               (s12c :overlap s12d)
               (s12c :before s12q)
               (s12q :before s12p)
               (s12p :overlap s12yy)
               (document-creation-time :before s12j)
               (document-creation-time :overlap s12td)
               (document-creation-time :before s13c)
               (s13c :overlap s13i)
               (document-creation-time :overlap s13e))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2o)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d1)
            (author :full-affirmative s4d2)
            (author :full-affirmative s4d3)
            (author :full-affirmative s4d4)
            (author :full-affirmative s4f1)
            (author :full-affirmative s4f2)
            (author :full-affirmative s4s)
            (author :full-negative s4sm)
            (author :full-affirmative s4y)
            (author :full-affirmative s5t)
            (author :full-affirmative s5s)
            (author :full-affirmative s5sy)
            (author :full-affirmative s5f)
            (author :full-affirmative s5k)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7g)
            (author :full-affirmative s7i)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9w2)
            (author :full-affirmative s10b)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10i)
            (author :full-affirmative s10f)
            (author :full-affirmative s10y)
            (author :full-affirmative s10x)
            (author :full-affirmative s10sj)
            (author :full-affirmative s10fw)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10zk)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s12c)
            (author :full-affirmative s12l)
            (author :full-affirmative s12d)
            (author :full-affirmative s12j)
            (author :full-affirmative s12q)
            (author :full-affirmative s12i)
            (author :full-affirmative s12p)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12td)
            (author :full-affirmative s12ju)
            (author :full-affirmative s12yd)
            (author :full-negative s12wt)
            (author :full-affirmative s12hv)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-negative s13e)
            (author :full-affirmative s13y))
    :coref ((s1d :same-entity s2e)
            (s1d :same-entity s3e)
            (s1d :same-entity s4e)
            (s1d :same-entity s5e)
            (s1d :same-entity s6e)
            (s1c :same-entity s2c)
            (s2c :same-entity s9co)
            (s9co :same-entity s9co2)
            (s1t :same-entity s4tw)
            (s4tw :same-entity s7t)
            (s2cwa :same-entity s2cwa)
            (s9p :same-entity s10p)
            (s9z :same-entity s10fw)
            (s11j :same-entity s12j)
            (s11mq :same-entity s12mq)
            (s12z :same-entity s13z)
            (s9pa :same-entity s12pa)
            (s10v :same-entity s10v2)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 显示-01; 显示-01 :ARG0 资料; 观测 :possessor government-organization; 显示-01 :ARG1 and; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度 ... (45 more)
  you have, the gold does not: and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state; 震级 :possessor 地震 ... (40 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 警报 :mod 级; 级; 级 :mod 国家; 国家; 发布-01 :place 台; 台; 台 :mod 全; 全; 发布-01 :mod 共; 共; 发布-01 :mod 分别; 分别; 发布-01 :temporal and; date-entity :dayperiod 上午 ... (5 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 人; 人 :quant 17; 受伤-01 :ARG1 人; 人; 人 :quant 1155; 留置-01 :ARG1 人; 人; 人 :quant 37 ... (30 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 罹难-01 :ARG0 person; person; person :quant 17; 受伤-01 :ARG0 person; person; person :quant 1155; 留置-01 :ARG1 person; person; person :quant 37; and :op4 失联-00; 失联-00 ... (46 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; 系统 :mod 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 业者 :quant 多家 ... (19 more)
  you have, the gold does not: and :op1 have-cause-91; have-cause-91; have-cause-91 :ARG1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op1 北回线; 北回线; 北回线 :mod 台铁; 台铁; 系统 :quant 各; 停驶-00 :mod 一度; 停驶-00 :manner 全面; 停驶-00 :aspect performance; have-cause-91 :ARG2 适逢-01 ... (18 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :cause 影响-01; 封闭-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 封闭-01; 封闭-01 :aspect state; have-cause-91 :ARG2 影响-01; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (6 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :mod 规模; 规模; 达到-01 :ARG0 规模; 达到-01; 达到-01 :ARG1 以上; 以上 :op1 7.0; 达到-01 :aspect state; 发生-01 :ARG1 country-region; country-region; country-region :name name; 发生-01 :mod 共; 共 ... (16 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法 ... (30 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG3 立法委员; 立法委员; 立法委员 :place county; name :op2 "县"; 贴-01 :ARG1 状况; 状况 :possessor 自家 ... (31 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; consecutive :op2 移除-01 ... (40 more)
  you have, the gold does not: and :op1 批评-01; 网友 :mod 大批; 大批; and :op1 收礼-00; 收礼-00; 收礼-00 :ARG0 individual-person; 收礼-00 :extent 手软-00; 手软-00; 手软-00 :aspect state; 收礼-00 :aspect habitual; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular ... (41 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; name ... (5 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 党团; 党团 :mod political-party; 议会 :part 党团 ... (15 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization ... (75 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name; have-org-role-92 :ARG3 立法委员 ... (92 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意 ... (10 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :aspect habitual; identity-91 :ARG2 心意; 心意 :quant 一 ... (29 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)) ... (60 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (发生-01(s1) :overlap 位于-01(s2)); (位于-01(s2) :overlap 达到-01(s2)); (达到-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-entity 地震(s2)); (county(s1) :same-entity county(s2)); (date-entity(s1) :contained date-entity(s3)); (date-entity(s1) :contained date-entity(s3)); (date-entity(s3) :overlap 发布-01(s3)); (地震(s2) :same-entity 地震(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (留置-01(s4) :overlap 失联-00(s4)); (失联-00(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 半倒-00(s4)); (半倒-00(s4) :overlap 损毁-01(s4)); (损毁-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 严重-01(s4)); (地震(s3) :same-entity 地震(s4)) ... (75 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :ARG1 近海; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time None; None
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 显示-01; 显示-01 :ARG0 资料; 观测 :possessor government-organization; 显示-01 :ARG1 and; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度 ... (44 more)
  you have, the gold does not: and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state; 震级 :possessor 地震 ... (47 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 警报 :mod 级; 级; 级 :mod 国家; 国家; identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :dayperiod 上午; 上午; date-entity :time None; None; date-entity :time None; None; 发布-01 :place 台 ... (5 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 人 :quant 17; 受伤-01 :ARG1 人; 人 :quant 1155; and :op3 留置-01; 留置-01; 留置-01 :ARG1 人; 人 :quant 37; 留置-01 :aspect performance ... (30 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :unit 次; 次; 罹难-01 :ARG0 person; person; person :quant 17; person :unit 人; 受伤-01 :ARG0 person; person; person :quant 1155; person :unit 人; and :op3 留置-00 ... (59 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op2 高铁; 高铁; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01 ... (14 more)
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 and; and :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; 停驶-00 :mod 一度; 停驶-00 :mod 全面; 停驶-00 :aspect performance; 业者 :quant 多 ... (15 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :cause 影响-01; 封闭-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 封闭-01; 封闭-01 :aspect state; have-cause-91 :ARG2 影响-01; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; 地震 :mod 最近; 地震 :quant 1 ... (5 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG0 地震; 达到-01; 达到-01 :ARG1 seismic-quantity; seismic-quantity :mod 以上; 达到-01 :aspect state; 地震 :mod 规模; 规模; 发生-01 :ARG1 country-region; country-region; country-region :name name; 发生-01 :mod 共; 共 ... (17 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and :op1 贴出-01; 贴出-01; 贴出-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state ... (29 more)
  you have, the gold does not: and :op1 贴-01; 贴-01; 贴-01 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG3 立法委员; 立法委员; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县" ... (44 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软 ... (46 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :mod 大批; 大批; 批评-02 :ARG1 individual-person; 批评-02 :ARG2 and; and :op1 收-01; 收-01; 收-01 :ARG1 礼; 礼; 收-01 :extent 软-01; 软-01; 软-01 :ARG0 手 ... (45 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city ... (10 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 党团; political-party :part 党团; government-organization :part political-party ... (21 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization ... (80 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 国会办公室; 国会办公室; 国会办公室 :possessor individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name; have-org-role-92 :ARG3 立法委员; 立法委员; have-org-role-92 :ARG3 主任 ... (87 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼 ... (15 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 umr-unknown; umr-unknown; 捐-01 :aspect habitual ... (29 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)) ... (69 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (document-creation-time :before 观测-01(s2)); (document-creation-time :overlap 位于-01(s2)); (document-creation-time :overlap 达到-01(s2)); (document-creation-time :overlap identity-91(s2)); (发生-01(s1) :overlap 位于-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-entity 地震(s2)); (county(s1) :same-entity county(s2)); (government-organization(s2) :same-entity government-organization(s2)); (document-creation-time :before 上午(s3)); (date-entity(s3) :contained 发布-01(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before date-entity(s3)); (地震(s1) :same-entity 地震(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-00(s4)); (造成-01(s4) :overlap 失联-00(s4)); (document-creation-time :before 倒塌-01(s4)); (document-creation-time :before 半倒-00(s4)); (document-creation-time :before 损毁-01(s4)); (document-creation-time :overlap 严重-01(s4)) ... (80 more)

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
            :mod (s1j / 教宗
                :mod (s1k / 天主教)))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1d / 结合
                :possessor (s1e / 伴侣
                    :mod (s1f / 同性)))
            :mod (s1g / 可以)
            :aspect process)
        :aspect performance)
    :op2 (s1h / 认为-01
        :ARG0 s1p
        :ARG1 (s1i / 受到-01
            :polarity -
            :mod (s1l / 应)
            :ARG1 (s1m / 考究
                :mod (s1o / 道德))
            :temporal (s1q / 时
                :op1 (s1r / 获得-01
                    :ARG1 (s1t / and
                        :op1 (s1u / 恩典)
                        :op2 (s1v / 慈爱)
                        :possessor (s1w / 上帝))
                    :aspect process))
            :aspect process)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 重申-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2c / identity-91
            :ARG1 (s2d / 婚姻)
            :ARG2 (s2e / 之间
                :op1 (s2f / and
                    :op1 (s2g / 男 :quant (s2h / 一))
                    :op2 (s2i / 女 :quant (s2j / 一))))
            :mod (s2k / 只能)
            :aspect state)
        :mod (s2l / 不过)
        :aspect performance)
    :op2 (s2m / 进行-01
        :polarity -
        :mod (s2o / 应)
        :ARG1 (s2q / 仪式
            :mod (s2r / 祝福))
        :temporal (s2s / 同时
            :op1 (s2t / 结合
                :mod (s2u / 民事)))
        :aspect process)
    :op3 (s2v / 出现-01
        :polarity -
        :mod (s2w / 亦)
        :mod (s2x / 可)
        :ARG1 (s2y / and
            :op1 (s2z / 服饰)
            :op2 (s2z2 / 手势)
            :possessor (s2z3 / 婚礼))
        :aspect process))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :mod (s3j / 教宗))
        :ARG1 (s3c / 允许-01
            :ARG1 (s3d / 神父)
            :ARG2 (s3e / 祝福-01
                :ARG0 s3d
                :ARG1 (s3f / 伴侣
                    :mod (s3g / 同性))
                :condition (s3h / 情况
                    :mod (s3i / 某些))
                :aspect process)
            :mod (s3k / 将)
            :aspect process)
        :aspect performance)
    :op2 (s3l / 具有-01
        :ARG0 (s3m / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s3o / 意义
            :mod (s3q / 重要))
        :affectee (s3r / 社区
            :mod (s3s / 同性恋)
            :part-of (s3t / religious-organization
                :name (s3u / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4p / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4c / 允许-01
            :ARG1 (s4d / 神父)
            :ARG2 (s4e / 祝福-01
                :ARG0 s4d
                :ARG1 (s4f / and
                    :op1 (s4g / 伴侣
                        :mod (s4h / 同性))
                    :op2 (s4i / 伴侣
                        :mod (s4j / 传统
                            :polarity -)))
                :aspect process)
            :mod (s4k / 可以)
            :aspect process)
        :ARG2 (s4l / and
            :op1 (s4m / 成为-01
                :polarity -
                :mod (s4o / 应)
                :ARG0 (s4q / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s4r / 一部分
                    :possessor (s4s / 仪式
                        :mod (s4t / 教堂)
                        :mod (s4u / 正式)))
                :aspect process)
            :op2 (s4v / 联系-01
                :polarity -
                :mod (s4w / 也)
                :mod (s4x / 应)
                :ARG0 s4q
                :ARG1 (s4y / or
                    :op1 (s4z / 结合
                        :mod (s4z2 / 民事))
                    :op2 (s4z3 / 婚礼))
                :aspect process)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 批准-01
    :ARG0 (s5p / individual-person
        :name (s5n / name :op1 "方济各")
        :mod (s5j / 教宗))
    :temporal (s5d / date-entity :month 12 :day 18)
    :ARG1 (s5f / 文件
        :quant 1
        :unit (s5g / 份)
        :ARG1-of (s5h / 发布-01
            :ARG0 (s5i / country
                :name (s5k / name :op1 "梵蒂冈"))
            :aspect performance)
        :ARG0-of (s5l / 宣布-01
            :ARG1 (s5m / and
                :op1 (s5o / 变化
                    :mod (s5q / 这))
                :op2 (s5r / and
                    :op1 (s5s / 阻止-01
                        :polarity -
                        :mod (s5t / 应该)
                        :ARG0 (s5u / person
                            :refer-number plural)
                        :ARG1 (s5v / 接触-01
                            :ARG0 (s5w / and
                                :op1 (s5x / 教会)
                                :op2 (s5y / 人
                                    :ARG0-of (s5z / 寻求-01
                                        :ARG1 (s5z2 / 帮助-01
                                            :ARG0 (s5z3 / 上帝))
                                        :instrument (s5z4 / 祝福
                                            :mod (s5z5 / 简单))
                                        :mod (s5z6 / 可能)
                                        :condition (s5z7 / 情况
                                            :mod (s5z8 / 各种))
                                        :aspect process))))
                        :aspect process)
                    :op2 (s5z9 / 禁止-01
                        :polarity -
                        :mod s5t
                        :ARG0 s5u
                        :ARG1 s5v
                        :aspect process)))
            :aspect performance))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6p / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :mod (s6d / 应该)
            :ARG0 (s6e / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s6f / 标志
                :topic (s6g / and
                    :op1 (s6h / 欢迎-01
                        :ARG0 (s6i / 上帝)
                        :ARG1 (s6j / 人
                            :mod (s6k / 所有))
                        :aspect state)
                    :op2 (s6l / 接纳-01
                        :ARG0 (s6m / 天主)
                        :ARG1 (s6o / 人
                            :mod (s6q / 所有))
                        :aspect state)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6r / 指出-01
        :ARG0 (s6s / 文件
            :mod (s6t / 该))
        :ARG1 (s6u / 做出-01
            :ARG0 (s6v / 神父)
            :ARG1 (s6w / 决定)
            :mod (s6x / 必须)
            :manner (s6y / 基础
                :mod (s6z / 逐案))
            :aspect process)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7p / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :mod (s7c / 仍然)
        :ARG1 (s7d / 婚姻)
        :ARG2 (s7e / 之间
            :op1 (s7f / and
                :op1 (s7g / 男 :quant (s7h / 一))
                :op2 (s7i / 女 :quant (s7j / 一))))
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG2-of (s8b / have-org-role-92
            :ARG1 (s8c / 部
                :mod (s8d / 教义))
            :ARG3 (s8e / 部长))
        :ARG1-of (s8f / identity-91
            :ARG2 (s8g / 主教
                :mod (s8h / 总)))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8j / individual-person
                :name (s8k / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8l / 坚定-01
        :ARG1 (s8m / 声明
            :mod (s8o / 新))
        :mod (s8q / 仍然)
        :topic (s8r / 教义
            :mod (s8s / 传统)
            :topic (s8t / 婚姻)
            :possessor (s8u / 教会))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :polarity -
    :mod (s9b / 应该)
    :ARG1-of (s9c / have-source-91
        :ARG2 (s9d / 声明
            :mod (s9e / 这份)))
    :ARG1 (s9f / 人
        :mod (s9g / 那些)
        :ARG0-of (s9h / 接受-01
            :ARG1 (s9i / 祝福)
            :aspect process))
    :ARG2 (s9j / 达到-01
        :ARG0 s9f
        :ARG1 (s9k / and
            :op1 (s9l / 完美
                :mod (s9m / 道德))
            :op2 (s9o / 分析
                :mod (s9q / 彻底)
                :mod (s9r / 道德)))
        :temporal (s9s / 事先)
        :aspect process)
    :aspect process)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10p / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10b / have-cause-91
        :ARG1 (s10c / 祝福-01
            :polarity -
            :mod (s10e / 能)
            :ARG0 (s10f / 神父)
            :ARG1 (s10g / 婚姻
                :mod (s10h / 同性))
            :aspect process)
        :ARG2 (s10i / 祝福-01
            :polarity -
            :mod (s10j / 能)
            :ARG0 (s10k / 上帝)
            :ARG1 (s10l / 罪恶)
            :aspect process))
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
    :op3 (s11o / 请求-01
        :ARG1 (s11q / 上帝)
        :ARG2 (s11r / 表示-01
            :ARG0 s11q
            :ARG1 (s11s / 仁慈)
            :ARG2 (s11t / or
                :op1 (s11u / 人
                    :ARG1-of (s11v / 祝福-01
                        :aspect process))
                :op2 (s11w / 人民)))
        :aspect habitual)
    :op4 (s11x / but-91
        :ARG1 (s11y / 改变-01
            :polarity -
            :ARG0 (s11z / 天主教堂)
            :ARG1 (s11z2 / 立场
                :mod (s11z3 / 基本)
                :possessor s11z)
            :aspect performance)
        :ARG2 (s11z4 / 表明-01
            :ARG0 (s11z5 / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s11z6 / 缓和-01
                :ARG1 (s11z7 / 立场
                    :possessor (s11z8 / 天主教堂)
                    :topic (s11z9 / 问题
                        :mod (s11za / 这个)))
                :extent (s11zb / 一定)
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12c / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12e / 试图-01
        :ARG0 (s12f / person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s12g / 吸引-01
            :ARG1 (s12h / 群体
                :mod (s12i / 少数
                    :mod (s12j / 性)))
            :purpose (s12k / 进入-01
                :ARG1 s12h
                :ARG2 (s12l / 教会))
            :manner (s12m / 改变-01
                :ARG1 (s12o / 教义
                    :mod (s12q / 某些)
                    :mod (s12r / 道德))
                :aspect process)
            :aspect process)
        :mod (s12s / 一直)
        :aspect endeavor))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :mod (s13b / 例如)
    :ARG1 (s13c / 教导-01
        :ARG0 (s13d / 教会)
        :ARG2 (s13e / identity-91
            :polarity -
            :ARG1 (s13f / and
                :op1 (s13g / 者
                    :mod (s13h / 同性恋))
                :op2 (s13i / 吸引
                    :mod (s13j / 同性)))
            :ARG2 (s13k / 罪)
            :aspect state)
        :aspect habitual)
    :ARG2 (s13l / identity-91
        :ARG1 (s13m / 行为
            :mod (s13o / 性)
            :mod (s13q / 同性))
        :ARG2 (s13r / 罪)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1h)
               (s1b :after s1c)
               (s1h :overlap s1i)
               (document-creation-time :before s2b)
               (s2b :overlap s2c)
               (s2c :overlap s2m)
               (s2m :overlap s2v)
               (document-creation-time :before s3b)
               (s3b :after s3c)
               (s3c :after s3e)
               (document-creation-time :overlap s3l)
               (document-creation-time :before s4a)
               (s4a :after s4c)
               (s4c :after s4e)
               (s4a :overlap s4m)
               (s4m :overlap s4v)
               (document-creation-time :before s5d)
               (s5d :contained s5a)
               (s5a :after s5h)
               (s5a :overlap s5l)
               (s5l :overlap s5s)
               (s5s :overlap s5z9)
               (document-creation-time :before s6b)
               (s6b :overlap s6c)
               (s6b :after s6r)
               (s6r :after s6u)
               (document-creation-time :before s7a)
               (s7a :overlap s7b)
               (document-creation-time :before s8a)
               (s8a :overlap s8l)
               (document-creation-time :before s9a)
               (s9a :after s9j)
               (document-creation-time :before s10d)
               (s10d :contained s10a)
               (s10a :overlap s10b)
               (s10b :overlap s10c)
               (s10c :overlap s10i)
               (document-creation-time :overlap s11b)
               (s11b :overlap s11k)
               (s11k :overlap s11o)
               (s11o :overlap s11r)
               (document-creation-time :before s11x)
               (s11x :overlap s11y)
               (s11x :after s11z4)
               (s11z4 :after s11z6)
               (document-creation-time :before s12d)
               (s12d :contained s12b)
               (document-creation-time :overlap s12e)
               (s12e :after s12g)
               (s12g :after s12m)
               (document-creation-time :overlap s13a)
               (s13a :overlap s13c)
               (s13c :overlap s13e)
               (s13a :overlap s13l))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :neutral-affirmative s1c)
            (author :full-affirmative s1h)
            (author :full-negative s1i)
            (author :full-affirmative s1r)
            (author :full-affirmative s2b)
            (author :full-affirmative s2c)
            (author :full-negative s2m)
            (author :full-negative s2v)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3e)
            (author :full-affirmative s3l)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s4c)
            (author :neutral-affirmative s4e)
            (author :full-negative s4m)
            (author :full-negative s4v)
            (author :full-affirmative s5a)
            (author :full-affirmative s5h)
            (author :full-affirmative s5l)
            (author :full-negative s5s)
            (author :full-negative s5z9)
            (author :neutral-affirmative s5z)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6h)
            (author :full-affirmative s6l)
            (author :full-affirmative s6r)
            (author :full-affirmative s6u)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8l)
            (author :full-negative s9a)
            (author :full-negative s9j)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-negative s10c)
            (author :full-negative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11o)
            (author :full-affirmative s11r)
            (author :full-affirmative s11v)
            (author :full-negative s11y)
            (author :full-affirmative s11z4)
            (author :full-affirmative s11z6)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12g)
            (author :full-affirmative s12m)
            (author :full-affirmative s13c)
            (author :full-negative s13e)
            (author :full-affirmative s13l))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4p :same-entity s5i)
            (s5i :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s10p)
            (s5f :same-entity s6s)
            (s11j :same-entity s11z)
            (s11z :same-entity s11z8)
            (s1b :same-event s5a)
            (s4e :same-event s3e)
            (s2d :same-entity s7d)
            (s1s :same-entity s3d)
            (s3d :same-entity s4d)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 批准-01
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "方济各")
        :ARG1-of (s1h / have-org-role-92
            :ARG3 (s1j / 教宗
                :mod (s1t / 天主教))))
    :ARG1 (s1b / 祝福-01
        :ARG0 (s1s / 神父)
        :ARG1 (s1u / 结合-01
            :ARG0 (s1q / 伴侣
                :mod (s1m / 同性)))
        :mod (s1k / 可以)
        :aspect process)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2r / 重申-01
    :ARG0 (s2f / individual-person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2a / and
        :op1 (s2i / identity-91
            :ARG1 (s2h / 婚姻)
            :ARG2 (s2b / 之间
                :op1 (s2a2 / and
                    :op1 (s2m / 男 :quant 1)
                    :op2 (s2w / 女 :quant 1)))
            :mod (s2o / 只能)
            :aspect state)
        :op2 (s2j / 进行-01
            :polarity -
            :ARG1 (s2z / 仪式
                :mod (s2zz / 祝福))
            :temporal (s2t / 同时
                :op1 (s2c / 结合-01
                    :mod (s2mm / 民事)))
            :mod (s2y / 应)
            :aspect process)
        :op3 (s2e / 出现-01
            :polarity -
            :ARG1 (s2a3 / and
                :op1 (s2d / 服饰
                    :possessor (s2l / 婚礼))
                :op2 (s2g / 手势))
            :mod (s2k / 亦)
            :mod (s2kk / 不可)
            :aspect process))
    :mod (s2u / 不过)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-92
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3z / 祝福-01
                :ARG0 s3s
                :ARG1 (s3q / 伴侣
                    :mod (s3m / 同性))
                :aspect process)
            :condition (s3c / 情况
                :mod (s3o / 某些))
            :mod (s3w / 将)
            :aspect process)
        :aspect performance)
    :op2 (s3v / 具有-01
        :ARG0 (s3t / thing :refer-person 3rd :refer-number singular)
        :ARG1 (s3i / 意义
            :mod (s3g / 重要))
        :affectee (s3k / 社区
            :mod (s3l / 同性恋)
            :part-of (s3r / 天主教会
                :mod (s3rr / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4b / 表示-01
    :ARG0 (s4v / government-organization
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4a / and
        :op1 (s4c / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4d / 祝福-01
                :ARG0 s4s
                :ARG1 (s4e / and
                    :op1 (s4q / 伴侣
                        :mod (s4m / 同性))
                    :op2 (s4q2 / 伴侣
                        :mod (s4u / 传统 :polarity -)))
                :aspect process)
            :condition (s4f / 情况
                :mod (s4g / 某些))
            :mod (s4k / 可以)
            :aspect process)
        :op2 (s4x / but-91
            :ARG1 s4c
            :ARG2 (s4y / and
                :op1 (s4h / 成为-01
                    :polarity -
                    :ARG0 (s4t / thing :refer-person 3rd :refer-number singular)
                    :ARG1 (s4i / 一部分
                        :possessor (s4j / 仪式
                            :mod (s4l / 教堂)
                            :mod (s4o / 正式)))
                    :mod (s4p / 应)
                    :aspect state)
                :op2 (s4z / 联系-01
                    :polarity -
                    :ARG1 s4t
                    :ARG2 (s4w / or
                        :op1 (s4r / 结合-01
                            :mod (s4rr / 民事))
                        :op2 (s4hh / 婚礼))
                    :mod (s4pp / 应)
                    :mod (s4yy / 也)
                    :aspect process))))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 批准-01
    :ARG0 (s5p / individual-person
        :name (s5n / name :op1 "方济各")
        :ARG1-of (s5h / have-org-role-92
            :ARG3 (s5j / 教宗)))
    :ARG1 (s5d / 文件
        :quant 1
        :unit (s5u / 份)
        :ARG1-of (s5f / 发布-01
            :ARG0 (s5v / government-organization
                :name (s5vn / name :op1 "梵蒂冈"))
            :aspect performance))
    :temporal (s5t / date-entity :month 12 :day 18)
    :ARG1-of (s5c / consecutive
        :op1 (s5x / 宣布-01
            :ARG0 s5p
            :ARG1 (s5b / 变化
                :mod (s5z / 这))
            :ARG1 (s5q / 阻止-01
                :polarity -
                :ARG1 (s5i / or
                    :op1 (s5y / 阻止-01)
                    :op2 (s5w / 禁止-01))
                :mod (s5m / 应该)
                :aspect process)
            :aspect performance))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / 表示-01
    :ARG0 (s6v / government-organization
        :name (s6n / name :op1 "梵蒂冈"))
    :ARG1 (s6x / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6t / thing :refer-person 3rd :refer-number singular)
            :ARG1 (s6d / 标志
                :possessor (s6a / and
                    :op1 (s6e / 欢迎-01
                        :ARG0 (s6g / 上帝)
                        :ARG1 (s6p / 人 :mod (s6s / 所有)))
                    :op2 (s6f / 接纳-01
                        :ARG0 (s6h / 天主)
                        :ARG1 (s6p2 / 人 :mod (s6s2 / 所有)))))
            :mod (s6m / 应该)
            :aspect state)
        :ARG2 (s6i / 指出-01
            :ARG0 (s6w / 文件 :mod (s6y / 该))
            :ARG1 (s6j / 做出-01
                :ARG0 (s6k / 神父)
                :ARG1 (s6l / 决定)
                :manner (s6o / 基础
                    :mod (s6q / 逐案))
                :mod (s6r / 必须)
                :aspect process)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7v / government-organization
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7s / 视-01
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7b2 / 之间
            :op1 (s7a / and
                :op1 (s7x / 男 :quant 1)
                :op2 (s7y / 女 :quant 1)))
        :mod (s7r / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-92
            :ARG2 (s8o / 教义部)
            :ARG3 (s8j / 部长))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8z / 总主教))
        :ARG1-of (s8k / identity-91
            :ARG2 (s8q / individual-person
                :name (s8qn / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8f / 坚定-01
        :ARG0 (s8s / 声明 :mod (s8t / 新))
        :topic (s8d / 教义
            :mod (s8c / 传统)
            :topic (s8m / 婚姻)
            :possessor (s8e / 教会))
        :mod (s8r / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 要求-01
    :polarity -
    :ARG1 (s9a / 达到-01
        :ARG0 (s9p / 人
            :ARG0-of (s9j / 接受-01
                :ARG1 (s9k / 祝福)))
        :ARG1 (s9b / and
            :op1 (s9c / 完美
                :mod (s9d / 道德))
            :op2 (s9e / 分析
                :mod (s9f / 道德)
                :mod (s9g / 彻底)))
        :temporal (s9t / 事先)
        :aspect process)
    :mod (s9m / 应该)
    :ARG1-of (s9s / have-source-91
        :ARG2 (s9x / 声明 :mod (s9y / 这份)))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10v / government-organization
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10h / have-cause-91
        :ARG1 (s10s / 祝福-01
            :polarity -
            :ARG0 (s10p / 神父)
            :ARG1 (s10m / 婚姻 :mod (s10g / 同性))
            :mod (s10c / 不能)
            :aspect process)
        :ARG2 (s10t / 祝福-01
            :polarity -
            :ARG0 (s10u / 上帝)
            :ARG1 (s10z / 罪恶)
            :mod (s10w / 不能)
            :aspect process))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11b / 祝福)
        :ARG2 (s11c / 仪式
            :mod (s11d / 礼拜)
            :mod (s11e / or
                :op1 (s11f / 祈祷)
                :op2 (s11g / 祈求))
            :ARG1-of (s11h / 执行-01
                :ARG0 (s11j / 神父)
                :aspect habitual)
            :ARG0-of (s11k / 请求-01
                :ARG1 (s11l / 表示-01
                    :ARG0 (s11m / 上帝)
                    :ARG1 (s11n / 仁慈)
                    :ARG2 (s11o / or
                        :op1 (s11p / 人 :ARG1-of (s11q / 祝福-01))
                        :op2 (s11r / 人民)))))
        :place (s11t / 天主教堂)
        :aspect state)
    :op2 (s11x / but-91
        :ARG1 (s11y / 改变-01
            :polarity -
            :ARG0 (s11z / 天主教堂)
            :ARG1 (s11aa / 立场 :mod (s11ab / 基本))
            :aspect performance)
        :ARG2 (s11ac / 表明-01
            :ARG0 (s11ad / thing :refer-person 3rd :refer-number singular)
            :ARG1 (s11ae / 有-01
                :ARG0 (s11af / 立场
                    :possessor (s11ag / 天主教堂)
                    :topic (s11ah / 问题 :mod (s11ai / 这个)))
                :ARG1 (s11aj / 缓和-01
                    :mod (s11ak / 一定))
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG1 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG2 (s12j / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 (s12h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s12x / 吸引-01
            :ARG0 s12h
            :ARG1 (s12q / 群体 :mod (s12r / 少数) :mod (s12s / 性))
            :ARG2 (s12e / 教会)
            :instrument (s12c / 改变-01
                :ARG0 s12h
                :ARG1 (s12g / 教义 :mod (s12k / 道德) :mod (s12m / 某些))
                :aspect process)
            :aspect process)
        :mod (s12y / 一直)
        :aspect endeavor))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG2 (s13a / but-91
        :ARG1 (s13b / 教导-01
            :ARG0 (s13c / 教会)
            :ARG1 (s13d / and
                :op1 (s13e / 同性恋者)
                :op2 (s13f / 吸引 :mod (s13g / 同性))
                :ARG1-of (s13i / identity-91
                    :polarity -
                    :ARG2 (s13j / 罪)))
            :aspect habitual)
        :ARG2 (s13k / identity-91
            :ARG1 (s13l / 性行为 :mod (s13m / 同性))
            :ARG2 s13j
            :mod (s13n / 却)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (document-creation-time :before s2r)
               (s2r :overlap s2j)
               (document-creation-time :before s3x)
               (s3x :overlap s3y)
               (document-creation-time :before s4b)
               (document-creation-time :before s5t)
               (s5t :contained s5a)
               (s5a :before s5x)
               (document-creation-time :before s6b)
               (document-creation-time :before s7b)
               (document-creation-time :before s8b)
               (document-creation-time :before s9r)
               (document-creation-time :before s10d)
               (s10d :contained s10b)
               (document-creation-time :overlap s11i)
               (document-creation-time :overlap s11x)
               (document-creation-time :before s12d)
               (s12d :contained s12b)
               (document-creation-time :overlap s12t)
               (document-creation-time :overlap s13b))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s2r)
            (author :full-affirmative s3x)
            (author :full-affirmative s4b)
            (author :full-affirmative s5a)
            (author :full-affirmative s5x)
            (author :full-affirmative s6b)
            (author :full-affirmative s7b)
            (author :full-affirmative s8b)
            (author :full-negative s9r)
            (author :full-affirmative s10b)
            (author :full-affirmative s11i)
            (author :full-negative s11y)
            (author :full-affirmative s11ac)
            (author :full-affirmative s12b)
            (author :full-affirmative s12t)
            (author :full-affirmative s13b)
            (author :full-affirmative s13k))
    :coref ((s1p :same-entity s2f)
            (s2f :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s1q :same-entity s3q)
            (s3q :same-entity s4q)
            (s1b :same-event s3z)
            (s3z :same-event s4d)))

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
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣 ... (9 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 教宗; 教宗 :mod 天主教; 祝福-01 :ARG1 结合; 结合; 结合 :possessor 伴侣; 祝福-01 :mod 可以; 可以; 祝福-01 :aspect process; 认为-01 :ARG0 individual-person; 受到-01 :mod 应; 应 ... (7 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; exist-91 :ARG2 婚姻; exist-91 :mod 只能; exist-91 :aspect state; contrast-91 :ARG2 and ... (9 more)
  you have, the gold does not: and :op1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; identity-91 :mod 只能; identity-91 :aspect state; 重申-01 :mod 不过; 不过; and :op2 进行-01; 进行-01 :mod 应 ... (11 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect process; 允许-01 :mod 将; 将; 允许-01 :aspect process; and :op2 具有-01; 具有-01 :ARG0 thing ... (9 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 情况; 情况 :mod 某些; 某些; 祝福-01 :aspect habitual; 允许-01 :aspect habitual ... (18 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect process; 允许-01 :mod 可以; 可以; 允许-01 :aspect process; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :polarity - ... (27 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; and :op2 宣布-01; 宣布-01 :ARG0 person; 变化 :quant 1; and :op3 implicit-predicate ... (33 more)
  you have, the gold does not: 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 教宗; 批准-01 :temporal date-entity; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 宣布-01 :ARG0 文件; and :op2 and; and :op1 阻止-01; 阻止-01; 阻止-01 :polarity -; 阻止-01 :mod 应该 ... (21 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; 人 :quant 所有; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :mod 应该; 应该; 成为-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 标志 :topic and; 人 :mod 所有; 欢迎-01 :aspect state; 人; 人 :mod 所有; 所有; 接纳-01 :aspect state ... (11 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 视-01 :mod 仍然; 视-01 :aspect state; 表示-01 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :mod 仍然; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (13 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG2 individual-person; have-org-role-92; have-org-role-92 :ARG1 部; 部; 部 :mod 教义; have-org-role-92 :ARG3 部长; identity-91 :ARG1 individual-person; identity-91 :ARG2 主教; 主教; 主教 :mod 总; 总 ... (11 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance; 要求-02 :place 声明; 要求-02 :aspect performance
  you have, the gold does not: 要求-02 :mod 应该; 应该; have-source-91 :ARG1 要求-02; have-source-91; have-source-91 :ARG2 声明; 接受-01 :aspect process; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 达到-01 :aspect process; 要求-02 :aspect process
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 祝福-01; 祝福-01 :mod 能; 能; 祝福-01 :aspect process; have-cause-91 :ARG2 祝福-01; 祝福-01 :mod 能; 能; 祝福-01 :aspect process; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; and :snt2 but-91; 改变-01 :ARG0 教堂; 教堂; 教堂 :mod 天主 ... (15 more)
  you have, the gold does not: 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place 天主教堂; 天主教堂; 执行-01 :aspect habitual; 祝福-01 :ARG1 人; 祝福-01 :aspect process; 请求-01 :aspect habitual; and :op4 but-91; 改变-01 :ARG0 天主教堂; 天主教堂; 立场 :possessor 天主教堂; 改变-01 :aspect performance ... (12 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person :name name; 当选-01 :time date-entity; 群体 :mod 性; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; person :refer-person 3rd; person :refer-number singular; 群体 :mod 少数; 少数 :mod 性; 吸引-01 :purpose 进入-01; 进入-01 :ARG1 群体; 进入-01 :ARG2 教会; 改变-01 :aspect process; 吸引-01 :aspect process; 试图-01 :mod 一直 ... (1 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; contrast-91 :ARG2 identity-91; identity-91 :ARG1 性行为; 性行为; 性行为 :mod 同性; 教导-01 :aspect state
  you have, the gold does not: but-91; but-91 :mod 例如; 例如; but-91 :ARG1 教导-01; 教导-01 :ARG2 identity-91; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :ARG1 行为; 行为; 行为 :mod 性; 性; 行为 :mod 同性
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :after 祝福-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-01(s2)); (进行-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :after 允许-01(s3)); (允许-01(s3) :after 祝福-01(s3)); (document-creation-time :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (document-creation-time :before 表示-01(s4)); (表示-01(s4) :after 允许-01(s4)) ... (106 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: and; and :op1 批准-01; 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 天主教; have-org-role-91 :ARG3 教宗; 结合-01 :ARG1 伴侣 ... (26 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 教宗 :mod 天主教; 结合-01 :ARG0 伴侣; 祝福-01 :mod 可以; 可以; 祝福-01 :aspect process
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一 ... (15 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只能; identity-91 :aspect state; and :op2 进行-01; 进行-01 :ARG1 仪式 ... (15 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会 :place 罗马; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect process; 允许-01 :condition 情况; 允许-01 :mod 将; 将 ... (8 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分 ... (13 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect process; 允许-01 :condition 情况; 允许-01 :mod 可以; 可以; 允许-01 :aspect process; but-91 :ARG1 允许-01 ... (29 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and; and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 发布-01 :ARG0 country; country; country :name name; 批准-02 :aspect performance ... (54 more)
  you have, the gold does not: 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 批准-01 :ARG1 文件; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; 发布-01 :aspect performance; 批准-01 :temporal date-entity; consecutive :ARG1 批准-01 ... (14 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 标志 :mod and; 人 :quant 所有; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01 ... (5 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 标志 :possessor and; 人 :mod 所有; 人; 人 :mod 所有 ... (14 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 视-01 :ARG0 country; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 表示-01 :aspect state
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 视-01 :ARG2 之间; 男 :quant 1; 女 :quant 1; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (14 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 教义部; 教义部; have-org-role-92 :ARG3 部长; identity-91 :ARG1 individual-person; identity-91 :ARG2 总主教; 总主教; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 individual-person ... (8 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02; 要求-02 :ARG1 人; 接受-01 :aspect performance; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; implicit-predicate :aspect performance ... (3 more)
  you have, the gold does not: 要求-01; 要求-01 :polarity -; 要求-01 :ARG1 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 达到-01 :aspect process; 要求-01 :mod 应该; 应该; have-source-91 :ARG1 要求-01; have-source-91; have-source-91 :ARG2 声明; 要求-01 :aspect process
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: 表示-01 :ARG0 country; country; country :name name; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "梵蒂冈"; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 祝福-01; 祝福-01 :mod 不能; 不能; 祝福-01 :aspect process; have-cause-91 :ARG2 祝福-01; 祝福-01 :mod 不能; 不能; 祝福-01 :aspect process ... (1 more)
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; and :op2 执行-01; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; 通常; and :op3 请求-01; 请求-01 :ARG0 s11x8; s11x8; 请求-01 :ARG1 上帝 ... (22 more)
  you have, the gold does not: 执行-01 :ARG1 仪式; 执行-01 :aspect habitual; 请求-01 :ARG0 仪式; 请求-01 :ARG1 表示-01; 祝福-01 :ARG1 人; identity-91 :place 天主教堂; 天主教堂; and :op2 but-91; 改变-01 :ARG0 天主教堂; 天主教堂; 改变-01 :aspect performance; 表明-01 :ARG0 thing; thing; thing :refer-person 3rd ... (11 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person :name name; 当选-01 :ARG1 教宗; 当选-01 :time date-entity; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG1 individual-person; individual-person; individual-person :name name; 当选-01 :ARG2 教宗; 当选-01 :temporal date-entity; person :refer-person 3rd; person :refer-number singular; 吸引-01 :ARG0 person; 群体 :mod 少数; 吸引-01 :ARG2 教会; 吸引-01 :instrument 改变-01; 改变-01 :ARG0 person; 改变-01 :aspect process; 吸引-01 :aspect process ... (2 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; 同性恋; contrast-91 :ARG2 identity-91; 罪; identity-91 :aspect state; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 and; and :op1 同性恋者; 同性恋者; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1)); (author :full-affirmative 获得-01(s1)); (author :full-affirmative 认为-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap 进行-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (伴侣(s1) :same-entity 伴侣(s3)); (祝福-01(s1) :same-event 祝福-01(s3)); (document-creation-time :before 表示-01(s4)); (root :modal author); (author :full-affirmative 表示-01(s4)); (神父(s3) :same-entity 神父(s4)); (伴侣(s3) :same-entity 伴侣(s4)); (祝福-01(s3) :same-event 祝福-01(s4)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :contained 批准-01(s5)); (批准-01(s5) :before 宣布-01(s5)); (root :modal author); (author :full-affirmative 批准-01(s5)); (author :full-affirmative 宣布-01(s5)); (individual-person(s3) :same-entity individual-person(s5)); (government-organization(s4) :same-entity government-organization(s5)) ... (36 more)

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
    :op1 (s1x / 袭击-01
        :ARG0 (s1h / 寒潮
            :mod (s1r / 罕见)
            :ARG1-of (s1d / 带来-01
                :ARG0 (s1t / 冬至
                    :mod (s1t2 / 当日))
                :aspect performance))
        :ARG1 (s1g / province
            :name (s1n / name :op1 "广东"))
        :aspect performance)
    :op2 (s1q / 至-00
        :ARG0 (s1c / 气温
            :place (s1i / city
                :name (s1n2 / name :op1 "广州" :op2 "市")))
        :ARG1 (s1u / temperature-quantity
            :quant 3.3
            :unit (s1e / 度))
        :manner (s1j / 急骤)
        :aspect performance)
    :op3 (s1p / 打破-01
        :ARG0 s1c
        :ARG1 (s1k / 纪录
            :temporal (s1m / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2f / 面对-01
        :ARG0 (s2s2 / 学校)
        :ARG1 (s2s / 学生
            :ARG0-of (s2r / 返校-01
                :temporal (s2fi / 首次)
                :place (s2e / 环境
                    :mod (s2h / 严寒))
                :aspect performance))
        :aspect state)
    :op2 (s2q / 强制-01
        :ARG0 (s2x / 学校
            :quant (s2y / 有))
        :ARG1 (s2t / 学生)
        :ARG2 (s2w / 穿-01
            :ARG0 s2t
            :ARG1 (s2u / 校服)
            :temporal (s2c / 寒潮)
            :aspect activity)
        :aspect performance)
    :op3 (s2i / 引发-01
        :ARG0 s2q
        :ARG1 (s2g / 关注-00
            :mod (s2k / 广泛)
            :aspect state)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3y / 迎来-01
    :ARG0 (s3d / 地
        :ARG2-of (s3i / include-91
            :ARG1 (s3a / and
                :op1 (s3g / province
                    :name (s3n / name :op1 "广东"))
                :op2 (s3c / city
                    :name (s3n2 / name :op1 "广州"))
                :op3 (s3e / 等))))
    :ARG1 (s3w / 温
        :ARG1-of (s3h / have-degree-91
            :ARG2 (s3l / 低)
            :ARG3 (s3z / 最))
        :temporal (s3t / 今年))
    :temporal (s3b / 带来-01
        :ARG0 (s3s / 积雪)
        :ARG1 (s3k / 寒潮
            :mod (s3m / 南方))
        :aspect performance)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4f / 面对-01
        :ARG0 s4d
        :ARG1 (s4s / 学生
            :ARG0-of (s4r / 返校-01
                :temporal (s4fi / 首次)
                :place (s4w / 天气
                    :mod (s4c / 寒冷))
                :aspect performance))
        :aspect state)
    :op2 (s4x / 发出-01
        :ARG0 (s4d / 部门
            :mod (s4e / 教育)
            :place (s4p / 地
                :quant (s4m / 多)))
        :ARG1 (s4t / 提醒-01
            :ARG0 s4d
            :aspect performance)
        :aspect performance)
    :op3 (s4q / 要求-02
        :ARG0 s4d
        :ARG1 (s4k / 学校)
        :ARG2 (s4g / 强迫-01
            :polarity -
            :mod (s4n / 能)
            :ARG0 s4k
            :ARG1 (s4s2 / 学生)
            :ARG2 (s4u / 穿-01
                :ARG0 s4s2
                :ARG1 (s4x2 / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op4 (s4z / 重视-01
        :ARG0 s4k
        :ARG1 (s4y / 安全
            :possessor (s4s3 / 学生))
        :aspect process))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5q / 强制-01
        :polarity -
        :ARG0 (s5x / 小学
            :quant (s5b / 部分))
        :ARG2 (s5w / 穿-01
            :ARG1 (s5u / 校服)
            :manner (s5o / 外))
        :aspect state)
    :op2 (s5p / 提供-01
        :ARG0 (s5s / 校
            :quant (s5y / 有))
        :ARG1 (s5v / 保暖服)
        :aspect state)
    :op3 (s5d / but-91
        :ARG1 s5q
        :ARG2 (s5t / 投诉-01
            :ARG0 (s5j / 家长
                :mod (s5z / 中学生))
            :ARG1 (s5f / 强制-01
                :ARG0 (s5c / 初中)
                :ARG1 (s5k / 外套)
                :ARG2 (s5e / 穿-01
                    :ARG1 (s5u2 / 校服)
                    :mod (s5r / 要)
                    :aspect process)
                :aspect state)
            :mod (s5m / 也)
            :aspect performance))
    :op4 (s5h / 保暖-01
        :polarity -
        :mod (s5n / 难)
        :ARG0 s5k
        :aspect state))

# ::snt 6
# sentence level graph:
(s6b / 表示-01
    :ARG0 (s6s / 学生
        :quant (s6y / 有)
        :ARG0-of (s6f / 发-01
            :ARG1 (s6v / 视频)
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6q / 要求-02
            :ARG0 (s6x / 学校)
            :ARG2 (s6w / 着-00
                :ARG1 (s6c / 校服
                    :mod (s6t / 外套))
                :manner (s6o / 外)
                :aspect process)
            :aspect performance)
        :op2 (s6h / 酷似-01
            :ARG0 (s6s2 / 学生
                :quant (s6m / 许多))
            :ARG1 (s6r / 人
                :mod (s6l / 轮胎))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7w / 温
    :place (s7i / city
        :name (s7n / name :op1 "广州"))
    :temporal (s7t / 冬至)
    :quant (s7r / value-interval
        :op1 (s7a / temperature-quantity
            :quant 3.3
            :unit (s7c / °C))
        :op2 (s7b / temperature-quantity
            :quant 12
            :unit (s7c2 / °C))))

# ::snt 8
# sentence level graph:
(s8q / 强调-01
    :ARG0 (s8e / 教育局
        :place (s8i / city
            :name (s8n / name :op1 "广州" :op2 "市")))
    :ARG1 (s8y / 要求-02
        :polarity -
        :mode imperative
        :manner (s8m / 强制)
        :ARG0 s8e
        :ARG1 (s8s / 学生)
        :ARG2 (s8w / 穿-01
            :ARG0 s8s
            :ARG1 (s8u / 校服)
            :manner (s8t / 统一)
            :purpose (s8r / 返校-01
                :ARG0 s8s
                :aspect process)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9h / 回应-01
    :ARG0 (s9e / 教育局
        :place (s9i / city
            :name (s9n / name :op1 "广州" :op2 "市")))
    :ARG2 (s9a / and
        :op1 (s9t / 提醒-01
            :ARG0 s9e
            :ARG1 (s9x / 学校)
            :ARG2 (s9z / 重视-01
                :ARG0 s9x
                :ARG1 (s9y / 安全)
                :mod (s9r / 要)
                :aspect process)
            :mod (s9m / 已)
            :aspect performance)
        :op2 (s9q / 要求-02
            :polarity -
            :manner (s9k / 强制)
            :ARG0 s9e
            :ARG1 (s9u / 校服)
            :aspect process)
        :op3 (s9c / 促进-00
            :ARG0 s9e
            :ARG1 (s9s / 学生)
            :ARG2 (s9d / 做好-00
                :ARG0 s9s
                :ARG1 (s9b / and
                    :op1 (s9f / 防寒-00)
                    :op2 (s9g / 保暖-01))
                :aspect process)
            :aspect process))
    :ARG1 (s9c2 / 情况
        :mod (s9th / 此))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :ARG0 (s10e / 专家
        :mod (s10j / 教育))
    :ARG1 (s10a / and
        :op1 (s10w / 壮观-00
            :ARG0 (s10f / 幅度
                :mod (s10x / 下跌-01
                    :ARG0 (s10q / 气温)
                    :place (s10d / 地区
                        :mod (s10n / 南方))
                    :temporal (s10t / 今年)
                    :aspect performance))
            :aspect state)
        :op2 (s10g / 感冒-01
            :ARG0 (s10s / 返校生
                :mod (s10b / 首批))
            :mod (s10y / 易)
            :aspect habitual))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 影响-01
        :ARG0 (s11q / 强制-01
            :ARG2 (s11w / 穿-01
                :ARG1 (s11u / 校服)
                :aspect process)
            :aspect process)
        :ARG1 (s11s / 安全)
        :mod (s11h / 或)
        :aspect process)
    :op2 (s11z / 指引-01
        :ARG0 (s11d / 部门
            :mod (s11e / 教育))
        :ARG1 (s11x / 学校)
        :ARG2 (s11b / and
            :op1 (s11m / 至上-00
                :ARG0 (s11l / 生命)
                :aspect state)
            :op2 (s11k / 着重-01
                :ARG0 s11x
                :ARG1 (s11t / 体验-01
                    :ARG0 (s11st / 学生)
                    :ARG1 (s11s2 / 安全)
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / 表示-01
    :ARG0 (s12e / 教育局
        :place (s12i / city
            :name (s12n / name :op1 "广州")))
    :temporal (s12d / date-entity
        :day 22)
    :ARG1 (s12a / and
        :op1 (s12t / 提醒-01
            :ARG0 s12e
            :ARG1 (s12x / 学校
                :mod (s12g / 各))
            :ARG2 (s12c / and
                :op1 (s12r / 提醒-01
                    :ARG0 s12x
                    :ARG1 (s12s / 学生)
                    :ARG2 (s12z / 注意-00
                        :ARG0 s12s
                        :ARG1 (s12w / 保暖-01)
                        :aspect process)
                    :mod (s12y / 应)
                    :temporal (s12h / 通知-01
                        :ARG0 s12x
                        :ARG1 (s12f / 返校-01
                            :aspect process)
                        :aspect performance)
                    :aspect process)
                :op2 (s12q / 要求-02
                    :polarity -
                    :manner (s12m / 强制)
                    :ARG0 s12x
                    :ARG1 s12s
                    :ARG2 (s12u / 穿-01
                        :ARG0 s12s
                        :ARG1 (s12v / 校服)
                        :mod (s12k / 必须)
                        :aspect process)
                    :aspect process))
            :aspect performance)
        :op2 (s12p / 提供-01
            :ARG0 s12x
            :ARG1 (s12j / 热饮)
            :ARG2 s12s
            :mod (s12o / 也)
            :mod (s12l / 宜)
            :purpose (s12av / 避寒-01
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13h / 呼吁-02
    :ARG0 (s13x / 学校
        :quant (s13d / 多)
        :place (s13i / city
            :name (s13n / name :op1 "宁波")))
    :manner (s13t / 同样)
    :ARG1 (s13w / 穿-01
        :polarity -
        :ARG0 (s13s / 学生)
        :ARG1 (s13u / 校服)
        :mod (s13k / 可以)
        :mod (s13b / 必)
        :temporal (s13j / 近期)
        :purpose (s13c / 上下课
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14p / 指出-01
    :ARG0 (s14e / 专家)
    :ARG1 (s14a / and
        :op1 (s14w / 异常-00
            :ARG0 (s14v / 速度
                :mod (s14d / 降温-00
                    :place (s14r / 地区
                        :mod (s14n / 南方))
                    :temporal (s14t / 今年)
                    :aspect process))
            :aspect state)
        :op2 (s14g / 感冒-01
            :ARG0 (s14s / 学生
                :mod (s14b / 批
                    :ord (s14o / ordinal-entity :value 1))
                :ARG0-of (s14x / 体验-01
                    :ARG1 (s14c / 寒冬)
                    :aspect performance))
            :mod (s14y / 容易)
            :aspect habitual))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 习惯-01
        :ARG0 (s15z / 中学
            :quant (s15b / 部分))
        :ARG1 (s15q / 强制-01
            :ARG0 s15z
            :ARG2 (s15w / 穿-01
                :ARG1 (s15u / 校服)
                :aspect process)
            :aspect habitual)
        :temporal (s15g / 过去)
        :aspect state)
    :op2 (s15c / have-cause-91
        :ARG1 (s15h / 保暖-01
            :polarity -
            :mod (s15n / 难以)
            :ARG0 (s15s / 学生)
            :place (s15t / 天气
                :mod (s15y / 严寒))
            :aspect state)
        :ARG2 s15x
        :mod (s15o / 或)))

# ::snt 16
# sentence level graph:
(s16t / 提醒-01
    :ARG0 (s16d / 部门
        :mod (s16e / 教育))
    :ARG1 (s16x / 学校)
    :ARG2 (s16i / identity-91
        :ARG1 (s16a / 安全
            :possessor (s16s / 学生))
        :ARG2 (s16r / 任务
            :mod (s16m / 首要))
        :mod (s16y / 应)
        :temporal (s16h / 安排-01
            :aspect process))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17x / 下达-01
        :ARG0 (s17e / 教育局
            :place (s17i / city
                :name (s17n / name :op1 "泉州")))
        :ARG1 (s17t / 通知-00
            :ARG1 (s17f / 禁止-01
                :ARG0 s17e
                :ARG1 (s17q / 强迫-01
                    :ARG0 (s17k / 校方)
                    :ARG1 (s17s / 学生)
                    :ARG2 (s17w / 穿-01
                        :ARG0 s17s
                        :ARG1 (s17u / 校服)
                        :aspect process)
                    :aspect process)
                :aspect performance))
        :mod (s17m / 也)
        :aspect performance)
    :op2 (s17b / 保障-01
        :ARG0 (s17th / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17z / 做足-00
            :ARG0 s17s
            :ARG1 (s17p / 防护)
            :manner (s17j / 及时)
            :temporal (s17c / 情况
                :mod (s17g / 经历-01
                    :ARG0 s17s
                    :ARG1 (s17h / 寒潮)
                    :polarity -
                    :mod (s17l / 久)
                    :aspect state))
            :aspect process)
        :mod (s17r / 将)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18j / 建议-01
        :ARG0 (s18e / 专家)
        :ARG1 (s18b / and
            :op1 (s18y / 延后-01
                :ARG0 (s18x / 学校)
                :ARG1 (s18d / 日期
                    :mod (s18r / 返校-01
                        :aspect process))
                :manner (s18m / 适度)
                :aspect process)
            :op2 (s18z / 安排-01
                :ARG0 s18x
                :ARG1 (s18f / 返校-01
                    :manner (s18g / 分批)
                    :aspect process)
                :aspect process))
        :aspect performance)
    :op2 (s18h / 有利于-00
        :ARG0 s18b
        :ARG1 (s18t / 适应-01
            :ARG0 (s18s / 学生)
            :aspect process)
        :mod (s18k / 均)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :overlap s1d)
               (s1x :overlap s1q)
               (s1q :overlap s1p)
               (document-creation-time :before s2f)
               (s2f :overlap s2q)
               (s2q :overlap s2w)
               (s2q :before s2i)
               (document-creation-time :before s3y)
               (s3y :overlap s3b)
               (document-creation-time :before s4x)
               (s4x :overlap s4f)
               (s4x :before s4q)
               (s4q :overlap s4g)
               (s4q :overlap s4z)
               (document-creation-time :before s5q)
               (s5q :overlap s5p)
               (s5q :overlap s5t)
               (s5t :overlap s5f)
               (s5f :overlap s5h)
               (document-creation-time :before s6b)
               (s6b :overlap s6f)
               (s6b :overlap s6q)
               (s6q :overlap s6h)
               (document-creation-time :overlap s7w)
               (document-creation-time :before s8q)
               (s8q :overlap s8y)
               (document-creation-time :before s9h)
               (s9h :after s9t)
               (s9h :overlap s9q)
               (s9h :overlap s9c)
               (document-creation-time :before s10p)
               (s10p :overlap s10w)
               (s10p :overlap s10g)
               (document-creation-time :overlap s11y)
               (document-creation-time :before s11z)
               (s11z :overlap s11k)
               (document-creation-time :before s12d)
               (s12d :contained s12b)
               (s12b :overlap s12t)
               (s12t :overlap s12p)
               (s12t :after s12h)
               (s12t :overlap s12r)
               (document-creation-time :before s13h)
               (s13h :overlap s13w)
               (document-creation-time :before s14p)
               (s14p :overlap s14w)
               (s14p :overlap s14g)
               (document-creation-time :before s15x)
               (s15x :overlap s15q)
               (s15x :overlap s15h)
               (document-creation-time :before s16t)
               (s16t :overlap s16i)
               (document-creation-time :before s17x)
               (s17x :overlap s17f)
               (s17x :overlap s17b)
               (document-creation-time :before s18j)
               (s18j :after s18y)
               (s18j :after s18z)
               (s18j :overlap s18h))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1d)
            (author :full-affirmative s1q)
            (author :full-affirmative s1p)
            (author :full-affirmative s2f)
            (author :full-affirmative s2q)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s3y)
            (author :full-affirmative s3b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4x)
            (author :full-affirmative s4q)
            (author :full-negative s4g)
            (author :full-affirmative s4z)
            (author :full-negative s5q)
            (author :full-affirmative s5p)
            (author :full-affirmative s5t)
            (author :full-affirmative s5f)
            (author :full-negative s5h)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6h)
            (author :full-affirmative s7w)
            (author :full-affirmative s8q)
            (author :full-negative s8y)
            (author :full-affirmative s9h)
            (author :full-affirmative s9t)
            (author :full-negative s9q)
            (author :full-affirmative s9c)
            (author :full-affirmative s10p)
            (author :full-affirmative s10w)
            (author :full-affirmative s10g)
            (author :neutral-affirmative s11y)
            (author :full-affirmative s11z)
            (author :full-affirmative s11k)
            (author :full-affirmative s12b)
            (author :full-affirmative s12t)
            (author :full-affirmative s12r)
            (author :full-negative s12q)
            (author :full-affirmative s12p)
            (author :full-affirmative s13h)
            (author :neutral-negative s13w)
            (author :full-affirmative s14p)
            (author :full-affirmative s14w)
            (author :full-affirmative s14g)
            (author :full-affirmative s15x)
            (author :full-affirmative s15q)
            (author :partial-negative s15h)
            (author :full-affirmative s16t)
            (author :full-affirmative s16i)
            (author :full-affirmative s17x)
            (author :full-affirmative s17f)
            (author :partial-affirmative s17b)
            (author :full-affirmative s18j)
            (author :neutral-affirmative s18y)
            (author :neutral-affirmative s18z)
            (author :full-affirmative s18h))
    :coref ((s1h :same-entity s3k)
            (s1i :same-entity s3c)
            (s1i :same-entity s7i)
            (s8e :same-entity s9e)
            (s9e :same-entity s12e)
            (s10e :same-entity s14e)
            (s14e :same-entity s18e)
            (s10p :same-event s14p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 袭击-01
        :ARG0 (s1c / 寒潮
            :mod (s1d / 罕见)
            :ARG1-of (s1e / 带来-01
                :temporal (s1g / 当日
                    :mod (s1f / 冬至))
                :aspect performance))
        :ARG1 (s1h / province
            :name (s1h1 / name :op1 "广东"))
        :aspect performance)
    :op2 (s1i / 至-00
        :ARG0 (s1j / 气温
            :possessor (s1k / city
                :name (s1l / name :op1 "广州" :op2 "市")))
        :ARG1 (s1m / temperature-quantity
            :quant 3.3
            :unit (s1n / 度))
        :manner (s1o / 急骤)
        :aspect performance)
    :op3 (s1p / 打破-01
        :ARG1 (s1q / 纪录
            :temporal (s1r / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 面对-01
        :ARG0 (s2c / 学校)
        :ARG1 (s2d / 学生
            :ARG0-of (s2e / 返校-01
                :mod (s2f / 首次)
                :place (s2g / 环境
                    :mod (s2h / 严寒))
                :aspect performance))
        :aspect state)
    :op2 (s2i / 强制-01
        :ARG0 s2c
        :ARG1 s2d
        :ARG2 (s2j / 穿-01
            :ARG0 s2d
            :ARG1 (s2k / 校服)
            :temporal (s2l / 下
                :op1 (s2m / 寒潮))
            :aspect activity)
        :aspect performance)
    :op3 (s2n / 引发-01
        :ARG0 s2i
        :ARG1 (s2o / 关注
            :mod (s2p / 广泛))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 带来-01
        :ARG0 (s3c / 积雪)
        :ARG1 (s3d / 寒潮
            :mod (s3e / 南方))
        :aspect performance)
    :op2 (s3f / 迎来-01
        :ARG0 (s3g / 地
            :ARG2-of (s3h / include-91
                :ARG1 (s3i / and
                    :op1 (s3j / province
                        :name (s3j1 / name :op1 "广东"))
                    :op2 (s3k / city
                        :name (s3k1 / name :op1 "广州"))
                    :op3 (s3l / 等))))
        :ARG1 (s3m / 温
            :ARG1-of (s3n / have-degree-91
                :ARG2 (s3o / 低)
                :ARG3 (s3p / 最))
            :temporal (s3q / 今年))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 面对-01
        :ARG0 (s4c / 部门
            :mod (s4d / 教育)
            :place (s4e / 地
                :quant (s4f / 多)))
        :ARG1 (s4g / 学生
            :ARG0-of (s4h / 返校-01
                :mod (s4i / 首次)
                :place (s4j / 天气
                    :mod (s4k / 寒冷))
                :aspect performance))
        :aspect state)
    :op2 (s4l / 发出-01
        :ARG0 s4c
        :ARG1 (s4m / 提醒-01
            :ARG0 s4c
            :ARG1 (s4n / 学校)
            :aspect performance)
        :aspect performance)
    :op3 (s4o / 要求-02
        :ARG0 s4c
        :ARG1 s4n
        :ARG2 (s4p / 强迫-01
            :polarity -
            :mod (s4s / 能)
            :ARG0 s4n
            :ARG1 s4g
            :ARG2 (s4q / 穿-01
                :ARG0 s4g
                :ARG1 (s4r / 校服)
                :aspect activity)
            :aspect process)
        :aspect performance)
    :op4 (s4t / 重视-01
        :ARG1 (s4u / 安全
            :possessor s4g)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :polarity -
            :ARG0 (s5d / 小学
                :mod (s5e / 部分))
            :ARG2 (s5f / 外穿-00
                :ARG1 (s5g / 校服)
                :aspect activity)
            :aspect habitual)
        :op2 (s5h / 提供-01
            :ARG0 (s5i / 校)
            :ARG1 (s5j / 保暖服)
            :aspect habitual))
    :ARG2 (s5k / 投诉-01
        :mod (s5l / 也)
        :ARG0 (s5m / 家长
            :possessor (s5n / 中学生))
        :ARG1 (s5o / and
            :op1 (s5p / 强制-01
                :ARG0 (s5q / 初中)
                :ARG2 (s5r / 穿-01
                    :ARG1 (s5s / 校服)
                    :manner (s5t / 外套)
                    :mod (s5u / 要)
                    :aspect activity)
                :aspect habitual)
            :op2 (s5v / 保暖-01
                :polarity -
                :mod (s5w / 难)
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
            :ARG2 (s6h / 着-00
                :ARG1 (s6i / 校服
                    :mod (s6j / 外套))
                :manner (s6k / 外)
                :aspect activity)
            :aspect state)
        :op2 (s6l / resemble-91
            :ARG1 (s6m / 学生
                :quant (s6n / 许多))
            :ARG2 (s6o / 人
                :mod (s6p / 轮胎))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / 温
    :temporal (s7b / 冬至)
    :place (s7c / city
        :name (s7c1 / name :op1 "广州"))
    :quant (s7d / value-interval
        :op1 (s7e / temperature-quantity
            :quant 3.3
            :unit (s7f / °C))
        :op2 (s7g / temperature-quantity
            :quant 12
            :unit (s7h / °C))))

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8b / government-organization
        :name (s8b1 / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8c / 要求-02
        :polarity -
        :mode imperative
        :manner (s8d / 强制)
        :ARG1 (s8e / 学生)
        :ARG2 (s8f / 穿-01
            :ARG0 s8e
            :ARG1 (s8g / 校服)
            :manner (s8h / 统一)
            :purpose (s8i / 返校-01
                :ARG0 s8e
                :aspect process)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 面对-01
        :ARG0 (s9c / government-organization
            :name (s9c1 / name :op1 "广州" :op2 "市" :op3 "教育局"))
        :ARG1 (s9d / 情况
            :mod (s9e / 此))
        :aspect state)
    :op2 (s9f / 回应-01
        :ARG0 s9c
        :ARG2 (s9g / and
            :op1 (s9h / 提醒-01
                :mod (s9m / 已)
                :ARG0 s9c
                :ARG1 (s9i / 学校)
                :ARG2 (s9j / 重视-01
                    :mod (s9l / 要)
                    :ARG0 s9i
                    :ARG1 (s9k / 安全)
                    :aspect process)
                :aspect performance)
            :op2 (s9n / 要求-02
                :polarity -
                :manner (s9o / 强制)
                :ARG1 (s9p / 校服)
                :aspect state)
            :op3 (s9q / 促进-00
                :ARG1 (s9r / 做好-00
                    :ARG0 (s9s / 学生)
                    :ARG1 (s9t / and
                        :op1 (s9u / 防寒-00
                            :aspect process)
                        :op2 (s9v / 保暖-01
                            :aspect process))
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 专家
        :mod (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / 壮观-00
            :ARG0 (s10f / 幅度
                :mod (s10g / 下跌-01
                    :ARG0 (s10h / 气温
                        :place (s10i / 地区
                            :mod (s10j / 南方)))
                    :temporal (s10k / 今年)
                    :aspect performance))
            :aspect state)
        :op2 (s10l / 感冒-01
            :ARG0 (s10m / 返校生
                :mod (s10n / 首批))
            :mod (s10o / 易)
            :aspect habitual))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :mod (s11c / 或)
        :ARG0 (s11d / 强制-01
            :ARG1 (s11e / 校服)
            :aspect habitual)
        :ARG1 (s11f / 安全)
        :aspect process)
    :op2 (s11g / 指引-01
        :ARG0 (s11h / 部门
            :mod (s11i / 教育))
        :ARG1 (s11j / 学校)
        :ARG2 (s11k / 至上-00
            :ARG0 (s11l / 生命)
            :aspect state)
        :aspect performance)
    :op3 (s11m / 着重-01
        :ARG0 s11h
        :ARG1 (s11n / 体验-01
            :ARG0 (s11o / 学生)
            :ARG1 (s11p / 安全)
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / government-organization
        :name (s12b1 / name :op1 "广州" :op2 "教育局"))
    :temporal (s12c / date-entity
        :day 22)
    :ARG1 (s12d / and
        :op1 (s12e / 提醒-01
            :ARG0 s12b
            :ARG1 (s12f / 学校
                :mod (s12g / 各))
            :ARG2 (s12h / 提醒-01
                :mod (s12l / 应)
                :ARG0 s12f
                :ARG1 (s12i / 学生)
                :ARG2 (s12j / 注意-00
                    :ARG0 s12i
                    :ARG1 (s12k / 保暖-01
                        :aspect process)
                    :aspect process)
                :temporal (s12m / 时
                    :op1 (s12n / 通知-01
                        :ARG0 s12f
                        :ARG1 (s12o / 返校-01
                            :aspect process)
                        :aspect process))
                :aspect process)
            :aspect performance)
        :op2 (s12p / 要求-02
            :polarity -
            :manner (s12q / 强制)
            :ARG2 (s12r / 穿-01
                :mod (s12t / 必须)
                :ARG1 (s12s / 校服)
                :aspect process)
            :aspect process)
        :op3 (s12u / 提供-01
            :mod (s12v / 也)
            :mod (s12w / 宜)
            :mod (s12x / 此外)
            :ARG1 (s12y / 热饮)
            :ARG2 s12i
            :purpose (s12z / 避寒-00
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :ARG0 (s13b / 学校
        :quant (s13c / 多)
        :unit (s13d / 所)
        :place (s13e / city
            :name (s13e1 / name :op1 "宁波")))
    :mod (s13f / 同样)
    :ARG1 (s13g / 穿-01
        :polarity -
        :mod (s13j / 必)
        :mod (s13k / 可以)
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :temporal (s13l / 近期)
        :purpose (s13m / 上下课-00
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / 异常-00
            :ARG0 (s14e / 速度
                :mod (s14f / 降温-01
                    :ARG1 (s14g / 地区
                        :mod (s14h / 南方))
                    :aspect performance))
            :temporal (s14i / 今年)
            :aspect state)
        :op2 (s14j / 感冒-01
            :ARG0 (s14k / 学生
                :ord (s14l / ordinal-entity
                    :value 1
                    :unit (s14m / 批))
                :ARG0-of (s14n / 体验-01
                    :ARG1 (s14o / 寒冬)
                    :aspect performance))
            :mod (s14p / 容易)
            :aspect habitual))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 习惯-01
        :ARG0 (s15c / 中学
            :mod (s15d / 部分))
        :ARG1 (s15e / 强制-01
            :ARG1 (s15f / 校服)
            :aspect habitual)
        :temporal (s15g / 过去)
        :aspect state)
    :op2 (s15h / have-cause-91
        :ARG1 (s15i / 保暖-01
            :polarity -
            :mod (s15j / 难以)
            :mod (s15n / 或)
            :ARG0 (s15k / 学生)
            :place (s15l / 天气
                :mod (s15m / 严寒))
            :aspect state)
        :ARG2 s15e
        :aspect state))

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
        :mod (s16j / 应)
        :temporal (s16k / 下
            :op1 (s16l / 安排-01
                :aspect process))
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / government-organization
            :name (s17c1 / name :op1 "泉州" :op2 "教育局"))
        :mod (s17d / 也)
        :ARG1 (s17e / 通知-01
            :ARG0 s17c
            :aspect performance)
        :aspect performance)
    :op2 (s17f / 禁止-01
        :ARG0 s17c
        :ARG1 (s17g / 强迫-01
            :ARG0 (s17h / 校方)
            :ARG1 (s17i / 学生)
            :ARG2 (s17j / 穿-01
                :ARG0 s17i
                :ARG1 (s17k / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s17l / 保障-01
        :ARG0 s17f
        :mod (s17m / 将)
        :ARG1 (s17n / 做足-00
            :ARG0 s17i
            :ARG1 (s17o / 防护)
            :manner (s17p / 及时)
            :temporal (s17q / 下
                :op1 (s17r / 情况
                    :mod (s17s / 经历-00
                        :polarity -
                        :mod (s17u / 久)
                        :ARG1 (s17t / 寒潮)
                        :aspect state)))
            :aspect process)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / 有利于-01
        :mod (s18d / 均)
        :ARG0 (s18e / or
            :op1 (s18f / 延后-01
                :ARG0 (s18g / 学校)
                :manner (s18h / 适度)
                :ARG1 (s18i / 日期
                    :mod (s18j / 返校-01
                        :aspect process))
                :aspect process)
            :op2 (s18k / 安排-01
                :ARG0 s18g
                :ARG1 (s18l / 返校-01
                    :manner (s18m / 分批)
                    :aspect process)
                :aspect process))
        :ARG1 (s18n / 学生
            :ARG0-of (s18o / 适应-01
                :aspect process))
        :aspect process)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1i)
               (s1i :overlap s1p)
               (s1b :overlap s1e)
               (document-creation-time :before s1g)
               (s1g :contained s1b)
               (document-creation-time :before s2i)
               (s2i :overlap s2b)
               (s2i :overlap s2j)
               (s2i :after s2e)
               (s2i :before s2n)
               (document-creation-time :before s3b)
               (s3b :overlap s3f)
               (document-creation-time :overlap s3q)
               (document-creation-time :before s4l)
               (s4l :overlap s4m)
               (s4l :overlap s4b)
               (s4b :after s4h)
               (s4l :before s4o)
               (s4o :overlap s4p)
               (s4p :overlap s4q)
               (s4o :overlap s4t)
               (document-creation-time :overlap s5c)
               (s5c :overlap s5h)
               (document-creation-time :before s5k)
               (s5k :overlap s5p)
               (s5p :overlap s5r)
               (s5p :overlap s5v)
               (document-creation-time :before s6a)
               (s6a :overlap s6f)
               (s6f :overlap s6h)
               (s6f :overlap s6l)
               (document-creation-time :before s7a)
               (document-creation-time :before s7b)
               (s7b :overlap s7a)
               (document-creation-time :before s8a)
               (s8a :overlap s8c)
               (s8c :overlap s8f)
               (s8f :before s8i)
               (document-creation-time :before s9f)
               (s9f :overlap s9b)
               (s9f :after s9h)
               (s9h :overlap s9j)
               (s9f :overlap s9n)
               (s9f :overlap s9q)
               (s9q :overlap s9r)
               (s9r :overlap s9u)
               (s9r :overlap s9v)
               (document-creation-time :before s10a)
               (s10a :overlap s10e)
               (s10e :overlap s10g)
               (document-creation-time :overlap s10k)
               (s10a :overlap s10l)
               (document-creation-time :overlap s11b)
               (s11b :overlap s11d)
               (document-creation-time :before s11g)
               (s11g :overlap s11k)
               (s11g :overlap s11m)
               (s11m :overlap s11n)
               (document-creation-time :before s12c)
               (s12c :contained s12a)
               (s12a :overlap s12e)
               (s12e :overlap s12h)
               (s12h :overlap s12m)
               (s12m :overlap s12n)
               (s12n :before s12o)
               (s12h :before s12j)
               (s12j :overlap s12k)
               (s12e :overlap s12p)
               (s12p :overlap s12r)
               (s12e :overlap s12u)
               (s12u :before s12z)
               (document-creation-time :before s13a)
               (s13a :overlap s13g)
               (s13g :overlap s13l)
               (s13g :overlap s13m)
               (document-creation-time :before s14a)
               (s14a :overlap s14d)
               (s14d :overlap s14f)
               (document-creation-time :overlap s14i)
               (s14d :overlap s14j)
               (s14j :after s14n)
               (document-creation-time :before s15b)
               (s15b :overlap s15e)
               (document-creation-time :before s15g)
               (s15b :overlap s15h)
               (s15h :overlap s15i)
               (document-creation-time :before s16a)
               (s16a :overlap s16e)
               (s16e :overlap s16l)
               (document-creation-time :before s17b)
               (s17b :overlap s17e)
               (s17b :before s17f)
               (s17f :overlap s17g)
               (s17g :overlap s17j)
               (s17f :before s17l)
               (s17l :before s17n)
               (s17n :overlap s17r)
               (document-creation-time :before s18a)
               (s18a :overlap s18c)
               (s18c :overlap s18f)
               (s18c :overlap s18k)
               (s18k :before s18l)
               (s18c :after s18o))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s2b)
            (author :full-affirmative s2e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2j)
            (author :full-affirmative s2n)
            (author :full-affirmative s3b)
            (author :full-affirmative s3f)
            (author :full-affirmative s4b)
            (author :full-affirmative s4h)
            (author :full-affirmative s4l)
            (author :full-affirmative s4m)
            (author :full-affirmative s4o)
            (author :full-negative s4p)
            (author :full-negative s4q)
            (author :full-affirmative s4t)
            (author :full-negative s5c)
            (author :full-negative s5f)
            (author :full-affirmative s5h)
            (author :full-affirmative s5k)
            (author :full-affirmative s5p)
            (author :full-affirmative s5r)
            (author :full-negative s5v)
            (author :full-affirmative s6a)
            (author :full-affirmative s6c)
            (author :full-affirmative s6f)
            (author :full-affirmative s6h)
            (author :full-affirmative s6l)
            (author :full-affirmative s8a)
            (author :full-negative s8c)
            (author :full-negative s8f)
            (author :full-negative s8i)
            (author :full-affirmative s9b)
            (author :full-affirmative s9f)
            (author :full-affirmative s9h)
            (author :full-affirmative s9j)
            (author :full-negative s9n)
            (author :full-affirmative s9q)
            (author :full-affirmative s9r)
            (author :full-affirmative s9u)
            (author :full-affirmative s9v)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10g)
            (author :full-affirmative s10l)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11d)
            (author :full-affirmative s11g)
            (author :full-affirmative s11k)
            (author :full-affirmative s11m)
            (author :full-affirmative s11n)
            (author :full-affirmative s12a)
            (author :full-affirmative s12e)
            (author :full-affirmative s12h)
            (author :full-affirmative s12j)
            (author :full-affirmative s12k)
            (author :full-affirmative s12n)
            (author :full-affirmative s12o)
            (author :full-negative s12p)
            (author :full-negative s12r)
            (author :full-affirmative s12u)
            (author :full-affirmative s12z)
            (author :full-affirmative s13a)
            (author :neutral-negative s13g)
            (author :full-affirmative s13m)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14f)
            (author :full-affirmative s14j)
            (author :full-affirmative s14n)
            (author :full-affirmative s15b)
            (author :full-affirmative s15e)
            (author :full-affirmative s15h)
            (author :partial-negative s15i)
            (author :full-affirmative s16a)
            (author :full-affirmative s16e)
            (author :full-affirmative s16l)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s17f)
            (author :full-affirmative s17g)
            (author :full-affirmative s17j)
            (author :full-affirmative s17l)
            (author :full-affirmative s17n)
            (author :full-negative s17s)
            (author :full-affirmative s18a)
            (author :full-affirmative s18c)
            (author :full-affirmative s18f)
            (author :full-affirmative s18j)
            (author :full-affirmative s18k)
            (author :full-affirmative s18l)
            (author :full-affirmative s18o))
    :coref ((s1c :same-entity s2m)
            (s2m :same-entity s3d)
            (s1h :same-entity s3j)
            (s1k :same-entity s3k)
            (s3k :same-entity s7c)
            (s1f :same-entity s7b)
            (s8b :same-entity s9c)
            (s9c :same-entity s12b)
            (s4c :same-entity s11h)
            (s11h :same-entity s16b)
            (s10b :same-entity s14b)
            (s14b :same-entity s18b)
            (s10i :same-entity s14g)))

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
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着; 随着 :op1 袭击-01 ... (3 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 冬至 :mod 当日; 袭击-01 :ARG1 province; and :op2 至-00; 至-00; 至-00 :ARG0 气温; name :op1 "广州"; name :op2 "市"; 至-00 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度 ... (6 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and :op1 强制-01; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 学生 :unit 次 ... (4 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :ARG0 学校; 返校-01 :temporal 首次; 首次; 环境 :mod 严寒; 严寒; 面对-01 :aspect state; and :op2 强制-01; 学校; 学生; 穿-01 :ARG0 学生; 穿-01 :temporal 寒潮; 穿-01 :aspect activity; and :op3 引发-01 ... (5 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :ARG1 and; and; and :op1 province; and :op2 city; and :op3 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最 ... (2 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and; and :op1 强迫-01 ... (4 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :ARG0 部门; 部门 :place 地; 返校-01 :temporal 首次; 首次; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-01 :aspect state; and :op2 发出-01; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :aspect performance; and :op3 要求-02 ... (14 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91 :ARG1 and; 小学 :mod 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有; 有 ... (5 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :manner 外; 外; 强制-01 :aspect state; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect state; and :op3 but-91; but-91 :ARG1 强制-01; 强制-01 :ARG1 外套 ... (10 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 外套 :mod 校服; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 着-00; 着-00; 着-00 :ARG1 校服; 校服 :mod 外套; 着-00 :manner 外; 着-00 :aspect process; 要求-02 :aspect performance; and :op2 酷似-01 ... (1 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: 温 :quant value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :aspect state; 要求-01 :mod 强制; 强调-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "广州市" ... (1 more)
  you have, the gold does not: 教育局 :place city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :mode imperative; 要求-02 :manner 强制; 要求-02 :ARG0 教育局; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生 ... (2 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02 :aspect habitual; and-but :op2 促进-01; 促进-01; 促进-01 :ARG0 教育局; 促进-01 :ARG1 做好-01; 做好-01; 做好-01 :ARG0 学生 ... (10 more)
  you have, the gold does not: 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :mod 要; 要; 重视-01 :aspect process; and :op2 要求-02; 要求-02 :ARG0 教育局; 要求-02 :aspect process; and :op3 促进-00; 促进-00; 促进-00 :ARG0 教育局; 促进-00 :ARG1 学生; 促进-00 :ARG2 做好-00 ... (11 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-00; 壮观-00; 壮观-00 :ARG0 幅度; 幅度 :mod 下跌-01; 下跌-01 :ARG0 气温; 下跌-01 :place 地区; 地区 :mod 南方; 下跌-01 :temporal 今年; 壮观-00 :aspect state; and :op2 感冒-01; 返校生 :mod 首批; 首批 ... (3 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :ARG1 校服; 强制-01 :aspect habitual; or :op2 影响-01; or :mode interrogative; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; 着重-01 :ARG0 implicit-argument; implicit-argument ... (3 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :ARG2 穿-01; 穿-01; 穿-01 :ARG1 校服; 穿-01 :aspect process; 强制-01 :aspect process; 影响-01 :mod 或; 或; and :op1 至上-00; 至上-00; 至上-00 :ARG0 生命; 生命; 至上-00 :aspect state ... (4 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :ARG0 学生; 注意-01; 注意-01 :ARG1 保暖-01; 保暖-01 :aspect state; 注意-01 :aspect activity; 返校-01 :ARG0 implicit-argument; implicit-argument; 通知-01 :aspect activity; 提醒-01 :aspect habitual; and :op2 要求-01 ... (25 more)
  you have, the gold does not: 学校 :mod 各; 提醒-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-00; 注意-00; 注意-00 :ARG0 学生; 注意-00 :ARG1 保暖-01; 注意-00 :aspect process; 提醒-01 :mod 应; 应; 返校-01 :aspect process; 通知-01 :aspect performance; 提醒-01 :aspect process ... (21 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 学校 :unit 所; 所; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期 ... (2 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :manner 同样; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :mod 可以; 可以; 穿-01 :mod 必; 必; 穿-01 :temporal 近期; 穿-01 :purpose 上下课; 上下课 :aspect process; 穿-01 :aspect process; 呼吁-02 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 速度 :mod 降温-01; 降温-01; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一 ... (8 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-00; 异常-00; 异常-00 :ARG0 速度; 速度 :mod 降温-00; 降温-00; 降温-00 :place 地区; 降温-00 :temporal 今年; 今年; 降温-00 :aspect process; 异常-00 :aspect state; and :op2 感冒-01; 感冒-01 :ARG0 学生 ... (10 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 天气 :mod 寒; 寒; 寒 :extent 严 ... (3 more)
  you have, the gold does not: and; and :op1 习惯-01; 强制-01 :ARG0 中学; 强制-01 :ARG2 穿-01; 穿-01; 穿-01 :ARG1 校服; 穿-01 :aspect process; 习惯-01 :aspect state; and :op2 have-cause-91; have-cause-91; have-cause-91 :ARG1 保暖-01; 保暖-01 :mod 难以; 难以; 保暖-01 :ARG0 学生 ... (6 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; identity-91 :mod 应; 应; identity-91 :temporal 安排-01; 安排-01 :aspect process
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 教育局 :place city; city; city :name name; name; name :op1 "泉州"; 下达-01 :ARG1 通知-00; 通知-00; 通知-00 :ARG1 禁止-01; 禁止-01 :ARG0 教育局; 强迫-01 :ARG2 穿-01; 穿-01 :aspect process; 强迫-01 :aspect process ... (28 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 日期 :mod 返校; 返校; 延后-01 :aspect performance; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: and :op1 建议-01; and; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect process; 延后-01 :aspect process; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect process; 安排-01 :aspect process; and :op2 有利于-00; 有利于-00; 有利于-00 :ARG0 and ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 返校-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)) ... (111 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (袭击-01(s1) :overlap 至-00(s1)); (至-00(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-00(s1)); (document-creation-time :before 面对-01(s2)); (面对-01(s2) :overlap 强制-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (强制-01(s2) :before 引发-01(s2)); (document-creation-time :before 迎来-01(s3)); (寒潮(s1) :same-entity 寒潮(s3)); (city(s1) :same-entity city(s3)); (发出-01(s4) :before 要求-02(s4)); (要求-02(s4) :overlap 强迫-01(s4)); (要求-02(s4) :overlap 重视-01(s4)); (document-creation-time :before 强制-01(s5)); (强制-01(s5) :overlap 提供-01(s5)); (强制-01(s5) :overlap 投诉-01(s5)); (投诉-01(s5) :overlap 强制-01(s5)); (强制-01(s5) :overlap 保暖-01(s5)); (author :full-affirmative 强制-01(s5)); (author :full-negative 保暖-01(s5)); (document-creation-time :before 表示-01(s6)); (表示-01(s6) :overlap 发-01(s6)); (表示-01(s6) :overlap 要求-02(s6)); (要求-02(s6) :overlap 酷似-01(s6)); (author :full-affirmative 要求-02(s6)); (document-creation-time :overlap 温(s7)) ... (50 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 ... (5 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :temporal 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; and :op2 至-00; 至-00; 至-00 :ARG0 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市"; 至-00 :ARG1 temperature-quantity; temperature-quantity ... (7 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严 ... (6 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :ARG0 学校; 返校-01 :mod 首次; 首次; 环境 :mod 严寒; 严寒; 面对-01 :aspect state; and :op2 强制-01; 穿-01 :ARG0 学生; 穿-01 :temporal 下; 下; 下 :op1 寒潮; 穿-01 :aspect activity; and :op3 引发-01 ... (4 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: and; and :op1 带来-01; 寒潮 :mod 南方; and :op2 迎来-01; 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :ARG1 and; and; and :op1 province; and :op2 city; and :op3 等; 等 ... (4 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and; and :op1 强迫-01 ... (4 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :ARG0 部门; 部门 :place 地; 返校-01 :mod 首次; 首次; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-01 :aspect state; and :op2 发出-01; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :ARG1 学校; 提醒-01 :aspect performance ... (12 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 强制-01 :ARG1 穿-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :mod 中学生; 家长 :quant 有; 有; 投诉-01 :ARG1 强制-01 ... (8 more)
  you have, the gold does not: 强制-01 :ARG2 外穿-00; 外穿-00; 外穿-00 :ARG1 校服; 外穿-00 :aspect activity; 提供-01 :ARG0 校; 校; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect habitual; 投诉-01 :mod 也; 也; 家长 :possessor 中学生; 投诉-01 :ARG1 and; and ... (10 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 外套 :mod 校服; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 酷似-01 ... (5 more)
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 着-00; 着-00; 着-00 :ARG1 校服; 校服 :mod 外套; 着-00 :manner 外; 着-00 :aspect activity; 要求-02 :aspect state; and :op2 resemble-91 ... (5 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: 温 :quant value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :aspect state; 要求-01 :mod 强制; name; name :op1 "广州市"; name :op2 "教育局"
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :mode imperative; 要求-02 :manner 强制; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 穿-01 :aspect process; 要求-02 :aspect process
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02 :aspect habitual ... (14 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 情况 :mod 此; 面对-01 :aspect state; and :op2 回应-01; 回应-01 :ARG0 government-organization; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :mod 要 ... (19 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-00; 壮观-00; 壮观-00 :ARG0 幅度; 幅度 :mod 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 下跌-01 :temporal 今年; 壮观-00 :aspect state; and :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :mod 易 ... (2 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; or :op2 影响-01; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; and :op2 着重-01; 着重-01 :ARG0 implicit-argument ... (4 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :mod 或; 或; 影响-01 :ARG0 强制-01; 指引-01 :ARG2 至上-00; 至上-00; 至上-00 :ARG0 生命; 生命; 至上-00 :aspect state; and :op3 着重-01; 着重-01 :ARG0 部门; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 着重-01 :aspect performance
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG0 教育局; 注意-01 :ARG0 学生; 注意-01; 注意-01 :ARG1 保暖-01; 保暖-01 :aspect state ... (35 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :mod 应; 应; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-00; 注意-00; 注意-00 :ARG0 学生; 注意-00 :ARG1 保暖-01; 保暖-01 :aspect process ... (29 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期; 呼吁-01 :mod 同样 ... (1 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :mod 同样; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :mod 必; 必; 穿-01 :mod 可以; 可以; 穿-01 :temporal 近期; 穿-01 :purpose 上下课-00; 上下课-00; 上下课-00 :aspect process; 穿-01 :aspect process ... (1 more)
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state ... (5 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-00; 异常-00; 异常-00 :ARG0 速度; 降温-01 :ARG1 地区; 异常-00 :temporal 今年; 今年; 异常-00 :aspect state; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (7 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 天气 :mod 寒; 寒 ... (4 more)
  you have, the gold does not: and; and :op1 习惯-01; 中学 :mod 部分; 强制-01 :ARG1 校服; 习惯-01 :aspect state; and :op2 have-cause-91; have-cause-91; have-cause-91 :ARG1 保暖-01; 保暖-01 :mod 难以; 难以; 保暖-01 :mod 或; 或; 保暖-01 :ARG0 学生; 天气 :mod 严寒 ... (4 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; identity-91 :mod 应; 应; identity-91 :temporal 下; 下; 下 :op1 安排-01; 安排-01 :aspect process
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; 下达-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 government-organization; 通知-01 :aspect performance; and :op2 禁止-01; 禁止-01 :ARG0 government-organization ... (29 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :aspect performance; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :mod 均; 均; 有利于-01 :ARG0 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect process; 延后-01 :aspect process; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)); (投诉-01(s5) :before 强制-01(s5)) ... (99 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 至-00(s1)); (至-00(s1) :overlap 打破-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (document-creation-time :before 当日(s1)); (当日(s1) :contained 袭击-01(s1)); (author :full-affirmative 至-00(s1)); (document-creation-time :before 强制-01(s2)); (强制-01(s2) :overlap 面对-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (强制-01(s2) :after 返校-01(s2)); (强制-01(s2) :before 引发-01(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (document-creation-time :before 带来-01(s3)); (带来-01(s3) :overlap 迎来-01(s3)); (document-creation-time :overlap 今年(s3)); (寒潮(s2) :same-entity 寒潮(s3)); (province(s1) :same-entity province(s3)); (city(s1) :same-entity city(s3)); (发出-01(s4) :overlap 提醒-01(s4)); (面对-01(s4) :after 返校-01(s4)); (发出-01(s4) :before 要求-02(s4)); (要求-02(s4) :overlap 强迫-01(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (要求-02(s4) :overlap 重视-01(s4)); (author :full-affirmative 提醒-01(s4)); (author :full-negative 穿-01(s4)); (document-creation-time :overlap 强制-01(s5)) ... (122 more)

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
