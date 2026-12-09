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

- Before writing a sentence, check every token the way the notes below describe. In the last practice runs, most points lost came from rules already stated here and then ignored: compounds joined into one concept, bare constants, and-but, `:modal-strength` written in the graph.
- **One concept per token.** Concepts follow the sentence's word segmentation. Do not join tokens into a compound concept. Write each token as its own node:
  - 电视 :mod 收费; 时段 :mod 节目; 社群 :part (族裔 :mod 少数)
  - 情况 :mod 极端 (not 极端情况); 电梯 :mod 扶手; 底层 :mod 地下
  - 机构 :mod 气象 (or :mod 公立 :mod 医疗); 资料 :mod 补充; 短讯 :mod 紧急
  - 所有 :mod 几乎 (not 几乎所有); 城市 :mod 地区
  - A single token stays whole (贞孝节烈, 维基人, 不战而降-01, 行之有效-01).
- **Hidden predicate + argument.** If a noun-like token pair hides a verb, use the verb with its argument:
  - 水浸 → 浸-01 :ARG2 (水)
  - 山泥 倾泻 → 倾泻-01 :ARG1 (山泥)
  - "五百年一遇" → 遇-01 :aspect habitual :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年)))
- **Name :opN follow the tokens.**
  - "新 时代 传媒 集团" → :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团"
  - "1027 行动" → :op1 "1027" :op2 "行动"
  - "国家 行政 委员会" → three ops
  - Nest places with :part-of, smallest first: city :part-of local-region :part-of province.
- An abbreviation in parentheses after a name: the gold varies. 联合国（UN） was written as extra :ops, but 加拿大视讯委员会（CRTC） → government-organization :name (3 ops) :ARG1-of (identity-91 :ARG2 (organization :name "CRTC")). 简称「中文电视」 → :ARG1-of (简称-01 :ARG2 (name …)), never extra :ops.
- **Every modifier word gets its own node and variable:** `:mod (s1x / 愈发)`, `:quant (s4q / 许多)`, `:degree (s3d / 更)`, `:mod (s6y / 也)`. Never write a bare word (`:mod 也`, `:quant 一些`, `:degree 大幅`). Only digits, strings and attribute values stand bare.
- **Look up every verb and adjective in PropBank and use its numbered ARGs.**
  - Never write :actor, :theme, :undergoer, :experiencer, :recipient on a predicate that has a roleset.
- Never use -00 for a word that has an entry. Common ones: 重创-01, 出现-01, 启动-01, 形容-03 (ARG0, ARG1 entity, ARG2 depicted as), 降-01 (ARG1 theme; 降暴雨 is 降-01, never 降-03), 暂停-01, 恢复-01, 发出-01, 维持-01, 录得-01, 表示-01 (ARG0, ARG1 message, ARG2 hearer), 指-02, 说-01, 落下-01, 写道-01, 需要-01 (ARG1 the needed event: 站点需要关闭 → 需要-01 :ARG1 (关闭-01 :ARG1 站点)).
  - Adjective predicates use their rolesets, with the subject as ARG0: 强大-01, 精良-01, 普遍-01, 严重-01, 大-01, 低-01, 高-02, 突然-01. Do not wrap them in have-mod-91 when a roleset exists.
  - Never write :poss. The role is :possessor.
- **Chinese PropBank often numbers the theme ARG0.** Copy these:
  - 不同-01: ARG0 = both things that differ
  - 来自-01: ARG0 entity, ARG1 source
  - 限于-01: ARG0 theme, ARG1 range
  - 追溯-02: ARG0 thing, ARG1 what it goes back to
  - 设-01: ARG1 thing set up, ARG3 location
  - 批-01: ARG1 thing approved
  - 导致-01: ARG1 cause, ARG2 result
  - 联合-01: ARG0 those who unite
  - 浸泡-01: ARG1 thing soaked, ARG2 liquid
- **Words with no PropBank entry:** try their parts before using -00:
  - 获批 → 批-01
  - 批予 → 批-01 :ARG1 (予-01 …)
  - 启播 → 启-01 :ARG1 (播-01)
  - 改为-01; 改组-01 / 转型-01 with :end-state and :source
- **Copula 是/为 with two nominals → identity-91** (ARG1 subject, ARG2 predicate nominal). This covers "X是一间电视台", "X为牌坊的一种", "Y是另一个重灾区", 这是一个痛苦的决定 and classifications like "是…其中一种". Do not use have-role-91 or include-91 for these.
- **Numeral + classifier:** `:quant N :unit (x / <classifier>)`. Always keep the classifier:
- Numerals written in Chinese characters stay as concept nodes; Arabic digits stay as numbers: 一位考生 → 人 :quant (一) :unit (位); 一种 → :quant (一) :unit (种); 10座 → :quant 10 :unit (座). Demonstrative/quantifier + classifier splits the same way: 这座牌坊 → 牌坊 :quant (这) :unit (座); 这场游戏 → :quant (这) :unit (场); 每个人士 → :quant (每) :unit (个).
  - 一群观察家 → :quant 1 :unit (群)
  - 多个站点 → :quant (多) :unit (个)
  - 两条 频道 → :unit (条)
- **Measured amounts:** do not build distance-quantity or rate-entity. Write the head noun with :quant and :unit: 158.1毫米的每小时雨量 → 雨量 :quant 158.1 :unit (毫米) :frequency (每小时).
- **Comparison words stay as words.** 超过55000座 → :quant (x / 55000 :mod (y / 超过)); 超过三分之一 → :quant (三分之一 :mod (超过)); 超过16小时 → :duration (超过-01 :ARG1 (temporal-quantity …)); 不到40% → :quant (不到-01 :ARG0 (percentage-entity :value 40)). Never write (超过 :op1 N). Avoid more-than and less-than.
- **Pronouns:** if the antecedent is in the SAME sentence, reuse its variable (与其姊妹台 → 姊妹台 :possessor s4c2; 将其牌照 → 牌照 :possessor s19c; 前者/后者 → the variable of the channel they point to). If the antecedent is in an earlier sentence, write (thing / person :refer-person 3rd :refer-number singular) (之 → thing) and link it with :same-entity.
- 该国 / 该邦 → a single node (x / 该国 :refer-number singular), even when tokenized 该 国. 该台 / 这座牌坊 / 这场游戏: the head noun with :mod (该) or :quant (这) :unit (座). Never write `电视台 :refer-person 3rd`.
- **Named-entity types in the gold:**
  - TV stations and media groups → company
  - CRTC, 医管局, 港府, 政务司, 竹篙湾检疫中心 → government-organization
  - 联合国 and its agencies (联合国人道事务协调厅) → international-organization
  - 天文台 → organization (with :mod (气象))
  - 维基新闻 → newspaper
  - Named people → individual-person
  - Named programs and shows → broadcast-program
  - DSE / named exams → test
  - 圣诞, 元旦 → festival
  - 连花清瘟胶囊 → product
  - 台风苏拉, 风暴海葵, 黑雨 → natural-disaster
  - 缅甸内战, 1027行动, 1111行动 → war
  - 缅军, 人民防卫军, 三兄弟联盟, 若开军 → military
  - 台湾, 中国大陆, 加东, 加西, 印缅 → country-region; 中国 → country
  - Streets → road; malls and buildings (时代坊, 黄大仙中心) → building; stations → station
- **Office holders:** person :ARG1-of (have-org-role-92 :ARG2 (org) :ARG3 (title)).
  - 政务司司长陈国基 → individual-person :ARG1-of (have-org-role-92 :ARG2 (government-organization :name 政务司) :ARG3 (司长)).
  - Use :ARG1-of, never :ARG0-of. Do not repeat :ARG1 inside.
  - A plain "作为X编者的他" may be simply 他 :ARG0-of (编者 :mod (维基百科)).
- **以 + language or channel** ("以普通话广播", "以有线电视接收"): use :medium, not :manner. "X语节目" → 节目 :medium (language :name …).
- **Discourse connectives:**
  - 但/然而/但是 → but-91, never and-but. This was violated in every run. It also applies inside a noun phrase: 大片但人口稀少的领土 → 领土 :mod (but-91 :op1 (大片) :op2 (稀少-01 …)).
- 而/则 joining parallel clauses → usually a plain flat `and` (:op1 :op2 :op3 …), not and-contrast; drop 则 as a word. Keep and-contrast only for an explicit opposition.
  - 除了…外 / X外的Y → :subtraction or subtract-91.
  - 尽管 → :concession or have-concession-91 (ARG1 main clause, ARG2 the 尽管 clause).
  - 如 / 例如 / 包括 introducing examples → have-example-91 or :example. "X等Y" → Y :example X, or include-91.
- **Causal links:**
- 因…而 / 由于…所以 / 因为…所以 (a clause opened by 由于/因为 or 因, paired with 所以/而) → have-cause-91 as root (ARG1 result clause, ARG2 cause clause). Seen in zh-t0011 s3, s4, s8; both runs wrongly used have-reason-91.
- 所以 / 因此 / 有见于 with NO 由于/因为 in the sentence → have-reason-91 as the ROOT of the sentence: :ARG1 the result clause(s) (an `and` if several), :ARG2 the reason clause(s). Example: 新时代改变初衷…表示…, 计划因此告吹 → (have-reason-91 :ARG1 告吹 :ARG2 (and 改变 表示)); a sentence-initial 然而 is then dropped.
  - 只有…才 → have-condition-91.
  - A reason that sits inside a clause stays as :cause or :reason.
- **Root of a line that holds two sentences (a 。 inside the line):** the gold writes the root as `and` with :snt1 and :snt2, not multi-sentence.
- **Time words stay as concepts with :op1.** Do not use the abstract `after`/`before`:
  - X后 → (后 :op1 X); X前 / 之前 → (前 :op1 X) / (之前 :op1 X)
  - 截至2024年2月 → :temporal (截至 :op1 (date-entity :year 2024 :month 2))
  - 到2022年 → (到 :op1 date); 直至下午 → (直至 :op1 (下午)); 7日起 → (起 :op1 (date-entity :day 7))
  - Weekday and dayperiod take Chinese word nodes: :weekday (星期五) :dayperiod (下午).
  - Clock time is written `:time 23h44m` (00h15m, 05h30m). Never write "23:44", which breaks the graph.
  - 今日 → (今日), plus a date-entity if a date is given.
- **Adverbs** (亦, 也, 又, 仍, 仍然, 已, 已经, 同样, 都, 遂, 曾, 再度, 重新, 再次, 均, 分别, 相继, 一并, 只, 仅): write :mod (x / <word>) on the event, or :manner for 相继/一并. Do not drop them.
- **Modality:**
  - Never write :modal-strength inside the sentence graphs.
- At document level, the gold puts nearly every event directly under author: (author :full-affirmative X). This includes events reported under 表示/说/指/估计/写道, events inside quotes, and events planned, applied for or intended (计划/申请/无意 + event): those are full-affirmative too, never partial-affirmative. Do not make the speech verb the conceiver.
  - Negated events: :polarity - in the graph and (author :full-negative X).
- 可/可能 → neutral-affirmative. 必须…才能 / 需要: still full-affirmative, with 必须 and 才能 as :mod words. 必须得到准许才能兴建 → 兴建-01 :condition (准许-01 :ARG1-of (得到-01 :mod (必须))) :mod (才能).
- **Temporal triples.** (document-creation-time :before X) means X happened before the document was written.
  - Past events and dates: `(document-creation-time :before X)`, never `:after`.
  - Ongoing states: `(document-creation-time :overlap X)`.
- Only recurrence/generic-law statements and fixed geography (五百年一遇, 一河之隔, 位于) take `(present-reference :overlap X)`. Ordinary descriptive states about things that exist now (X是Y的一种, 形式不同, 有N座, 认为, 包括) take `(document-creation-time :overlap X)`.
  - Link a date to its event with (date :contained event), and link clauses with :overlap / :before / :after.
- **Aspect:**
  - Repeated broadcasting and 服务 → habitual.
  - Single historical acts (approve, found, acquire, move, attack, capture, surrender) → performance.
  - Stative relations, adjectives and identity-91 → state.
  - 计划 → endeavor.
  - Do not use activity for 播放.
- **Possession:**
  - A company's channel → 频道 :part-of company.
  - Assets owned by a company → :possessor.
  - 原属X的牌照 → 牌照 :ARG0-of (属-02 :ARG1 X :mod (原)).
- **Variables:** every node needs its own variable. A node already defined is reused by its variable alone. Define each named entity once per sentence.
- **Coreference:** link later mentions of a recurring entity in LATER sentences with :same-entity (chain or first mention). Event mentions take :same-event. Two mentions in the same sentence (内乱…内乱, 该国…该国, 他们…自己) are one variable reused, never a :coref triple. Never use name nodes, and never write coref roles inside graphs.
- **Temporal links:** give every main clause event its own DCT triple ((document-creation-time :before X) for past events, :overlap for ongoing states), including the events reported under 写道/估计/表示: link them to DCT, not to the speech verb. Do not write triples for date-entity nodes ((DCT :before date) is never in the gold). Event-to-event links (:before/:after) come in addition, only where the text gives an order.
- **Never write a self-loop coref triple** (X :same-entity X). **Never give one node the same role twice**: two things that differ → 不同-01 :ARG0 (and :op1 A :op2 B).
- Verb+preposition tokens with their own rolesets stay whole: 购自-01 (ARG1 thing, ARG2 source), 迁至-01 (ARG1 thing moved, ARG2 destination), 调往-01 (ARG2 destination; 掉往 is a typo of it). 转型为/改组为 → 转型-01 :ARG0 X / 改组-01 :ARG1 X, with :source (old form) and :end-state (new form); never 转型-03 or :goal. 加入 = add into → 加入-02 (ARG1 thing added, ARG2 what it is added to).
- 收费 as a modifier → (收费-01 :aspect state). A country or city before a noun (加拿大一间电视台, 中国中央电视台) → :place (country …), not :mod. Things that belong to a company (历史, 节目, 时段, 牌照, 范围) → :possessor, not :part-of.
- Historical period words → :era, not :mod or :temporal: 中国古代的产物 → 产物 :era (古代 :place (country 中国)); 封建时代 → :era (时代 :mod (封建)); 清代当局 → 当局 :era (清代); 封建社会 → 社会 :era (封建). 中国社会 → 社会 :place (country 中国).
- Superlatives and records → have-degree-91: 最高 → (have-degree-91 :ARG1 X :ARG2 (高) :ARG3 (最)); 新高 → :ARG2 (高) :ARG3 (新); 最高级别 → 级别 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最)). 有纪录以来 → :range (以来 :op1 (纪录)). 每小时 stays one node.
- Negated verb compounds → the positive verb + :polarity -: 达不到 → 达到-01 :polarity -; 无需上班 → 上班-01 :polarity -. 不同 was also written 同-01 :ARG0 X :polarity - in the gold.
- An organization name preceded by its full location chain is one name: 中华人民共和国湖南省衡阳县文物局 → government-organization :name (:op1 "中华" … :op6 "文物局"), not nested places. A generic word with a modifier is not a name: 北洋政府 → (政府 :mod (北洋)); 国民政府 → (国民政府).
- **Counted people/things with a big or vague number** (1760万人, 160万人, 4万多人, 数万人): write `have-quant-91 :ARG2 (x / 1760万) :unit (y / 人)` (the number as a concept node spelled as written), used in the argument slot: 需要-01 :ARG0 (have-quant-91 :ARG2 (1760万) :unit (人)). Never `person :quant 17600000`.
- **Aspectual verbs 开始/继续 + verb:** the main verb is the node and the aspectual verb hangs under it with :ARG1-of: 开始面临问题 → 面临-01 :ARG1-of (开始-01 :aspect performance); 开始联合 → 联合-01 :ARG0 X :ARG1-of (开始-01); 继续进行 → 进行-01 :ARG1 X :ARG1-of (继续-01). Do not make 开始-01/继续-01 the head, and do not drop 进行.
- **Clauses in temporal sequence** (A, 然后/随后 B; A 后 继续 B; 联合起来，向…发起进攻) → root `consecutive` :op1 A :op2 B, not `and`.
- **Event nouns and adverbs with rolesets:** 政变 → 政变-01 (:aspect performance) in every mention; 2021年至今 → 至今-01 :op1 (date-entity :year 2021); 冲突/内乱 escalating → 升级-02; 大幅 → :extent (大幅); 拥有 (possession) → have-91; 高 → 高-02 (never 高-01), with 可能/要 kept as :mod words.

## Edits so far (most recent last)

- applied add: gold used 收费-01, :place country and :possessor in s1, s5, s25, s30 and s31
- applied modify: gold used identity-91 for CRTC and 简称-01 for the short name in this document
- applied modify: gold used have-cause-91 for 由于/因为…所以 in three sentences
- applied modify: remove conflict with the have-cause-91 rule for 因为…所以
- applied modify: gold used DCT :overlap for descriptive states in zh-t0011; runs overused present-reference
- applied modify: gold writes 一/这/每 as quant nodes with the classifier as unit
- applied add: gold used :era in zh-t0011 s1, s3, s7, s8, s24
- applied add: gold built have-degree-91 for 最高/新高 in zh-t0016 s5, s7, s9
- applied add: runs wrote 达不到-00 and 无需-00; gold used positive verb with polarity
- applied modify: runs gave partial-affirmative under 必须; gold full-affirmative with :condition
- applied modify: both runs used 降-03 again; runs made 站点 ARG0 of 需要
- applied add: gold used one name with six ops in zh-t0011 s12 and no NE for 北洋政府/国民政府
- applied add: gold used have-quant-91 in zh-t0017 s4, s5, s8; both runs wrote person :quant
- applied modify: both runs wrote 超过 :op1 N in zh-t0017 s4 and s9
- applied add: gold in zh-t0017 s6, s13, s16; runs made 开始/继续 the head
- applied add: gold used consecutive in zh-t0017 s6 and s16
- applied add: runs wrote 政变/至今 as nouns, 升级-01, :degree 大幅 and 高-01 in zh-t0017
- applied modify: gold wrote 该国/该邦 as one node in zh-t0017 s11, s12, s13; runs wrote 国 :mod 该
- applied modify: both runs wrote same-sentence coref triples in zh-t0017 s1 and s11
- applied modify: zh-t0017 gold links each event to DCT; run 2 linked dates and runs chained to the speech verb

The practice material is given to you in 3 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0003)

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
            :quant (s1q / 一)
            :unit (s1u / 间)
            :mod (s1s / 收费-01
                :aspect state)
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :ARG1 (s1h / 时段
            :quant (s1d / 大部分))
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1m / 设-01
        :ARG0 s1c
        :ARG1 (s1e / 时段
            :mod (s1j / 节目)
            :medium (s1o / and
                :op1 (s1l2 / language
                    :name (s1n4 / name :op1 "韩语"))
                :op2 (s1l3 / language
                    :name (s1n5 / name :op1 "越南语"))))
        :aspect habitual))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2s / 股东
            :possessor (s2t / 台
                :mod (s2x / 该))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2b / 大)
                :ARG3 (s2z / 最)))
        :ARG2 (s2g / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2c / 子公司
                    :possessor (s2g2 / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2h2 / 总部
            :possessor s2g)
        :ARG3 (s2l / city
            :name (s2n3 / name :op1 "列治文")
            :part-of (s2r / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2p / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设-01
        :ARG0 s2g
        :ARG1 (s2m / 分部)
        :ARG3 (s2l2 / city
            :name (s2n6 / name :op1 "列治文山")
            :part-of (s2r2 / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设-01
        :ARG0 (s3t / 台
            :mod (s3x / 该))
        :ARG1 (s3p / 频道
            :quant (s3q / 两)
            :unit (s3u / 条))
        :temporal (s3n / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3p
        :ARG2 (s3b / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :mod (s3o / 台
                    :quant 1)
                :ARG0-of (s3p1 / 播放-01
                    :medium (s3d / 标清)
                    :aspect habitual))
            :op2 (s3h / 频道
                :name (s3n2 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG0-of (s3p2 / 播放-01
                    :medium (s3g / 高清)
                    :aspect habitual)))
        :mod (s3f / 分别)
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :place (s3w / 全国)
        :medium (s3e / and
            :op1 (s3e1 / 电视
                :mod (s3y / 有线))
            :op2 (s3e2 / 电视
                :mod (s3y2 / 宽带))
            :op3 (s3e3 / 电视
                :mod (s3y3 / 卫星)))
        :mod (s3k / 可)
        :aspect habitual)
    :op4 (s3v / 播放-01
        :ARG0 s3h
        :place (s3sy / 系统
            :mod (s3y4 / 电视)
            :mod (s3y5 / 宽带)
            :possessor (s3c / company
                :name (s3n3 / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3ch / 初期
            :mod (s3qb / 启-01
                :ARG1 (s3bo / 播-01)))
        :mod (s3ze / 则)
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4u / and
            :op1 (s4f / 频道
                :quant (s4q / 两)
                :unit (s4un / 条)
                :possessor (s4c / company
                    :name (s4n0 / name :op1 "城市" :op2 "电视")))
            :op2 (s4m / 频道
                :mod (s4z / 主)
                :possessor (s4n / company
                    :name (s4n1 / name :op1 "新" :op2 "时代" :op3 "电视")
                    :ARG1-of (s4i / identity-91
                        :ARG2 (s4s / 姊妹台
                            :possessor s4c)))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4f
        :place (s4w / 全国)
        :mod (s4g / 各自)
        :medium (s4x / 讯号
            :mod (s4t / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :polarity -
        :ARG1 (s4l / and
            :op1 (s4v1 / 版
                :mod (s4j / country-region
                    :name (s4n2 / name :op1 "加东")))
            :op2 (s4v2 / 版
                :mod (s4j2 / country-region
                    :name (s4n3 / name :op1 "加西"))))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5v / city
            :name (s5n3 / name :op1 "温哥华")))
    :mod (s5k / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6f / 创办-01
        :ARG0 (s6l / individual-person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6x / 该))
        :aspect performance)
    :op2 (s6g / 发放-01
        :ARG0 (s6c / government-organization
            :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
            :ARG1-of (s6i / identity-91
                :ARG2 (s6o / organization
                    :name (s6n3 / name :op1 "CRTC"))))
        :ARG1 (s6p / 牌照
            :mod (s6m1 / 地区性)
            :mod (s6m2 / 收费)
            :mod (s6m3 / 电视))
        :recipient s6t
        :temporal (s6d / date-entity
            :year 1982)
        :mod (s6h / 获)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6b / 播-01
            :ARG0 s6t)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod (s7b0 / 广播)
            :possessor (s7w / company
                :name (s7n0 / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7n1 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7c / 社群
            :part (s7z / 族裔
                :mod (s7m / 少数))
            :place (s7n / 省内))
        :medium (s7y / 语言
            :example (s7o / and
                :op1 (s7l1 / language
                    :name (s7n2 / name :op1 "粤语"))
                :op2 (s7l2 / language
                    :name (s7n3 / name :op1 "国语"))
                :op3 (s7l3 / language
                    :name (s7n4 / name :op1 "旁遮普语"))))
        :aspect habitual)
    :op3 (s7e / 设-01
        :ARG1 (s7h / 总部
            :possessor s7w)
        :ARG3 (s7d / road
            :name (s7n5 / name :op1 "市甘比街")
            :place (s7v / city
                :name (s7n6 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :polarity -
        :ARG1 (s8b / 播放-01
            :ARG0 (s8t / 台
                :mod (s8x / 该))
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8r / 收入
            :possessor s8t)
        :ARG1 (s8f / 收费-01
            :ARG1 (s8h / 户
                :mod (s8z / 定义)))
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8k / 限制-01
            :mod (s8c / 此))
        :temporal (s8e / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9n0 / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9p / 牌照
            :mod (s9m1 / 全国性)
            :mod (s9m2 / 中文)
            :mod (s9m3 / 收费)
            :mod (s9m4 / 电视))
        :ARG2 (s9c / government-organization
            :name (s9n1 / name :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9a / 批-01
        :ARG0 (s9g / 当局)
        :ARG1 (s9y / 予-01
            :ARG1 (s9p2 / 牌照
                :mod (s9t / 此))
            :ARG2 (s9k / company
                :name (s9n2 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9j / 简称-01
                    :ARG2 (s9n3 / name :op1 "中文" :op2 "电视"))
                :ARG1-of (s9f / 创办-01
                    :ARG0 (s9z / individual-person
                        :name (s9n4 / name :op1 "章建国")
                        :ARG1-of (s9r / have-rel-role-92
                            :ARG2 (s9q / individual-person
                                :name (s9n5 / name :op1 "章小蕙"))
                            :ARG3 (s9fa / 父)))
                    :place (s9d2 / city
                        :name (s9n6 / name :op1 "多伦多"))
                    :aspect performance)))
        :temporal (s9d3 / date-entity
            :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10a / and
        :op1 (s10j / 加入-02
            :ARG0 (s10g / 当局)
            :ARG1 (s10c / 条款)
            :ARG2 (s10l / 牌照
                :possessor (s10w0 / company
                    :name (s10n0 / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :op2 (s10i / 限制-01
            :ARG0 s10c
            :ARG1 (s10lu / 落地-01
                :polarity -
                :ARG0 (s10t / 台
                    :mod (s10x / 该))
                :place (s10p / province
                    :name (s10n1 / name :op1 "卑诗省"))
                :temporal (s10n / 内
                    :op1 (s10y / 年
                        :quant (s10q / 两))
                    :op2 (s10qb / 启-01
                        :ARG1 (s10bo / 播-01)))
                :mod (s10mc / 能)
                :aspect state)
            :aspect state)
        :op3 (s10lg / 令-01
            :ARG0 s10c
            :ARG1 (s10m / 维持-01
                :ARG0 (s10w / company
                    :name (s10n2 / name :op1 "世界" :op2 "电视"))
                :ARG1 (s10d / 地位
                    :possessor s10w
                    :mod (s10v / 电视台
                        :mod (s10u / 唯一)
                        :mod (s10zh / 中文)
                        :place (s10sn / 省内)))
                :mod (s10de / 得以)
                :aspect state)
            :aspect performance))
    :ARG2 (s10b / and
        :op1 (s10cq / 处于-01
            :ARG0 (s10ye / 业正
                :mod (s10gb / 广播)
                :mod (s10dv / 电视)
                :mod (s10zw / 中文)
                :place (s10ca / country
                    :name (s10n3 / name :op1 "加拿大")))
            :ARG1 (s10st / 阶段
                :mod (s10qs / 起步))
            :temporal (s10dn / 当年)
            :aspect state)
        :op2 (s10rw / 认为-01
            :ARG0 s10g
            :ARG1 (s10zc / 支持-01
                :ARG0 (s10dq / 地区
                    :mod (s10vg / 温哥华))
                :ARG1 (s10tv / 电视台
                    :quant (s10q2 / 两)
                    :unit (s10u2 / 间)
                    :mod (s10zw2 / 中文)
                    :ARG0-of (s10jz / 竞争-01
                        :mod (s10xh / 相互)
                        :aspect state))
                :mod (s10ny / 难以)
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 宣布-01
        :ARG0 (s11u / and
            :op1 (s11g / company
                :name (s11n0 / name :op1 "新" :op2 "时代" :op3 "集团")
                :possessor (s11f / individual-person
                    :name (s11n1 / name :op1 "冯永发")
                    :ARG1-of (s11i / identity-91
                        :ARG2 (s11b / 商人
                            :mod (s11h / 华裔)
                            :place (s11v / city
                                :name (s11n2 / name :op1 "温哥华"))))))
            :op2 (s11tv / company
                :name (s11n3 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11s / 收购-01
            :ARG0 s11u
            :ARG1 (s11z / 资产
                :possessor (s11c / company
                    :name (s11n4 / name :op1 "中文" :op2 "电视")))
            :manner (s11ch / 斥资-00
                :ARG1 (s11m / 万
                    :quant 925
                    :unit (s11jy / 加元)))
            :aspect performance)
        :temporal (s11d / date-entity
            :year 1992)
        :aspect performance)
    :op2 (s11y / 收购-01
        :ARG0 s11u
        :ARG1 (s11gt / company
            :name (s11n5 / name :op1 "国泰" :op2 "电视"))
        :extent (s11w / 万
            :quant 380
            :unit (s11yu / 元))
        :mod (s11tx / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12p / 批准-01
        :ARG0 (s12g / government-organization
            :name (s12n0 / name :op1 "CRTC"))
        :ARG1 (s12j / 交易
            :quant (s12q / 两)
            :unit (s12u / 项))
        :temporal (s12d / and
            :op1 (s12d1 / date-entity
                :year 1993
                :month 10)
            :op2 (s12d2 / date-entity
                :year 1993
                :month 12))
        :mod (s12f / 分别)
        :aspect performance)
    :op2 (s12k / 进行-01
        :ARG0 (s12t / 台
            :quant (s12q2 / 两))
        :ARG1 (s12a / and
            :op1 (s12r1 / 改组-01
                :ARG1 (s12l1 / 牌照
                    :mod (s12m1 / 地区性)
                    :mod (s12m2 / 电视)
                    :ARG0-of (s12s1 / 属-02
                        :ARG1 (s12c1 / company
                            :name (s12n1 / name :op1 "国泰" :op2 "电视"))
                        :mod (s12y1 / 原)))
                :end-state (s12e1 / company
                    :name (s12n2 / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :op2 (s12r2 / 改组-01
                :ARG1 (s12l2 / 牌照
                    :mod (s12m3 / 全国性)
                    :mod (s12m4 / 电视)
                    :ARG0-of (s12s2 / 属-02
                        :ARG1 (s12c2 / company
                            :name (s12n3 / name :op1 "中文" :op2 "电视"))
                        :mod (s12y2 / 原)))
                :end-state (s12e2 / company
                    :name (s12n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
                :mod (s12z / 则)
                :aspect performance))
        :mod (s12y / 亦)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13l / 限于-01
            :ARG0 (s13g / 广播-01
                :ARG0 (s13c / company
                    :name (s13n0 / name :op1 "城市" :op2 "电视"))
                :aspect habitual)
            :ARG1 (s13y / 以内
                :op1 (s13p / province
                    :name (s13n1 / name :op1 "卑诗省")))
            :ARG1-of (s13j / 继续-01)
            :temporal (s13h / 后
                :op1 (s13gz / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13yy / 语言
                :mod (s13fw / 服务)
                :mod (s13zy / 主要))
            :ARG2 (s13u / and
                :op1 (s13l1 / language
                    :name (s13n2 / name :op1 "粤语"))
                :op2 (s13l2 / language
                    :name (s13n3 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13f / 播放-01
            :ARG0 s13c
            :ARG1 (s13jm / 节目
                :possessor (s13at / company
                    :name (s13n4 / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13ks / 开始-01
                :aspect performance)
            :aspect habitual))
    :ARG2 (s13z / 制作-01
        :ARG0 s13c
        :ARG1 (s13jm2 / 节目
            :quant (s13q / 一些)
            :mod (s13bd / 本地))
        :mod (s13ye / 也)
        :mod (s13hui / 会)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14j / 计划-01
    :ARG0 (s14g / company
        :name (s14n0 / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14s / 售予-00
        :ARG1 (s14c / company
            :name (s14n1 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n2 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14z / 集中-01
            :ARG0 s14g
            :ARG1 (s14f / 发展-01
                :ARG1 (s14x / company
                    :name (s14n3 / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect process)
            :aspect process)
        :aspect performance)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15j / 计划-01
    :ARG0 (s15r / company
        :name (s15n0 / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15z / 转型-01
            :ARG0 (s15t / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 台
                :mod (s15m1 / 有线)
                :mod (s15m2 / 电视))
            :end-state (s15p / 频道
                :mod (s15m3 / 地面)
                :mod (s15m4 / 广播))
            :aspect performance)
        :op2 (s15i / 加入-02
            :ARG1 (s15d / 电视节目
                :mod (s15l / 语言)
                :quant 11
                :unit (s15u / 种))
            :aspect performance))
    :temporal (s15dn / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16r / have-reason-91
    :ARG1 (s16g / 告吹-01
        :ARG1 (s16jh / 计划-01
            :aspect endeavor)
        :aspect performance)
    :ARG2 (s16a / and
        :op1 (s16b / 改变-01
            :ARG0 (s16x / company
                :name (s16n0 / name :op1 "新" :op2 "时代"))
            :ARG1 (s16c / 初衷)
            :temporal (s16h / 后来)
            :aspect performance)
        :op2 (s16s / 表示-01
            :ARG0 s16x
            :ARG1 (s16w / 无意-01
                :ARG0 s16x
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16p / 牌照
                        :possessor (s16t / company
                            :name (s16n1 / name :op1 "城市" :op2 "电视")))
                    :aspect performance)
                :aspect state)
            :place (s16ts / 听证会
                :mod (s16o / government-organization
                    :name (s16n2 / name :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17j / 进行-01
            :ARG0 (s17c / company
                :name (s17n0 / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17g / 改革-01
                :aspect performance)
            :mod (s17zd / 再度)
            :aspect performance)
        :op2 (s17z / 转型-01
            :ARG0 s17c
            :end-state (s17p / 频道
                :quant (s17q / 一)
                :unit (s17u / 个)
                :mod (s17qu / 全)
                :medium (s17l / language
                    :name (s17n1 / name :op1 "普通话")))
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :aspect performance)
        :op3 (s17y / 转移-01
            :ARG1 (s17dx / 对象
                :possessor s17c)
            :source (s17ym1 / 移民
                :mod (s17xg / 香港)
                :ARG0-of (s17jg / 讲-01
                    :ARG1 (s17l2 / language
                        :name (s17n2 / name :op1 "粤语"))))
            :end-state (s17u2 / and
                :op1 (s17ym2 / 移民
                    :mod (s17zg / country
                        :name (s17n3 / name :op1 "中国"))
                    :ARG0-of (s17jg2 / 讲-01
                        :ARG1 (s17l3 / language
                            :name (s17n4 / name :op1 "普通话"))))
                :op2 (s17ym3 / 移民
                    :mod (s17tw / country-region
                        :name (s17n5 / name :op1 "台湾"))
                    :ARG0-of (s17jg3 / 讲-01
                        :ARG1 s17l3)))
            :aspect performance)
        :op4 (s17k / 改为-01
            :ARG1 s17c
            :end-state (s17f / 播放-01
                :ARG0 s17c
                :ARG1 (s17jm / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17tv / 电视台
                            :place (s17pl / and
                                :op1 (s17dl / country-region
                                    :name (s17n6 / name :op1 "中国" :op2 "大陆"))
                                :op2 (s17tw2 / country-region
                                    :name (s17n7 / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17zj / 增加-01
        :ARG1 (s17ym / 移民
            :ARG0-of (s17ly / 来自-01
                :ARG1 (s17pl2 / and
                    :op1 (s17zg2 / country
                        :name (s17n8 / name :op1 "中国"))
                    :op2 (s17tw3 / country-region
                        :name (s17n9 / name :op1 "台湾"))))
            :ARG0-of (s17cao / 操-01
                :ARG1 (s17pt / language
                    :name (s17n10 / name :op1 "普通话"))))
        :mod (s17zj2 / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG0 (s18x / company
            :name (s18n0 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18s / 市场
            :mod (s18dv / 电视)
            :possessor (s18y / 移民
                :mod (s18yy / 粤语)
                :mod (s18xg / 香港)))
        :mod (s18z / 则)
        :aspect performance)
    :op2 (s18g / 调往-01
        :ARG1 (s18jm / 节目
            :quant (s18bf / 部分
                :mod (s18xi / 小))
            :possessor (s18at / company
                :name (s18n1 / name :op1 "亚洲" :op2 "电视")
                :place (s18hk / country-region
                    :name (s18n2 / name :op1 "香港"))))
        :ARG2 s18x
        :purpose (s18b / 播放-01
            :ARG0 s18x
            :ARG1 s18jm
            :aspect habitual)
        :mod (s18yi / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19s / 申请-01
    :ARG0 (s19c / company
        :name (s19n0 / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19p / 牌照
            :possessor s19c)
        :source (s19d1 / 电视
            :mod (s19m1 / 地区性)
            :mod (s19m2 / 收费-01
                :aspect state))
        :end-state (s19d2 / 电视
            :mod (s19m3 / 全国性)
            :mod (s19m4 / 收费-01
                :aspect state))
        :aspect performance)
    :ARG2 (s19o / government-organization
        :name (s19n1 / name :op1 "CRTC"))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity
            :year 2001
            :month 5)
        :aspect performance)
    :op2 (s20b / 播放-01
        :ARG0 (s20c / company
            :name (s20n0 / name :op1 "城市" :op2 "电视"))
        :ARG1-of (s20k / 开始-01
            :aspect performance)
        :place (s20w / 全国)
        :temporal (s20y / 同年)
        :temporal (s20q / date-entity
            :season (s20qj / 秋季))
        :mod (s20yi / 亦)
        :aspect habitual))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21z / 总部
            :possessor (s21t / 台
                :mod (s21x / 该))
            :place (s21v / city
                :name (s21n0 / name :op1 "温哥华")
                :mod (s21xi / 加西)))
        :ARG2 (s21m / building
            :name (s21n1 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21s / 属-02
                :ARG0 s21m
                :ARG1 (s21g / company
                    :name (s21n2 / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21tg / 同)))
        :source (s21j / 址
            :mod (s21ji / 旧)
            :place (s21r / road
                :name (s21n3 / name :op1 "百老汇" :op2 "西街")
                :place (s21c / city
                    :name (s21n4 / name :op1 "温哥华"))))
        :companion (s21e / company
            :name (s21n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :aspect performance)
    :op2 (s21y / 采用-01
        :ARG0 s21z
        :ARG1 (s21f / 用具
            :mod (s21sy / 摄影)
            :mod (s21zs / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22s / 申请-01
        :ARG0 (s22c / company
            :name (s22n0 / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22g / 创办-01
            :ARG0 s22c
            :ARG1 (s22p / 频道
                :quant (s22q / 另一)
                :unit (s22u / 条)
                :mod (s22m1 / 全国性)
                :mod (s22m2 / 收费)
                :mod (s22m3 / 电视))
            :aspect performance)
        :ARG2 (s22o / government-organization
            :name (s22n1 / name :op1 "CRTC"))
        :manner (s22my / 名义
            :mod (s22t / product
                :name (s22n2 / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22d / date-entity
            :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22c
        :ARG1 (s22jm / 节目
            :mod (s22l / language
                :name (s22n3 / name :op1 "普通话")))
        :mod (s22zy / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23c / 曾)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :polarity -
        :ARG1 (s23bo / 播-01
            :ARG0 (s23t / 台
                :mod (s23x / 该)))
        :mod (s23y / 一直)
        :mod (s23w / 未能)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24c / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24x / company
            :name (s24n0 / name :op1 "新" :op2 "时代"))
        :ARG1 (s24g / 创办-01
            :ARG0 s24x
            :ARG1 (s24t / product
                :name (s24n1 / name :op1 "Talentvision" :op2 "II"))
            :aspect performance)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :mod (s24z / 遂)
        :mod (s24cx / 重新)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 (s24s2 / 申请-01
            :aspect performance)
        :temporal (s24d2 / date-entity
            :year 2013
            :month 2)
        :mod (s24zc / 再次)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG1 (s24bo / 播-01
            :ARG0 s24x)
        :manner (s24my / 名义
            :mod (s24h / 频道
                :name (s24n2 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :mod (s24zi / 再)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25b / 播放-01
    :ARG0 (s25p / 频道
        :mod (s25z / 主)
        :possessor (s25c / company
            :name (s25n0 / name :op1 "城市" :op2 "电视")))
    :ARG1 (s25d / 电视剧
        :quant (s25q / 三)
        :unit (s25u / 套)
        :ARG1-of (s25g / 购自-01
            :ARG2 (s25a / and
                :op1 (s25dl / country-region
                    :name (s25n1 / name :op1 "中国" :op2 "大陆"))
                :op2 (s25tw / country-region
                    :name (s25n2 / name :op1 "台湾")))
            :mod (s25zy / 主要)
            :aspect performance))
    :temporal (s25n / 现时)
    :frequency (s25m / 每天)
    :mod (s25zd / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26b / 播放-01
    :ARG1 (s26d / 电视剧
        :mod (s26x / 该)
        :quant (s26q / 三)
        :unit (s26u / 文件))
    :frequency (s26m / 每天)
    :frequency (s26c / 两次)
    :purpose (s26a / and
        :op1 (s26p / 配合-01
            :ARG1 (s26f / 覆盖-01
                :ARG0 (s26t / 台
                    :mod (s26tx / 该))
                :ARG1 (s26l / 岸
                    :quant (s26q2 / 两)
                    :mod (s26dx / 东西))
                :medium (s26xh / 讯号
                    :mod (s26dy / 单一))
                :aspect state)
            :aspect performance)
        :op2 (s26y / 迎合-01
            :ARG0 s26b
            :ARG1 (s26g / 观众
                :mod (s26s / 时区
                    :ARG1-of (s26bt / 不同-01)))
            :aspect state))
    :mod (s26yi / 亦)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27h / have-91
    :ARG1 (s27c / company
        :name (s27n0 / name :op1 "城市" :op2 "电视"))
    :ARG2 (s27j / 节目
        :mod (s27dv / 电视)
        :mod (s27zz / 自制-01
            :aspect state))
    :purpose (s27m / 满足-01
        :ARG0 s27c
        :ARG1 (s27t / 条款
            :mod (s27bd / 本地)
            :mod (s27zu / 制作)
            :ARG1-of (s27d / 定下-01
                :ARG0 (s27o / government-organization
                    :name (s27n1 / name :op1 "CRTC"))
                :aspect performance))
        :aspect state)
    :subtraction (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27j2 / 节目
            :mod (s27dv2 / 电视))
        :source (s27hw / 海外)
        :aspect habitual)
    :mod (s27yi / 亦)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28p / 节目
            :name (s28n0 / name :op1 "晚间" :op2 "新闻")
            :mod (s28zz / 自制)
            :mod (s28xw / 新闻)
            :possessor (s28c / company
                :name (s28n1 / name :op1 "城市" :op2 "电视")))
        :temporal (s28n / 现时)
        :temporal (s28d / date-entity
            :time 19h30m)
        :frequency (s28m / 每晚)
        :aspect habitual)
    :op2 (s28i / identity-91
        :ARG1 (s28l / 长度
            :mod (s28jm / 节目)
            :temporal (s28gz / 工作日))
        :ARG2 (s28h / 小时
            :quant (s28q / 一))
        :aspect state)
    :op3 (s28i2 / identity-91
        :ARG1 (s28l2 / 长度
            :mod (s28jm2 / 节目)
            :temporal (s28zm / 周末))
        :ARG2 (s28bh / 半小时)
        :mod (s28ze / 则)
        :aspect state)
    :op4 (s28r / 回放-01
        :ARG1 s28p
        :temporal (s28dw / 当晚)
        :temporal (s28d2 / date-entity
            :time 23h30m)
        :temporal (s28u / and
            :op1 (s28d3 / date-entity
                :weekday (s28w1 / 星期六)
                :time 23h40m)
            :op2 (s28d4 / date-entity
                :weekday (s28w2 / 星期日)
                :time 23h50m))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29z / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29s / 直播室
            :place (s29m / building
                :name (s29n0 / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29p / and
            :op1 (s29p1 / individual-person
                :name (s29n1 / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person
                :name (s29n2 / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person
                :name (s29n3 / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :manner (s29l / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30y / 引入-01
        :ARG0 (s30c / company
            :name (s30n0 / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 节目
            :mod (s30x / 新闻)
            :possessor (s30u / and
                :op1 (s30c1 / company
                    :name (s30n1 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30c2 / company
                    :name (s30n2 / name :op1 "TVBS")
                    :place (s30tw / country-region
                        :name (s30n3 / name :op1 "台湾")))))
        :medium (s30jz / 技术
            :mod (s30wx / 卫星))
        :mod (s30yi / 亦)
        :aspect habitual)
    :op2 (s30b / 播出-01
        :ARG1 s30j
        :temporal (s30s / 时间
            :mod (s30xl / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30k / 节目
            :mod (s30zl / 种类)
            :mod (s30qt / 其它)
            :example (s30e / and
                :op1 (s30p1 / broadcast-program
                    :name (s30n4 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                :op2 (s30p2 / broadcast-program
                    :name (s30n5 / name :op1 "城市" :op2 "大" :op3 "视界"))
                :op3 (s30p3 / broadcast-program
                    :name (s30n6 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                :op4 (s30p4 / broadcast-program
                    :name (s30n7 / name :op1 "枫华" :op2 "博览"))
                :op5 (s30p5 / broadcast-program
                    :name (s30n8 / name :op1 "都市" :op2 "有约"))
                :op6 (s30p6 / broadcast-program
                    :name (s30n9 / name :op1 "新" :op2 "枫采"))
                :op7 (s30p7 / broadcast-program
                    :name (s30n10 / name :op1 "家国" :op2 "纵横"))
                :op8 (s30p8 / broadcast-program
                    :name (s30n11 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情"))))
        :mod (s30yi2 / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j / 介乎-01
        :ARG0 (s31s / 时段
            :mod (s31jm / 节目)
            :mod (s31l / language
                :name (s31n0 / name :op1 "韩语"))
            :possessor (s31c / company
                :name (s31n1 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31b / between
            :op1 (s31d1 / date-entity
                :time 10h00m)
            :op2 (s31d2 / date-entity
                :time 12h00m))
        :aspect state)
    :op2 (s31j2 / 介乎-01
        :ARG0 (s31p / 播放-01
            :ARG1 (s31jm2 / 节目
                :mod (s31l2 / language
                    :name (s31n2 / name :op1 "越南语")))
            :aspect habitual)
        :ARG1 (s31b2 / between
            :op1 (s31d3 / date-entity
                :time 01h30m)
            :op2 (s31d4 / date-entity
                :time 04h00m))
        :mod (s31z / 则)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1m)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2f)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3v)
               (document-creation-time :overlap s3p1)
               (document-creation-time :overlap s3p2)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4p)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6f)
               (document-creation-time :before s6g)
               (document-creation-time :before s6q)
               (s6f :before s6g)
               (s6g :before s6q)
               (s6d :contained s6g)
               (document-creation-time :overlap s7l)
               (document-creation-time :overlap s7s)
               (document-creation-time :overlap s7e)
               (document-creation-time :before s8y)
               (document-creation-time :before s8l)
               (document-creation-time :before s8q)
               (s8e :contained s8q)
               (document-creation-time :before s9s)
               (document-creation-time :before s9a)
               (document-creation-time :before s9f)
               (s9d :contained s9s)
               (s9d3 :contained s9a)
               (s9s :before s9a)
               (document-creation-time :before s10j)
               (document-creation-time :before s10i)
               (document-creation-time :before s10lg)
               (document-creation-time :before s10m)
               (document-creation-time :before s10cq)
               (document-creation-time :before s10rw)
               (document-creation-time :before s10zc)
               (document-creation-time :before s10lu)
               (document-creation-time :before s11x)
               (document-creation-time :before s11s)
               (document-creation-time :before s11y)
               (s11d :contained s11x)
               (document-creation-time :before s12p)
               (document-creation-time :before s12k)
               (document-creation-time :before s12r1)
               (document-creation-time :before s12r2)
               (s12d1 :contained s12p)
               (s12d2 :contained s12p)
               (s12p :before s12k)
               (document-creation-time :before s13l)
               (document-creation-time :before s13g)
               (document-creation-time :before s13f)
               (document-creation-time :before s13z)
               (s12k :before s13l)
               (document-creation-time :before s14j)
               (document-creation-time :before s14s)
               (s14d :contained s14j)
               (document-creation-time :before s15j)
               (document-creation-time :before s15z)
               (document-creation-time :before s15i)
               (document-creation-time :before s16g)
               (document-creation-time :before s16b)
               (document-creation-time :before s16s)
               (document-creation-time :before s16w)
               (document-creation-time :before s16f)
               (s16b :before s16s)
               (document-creation-time :before s17j)
               (document-creation-time :before s17z)
               (document-creation-time :before s17y)
               (document-creation-time :before s17k)
               (document-creation-time :before s17zj)
               (document-creation-time :before s17f)
               (s17d :contained s17z)
               (document-creation-time :before s18d)
               (document-creation-time :before s18g)
               (document-creation-time :before s18b)
               (document-creation-time :before s19s)
               (document-creation-time :before s19g)
               (s19d :contained s19s)
               (document-creation-time :before s20p)
               (document-creation-time :before s20s)
               (document-creation-time :before s20b)
               (s20d :contained s20p)
               (s20p :before s20b)
               (document-creation-time :before s21q)
               (document-creation-time :before s21y)
               (s21d :contained s21q)
               (document-creation-time :before s22s)
               (document-creation-time :before s22g)
               (document-creation-time :overlap s22b)
               (s22d :contained s22s)
               (document-creation-time :before s23p)
               (document-creation-time :before s23s)
               (document-creation-time :before s23q)
               (s23d :contained s23p)
               (document-creation-time :before s24s)
               (document-creation-time :before s24g)
               (document-creation-time :before s24p)
               (document-creation-time :before s24s2)
               (document-creation-time :before s24q)
               (document-creation-time :before s24bo)
               (s24d :contained s24s)
               (s24d2 :contained s24p)
               (s24d3 :contained s24q)
               (s24s :before s24p)
               (s24p :before s24q)
               (document-creation-time :overlap s25b)
               (document-creation-time :before s25g)
               (document-creation-time :overlap s26b)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s26f)
               (document-creation-time :overlap s26y)
               (document-creation-time :overlap s27h)
               (document-creation-time :overlap s27m)
               (document-creation-time :overlap s27g)
               (document-creation-time :before s27d)
               (document-creation-time :overlap s28b)
               (document-creation-time :overlap s28i)
               (document-creation-time :overlap s28i2)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s29z)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30y)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31j)
               (document-creation-time :overlap s31j2)
               (document-creation-time :overlap s31p))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1m)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3v)
            (author :full-affirmative s3p1)
            (author :full-affirmative s3p2)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4e)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6f)
            (author :full-affirmative s6g)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e)
            (author :full-negative s8y)
            (author :full-affirmative s8l)
            (author :full-affirmative s8q)
            (author :full-affirmative s9s)
            (author :full-affirmative s9a)
            (author :full-affirmative s9f)
            (author :full-affirmative s10j)
            (author :full-affirmative s10i)
            (author :full-negative s10lu)
            (author :full-affirmative s10lg)
            (author :full-affirmative s10m)
            (author :full-affirmative s10cq)
            (author :full-affirmative s10rw)
            (author :full-affirmative s10zc)
            (author :full-affirmative s10jz)
            (author :full-affirmative s11x)
            (author :full-affirmative s11s)
            (author :full-affirmative s11y)
            (author :full-affirmative s12p)
            (author :full-affirmative s12k)
            (author :full-affirmative s12r1)
            (author :full-affirmative s12r2)
            (author :full-affirmative s13l)
            (author :full-affirmative s13g)
            (author :full-affirmative s13i)
            (author :full-affirmative s13f)
            (author :full-affirmative s13z)
            (author :full-affirmative s14j)
            (author :full-affirmative s14s)
            (author :full-affirmative s14z)
            (author :full-affirmative s14f)
            (author :full-affirmative s15j)
            (author :full-affirmative s15z)
            (author :full-affirmative s15i)
            (author :full-affirmative s16g)
            (author :full-affirmative s16b)
            (author :full-affirmative s16s)
            (author :full-affirmative s16w)
            (author :full-affirmative s16f)
            (author :full-affirmative s17j)
            (author :full-affirmative s17g)
            (author :full-affirmative s17z)
            (author :full-affirmative s17y)
            (author :full-affirmative s17k)
            (author :full-affirmative s17f)
            (author :full-affirmative s17zj)
            (author :full-affirmative s18d)
            (author :full-affirmative s18g)
            (author :full-affirmative s18b)
            (author :full-affirmative s19s)
            (author :full-affirmative s19g)
            (author :full-affirmative s20p)
            (author :full-affirmative s20s)
            (author :full-affirmative s20b)
            (author :full-affirmative s21q)
            (author :full-affirmative s21y)
            (author :full-affirmative s22s)
            (author :full-affirmative s22g)
            (author :full-affirmative s22b)
            (author :full-affirmative s23p)
            (author :full-affirmative s23s)
            (author :full-negative s23q)
            (author :full-affirmative s24s)
            (author :full-affirmative s24g)
            (author :full-affirmative s24p)
            (author :full-affirmative s24s2)
            (author :full-affirmative s24q)
            (author :full-affirmative s25b)
            (author :full-affirmative s25g)
            (author :full-affirmative s26b)
            (author :full-affirmative s26p)
            (author :full-affirmative s26f)
            (author :full-affirmative s26y)
            (author :full-affirmative s27h)
            (author :full-affirmative s27m)
            (author :full-affirmative s27g)
            (author :full-affirmative s27d)
            (author :full-affirmative s28b)
            (author :full-affirmative s28i)
            (author :full-affirmative s28i2)
            (author :full-affirmative s28r)
            (author :full-affirmative s29z)
            (author :full-affirmative s29d)
            (author :full-affirmative s30y)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s31j)
            (author :full-affirmative s31j2)
            (author :full-affirmative s31p))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10w)
            (s4n :same-entity s14x)
            (s5c :same-entity s14c)
            (s14c :same-entity s15t)
            (s14g :same-entity s16x)
            (s14c :same-entity s16t)
            (s16t :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s22c)
            (s23t :same-entity s22c)
            (s22c :same-entity s25c)
            (s9s :same-event s20s)
            (s19s :same-event s20s)
            (s22s :same-event s23s)
            (s23s :same-event s24s2)
            (s8k :same-event s8y)
            (s28p :same-entity s29j)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s9k :same-entity s10w0)
            (s12e2 :same-entity s18x)
            (s16x :same-entity s24x)
            (s24x :same-entity s18x)
            (s6o :same-entity s9c)
            (s9c :same-entity s12g)
            (s12g :same-entity s19o)
            (s19o :same-entity s22o)
            (s22o :same-entity s27o)
            (s22t :same-entity s24t)
            (s3m :same-entity s25p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :place (s1k / country
                :name (s1kn / name :op1 "加拿大"))
            :quant (s1q / 一)
            :unit (s1u / 间)
            :mod (s1s / 收费-01
                :aspect state))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :temporal (s1d / 时段
            :quant (s1e / 大部分))
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1x / 设-01
        :ARG0 s1c
        :ARG1 (s1y / 时段
            :mod (s1z / 节目)
            :medium (s1m / and
                :op1 (s1l2 / language
                    :name (s1l2n / name :op1 "韩语"))
                :op2 (s1l3 / language
                    :name (s1l3n / name :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :possessor (s2t / 该台)
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2d / 大)
                :ARG3 (s2m / 最)))
        :ARG2 (s2c / company
            :name (s2cn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :mod (s2z / 子公司)
            :part-of (s2k / company
                :name (s2kn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2s / 设于-01
        :ARG1 (s2h2 / 总部
            :possessor s2t)
        :ARG2 (s2p / city
            :name (s2pn / name :op1 "列治文")
            :part-of (s2r / local-region
                :name (s2rn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2v / province
                    :name (s2vn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2e / 设有-01
        :ARG0 s2t
        :ARG1 (s2f / 分部)
        :ARG2 (s2q / city
            :name (s2qn / name :op1 "列治文山")
            :part-of (s2w / local-region
                :name (s2wn / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2x / province
                    :name (s2xn / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 设有-01
        :ARG0 (s3t / 该台)
        :ARG1 (s3f / 频道
            :quant (s3q / 两)
            :unit (s3u / 条))
        :temporal (s3n / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3f
        :ARG2 (s3o / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :mod (s3y / 台
                    :quant 1)
                :ARG1-of (s3p / 播放-01
                    :medium (s3r / 标清)
                    :aspect habitual))
            :op2 (s3h / company
                :name (s3hn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3p2 / 播放-01
                    :medium (s3r2 / 高清)
                    :aspect habitual)))
        :mod (s3b / 分别)
        :aspect state)
    :op3 (s3j / 接收-01
        :ARG1 s3m
        :place (s3w / 全国)
        :medium (s3l / and
            :op1 (s3v1 / 电视
                :mod (s3x1 / 有线))
            :op2 (s3v2 / 电视
                :mod (s3x2 / 宽带))
            :op3 (s3v3 / 电视
                :mod (s3x3 / 卫星)))
        :mod (s3k / 可)
        :aspect habitual)
    :op4 (s3g / 播放-01
        :ARG1 s3h
        :temporal (s3t2 / 初期
            :mod (s3e2 / 启-01
                :ARG1 (s3e3 / 播-01
                    :aspect performance)
                :aspect performance))
        :place (s3s / 系统
            :mod (s3v4 / 电视
                :mod (s3x4 / 宽带))
            :possessor (s3c / company
                :name (s3cn / name :op1 "贝尔" :op2 "公司")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4e / and
            :op1 (s4g / 频道
                :quant (s4q / 两)
                :unit (s4u / 条)
                :possessor (s4c / company
                    :name (s4cn / name :op1 "城市" :op2 "电视")))
            :op2 (s4f / 频道
                :mod (s4m / 主)
                :possessor (s4z / company
                    :name (s4zn / name :op1 "新" :op2 "时代" :op3 "电视")
                    :mod (s4w / 姊妹台
                        :possessor s4c))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG1 s4g
        :place (s4r / 全国)
        :mod (s4y / 各自)
        :medium (s4x / 讯号
            :mod (s4h / 同一))
        :aspect habitual)
    :op3 (s4s / 设-01
        :polarity -
        :ARG0 s4c
        :ARG1 (s4n / and
            :op1 (s4v / 版
                :mod (s4j / country-region
                    :name (s4jn / name :op1 "加东")))
            :op2 (s4v2 / 版
                :mod (s4k / country-region
                    :name (s4kn / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5p / city
            :name (s5pn / name :op1 "温哥华")))
    :mod (s5k / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6f / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6pn / name :op1 "刘天均"))
        :ARG1 (s6t / 该台)
        :aspect performance)
    :op2 (s6g / 发放-01
        :ARG0 (s6o / government-organization
            :name (s6on / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
            :ARG1-of (s6i / identity-91
                :ARG2 (s6q / organization
                    :name (s6qn / name :op1 "CRTC"))
                :aspect state))
        :ARG1 (s6l / 牌照
            :mod (s6r / 地区性)
            :mod (s6v / 电视
                :mod (s6s / 收费-01
                    :aspect state)))
        :ARG2 s6t
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6k / 启-01
        :ARG1 (s6b / 播-01
            :ARG0 s6t
            :aspect performance)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7f / 范围
            :possessor (s7w / company
                :name (s7wn / name :op1 "世界" :op2 "电视"))
            :mod (s7g / 广播))
        :ARG1 (s7p / province
            :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7z / 社群
            :part (s7y / 族裔
                :mod (s7x / 少数))
            :place (s7i / 省内))
        :medium (s7e / 语言
            :example (s7m / and
                :op1 (s7l1 / language
                    :name (s7l1n / name :op1 "粤语"))
                :op2 (s7l2 / language
                    :name (s7l2n / name :op1 "国语"))
                :op3 (s7l3 / language
                    :name (s7l3n / name :op1 "旁遮普语"))))
        :aspect habitual)
    :op3 (s7h / 设于-01
        :ARG1 (s7t / 总部
            :possessor s7w)
        :ARG2 (s7r / road
            :name (s7rn / name :op1 "市甘比街")
            :place (s7c / city
                :name (s7cn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8t / 该台)
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8v / 广告)
            :aspect habitual)
        :temporal (s8y / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8i / 收入
            :possessor s8t)
        :ARG1 (s8f / 收费-01
            :ARG1 (s8h / 户
                :mod (s8d / 定义))
            :aspect habitual)
        :aspect state)
    :op3 (s8c / 取消-01
        :ARG1 (s8r / 限制-01
            :mod (s8m / 此)
            :aspect state)
        :temporal (s8e / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9m / 全国性)
            :mod (s9z2 / 中文)
            :mod (s9v / 电视
                :mod (s9s / 收费-01
                    :aspect state)))
        :ARG2 (s9c / government-organization
            :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批-01
        :ARG0 (s9g / 当局)
        :ARG1 (s9y / 予-01
            :ARG1 s9l
            :ARG2 (s9k / company
                :name (s9kn / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9r / 创办-01
                    :ARG0 (s9x / individual-person
                        :name (s9xn / name :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-92
                            :ARG2 (s9q / individual-person
                                :name (s9qn / name :op1 "章小蕙"))
                            :ARG3 (s9f / 父)))
                    :place (s9t / city
                        :name (s9tn / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9o / 简称-01
                    :ARG2 (s9e / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10a / and
        :op1 (s10x / 加入-02
            :ARG0 (s10d / 当局)
            :ARG1 (s10c / 条款)
            :ARG2 (s10p / 牌照
                :possessor (s10m / company
                    :name (s10mn / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :op2 (s10y / 限制-02
            :ARG0 s10c
            :ARG1 s10m
            :ARG2 (s10z / 落地-01
                :polarity -
                :ARG1 s10m
                :place (s10e / province
                    :name (s10en / name :op1 "卑诗省"))
                :mod (s10q / 能)
                :temporal (s10f / 内
                    :op1 (s10n / 年
                        :quant (s10u / 两)
                        :mod (s10o / 启-01
                            :ARG1 (s10o2 / 播-01
                                :aspect performance)
                            :aspect performance)))
                :aspect performance)
            :aspect state)
        :op3 (s10w2 / 令-01
            :ARG0 s10c
            :ARG1 (s10w / company
                :name (s10wn / name :op1 "世界" :op2 "电视"))
            :ARG2 (s10v / 维持-01
                :ARG0 s10w
                :ARG1 (s10l / 地位
                    :possessor s10w
                    :mod (s10t / 电视台
                        :mod (s10t2 / 中文)
                        :mod (s10t3 / 唯一)
                        :place (s10t4 / 省内)))
                :mod (s10g / 得以)
                :aspect state)
            :aspect performance))
    :ARG2 (s10b / and
        :op1 (s10j / 见-01
            :ARG1 (s10h / 处于-01
                :ARG0 (s10i / 广播业
                    :mod (s10i2 / 电视
                        :mod (s10i3 / 中文)
                        :place (s10k / country
                            :name (s10kn / name :op1 "加拿大"))))
                :ARG1 (s10s / 阶段
                    :mod (s10s2 / 起步))
                :temporal (s10y2 / 当年)
                :aspect state)
            :aspect state)
        :op2 (s10k2 / 认为-01
            :ARG0 s10d
            :ARG1 (s10s3 / 支持-01
                :ARG0 (s10l2 / local-region
                    :name (s10l2n / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10t5 / 电视台
                    :quant (s10q2 / 两)
                    :unit (s10u2 / 间)
                    :mod (s10m2 / 中文)
                    :ARG0-of (s10u3 / 竞争-01
                        :mod (s10m3 / 相互)
                        :aspect state))
                :mod (s10v2 / 难以)
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 宣布-01
        :ARG0 (s11c / company
            :name (s11cn / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11p / individual-person
                :name (s11pn / name :op1 "冯永发")
                :mod (s11b / 商人
                    :mod (s11h / 华裔)
                    :place (s11v / city
                        :name (s11vn / name :op1 "温哥华"))))
            :companion (s11k / company
                :name (s11kn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11s / 收购-01
            :ARG0 s11c
            :ARG1 (s11z / 资产
                :possessor (s11m / company
                    :name (s11mn / name :op1 "中文" :op2 "电视")))
            :manner (s11x / 斥资-01
                :ARG0 s11c
                :ARG1 (s11y / 加元
                    :quant (s11q / 925万))
                :aspect performance)
            :aspect performance)
        :temporal (s11d2 / date-entity :year 1992)
        :aspect performance)
    :op2 (s11t / 收购-01
        :ARG0 s11c
        :ARG1 (s11g / company
            :name (s11gn / name :op1 "国泰" :op2 "电视"))
        :instrument (s11e / 元
            :quant (s11q2 / 380万))
        :mod (s11o / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12c / government-organization
            :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12j / 交易
            :quant (s12q / 两)
            :unit (s12u / 项))
        :mod (s12m / 分别)
        :temporal (s12o / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12g / 进行-01
        :ARG0 (s12t / 台
            :quant (s12q2 / 两))
        :ARG1 (s12x / and
            :op1 (s12r1 / 改组-01
                :ARG1 (s12l1 / 牌照
                    :mod (s12y1 / 地区性)
                    :mod (s12v1 / 电视)
                    :ARG0-of (s12s1 / 属-02
                        :ARG1 (s12k / company
                            :name (s12kn / name :op1 "国泰" :op2 "电视"))
                        :mod (s12h1 / 原)
                        :aspect state))
                :end-state (s12u1 / company
                    :name (s12un / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :op2 (s12r2 / 改组-01
                :ARG1 (s12l2 / 牌照
                    :mod (s12y2 / 全国性)
                    :mod (s12v2 / 电视)
                    :ARG0-of (s12s2 / 属-02
                        :ARG1 (s12m2 / company
                            :name (s12mn / name :op1 "中文" :op2 "电视"))
                        :mod (s12h2 / 原)
                        :aspect state))
                :end-state (s12u2 / company
                    :name (s12un2 / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect performance))
        :mod (s12y / 亦)
        :mod (s12z / 随后)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13l / 限于-01
            :ARG0 (s13g / 广播-01
                :ARG0 (s13c / company
                    :name (s13cn / name :op1 "城市" :op2 "电视"))
                :aspect habitual)
            :ARG1 (s13y / 以内
                :op1 (s13p / province
                    :name (s13pn / name :op1 "卑诗省")))
            :ARG1-of (s13x / 继续-01
                :aspect performance)
            :temporal (s13t / 后
                :op1 (s13r / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13m / 语言
                :mod (s13f / 服务-01
                    :aspect habitual)
                :mod (s13z / 主要))
            :ARG2 (s13o / and
                :op1 (s13l1 / language
                    :name (s13l1n / name :op1 "粤语"))
                :op2 (s13l2 / language
                    :name (s13l2n / name :op1 "普通话")))
            :aspect state)
        :op3 (s13q / 播放-01
            :ARG0 s13c
            :ARG1 (s13j / 节目
                :possessor (s13k / company
                    :name (s13kn / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13h / 开始-01
                :aspect performance)
            :aspect habitual))
    :ARG2 (s13w / 制作-01
        :ARG0 s13c
        :ARG1 (s13n / 节目
            :quant (s13u / 一些)
            :mod (s13v / 本地))
        :mod (s13e / 也)
        :mod (s13d / 会)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14g / company
        :name (s14gn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14g
        :ARG1 (s14c / company
            :name (s14cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14rn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14f / 发展-01
            :ARG0 s14g
            :ARG1 (s14z / company
                :name (s14zn / name :op1 "新" :op2 "时代" :op3 "电视"))
            :mod (s14m / 集中)
            :aspect process)
        :aspect performance)
    :temporal (s14d / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15rn / name :op1 "罗渣士"))
    :temporal (s15y / 当时)
    :ARG1 (s15a / and
        :op1 (s15z / 转型-01
            :ARG0 (s15t / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15u / 台
                :mod (s15v / 电视
                    :mod (s15w / 有线)))
            :end-state (s15f / 频道
                :mod (s15g / 广播)
                :mod (s15h / 地面))
            :aspect performance)
        :op2 (s15e / 加入-02
            :ARG0 s15r
            :ARG1 (s15d / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15k / 种)))
            :aspect performance))
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16r / have-reason-91
    :ARG1 (s16g / 告吹-01
        :ARG0 (s16j / 计划-01
            :aspect endeavor)
        :aspect performance)
    :ARG2 (s16a / and
        :op1 (s16c / 改变-01
            :ARG0 (s16x / company
                :name (s16xn / name :op1 "新" :op2 "时代"))
            :ARG1 (s16i / 初衷)
            :temporal (s16h / 后来)
            :aspect performance)
        :op2 (s16b / 表示-01
            :ARG0 s16x
            :ARG1 (s16w / 无意-01
                :ARG0 s16x
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16l / 牌照
                        :possessor (s16c2 / company
                            :name (s16cn / name :op1 "城市" :op2 "电视")))
                    :aspect performance)
                :aspect state)
            :place (s16t / 听证会
                :mod (s16o / government-organization
                    :name (s16on / name :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17g / 进行-01
            :ARG0 (s17c / company
                :name (s17cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17h / 改革-01
                :aspect performance)
            :mod (s17y / 再度)
            :aspect performance)
        :op2 (s17t / 转型-01
            :ARG0 s17c
            :end-state (s17f / 频道
                :quant (s17q / 一)
                :unit (s17u / 个)
                :mod (s17m2 / 全)
                :mod (s17l / language
                    :name (s17ln / name :op1 "普通话")))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17z / 转移-01
            :ARG1 (s17e / 对象
                :possessor s17c)
            :source (s17s / 移民
                :ARG0-of (s17v / 讲-01
                    :ARG1 (s17l2 / language
                        :name (s17l2n / name :op1 "粤语"))
                    :aspect state)
                :mod (s17k / city
                    :name (s17kn / name :op1 "香港")))
            :end-state (s17o / and
                :op1 (s17s2 / 移民
                    :ARG0-of (s17v2 / 讲-01
                        :ARG1 (s17l3 / language
                            :name (s17l3n / name :op1 "普通话"))
                        :aspect state)
                    :mod (s17k2 / country
                        :name (s17k2n / name :op1 "中国")))
                :op2 (s17s3 / 移民
                    :ARG0-of (s17v3 / 讲-01
                        :ARG1 s17l3
                        :aspect state)
                    :mod (s17k3 / country-region
                        :name (s17k3n / name :op1 "台湾"))))
            :aspect performance)
        :op4 (s17w / 改为-01
            :ARG0 s17c
            :end-state (s17b / 播放-01
                :ARG0 s17c
                :ARG1 (s17j / 节目
                    :ARG1-of (s17x / 制作-01
                        :ARG0 (s17tv / 电视台
                            :mod (s17n / and
                                :op1 (s17c1 / country-region
                                    :name (s17c1n / name :op1 "中国" :op2 "大陆"))
                                :op2 (s17c2 / country-region
                                    :name (s17c2n / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17i / 增加-01
        :ARG1 (s17m / 移民
            :ARG0-of (s17p / 来自-01
                :ARG1 (s17p2 / and
                    :op1 (s17p3 / country
                        :name (s17p3n / name :op1 "中国"))
                    :op2 (s17p4 / country-region
                        :name (s17p4n / name :op1 "台湾")))
                :aspect state)
            :ARG0-of (s17k4 / 操-01
                :ARG1 (s17l4 / language
                    :name (s17l4n / name :op1 "普通话"))
                :aspect state))
        :mod (s17z2 / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG0 (s18x / company
            :name (s18xn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18m / 市场
            :mod (s18v / 电视)
            :possessor (s18y / 移民
                :mod (s18l / 粤语)
                :mod (s18k / city
                    :name (s18kn / name :op1 "香港"))))
        :aspect performance)
    :op2 (s18t / 调往-01
        :ARG1 (s18p / 节目
            :quant (s18q / 部分
                :mod (s18s / 小))
            :possessor (s18h / company
                :name (s18hn / name :op1 "香港" :op2 "亚洲" :op3 "电视")))
        :ARG2 s18x
        :purpose (s18b / 播放-01
            :ARG0 s18x
            :ARG1 s18p
            :aspect habitual)
        :mod (s18e / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19p / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :source (s19v / 电视
            :mod (s19y / 地区性)
            :mod (s19s / 收费-01
                :aspect state))
        :end-state (s19v2 / 电视
            :mod (s19y2 / 全国性)
            :mod (s19s2 / 收费-01
                :aspect state))
        :aspect performance)
    :ARG2 (s19o / government-organization
        :name (s19on / name :op1 "CRTC"))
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
            :name (s20cn / name :op1 "城市" :op2 "电视"))
        :ARG1-of (s20k / 开始-01
            :aspect performance)
        :place (s20w / 全国)
        :temporal (s20y / 同年
            :mod (s20q / 秋季))
        :mod (s20e / 亦)
        :aspect habitual))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21h / 总部
            :possessor (s21t / 该台)
            :place (s21v / city
                :name (s21vn / name :op1 "温哥华")
                :part-of (s21w / country-region
                    :name (s21wn / name :op1 "加西"))))
        :companion (s21z / company
            :name (s21zn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :source (s21j / 旧址
            :place (s21r / road
                :name (s21rn / name :op1 "百老汇" :op2 "西街")
                :part-of (s21v2 / city
                    :name (s21v2n / name :op1 "温哥华"))))
        :ARG2 (s21k / market
            :name (s21kn / name :op1 "时代坊")
            :place (s21c / city
                :name (s21cn / name :op1 "列治文"))
            :ARG0-of (s21s / 属-02
                :ARG1 (s21g / company
                    :name (s21gn / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21o / 同)
                :aspect state))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21p / 采用-01
        :ARG0 s21t
        :ARG1 (s21y / 用具
            :mod (s21x / 摄影)
            :mod (s21u / 制式
                :mod (s21q / 数码)))
        :mod (s21e / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22p / 申请-01
    :ARG0 (s22c / company
        :name (s22cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22h / 创办-01
        :ARG0 s22c
        :ARG1 (s22f / 频道
            :quant (s22q / 一)
            :unit (s22u / 条)
            :mod (s22m / 另)
            :mod (s22n / 全国性)
            :mod (s22v / 电视
                :mod (s22s / 收费-01
                    :aspect state))
            :ARG1-of (s22b / 播放-01
                :ARG0 s22c
                :ARG1 (s22j / 节目
                    :medium (s22l / language
                        :name (s22ln / name :op1 "普通话")))
                :mod (s22z / 主要)
                :aspect habitual))
        :aspect performance)
    :ARG2 (s22o / government-organization
        :name (s22on / name :op1 "CRTC"))
    :manner (s22y / 名义
        :mod (s22t / company
            :name (s22tn / name :op1 "Talentvision" :op2 "II")))
    :temporal (s22d / date-entity :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :temporal (s23d / date-entity :year 2009)
        :mod (s23m / 曾)
        :aspect performance)
    :ARG2 (s23k / 启-01
        :polarity -
        :ARG1 (s23o / 播-01
            :ARG0 (s23t / 该台)
            :aspect performance)
        :mod (s23y / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24p / 申请-01
        :ARG0 (s24x / company
            :name (s24xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24h / 创办-01
            :ARG0 s24x
            :ARG1 (s24z / company
                :name (s24zn / name :op1 "Talentvision" :op2 "II"))
            :aspect performance)
        :mod (s24y / 遂)
        :mod (s24r / 重新)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24g / 批-01
        :ARG1 s24p
        :mod (s24c / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24k / 启-01
        :ARG1 (s24o / 播-01
            :ARG0 s24z
            :aspect performance)
        :mod (s24e / 再)
        :temporal (s24d3 / date-entity :month 5 :day 23)
        :temporal (s24y2 / 同年)
        :manner (s24n / 名义
            :mod (s24t / company
                :name (s24tn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25f / 频道
            :mod (s25m / 主)
            :possessor (s25c / company
                :name (s25cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25t / 电视剧
            :quant (s25q / 三)
            :unit (s25u / 套))
        :temporal (s25n / 现时)
        :frequency (s25d / 每天)
        :mod (s25z / 重点)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25t
        :ARG2 (s25o / and
            :op1 (s25c1 / country-region
                :name (s25c1n / name :op1 "中国" :op2 "大陆"))
            :op2 (s25c2 / country-region
                :name (s25c2n / name :op1 "台湾")))
        :mod (s25y / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26t / 电视剧
        :mod (s26m / 该)
        :quant (s26q / 三)
        :unit (s26u / 文件))
    :frequency (s26d / 每天)
    :quant (s26f / 两次)
    :mod (s26y / 亦)
    :purpose (s26a / and
        :op1 (s26h / 配合-01
            :ARG1 (s26g / 覆盖-01
                :ARG0 (s26c / 该台)
                :ARG1 (s26l / 两岸
                    :mod (s26e / 东西))
                :instrument (s26x / 讯号
                    :mod (s26z / 单一))
                :aspect state)
            :aspect state)
        :op2 (s26i / 迎合-01
            :ARG0 s26t
            :ARG1 (s26v / 观众
                :mod (s26s / 时区
                    :mod (s26n / 不同)))
            :aspect state))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27z / 自制-01
    :ARG0 (s27c / company
        :name (s27cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s27t / 电视节目)
    :mod (s27y / 亦)
    :purpose (s27m / 满足-01
        :ARG0 s27c
        :ARG2 (s27k / 条款
            :ARG1-of (s27d / 定下-01
                :ARG0 (s27o / government-organization
                    :name (s27on / name :op1 "CRTC"))
                :aspect performance)
            :mod (s27w / 制作
                :mod (s27v / 本地)))
        :aspect state)
    :subtraction (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27t2 / 电视节目)
        :source (s27h / 海外)
        :aspect habitual)
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG0 (s28c / company
            :name (s28cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s28p / broadcast-program
            :name (s28pn / name :op1 "晚间" :op2 "新闻")
            :mod (s28m / 新闻)
            :mod (s28z / 自制-01
                :aspect state)
            :possessor s28c)
        :temporal (s28n / 现时)
        :frequency (s28e / 每晚)
        :temporal (s28d / date-entity :time 07h30m)
        :aspect habitual)
    :op2 (s28i / identity-91
        :ARG1 (s28l / 长度
            :mod (s28j / 节目)
            :temporal (s28w / 工作日))
        :ARG2 (s28h / 小时
            :quant (s28q / 一))
        :aspect state)
    :op3 (s28i2 / identity-91
        :ARG1 (s28l2 / 长度
            :mod (s28j2 / 节目)
            :temporal (s28w2 / 周末))
        :ARG2 (s28h2 / 半小时)
        :aspect state)
    :op4 (s28r / 回放-00
        :ARG1 s28p
        :temporal (s28y / 当晚)
        :temporal (s28d2 / date-entity :time 11h30m)
        :temporal (s28d3 / date-entity :weekday (s28x / 星期六) :time 11h40m)
        :temporal (s28d4 / date-entity :weekday (s28x2 / 星期日) :time 11h50m)
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29t / 节目)
        :place (s29z / 直播室
            :part-of (s29k / building
                :name (s29kn / name :op1 "时代坊")
                :part-of (s29c / city
                    :name (s29cn / name :op1 "列治文"))))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29o / and
            :op1 (s29p1 / individual-person
                :name (s29p1n / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person
                :name (s29p2n / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person
                :name (s29p3n / name :op1 "成松子")))
        :ARG1 (s29m / 主播)
        :manner (s29y / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company
            :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30n / 新闻节目
            :possessor (s30o / and
                :op1 (s30c1 / company
                    :name (s30c1n / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30c2 / company
                    :name (s30c2n / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30t / 技术
            :mod (s30w / 卫星))
        :mod (s30y / 亦)
        :aspect habitual)
    :op2 (s30b / 播出-01
        :ARG1 s30n
        :temporal (s30h / 时间
            :mod (s30x / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30j / 节目
            :mod (s30k / 种类
                :mod (s30l / 其它))
            :example (s30e / and
                :op1 (s30e1 / broadcast-program
                    :name (s30e1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                :op2 (s30e2 / broadcast-program
                    :name (s30e2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                :op3 (s30e3 / broadcast-program
                    :name (s30e3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                :op4 (s30e4 / broadcast-program
                    :name (s30e4n / name :op1 "枫华" :op2 "博览"))
                :op5 (s30e5 / broadcast-program
                    :name (s30e5n / name :op1 "都市" :op2 "有约"))
                :op6 (s30e6 / broadcast-program
                    :name (s30e6n / name :op1 "新" :op2 "枫采"))
                :op7 (s30e7 / broadcast-program
                    :name (s30e7n / name :op1 "家国" :op2 "纵横"))
                :op8 (s30e8 / broadcast-program
                    :name (s30e8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情"))))
        :mod (s30y2 / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / 介乎-01
        :ARG0 (s31w / 时段
            :mod (s31j / 节目)
            :mod (s31l / language
                :name (s31ln / name :op1 "韩语"))
            :possessor (s31c / company
                :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31o / and
            :op1 (s31d1 / date-entity :time 10h00m)
            :op2 (s31d2 / date-entity :time 12h00m))
        :aspect state)
    :op2 (s31p / 播放-01
        :ARG1 (s31w2 / 时段
            :mod (s31j2 / 节目)
            :mod (s31l2 / language
                :name (s31l2n / name :op1 "越南语"))
            :possessor s31c)
        :temporal (s31i2 / 介乎-01
            :ARG0 s31w2
            :ARG1 (s31o2 / and
                :op1 (s31d3 / date-entity :time 01h30m)
                :op2 (s31d4 / date-entity :time 04h00m))
            :aspect state)
        :mod (s31z / 则)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1s)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1x)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2s)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3j)
               (document-creation-time :overlap s3g)
               (document-creation-time :overlap s3p)
               (document-creation-time :overlap s3p2)
               (document-creation-time :before s3e2)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4p)
               (document-creation-time :overlap s4s)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6f)
               (document-creation-time :before s6g)
               (document-creation-time :before s6k)
               (s6d :contained s6g)
               (s6d :depends-on s6y)
               (s6y :contained s6k)
               (s6f :before s6g)
               (document-creation-time :overlap s6s)
               (document-creation-time :overlap s7l)
               (document-creation-time :overlap s7s)
               (document-creation-time :overlap s7h)
               (document-creation-time :before s8p)
               (document-creation-time :before s8l)
               (document-creation-time :before s8b)
               (document-creation-time :before s8c)
               (document-creation-time :before s8f)
               (document-creation-time :before s8r)
               (s8e :contained s8c)
               (document-creation-time :before s9a)
               (document-creation-time :before s9p)
               (document-creation-time :before s9y)
               (document-creation-time :before s9r)
               (s9d :contained s9a)
               (s9d2 :contained s9p)
               (s9a :before s9p)
               (document-creation-time :before s10x)
               (document-creation-time :before s10y)
               (document-creation-time :before s10z)
               (document-creation-time :before s10w2)
               (document-creation-time :before s10v)
               (document-creation-time :before s10o)
               (document-creation-time :before s10j)
               (document-creation-time :before s10h)
               (document-creation-time :before s10k2)
               (document-creation-time :before s10s3)
               (document-creation-time :before s10u3)
               (document-creation-time :before s11d)
               (document-creation-time :before s11s)
               (document-creation-time :before s11t)
               (document-creation-time :before s11x)
               (s11d2 :contained s11d)
               (document-creation-time :before s12p)
               (document-creation-time :before s12g)
               (document-creation-time :before s12r1)
               (document-creation-time :before s12r2)
               (s12d1 :contained s12p)
               (s12d2 :contained s12p)
               (s12p :before s12g)
               (document-creation-time :overlap s12s1)
               (document-creation-time :overlap s12s2)
               (document-creation-time :before s13l)
               (document-creation-time :before s13g)
               (document-creation-time :before s13x)
               (document-creation-time :before s13i)
               (document-creation-time :before s13q)
               (document-creation-time :before s13h)
               (document-creation-time :before s13w)
               (document-creation-time :before s13r)
               (s13r :before s13l)
               (document-creation-time :before s14p)
               (document-creation-time :before s14s)
               (document-creation-time :before s14f)
               (s14d :contained s14p)
               (document-creation-time :before s15p)
               (document-creation-time :before s15z)
               (document-creation-time :before s15e)
               (document-creation-time :before s16r)
               (document-creation-time :before s16g)
               (document-creation-time :before s16j)
               (document-creation-time :before s16c)
               (document-creation-time :before s16b)
               (document-creation-time :before s16w)
               (document-creation-time :before s16f)
               (s16c :before s16b)
               (document-creation-time :before s17g)
               (document-creation-time :before s17h)
               (document-creation-time :before s17t)
               (document-creation-time :before s17z)
               (document-creation-time :before s17w)
               (document-creation-time :before s17b)
               (document-creation-time :before s17i)
               (document-creation-time :before s17x)
               (document-creation-time :before s17v)
               (document-creation-time :before s17v2)
               (document-creation-time :before s17v3)
               (document-creation-time :before s17p)
               (document-creation-time :before s17k4)
               (s17d :contained s17t)
               (document-creation-time :before s18d)
               (document-creation-time :before s18t)
               (document-creation-time :before s18b)
               (document-creation-time :before s19p)
               (document-creation-time :before s19g)
               (s19d :contained s19p)
               (document-creation-time :before s20p)
               (document-creation-time :before s20s)
               (document-creation-time :before s20b)
               (document-creation-time :before s20k)
               (s20d :contained s20p)
               (s20d :depends-on s20y)
               (s20y :contained s20b)
               (s19p :before s20p)
               (document-creation-time :before s21m)
               (document-creation-time :before s21p)
               (document-creation-time :overlap s21s)
               (s21d :contained s21m)
               (document-creation-time :before s22p)
               (document-creation-time :before s22h)
               (document-creation-time :overlap s22b)
               (s22d :contained s22p)
               (document-creation-time :before s23p)
               (document-creation-time :before s23s)
               (document-creation-time :before s23k)
               (document-creation-time :before s23o)
               (s23d :contained s23p)
               (s22p :before s23p)
               (document-creation-time :before s24p)
               (document-creation-time :before s24h)
               (document-creation-time :before s24g)
               (document-creation-time :before s24k)
               (document-creation-time :before s24o)
               (s24d :contained s24p)
               (s24d2 :contained s24g)
               (s24d3 :contained s24k)
               (s24d2 :depends-on s24y2)
               (s24p :before s24g)
               (s24g :before s24k)
               (document-creation-time :overlap s25p)
               (document-creation-time :before s25g)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s26h)
               (document-creation-time :overlap s26g)
               (document-creation-time :overlap s26i)
               (document-creation-time :overlap s27z)
               (document-creation-time :overlap s27m)
               (document-creation-time :overlap s27g)
               (document-creation-time :before s27d)
               (document-creation-time :overlap s28b)
               (document-creation-time :overlap s28i)
               (document-creation-time :overlap s28i2)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s28z)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30i)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31i)
               (document-creation-time :overlap s31p)
               (document-creation-time :overlap s31i2))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1s)
            (author :full-affirmative s1b)
            (author :full-affirmative s1x)
            (author :full-affirmative s2i)
            (author :full-affirmative s2s)
            (author :full-affirmative s2e)
            (author :full-affirmative s3e)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3j)
            (author :full-affirmative s3g)
            (author :full-affirmative s3p)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3e2)
            (author :full-affirmative s3e3)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4s)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6f)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s6b)
            (author :full-affirmative s6s)
            (author :full-affirmative s6i)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7h)
            (author :full-negative s8p)
            (author :full-negative s8b)
            (author :full-affirmative s8l)
            (author :full-affirmative s8f)
            (author :full-affirmative s8c)
            (author :full-affirmative s8r)
            (author :full-affirmative s9a)
            (author :full-affirmative s9p)
            (author :full-affirmative s9y)
            (author :full-affirmative s9r)
            (author :full-affirmative s9s)
            (author :full-affirmative s10x)
            (author :full-affirmative s10y)
            (author :full-negative s10z)
            (author :full-affirmative s10w2)
            (author :full-affirmative s10v)
            (author :full-affirmative s10o)
            (author :full-affirmative s10o2)
            (author :full-affirmative s10j)
            (author :full-affirmative s10h)
            (author :full-affirmative s10k2)
            (author :full-affirmative s10s3)
            (author :full-affirmative s10u3)
            (author :full-affirmative s11d)
            (author :full-affirmative s11s)
            (author :full-affirmative s11t)
            (author :full-affirmative s11x)
            (author :full-affirmative s12p)
            (author :full-affirmative s12g)
            (author :full-affirmative s12r1)
            (author :full-affirmative s12r2)
            (author :full-affirmative s12s1)
            (author :full-affirmative s12s2)
            (author :full-affirmative s13l)
            (author :full-affirmative s13g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13i)
            (author :full-affirmative s13q)
            (author :full-affirmative s13h)
            (author :full-affirmative s13w)
            (author :full-affirmative s13r)
            (author :full-affirmative s13f)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15z)
            (author :full-affirmative s15e)
            (author :full-affirmative s16g)
            (author :full-affirmative s16j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16b)
            (author :full-affirmative s16w)
            (author :full-affirmative s16f)
            (author :full-affirmative s17g)
            (author :full-affirmative s17h)
            (author :full-affirmative s17t)
            (author :full-affirmative s17z)
            (author :full-affirmative s17w)
            (author :full-affirmative s17b)
            (author :full-affirmative s17i)
            (author :full-affirmative s17x)
            (author :full-affirmative s17v)
            (author :full-affirmative s17v2)
            (author :full-affirmative s17v3)
            (author :full-affirmative s17p)
            (author :full-affirmative s17k4)
            (author :full-affirmative s18d)
            (author :full-affirmative s18t)
            (author :full-affirmative s18b)
            (author :full-affirmative s19p)
            (author :full-affirmative s19g)
            (author :full-affirmative s19s)
            (author :full-affirmative s19s2)
            (author :full-affirmative s20p)
            (author :full-affirmative s20s)
            (author :full-affirmative s20b)
            (author :full-affirmative s20k)
            (author :full-affirmative s21m)
            (author :full-affirmative s21p)
            (author :full-affirmative s21s)
            (author :full-affirmative s22p)
            (author :full-affirmative s22h)
            (author :full-affirmative s22b)
            (author :full-affirmative s22s)
            (author :full-affirmative s23p)
            (author :full-affirmative s23s)
            (author :full-negative s23k)
            (author :full-negative s23o)
            (author :full-affirmative s24p)
            (author :full-affirmative s24h)
            (author :full-affirmative s24g)
            (author :full-affirmative s24k)
            (author :full-affirmative s24o)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26h)
            (author :full-affirmative s26g)
            (author :full-affirmative s26i)
            (author :full-affirmative s27z)
            (author :full-affirmative s27m)
            (author :full-affirmative s27g)
            (author :full-affirmative s27d)
            (author :full-affirmative s28b)
            (author :full-affirmative s28i)
            (author :full-affirmative s28i2)
            (author :full-affirmative s28r)
            (author :full-affirmative s28z)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s31i)
            (author :full-affirmative s31p)
            (author :full-affirmative s31i2))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s13c)
            (s13c :same-entity s14c)
            (s14c :same-entity s16c2)
            (s16c2 :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s23t)
            (s23t :same-entity s25c)
            (s25c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10w)
            (s9k :same-entity s10m)
            (s10m :same-entity s11m)
            (s11m :same-entity s12m2)
            (s6o :same-entity s9c)
            (s9c :same-entity s12c)
            (s12c :same-entity s19o)
            (s19o :same-entity s22o)
            (s2k :same-entity s11c)
            (s11c :same-entity s14g)
            (s14g :same-entity s16x)
            (s16x :same-entity s24x)
            (s4z :same-entity s12u2)
            (s12u2 :same-entity s14z)
            (s14z :same-entity s18x)
            (s18x :same-entity s21z)
            (s14r :same-entity s15r)
            (s19p :same-event s20s)
            (s22p :same-event s23s)
            (s23s :same-event s24p)
            (s22z :same-entity s24z)
            (s12k :same-entity s11g)
            (s12un :same-entity s12u1)))

Correction to the coref group above: the last two triples, (s22z :same-entity s24z) and (s12un :same-entity s12u1), don't match this graph. They use a variable that doesn't exist (`s22z`) and a name node (`s12un`). The valid replacements are (s22f :same-entity s24z), (s11g :same-entity s12k) and (s12u1 :same-entity s14c).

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
  the gold has, you do not: 电视台 :quant 1; 广播-01 :temporal 时段; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 电视台 :quant 一; 一; 广播-01 :ARG1 时段; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language; 设-01 :aspect habitual
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; 设-01 :aspect performance
  you have, the gold does not: 股东 :possessor 台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; 总部 :possessor company; 设-01 :aspect state; 设-01 :ARG0 company; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 频道; 频道 :quant 2; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :manner 标清; and :op2 broadcast-program; broadcast-program ... (21 more)
  you have, the gold does not: and :op1 设-01; 设-01; 设-01 :ARG0 台; 设-01 :ARG1 频道; 频道 :quant 两; 两; 设-01 :temporal 现时; 设-01 :aspect state; and :op2 identity-91; 频道 :mod 台; 台 :quant 1; 播放-01 :medium 标清; and :op2 频道; 频道 ... (24 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; 频道 :quant 2; company :part 频道; 设-01 :ARG0 频道; 设-01 :aspect state
  you have, the gold does not: 频道 :quant 两; 两; 频道 :possessor company; 频道 :possessor company; identity-91 :ARG1 company; 播放-01 :mod 各自; 各自; 设-01 :aspect habitual
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 电视 :mod 收费; 获-01 :temporal date-entity; 获-01 :aspect performance; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: and :op2 发放-01; 牌照 :mod 收费; 发放-01 :recipient 台; 发放-01 :temporal date-entity; 发放-01 :mod 获; 获; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; 等; name :op1 "甘比街"; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 语言 :example and; 总部 :possessor company; name :op1 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 允许-01 :ARG2 播放-01; 播放-01 :aspect process; 收费-01 :ARG3 定义户; 定义户; 取消-01 :ARG1 限制; 限制; 限制 :mod 此
  you have, the gold does not: 允许-01 :ARG1 播放-01; 播放-01 :aspect habitual; 收入 :possessor 台; 收费-01 :ARG1 户; 户; 户 :mod 定义; 定义; 取消-01 :ARG1 限制-01; 限制-01; 限制-01 :mod 此
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; name ... (7 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费; 收费; name :op2 "电视"; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内; 内 :op1 temporal-quantity; temporal-quantity ... (40 more)
  you have, the gold does not: 牌照 :possessor company; and :op2 限制-01; 限制-01; 限制-01 :ARG0 条款; 限制-01 :ARG1 落地-01; 落地-01 :polarity -; 落地-01 :ARG0 台; 台; 台 :mod 该; 该; 落地-01 :temporal 内; 内 :op1 年; 年 :quant 两; 两 ... (47 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :mod 旗下; 旗下; 宣布-01 :ARG1 and; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 斥资-01 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 加元; monetary-quantity :quant 9250000; 斥资-01 :aspect performance; 收购-01 :temporal 同时; 收购-01 :instrument monetary-quantity ... (2 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 and; 收购-01 :manner 斥资-00; 斥资-00; 斥资-00 :ARG1 万; 万; 万 :quant 925; 万 :unit 加元; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 and; 收购-01 :extent 万 ... (6 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 交易 :quant 2; 改组-01 :ARG0 台; 台 :quant 2; 改组-01 :temporal 随后; 随后; 改组-01 :mod 亦; and :op3 改组-01; 属-02 :aspect state; and :op4 改组-01; 改组-01; 属-02 :aspect state; 改组-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 批准-01; 交易 :quant 两; 两; consecutive :op2 进行-01; 进行-01; 进行-01 :ARG0 台; 台 :quant 两; 两; 进行-01 :ARG1 and; and :op1 改组-01; 改组-01 :mod 则; 则; 进行-01 :mod 亦 ... (1 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; and :op3 开始-01; 开始-01 :ARG0 company ... (6 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 以内; 继续-01 :ARG1 限于-01; 限于-01 :temporal 后; 限于-01 :aspect state; 语言 :mod 服务; 服务; and :op3 播放-01; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地 ... (3 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; 售-01 :ARG2 company; 售-01 :aspect process; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: 计划-01 :ARG1 售予-00; 售予-00; 售予-00 :ARG1 company; 售予-00 :ARG2 company; name :op3 "集团"; 售予-00 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG1 发展-01; 发展-01; 发展-01 :ARG1 company; name :op2 "时代"; 发展-01 :aspect process; 集中-01 :aspect process ... (1 more)
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 广播 :mod 地面; 转型-01 :aspect process; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 语言 :unit 种; 语言 :quant 11; 节目 :mod 电视 ... (1 more)
  you have, the gold does not: 转型-01 :source 台; 台; 台 :mod 有线; 台 :mod 电视; 频道 :mod 地面; 转型-01 :aspect performance; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言; 电视节目 :quant 11; 电视节目 :unit 种; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; 放弃-01 :aspect process; 听证会 :place government-organization
  you have, the gold does not: have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG1 计划-01; 计划-01; 计划-01 :aspect endeavor; 告吹-01 :aspect performance; 放弃-01 :aspect performance; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01 :ARG1 company; 改革-01 :mod 再度; 频道 :quant 1; 转移-01 :ARG2 移民; name :op1 "香港"; 讲-01 :aspect state; 转移-01 :ARG3 and; 移民 :mod country-region; 讲-01 :ARG0 and; 讲-01 :aspect state; 改为-01 :ARG2 播放-01; 制作-01 :ARG0 and; and :op1 电视台 ... (14 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革-01; 进行-01 :mod 再度; 进行-01 :aspect performance; 频道 :quant 一; 一; 对象 :possessor company; 转移-01 :source 移民; 移民 :mod 香港; 香港; 转移-01 :end-state and; 讲-01 :ARG0 移民 ... (12 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; language; language :name name; name :op1 "粤语"; name; name :op1 "香港"; name :op2 "亚洲"; name :op3 "电视" ... (6 more)
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 移民 :mod 粤语; 粤语; 移民 :mod 香港; 香港; 顶替-01 :mod 则; 则; name :op1 "亚洲"; name :op2 "电视"; company :place country-region; country-region; country-region :name name ... (1 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 改为-01 :aspect process; 电视 :place 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 改为-01 :end-state 电视; 电视 :mod 全国性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 改为-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; and :op2 开始-01; 开始-01 :ARG0 company; 开始-01 :mod 亦; 开始-01 :temporal date-entity; date-entity :year 2001
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; and :op2 播放-01; 播放-01 :temporal 同年; 同年; 播放-01 :temporal date-entity; 播放-01 :mod 亦
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 属-02 :ARG0 company; 属-02 :aspect state; 迁至-01 :source 旧址; 旧址; 旧址 :place road; name; name :op2 "市"; 摄影 :instrument 用具
  you have, the gold does not: 总部 :possessor 台; 台; 台 :mod 该; 该; city :mod 加西; 加西; 属-02 :ARG1 building; 属-02 :ARG0 building; 迁至-01 :source 址; 址; 址 :mod 旧; 旧; 址 :place road; 采用-01 :ARG0 总部 ... (1 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 频道 :mod 另一条; 另一条; 播放-01 :ARG0 频道; 节目 :medium language; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 另一; 另一; 频道 :unit 条; 条; 频道 :mod 收费; 创办-01 :aspect performance; 申请-01 :manner 名义; 名义 :mod product; product; product :name name; name :op1 "Talentvision" ... (4 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播-01 :ARG0 台; 台; 台 :mod 该; 该; 启-01 :mod 未能; 未能; 启-01 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; and :op2 批-01; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台 ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 申请-01; 创办-01 :ARG1 product; product; product :name name; 创办-01 :aspect performance; consecutive :op2 批-01; 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; consecutive :op3 启-01; 播-01 :ARG0 company; 启-01 :manner 名义; 名义 :mod 频道 ... (8 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 电视剧 :quant 3
  you have, the gold does not: 电视剧 :quant 三; 三
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台 ... (13 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :quant 三; 三; 电视剧 :unit 文件; 文件; 播放-01 :frequency 每天; 每天; 播放-01 :frequency 两次; 两次; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01 ... (14 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :mod 亦; 自制-01 :aspect performance; subtract-91 :ARG2 购入-01 ... (2 more)
  you have, the gold does not: have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 节目 :mod 自制-01; 自制-01 :aspect state; have-91 :purpose 满足-01; 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod 本地; 条款 :mod 制作; 制作; 满足-01 :aspect state; have-91 :subtraction 购入-01; 购入-01 :ARG0 company ... (4 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; date-entity :time h19m30; h19m30 ... (25 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :name name; 节目 :mod 自制; 自制; 节目 :possessor company; 播放-01 :temporal date-entity; date-entity :time 19h30m; 播放-01 :frequency 每晚; 每晚; 长度 :mod 节目; 长度 :temporal 工作日; identity-91 :ARG2 小时; 小时 :quant 一; 一 ... (19 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; 引入-01 :instrument 技术; 引入-01 :aspect performance ... (47 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; 引入-01 :medium 技术; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列 ... (28 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; 介乎-01 :ARG0 节目; 节目 :medium language; 介乎-01 :ARG1 range ... (8 more)
  you have, the gold does not: 时段 :mod 节目; 时段 :mod language; 时段 :possessor company; 介乎-01 :ARG1 between; between; between :op1 date-entity; date-entity :time 10h00m; between :op2 date-entity; date-entity :time 12h00m; 介乎-01 :ARG0 播放-01; 节目 :mod language; 介乎-01 :ARG1 between; between; between :op1 date-entity ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)) ... (219 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s3)); (author :full-affirmative 设-01(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (document-creation-time :before 发放-01(s6)); (document-creation-time :before 启-01(s6)); (创办-01(s6) :before 发放-01(s6)); (发放-01(s6) :before 启-01(s6)); (date-entity(s6) :contained 发放-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (document-creation-time :overlap 服务-01(s7)); (document-creation-time :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 来自-01(s8)); (document-creation-time :before 取消-01(s8)); (date-entity(s8) :contained 取消-01(s8)); (台(s6) :same-entity 台(s8)) ... (155 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :quant 1; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :quant 一; 一; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; and :op2 设-01 ... (9 more)
  you have, the gold does not: 股东 :possessor 该台; 该台; company :mod 子公司; 子公司; company :part company; and :op2 设于-01; 设于-01; 设于-01 :ARG1 总部; 总部 :possessor 该台; 设于-01 :ARG2 city; 设于-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 该台 ... (3 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台 :mod 该; 该; 频道 :quant 2; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :manner 标清; and :op2 broadcast-program ... (18 more)
  you have, the gold does not: 设有-01 :ARG0 该台; 该台; 频道 :quant 两; 两; and :op2 identity-91; 频道 :mod 台; 台 :quant 1; 播放-01 :ARG1 频道; 播放-01 :medium 标清; and :op2 company; company; company :name name; 播放-01 :ARG1 company; 播放-01 :medium 高清 ... (19 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 频道 :quant 2; company :part 频道; 播放-01 :ARG0 频道; 设-01 :ARG0 频道
  you have, the gold does not: 频道 :quant 两; 两; 频道 :possessor company; 频道 :possessor company; company :mod 姊妹台; 播放-01 :ARG1 频道; 播放-01 :mod 各自; 各自; 设-01 :ARG0 company
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG1 台; 台; 台 :mod 该; 该; and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 电视 :mod 收费; 收费; 获-01 :temporal date-entity; 获-01 :aspect performance; and :op3 启-02; 启-02 ... (5 more)
  you have, the gold does not: 创办-01 :ARG1 该台; 该台; and :op2 发放-01; identity-91 :aspect state; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 发放-01 :ARG2 该台; 发放-01 :temporal date-entity; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 该台; 播-01 :aspect performance ... (3 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; 等; and :op3 设-01; 设-01; 设-01 :ARG1 总部; 设-01 :ARG3 road; name :op1 "甘比街" ... (2 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :possessor company; 范围 :mod 广播; 广播; 语言 :example and; and :op3 设于-01; 设于-01; 设于-01 :ARG1 总部; 总部 :possessor company; 设于-01 :ARG2 road; name :op1 "市甘比街"; 设于-01 :aspect state
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :aspect process; 收费-01 :ARG3 定义户; 定义户; 取消-01 :ARG1 限制; 限制; 限制 :mod 此
  you have, the gold does not: 允许-01 :ARG1 该台; 该台; 播放-01 :ARG0 该台; 播放-01 :aspect habitual; 收入 :possessor 该台; 收费-01 :ARG1 户; 户; 户 :mod 定义; 定义; 收费-01 :aspect habitual; 取消-01 :ARG1 限制-01; 限制-01; 限制-01 :mod 此; 限制-01 :aspect state
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province ... (8 more)
  you have, the gold does not: 牌照 :mod 中文; 电视 :mod 收费-01; 收费-01 :aspect state; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; name :op2 "电视"; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; language; language :name name; 限制-02 :ARG0 当局; 落地-01 :ARG0 company; 落地-01 :range 内; 内 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; have-reason-91; have-reason-91 :ARG1 维持-01; 维持-01 :ARG1 company ... (24 more)
  you have, the gold does not: 牌照 :possessor company; 限制-02 :ARG0 条款; 落地-01 :polarity -; 落地-01 :ARG1 company; 落地-01 :mod 能; 能; 落地-01 :temporal 内; 内 :op1 年; 年 :quant 两; 两; 年 :mod 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 ... (35 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; and :op2 company; 宣布-01 :ARG1 and; and; and :op1 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 斥资-01 :ARG2 monetary-quantity ... (7 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; individual-person :mod 商人; company :companion company; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 收购-01 :manner 斥资-01; 斥资-01 :ARG0 company; 斥资-01 :ARG1 加元; 加元 :quant 925万; 925万; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992 ... (7 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 交易 :quant 2; 改组-01 :ARG0 台; 台 :quant 2; 改组-01 :temporal 随后; 改组-01 :mod 亦; and :op3 改组-01; and :op4 改组-01; 改组-01; 改组-01 :aspect performance
  you have, the gold does not: 交易 :quant 两; 两; and :op2 进行-01; 进行-01; 进行-01 :ARG0 台; 台 :quant 两; 两; 进行-01 :ARG1 and; and; and :op1 改组-01; 进行-01 :mod 亦; 进行-01 :mod 随后; 进行-01 :aspect performance
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :medium 语言; and :op3 开始-01; 开始-01 :ARG0 company; company; 开始-01 :aspect state ... (4 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 以内; 继续-01 :ARG1 限于-01; 继续-01 :aspect performance; 限于-01 :temporal 后; 限于-01 :aspect state; 语言 :mod 服务-01; and :op3 播放-01; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地 ... (3 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 售-01 :aspect process; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中
  you have, the gold does not: 售-01 :purpose 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; 发展-01 :mod 集中; 发展-01 :aspect process; 售-01 :aspect performance
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 广播 :mod 地面; 转型-01 :aspect process; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 加入-02 :aspect process
  you have, the gold does not: 转型-01 :source 台; 台; 台 :mod 电视; 电视 :mod 有线; 频道 :mod 地面; 转型-01 :aspect performance; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; 放弃-01 :aspect process; 听证会 :place government-organization
  you have, the gold does not: have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG0 计划-01; 计划-01; 计划-01 :aspect endeavor; 告吹-01 :aspect performance; 放弃-01 :aspect performance; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01 :ARG1 company; 改革-01 :mod 再度; 频道 :quant 1; 频道 :medium language; 转移-01 :ARG2 移民; 转移-01 :ARG3 and; 移民 :mod country-region; 讲-01 :ARG0 and; 改为-01 :ARG2 播放-01; 制作-01 :ARG0 and; and :op1 电视台; 电视台 :place country-region; and :op2 电视台 ... (9 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革-01; 进行-01 :mod 再度; 进行-01 :aspect performance; 频道 :quant 一; 一; 频道 :mod language; 对象 :possessor company; 转移-01 :source 移民; 移民 :mod city; city; city :name name ... (15 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 移民 :medium language; language; language :name name; name :op1 "粤语"; name; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 移民 :mod 粤语; 粤语; 调往-01 :purpose 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 改为-01 :aspect process; 电视 :place 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 改为-01 :end-state 电视; 电视 :mod 全国性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 改为-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; and :op2 开始-01; 开始-01 :ARG0 company; 开始-01 :mod 亦; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; and :op2 播放-01; 播放-01 :temporal 同年; 同年; 同年 :mod 秋季; 播放-01 :mod 亦
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: city :place country-region; 迁至-01 :ARG2 building; building; building :name name; name :op2 "时代坊"; name :op3 "商场"; 属-02 :ARG0 company; road :place city; name :op2 "市"; 摄影 :instrument 用具; 用具 :mod 数码制式; 数码制式
  you have, the gold does not: country-region :part city; city :part road; 迁至-01 :ARG2 market; market; market :name name; name :op1 "时代坊"; market :place city; city; city :name name; 属-02 :ARG0 market; name; 采用-01 :ARG0 该台; 用具 :mod 摄影; 用具 :mod 制式 ... (3 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; 播放-01 :ARG0 频道; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :quant 一; 一; 频道 :unit 条; 条; 频道 :mod 另; 另; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 播放-01 :ARG1 频道; 播放-01 :ARG0 company; 创办-01 :aspect performance; 申请-01 :manner 名义 ... (5 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 播-01 :aspect process
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播-01 :ARG0 该台; 播-01 :aspect performance
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; 播-01 :aspect habitual; date-entity :year 2013; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 创办-01 :ARG1 company; company; company :name name; 创办-01 :aspect performance; 批-01 :ARG1 申请-01; 播-01 :ARG0 company; 播-01 :aspect performance; 启-01 :mod 再; 再; 启-01 :temporal 同年; 同年; 启-01 :manner 名义; 名义 :mod company; company ... (5 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 电视剧 :quant 3
  you have, the gold does not: and :op1 播放-01; 电视剧 :quant 三; 三; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台 ... (13 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :quant 三; 三; 电视剧 :unit 文件; 文件; 播放-01 :frequency 每天; 每天; 播放-01 :quant 两次; 两次; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01 ... (10 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; subtract-91 :ARG2 购入-01; 购入-01 :ARG1 节目 ... (5 more)
  you have, the gold does not: 自制-01 :ARG1 电视节目; 电视节目; 满足-01 :ARG0 company; 条款 :mod 制作; 制作; 制作 :mod 本地; 满足-01 :aspect state; 自制-01 :subtraction 购入-01; 购入-01 :ARG0 company; 购入-01 :ARG1 电视节目; 电视节目; 购入-01 :source 海外; 购入-01 :aspect habitual; 自制-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 自制-01 :ARG1 节目; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; date-entity :time h19m30; h19m30 ... (25 more)
  you have, the gold does not: 播放-01 :ARG0 company; 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 新闻; broadcast-program :mod 自制-01; 自制-01 :aspect state; broadcast-program :possessor company; 播放-01 :frequency 每晚; 每晚; 播放-01 :temporal date-entity; date-entity :time 07h30m; 长度 :mod 节目; 长度 :temporal 工作日 ... (17 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building :place city; 制作-01 :aspect performance
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; city :part building; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (53 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间 ... (28 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; and :op2 介乎-01; 介乎-01 :ARG0 节目; 播放-01 :ARG1 节目 ... (10 more)
  you have, the gold does not: 时段 :mod 节目; 时段 :mod language; 时段 :possessor company; 介乎-01 :ARG1 and; and; and :op1 date-entity; date-entity :time 10h00m; and :op2 date-entity; date-entity :time 12h00m; and :op2 播放-01; 播放-01 :ARG1 时段; 时段; 时段 :mod 节目; 时段 :mod language ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (台(s2) :same-entity 台(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)) ... (198 more)
  you have, the gold does not: (document-creation-time :overlap 收费-01(s1)); (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设于-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设于-01(s2)); (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity 该台(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :before 启-01(s3)); (该台(s2) :same-entity 该台(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (该台(s3) :same-entity company(s4)); (document-creation-time :before 发放-01(s6)); (document-creation-time :before 启-01(s6)); (date-entity(s6) :contained 发放-01(s6)); (date-entity(s6) :depends-on 同年(s6)); (同年(s6) :contained 启-01(s6)); (创办-01(s6) :before 发放-01(s6)); (document-creation-time :overlap 收费-01(s6)); (author :full-affirmative 启-01(s6)); (author :full-affirmative 收费-01(s6)) ... (212 more)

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
