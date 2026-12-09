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
- 而/则 joining parallel clauses with the same subject → plain flat `and`; drop 则 as a word. But "A…，而B则…" setting two different subjects against each other (一般为牌楼形式，少数则为墓碑形式; 厦门有11座，而湖南则至少有1座; 是工具，并未关怀) → `and-contrast` :op1 :op2.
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
- 可能/可/似乎 → (author :neutral-affirmative X) only; write no :mod node for them in the graph. 会 (will, would) is dropped: no node. 必须…才能 / 需要: still full-affirmative, with 必须 and 才能 as :mod words. 必须得到准许才能兴建 → 兴建-01 :condition (准许-01 :ARG1-of (得到-01 :mod (必须))) :mod (才能).
- **Temporal triples.** (document-creation-time :before X) means X happened before the document was written.
  - Past events and dates: `(document-creation-time :before X)`, never `:after`.
  - Ongoing states: `(document-creation-time :overlap X)`.
- Only recurrence/generic-law statements and fixed geography (五百年一遇, 一河之隔, 位于) take `(present-reference :overlap X)`. Ordinary descriptive states about things that exist now (X是Y的一种, 形式不同, 有N座, 认为, 包括) take `(document-creation-time :overlap X)`.
- Link a date or period to its event with (date :contained event) when the event lies inside it (zh-t0016: 8日, 两小时内, 星期四晚十一时至午夜), else (date :overlap event). Always also link the clauses of a sentence to each other with :overlap / :before / :after; the zh-t0016 gold has such a chain for every sentence.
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
- **Coreference:** link each later mention in a LATER sentence to the FIRST mention (s1x :same-entity s3x, s1x :same-entity s5x …), not as a chain. A mention that is one member or part of an earlier set takes :subset-of. Event mentions take :same-event. Two mentions in the same sentence (内乱…内乱, 该国…该国, 他们…自己) are one variable reused, never a :coref triple. Never use name nodes, and never write coref roles inside graphs.
- **Temporal links:** give every main clause event a DCT triple ((document-creation-time :before X) for past events, :overlap for ongoing states), including the events reported under 写道/估计/表示; link them to DCT, not to the speech verb. In addition, chain the events of one sentence to each other: (first-event :overlap second-event), (second :overlap third), and so on; also link each subordinate event (播放 under 开始, 收购 under 斥资) to its head with :overlap. Use :before/:after instead where the text gives an order. Link a date to the event in its clause with (date :overlap event).
- **Never write a self-loop coref triple** (X :same-entity X). **Never give one node the same role twice**: two things that differ → 不同-01 :ARG0 (and :op1 A :op2 B).
- Verb+preposition tokens with their own rolesets stay whole: 购自-01 (ARG1 thing, ARG2 source), 迁至-01 (ARG1 thing moved, ARG2 destination), 调往-01 (ARG2 destination; 掉往 is a typo of it). 转型为/改组为 → 转型-01 :ARG0 X / 改组-01 :ARG1 X, with :source (old form) and :end-state (new form); never 转型-03 or :goal. 加入 = add into → 加入-02 (ARG1 thing added, ARG2 what it is added to).
- 收费 as a modifier → (收费-01 :aspect state). A country or city before a noun (加拿大一间电视台, 中国中央电视台) → :place (country …), not :mod. Things that belong to a company (历史, 节目, 时段, 牌照, 范围) → :possessor, not :part-of.
- Historical period words → :era, not :mod or :temporal: 中国古代的产物 → 产物 :era (古代 :place (country 中国)); 封建时代 → :era (时代 :mod (封建)); 清代当局 → 当局 :era (清代); 封建社会 → 社会 :era (封建). 中国社会 → 社会 :place (country 中国).
- Superlatives and records → have-degree-91: 最高 → (have-degree-91 :ARG1 X :ARG2 (高) :ARG3 (最)); 新高 → :ARG2 (高) :ARG3 (新); 最高级别 → 级别 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最)). 有纪录以来 → :range (以来 :op1 (纪录)). 每小时 stays one node.
- Negated verb compounds → the positive verb + :polarity -: 达不到 → 达到-01 :polarity -; 无需上班 → 上班-01 :polarity -. 不同 / 有不同 / 略有不同 → 同-01 :ARG0 X :polarity - (zh-t0011 s4, s15 gold), not 不同-01.
- An organization name preceded by its full location chain is one name: 中华人民共和国湖南省衡阳县文物局 → government-organization :name (:op1 "中华" … :op6 "文物局"), not nested places. A generic word with a modifier is not a name: 北洋政府 → (政府 :mod (北洋)); 国民政府 → (国民政府).
- **Counted people/things with a big or vague number** (1760万人, 160万人, 4万多人, 数万人): write `have-quant-91 :ARG2 (x / 1760万) :unit (y / 人)` (the number as a concept node spelled as written), used in the argument slot: 需要-01 :ARG0 (have-quant-91 :ARG2 (1760万) :unit (人)). Never `person :quant 17600000`.
- **Aspectual verbs 开始/继续 + verb:** the gold varies. zh-t0017 hung them under the main verb (面临-01 :ARG1-of (开始-01)). zh-t0003 made them the head: 城市电视亦于同年秋季开始全国播放 → 开始-01 :ARG0 X :ARG1 (播放-01 :ARG0 X) :temporal … :mod (亦); 继续限于…广播 → 继续-01 :ARG1 (限于-02 …). Make 开始/继续 the head when its subject and time words attach to it.
- **Clauses in temporal sequence** (A, 然后 B; 联合起来，向…发起进攻) → root `consecutive` :op1 A :op2 B. In a narrative list of dated acts joined by 随后/遂/并/再 (zh-t0003 s12, s24), the gold used a plain `and` and kept 随后 as :temporal (随后) and 遂 as :mod (遂).
- **Event nouns and adverbs with rolesets:** 政变 → 政变-01 (:aspect performance) in every mention; 2021年至今 → 至今-01 :op1 (date-entity :year 2021); 冲突/内乱 escalating → 升级-02; 大幅 → :extent (大幅); 拥有 (possession) → have-91; 高 → 高-02 (never 高-01), with 可能/要 kept as :mod words.
- Money ALWAYS → monetary-quantity, never a currency node with :quant: 925万加元 → (monetary-quantity :quant 9250000 :unit (加元)); 380万元 → :quant 3800000 (zh-t0016 kept 一亿五千万港元 as :quant "一亿五千万" inside monetary-quantity). 斥资X收购Y → 斥资-01 :ARG1 (收购-01 …) :ARG2 (monetary-quantity). Never write (万 :quant 925), (925万) or (港元 :quant …) for money.
- **Light verb 进行 + event noun:** drop 进行 and use the event noun's verb: 两台随后进行改组 → 改组-01 :ARG0 (台 :quant 2) :temporal (随后); 再度进行改革 → 改革-01 :ARG1 X :mod (再度).
- **A coordinated modifier with one shared head:** write `and` over one copy of the head per modifier. 韩语及越南语节目时段 → (and :op1 (时段 :mod 节目 :medium 韩语) :op2 (时段 :mod 节目 :medium 越南语)); 中国大陆和台湾电视台 → (and :op1 (电视台 :place 中国大陆) :op2 (电视台 :place 台湾)); A和B的新闻节目 → (and :op1 (节目 :possessor A) :op2 (节目 :possessor B)).
- A noun that names an earlier event (申请于2001年获批, 计划因此告吹, 此限制于1992年取消) is a plain noun node (申请, 计划, 限制) with no -01 and no aspect. Link it to the event with :same-event.
- Events that are planned, applied for or refused but not carried out (the ARG1 of 计划/申请/无意: 售, 创办, 转型, 加入, 放弃) take :aspect process, not performance.
- 获 + agent + verb + thing (获CRTC发放牌照) → 获-01 :ARG0 recipient :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 CRTC)); never 获 as :mod. 启播: the station is ARG0 of 启 → (启-02 :ARG0 台 :ARG1 (播-01)), not 播-01 :ARG0 台.
- 有 + verb + object (亦有自制电视节目) → the verb itself (自制-01), not have-91. 除了A外，B → subtract-91 :ARG1 B :ARG2 A as root.
- 介乎 X 和 Y → 介乎-01 :ARG0 thing :ARG1 (range :op1 (date-entity …) :op2 (date-entity …)); not between, not and.
- More Chinese PropBank frames with ARG0 = the thing itself: 位于-01 (ARG0 thing, ARG1 location; never ARG1/ARG2), 邻近-01 (ARG0 thing, ARG1 what it is near), 隔-01 (ARG0 thing separated, ARG1 separator: 一河之隔的深圳 → city :ARG0-of (隔-01 :ARG1 (河 :quant 1))), 推移-01 (ARG0 时间), 震荡-01 (ARG0 thing). 排洪-01, 入学-01 and 推移-01 exist: never -00.
- 于是 / 然后 joining a decision or statement and a later act → `consecutive` :op1 :op2 (zh-t0012 s3), not have-reason-91.
- 根据X的报道, Y → Y stays the root, with :source (报道 :source X). Do not make 报道-01 the root.
- 录得X，创下…最高/新高 → no 创下 node and no `and`: X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最/新) :range (以来 :op1 (纪录 …))), all under 录得-01.
- 首次 → :ord (ordinal-entity :value 1 :unit (次)), not :mod 首次. 在暴雨中 / 在X中 for a weather event → :temporal (暴雨), not :place or :cause.
- Event nouns that are the object of 出现/遭遇/发生 (水浸 → 浸-01, 山泥倾泻 → 倾泻-01) take :aspect process.
- A sentence opened by 如 / 例如 that gives an example of the previous sentence → root (have-example-91 :ARG1 (implicit-predicate) :ARG2 <the event>), not :mod 如.

## Edits so far (most recent last)

- applied modify: zh-t0003 s3 and s5: both runs wrote :mod 可; the gold had none
- applied add: zh-t0003 s27: run 1 used have-91 with :subtraction
- applied modify: zh-t0003 s7 and s30: the gold used include-91 with 等 and 包括-01; the runs used :example
- applied add: zh-t0003 s31 gold
- applied modify: zh-t0003 s12 and s24 gold used and; run 1 used consecutive
- applied modify: zh-t0003 gold chains events inside each sentence with :overlap and uses (date :overlap event); both runs gave only DCT links
- applied modify: zh-t0003 gold used (date :overlap event) throughout
- applied add: runs used ARG1/ARG2 for 位于/邻近/隔 and -00 for words with entries in zh-t0011/12/16
- applied modify: zh-t0011 s15, s23, s25 gold used and-contrast; runs used and
- applied add: run 2 used have-reason-91 for 于是
- applied add: zh-t0011 s23: both runs made 报道-01 the root
- applied add: zh-t0016 s7 and s9: both runs added 创下-01 with an and
- applied modify: runs wrote :mod 会/可能/似乎 in zh-t0011 s4, s16, s19 and zh-t0016 s11
- applied add: zh-t0016 s6, s15 gold
- applied add: zh-t0016 s1, s8: gold used process, runs used performance
- applied modify: zh-t0011 and zh-t0012 gold link every mention to the first one; runs chained
- applied modify: zh-t0016 gold used :contained for dates and chained every sentence; runs gave only DCT links
- applied modify: zh-t0016 s15: both runs wrote 港元 :quant without monetary-quantity
- applied add: zh-t0011 s20 gold; both runs wrote :mod 如
- applied modify: zh-t0011 gold used 同 :polarity - twice; runs used 不同-01

The practice material is given to you in 3 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 5 (zh-t0017)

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
            :temporal (s1z / 至今-01
                :op1 (s1d / date-entity :year 2021))
            :place (s1k / country
                :name (s1n / name :op1 "缅甸")))
        :ARG2 (s1b / and
            :op1 (s1r / war
                :name (s1n2 / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
            :op2 (s1r2 / war
                :name (s1n3 / name :op1 "人民" :op2 "保卫战")))
        :mod (s1y / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant (s1q / 一)
            :unit (s1u / 场)
            :ARG0-of (s1l / 持续-01
                :aspect state)
            :ARG0-of (s1p / 伴随-01
                :ARG1 (s1e / 内乱
                    :mod (s1m / 长期)
                    :place (s1k2 / country
                        :name (s1n4 / name :op1 "缅甸")))
                :aspect state))
        :aspect state)
    :op3 (s1h / have-cause-91
        :ARG1 (s1s / 升级-02
            :ARG1 s1e
            :extent (s1x / 大幅)
            :aspect performance)
        :ARG2 (s1b2 / and
            :op1 (s1g / 政变-01
                :mod (s1j / 军事)
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1z2 / 镇压-01
                :mod (s1v / 随后)
                :manner (s1f / 暴力)
                :ARG1 (s1o / 活动
                    :mod (s1t / 抗议-01
                        :ARG1 (s1g2 / 政变-01
                            :mod (s1fa / 反)
                            :aspect performance)
                        :aspect performance))
                :aspect performance))))

# ::snt 2
# sentence level graph:
(s2b / 不战而降-01
    :ARG0 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :example (s2j / 将军
            :quant (s2q2 / 六)
            :unit (s2u2 / 名)
            :part-of (s2m / military
                :name (s2n / name :op1 "缅甸" :op2 "国防军")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2r / 政权
                        :mod (s2t / 该))))))
    :temporal (s2e / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3g / 观察家
        :quant 1
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3a2 / and
            :op1 (s3q / 强大-01
                :ARG0 (s3j / 军队
                    :possessor (s3m / military
                        :name (s3n / name :op1 "缅军")))
                :mod (s3r / 仍然)
                :aspect state)
            :op2 (s3p / 精良-01
                :ARG0 (s3z / 装备
                    :possessor s3j)
                :aspect state))
        :op2 (s3h / have-91
            :ARG1 s3j
            :ARG2 (s3b / and
                :op1 (s3l / 盟友
                    :mod (s3w / 外部))
                :op2 (s3s / 资源
                    :mod (s3e / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4o / international-organization
        :name (s4n / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4q / 1760万)
                :unit (s4u / 人))
            :ARG1 (s4y / 援助-01
                :mod (s4r / 人道)
                :aspect state)
            :place (s4c / country
                :name (s4n2 / name :op1 "缅甸"))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4q2 / 160万)
                :unit (s4u2 / 人))
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4d / 摧毁-01
            :ARG1 (s4b / 建筑
                :quant (s4q3 / 55,000
                    :mod (s4z / 超过))
                :unit (s4u3 / 座)
                :mod (s4m / 民用))
            :aspect performance)
        :temporal (s4i / 以来
            :op1 (s4g / 政变-01
                :temporal (s4d2 / date-entity :year 2021 :month 2)
                :aspect performance)))
    :temporal (s4t / 截至
        :op1 (s4d3 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5o / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "UNOCHA"))
    :ARG1 (s5t / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5q / 4万
                :mod (s5d / 多))
            :unit (s5u / 人))
        :ARG1 (s5g / 邻国
            :example (s5a / and
                :op1 (s5c1 / country
                    :name (s5n1 / name :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n2 / name :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n3 / name :op1 "泰国"))))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6l / 联合-01
        :ARG0 (s6f / 反对派)
        :ARG1-of (s6k / 开始-01
            :aspect performance)
        :place (s6z / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :aspect performance)
    :op2 (s6a / 发起-01
        :ARG0 s6f
        :ARG1 (s6j / 进攻-01
            :ARG1 (s6m / 军政府)
            :aspect performance)
        :aspect performance)
    :temporal (s6t / 月
        :quant (s6q / 几个)
        :temporal (s6h / 后
            :op1 (s6p / 政变-01
                :aspect performance))))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7f / 反对派)
    :ARG1 (s7l / 领土
        :mod (s7b / but-91
            :op1 (s7d / 大片)
            :op2 (s7x / 稀少-01
                :ARG0 (s7r / 人口)
                :aspect state)))
    :temporal (s7t / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8d / 导致-01
    :ARG0 (s8x / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance)
    :ARG1 (s8q / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8n / 数万)
            :unit (s8u / 人))
        :aspect performance)
    :place (s8a / and
        :op1 (s8c / 村庄
            :quant (s8m / 许多))
        :op2 (s8t / 城镇))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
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
                :quant (s9q / 三分之一
                    :mod (s9o / 超过)))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9j / 之际
        :op1 (s9y / 周年
            :quant (s9q2 / 两)
            :mod (s9e / 政变-01
                :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-02
            :ARG0 (s10s / 数字
                :mod (s10r / 实际))
            :mod (s10k / 可能)
            :mod (s10y / 要)
            :extent (s10m / 多)
            :aspect state)
        :op2 (s10c / have-concession-91
            :ARG1 (s10x / 控制-01
                :ARG0 (s10j / military
                    :name (s10n / name :op1 "缅军"))
                :ARG1 (s10t2 / 镇区
                    :quant 72
                    :unit (s10u2 / 个)
                    :mod (s10v / 只有)
                    :part-of (s10t / 镇区
                        :quant 330
                        :unit (s10u / 个)))
                :mod (s10w / 仍)
                :aspect state)
            :ARG2 (s10b / 包括-01
                :ARG0 s10t2
                :ARG1 (s10p / 中心
                    :mod (s10q / 人口)
                    :mod (s10e / 主要)
                    :quant (s10f / 所有))
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / have-concession-91
    :ARG1 (s11k / 控制-01
        :ARG0 (s11m / military
            :name (s11n / name :op1 "缅军"))
        :ARG1 (s11l / 领土
            :quant (s11b / 不到-01
                :ARG0 (s11p / percentage-entity :value 40))
            :possessor (s11g / 该国
                :refer-number singular))
        :temporal (s11t / 截至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect performance)
    :ARG2 (s11j / 坚称-01
        :ARG0 s11m
        :ARG1 (s11k2 / 控制-01
            :ARG0 s11m
            :ARG1 (s11x / 乡镇
                :quant (s11q / 三分之二
                    :mod (s11y / 约))
                :part-of (s11x2 / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :possessor s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12b / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :quant (s12q / 大部分)
            :possessor (s12e / 该邦
                :refer-number singular))
        :aspect performance)
    :op2 (s12x / exist-91
        :ARG1 (s12c / and
            :op1 (s12z / 地区
                :mod (s12y / 城市))
            :op2 (s12l / 沿线
                :op1 (s12r / 边境
                    :mod (s12i / country-region
                        :name (s12n3 / name :op1 "印缅")))))
        :ARG2 (s12f / 分子
            :quant (s12k / 少数)
            :mod (s12g / 顽固))
        :mod (s12j / 仅)
        :aspect state)
    :temporal (s12t / date-entity
        :year 2023
        :mod (s12h / 下半年)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13m / 面临-01
        :ARG0 (s13j / military
            :name (s13n / name :op1 "缅军"))
        :ARG1 (s13p / 问题
            :mod (s13r / 人力))
        :ARG1-of (s13k / 开始-01
            :aspect performance)
        :aspect performance)
    :op2 (s13b / 普遍-01
        :ARG0 (s13c / 情况
            :mod (s13d / and
                :op1 (s13e / 开小差-00
                    :aspect state)
                :op2 (s13f / 低落-01
                    :ARG0 (s13s / 士气)
                    :aspect state)))
        :degree (s13g / 极为)
        :aspect state)
    :op3 (s13h / 发动-01
        :ARG0 (s13u / and
            :op1 (s13v / military
                :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13o2 / organization
                        :name (s13n3 / name :op1 "PDF"))))
            :op2 (s13w / military
                :name (s13n4 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13x / 攻势
            :mod (s13y / 叛军)
            :mod (s13z / 大规模)
            :place (s13q / 西部
                :part-of (s13g2 / 该国
                    :refer-number singular))
            :ARG1-of (s13t / identity-91
                :ARG2 (s13o / war
                    :name (s13n5 / name :op1 "1027" :op2 "行动"))))
        :mod (s13ce / 恰逢)
        :aspect performance)
    :op4 (s13l / 占领-01
        :ARG0 s13o
        :ARG1 (s13bb / and
            :op1 (s13c1 / 基地
                :quant 80
                :unit (s13u1 / 个))
            :op2 (s13c2 / 阵地
                :quant 220
                :unit (s13u2 / 个)
                :mod (s13m2 / 军政府))
            :op3 (s13c3 / 城镇
                :quant (s13q3 / 几个)))
        :mod (s13su / 成功)
        :temporal (s13bf / 之前
            :op1 (s13dt / date-entity :year 2023 :month 11 :day 28))
        :aspect performance)
    :temporal (s13d1 / date-entity :year 2023 :month 10))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG1 (s14b / 反攻
        :quant (s14q / 一系列)
        :example (s14a / and
            :op1 (s14w / war
                :name (s14n / name :op1 "1111" :op2 "行动")
                :ARG0-of (s14k / 围困-01
                    :ARG1 (s14s / 首府
                        :mod (s14z / 州)
                        :ARG1-of (s14i / identity-91
                            :ARG2 (s14c / city
                                :name (s14n2 / name :op1 "垒固"))))
                    :aspect performance))
            :op2 (s14e / 爆发-01
                :ARG0 (s14u / 部队
                    :mod (s14y / 反)
                    :mod (s14j / 军政府))
                :ARG1 (s14x / 冲突)
                :place (s14p / and
                    :op1 (s14r / state
                        :name (s14n3 / name :op1 "若开" :op2 "邦"))
                    :op2 (s14r2 / 北部
                        :part-of (s14r3 / state
                            :name (s14n4 / name :op1 "钦" :op2 "邦"))))
                :mod (s14g / 重新)
                :aspect performance)))
    :temporal (s14d / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15f / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15y / 反)
            :mod (s15j / 军政府))
        :ARG1 (s15t / 城镇
            :mod (s15x / 县级)
            :place (s15d / local-region
                :name (s15n / name :op1 "实皆" :op2 "地区"))
            :ARG1-of (s15i / identity-91
                :ARG2 (s15c / city
                    :name (s15n2 / name :op1 "高林")))
            :ARG1-of (s15r / 收复-01
                :ARG0 (s15b / 部队
                    :mod (s15k / 军政府))
                :mod (s15h / 后)
                :aspect performance))
        :cause (s15g / 攻势
            :ARG0-of (s15q / 起自-00
                :ARG1 (s15o / war
                    :name (s15n3 / name :op1 "1027" :op2 "行动"))))
        :temporal (s15e / date-entity
            :year 2023
            :month 11
            :mod (s15z / 上旬))
        :aspect performance)
    :op2 (s15l / 占领-01
        :ARG0 s15w
        :ARG1 (s15s / 首府
            :possessor (s15m / local-region
                :name (s15n4 / name :op1 "果敢" :op2 "自治区"))
            :ARG1-of (s15i2 / identity-91
                :ARG2 (s15c2 / city
                    :name (s15n5 / name :op1 "老街"))))
        :temporal (s15e2 / date-entity
            :year 2024
            :month 1
            :mod (s15z2 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16j / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16k / 继续-01
            :aspect performance)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :ARG0 s16w
                :place (s16b / 北部
                    :part-of (s16s / state
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect process)
    :op2 (s16l / 落入-01
        :ARG1 (s16d / 地区
            :example (s16c / city
                :name (s16n3 / name :op1 "谬杭")))
        :ARG2 (s16o / 手
            :possessor (s16p / 部队
                :mod (s16m / military
                    :name (s16n4 / name :op1 "若开军"))))
        :temporal (s16e / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1g)
               (document-creation-time :before s1g2)
               (document-creation-time :before s1z2)
               (document-creation-time :before s1s)
               (document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1l)
               (document-creation-time :overlap s1p)
               (document-creation-time :overlap s1t)
               (s1g :before s1z2)
               (s1z2 :before s1s)
               (document-creation-time :before s2b)
               (s2d :contained s2b)
               (document-creation-time :before s3x)
               (document-creation-time :overlap s3q)
               (document-creation-time :overlap s3p)
               (document-creation-time :overlap s3h)
               (document-creation-time :before s4e)
               (document-creation-time :overlap s4x)
               (document-creation-time :overlap s4l)
               (document-creation-time :before s4d)
               (document-creation-time :before s4g)
               (s4g :before s4d)
               (document-creation-time :before s5b)
               (document-creation-time :before s5t)
               (document-creation-time :before s6p)
               (document-creation-time :before s6l)
               (document-creation-time :before s6k)
               (document-creation-time :before s6a)
               (document-creation-time :before s6j)
               (s6p :before s6l)
               (s6l :before s6a)
               (document-creation-time :before s7k)
               (document-creation-time :overlap s7x)
               (s7y :contained s7k)
               (document-creation-time :before s8d)
               (document-creation-time :before s8x)
               (document-creation-time :before s8q)
               (document-creation-time :before s9a)
               (document-creation-time :before s9l)
               (document-creation-time :overlap s9k)
               (document-creation-time :before s9e)
               (s9d :contained s9a)
               (document-creation-time :before s10z)
               (document-creation-time :overlap s10h)
               (document-creation-time :overlap s10x)
               (document-creation-time :overlap s10b)
               (document-creation-time :before s11k)
               (document-creation-time :before s11j)
               (document-creation-time :overlap s11k2)
               (s11d :contained s11k)
               (document-creation-time :before s12o)
               (document-creation-time :overlap s12x)
               (s12t :contained s12o)
               (document-creation-time :before s13m)
               (document-creation-time :before s13k)
               (document-creation-time :overlap s13b)
               (document-creation-time :overlap s13e)
               (document-creation-time :overlap s13f)
               (document-creation-time :before s13h)
               (document-creation-time :before s13l)
               (s13d1 :contained s13m)
               (s13h :before s13l)
               (document-creation-time :before s14f)
               (document-creation-time :before s14k)
               (document-creation-time :before s14e)
               (s14d1 :contained s14f)
               (document-creation-time :before s15f)
               (document-creation-time :before s15r)
               (document-creation-time :before s15l)
               (s15e :contained s15f)
               (s15e2 :contained s15l)
               (s15f :before s15r)
               (s15f :before s15l)
               (document-creation-time :before s16j)
               (document-creation-time :before s16k)
               (document-creation-time :before s16t)
               (document-creation-time :before s16l)
               (s16t :before s16j)
               (s16e :contained s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1l)
            (author :full-affirmative s1p)
            (author :full-affirmative s1s)
            (author :full-affirmative s1g)
            (author :full-affirmative s1z2)
            (author :full-affirmative s1t)
            (author :full-affirmative s1g2)
            (author :full-affirmative s2b)
            (author :full-affirmative s3x)
            (author :full-affirmative s3q)
            (author :full-affirmative s3p)
            (author :full-affirmative s3h)
            (author :full-affirmative s4e)
            (author :full-affirmative s4x)
            (author :full-affirmative s4y)
            (author :full-affirmative s4l)
            (author :full-affirmative s4d)
            (author :full-affirmative s4g)
            (author :full-affirmative s5b)
            (author :full-affirmative s5t)
            (author :full-affirmative s6l)
            (author :full-affirmative s6k)
            (author :full-affirmative s6a)
            (author :full-affirmative s6j)
            (author :full-affirmative s6p)
            (author :full-affirmative s7k)
            (author :full-affirmative s7x)
            (author :full-affirmative s8d)
            (author :full-affirmative s8x)
            (author :full-affirmative s8q)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s9e)
            (author :full-affirmative s10z)
            (author :full-affirmative s10h)
            (author :full-affirmative s10x)
            (author :full-affirmative s10b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k2)
            (author :full-affirmative s12o)
            (author :full-affirmative s12x)
            (author :full-affirmative s13m)
            (author :full-affirmative s13k)
            (author :full-affirmative s13b)
            (author :full-affirmative s13e)
            (author :full-affirmative s13f)
            (author :full-affirmative s13h)
            (author :full-affirmative s13l)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14e)
            (author :full-affirmative s15f)
            (author :full-affirmative s15r)
            (author :full-affirmative s15l)
            (author :full-affirmative s16j)
            (author :full-affirmative s16k)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1w :same-entity s1w2)
            (s1g :same-event s4g)
            (s4g :same-event s6p)
            (s6p :same-event s9e)
            (s1e :same-entity s2b)
            (s3m :same-entity s10j)
            (s10j :same-entity s11m)
            (s11m :same-entity s13j)
            (s4o :same-entity s5o)
            (s6f :same-entity s7f)
            (s6m :same-entity s8j)
            (s13o :same-entity s14w)
            (s13o :same-entity s15o)
            (s15o :same-entity s16w)
            (s8j :same-entity s13m2)
            (s13m2 :same-entity s14j)
            (s14j :same-entity s15j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :place (s1m / country
                :name (s1n / name :op1 "缅甸"))
            :temporal (s1j / 至今-01
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1a2 / and
            :op1 (s1g / 革命
                :mod (s1h / 春季)
                :place s1m)
            :op2 (s1b / 保卫战
                :mod (s1r / 人民)))
        :mod (s1y2 / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant (s1q / 一)
            :unit (s1u / 场)
            :ARG1-of (s1p / 持续-01
                :aspect state)
            :ARG0-of (s1x / 伴随-01
                :ARG1 (s1l / 内乱
                    :place s1m
                    :mod (s1e / 长期))
                :aspect state))
        :aspect state)
    :op3 (s1v / have-cause-91
        :ARG1 (s1s / 升级-02
            :ARG1 s1l
            :extent (s1ex / 大幅)
            :aspect performance)
        :ARG2 (s1a3 / and
            :op1 (s1z / 政变-01
                :mod (s1k / 军事)
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1y / 镇压-01
                :ARG1 (s1h2 / 活动
                    :mod (s1ka / 抗议)
                    :mod (s1f / 反
                        :op1 s1z))
                :manner (s1bl / 暴力)
                :mod (s1sw / 随后)
                :aspect performance))))

# ::snt 2
# sentence level graph:
(s2s / 不战而降-01
    :ARG0 (s2o / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :example (s2g / 将军
            :quant (s2q2 / 六)
            :unit (s2u2 / 名)
            :part-of (s2m / military
                :name (s2n / name :op1 "缅甸" :op2 "国防军")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2r / 政权
                        :mod (s2t / 该))))))
    :temporal (s2c / 截至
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
        :op2 (s3g / 精良-01
            :ARG0 (s3e / 装备
                :possessor s3j)
            :aspect state)
        :op3 (s3h / 拥有-01
            :ARG0 s3j
            :ARG1 (s3b / and
                :op1 (s3al / 盟友
                    :mod (s3x / 外部))
                :op2 (s3z / 资源
                    :mod (s3y / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4d / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4q / 1760万)
                :unit (s4p / 人))
            :ARG1 (s4y / 援助
                :mod (s4r / 人道))
            :place (s4m / country
                :name (s4n2 / name :op1 "缅甸"))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4q2 / 160万)
                :unit (s4p2 / 人))
            :place (s4i / 境内)
            :aspect state)
        :op3 (s4x / 摧毁-01
            :ARG1 (s4b / 建筑
                :mod (s4k / 民用)
                :quant (s4q3 / 55000
                    :mod (s4o / 超过))
                :unit (s4t / 座))
            :aspect performance)
        :temporal (s4v / 以来
            :op1 (s4z / 政变-01
                :temporal (s4d2 / date-entity :year 2021 :month 2)
                :aspect performance)))
    :temporal (s4c / 截至
        :op1 (s4d3 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调厅" :op5 "UNOCHA"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5q / 4万多)
            :unit (s5p / 人))
        :ARG1 (s5g / 邻国
            :example (s5a / and
                :op1 (s5c1 / country
                    :name (s5n1 / name :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name :op1 "泰国"))))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6u / 联合-01
        :ARG0 (s6f / 反对派)
        :ARG1-of (s6k / 开始-01
            :aspect performance)
        :place (s6z / 周围
            :op1 (s6g / government-organization
                :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :temporal (s6m / 月
            :quant (s6q / 几个)
            :temporal (s6h / 后
                :op1 (s6b / 政变-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s6i / 发起-01
        :ARG0 s6f
        :ARG1 (s6j / 进攻-01
            :ARG0 s6f
            :ARG1 (s6a / 军政府))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7f / 反对派)
    :ARG1 (s7l / 领土
        :mod (s7b / but-91
            :op1 (s7d / 大片)
            :op2 (s7x / 稀少-01
                :ARG0 (s7p / 人口)
                :aspect state)))
    :temporal (s7t / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8d / 导致-01
    :ARG1 (s8a / 袭击-01
        :ARG0 (s8g / 军政府)
        :aspect performance)
    :ARG2 (s8e / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8q / 数万)
            :unit (s8p / 人))
        :aspect performance)
    :place (s8c / and
        :op1 (s8v / 村庄
            :quant (s8m / 许多))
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
                :quant (s9q / 三分之一
                    :mod (s9u / 超过)))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9h / 之际
        :op1 (s9y / 周年
            :quant (s9x / 两)
            :possessor (s9b / 政变-01
                :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10c / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10i / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-02
            :ARG0 (s10n / 数字
                :mod (s10s / 实际))
            :mod (s10k / 可能)
            :mod (s10y / 要)
            :extent (s10m / 多)
            :aspect state)
        :op2 (s10v / have-concession-91
            :ARG1 (s10r / 控制-01
                :ARG0 (s10j / military
                    :name (s10n2 / name :op1 "缅军"))
                :ARG1 (s10t / 镇区
                    :quant 72
                    :unit (s10u / 个)
                    :mod (s10z / 只)
                    :part-of (s10t2 / 镇区
                        :quant 330
                        :unit (s10u2 / 个)))
                :mod (s10b / 仍)
                :aspect state)
            :ARG2 (s10e / 包括-01
                :ARG0 s10t
                :ARG1 (s10x / 中心
                    :mod (s10p / 人口)
                    :mod (s10q / 主要)
                    :quant (s10w / 所有))
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11v / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11m / military
            :name (s11n / name :op1 "缅军"))
        :ARG1 (s11l / 领土
            :possessor (s11g / 该国
                :refer-number singular)
            :quant (s11q / 不到-01
                :ARG0 (s11p / percentage-entity :value 40)))
        :temporal (s11s / 截至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect performance)
    :ARG2 (s11k / 坚称-01
        :ARG0 s11m
        :ARG1 (s11e / 控制-01
            :ARG0 s11m
            :ARG1 (s11x / 三分之二
                :mod (s11y / 约)
                :part-of (s11t / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :possessor s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12b / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12r / 地区
            :quant (s12q / 大部分)
            :possessor (s12h / 该邦
                :refer-number singular))
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12c / and
            :op1 (s12u / 地区
                :mod (s12ci / 城市))
            :op2 (s12y / 沿线
                :mod (s12w / 边境
                    :mod (s12z / country-region
                        :name (s12n3 / name :op1 "印缅")))))
        :ARG2 (s12f / 分子
            :quant (s12s / 少数)
            :mod (s12k / 顽固))
        :mod (s12j / 仅)
        :aspect state)
    :temporal (s12d / date-entity :year 2023)
    :temporal (s12x / 下半年))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13f / 面临-01
        :ARG0 (s13m / military
            :name (s13n / name :op1 "缅军"))
        :ARG1 (s13p / 问题
            :mod (s13l / 人力))
        :ARG1-of (s13k / 开始-01
            :aspect performance)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13g / 普遍-01
        :ARG0 (s13q / 情况
            :mod (s13o / and
                :op1 (s13x / 开小差-01
                    :aspect activity)
                :op2 (s13y / 低落-01
                    :ARG0 (s13s / 士气)
                    :aspect state)))
        :degree (s13z / 极为)
        :aspect state)
    :op3 (s13h / 发动-01
        :ARG0 (s13b / and
            :op1 (s13c / military
                :name (s13n2 / name :op1 "人民" :op2 "防卫军" :op3 "PDF"))
            :op2 (s13e / military
                :name (s13n3 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13j / 攻势
            :mod (s13r / 叛军)
            :mod (s13u / 大规模)
            :ARG1-of (s13i / identity-91
                :ARG2 (s13w / war
                    :name (s13n4 / name :op1 "1027" :op2 "行动")))
            :place (s13v / 西部
                :part-of (s13t / 该国
                    :refer-number singular)))
        :aspect performance)
    :op4 (s13o2 / 占领-01
        :ARG0 s13w
        :ARG1 (s13aa / and
            :op1 (s13b1 / 基地
                :quant 80
                :unit (s13u1 / 个))
            :op2 (s13z1 / 阵地
                :mod (s13g1 / 军政府)
                :quant 220
                :unit (s13u2 / 个))
            :op3 (s13c1 / 城镇
                :quant (s13q1 / 几个)))
        :mod (s13s1 / 成功)
        :temporal (s13p1 / 之前
            :op1 (s13d1 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG0 (s14c / 反攻
        :quant (s14q / 一)
        :unit (s14u / 系列)
        :example (s14a / and
            :op1 (s14w / war
                :name (s14n / name :op1 "1111" :op2 "行动")
                :ARG0-of (s14g / 围困-01
                    :ARG1 (s14l / city
                        :name (s14n2 / name :op1 "垒固")
                        :ARG1-of (s14i / identity-91
                            :ARG2 (s14h / 首府
                                :mod (s14z / 州))))
                    :aspect performance))
            :op2 (s14e / 爆发-01
                :ARG1 (s14k / 冲突
                    :actor (s14b / 部队
                        :mod (s14x / 反
                            :op1 (s14j / 军政府))))
                :mod (s14r / 重新)
                :place (s14p / and
                    :op1 (s14s / state
                        :name (s14n3 / name :op1 "若开" :op2 "邦"))
                    :op2 (s14n4 / 北部
                        :part-of (s14t / state
                            :name (s14n5 / name :op1 "钦" :op2 "邦"))))
                :aspect performance)))
    :temporal (s14d / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15c / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15f / 反
                :op1 (s15j / 军政府)))
        :ARG1 (s15g / city
            :name (s15n1 / name :op1 "高林")
            :ARG1-of (s15i / identity-91
                :ARG2 (s15t / 城镇
                    :mod (s15k / 县级)
                    :place (s15r / local-region
                        :name (s15n2 / name :op1 "实皆" :op2 "地区"))))
            :ARG1-of (s15v / 收复-01
                :ARG0 (s15b / 部队
                    :mod s15j)
                :mod (s15h / 后)
                :aspect performance))
        :cause (s15x / 攻势
            :source (s15y / war
                :name (s15n3 / name :op1 "1027" :op2 "行动")))
        :temporal (s15d / date-entity :year 2023 :month 11)
        :temporal (s15e / 上旬)
        :aspect performance)
    :op2 (s15o / 占领-01
        :ARG0 s15w
        :ARG1 (s15l / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15n / identity-91
                :ARG2 (s15s / 首府
                    :part-of (s15z / country-region
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15d2 / date-entity :year 2024 :month 1)
        :temporal (s15e2 / 上旬)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16j / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16k / 继续-01
            :aspect performance)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16b / 北部
                    :part-of (s16s / state
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect process)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16m / city
                :name (s16n3 / name :op1 "谬杭")))
        :ARG1 (s16e / 手
            :possessor (s16u / 部队
                :mod (s16r / military
                    :name (s16n4 / name :op1 "若开军"))))
        :temporal (s16x / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1x)
               (document-creation-time :overlap s1p)
               (document-creation-time :before s1s)
               (document-creation-time :before s1z)
               (document-creation-time :before s1y)
               (s1z :before s1y)
               (document-creation-time :before s2s)
               (s2d :contained s2s)
               (document-creation-time :before s3w)
               (document-creation-time :overlap s3q)
               (document-creation-time :overlap s3g)
               (document-creation-time :overlap s3h)
               (document-creation-time :before s4e)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4l)
               (document-creation-time :before s4x)
               (document-creation-time :before s4z)
               (s4d3 :contained s4e)
               (document-creation-time :before s5b)
               (document-creation-time :before s5f)
               (document-creation-time :before s6u)
               (document-creation-time :before s6i)
               (document-creation-time :before s6b)
               (s6b :before s6u)
               (s6u :before s6i)
               (document-creation-time :before s7c)
               (document-creation-time :overlap s7x)
               (s7y :contained s7c)
               (document-creation-time :before s8d)
               (document-creation-time :before s8a)
               (document-creation-time :before s8e)
               (document-creation-time :before s9c)
               (document-creation-time :before s9l)
               (document-creation-time :before s9b)
               (document-creation-time :overlap s9k)
               (s9d :contained s9c)
               (document-creation-time :before s10c)
               (document-creation-time :overlap s10h)
               (document-creation-time :overlap s10r)
               (document-creation-time :overlap s10e)
               (document-creation-time :before s11c)
               (document-creation-time :before s11k)
               (document-creation-time :overlap s11e)
               (s11d :contained s11c)
               (document-creation-time :before s12o)
               (document-creation-time :overlap s12e)
               (document-creation-time :before s13f)
               (document-creation-time :overlap s13g)
               (document-creation-time :before s13x)
               (document-creation-time :before s13y)
               (document-creation-time :before s13h)
               (document-creation-time :before s13o2)
               (s13d :contained s13f)
               (document-creation-time :before s14f)
               (document-creation-time :before s14g)
               (document-creation-time :before s14e)
               (document-creation-time :before s15c)
               (document-creation-time :before s15v)
               (document-creation-time :before s15o)
               (s15c :before s15v)
               (s15c :before s15o)
               (document-creation-time :before s16j)
               (document-creation-time :before s16t)
               (document-creation-time :before s16l)
               (s16t :before s16j))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1x)
            (author :full-affirmative s1p)
            (author :full-affirmative s1s)
            (author :full-affirmative s1z)
            (author :full-affirmative s1y)
            (author :full-affirmative s2s)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3g)
            (author :full-affirmative s3h)
            (author :full-affirmative s4e)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4x)
            (author :full-affirmative s4z)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s6u)
            (author :full-affirmative s6k)
            (author :full-affirmative s6i)
            (author :full-affirmative s6j)
            (author :full-affirmative s6b)
            (author :full-affirmative s7c)
            (author :full-affirmative s7x)
            (author :full-affirmative s8d)
            (author :full-affirmative s8a)
            (author :full-affirmative s8e)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s9b)
            (author :full-affirmative s10c)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10r)
            (author :full-affirmative s10e)
            (author :full-affirmative s11c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11e)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s13f)
            (author :full-affirmative s13k)
            (author :full-affirmative s13g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13y)
            (author :full-affirmative s13h)
            (author :full-affirmative s13o2)
            (author :full-affirmative s14f)
            (author :full-affirmative s14g)
            (author :full-affirmative s14e)
            (author :full-affirmative s15c)
            (author :full-affirmative s15v)
            (author :full-affirmative s15o)
            (author :full-affirmative s16j)
            (author :full-affirmative s16k)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1m :same-entity s4m)
            (s1z :same-event s4z)
            (s4z :same-event s6b)
            (s6b :same-event s9b)
            (s3m :same-entity s10j)
            (s10j :same-entity s11m)
            (s11m :same-entity s13m)
            (s6f :same-entity s7f)
            (s6a :same-entity s8g)
            (s8g :same-entity s14j)
            (s14j :same-entity s15j)
            (s11g :same-entity s13t)
            (s13w :same-entity s15y)
            (s15y :same-entity s16w)))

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
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 持续-01 :aspect activity; 内战 :quant 1; 伴随-01 :ARG1 内战; 伴随-01 :ARG0 内乱; 伴随-01 :aspect activity ... (9 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :temporal 至今-01; 内战 :place country; and :op1 war; name :op2 "春季"; name :op3 "革命"; and :op2 war; war; war :name name; name :op1 "人民"; name :op2 "保卫战"; and :op2 identity-91; identity-91 :ARG1 内战 ... (22 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; 将军 :quant 6; and :mod 包括 ... (1 more)
  you have, the gold does not: 不战而降-01 :ARG0 士兵; 士兵 :example 将军; 将军 :quant 六; 六; military :part 将军; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 军队 :part military; 装备 :ARG0 精良-01; and :mod 仍然; have-91 :ARG0 军队; have-91 :ARG1 and
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; 精良-01 :ARG0 装备; 装备 :possessor 军队; have-91 :ARG1 军队; have-91 :ARG2 and
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 建筑 :quant 55000; 55000; 55000 :mod 超过; 估计-01 :temporal 自; 自; 自 :time date-entity; 政变-01 :temporal 自; 截至 :time date-entity; 估计-01 :place country
  you have, the gold does not: 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect state; 需要-01 :place country; 建筑 :quant 55,000; 55,000; 55,000 :mod 超过; and :temporal 以来; 以来; 以来 :op1 政变-01; 政变-01 :temporal date-entity; 政变-01 :aspect performance; 截至 :op1 date-entity
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: name :op6 "UNOCHA"; have-quant-91 :ARG2 4万; 4万; 4万 :mod 多; 多; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: 联合-01 :place government-organization; government-organization :mod 周围; 联合-01 :aspect activity; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里; 里; temporal-quantity :quant 几; 几; temporal-quantity :unit 个月; 个月
  you have, the gold does not: 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :aspect performance; consecutive :temporal 月; 月; 月 :quant 几个; 几个; 月 :temporal 后; 政变-01 :aspect performance
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 人口 :ARG0 稀少-01
  you have, the gold does not: 稀少-01 :ARG0 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and :quant 许多; 导致-01 :ARG2 驱逐-01
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 驱逐-01; 导致-01 :place and; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 两 ... (3 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 控制-01 :concession 包括-01; 包括-01 :ARG1 镇区; 镇区 :quant 这些; 这些 ... (2 more)
  you have, the gold does not: 高-02 :ARG0 数字; 高-02 :extent 多; 多; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个 ... (5 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 该国 :possessor 领土; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02; 控制-02; 控制-02 :ARG1 乡镇; 三分之二 :ratio-of 330; 控制-02 :aspect activity ... (1 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 该国; 坚称-01 :ARG0 military; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 military; 控制-01 :ARG1 乡镇; 三分之二 :mod 约; 约; 乡镇 :part 乡镇 ... (4 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 占领-01 :temporal 下半年; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; 地区 :possessor 该邦; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :op1 边境; 边境 :mod country-region; name; exist-91 :ARG2 分子; and :temporal date-entity ... (3 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; 面临-01 :temporal date-entity; 面临-01 :aspect state; 情况 :ARG0 普遍-01; and :temporal 恰逢; 恰逢 :op1 发动-01; name :op3 "PDF"; 发动-01 :aspect activity; 发动-01 :place 该国; 西部 :part 该国; and :op2 占领-01; and; 军政府 :possessor 阵地; 城镇 :unit 个 ... (9 more)
  you have, the gold does not: 面临-01 :aspect performance; 普遍-01 :ARG0 情况; 开小差-00 :aspect state; 低落-01 :aspect state; and :op3 发动-01; identity-91 :ARG1 military; identity-91 :ARG2 organization; organization; organization :name name; name :op1 "PDF"; 攻势 :place 西部; 该国 :part 西部; identity-91; name ... (9 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :mod 首府; city :part state; name; name :op1 "围困"; name :op2 "州" ... (8 more)
  you have, the gold does not: 反攻 :example and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 首府; 首府 :mod 州; 州; identity-91 :ARG1 首府; identity-91; identity-91 :ARG2 city; 围困-01 :aspect performance; 部队 :mod 反; 反; 部队 :mod 军政府; 军政府 ... (13 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; military :possessor 部队; military ... (15 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 反; 武装 :mod 军政府; 军政府; 城镇 :mod 县级; 城镇 :place local-region; local-region; local-region :name name; name :op1 "实皆"; name :op2 "地区"; identity-91 :ARG1 城镇; identity-91 ... (25 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01 :aspect activity; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 落入-01 :ARG0 地区; 地区 :example county; county; county :name name; 落入-01 :ARG1 military; name :op1 "若开"; name :op2 "军部队" ... (1 more)
  you have, the gold does not: and; and :op1 进行-01; 继续-01 :aspect performance; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 进行-01 :aspect process; and :op2 落入-01; 落入-01 :ARG1 地区; 地区 :example city; city ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (开始-01(s6) :before 政变-01(s9)); (author :neutral-affirmative 高-02(s10)); (author :full-affirmative 控制-02(s11)); (country(s4) :same-entity 截至(s11)); (country(s4) :same-entity 该国(s11)); (person(s11) :subset-of 自己(s11)); (document-creation-time :before 地区(s12)); (author :full-affirmative 地区(s12)); (document-creation-time :before 普遍-01(s13)); (date-entity(s13) :after 占领-01(s13)); (夺取-01(s15) :after 占领-01(s15)); (占领-01(s15) :after 落入-01(s16))
  you have, the gold does not: (document-creation-time :before 政变-01(s1)); (document-creation-time :before 镇压-01(s1)); (document-creation-time :before 升级-02(s1)); (document-creation-time :overlap 称为-01(s1)); (document-creation-time :overlap 持续-01(s1)); (document-creation-time :overlap 伴随-01(s1)); (document-creation-time :overlap 抗议-01(s1)); (政变-01(s1) :before 镇压-01(s1)); (镇压-01(s1) :before 升级-02(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 抗议-01(s1)); (author :full-affirmative 政变-01(s1)); (内战(s1) :same-entity 内战(s1)); (document-creation-time :before 不战而降-01(s2)); (date-entity(s2) :contained 不战而降-01(s2)); (内乱(s1) :same-entity 不战而降-01(s2)); (document-creation-time :overlap have-91(s3)); (author :full-affirmative have-91(s3)); (document-creation-time :overlap 需要-01(s4)); (document-creation-time :overlap 流离失所-01(s4)); (document-creation-time :before 政变-01(s4)); (政变-01(s4) :before 摧毁-01(s4)); (author :full-affirmative 援助-01(s4)); (author :full-affirmative 政变-01(s4)); (政变-01(s1) :same-event 政变-01(s4)); (international-organization(s4) :same-entity international-organization(s5)); (document-creation-time :before 政变-01(s6)); (document-creation-time :before 联合-01(s6)) ... (60 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 持续-01 :ARG0 内战; 持续-01 :aspect activity; 内战 :quant 1 ... (16 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal 至今-01; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :place country; and :op2 保卫战; 保卫战; 保卫战 :mod 人民; 人民; and :op2 identity-91 ... (18 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; 将军 :quant 6; and :mod 包括 ... (1 more)
  you have, the gold does not: 不战而降-01 :ARG0 士兵; 士兵 :example 将军; 将军 :quant 六; 六; military :part 将军; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; 装备 :ARG0 精良-01; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; 精良-01 :ARG0 装备; 装备 :possessor 军队; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 估计-01 :temporal 自; 自; 自 :time date-entity; 政变-01 :temporal 自; 截至 :time date-entity; 估计-01 :place country
  you have, the gold does not: 需要-01 :place country; and :temporal 以来; 以来; 以来 :op1 政变-01; 政变-01 :temporal date-entity; 政变-01 :aspect performance; 截至 :op1 date-entity
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op4 "协调"; name :op5 "厅"; name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: name :op4 "协调厅"; name :op5 "UNOCHA"; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: 联合-01 :place government-organization; government-organization :mod 周围; 联合-01 :aspect activity; 进攻-01 :aspect performance; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里; 里; temporal-quantity :quant 几; 几; temporal-quantity :unit 个月; 个月
  you have, the gold does not: 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :temporal 月; 月; 月 :quant 几个; 几个; 月 :temporal 后; 政变-01 :aspect performance; 联合-01 :aspect performance; 进攻-01 :ARG0 反对派
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 人口 :ARG0 稀少-01
  you have, the gold does not: 稀少-01 :ARG0 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 袭击-01 :place and; and :quant 许多
  you have, the gold does not: 导致-01 :place and; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 两 ... (3 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 控制-01 :concession 包括-01; 包括-01 :ARG1 镇区 ... (4 more)
  you have, the gold does not: 高-02 :ARG0 数字; 高-02 :extent 多; 多; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :mod 只; 只; 镇区 :part 镇区 ... (7 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 该国 :possessor 领土; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02; 控制-02; 控制-02 :ARG1 乡镇; 乡镇 :quant 三分之二; 三分之二 :ratio-of 330 ... (2 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 该国; 坚称-01 :ARG0 military; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 military; 控制-01 :ARG1 三分之二; 三分之二 :mod 约; 约; 乡镇 :part 三分之二 ... (3 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 占领-01 :temporal 下半年; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; 地区 :possessor 该邦; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :mod 边境; 边境 :mod country-region; name; exist-91 :ARG2 分子; and :temporal date-entity ... (3 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; 面临-01 :aspect state; 情况 :ARG0 普遍-01; and :op1 开小差-00; 开小差-00; and :temporal 恰逢; 恰逢; 恰逢 :op1 发动-01; 发动-01 :aspect activity; 发动-01 :place 该国; 西部 :part 该国; and :op2 占领-01; and; 军政府 :possessor 阵地 ... (10 more)
  you have, the gold does not: 面临-01 :aspect performance; 普遍-01 :ARG0 情况; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect activity; 低落-01 :aspect state; and :op3 发动-01; 攻势 :place 西部; 该国 :part 西部; 发动-01 :aspect performance; and :op4 占领-01; 占领-01 :ARG0 war; 阵地 :mod 军政府; 城镇 :quant 几个 ... (2 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :mod 首府; city :part state ... (12 more)
  you have, the gold does not: 发生-01 :ARG0 反攻; 反攻 :quant 一; 一; 反攻 :unit 系列; 系列; 反攻 :example and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 首府 :mod 州; 州 ... (19 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; 收复-01 :ARG1 城镇 ... (18 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 反; 反 :op1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 城镇; 城镇 :mod 县级; 城镇 :place local-region ... (25 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01 :aspect activity; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name; 落入-01 :ARG1 military; name :op1 "若开"; name :op2 "军部队"; 落入-01 :time date-entity
  you have, the gold does not: and; and :op1 进行-01; 继续-01 :aspect performance; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 进行-01 :aspect process; and :op2 落入-01; 地区 :example city; city; city :name name; 落入-01 :ARG1 手 ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (开始-01(s6) :before 政变-01(s9)); (author :full-affirmative 控制-02(s11)); (country(s4) :same-entity 截至(s11)); (country(s4) :same-entity 该国(s11)); (person(s11) :subset-of 自己(s11)); (document-creation-time :before 地区(s12)); (author :full-affirmative 地区(s12)); (document-creation-time :before 普遍-01(s13)); (date-entity(s13) :after 占领-01(s13)); (夺取-01(s15) :after 占领-01(s15)); (占领-01(s15) :after 落入-01(s16))
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :overlap 伴随-01(s1)); (document-creation-time :overlap 持续-01(s1)); (document-creation-time :before 升级-02(s1)); (document-creation-time :before 镇压-01(s1)); (政变-01(s1) :before 镇压-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 不战而降-01(s2)); (date-entity(s2) :contained 不战而降-01(s2)); (document-creation-time :overlap 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :overlap 需要-01(s4)); (document-creation-time :overlap 流离失所-01(s4)); (document-creation-time :before 政变-01(s4)); (date-entity(s4) :contained 估计-01(s4)); (author :full-affirmative 政变-01(s4)); (country(s1) :same-entity country(s4)); (政变-01(s1) :same-event 政变-01(s4)); (document-creation-time :before 联合-01(s6)); (document-creation-time :before 发起-01(s6)); (document-creation-time :before 政变-01(s6)); (政变-01(s6) :before 联合-01(s6)); (联合-01(s6) :before 发起-01(s6)); (author :full-affirmative 联合-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻-01(s6)); (author :full-affirmative 政变-01(s6)) ... (40 more)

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
