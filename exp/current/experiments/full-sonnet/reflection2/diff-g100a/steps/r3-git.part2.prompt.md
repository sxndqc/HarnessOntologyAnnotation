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
- Plain cardinal numerals are usually written as digits, even when the text has characters: 一间电视台 → :quant 1 :unit (间); 两条频道 → :quant 2 :unit (条); 三套电视剧 → :quant 3; 一小时 → (temporal-quantity :quant 1 :unit (小时)) (in zh-t0003 all of them; one older document had 一位 → :quant (一)). Demonstratives and quantifiers stay as word nodes: 这座牌坊 → :quant (这) :unit (座); 每个人士 → :quant (每) :unit (个); 多个 → :quant (多).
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
- 如 / 例如 → have-example-91 or :example. The verb 包括 → 包括-01 (:ARG0 the whole, :ARG1 the list): 节目包括《A》《B》 → 节目 :ARG0-of (包括-01 :ARG1 (and A B)). "X、Y等语言" → 语言 :ARG2-of (include-91 :ARG1 (and :op1 X :op2 Y :op3 (等))).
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
- 可/可能 → (author :neutral-affirmative X) only; write no :mod (可) node in the graph. 必须…才能 / 需要: still full-affirmative, with 必须 and 才能 as :mod words. 必须得到准许才能兴建 → 兴建-01 :condition (准许-01 :ARG1-of (得到-01 :mod (必须))) :mod (才能).
- **Temporal triples.** (document-creation-time :before X) means X happened before the document was written.
  - Past events and dates: `(document-creation-time :before X)`, never `:after`.
  - Ongoing states: `(document-creation-time :overlap X)`.
- Only recurrence/generic-law statements and fixed geography (五百年一遇, 一河之隔, 位于) take `(present-reference :overlap X)`. Ordinary descriptive states about things that exist now (X是Y的一种, 形式不同, 有N座, 认为, 包括) take `(document-creation-time :overlap X)`.
- Link a date to its event with (date :overlap event), and link the clauses of a sentence to each other with :overlap / :before / :after.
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
- **Temporal links:** give every main clause event a DCT triple ((document-creation-time :before X) for past events, :overlap for ongoing states), including the events reported under 写道/估计/表示; link them to DCT, not to the speech verb. In addition, chain the events of one sentence to each other: (first-event :overlap second-event), (second :overlap third), and so on; also link each subordinate event (播放 under 开始, 收购 under 斥资) to its head with :overlap. Use :before/:after instead where the text gives an order. Link a date to the event in its clause with (date :overlap event).
- **Never write a self-loop coref triple** (X :same-entity X). **Never give one node the same role twice**: two things that differ → 不同-01 :ARG0 (and :op1 A :op2 B).
- Verb+preposition tokens with their own rolesets stay whole: 购自-01 (ARG1 thing, ARG2 source), 迁至-01 (ARG1 thing moved, ARG2 destination), 调往-01 (ARG2 destination; 掉往 is a typo of it). 转型为/改组为 → 转型-01 :ARG0 X / 改组-01 :ARG1 X, with :source (old form) and :end-state (new form); never 转型-03 or :goal. 加入 = add into → 加入-02 (ARG1 thing added, ARG2 what it is added to).
- 收费 as a modifier → (收费-01 :aspect state). A country or city before a noun (加拿大一间电视台, 中国中央电视台) → :place (country …), not :mod. Things that belong to a company (历史, 节目, 时段, 牌照, 范围) → :possessor, not :part-of.
- Historical period words → :era, not :mod or :temporal: 中国古代的产物 → 产物 :era (古代 :place (country 中国)); 封建时代 → :era (时代 :mod (封建)); 清代当局 → 当局 :era (清代); 封建社会 → 社会 :era (封建). 中国社会 → 社会 :place (country 中国).
- Superlatives and records → have-degree-91: 最高 → (have-degree-91 :ARG1 X :ARG2 (高) :ARG3 (最)); 新高 → :ARG2 (高) :ARG3 (新); 最高级别 → 级别 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最)). 有纪录以来 → :range (以来 :op1 (纪录)). 每小时 stays one node.
- Negated verb compounds → the positive verb + :polarity -: 达不到 → 达到-01 :polarity -; 无需上班 → 上班-01 :polarity -. 不同 was also written 同-01 :ARG0 X :polarity - in the gold.
- An organization name preceded by its full location chain is one name: 中华人民共和国湖南省衡阳县文物局 → government-organization :name (:op1 "中华" … :op6 "文物局"), not nested places. A generic word with a modifier is not a name: 北洋政府 → (政府 :mod (北洋)); 国民政府 → (国民政府).
- **Counted people/things with a big or vague number** (1760万人, 160万人, 4万多人, 数万人): write `have-quant-91 :ARG2 (x / 1760万) :unit (y / 人)` (the number as a concept node spelled as written), used in the argument slot: 需要-01 :ARG0 (have-quant-91 :ARG2 (1760万) :unit (人)). Never `person :quant 17600000`.
- **Aspectual verbs 开始/继续 + verb:** the gold varies. zh-t0017 hung them under the main verb (面临-01 :ARG1-of (开始-01)). zh-t0003 made them the head: 城市电视亦于同年秋季开始全国播放 → 开始-01 :ARG0 X :ARG1 (播放-01 :ARG0 X) :temporal … :mod (亦); 继续限于…广播 → 继续-01 :ARG1 (限于-02 …). Make 开始/继续 the head when its subject and time words attach to it.
- **Clauses in temporal sequence** (A, 然后 B; 联合起来，向…发起进攻) → root `consecutive` :op1 A :op2 B. In a narrative list of dated acts joined by 随后/遂/并/再 (zh-t0003 s12, s24), the gold used a plain `and` and kept 随后 as :temporal (随后) and 遂 as :mod (遂).
- **Event nouns and adverbs with rolesets:** 政变 → 政变-01 (:aspect performance) in every mention; 2021年至今 → 至今-01 :op1 (date-entity :year 2021); 冲突/内乱 escalating → 升级-02; 大幅 → :extent (大幅); 拥有 (possession) → have-91; 高 → 高-02 (never 高-01), with 可能/要 kept as :mod words.
- Money → monetary-quantity with the full number in digits: 925万加元 → (monetary-quantity :quant 9250000 :unit (加元)); 380万元 → :quant 3800000. 斥资X收购Y → 斥资-01 :ARG1 (收购-01 …) :ARG2 (monetary-quantity). Never write (万 :quant 925) or (925万) for money.
- **Light verb 进行 + event noun:** drop 进行 and use the event noun's verb: 两台随后进行改组 → 改组-01 :ARG0 (台 :quant 2) :temporal (随后); 再度进行改革 → 改革-01 :ARG1 X :mod (再度).
- **A coordinated modifier with one shared head:** write `and` over one copy of the head per modifier. 韩语及越南语节目时段 → (and :op1 (时段 :mod 节目 :medium 韩语) :op2 (时段 :mod 节目 :medium 越南语)); 中国大陆和台湾电视台 → (and :op1 (电视台 :place 中国大陆) :op2 (电视台 :place 台湾)); A和B的新闻节目 → (and :op1 (节目 :possessor A) :op2 (节目 :possessor B)).
- A noun that names an earlier event (申请于2001年获批, 计划因此告吹, 此限制于1992年取消) is a plain noun node (申请, 计划, 限制) with no -01 and no aspect. Link it to the event with :same-event.
- Events that are planned, applied for or refused but not carried out (the ARG1 of 计划/申请/无意: 售, 创办, 转型, 加入, 放弃) take :aspect process, not performance.
- 获 + agent + verb + thing (获CRTC发放牌照) → 获-01 :ARG0 recipient :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 CRTC)); never 获 as :mod. 启播: the station is ARG0 of 启 → (启-02 :ARG0 台 :ARG1 (播-01)), not 播-01 :ARG0 台.
- 有 + verb + object (亦有自制电视节目) → the verb itself (自制-01), not have-91. 除了A外，B → subtract-91 :ARG1 B :ARG2 A as root.
- 介乎 X 和 Y → 介乎-01 :ARG0 thing :ARG1 (range :op1 (date-entity …) :op2 (date-entity …)); not between, not and.

## Edits so far (most recent last)

- applied add: gold used consecutive in zh-t0017 s6 and s16
- applied add: runs wrote 政变/至今 as nouns, 升级-01, :degree 大幅 and 高-01 in zh-t0017
- applied modify: gold wrote 该国/该邦 as one node in zh-t0017 s11, s12, s13; runs wrote 国 :mod 该
- applied modify: both runs wrote same-sentence coref triples in zh-t0017 s1 and s11
- applied modify: zh-t0017 gold links each event to DCT; run 2 linked dates and runs chained to the speech verb
- applied modify: zh-t0003 gold wrote digits for 一/两/三 in s1, s3, s4, s12, s25, s26, s28; both runs wrote nodes
- applied add: zh-t0003 s11: both runs wrote 万 :quant 925 or 925万, and one used 斥资-00
- applied modify: zh-t0003 s13 and s20 gold made 开始-01/继续-01 the head, unlike zh-t0017
- applied add: zh-t0003 s12 and s17: both runs kept 进行-01 as head; the guidelines drop light verbs
- applied add: zh-t0003 s1, s17, s30: both runs wrote one head with an and modifier
- applied add: zh-t0003 s8, s16, s20, s23: both runs wrote 申请-01/计划-01/限制-01
- applied add: zh-t0003 s14, s15, s16, s22, s24: the gold used process and the runs performance
- applied add: zh-t0003 s6 and s23 gold
- applied modify: zh-t0003 s3 and s5: both runs wrote :mod 可; the gold had none
- applied add: zh-t0003 s27: run 1 used have-91 with :subtraction
- applied modify: zh-t0003 s7 and s30: the gold used include-91 with 等 and 包括-01; the runs used :example
- applied add: zh-t0003 s31 gold
- applied modify: zh-t0003 s12 and s24 gold used and; run 1 used consecutive
- applied modify: zh-t0003 gold chains events inside each sentence with :overlap and uses (date :overlap event); both runs gave only DCT links
- applied modify: zh-t0003 gold used (date :overlap event) throughout

The practice material is given to you in 3 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 2 (zh-t0011)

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
        :ARG2 (s1p2 / 牌坊
            :quant (s1q / 一)
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :era (s1g / 古代
                :place (s1o / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2i / identity-91
        :ARG1 (s2p / 牌坊
            :mod (s2m / 贞孝)
            :mod (s2m2 / 节烈))
        :ARG2 (s2c / 产物
            :ARG1-of (s2d / 衍生-01
                :aspect state))
        :aspect state)
    :ARG2 (s2z / 制度
        :mod (s2j / 贞节)
        :mod (s2j2 / 旌表)
        :place (s2s / 社会
            :era (s2f / 封建)
            :place (s2o / country
                :name (s2n / name :op1 "中国")))))

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :actor (s3f / 女性)
                    :mod (s3a / and
                        :op1 (s3s / 守节-00
                            :ARG0 s3f
                            :aspect state)
                        :op2 (s3s2 / 守孝-00
                            :ARG0 s3f
                            :aspect state)))
                :aspect habitual))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3z / 社会
            :place (s3o / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3e / and
            :op1 (s3q / 贞操
                :possessor (s3w / 妇女))
            :op2 (s3q2 / 孝义
                :possessor s3w))
        :era (s3t / 时代
            :mod (s3d / 封建))
        :degree (s3g / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG2 (s4p2 / 牌坊
            :mod (s4l / and
                :op1 (s4l1 / 贞节)
                :op2 (s4l2 / 贞寿)
                :op3 (s4l3 / 贞烈)
                :op4 (s4l4 / 节孝)
                :op5 (s4l5 / 节烈)
                :mod (s4e / 等)))
        :mod (s4y / 亦)
        :mod (s4w / 会)
        :aspect state)
    :ARG2 (s4b / 不同-01
        :ARG0 (s4s / 事迹
            :mod (s4o / 生平)
            :possessor (s4r / 人士
                :quant (s4q / 每)
                :unit (s4u / 个)
                :ARG1-of (s4t / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / but-91
        :ARG1 (s5e / 存在-01
            :ARG1 (s5z / 制度
                :mod (s5j / 旌表)
                :mod (s5j2 / 贞节))
            :temporal (s5f / 早于
                :op1 (s5q / 秦代))
            :mod (s5m / 就)
            :mod (s5m2 / 已经)
            :aspect state)
        :ARG2 (s5t / 追溯-02
            :ARG0 (s5r / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5m3 / 贞孝)
                    :mod (s5m4 / 节烈))
                :ARG1-of (s5g / have-degree-91
                    :ARG2 (s5g2 / 早)
                    :ARG3 (s5g3 / 最))
                :aspect performance)
            :ARG1 (s5k / 明代)
            :aspect state))
    :op2 (s5d / 得到-01
        :ARG0 s5p
        :ARG1 (s5o / 保证-01
            :ARG0 (s5l / 法制)
            :aspect state)
        :temporal (s5y / 年间
            :mod s5k)
        :mod (s5x / 亦)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m1 / 贞孝节烈))
    :temporal (s6d / 二代
        :mod (s6m / 明清))
    :place (s6g / 各地
        :place (s6o / country
            :name (s6n / name :op1 "中国")))
    :manner (s6k / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7a / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府)
            :era (s7q / 清代))
        :ARG1 (s7y / 银两)
        :purpose (s7b / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m1 / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect performance)
        :aspect performance)
    :ARG2 (s7o / 一种
        :mod (s7qi / 其中)
        :part-of (s7f / 方法
            :quant (s7s / 三)
            :unit (s7u / 种)
            :ARG1-of (s7w / 表扬-01
                :ARG0 (s7c / 朝廷)
                :ARG1 (s7z / 旌表
                    :mod (s7j / 贞节))
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8e / 设立-01
        :ARG0 (s8d / 当局
            :era (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8g / 各地
            :place (s8o / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8b / 达到-01
        :polarity -
        :ARG0 s8d
        :ARG1 (s8x / 效果
            :mod (s8y / 彰显-00
                :ARG1 (s8a / and
                    :op1 (s8s / 守节)
                    :op2 (s8s2 / 守孝))
                :aspect state))
        :cause (s8l / 有限-01
            :ARG0 (s8u / 数目
                :possessor (s8k / 银两
                    :ARG1-of (s8r / 拨发-01
                        :purpose (s8t / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :mod (s8z / 最后)
        :aspect process))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9z / 旌表
        :mod (s9j / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9e / 建立-01
            :ARG1 (s9c / country
                :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10c / 冲击-01
        :ARG1 (s10x2 / 习惯
            :mod (s10f2 / 风俗)
            :ARG0-of (s10r / 要求-02
                :ARG1 (s10f / 女性)
                :ARG2 (s10h / 恪守-01
                    :ARG0 s10f
                    :ARG1 (s10z / 贞节)
                    :aspect state)
                :aspect state))
        :ARG0 (s10q / 倡议
            :ARG1-of (s10y / 引发-01
                :ARG0 (s10u / 运动
                    :mod (s10x / 新文化))
                :aspect performance)
            :topic (s10a / and
                :op1 (s10j / 解放-00
                    :ARG1 s10f)
                :op2 (s10k / 平等-01
                    :ARG0 (s10l / 男女))))
        :temporal (s10t / 不久)
        :mod (s10v / 即)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :ARG0 (s11g / 国民政府)
    :ARG1 (s11z / 旌表
        :mod (s11j / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect state))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12g / government-organization
        :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
    :ARG1 (s12p / 牌坊
        :mod (s12m1 / 贞孝)
        :mod (s12m2 / 节烈)
        :quant (s12q / 一)
        :unit (s12u / 座)
        :mod (s12l / 最后)
        :mod (s12m / and
            :op1 (s12x / 现存)
            :op2 (s12k / 考证-00
                :ARG1 (s12s / 时间)
                :mod (s12c / 可)
                :aspect state))
        :place (s12o / country
            :name (s12n2 / name :op1 "中国")))
    :manner (s12e / 考查-01
        :ARG0 s12g
        :aspect activity)
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13l / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 该县
                    :refer-number singular)))
        :aspect state)
    :op2 (s13b / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13w / individual-person
            :name (s13n3 / name :op1 "廖黄氏")
            :mod (s13k / 寡妇
                :mod (s13j / 守节)))
        :temporal (s13y / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :place (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant (s14q / 四)
            :mod (s14e / string-entity :value "节励松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14r / 总统
                            :mod (s14d / 大)
                            :quant (s14ord / 第二)
                            :unit (s14u / 任))))
                :aspect performance))
        :ARG2 s14s
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01
        :ARG0 (s15x / 形式
            :mod (s15j / 建筑))
        :cause (s15y / 因应-00
            :ARG1 (s15g / 地区
                :mod (s15e / 各))
            :aspect state)
        :degree (s15l / 略有)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15x
            :ARG2 (s15f / 形式
                :mod (s15p / 牌楼))
            :mod (s15m / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15f2 / 形式
                :mod (s15h / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant (s16q / 四)
            :mod (s16d / 大)
            :place (s16u / 上面)
            :ARG1-of (s16c / 常用-00
                :aspect habitual))
        :ARG2 (s16e / string-entity :value "钦旌节孝"
            :mod (s16g / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16s / 事迹
                :mod (s16r / 资料)
                :mod (s16x / 相)
                :possessor (s16f / 节妇))
            :place (s16w / 其下)
            :mod (s16k / 可能)
            :aspect state)
        :op2 (s16p / 附-01
            :ARG1 (s16t / 诗句
                :mod (s16h / 对联)
                :mod (s16y / 相关))
            :place (s16l / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17b / 兴建-01
    :ARG1 (s17p / 牌坊
        :mod (s17m1 / 贞孝节烈))
    :condition (s17z / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1-of (s17d / 得到-01
            :mod (s17m / 必须)
            :aspect performance)
        :aspect performance)
    :mod (s17c / 才能)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18a / 掌控-01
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
            :op1 (s18f / 查访-00
                :ARG0 s18g
                :aspect performance))
        :aspect habitual)
    :op3 (s18q / 奏请-00
        :ARG0 s18g
        :ARG1 (s18x / 旌表)
        :manner (s18t / 上报-00
            :ARG2 (s18l / government-organization
                :name (s18n / name :op1 "礼部"))
            :aspect habitual)
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19f / 允许-01
        :ARG0 (s19g / 政府
            :mod (s19m / 北洋))
        :ARG1 (s19e / and
            :op1 (s19r / 人
                :ARG1-of (s19w / 褒扬-00
                    :aspect performance)
                :mod (s19j / 旌表)
                :mod (s19j2 / 贞节))
            :op2 (s19k / 家属)
            :op3 (s19t / 同乡))
        :ARG2 (s19c / and
            :op1 (s19b / 建-01
                :ARG0 s19e
                :ARG1 (s19x / 坊)
                :affectee s19r
                :aspect performance)
            :op2 (s19l / 立-00
                :ARG0 s19e
                :ARG1 (s19y / 碑)
                :aspect performance))
        :temporal (s19h / 时期
            :mod s19g)
        :aspect habitual)
    :op2 (s19z / 撰写-01
        :ARG0 (s19o / 官员
            :mod (s19d / 地方))
        :ARG1 (s19p / 碑文)
        :manner (s19q / 亲)
        :mod (s19u / 亦)
        :mod (s19v / 会)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20c / 撰写-01
    :ARG0 (s20h / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20o / have-org-role-92
            :ARG2 (s20g / government-organization
                :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20j / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20w / individual-person
        :name (s20n3 / name :op1 "牛萧福贞")
        :mod (s20k / 寡妇)
        :ARG1-of (s20d / 惨死-00
            :place (s20x / city
                :name (s20n4 / name :op1 "成都"))
            :aspect performance))
    :temporal (s20t / date-entity
        :era (s20e / 民国)
        :year (s20y / 十三)
        :month (s20m / 十一))
    :mod (s20r / 如)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21r / 地区
            :mod (s21t / 台金))
        :ARG2 (s21p / 牌坊
            :mod (s21m1 / 贞孝)
            :mod (s21m2 / 节烈)
            :quant (s21q / 10
                :mod (s21m / 至少))
            :unit (s21u / 座))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21b / building
            :name (s21n / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :part-of s21p
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n2 / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21h / 国定))
        :mod (s21k / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22i / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22m1 / 贞孝)
        :mod (s22m2 / 节烈)
        :mod (s22o / 其他)
        :ARG1-of (s22y / 有名-01
            :aspect state))
    :ARG1 (s22a / and
        :op1 (s22b / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22n2 / name :op1 "大甲区")
                    :part-of (s22c / city
                        :name (s22n3 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22b2 / building
            :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22w2 / 位于-01
                :ARG1 (s22k / park
                    :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22c2 / city
                        :name (s22n6 / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23m / newspaper
        :name (s23n / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23a / and
        :op1 (s23e / exist-91
            :ARG1 (s23c / city
                :name (s23n2 / name :op1 "厦门市")
                :part-of (s23f / province
                    :name (s23n3 / name :op1 "福建省")))
            :ARG2 (s23p / 牌坊
                :mod (s23m1 / 贞孝)
                :mod (s23m2 / 节烈)
                :quant (s23q / 11)
                :unit (s23u / 座)
                :mod (s23t / 总共))
            :temporal (s23x / 现在)
            :mod (s23s / 还)
            :aspect state)
        :op2 (s23e2 / exist-91
            :ARG1 (s23h / province
                :name (s23n4 / name :op1 "湖南省"))
            :ARG2 (s23p2 / 牌坊
                :quant (s23q2 / 1
                    :mod (s23z / 至少))
                :unit (s23u2 / 座))
            :aspect state))
    :temporal (s23d / date-entity :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24k / 认为-01
    :ARG0 (s24s / 社会
        :era (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24m / 贞节))
            :ARG1 (s24z / 自由
                :possessor (s24f / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24s2 / 社会
                    :era (s24y / 封建)))
            :aspect state))
    :mod (s24u / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25k / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25g / 工具
                :purpose (s25j / 炫耀-01
                    :ARG0 (s25d / 人家
                        :mod (s25h / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25z / 地位
                        :mod (s25y / 显赫)
                        :possessor s25d)
                    :aspect habitual))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25c / 关怀-01
            :polarity -
            :ARG0 s25d
            :ARG1 (s25w / 妇女
                :mod (s25e / 守节))
            :mod (s25r / 真正)
            :aspect state))
    :mod (s25u / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2d)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3k)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3s2)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4b)
               (document-creation-time :before s4t)
               (document-creation-time :before s5e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s5r)
               (document-creation-time :before s5d)
               (document-creation-time :overlap s5o)
               (s5y :contained s5d)
               (document-creation-time :before s6x)
               (s6d :contained s6x)
               (document-creation-time :before s7a)
               (document-creation-time :before s7b)
               (document-creation-time :before s7i)
               (document-creation-time :before s7w)
               (document-creation-time :before s8e)
               (document-creation-time :before s8b)
               (document-creation-time :before s8l)
               (document-creation-time :before s8r)
               (document-creation-time :before s8t)
               (document-creation-time :before s8y)
               (document-creation-time :before s9s)
               (document-creation-time :before s9e)
               (s9s :before s9e)
               (document-creation-time :before s10c)
               (document-creation-time :before s10y)
               (document-creation-time :before s10r)
               (document-creation-time :before s10h)
               (s10t :contained s10c)
               (document-creation-time :before s11a)
               (document-creation-time :before s11e)
               (s11a :before s11e)
               (document-creation-time :before s12f)
               (document-creation-time :before s12e)
               (document-creation-time :overlap s12k)
               (s12d :contained s12f)
               (document-creation-time :overlap s13l)
               (document-creation-time :before s13b)
               (s13y :contained s13b)
               (document-creation-time :before s14f)
               (document-creation-time :before s14k)
               (document-creation-time :before s14t)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s15y)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16c)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16p)
               (document-creation-time :overlap s17b)
               (document-creation-time :overlap s17z)
               (document-creation-time :overlap s17d)
               (document-creation-time :overlap s18a)
               (document-creation-time :overlap s18b)
               (document-creation-time :overlap s18f)
               (document-creation-time :overlap s18q)
               (document-creation-time :overlap s18t)
               (s18b :before s18f)
               (s18q :before s18t)
               (document-creation-time :before s19f)
               (document-creation-time :before s19w)
               (document-creation-time :before s19b)
               (document-creation-time :before s19l)
               (document-creation-time :before s19z)
               (s19h :contained s19f)
               (document-creation-time :before s20c)
               (document-creation-time :before s20d)
               (s20t :contained s20c)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21w)
               (document-creation-time :before s21l)
               (document-creation-time :overlap s22i)
               (document-creation-time :overlap s22y)
               (document-creation-time :overlap s22w)
               (document-creation-time :overlap s22w2)
               (document-creation-time :before s23r)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23e2)
               (document-creation-time :overlap s23x)
               (s23d :contained s23r)
               (document-creation-time :overlap s24k)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s24i)
               (document-creation-time :overlap s25k)
               (document-creation-time :overlap s25i)
               (document-creation-time :overlap s25j)
               (document-creation-time :overlap s25c))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3b)
            (author :full-affirmative s3k)
            (author :full-affirmative s3s)
            (author :full-affirmative s3s2)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-affirmative s4t)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5r)
            (author :full-affirmative s5d)
            (author :full-affirmative s5o)
            (author :full-affirmative s6x)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7w)
            (author :full-affirmative s8e)
            (author :full-negative s8b)
            (author :full-affirmative s8l)
            (author :full-affirmative s8r)
            (author :full-affirmative s8t)
            (author :full-affirmative s8y)
            (author :full-affirmative s9s)
            (author :full-affirmative s9e)
            (author :full-affirmative s10c)
            (author :full-affirmative s10y)
            (author :full-affirmative s10r)
            (author :full-affirmative s10h)
            (author :full-affirmative s11a)
            (author :full-affirmative s11e)
            (author :full-affirmative s12f)
            (author :full-affirmative s12e)
            (author :full-affirmative s12k)
            (author :full-affirmative s13l)
            (author :full-affirmative s13b)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15d)
            (author :full-affirmative s15y)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :full-affirmative s16c)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16p)
            (author :full-affirmative s17b)
            (author :full-affirmative s17z)
            (author :full-affirmative s17d)
            (author :full-affirmative s18a)
            (author :full-affirmative s18b)
            (author :full-affirmative s18f)
            (author :full-affirmative s18q)
            (author :full-affirmative s18t)
            (author :full-affirmative s19f)
            (author :full-affirmative s19w)
            (author :full-affirmative s19b)
            (author :full-affirmative s19l)
            (author :full-affirmative s19z)
            (author :full-affirmative s20c)
            (author :full-affirmative s20d)
            (author :full-affirmative s21e)
            (author :full-affirmative s21w)
            (author :full-affirmative s21l)
            (author :full-affirmative s22i)
            (author :full-affirmative s22y)
            (author :full-affirmative s22w)
            (author :full-affirmative s22w2)
            (author :full-affirmative s23r)
            (author :full-affirmative s23e)
            (author :full-affirmative s23e2)
            (author :full-affirmative s24k)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25k)
            (author :full-affirmative s25i)
            (author :full-affirmative s25j)
            (author :full-negative s25c))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s17p)
            (s17p :same-entity s21p)
            (s21p :same-entity s22p)
            (s22p :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s9z :same-entity s11z)
            (s7d :same-entity s8d)
            (s1o :same-entity s2o)
            (s2o :same-entity s3o)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1b / 牌坊
            :mod (s1m1 / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1b2 / 牌坊
            :quant (s1q / 一)
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1b
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :era (s1g / 古代
                :place (s1k / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2b / 牌坊
        :mod (s2m1 / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2m3 / 贞节)
                :mod (s2m4 / 旌表)
                :possessor (s2s / 社会
                    :era (s2f / 封建)
                    :place (s2k / country
                        :name (s2n / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3b / 牌坊
            :mod (s3m1 / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :ARG0-of (s3y / 用于-01
                :ARG1 (s3e / 表扬-01
                    :ARG1 (s3x / 行为
                        :ARG0-of (s3s1 / 守节-01
                            :ARG0 (s3w / 女性)
                            :aspect state)
                        :ARG0-of (s3s2 / 守孝-01
                            :ARG0 s3w
                            :aspect state))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3c / country
                :name (s3n / name :op1 "中国"))
            :era (s3t / 时代
                :mod (s3f / 封建)))
        :ARG1 (s3a / and
            :op1 (s3g / 贞操
                :possessor (s3fu / 妇女))
            :op2 (s3o / 孝义
                :possessor s3fu))
        :degree (s3d / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4b / 牌坊
            :mod (s4m1 / 贞孝节烈))
        :ARG2 (s4p / 牌坊
            :example (s4a / and
                :op1 (s4e1 / 贞节)
                :op2 (s4e2 / 贞寿)
                :op3 (s4e3 / 贞烈)
                :op4 (s4e4 / 节孝)
                :op5 (s4e5 / 节烈))
            :mod (s4m2 / 等))
        :mod (s4y / 亦)
        :mod (s4hu / 会)
        :aspect performance)
    :ARG2 (s4d / 不同-01
        :ARG0 (s4s / 事迹
            :mod (s4sh / 生平)
            :possessor (s4r / 人士
                :quant (s4qq / 每个)
                :ARG1-of (s4e / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / but-91
        :ARG1 (s5e / 存在-01
            :ARG1 (s5z / 制度
                :mod (s5m1 / 旌表)
                :mod (s5m2 / 贞节))
            :temporal (s5q / 早于
                :op1 (s5qin / 秦代))
            :mod (s5y / 已经)
            :mod (s5j / 就)
            :aspect state)
        :ARG2 (s5t / 追溯-02
            :ARG0 (s5r / 记载
                :topic (s5p / 牌坊
                    :mod (s5m3 / 贞孝)
                    :mod (s5m4 / 节烈))
                :ARG1-of (s5h / have-degree-91
                    :ARG2 (s5zao / 早)
                    :ARG3 (s5zui / 最)))
            :ARG1 (s5ming / 明代)
            :aspect state))
    :op2 (s5g / 得到-01
        :ARG0 s5p
        :ARG1 (s5bz / 保证
            :mod (s5fz / 法制))
        :temporal (s5n / 年间
            :mod s5ming)
        :mod (s5y2 / 亦)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6j / 兴建-01
    :ARG1 (s6b / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6d / 二代
        :mod (s6mq / 明清))
    :place (s6g / 各地
        :place (s6k / country
            :name (s6n / name :op1 "中国")))
    :manner (s6y / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m1 / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect performance)
        :temporal (s7q / 清代)
        :aspect habitual)
    :ARG2 (s7f / 方法
        :quant (s7o / 一)
        :unit (s7u / 种)
        :mod (s7qz / 其中)
        :part-of (s7f2 / 方法
            :quant (s7s / 三)
            :unit (s7u2 / 种)
            :ARG1-of (s7e / 表扬-01
                :ARG0 (s7c / 朝廷)
                :ARG1 (s7z / 旌表
                    :mod (s7m3 / 贞节))
                :aspect habitual)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :era (s8q / 清代))
        :ARG1 (s8t / 节孝祠)
        :place (s8g / 各地
            :place (s8k / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8da / 达到-01
        :polarity -
        :ARG0 s8d
        :ARG1 (s8e / 效果
            :ARG1-of (s8z / 彰显-01
                :ARG0 s8d
                :ARG1 (s8a / and
                    :op1 (s8s1 / 守节-01)
                    :op2 (s8s2 / 守孝-01))
                :aspect performance))
        :cause (s8l / 有限-01
            :ARG0 (s8sh / 数目
                :possessor (s8y / 银两
                    :ARG1-of (s8b2 / 拨发-01
                        :ARG0 s8d
                        :purpose (s8j / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :mod (s8zh / 最后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9z / 旌表
        :mod (s9m / 贞节))
    :mod (s9r / 仍)
    :temporal (s9h / 后
        :op1 (s9j / 建立-01
            :ARG1 (s9c / country
                :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10c / 冲击-01
        :ARG0 (s10a / and
            :op1 (s10j / 解放-01
                :ARG1 (s10w / 女性)
                :ARG1-of (s10y / 引发-01
                    :ARG0 (s10yd / 运动
                        :mod (s10x / 新文化))
                    :aspect performance)
                :aspect performance)
            :op2 (s10d / 倡议-01
                :topic (s10p / 平等-01
                    :ARG0 (s10nn / 男女)
                    :aspect state)
                :aspect performance))
        :ARG1 (s10x2 / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10q / 要求-01
                :ARG1 (s10h / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10z / 贞节)
                    :aspect state)
                :aspect state))
        :temporal (s10bj / 不久)
        :mod (s10ji / 即)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / 国民政府)
    :ARG1 (s11z / 旌表
        :mod (s11m / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12k / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 (s12b / 牌坊
            :quant (s12q / 一)
            :unit (s12u / 座)
            :mod (s12m1 / 贞孝)
            :mod (s12m2 / 节烈)
            :mod (s12zh / 最后)
            :place (s12g / country
                :name (s12n2 / name :op1 "中国"))
            :ARG1-of (s12x / 现存-01
                :aspect state)
            :ARG1-of (s12ka / 考证-01
                :ARG1 (s12t / 时间)
                :mod (s12ke / 可)
                :aspect state))
        :temporal (s12d / date-entity :year 2015)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13b / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13c / human-settlement
            :name (s13n1 / name :op1 "柳树" :op2 "村")
            :part-of (s13z / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 该县
                    :refer-number singular)))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13cm / 村民
            :mod (s13dd / 当地))
        :ARG1 s13b
        :affectee (s13k / 寡妇
            :ARG0-of (s13s / 守节-01
                :aspect state)
            :name (s13n3 / name :op1 "廖黄氏"))
        :temporal (s13d / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14h / 石匾)
        :place (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 四字
            :mod (s14s / string-entity :value "节励松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14zt / 总统
                            :mod (s14da / 大)
                            :quant (s14r / 第二)
                            :unit (s14u / 任))))
                :aspect performance))
        :ARG2 s14h
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01
        :ARG0 (s15f / 形式
            :mod (s15m / 建筑))
        :cause (s15y / 因应-01
            :ARG1 (s15g / 地区
                :quant (s15q / 各)))
        :mod (s15l / 略有)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 (s15f2 / 形式
                :mod (s15yb / 一般))
            :ARG2 (s15p / 形式
                :mod (s15pl / 牌楼))
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15sh / 少数)
            :ARG2 (s15mb / 形式
                :mod (s15mu / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant (s16q / 四)
            :mod (s16d / 大)
            :ARG1-of (s16y / 用-01
                :mod (s16c / 常)
                :place (s16s / 上面)
                :aspect habitual))
        :ARG2 (s16t / string-entity :value "钦旌节孝"
            :mod (s16e / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16sh / 资料
                :mod (s16jf / 节妇)
                :mod (s16sj / 事迹))
            :place (s16qx / 其下)
            :mod (s16ke / 可能)
            :aspect state)
        :op2 (s16f / 附-01
            :ARG1 (s16ss / 诗句
                :mod (s16dl / 对联)
                :mod (s16xg / 相关))
            :place (s16lc / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17x / 兴建-01
    :ARG1 (s17b / 牌坊
        :mod (s17m / 贞孝节烈))
    :condition (s17z / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1-of (s17d / 得到-01
            :mod (s17bx / 必须)
            :aspect performance)
        :aspect performance)
    :mod (s17c / 才能)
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
        :ARG2 (s18du / 督抚
            :mod (s18zs / 直省))
        :temporal (s18h / 后
            :op1 (s18ch / 查访-01
                :ARG0 s18g
                :aspect performance))
        :aspect habitual)
    :op3 (s18q / 奏请-01
        :ARG0 s18g
        :ARG1 (s18z / 旌表)
        :temporal (s18s / 上报-01
            :ARG0 s18g
            :ARG2 (s18l / 礼部)
            :aspect performance)
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19j / 建-01
            :ARG0 (s19b / and
                :op1 (s19r / 人
                    :ARG1-of (s19e / 褒扬-01
                        :ARG0 (s19z / 旌表
                            :mod (s19m / 贞节))
                        :aspect performance))
                :op2 (s19f / 家属)
                :op3 (s19t / 同乡))
            :ARG1 (s19a2 / and
                :op1 (s19k / 坊)
                :op2 (s19bei / 碑))
            :affectee s19r
            :aspect performance)
        :temporal (s19s / 时期
            :mod (s19bb / 政府
                :mod (s19by / 北洋)))
        :aspect habitual)
    :op2 (s19c / 撰-01
        :ARG0 (s19o / 官员
            :mod (s19d / 地方))
        :ARG1 (s19w / 碑文)
        :mod (s19y2 / 亦)
        :mod (s19hu / 会)
        :mod (s19q / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20c / 撰写-01
    :ARG0 (s20h / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20o / have-org-role-92
            :ARG2 (s20g / government-organization
                :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20z / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20w / 寡妇
        :name (s20n3 / name :op1 "牛萧福贞")
        :ARG1-of (s20s / 惨死-01
            :place (s20t / city
                :name (s20n4 / name :op1 "成都"))
            :aspect performance))
    :temporal (s20d / date-entity
        :era (s20e / 民国)
        :year (s20y / 十三)
        :month (s20m / 十一))
    :mod (s20r / 如)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21d / 地区
            :mod (s21t / 台金))
        :ARG2 (s21b / 牌坊
            :quant (s21q / 10
                :mod (s21l / 至少))
            :unit (s21u / 座)
            :mod (s21m1 / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21j / 列为-01
        :ARG1 (s21f / building
            :name (s21n / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :part-of s21b
            :ARG1-of (s21w / 位于-01
                :ARG2 (s21x / county
                    :name (s21n2 / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21gd / 国定))
        :mod (s21gen / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22i / 包括-01
    :ARG1 (s22b / 牌坊
        :mod (s22o / 其他)
        :mod (s22m1 / 贞孝)
        :mod (s22m2 / 节烈)
        :ARG0-of (s22y / 有名-01
            :aspect state))
    :ARG2 (s22a / and
        :op1 (s22l / building
            :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
            :ARG1-of (s22w / 位于-01
                :ARG2 (s22d / city-district
                    :name (s22n2 / name :op1 "大甲区")
                    :part-of (s22t / city
                        :name (s22n3 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22h / building
            :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG1-of (s22w2 / 位于-01
                :ARG2 (s22p / park
                    :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22t2 / city
                        :name (s22n6 / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23w / newspaper
        :name (s23n / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23a / and
        :op1 (s23e / exist-91
            :ARG1 (s23x / city
                :name (s23n2 / name :op1 "厦门市")
                :part-of (s23f / province
                    :name (s23n3 / name :op1 "福建省")))
            :ARG2 (s23b / 牌坊
                :quant (s23q / 11)
                :unit (s23u / 座)
                :mod (s23z / 总共)
                :mod (s23m1 / 贞孝)
                :mod (s23m2 / 节烈))
            :temporal (s23xz / 现在)
            :mod (s23h / 还)
            :aspect state)
        :op2 (s23e2 / exist-91
            :ARG1 (s23hn / province
                :name (s23n4 / name :op1 "湖南省"))
            :ARG2 (s23b2 / 牌坊
                :quant (s23q2 / 1
                    :mod (s23l / 至少))
                :unit (s23u2 / 座))
            :aspect state))
    :temporal (s23d / date-entity :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24j / 贞节))
            :ARG1 (s24z / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24fs / 社会
                    :era (s24f / 封建)))
            :aspect state))
    :mod (s24pu / 普遍)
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
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25d / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25z / 地位
                        :mod (s25xh / 显赫)
                        :possessor s25h)
                    :aspect habitual))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25gh / 关怀-01
            :polarity -
            :ARG0 s25h
            :ARG1 (s25fn / 妇女
                :ARG0-of (s25s / 守节-01
                    :aspect state))
            :mod (s25zz / 真正)
            :aspect state))
    :mod (s25yi / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :before s2d)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3k)
               (document-creation-time :overlap s4q)
               (document-creation-time :overlap s4d)
               (document-creation-time :before s5e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s5g)
               (document-creation-time :before s6j)
               (document-creation-time :before s7b)
               (document-creation-time :before s7x)
               (document-creation-time :before s8s)
               (document-creation-time :before s8da)
               (document-creation-time :before s9s)
               (document-creation-time :before s9j)
               (s9j :before s9s)
               (document-creation-time :before s10c)
               (document-creation-time :before s11f)
               (document-creation-time :before s11e)
               (s11e :before s11f)
               (document-creation-time :before s12k)
               (document-creation-time :before s12f)
               (s12k :before s12f)
               (s12d :contained s12f)
               (document-creation-time :overlap s13w)
               (document-creation-time :before s13j)
               (s13d :contained s13j)
               (document-creation-time :before s14f)
               (document-creation-time :before s14k)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16f)
               (document-creation-time :overlap s17x)
               (document-creation-time :overlap s18k)
               (document-creation-time :overlap s18b)
               (document-creation-time :overlap s18q)
               (s18k :before s18b)
               (s18b :before s18q)
               (document-creation-time :before s19y)
               (document-creation-time :before s19c)
               (document-creation-time :before s20c)
               (s20d :contained s20c)
               (document-creation-time :overlap s21e)
               (document-creation-time :before s21j)
               (document-creation-time :overlap s22i)
               (document-creation-time :before s23r)
               (s23d :contained s23r)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23e2)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s24i)
               (document-creation-time :overlap s25r)
               (document-creation-time :overlap s25i)
               (document-creation-time :overlap s25gh))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s4q)
            (author :full-affirmative s4d)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5g)
            (author :full-affirmative s6j)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s8s)
            (author :full-negative s8da)
            (author :full-affirmative s9s)
            (author :full-affirmative s9j)
            (author :full-affirmative s10c)
            (author :full-affirmative s11f)
            (author :full-affirmative s11e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :neutral-affirmative s16f)
            (author :full-affirmative s17x)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s19y)
            (author :full-affirmative s19c)
            (author :full-affirmative s20c)
            (author :full-affirmative s21e)
            (author :full-affirmative s21j)
            (author :full-affirmative s22i)
            (author :full-affirmative s23r)
            (author :full-affirmative s23e)
            (author :full-affirmative s23e2)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-negative s25gh))
    :coref ((s1b :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s4b)
            (s4b :same-entity s5p)
            (s5p :same-entity s6b)
            (s6b :same-entity s7p)
            (s7p :same-entity s8p)
            (s8d :same-entity s9g)
            (s12b :same-entity s13b)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 社会 :mod 封建
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 identity-91; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect state; identity-91 :aspect state; have-cause-91 :ARG2 制度; 制度 :mod 贞节; 社会 :era 封建
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :actor 女性; and :op1 守节-00; 守节-00; 守节-00 :ARG0 女性; 守节-00 :aspect state; and :op2 守孝-00; 守孝-00; 守孝-00 :ARG0 女性; 守孝-00 :aspect state ... (5 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; and :mod 等; 等; 区分-02 :mod 亦; 区分-02 :mod 会; 会; 区分-02 :aspect state; have-cause-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士 ... (2 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (12 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊 ... (21 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 二代; 二代; 二代 :mod 明清; 各地 :place country
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"; 方法 :purpose 表扬-01; identity-91 :era 清代
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 当局 :era 清代; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :aspect performance; 方法 :part 一种; 方法 :quant 三; 三; 方法 :unit 种; 种 ... (2 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 :mod 彰显-01; 彰显-01 ... (3 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :place country; have-cause-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 效果 :mod 彰显-00; 彰显-00; 彰显-00 :ARG1 and; 彰显-00 :aspect state; 达到-01 :cause 有限-01; 数目 :possessor 银两; 建-01 :aspect performance; 达到-01 :mod 最后; 达到-01 :aspect process
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect habitual
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01 ... (9 more)
  you have, the gold does not: but-91 :ARG2 冲击-01; 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 要求-02 :aspect state; 冲击-01 :ARG0 倡议; 倡议; 引发-01 :ARG1 倡议; 倡议 :topic and; and :op1 解放-00; 解放-00; 解放-00 :ARG1 女性; and :op2 平等-01; 平等-01 :ARG0 男女; 冲击-01 :temporal 不久 ... (2 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 国民政府; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国; 现存-01 :aspect state; and :op2 考证-01; 考证-01 ... (4 more)
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; and :op1 现存; 现存; and :op2 考证-00; 考证-00; 考证-00 :ARG1 时间; 考证-00 :mod 可; 考证-00 :aspect state; 牌坊 :place country; country; country :name name ... (10 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (4 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 该县 :part human-settlement; 该县; 该县 :refer-number singular ... (6 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二 ... (7 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 四; 四; 字 :mod string-entity; string-entity; string-entity :value "节励松筠"; 题写-01 :ARG1 字; have-org-role-92 :ARG1 individual-person ... (8 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; contrast-01 :ARG2 and-contrast; and-contrast ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 因应-00; 因应-00; 因应-00 :ARG1 地区; 地区 :mod 各; 因应-00 :aspect state; 不同-01 :degree 略有; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91 ... (3 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (17 more)
  you have, the gold does not: and :op1 identity-91; 字 :place 上面; 常用-00 :ARG1 字; 常用-00; 常用-00 :aspect habitual; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 资料 ... (12 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"
  you have, the gold does not: 准许-01 :ARG0 官方; 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 ... (6 more)
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :ARG0 官; 查访-00 :aspect performance; 报告-01 :aspect habitual; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :manner 上报-00; 上报-00; 上报-00 :ARG2 government-organization ... (2 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表 :mod 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡 ... (24 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 北洋; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :aspect performance; 人 :mod 旌表; 人 :mod 贞节; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊 ... (21 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :place city ... (4 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 惨死-00 :ARG1 individual-person; 惨死-00; 惨死-00 :place city; 惨死-00 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国; date-entity :year 十三 ... (3 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 10; 10 :mod 至少; 牌坊 :part building; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG0 building; name :op2 "县"; 列为-01 :mod 更; 更
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name ... (10 more)
  you have, the gold does not: 有名-01 :ARG1 牌坊; 有名-01; 有名-01 :aspect state; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state ... (12 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (9 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; 11; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and :op2 exist-91 ... (10 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 社会 :mod 现代; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会
  you have, the gold does not: 社会 :era 现代; and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)); (author :full-affirmative 设立-01(s8)) ... (93 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 表扬-01(s3)); (document-creation-time :overlap 看重-01(s3)); (document-creation-time :overlap 守节-00(s3)); (document-creation-time :overlap 守孝-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-00(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (document-creation-time :overlap 区分-02(s4)); (document-creation-time :overlap 不同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 记载-01(s5)); (document-creation-time :overlap 保证-01(s5)); (年间(s5) :contained 得到-01(s5)); (author :full-affirmative 记载-01(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (二代(s6) :contained 兴建-01(s6)) ... (92 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :mod 封建
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :era 封建; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性 ... (1 more)
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG0 奖励; 用于-01; 用于-01 :ARG1 表扬-01; 守节-01 :ARG0 行为; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect state; 守孝-01 :ARG0 行为; 守孝-01 ... (9 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个 ... (4 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; 牌坊 :mod 等; 等; 区分-02 :mod 亦; 区分-02 :mod 会; 会; 区分-02 :aspect performance; have-cause-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹 ... (5 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早; 最 :degree 早 ... (7 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载; 牌坊 :mod 贞孝; 贞孝 ... (14 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 二代; 二代; 二代 :mod 明清; 各地 :place country
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三" ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect habitual; identity-91 :ARG2 方法; 方法 :quant 一; 一; 方法 :unit 种; 种 ... (10 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 :mod 彰显-01; and :op1 守节 ... (3 more)
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :place country; have-cause-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 彰显-01 :ARG1 效果; 彰显-01 :ARG0 当局; and :op1 守节-01; 守节-01; and :op2 守孝-01; 守孝-01; 达到-01 :cause 有限-01; 数目 :possessor 银两; 拨发-01 :ARG0 当局 ... (2 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect habitual
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; 女性; 倡议-01 :ARG1 and; and; and :op1 平等-01 ... (3 more)
  you have, the gold does not: but-91 :ARG2 冲击-01; 冲击-01 :ARG0 and; 倡议-01 :topic 平等-01; 平等-01 :ARG0 男女; 要求-01 :ARG0 习惯; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 要求-01 :aspect state; 冲击-01 :temporal 不久; 冲击-01 :mod 即; 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 国民政府; 废除-01 :temporal 后; 后 :op1 执政-01
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; and; and :op1 现存-01; 现存-01 :place 中国; 中国; and :op2 考证-01; 考证-01 :aspect process ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; 考查-01 :aspect performance; consecutive :op2 发现-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :place country; country; country :name name; name ... (8 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (10 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 该县 :part human-settlement; 该县; 该县 :refer-number singular ... (11 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二 ... (5 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 放-01 :aspect performance; 四字 :mod string-entity; string-entity; string-entity :value "节励松筠"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统; 总统 :mod 大; 大 ... (4 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; and-contrast :ARG2 identity-91 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 因应-01; 不同-01 :mod 略有; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; and :op2 identity-91; 形式
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (17 more)
  you have, the gold does not: and :op1 identity-91; 用-01 :ARG1 字; 用-01; 用-01 :mod 常; 常; 用-01 :place 上面; 用-01 :aspect habitual; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01 ... (12 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"
  you have, the gold does not: 准许-01 :ARG0 官方; 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name ... (7 more)
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 报告-01 :aspect habitual; consecutive :op3 奏请-01; 奏请-01; 奏请-01 :ARG0 官; 奏请-01 :ARG1 旌表; 奏请-01 :temporal 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 礼部; 礼部 ... (1 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01 ... (21 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :ARG1 建-01; 建-01; 建-01 :ARG0 and; 褒扬-01 :ARG0 旌表; 建-01 :ARG1 and; and :op1 坊; 坊; and :op2 碑; 碑; 建-01 :affectee 人; 建-01 :aspect performance; 允许-01 :temporal 时期; 时期 ... (14 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person; individual-person :name name ... (7 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee 寡妇; 寡妇 :name name; 惨死-01 :ARG1 寡妇; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国 ... (4 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊; 位于-01 :ARG1 county
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 10; 10 :mod 至少; 牌坊 :part building; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG1 building; 位于-01 :ARG2 county; name :op2 "县"; 列为-01 :mod 更 ... (1 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 包括-01 :ARG0 牌坊; 牌坊 :mod 有名; 有名; 包括-01 :ARG1 and; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district ... (12 more)
  you have, the gold does not: 包括-01 :ARG1 牌坊; 有名-01 :ARG0 牌坊; 有名-01; 有名-01 :aspect state; 包括-01 :ARG2 and; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG2 city-district; city-district; city-district :name name ... (14 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (9 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; 11; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and :op2 exist-91 ... (10 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 守节-01 :ARG0 妇女; 守节-01; 守节-01 :aspect state; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (author :full-affirmative identity-91(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)) ... (110 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (document-creation-time :overlap 不同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达到-01(s8)); (author :full-negative 达到-01(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (document-creation-time :before 建立-01(s9)); (建立-01(s9) :before 实行-01(s9)); (当局(s8) :same-entity 政府(s9)); (执政-01(s11) :before 废除-01(s11)); (document-creation-time :before 考查-01(s12)); (考查-01(s12) :before 发现-01(s12)); (date-entity(s12) :contained 发现-01(s12)); (author :full-affirmative 考查-01(s12)) ... (30 more)

## Practice document 3 (zh-t0012)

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
        :ARG1 (s1t / test
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i0 / identity-91
                :ARG2 (s1t2 / test
                    :name (s1n2 / name :op1 "DSE"))))
        :temporal (s1j / 今日)
        :temporal (s1d / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1f / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n3 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / person
            :quant (s1q / 一)
            :unit (s1u / 位)
            :mod (s1m / 二度)
            :ARG0-of (s1p / 参加-01
                :ARG1 s1t2
                :aspect performance)
            :ARG1-of (s1i / identity-91
                :ARG2 (s1v / 维基人)
                :aspect state)
            :refer-number singular)
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1d2 / 大-01
                :ARG0 (s1y / 压力
                    :topic (s1r / 重考-00
                        :ARG0 s1c
                        :ARG1 s1t2
                        :aspect performance)
                    :affectee s1c)
                :degree (s1h / 很)
                :aspect state)
            :ARG2 (s1g / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1c
                    :topic (s1e / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1x / university
                            :name (s1xn / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :mod (s1y2 / 愈发)
                :mod (s1o2 / 只会)
                :temporal (s1tm / 推移-00
                    :ARG0 (s1s / 时间)
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2h0 / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥-01
            :ARG0 s2a
            :ARG1 (s2k / 科
                :quant (s2q / 一))
            :mod (s2s / 失常)
            :place (s2t / test
                :name (s2n3 / name :op1 "DSE")
                :temporal (s2y / 去年))
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 s2a
            :ARG1 (s2u / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :polarity -
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / 专业
                :quant (s2q2 / 一)
                :unit (s2u2 / 个)
                :part-of (s2u3 / university
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 s2a
                    :polarity -
                    :mod (s2p / 并)
                    :aspect state))
            :mod (s2o / 只能)
            :aspect performance)
        :op4 (s2d / 感到-01
            :ARG0 s2a
            :ARG1 (s2e / 痛苦-01
                :ARG0 s2a
                :degree (s2d2 / 十分)
                :aspect state)
            :cause (s2t3 / thing
                :refer-person 3rd
                :refer-number singular)
            :aspect state)
        :op5 (s2l / 下定-01
            :ARG0 s2a
            :ARG1 (s2j / 决心
                :topic (s2cc / consecutive
                    :op1 (s2tx / 退学-01
                        :ARG0 s2a
                        :aspect performance)
                    :op2 (s2kk / 重考-00
                        :ARG0 s2a
                        :ARG1 s2t
                        :aspect performance)))
            :mod (s2zz / 最后)
            :temporal (s2hh / 后
                :op1 (s2xx / 入学-00
                    :ARG0 s2a
                    :aspect performance)
                :quant (s2mm / 月
                    :quant (s2one / 一)))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / 这)
                :ARG2 (s3d / 决定-01
                    :quant (s3q / 一)
                    :unit (s3u / 个)
                    :mod (s3p / 痛苦-01
                        :aspect state))
                :aspect state)
            :ARG2 (s3l / 让-02
                :ARG0 (s3r / 读-01
                    :ARG0 s3a
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3x / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3x2 / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :aspect state)
                :ARG1 s3a
                :ARG2 (s3p2 / 痛苦-01
                    :ARG0 s3a
                    :aspect state)
                :degree (s3g / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-02
        :ARG1 s3a
        :ARG2 (s3d3 / 队伍
            :mod (s3k / 考生
                :mod (s3t2 / test
                    :name (s3n2 / name :op1 "DSE"))))
        :mod (s3h / 重新)
        :temporal (s3m2 / date-entity
            :month 10
            :mod (s3v / 退-01
                :ARG0 (s3o / 暑气)
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4c / and
    :op1 (s4t / 提到-01
        :ARG0 (s4a / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG1 (s4y / 原因
            :topic (s4j / 坚持-01
                :ARG0 s4a
                :aspect state))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4a
        :ARG1 (s4bb / but-91
            :ARG1 (s4g / and
                :op1 (s4e / 鼓励-02
                    :ARG0 (s4p / 人
                        :quant (s4q / 许多)
                        :example (s4o / or
                            :op1 (s4t2 / 同学
                                :place (s4u / university
                                    :name (s4n2 / name :op1 "城大")))
                            :op2 (s4f / 朋友
                                :place (s4u2 / university
                                    :name (s4n3 / name :op1 "中大")))))
                    :ARG1 s4a
                    :mod (s4m / 莫大)
                    :aspect performance)
                :op2 (s4s / 支持-01
                    :ARG0 s4p
                    :ARG1 s4a
                    :aspect performance)
                :mod (s4d / 都))
            :ARG2 (s4k / 感到-01
                :ARG0 (s4l / 老师
                    :quant (s4q2 / 一些)
                    :era (s4er / 时代
                        :mod (s4z / 中学)))
                :ARG1 (s4h / and
                    :op1 (s4w / 错愕-01
                        :ARG0 s4l
                        :aspect state)
                    :op2 (s4x / 不解-01
                        :ARG0 s4l
                        :aspect state))
                :temporal (s4tw / 听闻-01
                    :ARG0 s4l
                    :ARG1 (s4sh / 事
                        :mod (s4ci / 此))
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op3 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4w2 / 好玩-01
            :ARG0 (s4yx / 游戏
                :quant (s4zh / 这)
                :unit (s4ch / 场)
                :mod (s4rs / 人生))
            :condition (s4yo / 有-01
                :ARG0 s4yx
                :ARG1 (s4dq / 大起大落)
                :mod (s4yy / 要))
            :mod (s4cai / 才)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a2 / and
    :op1 (s5r / 染疫-00
        :ARG0 (s5a / individual-person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5e / 年底
            :op1 (s5d / date-entity :year 2022))
        :cause (s5z / 震荡-00
            :ARG1 (s5y / 疫情
                :mod (s5c / disease
                    :name (s5n2 / name :op1 "COVID-19")))
            :mod (s5f / 反复)
            :aspect process)
        :aspect performance)
    :op2 (s5g / 渡过-01
        :ARG0 s5a
        :ARG1 (s5h / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5j / government-organization
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5b / 不得不)
        :aspect performance)
    :op3 (s5k / 坚持-01
        :ARG0 s5a
        :ARG1 (s5w / 温书-01
            :ARG0 s5a
            :aspect habitual)
        :mod (s5i / 仍然)
        :condition (s5q / 情况
            :mod (s5o / 有-01
                :ARG0 s5a
                :ARG1 (s5p / product
                    :name (s5n5 / name :op1 "连花清瘟" :op2 "胶囊"))
                :mod (s5l / 只)
                :aspect state))
        :aspect state)
    :op4 (s5m / 康复-01
        :ARG0 s5a
        :temporal (s5t / 前
            :op1 (s5v / festival
                :name (s5n6 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / and
    :op1 (s6l / 落下-01
        :ARG0 (s6w / 工作
            :place (s6o / organization
                :name (s6n / name :op1 "维基百科")))
        :polarity -
        :mod (s6y / 也)
        :extent (s6x / 一点)
        :mod (s6t / 同时)
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6s / 压力)
            :aspect performance)
        :aspect performance)
    :op2 (s6f / 完成-01
        :ARG0 (s6p / person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6b / 编者
                :mod (s6o2 / organization
                    :name (s6n2 / name :op1 "维基百科"))))
        :ARG1 (s6j / 计划
            :mod (s6m / 目标)
            :topic (s6z / 专题
                :place (s6u / country
                    :name (s6n3 / name :op1 "美国")))
            :possessor s6p)
        :manner (s6g / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / and
    :op1 (s7f / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7d / and
            :op1 (s7e / 分卷
                :quant (s7q / 所有)
                :mod (s7m / 数学)
                :mod (s7t / test
                    :name (s7n2 / name :op1 "DSE"))
                :mod (s7i / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7e2 / 分卷
                :quant (s7q2 / 所有)
                :mod (s7m2 / 化学)
                :mod (s7t2 / test
                    :name (s7n3 / name :op1 "DSE"))
                :mod (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7e3 / 分卷
                :quant (s7q3 / 所有)
                :mod (s7m3 / 英文)
                :mod (s7t3 / test
                    :name (s7n4 / name :op1 "DSE"))
                :mod (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :mod (s7y / 已经)
        :temporal (s7z / 到
            :op1 (s7ch / 初
                :op1 (s7mo / date-entity :month 4)))
        :aspect performance)
    :op2 (s7g / 做-01
        :ARG0 s7a
        :ARG1 (s7s / 试题
            :quant (s7dl / 大量)
            :mod (s7mn / 模拟))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :quant (s8q / 一)
                :unit (s8u / 件)
                :mod (s8h / 坏))
            :polarity -
            :temporal (s8t / 有时)
            :aspect state)
        :ARG2 (s8d / 推动-01
            :ARG0 (s8y2 / 压力
                :mod (s8o / 只有))
            :ARG1 (s8p / 人
                :quant (s8q2 / 一)
                :unit (s8u2 / 个))
            :ARG2 (s8e / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8p
                    :ARG1 (s8l / 力
                        :quant (s8q3 / 所有)
                        :possessor s8p)
                    :aspect performance)
                :op2 (s8g / 爆发-01
                    :ARG0 s8p
                    :ARG1 (s8x / 小宇宙
                        :possessor s8p)
                    :aspect performance))
            :mod (s8k / 才)
            :aspect habitual))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1j)
               (s1j :contained s1k)
               (document-creation-time :before s1f)
               (document-creation-time :before s1z)
               (document-creation-time :overlap s1d2)
               (document-creation-time :overlap s1g)
               (document-creation-time :before s1r)
               (document-creation-time :before s1e)
               (document-creation-time :before s1p)
               (document-creation-time :before s2b)
               (document-creation-time :before s2f)
               (document-creation-time :before s2r)
               (document-creation-time :before s2r2)
               (document-creation-time :before s2d)
               (document-creation-time :before s2e)
               (document-creation-time :before s2l)
               (document-creation-time :before s2tx)
               (document-creation-time :before s2kk)
               (document-creation-time :before s3z)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3l)
               (document-creation-time :before s3j)
               (document-creation-time :before s4t)
               (document-creation-time :before s4b)
               (document-creation-time :before s4e)
               (document-creation-time :before s4s)
               (document-creation-time :before s4k)
               (document-creation-time :before s4tw)
               (document-creation-time :before s4b2)
               (document-creation-time :overlap s4w2)
               (document-creation-time :before s5r)
               (document-creation-time :before s5g)
               (document-creation-time :before s5k)
               (document-creation-time :before s5m)
               (document-creation-time :before s6l)
               (document-creation-time :before s6f)
               (document-creation-time :before s7f)
               (document-creation-time :before s7g)
               (document-creation-time :before s8b)
               (document-creation-time :overlap s8i)
               (s2f :before s2r)
               (s2r :before s2l)
               (s4tw :before s4k)
               (s5r :before s5m)
               (s7f :before s7g))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1f)
            (author :full-affirmative s1z)
            (author :full-affirmative s1d2)
            (author :full-affirmative s1g)
            (author :full-affirmative s1r)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2r2)
            (author :full-negative s2g)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s2l)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2kk)
            (author :full-affirmative s2x)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3l)
            (author :full-affirmative s3r)
            (author :full-affirmative s3p2)
            (author :full-negative s3x)
            (author :full-negative s3x2)
            (author :full-negative s3v)
            (author :full-affirmative s3j)
            (author :full-affirmative s4t)
            (author :full-affirmative s4j)
            (author :full-affirmative s4b)
            (author :full-affirmative s4e)
            (author :full-affirmative s4s)
            (author :full-affirmative s4k)
            (author :full-affirmative s4w)
            (author :full-affirmative s4x)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4w2)
            (author :full-affirmative s4yo)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5g)
            (author :full-affirmative s5k)
            (author :full-affirmative s5w)
            (author :full-affirmative s5o)
            (author :full-affirmative s5m)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6f)
            (author :full-affirmative s7f)
            (author :full-affirmative s7g)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8d)
            (author :full-affirmative s8f)
            (author :full-affirmative s8g))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6p)
            (s6p :same-entity s7a)
            (s7a :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1t2 :same-entity s2t)
            (s2t :same-entity s3t2)
            (s3t2 :same-entity s7t)
            (s1x :same-entity s2u)
            (s2u :same-entity s4u2)
            (s2u3 :same-entity s4u)
            (s1r :same-event s2kk)
            (s6o :same-entity s6o2)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1d / test
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1e / test
                    :name (s1n2 / name :op1 "DSE"))))
        :temporal (s1j / 今日)
        :temporal (s1de / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1f / 访问-01
        :ARG0 (s1w1 / newspaper
            :name (s1n3 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / and
            :op1 (s1c / 考生
                :quant (s1q / 一)
                :unit (s1u / 位)
                :ARG0-of (s1r / 参加-01
                    :ARG1 s1e
                    :frequency (s1fq / 二度)
                    :aspect performance))
            :op2 (s1v / 维基人))
        :aspect performance)
    :op3 (s1s / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1y / 压力
                    :possessor s1c
                    :cause (s1z / 重考-00
                        :ARG0 s1c
                        :ARG1 s1e
                        :aspect performance))
                :degree (s1h / 很)
                :aspect state)
            :ARG2 (s1jd / 坚定-01
                :ARG1 (s1m / 目标
                    :possessor s1c
                    :topic (s1ru / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1x / university
                            :name (s1n4 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :mod (s1o / 只)
                :mod (s1hu / 会)
                :mod (s1yf / 愈发)
                :temporal (s1tt / 推移-00
                    :ARG1 (s1ti / 时间)
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2s / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2hm / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥-01
            :ARG0 s2a
            :manner (s2sc / 失常)
            :topic (s2k / 科
                :quant (s2q / 一)
                :part-of (s2e / test
                    :name (s2n3 / name :op1 "DSE")
                    :temporal (s2ly / 去年)))
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2hw / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :polarity -
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2a
            :ARG1 (s2m / 专业
                :quant (s2q2 / 一)
                :unit (s2u / 个)
                :part-of (s2cu / university
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 s2a
                    :polarity -
                    :mod (s2bg / 并)
                    :aspect state))
            :mod (s2zn / 只)
            :mod (s2ne / 能)
            :aspect performance)
        :op4 (s2t / 感到-01
            :ARG0 s2a
            :ARG1 (s2p / 痛苦-01
                :ARG0 s2a
                :degree (s2sf / 十分)
                :aspect state)
            :cause (s2th / thing
                :refer-person 3rd
                :refer-number singular)
            :aspect state)
        :op5 (s2d / 下定-01
            :ARG0 s2a
            :ARG1 (s2j / 决心
                :topic (s2a2 / and
                    :op1 (s2tx / 退学-01
                        :ARG0 s2a
                        :aspect performance)
                    :op2 (s2kk / 重考-00
                        :ARG0 s2a
                        :ARG1 s2e
                        :aspect performance)))
            :temporal (s2af / 后
                :op1 (s2en / 入学-00
                    :ARG0 s2a
                    :aspect performance)
                :duration (s2mo / 月
                    :quant (s2q3 / 一)
                    :unit (s2u2 / 个)))
            :mod (s2zh / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG1 (s3j / 加入-02
        :ARG1 (s3a / individual-person
            :name (s3n / name :op1 "阿耀"))
        :ARG2 (s3dq / 队伍
            :mod (s3ks / 考生
                :mod (s3ds / test
                    :name (s3n2 / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3mo / date-entity :month 10)
        :temporal (s3te / 退-01
            :ARG1 (s3sq / 暑气)
            :polarity -
            :aspect state)
        :aspect performance)
    :ARG2 (s3z / 直言-01
        :ARG0 s3a
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3th / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG2 (s3d / 决定-01
                    :quant (s3q / 一)
                    :unit (s3u / 个)
                    :mod (s3pk / 痛苦-01
                        :ARG0 s3d
                        :aspect state))
                :aspect state)
            :ARG2 (s3k / 痛苦-01
                :ARG0 s3a
                :ARG1 (s3r / 读-01
                    :ARG0 s3a
                    :ARG1 (s3zy / 专业
                        :ARG1-of (s3x / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3x2 / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :aspect state)
                :degree (s3g / 更)
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4b / 表示-01
        :ARG0 (s4a / individual-person
            :name (s4n / name :op1 "阿耀"))
        :temporal (s4ti / 提到-01
            :ARG0 s4a
            :ARG1 (s4y / 原因
                :topic (s4j / 坚持-01
                    :ARG0 s4a
                    :aspect activity))
            :aspect performance)
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / and
                :op1 (s4ge / 鼓励-01
                    :ARG0 (s4p / 人
                        :quant (s4xd / 许多)
                        :example (s4o / or
                            :op1 (s4tx / 同学
                                :place (s4cd / university
                                    :name (s4n2 / name :op1 "城大")))
                            :op2 (s4py / 朋友
                                :place (s4zd / university
                                    :name (s4n3 / name :op1 "中大")))))
                    :ARG1 s4a
                    :mod (s4mo / 莫大)
                    :aspect performance)
                :op2 (s4zc / 支持-01
                    :ARG0 s4p
                    :ARG1 s4a
                    :aspect performance)
                :mod (s4dou / 都))
            :ARG2 (s4cg / 感到-01
                :ARG0 (s4t / 老师
                    :quant (s4ys / 一些)
                    :era (s4sd / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4an / and
                    :op1 (s4ce / 错愕-01
                        :ARG0 s4t
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4t
                        :ARG1 (s4ev / 事
                            :mod (s4ci / 此))
                        :aspect state))
                :temporal (s4sh / 时
                    :op1 (s4tw / 听闻-01
                        :ARG0 s4t
                        :ARG1 s4ev
                        :aspect performance))
                :aspect state))
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4h / 好玩-01
            :ARG0 (s4yx / 游戏
                :quant (s4zh / 这)
                :unit (s4c / 场)
                :mod (s4rs / 人生))
            :condition (s4yo / have-91
                :ARG1 s4yx
                :ARG2 (s4dq / 大起大落)
                :mod (s4yao / 要)
                :aspect state)
            :mod (s4cai / 才)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5ra / 染疫-00
        :ARG0 (s5a / individual-person
            :name (s5n / name :op1 "阿耀"))
        :cause (s5zd / 震荡-00
            :ARG1 (s5y / 疫情
                :mod (s5cv / disease
                    :name (s5n2 / name :op1 "COVID-19")))
            :mod (s5fa / 反复)
            :aspect process)
        :temporal (s5ye / 年底
            :op1 (s5de / date-entity :year 2022))
        :aspect performance)
    :op2 (s5du / 渡过-01
        :ARG0 s5a
        :ARG1 (s5ch / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5q / government-organization
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5jc / 坚持-01
        :ARG0 s5a
        :ARG1 (s5ws / 温书-01
            :ARG0 s5a
            :aspect activity)
        :mod (s5ra2 / 仍然)
        :condition (s5q2 / 情况
            :mod (s5hv / have-91
                :ARG1 s5a
                :ARG2 (s5lh / product
                    :name (s5n5 / name :op1 "连花清瘟" :op2 "胶囊"))
                :mod (s5zy / 只)
                :aspect state))
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5qi / 前
            :op1 (s5yd / festival
                :name (s5n6 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-03
        :ARG0 (s6h / person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6bz / 编者
                :mod (s6w / 维基百科)))
        :ARG1 (s6g / 工作
            :mod s6w)
        :polarity -
        :mod (s6ye / 也)
        :mod (s6yd / 一点)
        :purpose (s6hj / 缓解-01
            :ARG1 (s6y / 压力
                :possessor s6h)
            :aspect performance)
        :temporal (s6tx / 同时)
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6h
        :ARG1 (s6j / 计划
            :mod (s6m / 目标)
            :possessor s6h
            :topic (s6z / 专题
                :place (s6mg / country
                    :name (s6n / name :op1 "美国"))))
        :manner (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7w / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7an / and
            :op1 (s7f1 / 分卷
                :quant (s7s1 / 所有)
                :mod (s7ma / 数学)
                :mod (s7ds / test
                    :name (s7n2 / name :op1 "DSE"))
                :temporal (s7i1 / date-interval
                    :op1 (s7d1 / date-entity :year 1980)
                    :op2 (s7d2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7s2 / 所有)
                :mod (s7hx / 化学)
                :mod (s7ds2 / test
                    :name (s7n3 / name :op1 "DSE"))
                :temporal (s7i2 / date-interval
                    :op1 (s7d3 / date-entity :year 1984)
                    :op2 (s7d4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7s3 / 所有)
                :mod (s7yw / 英文)
                :mod (s7ds3 / test
                    :name (s7n4 / name :op1 "DSE"))
                :temporal (s7i3 / date-interval
                    :op1 (s7d5 / date-entity :year 2012)
                    :op2 (s7d6 / date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7dao / 到
            :op1 (s7c / 初
                :op1 (s7m / date-entity :month 4)))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7p
        :ARG1 (s7sd / 试题
            :mod (s7mn / 模拟)
            :quant (s7dl / 大量))
        :mod (s7hj / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :quant (s8q / 一)
                :unit (s8u / 件)
                :mod (s8hu / 坏))
            :polarity -
            :mod (s8yo / 有时)
            :mod (s8bg / 并)
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8r / 人
                :quant (s8q2 / 一)
                :unit (s8u2 / 个))
            :ARG2 (s8an / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8r
                    :ARG1 (s8l / 力
                        :mod (s8sy / 所有)
                        :possessor s8r)
                    :aspect performance)
                :op2 (s8e / 爆发-01
                    :ARG0 s8r
                    :ARG1 (s8x / 小宇宙
                        :possessor s8r)
                    :aspect performance))
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :mod (s8zy / 只有)
            :aspect performance))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1j)
               (s1j :contained s1k)
               (s1de :contained s1k)
               (document-creation-time :before s1f)
               (document-creation-time :before s1s)
               (document-creation-time :before s1r)
               (document-creation-time :overlap s1g)
               (document-creation-time :overlap s1jd)
               (document-creation-time :overlap s1z)
               (document-creation-time :overlap s1ru)
               (document-creation-time :before s2s)
               (document-creation-time :before s2f)
               (document-creation-time :before s2r)
               (document-creation-time :before s2r2)
               (document-creation-time :before s2t)
               (document-creation-time :before s2d)
               (document-creation-time :before s2tx)
               (document-creation-time :before s2kk)
               (s2f :before s2d)
               (document-creation-time :before s3j)
               (document-creation-time :before s3z)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3k)
               (document-creation-time :before s3r)
               (document-creation-time :before s4b)
               (document-creation-time :before s4b2)
               (document-creation-time :before s4ge)
               (document-creation-time :before s4zc)
               (document-creation-time :before s4cg)
               (document-creation-time :before s4tw)
               (document-creation-time :before s4ti)
               (document-creation-time :overlap s4j)
               (document-creation-time :overlap s4h)
               (s5ye :contained s5ra)
               (document-creation-time :before s5ra)
               (document-creation-time :before s5du)
               (document-creation-time :before s5jc)
               (document-creation-time :before s5ws)
               (document-creation-time :before s5kf)
               (s5yd :before s5kf)
               (document-creation-time :before s6l)
               (document-creation-time :before s6c)
               (document-creation-time :before s6hj)
               (s7dao :contained s7w)
               (document-creation-time :before s7w)
               (document-creation-time :before s7z)
               (document-creation-time :before s8b)
               (document-creation-time :overlap s8i)
               (document-creation-time :overlap s8t)
               (document-creation-time :overlap s8f)
               (document-creation-time :overlap s8e))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1f)
            (author :full-affirmative s1s)
            (author :full-affirmative s1r)
            (author :full-affirmative s1g)
            (author :full-affirmative s1jd)
            (author :full-affirmative s1z)
            (author :full-affirmative s1ru)
            (author :full-affirmative s2s)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2r2)
            (author :full-negative s2g)
            (author :full-affirmative s2hw)
            (author :full-affirmative s2t)
            (author :full-affirmative s2p)
            (author :full-affirmative s2d)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2kk)
            (author :full-affirmative s2en)
            (author :full-affirmative s3j)
            (author :full-negative s3te)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3pk)
            (author :full-affirmative s3k)
            (author :full-affirmative s3r)
            (author :full-negative s3x)
            (author :full-negative s3x2)
            (author :full-affirmative s4b)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4ti)
            (author :full-affirmative s4j)
            (author :full-affirmative s4ge)
            (author :full-affirmative s4zc)
            (author :full-affirmative s4cg)
            (author :full-affirmative s4ce)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4h)
            (author :full-affirmative s4yo)
            (author :full-affirmative s5ra)
            (author :full-affirmative s5zd)
            (author :full-affirmative s5du)
            (author :full-affirmative s5jc)
            (author :full-affirmative s5ws)
            (author :full-affirmative s5hv)
            (author :full-affirmative s5kf)
            (author :full-negative s6l)
            (author :full-affirmative s6hj)
            (author :full-affirmative s6c)
            (author :full-affirmative s7w)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8e))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7p)
            (s7p :same-entity s8a)
            (s1w1 :same-entity s2w)
            (s2w :same-entity s8w)
            (s1e :same-entity s2e)
            (s2e :same-entity s3ds)
            (s3ds :same-entity s7ds)
            (s1z :same-event s2kk)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (31 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 test; identity-91 :ARG1 test; identity-91; identity-91 :ARG2 test; test; test :name name; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 person ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG0 person; 入读-01 :ARG2 university; 入读-01 :mod 无法; 无法 ... (28 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 科; 科 :quant 一; 发挥-01 :mod 失常; 入读-01 :ARG0 individual-person; 入读-01 :ARG1 university; 希望-01 :ARG1 university; 希望-01; 希望-01 :ARG0 individual-person; 希望-01 :aspect state ... (42 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他 ... (21 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 一; 决定-01 :unit 个; 决定-01 :mod 痛苦-01; identity-91 :aspect state; but-91 :ARG2 让-02; 让-02 ... (29 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG1 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持 ... (30 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-02; 鼓励-02 ... (51 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19; covid-19; 震荡-01 :mod 反复; 震荡-01 :aspect performance ... (14 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :mod 反复; 震荡-00 :aspect process ... (20 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 完成-01 :ARG0 他; 专题 :mod country; and :temporal 同时 ... (1 more)
  you have, the gold does not: 落下-01 :ARG0 工作; 工作 :place organization; organization; organization :name name; name :op1 "维基百科"; 落下-01 :polarity -; 落下-01 :mod 也; 也; 落下-01 :extent 一点; 落下-01 :mod 同时; 落下-01 :purpose 缓解-01; 缓解-01 :ARG0 person; person; person :refer-person 3rd ... (11 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod test; test; test :name name; name; name :op1 "DSE"; 分卷 :mod date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (45 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 力 :mod 所有; 他 :possessor 力; 他 ... (9 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :polarity -; have-cause-91 :ARG2 推动-01 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 加入-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)) ... (26 more)
  you have, the gold does not: (document-creation-time :depends-on 今日(s1)); (今日(s1) :contained 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (document-creation-time :overlap 大-01(s1)); (document-creation-time :before 重考-00(s1)); (document-creation-time :before 考入-01(s1)); (document-creation-time :before 参加-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (document-creation-time :before 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 痛苦-01(s2)); (document-creation-time :before 下定-01(s2)); (document-creation-time :before 退学-01(s2)); (document-creation-time :before 重考-00(s2)); (发挥-01(s2) :before 入读-01(s2)); (入读-01(s2) :before 下定-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定-01(s2)); (author :full-affirmative 重考-00(s2)); (author :full-affirmative 希望-01(s2)); (person(s1) :same-entity individual-person(s2)) ... (61 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (29 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 test; identity-91 :ARG1 test; identity-91; identity-91 :ARG2 test; test; test :name name; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 and ... (37 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :place test; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG0 person; 入读-01 :ARG2 university; 入读-01 :mod 无法; 无法 ... (28 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 individual-person; 发挥-01 :topic 科; 科 :quant 一; test :part 科; 入读-01 :ARG0 individual-person; 入读-01 :ARG1 university; 希望-01 :ARG1 university; 希望-01; 希望-01 :ARG0 individual-person; 希望-01 :aspect state ... (46 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive; consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个 ... (21 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 加入-02; 加入-02; 加入-02 :ARG1 individual-person; individual-person; individual-person :name name; 加入-02 :ARG2 队伍; 考生 :mod test; test; test :name name; name; name :op1 "DSE"; 加入-02 :mod 重新; 重新 ... (28 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG1 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持 ... (31 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :temporal 提到-01; 提到-01 :ARG0 individual-person; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect activity; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-01; 鼓励-01 ... (56 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19; covid-19; 震荡-01 :mod 反复; 震荡-01 :aspect performance ... (12 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :mod 反复; 震荡-00 :aspect process; 染疫-00 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022 ... (18 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 落下-01 :ARG1 工作; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance; 完成-01 :ARG0 他; 专题 :mod country; and :temporal 同时 ... (1 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 编者 :ARG0 person; 落下-03 :ARG1 工作; 落下-03 :polarity -; 落下-03 :mod 也; 也; 落下-03 :mod 一点; 落下-03 :purpose 缓解-01; 压力 :possessor person ... (5 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod test; test; test :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (45 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 他 :possessor 力; 他 ... (10 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :polarity -; identity-91 :mod 有时 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 加入-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)) ... (27 more)
  you have, the gold does not: (document-creation-time :depends-on 今日(s1)); (今日(s1) :contained 开考-00(s1)); (date-entity(s1) :contained 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (document-creation-time :before 参加-01(s1)); (document-creation-time :overlap 大-01(s1)); (document-creation-time :overlap 重考-00(s1)); (document-creation-time :overlap 考入-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (document-creation-time :before 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 下定-01(s2)); (document-creation-time :before 退学-01(s2)); (document-creation-time :before 重考-00(s2)); (发挥-01(s2) :before 下定-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 希望-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定-01(s2)); (author :full-affirmative 重考-00(s2)); (author :full-affirmative 入学-00(s2)); (考生(s1) :same-entity individual-person(s2)) ... (65 more)

## Practice document 4 (zh-t0016)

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
    :snt1 (s1b / and
        :op1 (s1c / 重创-01
            :ARG0 (s1d / 暴雨)
            :ARG1 (s1e / and
                :op1 (s1f / city
                    :name (s1g / name :op1 "香港"))
                :op2 (s1h / city
                    :name (s1i / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1j / 出现-01
            :ARG0 (s1k / 地
                :quant (s1l / 多))
            :ARG1 (s1m / and
                :op1 (s1n / 浸-01
                    :ARG2 (s1o / 水)
                    :aspect performance)
                :op2 (s1p / 倾泻-01
                    :ARG1 (s1q / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1r / and
        :op1 (s1s / 启动-01
            :ARG0 s1f
            :ARG1 (s1t / 情况
                :mod (s1u / 极端)
                :duration (s1v / 小时
                    :quant 16))
            :aspect performance)
        :op2 (s1w / 形容-03
            :ARG0 (s1x / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1z / 遇-01
                :aspect habitual
                :frequency (s1z2 / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1z3 / temporal-quantity
                        :quant 500
                        :unit (s1z4 / 年))))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-01
        :ARG1 (s2c / 暴雨)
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
                    :name (s2o / name :op1 "风暴" :op2 "海葵")))
            :ARG1 s2f
            :aspect performance)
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
            :ARG1-of (s3e / 邻近-01
                :ARG2 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant (s3i / 一)
            :unit (s3j / 个))
        :aspect state)
    :op2 (s3k / 淹没-01
        :ARG1 (s3l / 餐厅
            :place (s3m / 底层
                :mod (s3n / 地下)))
        :temporal (s3o / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3q / 洪水)
        :ARG1 (s3r / 电梯
            :mod (s3s / 扶手))
        :aspect state)
    :op4 (s3t / 漂浮-01
        :ARG0 (s3u / 杂物
            :example (s3v / 桌椅))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / consecutive
        :op1 (s4c / 暂停-01
            :ARG1 (s4d / 服务
                :mod (s4e / and
                    :op1 (s4f / 巴士)
                    :op2 (s4g / 电车))
                :place (s4h / city
                    :name (s4i / name :op1 "香港"))
                :quant (s4j / 所有
                    :mod (s4k / 几乎)))
            :mod (s4l / 都)
            :duration (s4m / 小时
                :quant (s4n / 数))
            :temporal (s4o / 直至
                :op1 (s4p / 下午))
            :aspect performance)
        :op2 (s4q / 恢复-01
            :ARG0 s4d
            :aspect performance))
    :op2 (s4r / 需要-01
        :ARG1 (s4s / 关闭-01
            :ARG1 (s4t / 站点
                :quant (s4u / 多)
                :unit (s4v / 个)
                :part-of (s4w / company
                    :name (s4x / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / organization
            :name (s5d / name :op1 "天文台")
            :mod (s5e / 气象)
            :mod (s5f / 机构))
        :ARG1 (s5g / 信号
            :mod (s5h / 警告)
            :mod (s5i / 暴雨)
            :mod (s5j / and
                :op1 (s5k / 黄色)
                :op2 (s5l / 红色)
                :op3 (s5m / 黑色
                    :mod (s5n / 级别
                        :ARG1-of (s5o / have-degree-91
                            :ARG2 (s5p / 高)
                            :ARG3 (s5q / 最))))))
        :temporal (s5r / 内
            :op1 (s5s / 两小时))
        :manner (s5t / 相继)
        :aspect performance)
    :op2 (s5u / 维持-01
        :ARG1 (s5v / natural-disaster
            :name (s5w / name :op1 "黑雨"))
        :duration (s5x / 超过-01
            :ARG1 (s5y / temporal-quantity
                :quant 16
                :unit (s5z / 小时)))
        :mod (s5z2 / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6c / 启动-01
            :ARG0 (s6d / 政府)
            :ARG1 (s6e / 情况
                :mod (s6f / 极端))
            :mod (s6g / 又)
            :mod (s6h / 首次)
            :aspect performance)
        :op2 (s6i / 停课-01
            :ARG0 (s6j / 学校
                :place (s6k / 港
                    :mod (s6l / 全)))
            :aspect performance)
        :op3 (s6m / 上班-01
            :polarity -
            :ARG0 (s6n / 上班族
                :quant (s6o / 大部分))
            :aspect state))
    :snt2 (s6p / 指-02
        :ARG0 (s6q / government-organization
            :name (s6r / name :op1 "医管局")
            :mod (s6s / 公立)
            :mod (s6t / 医疗)
            :mod (s6u / 机构))
        :ARG1 (s6v / and
            :op1 (s6w / 受伤-01
                :ARG0 (s6x / 人
                    :quant 110)
                :cause (s6y / 暴雨)
                :temporal (s6z / date-entity
                    :weekday (s6z2 / 星期五)
                    :dayperiod (s6z3 / 下午))
                :aspect performance)
            :op2 (s6z4 / 送院-00
                :ARG1 s6x
                :aspect performance)
            :op3 (s6z5 / 严重-01
                :ARG0 (s6z6 / 情况
                    :possessor (s6z7 / 四人))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / organization
            :name (s7d / name :op1 "天文台"))
        :ARG1 (s7e / 雨量
            :quant 158.1
            :unit (s7f / 毫米)
            :frequency (s7g / 每小时))
        :temporal (s7h / date-interval
            :op1 (s7i / date-entity
                :weekday (s7j / 星期四)
                :dayperiod (s7k / 晚)
                :time 23h00m)
            :op2 (s7l / date-entity
                :dayperiod (s7m / 午夜)))
        :aspect performance)
    :op2 (s7n / 创下-01
        :ARG0 s7e
        :ARG1 (s7o / have-degree-91
            :ARG1 s7e
            :ARG2 (s7p / 高)
            :ARG3 (s7q / 最)
            :range (s7r / 以来
                :op1 (s7s / 纪录
                    :temporal (s7t / date-entity
                        :year 1884))))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-01
                :ARG2 (s8g / 河
                    :quant (s8h / 一))
                :aspect state))
        :mod (s8i / 同样)
        :aspect performance)
    :op2 (s8j / 遭遇-01
        :ARG0 (s8k / 出入口
            :part-of (s8l / station
                :name (s8m / name :op1 "深圳" :op2 "火车站")
                :ARG1-of (s8n / 位于-01
                    :ARG2 (s8o / city-district
                        :name (s8p / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8q / 浸-01
            :ARG2 (s8r / 水)
            :aspect performance)
        :mod (s8s / 同样)
        :aspect performance)
    :op3 (s8t / 困-01
        :ARG1 (s8u / 人
            :quant (s8v / 一百
                :mod (s8w / 约)))
        :ARG2 (s8x / 站内)
        :aspect performance)
    :op4 (s8y / 停驶-00
        :ARG1 (s8z / 列车
            :ARG1-of (s8z2 / 开往-01
                :ARG2 (s8z3 / 地
                    :quant (s8z4 / 多))
                :source s8d))
        :mod (s8z5 / 要)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant 465.5
            :unit (s9d / 毫米)
            :duration (s9e / 小时
                :quant 12))
        :temporal (s9f / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9g / 创下-01
        :ARG0 s9c
        :ARG1 (s9h / have-degree-91
            :ARG1 s9c
            :ARG2 (s9i / 高)
            :ARG3 (s9j / 新)
            :range (s9k / 以来
                :op1 (s9l / 纪录)))
        :place (s9m / 当地)
        :mod (s9n / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / consecutive
        :op1 (s10e / 排洪-00
            :ARG1-of (s10f / 开始-01
                :aspect performance)
            :temporal (s10g / date-entity
                :time 00h15m)
            :aspect performance)
        :op2 (s10h / 加大-01
            :ARG1 (s10i / 流量
                :mod (s10j / 排洪))
            :temporal (s10k / 后
                :op1 (s10l / 三小时))
            :aspect performance))
    :temporal (s10m / date-entity
        :weekday (s10n / 星期五)
        :dayperiod (s10o / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-00
            :temporal (s11f / 零时))
        :temporal (s11g / date-entity
            :day 7
            :time 23h44m)
        :aspect performance)
    :op2 (s11h / 指-02
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 接获-01
                :ARG0 s11i
                :ARG1 (s11l / 通知-00
                    :ARG0 (s11m / city
                        :name (s11n / name :op1 "深圳")))
                :extent (s11o / 提早-01
                    :ARG1 (s11p / 分钟
                        :quant 45))
                :aspect performance)
            :op2 (s11q / 联络-01
                :ARG0 s11i
                :ARG1 (s11r / 部门
                    :quant (s11s / 各))
                :ARG2 (s11t / 准备-01
                    :ARG0 s11r)
                :aspect performance))
        :aspect performance)
    :op3 (s11u / 表示-01
        :ARG0 s11i
        :ARG1 (s11v / 关系-01
            :polarity -
            :ARG0 (s11w / 水浸
                :place (s11x / 区
                    :quant (s11y / 多)))
            :ARG1 (s11z / 排洪)
            :mod (s11z2 / 直接)
            :mod (s11z3 / 似乎)
            :aspect state)
        :mod (s11z4 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 雨势
            :possessor (s12f / city
                :name (s12g / name :op1 "香港")))
        :ARG2 (s12h / 遇-01
            :aspect habitual
            :frequency (s12i / rate-entity-91
                :ARG1 1
                :ARG3 (s12j / temporal-quantity
                    :quant 500
                    :unit (s12k / 年))))
        :aspect performance)
    :op2 (s12l / 概率
        :quant (s12m / 千分之二)
        :topic (s12n / 达到-01
            :ARG1 (s12o / 雨势
                :mod (s12p / 如此))
            :frequency (s12q / 每年)
            :manner (s12r / 按照-01
                :ARG1 (s12s / 雨量
                    :mod (s12t / 记载)
                    :mod (s12u / 过往)))
            :aspect habitual))
    :op3 (s12v / 难-01
        :ARG0 (s12w / 提早-01
            :ARG1 (s12x / 应对-01)
            :extent (s12y / 大幅))
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / have-reason-91
        :ARG1 (s13i / 预告-01
            :polarity -
            :ARG0 (s13j / person
                :refer-person 1st
                :refer-number plural)
            :ARG1-of (s13k / 提早-01
                :extent (s13l / 大幅))
            :manner (s13m / 如
                :op1 (s13n / 应对-01
                    :ARG0 s13j
                    :ARG1 (s13o / natural-disaster
                        :name (s13p / name :op1 "台风" :op2 "苏拉")
                        :mod (s13q / 之前))))
            :mod (s13r / 无法)
            :aspect performance)
        :ARG2 (s13s / and
            :op1 (s13t / 大-01
                :ARG0 (s13u / 雨势)
                :degree (s13v / 非常)
                :degree (s13w / 非常)
                :topic (s13x / 雨
                    :quant (s13y / 这)
                    :unit (s13z / 场))
                :aspect state)
            :op2 (s13z2 / 提及-01
                :ARG0 (s13z3 / 同事)
                :ARG1 (s13z4 / 遇-01
                    :ARG0 s13u
                    :aspect habitual
                    :frequency (s13z5 / rate-entity-91
                        :ARG1 1
                        :ARG3 (s13z6 / temporal-quantity
                            :quant 500
                            :unit (s13z7 / 年))))
                :aspect performance)
            :op3 (s13z8 / and
                :op1 (s13z9 / 大-01
                    :ARG0 (s13y2 / 雨)
                    :aspect state)
                :op2 (s13y3 / 突然-01
                    :ARG0 s13y2
                    :aspect state))
            :op4 (s13y4 / 低-01
                :ARG0 (s13y5 / 程度
                    :mod (s13y6 / 预测-01
                        :mod (s13y7 / 可)))
                :degree (s13y8 / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / and
        :op1 (s14c / 宣布-01
            :ARG0 (s14d / 政府)
            :ARG1 (s14e / 启动-01
                :ARG1 (s14f / 状况
                    :mod (s14g / 极端))
                :aspect performance)
            :temporal (s14h / date-entity
                :dayperiod (s14i / 清晨)
                :time 05h30m)
            :aspect performance)
        :op2 (s14j / but-91
            :ARG1 (s14k / 要求-02
                :ARG0 s14d
                :ARG1 (s14l / 学校
                    :quant (s14m / 所有))
                :ARG2 (s14n / 停课-01
                    :ARG0 s14l)
                :aspect performance)
            :ARG2 (s14o / 呼吁-01
                :ARG0 s14d
                :ARG1 (s14p / 雇主)
                :ARG2 (s14q / 参考-01
                    :ARG0 s14p
                    :ARG1 (s14r / 情况
                        :mod (s14s / 台风))
                    :purpose (s14t / 安排-01
                        :mod (s14u / 弹性)
                        :mod (s14v / 工作))
                    :mod (s14w / 要))
                :mod (s14x / 只)
                :aspect performance))
        :op3 (s14y / 发出-01
            :ARG0 s14d
            :ARG1 (s14z / 指引
                :mod (s14z2 / 另)
                :ARG0-of (s14z3 / 指-02
                    :ARG1 (s14z4 / 要求-02
                        :polarity -
                        :ARG0 s14d
                        :ARG1 (s14z5 / 雇员
                            :subtraction (s14z6 / 人员
                                :mod (s14z7 / 必要)))
                        :ARG2 (s14z8 / 返回-01
                            :ARG0 s14z5
                            :ARG1 (s14z9 / 地点
                                :mod (s14y2 / 工作)))
                        :mod (s14y3 / 应)
                        :aspect performance)
                    :aspect performance))
            :temporal (s14y4 / 直至
                :op1 (s14y5 / date-entity
                    :dayperiod (s14y6 / 早上)
                    :time 07h00m))
            :mod (s14y7 / 才)
            :aspect performance))
    :snt2 (s14y8 / and
        :op1 (s14y9 / 解释-01
            :ARG0 (s14x2 / 当局)
            :ARG1 (s14x3 / identity-91
                :ARG1 s14z
                :ARG2 (s14x4 / 资料
                    :mod (s14x5 / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14x6 / 指-02
            :ARG0 s14x2
            :ARG1 (s14x7 / 行之有效-01
                :ARG0 (s14x8 / 机制)
                :aspect state)
            :mod (s14x9 / 又)
            :aspect performance)
        :op3 (s14w2 / 回应-01
            :polarity -
            :ARG0 s14x2
            :ARG1 (s14w3 / 要求-02
                :polarity -
                :manner (s14w4 / 一并)
                :temporal (s14w5 / 启动-01
                    :ARG1 s14f)
                :reason (s14w6 / umr-unknown)
                :aspect performance)
            :mod (s14w7 / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 短讯
                :mod (s15e / 紧急))
            :ARG1-of (s15f / 搭建-01
                :manner (s15g / 使用-01
                    :ARG1 (s15h / 港元
                        :quant (s15i / 一亿五千万)))
                :aspect performance))
        :place (s15j / 暴雨)
        :aspect performance)
    :op2 (s15k / 说-01
        :ARG0 (s15l / individual-person
            :name (s15m / name :op1 "卓永兴")
            :ARG1-of (s15n / have-org-role-92
                :ARG2 (s15o / government-organization
                    :name (s15p / name :op1 "政务司"))
                :ARG3 (s15q / 司长
                    :mod (s15r / 副))))
        :ARG1 (s15s / 认为-01
            :ARG0 (s15t / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15u / have-reason-91
                :ARG1 (s15v / 需要-01
                    :polarity -
                    :ARG1 (s15w / 使用-01
                        :ARG1 s15c
                        :purpose (s15x / 告知-01
                            :ARG1 (s15y / 情况
                                :mod (s15z / 明显)
                                :degree (s15z2 / 如此))
                            :ARG2 (s15z3 / 市民)))
                    :aspect state)
                :ARG2 (s15z4 / 知道-01
                    :ARG0 (s15z5 / 公众
                        :mod (s15z6 / 清醒)
                        :quant (s15z7 / 所有))
                    :ARG1 (s15z8 / 降-01
                        :ARG1 (s15z9 / 暴雨))
                    :mod (s15y2 / 都)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1j)
               (document-creation-time :before s1s)
               (document-creation-time :before s1w)
               (document-creation-time :overlap s1z)
               (document-creation-time :before s2b)
               (document-creation-time :before s2k)
               (document-creation-time :before s2p)
               (s2i :contained s2b)
               (s2b :overlap s2p)
               (document-creation-time :overlap s3b)
               (document-creation-time :before s3k)
               (document-creation-time :before s3p)
               (document-creation-time :before s3t)
               (s3o :contained s3k)
               (document-creation-time :before s4c)
               (document-creation-time :before s4q)
               (s4c :before s4q)
               (document-creation-time :before s4r)
               (document-creation-time :before s5b)
               (document-creation-time :before s5u)
               (document-creation-time :before s6c)
               (document-creation-time :before s6i)
               (document-creation-time :overlap s6m)
               (document-creation-time :before s6p)
               (document-creation-time :before s6w)
               (document-creation-time :before s6z4)
               (document-creation-time :overlap s6z5)
               (s6z :contained s6w)
               (document-creation-time :before s7b)
               (document-creation-time :before s7n)
               (s7h :contained s7b)
               (document-creation-time :before s8b)
               (document-creation-time :before s8j)
               (document-creation-time :before s8t)
               (document-creation-time :before s8y)
               (document-creation-time :before s9b)
               (document-creation-time :before s9g)
               (s9f :contained s9b)
               (document-creation-time :before s10a)
               (document-creation-time :before s10e)
               (document-creation-time :before s10h)
               (s10e :before s10h)
               (s10m :contained s10a)
               (document-creation-time :before s11b)
               (document-creation-time :before s11h)
               (document-creation-time :before s11k)
               (document-creation-time :before s11q)
               (document-creation-time :before s11u)
               (document-creation-time :overlap s11v)
               (s11g :contained s11b)
               (document-creation-time :before s12b)
               (present-reference :overlap s12h)
               (document-creation-time :overlap s12n)
               (document-creation-time :overlap s12v)
               (document-creation-time :before s13a)
               (document-creation-time :before s13i)
               (document-creation-time :overlap s13t)
               (present-reference :overlap s13z4)
               (document-creation-time :before s13z2)
               (document-creation-time :overlap s13z9)
               (document-creation-time :overlap s13y3)
               (document-creation-time :overlap s13y4)
               (document-creation-time :before s14c)
               (document-creation-time :before s14e)
               (document-creation-time :before s14k)
               (document-creation-time :before s14o)
               (document-creation-time :before s14y)
               (document-creation-time :before s14z3)
               (document-creation-time :before s14y9)
               (document-creation-time :overlap s14x3)
               (document-creation-time :before s14x6)
               (document-creation-time :overlap s14x7)
               (document-creation-time :before s14w2)
               (s14h :contained s14c)
               (s14c :before s14y)
               (document-creation-time :before s15b)
               (document-creation-time :before s15k)
               (document-creation-time :overlap s15s)
               (document-creation-time :overlap s15v)
               (document-creation-time :overlap s15z4)
               (document-creation-time :before s15z8))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1j)
            (author :full-affirmative s1s)
            (author :full-affirmative s1w)
            (author :full-affirmative s1z)
            (author :full-affirmative s2b)
            (author :full-affirmative s2k)
            (author :full-affirmative s2p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3k)
            (author :full-affirmative s3p)
            (author :full-affirmative s3t)
            (author :full-affirmative s4c)
            (author :full-affirmative s4q)
            (author :full-affirmative s4r)
            (author :full-affirmative s4s)
            (author :full-affirmative s5b)
            (author :full-affirmative s5u)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s6w)
            (author :full-affirmative s6z4)
            (author :full-affirmative s6z5)
            (author :full-affirmative s7b)
            (author :full-affirmative s7n)
            (author :full-affirmative s8b)
            (author :full-affirmative s8j)
            (author :full-affirmative s8t)
            (author :full-affirmative s8y)
            (author :full-affirmative s8z2)
            (author :full-affirmative s9b)
            (author :full-affirmative s9g)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10h)
            (author :full-affirmative s11b)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11q)
            (author :full-affirmative s11u)
            (author :full-negative s11v)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12n)
            (author :full-affirmative s12v)
            (author :full-affirmative s13a)
            (author :full-negative s13i)
            (author :full-affirmative s13t)
            (author :full-affirmative s13z2)
            (author :full-affirmative s13z4)
            (author :full-affirmative s13z9)
            (author :full-affirmative s13y3)
            (author :full-affirmative s13y4)
            (author :full-affirmative s14c)
            (author :full-affirmative s14e)
            (author :full-affirmative s14k)
            (author :full-affirmative s14n)
            (author :full-affirmative s14o)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14z3)
            (author :full-negative s14z4)
            (author :full-affirmative s14z8)
            (author :full-affirmative s14y9)
            (author :full-affirmative s14x3)
            (author :full-affirmative s14x6)
            (author :full-affirmative s14x7)
            (author :full-negative s14w2)
            (author :full-negative s14w3)
            (author :full-negative s15b)
            (author :full-affirmative s15g)
            (author :full-affirmative s15k)
            (author :full-affirmative s15s)
            (author :full-negative s15v)
            (author :full-affirmative s15x)
            (author :full-affirmative s15z4)
            (author :full-affirmative s15z8))
    :coref ((s1f :same-entity s2f)
            (s2f :same-entity s4h)
            (s1h :same-entity s8d)
            (s8d :same-entity s10b)
            (s10b :same-entity s11m)
            (s1d :same-entity s2c)
            (s2c :same-entity s8c)
            (s1t :same-entity s6e)
            (s6e :same-entity s14f)
            (s1y :same-entity s12e)
            (s12e :same-entity s13u)
            (s1z :same-event s12h)
            (s12h :same-event s13z4)
            (s1x :same-entity s12c)
            (s6d :same-entity s14d)
            (s5c :same-entity s7c)
            (s13e :same-entity s15o)
            (s2s :same-entity s2t)
            (s6y :same-entity s15j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1a1 / and
        :op1 (s1c / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (s1a2 / and
                :op1 (s1h / city
                    :name (s1n1 / name :op1 "香港"))
                :op2 (s1s / city
                    :name (s1n2 / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1d / 地
                :quant (s1q / 多))
            :ARG1 (s1a3 / and
                :op1 (s1j / 浸-01
                    :ARG2 (s1w / 水)
                    :aspect performance)
                :op2 (s1l / 倾泻-01
                    :ARG1 (s1m / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1a4 / and
        :op1 (s1k / 启动-01
            :ARG0 s1h
            :ARG1 (s1e / 情况
                :mod (s1x / 极端)
                :duration (s1t / temporal-quantity
                    :quant 16
                    :unit (s1u / 小时)
                    :mod (s1w2 / 为期)))
            :aspect performance)
        :op2 (s1f / 形容-03
            :ARG0 (s1g / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1v / 遇-01
                :ARG1 s1y
                :aspect habitual
                :frequency (s1re / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1tq / temporal-quantity
                        :quant 500
                        :unit (s1ny / 年))))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2j / 降-01
        :ARG1 (s2b / 暴雨)
        :place (s2q / 区
            :quant (s2g / 各)
            :part-of (s2h / city
                :name (s2n / name :op1 "香港")))
        :temporal (s2q2 / 起
            :op1 (s2d / date-entity :day 7))
        :mod (s2p / 普遍)
        :cause (s2y / 影响-01
            :ARG0 (s2c / 云带
                :mod (s2r / 残留)
                :possessor (s2f / natural-disaster
                    :name (s2n2 / name :op1 "风暴" :op2 "海葵")))
            :ARG1 s2q
            :aspect performance)
        :aspect performance)
    :op2 (s2u / 涌入-01
        :ARG0 (s2w / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2l / 大堂
                :part-of (s2z / station
                    :name (s2n3 / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2m / 月台
                :part-of s2z))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / building
            :name (s3n / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3l / 邻近-01
                :ARG1 (s3s / 地铁站)
                :aspect state))
        :ARG2 (s3d / 灾区
            :mod (s3z / 重)
            :quant (s3y / 一)
            :unit (s3g / 个)
            :mod (s3m / 另))
        :aspect state)
    :op2 (s3m2 / 淹没-01
        :ARG1 (s3r / 餐厅
            :place (s3b / 底层
                :mod (s3e / 地下)))
        :temporal (s3d2 / date-entity :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3w / 洪水)
        :ARG1 (s3t / 电梯
            :mod (s3f / 扶手))
        :aspect performance)
    :op4 (s3q / 漂浮-01
        :ARG0 (s3x / 杂物
            :example (s3z2 / 桌椅))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 暂停-01
        :ARG1 (s4f / 服务
            :mod (s4b / and
                :op1 (s4b1 / 巴士)
                :op2 (s4d / 电车))
            :quant (s4q / 所有
                :mod (s4j / 几乎))
            :place (s4h / city
                :name (s4n / name :op1 "香港")))
        :duration (s4t / temporal-quantity
            :quant (s4s / 数)
            :unit (s4u / 小时))
        :mod (s4m / 都)
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4f
        :temporal (s4v / 直至
            :op1 (s4x / 下午))
        :aspect performance)
    :op3 (s4y / 需要-01
        :ARG1 (s4g / 关闭-01
            :ARG1 (s4k / 站点
                :quant (s4o / 多)
                :unit (s4p / 个)
                :part-of (s4c / company
                    :name (s4n2 / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name :op1 "天文台")
            :mod (s5j / 机构
                :mod (s5q / 气象)))
        :ARG1 (s5x / 信号
            :mod (s5w / 警告)
            :mod (s5b / 暴雨)
            :mod (s5c / and
                :op1 (s5y / 黄色)
                :op2 (s5r / 红色)
                :op3 (s5k / 黑色
                    :mod (s5l / 级别
                        :ARG1-of (s5d / have-degree-91
                            :ARG2 (s5g / 高)
                            :ARG3 (s5z / 最))))))
        :temporal (s5i / 内
            :op1 (s5h / 两小时))
        :manner (s5m / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5e / natural-disaster
            :name (s5n2 / name :op1 "黑雨"))
        :duration (s5s / 超过-01
            :ARG1 (s5t / temporal-quantity
                :quant 16
                :unit (s5u / 小时)))
        :mod (s5p / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6k / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6e / 情况
                :mod (s6x / 极端))
            :mod (s6y / 又)
            :mod (s6s / 首次)
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6c / 学校
                :part-of (s6h / 港
                    :mod (s6q / 全)))
            :aspect performance)
        :op3 (s6w / 上班-01
            :polarity -
            :ARG0 (s6u / 上班族
                :quant (s6d / 大部分))
            :aspect state))
    :snt2 (s6z / 指-02
        :ARG0 (s6o / government-organization
            :name (s6n / name :op1 "医管局")
            :mod (s6j / 机构
                :mod (s6p / 公立)
                :mod (s6m / 医疗)))
        :ARG1 (s6f / and
            :op1 (s6i / 受伤-01
                :ARG0 (s6r / 人
                    :quant 110)
                :place (s6v / 暴雨)
                :temporal (s6dt / date-entity
                    :weekday (s6wd / 星期五)
                    :dayperiod (s6dp / 下午))
                :aspect performance)
            :op2 (s6l / 送院-00
                :ARG1 s6r
                :aspect performance)
            :op3 (s6zz / 严重-01
                :ARG0 (s6qq / 情况
                    :possessor (s6pp / 人
                        :quant (s6ff / 四)))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 录得-01
        :ARG0 (s7o / organization
            :name (s7n / name :op1 "天文台"))
        :ARG1 (s7r / 雨量
            :quant 158.1
            :unit (s7m / 毫米)
            :frequency (s7h / 每小时))
        :temporal (s7i / date-interval
            :op1 (s7d1 / date-entity
                :weekday (s7w / 星期四)
                :dayperiod (s7p / 晚)
                :time 23h00m)
            :op2 (s7d2 / date-entity
                :dayperiod (s7q / 午夜)))
        :aspect performance)
    :op2 (s7c / 创下-01
        :ARG0 s7r
        :ARG1 (s7g / have-degree-91
            :ARG1 s7r
            :ARG2 (s7k / 高)
            :ARG3 (s7z / 最))
        :range (s7y / 以来
            :op1 (s7j / 纪录))
        :temporal (s7d3 / date-entity :year 1884)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8i / 影响-01
        :ARG0 (s8b / 暴雨)
        :ARG1 (s8s / city
            :name (s8n / name :op1 "深圳")
            :ARG1-of (s8g / 隔-01
                :ARG2 (s8h / 河
                    :quant (s8q / 一))
                :aspect state))
        :mod (s8t / 同样)
        :aspect performance)
    :op2 (s8w / 位于-01
        :ARG0 (s8f / station
            :name (s8n2 / name :op1 "深圳" :op2 "火车站"))
        :ARG1 (s8l / city-district
            :name (s8n3 / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8y / 遭遇-01
        :ARG0 (s8c / 出入口
            :part-of s8f)
        :ARG1 (s8j / 浸-01
            :ARG2 (s8r / 水)
            :aspect performance)
        :mod (s8u / 同样)
        :aspect performance)
    :op4 (s8k / 困-01
        :ARG1 (s8p / 人
            :quant (s8z / 一百
                :mod (s8o / 约)))
        :ARG2 (s8m / 站内)
        :aspect performance)
    :op5 (s8d / 停驶-00
        :ARG0 (s8e / 列车
            :ARG1-of (s8v / 开往-01
                :source s8s
                :ARG2 (s8x / 地
                    :quant (s8xx / 多))
                :aspect habitual))
        :mod (s8mm / 要)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9l / 录得-01
        :ARG1 (s9r / 降雨量
            :quant 465.5
            :unit (s9m / 毫米)
            :duration (s9t / temporal-quantity
                :quant 12
                :unit (s9h / 小时)))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9r
        :ARG1 (s9g / have-degree-91
            :ARG1 s9r
            :ARG2 (s9k / 高)
            :ARG3 (s9n / 新))
        :place (s9p / 当地)
        :mod (s9s / 同样)
        :range (s9y / 以来
            :op1 (s9j / 纪录))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10s / city
        :name (s10n / name :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10p / 排洪-01
            :ARG1-of (s10k / 开始-01
                :aspect performance)
            :temporal (s10d / date-entity :time 00h15m)
            :aspect performance)
        :op2 (s10j / 加大-01
            :ARG1 (s10l / 流量
                :mod (s10p2 / 排洪-01
                    :aspect performance))
            :temporal (s10h / 后
                :op1 (s10t / temporal-quantity
                    :quant (s10q / 三)
                    :unit (s10u / 小时)))
            :aspect performance))
    :temporal (s10dd / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10m / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name :op1 "港府"))
        :ARG1 (s11p / 排洪-01
            :temporal (s11z / date-entity :time 00h00m)
            :aspect performance)
        :temporal (s11d / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11z2 / 指-02
        :ARG0 (s11o / 官员)
        :ARG1 (s11b / and
            :op1 (s11r / 接获-01
                :ARG0 s11g
                :ARG1 (s11t / 通知-01
                    :ARG0 (s11s / city
                        :name (s11n2 / name :op1 "深圳"))
                    :aspect performance)
                :manner (s11e / 提早-01
                    :ARG1 (s11m / temporal-quantity
                        :quant 45
                        :unit (s11u / 分钟))
                    :aspect performance)
                :aspect performance)
            :op2 (s11l / 联络-01
                :ARG0 s11g
                :ARG1 (s11x / 部门
                    :quant (s11q / 各))
                :ARG2 (s11f / 准备-01
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op3 (s11w / 表示-01
        :ARG0 s11o
        :ARG1 (s11k / 关系-01
            :polarity -
            :ARG0 (s11h / 浸-01
                :ARG2 (s11wa / 水)
                :place (s11qu / 区
                    :quant (s11dd / 多))
                :aspect state)
            :ARG1 (s11pp / 排洪-01
                :aspect performance)
            :mod (s11i / 直接)
            :mod (s11sm / 似乎)
            :aspect state)
        :mod (s11yy / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12f / 形容-03
        :ARG0 (s12g / government-organization
            :name (s12n / name :op1 "港府"))
        :ARG1 (s12y / 雨势
            :possessor (s12h / city
                :name (s12n2 / name :op1 "香港")))
        :ARG2 (s12v / 遇-01
            :ARG1 s12y
            :aspect habitual
            :frequency (s12re / rate-entity-91
                :ARG1 1
                :ARG3 (s12tq / temporal-quantity
                    :quant 500
                    :unit (s12ny / 年))))
        :aspect performance)
    :op2 (s12i / identity-91
        :ARG1 (s12k / 概率
            :topic (s12d / 达到-01
                :ARG0 s12h
                :ARG1 (s12z / 雨势
                    :mod (s12r / 如此))
                :frequency (s12e / 每年)
                :manner (s12m / 按照-01
                    :ARG1 (s12l / 雨量
                        :mod (s12j / 记载)
                        :mod (s12o / 过往)))
                :aspect habitual))
        :ARG2 (s12q / 千分之二)
        :aspect state)
    :op3 (s12w / 难-01
        :ARG1 (s12t / 提早-01
            :ARG1 (s12p / 应对-01
                :ARG0 s12g
                :extent (s12x / 大幅)
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13c / individual-person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-92
            :ARG2 (s13g / government-organization
                :name (s13n2 / name :op1 "政务司"))
            :ARG3 (s13z / 司长)))
    :ARG1 (s13r / have-reason-91
        :ARG1 (s13y / 预告-01
            :polarity -
            :ARG0 (s13w / person
                :refer-person 1st
                :refer-number plural)
            :mod (s13t / 提早)
            :extent (s13x / 大幅)
            :manner (s13m / 应对-01
                :ARG0 s13w
                :ARG1 (s13tf / natural-disaster
                    :name (s13n3 / name :op1 "台风" :op2 "苏拉")
                    :mod (s13zq / 之前))
                :aspect performance)
            :aspect performance)
        :ARG2 (s13a / and
            :op1 (s13d / 大-01
                :ARG0 (s13u / 雨势)
                :degree (s13dg / 非常
                    :mod (s13dg2 / 非常))
                :topic (s13da / 大雨
                    :quant (s13zh / 这)
                    :unit (s13ch / 场))
                :aspect state)
            :op2 (s13yu / 遇-01
                :ARG1 s13u
                :ARG1-of (s13tj / 提及-01
                    :ARG0 (s13tn / 同事)
                    :aspect performance)
                :aspect habitual
                :frequency (s13re / rate-entity-91
                    :ARG1 1
                    :ARG3 (s13tq / temporal-quantity
                        :quant 500
                        :unit (s13ny / 年))))
            :op3 (s13d3 / 大-01
                :ARG0 (s13yy / 雨)
                :aspect state)
            :op4 (s13tr / 突然-01
                :ARG0 s13yy
                :mod (s13yo / 又)
                :aspect state)
            :op5 (s13lw / 低-01
                :ARG0 (s13cd / 程度
                    :mod (s13yc / 预测-01
                        :mod (s13ke / 可)
                        :aspect state))
                :degree (s13hn / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / but-91
        :ARG1 (s14c / and
            :op1 (s14d / 宣布-01
                :ARG0 (s14g / 政府)
                :ARG1 (s14k / 启动-01
                    :ARG0 s14g
                    :ARG1 (s14e / 情况
                        :mod (s14x / 极端))
                    :aspect performance)
                :temporal (s14t / date-entity
                    :dayperiod (s14dp / 清晨)
                    :time 05h30m)
                :aspect performance)
            :op2 (s14r / 要求-02
                :ARG0 s14g
                :ARG1 (s14s / 学校
                    :quant (s14q / 所有))
                :ARG2 (s14u / 停课-01
                    :ARG0 s14s
                    :aspect performance)
                :aspect performance))
        :ARG2 (s14h / and
            :op1 (s14y / 呼吁-01
                :ARG0 s14g
                :ARG1 (s14j / 雇主)
                :ARG2 (s14ck / 参考-01
                    :ARG0 s14j
                    :ARG1 (s14f / 情况
                        :mod (s14ty / 台风))
                    :purpose (s14an / 安排-01
                        :ARG1 (s14w / 工作)
                        :mod (s14tl / 弹性)
                        :aspect performance)
                    :mod (s14yo / 要)
                    :aspect performance)
                :mod (s14zh / 只)
                :aspect performance)
            :op2 (s14p / 发出-01
                :ARG0 s14g
                :ARG1 (s14z / 指引
                    :ARG0-of (s14i / 指-02
                        :ARG1 (s14ro / 要求-02
                            :polarity -
                            :ARG1 (s14e2 / 雇员
                                :subtraction (s14pe / 人员
                                    :mod (s14bi / 必要)))
                            :ARG2 (s14fn / 返回-01
                                :ARG1 s14e2
                                :ARG2 (s14dd / 地点
                                    :mod (s14gk / 工作))
                                :aspect performance)
                            :mod (s14ying / 应)
                            :aspect state)
                        :aspect performance))
                :temporal (s14ti / 直至
                    :op1 (s14de / date-entity
                        :dayperiod (s14zs / 早上)
                        :time 07h00m))
                :mod (s14cai / 才)
                :mod (s14ling / 另)
                :aspect performance)))
    :snt2 (s14aa / and
        :op1 (s14jie / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG1 s14z
            :ARG3 (s14id / identity-91
                :ARG1 s14z
                :ARG2 (s14zl / 资料
                    :mod (s14bc / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14zhi / 指-02
            :ARG0 s14dj
            :ARG1 (s14xy / 行之有效-01
                :ARG0 (s14jz / 机制)
                :aspect state)
            :mod (s14yu / 又)
            :aspect performance)
        :op3 (s14hy / 回应-01
            :polarity -
            :ARG0 s14dj
            :ARG1 (s14rq / 要求-02
                :polarity -
                :ARG0 s14g
                :reason (s14um / umr-unknown)
                :manner (s14yb / 一并)
                :temporal (s14qd / 启动-01
                    :ARG1 (s14jq / 情况
                        :mod (s14jx / 极端))
                    :aspect performance)
                :aspect performance)
            :manner (s14zm / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15u / 使用-01
        :polarity -
        :ARG1 (s15s / 系统
            :mod (s15j / 紧急)
            :mod (s15d / 短讯)
            :ARG1-of (s15b / 搭建-01
                :manner (s15m / 使用-01
                    :ARG1 (s15h / 港元
                        :quant (s15y / 一亿五千万))
                    :aspect performance)
                :aspect performance))
        :place (s15r / 暴雨)
        :aspect performance)
    :op2 (s15x / 说-01
        :ARG0 (s15z / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15o / have-org-role-92
                :ARG2 (s15g / government-organization
                    :name (s15n2 / name :op1 "政务司"))
                :ARG3 (s15f / 司长
                    :mod (s15v / 副))))
        :ARG1 (s15k / 认为-01
            :ARG0 (s15w / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15re / have-reason-91
                :ARG1 (s15bi / 必要-01
                    :polarity -
                    :ARG1 (s15fa / 发信-01
                        :instrument s15s
                        :purpose (s15gz / 告知-01
                            :ARG2 (s15sm / 市民)
                            :ARG1 (s15qk / 情况
                                :mod (s15mx / 明显)
                                :degree (s15rc / 如此))
                            :aspect performance)
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15zd / 知道-01
                    :ARG0 (s15gg / 公众
                        :quant (s15sy / 所有)
                        :mod (s15qx / 清醒))
                    :ARG1 (s15xb / 下-01
                        :ARG1 s15r
                        :aspect performance)
                    :mod (s15dou / 都)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1o)
               (document-creation-time :before s1j)
               (document-creation-time :before s1l)
               (document-creation-time :before s1k)
               (document-creation-time :before s1f)
               (present-reference :overlap s1v)
               (document-creation-time :before s2j)
               (document-creation-time :before s2y)
               (document-creation-time :before s2u)
               (s2d :contained s2j)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3m2)
               (document-creation-time :before s3p)
               (document-creation-time :before s3q)
               (s3d2 :contained s3m2)
               (document-creation-time :before s4z)
               (document-creation-time :before s4r)
               (document-creation-time :before s4g)
               (document-creation-time :overlap s4y)
               (s4z :before s4r)
               (document-creation-time :before s5f)
               (document-creation-time :before s5v)
               (document-creation-time :before s6k)
               (document-creation-time :before s6t)
               (document-creation-time :before s6w)
               (document-creation-time :before s6z)
               (document-creation-time :before s6i)
               (document-creation-time :before s6l)
               (document-creation-time :before s6zz)
               (s6dt :contained s6i)
               (document-creation-time :before s7l)
               (document-creation-time :before s7c)
               (s7i :contained s7l)
               (document-creation-time :before s8i)
               (present-reference :overlap s8g)
               (present-reference :overlap s8w)
               (document-creation-time :before s8y)
               (document-creation-time :before s8k)
               (document-creation-time :before s8d)
               (document-creation-time :before s9l)
               (document-creation-time :before s9c)
               (s9d :contained s9l)
               (document-creation-time :before s10b)
               (document-creation-time :before s10p)
               (document-creation-time :before s10j)
               (s10dd :contained s10b)
               (s10d :contained s10p)
               (s10p :before s10j)
               (document-creation-time :before s11y)
               (document-creation-time :before s11z2)
               (document-creation-time :before s11r)
               (document-creation-time :before s11l)
               (document-creation-time :before s11w)
               (document-creation-time :overlap s11k)
               (s11d :contained s11y)
               (document-creation-time :before s12f)
               (present-reference :overlap s12v)
               (present-reference :overlap s12d)
               (document-creation-time :before s12w)
               (document-creation-time :before s13s)
               (document-creation-time :before s13y)
               (document-creation-time :before s13d)
               (present-reference :overlap s13yu)
               (document-creation-time :before s13d3)
               (document-creation-time :before s13tr)
               (document-creation-time :before s13lw)
               (document-creation-time :before s14d)
               (document-creation-time :before s14k)
               (document-creation-time :before s14r)
               (document-creation-time :before s14y)
               (document-creation-time :before s14p)
               (document-creation-time :before s14jie)
               (document-creation-time :before s14zhi)
               (document-creation-time :before s14hy)
               (s14t :contained s14d)
               (document-creation-time :before s15u)
               (document-creation-time :before s15x)
               (document-creation-time :before s15k))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1o)
            (author :full-affirmative s1j)
            (author :full-affirmative s1l)
            (author :full-affirmative s1k)
            (author :full-affirmative s1f)
            (author :full-affirmative s1v)
            (author :full-affirmative s2j)
            (author :full-affirmative s2y)
            (author :full-affirmative s2u)
            (author :full-affirmative s3i)
            (author :full-affirmative s3m2)
            (author :full-affirmative s3p)
            (author :full-affirmative s3q)
            (author :full-affirmative s4z)
            (author :full-affirmative s4r)
            (author :full-affirmative s4y)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5v)
            (author :full-affirmative s6k)
            (author :full-affirmative s6t)
            (author :full-negative s6w)
            (author :full-affirmative s6z)
            (author :full-affirmative s6i)
            (author :full-affirmative s6l)
            (author :full-affirmative s6zz)
            (author :full-affirmative s7l)
            (author :full-affirmative s7c)
            (author :full-affirmative s8i)
            (author :full-affirmative s8g)
            (author :full-affirmative s8w)
            (author :full-affirmative s8y)
            (author :full-affirmative s8j)
            (author :full-affirmative s8k)
            (author :full-affirmative s8d)
            (author :full-affirmative s8v)
            (author :full-affirmative s9l)
            (author :full-affirmative s9c)
            (author :full-affirmative s10b)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s11y)
            (author :full-affirmative s11p)
            (author :full-affirmative s11z2)
            (author :full-affirmative s11r)
            (author :full-affirmative s11l)
            (author :full-affirmative s11w)
            (author :full-negative s11k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12v)
            (author :full-affirmative s12i)
            (author :full-affirmative s12d)
            (author :full-affirmative s12w)
            (author :full-affirmative s13s)
            (author :full-negative s13y)
            (author :full-affirmative s13d)
            (author :full-affirmative s13yu)
            (author :full-affirmative s13d3)
            (author :full-affirmative s13tr)
            (author :full-affirmative s13lw)
            (author :full-affirmative s14d)
            (author :full-affirmative s14k)
            (author :full-affirmative s14r)
            (author :full-affirmative s14u)
            (author :full-affirmative s14y)
            (author :full-affirmative s14ck)
            (author :full-affirmative s14p)
            (author :full-affirmative s14i)
            (author :full-negative s14ro)
            (author :full-affirmative s14jie)
            (author :full-affirmative s14zhi)
            (author :full-affirmative s14xy)
            (author :full-negative s14hy)
            (author :full-negative s14rq)
            (author :full-negative s15u)
            (author :full-affirmative s15x)
            (author :full-affirmative s15k)
            (author :full-negative s15bi)
            (author :full-affirmative s15zd))
    :coref ((s1h :same-entity s2h)
            (s2h :same-entity s4h)
            (s4h :same-entity s12h)
            (s1r :same-entity s2b)
            (s2b :same-entity s6v)
            (s6v :same-entity s15r)
            (s1y :same-entity s12y)
            (s12y :same-entity s13u)
            (s1s :same-entity s8s)
            (s8s :same-entity s10s)
            (s10s :same-entity s11s)
            (s11g :same-entity s12g)
            (s5o :same-entity s7o)
            (s6g :same-entity s14g)
            (s1v :same-event s12v)
            (s12v :same-event s13yu)))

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
  the gold has, you do not: 地 :part and; 地 :mod 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; temporal-quantity :unit 小时; temporal-quantity :quant 16; 遇-01 :frequency temporal-quantity; temporal-quantity
  you have, the gold does not: 地 :quant 多; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; 情况 :duration 小时; 小时 :quant 16; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴 ... (8 more)
  you have, the gold does not: and :op1 降-01; 降-01 :place 区; 区; 区 :mod 各; 各; city :part 区; 降-01 :mod 普遍; 云带 :mod 残留; 残留; natural-disaster :part 云带; name :op1 "风暴"; name :op2 "海葵"; 影响-01 :ARG1 city; 降-01 :aspect performance ... (7 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01 :ARG1 地铁站; 重灾区 :quant 1; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and; and :op1 桌椅; and :op2 等 ... (1 more)
  you have, the gold does not: and :op1 identity-91; 邻近-01 :ARG1 building; 邻近-01 :ARG2 地铁站; 重灾区 :quant 一; 一; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; and :op4 漂浮-01; 杂物 :example 桌椅
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; 暂停-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant "数"; temporal-quantity :unit 小时; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至 ... (4 more)
  you have, the gold does not: and :op1 consecutive; consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :place city; 服务 :quant 所有; 暂停-01 :duration 小时; 小时 :quant 数; 数; 暂停-01 :temporal 直至; consecutive :op2 恢复-01 ... (9 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 小时; 超过-01 :aspect state; 维持-01 :aspect state
  you have, the gold does not: organization :mod 机构; 机构; 黑色 :mod 级别; 内 :op1 两小时; 两小时; 维持-01 :mod 一共; 一共; 维持-01 :aspect performance
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 机构 ... (14 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; and :snt2 指-02; government-organization :mod 公立; government-organization :mod 医疗; government-organization :mod 机构; and :op1 受伤-01; 受伤-01 :cause 暴雨; 受伤-01 :temporal date-entity ... (5 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; 23h00m; range-91 :ARG2 date-entity; range-91 :temporal date-entity; date-entity
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity; and :op2 创下-01; 创下-01; 创下-01 :ARG0 雨量; 创下-01 :ARG1 have-degree-91; 纪录 :temporal date-entity; 创下-01 :aspect performance
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01 :ARG1 河; 河 :quant 1; 出入口 :part station; 位于-01 :ARG0 station; 位于-01 :ARG1 city-district; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 人 :quant 约; 约 :quant 100; 站内 :part station; 困-01 :aspect state ... (6 more)
  you have, the gold does not: 隔-01 :ARG1 city; 隔-01 :ARG2 河; 河 :quant 一; 一; station :part 出入口; 位于-01 :ARG1 station; 位于-01 :ARG2 city-district; 位于-01 :aspect state; 浸-01 :aspect performance; and :op3 困-01; 人 :quant 一百; 一百; 一百 :mod 约; 困-01 :aspect performance ... (7 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 have-degree-91; 创下-01 :place 当地; 创下-01 :mod 同样; 同样; 创下-01 :aspect performance
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and; and :op1 排洪-01; 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; and :op2 加大-01; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :unit 小时 ... (2 more)
  you have, the gold does not: 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 排洪-00; 排洪-00; 开始-01 :ARG1 排洪-00; 开始-01; 开始-01 :aspect performance; 排洪-00 :temporal date-entity; 排洪-00 :aspect performance; consecutive :op2 加大-01; 流量 :mod 排洪; 排洪; 后 :op1 三小时; 三小时
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG1 排洪-01; 排洪-01; 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity; 23h44m; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 提早-01 :ARG2 temporal-quantity ... (29 more)
  you have, the gold does not: 预告-01 :ARG1 排洪-00; 排洪-00; 排洪-00 :temporal 零时; 零时; 接获-01 :ARG0 官员; 接获-01 :ARG1 通知-00; 通知-00; 通知-00 :ARG0 city; 接获-01 :extent 提早-01; 提早-01 :ARG1 分钟; 分钟 :quant 45; 联络-01 :ARG0 官员; 部门 :quant 各; 联络-01 :ARG2 准备-01 ... (19 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91 ... (19 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 概率; 概率 :quant 千分之二; 概率 :topic 达到-01; 达到-01 :frequency 每年; 每年; 达到-01 :manner 按照-01 ... (11 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (25 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 说-01 :ARG1 have-reason-91; person :refer-person 1st; 提早-01 :extent 大幅; 预告-01 :manner 如; 如; 如 :op1 应对-01; 应对-01 :ARG0 person; natural-disaster :mod 之前; 之前; 预告-01 :mod 无法 ... (24 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: 05h30m; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 停课-01 :aspect performance; 要求-01 :aspect performance; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主; 作-01 :ARG1 安排-01 ... (45 more)
  you have, the gold does not: but-91 :ARG1 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :mod 工作; 工作; 参考-01 :mod 要; 要; 呼吁-01 :mod 只; 只 ... (35 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 使用-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :unit 港元; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 认为-01 :ARG1 必要-01; 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此 ... (10 more)
  you have, the gold does not: 使用-01 :ARG1 港元; 港元 :quant 一亿五千万; 一亿五千万; 使用-01 :place 暴雨; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 认为-01 :ARG1 have-reason-91; have-reason-91 :ARG1 需要-01; 需要-01 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)) ... (117 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :overlap 遇-01(s1)); (document-creation-time :before 降-01(s2)); (document-creation-time :before 影响-01(s2)); (document-creation-time :before 涌入-01(s2)); (date-entity(s2) :contained 降-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (大堂(s2) :same-entity station(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (document-creation-time :before 需要-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)); (document-creation-time :before 停课-01(s6)); (document-creation-time :overlap 上班-01(s6)); (document-creation-time :before 受伤-01(s6)); (document-creation-time :before 送院-00(s6)); (document-creation-time :overlap 严重-01(s6)); (情况(s1) :same-entity 情况(s6)) ... (75 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 地 :part and; 地 :mod 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 遇-01 :frequency temporal-quantity
  you have, the gold does not: 地 :quant 多; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; temporal-quantity :mod 为期; 为期; 遇-01 :ARG1 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴 ... (8 more)
  you have, the gold does not: and :op1 降-01; 降-01 :place 区; 区; 区 :quant 各; 各; city :part 区; 降-01 :mod 普遍; 云带 :mod 残留; 残留; 云带 :possessor natural-disaster; name :op1 "风暴"; name :op2 "海葵"; 影响-01 :ARG1 区; 降-01 :aspect performance ... (7 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG2 重灾区; 重灾区; 重灾区 :mod 另; 重灾区 :quant 1; 重灾区 :unit 个; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91 ... (5 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG2 灾区; 灾区; 灾区 :mod 重; 重; 灾区 :quant 一; 一; 灾区 :unit 个; 灾区 :mod 另; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; and :op4 漂浮-01 ... (2 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; and-91 :op3 需要-01; 站点 :quant "多"; 站点 :part 港铁; 港铁
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :place city; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; and :op3 需要-01; 站点 :quant 多; 多 ... (5 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 小时; 超过-01 :aspect state; 维持-01 :aspect state
  you have, the gold does not: organization :mod 机构; 机构; 机构 :mod 气象; 黑色 :mod 级别; 内 :op1 两小时; 两小时; 维持-01 :mod 一共; 一共; 维持-01 :aspect performance
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 机构 ... (11 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 港 :part 学校; and :op3 上班-01; 上班族 :quant 大部分; and :snt2 指-02; government-organization :mod 机构; and :op1 受伤-01; 受伤-01 :place 暴雨; 受伤-01 :temporal date-entity; and :op2 送院-00; 送院-00 :ARG1 人 ... (4 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: have-degree-91 :range 以来; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; 23h00m; range-91 :ARG2 date-entity; range-91 :temporal date-entity; date-entity
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity; and :op2 创下-01; 创下-01; 创下-01 :ARG0 雨量; 创下-01 :ARG1 have-degree-91; 创下-01 :range 以来; 创下-01 :temporal date-entity; 创下-01 :aspect performance
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01 :ARG1 河; 河 :quant 1; and :op2 遭遇-01; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 人 :quant 约; 约 :quant 100; 站内 :part station; 困-01 :aspect state; and :op2 停驶-00 ... (6 more)
  you have, the gold does not: 隔-01 :ARG1 city; 隔-01 :ARG2 河; 河 :quant 一; 一; and :op2 位于-01; 位于-01 :aspect state; and :op3 遭遇-01; station :part 出入口; 浸-01 :aspect performance; and :op4 困-01; 人 :quant 一百; 一百; 一百 :mod 约; 困-01 :aspect performance ... (9 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 have-degree-91; 创下-01 :place 当地; 创下-01 :mod 同样; 同样; 创下-01 :range 以来 ... (1 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 排洪-01 :aspect activity; 00h15m; 流量 :aspect performance; temporal-quantity :quant 3
  you have, the gold does not: 开始-01 :ARG1 排洪-01; 开始-01; 开始-01 :aspect performance; 排洪-01 :aspect performance; 排洪-01 :aspect performance; temporal-quantity :quant 三; 三
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 排洪-01 :aspect activity; 23h44m; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 提早-01 :ARG2 temporal-quantity; 部门 :mod 各; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15; s11x15; 准备-02 :aspect process ... (15 more)
  you have, the gold does not: 排洪-01 :aspect performance; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 通知-01 :aspect performance; 接获-01 :manner 提早-01; 提早-01 :ARG1 temporal-quantity; 提早-01 :aspect performance; 部门 :quant 各; 联络-01 :ARG2 准备-01; 准备-01; 准备-01 :aspect performance; 指-02 :aspect performance; 表示-01 :ARG0 官员 ... (15 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91 ... (19 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 遇-01 :ARG1 雨势; 形容-03 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 概率; 概率 :topic 达到-01; 达到-01 :ARG0 city ... (19 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; and :op2 提及-01; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (30 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 说-01 :ARG1 have-reason-91; person :refer-person 1st; 预告-01 :mod 提早; 提早; 预告-01 :extent 大幅; 预告-01 :manner 应对-01; 应对-01 :ARG0 person; natural-disaster :mod 之前; 之前; 大-01 :degree 非常 ... (27 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 启动-01 :ARG1 状况; 状况; 状况 :mod 极端; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01; 雇主 ... (41 more)
  you have, the gold does not: and :snt1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; but-91 :ARG2 and; and :op1 呼吁-01; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :ARG1 工作 ... (43 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 使用-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :unit 港元; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此 ... (7 more)
  you have, the gold does not: 系统 :mod 紧急; 使用-01 :ARG1 港元; 港元 :quant 一亿五千万; 一亿五千万; 使用-01 :place 暴雨; 使用-01 :aspect performance; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 认为-01 :ARG1 have-reason-91 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)) ... (111 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 浸-01(s1)); (document-creation-time :before 倾泻-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :before 降-01(s2)); (document-creation-time :before 影响-01(s2)); (document-creation-time :before 涌入-01(s2)); (date-entity(s2) :contained 降-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (document-creation-time :before 关闭-01(s4)); (document-creation-time :overlap 需要-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)); (document-creation-time :before 停课-01(s6)); (document-creation-time :before 上班-01(s6)); (document-creation-time :before 受伤-01(s6)); (document-creation-time :before 送院-00(s6)); (document-creation-time :before 严重-01(s6)) ... (64 more)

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
