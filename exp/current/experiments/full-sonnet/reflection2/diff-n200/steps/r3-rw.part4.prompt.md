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
  - a gold device listed in these notes (implicit-argument, geographical-coordinate-entity).
  - Never write English words as concepts: a run wrote `today` for 今日. Write the Chinese token (今日).
- **Every variable you reference must be defined in that sentence.** A run wrote `:ARG1 l17` with no l17 node. Write the variable of the earlier node instead.
- **Exactly one graph per sentence.** Never write a second graph for a quoted remark ("4b"). Put the remark inside the sentence's root `and`.
- **Senses: always run the lookup, and use `-01` (or the right sense) whenever PropBank has the lemma.** The runs wrote -00 for these lemmas, which PropBank has:
  - 保暖-01 (ARG0 the thing or person kept warm; 难 保暖 → 保暖-01 :polarity -);
  - 酷似-01 (ARG0 X, ARG1 what X resembles), 发-01 (发 视频 / 文章), 着-01 (wear; ARG1 the clothes), 习惯-01 (ARG0 who, ARG1 the habit), 异常-01 (ARG0 the thing described), 降温-01, 散落-01, 宜-01, 留置-01 (ARG1 the person held), 开小差-01.
  - Check every -00 you are about to write against the lookup.
- **Other senses and roles:**
  - 限于:
    - 限于-01 (ARG0 theme, ARG1 range): X 的 广播 范围 限于 卑诗省 → (限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 province);
    - 限于-02 (ARG0 thing limited, ARG1 range, ARG2 predicate): 继续 限于 卑诗省 以内 广播 → (继续-01 :ARG1 (限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01 …))).
  - Simple -01 senses:
    - 服务-01, 来自-01 (ARG0 thing, ARG1 source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01, 入学-01, 别具一格-01, 不得人心-01, 好玩-01, 连线-01;
    - 头戴-01 (ARG0 the wearer, ARG1 what is worn), 温书-01, 入读-01 (ARG1 the institution), 发挥-01, 落下-03 (ARG1 what is left behind);
    - 收礼-01, 半倒-01, 促进-01, 做好-01, 倒塌-01.
  - 服务 is an event even as a noun: 巴士 和 电车 服务 → (服务-01 :mod (and :op1 巴士 :op2 电车)).
  - 指 (reporting, "X 指 …") → 指-02 :ARG0 speaker :ARG1 content. Only the written token 指出 is 指出-01. A run wrote 指出-01 for 指.
  - 需要 + verb (港铁 多个 站点 需要 关闭) → the gold kept the verb: (需要-01 :ARG1 (关闭-01 :ARG1 站点)).
  - 准备 (作 准备) → 准备-02. 联合 起来 → 联合-01 :ARG0 the ones who unite. 升级 of a conflict → 升级-02 :ARG0.
  - 1027 行动 继续 进行 → 进行-01 :ARG1 (war …).
  - 授权-01 (ARG0 the authorizer, ARG1 the thing authorized; 授权 发行 X → :ARG1 (发行-01 …)).
  - 设有-01: ARG0 agent, ARG1 thing set up, ARG2 location. 设 / 设于 → 设-01 (ARG1 thing, ARG3 location).
  - 转型 为 Y → 转型-01 :ARG0 the thing :end-state Y (:source for 从 X).
  - 不同 → 不同-01 :ARG0 the things compared. 同-01 :polarity - is also accepted. As a modifier: 不同 程度 → (程度 :mod (不同)).
  - 罹难-01, 受伤-01, 身亡-01: PropBank puts the one who dies or is injured as :ARG0. One gold wrote :ARG1.
  - 死亡-01: ARG0 the cause, ARG1 the one who dies. 因 营养不良 或 脱水 而 死亡 → (死亡-01 :ARG0 (or :op1 营养不良-01 :op2 脱水-01) :ARG1 (人 :quant 31)).
  - 发生 地震 / 事故 / 反攻 → (发生-01 :ARG1 (the thing) :place LOCATION). It is never :ARG0: both runs wrote :ARG0 again. Put the location on :place, never on an ARG.
  - Senses from news documents:
    - 事发-01, 犯下-01, 以为-01, 用于-01, 击毁-01, 追杀-01, 逃命-01, 按照-01;
    - 混入-01 (ARG0 the one who slips in, ARG1 where), 混-03 (sneak in);
    - 移送-01 (ARG0 agent, ARG1 theme, ARG2 destination);
    - 驶离-01 (ARG2 the place left);
    - 裁决-01;
    - 简称-01 (ARG1 the full name, ARG2 the abbreviation);
    - 用以-01 (ARG0 thing used, ARG1 purpose);
    - 遭到-01 (ARG0 the sufferer, ARG1 what is suffered);
    - 予以-01 (ARG0 agent, ARG1 the act).
  - 运 to a destination → 运-02 (ARG1 thing, ARG2 destination). 运回 → 运回-01.
  - 作为 "X serves as Y" (将 粮食 作为 武器) → 作为-02 :ARG0 粮食 :ARG1 武器.
  - 要求:
    - 要求 X 做 Y → 要求-02 (ARG1 X, ARG2 act);
    - 要求 + act only → 要求-01 :ARG1 act. 要求 所有 学校 停课 → the gold wrote (要求-01 :ARG1 (停课-01 :ARG0 学校)).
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
    - 导致-01: ARG0 cause, ARG1 result (PropBank). One gold wrote ARG1 cause, ARG2 result; keep to PropBank.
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
  - 批评 + what was said (批评 其 "…") → 批评-01 :ARG1 the content (the gold's choice).
  - 当选-01: ARG0 the person elected, ARG1 the position.
  - 令-01: ARG0 causer, ARG1 causee, ARG2 predicate.
  - 允许-01: ARG0 allower, ARG1 allowed party, ARG2 the allowed act. Passive 神父 被 允许 祝福 → the gold wrote (允许-01 :ARG1 (祝福-01 :ARG0 神父)).
  - 呼吁 + content clause → 呼吁-02 :ARG1 content. 呼吁 X 做 Y → 呼吁-01 (ARG1 X, ARG2 the act).
  - Earlier documents: 指出-01, 开火-01, 投诉-01, 饶恕-01, 行动-01, 援助-01, 空袭-01, 袭击-01 (ARG0 attacker, ARG1 target), 废除-01, 执政-01, 同-01.
  - Weather and disaster vocabulary:
    - 隔-01: ARG0 the thing separated, ARG1 what separates.
    - 开往-01: ARG0 vehicle, ARG1 source, ARG2 goal.
    - 残留-01, 倾泻-01 (ARG1 what pours), 政变-01, 至今-01, 精良-01, 提早-01 (ARG2 the amount), 联合-01, 控制-01.
    - 浸-01 / 浸泡-01: ARG1 the thing soaked, ARG2 the water. 洪水 浸泡 扶手 电梯 → (浸泡-01 :ARG1 电梯 :ARG2 洪水). Both runs wrote :ARG0 洪水.
    - 降 暴雨 → 降-01 :ARG1 暴雨.
  - 形容 X 是 / 为 Y → 形容-03 (:ARG0 describer, :ARG1 X, :ARG2 Y). Plain 形容 X → 形容-01.
  - Use `-00` only after the lookup comes back empty:
    - 遇袭-00, 送院-00, 停驶-00, 失联-00, 移除-00, 外宿-00, 诉-00, 穿着-00, 建坊-00, 回放-00, 开考-00, 重考-00, 染疫-00, 奏请-00;
    - 相隔-00 (ARG0 one place, ARG1 the other, ARG2 the distance);
    - 葬-00 (ARG0 the buried);
    - 不战而降-00 (one node; the gold has also written 不战而降-01);
    - 告吹-00 (ARG0 the plan).
    - The gold has also written 失联-01 / 停驶-01 / 移除-01 / 外宿-01 / 开考-01. Either form is close enough.
    - The vehicles that stop running are :ARG1 of 停驶. The person who goes missing is :ARG1 of 失联.
  - Use the lemma as written when PropBank has it: 改为-01 (ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 致力于-01.
- **Space-separated tokens whose joined form PropBank has become one node.** Look up the joined form. This is the only exception to the rule against joining tokens.
  - 贴 出 → 贴出-01; 营养 不 良 → 营养不良-01; 不治 身亡 → 不治身亡-01 (ARG0 the dead).
  - 放 上 → 放上-01 :ARG1 thing :place (X :direction (上)).
  - A joined form PropBank lacks stays split: 难得 一见 → (一见 :mod (难得)). 下定 决心 → two nodes.
- **Never join space-separated tokens in any other case.** Both runs did this again and again.
  - Joined wrongly: 同性恋者, 国家级, 全台, 该次, 捷运系统, 维生流水线, 地震分级, 7.0以上, 立法委员, 总主教, 教育部门, 国会办公室, 防寒保暖, 几乎所有, 反军政府.
  - Write them split: (者 :mod 同性恋); (级 :mod 国家); (部门 :mod 教育); (委员 :mod 立法); (办公室 :mod 国会); (and :op1 防寒 :op2 保暖); (所有 :mod 几乎).
  - The same holds inside names: one `:opN` per token.
- **A verb compound that PropBank lacks, but whose verb part it has, becomes that verb.**
  - 获批 → 批-01. A subject noun 申请 is the bare noun: 申请 获批 → (批-01 :ARG1 (申请)).
  - 批予 → (批-01 :ARG1 (予-01 :ARG2 recipient)). 售予 → 售-01 :ARG2 buyer. 掉往 / 调往 → 调往-01.
  - 启播 → (启-01 :ARG1 (播-01 :aspect habitual)). With the station as agent → (启-02 :ARG0 台 :ARG1 (播-01)).
  - Flood nouns: 水浸 → `(浸-01 :ARG2 (水))` with :aspect process, also as a subject (多区 水浸 → (浸-01 :ARG2 水 :place (区 :mod 多))); 山泥 倾泻 → `(倾泻-01 :ARG1 (山泥))`.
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
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Check the lookup.
  - 大-01 :ARG0 雨势; 有限-01; 薄-01; 困难-01; 均匀-01; 相同-01 / 一样-01 / 不同-01; 安全-01; 异常-01; 保暖-01; 普遍-01; 低-01; 突然-01; 稀少-01.
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - 容易 / 易 + verb is the predicate: (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
  - Exceptions: 高-02 takes :ARG1 (实际 数字 要 高 得 多 → 高-02 :ARG1 数字; never 高-01 :ARG0); 少-01 takes :ARG1.
  - 位于-01 :ARG0 entity :ARG1 place. 下 暴雨 → 下-05 :ARG0 暴雨.
- **"X 是 (由 Y) V 的 (一种) N" defining sentences.** The verb of the relative clause is the root, with X as its argument.
  - 3 美元 金币 是 由 … 设计 … 生产 的 一种 金币 → (设计-01 :ARG0 雕刻师 :ARG1 (金币 :ARG1-of (生产-01 …))).
  - 这种 金币 是 为了 方便 … → (identity-91 :ARG1 金币 :purpose (方便-01 …)).
- **Copulas and possession.**
  - 是 / 为 / 即 / 是指 (X is Y) → `identity-91` :ARG1 X :ARG2 Y.
  - 婚姻 是 一 男 一 女 之间 (X is located "between …") → the gold wrote (exist-91 :ARG1 (之间 :op1 …) :ARG2 婚姻).
  - X 与 Y 没有 (直接) 关系 → the gold wrote (exist-91 :ARG1 (and :op1 X :op2 Y) :ARG2 (关系 :mod 直接) :polarity -).
  - Appositives, glosses and names in the original language → identity-91:
    - 新 时代 集团 子公司 新 时代 传媒 集团 → (company … :ARG1-of (identity-91 :ARG2 (公司 :mod 子 :part company …)));
    - 气象 机构 天文台 / 公立 医疗 机构 医管局 → (organization :name … :ARG1-of (identity-91 :ARG2 (机构 :mod …)));
    - 费尔南德斯 （Víctor Manuel Fernández） → (person :ARG1-of (identity-91 :ARG2 (person :name …))).
  - An occupation before a person's name with no organization → `(person :name … :ARG1-of (have-role-91 :ARG3 (厨师)))`.
  - An English gloss in brackets → a lowercase hyphenated concept via identity-91.
  - Abbreviations in brackets:
    - （简称 X） → `:ARG1-of (简称-01 :ARG2 (x))`;
    - bare （OCHA） → `:ARG1-of (identity-91 :ARG2 (ocha))`. The latest gold instead put the abbreviation into the name as one more op: 联合国 （UN） → (name :op1 "联合国" :op2 "UN"). Either is close.
    - Never make a second named organization for the abbreviation.
  - 拥有 → `have-91`. 具有 → 具有-01 (ARG0 possessor, ARG1 thing) or have-91; both have been gold.
  - 某地 有 N 座 X → exist-91 (ARG1 place, ARG2 theme). 有 before an indefinite subject (有 学校 强制…) → `(学校 :quant (有))`.
  - The object itself is the argument, and a side word (正面 / 背面 / 中间 / 周围) is `:place`: `(have-91 :ARG1 头盔 :ARG2 荧幕 :place (正面))`.
- **Prices and amounts.**
  - A product's price → `(product :ARG1-of (have-value-91 :ARG2 (monetary-quantity …)))`.
  - 推出 X ，定价 3,499 美元 → the root is 推出-01, with have-value-91 on X. 苹果 指 X 会 上市 ，价格 为 … → no 价格 node.
  - Keep 定价-01 only when 定价 is the main verb of its own clause.
  - A money amount right before a noun → put it on the noun itself:
    - 3 美元 金币 → `(金币 :quant 3 :unit (美元))`;
    - 捐出 薪资 2000 元 → `(薪资 :quant 2000 :unit (元))`.
  - Digits + a separate 万 token are multiplied out: 925 万 加元 → :quant 9250000.
  - A single 万元 token stays the unit, with the digits as written: 5.6 万元 → `(monetary-quantity :quant 5.6 :unit (万元))`. Never 56000: both runs got this wrong.
  - 共 X after the amount → `(identity-91 :ARG1 the event :ARG2 (monetary-quantity …))` or :mod 共. Do not repeat X as a second have-value-91.
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)).
  - Magnitudes: 里氏 7.2 级 → `(seismic-quantity :quant 7.2 :unit (级))`. 规模 7.0 以上 的 地震 → `(地震 :mod (seismic-quantity :quant 7.0 :scale (以上)))`, with no 达到-01.
- **Material:** 银质 X → `(X :material (银质))`.
- **Places.**
  - Nested named places joined by 的 (卑诗省 大 温哥华 地区 的 列治文) → a `:part-of` chain from the smaller. Without 的 (台湾 花莲 县; 花莲 县 秀林 乡 和平 村) the gold wrote one name with one :op per token, typed by the smallest unit. Both forms are close enough.
  - Sub-area words (各地, 各区, 南部, 东部, 西岸) → `(各地 :part (country "中国"))`. 中国 各地 → the token 各地 as one node.
  - Members of a group: (工作者 :part 车队).
  - A place in front of a common noun → `:place`: 加拿大 一间 电视台 → (电视台 :place country).
  - A country in front of a named organization or army → `:possessor`. 中国 政府 → (government-organization :name (name :op1 "政府") :possessor (country "中国")).
  - X 的 位置 where something happened → `(位置 :place-of (EVENT …))`.
  - 美国 西岸 时间 星期一 → (date-entity :weekday (星期一) :timezone (西岸 …)).
- **在 + an event noun + 中 (在 暴雨 中) → `:temporal (暴雨)`**, with no 中 node and never :place.
- **An elided head noun → `implicit-argument`.** An unstated predicate (a quoted remark with no verb of saying) → the gold wrote `implicit-predicate` with the remark under it.
- **Coordinates:** 北纬 A 东经 B → `(geographical-coordinate-entity :lat A :long B)` as `:place`.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`.**
  - 不可 饶恕; 不设; 并未 关怀; 无需 上班; 未能 启播 → 启-01 :polarity -; 达不到; 难 保暖 → 保暖-01 :polarity -.
  - Exceptions: 无意-01, 不治身亡-01, 营养不良-01, 不同-01.
- **Embedded yes/no question:** 是否 X → `(truth-value :polarity-of X)`.
- **One graph per sentence line.**
  - A line with several clauses gets one root (and / consecutive / but-91 / contrast-91 / have-concession-91).
  - A line with two sentences → one `and` over both. The gold has written both :snt1/:snt2 and :op1/:op2 under this `and`; either is accepted. Never multi-sentence or two top-level nodes.
  - Two verbs in series with one agent (考查 发现 X) → `and`. But a means verb before a verb of saying (发 视频 表示 / 发文 称) → `(发-01 :ARG0 X :ARG1 (视频) :purpose (表示-01 …))`.
  - and-but only for 不是 A ，而是 B / 不 A ，而是 B.
- **面对 X ，MAIN → `(MAIN :condition (面对-01 :ARG1 X))` (or `:temporal`).** Never a coordinate `:op` of an `and`. The gold did this in three sentences, and both runs got all three wrong.
- **恰逢 X (at the same time as X) → `:temporal (恰逢 :op1 X)`** on the preceding clauses, not a further :op of the `and`.
- **这 / 此 pointing back to a clause of the same sentence → reuse that event's variable.** Do not create a 这 node.
  - 神父 将 被 允许 …，这 … 具有 重要 意义 → (宣布-01 :ARG1 (允许-01 … :ARG0-of (具有-01 :ARG1 意义))).
  - A 这 pointing to another sentence keeps its own node.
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
- **Single tokens stay one node:** 新闻节目, 该台, 该国, 两年, 今后, 各地, 数码制式, 贞节牌坊, 近年, 婚后, 次年, 天主教堂, 首批, 每小时, 一系列.
  - Demonstrative + classifier tokens are split: 这种 / 这座 → `:quant (这) :unit (座)`; 每个 → `:quant (每) :unit (个)`; 一种 → `:quant (一) :unit (种)`.
  - 这场 / 这次 / 本次 → `:mod (这场)`.
- **Classifiers become `:unit`, with the number as `:quant`.**
  - 一间 电视台 → :quant 1 :unit (间); 28 位 议员 → :quant 28 :unit (位); 另 一个 重灾区 → (重灾区 :quant 1 :unit (个) :mod (另)).
  - Ordinals keep their classifier: 第三次 → `:ord (ordinal-entity :value 3 :unit (次))`. 首次 → `:ord (ordinal-entity :value 1 :unit (次))`; never `:mod 首次`.
  - 连续 3 次 空袭 → `:frequency 3 :unit (次) :manner (连续)`. N 人 → `(人 :quant 17)`.
- **Numbers and measures.**
  - Simple numerals become digits.
  - Vague amounts stay nodes: 数, 几, 多, 多家, 数十, 数万, 4万多, 大部分, 一些, 许多.
  - 约 X → `:quant (约 :op1 X)`. 至少 / 超过 / 总共 X → :mod on the noun.
- **Frequencies.**
  - X 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`. One gold put the temporal-quantity directly under :frequency; both are close.
  - 每天 播放 两次 → rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)).
  - Plain 每天 / 每年 / 每小时 → `:frequency (每天)`.
- **`:medium` for languages and channels:** 以 普通话 广播 → :medium (language "普通话").
- **Discourse connectives.**
  - 但 / 但是 / 不过 / 然而 / 却 / 虽然 … 但 → `but-91` (:ARG1 first clause, :ARG2 the clause after 但). 即使 A ，还是 B → but-91.
  - A sentence opening with 但 / 不过:
    - contrast inside the sentence first;
    - otherwise `(but-91 :ARG2 <the whole sentence>)`.
  - A contrast that sits inside reported or taught content goes inside the content, under the speech verb: 教会 教导 A 不 是 罪 ，但 B 却 是 → (教导-01 :ARG0 教会 :ARG2 (contrast-91 :ARG1 (identity-91 … :polarity -) :ARG2 (identity-91 …))). Do not wrap the speech verb in but-91.
  - Contrast without 但 → contrast-91. This covers 而 between clauses (婚姻 只能 是 … ，而 仪式 不 应 …) and opposed clauses about different actors.
  - 尽管 / 虽然 without 但 → have-concession-91, or `:concession` on the main event.
  - A written verb 导致 / 致使 / 促使 / 令 / 使 is the predicate.
  - Cause:
    - 因 / 因为 / 由于 X inside one clause, or a 因为 clause that follows the main clause → `:cause X` on the result. Example: 神父 不能 祝福 …，因为 上帝 不能 祝福 罪恶 → (祝福-01 … :cause (祝福-01 …)).
    - A, 所以 / 因此 B, and 由于 / 因为 A ，所以 B → `have-reason-91` (:ARG1 B the result, :ARG2 A the reason). The gold did this three times in one document, including inside quoted speech. Written inside the result: (B :ARG1-of (have-reason-91 :ARG2 A)). have-cause-91 has been gold once.
    - 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - Results listed after an event → `(EVENT :cause-of (and …))`. Example: 启动 极端 情况 ，全 港 学校 停课 ，上班族 无需 上班; also 出入口 遭遇 水浸 ，约 一百 人 被 困 …，列车 要 停驶.
  - Other connectives:
    - 随着 X → `:temporal (随着 :op1 X)`;
    - 例如 S → `(have-example-91 :ARG2 S)`;
    - 除了 X 外 , Y → `(subtract-91 :ARG1 Y :ARG2 X)`.
  - 以 / 为 / 为了 / 以便 + purpose → `:purpose` on the main event. 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - Successive past events (…后 …; 于是; 随即; 随后; 次年; X 后 继续 …，Y 于 … 落入 …) → `consecutive`, not `and`. Do not keep 随即 / 尔后 as nodes.
  - Lists:
    - 包括 A、B → `(X :ARG0-of (包括-01 :ARG1 (and …)))`. The gold has also written (X :ARG1-of (have-example-91 :ARG2 (and …))).
    - A、B 等 X → `(X :example (and …))`, with no 等 node.
    - 其中 N → include-91.
  - Sources:
    - 据 X 报告 (verb written) → the verb is the root.
    - Bare 根据 / 据 X → `:ARG1-of (have-source-91 :ARG2 X)`. The gold once wrote `:place (声明)`.
- **Change of state:** 改组 为 Y / 转型 为 Y / 改为 → `:end-state Y`; 从 X → `:source X`.
- **Localizers and time frames stay Chinese nodes, with what they govern under `:op1`.**
  - 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 在 购买 时 → :temporal (时 :op1 …).
  - 至 / 截至 / 直至 / 到 DATE → `:temporal (<the token as written> :op1 (date-entity …))`. 截至 stays 截至 and 直至 stays 直至; never shorten them to 至. Both runs did this again.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 当年 / 当时 / 同时 / 此前 / 今后 / 当日 / 其后 / 后续 / 不久 / 次年 / 今年 / 近期 → `:temporal (x / 当年)`.
- **Historical periods → `:era` on the event or entity they date:** 古代, 明代, 清代. 民国 十三 年 → (date-entity :era (民国) :year (十三)).
- **Date-entities and times.**
  - Clock times always have their own variable. The latest gold wrote them as `23h44m`, `05h30m`, `00h15m`, `00h00m`; an earlier gold wrote `h19m30`. Prefer the `23h44m` form.
  - 零时 → 00h00m. 午夜 / 清晨 / 早上 / 晚 / 下午 → `:dayperiod (午夜)` inside the date-entity.
  - 介乎 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (x / 10h00m)) :op2 (date-entity :time (y / 12h00m))))`.
  - 同年 → the year itself, or a re-entrancy to that sentence's date-entity.
  - Weekday and season are Chinese concept nodes: `:weekday (星期六)`.
  - 上午 next to a clock time → the gold wrote `:mod (上午)` on the event.
- **Named entities.**
  - One `:opN` per token; quotation marks “ ” 「 」 are not tokens.
  - A trailing generic word is kept: "花莲" "县"; "1027" "行动".
  - An office name with its whole administrative chain → one government-organization name.
  - 以军 / 以方 → `(军队 :possessor (country "以色列"))`, or the country node for 以方.
- **Named-entity types used by the gold:**
  - TV stations, media groups and tech firms → `company`. Channels and shows → `broadcast-program`. News outlets → `newspaper`.
  - Legislatures and authorities (CRTC, 国会, 铸币局, 政府 as a name, 教育局, 港府, 政务司, 医管局) → `government-organization`. 天文台, 红 新月 会 → `organization`. UN bodies → `international-organization`.
  - Armies:
    - 缅军 / 若开 军 / 人民 防卫军 → `military`;
    - 以色列 国防军 / 哈马斯 → `armed-organization`.
  - Other types:
    - 梵蒂冈 → country; 天主教 → religious-organization; parties → political-party;
    - products → product; festivals → festival; diseases → disease; earthquakes (恒春 地震) → earthquake; storms and typhoons (海葵, 苏拉) → natural-disaster;
    - roads → road; rail lines → railway-line; stations → station; hospitals → facility; parks → park; named operations (1027 行动) → war.
  - Regions:
    - 香港 → city (the latest gold, in every sentence of that document). 台湾 → country-region. 加沙 → local-region;
    - 中国, 美国, 缅甸 → country; cities → city; provinces and 邦 → province or state; counties → county.
  - Nationality: X 籍 / X 人 → `(nationality :name "X")`. A party membership (国民党 籍) → have-org-role-92 :ARG2 political-party.
- **Roles and relations.**
  - A title before a name → `(person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. A title noun alone → `(法官 :ARG3-of (have-org-role-92 :ARG2 org))`.
  - An office before the title is the organization, not a :mod of the title: 政务司 司长 陈国基 → (person :name "陈国基" :ARG1-of (have-org-role-92 :ARG2 (government-organization :name "政务司") :ARG3 (司长))).
  - individual-person is also accepted for a named person.
  - Staff: (人员 :ARG0-of (工作-01 :place org)).
  - Kin → have-rel-role-92: 妻子 徐榛蔚 → (person :ARG1-of (have-rel-role-92 :ARG2 husband :ARG3 (妻子))).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
- **Pronouns and generic people.**
  - A pronoun whose antecedent is in another sentence keeps its own node: (person :refer-person 3rd :refer-number singular). 我 / 我们 → (person :refer-person 1st …), never a 我 node.
  - 咱 / 我们 including the hearer → :refer-person incl.
  - When the antecedent is in the same sentence, reuse its variable.
- **Re-entrancy.** An entity mentioned twice in one sentence is one node.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs.
- **Adverbs become `:mod` concepts:** 亦, 也, 又, 都, 仍, 仍然, 已, 已经, 曾, 遂, 再, 再次, 重新, 一直, 分别, 主要, 还, 均, 另, 原本, 最终, 只好, 一度, 全面, 同样, 只, 只有, 仅.
  - 正 / 正在 / 首先 / 更 / 则 are dropped.
  - 很 / 非常 / 十分 / 太 / 极为 → `:degree`. 最 + adjective → `(have-degree-91 :ARG1 X :ARG2 (adj) :ARG3 (最))` or `(adj :degree (最))`.
  - A record (创下 … 以来 的 最高 / 新高) → the gold wrote no 创下 event: (雨量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最 / 新) :range (以来 :op1 (纪录 …)))).
- **Modal auxiliaries are not nodes.** 应 / 须 / 必须 / 要 / 将 / 能 / 无法 / 可 / 可以 / 会 get no node; 不 stays as `:polarity -`. One gold made 宜-01 / 可以-01 / 必-01 predicates; do not copy that by default.
- **Clause-level adjectives are events with a sense, not have-mod-91.** A heading line is a bare noun node.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.**
  - This holds even under 表示 / 认为 / 称 / 引用: never write `(表示-event :full-affirmative X)` or `(称-event …)`.
  - Negated events → full-negative.
  - Events under 计划 / 申请 / 要求 / 表示 → full-affirmative.
  - 可能 / 似乎 → neutral-affirmative. 难以 → partial-negative.
  - Date-entities and other non-events get no modal triple.
- **Aspect:**
  - Single completed past acts → performance.
  - Ongoing past situations → state or activity.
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
- **Coreference: keep it minimal.**
  - The last golds had 0, 0, 4, 2 and 5 links. The runs wrote 7 to 20 and lost precision. Write at most about 5 per document.
  - Link only:
    - a written pronoun (他 / 他们 / 它 / 其 / 之 / 自己) to its antecedent in an earlier sentence;
    - 该 国 / 当地 / 该 X back to the named place or entity;
    - at most one or two other 这种 / 此 X back-references.
  - Never link:
    - repeated names (方济各, 梵蒂冈, 教育局, 傅崐萁, 缅军, 联合国, 1027 行动, 天文台, 港府) or repeated common nouns (地震, 暴雨, 洪水, 政府, 当局, 学校, 情况, 学生, 校服, 神父);
    - events mentioned again (政变, 遇-01, 启动);
    - places or dates;
    - anything inside one sentence;
    - a node to itself;
    - name or `and` nodes.
  - When in doubt, leave it out.
- **Reported speech.** The content of 称 / 表示 / 认为 / 指 / 指出 / 说 / 写道 goes under :ARG1; the addressee of 对 / 向 X 表示 is :ARG2.
  - The document where something is written is :ARG2 of 写道-01.
  - Do not make 根据 or 说 the root.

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
        :ARG1 (s1y / 遇袭-00
            :ARG0 (s1c / 车队
                :possessor (s1o / organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                    :mod (s1h / 人道主义)))
            :place (s1g / local-region
                :name (s1n2 / name :op1 "加沙" :op2 "地带"))
            :aspect performance)
        :ARG2 (s1k / 空袭-01
            :ARG0 (s1m / armed-organization
                :name (s1n3 / name :op1 "以色列" :op2 "国防军"))
            :ARG1 s1c
            :instrument (s1u / 无人机)
            :frequency 3
            :unit (s1x / 次)
            :manner (s1v / 连续)
            :temporal (s1d / date-entity :year 2024 :month 4 :day 1
                :dayperiod (s1w / 晚))
            :aspect performance)
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1c
        :ARG1 (s1f / 援助
            :mod (s1l / 人道)
            :mod (s1b / 粮食))
        :place (s1e / city
            :name (s1n4 / name :op1 "代尔拜莱赫")
            :part-of (s1z / 中部
                :part s1g))
        :temporal (s1t / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2z / 致使-01
    :ARG0 (s2r / 袭击-01
        :mod (s2t / 这场)
        :aspect performance)
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2h / 人道)
            :part (s2c / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3o / organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3s / 暂停-01
            :ARG0 s3o
            :ARG1 (s3j / 行动
                :mod (s3u / 援助
                    :mod (s3h / 人道))
                :possessor s3o
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3t / 后
            :op1 (s3f / 发生-01
                :ARG1 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3p / 指出-01
        :ARG0 s3o
        :ARG1 (s3r / 饶恕-01
            :ARG1 (s3b / 行为
                :mod (s3m / and
                    :op1 (s3w / 作为-02
                        :ARG0 (s3l2 / 粮食)
                        :ARG1 (s3v / 武器
                            :mod (s3z / 战争))
                        :aspect performance)
                    :op2 (s3k / 袭击-01
                        :ARG1 (s3y / 援助者
                            :mod (s3i / 人道))
                        :aspect performance)))
            :polarity -
            :aspect state)
        :aspect performance)
    :op3 (s3q / and
        :op1 (s3c / 震惊-01
            :ARG0 (s3d / 领袖
                :mod (s3g2 / 各国
                    :mod (s3sh / 世界)))
            :aspect state)
        :op2 (s3e2 / 谴责-01
            :ARG0 s3d
            :ARG1 (s3k2 / 事件
                :mod (s3a2 / 空袭-01
                    :aspect performance))
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country
                :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 s4i
        :ARG1 (s4g / 导致-01
            :ARG0 (s4h / 以为-01
                :ARG0 s4i
                :ARG1 (s4m / 混入-01
                    :ARG0 (s4w / 成员
                        :mod (s4x / 武装)
                        :part (s4k / armed-organization
                            :name (s4n2 / name :op1 "哈马斯")))
                    :ARG1 (s4q / 车队)
                    :aspect performance)
                :aspect performance)
            :ARG1 (s4y / 意外
                :mod (s4z / 不幸)
                :ARG1-of (s4e / identity-91
                    :ARG2 (s4v / 空袭-01
                        :mod (s4t / 这次)
                        :aspect performance)
                    :aspect state))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5a / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5i / 予以-01
        :ARG0 (s5j / country
            :name (s5n3 / name :op1 "以色列")
            :mod (s5f / 方面))
        :ARG1 (s5r / 反击-01
            :ARG0 s5j
            :aspect performance)
        :aspect performance)
    :op3 (s5w / 宣战-01
        :ARG0 s5j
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
    :cause (s6y / 缘故
        :ARG2-of (s6i / include-91
            :ARG1 (s6f / 封锁-01
                :ARG0 (s6c / country
                    :name (s6n2 / name :op1 "以色列"))
                :ARG1 s6g
                :aspect performance)))
    :temporal (s6t / 此后)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7s / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :ARG0-of (s7w / 工作-01
            :place (s7o / international-organization
                :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7j / 简称-01
                    :ARG2 (s7u / unrwa))
                :ARG0-of (s7t / 提供-01
                    :ARG1 (s7a / 援助
                        :mod (s7h / 人道主义))
                    :ARG2 (s7c / 平民
                        :part-of (s7g / local-region
                            :name (s7n2 / name :op1 "加沙")))
                    :aspect activity)))
        :place-of (s7x / 行动))
    :temporal (s7e / 至
        :op1 (s7d / date-entity :year 2024 :month 4 :day 2))
    :mod (s7y / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8t / 通过-01
        :ARG0 (s8f / 法官
            :ARG0-of (s8s / 审理-01
                :ARG1 (s8k / 诉-00
                    :ARG0 (s8z / country
                        :name (s8n / name :op1 "南非"))
                    :ARG1 (s8d / 犯下-01
                        :ARG0 (s8i / country
                            :name (s8n2 / name :op1 "以色列"))
                        :ARG1 (s8r / 罪
                            :mod (s8m / 灭绝-01
                                :ARG1 (s8e / 种族)
                                :aspect process))
                        :aspect performance)
                    :aspect performance)
                :aspect activity)
            :mod (s8y / 一致)
            :part-of (s8g / international-organization
                :name (s8n3 / name :op1 "联合国" :op2 "国际法院")))
        :ARG1 (s8c / 裁决-01
            :mod (s8l / 临时)
            :aspect performance)
        :temporal (s8x / temporal-quantity :quant 3 :unit (s8u / 天)
            :mod (s8q / 前
                :op1 (s8v / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s8w / 要求-02
        :ARG0 s8f
        :ARG1 s8i
        :ARG2 (s8b / and
            :op1 (s8p / 保证-01
                :ARG0 s8i
                :ARG1 (s8j / 进入-01
                    :ARG1 (s8o / 物资
                        :mod (s8h / 救援))
                    :ARG2 (s8g2 / local-region
                        :name (s8n4 / name :op1 "加沙"))
                    :manner (s8k2 / 不受-01
                        :ARG1 (s8z2 / 阻碍
                            :mod (s8r2 / 任何)))
                    :aspect process)
                :aspect process)
            :op2 (s8p2 / 保证-01
                :ARG0 s8i
                :ARG1 (s8y2 / 供应
                    :mod (s8e2 / 水电)
                    :mod (s8m2 / 所需
                        :mod (s8s2 / 基本 :mod (s8l2 / 生活)))
                    :place (s8g3 / local-region
                        :name (s8n5 / name :op1 "加沙" :op2 "地带")))
                :aspect process)
            :op3 (s8e3 / 展开-01
                :ARG0 s8i
                :ARG1 (s8r3 / 救援
                    :mod (s8h2 / 人道主义))
                :aspect process))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG1 (s9b / and-but
        :op1 (s9m / 面临-01
            :ARG0 (s9g / local-region
                :name (s9n / name :op1 "加沙"))
            :ARG1 (s9c / 危机
                :mod (s9d / 大饥荒))
            :polarity -
            :aspect state)
        :op2 (s9f / 发生-01
            :ARG1 (s9d2 / 大饥荒)
            :place s9g
            :aspect activity))
    :ARG2 (s9r / 裁决-01
        :mod (s9l / 临时)
        :aspect performance)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10o / 观察员
        :part (s10u / international-organization
            :name (s10n / name :op1 "联合国")))
    :ARG1 (s10s / 死亡-01
        :ARG0 (s10c / or
            :op1 (s10y / 营养不良-01
                :aspect state)
            :op2 (s10t / 脱水-01
                :aspect state))
        :ARG1 (s10p / 人
            :quant 31
            :ARG2-of (s10i / include-91
                :ARG1 (s10e / 儿童
                    :quant 27)))
        :place (s10g / local-region
            :name (s10n2 / name :op1 "加沙"))
        :mod (s10a / 已经)
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11z / 组织
            :mod (s11h / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / person
                    :name (s11n2 / name :op1 "何塞" :op2 "安德烈斯")
                    :ARG1-of (s11r / have-role-91
                        :ARG3 (s11d / and
                            :op1 (s11k / 厨师)
                            :op2 (s11l / 老板
                                :mod (s11q / 餐馆))))
                    :mod (s11w / 著名))
                :aspect performance))
        :aspect state)
    :op2 (s11t / 致力于-01
        :ARG0 s11o
        :ARG1 (s11f / 提供-01
            :ARG0 s11o
            :ARG1 (s11s / 援助
                :mod (s11x / 食品))
            :ARG2 (s11y / and
                :op1 (s11m / 灾民)
                :op2 (s11e / 难民)
                :ARG1-of (s11u / 影响-01
                    :ARG0 (s11v / or
                        :op1 (s11b / 灾害
                            :mod (s11g / 自然))
                        :op2 (s11j / 冲突
                            :mod (s11k2 / 武装)))
                    :aspect state)
                :place (s11gg / 各地
                    :part (s11sh / 世界)))
            :aspect habitual)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :part (s12m / armed-organization
                :name (s12n / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12c / 汽车
            :possessor (s12o / organization
                :name (s12n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / temporal-quantity :quant 2 :unit (s12u / 天)
            :mod (s12q / 前
                :op1 (s12v / 事发-01
                    :aspect performance)))
        :mod (s12z / 曾)
        :aspect performance)
    :op2 (s12i / 投诉-01
        :ARG0 s12o
        :ARG2 (s12j / country
            :name (s12n3 / name :op1 "以色列"))
        :temporal (s12l / 立刻)
        :aspect performance)
    :op3 (s12y / 要求-01
        :ARG0 s12o
        :ARG1 (s12b / 保障-01
            :ARG1 (s12e / 安全
                :possessor (s12r / 人员
                    :mod (s12h / 人道)
                    :ARG0-of (s12w / 工作-01)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13o / organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13a / 约
            :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13y / 用于-01
            :ARG2 (s13j / 救援
                :mod (s13h / 人道主义))
            :aspect state))
    :source (s13c / 货船
        :place (s13p / 港口
            :part-of (s13b / 北部
                :part (s13g / local-region
                    :name (s13n2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13t / temporal-quantity :quant 1 :unit (s13s / 小时)
        :mod (s13q / 前
            :op1 (s13e / 发生-01
                :ARG1 (s13k / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :possessor (s14g / 组织
            :mod (s14m / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14j / 救援))
            :aspect habitual)
        :quant 1
        :unit (s14u / 辆))
    :ARG2 (s14c / 仓库
        :ARG1-of (s14l / 位于-01
            :ARG0 s14c
            :ARG1 (s14d / city
                :name (s14n / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG0-of (s14e / 用以-01
            :ARG1 (s14f / 存放-01
                :ARG1 (s14r / 粮食
                    :mod (s14s / 救援))
                :aspect habitual)
            :aspect state))
    :manner (s14o / 护送-01
        :ARG0 (s14k / 车队
            :ARG0-of (s14z / 组成-01
                :ARG1 (s14a / 汽车
                    :quant 3
                    :unit (s14b / 辆))
                :aspect state)
            :quant 1
            :unit (s14t / 个))
        :aspect activity)
    :temporal (s14x / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15e / 小型)
            :mod (s15f / 精确 :mod (s15g / 制导))
            :possessor (s15j / 无人机
                :possessor (s15i / military
                    :name (s15n / name :op1 "以军"))))
        :ARG1 (s15h / 汽车
            :ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆)))
        :temporal (s15t / 后
            :op1 (s15m / and
                :op1 (s15x / 卸下-01
                    :ARG0 (s15k / 车队)
                    :ARG1 (s15l / 粮食)
                    :aspect performance)
                :op2 (s15y / 离开-01
                    :ARG0 s15k
                    :ARG1 (s15w / 仓库)
                    :aspect performance)))
        :mod (s15z / 首先)
        :aspect performance)
    :op2 (s15b / and
        :op1 (s15r / 移动-01
            :ARG0 (s15p / 人员
                :ARG1-of (s15s / 存活-01
                    :aspect performance))
            :ARG2 (s15v / 车
                :ord (s15q / ordinal-entity :value 2 :unit (s15uu / 辆)))
            :aspect performance)
        :op2 (s15fl / 逃跑-01
            :ARG0 s15p
            :aspect performance)
        :op3 (s15hl / 呼救-01
            :ARG0 s15p
            :instrument (s15wx / 无线电)
            :ARG2 (s15sj / 上级)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2 :unit (s16u / 辆)))
        :temporal (s16t / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16s / temporal-quantity :quant (s16n / 数十) :unit (s16m / 秒钟))
                :aspect activity))
        :mod (s16y / 也)
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16p / 位置
            :place-of (s16j / 击毁-01
                :ARG1 (s16q / 汽车
                    :ord (s16r / ordinal-entity :value 1 :unit (s16v / 辆)))
                :aspect performance))
        :ARG2 (s16e / distance-quantity :quant (s16z / 约 :op1 900) :unit (s16k / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17c / 继续-01
            :ARG1 (s17d / 逃命-01
                :ARG0 (s17s / 幸存者)
                :aspect activity)
            :temporal (s17m / 移动-01
                :ARG0 s17s
                :ARG2 (s17v / 汽车
                    :ord (s17o / ordinal-entity :value 3 :unit (s17u / 辆)))
                :aspect performance)
            :aspect activity)
        :ARG2 (s17e / 遭到-01
            :ARG0 s17s
            :ARG1 (s17f / 袭击-01
                :instrument (s17w / 无人机)
                :ord (s17p / ordinal-entity :value 3 :unit (s17k / 次))
                :aspect performance)
            :temporal (s17t / 后
                :op1 (s17g / 驶离-01
                    :ARG1 s17s
                    :ARG2 (s17h / 地点
                        :place-of (s17i / 袭击-01
                            :ARG1 (s17j / 车
                                :ord (s17q / ordinal-entity :value 2 :unit (s17r / 辆)))
                            :aspect performance))
                    :extent (s17x / distance-quantity :quant (s17y / 约 :op1 1.6) :unit (s17z / 公里))
                    :aspect performance))
            :aspect performance))
    :op2 (s17l / 身亡-01
        :ARG0 (s17n / 工作者
            :quant 7
            :unit (s17nn / 名)
            :mod (s17hh / 人道)
            :part (s17ch / 车队))
        :mod (s17aa / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18e / 逃离-01
                :ARG1 (s18z / 追杀-01
                    :aspect activity)
                :aspect activity))
        :ARG1 (s18q / distance-quantity :quant 2.43 :unit (s18u / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18c / 车
            :quant (s18m / 几乎 :op1 (s18x / 每))
            :unit (s18y / 辆))
        :manner (s18j / 精确)
        :mod (s18t / 都)
        :aspect performance)
    :op3 (s18i / 命中-01
        :ARG1 (s18k / 车
            :ord (s18o / ordinal-entity :value 2 :unit (s18v / 辆))
            :ARG2-of (s18w / include-91
                :ARG1 s18k
                :ARG2 s18c))
        :manner (s18n / 直接)
        :mod (s18g / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1-of (s19s / have-source-91
        :ARG2 (s19m / military
            :name (s19n / name :op1 "以军")))
    :ARG1 (s19a / and
        :op1 (s19d / 得到-01
            :ARG0 s19m
            :ARG1 (s19q / 情报
                :topic (s19f / 发现-01
                    :ARG0 s19m
                    :ARG1 (s19h / 混-03
                        :ARG0 (s19r / 人员
                            :mod (s19w / 武装)
                            :quant 1
                            :unit (s19u / 名)
                            :ARG0-of (s19c / 持有-01
                                :ARG1 (s19g / 枪械)
                                :aspect state))
                        :place (s19t / 货车
                            :mod (s19x / 该))
                        :aspect state)
                    :aspect performance))
            :temporal (s19dd / 当时)
            :aspect performance)
        :op2 (s19e / 停留-01
            :ARG0 (s19z / and
                :op1 s19r
                :op2 s19t)
            :place (s19k / 仓库)
            :aspect state)
        :op3 (s19i / 离开-01
            :ARG0 (s19v / 车队
                :possessor (s19o / organization
                    :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19k
            :manner (s19l / 路线
                :ARG1-of (s19y / 按照-01
                    :aspect performance)
                :ARG1-of (s19j / 批准-01
                    :ARG0 s19m
                    :temporal (s19p / 事先)
                    :aspect performance))
            :aspect performance))
    :ARG2 (s19xx / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19qq / 确保-01
                    :ARG0 s19bm
                    :ARG1 (s19aq / 安全-01
                        :ARG0 (s19rl / 路线
                            :mod (s19xl / 行驶)
                            :possessor s19v))
                    :aspect process)
                :aspect state))
        :ARG1 (s19ml / 命令
            :mod (s19gj / 攻击-01
                :aspect performance))
        :ARG2 (s19cz / 操作员
            :mod (s19wj / 无人机))
        :mod (s19hh / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20y / 印有-00
            :ARG0 (s20c / and
                :op1 (s20d / 车顶)
                :op2 (s20e / 侧面)
                :part-of (s20q / 汽车
                    :part-of (s20v / 车队)))
            :ARG1 (s20f / 标志
                :possessor (s20g / 团体
                    :mod (s20m / 该)))
            :manner (s20k / 清楚)
            :aspect state)
        :ARG2 (s20h / 发动-01
            :ARG0 (s20j / military
                :name (s20n2 / name :op1 "以军"))
            :ARG1 (s20r / 袭击-01
                :ARG1 s20v
                :place (s20x / 地带
                    :mod (s20t / 冲突
                        :mod (s20u / 去))
                    :ARG1-of (s20i / identity-91
                        :ARG2 (s20w / deconflicted-zone)
                        :aspect state)
                    :ARG1-of (s20l / 控制-01
                        :ARG0 s20j
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / and
        :op1 (s21c / 分析-01
            :ARG0 (s21o / 组织
                :mod (s21d / 调查)
                :mod (s21e / 报导)
                :ARG1-of (s21i / identity-91
                    :ARG2 (s21x / organization
                        :name (s21n / name :op1 "啤令猫"))))
            :ARG1 (s21y / 影像)
            :aspect performance)
        :op2 (s21f / 报导-01
            :ARG0 s21o
            :ARG1 (s21g / have-91
                :ARG1 (s21h / 空袭-01
                    :mod (s21t / 这次)
                    :aspect performance)
                :ARG2 (s21j / 特征
                    :mod (s21k / 空袭
                        :mod (s21l / 精准)
                        :possessor (s21m / country
                            :name (s21n2 / name :op1 "以色列"))))
                :aspect state)
            :aspect performance))
    :op2 (s21p / identity-91
        :ARG1 (s21q / 坐标
            :mod (s21r / 全球定位)
            :possessor (s21s / 空袭-01
                :ord (s21u / ordinal-entity :value 1 :unit (s21v / 次))
                :aspect performance))
        :ARG2 (s21w / 坐标
            :place (s21z / geographical-coordinate-entity :lat 31.4118 :long 34.3231))
        :aspect state)
    :op3 (s21aa / identity-91
        :ARG1 (s21ab / 空袭-01
            :ord (s21ac / ordinal-entity :value 2 :unit (s21ad / 次))
            :aspect performance)
        :ARG2 (s21ae / 坐标
            :place (s21af / geographical-coordinate-entity :lat 31.4168 :long 34.3290))
        :aspect state)
    :op4 (s21ag / identity-91
        :ARG1 (s21ah / 空袭-01
            :ord (s21ai / ordinal-entity :value 3 :unit (s21aj / 次))
            :aspect performance)
        :ARG2 (s21ak / 坐标
            :place (s21al / geographical-coordinate-entity :lat 31.4005 :long 34.3115))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-00
        :ARG0 (s22p / 位置
            :place-of (s22k / 空袭-01
                :ord (s22o / ordinal-entity :value 2 :unit (s22u / 次))
                :aspect performance))
        :ARG1 (s22f / 空袭-01
            :ord (s22q / ordinal-entity :value 1 :unit (s22v / 次))
            :aspect performance)
        :ARG2 (s22d / distance-quantity :quant 800 :unit (s22m / 米))
        :aspect state)
    :op2 (s22c / 隔-01
        :ARG0 (s22g / 空袭-01
            :ord (s22r / ordinal-entity :value 3 :unit (s22w / 次))
            :aspect performance)
        :ARG1 (s22h / 位置
            :place-of (s22i / 空袭-01
                :ord (s22s / ordinal-entity :value 2 :unit (s22x / 次))
                :aspect performance))
        :extent (s22e / distance-quantity :quant 1.6 :unit (s22n / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23g / 获-01
        :ARG0 (s23r / 道路
            :place-of (s23d / 遇袭-00
                :ord (s23o / ordinal-entity :value 2 :unit (s23u / 次))
                :mod (s23h / 头)
                :aspect performance))
        :ARG1 (s23z / 指定-01
            :ARG0 (s23i / country
                :name (s23n / name :op1 "以色列"))
            :ARG1 s23r
            :ARG2 (s23k / 道路
                :mod (s23j / 可用
                    :mod (s23m / 援助
                        :mod (s23l / 人道主义)))
                :ARG1-of (s23x / identity-91
                    :ARG2 (s23y / accessible-road-for-humanitarian-aid)))
            :aspect performance)
        :ARG1-of (s23s / have-source-91
            :ARG2 (s23c / international-organization
                :name (s23n2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23q / identity-91
                    :ARG2 (s23w / ocha))))
        :aspect performance)
    :op2 (s23e / have-place-91
        :ARG1 (s23f / 地点
            :place-of (s23t / 遇袭-00
                :ord (s23p / ordinal-entity :value 3 :unit (s23v / 次))
                :aspect performance))
        :ARG2 (s23b / 旁边
            :op1 (s23rr / 公路
                :mod (s23aa / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24o / organization
            :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24h / 人道)
            :part-of (s24k / organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24c / 穿着-00
                :ARG1 (s24d / 装备
                    :mod (s24e / 保护))
                :aspect state))
        :ARG2 (s24f / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24g / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :ARG1 s24w
            :aspect process)
        :aspect performance)
    :ARG2 (s24z / 不治身亡-01
        :ARG0 s24w
        :mod (s24a / 全员)
        :mod (s24y / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25i / 遗体)
    :ARG2 (s25h / 医院
        :part-of (s25n / 南部
            :part (s25g / local-region
                :name (s25n2 / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26i / 遗体
            :possessor (s26w / 人员
                :quant 6
                :mod (s26o / 外籍)
                :ARG0-of (s26g / 工作-01)))
        :ARG2 (s26h / 原居国)
        :path (s26e / country-region
            :name (s26n / name :op1 "埃及"))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26b / 葬-00
        :ARG0 (s26p / 雇员
            :mod (s26q / nationality
                :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26t / local-region
            :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / 遇难者
        :ARG2-of (s27in / include-91
            :ARG1 (s27p / and
                :op1 (s27b / identity-91
                    :ARG1 (s27c / 人
                        :quant 1)
                    :ARG2 (s27d / nationality
                        :name (s27n / name :op1 "巴勒斯坦")
                        :ARG0-of (s27e / 原居-00
                            :place (s27f / city
                                :name (s27n2 / name :op1 "拉法")
                                :part-of (s27g / 南部
                                    :part (s27h / local-region
                                        :name (s27n3 / name :op1 "加沙")))))))
                :op2 (s27j / 来自-01
                    :ARG0 (s27k / 人 :quant 1)
                    :ARG1 (s27l / country
                        :name (s27n4 / name :op1 "波兰"))
                    :aspect state)
                :op3 (s27m / 来自-01
                    :ARG0 (s27o / 人 :quant 1)
                    :ARG1 (s27q / country
                        :name (s27n5 / name :op1 "澳大利亚"))
                    :aspect state)
                :op4 (s27r / have-91
                    :ARG1 (s27s / 人 :quant 1)
                    :ARG2 (s27t / 国籍
                        :mod (s27u / 双重)
                        :mod (s27v / and
                            :op1 (s27w / country
                                :name (s27n6 / name :op1 "美国"))
                            :op2 (s27x / country
                                :name (s27n7 / name :op1 "加拿大"))))
                    :aspect state)
                :op5 (s27y / 来自-01
                    :ARG0 (s27z / 人
                        :quant 3
                        :mod (s27aa / 另外))
                    :ARG1 (s27ab / country
                        :name (s27n8 / name :op1 "英国"))
                    :aspect state))))
    :op2 (s27ac / 服役-01
        :ARG0 (s27ad / 工作者
            :quant 2
            :unit (s27ae / 名)
            :mod (s27af / 遇难)
            :mod (s27ag / nationality
                :name (s27n9 / name :op1 "英国"))
            :mod (s27ah / 人道))
        :place (s27ai / military
            :name (s27n10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27aj / 曾)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :ARG1 (s28y / 要求-01
        :ARG0 (s28j / 家属
            :possessor (s28w / 工作者
                :mod (s28h / 人道)
                :mod (s28i / nationality
                    :name (s28n / name :op1 "澳大利亚"))))
        :ARG1 (s28d / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28s / 涉及-01
                    :ARG0 (s28e / 事件)
                    :ARG1 (s28r / 罪行
                        :mod (s28q / 战争))
                    :aspect state))
            :aspect process)
        :aspect performance)
    :ARG2 (s28b / and
        :op1 (s28k / 拒绝-01
            :ARG0 (s28l / 家属
                :possessor (s28m / 工作者
                    :mod (s28o / 人道)
                    :mod (s28p / nationality
                        :name (s28n2 / name :op1 "美加"))))
            :ARG1 (s28u / 接受-01
                :ARG0 s28l
                :ARG1 (s28v / 道歉-01
                    :ARG0 (s28z / country
                        :name (s28n3 / name :op1 "以色列"))
                    :aspect performance)
                :aspect process)
            :aspect performance)
        :op2 (s28aa / 要求-01
            :ARG0 s28l
            :ARG1 (s28ab / 展开-01
                :ARG1 (s28ac / 调查-01
                    :mod (s28ad / 独立)
                    :aspect process)
                :aspect process)
            :aspect performance)
        :op3 (s28ae / 要求-02
            :ARG0 s28l
            :ARG1 (s28af / country
                :name (s28n4 / name :op1 "美国"))
            :ARG2 (s28ag / 停止-01
                :ARG0 s28af
                :ARG1 (s28ah / 提供-01
                    :ARG0 s28af
                    :ARG1 (s28ai / 武器)
                    :ARG2 s28z
                    :aspect activity)
                :aspect process)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29o / organization
            :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29x / 协调-01
            :ARG0 s29o
            :ARG1 (s29s / 供应-01
                :ARG1 (s29f / 粮食
                    :quant 340
                    :unit (s29u / 公吨))
                :ARG2 (s29c / 平民
                    :part-of (s29g / local-region
                        :name (s29n2 / name :op1 "加沙")))
                :aspect process)
            :aspect process)
        :mod (s29y / 原本)
        :aspect endeavor)
    :ARG2 (s29a / and
        :op1 (s29z / 折返-01
            :ARG0 (s29d / 船队
                :mod (s29e / 货船)
                :ord (s29q / ordinal-entity :value 2 :unit (s29r / 队))
                :ARG0-of (s29h / 前往-01
                    :ARG2 s29g
                    :purpose (s29i / 运送-01
                        :ARG1 (s29j / 粮食
                            :mod (s29k / 救援))
                        :aspect process)
                    :aspect activity))
            :ARG1 (s29l / country
                :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29m / date-entity :month 4 :day 3)
            :temporal (s29t / 后
                :op1 (s29w / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29v / 暂停-01
                        :ARG0 s29o
                        :ARG1 (s29aa / 行动
                            :mod (s29ab / 人道主义)
                            :place s29g)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29ac / identity-91
            :ARG1 (s29ad / 粮食
                :quant (s29ae / 约 :op1 240)
                :unit (s29af / 公吨)
                :ARG1-of (s29ag / 运载-01
                    :ARG0 s29d
                    :aspect activity))
            :ARG2 (s29ah / 批
                :ord (s29ai / ordinal-entity :value 2)
                :part-of (s29aj / 粮
                    :mod (s29ak / 援助)))
            :aspect state)
        :op3 (s29al / identity-91
            :ARG1 (s29am / 批次
                :ord (s29an / ordinal-entity :value 1)
                :quant 100
                :unit (s29ao / 公吨))
            :ARG2 (s29ap / 批
                :mod (s29aq / 那 :quant 1)
                :ARG1-of (s29ar / 卸下-01
                    :path (s29as / 港口
                        :part-of (s29at / 北部
                            :part s29g))
                    :temporal (s29au / 前
                        :op1 (s29av / 事件
                            :mod (s29aw / 本次)
                            :mod (s29ax / 空袭-01
                                :aspect performance)))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1k)
               (s1k :overlap s1p)
               (document-creation-time :before s2r)
               (s1k :overlap s2r)
               (s2r :overlap s2d)
               (document-creation-time :before s3f)
               (s3f :after s3x)
               (s3x :overlap s3s)
               (s3x :after s3p)
               (s3x :after s3c)
               (s3x :after s3e2)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (s4d :after s4j)
               (document-creation-time :before s5d)
               (s5d :contained s5a)
               (s5a :after s5i)
               (s5i :overlap s5r)
               (s5i :after s5w)
               (s5w :after s5b)
               (document-creation-time :overlap s6m)
               (document-creation-time :before s7e)
               (s7e :contained s7s)
               (document-creation-time :before s8v)
               (s8v :after s8t)
               (s8t :after s8w)
               (s8w :after s8p)
               (document-creation-time :before s9w)
               (s9w :overlap s9m)
               (s9w :overlap s9f)
               (document-creation-time :before s10b)
               (s10b :overlap s10s)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11t)
               (document-creation-time :before s12v)
               (s12v :after s12k)
               (s12k :after s12i)
               (s12i :after s12y)
               (document-creation-time :before s13e)
               (s13e :after s13x)
               (document-creation-time :before s14q)
               (s13x :after s14q)
               (document-creation-time :before s15x)
               (s15x :after s15y)
               (s15y :after s15a)
               (s15a :after s15r)
               (s15r :after s15fl)
               (s15fl :overlap s15hl)
               (document-creation-time :before s16h)
               (s16x :after s16h)
               (s16h :overlap s16j)
               (s16h :overlap s16l)
               (document-creation-time :before s17m)
               (s17m :after s17d)
               (s17d :after s17g)
               (s17g :after s17f)
               (s17f :overlap s17l)
               (document-creation-time :before s18e)
               (s18e :overlap s18h)
               (s18h :overlap s18i)
               (s18e :overlap s18l)
               (document-creation-time :before s19f)
               (s19f :after s19d)
               (s19d :overlap s19e)
               (s19e :overlap s19i)
               (s19i :after s19xx)
               (document-creation-time :before s20z)
               (s20z :after s20y)
               (s20y :overlap s20h)
               (s20h :overlap s20r)
               (document-creation-time :before s21c)
               (s21c :after s21f)
               (s21c :overlap s21p)
               (document-creation-time :before s22b)
               (s22b :overlap s22c)
               (document-creation-time :before s23g)
               (s23g :overlap s23e)
               (document-creation-time :before s24m)
               (s24m :after s24q)
               (s24m :after s24z)
               (document-creation-time :before s25y)
               (document-creation-time :before s26d)
               (s26d :contained s26y)
               (s26y :overlap s26b)
               (document-creation-time :overlap s27ac)
               (document-creation-time :before s28y)
               (s28y :overlap s28k)
               (s28k :overlap s28aa)
               (s28aa :overlap s28ae)
               (document-creation-time :before s29w)
               (s29w :after s29p)
               (s29m :contained s29z)
               (s29t :after s29z)
               (document-creation-time :before s29m)
               (s29z :overlap s29ac)
               (s29z :overlap s29al))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s2z)
            (author :full-affirmative s2r)
            (author :full-affirmative s2d)
            (author :full-affirmative s3x)
            (author :full-affirmative s3s)
            (author :full-affirmative s3p)
            (author :full-negative s3r)
            (author :full-affirmative s3w)
            (author :full-affirmative s3k)
            (author :full-affirmative s3c)
            (author :full-affirmative s3e2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s4g)
            (author :full-affirmative s4h)
            (author :full-affirmative s4m)
            (author :full-affirmative s5a)
            (author :full-affirmative s5i)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6f)
            (author :full-affirmative s7s)
            (author :full-affirmative s7t)
            (author :full-affirmative s8t)
            (author :full-affirmative s8s)
            (author :full-affirmative s8k)
            (author :full-affirmative s8d)
            (author :full-affirmative s8w)
            (s8w :full-affirmative s8p)
            (s8w :full-affirmative s8p2)
            (s8w :full-affirmative s8e3)
            (author :full-affirmative s8v)
            (author :full-affirmative s9w)
            (s9w :full-negative s9m)
            (s9w :full-affirmative s9f)
            (author :full-affirmative s10b)
            (s10b :full-affirmative s10s)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11t)
            (author :full-affirmative s11f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12i)
            (author :full-affirmative s12y)
            (s12y :full-affirmative s12b)
            (author :full-affirmative s12v)
            (author :full-affirmative s13x)
            (author :full-affirmative s13e)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14o)
            (author :full-affirmative s15a)
            (author :full-affirmative s15x)
            (author :full-affirmative s15y)
            (author :full-affirmative s15r)
            (author :full-affirmative s15fl)
            (author :full-affirmative s15hl)
            (author :full-affirmative s16h)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16j)
            (author :full-affirmative s17c)
            (author :full-affirmative s17d)
            (author :full-affirmative s17m)
            (author :full-affirmative s17e)
            (author :full-affirmative s17f)
            (author :full-affirmative s17g)
            (author :full-affirmative s17i)
            (author :full-affirmative s17l)
            (author :full-affirmative s18l)
            (author :full-affirmative s18e)
            (author :full-affirmative s18h)
            (author :full-affirmative s18i)
            (author :full-affirmative s19s)
            (s19s :full-affirmative s19d)
            (s19d :full-affirmative s19f)
            (s19d :full-affirmative s19h)
            (s19s :full-affirmative s19e)
            (s19s :full-affirmative s19i)
            (author :full-affirmative s19xx)
            (author :full-affirmative s20z)
            (s20z :full-affirmative s20y)
            (s20z :full-affirmative s20h)
            (s20z :full-affirmative s20r)
            (author :full-affirmative s21c)
            (author :full-affirmative s21f)
            (s21f :full-affirmative s21g)
            (author :full-affirmative s21p)
            (author :full-affirmative s21aa)
            (author :full-affirmative s21ag)
            (author :full-affirmative s22b)
            (author :full-affirmative s22c)
            (author :full-affirmative s23g)
            (author :full-affirmative s23z)
            (author :full-affirmative s23e)
            (author :full-affirmative s24m)
            (author :full-affirmative s24q)
            (author :full-affirmative s24z)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26b)
            (author :full-affirmative s27b)
            (author :full-affirmative s27j)
            (author :full-affirmative s27m)
            (author :full-affirmative s27r)
            (author :full-affirmative s27y)
            (author :full-affirmative s27ac)
            (author :full-affirmative s28y)
            (s28y :full-affirmative s28d)
            (author :full-affirmative s28k)
            (author :full-affirmative s28aa)
            (author :full-affirmative s28ae)
            (s28ae :full-affirmative s28ag)
            (author :full-affirmative s29p)
            (s29p :full-affirmative s29x)
            (author :full-affirmative s29z)
            (author :full-affirmative s29w)
            (author :full-affirmative s29ac)
            (author :full-affirmative s29al))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14g)
            (s14g :same-entity s19o)
            (s19o :same-entity s20o)
            (s20o :same-entity s24k)
            (s24k :same-entity s29o)
            (s1c :same-entity s2c)
            (s2c :same-entity s14k)
            (s14k :same-entity s15k)
            (s15k :same-entity s19v)
            (s19v :same-entity s20v)
            (s2c :same-entity s17ch)
            (s1k :same-event s2r)
            (s2r :same-event s3k2)
            (s3k2 :same-event s4v)
            (s4v :same-event s13k)
            (s13k :same-event s21h)
            (s1m :same-entity s12m)
            (s12m :same-entity s15i)
            (s15i :same-entity s19m)
            (s19m :same-entity s20j)
            (s2w :same-entity s17n)
            (s2w :same-entity s24w)
            (s4i :same-entity s5j)
            (s5h :same-entity s4k)
            (s8c :same-event s9r)
            (s3x :same-event s29w)
            (s3s :same-event s29v)
            (s1d :same-event s26d))
    )

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / 案
            :ARG1-of (s1y / 遇袭-00
                :ARG0 (s1v / 车队
                    :possessor (s1o / organization
                        :name (s1n1 / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :ARG1-of (s1j / identity-91
                            :ARG2 (s1z / 组织
                                :mod (s1h2 / 人道主义)))))
                :place (s1g / local-region
                    :name (s1n2 / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1e / 空袭-01
            :ARG0 (s1m / armed-organization
                :name (s1n3 / name :op1 "以色列" :op2 "国防军"))
            :ARG1 s1v
            :instrument (s1d2 / 无人机)
            :frequency 3
            :unit (s1u / 次)
            :manner (s1r / 连续)
            :temporal (s1d / date-entity :year 2024 :month 4 :day 1
                :dayperiod (s1dp / 晚))
            :aspect performance)
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1v
        :ARG1 (s1f / 援助-01
            :ARG1 (s1k / 粮食
                :mod (s1m2 / 人道)))
        :place (s1cy / city
            :name (s1n4 / name :op1 "代尔拜莱赫")
            :part-of (s1b / 中部
                :part (s1g2 / local-region
                    :name (s1n5 / name :op1 "加沙" :op2 "地带"))))
        :temporal (s1t / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2z / 致使-01
    :ARG0 (s2a / 袭击-01
        :mod (s2t / 这场)
        :aspect performance)
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2m / 人道)
            :part (s2v / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3w / 宣布-01
        :ARG0 (s3o / organization
            :name (s3n1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3s / 暂停-01
            :ARG0 s3o
            :ARG1 (s3x / 行动-01
                :mod (s3m / 人道)
                :mod (s3m2 / 援助)
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3h / 后
            :op1 (s3f / 发生-01
                :ARG1 (s3e0 / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3o
        :ARG1 (s3r / 饶恕-01
            :polarity -
            :ARG1 (s3b / and
                :op1 (s3c / 作为-02
                    :ARG1 (s3k1 / 粮食)
                    :ARG2 (s3k2 / 武器
                        :mod (s3k3 / 战争))
                    :aspect performance)
                :op2 (s3y / 袭击-01
                    :ARG1 (s3k4 / 援助者
                        :mod (s3m3 / 人道))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s3t / 表示-01
        :ARG0 (s3l / 领袖
            :possessor (s3q / 各国
                :mod (s3m4 / 世界)))
        :ARG1 (s3j / 震惊-01
            :ARG0 s3l
            :aspect state)
        :aspect performance)
    :op4 (s3v / 谴责-01
        :ARG0 s3l
        :ARG1 (s3e / 事件
            :mod (s3k / 空袭-01
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4r / 承认-01
            :ARG0 (s4c / country
                :name (s4n1 / name :op1 "以色列"))
            :ARG1 (s4x / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4c
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 s4c
        :ARG1 (s4i / identity-91
            :ARG1 (s4k / 空袭-01
                :mod (s4t / 这次)
                :aspect performance)
            :ARG2 (s4y / 意外
                :mod (s4m / 不幸)
                :ARG1-of (s4g / 导致-01
                    :ARG0 (s4w / 以为-01
                        :ARG0 s4c
                        :ARG1 (s4h / 混入-01
                            :ARG0 (s4p / 成员
                                :mod (s4q / armed-organization
                                    :name (s4n2 / name :op1 "哈马斯"))
                                :mod (s4z / 武装))
                            :ARG1 (s4v / 车队)
                            :aspect performance)
                        :mod (s4o / 误)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5s / consecutive
        :op1 (s5f / 发动-01
            :ARG0 (s5h / armed-organization
                :name (s5n1 / name :op1 "哈马斯"))
            :ARG1 (s5o / event
                :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
            :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
            :aspect performance)
        :op2 (s5y / 予以-01
            :ARG0 (s5c / 方面
                :possessor (s5k / country
                    :name (s5n3 / name :op1 "以色列")))
            :ARG1 (s5r / 反击-01
                :aspect performance)
            :aspect performance)
        :op3 (s5w / 宣战-01
            :ARG0 s5c
            :ARG1 s5h
            :aspect performance))
    :op2 (s5b / 爆发-01
        :ARG1 (s5z / war
            :name (s5n4 / name :op1 "以色列" :op2 "哈马斯" :op3 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region
        :name (s6n1 / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒
        :mod (s6d / 大)
        :mod (s6e / 人为))
    :cause (s6c / 缘故
        :ARG2-of (s6i / include-91
            :ARG1 (s6b / 封锁-01
                :ARG0 (s6k / country
                    :name (s6n2 / name :op1 "以色列"))
                :ARG1 (s6g2 / local-region
                    :name (s6n3 / name :op1 "加沙" :op2 "地带"))
                :aspect performance)))
    :temporal (s6t / 此后)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7u / 名)
        :ARG0-of (s7w / 工作-01
            :aspect activity)
        :part-of (s7o / international-organization
            :name (s7n1 / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7j / 简称-01
                :ARG2 (s7a / unrwa))
            :ARG0-of (s7t / 提供-01
                :ARG1 (s7h / 援助-01
                    :mod (s7m / 人道主义))
                :ARG2 (s7g / 平民
                    :place (s7l / local-region
                        :name (s7n2 / name :op1 "加沙")))
                :aspect activity)))
    :place (s7x / 行动-01
        :aspect performance)
    :mod (s7y / 已)
    :temporal (s7e / 至
        :op1 (s7dd / date-entity :year 2024 :month 4 :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 通过-01
    :ARG0 (s8f / 法官
        :ARG3-of (s8r / have-org-role-92
            :ARG2 (s8o / international-organization
                :name (s8n1 / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8c / 参与-01
            :ARG1 (s8s / 审理-01
                :ARG1 (s8u / 诉-00
                    :ARG0 (s8a / country
                        :name (s8n2 / name :op1 "南非"))
                    :ARG1 (s8i / country
                        :name (s8n3 / name :op1 "以色列"))
                    :topic (s8z / 罪
                        :mod (s8g / 灭绝-01
                            :ARG1 (s8k / 种族))
                        :ARG1-of (s8d / 犯下-01
                            :ARG0 s8i
                            :aspect performance))
                    :aspect performance)
                :aspect activity)))
    :ARG1 (s8l / 裁决-01
        :mod (s8m / 临时)
        :ARG0-of (s8q / 要求-02
            :ARG1 s8i
            :ARG2 (s8b / and
                :op1 (s8w / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8j / 进入-01
                        :ARG0 (s8y / 物资
                            :mod (s8m2 / 救援))
                        :ARG1 (s8v / local-region
                            :name (s8n4 / name :op1 "加沙"))
                        :manner (s8h / 阻碍-01
                            :polarity -
                            :ARG1 s8y
                            :quant (s8x / 任何)
                            :aspect state)
                        :aspect process)
                    :aspect process)
                :op2 (s8e / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8p / 供应-01
                        :ARG1 (s8sh / 水电
                            :mod (s8r2 / 所需)
                            :mod (s8m3 / 基本)
                            :mod (s8m4 / 生活))
                        :place (s8g3 / local-region
                            :name (s8n5 / name :op1 "加沙" :op2 "地带"))
                        :aspect process)
                    :aspect process)
                :op3 (s8z2 / 展开-01
                    :ARG0 s8i
                    :ARG1 (s8jj / 救援-01
                        :mod (s8m5 / 人道主义)
                        :aspect process)
                    :aspect process))
            :aspect performance))
    :mod (s8yy / 一致)
    :temporal (s8tq / temporal-quantity
        :quant 3
        :unit (s8ud / 天)
        :mod (s8ff / 前
            :op1 (s8sf / 事发-01
                :aspect performance)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG1 (s9b / and-but
        :op1 (s9m / 面临-01
            :polarity -
            :ARG0 (s9g / local-region
                :name (s9n1 / name :op1 "加沙"))
            :ARG1 (s9c / 危机
                :mod (s9f / 大饥荒))
            :aspect state)
        :op2 (s9e / 发生-01
            :ARG1 (s9f2 / 大饥荒)
            :place s9g
            :aspect activity))
    :ARG2 (s9l / 裁决-01
        :mod (s9t / 临时))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10o / 观察员
        :mod (s10u / international-organization
            :name (s10n1 / name :op1 "联合国")))
    :ARG1 (s10d / 死亡-01
        :ARG0 (s10c / or
            :op1 (s10y / 营养不良-01
                :aspect state)
            :op2 (s10t / 脱水-01
                :aspect state))
        :ARG1 (s10r / 人
            :quant 31
            :ARG2-of (s10i / include-91
                :ARG1 (s10k / 儿童
                    :quant 27)))
        :place (s10g / local-region
            :name (s10n2 / name :op1 "加沙"))
        :mod (s10a / 已经)
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / organization
            :name (s11n1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11z / 组织
            :mod (s11m / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / person
                    :name (s11n2 / name :op1 "何塞" :op2 "安德烈斯")
                    :ARG1-of (s11r / have-role-91
                        :ARG3 (s11b / and
                            :op1 (s11h / 厨师
                                :mod (s11f / 著名))
                            :op2 (s11l / 老板
                                :mod (s11x / 餐馆)))))
                :aspect performance))
        :aspect state)
    :op2 (s11t / 致力于-01
        :ARG0 s11o
        :ARG1 (s11v / 提供-01
            :ARG0 s11o
            :ARG1 (s11y / 援助-01
                :mod (s11s / 食品))
            :ARG2 (s11e / and
                :op1 (s11d / 灾民)
                :op2 (s11n / 难民))
            :place (s11g / 各地
                :part (s11w / 世界))
            :aspect habitual)
        :aspect habitual)
    :op3 (s11u / 影响-01
        :ARG0 (s11q / or
            :op1 (s11k / 自然灾害)
            :op2 (s11j / 武装冲突))
        :ARG1 s11e
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :possessor (s12m / armed-organization
                :name (s12n1 / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12c / 汽车
            :possessor (s12o / organization
                :name (s12n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12z / 曾)
        :temporal (s12tq / temporal-quantity
            :quant 2
            :unit (s12d / 天)
            :mod (s12f / 前
                :op1 (s12e / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s12t / 投诉-01
        :ARG0 (s12o2 / organization
            :name (s12n3 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s12i / country
            :name (s12n4 / name :op1 "以色列"))
        :temporal (s12l / 立刻)
        :aspect performance)
    :op3 (s12r / 要求-01
        :ARG0 s12o2
        :ARG1 (s12b / 保障-01
            :ARG1 (s12y / 安全
                :possessor (s12w / 人员
                    :mod (s12m2 / 人道)
                    :ARG0-of (s12g / 工作-01
                        :aspect activity)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13o / organization
        :name (s13n1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13a / 约
            :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13y / 用于-01
            :ARG2 (s13j / 救援-01
                :mod (s13m / 人道主义)
                :aspect process)
            :aspect habitual))
    :source (s13h / 货船
        :place (s13p / 港口
            :place (s13b / 北部
                :part (s13g / local-region
                    :name (s13n2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13tq / temporal-quantity
        :quant 1
        :unit (s13t / 小时)
        :mod (s13q / 前
            :op1 (s13k / 发生-01
                :ARG1 (s13e / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14m / 救援))
            :aspect habitual)
        :part-of (s14g / 组织
            :mod (s14d / 该)))
    :ARG1 (s14c / 仓库
        :ARG1-of (s14l / 位于-01
            :ARG0 s14c
            :ARG1 (s14cy / city
                :name (s14n1 / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG0-of (s14u / 用以-01
            :ARG1 (s14f / 存放-01
                :ARG1 (s14s / 粮食
                    :mod (s14m2 / 救援))
                :aspect habitual)
            :aspect state))
    :manner (s14e / 护送-01
        :ARG0 (s14v / 车队
            :ARG0-of (s14z / 组成-01
                :ARG1 (s14a / 汽车
                    :quant 3
                    :unit (s14u2 / 辆))
                :aspect state)
            :quant 1
            :unit (s14u3 / 个))
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / 卸下-01
        :ARG0 (s15v / 车队)
        :ARG1 (s15s / 粮食)
        :aspect performance)
    :op2 (s15b / 离开-01
        :ARG0 s15v
        :ARG1 (s15w / 仓库)
        :aspect performance)
    :op3 (s15h / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15j / 小型)
            :mod (s15k / 制导
                :mod (s15p / 精确))
            :possessor (s15m / 以军)
            :instrument (s15wr / 无人机))
        :ARG1 (s15q / 汽车
            :ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆)))
        :mod (s15f / 首先)
        :aspect performance)
    :op4 (s15e / and
        :op1 (s15g / 移动-01
            :ARG0 (s15r / 人员
                :ARG1-of (s15x / 存活-01
                    :aspect performance))
            :goal (s15t / 车
                :ord (s15o2 / ordinal-entity :value 2 :unit (s15u2 / 辆)))
            :aspect performance)
        :op2 (s15y / 逃跑-01
            :ARG0 s15r
            :aspect endeavor)
        :op3 (s15z / 呼救-01
            :ARG0 s15r
            :ARG1 (s15sj / 上级)
            :instrument (s15wx / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2 :unit (s16u / 辆)))
        :mod (s16y / 也)
        :temporal (s16b / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16t / 数十)
                :aspect activity))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 (s16p / 位置
            :place-of s16h)
        :ARG1 (s16p2 / 位置
            :place-of (s16k / 击毁-01
                :ARG1 (s16q / 汽车
                    :ord (s16o2 / ordinal-entity :value 1 :unit (s16u2 / 辆)))
                :aspect performance))
        :ARG2 (s16m / distance-quantity
            :quant (s16r / 约
                :op1 900)
            :unit (s16mm / 米))
        :mod (s16j / 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17c / and
            :op1 (s17m / 移动-01
                :ARG0 (s17s / 幸存者)
                :goal (s17q / 汽车
                    :ord (s17o / ordinal-entity :value 3 :unit (s17u / 辆)))
                :aspect performance)
            :op2 (s17k / 继续-01
                :ARG1 (s17t / 逃命-01
                    :ARG0 s17s
                    :aspect endeavor)
                :aspect endeavor))
        :ARG2 (s17g / 遭到-01
            :ARG0 s17s
            :ARG1 (s17r / 袭击-01
                :ARG0 (s17w / 无人机)
                :ord (s17o2 / ordinal-entity :value 3 :unit (s17u2 / 次))
                :aspect performance)
            :temporal (s17h / 后
                :op1 (s17d / 驶离-01
                    :ARG0 s17s
                    :ARG2 (s17p / 地点
                        :place-of (s17e / 袭击-01
                            :ARG1 (s17v / 车
                                :ord (s17o3 / ordinal-entity :value 2 :unit (s17u3 / 辆)))
                            :aspect performance))
                    :extent (s17x / distance-quantity
                        :quant (s17y / 约
                            :op1 1.6)
                        :unit (s17km / 公里))
                    :aspect performance))
            :aspect performance))
    :op2 (s17z / 身亡-01
        :ARG0 (s17gw / 工作者
            :quant 7
            :unit (s17un / 名)
            :mod (s17m2 / 人道)
            :part (s17cv / 车队))
        :mod (s17qy / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18c / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18e / 逃离-01
                :ARG1 (s18z / 追杀-01
                    :aspect performance)
                :aspect performance))
        :ARG1 (s18q / distance-quantity
            :quant 2.43
            :unit (s18u / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18v / 车
            :quant (s18m / 每)
            :unit (s18u2 / 辆)
            :mod (s18j / 几乎))
        :manner (s18p / 精确)
        :mod (s18du / 都)
        :aspect performance)
    :op3 (s18i / 命中-01
        :ARG1 (s18w / 车
            :ord (s18o / ordinal-entity :value 2 :unit (s18u3 / 辆)))
        :manner (s18x / 直接)
        :mod (s18g / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19g / 得到-01
            :ARG0 (s19m / military
                :name (s19n1 / name :op1 "以军"))
            :ARG1 (s19i / 情报
                :ARG1-of (s19c / 称-01
                    :ARG1 (s19f / 发现-01
                        :ARG1 (s19p / 人员
                            :quant 1
                            :mod (s19w / 武装)
                            :ARG0-of (s19h / 持有-01
                                :ARG1 (s19q / 枪械)
                                :aspect state)
                            :ARG0-of (s19x / 混-03
                                :ARG1 (s19t / 货车
                                    :mod (s19d / 该))
                                :aspect state))
                        :temporal (s19e / 当时)
                        :aspect performance)))
            :aspect performance)
        :op2 (s19k / contrast-91
            :ARG1 (s19l / 停留-01
                :ARG0 (s19y / and
                    :op1 s19p
                    :op2 s19t)
                :place (s19ck / 仓库)
                :aspect state)
            :ARG2 (s19o / 离开-01
                :ARG0 (s19v / 车队
                    :possessor (s19org / organization
                        :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19ck
                :manner (s19r / 按照-01
                    :ARG1 (s19rt / 路线
                        :ARG1-of (s19z / 获得-01
                            :ARG0 s19v
                            :ARG1 (s19ap / 批准-01
                                :ARG0 s19m
                                :aspect performance)
                            :temporal (s19sx / 事先)
                            :aspect performance)))
                :aspect performance)))
    :ARG2 (s19j / 下达-01
        :ARG0 (s19u / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19qb / 确保-01
                    :ARG1 (s19an / 安全-01
                        :ARG0 (s19rt2 / 路线
                            :mod (s19xs / 行驶)
                            :possessor s19v)
                        :aspect state)
                    :aspect process)
                :aspect state))
        :ARG1 (s19ml / 命令
            :mod (s19gj / 攻击-01
                :aspect performance))
        :ARG2 (s19op / 操作员
            :mod (s19wr / 无人机))
        :mod (s19hs / 还是)
        :aspect performance)
    :ARG1-of (s19hv / have-source-91
        :ARG2 s19m))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / organization
        :name (s20n1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20y / 印-01
            :ARG1 (s20s / 标志
                :possessor (s20t / 团体
                    :mod (s20d / 该)))
            :place (s20a / and
                :op1 (s20c / 车顶
                    :part-of (s20q / 汽车
                        :part-of (s20v / 车队)))
                :op2 (s20f / 侧面
                    :part-of s20q))
            :manner (s20m / 清楚)
            :aspect state)
        :ARG2 (s20x / 袭击-01
            :ARG0 (s20j / 以军)
            :ARG1 s20v
            :place (s20g / 地带
                :mod (s20k / 去冲突)
                :ARG1-of (s20i / identity-91
                    :ARG2 (s20r / deconflicted-zone))
                :ARG1-of (s20h / 控制-01
                    :ARG0 s20j
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21n1 / name :op1 "啤令猫")
            :ARG1-of (s21i0 / identity-91
                :ARG2 (s21z / 组织
                    :mod (s21m / 调查)
                    :mod (s21m2 / 报导))))
        :ARG1 (s21y / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21h / have-91
            :ARG1 (s21k / 空袭-01
                :mod (s21t / 这次)
                :aspect performance)
            :ARG2 (s21c / 特征
                :possessor (s21p / 空袭-01
                    :mod (s21j / 精准)
                    :possessor (s21q / country
                        :name (s21n2 / name :op1 "以色列")))))
        :aspect performance)
    :op3 (s21i1 / identity-91
        :ARG1 (s21x / 坐标
            :mod (s21d / 全球)
            :mod (s21d2 / 定位)
            :possessor (s21e1 / 空袭-01
                :ord (s21o1 / ordinal-entity :value 1 :unit (s21u1 / 次))
                :aspect performance))
        :ARG2 (s21g1 / geographical-coordinate-entity :lat 31.4118 :long 34.3231)
        :aspect state)
    :op4 (s21i2 / identity-91
        :ARG1 (s21x2 / 坐标
            :possessor (s21e2 / 空袭-01
                :ord (s21o2 / ordinal-entity :value 2 :unit (s21u2 / 次))
                :aspect performance))
        :ARG2 (s21g2 / geographical-coordinate-entity :lat 31.4168 :long 34.3290)
        :aspect state)
    :op5 (s21i3 / identity-91
        :ARG1 (s21x3 / 坐标
            :possessor (s21e3 / 空袭-01
                :ord (s21o3 / ordinal-entity :value 3 :unit (s21u3 / 次))
                :aspect performance))
        :ARG2 (s21g3 / geographical-coordinate-entity :lat 31.4005 :long 34.3115)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG0 (s22p / 位置
            :place-of (s22f / 发生-01
                :ARG1 (s22k / 空袭-01
                    :ord (s22o / ordinal-entity :value 2 :unit (s22u / 次))
                    :aspect performance)
                :aspect performance))
        :ARG1 (s22i / implicit-argument
            :ord (s22o2 / ordinal-entity :value 1 :unit (s22u2 / 次)))
        :ARG2 (s22d / distance-quantity
            :quant 800
            :unit (s22m / 米))
        :aspect state)
    :op2 (s22g / 隔-01
        :ARG0 (s22k2 / 空袭-01
            :ord (s22o3 / ordinal-entity :value 3 :unit (s22u3 / 次))
            :aspect performance)
        :ARG1 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22km / 公里))
        :mod (s22l / 离
            :op1 (s22p2 / 位置
                :possessor (s22k3 / 空袭-01
                    :ord (s22o4 / ordinal-entity :value 2 :unit (s22u4 / 次)))))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :ARG1 (s23g / 获-01
        :ARG0 (s23r / 道路
            :place-of (s23d / 遇袭-00
                :ARG0 (s23p / 地点
                    :ord (s23o / ordinal-entity :value 2 :unit (s23u / 次)))
                :aspect performance)
            :ARG1-of (s23i / identity-91
                :ARG2 (s23a / accessible-road-for-humanitarian-aid)))
        :ARG1 (s23z / 指定-01
            :ARG0 (s23k / country
                :name (s23n1 / name :op1 "以色列"))
            :ARG2 (s23r2 / 道路
                :mod (s23m / 人道主义)
                :mod (s23m2 / 援助)
                :mod (s23m3 / 可用))
            :aspect performance)
        :aspect performance)
    :ARG2 (s23w / 位于-01
        :ARG0 (s23t / 地点
            :ord (s23o2 / ordinal-entity :value 3 :unit (s23u2 / 次)))
        :ARG1 (s23b / 旁边
            :op1 (s23h / 公路
                :mod (s23d2 / 这条)))
        :aspect state)
    :ARG1-of (s23hv / have-source-91
        :ARG2 (s23o3 / international-organization
            :name (s23n2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (s23i2 / identity-91
                :ARG2 (s23oc / ocha)))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24y / 移送-01
        :ARG0 (s24o / organization
            :name (s24n1 / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24m / 人道)
            :ARG0-of (s24c / 穿着-00
                :ARG1 (s24e / 装备
                    :mod (s24p / 保护))
                :aspect state)
            :part-of (s24org / organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :ARG2 (s24h / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :part-of (s24cy / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect performance)
        :aspect performance)
    :ARG2 (s24z / 不治身亡-01
        :ARG0 s24w
        :mod (s24f / 全员)
        :mod (s24l / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25i / 遗体)
    :ARG2 (s25h / 医院
        :part (s25s / 南部
            :part (s25g / local-region
                :name (s25n1 / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26i / 遗体
            :possessor (s26w / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26m / 外籍)
                :ARG0-of (s26g / 工作-01
                    :aspect activity)))
        :ARG2 (s26o / 原居国)
        :path (s26e / country
            :name (s26n1 / name :op1 "埃及"))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26z / 葬-00
        :ARG0 (s26p / 雇员
            :mod (s26n / nationality
                :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / identity-91
        :ARG1 (s27p1 / 人
            :quant 1
            :ARG1-of (s27in1 / include-91
                :ARG2 (s27d / 遇难者))
            :ARG0-of (s27j / 居-01
                :place (s27c / city
                    :name (s27n1 / name :op1 "拉法")
                    :part-of (s27s / 南部
                        :part (s27g / local-region
                            :name (s27n2 / name :op1 "加沙"))))
                :mod (s27o / 原)
                :aspect state))
        :ARG2 (s27n / nationality
            :name (s27n3 / name :op1 "巴勒斯坦"))
        :aspect state)
    :op2 (s27l / 来自-01
        :ARG0 (s27p2 / 人
            :quant 1
            :ARG1-of (s27in2 / include-91
                :ARG2 s27d))
        :ARG1 (s27pl / country
            :name (s27n4 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27m / 来自-01
        :ARG0 (s27p3 / 人
            :quant 1
            :ARG1-of (s27in3 / include-91
                :ARG2 s27d))
        :ARG1 (s27au / country
            :name (s27n5 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27h / have-91
        :ARG1 (s27p4 / 人
            :quant 1
            :ARG1-of (s27in4 / include-91
                :ARG2 s27d))
        :ARG2 (s27gj / 国籍
            :mod (s27sh / 双重)
            :mod (s27b / and
                :op1 (s27us / country
                    :name (s27n6 / name :op1 "美国"))
                :op2 (s27ca / country
                    :name (s27n7 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27q / 来自-01
        :ARG0 (s27p5 / 人
            :quant 3
            :mod (s27ot / 另外)
            :ARG1-of (s27in5 / include-91
                :ARG2 s27d))
        :ARG1 (s27uk / country
            :name (s27n8 / name :op1 "英国"))
        :aspect state)
    :op6 (s27f / 服役-01
        :ARG0 (s27w / 工作者
            :quant 2
            :unit (s27u / 名)
            :mod (s27r / 遇难)
            :mod (s27uk2 / nationality
                :name (s27n9 / name :op1 "英国"))
            :mod (s27h2 / 人道)
            :ARG1-of (s27in6 / include-91
                :ARG2 s27p5))
        :place (s27mi / military
            :name (s27n10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27z / 曾)
        :aspect state))

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :ARG1 (s28y / 要求-01
        :ARG0 (s28j / 家属
            :possessor (s28w / 工作者
                :mod (s28m / 人道)
                :mod (s28n / nationality
                    :name (s28n1 / name :op1 "澳大利亚"))))
        :ARG1 (s28d / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28s / 涉及-01
                    :ARG0 (s28e / 事件)
                    :ARG1 (s28z / 罪行
                        :mod (s28zz / 战争))
                    :aspect state))
            :aspect process)
        :aspect performance)
    :ARG2 (s28a / and
        :op1 (s28r / 拒绝-01
            :ARG0 (s28j2 / 家属
                :possessor (s28w2 / 工作者
                    :mod (s28m2 / 人道)
                    :mod (s28n2 / nationality
                        :name (s28n3 / name :op1 "美加"))))
            :ARG1 (s28q / 接受-01
                :ARG0 s28j2
                :ARG1 (s28dq / 道歉-01
                    :ARG0 (s28i / country
                        :name (s28n4 / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28y2 / 要求-01
            :ARG0 s28j2
            :ARG1 (s28k / 展开-01
                :ARG1 (s28dc / 调查-01
                    :mod (s28du / 独立)
                    :aspect process)
                :aspect process)
            :aspect performance)
        :op3 (s28y3 / 要求-02
            :ARG0 s28j2
            :ARG1 (s28us / country
                :name (s28n5 / name :op1 "美国"))
            :ARG2 (s28st / 停止-01
                :ARG0 s28us
                :ARG1 (s28tg / 提供-01
                    :ARG0 s28us
                    :ARG1 (s28wq / 武器)
                    :ARG2 s28i
                    :aspect habitual)
                :aspect process)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29p / 计划-01
            :ARG0 (s29o / organization
                :name (s29n1 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29x / 协调-01
                :ARG0 s29o
                :ARG1 (s29g / 供应-01
                    :ARG1 (s29f / 粮食
                        :quant 340
                        :unit (s29u / 公吨))
                    :ARG2 (s29pm / 平民
                        :place (s29gz / local-region
                            :name (s29n2 / name :op1 "加沙")))
                    :aspect process)
                :aspect process)
            :mod (s29y / 原本)
            :aspect endeavor)
        :ARG2 (s29z / 折返-01
            :ARG0 (s29s / 船队
                :mod (s29d / 货船)
                :ord (s29o2 / ordinal-entity :value 2 :unit (s29u2 / 队))
                :ARG0-of (s29q / 前往-01
                    :ARG1 s29gz
                    :purpose (s29y2 / 运送-01
                        :ARG1 (s29s2 / 粮食
                            :mod (s29m / 救援))
                        :aspect process)
                    :aspect activity))
            :ARG1 (s29cy / country
                :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29dt / date-entity :month 4 :day 3)
            :temporal (s29h / 后
                :op1 (s29w / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29t / 暂停-01
                        :ARG0 s29o
                        :ARG1 (s29xd / 行动-01
                            :mod (s29m2 / 人道主义)
                            :place s29gz)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29i / identity-91
        :ARG1 (s29l / 粮食
            :quant (s29ab / 约
                :op1 240)
            :unit (s29u3 / 公吨)
            :ARG1-of (s29yz / 运载-00
                :ARG0 s29s
                :aspect activity))
        :ARG2 (s29e / 批
            :ord (s29o3 / ordinal-entity :value 2)
            :part-of (s29fg / 粮
                :mod (s29m3 / 援助)))
        :aspect state)
    :op3 (s29i2 / identity-91
        :ARG1 (s29k / 批次
            :ord (s29o4 / ordinal-entity :value 1)
            :quant 100
            :unit (s29u4 / 公吨))
        :ARG2 (s29e2 / 批
            :quant 1
            :ARG1-of (s29j / 卸下-01
                :ARG1 s29e2
                :path (s29pt / 港口
                    :part-of (s29nb / 北部
                        :part (s29gb / local-region
                            :name (s29n4 / name :op1 "加沙"))))
                :temporal (s29hh / 前
                    :op1 (s29kz / 空袭-01
                        :mod (s29bc / 本次)
                        :aspect performance))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1e)
               (document-creation-time :before s1p)
               (s1p :overlap s1e)
               (document-creation-time :before s2d)
               (s1e :overlap s2a)
               (s2a :overlap s2d)
               (document-creation-time :before s3w)
               (s3w :after s3f)
               (s3w :overlap s3s)
               (document-creation-time :before s3z)
               (document-creation-time :before s3t)
               (document-creation-time :before s4r)
               (s4r :overlap s4d)
               (document-creation-time :before s4j)
               (document-creation-time :before s5d)
               (s5d :contained s5f)
               (s5f :before s5y)
               (s5y :before s5w)
               (s5w :before s5b)
               (document-creation-time :before s6m)
               (document-creation-time :before s7dd)
               (s7dd :contained s7d)
               (document-creation-time :before s8t)
               (s1e :after s8t)
               (s8t :overlap s8q)
               (document-creation-time :before s9w)
               (document-creation-time :before s10b)
               (s10b :overlap s10d)
               (document-creation-time :overlap s11i)
               (document-creation-time :before s12k)
               (s12k :before s12t)
               (s12t :overlap s12r)
               (document-creation-time :before s13x)
               (s13x :before s13k)
               (s13k :overlap s13e)
               (s13x :before s14q)
               (document-creation-time :before s14q)
               (s14q :before s15a)
               (s15a :before s15b)
               (s15b :before s15h)
               (s15h :before s15g)
               (s15g :before s15y)
               (s15y :overlap s15z)
               (s15h :before s16h)
               (s16x :before s16h)
               (s16k :before s16h)
               (s16h :before s17m)
               (s17m :before s17k)
               (s17d :before s17g)
               (s17g :before s17z)
               (s17z :overlap s17g)
               (s17m :overlap s18e)
               (s18e :overlap s18h)
               (s18h :overlap s18i)
               (s19g :before s19j)
               (s19l :overlap s19o)
               (document-creation-time :before s19j)
               (s20z :after s20x)
               (document-creation-time :before s20z)
               (s20x :overlap s20y)
               (document-creation-time :before s21f)
               (s21f :before s21b)
               (s21e1 :before s21e2)
               (s21e2 :before s21e3)
               (s22f :after s21e1)
               (document-creation-time :before s22g)
               (document-creation-time :before s23g)
               (s23g :overlap s23w)
               (document-creation-time :before s24y)
               (s24y :before s24z)
               (document-creation-time :before s25y)
               (s24z :before s25y)
               (document-creation-time :before s26d)
               (s26d :contained s26y)
               (s26y :overlap s26z)
               (document-creation-time :overlap s27i)
               (document-creation-time :before s27f)
               (document-creation-time :before s28y)
               (s28y :overlap s28r)
               (document-creation-time :before s29dt)
               (s29dt :contained s29z)
               (s29p :before s29w)
               (s29w :before s29z)
               (s29w :before s29t)
               (document-creation-time :before s29p))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s1y)
            (author :full-affirmative s1i)
            (author :full-affirmative s2a)
            (author :full-affirmative s2d)
            (author :full-affirmative s2z)
            (author :full-affirmative s3w)
            (author :full-affirmative s3s)
            (author :full-affirmative s3z)
            (author :full-negative s3r)
            (author :full-affirmative s3c)
            (author :full-affirmative s3y)
            (author :full-affirmative s3t)
            (author :full-affirmative s3j)
            (author :full-affirmative s3v)
            (author :full-affirmative s3f)
            (author :full-affirmative s4r)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s4w)
            (author :full-affirmative s4h)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5y)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d)
            (author :full-affirmative s8t)
            (author :full-affirmative s8q)
            (author :full-affirmative s8w)
            (author :full-affirmative s8e)
            (author :full-affirmative s8z2)
            (author :full-affirmative s8u)
            (author :full-affirmative s8d)
            (author :full-affirmative s9w)
            (author :full-negative s9m)
            (author :full-affirmative s9e)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11t)
            (author :full-affirmative s11v)
            (author :full-affirmative s12k)
            (author :full-affirmative s12t)
            (author :full-affirmative s12r)
            (author :full-affirmative s12b)
            (author :full-affirmative s13x)
            (author :full-affirmative s14q)
            (author :full-affirmative s15a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15h)
            (author :full-affirmative s15g)
            (author :full-affirmative s15y)
            (author :full-affirmative s15z)
            (author :full-affirmative s16h)
            (author :full-affirmative s16l)
            (author :full-affirmative s16k)
            (author :full-affirmative s16x)
            (author :full-affirmative s17m)
            (author :full-affirmative s17k)
            (author :full-affirmative s17t)
            (author :full-affirmative s17g)
            (author :full-affirmative s17d)
            (author :full-affirmative s17e)
            (author :full-affirmative s17z)
            (author :full-affirmative s18c)
            (author :full-affirmative s18e)
            (author :full-affirmative s18h)
            (author :full-affirmative s18i)
            (author :full-affirmative s19g)
            (author :full-affirmative s19j)
            (author :full-affirmative s19z)
            (author :full-affirmative s20z)
            (author :full-affirmative s20x)
            (author :full-affirmative s20y)
            (author :full-affirmative s21f)
            (author :full-affirmative s21b)
            (author :full-affirmative s22g)
            (author :full-affirmative s22x)
            (author :full-affirmative s23g)
            (author :full-affirmative s23z)
            (author :full-affirmative s23w)
            (author :full-affirmative s24y)
            (author :full-affirmative s24z)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26z)
            (author :full-affirmative s27f)
            (author :full-affirmative s27l)
            (author :full-affirmative s28y)
            (author :full-affirmative s28r)
            (author :full-affirmative s28k)
            (author :full-affirmative s28y3)
            (author :full-affirmative s29p)
            (author :full-affirmative s29x)
            (author :full-affirmative s29z)
            (author :full-affirmative s29w)
            (author :full-affirmative s29t))
    :coref ((s1v :same-entity s2v)
            (s1v :same-entity s14v)
            (s1v :same-entity s15v)
            (s1v :same-entity s17cv)
            (s1v :same-entity s19v)
            (s1v :same-entity s20v)
            (s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14g)
            (s14g :same-entity s19org)
            (s19org :same-entity s20o)
            (s20o :same-entity s24org)
            (s24org :same-entity s29o)
            (s1e :same-event s2a)
            (s2a :same-event s3k)
            (s3k :same-event s4k)
            (s4k :same-event s21k)
            (s2w :same-entity s17gw)
            (s17gw :same-entity s24w)
            (s1m :same-entity s12m)
            (s15m :same-entity s19m)
            (s19m :same-entity s20j)
            (s8l :same-event s9l)
            (s3s :same-event s29t)
            (s3w :same-event s29w)
            (s13e :same-event s29kz)
            (s1e :same-event s21e1)
            (s21e1 :same-event s22k)
            (s19m :same-entity s15m)))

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
  the gold has, you do not: identity-91 :ARG1 案; 案; identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; international-organization :possessor 车队; international-organization; international-organization :name name; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; name :op1 "国防军"; country :possessor armed-organization; country ... (33 more)
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG1 遇袭-00; 车队 :possessor organization; organization; organization :name name; organization :mod 人道主义; identity-91 :ARG2 空袭-01; name :op2 "国防军"; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1 ... (10 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 致使-01; 致使-01 :ARG0 袭击-01; 致使-01 :ARG1 身亡-01; 工作者 :unit 名; 名; 身亡-01 :mod 全员; 全员; 致使-01 :aspect performance
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization; identity-91 :ARG1 行为; identity-91 ... (16 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 暂停-01 :ARG1 行动; 行动; 行动 :mod 援助; 援助; 援助 :mod 人道; 行动 :possessor organization; 行动 :place local-region; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 指出-01 :ARG0 organization ... (11 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG1 identity-91; identity-91 :ARG1 空袭-01; identity-91 :ARG2 意外; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯; 以为-01 :manner 误 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG1 导致-01; 成员 :mod 武装; 武装; 成员 :part armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 以为-01 :aspect performance; identity-91 :ARG1 意外; identity-91 :ARG2 空袭-01
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive :op2 and; and; and :op1 予以-01; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: consecutive :op2 予以-01; country :mod 方面; 方面; 反击-01 :ARG0 country; consecutive :op3 宣战-01; 宣战-01 :ARG1 armed-organization; consecutive :op4 爆发-01; name :op2 "哈马斯"; name :op3 "战争"
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: 面临-01 :temporal 此后; 此后; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 人员 :unit 名; 名; 工作-01 :aspect habitual; 简称-01 :aspect state; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道主义; 平民 :place local-region; 身亡-01 :temporal 行动-01; 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 提供-01 :ARG1 援助; 援助; 援助 :mod 人道主义; local-region :part 平民; 行动 :place 人员; 行动
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 灭绝-01 :aspect performance; 审理-01 :aspect performance; 参与-01 :aspect performance; 通过-01 :mod 一致; 进入-01 :ARG0 物资; 物资 :mod 救援-01 ... (27 more)
  you have, the gold does not: 审理-01 :ARG0 法官; 诉-00 :ARG1 犯下-01; 灭绝-01 :aspect process; 审理-01 :aspect activity; 法官 :mod 一致; international-organization :part 法官; 裁决-01 :mod 临时; 临时; 通过-01 :temporal temporal-quantity; 事发-01 :aspect performance; 保证-01 :ARG0 country; 进入-01 :ARG1 物资; 物资 :mod 救援; 救援 ... (28 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :aspect state
  you have, the gold does not: 危机 :mod 大饥荒; 面临-01 :polarity -; 面临-01 :aspect state; 发生-01 :ARG1 大饥荒; 发生-01 :place local-region; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; include-91 :ARG1 人; 人; 人 :quant 27; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童; identity-91 :aspect state
  you have, the gold does not: 观察员 :part international-organization; 营养不良-01 :aspect state; 脱水-01 :aspect state; include-91 :ARG1 儿童; 儿童 :quant 27; 死亡-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: identity-91 :ARG1 international-organization; international-organization; international-organization :name name; name :op2 "·"; name :op3 "安德烈斯"; 老板 :possessor 餐馆; and :mod 著名; 致力于-01 :ARG0 international-organization; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民 ... (6 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; name :op2 "安德烈斯"; 老板 :mod 餐馆; person :mod 著名; 致力于-01 :ARG0 organization; 提供-01 :ARG0 organization; 提供-01 :ARG1 援助; 援助; 援助 :mod 食品; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or ... (5 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; 投诉-01 :ARG0 international-organization; country; country :name name; name ... (8 more)
  you have, the gold does not: name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; temporal-quantity :quant 2; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :ARG0 organization; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-01; 要求-01 :ARG0 organization; 要求-01 :ARG1 保障-01 ... (3 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 用于-01 :ARG2 救援-01; 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name ... (3 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 用于-01 :ARG2 救援; 救援; 救援 :mod 人道主义; 人道主义; 北部 :part 港口; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 前往-01 :ARG1 仓库; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity; 前往-01 :aspect activity; 护送-01 :aspect performance
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 运送-01 :aspect habitual; 前往-01 :ARG2 仓库; 位于-01 :ARG1 仓库; 粮食 :mod 救援; 救援; 存放-01 :aspect habitual; 护送-01 :aspect activity; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 导弹 :mod 制导; 制导 :mod 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 汽车 :part 车队; consecutive :op3 and; 存活-01 :ARG0 人员 ... (7 more)
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :mod 精确; 精确 :mod 制导; 导弹 :possessor 无人机; 无人机 :possessor military; military; military :name name; name :op1 "以军"; 命中-01 :temporal 后; 后; 后 :op1 and; 命中-01 :mod 首先; 首先; consecutive :op2 and ... (8 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor
  you have, the gold does not: 行驶-01 :ARG0 车; 行驶-01 :aspect activity; 命中-01 :mod 也; 也
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :purpose 继续-01; 逃命-01 :aspect endeavor; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 袭击-01 :ARG0 无人机; consecutive :op2 身亡-01
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 继续-01; 逃命-01 :ARG0 幸存者; 逃命-01 :aspect activity; 继续-01 :temporal 移动-01; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 袭击-01 :instrument 无人机; 驶离-01 :ARG1 幸存者; and :op2 身亡-01; 身亡-01 :mod 全员; 全员
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; 过程; 命中-01 :mode expressive
  you have, the gold does not: 距离 :mod 逃离-01; 逃离-01 :aspect activity; 车 :quant 几乎; 几乎 :op1 每; 每; 车 :unit 辆; 命中-01 :mod 都; 都; 辆; include-91 :ARG2 车; include-91; include-91 :ARG1 车; include-91 :ARG2 车; 命中-01 :mod 更 ... (1 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 人员 :mod 武装-01 ... (40 more)
  you have, the gold does not: have-source-91 :ARG1 but-91; have-source-91 :ARG2 military; military; military :name name; name :op1 "以军"; but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG0 military; 情报 :topic 发现-01; 发现-01 :ARG0 military; 发现-01 :ARG1 混-03; 人员 :mod 武装; 武装; 得到-01 :temporal 当时 ... (17 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 印有-01 :manner 清楚; 印有-01 :aspect state; 发动-01 :ARG0 军队; 军队; country :possessor 军队 ... (9 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; but-91 :ARG1 印有-00; 印有-00; 印有-00 :ARG0 and; 汽车 :part and; 印有-00 :ARG1 标志; 标志 :possessor 团体; 印有-00 :manner 清楚; 印有-00 :aspect state; 发动-01 :ARG0 military; military; military :name name ... (11 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG0 organization; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01 ... (22 more)
  you have, the gold does not: and :op1 and; 分析-01 :ARG0 组织; 组织 :mod 调查; 调查; 组织 :mod 报导; 报导; identity-91 :ARG1 组织; identity-91 :ARG2 organization; 报导-01 :ARG0 组织; 报导-01 :ARG1 have-91; have-91; have-91 :ARG1 空袭-01; have-91 :ARG2 特征; 特征 :mod 空袭 ... (39 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; distance-quantity :unit "米"; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument; 空袭-01 :place implicit-argument; 隔-00 :ARG1 位置; 隔-00 :ARG2 distance-quantity; 隔-00 :aspect state
  you have, the gold does not: ordinal-entity :unit 次; 次; 相隔-00 :ARG1 空袭-01; ordinal-entity :unit 次; 次; distance-quantity :unit 米; 米; and :op2 隔-01; 隔-01; 隔-01 :ARG0 空袭-01; 空袭-01; 空袭-01 :ord ordinal-entity; ordinal-entity :unit 次; 次 ... (13 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 地点 :place 道路; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; 可用-01 :ARG0 道路; 可用-01; 可用-01 :purpose 援助-01; 援助-01; 援助-01 :aspect performance; 援助-01 :mod 人道主义; 可用-01 :aspect state ... (5 more)
  you have, the gold does not: 遇袭-00 :place 道路; ordinal-entity :value 2; ordinal-entity :unit 次; 次; 遇袭-00 :mod 头; 头; 道路 :mod 可用; 可用; 可用 :mod 援助; 援助; 援助 :mod 人道主义; have-source-91 :ARG1 获-01; 遇袭-00 :ord ordinal-entity; ordinal-entity :unit 次 ... (5 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; international-organization; international-organization :name name; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01
  you have, the gold does not: but-91 :ARG1 移送-01; organization :part 工作者; organization; organization :name name; 装备 :mod 保护; 保护; 穿着-00 :aspect state; facility :place city; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; 抢救-01 :ARG1 工作者; 抢救-01 :aspect process; but-91 :ARG2 不治身亡-01
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部
  you have, the gold does not: 南部 :part 医院
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 人员 :unit 名; 名; 运回-01 :path country; country; country :name name; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 雇员 :mod country; country; country :name name
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 运回-01 :path country-region; country-region; country-region :name name; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 雇员 :mod nationality; nationality; nationality :name name
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person; person; person :quant 1 ... (26 more)
  you have, the gold does not: and :op1 遇难者; and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; identity-91 :ARG2 nationality; 原居-00 :ARG0 nationality; 原居-00; 原居-00 :place city; 南部 :part city; and :op2 来自-01; 来自-01 :ARG0 人; 人 ... (34 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; 调查-01 :aspect performance; and :op2 and; and; 工作者 :possessor 家属; 工作者 :mod and; and; and :op1 nationality; and :op2 nationality; nationality; nationality :name name; name :op1 "加拿大"; 接受-01 :ARG0 道歉-01 ... (18 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-01; 家属 :possessor 工作者; 调查-01 :aspect process; contrast-91 :ARG2 and; 家属 :possessor 工作者; 工作者 :mod nationality; name :op1 "美加"; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; 接受-01 :aspect process; and :op2 要求-01; 要求-01; 要求-01 :ARG0 家属 ... (8 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor ... (52 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; local-region :part 平民; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity ... (43 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 表示-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 表示-01(s3)); (author :full-affirmative 空袭-01(s3)); (author :full-affirmative 发生-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)) ... (268 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (空袭-01(s1) :overlap 袭击-01(s2)); (袭击-01(s2) :overlap 身亡-01(s2)); (author :full-affirmative 致使-01(s2)); (车队(s1) :same-entity 车队(s2)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :after 指出-01(s3)); (宣布-01(s3) :after 震惊-01(s3)); (宣布-01(s3) :after 谴责-01(s3)); (author :full-affirmative 震惊-01(s3)); (organization(s1) :same-entity organization(s3)); (袭击-01(s2) :same-event 事件(s3)); (道歉-01(s4) :after 坚持-01(s4)); (事件(s3) :same-event 空袭-01(s4)); (予以-01(s5) :after 宣战-01(s5)); (宣战-01(s5) :after 爆发-01(s5)); (country(s4) :same-entity country(s5)); (armed-organization(s5) :same-entity armed-organization(s4)); (document-creation-time :overlap 面临-01(s6)); (document-creation-time :before 至(s7)); (至(s7) :contained 身亡-01(s7)); (事发-01(s8) :after 通过-01(s8)); (通过-01(s8) :after 要求-02(s8)); (要求-02(s8) :full-affirmative 保证-01(s8)); (要求-02(s8) :full-affirmative 保证-01(s8)); (要求-02(s8) :full-affirmative 展开-01(s8)); (author :full-affirmative 事发-01(s8)) ... (97 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91 :ARG2 遇袭-00; international-organization :possessor 车队; international-organization; international-organization :name name; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; name :op1 "国防军"; country :possessor armed-organization; country; country :name name; 车队; international-organization :possessor 车队 ... (20 more)
  you have, the gold does not: and; and :op1 identity-91; 遇袭-00 :ARG1 案; 车队 :possessor organization; organization; organization :name name; identity-91 :ARG1 organization; identity-91 :ARG2 空袭-01; name :op2 "国防军"; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1 ... (7 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 致使-01; 致使-01 :ARG0 袭击-01; 致使-01 :ARG1 身亡-01; 工作者 :unit 名; 名; 身亡-01 :mod 全员; 全员; 致使-01 :aspect performance
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 行动-01 :mod 援助-01; 援助-01; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization; 饶恕-01 :ARG1 行为; 行为; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :ARG0 粮食 ... (16 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 行动-01 :mod 援助; 援助; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 指出-01 :ARG0 organization; 饶恕-01 :ARG1 and; 作为-02 :ARG1 粮食; 作为-02 :ARG2 武器; 作为-02 :aspect performance; and :op3 表示-01 ... (10 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯; 以为-01 :manner 误; 以为-01 :aspect state; 坚持-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 成员 :mod armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 成员 :mod 武装; 武装; 以为-01 :mod 误; 以为-01 :aspect performance; 坚持-01 :aspect performance
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive :op2 and; and :op1 予以-01; 予以-01 :ARG0 country; and :op2 宣战-01; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: and :op1 consecutive; consecutive :op2 予以-01; 予以-01 :ARG0 方面; 方面; 方面 :possessor country; consecutive :op3 宣战-01; 宣战-01 :ARG0 方面; 宣战-01 :ARG1 armed-organization; and :op2 爆发-01; name :op2 "哈马斯"; name :op3 "战争"
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: local-region; local-region :name name; name; name :op1 "加沙"; name :op2 "地带"; 面临-01 :temporal 此后; 此后; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :aspect state; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 工作-01 :aspect activity; international-organization :part 人员; 身亡-01 :place 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 诉-00 :ARG2 犯下-01; 灭绝-01 :aspect performance; 审理-01 :aspect performance; 参与-01 :aspect performance; 裁决-01 :aspect performance; and :op2 要求-02; 要求-02 :ARG0 法官; and; 物资 :mod 救援-01; 救援-01 :aspect performance; 阻碍-01 :ARG1 进入-01; 阻碍-01 :mod 任何; 阻碍-01 :aspect performance ... (14 more)
  you have, the gold does not: 诉-00 :topic 罪; 审理-01 :aspect activity; 裁决-01 :mod 临时; 临时; 要求-02 :ARG0 裁决-01; 保证-01 :ARG0 country; 物资 :mod 救援; 救援; 进入-01 :manner 阻碍-01; 阻碍-01 :ARG1 物资; 阻碍-01 :quant 任何; 阻碍-01 :aspect state; 进入-01 :aspect process; 保证-01 :aspect process ... (18 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 面临-01 :polarity -; 危机 :mod 大饥荒; 面临-01 :aspect state; 发生-01 :ARG1 大饥荒; 发生-01 :place local-region; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; include-91 :ARG1 人; 人; 人 :quant 27; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童; identity-91 :aspect state
  you have, the gold does not: 观察员 :mod international-organization; 营养不良-01 :aspect state; 脱水-01 :aspect state; include-91 :ARG1 儿童; 儿童 :quant 27; 死亡-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: identity-91 :ARG1 international-organization; international-organization; international-organization :name name; name :op2 "·"; name :op3 "安德烈斯"; 老板 :possessor 餐馆; and :mod 著名; 致力于-01 :ARG0 international-organization; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and ... (11 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; name :op2 "安德烈斯"; 厨师 :mod 著名; 老板 :mod 餐馆; 致力于-01 :ARG0 organization; 提供-01 :ARG0 organization; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 提供-01 :place 各地; 提供-01 :aspect habitual; 致力于-01 :aspect habitual ... (7 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; 投诉-01 :ARG0 international-organization; country; country :name name ... (8 more)
  you have, the gold does not: 狙击手 :possessor armed-organization; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :mod 曾; 曾; temporal-quantity :quant 2; and :op2 投诉-01; 投诉-01 :ARG0 organization; organization; organization :name name; name :op1 "世界"; name :op2 "中央" ... (10 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01 ... (2 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 用于-01 :aspect habitual; 港口 :place 北部; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 货车 :unit 辆; 货车 :quant 1; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity; 前往-01 :aspect activity ... (2 more)
  you have, the gold does not: 物资 :mod 救援; 救援; 运送-01 :aspect habitual; 组织 :part 货车; 位于-01 :ARG1 仓库; 粮食 :mod 救援; 救援; 存放-01 :aspect habitual; 护送-01 :aspect activity; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; and :op1 卸下-01; and :op2 离开-01; consecutive :op2 命中-01; 导弹 :mod 无人机; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name; name :op1 "以色列"; 汽车 :part 车队; consecutive :op3 and ... (7 more)
  you have, the gold does not: consecutive :op1 卸下-01; consecutive :op2 离开-01; consecutive :op3 命中-01; 导弹 :possessor 以军; 以军; 导弹 :instrument 无人机; 命中-01 :mod 首先; 首先; consecutive :op4 and; 存活-01 :ARG1 人员; 存活-01 :aspect performance; and :op2 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect endeavor ... (1 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十; temporal-quantity :unit 秒钟; 秒钟; 离-02 :ARG0 车
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :duration 数十; 行驶-01 :aspect activity; 离-02 :ARG0 位置; 命中-01 :place 位置; 位置; 离-02 :mod 仅有; 仅有
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 移动-01 :purpose 继续-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; consecutive :op2 身亡-01
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :goal 汽车; and :op2 继续-01; 逃命-01 :ARG0 幸存者; 继续-01 :aspect endeavor; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 驶离-01 :ARG0 幸存者; and :op2 身亡-01 ... (2 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 追杀-01 :aspect activity; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; 过程; 命中-01 :mode expressive
  you have, the gold does not: 距离 :mod 逃离-01; 追杀-01 :aspect performance; 车 :quant 每; 每; 车 :unit 辆; 车 :mod 几乎; 命中-01 :mod 都; 都; 辆; 命中-01 :mod 更; 更
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 人员 :unit 名; 名 ... (37 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG0 military; military; military :name name; name :op1 "以军"; 称-01 :ARG1 情报; 称-01; 称-01 :ARG1 发现-01; 发现-01 :ARG1 人员; 人员 :mod 武装; 武装; 混-03 :ARG1 货车; and :op2 contrast-91 ... (18 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 印有-01 :manner 清楚; 印有-01 :aspect state; but-91 :ARG2 发动-01; 发动-01; 发动-01 :ARG0 军队 ... (14 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; but-91 :ARG1 印-01; 印-01; 印-01 :ARG1 标志; 标志 :possessor 团体; 印-01 :place and; 汽车 :part 车顶; 汽车 :part 侧面; 印-01 :manner 清楚; 印-01 :aspect state; but-91 :ARG2 袭击-01; 袭击-01 :ARG0 以军 ... (8 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and ... (19 more)
  you have, the gold does not: 组织 :mod 调查; 调查; 组织 :mod 报导; 报导; 报导-01 :ARG1 have-91; have-91; have-91 :ARG1 空袭-01; have-91 :ARG2 特征; 特征 :possessor 空袭-01; 空袭-01 :mod 精准; 空袭-01 :possessor country; and :op3 identity-91; identity-91 :ARG1 坐标; 坐标 ... (33 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 空袭-01 :place 位置; distance-quantity :unit "米"; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument; 空袭-01 :place implicit-argument; 隔-00 :ARG1 位置; 隔-00 :ARG2 distance-quantity; 隔-00 :aspect state
  you have, the gold does not: 发生-01 :place 位置; 发生-01; 发生-01 :ARG1 空袭-01; ordinal-entity :unit 次; 次; 发生-01 :aspect performance; ordinal-entity :unit 次; 次; distance-quantity :unit 米; 米; and :op2 隔-01; 隔-01; 隔-01 :ARG0 空袭-01; ordinal-entity :unit 次 ... (14 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 指定-01 :ARG1 道路; 道路; 可用-01 :ARG0 道路; 可用-01; 可用-01 :purpose 援助-01 ... (16 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 获-01; 遇袭-00 :place 道路; 遇袭-00 :ARG0 地点; 地点 :ord ordinal-entity; ordinal-entity :value 2; ordinal-entity :unit 次; 次; 道路 :mod 人道主义; 道路 :mod 援助; 援助; 道路 :mod 可用; 可用; contrast-91 :ARG2 位于-01 ... (12 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; international-organization; international-organization :name name; facility :part city; name :op1 "代尔拜莱赫"; but-91 :op2 不治身亡-01
  you have, the gold does not: but-91 :ARG1 移送-01; 装备 :mod 保护; 保护; 穿着-00 :aspect state; organization :part 工作者; organization; organization :name name; city :part facility; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; but-91 :ARG2 不治身亡-01
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 雇员 :mod country; country; country :name name
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 工作-01 :aspect activity; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 雇员 :mod nationality; nationality; nationality :name name
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 居-02 :mod 原; 居-02 :aspect state; and :op2 person; person; person :quant 1 ... (23 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; include-91 :ARG1 人; 居-01 :ARG0 人; 居-01; 居-01 :place city; 南部 :part city; 居-01 :mod 原; 居-01 :aspect state; identity-91 :ARG2 nationality; identity-91 :aspect state ... (48 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; 调查-01 :aspect performance; and :op2 and; and; 工作者 :possessor 家属; 工作者 :mod and; and; and :op1 nationality; and :op2 nationality; nationality; nationality :name name; name :op1 "加拿大"; 接受-01 :ARG0 道歉-01 ... (16 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-01; 家属 :possessor 工作者; 调查-01 :aspect process; contrast-91 :ARG2 and; 家属 :possessor 工作者; 工作者 :mod nationality; name :op1 "美加"; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op2 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 展开-01 ... (6 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance ... (46 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :place local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队 ... (38 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 空袭-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)) ... (280 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (document-creation-time :before 提供-01(s1)); (提供-01(s1) :overlap 空袭-01(s1)); (document-creation-time :before 身亡-01(s2)); (空袭-01(s1) :overlap 袭击-01(s2)); (袭击-01(s2) :overlap 身亡-01(s2)); (author :full-affirmative 致使-01(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :after 发生-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (document-creation-time :before 指出-01(s3)); (document-creation-time :before 表示-01(s3)); (author :full-affirmative 震惊-01(s3)); (organization(s1) :same-entity organization(s3)); (袭击-01(s2) :same-event 空袭-01(s3)); (document-creation-time :before 坚持-01(s4)); (空袭-01(s3) :same-event 空袭-01(s4)); (发动-01(s5) :before 予以-01(s5)); (予以-01(s5) :before 宣战-01(s5)); (宣战-01(s5) :before 爆发-01(s5)); (document-creation-time :before 面临-01(s6)); (date-entity(s7) :contained 身亡-01(s7)); (document-creation-time :before 通过-01(s8)); (空袭-01(s1) :after 通过-01(s8)); (通过-01(s8) :overlap 要求-02(s8)); (裁决-01(s8) :same-event 裁决-01(s9)) ... (75 more)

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
