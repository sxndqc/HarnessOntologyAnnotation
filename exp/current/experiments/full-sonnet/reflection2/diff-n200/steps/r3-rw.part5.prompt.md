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

- **Use PropBank numbered arguments.** Look up every predicate and use the `:ARG0`/`:ARG1`/`:ARG2` numbers that PropBank gives. Never put `:actor`, `:theme`, `:undergoer`, `:experiencer`, `:recipient`, `:goal` or `:source` on a predicate whose roleset numbers that participant.
- **Never invent concepts or placeholders.** For example, `have-reason-91-placeholder` is not allowed. Every concept must be one of these:
  - a real word;
  - a PropBank sense;
  - an abstract concept from the specification;
  - a gold device listed in these notes (implicit-argument, implicit-predicate, geographical-coordinate-entity).
  - Never write English words as concepts: a run wrote `today` for 今日. Write the Chinese token (今日). The one exception is an English gloss in brackets (see Copulas).
- **Every variable you reference must be defined in that sentence.** A run wrote `:ARG1 l17` with no l17 node. Write the variable of the earlier node instead.
- **Exactly one graph per sentence.** Never write a second graph for a quoted remark ("4b"). Put the remark inside the sentence's root `and`.
- **Senses: always run the lookup, and use `-01` (or the right sense) whenever PropBank has the lemma.** The runs wrote -00 for these lemmas, which PropBank has:
  - 保暖-01 (ARG0 the thing or person kept warm; 难 保暖 → 保暖-01 :polarity -);
  - 酷似-01 (ARG0 X, ARG1 what X resembles), 发-01 (发 视频 / 文章), 着-01 (wear; ARG1 the clothes), 习惯-01 (ARG0 who, ARG1 the habit), 异常-01 (ARG0 the thing described), 降温-01, 散落-01, 宜-01, 留置-01 (ARG1 the person held), 开小差-01;
  - 印有-01: ARG0 the thing printed (标志), ARG1 where it is printed (车顶 和 侧面). The runs wrote 印有-00 and 印-01.
  - 前往-01: ARG0 agent, ARG1 the destination. Never :ARG2.
  - 居 于 X → 居-02 (ARG0 resident, ARG1 the place). 原居 于 X → (居-02 :ARG1 X :mod (原)).
  - Check every -00 you are about to write against the lookup.
- **发生-01 (PropBank): ARG0 is the event that happens, ARG1 the place it happens to.**
  - The latest gold did this in every sentence: 事件 发生 后 → (后 :op1 (发生-01 :ARG0 事件)); 加沙 正在 发生 大饥荒 → (发生-01 :ARG0 大饥荒 :ARG1 加沙).
  - One earlier gold wrote :ARG1 for the event and :place for the location. Follow the lookup.
- **援助 / 救援 / 服务 are events even as nouns or modifiers.**
  - 人道 援助 → (援助-01 :mod (人道)).
  - 救援 物资 → (物资 :mod (救援-01)).
  - 巴士 和 电车 服务 → (服务-01 :mod (and :op1 巴士 :op2 电车)).
  - 行动 as a noun is also 行动-01.
- **Other senses and roles:**
  - 限于:
    - 限于-01 (ARG0 theme, ARG1 range): X 的 广播 范围 限于 卑诗省 → (限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 province);
    - 限于-02 (ARG0 thing limited, ARG1 range, ARG2 predicate): 继续 限于 卑诗省 以内 广播 → (继续-01 :ARG1 (限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01 …))).
  - Simple -01 senses:
    - 服务-01, 来自-01 (ARG0 thing, ARG1 source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01, 入学-01, 别具一格-01, 不得人心-01, 好玩-01, 连线-01;
    - 头戴-01 (ARG0 the wearer, ARG1 what is worn), 温书-01, 入读-01 (ARG1 the institution), 发挥-01, 落下-03 (ARG1 what is left behind);
    - 收礼-01, 半倒-01, 促进-01, 做好-01, 倒塌-01.
  - 指 (reporting, "X 指 …") → 指-02 :ARG0 speaker :ARG1 content. Only the written token 指出 is 指出-01.
  - 需要 + verb (港铁 多个 站点 需要 关闭) → the gold kept the verb: (需要-01 :ARG1 (关闭-01 :ARG1 站点)).
  - 准备 (作 准备) → 准备-02. 联合 起来 → 联合-01 :ARG0 the ones who unite. 升级 of a conflict → 升级-02 :ARG0.
  - 1027 行动 继续 进行 → 进行-01 :ARG1 (war …).
  - 授权-01: ARG0 the authorizer, ARG1 the thing authorized. 授权 发行 X → :ARG1 (发行-01 …).
  - 设有-01: ARG0 agent, ARG1 thing set up, ARG2 location. 设 / 设于 → 设-01 (ARG1 thing, ARG3 location).
  - 转型 为 Y → 转型-01 :ARG0 the thing :end-state Y (:source for 从 X).
  - 不同 → 不同-01 :ARG0 the things compared. 同-01 :polarity - is also accepted. As a modifier: 不同 程度 → (程度 :mod (不同)).
  - 罹难-01, 受伤-01, 身亡-01, 不治身亡-01: the one who dies or is injured is :ARG0.
  - 死亡-01: ARG0 the cause, ARG1 the one who dies. 因 营养不良 或 脱水 而 死亡 → (死亡-01 :ARG0 (or :op1 营养不良-01 :op2 脱水-01) :ARG1 (人 :quant 31)).
  - Senses from news documents:
    - 事发-01, 犯下-01, 以为-01, 用于-01, 击毁-01, 追杀-01, 逃命-01, 按照-01, 裁决-01, 混入-01 (ARG0 the one who slips in, ARG1 where), 混-03 (sneak in; the place on :place);
    - 移送-01 (ARG0 agent, ARG1 theme, ARG2 destination);
    - 驶离-01 (ARG2 the place left);
    - 简称-01 (ARG1 the full name, ARG2 the abbreviation);
    - 用以-01 (ARG0 thing used, ARG1 purpose);
    - 遭到-01 (ARG0 the sufferer, ARG1 what is suffered);
    - 予以-01 (ARG0 agent, ARG1 the act).
  - 运 to a destination → 运-02 (ARG1 thing, ARG2 destination). 运回 → 运回-01.
  - 作为 "X serves as Y" (将 粮食 作为 武器) → 作为-02 :ARG0 粮食 :ARG1 武器.
  - 要求:
    - 要求 X 做 Y → 要求-02 (ARG1 X, ARG2 act);
    - 要求 + act only → the gold has written both 要求-01 :ARG1 act and 要求-02 :ARG2 act (要求 展开 独立 调查 → 要求-02 :ARG2 (展开-01 …)). Either is close.
  - 加入:
    - 加入-01 = join (ARG0 joiner, ARG1 group);
    - 加入-02 = add something into something (ARG0 agent, ARG1 theme, ARG2 what it is added into).
  - 追溯-02 (ARG0 thing, ARG1 what it goes back to). 属-02 (ARG0 owner, ARG1 what belongs).
  - More roles:
    - 定价-01: ARG0 the thing priced, ARG1 the price.
    - 下跌-01: ARG0 the thing, ARG1 the extent. 下跌 到 X → 下跌-02 :ARG1 X, the end point.
    - 搭载-01: ARG0 carrier, ARG1 what it carries.
    - 配有-01: ARG0 thing equipped, ARG1 equipment.
    - 提及-01: ARG0 agent, ARG1 thing mentioned, ARG2 the text where it is mentioned.
    - 导致-01: ARG0 cause, ARG1 result.
    - 痛苦-01: ARG0 the one suffering, ARG1 the cause.
    - 给-01: ARG0 giver, ARG1 thing given, ARG2 receiver.
    - 组成-01: ARG0 the whole, ARG1 its parts.
    - 教导-01: ARG0 teacher, ARG1 student, ARG2 what is taught.
    - 强制-01 / 强迫-01: ARG0 agent, ARG1 the one forced, ARG2 the act.
    - 结合 of a couple → 结合-01 :ARG1 (伴侣).
  - 视 X 为 Y → 视-02 (ARG0 considerer, ARG1 X, ARG2 Y).
  - 批准:
    - 批准 X 为 / 做 Y → 批准-02;
    - plain 批准 X → 批准-01.
  - 批评 + what was said (批评 其 "…") → 批评-01 :ARG1 the content.
  - 当选-01: ARG0 the person elected, ARG1 the position.
  - 令-01: ARG0 causer, ARG1 causee, ARG2 predicate.
  - 允许-01: ARG0 allower, ARG1 allowed party, ARG2 the allowed act. Passive 神父 被 允许 祝福 → the gold wrote (允许-01 :ARG1 (祝福-01 :ARG0 神父)).
  - 呼吁 + content clause → 呼吁-02 :ARG1 content. 呼吁 X 做 Y → 呼吁-01 (ARG1 X, ARG2 the act).
  - Earlier documents: 指出-01, 开火-01, 投诉-01, 饶恕-01, 行动-01, 援助-01, 空袭-01, 袭击-01 (ARG0 attacker, ARG1 target), 废除-01, 执政-01, 同-01.
  - Weather and disaster vocabulary:
    - 隔-01: ARG0 the thing separated, ARG1 what separates. The gold has also written 隔-00 with the distance on :ARG2.
    - 开往-01: ARG0 vehicle, ARG1 source, ARG2 goal.
    - 残留-01, 倾泻-01 (ARG1 what pours), 政变-01, 至今-01, 精良-01, 提早-01 (ARG2 the amount), 联合-01, 控制-01.
    - 浸-01 / 浸泡-01: ARG1 the thing soaked, ARG2 the water. 洪水 浸泡 扶手 电梯 → (浸泡-01 :ARG1 电梯 :ARG2 洪水).
    - 降 暴雨 → 降-01 :ARG1 暴雨.
  - 形容 X 是 / 为 Y → 形容-03 (:ARG0 describer, :ARG1 X, :ARG2 Y). Plain 形容 X → 形容-01.
  - Use `-00` only after the lookup comes back empty:
    - 遇袭-00 (ARG0 the one attacked), 送院-00, 停驶-00, 失联-00, 移除-00, 外宿-00, 诉-00, 穿着-00, 建坊-00, 回放-00, 开考-00, 重考-00, 染疫-00, 奏请-00;
    - 相隔-00 (ARG0 one place, ARG1 the other, ARG2 the distance);
    - 葬-00 (ARG0 the buried);
    - 不战而降-00 (one node; the gold has also written 不战而降-01);
    - 告吹-00 (ARG0 the plan).
    - The gold has also written 失联-01 / 停驶-01 / 移除-01 / 外宿-01 / 开考-01. Either form is close enough.
    - The vehicles that stop running are :ARG1 of 停驶. The person who goes missing is :ARG1 of 失联.
  - 诉: 南非 诉 以色列 犯下 X → (诉-00 :ARG0 南非 :ARG1 以色列 :ARG2 (犯下-01 :ARG0 以色列 :ARG1 X)).
  - Use the lemma as written when PropBank has it: 改为-01 (ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 致力于-01.
- **Space-separated tokens whose joined form PropBank has become one node.** Look up the joined form. This is the only exception to the rule against joining tokens.
  - 贴 出 → 贴出-01; 营养 不 良 → 营养不良-01; 不治 身亡 → 不治身亡-01 (ARG0 the dead); 致力 于 → 致力于-01.
  - 放 上 → 放上-01 :ARG1 thing :place (X :direction (上)).
  - A joined form PropBank lacks stays split: 难得 一见 → (一见 :mod (难得)). 下定 决心 → two nodes.
- **Never join space-separated tokens in any other case.**
  - Joined wrongly in the runs: 同性恋者, 国家级, 全台, 该次, 捷运系统, 维生流水线, 地震分级, 7.0以上, 立法委员, 总主教, 教育部门, 国会办公室, 防寒保暖, 几乎所有, 反军政府, 自然灾害, 武装冲突, 全球定位.
  - Write them split: (者 :mod 同性恋); (级 :mod 国家); (部门 :mod 教育); (委员 :mod 立法); (办公室 :mod 国会); (and :op1 防寒 :op2 保暖); (所有 :mod 几乎); (灾害 :mod (自然)); (冲突 :mod (武装)).
  - The same holds inside names: one `:opN` per token. Separator tokens are ops too: "以色列" "—" "哈马斯" "战争"; "何塞" "·" "安德烈斯".
- **A verb compound that PropBank lacks, but whose verb part it has, becomes that verb.**
  - 获批 → 批-01. A subject noun 申请 is the bare noun: 申请 获批 → (批-01 :ARG1 (申请)).
  - 批予 → (批-01 :ARG1 (予-01 :ARG2 recipient)). 售予 → 售-01 :ARG2 buyer. 掉往 / 调往 → 调往-01.
  - 启播 → (启-01 :ARG1 (播-01 :aspect habitual)). With the station as agent → (启-02 :ARG0 台 :ARG1 (播-01)).
  - Flood nouns: 水浸 → `(浸-01 :ARG2 (水))` with :aspect process, also as a subject (多区 水浸 → (浸-01 :ARG2 水 :place (区 :mod 多))). 山泥 倾泻 → `(倾泻-01 :ARG1 (山泥))`.
  - Do not split other single noun tokens. 多地 has been gold both as one node and as (地 :mod (多)); either is close.
- **获 + agent + verb (获 X 发放 / 指定 / 批准) → 获-01 is the predicate:**
  - 该台 获 CRTC 发放 牌照 → (获-01 :ARG0 台 :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 org)));
  - 获 以色列 指定 → (获-01 :ARG0 道路 :ARG1 (指定-01 :ARG0 country)).
- **Light verbs: 进行 / 做出 + an eventive noun → the noun's event is the predicate.**
  - 进行 分析 → 分析-01; 对 X 进行 袭击 → 袭击-01 :ARG1 X; 做出 决定 → 决定-01.
  - The gold keeps these verbs as predicates:
    - 予以 反击 → (予以-01 :ARG1 (反击-01));
    - 遭到 冲击 → (遭到-01 :ARG0 victim :ARG1 (冲击-01));
    - 获得 批准 → (获得-01 :ARG1 (批准-01));
    - 展开 调查 → (展开-01 :ARG1 …);
    - 发出 提醒 → (发出-01 :ARG1 (提醒)).
- **Aspectual verbs 开始 / 继续 + verb: 开始-01 / 继续-01 take the verb as :ARG1.**
  - 开始 播放 X → (开始-01 :ARG0 agent :ARG1 (播放-01 …)). The gold also writes it the other way round, (联合-01 :ARG1-of (开始-01)); this is the same.
  - 开始 governs only its own verb. In 反对派 开始 … 联合 起来 ，向 军政府 发起 进攻, 开始 is not put over an `and` of both verbs: the gold wrote (consecutive :op1 (联合-01 :ARG1-of (开始-01)) :op2 (发起-01 …)).
  - Never `:mod 开始` / `:mod 继续`.
  - 移动 到 X 继续 逃命 → (移动-01 :ARG2 X :purpose (继续-01 :ARG1 (逃命-01))). The gold did the same with 移动 到 第二 辆 车 逃跑 → :purpose (逃跑-01).
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Check the lookup.
  - 大-01 :ARG0 雨势; 有限-01; 薄-01; 困难-01; 均匀-01; 相同-01 / 一样-01 / 不同-01; 安全-01; 异常-01; 保暖-01; 普遍-01; 低-01; 突然-01; 稀少-01.
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - 容易 / 易 + verb is the predicate: (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
  - Exceptions: 高-02 takes :ARG1 (实际 数字 要 高 得 多 → 高-02 :ARG1 数字; never 高-01 :ARG0). 少-01 takes :ARG1.
  - 位于-01 :ARG0 entity :ARG1 place. Inside a noun phrase, write (仓库 :ARG0-of (位于-01 :ARG1 city)). Never :ARG1-of with a second :ARG0.
  - 下 暴雨 → 下-05 :ARG0 暴雨.
- **"X 是 (由 Y) V 的 (一种) N" defining sentences.** The verb of the relative clause is the root, with X as its argument.
  - 3 美元 金币 是 由 … 设计 … 生产 的 一种 金币 → (设计-01 :ARG0 雕刻师 :ARG1 (金币 :ARG1-of (生产-01 …))).
  - 这种 金币 是 为了 方便 … → (identity-91 :ARG1 金币 :purpose (方便-01 …)).
  - With a named subject and a 组织 head, the gold kept identity-91: 世界 中央 厨房 是 由 … 创办 的 人道主义 组织 → (identity-91 :ARG1 org :ARG2 (组织 :ARG1-of (创办-01 …))).
- **Copulas and possession.**
  - 是 / 为 / 即 / 是指 (X is Y) → `identity-91` :ARG1 X :ARG2 Y.
  - 婚姻 是 一 男 一 女 之间 (X is located "between …") → the gold wrote (exist-91 :ARG1 (之间 :op1 …) :ARG2 婚姻).
  - X 与 Y 没有 (直接) 关系 → the gold wrote (exist-91 :ARG1 (and :op1 X :op2 Y) :ARG2 (关系 :mod 直接) :polarity -).
  - Appositives, glosses and names in the original language → identity-91:
    - 新 时代 集团 子公司 新 时代 传媒 集团 → (company … :ARG1-of (identity-91 :ARG2 (公司 :mod 子 :part company …)));
    - 气象 机构 天文台 / 人道主义 组织 世界 中央 厨房 / 调查 报导 组织 啤令猫 → (organization :name … :ARG1-of (identity-91 :ARG2 (组织 :mod …))). The named entity is the main node; the common noun goes under identity-91.
    - 费尔南德斯 （Víctor Manuel Fernández） → (person :ARG1-of (identity-91 :ARG2 (person :name …))).
  - An occupation before a person's name with no organization → `(person :name … :ARG1-of (have-role-91 :ARG3 (厨师)))`.
  - An English gloss in brackets → a lowercase hyphenated concept via identity-91: 去 冲突 地带 （deconflicted zone） → :ARG1-of (identity-91 :ARG2 (deconflicted-zone)).
  - Abbreviations in brackets:
    - （简称 X） → `:ARG1-of (简称-01 :ARG2 (x))`;
    - bare （OCHA） → `:ARG1-of (identity-91 :ARG2 (ocha))`. One gold instead put the abbreviation into the name as one more op: 联合国 （UN） → (name :op1 "联合国" :op2 "UN"). Either is close.
    - Never make a second named organization for the abbreviation.
  - 拥有 → `have-91`. 具有 → 具有-01 (ARG0 possessor, ARG1 thing) or have-91; both have been gold.
  - 某地 有 N 座 X → exist-91 (ARG1 place, ARG2 theme). 有 before an indefinite subject (有 学校 强制…) → `(学校 :quant (有))`.
  - The object itself is the argument, and a side word (正面 / 背面 / 中间 / 周围) is `:place`: `(have-91 :ARG1 头盔 :ARG2 荧幕 :place (正面))`.
- **Subsets: 其中 N / X 中 N 人 … → include-91.**
  - 31 人 死亡 ，其中 27 人 为 儿童 → (人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童))))).
  - 遇难者 中 1 人 为 巴勒斯坦 人 ，1 人 来自 波兰 ，… → the root is (include-91 :ARG1 (and :op1 (person :quant 1 :mod (country 巴勒斯坦)) :op2 (person :quant 1 :ARG0-of (来自-01 :ARG1 country)) …) :ARG2 (遇难者)). Do not write an `and` of separate clauses.
  - 美国 和 加拿大 双重 国籍 / 美加 籍 → one nationality node per country (美加 → 美国 and 加拿大).
- **Prices and amounts.**
  - A product's price → `(product :ARG1-of (have-value-91 :ARG2 (monetary-quantity …)))`.
  - 推出 X ，定价 3,499 美元 → the root is 推出-01, with have-value-91 on X. 苹果 指 X 会 上市 ，价格 为 … → no 价格 node.
  - Keep 定价-01 only when 定价 is the main verb of its own clause.
  - A money amount right before a noun → put it on the noun itself:
    - 3 美元 金币 → `(金币 :quant 3 :unit (美元))`;
    - 捐出 薪资 2000 元 → `(薪资 :quant 2000 :unit (元))`;
    - the same for weights: 约 100 公吨 粮食 → (粮食 :quant (约 :op1 100) :unit (公吨)).
  - Digits + a separate 万 token are multiplied out: 925 万 加元 → :quant 9250000.
  - A single 万元 token stays the unit, with the digits as written: 5.6 万元 → `(monetary-quantity :quant 5.6 :unit (万元))`. Never 56000.
  - 共 X after the amount → `(identity-91 :ARG1 the event :ARG2 (monetary-quantity …))` or :mod 共. Do not repeat X as a second have-value-91.
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)).
  - Magnitudes: 里氏 7.2 级 → `(seismic-quantity :quant 7.2 :unit (级))`. 规模 7.0 以上 的 地震 → `(地震 :mod (seismic-quantity :quant 7.0 :scale (以上)))`, with no 达到-01.
- **Material:** 银质 X → `(X :material (银质))`.
- **Places.**
  - A direction part of a region (北部 / 南部 / 中部 / 各地), and something located in it: the latest gold wrote a `:part` chain from the smaller to the larger.
    - 加沙 南部 的 医院 → (医院 :part (南部 :part (local-region "加沙")));
    - 加沙 地带 中部 城市 代尔拜莱赫 → (city :part (中部 :part (local-region "加沙" "地带")));
    - 世界 各地 → (各地 :part (世界)).
    - Never mix :part and :part-of in one chain.
  - Nested named places without 的 (台湾 花莲 县; 花莲 县 秀林 乡 和平 村) → the gold wrote one name with one :op per token, typed by the smallest unit.
  - 中国 各地 → the token 各地 as one node.
  - Members of a group: (工作者 :part 车队).
  - A place in front of a common noun → `:place`: 加拿大 一间 电视台 → (电视台 :place country).
  - A country in front of a named organization or army → `:possessor`. 中国 政府 → (government-organization :name (name :op1 "政府") :possessor (country "中国")). 以色列 国防军 → (armed-organization :name (name :op1 "国防军") :possessor (country "以色列")).
  - 以军 / 以方 / 以色列 方面:
    - 以军 → (军队 :possessor (country "以色列")). Never a named military "以军": both runs did this in every sentence.
    - 以方 / 以色列 方面 → the country node alone, with no 方面 node.
  - X 的 位置 / 地点 where something happened → `(位置 :place-of (EVENT …))`.
  - 美国 西岸 时间 星期一 → (date-entity :weekday (星期一) :timezone (西岸 …)).
- **Coordinates:** 北纬 A 东经 B → `(geographical-coordinate-entity :lat A :long B)` as `:place` of the event located there.
  - X 的 (全球 定位) 坐标 是 北纬 … → (空袭-01 :ord … :place (geographical-coordinate-entity …)). No 坐标 node, no identity-91.
  - A later clause with an elided event (第二次 是 …) → `(implicit-predicate :ord (ordinal-entity :value 2) :place (geographical-coordinate-entity …))`.
- **在 + an event noun + 中 (在 暴雨 中) → `:temporal (暴雨)`**, with no 中 node and never :place. (过程 中 has been gold as :temporal (中 :op1 (过程)).)
- **An elided head noun → `implicit-argument`.** Examples: 第一次 = the first attack's place; 第二 批 = the second batch → (implicit-argument :ord (ordinal-entity :value 2 :unit (批))). An unstated predicate (a quoted remark with no verb of saying) → `implicit-predicate` with the remark under it.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`.**
  - 不可 饶恕; 不设; 并未 关怀; 无需 上班; 未能 启播 → 启-01 :polarity -; 达不到; 难 保暖 → 保暖-01 :polarity -; 不受 任何 阻碍 → (阻碍-01 :polarity - :mod (任何)).
  - Exceptions: 无意-01, 不治身亡-01, 营养不良-01, 不同-01.
- **Embedded yes/no question:** 是否 X → `(truth-value :polarity-of X)`.
- **One graph per sentence line.**
  - A line with several clauses gets one root (and / consecutive / but-91 / contrast-91 / have-concession-91).
  - A line with two sentences → one `and` over both. The gold has written both :snt1/:snt2 and :op1/:op2 under this `and`; either is accepted. Never multi-sentence or two top-level nodes.
  - Two verbs in series with one agent (考查 发现 X) → `and`. But a means verb before a verb of saying (发 视频 表示 / 发文 称) → `(发-01 :ARG0 X :ARG1 (视频) :purpose (表示-01 …))`.
  - and-but only for 不是 A ，而是 B / 不 A ，而是 B.
- **面对 X ，MAIN → `(MAIN :condition (面对-01 :ARG1 X))` (or `:temporal`).** Never a coordinate `:op` of an `and`.
- **恰逢 X (at the same time as X) → `:temporal (恰逢 :op1 X)`** on the preceding clauses, not a further :op of the `and`.
- **这 / 此 pointing back to a clause of the same sentence → reuse that event's variable.** Do not create a 这 node.
  - 神父 将 被 允许 …，这 … 具有 重要 意义 → (宣布-01 :ARG1 (允许-01 … :ARG0-of (具有-01 :ARG1 意义))).
  - A 这 pointing to another sentence keeps its own node. 此后 → :temporal (后 :op1 (此)).
- **只好 / 只能 + act after a situation is described** → the situation is `:reason` of the act: 屋中 物品 散落 一 地 ，他 只好 外宿 → (外宿 :reason (散落-01 …)).
- **A person with two titles in one organization or list** (教义 部 部长 、 总 主教) → one have-org-role-92 with `:ARG3 (and :op1 部长 :op2 主教…)`.
- **Never write any of these inside sentence graphs:**
  - `:poss`, `:domain`, `:location`, `:modal-strength`;
  - `between`, `date-interval`, `relative-position`;
  - `:season` / `:time` / `:holiday` for 年底 / 初 / festivals;
  - English concepts;
  - 了 / 着 (aspect particle) / 过 as nodes;
  - an ordinal-entity or clock time without a variable;
  - `:time` outside a date-entity.
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:time (x / 19h30m)`. Only digits, `-` / `+`, quoted name strings and attribute values may stand bare.
- **Single tokens stay one node:** 新闻节目, 该台, 该国, 两年, 今后, 各地, 数码制式, 贞节牌坊, 近年, 婚后, 次年, 天主教堂, 首批, 每小时, 一系列, 大饥荒, 原居国.
  - Demonstrative + classifier tokens are split: 这种 / 这座 → `:quant (这) :unit (座)`; 每个 → `:quant (每) :unit (个)`; 一种 → `:quant (一) :unit (种)`.
  - 这场 / 这次 / 本次 → `:mod (这场)`.
- **Classifiers become `:unit`, with the number as `:quant`.**
  - 一间 电视台 → :quant 1 :unit (间); 28 位 议员 → :quant 28 :unit (位); 7 名 工作者 → :quant 7 :unit (名); 另 一个 重灾区 → (重灾区 :quant 1 :unit (个) :mod (另)).
  - Ordinals keep their classifier: 第三次 → `:ord (ordinal-entity :value 3 :unit (次))`; 第二 辆 车 → :ord (ordinal-entity :value 2 :unit (辆)). 首次 → `:ord (ordinal-entity :value 1 :unit (次))`; never `:mod 首次`.
  - 连续 3 次 空袭 → `:frequency 3 :unit (次) :manner (连续)`. N 人 → `(人 :quant 17)`.
- **Numbers and measures.**
  - Simple numerals become digits.
  - Vague amounts stay nodes: 数, 几, 多, 多家, 数十, 数万, 4万多, 大部分, 一些, 许多. 数十 秒钟 → (temporal-quantity :quant (数十) :unit (秒钟)).
  - 约 X → `:quant (约 :op1 X)`. 至少 / 超过 / 总共 X → :mod on the noun.
- **Frequencies.**
  - X 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`. One gold put the temporal-quantity directly under :frequency; both are close.
  - 每天 播放 两次 → rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)).
  - Plain 每天 / 每年 / 每小时 → `:frequency (每天)`.
- **`:medium` for languages and channels:** 以 普通话 广播 → :medium (language "普通话").
- **Discourse connectives.**
  - 但 / 但是 / 不过 / 然而 / 却 / 虽然 … 但 / 即使 A ，还是 B → `but-91` (:ARG1 first clause, :ARG2 the clause after 但). The latest gold also wrote :op1/:op2 under but-91 and contrast-91; either is close.
  - A sentence opening with 但 / 不过:
    - contrast inside the sentence first;
    - otherwise `(but-91 :ARG2 <the whole sentence>)`.
  - A contrast that sits inside reported or taught content goes inside the content, under the speech verb: 教会 教导 A 不 是 罪 ，但 B 却 是 → (教导-01 :ARG0 教会 :ARG2 (contrast-91 :ARG1 (identity-91 … :polarity -) :ARG2 (identity-91 …))). Do not wrap the speech verb in but-91.
  - Contrast without 但 → contrast-91. This covers:
    - 而 / 则 between clauses about different actors (… 运回 原居国 ，而 巴勒斯坦 雇员 则 葬 在 加沙; 澳大利亚 籍 家属 要求 …，美加 籍 家属 则 拒绝 …);
    - 婚姻 只能 是 … ，而 仪式 不 应 ….
  - 尽管 / 虽然 without 但 → have-concession-91, or `:concession` on the main event.
  - A written verb 导致 / 促使 / 令 / 使 is the predicate. 致使: the gold wrote 这场 袭击 致使 … 身亡 → (have-cause-91 :ARG1 (身亡-01 …) :ARG2 (袭击-01 …)).
  - Cause:
    - 因 / 因为 / 由于 X inside one clause, or a 因为 clause that follows the main clause → `:cause X` on the result. Example: 神父 不能 祝福 …，因为 上帝 不能 祝福 罪恶 → (祝福-01 … :cause (祝福-01 …)).
    - A, 所以 / 因此 B, and 由于 / 因为 A ，所以 B → `have-reason-91` (:ARG1 B the result, :ARG2 A the reason), also inside quoted speech. Written inside the result: (B :ARG1-of (have-reason-91 :ARG2 A)). have-cause-91 has been gold too.
    - 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - Results listed after an event → `(EVENT :cause-of (and …))`. Examples: 启动 极端 情况 ，全 港 学校 停课 ，上班族 无需 上班; 出入口 遭遇 水浸 ，约 一百 人 被 困 …，列车 要 停驶.
  - Other connectives:
    - 随着 X → `:temporal (随着 :op1 X)`;
    - 例如 S → `(have-example-91 :ARG2 S)`;
    - 除了 X 外 , Y → `(subtract-91 :ARG1 Y :ARG2 X)`.
  - 以 / 为 / 为了 / 以便 + purpose → `:purpose` on the main event. 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - Successive past events (…后 …; 于是; 随即; 随后; 次年; X 后 继续 …，Y 于 … 落入 …) → `consecutive`, not `and`.
    - Do not keep 随即 / 尔后 / 首先 as nodes.
    - A 后 clause within one sentence (在 A 并 B 后 ，C …，D …) → (consecutive :op1 (and A B) :op2 C :op3 D), not :temporal (后 …).
    - 予以 反击 并 宣战 → one `and` op of the consecutive.
  - Lists:
    - 包括 A、B → `(X :ARG0-of (包括-01 :ARG1 (and …)))`. The gold has also written (X :ARG1-of (have-example-91 :ARG2 (and …))).
    - A、B 等 X → `(X :example (and …))`, with no 等 node.
  - Sources:
    - 据 X 报告 (verb written) → the verb is the root.
    - Bare 根据 / 据 X → `:ARG1-of (have-source-91 :ARG2 X)` on the root. The gold once wrote `:place (声明)`.
- **Change of state:** 改组 为 Y / 转型 为 Y / 改为 → `:end-state Y`; 从 X → `:source X`.
- **Localizers and time frames stay Chinese nodes, with what they govern under `:op1`.**
  - 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 在 购买 时 → :temporal (时 :op1 …).
  - 至 / 截至 / 直至 / 到 DATE → `:temporal (<the token as written> :op1 (date-entity …))`. 截至 stays 截至 and 直至 stays 直至; never shorten them to 至.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 当年 / 当时 / 同时 / 此前 / 今后 / 当日 / 其后 / 后续 / 不久 / 次年 / 今年 / 近期 → `:temporal (x / 当年)`.
  - 在 行动 中 身亡 → :temporal (行动-01).
- **Historical periods → `:era` on the event or entity they date:** 古代, 明代, 清代. 民国 十三 年 → (date-entity :era (民国) :year (十三)).
- **Date-entities and times.**
  - Clock times always have their own variable. Write them as `23h44m`, `05h30m`, `00h15m`, `00h00m` (an earlier gold wrote `h19m30`).
  - 零时 → 00h00m. 午夜 / 清晨 / 早上 / 晚 / 下午 → `:dayperiod (午夜)` inside the date-entity.
  - 介乎 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (x / 10h00m)) :op2 (date-entity :time (y / 12h00m))))`.
  - 同年 → the year itself, or a re-entrancy to that sentence's date-entity.
  - Weekday and season are Chinese concept nodes: `:weekday (星期六)`.
  - 上午 next to a clock time → the gold wrote `:mod (上午)` on the event.
- **Named entities.**
  - One `:opN` per token; quotation marks “ ” 「 」 are not tokens.
  - A trailing generic word is kept: "花莲" "县"; "1027" "行动".
  - An office name with its whole administrative chain → one government-organization name.
- **Named-entity types used by the gold:**
  - TV stations, media groups and tech firms → `company`. Channels and shows → `broadcast-program`. News outlets → `newspaper`.
  - Legislatures and authorities (CRTC, 国会, 铸币局, 政府 as a name, 教育局, 港府, 政务司, 医管局) → `government-organization`. 天文台, 红 新月 会, 啤令猫 → `organization`.
  - UN bodies and international NGOs (世界 中央 厨房, 联合国 … 处 / 厅 / 国际法院) → `international-organization`.
  - Armies:
    - 缅军 / 若开 军 / 人民 防卫军 → `military`;
    - 国防军 / 哈马斯 / 皇家 海军 陆战队 → `armed-organization`.
  - Other types:
    - 梵蒂冈 → country; 天主教 → religious-organization; parties → political-party;
    - products → product; festivals → festival; diseases → disease; earthquakes (恒春 地震) → earthquake; storms and typhoons (海葵, 苏拉) → natural-disaster;
    - roads → road; rail lines → railway-line; stations → station; hospitals → facility; parks → park; named operations (1027 行动) and wars → war; 阿克萨 洪水 行动 → event.
  - Regions:
    - 香港 → city (in every sentence of that document). 台湾 → country-region. 加沙 / 加沙 地带 → local-region;
    - 中国, 美国, 缅甸, 埃及 → country; cities → city; provinces and 邦 → province or state; counties → county.
  - Nationality: X 籍 / X 人 → `(nationality :name "X")` (the gold has also written (country "X") as :mod). A party membership (国民党 籍) → have-org-role-92 :ARG2 political-party.
- **Roles and relations.**
  - A title before a name → `(person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`.
  - A title noun alone → `(法官 :ARG3-of (have-org-role-92 :ARG2 org))`. 联合国 观察员 / 联合国 国际法院 法官 → (观察员 :ARG3-of (have-org-role-92 :ARG2 (international-organization "联合国"))); never :part or :mod.
  - Members of a named armed group (哈马斯 武装 成员) → (成员 :ARG1-of (have-org-role-92 :ARG2 哈马斯)).
  - An office before the title is the organization, not a :mod of the title: 政务司 司长 陈国基 → (person :name "陈国基" :ARG1-of (have-org-role-92 :ARG2 (government-organization :name "政务司") :ARG3 (司长))).
  - individual-person is also accepted for a named person.
  - Staff: (人员 :ARG0-of (工作-01 :place org)), also for 工作 人员 of an organization in the same sentence.
  - Kin → have-rel-role-92: 妻子 徐榛蔚 → (person :ARG1-of (have-rel-role-92 :ARG2 husband :ARG3 (妻子))).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
- **Pronouns and generic people.**
  - A pronoun whose antecedent is in another sentence keeps its own node: (person :refer-person 3rd :refer-number singular). 我 / 我们 → (person :refer-person 1st …), never a 我 node.
  - 咱 / 我们 including the hearer → :refer-person incl.
  - When the antecedent is in the same sentence, reuse its variable.
- **Re-entrancy.** An entity mentioned twice in one sentence is one node.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs.
- **Adverbs become `:mod` concepts:** 亦, 也, 又, 都, 仍, 仍然, 已, 已经, 曾, 遂, 再, 再次, 重新, 一直, 分别, 主要, 还, 均, 另, 原本, 最终, 只好, 一度, 全面, 同样, 只, 只有, 仅.
  - 正 / 正在 / 首先 / 更 / 则 / 尔后 are dropped.
  - 很 / 非常 / 十分 / 太 / 极为 → `:degree`. 最 + adjective → `(have-degree-91 :ARG1 X :ARG2 (adj) :ARG3 (最))` or `(adj :degree (最))`.
  - A record (创下 … 以来 的 最高 / 新高) → the gold wrote no 创下 event: (雨量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最 / 新) :range (以来 :op1 (纪录 …)))).
- **Modal auxiliaries are not nodes.** 应 / 须 / 必须 / 要 / 将 / 能 / 能够 / 无法 / 可 / 可以 / 会 get no node; 不 stays as `:polarity -`. One gold made 宜-01 / 可以-01 / 必-01 predicates; do not copy that by default.
- **Clause-level adjectives are events with a sense, not have-mod-91.** A heading line is a bare noun node.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.**
  - This holds even under 表示 / 认为 / 称 / 要求 / 指出 / 写道 / 报告 / 计划 and under have-source-91: never put an event or have-source-91 as the conceiver, as in `(要求-event :full-affirmative X)`. Run 1 did this ten times.
  - Negated events → full-negative.
  - Events under 计划 / 申请 / 要求 / 表示 → full-affirmative.
  - 可能 / 似乎 → neutral-affirmative. 难以 → partial-negative.
  - Date-entities and other non-events get no modal triple.
- **Aspect:**
  - Single completed past acts → performance.
  - Ongoing past situations → state or activity. 面临 (facing a famine) → state.
  - Customs, broadcasts, rules and what a rite usually is → habitual.
  - Descriptions of an object → state.
  - Plans → endeavor, the planned event → process.
  - Closures, collapses → performance. 一直 试图 → habitual.
  - Flood events (水浸, 山泥 倾泻) → process.
- **Temporal dependency:**
  - Past events: `(document-creation-time :before X)`. Never `(document-creation-time :after …)`.
  - A dated event: `(document-creation-time :before DATE)` + `(DATE :contained EVENT)`.
  - Timeless descriptions (五百年 一 遇) → `present-reference :overlap`. Current states → `(document-creation-time :overlap X)`.
  - One parent per event.
  - The complement of 要求 / 提醒 / 表示 / 强调 / 指出 → `(MAIN :depends-on COMPLEMENT)`.
- **Coreference: keep it minimal.** The last golds had 0, 0, 4, 2, 5 and 8 links. The runs wrote 30 and lost precision. Write at most about 6 per document.
  - Link only:
    - a written pronoun (他 / 他们 / 它 / 其 / 之 / 自己) to its antecedent in an earlier sentence;
    - 该 国 / 该 组织 / 当地 / 该 X back to the named place or entity;
    - 这场 / 这次 / 此 + an event back to the event of an earlier sentence: (空袭-01 s1 :same-event 袭击-01 s2); 此后's 此 → the 爆发 event of the sentence before;
    - 事发 back to the event it refers to (each 事发 to the attack, or to the previous 事发);
    - an event later split into parts → `:subset-of` (each of 第一次 / 第二次 空袭 :subset-of the whole attack), only when obvious.
  - Never link:
    - repeated names (世界 中央 厨房, 以色列, 方济各, 梵蒂冈, 教育局, 缅军, 联合国, 天文台, 港府) or repeated common nouns (车队, 工作者, 地震, 暴雨, 政府, 学校, 情况, 学生, 神父);
    - events repeated with the same word (宣布, 暂停, 裁决, 政变, 遇-01, 启动);
    - places or dates;
    - anything inside one sentence;
    - a node to itself;
    - name or `and` nodes.
  - When in doubt, leave it out.
- **Reported speech.** The content of 称 / 表示 / 认为 / 指 / 指出 / 说 / 写道 goes under :ARG1; the addressee of 对 / 向 X 表示 is :ARG2.
  - The document where something is written is :ARG2 of 写道-01.
  - Do not make 根据 or 说 the root.
  - 情报 称 X → (情报 :ARG1-of (identity-91 :ARG2 X)), with no 称 node.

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
            :place (s1z / country
                :name (s1n / name :op1 "中国"))
            :era (s1e / 古代))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :aspect performance))
    :cause (s2z / 制度
        :mod (s2a / 贞节)
        :mod (s2b / 旌表)
        :possessor (s2s / 社会
            :mod (s2f / 封建)
            :place (s2y / country
                :name (s2n / name :op1 "中国"))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :ARG1-of (s3u / 用于-01
                :ARG2 (s3b / 表扬-01
                    :ARG1 (s3x / 行为
                        :mod (s3f / 女性)
                        :mod (s3g / 守节)
                        :mod (s3g2 / 守孝))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3z / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3c / 贞操
                :possessor (s3w / 妇女))
            :op2 (s3d / 孝义))
        :degree (s3v / 非常)
        :era (s3e / 时代
            :mod (s3q / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG2 (s4x / 牌坊
            :example (s4a / and
                :op1 (s4b / 贞节)
                :op2 (s4c / 贞寿)
                :op3 (s4e / 贞烈)
                :op4 (s4f / 节孝)
                :op5 (s4g / 节烈)))
        :mod (s4y / 亦)
        :aspect performance)
    :ARG2 (s4i / 不同-01
        :ARG0 (s4j / 事迹
            :mod (s4k / 生平)
            :possessor (s4r / 人士
                :quant (s4q / 每)
                :unit (s4u / 个)
                :ARG1-of (s4t / 表扬-01
                    :aspect performance)))
        :mod (s4v / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / but-91
        :ARG1 (s5c / 存在-01
            :ARG1 (s5d / 制度
                :mod (s5e / 旌表)
                :mod (s5f / 贞节))
            :temporal (s5g / 早于
                :op1 (s5h / 秦代))
            :mod (s5i / 已经)
            :aspect state)
        :ARG2 (s5j / 追溯-02
            :ARG0 (s5k / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5m / 贞孝)
                    :mod (s5m2 / 节烈))
                :ARG1-of (s5l / have-degree-91
                    :ARG2 (s5o / 早)
                    :ARG3 (s5q / 最))
                :aspect performance)
            :ARG1 (s5r / 明代)
            :aspect state))
    :op2 (s5s / 得到-01
        :ARG0 s5p
        :ARG1 (s5t / 保证
            :mod (s5u / 法制))
        :era (s5v / 明代)
        :mod (s5w / 亦)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :era (s6e / 二代
        :mod (s6q / 明清))
    :place (s6g / 各地
        :part (s6z / country
            :name (s6n / name :op1 "中国")))
    :manner (s6d / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7c / 当局
            :mod (s7g / 政府))
        :ARG1 (s7d / 银两
            :ARG0-of (s7e / 用以-01
                :ARG1 (s7f / 兴建-01
                    :ARG1 (s7p / 牌坊
                        :mod (s7m / 贞孝)
                        :mod (s7m2 / 节烈))
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :ARG2 (s7h / 方法
        :quant 1
        :unit (s7u / 种)
        :ARG1-of (s7j / include-91
            :ARG2 (s7k / 方法
                :quant 3
                :unit (s7v / 种)
                :instrument-of (s7l / 表扬-01
                    :ARG0 (s7o / 朝廷)
                    :ARG1 (s7r / 旌表
                        :mod (s7s / 贞节))
                    :aspect habitual))))
    :era (s7e2 / 清代)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8c / 当局
            :era (s8e / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8g / 各地
            :part (s8z / country
                :name (s8n / name :op1 "中国")))
        :mod (s8x2 / 最后)
        :aspect performance)
    :ARG2 (s8d / 达到-01
        :polarity -
        :ARG1 (s8x / 效果
            :mod (s8w / 彰显-01
                :ARG1 (s8a / and
                    :op1 (s8a1 / 守节)
                    :op2 (s8a2 / 守孝))
                :aspect state))
        :cause (s8y / 有限-01
            :ARG0 (s8u / 数目
                :mod (s8k / 银两
                    :ARG1-of (s8m / 拨发-01
                        :purpose (s8b / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance))))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9r / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9j / 旌表
        :mod (s9k / 贞节))
    :mod (s9m / 仍)
    :temporal (s9h / 后
        :op1 (s9e / 建立-01
            :ARG1 (s9c / country
                :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10c / 遭到-01
        :ARG0 (s10h / 习惯
            :mod (s10f / 风俗)
            :ARG1-of (s10r / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10k / 恪守-01
                    :ARG1 (s10z / 贞节)
                    :aspect habitual)
                :aspect habitual))
        :ARG1 (s10d / 冲击-01
            :cause (s10q / 倡议
                :ARG1-of (s10y / 引发-01
                    :ARG0 (s10u / 运动
                        :mod (s10v / 新文化))
                    :aspect performance)
                :mod (s10a / and
                    :op1 (s10e / 解放
                        :mod (s10x / 女性))
                    :op2 (s10g / 平等
                        :mod (s10i / 男女))))
            :aspect performance)
        :temporal (s10t / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11r / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11j / 旌表
        :mod (s11k / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect activity))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 (s12p / 牌坊
            :quant 1
            :unit (s12u / 座)
            :mod (s12m / 最后)
            :mod (s12x / 现存)
            :ARG1-of (s12y / 考证-00
                :ARG1 (s12t / 时间)
                :aspect state)
            :mod (s12j / 贞孝)
            :mod (s12j2 / 节烈)
            :place (s12z / country
                :name (s12c / name :op1 "中国")))
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :part-of (s13x / county
                    :mod (s13m / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13w / person
            :name (s13n3 / name :op1 "廖黄氏")
            :mod (s13g / 寡妇
                :mod (s13h / 守节)))
        :temporal (s13y / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 放上-01
        :ARG1 (s14s / 石匾)
        :place (s14p / 牌坊
            :direction (s14u / 上))
        :aspect performance)
    :op2 (s14c / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14r / person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14g / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14e / 大)
                            :ord (s14f / ordinal-entity
                                :value 2
                                :unit (s14w / 任)))))
                :ARG1 (s14x / string-entity
                    :value "节励 松筠")
                :aspect performance))
        :ARG2 s14s
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15c / 不同-01
        :ARG0 (s15f / 形式
            :mod (s15g / 建筑))
        :cause (s15y / 因应-01
            :ARG1 (s15d / 地区
                :mod (s15e / 各))
            :aspect state)
        :mod (s15h / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15j / 形式
                :mod (s15k / 牌楼))
            :mod (s15l / 一般)
            :aspect state)
        :op2 (s15m / identity-91
            :ARG1 (s15n / 少数)
            :ARG2 (s15o / 形式
                :mod (s15q / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :mod (s16c / 常用)
            :place (s16u / 上面))
        :ARG2 (s16s / string-entity
            :value "钦 旌 节 孝")
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :ARG1 (s16j / 事迹
                :mod (s16k / 节妇)
                :mod (s16l / 资料)
                :mod (s16x / 相))
            :ARG2 (s16b / 其下)
            :aspect state)
        :op2 (s16f / 附-01
            :ARG1 (s16g / 诗句
                :mod (s16h / 对联)
                :mod (s16m / 相关))
            :ARG2 (s16n / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17b / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17m / 贞孝节烈))
        :aspect process)
    :ARG2 (s17c / 得到-01
        :ARG0 s17p
        :ARG1 (s17d / 准许-01
            :ARG0 (s17o / 官方)
            :aspect performance)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 掌控-01
        :ARG0 (s18c / 官
            :mod (s18d / 地方))
        :ARG1 (s18e / 程序
            :mod (s18f / 建造))
        :aspect habitual)
    :op2 (s18g / consecutive
        :op1 (s18h / 报告-01
            :ARG0 s18c
            :ARG2 (s18i / 督抚
                :mod (s18j / 直省))
            :temporal (s18k / 后
                :op1 (s18l / 查访-01
                    :aspect habitual))
            :aspect habitual)
        :op2 (s18m / 上报-01
            :ARG0 s18c
            :ARG2 (s18n / government-organization
                :name (s18o / name :op1 "礼部"))
            :ARG1 (s18p / 奏请-00
                :ARG1 (s18q / 旌表)
                :aspect habitual)
            :aspect habitual)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01
        :ARG0 (s19c / 政府)
        :ARG1 (s19d / and
            :op1 (s19e / 人
                :ARG1-of (s19f / 褒扬-01
                    :aspect performance)
                :mod (s19g / 旌表
                    :mod (s19h / 贞节)))
            :op2 (s19i / 家属)
            :op3 (s19j / 同乡))
        :ARG2 (s19k / and
            :op1 (s19l / 建-01
                :ARG1 (s19m / 坊)
                :affectee s19e
                :aspect performance)
            :op2 (s19n / 立-01
                :ARG1 (s19o / 碑)
                :affectee s19e
                :aspect performance))
        :temporal (s19t / 时期
            :mod (s19u / 政府
                :mod (s19v / 北洋)))
        :aspect habitual)
    :op2 (s19p / 撰-00
        :ARG0 (s19q / 官员
            :mod (s19r / 地方))
        :ARG1 (s19s / 碑文)
        :mod (s19w / 亦)
        :manner (s19x / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20h / have-example-91
    :ARG2 (s20w / 撰写-01
        :ARG0 (s20p / person
            :name (s20n / name :op1 "黄绶")
            :ARG1-of (s20o / have-org-role-92
                :ARG2 (s20g / organization
                    :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20j / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20q / person
            :name (s20n3 / name :op1 "牛萧福贞")
            :mod (s20r / 寡妇
                :ARG0-of (s20s / 惨死-00
                    :place (s20c / city
                        :name (s20n4 / name :op1 "成都"))
                    :aspect performance)))
        :temporal (s20d / date-entity
            :era (s20e / 民国)
            :year (s20y / 十三)
            :month (s20m / 十一))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21l / local-region
            :name (s21n / name :op1 "台金" :op2 "地区"))
        :ARG2 (s21p / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21m / 至少)
            :mod (s21h / 贞孝)
            :mod (s21h2 / 节烈)
            :ARG2-of (s21i / include-91
                :ARG1 (s21f / building
                    :name (s21n2 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
                    :ARG1-of (s21w / 位于-01
                        :ARG1 (s21c / county
                            :name (s21n3 / name :op1 "金门" :op2 "县"))
                        :aspect state))))
        :aspect state)
    :op2 (s21j / 列为-01
        :ARG1 s21f
        :ARG2 (s21k / 古迹
            :mod (s21o / 国定))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 牌坊
    :mod (s22o / 其他)
    :mod (s22m / 贞孝)
    :mod (s22m2 / 节烈)
    :ARG1-of (s22y / 有名-01
        :aspect state)
    :ARG0-of (s22i / 包括-01
        :ARG1 (s22a / and
            :op1 (s22f / building
                :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
                :ARG1-of (s22w / 位于-01
                    :ARG1 (s22d / city-district
                        :name (s22n2 / name :op1 "大甲区")
                        :part-of (s22c / city
                            :name (s22n3 / name :op1 "台中市")))
                    :aspect state))
            :op2 (s22g / building
                :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
                :ARG1-of (s22x / 位于-01
                    :ARG1 (s22p / park
                        :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22t / city
                            :name (s22n6 / name :op1 "台北市")))
                    :aspect state)))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :ARG1 (s23e / exist-91
        :ARG1 (s23f / city
            :name (s23n / name :op1 "厦门市")
            :part-of (s23g / province
                :name (s23n2 / name :op1 "福建省")))
        :ARG2 (s23p / 牌坊
            :quant 11
            :unit (s23u / 座)
            :mod (s23t / 总共)
            :mod (s23m / 贞孝)
            :mod (s23m2 / 节烈))
        :temporal (s23x / 现在)
        :mod (s23y / 还)
        :aspect state)
    :ARG2 (s23d / exist-91
        :ARG1 (s23h / province
            :name (s23n3 / name :op1 "湖南省"))
        :ARG2 (s23q / 牌坊
            :quant 1
            :unit (s23v / 座)
            :mod (s23w / 至少))
        :aspect state)
    :ARG1-of (s23s / have-source-91
        :ARG2 (s23b / 报道-01
            :ARG0 (s23r / newspaper
                :name (s23n4 / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23z / date-entity
                :year 2013)
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24m / 贞节))
            :ARG1 (s24f / 自由
                :possessor (s24g / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24d / 社会
                    :mod (s24e / 封建)))
            :aspect state))
    :mod (s24y / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :quant (s25h / 有)
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25t / 工具
                :instrument-of (s25u / 炫耀-01
                    :ARG0 (s25f / 人家
                        :mod (s25g / 大户)
                        :mod (s25k / 富有))
                    :ARG1 (s25d / 地位
                        :mod (s25e / 显赫)
                        :possessor s25f)
                    :aspect activity))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25c / 关怀-01
            :polarity -
            :ARG0 s25p
            :ARG1 (s25w / 妇女
                :mod (s25n / 守节))
            :mod (s25z / 真正)
            :aspect activity))
    :mod (s25y / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (document-creation-time :before s2d)
               (document-creation-time :overlap s3i)
               (s3i :overlap s3u)
               (s3i :overlap s3b)
               (document-creation-time :before s3k)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4i)
               (s4d :overlap s4t)
               (document-creation-time :before s5c)
               (s5c :before s5j)
               (s5j :overlap s5k)
               (s5j :overlap s5s)
               (document-creation-time :before s6b)
               (document-creation-time :before s7i)
               (s7i :overlap s7b)
               (s7b :overlap s7e)
               (s7b :before s7f)
               (s7i :overlap s7l)
               (document-creation-time :before s8s)
               (s8s :before s8d)
               (s8d :overlap s8w)
               (s8d :overlap s8y)
               (s8y :before s8m)
               (s8m :after s8b)
               (document-creation-time :before s9r)
               (s9r :before s9e)
               (document-creation-time :before s10c)
               (s10c :overlap s10r)
               (s10r :overlap s10k)
               (s10c :overlap s10d)
               (s10d :before s10y)
               (document-creation-time :before s11r)
               (s11r :before s11e)
               (document-creation-time :before s12d)
               (s12d :contained s12k)
               (s12k :after s12f)
               (s12f :overlap s12y)
               (document-creation-time :overlap s13b)
               (document-creation-time :before s13y)
               (s13y :contained s13j)
               (document-creation-time :before s14b)
               (s14b :overlap s14c)
               (s14c :before s14t)
               (document-creation-time :overlap s15c)
               (s15c :overlap s15y)
               (s15c :overlap s15i)
               (s15c :overlap s15m)
               (document-creation-time :overlap s16r)
               (document-creation-time :overlap s16f)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s17b)
               (s17b :before s17c)
               (s17c :overlap s17d)
               (document-creation-time :overlap s18b)
               (s18b :overlap s18h)
               (s18h :after s18m)
               (s18h :before s18l)
               (s18m :overlap s18p)
               (document-creation-time :before s19b)
               (s19b :overlap s19l)
               (s19b :overlap s19n)
               (s19b :overlap s19f)
               (s19b :overlap s19p)
               (document-creation-time :before s19t)
               (document-creation-time :before s20d)
               (s20d :contained s20w)
               (s20w :before s20s)
               (document-creation-time :overlap s21e)
               (s21e :overlap s21w)
               (document-creation-time :before s21j)
               (document-creation-time :overlap s22i)
               (s22i :overlap s22y)
               (s22i :overlap s22w)
               (s22i :overlap s22x)
               (document-creation-time :before s23z)
               (s23z :contained s23b)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23d)
               (document-creation-time :overlap s23x)
               (document-creation-time :overlap s24r)
               (s24r :overlap s24b)
               (s24r :overlap s24i)
               (document-creation-time :overlap s25r)
               (s25r :overlap s25i)
               (s25r :overlap s25c)
               (s25i :overlap s25u))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3u)
            (author :full-affirmative s3b)
            (author :full-affirmative s3k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4i)
            (author :full-affirmative s4t)
            (author :full-affirmative s5c)
            (author :full-affirmative s5j)
            (author :full-affirmative s5k)
            (author :full-affirmative s5s)
            (author :full-affirmative s6b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7e)
            (author :full-affirmative s7f)
            (author :full-affirmative s7l)
            (author :full-affirmative s8s)
            (author :full-negative s8d)
            (author :full-affirmative s8w)
            (author :full-affirmative s8y)
            (author :full-affirmative s8m)
            (author :full-affirmative s8b)
            (author :full-affirmative s9r)
            (author :full-affirmative s9e)
            (author :full-affirmative s10c)
            (author :full-affirmative s10r)
            (author :full-affirmative s10k)
            (author :full-affirmative s10d)
            (author :full-affirmative s10y)
            (author :full-affirmative s11r)
            (author :full-affirmative s11e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12y)
            (author :full-affirmative s13b)
            (author :full-affirmative s13j)
            (author :full-affirmative s14b)
            (author :full-affirmative s14c)
            (author :full-affirmative s14t)
            (author :full-affirmative s15c)
            (author :full-affirmative s15y)
            (author :full-affirmative s15i)
            (author :full-affirmative s15m)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16r)
            (author :full-affirmative s16f)
            (author :full-affirmative s17b)
            (author :full-affirmative s17c)
            (author :full-affirmative s17d)
            (author :full-affirmative s18b)
            (author :full-affirmative s18h)
            (author :full-affirmative s18l)
            (author :full-affirmative s18m)
            (author :full-affirmative s18p)
            (author :full-affirmative s19b)
            (author :full-affirmative s19l)
            (author :full-affirmative s19n)
            (author :full-affirmative s19f)
            (author :full-affirmative s19p)
            (author :full-affirmative s20w)
            (author :full-affirmative s20s)
            (author :full-affirmative s21e)
            (author :full-affirmative s21w)
            (author :full-affirmative s21j)
            (author :full-affirmative s22y)
            (author :full-affirmative s22i)
            (author :full-affirmative s22w)
            (author :full-affirmative s22x)
            (author :full-affirmative s23b)
            (s23b :full-affirmative s23e)
            (s23b :full-affirmative s23d)
            (author :full-affirmative s24r)
            (s24r :full-affirmative s24b)
            (s24r :full-affirmative s24i)
            (author :full-affirmative s25r)
            (s25r :full-affirmative s25i)
            (s25r :full-negative s25c)
            (s25r :full-affirmative s25u))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s17p)
            (s17p :same-entity s24p)
            (s24p :same-entity s25p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s9j :same-entity s11j)
            (s21f :subset-of s21p)
            (s22f :subset-of s22b)
            (s22g :subset-of s22b)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / identity-91
        :ARG1 (s1c / 牌坊
            :mod (s1d / 贞孝)
            :mod (s1e / 节烈))
        :ARG2 (s1f / 牌坊
            :quant (s1g / 一)
            :unit (s1h / 种))
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1c
        :ARG2 (s1j / 产物
            :mod (s1k / 文化)
            :place (s1l / country
                :name (s1m / name :op1 "中国"))
            :era (s1n / 古代))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / identity-91
    :ARG1 (s2c / 牌坊
        :mod (s2d / 贞孝)
        :mod (s2e / 节烈))
    :ARG2 (s2f / 产物
        :ARG0-of (s2g / 衍生-01
            :aspect state))
    :cause (s2h / 制度
        :mod (s2i / 贞节)
        :mod (s2j / 旌表)
        :place (s2k / 社会
            :mod (s2l / 封建)
            :place (s2m / country
                :name (s2n / name :op1 "中国"))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / have-reason-91
    :ARG1 (s3b / identity-91
        :ARG1 (s3c / 牌坊
            :mod (s3d / 贞孝)
            :mod (s3e / 节烈))
        :ARG2 (s3f / 奖励
            :ARG1-of (s3g / 用于-01
                :ARG2 (s3h / 表扬-01
                    :ARG1 (s3i / 行为
                        :mod (s3j / and
                            :op1 (s3k / 守节-01
                                :ARG0 (s3l / 女性)
                                :aspect habitual)
                            :op2 (s3m / 守孝-00
                                :ARG0 s3l
                                :aspect habitual)))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3n / 看重-01
        :ARG0 (s3o / 社会
            :place (s3p / country
                :name (s3q / name :op1 "中国")))
        :ARG1 (s3r / and
            :op1 (s3s / 贞操
                :possessor (s3t / 妇女))
            :op2 (s3u / 孝义
                :possessor s3t))
        :degree (s3v / 非常)
        :era (s3w / 时代
            :mod (s3x / 封建))
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4a / have-reason-91
    :ARG1 (s4b / 区分-02
        :ARG1 (s4c / 牌坊
            :mod (s4d / 贞孝节烈))
        :ARG2 (s4e / 牌坊
            :example (s4f / and
                :op1 (s4g / 贞节)
                :op2 (s4h / 贞寿)
                :op3 (s4i / 贞烈)
                :op4 (s4j / 节孝)
                :op5 (s4k / 节烈)))
        :mod (s4l / 亦)
        :aspect state)
    :ARG2 (s4m / 不同-01
        :ARG0 (s4n / 事迹
            :mod (s4o / 生平)
            :possessor (s4p / 人士
                :quant (s4q / 每)
                :unit (s4r / 个)
                :ARG1-of (s4s / 表扬-01
                    :aspect performance)))
        :mod (s4t / 均)
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / 存在-01
        :ARG1 (s5c / 制度
            :mod (s5d / 旌表)
            :mod (s5e / 贞节))
        :temporal (s5f / 早于
            :op1 (s5g / 秦代))
        :mod (s5h / 已经)
        :aspect state)
    :ARG2 (s5i / and
        :op1 (s5j / 追溯-02
            :ARG0 (s5k / 记载-01
                :ARG1 (s5l / 牌坊
                    :mod (s5m / 贞孝)
                    :mod (s5n / 节烈))
                :ARG1-of (s5o / have-degree-91
                    :ARG2 (s5p / 早)
                    :ARG3 (s5q / 最))
                :aspect performance)
            :ARG1 (s5r / 明代)
            :aspect state)
        :op2 (s5s / 得到-01
            :ARG0 s5l
            :ARG1 (s5t / 保证-01
                :mod (s5u / 法制)
                :aspect performance)
            :era s5r
            :mod (s5v / 亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / 兴建-01
    :ARG1 (s6b / 牌坊
        :mod (s6c / 贞孝节烈))
    :era (s6d / 二代
        :mod (s6e / 明清))
    :place (s6f / 各地
        :part (s6g / country
            :name (s6h / name :op1 "中国")))
    :manner (s6i / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7c / 当局
            :mod (s7d / 政府))
        :ARG1 (s7e / 银两
            :ARG0-of (s7f / 用以-01
                :ARG1 (s7g / 兴建-01
                    :ARG1 (s7h / 牌坊
                        :mod (s7i / 贞孝)
                        :mod (s7j / 节烈))
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :ARG2 (s7k / 方法
        :quant 1
        :unit (s7l / 种)
        :ARG1-of (s7m / include-91
            :ARG2 (s7n / 方法
                :quant 3
                :unit (s7o / 种)
                :purpose (s7p / 表扬-01
                    :ARG0 (s7q / 朝廷)
                    :ARG1 (s7r / 旌表
                        :mod (s7s / 贞节))
                    :aspect habitual))))
    :era (s7t / 清代)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / have-reason-91
    :ARG1 (s8b / 设立-01
        :ARG0 (s8c / 当局
            :mod (s8d / 清代))
        :ARG1 (s8e / 节孝祠)
        :place (s8f / 各地
            :part (s8g / country
                :name (s8h / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8i / 达到-01
        :polarity -
        :ARG0 s8c
        :ARG1 (s8j / 效果
            :topic (s8k / 彰显-01
                :ARG1 (s8l / and
                    :op1 (s8m / 守节-01)
                    :op2 (s8n / 守孝-00))
                :aspect state))
        :cause (s8o / 有限-01
            :ARG0 (s8p / 数目
                :possessor (s8q / 银两
                    :ARG1-of (s8r / 拨发-01
                        :ARG0 s8c
                        :purpose (s8s / 建-01
                            :ARG1 (s8t / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :mod (s8u / 最后)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 实行-01
    :ARG0 (s9b / government-organization
        :name (s9c / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9d / 旌表
        :mod (s9e / 贞节))
    :mod (s9f / 仍)
    :temporal (s9g / 后
        :op1 (s9h / 建立-01
            :ARG1 (s9i / country
                :name (s9j / name :op1 "中华民国"))
            :aspect performance))
    :aspect state)

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG2 (s10b / 遭到-01
        :ARG0 (s10c / 习惯
            :mod (s10d / 风俗)
            :ARG0-of (s10e / 要求-02
                :ARG1 (s10f / 女性)
                :ARG2 (s10g / 恪守-01
                    :ARG0 s10f
                    :ARG1 (s10h / 贞节)
                    :aspect habitual)
                :aspect habitual))
        :ARG1 (s10i / 冲击-01
            :aspect performance)
        :cause (s10j / 倡议
            :ARG1-of (s10k / 引发-01
                :ARG0 (s10l / 运动
                    :mod (s10m / 新文化))
                :aspect performance)
            :mod (s10n / and
                :op1 (s10o / 解放
                    :mod (s10p / 女性))
                :op2 (s10q / 平等
                    :mod (s10r / 男女))))
        :temporal (s10s / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :ARG0 (s11b / government-organization
        :name (s11c / name :op1 "国民政府"))
    :ARG1 (s11d / 旌表
        :mod (s11e / 贞节))
    :temporal (s11f / 后
        :op1 (s11g / 执政-01
            :ARG0 s11b
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 考查-01
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
        :aspect performance)
    :op2 (s12e / 发现-01
        :ARG0 s12c
        :ARG1 (s12f / 牌坊
            :quant 1
            :unit (s12g / 座)
            :mod (s12h / 贞孝)
            :mod (s12i / 节烈)
            :ARG1-of (s12j / have-degree-91
                :ARG2 (s12k / 后)
                :ARG3 (s12l / 最))
            :place (s12m / country
                :name (s12n / name :op1 "中国"))
            :ARG0-of (s12o / and
                :op1 (s12p / 现存-01
                    :aspect state)
                :op2 (s12q / 考证-01
                    :ARG1 (s12r / 时间)
                    :aspect state)))
        :aspect performance)
    :temporal (s12s / date-entity
        :year 2015))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 位于-01
        :ARG0 (s13c / 牌坊
            :quant (s13d / 这)
            :unit (s13e / 座))
        :ARG1 (s13f / human-settlement
            :name (s13g / name :op1 "柳树" :op2 "村")
            :part-of (s13h / human-settlement
                :name (s13i / name :op1 "台源" :op2 "镇")
                :part-of (s13j / 县
                    :mod (s13k / 该))))
        :aspect state)
    :op2 (s13l / 建-01
        :ARG0 (s13m / 村民
            :mod (s13n / 当地))
        :ARG1 s13c
        :affectee (s13o / individual-person
            :name (s13p / name :op1 "廖黄氏")
            :mod (s13q / 寡妇
                :mod (s13r / 守节)))
        :temporal (s13s / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / contrast-91
    :ARG1 (s14b / 放上-01
        :ARG1 (s14c / 石匾)
        :place (s14d / 牌坊
            :direction (s14e / 上))
        :aspect performance)
    :ARG2 (s14f / 刻有-01
        :ARG1 s14c
        :ARG2 (s14g / 字
            :quant 4
            :mod (s14h / string-entity
                :value "节励松筠")
            :ARG1-of (s14i / 题写-01
                :ARG0 (s14j / person
                    :name (s14k / name :op1 "徐世昌")
                    :ARG1-of (s14l / have-org-role-92
                        :ARG2 (s14m / country
                            :name (s14n / name :op1 "中华民国"))
                        :ARG3 (s14o / 总统
                            :mod (s14p / 大)
                            :ord (s14q / ordinal-entity
                                :value 2
                                :unit (s14r / 任)))))
                :aspect performance))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / but-91
    :ARG1 (s15b / 不同-01
        :ARG0 (s15c / 形式
            :mod (s15d / 建筑))
        :cause (s15e / 因应
            :op1 (s15f / 地区
                :mod (s15g / 各)))
        :degree (s15h / 略有)
        :aspect state)
    :ARG2 (s15i / and
        :op1 (s15j / identity-91
            :ARG1 s15c
            :ARG2 (s15k / 形式
                :mod (s15l / 牌楼))
            :mod (s15m / 一般)
            :aspect state)
        :op2 (s15n / identity-91
            :ARG1 (s15o / 少数)
            :ARG2 (s15p / 形式
                :mod (s15q / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / identity-91
        :ARG1 (s16c / 字
            :quant 4
            :mod (s16d / 大)
            :place (s16e / 上面)
            :ARG1-of (s16f / 常用-00
                :aspect habitual))
        :ARG2 (s16g / string-entity
            :value "钦旌节孝")
        :aspect state)
    :op2 (s16h / or
        :op1 (s16i / 记载-01
            :ARG1 (s16j / 事迹
                :mod (s16k / 资料)
                :mod (s16l / 节妇))
            :place (s16m / 其下)
            :aspect state)
        :op2 (s16n / 附-01
            :ARG1 (s16o / 诗句
                :mod (s16p / 对联)
                :mod (s16q / 相关))
            :ARG2 (s16r / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17a / have-condition-91
    :ARG1 (s17b / 兴建-01
        :ARG1 (s17c / 牌坊
            :mod (s17d / 贞孝节烈))
        :aspect process)
    :ARG2 (s17e / 得到-01
        :ARG0 s17c
        :ARG1 (s17f / 准许-01
            :ARG0 (s17g / 官方)
            :aspect performance)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 掌控-01
        :ARG0 (s18c / 官
            :mod (s18d / 地方))
        :ARG1 (s18e / 程序
            :mod (s18f / 建造-01
                :aspect process))
        :aspect habitual)
    :op2 (s18g / 报告-01
        :ARG0 s18c
        :ARG2 (s18h / 督抚
            :mod (s18i / 直省))
        :temporal (s18j / 后
            :op1 (s18k / 查访-01
                :ARG0 s18c
                :aspect habitual))
        :aspect habitual)
    :op3 (s18l / and
        :op1 (s18m / 上报-00
            :ARG0 s18c
            :ARG2 (s18n / government-organization
                :name (s18o / name :op1 "礼部"))
            :aspect habitual)
        :op2 (s18p / 奏请-00
            :ARG0 s18c
            :ARG1 (s18q / 旌表)
            :aspect habitual)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01
        :ARG0 (s19c / 政府)
        :ARG1 (s19d / and
            :op1 (s19e / 人
                :mod (s19f / 旌表
                    :mod (s19g / 贞节))
                :ARG1-of (s19h / 褒扬-00
                    :aspect performance))
            :op2 (s19i / 家属)
            :op3 (s19j / 同乡))
        :ARG2 (s19k / and
            :op1 (s19l / 建-01
                :ARG0 s19d
                :ARG1 (s19m / 坊)
                :affectee (s19n / thing
                    :refer-person 3rd
                    :refer-number singular)
                :aspect performance)
            :op2 (s19o / 立-01
                :ARG0 s19d
                :ARG1 (s19p / 碑)
                :aspect performance))
        :temporal (s19q / 时期
            :op1 (s19r / government-organization
                :name (s19s / name :op1 "北洋" :op2 "政府")))
        :aspect state)
    :op2 (s19t / 撰-00
        :ARG0 (s19u / 官员
            :mod (s19v / 地方))
        :ARG1 (s19w / 碑文)
        :mod (s19x / 亦)
        :manner (s19y / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20a / have-example-91
    :ARG2 (s20b / 撰写-01
        :ARG0 (s20c / person
            :name (s20d / name :op1 "黄绶")
            :ARG1-of (s20e / have-org-role-92
                :ARG2 (s20f / government-organization
                    :name (s20g / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20h / 检察长)))
        :ARG1 (s20i / 碑文)
        :affectee (s20j / person
            :name (s20k / name :op1 "牛萧福贞")
            :mod (s20l / 寡妇
                :ARG1-of (s20m / 惨死-00
                    :place (s20n / city
                        :name (s20o / name :op1 "成都"))
                    :aspect performance)))
        :temporal (s20p / date-entity
            :era (s20q / 民国)
            :year (s20r / 十三)
            :month (s20s / 十一))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / exist-91
        :ARG1 (s21c / local-region
            :name (s21d / name :op1 "台金" :op2 "地区"))
        :ARG2 (s21e / 牌坊
            :quant 10
            :unit (s21f / 座)
            :mod (s21g / 至少)
            :mod (s21h / 贞孝)
            :mod (s21i / 节烈))
        :aspect state)
    :op2 (s21j / 列为-01
        :ARG1 (s21k / building
            :name (s21l / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21m / include-91
                :ARG2 s21e)
            :ARG0-of (s21n / 位于-01
                :ARG1 (s21o / county
                    :name (s21p / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21q / 古迹
            :mod (s21r / 国定))
        :mod (s21s / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 牌坊
    :mod (s22b / 其他)
    :mod (s22c / 有名)
    :mod (s22d / 贞孝)
    :mod (s22e / 节烈)
    :ARG0-of (s22f / 包括-01
        :ARG1 (s22g / and
            :op1 (s22h / building
                :name (s22i / name :op1 "林氏" :op2 "贞孝坊")
                :ARG0-of (s22j / 位于-01
                    :ARG1 (s22k / city-district
                        :name (s22l / name :op1 "大甲区")
                        :part-of (s22m / city
                            :name (s22n / name :op1 "台中市")))
                    :aspect state))
            :op2 (s22o / building
                :name (s22p / name :op1 "黄氏" :op2 "节孝坊")
                :ARG0-of (s22q / 位于-01
                    :ARG1 (s22r / park
                        :name (s22s / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22t / city
                            :name (s22u / name :op1 "台北市")))
                    :aspect state)))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / contrast-91
    :ARG1 (s23b / exist-91
        :ARG1 (s23c / city
            :name (s23d / name :op1 "厦门市")
            :part-of (s23e / province
                :name (s23f / name :op1 "福建省")))
        :ARG2 (s23g / 牌坊
            :quant 11
            :unit (s23h / 座)
            :mod (s23i / 总共)
            :mod (s23j / 贞孝)
            :mod (s23k / 节烈))
        :temporal (s23l / 现在)
        :mod (s23m / 还)
        :aspect state)
    :ARG2 (s23n / exist-91
        :ARG1 (s23o / province
            :name (s23p / name :op1 "湖南省"))
        :ARG2 (s23q / 牌坊
            :quant 1
            :unit (s23r / 座)
            :mod (s23s / 至少))
        :aspect state)
    :ARG1-of (s23t / have-source-91
        :ARG2 (s23u / 报道-01
            :ARG0 (s23v / newspaper
                :name (s23w / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23x / date-entity
                :year 2013)
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24b / 社会
        :mod (s24c / 现代))
    :ARG1 (s24d / and
        :op1 (s24e / 束缚-01
            :ARG0 (s24f / 牌坊
                :mod (s24g / 贞节))
            :ARG1 (s24h / 自由
                :possessor (s24i / 女子))
            :aspect state)
        :op2 (s24j / identity-91
            :ARG1 s24f
            :ARG2 (s24k / 糟粕
                :possessor (s24l / 社会
                    :mod (s24m / 封建)))
            :aspect state))
    :mod (s24n / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / 认为-01
    :ARG0 (s25b / 学者
        :mod (s25c / 现代)
        :quant (s25d / 有))
    :ARG1 (s25e / and
        :op1 (s25f / identity-91
            :ARG1 (s25g / 贞节牌坊)
            :ARG2 (s25h / 工具
                :purpose (s25i / 炫耀-01
                    :ARG0 (s25j / 人家
                        :mod (s25k / 大户)
                        :mod (s25l / 富有))
                    :ARG1 (s25m / 地位
                        :possessor s25j
                        :mod (s25n / 显赫))
                    :aspect habitual))
            :mod (s25o / 其实)
            :aspect state)
        :op2 (s25p / 关怀-01
            :polarity -
            :ARG0 s25j
            :ARG1 (s25q / 妇女
                :ARG0-of (s25r / 守节-01
                    :aspect state))
            :mod (s25s / 真正)
            :aspect state))
    :mod (s25t / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1b)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2a)
               (document-creation-time :overlap s3a)
               (document-creation-time :overlap s4a)
               (document-creation-time :before s5b)
               (document-creation-time :before s5j)
               (document-creation-time :before s5s)
               (document-creation-time :before s6a)
               (document-creation-time :before s7a)
               (document-creation-time :before s8a)
               (s8i :before s8b)
               (document-creation-time :before s9a)
               (s9h :before s9a)
               (document-creation-time :before s10b)
               (document-creation-time :before s11a)
               (s11g :before s11a)
               (document-creation-time :before s12s)
               (s12s :contained s12b)
               (s12b :before s12e)
               (document-creation-time :overlap s13b)
               (document-creation-time :before s13s)
               (s13s :contained s13l)
               (document-creation-time :overlap s14b)
               (document-creation-time :overlap s14f)
               (document-creation-time :overlap s15b)
               (document-creation-time :overlap s15j)
               (document-creation-time :overlap s16b)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s17b)
               (document-creation-time :overlap s18b)
               (s18b :before s18g)
               (s18g :before s18m)
               (s18m :overlap s18p)
               (document-creation-time :before s19b)
               (document-creation-time :before s19t)
               (document-creation-time :before s20p)
               (s20p :contained s20b)
               (document-creation-time :overlap s21b)
               (document-creation-time :overlap s21j)
               (document-creation-time :overlap s22f)
               (document-creation-time :before s23x)
               (document-creation-time :overlap s23b)
               (document-creation-time :overlap s23n)
               (document-creation-time :overlap s24a)
               (document-creation-time :overlap s25a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s2a)
            (author :full-affirmative s3a)
            (author :full-affirmative s3b)
            (author :full-affirmative s3n)
            (author :full-affirmative s4a)
            (author :full-affirmative s4b)
            (author :full-affirmative s4m)
            (author :full-affirmative s5b)
            (author :full-affirmative s5j)
            (author :full-affirmative s5s)
            (author :full-affirmative s6a)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s9a)
            (author :full-affirmative s9h)
            (author :full-affirmative s10b)
            (author :full-affirmative s11a)
            (author :full-affirmative s11g)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s13b)
            (author :full-affirmative s13l)
            (author :full-affirmative s14b)
            (author :full-affirmative s14f)
            (author :full-affirmative s15b)
            (author :full-affirmative s15j)
            (author :full-affirmative s15n)
            (author :full-affirmative s16b)
            (author :neutral-affirmative s16i)
            (author :neutral-affirmative s16n)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s18b)
            (author :full-affirmative s18g)
            (author :full-affirmative s18m)
            (author :full-affirmative s18p)
            (author :full-affirmative s19b)
            (author :full-affirmative s19t)
            (author :full-affirmative s20b)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s22f)
            (author :full-affirmative s23b)
            (author :full-affirmative s23n)
            (author :full-affirmative s24a)
            (author :full-affirmative s24e)
            (author :full-affirmative s24j)
            (author :full-affirmative s25a)
            (author :full-affirmative s25f)
            (author :full-negative s25p))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s5l)
            (s5l :same-entity s6b)
            (s6b :same-entity s7h)
            (s7h :same-entity s8t)
            (s8t :same-entity s12f)
            (s12f :same-entity s13c)
            (s13c :same-entity s14d)
            (s14d :same-entity s17c)
            (s17c :same-entity s24f)
            (s24f :same-entity s25g)
            (s5d :same-entity s7r)
            (s7r :same-entity s9d)
            (s9d :same-entity s11d)
            (s3o :same-entity s10c)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 旌表 :mod 贞节; 制度 :place 社会
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; 制度 :mod 贞节; 制度 :possessor 社会; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 女性; 行为 :mod 守节; 行为 :mod 守孝; 表扬-01 :aspect habitual; 用于-01 :aspect state; identity-91 :aspect state ... (2 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; 区分-02 :mod 亦; 区分-02 :aspect performance; have-cause-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 不同-01 :mod 均; 不同-01 :aspect state
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (8 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝 ... (13 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代
  you have, the gold does not: 兴建-01 :era 二代; 二代; 二代 :mod 明清
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 拨发-01 :purpose 兴建-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (4 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 用以-01 :ARG0 银两; 用以-01; 用以-01 :ARG1 兴建-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用以-01 :aspect performance; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 1 ... (12 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 建-01 :aspect process; 有限-01 :temporal 最后; 有限-01 :aspect state; consecutive :ARG2 达到-01; 达到-01 :mod 彰显-01; 彰显-01 :aspect performance
  you have, the gold does not: 设立-01 :place 各地; 各地; 各地 :part country; 设立-01 :mod 最后; have-cause-91 :ARG2 达到-01; 效果 :mod 彰显-01; 彰显-01 :aspect state; 达到-01 :cause 有限-01; 建-01 :aspect performance
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and ... (6 more)
  you have, the gold does not: 要求-02 :ARG1 习惯; 恪守-01 :aspect habitual; 要求-02 :aspect habitual; 冲击-01 :cause 倡议; 倡议; 引发-01 :ARG1 倡议; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 遭到-01 :temporal 不久
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect activity
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国; 现存-01 :aspect state ... (7 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; 考查-01 :aspect performance; 牌坊 :quant 1; 牌坊 :mod 现存; 现存; 考证-00 :ARG1 牌坊; 考证-00; 考证-00 :ARG1 时间; 考证-00 :aspect state; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈 ... (10 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01 ... (6 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; county :part human-settlement; county :mod 该; and :op2 建-01 ... (9 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state; 刻-01 :ARG1 四字; 四字; 四字 :mod "节励松筠" ... (4 more)
  you have, the gold does not: 刻-01 :ARG1 字; 字; 字 :quant 4; 题写-01 :ARG1 字; 题写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统; 总统 :mod 大; 大; 总统 :ord ordinal-entity ... (7 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 地区 :quant 各; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 因应-01; 地区 :mod 各; 不同-01 :mod 略; 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般 ... (1 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (19 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦 旌 节 孝"; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 节妇; 事迹 :mod 资料; 事迹 :mod 相 ... (8 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :aspect performance; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; 兴建-01 :aspect process; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 得到-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00 :aspect performance ... (3 more)
  you have, the gold does not: and; and :op1 掌控-01; 掌控-01 :aspect habitual; and :op2 consecutive; consecutive :op1 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 查访-01 :aspect habitual; 报告-01 :aspect habitual; consecutive :op2 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG1 奏请-00; 奏请-00 :aspect habitual; 上报-01 :aspect habitual
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 建坊-00 :affectee 人 ... (15 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect performance; and :op2 立-01; 立-01 :ARG1 碑; 碑; 立-01 :affectee 人; 立-01 :aspect performance ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91 :ARG1 implicit-predicate; implicit-predicate; 撰写-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person; individual-person :name name; 惨死-01 :ARG0 name ... (7 more)
  you have, the gold does not: 撰写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 organization; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee person; person; person :name name; person :mod 寡妇; 惨死-00 :ARG0 寡妇; 惨死-00; 惨死-00 :place city ... (6 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; include-91 :ARG2 牌坊; include-91; include-91 :ARG1 building; building; building :name name; 位于-01 :ARG1 building; name ... (3 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name ... (10 more)
  you have, the gold does not: 有名-01 :ARG1 牌坊; 有名-01; 有名-01 :aspect state; and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state ... (12 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (8 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; contrast-91 :ARG2 exist-91; exist-91; exist-91 :ARG1 province; exist-91 :ARG2 牌坊; exist-91 :aspect state ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 学者 :quant 有; 有; 认为-01 :ARG1 and; and; and :op1 identity-91; 地位 :possessor 人家; 炫耀-01 :aspect activity; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 贞节牌坊; 关怀-01 :aspect activity
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (105 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 用于-01(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :overlap 不同-01(s4)); (区分-02(s4) :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :before 追溯-02(s5)); (追溯-02(s5) :overlap 记载-01(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (author :full-affirmative 记载-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (identity-91(s7) :overlap 拨发-01(s7)); (拨发-01(s7) :overlap 用以-01(s7)); (拨发-01(s7) :before 兴建-01(s7)); (identity-91(s7) :overlap 表扬-01(s7)) ... (90 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 旌表 :mod 贞节
  you have, the gold does not: 衍生-01 :ARG0 产物; 衍生-01; 衍生-01 :aspect state; 制度 :mod 贞节; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; and :op1 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect habitual; and :op2 守孝-00 ... (10 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 同-00 :polarity -; 同-00 :mod 均 ... (1 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; 区分-02 :mod 亦; 区分-02 :aspect state; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 不同-01 :mod 均; 不同-01 :aspect state ... (1 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (12 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝 ... (17 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代
  you have, the gold does not: 兴建-01 :era 二代; 二代; 二代 :mod 明清
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 拨发-01 :purpose 兴建-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 用以-01 :ARG0 银两; 用以-01; 用以-01 :ARG1 兴建-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用以-01 :aspect state; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 1 ... (11 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 有限-01 :temporal 最后 ... (7 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :place 各地; 各地; 各地 :part country; have-reason-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 效果 :topic 彰显-01; and :op1 守节-01; 守节-01; and :op2 守孝-00; 守孝-00; 彰显-01 :aspect state ... (6 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect state
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and ... (6 more)
  you have, the gold does not: 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 恪守-01 :aspect habitual; 要求-02 :aspect habitual; 遭到-01 :cause 倡议; 倡议; 引发-01 :ARG1 倡议; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女 ... (1 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod 最后; 最后; 牌坊 :mod and; 现存-01 :place 中国; 中国; 考证-01 :mod 可; 可 ... (2 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; 考查-01 :aspect performance; 牌坊 :quant 1; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; have-degree-91 :ARG1 牌坊; have-degree-91; have-degree-91 :ARG2 后; 后; have-degree-91 :ARG3 最 ... (12 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (3 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (6 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二 ... (9 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 放上-01; contrast-91 :ARG2 刻有-01; 刻有-01; 刻有-01 :ARG1 石匾; 刻有-01 :ARG2 字; 字; 字 :quant 4; 字 :mod string-entity; string-entity; string-entity :value "节励松筠"; 题写-01 :ARG1 字; 题写-01 :ARG0 person; person ... (12 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; contrast-01 :ARG2 and-contrast; and-contrast ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :cause 因应; 因应; 因应 :op1 地区; 地区 :mod 各; 不同-01 :degree 略有; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式 ... (2 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (19 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; 常用-00 :ARG1 字; 常用-00; 常用-00 :aspect habitual; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 资料; 事迹 :mod 节妇 ... (7 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; 兴建-01 :aspect process; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 ... (6 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect process; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 查访-01 :aspect habitual; 报告-01 :aspect habitual; consecutive :op3 and; and; and :op1 上报-00; 上报-00 ... (6 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (12 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 旌表; 褒扬-00 :ARG1 人; 褒扬-00; 褒扬-00 :aspect performance; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :affectee thing; thing; thing :refer-person 3rd ... (13 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91 :ARG1 implicit-predicate; implicit-predicate; 撰写-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person ... (9 more)
  you have, the gold does not: 撰写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee person; person; person :name name; person :mod 寡妇; 惨死-00 :ARG1 寡妇 ... (8 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; include-91 :ARG1 building; include-91; include-91 :ARG2 牌坊 ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (8 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (9 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (8 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; contrast-91 :ARG2 exist-91; exist-91; exist-91 :ARG1 province; exist-91 :ARG2 牌坊; exist-91 :aspect state ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 学者 :quant 有; 有; 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 守节-01 :ARG0 妇女; 守节-01; 守节-01 :aspect state ... (1 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)) ... (118 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :overlap have-reason-91(s3)); (author :full-affirmative have-reason-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap have-reason-91(s4)); (author :full-affirmative have-reason-91(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (旌表(s5) :same-entity 旌表(s7)); (document-creation-time :before have-reason-91(s8)); (达到-01(s8) :before 设立-01(s8)); (author :full-negative 达到-01(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (建立-01(s9) :before 实行-01(s9)); (旌表(s7) :same-entity 旌表(s9)); (document-creation-time :before 遭到-01(s10)); (社会(s3) :same-entity 习惯(s10)); (执政-01(s11) :before 废除-01(s11)); (旌表(s9) :same-entity 旌表(s11)); (document-creation-time :before date-entity(s12)) ... (33 more)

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
            :place (s1k / country
                :name (s1kn / name :op1 "加拿大"))
            :quant 1
            :unit (s1u / 间)
            :mod (s1s / 收费))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :temporal (s1d / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1o / 设-01
        :ARG0 s1c
        :ARG1 (s1p / 时段
            :mod (s1j / 节目
                :medium (s1a2 / and
                    :op1 (s1l2 / language
                        :name (s1l2n / name :op1 "韩语"))
                    :op2 (s1l3 / language
                        :name (s1l3n / name :op1 "越南语")))))
        :aspect habitual))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :ARG2-of (s2o / have-org-role-92
                :ARG1 (s2t / 台
                    :mod (s2m / 该))
                :aspect state)
            :ARG1-of (s2d / have-degree-91
                :ARG2 (s2da / 大)
                :ARG3 (s2db / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2z / identity-91
                :ARG2 (s2u / 公司
                    :mod (s2s / 子)
                    :part (s2c2 / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团"))))
            :aspect state)
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2h / 总部
            :possessor s2c)
        :ARG2 (s2r / city
            :name (s2rn / name :op1 "列治文")
            :part-of (s2g2 / local-region
                :name (s2gn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2p / province
                    :name (s2pn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设有-01
        :ARG0 s2c
        :ARG1 (s2b / 分部)
        :ARG2 (s2y / city
            :name (s2yn / name :op1 "列治文山")
            :part-of (s2g3 / local-region
                :name (s2g3n / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2p2n / name :op1 "安大略省"))))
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
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3c
        :ARG2 (s3b / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :ARG1-of (s3p / 播放-01
                    :manner (s3d / 标清)
                    :aspect habitual)
                :ARG1-of (s3i2 / identity-91
                    :ARG2 (s3tt / 台
                        :quant 1)
                    :aspect state))
            :op2 (s3h / broadcast-program
                :name (s3hn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3p2 / 播放-01
                    :manner (s3g / 高清)
                    :aspect habitual)))
        :mod (s3f / 分别)
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :place (s3q / 全国)
        :instrument (s3e / and
            :op1 (s3e1 / 有线电视)
            :op2 (s3e2 / 宽带电视)
            :op3 (s3e3 / 卫星电视))
        :aspect habitual)
    :op4 (s3p3 / 播放-01
        :ARG1 s3h
        :temporal (s3w / 初期
            :op1 (s3k / 启-01
                :ARG1 (s3k2 / 播-01
                    :ARG1 s3h
                    :aspect habitual)
                :aspect performance))
        :place (s3y / 系统
            :mod (s3y2 / 宽带电视)
            :possessor (s3bc / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4h / 频道
            :quant 2
            :unit (s4u / 条)
            :part-of (s4c / company
                :name (s4cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s4m / 频道
            :mod (s4z / 主)
            :part-of (s4n / company
                :name (s4nn / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4r / have-rel-role-92
                    :ARG2 s4c
                    :ARG3 (s4s / 姊妹台))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4h
        :place (s4q / 全国)
        :mod (s4g / 各自)
        :manner (s4x / 讯号
            :mod (s4t / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :polarity -
        :ARG0 s4c
        :ARG1 (s4v / and
            :op1 (s4v1 / 版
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
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5v / city
            :name (s5vn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / consecutive
    :op1 (s6c / 创办-01
        :ARG0 (s6p / person
            :name (s6pn / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6m / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod (s6z / 地区性)
            :mod (s6s / 收费)
            :mod (s6e / 电视)
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6o / government-organization
                    :name (s6on / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6i / identity-91
                        :ARG2 (s6r / crtc)))
                :aspect performance))
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6k / 启-01
        :ARG1 (s6b / 播-01
            :ARG0 s6t
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7b / 广播-01
            :ARG0 (s7c / company
                :name (s7n / name :op1 "世界" :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province
            :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7c
        :ARG1 (s7g / 社群
            :mod (s7z / 少数族裔)
            :place (s7y / 省内))
        :medium (s7u / 语言
            :example (s7e / and
                :op1 (s7e1 / language
                    :name (s7e1n / name :op1 "粤语"))
                :op2 (s7e2 / language
                    :name (s7e2n / name :op1 "国语"))
                :op3 (s7e3 / language
                    :name (s7e3n / name :op1 "旁遮普语"))))
        :aspect habitual)
    :op3 (s7d / 设-01
        :ARG1 (s7h / 总部
            :possessor s7c)
        :ARG2 (s7r / road
            :name (s7rn / name :op1 "市甘比街")
            :part-of (s7v / city
                :name (s7vn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8t / 台
            :mod (s8m / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d0 / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8s / 收费
            :mod (s8z / 定义户))
        :aspect state)
    :op3 (s8c / 取消-01
        :ARG1 (s8x / 限制
            :mod (s8m2 / 此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9p / 牌照
            :mod (s9q / 全国性)
            :mod (s9z / 中文)
            :mod (s9sf / 收费)
            :mod (s9e / 电视))
        :ARG2 (s9c / government-organization
            :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9g / 批-01
        :ARG0 (s9o / 当局)
        :ARG1 (s9y / 予-01
            :ARG1 (s9p2 / 牌照
                :mod (s9m / 此))
            :ARG2 (s9k / company
                :name (s9kn / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9f / 创办-01
                    :ARG0 (s9r / person
                        :name (s9rn / name :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-92
                            :ARG2 (s9r2 / person
                                :name (s9r2n / name :op1 "章小蕙"))
                            :ARG3 (s9fa / 父)))
                    :place (s9t / city
                        :name (s9tn / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9j / 简称-01
                    :ARG2 (s9ab / 中文电视))))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10j / 见-01
        :ARG0 (s10d / 当局)
        :ARG1 (s10h / 处于-01
            :ARG0 (s10y / 广播
                :medium (s10zl / language
                    :name (s10zn / name :op1 "中文"))
                :mod (s10e / 电视)
                :place (s10k / country
                    :name (s10kn / name :op1 "加拿大")))
            :ARG1 (s10st / 阶段
                :mod (s10qb / 起步))
            :temporal (s10dn / 当年)
            :aspect state)
        :aspect state)
    :op2 (s10r / have-reason-91
        :ARG1 (s10c / and
            :op1 (s10i / 加入-02
                :ARG0 s10d
                :ARG1 (s10tk / 条款)
                :ARG2 (s10p / 牌照
                    :possessor (s10zc / company
                        :name (s10zcn / name :op1 "中文" :op2 "电视")))
                :aspect performance)
            :op2 (s10l / 限制-02
                :ARG0 s10d
                :ARG1 (s10t / 台
                    :mod (s10m / 该))
                :ARG2 (s10lg / 落地-00
                    :polarity -
                    :ARG0 s10t
                    :place (s10v / province
                        :name (s10vn / name :op1 "卑诗省"))
                    :temporal (s10n / 内
                        :op1 (s10q / temporal-quantity
                            :quant 2
                            :unit (s10u / 年)
                            :mod (s10af / 后
                                :op1 (s10qi / 启-01
                                    :ARG1 (s10qb2 / 播-01
                                        :aspect habitual)
                                    :aspect performance))))
                    :aspect process)
                :aspect performance)
            :op3 (s10ln / 令-01
                :ARG0 s10l
                :ARG1 (s10w / company
                    :name (s10wn / name :op1 "世界" :op2 "电视"))
                :ARG2 (s10mn / 维持-01
                    :ARG0 s10w
                    :ARG1 (s10st2 / 地位
                        :mod (s10tv / 电视台
                            :mod (s10zw / 中文)
                            :mod (s10only / 唯一)
                            :place (s10pv / 省内)))
                    :aspect state)
                :aspect performance))
        :ARG2 (s10b / 认为-01
            :ARG0 s10d
            :ARG1 (s10s / 支持-01
                :polarity -
                :ARG0 (s10dq / 地区
                    :mod (s10vc / city
                        :name (s10vcn / name :op1 "温哥华")))
                :ARG1 (s10tt / 电视台
                    :quant 2
                    :unit (s10ut / 间)
                    :mod (s10zz / 中文)
                    :ARG0-of (s10cp / 竞争-01
                        :mod (s10xg / 相互)
                        :aspect state))
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11g / and
        :op1 (s11c / company
            :name (s11cn / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11p / person
                :name (s11pn / name :op1 "冯永发")
                :ARG1-of (s11h / have-role-91
                    :ARG3 (s11b / 商人))
                :mod (s11hq / 华裔)
                :place (s11vc / city
                    :name (s11vn / name :op1 "温哥华")))
            :mod (s11lx / 旗下))
        :op2 (s11t / company
            :name (s11tn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11x / and
        :op1 (s11s / 斥资-00
            :ARG0 s11g
            :ARG1 (s11m / monetary-quantity
                :quant 9250000
                :unit (s11u / 加元))
            :purpose (s11r / 收购-01
                :ARG0 s11g
                :ARG1 (s11z / 资产
                    :possessor (s11zc / company
                        :name (s11zn / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :aspect process)
        :op2 (s11r2 / 收购-01
            :ARG0 s11g
            :ARG1 (s11gt / company
                :name (s11gn / name :op1 "国泰" :op2 "电视"))
            :extent (s11m2 / monetary-quantity
                :quant 3800000
                :unit (s11u2 / 元))
            :temporal (s11tm / 同时)
            :aspect process))
    :temporal (s11d / date-entity :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12g / 获-01
        :ARG0 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :ARG1 (s12p / 批准-01
            :ARG0 (s12c / government-organization
                :name (s12cn / name :op1 "CRTC"))
            :aspect performance)
        :temporal (s12h / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12f / 分别)
        :aspect performance)
    :op2 (s12r / and
        :op1 (s12r1 / 改组-01
            :ARG1 (s12l1 / 牌照
                :mod (s12z / 地区性)
                :mod (s12e / 电视)
                :ARG0-of (s12s1 / 属-02
                    :ARG1 (s12gt / company
                        :name (s12gn / name :op1 "国泰" :op2 "电视"))
                    :mod (s12y1 / 原)))
            :end-state (s12cc / company
                :name (s12ccn / name :op1 "城市" :op2 "电视"))
            :aspect performance)
        :op2 (s12r2 / 改组-01
            :ARG1 (s12l2 / 牌照
                :mod (s12q / 全国性)
                :mod (s12e2 / 电视)
                :ARG0-of (s12s2 / 属-02
                    :ARG1 (s12zc / company
                        :name (s12zn / name :op1 "中文" :op2 "电视"))
                    :mod (s12y2 / 原)))
            :end-state (s12nc / company
                :name (s12nn / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect performance)
        :mod (s12m / 亦)
        :temporal (s12sy / 随后)))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13k / 继续-01
            :ARG1 (s13l / 限于-02
                :ARG0 (s13c / company
                    :name (s13cn / name :op1 "城市" :op2 "电视"))
                :ARG1 (s13i / 以内
                    :op1 (s13p / province
                        :name (s13pn / name :op1 "卑诗省")))
                :ARG2 (s13w / 广播-01
                    :ARG0 s13c
                    :aspect habitual))
            :temporal (s13h / 后
                :op1 (s13g / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13i2 / identity-91
            :ARG1 (s13y / 语言
                :mod (s13f / 服务)
                :mod (s13z / 主要))
            :ARG2 (s13e / and
                :op1 (s13e1 / language
                    :name (s13e1n / name :op1 "粤语"))
                :op2 (s13e2 / language
                    :name (s13e2n / name :op1 "普通话")))
            :aspect state)
        :op3 (s13s / 开始-01
            :ARG0 s13c
            :ARG1 (s13b2 / 播放-01
                :ARG0 s13c
                :ARG1 (s13j / 节目
                    :possessor (s13t / company
                        :name (s13tn / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect process))
    :ARG2 (s13m / 制作-01
        :ARG0 s13c
        :ARG1 (s13j2 / 节目
            :mod (s13bd / 本地)
            :quant (s13q / 一些))
        :mod (s13ye / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14g / company
        :name (s14gn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14g
        :ARG1 (s14c / company
            :name (s14cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14rn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :purpose (s14f / 发展-01
        :ARG0 s14g
        :ARG1 (s14t / company
            :name (s14tn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14z / 集中)
        :aspect performance)
    :temporal (s14d / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15rn / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15t / 转型-01
            :ARG0 (s15z / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 电视台
                :mod (s15u / 有线))
            :end-state (s15d / 频道
                :mod (s15m / 地面)
                :mod (s15g / 广播))
            :aspect process)
        :op2 (s15j / 加入-02
            :ARG0 s15r
            :ARG1 (s15v / 电视节目
                :quant 11
                :unit (s15k / 种)
                :medium (s15l / 语言))
            :ARG2 s15z
            :aspect process))
    :temporal (s15x / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG2 (s16a / and
        :op1 (s16g / 改变-01
            :ARG0 (s16x / company
                :name (s16xn / name :op1 "新" :op2 "时代"))
            :ARG1 (s16c / 初衷)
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
                            :name (s16tn / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16u / 听证会
                :mod (s16o / government-organization
                    :name (s16on / name :op1 "CRTC")))
            :aspect performance)
        :op3 (s16k / 告吹-00
            :ARG0 (s16p / 计划)
            :cause s16s
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17g / 改革-01
        :ARG0 (s17c / company
            :name (s17cn / name :op1 "城市" :op2 "电视"))
        :mod (s17z / 再度)
        :cause (s17i / 增加-01
            :ARG1 (s17m / 移民
                :ARG0-of (s17l / 来自-01
                    :ARG1 (s17e / and
                        :op1 (s17k / country
                            :name (s17kn / name :op1 "中国"))
                        :op2 (s17t / country-region
                            :name (s17tn / name :op1 "台湾"))))
                :ARG0-of (s17s / 操-01
                    :ARG1 (s17p / language
                        :name (s17pn / name :op1 "普通话"))))
            :mod (s17y / 逐渐)
            :aspect process)
        :aspect performance)
    :op2 (s17h / 转型-01
        :ARG0 s17c
        :end-state (s17f / 频道
            :quant 1
            :unit (s17u / 个)
            :mod (s17q / 全)
            :mod (s17p2 / language
                :name (s17p2n / name :op1 "普通话")))
        :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
        :aspect performance)
    :op3 (s17v / 改为-01
        :ARG1 (s17o / 对象)
        :source (s17x / 移民
            :mod (s17hk / city
                :name (s17hn / name :op1 "香港"))
            :ARG0-of (s17j / 讲-01
                :ARG1 (s17yy / language
                    :name (s17yn / name :op1 "粤语"))))
        :ARG2 (s17w / and
            :op1 (s17w1 / 移民
                :mod (s17k2 / country
                    :name (s17k2n / name :op1 "中国"))
                :ARG0-of (s17j2 / 讲-01
                    :ARG1 (s17p3 / language
                        :name (s17p3n / name :op1 "普通话"))))
            :op2 (s17w2 / 移民
                :mod (s17t2 / country-region
                    :name (s17t2n / name :op1 "台湾"))
                :ARG0-of (s17j3 / 讲-01
                    :ARG1 s17p3)))
        :aspect performance)
    :op4 (s17n / 改为-01
        :ARG1 s17c
        :ARG2 (s17b / 播放-01
            :ARG0 s17c
            :ARG1 (s17r / 节目
                :ARG1-of (s17zz / 制作-01
                    :ARG0 (s17tv / 电视台
                        :place (s17bb / and
                            :op1 (s17bc / country-region
                                :name (s17bcn / name :op1 "中国" :op2 "大陆"))
                            :op2 (s17bt / country-region
                                :name (s17btn / name :op1 "台湾"))))
                    :aspect habitual))
            :aspect habitual)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG0 (s18n / company
            :name (s18nn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18m / 市场
            :mod (s18e / 电视)
            :possessor (s18y / 移民
                :mod (s18h / city
                    :name (s18hn / name :op1 "香港"))
                :medium (s18l / language
                    :name (s18ln / name :op1 "粤语"))))
        :aspect performance)
    :op2 (s18g / 调往-01
        :ARG1 (s18j / 节目
            :part-of (s18b / 部分
                :mod (s18x / 小))
            :possessor (s18t / company
                :name (s18tn / name :op1 "香港" :op2 "亚洲" :op3 "电视")))
        :ARG2 s18n
        :mod (s18z / 亦)
        :purpose (s18p / 播放-01
            :ARG0 s18n
            :ARG1 s18j
            :aspect habitual)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :source (s19e / 电视
            :mod (s19z / 地区性)
            :mod (s19s / 收费))
        :ARG2 (s19e2 / 电视
            :mod (s19q / 全国性)
            :mod (s19s2 / 收费))
        :aspect process)
    :ARG2 (s19o / government-organization
        :name (s19on / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20c / company
            :name (s20cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20b / 播放-01
            :ARG0 s20c
            :place (s20q / 全国)
            :aspect habitual)
        :mod (s20y / 亦)
        :temporal (s20d2 / date-entity :year 2001 :season (s20z / 秋季))
        :aspect process))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21h / 总部
            :possessor (s21t / 台
                :mod (s21g / 该))
            :place (s21v / city
                :name (s21vn / name :op1 "温哥华")
                :part-of (s21w / country-region
                    :name (s21wn / name :op1 "加西"))))
        :ARG2 (s21l / building
            :name (s21ln / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21s / 属-02
                :ARG0 (s21j / company
                    :name (s21jn / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21tg / 同)))
        :source (s21o / 旧址
            :place (s21r / road
                :name (s21rn / name :op1 "百老汇" :op2 "西街")
                :part-of (s21v2 / city
                    :name (s21v2n / name :op1 "温哥华"))))
        :companion (s21c / company
            :name (s21cn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21p / 采用-01
        :ARG0 s21h
        :ARG1 (s21y / 摄影用具
            :mod (s21z / 数码制式))
        :mod (s21q / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22s / 申请-01
        :ARG0 (s22c / company
            :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22g / 创办-01
            :ARG0 s22c
            :ARG1 (s22p / 频道
                :mod (s22m / 另)
                :quant 1
                :unit (s22u / 条)
                :mod (s22q / 全国性)
                :mod (s22sf / 收费)
                :mod (s22e / 电视))
            :aspect process)
        :ARG2 (s22o / government-organization
            :name (s22on / name :op1 "CRTC"))
        :manner (s22t / broadcast-program
            :name (s22tn / name :op1 "Talentvision" :op2 "II"))
        :temporal (s22d / date-entity :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22p
        :ARG1 (s22j / 节目
            :medium (s22l / language
                :name (s22ln / name :op1 "普通话")))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请)
        :mod (s23z / 曾)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23k / 启-01
        :polarity -
        :ARG1 (s23b2 / 播-01
            :ARG0 (s23t / 台
                :mod (s23m / 该))
            :aspect habitual)
        :mod (s23y / 一直)
        :aspect endeavor))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24x / company
            :name (s24xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24c / 创办-01
            :ARG0 s24x
            :ARG1 (s24t / broadcast-program
                :name (s24tn / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (s24z / 遂)
        :mod (s24r / 重新)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 (s24s2 / 申请)
        :mod (s24y / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24k / 启-01
        :ARG1 (s24b / 播-01
            :ARG0 s24t
            :manner (s24m / broadcast-program
                :name (s24mn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
            :aspect habitual)
        :mod (s24q / 再)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25h / 频道
            :mod (s25z / 主)
            :part-of (s25c / company
                :name (s25cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25d / 电视剧
            :quant 3
            :unit (s25u / 套))
        :temporal (s25x / 现时)
        :frequency (s25f / 每天)
        :mod (s25m / 重点)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25d
        :ARG2 (s25e / and
            :op1 (s25e1 / country-region
                :name (s25e1n / name :op1 "中国" :op2 "大陆"))
            :op2 (s25e2 / country-region
                :name (s25e2n / name :op1 "台湾")))
        :mod (s25y / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧
        :mod (s26m / 该)
        :quant 3
        :unit (s26u / 文件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26q / temporal-quantity
            :quant 1
            :unit (s26y / 天)))
    :mod (s26z / 亦)
    :purpose (s26g / 配合-01
        :ARG1 (s26f / 覆盖-01
            :ARG0 (s26t / 台
                :mod (s26tm / 该))
            :ARG1 (s26l / 两岸
                :mod (s26dx / 东西))
            :instrument (s26x / 讯号
                :mod (s26dy / 单一))
            :aspect habitual)
        :aspect performance)
    :purpose (s26i / 迎合-01
        :ARG1 (s26v / 观众
            :mod (s26s / 时区
                :mod (s26b / 不同)))
        :aspect performance)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27z / 自制-01
        :ARG0 (s27c / company
            :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27j / 节目
            :mod (s27e / 电视))
        :mod (s27y / 亦)
        :purpose (s27m / 满足-01
            :ARG2 (s27t / 条款
                :mod (s27b / 本地)
                :mod (s27zh / 制作)
                :ARG1-of (s27d / 定下-01
                    :ARG0 (s27o / government-organization
                        :name (s27on / name :op1 "CRTC"))))
            :aspect performance)
        :aspect habitual)
    :ARG2 (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27j2 / 节目
            :mod (s27e2 / 电视))
        :source (s27h / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28j / 节目
            :mod (s28z / 自制)
            :mod (s28x / 新闻)
            :possessor (s28c / company
                :name (s28cn / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28i0 / identity-91
                :ARG2 (s28b / broadcast-program
                    :name (s28bn / name :op1 "晚间" :op2 "新闻"))))
        :temporal (s28t0 / 现时)
        :temporal (s28d / date-entity :time (s28h / h19m30))
        :frequency (s28f / 每晚)
        :aspect habitual)
    :op2 (s28i / identity-91
        :ARG1 (s28l / 长度
            :possessor s28j
            :temporal (s28w / 工作日))
        :ARG2 (s28q / temporal-quantity
            :quant 1
            :unit (s28u / 小时))
        :aspect state)
    :op3 (s28i2 / identity-91
        :ARG1 (s28l2 / 长度
            :possessor s28j
            :temporal (s28w2 / 周末))
        :ARG2 (s28q2 / temporal-quantity
            :quant 0.5
            :unit (s28u2 / 小时))
        :aspect state)
    :op4 (s28r / 回放-00
        :ARG1 s28j
        :temporal (s28t / and
            :op1 (s28d2 / date-entity :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity :weekday (s28k / 星期六) :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity :weekday (s28r2 / 星期日) :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29z / 直播室
            :part-of (s29b / building
                :name (s29bn / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29e / and
            :op1 (s29p1 / person
                :name (s29p1n / name :op1 "邱荣"))
            :op2 (s29p2 / person
                :name (s29p2n / name :op1 "叶一滔"))
            :op3 (s29p3 / person
                :name (s29p3n / name :op1 "成松子")))
        :ARG1 (s29h / 主播)
        :manner (s29m / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company
            :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 节目
            :mod (s30x / 新闻)
            :possessor (s30e / and
                :op1 (s30e1 / company
                    :name (s30e1n / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30e2 / company
                    :name (s30e2n / name :op1 "TVBS")
                    :place (s30t / country-region
                        :name (s30tn / name :op1 "台湾")))))
        :instrument (s30k / 技术
            :mod (s30w / 卫星))
        :mod (s30y / 亦)
        :aspect habitual)
    :op2 (s30b / 播出-01
        :ARG0 s30c
        :ARG1 s30j
        :temporal (s30h / 时间
            :mod (s30l / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30q / 节目
            :mod (s30r / 种类
                :mod (s30o / 其它))
            :ARG0-of (s30g / 包括-01
                :ARG1 (s30f / and
                    :op1 (s30f1 / broadcast-program
                        :name (s30f1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30f2 / broadcast-program
                        :name (s30f2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30f3 / broadcast-program
                        :name (s30f3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30f4 / broadcast-program
                        :name (s30f4n / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30f5 / broadcast-program
                        :name (s30f5n / name :op1 "都市" :op2 "有约"))
                    :op6 (s30f6 / broadcast-program
                        :name (s30f6n / name :op1 "新" :op2 "枫采"))
                    :op7 (s30f7 / broadcast-program
                        :name (s30f7n / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30f8 / broadcast-program
                        :name (s30f8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30y2 / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / 介乎-01
        :ARG0 (s31p / 时段
            :mod (s31j / 节目
                :medium (s31l / language
                    :name (s31ln / name :op1 "韩语"))
                :possessor (s31c / company
                    :name (s31cn / name :op1 "城市" :op2 "电视"))))
        :ARG1 (s31r / range
            :op1 (s31d1 / date-entity :time (s31h1 / h10m00))
            :op2 (s31d2 / date-entity :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31i2 / 介乎-01
        :ARG0 (s31b / 播放-01
            :ARG1 (s31j2 / 节目
                :medium (s31l2 / language
                    :name (s31l2n / name :op1 "越南语")))
            :aspect habitual)
        :ARG1 (s31r2 / range
            :op1 (s31d3 / date-entity :time (s31h3 / h01m30))
            :op2 (s31d4 / date-entity :time (s31h4 / h04m00)))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1o)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2f)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3p3)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4p)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6d)
               (s6d :contained s6c)
               (s6c :before s6g)
               (s6g :before s6k)
               (document-creation-time :overlap s7l)
               (document-creation-time :overlap s7s)
               (document-creation-time :overlap s7d)
               (document-creation-time :before s8p)
               (document-creation-time :before s8l)
               (document-creation-time :before s8d)
               (s8d :contained s8c)
               (document-creation-time :before s9d)
               (s9d :contained s9s)
               (document-creation-time :before s9d2)
               (s9d2 :contained s9g)
               (s9d2 :contained s9f)
               (s9s :before s9g)
               (document-creation-time :before s10j)
               (s10j :overlap s10b)
               (s10b :before s10i)
               (s10i :overlap s10l)
               (s10l :before s10ln)
               (s10l :overlap s10lg)
               (document-creation-time :before s11d)
               (s11d :contained s11a)
               (s11a :before s11s)
               (s11s :overlap s11r2)
               (document-creation-time :before s12d1)
               (document-creation-time :before s12d2)
               (s12d1 :contained s12g)
               (s12g :before s12r1)
               (s12r1 :overlap s12r2)
               (s13g :before s13k)
               (s13k :overlap s13s)
               (s13k :overlap s13m)
               (document-creation-time :before s13g)
               (document-creation-time :before s14d)
               (s14d :contained s14a)
               (s14a :overlap s14s)
               (s14a :before s14f)
               (document-creation-time :before s15p)
               (s15p :before s15t)
               (s15p :before s15j)
               (document-creation-time :before s16g)
               (s16g :before s16s)
               (s16s :before s16k)
               (document-creation-time :before s17d)
               (s17d :contained s17h)
               (s17i :before s17g)
               (s17g :overlap s17h)
               (s17h :overlap s17v)
               (s17h :overlap s17n)
               (document-creation-time :before s18d)
               (s18d :overlap s18g)
               (document-creation-time :before s19d)
               (s19d :contained s19a)
               (document-creation-time :before s20d)
               (s20d :contained s20p)
               (document-creation-time :before s20d2)
               (s20d2 :contained s20k)
               (document-creation-time :before s21d)
               (s21d :contained s21m)
               (s21m :overlap s21p)
               (document-creation-time :before s22d)
               (s22d :contained s22s)
               (s22s :overlap s22b)
               (document-creation-time :before s23d)
               (s23d :contained s23p)
               (s23p :before s23k)
               (document-creation-time :before s24d)
               (s24d :contained s24s)
               (document-creation-time :before s24d2)
               (s24d2 :contained s24p)
               (document-creation-time :before s24d3)
               (s24d3 :contained s24k)
               (document-creation-time :overlap s25p)
               (document-creation-time :before s25g)
               (document-creation-time :overlap s26p)
               (s26p :overlap s26g)
               (s26p :overlap s26i)
               (document-creation-time :overlap s27z)
               (document-creation-time :overlap s27g)
               (document-creation-time :overlap s28p)
               (s28p :contained s28d)
               (document-creation-time :overlap s28i)
               (document-creation-time :overlap s28i2)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30i)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31i)
               (document-creation-time :overlap s31i2))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1o)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :full-affirmative s3r)
            (author :full-affirmative s3p3)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4e)
            (author :full-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7d)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8c)
            (author :full-affirmative s9s)
            (author :full-affirmative s9g)
            (author :full-affirmative s9f)
            (author :full-affirmative s10j)
            (author :full-affirmative s10b)
            (author :partial-negative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10l)
            (author :full-negative s10lg)
            (author :full-affirmative s10ln)
            (author :full-affirmative s10mn)
            (author :full-affirmative s11a)
            (author :full-affirmative s11s)
            (author :full-affirmative s11r2)
            (author :full-affirmative s12g)
            (author :full-affirmative s12r1)
            (author :full-affirmative s12r2)
            (author :full-affirmative s13k)
            (author :full-affirmative s13i2)
            (author :full-affirmative s13s)
            (author :full-affirmative s13m)
            (author :full-affirmative s14a)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16s)
            (author :full-affirmative s16w)
            (author :full-affirmative s16k)
            (author :full-affirmative s17g)
            (author :full-affirmative s17h)
            (author :full-affirmative s17v)
            (author :full-affirmative s17n)
            (author :full-affirmative s18d)
            (author :full-affirmative s18g)
            (author :full-affirmative s19a)
            (author :full-affirmative s20p)
            (author :full-affirmative s20k)
            (author :full-affirmative s21m)
            (author :full-affirmative s21p)
            (author :full-affirmative s22s)
            (author :full-affirmative s22b)
            (author :full-affirmative s23p)
            (author :full-negative s23k)
            (author :full-affirmative s24s)
            (author :full-affirmative s24p)
            (author :full-affirmative s24k)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26g)
            (author :full-affirmative s26i)
            (author :full-affirmative s27z)
            (author :full-affirmative s27g)
            (author :full-affirmative s28p)
            (author :full-affirmative s28i)
            (author :full-affirmative s28i2)
            (author :full-affirmative s28r)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s31i)
            (author :full-affirmative s31i2))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s5w :same-entity s7c)
            (s7c :same-entity s9w)
            (s9w :same-entity s10w)
            (s6t :same-entity s8t)
            (s8t :same-entity s13c)
            (s13c :same-entity s14c)
            (s14c :same-entity s15z)
            (s14c :same-entity s16t)
            (s16t :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22p :same-entity s23t)
            (s22c :same-entity s25c)
            (s25c :same-entity s26t)
            (s26t :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s6o :same-entity s9c)
            (s9c :same-entity s12c)
            (s12c :same-entity s16o)
            (s16o :same-entity s19o)
            (s19o :same-entity s22o)
            (s22o :same-entity s27o)
            (s2c2 :same-entity s11c)
            (s11c :same-entity s14g)
            (s14g :same-entity s16x)
            (s16x :same-entity s24x)
            (s9k :same-entity s10zc)
            (s10zc :same-entity s11zc)
            (s11zc :same-entity s12zc)
            (s4n :same-entity s12nc)
            (s12nc :same-entity s14t)
            (s14t :same-entity s18n)
            (s11gt :same-entity s12gt)
            (s9s :same-event s19a)
            (s19a :same-event s20s)
            (s22s :same-event s23s)
            (s24s :same-event s24s2)
            (s22t :same-entity s24t)
            (s3h :same-entity s24m)
            (s8x :same-event s8p)
            (s28j :same-entity s29j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大"))
            :quant 1
            :unit (s1u / 间)
            :mod (s1s / 收费))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :temporal (s1d / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1e / 设-01
        :ARG0 s1c
        :ARG1 (s1j / 时段
            :mod (s1g / 节目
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
            :ARG2-of (s2h / have-org-role-92
                :ARG1 (s2t / 该台))
            :ARG1-of (s2d / have-degree-91
                :ARG2 (s2l / 大)
                :ARG3 (s2z / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2s / 公司
                    :mod (s2m / 子)
                    :part (s2c2 / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2h2 / 总部
            :possessor s2c)
        :ARG3 (s2r / city
            :name (s2n3 / name :op1 "列治文")
            :part-of (s2q / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2p / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设有-01
        :ARG0 s2c
        :ARG1 (s2b / 分部)
        :ARG2 (s2w / city
            :name (s2n6 / name :op1 "列治文山")
            :part-of (s2x / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2y / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设有-01
        :ARG0 (s3t / 该台)
        :ARG1 (s3p / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3p
        :ARG2 (s3o / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :ARG1-of (s3b / 播放-01
                    :manner (s3y / 标清)
                    :aspect habitual)
                :ARG1-of (s3i2 / identity-91
                    :ARG2 (s3d / 台
                        :quant 1)))
            :op2 (s3h / broadcast-program
                :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3h2 / 播放-01
                    :manner (s3g / 高清)
                    :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :place (s3q / 全国)
        :instrument (s3w / and
            :op1 (s3c1 / 有线电视)
            :op2 (s3c2 / 宽带电视)
            :op3 (s3c3 / 卫星电视))
        :aspect state)
    :op4 (s3v / 播放-01
        :ARG1 s3h
        :temporal (s3e / 初期
            :op1 (s3k / 启-01
                :ARG1 (s3k2 / 播-01
                    :aspect habitual)
                :aspect performance))
        :place (s3f / 系统
            :mod (s3j / 宽带电视)
            :possessor (s3co / company
                :name (s3n2 / name :op1 "贝尔" :op2 "公司")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4p / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4c / company
                :name (s4n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s4m / 频道
            :mod (s4z / 主)
            :possessor (s4v / company
                :name (s4n2 / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4r / have-rel-role-92
                    :ARG2 s4c
                    :ARG3 (s4s / 姊妹台))))
        :aspect state)
    :op2 (s4b / 播放-01
        :ARG0 s4c
        :ARG1 s4p
        :place (s4q / 全国)
        :manner (s4g / 各自)
        :instrument (s4x / 讯号
            :mod (s4t / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :polarity -
        :ARG0 s4c
        :ARG1 (s4o / and
            :op1 (s4k / 版
                :place (s4y / country-region
                    :name (s4n3 / name :op1 "加东")))
            :op2 (s4w / 版
                :place (s4y2 / country-region
                    :name (s4n4 / name :op1 "加西"))))
        :aspect state))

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
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 该台)
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod (s6e / 电视
                :mod (s6m / 地区性)
                :mod (s6s / 收费))
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6o / government-organization
                    :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6i / identity-91
                        :ARG2 (s6r / crtc)))))
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6k / 启-01
        :ARG1 (s6b / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7b / 广播-01
            :ARG0 (s7w / company
                :name (s7n / name :op1 "世界" :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7g / 社群
            :mod (s7z / 少数族裔)
            :place (s7y / 省内))
        :instrument (s7m / 语言
            :example (s7o / and
                :op1 (s7l1 / language
                    :name (s7n3 / name :op1 "粤语"))
                :op2 (s7l2 / language
                    :name (s7n4 / name :op1 "国语"))
                :op3 (s7l3 / language
                    :name (s7n5 / name :op1 "旁遮普语"))))
        :aspect habitual)
    :op3 (s7e / 设-01
        :ARG1 (s7h / 总部
            :possessor s7w)
        :ARG3 (s7r / road
            :name (s7n6 / name :op1 "市甘比街")
            :part-of (s7c / city
                :name (s7n7 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :polarity -
        :ARG1 (s8t / 该台)
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8x / 当年)
        :aspect state)
    :op2 (s8q / 来自-01
        :ARG0 (s8i / 收入)
        :ARG1 (s8f / 收费
            :mod (s8d / 定义)
            :mod (s8h / 户))
        :aspect state)
    :op3 (s8k / 取消-01
        :ARG1 (s8l / 限制
            :mod (s8m / 此))
        :temporal (s8e / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9v / 电视
                :mod (s9m / 全国性)
                :mod (s9s / 收费)
                :medium (s9g / language
                    :name (s9n2 / name :op1 "中文"))))
        :ARG2 (s9o / government-organization
            :name (s9n3 / name :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批-01
        :ARG0 (s9h / 当局)
        :ARG1 (s9y / 予-01
            :ARG1 s9l
            :ARG2 (s9c / company
                :name (s9n4 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9j / 简称-01
                    :ARG2 (s9k / 中文电视))
                :ARG1-of (s9r / 创办-01
                    :ARG0 (s9z / person
                        :name (s9n5 / name :op1 "章建国")
                        :ARG1-of (s9q / have-rel-role-92
                            :ARG2 (s9x / person
                                :name (s9n6 / name :op1 "章小蕙"))
                            :ARG3 (s9f / 父)))
                    :place (s9u / city
                        :name (s9n7 / name :op1 "多伦多"))
                    :aspect performance)))
        :temporal (s9e / date-entity
            :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / have-reason-91
    :ARG1 (s10n / and
        :op1 (s10j / 加入-02
            :ARG0 (s10g / 当局)
            :ARG1 (s10t / 条款
                :ARG0-of (s10l / 限制-02
                    :ARG1 (s10h / 该台)
                    :ARG2 (s10d / 落地-01
                        :polarity -
                        :ARG0 s10h
                        :place (s10p / province
                            :name (s10n2 / name :op1 "卑诗省"))
                        :temporal (s10i / 内
                            :op1 (s10q / temporal-quantity
                                :quant 2
                                :unit (s10y / 年)
                                :mod (s10b / 后
                                    :op1 (s10k / 启-01
                                        :ARG1 (s10k2 / 播-01
                                            :aspect habitual)
                                        :aspect performance))))
                        :aspect process)
                    :aspect state))
            :ARG2 (s10r / 牌照
                :possessor (s10c / company
                    :name (s10n3 / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :op2 (s10z / 令-01
            :ARG0 s10j
            :ARG1 (s10w / company
                :name (s10n4 / name :op1 "世界" :op2 "电视"))
            :ARG2 (s10v / 维持-01
                :ARG0 s10w
                :ARG1 (s10s / 地位
                    :possessor s10w
                    :mod (s10e / 电视台
                        :mod (s10u / 唯一)
                        :medium (s10m / language
                            :name (s10n5 / name :op1 "中文"))
                        :place (s10f / 省内)))
                :aspect state)
            :aspect performance))
    :ARG2 (s10o / and
        :op1 (s10x / 见-01
            :ARG0 s10g
            :ARG1 (s10y2 / 处于-01
                :ARG0 (s10ye / 业
                    :mod (s10gb / 广播)
                    :possessor (s10c2 / company
                        :name (s10n6 / name :op1 "加拿大" :op2 "中文" :op3 "电视")))
                :ARG1 (s10st / 阶段
                    :mod (s10qb / 起步))
                :temporal (s10dy / 当年)
                :aspect state)
            :aspect state)
        :op2 (s10rn / 认为-01
            :ARG0 s10g
            :ARG1 (s10sp / 支持-01
                :ARG0 (s10dq / 地区
                    :name (s10n7 / name :op1 "温哥华"))
                :ARG1 (s10dt / 电视台
                    :quant 2
                    :unit (s10ui / 间)
                    :mod (s10zz / 中文)
                    :ARG0-of (s10cp / 竞争-01
                        :mod (s10xh / 相互)
                        :aspect state))
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11o / and
        :op1 (s11g / company
            :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11p / person
                :name (s11n2 / name :op1 "冯永发")
                :ARG1-of (s11r / have-role-91
                    :ARG3 (s11b / 商人
                        :mod (s11h / 华裔)
                        :place (s11c / city
                            :name (s11n3 / name :op1 "温哥华")))))
            :mod (s11q / 旗下))
        :op2 (s11t / company
            :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11m / and
        :op1 (s11s / 收购-01
            :ARG0 s11o
            :ARG1 (s11z / 资产
                :possessor (s11u / company
                    :name (s11n5 / name :op1 "中文" :op2 "电视"))
                :ARG1-of (s11v / have-value-91
                    :ARG2 (s11y / monetary-quantity
                        :quant 9250000
                        :unit (s11j / 加元))))
            :aspect performance)
        :op2 (s11d / 收购-01
            :ARG0 s11o
            :ARG1 (s11x / company
                :name (s11n6 / name :op1 "国泰" :op2 "电视")
                :ARG1-of (s11v2 / have-value-91
                    :ARG2 (s11y2 / monetary-quantity
                        :quant 3800000
                        :unit (s11k / 元))))
            :temporal (s11e / 同时)
            :aspect performance))
    :temporal (s11w / date-entity
        :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12p / 获-01
        :ARG0 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :ARG1 (s12b / 批准-01
            :ARG0 (s12o / government-organization
                :name (s12n / name :op1 "CRTC")))
        :mod (s12f / 分别)
        :temporal (s12t / and
            :op1 (s12d1 / date-entity
                :year 1993
                :month 10)
            :op2 (s12d2 / date-entity
                :year 1993
                :month 12))
        :aspect performance)
    :op2 (s12g / and
        :op1 (s12r / 改组-01
            :ARG1 (s12l / 牌照
                :mod (s12m / 地区性)
                :mod (s12e / 电视)
                :ARG0-of (s12s / 属-02
                    :ARG1 (s12k / company
                        :name (s12n2 / name :op1 "国泰" :op2 "电视"))
                    :mod (s12y / 原)))
            :end-state (s12c / company
                :name (s12n3 / name :op1 "城市" :op2 "电视"))
            :mod (s12x / 亦)
            :aspect performance)
        :op2 (s12r2 / 改组-01
            :ARG1 (s12l2 / 牌照
                :mod (s12m2 / 全国性)
                :mod (s12e2 / 电视)
                :ARG0-of (s12s2 / 属-02
                    :ARG1 (s12k2 / company
                        :name (s12n4 / name :op1 "中文" :op2 "电视"))
                    :mod (s12y2 / 原)))
            :end-state (s12v / company
                :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :mod (s12x2 / 亦)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13k / 继续-01
            :ARG1 (s13l / 限于-02
                :ARG0 (s13c / company
                    :name (s13n / name :op1 "城市" :op2 "电视"))
                :ARG1 (s13i / 以内
                    :op1 (s13p / province
                        :name (s13n2 / name :op1 "卑诗省")))
                :ARG2 (s13w / 广播-01
                    :ARG0 s13c
                    :aspect habitual)
                :aspect state)
            :temporal (s13h / 后
                :op1 (s13g / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13d / identity-91
            :ARG1 (s13y / 语言
                :mod (s13z / 服务)
                :mod (s13m / 主要))
            :ARG2 (s13o / and
                :op1 (s13l1 / language
                    :name (s13n3 / name :op1 "粤语"))
                :op2 (s13l2 / language
                    :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13s / 开始-01
            :ARG0 s13c
            :ARG1 (s13b2 / 播放-01
                :ARG0 s13c
                :ARG1 (s13j / 节目
                    :possessor (s13a2 / company
                        :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13x / 制作-01
        :ARG0 s13c
        :ARG1 (s13t / 节目
            :mod (s13u / 本地)
            :quant (s13q / 一些))
        :mod (s13e / 也)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14n / company
        :name (s14n1 / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14n
        :ARG1 (s14c / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :purpose (s14d / 发展-05
        :ARG0 s14n
        :ARG1 (s14t / company
            :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14j / 集中)
        :aspect performance)
    :temporal (s14y / date-entity
        :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15n / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15t / 转型-01
            :ARG0 (s15z / 之
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 电视台
                :mod (s15x / 有线))
            :end-state (s15f / 频道
                :mod (s15g / 地面)
                :mod (s15b / 广播))
            :aspect process)
        :op2 (s15j / 加入-02
            :ARG0 s15r
            :ARG1 (s15d / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15u / 种)))
            :aspect process))
    :temporal (s15e / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG2 (s16a / and
        :op1 (s16g / 改变-01
            :ARG0 (s16n / company
                :name (s16n1 / name :op1 "新" :op2 "时代"))
            :ARG1 (s16c / 初衷)
            :temporal (s16h / 后来)
            :aspect performance)
        :op2 (s16s / 表示-01
            :ARG0 s16n
            :ARG1 (s16w / 无意-01
                :ARG0 s16n
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16n
                    :ARG1 (s16l / 牌照
                        :possessor (s16t / company
                            :name (s16n2 / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16u / 听证会
                :mod (s16o / government-organization
                    :name (s16n3 / name :op1 "CRTC")))
            :aspect performance)
        :op3 (s16k / 告吹-00
            :ARG0 (s16p / 计划)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17g / 改革-01
        :ARG0 (s17c / company
            :name (s17n / name :op1 "城市" :op2 "电视"))
        :mod (s17z / 再度)
        :cause (s17i / 增加-01
            :ARG1 (s17m / 移民
                :ARG0-of (s17l / 来自-01
                    :ARG1 (s17o / and
                        :op1 (s17k / country
                            :name (s17n2 / name :op1 "中国"))
                        :op2 (s17k2 / country-region
                            :name (s17n3 / name :op1 "台湾")))
                    :aspect state)
                :ARG0-of (s17p / 操-01
                    :ARG1 (s17y / language
                        :name (s17n4 / name :op1 "普通话"))
                    :aspect state))
            :manner (s17x / 逐渐)
            :aspect process)
        :aspect performance)
    :op2 (s17t / 转型-01
        :ARG0 s17c
        :end-state (s17f / 频道
            :quant 1
            :unit (s17u / 个)
            :mod (s17q / 全)
            :medium (s17y2 / language
                :name (s17n5 / name :op1 "普通话")))
        :temporal (s17d / date-entity
            :year 1998
            :month 6
            :day 1)
        :aspect performance)
    :op3 (s17r / 转移-01
        :ARG1 (s17e / 对象)
        :source (s17h / 移民
            :mod (s17j / 香港)
            :ARG0-of (s17v / 讲-01
                :ARG1 (s17y3 / language
                    :name (s17n6 / name :op1 "粤语"))
                :aspect state))
        :end-state (s17w / and
            :op1 (s17h2 / 移民
                :mod (s17j2 / 中国)
                :ARG0-of (s17v2 / 讲-01
                    :ARG1 (s17y4 / language
                        :name (s17n7 / name :op1 "普通话"))
                    :aspect state))
            :op2 (s17h3 / 移民
                :mod (s17j3 / 台湾)
                :ARG0-of (s17v3 / 讲-01
                    :ARG1 s17y4
                    :aspect state)))
        :aspect performance)
    :op4 (s17b / 改为-01
        :ARG1 s17c
        :ARG2 (s17s / 播放-01
            :ARG0 s17c
            :ARG1 (s17jm / 节目
                :ARG1-of (s17zh / 制作-01
                    :ARG0 (s17tv / 电视台
                        :place (s17pl / and
                            :op1 (s17dl / country-region
                                :name (s17n8 / name :op1 "中国" :op2 "大陆"))
                            :op2 (s17tw / country-region
                                :name (s17n9 / name :op1 "台湾"))))
                    :aspect performance))
            :aspect habitual)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18n / company
            :name (s18n1 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18e / 电视)
            :possessor (s18i / 移民
                :mod (s18h / 香港)
                :medium (s18y / language
                    :name (s18n2 / name :op1 "粤语"))))
        :aspect performance)
    :op2 (s18t / 调往-01
        :ARG1 (s18p / 节目
            :quant (s18q / 部分
                :mod (s18s / 小))
            :possessor (s18c / company
                :name (s18n3 / name :op1 "亚洲" :op2 "电视")
                :place (s18k / country-region
                    :name (s18n4 / name :op1 "香港"))))
        :ARG2 s18n
        :mod (s18x / 亦)
        :purpose (s18b / 播放-01
            :ARG0 s18n
            :ARG1 s18p
            :aspect habitual)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :ARG2 (s19e / 电视
            :mod (s19m / 全国性)
            :mod (s19s / 收费))
        :source (s19e2 / 电视
            :mod (s19m2 / 地区性)
            :mod (s19s2 / 收费))
        :aspect process)
    :ARG2 (s19o / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 批-01
        :ARG1 (s20p / 申请)
        :temporal (s20d / date-entity
            :year 2001
            :month 5)
        :aspect performance)
    :op2 (s20s / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20t / 播放-01
            :ARG0 s20c
            :mod (s20q / 全国)
            :aspect habitual)
        :mod (s20x / 亦)
        :temporal (s20e / date-entity
            :year 2001
            :season (s20z / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21o / and
            :op1 (s21h / 总部
                :possessor (s21t / 该台)
                :place (s21w / country-region
                    :name (s21n / name :op1 "加西")))
            :op2 (s21v / company
                :name (s21n2 / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG2 (s21f / facility
            :name (s21n3 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21s / 属-02
                :ARG0 (s21g / company
                    :name (s21n4 / name :op1 "新" :op2 "时代集团"))
                :mod (s21y / 同)))
        :source (s21j / 旧址
            :place (s21r / road
                :name (s21n5 / name :op1 "百老汇" :op2 "西街")
                :part-of (s21c / city
                    :name (s21n6 / name :op1 "温哥华"))))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :aspect performance)
    :op2 (s21p / 采用-01
        :ARG0 s21t
        :ARG1 (s21u / 用具
            :mod (s21k / 摄影)
            :mod (s21z / 数码制式))
        :mod (s21q / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22s / 申请-01
        :ARG0 (s22c / company
            :name (s22n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22f / 创办-01
            :ARG0 s22c
            :ARG1 (s22p / 频道
                :mod (s22m / 另)
                :quant 1
                :unit (s22u / 条)
                :mod (s22g / 全国性)
                :mod (s22h / 收费)
                :mod (s22e / 电视))
            :aspect process)
        :ARG2 (s22o / government-organization
            :name (s22n2 / name :op1 "CRTC"))
        :manner (s22y / 名义
            :mod (s22t / broadcast-program
                :name (s22n3 / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22d / date-entity
            :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22p
        :ARG1 (s22j / 节目
            :medium (s22l / language
                :name (s22n4 / name :op1 "普通话")))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23g / 批-01
        :ARG1 (s23p / 申请)
        :mod (s23c / 曾)
        :temporal (s23d / date-entity
            :year 2009)
        :aspect performance)
    :ARG2 (s23k / 启-02
        :polarity -
        :ARG0 (s23t / 该台)
        :ARG1 (s23k2 / 播-01
            :aspect habitual)
        :mod (s23y / 一直)
        :aspect endeavor))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24p / 申请-01
        :ARG0 (s24n / company
            :name (s24n1 / name :op1 "新" :op2 "时代"))
        :ARG1 (s24c / 创办-01
            :ARG1 (s24t / broadcast-program
                :name (s24n2 / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (s24z / 遂)
        :mod (s24r / 重新)
        :temporal (s24d1 / date-entity
            :year 2012
            :month 6)
        :aspect performance)
    :op2 (s24g / 批-01
        :ARG1 s24p
        :mod (s24x / 再次)
        :temporal (s24d2 / date-entity
            :year 2013
            :month 2)
        :aspect performance)
    :op3 (s24k / 启-02
        :ARG0 s24t
        :ARG1 (s24k2 / 播-01
            :aspect habitual)
        :manner (s24y / 名义
            :mod (s24h / broadcast-program
                :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :mod (s24q / 再)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01
        :ARG0 (s25m / 频道
            :mod (s25z / 主)
            :possessor (s25c / company
                :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25t / 电视剧
            :quant 3
            :unit (s25u / 套))
        :frequency (s25f / 每天)
        :mod (s25h / 重点)
        :temporal (s25x / 现时)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25t
        :ARG2 (s25o / and
            :op1 (s25d / country-region
                :name (s25n2 / name :op1 "中国" :op2 "大陆"))
            :op2 (s25w / country-region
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
    :mod (s26x / 亦)
    :purpose (s26p / and
        :op1 (s26g / 配合-01
            :ARG0 s26b
            :ARG1 (s26f / 覆盖-01
                :ARG0 (s26c / 该台)
                :ARG1 (s26l / 两岸
                    :mod (s26e / 东西))
                :instrument (s26s / 讯号
                    :mod (s26z / 单一))
                :aspect state)
            :aspect performance)
        :op2 (s26h / 迎合-01
            :ARG0 s26b
            :ARG1 (s26v / 观众
                :mod (s26w / 时区
                    :mod (s26y / 不同)))
            :aspect performance))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27z / 自制-01
        :ARG0 (s27c / company
            :name (s27n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27t / 电视节目)
        :mod (s27x / 亦)
        :purpose (s27m / 满足-01
            :ARG0 s27c
            :ARG1 (s27k / 条款
                :mod (s27z2 / 制作-01
                    :place (s27l / 本地))
                :ARG1-of (s27d / 定下-01
                    :ARG0 (s27o / government-organization
                        :name (s27n2 / name :op1 "CRTC"))
                    :aspect performance))
            :aspect performance)
        :aspect habitual)
    :ARG2 (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27t2 / 电视节目)
        :source (s27h / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG0 (s28c / company
            :name (s28n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s28p / broadcast-program
            :name (s28n2 / name :op1 "晚间" :op2 "新闻")
            :ARG1-of (s28i / identity-91
                :ARG2 (s28x / 新闻节目
                    :mod (s28z / 自制))))
        :temporal (s28t / 现时)
        :frequency (s28f / 每晚)
        :temporal (s28d / date-entity
            :time (s28h / h19m30))
        :aspect habitual)
    :op2 (s28l / identity-91
        :ARG1 (s28e / 长度
            :possessor s28p)
        :ARG2 (s28q / temporal-quantity
            :quant 1
            :unit (s28u / 小时))
        :temporal (s28w / 工作日)
        :aspect state)
    :op3 (s28l2 / identity-91
        :ARG1 s28e
        :ARG2 (s28q2 / temporal-quantity
            :quant 0.5
            :unit (s28u2 / 小时))
        :temporal (s28k / 周末)
        :aspect state)
    :op4 (s28r / 回放-00
        :ARG0 s28c
        :ARG1 s28p
        :temporal (s28g / and
            :op1 (s28d1 / date-entity
                :time (s28h1 / h23m30))
            :op2 (s28d2 / date-entity
                :weekday (s28w1 / 星期六)
                :time (s28h2 / h23m40))
            :op3 (s28d3 / date-entity
                :weekday (s28w2 / 星期日)
                :time (s28h3 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29z / 制作-01
        :ARG1 (s29p / 节目)
        :place (s29s / 直播室
            :part-of (s29f / facility
                :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29o / and
            :op1 (s29a1 / person
                :name (s29n1 / name :op1 "邱荣"))
            :op2 (s29a2 / person
                :name (s29n2 / name :op1 "叶一滔"))
            :op3 (s29a3 / person
                :name (s29n3 / name :op1 "成松子")))
        :ARG1 (s29h / 主播)
        :manner (s29m / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company
            :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 新闻节目
            :possessor (s30o / and
                :op1 (s30t / company
                    :name (s30n2 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30v / company
                    :name (s30n3 / name :op1 "TVBS")
                    :place (s30w / country-region
                        :name (s30n4 / name :op1 "台湾")))))
        :instrument (s30k / 技术
            :mod (s30s / 卫星))
        :mod (s30x / 亦)
        :aspect habitual)
    :op2 (s30b / 播出-01
        :ARG1 s30j
        :temporal (s30m / 时间
            :mod (s30l / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30p / 节目
            :mod (s30y / 种类
                :mod (s30q / 其它))
            :ARG0-of (s30r / 包括-01
                :ARG1 (s30e / and
                    :op1 (s30e1 / broadcast-program
                        :name (s30m1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30e2 / broadcast-program
                        :name (s30m2 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30e3 / broadcast-program
                        :name (s30m3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30e4 / broadcast-program
                        :name (s30m4 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30e5 / broadcast-program
                        :name (s30m5 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30e6 / broadcast-program
                        :name (s30m6 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30e7 / broadcast-program
                        :name (s30m7 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30e8 / broadcast-program
                        :name (s30m8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod (s30u / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / 介乎-01
        :ARG0 (s31t / 时段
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
    :op2 (s31j / 介乎-01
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
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1e)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2f)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3h2)
               (document-creation-time :overlap s3r)
               (document-creation-time :before s3k)
               (s3k :overlap s3v)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4b)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6c)
               (document-creation-time :before s6d)
               (s6d :contained s6g)
               (s6d :contained s6k)
               (s6c :before s6g)
               (s6g :overlap s6f)
               (s6k :overlap s6b)
               (document-creation-time :before s7l)
               (s7l :overlap s7b)
               (s7l :overlap s7s)
               (s7l :overlap s7e)
               (document-creation-time :before s8y)
               (s8y :overlap s8b)
               (s8y :overlap s8q)
               (document-creation-time :before s8e)
               (s8e :contained s8k)
               (document-creation-time :before s9d)
               (s9d :contained s9a)
               (document-creation-time :before s9e)
               (s9e :contained s9p)
               (s9a :before s9p)
               (s9p :after s9y)
               (s9c :after s9r)
               (document-creation-time :before s10j)
               (s10j :overlap s10l)
               (s10j :overlap s10d)
               (s10j :before s10k)
               (s10j :overlap s10z)
               (s10z :overlap s10v)
               (s10j :after s10x)
               (s10x :overlap s10y2)
               (s10x :overlap s10rn)
               (s10rn :overlap s10sp)
               (s10sp :overlap s10cp)
               (document-creation-time :before s11w)
               (s11w :contained s11a)
               (s11a :after s11s)
               (s11a :after s11d)
               (document-creation-time :before s12d1)
               (document-creation-time :before s12d2)
               (s12d1 :contained s12p)
               (s12d2 :contained s12p)
               (s12p :overlap s12b)
               (s12p :before s12r)
               (s12r :overlap s12r2)
               (document-creation-time :before s13g)
               (s13g :before s13k)
               (s13k :overlap s13w)
               (s13k :overlap s13d)
               (s13k :overlap s13s)
               (s13s :overlap s13b2)
               (s13k :overlap s13x)
               (document-creation-time :before s14y)
               (s14y :contained s14p)
               (s14p :after s14s)
               (s14p :after s14d)
               (document-creation-time :before s15p)
               (s15p :after s15t)
               (s15p :after s15j)
               (document-creation-time :before s16g)
               (s16g :before s16s)
               (s16s :overlap s16w)
               (s16w :overlap s16f)
               (s16s :before s16k)
               (document-creation-time :before s17d)
               (s17d :contained s17t)
               (s17t :overlap s17g)
               (s17g :overlap s17i)
               (s17t :overlap s17r)
               (s17t :before s17b)
               (s17b :overlap s17s)
               (s17r :overlap s17v)
               (document-creation-time :before s18d)
               (s18d :overlap s18t)
               (s18t :after s18b)
               (document-creation-time :before s19d)
               (s19d :contained s19a)
               (s19a :after s19g)
               (document-creation-time :before s20d)
               (s20d :contained s20b)
               (document-creation-time :before s20e)
               (s20e :contained s20s)
               (s20s :overlap s20t)
               (document-creation-time :before s21d)
               (s21d :contained s21m)
               (s21m :before s21p)
               (document-creation-time :before s22d)
               (s22d :contained s22s)
               (s22s :after s22f)
               (s22s :before s22b)
               (document-creation-time :before s23d)
               (s23d :contained s23g)
               (s23g :before s23k)
               (s23k :overlap s23k2)
               (document-creation-time :before s24d1)
               (s24d1 :contained s24p)
               (s24p :overlap s24c)
               (document-creation-time :before s24d2)
               (s24d2 :contained s24g)
               (document-creation-time :before s24d3)
               (s24d3 :contained s24k)
               (s24k :overlap s24k2)
               (document-creation-time :overlap s25b)
               (s25b :overlap s25g)
               (document-creation-time :overlap s26b)
               (s26b :overlap s26f)
               (s26b :overlap s26g)
               (s26b :overlap s26h)
               (document-creation-time :overlap s27z)
               (s27z :overlap s27m)
               (s27z :overlap s27d)
               (document-creation-time :overlap s27g)
               (document-creation-time :overlap s28b)
               (s28b :overlap s28l)
               (s28b :overlap s28l2)
               (s28d :contained s28b)
               (s28g :contained s28r)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s29z)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30i)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s30r)
               (document-creation-time :overlap s31i)
               (document-creation-time :overlap s31j)
               (s31j :overlap s31b))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :full-affirmative s3b)
            (author :full-affirmative s3h2)
            (author :full-affirmative s3r)
            (author :full-affirmative s3v)
            (author :full-affirmative s3k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-negative s4e)
            (author :full-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6f)
            (author :full-affirmative s6k)
            (author :full-affirmative s6b)
            (author :full-affirmative s7l)
            (author :full-affirmative s7b)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e)
            (author :full-negative s8y)
            (author :full-negative s8b)
            (author :full-affirmative s8q)
            (author :full-affirmative s8k)
            (author :full-affirmative s9a)
            (author :full-affirmative s9p)
            (author :full-affirmative s9y)
            (author :full-affirmative s9r)
            (author :full-affirmative s10j)
            (author :full-affirmative s10l)
            (author :full-negative s10d)
            (author :full-affirmative s10k)
            (author :full-affirmative s10z)
            (author :full-affirmative s10v)
            (author :full-affirmative s10x)
            (author :full-affirmative s10y2)
            (author :full-affirmative s10rn)
            (author :partial-negative s10sp)
            (author :full-affirmative s10cp)
            (author :full-affirmative s11a)
            (author :full-affirmative s11s)
            (author :full-affirmative s11d)
            (author :full-affirmative s12p)
            (author :full-affirmative s12b)
            (author :full-affirmative s12r)
            (author :full-affirmative s12r2)
            (author :full-affirmative s13g)
            (author :full-affirmative s13k)
            (author :full-affirmative s13w)
            (author :full-affirmative s13d)
            (author :full-affirmative s13s)
            (author :full-affirmative s13b2)
            (author :full-affirmative s13x)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14d)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16s)
            (author :full-affirmative s16w)
            (author :full-affirmative s16f)
            (author :full-affirmative s16k)
            (author :full-affirmative s17g)
            (author :full-affirmative s17i)
            (author :full-affirmative s17l)
            (author :full-affirmative s17p)
            (author :full-affirmative s17t)
            (author :full-affirmative s17r)
            (author :full-affirmative s17v)
            (author :full-affirmative s17v2)
            (author :full-affirmative s17v3)
            (author :full-affirmative s17b)
            (author :full-affirmative s17s)
            (author :full-affirmative s17zh)
            (author :full-affirmative s18d)
            (author :full-affirmative s18t)
            (author :full-affirmative s18b)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20b)
            (author :full-affirmative s20s)
            (author :full-affirmative s20t)
            (author :full-affirmative s21m)
            (author :full-affirmative s21p)
            (author :full-affirmative s22s)
            (author :full-affirmative s22f)
            (author :full-affirmative s22b)
            (author :full-affirmative s23g)
            (author :full-negative s23k)
            (author :full-negative s23k2)
            (author :full-affirmative s24p)
            (author :full-affirmative s24c)
            (author :full-affirmative s24g)
            (author :full-affirmative s24k)
            (author :full-affirmative s24k2)
            (author :full-affirmative s25b)
            (author :full-affirmative s25g)
            (author :full-affirmative s26b)
            (author :full-affirmative s26g)
            (author :full-affirmative s26f)
            (author :full-affirmative s26h)
            (author :full-affirmative s27z)
            (author :full-affirmative s27m)
            (author :full-affirmative s27d)
            (author :full-affirmative s27g)
            (author :full-affirmative s28b)
            (author :full-affirmative s28l)
            (author :full-affirmative s28l2)
            (author :full-affirmative s28r)
            (author :full-affirmative s29z)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s30r)
            (author :full-affirmative s31i)
            (author :full-affirmative s31j)
            (author :full-affirmative s31b))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s13c)
            (s13c :same-entity s14c)
            (s14c :same-entity s15z)
            (s15z :same-entity s16t)
            (s16t :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s25c)
            (s25c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10w)
            (s6o :same-entity s9o)
            (s9o :same-entity s16o)
            (s16o :same-entity s19o)
            (s19o :same-entity s22o)
            (s22o :same-entity s27o)
            (s2c2 :same-entity s11g)
            (s11g :same-entity s14n)
            (s14n :same-entity s16n)
            (s4v :same-entity s12v)
            (s12v :same-entity s14t)
            (s14t :same-entity s18n)
            (s9c :same-entity s11u)
            (s11u :same-entity s12k2)
            (s11x :same-entity s12k)
            (s9l :same-entity s10r)
            (s8b :same-event s8l)
            (s19a :same-event s20p)
            (s22s :same-event s23p)
            (s23p :same-event s24p)
            (s22t :same-entity s24t)
            (s3h :same-entity s24h)
            (s28p :same-entity s29p)))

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
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 设-01 :ARG3 city; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city; 设-01 :aspect performance
  you have, the gold does not: have-org-role-92 :ARG2 股东; have-org-role-92; have-org-role-92 :ARG1 台; have-org-role-92 :aspect state; company :aspect state; 总部 :possessor company; 设-01 :ARG2 city; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :ARG0 broadcast-program; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; 电视; 电视 :mod 有线; 有线; or :op2 电视; 电视 ... (15 more)
  you have, the gold does not: and :op2 identity-91; 播放-01 :ARG1 频道; 台 :quant 1; identity-91 :mod 分别; 分别; identity-91 :aspect state; and :op3 接收-01; 接收-01 :instrument and; and; and :op1 有线电视; 有线电视; and :op2 宽带电视; 宽带电视; and :op3 卫星电视 ... (11 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台 :possessor company; and :op2 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and
  you have, the gold does not: 不同-01 :ARG0 频道; 不同-01 :ARG1 频道; company :part 频道; have-rel-role-92 :ARG1 company; have-rel-role-92; have-rel-role-92 :ARG2 company; have-rel-role-92 :ARG3 姊妹台; 播放-01 :mod 各自; 各自; 播放-01 :manner 讯号; 设-01 :ARG0 company
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; and :op2 获-01; 电视 :mod 收费; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; and :op3 启-02; 启-02 ... (4 more)
  you have, the gold does not: consecutive; consecutive :op1 创办-01; 创办-01 :ARG0 person; person; person :name name; consecutive :op2 获-01; 牌照 :mod 收费; identity-91 :ARG2 crtc; crtc; consecutive :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 启-01 :temporal date-entity ... (1 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; 等; 设-01 :ARG3 road; name :op1 "甘比街"; road :place city; name :op2 "市"
  you have, the gold does not: 社群 :mod 少数族裔; 少数族裔; 语言 :example and; 总部 :possessor company; 设-01 :ARG2 road; name :op1 "市甘比街"; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户
  you have, the gold does not: 播放-01 :aspect habitual; 来自-01 :ARG1 收费; 收费; 收费 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person ... (15 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费; 收费; 创办-01 :ARG0 person; person; person :name name; have-rel-role-92 :ARG1 person; have-rel-role-92; have-rel-role-92 :ARG2 person; person; person :name name; have-rel-role-92 :ARG3 父; 创办-01 :place city; city ... (4 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01; 落地-01 :ARG0 company; 落地-01 :place province; 落地-01 :aspect performance; 落地-01 :range 内; 限制-02 :aspect state; have-reason-91 :ARG2 and; have-reason-91; have-reason-91 :ARG1 维持-01; 维持-01 :ARG1 company ... (26 more)
  you have, the gold does not: 处于-01 :ARG0 广播; 广播; 广播 :medium language; 广播 :mod 电视; 广播 :place country; country; country :name name; 阶段 :mod 起步; 起步; 处于-01 :temporal 当年; 当年; and :op2 have-reason-91; 牌照 :possessor company; 限制-02 :ARG1 台 ... (41 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :possessor individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人 :mod 华裔; 商人 :place city; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01; 斥资-01 :ARG2 monetary-quantity; 斥资-01 :aspect performance; 收购-01 :aspect performance ... (1 more)
  you have, the gold does not: company :possessor person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 商人; person :mod 华裔; person :place city; and :op1 斥资-00; 斥资-00; 斥资-00 :ARG0 and; 斥资-00 :ARG1 monetary-quantity; 斥资-00 :purpose 收购-01; 收购-01 :ARG0 and ... (9 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01 :ARG1 交易; 批准-01 :mod 分别; 批准-01 :temporal and; 改组-01 :ARG0 台; 台; 台 :quant 2; 改组-01 :temporal 随后; 改组-01 :mod 亦; and :op3 改组-01; 属-02 :aspect state; and :op4 改组-01; 改组-01; 属-02 :aspect state ... (1 more)
  you have, the gold does not: and :op1 获-01; 获-01; 获-01 :ARG0 交易; 获-01 :ARG1 批准-01; 获-01 :temporal and; 获-01 :mod 分别; 获-01 :aspect performance; and :op2 and; and; and :op1 改组-01; and :mod 亦; and :temporal 随后
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 限于-02 :aspect state; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; company; 开始-01 :aspect state; and :op4 but-91; but-91 :ARG1 制作-01; 节目 :place 本地; 制作-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 and; 语言 :mod 服务; 服务; 开始-01 :aspect process; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中
  you have, the gold does not: 计划-01 :purpose 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; 发展-01 :manner 集中; 发展-01 :aspect performance
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 广播 :mod 地面; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 语言 :unit 种; 语言 :quant 11; 节目 :mod 电视; 电视
  you have, the gold does not: 频道 :mod 地面; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :quant 11; 电视节目 :unit 种; 电视节目 :medium 语言; 加入-02 :ARG2 thing
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG2 and; 听证会 :mod government-organization; and :op3 告吹-00; 告吹-00 :cause 表示-01; 告吹-00 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; 改革-01 :ARG1 company; 频道 :medium language; and :op3 转移-01; 转移-01; 转移-01 :ARG1 对象; 转移-01 :ARG2 移民; 讲-01 :aspect state; 转移-01 :ARG3 and; 移民 :mod country-region; 讲-01 :ARG0 and; 讲-01 :aspect state; 转移-01 :aspect performance ... (17 more)
  you have, the gold does not: 改革-01 :ARG0 company; 改革-01 :cause 增加-01; 增加-01 :mod 逐渐; 增加-01 :aspect process; 频道 :mod language; and :op3 改为-01; 改为-01 :ARG1 对象; 改为-01 :source 移民; 移民 :mod city; city; city :name name; 改为-01 :ARG2 and; 讲-01 :ARG0 移民; 讲-01 :ARG0 移民 ... (11 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 节目 :quant 部分; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 部分 :part 节目; 调往-01 :purpose 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 改为-01 :ARG2 电视; 电视 :mod 全国性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 开始-01 :aspect performance
  you have, the gold does not: 开始-01 :aspect process
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: city :place country-region; 总部 :possessor 该台; 该台; 属-02 :ARG1 company; 属-02 :aspect state; road :place city; name :op2 "市"; 采用-01 :ARG1 用具; 用具; 摄影 :instrument 用具; 摄影; 用具 :mod 数码制式
  you have, the gold does not: 总部 :possessor 台; 台; 台 :mod 该; 该; country-region :part city; 属-02 :ARG1 building; city :part road; 采用-01 :ARG0 总部; 采用-01 :ARG1 摄影用具; 摄影用具; 摄影用具 :mod 数码制式
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :mod 另; 另; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 收费; 申请-01 :manner broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II" ... (1 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 播-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :aspect habitual; 启-01 :aspect endeavor
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; and :op2 批-01; and :op3 启-01; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: consecutive; consecutive :op1 申请-01; consecutive :op2 批-01; 批-01 :ARG1 申请; 申请; consecutive :op3 启-01; 播-01 :ARG0 broadcast-program; 播-01 :manner broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台" ... (2 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 频道 :possessor company
  you have, the gold does not: and :op1 播放-01; company :part 频道; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东; and :op2 西 ... (4 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西; 东西 ... (3 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 条款 :mod 本地; 条款 :mod 制作; 制作; 自制-01 :aspect habitual; 购入-01 :ARG0 company; 购入-01 :source 海外; 购入-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity; 节目 :duration 长度; 节目 ... (3 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :possessor company; identity-91 :ARG1 节目; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; 播放-01 :temporal date-entity; 播放-01 :frequency 每晚; 每晚; 长度 :possessor 节目; 长度 :temporal 工作日; 长度 ... (3 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; and :op3 individual-person ... (3 more)
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual; and :op1 person; person; person :name name; and :op2 person; person; person :name name; and :op3 person; person; person :name name
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; 引入-01 :aspect performance; and :op2 自制-01 ... (42 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG0 company; 播出-01 :ARG1 节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列 ... (26 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 介乎-01 :ARG0 节目; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 介乎-01 :ARG0 播放-01; 介乎-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :neutral-affirmative 接收-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (author :neutral-affirmative 追溯-02(s5)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)) ... (208 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (author :full-affirmative 接收-01(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (author :full-affirmative 追溯-02(s5)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 创办-01(s6)); (创办-01(s6) :before 获-01(s6)); (获-01(s6) :before 启-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (document-creation-time :overlap 服务-01(s7)); (document-creation-time :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 来自-01(s8)); (date-entity(s8) :contained 取消-01(s8)); (台(s6) :same-entity 台(s8)); (限制(s8) :same-event 允许-01(s8)); (date-entity(s9) :contained 申请-01(s9)) ... (109 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 电视台 :mod 收费; 收费; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设-01 :aspect habitual
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city; 设-01 :aspect performance
  you have, the gold does not: have-org-role-92 :ARG2 股东; have-org-role-92; have-org-role-92 :ARG1 该台; 该台; 总部 :possessor company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台 :mod 该; 该; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :ARG0 broadcast-program; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; 电视 ... (20 more)
  you have, the gold does not: 设有-01 :ARG0 该台; 该台; and :op2 identity-91; 播放-01 :ARG1 频道; 台 :quant 1; and :op3 接收-01; 接收-01 :instrument and; and; and :op1 有线电视; 有线电视; and :op2 宽带电视; 宽带电视; and :op3 卫星电视; 卫星电视 ... (10 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 播放-01 :ARG0 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and; 版 :mod country-region ... (1 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 频道 :possessor company; 不同-01 :ARG1 频道; 频道 :possessor company; have-rel-role-92 :ARG1 company; have-rel-role-92; have-rel-role-92 :ARG2 company; have-rel-role-92 :ARG3 姊妹台; 播放-01 :ARG0 company; 播放-01 :ARG1 频道; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号; 设-01 :ARG0 company ... (2 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; 创办-01 :ARG1 台; 台; 台 :mod 该; 该; 获-01 :ARG0 台; 牌照 :mod 地区性; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC" ... (7 more)
  you have, the gold does not: 创办-01 :ARG0 person; person; person :name name; 创办-01 :ARG1 该台; 该台; 获-01 :ARG0 该台; 电视 :mod 地区性; identity-91 :ARG2 crtc; crtc; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 启-01 :temporal date-entity; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 服务-01 :medium 语言; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等; 等; name :op1 "甘比街"; road :place city; name :op2 "市"
  you have, the gold does not: 社群 :mod 少数族裔; 少数族裔; 服务-01 :instrument 语言; 语言 :example and; 总部 :possessor company; name :op1 "市甘比街"; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 允许-01 :ARG1 该台; 该台; 播放-01 :ARG0 该台; 播放-01 :aspect habitual; 来自-01 :ARG1 收费; 收费; 收费 :mod 定义; 定义; 收费 :mod 户; 户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 收费-01 :ARG0 电视; 收费-01; 牌照 :mod 全国性; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person ... (15 more)
  you have, the gold does not: 电视 :mod 全国性; 电视 :mod 收费; 收费; 简称-01 :ARG2 中文电视; 中文电视; 创办-01 :ARG0 person; person; person :name name; have-rel-role-92 :ARG1 person; have-rel-role-92; have-rel-role-92 :ARG2 person; person; person :name name; have-rel-role-92 :ARG3 父 ... (4 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视; 电视 :medium language; and :op2 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内; have-reason-91; have-reason-91 :ARG1 维持-01; 维持-01 :ARG1 company; 维持-01 :ARG2 地位; language ... (19 more)
  you have, the gold does not: 限制-02 :ARG0 条款; 限制-02 :ARG1 该台; 该台; 落地-01 :polarity -; 落地-01 :ARG0 该台; 落地-01 :temporal 内; temporal-quantity :mod 后; 后; 后 :op1 启-01; 启-01; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect habitual; 启-01 :aspect performance ... (29 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :possessor individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 斥资-01 :ARG2 monetary-quantity; 斥资-01 :aspect performance; 收购-01 :instrument monetary-quantity
  you have, the gold does not: company :possessor person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 商人; and :op1 收购-01; 收购-01 :ARG0 and; have-value-91 :ARG1 资产; have-value-91; have-value-91 :ARG2 monetary-quantity; 收购-01 :ARG0 and; have-value-91 :ARG1 company; have-value-91 ... (7 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01 :ARG1 交易; 批准-01 :mod 分别; 批准-01 :temporal and; 批准-01 :aspect performance; 改组-01 :ARG0 台; 台; 台 :quant 2; 改组-01 :temporal 随后; 随后; and :op3 改组-01; 属-02 :aspect state; and :op4 改组-01; 改组-01 ... (2 more)
  you have, the gold does not: consecutive; consecutive :op1 获-01; 获-01; 获-01 :ARG0 交易; 获-01 :ARG1 批准-01; 获-01 :mod 分别; 获-01 :temporal and; 获-01 :aspect performance; consecutive :op2 and; and :op1 改组-01; 改组-01 :mod 亦; 亦
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; company; 开始-01 :aspect state; and :op4 but-91; but-91 :ARG1 制作-01; 节目 :place 本地; 制作-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 and; 语言 :mod 服务; 服务; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 发展-05 :aspect process
  you have, the gold does not: 发展-05 :aspect performance
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 转型-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 广播 :mod 地面; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 电视
  you have, the gold does not: 转型-01 :ARG0 之; 之; 之 :refer-person 3rd; 之 :refer-number singular; 频道 :mod 地面; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG2 and; 听证会 :mod government-organization; and :op3 告吹-00; 告吹-00 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; 改革-01 :ARG1 company; 转移-01 :ARG2 移民; 移民 :mod country-region; name :op1 "香港"; 转移-01 :ARG3 and; 移民 :mod country; 移民 :mod country-region; 讲-01 :ARG0 and; 制作-01 :ARG0 and; and :op1 电视台; 电视台 :place country-region; and :op2 电视台 ... (18 more)
  you have, the gold does not: 改革-01 :ARG0 company; 改革-01 :cause 增加-01; 增加-01 :aspect process; 转移-01 :source 移民; 移民 :mod 香港; 香港; 转移-01 :end-state and; 移民 :mod 中国; 中国; 讲-01 :ARG0 移民; 移民 :mod 台湾; 台湾; 讲-01 :ARG0 移民; 讲-01 ... (8 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; name :op2 "亚洲"; name :op3 "电视"; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; name :op1 "亚洲"; name :op2 "电视"; company :place country-region; country-region; country-region :name name; 调往-01 :purpose 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 地区性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 播放-01 :place 全国
  you have, the gold does not: 播放-01 :mod 全国
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 迁至-01 :ARG1 总部; 总部 :place city; city :place country-region; 迁至-01 :ARG2 building; building; building :name name; 迁至-01 :companion company; 属-02 :ARG1 company; name :op2 "时代"; name :op3 "集团"; 属-02 :aspect state; road :place city; city; city :name name ... (4 more)
  you have, the gold does not: 迁至-01 :ARG1 and; and; and :op1 总部; 总部 :place country-region; and :op2 company; 迁至-01 :ARG2 facility; facility; facility :name name; 属-02 :ARG1 facility; name :op2 "时代集团"; city :part road; 采用-01 :ARG0 该台; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :mod 另; 另; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 收费; 申请-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision" ... (2 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: but-91 :ARG2 启-01; 启-01; 启-01 :ARG0 该台; 启-01 :ARG1 播-01; 播-01 :aspect process; 启-01 :mod 一直; 启-01 :aspect performance; 启-01 :polarity -
  you have, the gold does not: but-91 :ARG2 启-02; 启-02; 启-02 :polarity -; 启-02 :ARG0 该台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :mod 一直; 启-02 :aspect endeavor
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :ARG0 company; and :op2 批-01; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 启-01 :temporal date-entity; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台 ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 申请-01; consecutive :op2 批-01; 批-01 :ARG1 申请-01; consecutive :op3 启-02; 启-02; 启-02 :ARG0 broadcast-program; 启-02 :ARG1 播-01; 启-02 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2" ... (6 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  you have, the gold does not: and :op1 播放-01; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西; 西; 覆盖-01 :medium 讯号 ... (2 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG0 播放-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西; 东西; 覆盖-01 :instrument 讯号 ... (3 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 满足-01 :ARG2 条款; 制作-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 自制-01 :ARG1 电视节目; 电视节目; 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 自制-01 :aspect habitual; 购入-01 :ARG0 company; 购入-01 :ARG1 电视节目; 电视节目; 购入-01 :source 海外; 购入-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91 ... (4 more)
  you have, the gold does not: 播放-01 :ARG0 company; 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; identity-91 :ARG1 broadcast-program; identity-91 :ARG2 新闻节目; 新闻节目; 新闻节目 :mod 自制; 自制; 播放-01 :frequency 每晚; 每晚; 播放-01 :temporal date-entity; 长度 :possessor broadcast-program; 回放-00 :ARG0 company ... (1 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person ... (5 more)
  you have, the gold does not: 制作-01 :place 直播室; facility :part 直播室; facility; facility :name name; name :op2 "时代坊"; 制作-01 :aspect habitual; and :op1 person; person; person :name name; and :op2 person; person; person :name name; and :op3 person; person ... (1 more)
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (45 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列 ... (26 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG0 节目; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 时段 :possessor company; 介乎-01 :ARG0 播放-01; 介乎-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :neutral-affirmative 接收-01(s3)); (author :full-affirmative 播-01(s3)); (台(s2) :same-entity 台(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (author :neutral-affirmative 追溯-02(s5)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)) ... (168 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity 该台(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 播放-01(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :before 启-01(s3)); (启-01(s3) :overlap 播放-01(s3)); (author :full-affirmative 接收-01(s3)); (该台(s2) :same-entity 该台(s3)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (该台(s3) :same-entity company(s4)); (author :full-affirmative 追溯-02(s5)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 获-01(s6)); (date-entity(s6) :contained 启-01(s6)); (创办-01(s6) :before 获-01(s6)); (获-01(s6) :overlap 发放-01(s6)); (启-01(s6) :overlap 播-01(s6)); (author :full-affirmative 启-01(s6)); (company(s5) :same-entity 该台(s6)); (限于-01(s7) :overlap 设-01(s7)) ... (136 more)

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
