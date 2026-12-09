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
  - 酷似-01 (ARG0 X, ARG1 what X resembles), 发-01 (发 视频 / 文章), 着-01 (wear; ARG1 the clothes), 习惯-01 (ARG0 who, ARG1 the habit), 异常-01 (ARG0 the thing described), 降温-01, 散落-01, 宜-01, 留置-01 (ARG1 the person held).
  - Check every -00 you are about to write against the lookup.
- **Other senses and roles:**
  - 限于:
    - 限于-01 (ARG0 theme, ARG1 range): X 的 广播 范围 限于 卑诗省 → (限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 province);
    - 限于-02 (ARG0 thing limited, ARG1 range, ARG2 predicate): 继续 限于 卑诗省 以内 广播 → (继续-01 :ARG1 (限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01 …))).
  - Simple -01 senses:
    - 服务-01, 来自-01 (ARG0 thing, ARG1 source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01, 入学-01, 别具一格-01, 不得人心-01, 好玩-01, 连线-01;
    - 头戴-01 (ARG0 the wearer, ARG1 what is worn), 温书-01, 入读-01 (ARG1 the institution), 发挥-01, 落下-03 (ARG1 what is left behind);
    - 收礼-01, 半倒-01, 促进-01, 做好-01, 倒塌-01.
  - 授权-01 (ARG0 the authorizer, ARG1 the thing authorized; 授权 发行 X → :ARG1 (发行-01 …)).
  - 设有-01: ARG0 agent, ARG1 thing set up, ARG2 location. 设 / 设于 → 设-01 (ARG1 thing, ARG3 location).
  - 转型 为 Y → 转型-01 :ARG0 the thing :end-state Y (:source for 从 X).
  - 不同 → 不同-01 :ARG0 the things compared. 同-01 :polarity - is also accepted. As a modifier: 不同 程度 → (程度 :mod (不同)).
  - 罹难-01, 受伤-01, 身亡-01: PropBank puts the one who dies or is injured as :ARG0. One gold wrote :ARG1.
  - 死亡-01: ARG0 the cause, ARG1 the one who dies. 因 营养不良 或 脱水 而 死亡 → (死亡-01 :ARG0 (or :op1 营养不良-01 :op2 脱水-01) :ARG1 (人 :quant 31)).
  - 发生 地震 / 事故 → the gold wrote (发生-01 :ARG1 (地震) :place LOCATION). Put the location on :place, never on an ARG.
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
    - 要求 + act only → 要求-01 :ARG1 act.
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
  - 批评 + what was said (批评 其 "…") → 批评-01 :ARG1 the content (the gold's choice).
  - 当选-01: ARG0 the person elected, ARG1 the position.
  - 令-01: ARG0 causer, ARG1 causee, ARG2 predicate.
  - 允许-01: ARG0 allower, ARG1 allowed party, ARG2 the allowed act. Passive 神父 被 允许 祝福 → the gold wrote (允许-01 :ARG1 (祝福-01 :ARG0 神父)).
  - 呼吁 + content clause → 呼吁-02 :ARG1 content. 呼吁 X 做 Y → 呼吁-01.
  - Earlier documents: 指出-01, 开火-01, 投诉-01, 饶恕-01, 行动-01, 援助-01, 空袭-01, 袭击-01 (ARG0 attacker, ARG1 target), 废除-01, 执政-01, 同-01.
  - Weather and disaster vocabulary:
    - 隔-01: ARG0 the thing separated, ARG1 what separates.
    - 开往-01: ARG0 vehicle, ARG1 source, ARG2 goal.
    - 残留-01, 倾泻-01 (ARG1 what pours), 浸-01 (ARG2 what it is soaked in), 政变-01, 至今-01, 精良-01, 开小差-01, 提早-01 (ARG2 the amount), 联合-01, 控制-01.
    - 降 暴雨 → 降-01 :ARG1 暴雨.
  - 形容 X 是 / 为 Y → 形容-03 (:ARG0 describer, :ARG1 X, :ARG2 Y). Plain 形容 X → 形容-01.
  - Use `-00` only after the lookup comes back empty:
    - 遇袭-00, 送院-00, 停驶-00, 失联-00, 移除-00, 外宿-00, 诉-00, 穿着-00, 建坊-00, 回放-00, 开考-00, 重考-00, 染疫-00, 奏请-00;
    - 相隔-00 (ARG0 one place, ARG1 the other, ARG2 the distance);
    - 葬-00 (ARG0 the buried);
    - 不战而降-00 (one node);
    - 告吹-00 (ARG0 the plan).
    - The gold has also written 失联-01 / 停驶-01 / 移除-01 / 外宿-01 / 开考-01. Either form is close enough.
    - The vehicles that stop running are :ARG1 of 停驶. The person who goes missing is :ARG1 of 失联.
  - Use the lemma as written when PropBank has it: 改为-01 (ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 致力于-01.
- **Space-separated tokens whose joined form PropBank has become one node.** Look up the joined form. This is the only exception to the rule against joining tokens.
  - 贴 出 → 贴出-01; 营养 不 良 → 营养不良-01; 不治 身亡 → 不治身亡-01 (ARG0 the dead).
  - 放 上 → 放上-01 :ARG1 thing :place (X :direction (上)).
  - A joined form PropBank lacks stays split: 难得 一见 → (一见 :mod (难得)). 下定 决心 → two nodes.
- **Never join space-separated tokens in any other case.** Both runs did this again and again.
  - Joined wrongly: 同性恋者, 国家级, 全台, 该次, 捷运系统, 维生流水线, 地震分级, 7.0以上, 立法委员, 总主教, 教育部门, 国会办公室, 防寒保暖.
  - Write them split: (者 :mod 同性恋); (级 :mod 国家); (部门 :mod 教育); (委员 :mod 立法); (办公室 :mod 国会); (and :op1 防寒 :op2 保暖).
  - The same holds inside names: one `:opN` per token.
- **A verb compound that PropBank lacks, but whose verb part it has, becomes that verb.**
  - 获批 → 批-01. A subject noun 申请 is the bare noun: 申请 获批 → (批-01 :ARG1 (申请)).
  - 批予 → (批-01 :ARG1 (予-01 :ARG2 recipient)). 售予 → 售-01 :ARG2 buyer. 掉往 / 调往 → 调往-01.
  - 启播 → (启-01 :ARG1 (播-01 :aspect habitual)). With the station as agent → (启-02 :ARG0 台 :ARG1 (播-01)).
  - Flood nouns: 水浸 → `(浸-01 :ARG2 (水))`; 山泥 倾泻 → `(倾泻-01 :ARG1 (山泥))`.
  - Do not split other single noun tokens.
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
- **Aspectual verbs 开始 / 继续 + verb: the aspectual verb is the head.**
  - 开始 播放 X → (开始-01 :ARG0 agent :ARG1 (播放-01 …)).
  - 继续 逃命 → (继续-01 :ARG1 (逃命-01)).
  - Never `:mod 开始` / `:mod 继续`.
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Check the lookup.
  - 大-01 :ARG0 雨势; 有限-01; 薄-01; 困难-01; 均匀-01; 相同-01 / 一样-01 / 不同-01; 安全-01; 异常-01; 保暖-01.
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - 容易 / 易 + verb is the predicate: (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
  - Exceptions: 高-02 takes :ARG1; 少-01 takes :ARG1.
  - 位于-01 :ARG0 entity :ARG1 place. 下 暴雨 → 下-05 :ARG0 暴雨.
  - 浸泡-01 :ARG1 thing soaked :ARG2 the water.
- **"X 是 (由 Y) V 的 (一种) N" defining sentences.** The verb of the relative clause is the root, with X as its argument.
  - 3 美元 金币 是 由 … 设计 … 生产 的 一种 金币 → (设计-01 :ARG0 雕刻师 :ARG1 (金币 :ARG1-of (生产-01 …))).
  - 这种 金币 是 为了 方便 … → (identity-91 :ARG1 金币 :purpose (方便-01 …)).
- **Copulas and possession.**
  - 是 / 为 / 即 / 是指 (X is Y) → `identity-91` :ARG1 X :ARG2 Y.
  - 婚姻 是 一 男 一 女 之间 (X is located "between …") → the gold wrote (exist-91 :ARG1 (之间 :op1 …) :ARG2 婚姻).
  - Appositives, glosses and names in the original language → identity-91:
    - 新 时代 集团 子公司 新 时代 传媒 集团 → (company … :ARG1-of (identity-91 :ARG2 (公司 :mod 子 :part company …)));
    - 费尔南德斯 （Víctor Manuel Fernández） → (person :ARG1-of (identity-91 :ARG2 (person :name …))).
  - An occupation before a person's name with no organization → `(person :name … :ARG1-of (have-role-91 :ARG3 (厨师)))`.
  - An English gloss in brackets → a lowercase hyphenated concept via identity-91.
  - Abbreviations in brackets:
    - （简称 X） → `:ARG1-of (简称-01 :ARG2 (x))`;
    - bare （OCHA） → `:ARG1-of (identity-91 :ARG2 (ocha))`.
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
  - Sub-area words (各地, 南部, 东部, 西岸) → `(各地 :part (country "中国"))`. 中国 各地 → the token 各地 as one node.
  - Members of a group: (工作者 :part 车队).
  - A place in front of a common noun → `:place`: 加拿大 一间 电视台 → (电视台 :place country).
  - A country in front of a named organization or army → `:possessor`. 中国 政府 → (government-organization :name (name :op1 "政府") :possessor (country "中国")).
  - X 的 位置 where something happened → `(位置 :place-of (EVENT …))`.
  - 美国 西岸 时间 星期一 → (date-entity :weekday (星期一) :timezone (西岸 …)).
- **An elided head noun → `implicit-argument`.** An unstated predicate (a quoted remark with no verb of saying) → the gold wrote `implicit-predicate` with the remark under it.
- **Coordinates:** 北纬 A 东经 B → `(geographical-coordinate-entity :lat A :long B)` as `:place`.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`.**
  - 不可 饶恕; 不设; 并未 关怀; 无需 上班; 未能 启播 → 启-01 :polarity -; 达不到; 难 保暖 → 保暖-01 :polarity -.
  - Exceptions: 无意-01, 不治身亡-01, 营养不良-01, 不同-01.
- **Embedded yes/no question:** 是否 X → `(truth-value :polarity-of X)`.
- **One graph per sentence line.**
  - A line with several clauses gets one root (and / consecutive / but-91 / contrast-91 / have-concession-91).
  - A line with two sentences → `(and :op1 … :op2 …)`. The gold wrote :snt1/:snt2 under and once, and :op once; prefer :op. Never multi-sentence or two top-level nodes.
  - Two verbs in series with one agent (考查 发现 X) → `and`. But a means verb before a verb of saying (发 视频 表示 / 发文 称) → `(发-01 :ARG0 X :ARG1 (视频) :purpose (表示-01 …))`.
  - and-but only for 不是 A ，而是 B / 不 A ，而是 B.
- **面对 X ，MAIN → `(MAIN :condition (面对-01 :ARG1 X))` (or `:temporal`).** Never a coordinate `:op` of an `and`. The gold did this in three sentences, and both runs got all three wrong.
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
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:time (x / h19m30)`. Only digits, `-` / `+`, quoted name strings and attribute values may stand bare.
- **Single tokens stay one node:** 新闻节目, 该台, 两年, 今后, 各地, 数码制式, 贞节牌坊, 近年, 婚后, 次年, 天主教堂, 多地, 首批.
  - Demonstrative + classifier tokens are split: 这种 / 这座 → `:quant (这) :unit (座)`; 每个 → `:quant (每) :unit (个)`; 一种 → `:quant (一) :unit (种)`.
  - 这场 / 这次 / 本次 → `:mod (这场)`.
- **Classifiers become `:unit`, with the number as `:quant`.**
  - 一间 电视台 → :quant 1 :unit (间); 28 位 议员 → :quant 28 :unit (位).
  - Ordinals keep their classifier: 第三次 → `:ord (ordinal-entity :value 3 :unit (次))`.
  - 连续 3 次 空袭 → `:frequency 3 :unit (次) :manner (连续)`. N 人 → `(人 :quant 17)`.
- **Numbers and measures.**
  - Simple numerals become digits.
  - Vague amounts stay nodes: 数, 几, 多, 多家, 数十, 4万多, 大部分, 一些, 许多.
  - 约 X → `:quant (约 :op1 X)`. 至少 / 超过 / 总共 X → :mod on the noun.
- **Frequencies.**
  - X 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`.
  - 每天 播放 两次 → rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)).
  - Plain 每天 → `:frequency (每天)`.
- **`:medium` for languages and channels:** 以 普通话 广播 → :medium (language "普通话").
- **Discourse connectives.**
  - 但 / 但是 / 不过 / 然而 / 却 / 虽然 … 但 → `but-91` (:ARG1 first clause, :ARG2 the clause after 但). 即使 A ，还是 B → but-91.
  - A sentence opening with 但 / 不过:
    - contrast inside the sentence first;
    - otherwise `(but-91 :ARG2 <the whole sentence>)`.
  - A contrast that sits inside reported or taught content goes inside the content, under the speech verb: 教会 教导 A 不 是 罪 ，但 B 却 是 → (教导-01 :ARG0 教会 :ARG2 (contrast-91 :ARG1 (identity-91 … :polarity -) :ARG2 (identity-91 …))). Do not wrap the speech verb in but-91.
  - Contrast without 但 → contrast-91. This covers 而 between clauses (婚姻 只能 是 … ，而 仪式 不 应 …) and opposed clauses about different actors.
  - 尽管 / 虽然 without 但 → have-concession-91.
  - A written verb 导致 / 致使 / 促使 / 令 / 使 is the predicate.
  - Cause:
    - 因 / 因为 / 由于 X inside one clause, or a 因为 clause that follows the main clause → `:cause X` on the result. Example: 神父 不能 祝福 …，因为 上帝 不能 祝福 罪恶 → (祝福-01 … :cause (祝福-01 …)).
    - 由于 / 因为 A ，所以 / 因此 B → `have-cause-91` (:ARG1 B, :ARG2 A).
    - 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - Results listed after an event → `(EVENT :cause-of (and …))`.
  - Other connectives:
    - 随着 X → `:temporal (随着 :op1 X)`;
    - 例如 S → `(have-example-91 :ARG2 S)`;
    - 除了 X 外 , Y → `(subtract-91 :ARG1 Y :ARG2 X)`.
  - 以 / 为 / 为了 / 以便 + purpose → `:purpose` on the main event. 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - Successive past events (…后 …; 于是; 随即; 随后; 次年) → `consecutive`. Do not keep 随即 / 尔后 as nodes.
  - Lists:
    - 包括 A、B → `(X :ARG0-of (包括-01 :ARG1 (and …)))`;
    - A、B 等 X → `(X :example (and …))`, with no 等 node.
    - 其中 N → include-91.
  - Sources:
    - 据 X 报告 (verb written) → the verb is the root.
    - Bare 根据 / 据 X → `:ARG1-of (have-source-91 :ARG2 X)`. The gold once wrote `:place (声明)`.
- **Change of state:** 改组 为 Y / 转型 为 Y / 改为 → `:end-state Y`; 从 X → `:source X`.
- **Localizers and time frames stay Chinese nodes, with what they govern under `:op1`.**
  - 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 在 购买 时 → :temporal (时 :op1 …).
  - 至 / 截至 DATE → `:temporal (<the token written: 至 or 截至> :op1 (date-entity …))`.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 当年 / 当时 / 同时 / 此前 / 今后 / 当日 / 其后 / 后续 / 不久 / 次年 / 今年 / 近期 → `:temporal (x / 当年)`.
- **Historical periods → `:era` on the event or entity they date:** 古代, 明代, 清代. 民国 十三 年 → (date-entity :era (民国) :year (十三)).
- **Date-entities and times.**
  - 24-hour clock times with a variable: 每晚 7 : 30 → `(date-entity :time (x / h19m30))`; 零时 → h00m00.
  - 介乎 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (x / h10m00)) :op2 (date-entity :time (y / h12m00))))`.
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
  - Legislatures and authorities (CRTC, 国会, 铸币局, 政府, 教育局) → `government-organization`. 天文台, 红 新月 会 → `organization`. UN bodies → `international-organization`.
  - Armies:
    - 缅军 / 若开 军 → `military`;
    - 以色列 国防军 / 哈马斯 → `armed-organization`.
  - Other types:
    - 梵蒂冈 → country; 天主教 → religious-organization; parties → political-party;
    - products → product; festivals → festival; diseases → disease; earthquakes (恒春 地震) → earthquake; storms → natural-disaster;
    - roads → road; rail lines → railway-line; hospitals → facility; parks → park.
  - Regions:
    - 台湾, 香港 → country-region; 加沙 → local-region;
    - 中国, 美国 → country; cities → city; provinces → province; counties → county.
  - Nationality: X 籍 / X 人 → `(nationality :name "X")`. A party membership (国民党 籍) → have-org-role-92 :ARG2 political-party.
- **Roles and relations.**
  - A title before a name → `(person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. A title noun alone → `(法官 :ARG3-of (have-org-role-92 :ARG2 org))`.
  - Staff: (人员 :ARG0-of (工作-01 :place org)).
  - Kin → have-rel-role-92: 妻子 徐榛蔚 → (person :ARG1-of (have-rel-role-92 :ARG2 husband :ARG3 (妻子))).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
- **Pronouns and generic people.**
  - A pronoun whose antecedent is in another sentence keeps its own node: (person :refer-person 3rd :refer-number singular).
  - 咱 / 我们 including the hearer → :refer-person incl.
  - When the antecedent is in the same sentence, reuse its variable.
- **Re-entrancy.** An entity mentioned twice in one sentence is one node.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs.
- **Adverbs become `:mod` concepts:** 亦, 也, 又, 都, 仍, 仍然, 已, 已经, 曾, 遂, 再, 再次, 重新, 一直, 分别, 主要, 还, 均, 另, 原本, 最终, 只好, 一度, 全面, 同样.
  - 正 / 正在 / 首先 / 更 / 则 are dropped.
  - 很 / 非常 / 十分 / 太 / 极为 → `:degree`. 最 + adjective → `(have-degree-91 :ARG1 X :ARG2 (adj) :ARG3 (最))` or `(adj :degree (最))`.
- **Modal auxiliaries are not nodes.** 应 / 须 / 必须 / 要 / 将 / 能 / 无法 / 可 / 可以 / 会 get no node; 不 stays as `:polarity -`. One gold made 宜-01 / 可以-01 / 必-01 predicates; do not copy that by default.
- **Clause-level adjectives are events with a sense, not have-mod-91.** A heading line is a bare noun node.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.**
  - This holds even under 表示 / 认为 / 称 / 引用: never write `(表示-event :full-affirmative X)` or `(称-event …)`. Both runs did this again.
  - Negated events → full-negative.
  - Events under 计划 / 申请 / 要求 / 表示 → full-affirmative.
  - 可能 → neutral-affirmative. 难以 → partial-negative.
- **Aspect:**
  - Single completed past acts → performance.
  - Ongoing past situations → state or activity.
  - Customs, broadcasts, rules and what a rite usually is → habitual.
  - Descriptions of an object → state.
  - Plans → endeavor, the planned event → process.
  - Closures, collapses → performance. 一直 试图 → habitual.
- **Temporal dependency:**
  - Past events: `(document-creation-time :before X)`. Never `(document-creation-time :after …)`.
  - A dated event: `(document-creation-time :before DATE)` + `(DATE :contained EVENT)`.
  - Timeless descriptions → `present-reference :overlap`. Current states → `(document-creation-time :overlap X)`.
  - One parent per event.
  - The complement of 要求 / 提醒 / 表示 / 强调 / 指出 → `(MAIN :depends-on COMPLEMENT)`.
- **Coreference: keep it minimal.**
  - The last three golds had 0, 0 and 4 links. The runs wrote 7 to 25 and lost precision.
  - Link only:
    - a written pronoun (他 / 它 / 其 / 之 / 自己) to its antecedent in an earlier sentence;
    - at most one or two 这种 / 该 X / 此 X back-references.
  - Never link:
    - repeated names (方济各, 梵蒂冈, 教育局, 傅崐萁) or repeated common nouns (地震, 学生, 校服, 神父);
    - events mentioned again;
    - places or dates;
    - anything inside one sentence;
    - a node to itself;
    - name or `and` nodes.
  - When in doubt, leave it out.
- **Reported speech.** The content of 称 / 表示 / 认为 / 指出 / 说 / 写道 goes under :ARG1; the addressee of 对 / 向 X 表示 is :ARG2.
  - The document where something is written is :ARG2 of 写道-01.
  - Do not make 根据 or 说 the root.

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
    :snt1 (s1b / and
        :op1 (s1c / 重创-01
            :ARG0 (s1d / 暴雨)
            :ARG1 (s1e / and
                :op1 (s1f / country-region
                    :name (s1g / name :op1 "香港"))
                :op2 (s1h / city
                    :name (s1i / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1j / 出现-01
            :ARG0 (s1k / 多地)
            :ARG1 (s1l / and
                :op1 (s1m / 浸-01
                    :ARG2 (s1n / 水)
                    :aspect performance)
                :op2 (s1o / 倾泻-01
                    :ARG1 (s1p / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1q / and
        :op1 (s1r / 启动-01
            :ARG0 s1f
            :ARG1 (s1s / 情况
                :mod (s1t / 极端)
                :duration (s1u / temporal-quantity :quant 16 :unit (s1v / 小时)))
            :aspect performance)
        :op2 (s1w / 形容-03
            :ARG0 (s1x / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1z / 遇-01
                :frequency (s1aa / rate-entity-91 :ARG1 1 :ARG3 (s1ab / temporal-quantity :quant 500 :unit (s1ac / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-01
        :ARG1 (s2c / 暴雨)
        :place (s2d / 各区
            :part (s2e / country-region
                :name (s2f / name :op1 "香港")))
        :temporal (s2g / date-entity :day 7)
        :cause (s2h / 影响-01
            :ARG0 (s2i / 云带
                :ARG1-of (s2j / 残留-01)
                :part-of (s2k / natural-disaster
                    :name (s2l / name :op1 "海葵")))
            :ARG1 s2d
            :aspect performance)
        :aspect activity)
    :op2 (s2m / 涌入-01
        :ARG0 (s2n / 洪水)
        :ARG1 (s2o / and
            :op1 (s2p / 大堂
                :part-of (s2q / station
                    :name (s2r / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2s / 月台
                :part-of s2q))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :mod (s3e / 邻近 :op1 (s3f / 地铁站)))
        :ARG2 (s3g / 重灾区
            :quant 1
            :unit (s3h / 个)
            :mod (s3i / 另))
        :aspect state)
    :op2 (s3j / 淹没-01
        :ARG1 (s3k / 餐厅
            :place (s3l / 底层 :mod (s3m / 地下)))
        :temporal (s3n / date-entity :day 8)
        :aspect performance)
    :op3 (s3o / 浸泡-01
        :ARG0 (s3p / 洪水)
        :ARG1 (s3q / 电梯 :mod (s3r / 扶手))
        :aspect activity)
    :op4 (s3s / 漂浮-01
        :ARG0 (s3t / 杂物
            :example (s3u / 桌椅))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / consecutive
        :op1 (s4c / 暂停-01
            :ARG1 (s4d / 服务
                :mod (s4e / and :op1 (s4f / 巴士) :op2 (s4g / 电车))
                :quant (s4h / 几乎所有))
            :duration (s4i / temporal-quantity :quant (s4j / 数) :unit (s4k / 小时))
            :aspect performance)
        :op2 (s4l / 恢复-01
            :ARG0 s4d
            :temporal (s4m / 下午)
            :aspect performance))
    :op2 (s4n / 需要-02
        :ARG0 (s4o / 站点
            :mod (s4p /港铁)
            :quant (s4q / 多个))
        :ARG2 (s4r / 关闭-01
            :ARG1 s4o
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / 天文台
            :mod (s5d / 机构 :mod (s5e / 气象)))
        :ARG1 (s5f / and
            :op1 (s5g / 信号 :mod (s5h / 警告 :mod (s5i / 暴雨)) :mod (s5j / 黄色))
            :op2 (s5k / 信号 :mod s5h :mod (s5l / 红色))
            :op3 (s5m / 信号 :mod s5h :mod (s5n / 黑色)
                :ARG1-of (s5o / have-degree-91 :ARG2 (s5p / 高) :ARG3 (s5q / 最))))
        :temporal (s5r / 内 :op1 (s5s / temporal-quantity :quant 2 :unit (s5t / 小时)))
        :mod (s5u / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5w / 黑雨)
        :duration (s5x / temporal-quantity :quant 16 :unit (s5y / 小时) :mod (s5z / 超过))
        :mod (s5aa / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6c / 启动-01
            :ARG0 (s6d / 政府)
            :ARG1 (s6e / 情况 :mod (s6f / 极端))
            :mod (s6g / 又)
            :mod (s6h / 首次)
            :aspect performance)
        :op2 (s6i / 停课-01
            :ARG0 (s6j / 学校
                :quant (s6k / 全)
                :place (s6l / 港))
            :aspect performance)
        :op3 (s6m / 上班-01
            :polarity -
            :ARG0 (s6n / 上班族 :quant (s6o / 大部分))
            :aspect performance))
    :snt2 (s6p / 指-02
        :ARG0 (s6q / 医管局
            :mod (s6r / 机构 :mod (s6s / 医疗) :mod (s6t / 公立)))
        :ARG1 (s6u / and
            :op1 (s6v / 受伤-01
                :ARG0 (s6w / 人 :quant 110)
                :temporal (s6x / date-entity :weekday (s6y / 星期五) :dayperiod (s6z / 下午))
                :place (s6aa / 暴雨)
                :aspect performance)
            :op2 (s6ab / 送院-00
                :ARG1 s6w
                :aspect performance)
            :op3 (s6ac / 严重-01
                :ARG0 (s6ad / 情况 :possessor (s6ae / 人 :quant 4))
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
            :frequency (s7f / rate-entity-91 :ARG2 (s7g / temporal-quantity :quant 1 :unit (s7h / 小时))))
        :temporal (s7i / 至
            :op1 (s7j / date-entity :weekday (s7k / 星期四) :time (s7l / h23m00))
            :op2 (s7m / 午夜))
        :aspect performance)
    :op2 (s7n / 创下-01
        :ARG0 s7d
        :ARG1 (s7o / 最高
            :mod (s7p / 纪录)
            :temporal (s7q / 以来 :op1 (s7r / date-entity :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG0-of (s8f / 隔-01 :ARG1 (s8g / 河 :quant 1)))
        :mod (s8h / 同样)
        :aspect performance)
    :op2 (s8i / 遭遇-01
        :ARG0 (s8j / 出入口
            :part-of (s8k / station
                :name (s8l / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8m / 位于-01
                    :ARG1 (s8n / city-district :name (s8o / name :op1 "罗湖")))))
        :ARG1 (s8p / 浸-01 :ARG2 (s8q / 水))
        :mod (s8r / 同样)
        :aspect performance)
    :op3 (s8s / 困-01
        :ARG1 (s8t / 人 :quant (s8u / 约 :op1 100))
        :ARG2 (s8v / 站内)
        :aspect performance)
    :op4 (s8w / 停驶-00
        :ARG1 (s8x / 列车
            :ARG0-of (s8y / 开往-01
                :ARG1 s8d
                :ARG2 (s8z / 地 :quant (s8aa / 多))))
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant 465.5
            :unit (s9d / 毫米)
            :mod (s9e / temporal-quantity :quant 12 :unit (s9f / 小时)))
        :temporal (s9g / date-entity :day 8)
        :aspect performance)
    :op2 (s9h / 创下-01
        :ARG0 s9c
        :ARG1 (s9i / 新高
            :temporal (s9j / 以来 :op1 (s9k / 纪录)))
        :place (s9l / 当地)
        :mod (s9m / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / and
        :op1 (s10e / 开始-01
            :ARG0 s10b
            :ARG1 (s10f / 排洪-01
                :ARG0 s10b)
            :temporal (s10g / date-entity :time (s10h / h00m15))
            :aspect process)
        :op2 (s10i / 加大-01
            :ARG0 s10b
            :ARG1 (s10j / 流量 :mod (s10k / 排洪))
            :temporal (s10l / 后 :op1 (s10m / temporal-quantity :quant 3 :unit (s10n / 小时)))
            :aspect process))
    :temporal (s10o / date-entity :weekday (s10p / 星期五) :time (s10q / h00m00))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / 港府)
        :ARG1 (s11d / 排洪-01 :temporal (s11e / 零时))
        :temporal (s11f / date-entity :day 7 :time (s11g / h23m44))
        :aspect performance)
    :op2 (s11h / 指-02
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 提早-01
                :ARG1 (s11l / 接获-01
                    :ARG0 s11i
                    :ARG1 (s11m / 通知 :ARG0 (s11n / city :name (s11o / name :op1 "深圳"))))
                :ARG2 (s11p / temporal-quantity :quant 45 :unit (s11q / 分钟))
                :aspect performance)
            :op2 (s11r / 联络-01
                :ARG0 s11i
                :ARG1 (s11s / 部门 :mod (s11t / 各))
                :ARG2 (s11u / 准备-01)
                :aspect performance))
        :aspect performance)
    :op3 (s11v / 表示-01
        :ARG0 s11i
        :ARG1 (s11w / 关系-01
            :polarity -
            :ARG0 (s11x / 水浸 :place (s11y / 多区))
            :ARG1 (s11z / 排洪)
            :mod (s11aa / 似乎)
            :mod (s11ab / 直接)
            :aspect state)
        :mod (s11ac / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / 港府)
        :ARG1 (s12d / 雨势
            :place (s12e / country-region :name (s12f / name :op1 "香港")))
        :ARG2 (s12g / 遇-01
            :frequency (s12h / rate-entity-91 :ARG1 1 :ARG3 (s12i / temporal-quantity :quant 500 :unit (s12j / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12k / identity-91
        :ARG1 s12g
        :ARG2 (s12l / 概率
            :quant (s12m / 千分之二)
            :mod (s12n / 达到-01
                :ARG0 (s12o / 雨量 :ARG1-of (s12p / 记载-01 :mod (s12q / 过往)))
                :ARG1 (s12r / 雨势 :mod (s12s / 如此))
                :frequency (s12t / 每年)
                :aspect habitual))
        :aspect state)
    :op3 (s12u / 提早-01
        :ARG1 (s12v / 应对-01)
        :mod (s12w / 大幅)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG3 (s13e / 司长 :mod (s13f / 政务司))))
    :ARG1 (s13g / and
        :op1 (s13h / 大-01
            :ARG0 (s13i / 雨势 :mod (s13j / 这场 ))
            :degree (s13k / 非常)
            :aspect state)
        :op2 (s13l / 提及-01
            :ARG0 (s13m / 同事)
            :ARG1 (s13n / identity-91
                :ARG1 s13i
                :ARG2 (s13o / 遇-01
                    :frequency (s13p / rate-entity-91 :ARG1 1 :ARG3 (s13q / temporal-quantity :quant 500 :unit (s13r / 年)))
                    :aspect habitual)
                :aspect state)
            :aspect performance)
        :op3 (s13s / and
            :op1 (s13t / 大-01 :ARG0 (s13u / 雨) :aspect state)
            :op2 (s13v / 突然-01 :ARG0 s13u :aspect state))
        :op4 (s13w / have-cause-91
            :ARG1 (s13x / 提早-01
                :polarity -
                :ARG1 (s13y / 预告-01
                    :ARG0 (s13z / 我们 :refer-person 1st :refer-number plural)
                    :aspect performance)
                :mod (s13aa / 大幅)
                :manner (s13ab / 应对-01
                    :ARG0 s13z
                    :ARG1 (s13ac / natural-disaster :name (s13ad / name :op1 "台风" :op2 "苏拉")))
                :aspect process)
            :ARG2 (s13ae / 低-01
                :ARG0 (s13af / 程度 :mod (s13ag / 预测-01))
                :degree (s13ah / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / and
        :op1 (s14c / 宣布-01
            :ARG0 (s14d / 政府)
            :ARG1 (s14e / 启动-01
                :ARG0 s14d
                :ARG1 (s14f / 状况 :mod (s14g / 极端))
                :aspect performance)
            :temporal (s14h / date-entity :time (s14i / h05m30))
            :aspect performance)
        :op2 (s14j / but-91
            :ARG1 (s14k / 要求-02
                :ARG0 s14d
                :ARG1 (s14l / 学校 :quant (s14m / 所有))
                :ARG2 (s14n / 停课-01 :ARG0 s14l :aspect performance)
                :aspect performance)
            :ARG2 (s14o / 呼吁-01
                :ARG0 s14d
                :ARG1 (s14p / 雇主)
                :ARG2 (s14q / 参考-01
                    :ARG0 s14p
                    :ARG1 (s14r / 情况 :mod (s14s / 台风))
                    :purpose (s14t / 安排-01
                        :ARG0 s14p
                        :ARG1 (s14u / 工作 :mod (s14v / 弹性))
                        :aspect performance)
                    :aspect performance)
                :mod (s14w / 只)
                :aspect performance))
        :op3 (s14x / 发出-01
            :ARG0 s14d
            :ARG1 (s14y / 指引
                :ARG0-of (s14z / 指-02
                    :ARG1 (s14aa / 要求-02
                        :polarity -
                        :ARG1 (s14ab / 雇员
                            :ARG1-of (s14ac / subtract-91 :ARG2 (s14ad / 人员 :mod (s14ae / 必要))))
                        :ARG2 (s14af / 返回-01
                            :ARG0 s14ab
                            :ARG1 (s14ag / 地点 :mod (s14ah / 工作))
                            :aspect process)
                        :aspect process)))
            :temporal (s14ai / 至 :op1 (s14aj / date-entity :time (s14ak / h07m00)))
            :mod (s14al / 另)
            :aspect performance))
    :snt2 (s14am / and
        :op1 (s14an / 解释-01
            :ARG0 (s14ao / 当局)
            :ARG3 (s14ap / identity-91
                :ARG1 s14y
                :ARG2 (s14aq / 资料 :mod (s14ar / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14as / 指-02
            :ARG0 s14ao
            :ARG1 (s14at / 行之有效-01
                :ARG0 (s14au / 机制)
                :aspect state)
            :mod (s14av / 又)
            :aspect performance)
        :op3 (s14aw / 回应-01
            :polarity -
            :ARG0 s14ao
            :ARG1 (s14ax / 要求-02
                :polarity -
                :cause (s14ay / umr-unknown)
                :temporal (s14az / 时 :op1 (s14ba / 启动-01 :ARG1 (s14bb / 情况 :mod (s14bc / 极端))))
                :mod (s14bd / 一并)
                :aspect process)
            :manner (s14be / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 紧急)
            :mod (s15e / 短讯)
            :ARG1-of (s15f / 搭建-01
                :manner (s15g / 使用-01
                    :ARG1 (s15h / monetary-quantity :quant 150000000 :unit (s15i / 港元))
                    :aspect performance)
                :aspect performance))
        :place (s15j / 暴雨)
        :aspect performance)
    :op2 (s15k / 说-01
        :ARG0 (s15l / person
            :name (s15m / name :op1 "卓永兴")
            :ARG1-of (s15n / have-org-role-92
                :ARG3 (s15o / 司长 :mod (s15p / 副) :mod (s15q / 政务司))))
        :ARG1 (s15r / 认为-01
            :ARG0 (s15s / 我 :refer-person 1st :refer-number singular)
            :ARG1 (s15t / have-cause-91
                :ARG1 (s15u / 必要-01
                    :polarity -
                    :ARG1 (s15v / 发信-01
                        :instrument s15c
                        :purpose (s15w / 告知-01
                            :ARG2 (s15x / 市民)
                            :ARG1 (s15y / 情况 :mod (s15z / 明显) :mod (s15aa / 如此))
                            :aspect performance)
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15ab / 知道-01
                    :ARG0 (s15ac / 公众 :mod (s15ad / 清醒) :quant (s15ae / 所有))
                    :ARG1 (s15af / 下-05 :ARG0 (s15ag / 暴雨))
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1j)
               (document-creation-time :before s1r)
               (document-creation-time :before s1w)
               (s1r :overlap s1c)
               (document-creation-time :before s2b)
               (s2g :contained s2b)
               (document-creation-time :before s2m)
               (document-creation-time :before s3j)
               (s3n :contained s3j)
               (document-creation-time :before s3o)
               (document-creation-time :before s3s)
               (document-creation-time :before s4c)
               (s4c :before s4l)
               (document-creation-time :before s4n)
               (document-creation-time :before s5b)
               (document-creation-time :before s5v)
               (s5b :overlap s5v)
               (document-creation-time :before s6c)
               (document-creation-time :before s6i)
               (document-creation-time :before s6m)
               (document-creation-time :before s6p)
               (document-creation-time :before s6v)
               (s6x :contained s6v)
               (s6v :before s6ab)
               (document-creation-time :before s7b)
               (document-creation-time :before s7n)
               (s7j :contained s7b)
               (s7b :overlap s7n)
               (document-creation-time :before s8b)
               (document-creation-time :before s8i)
               (document-creation-time :before s8s)
               (document-creation-time :before s8w)
               (document-creation-time :before s9b)
               (s9g :contained s9b)
               (s9b :overlap s9h)
               (document-creation-time :before s10a)
               (s10o :contained s10a)
               (s10a :before s10e)
               (s10e :before s10i)
               (document-creation-time :before s11b)
               (s11f :contained s11b)
               (document-creation-time :before s11h)
               (document-creation-time :before s11v)
               (s11k :before s11r)
               (document-creation-time :before s12b)
               (document-creation-time :overlap s12k)
               (document-creation-time :before s12u)
               (document-creation-time :before s13a)
               (s13a :depends-on s13h)
               (document-creation-time :before s13l)
               (document-creation-time :before s14c)
               (s14h :contained s14c)
               (s14c :before s14k)
               (s14k :before s14o)
               (s14o :before s14x)
               (s14ai :contained s14x)
               (document-creation-time :before s14an)
               (document-creation-time :before s14as)
               (document-creation-time :before s14aw)
               (document-creation-time :before s15b)
               (document-creation-time :before s15k)
               (s15k :depends-on s15r))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1j)
            (author :full-affirmative s1r)
            (author :full-affirmative s1w)
            (author :full-affirmative s2b)
            (author :full-affirmative s2g)
            (author :full-affirmative s2m)
            (author :full-affirmative s3b)
            (author :full-affirmative s3j)
            (author :full-affirmative s3o)
            (author :full-affirmative s3s)
            (author :full-affirmative s4c)
            (author :full-affirmative s4l)
            (author :full-affirmative s4n)
            (author :full-affirmative s4r)
            (author :full-affirmative s5b)
            (author :full-affirmative s5v)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s6v)
            (author :full-affirmative s6ab)
            (author :full-affirmative s6ac)
            (author :full-affirmative s7b)
            (author :full-affirmative s7n)
            (author :full-affirmative s8b)
            (author :full-affirmative s8i)
            (author :full-affirmative s8s)
            (author :full-affirmative s8w)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11r)
            (author :full-affirmative s11v)
            (author :full-negative s11w)
            (author :full-affirmative s12b)
            (author :full-affirmative s12k)
            (author :partial-negative s12u)
            (author :full-affirmative s13a)
            (author :full-affirmative s13h)
            (author :full-affirmative s13l)
            (author :full-affirmative s13t)
            (author :full-affirmative s13v)
            (author :partial-negative s13x)
            (author :full-affirmative s13ae)
            (author :full-affirmative s14c)
            (author :full-affirmative s14e)
            (author :full-affirmative s14k)
            (author :full-affirmative s14o)
            (author :full-affirmative s14x)
            (author :full-negative s14aa)
            (author :full-affirmative s14an)
            (author :full-affirmative s14as)
            (author :full-negative s14aw)
            (author :full-negative s15b)
            (author :full-affirmative s15k)
            (author :full-affirmative s15r)
            (author :full-negative s15u)
            (author :full-affirmative s15ab))
    :coref ((s1y :same-entity s12d)
            (s12d :same-entity s13i)
            (s1z :same-event s12g)
            (s12g :same-event s13o)
            (s1x :same-entity s14ao)
            (s1s :same-entity s6e)
            (s6e :same-entity s14f)
            (s6d :same-entity s14d)
            (s5c :same-entity s7c)
            (s12c :same-entity s11c)
            (s6j :same-entity s14l)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1b / and
        :op1 (s1c / 重创-01
            :ARG0 (s1d / 暴雨)
            :ARG1 (s1e / and
                :op1 (s1f / city
                    :name (s1f2 / name :op1 "香港"))
                :op2 (s1g / city
                    :name (s1g2 / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1h / 出现-01
            :ARG0 (s1i / 多地)
            :ARG1 (s1j / and
                :op1 (s1k / 浸-01
                    :ARG2 (s1l / 水)
                    :aspect performance)
                :op2 (s1m / 倾泻-01
                    :ARG1 (s1n / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1o / and
        :op1 (s1p / 启动-01
            :ARG0 (s1q / city
                :name (s1q2 / name :op1 "香港"))
            :ARG1 (s1r / 情况
                :mod (s1r2 / 极端)
                :duration (s1s / temporal-quantity
                    :quant 16
                    :unit (s1t / 小时)))
            :aspect performance)
        :op2 (s1u / 形容-03
            :ARG0 (s1v / 当局)
            :ARG1 (s1w / 雨势)
            :ARG2 (s1x / 遇-01
                :frequency (s1y / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1z / temporal-quantity
                        :quant 500
                        :unit (s1z2 / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-01
        :ARG1 (s2c / 暴雨)
        :place (s2d / 各区
            :part (s2e / city
                :name (s2e2 / name :op1 "香港")))
        :temporal (s2f / date-entity
            :day 7)
        :mod (s2f2 / 普遍)
        :cause (s2g / 影响-01
            :ARG0 (s2h / 云带
                :ARG1-of (s2i / 残留-01
                    :ARG0 (s2j / natural-disaster
                        :name (s2j2 / name :op1 "海葵"))
                    :aspect state))
            :aspect state)
        :aspect performance)
    :op2 (s2k / 涌入-01
        :ARG0 (s2l / 洪水)
        :ARG1 (s2m / and
            :op1 (s2n / 大堂
                :part-of (s2p / station
                    :name (s2p2 / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2o / 月台
                :part-of s2p))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3c2 / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3d / 邻近-01
                :ARG1 (s3e / 地铁站)
                :aspect state))
        :ARG2 (s3f / 重灾区
            :mod (s3f2 / 另)
            :quant 1)
        :aspect state)
    :op2 (s3g / 淹没-01
        :ARG1 (s3h / 餐厅
            :place (s3i / 底层
                :mod (s3j / 地下)))
        :temporal (s3k / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3l / 浸泡-01
        :ARG0 (s3m / 洪水)
        :ARG1 (s3n / 电梯
            :mod (s3n2 / 扶手))
        :aspect activity)
    :op4 (s3o / 漂浮-01
        :ARG0 (s3p / 杂物
            :example (s3q / 桌椅))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4h / 所有)
            :mod (s4i / 几乎)
            :place (s4j / city
                :name (s4j2 / name :op1 "香港")))
        :duration (s4k / temporal-quantity
            :quant (s4m / 数)
            :unit (s4l / 小时))
        :mod (s4v / 都)
        :aspect performance)
    :op2 (s4n / 恢复-01
        :ARG0 s4c
        :temporal (s4p / 至
            :op1 (s4o / 下午))
        :aspect performance)
    :op3 (s4q / 关闭-01
        :ARG1 (s4r / 站点
            :part-of (s4s / company
                :name (s4s2 / name :op1 "港铁"))
            :quant (s4t / 多)
            :unit (s4u / 个))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / organization
            :name (s5c2 / name :op1 "天文台")
            :ARG1-of (s5d2 / identity-91
                :ARG2 (s5d / 机构
                    :mod (s5e / 气象))))
        :ARG1 (s5f / 信号
            :mod (s5g / 警告
                :mod (s5h / 暴雨))
            :mod (s5i / and
                :op1 (s5j / 黄色)
                :op2 (s5k / 红色)
                :op3 (s5l / 黑色
                    :mod (s5m / 级别
                        :ARG1-of (s5n / have-degree-91
                            :ARG2 (s5o / 高)
                            :ARG3 (s5p / 最))))))
        :temporal (s5q / 内
            :op1 (s5r / temporal-quantity
                :quant 2
                :unit (s5s / 小时)))
        :mod (s5t / 相继)
        :aspect performance)
    :op2 (s5u / 维持-01
        :ARG1 (s5v / 黑雨)
        :duration (s5w / temporal-quantity
            :quant 16
            :unit (s5x / 小时)
            :mod (s5y / 超过))
        :mod (s5z / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6c / 启动-01
            :ARG0 (s6d / 政府)
            :ARG1 (s6e / 情况
                :mod (s6f / 极端))
            :mod (s6g / 首次)
            :mod (s6h / 又)
            :aspect performance)
        :op2 (s6i / 停课-01
            :ARG0 (s6j / 学校
                :mod (s6k / 全)
                :place (s6l / 港))
            :aspect performance)
        :op3 (s6m / 上班-01
            :ARG0 (s6n / 上班族
                :quant (s6o / 大部分))
            :polarity -
            :aspect habitual))
    :snt2 (s6p / 指出-01
        :ARG0 (s6q / organization
            :name (s6q2 / name :op1 "医管局")
            :ARG1-of (s6r2 / identity-91
                :ARG2 (s6r / 机构
                    :mod (s6r3 / 公立)
                    :mod (s6r4 / 医疗))))
        :ARG1 (s6s / and
            :op1 (s6t / 受伤-01
                :ARG0 (s6u / 人
                    :quant 110)
                :temporal (s6v / date-entity
                    :weekday (s6v2 / 星期五)
                    :dayperiod (s6v3 / 下午))
                :temporal (s6y3 / 中
                    :op1 (s6y2 / 暴雨))
                :aspect performance)
            :op2 (s6w / 送院-00
                :ARG1 s6u
                :aspect performance)
            :op3 (s6x / 严重-01
                :ARG0 (s6y / 情况
                    :possessor (s6z / 人
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / organization
            :name (s7c2 / name :op1 "天文台"))
        :ARG1 (s7d / 雨量
            :quant 158.1
            :unit (s7e / 毫米)
            :frequency (s7f / 每小时))
        :temporal (s7g / date-entity
            :weekday (s7h / 星期四)
            :dayperiod (s7i / 晚)
            :time (s7j / h23m00))
        :temporal (s7k / 至
            :op1 (s7l / 午夜))
        :aspect performance)
    :op2 (s7m / 创下-01
        :ARG0 s7d
        :ARG1 (s7n / 最高
            :mod (s7o / 纪录))
        :temporal (s7p / 以来
            :op1 (s7q / date-entity
                :year 1884))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 受到-01
        :ARG0 (s8c / city
            :name (s8c2 / name :op1 "深圳")
            :ARG0-of (s8d / 隔-01
                :ARG1 (s8e / 河
                    :quant 1)
                :aspect state))
        :ARG1 (s8f / 影响-01
            :ARG0 (s8g / 暴雨)
            :aspect performance)
        :mod (s8h / 同样)
        :aspect performance)
    :op2 (s8i / 遭遇-01
        :ARG0 (s8j / 出入口
            :part-of (s8k / station
                :name (s8k2 / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8l / 位于-01
                    :ARG1 (s8m / city-district
                        :name (s8m2 / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8n / 浸-01
            :ARG2 (s8o / 水)
            :aspect performance)
        :mod (s8p / 同样)
        :aspect performance)
    :op3 (s8q / 困-01
        :ARG1 (s8r / 人
            :quant (s8s / 约
                :op1 100))
        :ARG2 (s8t / 内
            :op1 s8k)
        :aspect state)
    :op4 (s8u / 停驶-00
        :ARG0 (s8v / 列车
            :ARG0-of (s8w / 开往-01
                :ARG1 s8c
                :ARG2 (s8x / 地
                    :quant (s8y / 多))
                :aspect habitual))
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
            :mod (s9j / 纪录))
        :temporal (s9k / 以来)
        :place (s9l / 当地)
        :mod (s9m / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10b2 / name :op1 "深圳"))
    :ARG1 (s10c / and
        :op1 (s10d / 开始-01
            :ARG1 (s10e / 排洪-01
                :aspect process)
            :temporal (s10f / date-entity
                :time (s10h / h00m15))
            :aspect process)
        :op2 (s10i / 加大-01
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
            :name (s11c2 / name :op1 "港府"))
        :ARG1 (s11d / 排洪-01
            :temporal (s11e / date-entity
                :time (s11e2 / h00m00))
            :aspect process)
        :temporal (s11f / date-entity
            :day 7
            :time (s11g / h23m44))
        :aspect performance)
    :op2 (s11h / 指出-01
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 提早-01
                :ARG1 (s11n / 接获-01
                    :ARG0 s11c
                    :ARG1 (s11o / 通知-01
                        :ARG0 (s11p / city
                            :name (s11p2 / name :op1 "深圳"))
                        :aspect performance)
                    :aspect performance)
                :ARG2 (s11l / temporal-quantity
                    :quant 45
                    :unit (s11m / 分钟))
                :aspect performance)
            :op2 (s11q / 联络-01
                :ARG0 s11c
                :ARG1 (s11r / 部门
                    :mod (s11s / 各))
                :purpose (s11t / 准备-01
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op3 (s11u / 表示-01
        :ARG0 s11i
        :ARG1 (s11v / 关系-01
            :ARG0 (s11w / 浸-01
                :ARG2 (s11w2 / 水)
                :place (s11x / 区
                    :quant (s11x2 / 多))
                :aspect performance)
            :ARG1 (s11y / 排洪-01
                :aspect process)
            :polarity -
            :mod (s11z / 直接)
            :aspect state)
        :mod (s11z2 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / government-organization
            :name (s12c2 / name :op1 "港府"))
        :ARG1 (s12d / 雨势
            :place (s12e / city
                :name (s12e2 / name :op1 "香港")))
        :ARG2 (s12f / 遇-01
            :frequency (s12g / rate-entity-91
                :ARG1 1
                :ARG3 (s12h / temporal-quantity
                    :quant 500
                    :unit (s12i / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12j / identity-91
        :ARG1 s12f
        :ARG2 (s12k / 概率
            :quant (s12t / 千分之二)
            :mod (s12l / 达到-01
                :ARG1 (s12m / 雨势
                    :mod (s12n / 如此))
                :frequency (s12o / 每年)
                :manner (s12p / 按照-01
                    :ARG1 (s12q / 雨量
                        :mod (s12r / 记载)
                        :mod (s12s / 过往))
                    :aspect state)
                :aspect habitual))
        :aspect state)
    :op3 (s12u / 提早-01
        :ARG1 (s12v / 应对-01
            :aspect process)
        :ARG2 (s12w / 大幅)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / person
        :name (s13b2 / name :op1 "陈国基")
        :ARG1-of (s13c / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13e2 / name :op1 "政务司"))
            :ARG3 (s13d / 司长)))
    :ARG1 (s13f / have-reason-91
        :ARG1 (s13g / 提早-01
            :ARG1 (s13h / 预告-01
                :ARG0 (s13k / person
                    :refer-person 1st
                    :refer-number plural)
                :aspect process)
            :ARG2 (s13i / 大幅)
            :polarity -
            :manner (s13j / 应对-01
                :ARG0 s13k
                :ARG1 (s13l / natural-disaster
                    :name (s13l2 / name :op1 "苏拉")
                    :mod (s13m / 台风))
                :temporal (s13n / 之前)
                :aspect performance)
            :aspect process)
        :ARG2 (s13o / and
            :op1 (s13p / 大-01
                :ARG0 (s13q / 雨势)
                :degree (s13r / 非常)
                :topic (s13s / 大雨
                    :mod (s13t / 这场))
                :aspect state)
            :op2 (s13u / identity-91
                :ARG1 s13q
                :ARG2 (s13v / 遇-01
                    :frequency (s13w / rate-entity-91
                        :ARG1 1
                        :ARG3 (s13x / temporal-quantity
                            :quant 500
                            :unit (s13y / 年)))
                    :aspect habitual)
                :manner (s13z / 提及-01
                    :ARG0 (s13z2 / 同事)
                    :aspect performance)
                :aspect state)
            :op3 (s13m2 / and
                :op1 (s13m3 / 大-01
                    :ARG0 (s13m4 / 雨)
                    :aspect state)
                :op2 (s13m5 / 突然-01
                    :ARG0 s13m4
                    :aspect state))
            :op4 (s13m6 / 低-01
                :ARG0 (s13m7 / 程度
                    :mod (s13m8 / 预测-01
                        :aspect process))
                :degree (s13m9 / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / and
        :op1 (s14c / but-91
            :ARG1 (s14d / 宣布-01
                :ARG0 (s14e / 政府)
                :ARG1 (s14f / and
                    :op1 (s14g / 启动-01
                        :ARG1 (s14h / 状况
                            :mod (s14h2 / 极端))
                        :aspect performance)
                    :op2 (s14i / 要求-02
                        :ARG1 (s14j / 学校
                            :mod (s14k / 所有))
                        :ARG2 (s14l / 停课-01
                            :aspect process)
                        :aspect performance))
                :temporal (s14m / date-entity
                    :dayperiod (s14n / 清晨)
                    :time (s14o / h05m30))
                :aspect performance)
            :ARG2 (s14p / and
                :op1 (s14q / 呼吁-01
                    :ARG0 s14e
                    :ARG1 (s14r / 雇员
                        :mod (s14r2 / 雇主))
                    :ARG2 (s14s / 参考-01
                        :ARG1 (s14t / 情况
                            :mod (s14u / 台风))
                        :purpose (s14v / 安排-01
                            :mod (s14w / 弹性)
                            :mod (s14x / 工作)
                            :aspect process)
                        :aspect process)
                    :mod (s14y / 只)
                    :aspect performance)
                :op2 (s14z / 发出-01
                    :ARG0 s14e
                    :ARG1 (s14z2 / 指引
                        :ARG0-of (s14z3 / 指出-01
                            :ARG1 (s14z4 / 要求-02
                                :ARG1 (s14z5 / 雇员
                                    :ARG1-of (s14z6 / subtract-91
                                        :ARG2 (s14z7 / 人员
                                            :mod (s14z8 / 必要))))
                                :ARG2 (s14z9 / 返回-01
                                    :ARG1 (s14za / 地点
                                        :mod (s14zb / 工作))
                                    :aspect process)
                                :polarity -
                                :aspect process)
                            :aspect performance))
                    :mod (s14zc / 另)
                    :temporal (s14zd / 至
                        :op1 (s14ze / date-entity
                            :time (s14zf / h07m00)))
                    :aspect performance))))
    :snt2 (s14zg / and
        :op1 (s14zh / 解释-01
            :ARG0 (s14zi / 当局)
            :ARG1 (s14zj / identity-91
                :ARG1 s14z2
                :ARG2 (s14zk / 资料
                    :mod (s14zl / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14zm / 指出-01
            :ARG0 s14zi
            :ARG1 (s14zn / 行之有效-01
                :ARG0 (s14zo / 机制)
                :aspect state)
            :mod (s14zp / 又)
            :aspect performance)
        :op3 (s14zq / 回应-01
            :ARG0 s14zi
            :ARG1 (s14zr / 要求-02
                :polarity -
                :cause (s14zs / umr-unknown)
                :mod (s14zt / 一并)
                :temporal (s14zu / 时
                    :op1 (s14zv / 启动-01
                        :ARG1 (s14zw / 情况
                            :mod (s14zx / 极端))
                        :aspect performance))
                :aspect process)
            :polarity -
            :manner (s14zy / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :ARG1 (s15c / 系统
            :mod (s15d / 短讯
                :mod (s15e / 紧急))
            :ARG1-of (s15f / 搭建-01
                :manner (s15g / 使用-01
                    :ARG1 (s15h / monetary-quantity
                        :quant 150000000
                        :unit (s15i / 港元))
                    :aspect performance)
                :aspect performance))
        :temporal (s15j / 中
            :op1 (s15k / 暴雨))
        :polarity -
        :aspect performance)
    :op2 (s15l / 说-01
        :ARG0 (s15m / person
            :name (s15m2 / name :op1 "卓永兴")
            :ARG1-of (s15n / have-org-role-92
                :ARG2 (s15o / government-organization
                    :name (s15o2 / name :op1 "政务司"))
                :ARG3 (s15p / 副司长)))
        :ARG1 (s15q / 认为-01
            :ARG0 (s15r / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15s / have-reason-91
                :ARG1 (s15t / 必要-01
                    :polarity -
                    :ARG1 (s15u / 发信-00
                        :instrument s15c
                        :purpose (s15v / 告知-01
                            :ARG1 (s15w / 情况
                                :mod (s15x / 明显)
                                :degree (s15y / 如此))
                            :ARG2 (s15z / 市民)
                            :aspect process)
                        :aspect process)
                    :aspect state)
                :ARG2 (s15z2 / 知道-01
                    :ARG0 (s15z3 / 公众
                        :mod (s15z4 / 所有)
                        :mod (s15z5 / 清醒))
                    :ARG1 (s15z6 / 下-05
                        :ARG0 (s15z7 / 暴雨)
                        :aspect process)
                    :mod (s15z8 / 都)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1h)
               (s1c :overlap s1h)
               (document-creation-time :before s1p)
               (document-creation-time :before s1u)
               (s1p :before s1u)
               (document-creation-time :before s2b)
               (s2f :contained s2b)
               (document-creation-time :before s2f)
               (s2b :overlap s2k)
               (document-creation-time :before s2k)
               (document-creation-time :before s3g)
               (document-creation-time :before s3k)
               (s3k :contained s3g)
               (s3g :overlap s3l)
               (s3l :overlap s3o)
               (document-creation-time :before s3b)
               (document-creation-time :before s4b)
               (s4b :before s4n)
               (document-creation-time :before s4n)
               (document-creation-time :before s4q)
               (document-creation-time :before s5b)
               (s5b :before s5u)
               (document-creation-time :before s6c)
               (s6c :overlap s6i)
               (s6c :overlap s6m)
               (document-creation-time :before s6p)
               (document-creation-time :before s6v)
               (s6v :contained s6t)
               (s6t :before s6w)
               (document-creation-time :before s7b)
               (document-creation-time :before s7g)
               (s7g :contained s7b)
               (s7b :overlap s7m)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8i :overlap s8q)
               (s8q :before s8u)
               (document-creation-time :before s9b)
               (document-creation-time :before s9g)
               (s9g :contained s9b)
               (s9b :overlap s9h)
               (document-creation-time :before s10a)
               (document-creation-time :before s10o)
               (s10o :contained s10a)
               (s10a :before s10d)
               (s10d :before s10i)
               (document-creation-time :before s11b)
               (document-creation-time :before s11f)
               (s11f :contained s11b)
               (s11b :before s11h)
               (s11h :before s11u)
               (document-creation-time :before s12b)
               (document-creation-time :before s13a)
               (s13a :overlap s13g)
               (document-creation-time :before s14d)
               (s14d :before s14q)
               (s14q :before s14z)
               (s14z :before s14zh)
               (document-creation-time :before s15b)
               (s15b :overlap s15l))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1h)
            (author :full-affirmative s1p)
            (author :full-affirmative s1u)
            (author :full-affirmative s2b)
            (author :full-affirmative s2k)
            (author :full-affirmative s3b)
            (author :full-affirmative s3g)
            (author :full-affirmative s3l)
            (author :full-affirmative s3o)
            (author :full-affirmative s4b)
            (author :full-affirmative s4n)
            (author :full-affirmative s4q)
            (author :full-affirmative s5b)
            (author :full-affirmative s5u)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s6t)
            (author :full-affirmative s6w)
            (author :full-affirmative s6x)
            (author :full-affirmative s7b)
            (author :full-affirmative s7m)
            (author :full-affirmative s8b)
            (author :full-affirmative s8i)
            (author :full-affirmative s8q)
            (author :full-affirmative s8u)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-affirmative s10d)
            (author :full-affirmative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11q)
            (author :full-affirmative s11u)
            (author :full-negative s11v)
            (author :full-affirmative s12b)
            (author :full-affirmative s12j)
            (author :partial-negative s12u)
            (author :full-affirmative s13a)
            (author :full-negative s13g)
            (author :full-affirmative s13p)
            (author :full-affirmative s13u)
            (author :full-affirmative s13m3)
            (author :full-affirmative s13m5)
            (author :full-affirmative s13m6)
            (author :full-affirmative s14d)
            (author :full-affirmative s14g)
            (author :full-affirmative s14i)
            (author :full-affirmative s14q)
            (author :full-affirmative s14z)
            (author :full-negative s14z4)
            (author :full-affirmative s14zh)
            (author :full-affirmative s14zm)
            (author :full-negative s14zq)
            (author :full-negative s15b)
            (author :full-affirmative s15l)
            (author :full-affirmative s15q)
            (author :full-negative s15t)
            (author :full-affirmative s15z2))
    :coref ((s1d :same-entity s2c)
            (s2c :same-entity s6y2)
            (s6y2 :same-entity s8g)
            (s8g :same-entity s15k)
            (s2l :same-entity s3m)
            (s1w :same-entity s12d)
            (s12d :same-entity s13q)
            (s1x :same-event s12f)
            (s12f :same-event s13v)
            (s1r :same-entity s6e)
            (s6e :same-entity s14h)
            (s14h :same-entity s14zw)
            (s1v :same-entity s6d)
            (s6d :same-entity s11c)
            (s11c :same-entity s12c)
            (s12c :same-entity s14e)
            (s14e :same-entity s14zi)
            (s5c :same-entity s7c)
            (s6c :same-event s14g)
            (s6i :same-event s14l)))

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
  the gold has, you do not: and :op1 city; city; city :name name; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 遇-01 :frequency temporal-quantity
  you have, the gold does not: and :op1 country-region; country-region; country-region :name name; 出现-01 :ARG0 多地; 多地; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 country-region; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 各区 :part city; city; city :name name; 降-01 :manner 普遍; 普遍; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴 ... (11 more)
  you have, the gold does not: and :op1 降-01; 各区 :part country-region; country-region; country-region :name name; 降-01 :temporal date-entity; 残留-01 :ARG1 云带; natural-disaster :part 云带; name :op1 "海葵"; 影响-01 :ARG1 各区; 降-01 :aspect activity; and :op2 涌入-01; and; station :part 大堂; name :op1 "港铁" ... (3 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and ... (4 more)
  you have, the gold does not: and :op1 identity-91; building :mod 邻近; 邻近; 邻近 :op1 地铁站; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; city; city :name name; name; name :op1 "香港" ... (16 more)
  you have, the gold does not: and :op1 consecutive; consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 几乎所有; 几乎所有; temporal-quantity :quant 数; 数; consecutive :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 下午 ... (8 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; organization :mod 气象; 发出-01 :ARG1 信号; 信号 :mod 暴雨; 信号 :mod and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91 ... (16 more)
  you have, the gold does not: 发出-01 :ARG0 天文台; 天文台; 天文台 :mod 机构; 机构; 机构 :mod 气象; 发出-01 :ARG1 and; and :op1 信号; 警告 :mod 暴雨; 信号 :mod 黄色; and :op2 信号; 信号; 信号 :mod 警告; 信号 :mod 红色; and :op3 信号 ... (17 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; 指-02 :ARG0 government-organization ... (17 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :quant 全; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; 上班-01 :aspect performance; and :snt2 指-02; 指-02 :ARG0 医管局; 医管局; 医管局 :mod 机构; and :op1 受伤-01 ... (6 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来 ... (16 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 天文台; 天文台; 雨量 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时; 录得-01 :temporal 至; 至; 至 :op1 date-entity ... (12 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :aspect state; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 约 :quant 100; 站内 :part station; 困-01 :aspect state; and :op2 停驶-00; 开往-01 :ARG1 深圳; 深圳; 地 :mod 多; 停驶-00 :aspect state
  you have, the gold does not: station :part 出入口; and :op3 困-01; 约 :op1 100; 困-01 :aspect performance; and :op4 停驶-00; 开往-01 :ARG1 city; 地 :quant 多; 停驶-00 :aspect process
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :mod temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :temporal 以来; 创下-01 :place 当地; 创下-01 :mod 同样 ... (2 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 加大-01 :aspect performance; date-entity :dayperiod 午夜; 午夜
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect process; 加大-01 :ARG0 city; 流量 :mod 排洪; 排洪; 加大-01 :aspect process; date-entity :time h00m00 ... (1 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity; date-entity :time 23h44m; 23h44m; and :op1 接获-01; 接获-01 :ARG0 government-organization; 通知 :source city ... (30 more)
  you have, the gold does not: 预告-01 :ARG0 港府; 港府; 排洪-01 :temporal 零时; 零时; date-entity :time h23m44; h23m44; and :op1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 官员; 通知 :ARG0 city; 提早-01 :aspect performance; 联络-01 :ARG0 官员; 联络-01 :ARG2 准备-01; 准备-01 ... (17 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 形容-01 :ARG1 雨势; city :possessor 雨势; city; city :name name; name; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91 ... (22 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 港府; 港府; 形容-03 :ARG1 雨势; 雨势 :place country-region; country-region; country-region :name name; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 遇-01 ... (11 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "政务司"; have-org-role-91 :ARG3 司长; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; have-degree-92 :ARG1 雨势 ... (37 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 司长; 司长 :mod 政务司; 政务司; 雨势 :mod 这场; 大-01 :degree 非常; 提及-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 雨势; identity-91 :ARG2 遇-01; 遇-01 :frequency rate-entity-91 ... (23 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: date-entity :dayperiod 清晨; 清晨; date-entity :time 05h30m; 05h30m; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01 ... (46 more)
  you have, the gold does not: 启动-01 :ARG0 政府; date-entity :time h05m30; h05m30; but-91 :ARG1 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :ARG0 雇主; 安排-01 :ARG1 工作; 工作 ... (39 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name; name :op1 "政务司"; have-org-role-91 :ARG3 副司长 ... (13 more)
  you have, the gold does not: 系统 :mod 紧急; monetary-quantity :quant 150000000; 使用-01 :place 暴雨; 使用-01 :aspect performance; 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 司长 :mod 政务司; 政务司 ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (author :full-affirmative 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 影响-01(s2)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)) ... (132 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (启动-01(s1) :overlap 重创-01(s1)); (document-creation-time :before 降-01(s2)); (date-entity(s2) :contained 降-01(s2)); (document-creation-time :before 涌入-01(s2)); (author :full-affirmative date-entity(s2)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (document-creation-time :before 需要-02(s4)); (author :full-affirmative 需要-02(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (document-creation-time :before 停课-01(s6)); (document-creation-time :before 上班-01(s6)); (document-creation-time :before 受伤-01(s6)); (受伤-01(s6) :before 送院-00(s6)); (情况(s1) :same-entity 情况(s6)); (document-creation-time :before 录得-01(s7)); (document-creation-time :before 创下-01(s7)); (date-entity(s7) :contained 录得-01(s7)); (录得-01(s7) :overlap 创下-01(s7)); (author :full-affirmative 创下-01(s7)) ... (49 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 遇-01 :frequency temporal-quantity
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; city; city :name name; name; name :op1 "香港"; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴; 风暴; 影响-01 :aspect performance; 降-01 :aspect state; 降-01 :temporal 起 ... (8 more)
  you have, the gold does not: and :op1 降-01; 降-01 :temporal date-entity; 降-01 :mod 普遍; 残留-01 :ARG1 云带; 残留-01 :ARG0 natural-disaster; name :op1 "海葵"; 残留-01 :aspect state; 影响-01 :aspect state; 降-01 :aspect performance; and :op2 涌入-01; and; station :part 大堂; name :op1 "港铁"; name :op2 "黄大仙" ... (2 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 重灾区 :unit 个; 个; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and; and :op1 桌椅; and :op2 等 ... (2 more)
  you have, the gold does not: and :op1 identity-91; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至; 直至 :op1 下午 ... (7 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :mod 几乎; 服务 :place city; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 至; 至 ... (9 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 发出-01 :manner 相继; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name; name; name :op1 "黑雨"; 维持-01 :duration 超过-01; 超过-01 ... (3 more)
  you have, the gold does not: identity-91 :ARG1 organization; identity-91 :ARG2 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 黑色 :mod 级别; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 发出-01 :mod 相继; 维持-01 :ARG1 黑雨; 黑雨; 维持-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :unit 小时 ... (5 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; 指-02 ... (16 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :mod 全; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; 上班-01 :aspect habitual; and :snt2 指出-01; 指出-01; 指出-01 :ARG0 organization; organization; organization :name name ... (12 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity ... (7 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :temporal date-entity; date-entity :time h23m00; h23m00; 录得-01 :temporal 至; 至; 至 :op1 午夜; and :op2 创下-01; 创下-01; 创下-01 :ARG0 雨量; 创下-01 :ARG1 最高; 最高; 最高 :mod 纪录 ... (3 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: and :op1 影响-01; 影响-01 :ARG1 city; 影响-01 :mod 同样; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 约 :quant 100; 困-01 :ARG2 站内; 站内; 站内 :part station; and :op2 停驶-00; 停驶-00 :ARG1 列车 ... (4 more)
  you have, the gold does not: and :op1 受到-01; 受到-01; 受到-01 :ARG0 city; 受到-01 :ARG1 影响-01; 受到-01 :mod 同样; 受到-01 :aspect performance; station :part 出入口; 位于-01 :aspect state; 浸-01 :aspect performance; and :op3 困-01; 约 :op1 100; 困-01 :ARG2 内; 内; 内 :op1 station ... (6 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来 :op1 纪录; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :mod 纪录; 创下-01 :temporal 以来; 创下-01 :place 当地 ... (3 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance; 加大-01 :aspect performance
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :aspect process; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect process; 排洪-01 :aspect process; 加大-01 :aspect process
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; and :op2 指-02; 指-02; 指-02 :ARG0 官员; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01 ... (20 more)
  you have, the gold does not: date-entity :time h00m00; h00m00; 排洪-01 :aspect process; date-entity :time h23m44; h23m44; and :op2 指出-01; 指出-01; 指出-01 :ARG0 官员; 指出-01 :ARG1 and; and :op1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city ... (20 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 达到-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG3 temporal-quantity ... (17 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :place city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 遇-01; identity-91 :ARG2 概率; 概率 :quant 千分之二; 达到-01 :frequency 每年 ... (13 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; 大雨 :possessor 雨势; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; and :op2 提及-01; have-rel-role-91 :ARG2 同事 ... (30 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 说-01 :ARG1 have-reason-91; have-reason-91 :ARG1 提早-01; person; person :refer-person 1st; 预告-01 :aspect process; 提早-01 :polarity -; 提早-01 :manner 应对-01; 应对-01 :ARG0 person ... (26 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :op1 宣布-01; 宣布-01 :ARG1 启动-01; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 停课-01 :ARG0 学校; 停课-01 :aspect performance; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01; 呼吁-01 :ARG1 雇主 ... (54 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 宣布-01; 宣布-01 :ARG1 and; and :op1 启动-01; and :op2 要求-02; 要求-02 :ARG1 学校; 要求-02 :ARG2 停课-01; 停课-01 :aspect process; 要求-02 :aspect performance; date-entity :time h05m30; h05m30; but-91 :ARG2 and; and; and :op1 呼吁-01 ... (51 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; 告知-01 :aspect performance ... (1 more)
  you have, the gold does not: monetary-quantity :quant 150000000; 使用-01 :temporal 中; 中; 中 :op1 暴雨; 使用-01 :aspect performance; 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 副司长; person; 认为-01 :ARG1 have-reason-91; 必要-01 :ARG1 发信-00 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (author :full-affirmative 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 影响-01(s2)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)) ... (132 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (启动-01(s1) :before 形容-03(s1)); (document-creation-time :before 降-01(s2)); (date-entity(s2) :contained 降-01(s2)); (document-creation-time :before date-entity(s2)); (document-creation-time :before 涌入-01(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before identity-91(s3)); (洪水(s2) :same-entity 洪水(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (document-creation-time :before 恢复-01(s4)); (document-creation-time :before 关闭-01(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :before 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (document-creation-time :before 指出-01(s6)); (document-creation-time :before date-entity(s6)); (受伤-01(s6) :before 送院-00(s6)); (author :full-affirmative 指出-01(s6)); (暴雨(s2) :same-entity 暴雨(s6)); (情况(s1) :same-entity 情况(s6)); (当局(s1) :same-entity 政府(s6)) ... (54 more)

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
            :place (s1m / country
                :name (s1n / name :op1 "缅甸"))
            :temporal (s1u / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1x / and
            :op1 (s1g / 革命
                :mod (s1h / 春季)
                :place s1m)
            :op2 (s1r / 保卫战
                :mod (s1p / 人民)))
        :mod (s1k / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant 1
            :unit (s1f / 场)
            :mod (s1o / 持续)
            :ARG0-of (s1b / 伴随-01
                :ARG1 (s1l / 内乱
                    :mod (s1y / 长期)
                    :place s1m)
                :aspect state))
        :aspect state)
    :op3 (s1e / 升级-01
        :ARG0 s1l
        :degree (s1z / 大幅)
        :cause (s1q / and
            :op1 (s1v / 政变
                :mod (s1j / 军事)
                :temporal (s1d2 / date-entity :year 2021))
            :op2 (s1t / 镇压-01
                :ARG1 (s1h2 / 活动
                    :mod (s1k2 / 抗议)
                    :mod (s1r2 / 反 :op1 s1v))
                :mod (s1b2 / 暴力)
                :temporal (s1s / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2e / 不战而降-00
    :ARG0 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :ARG0-of (s2i / 包括-01
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :part-of (s2m / military
                    :name (s2n / name :op1 "缅甸" :op2 "国防军")
                    :ARG1-of (s2d / identity-91
                        :ARG2 (s2r / 政权
                            :mod (s2h / 该)))))
            :aspect state))
    :temporal (s2t / 至
        :op1 (s2d2 / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant 1
        :unit (s3q / 群))
    :ARG1 (s3a / and
        :op1 (s3s / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3n / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3z / 精良-01
            :ARG0 (s3e / 装备
                :possessor s3j)
            :aspect state)
        :op3 (s3h / 拥有-01
            :ARG0 s3j
            :ARG1 (s3b / and
                :op1 (s3l / 盟友
                    :mod (s3x / 外部))
                :op2 (s3c / 资源
                    :mod (s3y / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国")
        :ARG1-of (s4d / identity-91
            :ARG2 (s4un / un)))
    :ARG1 (s4a / and
        :op1 (s4x / 需要-01
            :ARG0 (s4p / 人 :quant 17600000)
            :ARG1 (s4y / 援助-01
                :mod (s4h / 人道))
            :place (s4m / country
                :name (s4n2 / name :op1 "缅甸"))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4p2 / 人 :quant 1600000)
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4b / 摧毁-01
            :ARG1 (s4g / 建筑
                :quant 55000
                :unit (s4z / 座)
                :mod (s4c / 超过)
                :mod (s4k / 民用))
            :aspect performance)
        :temporal (s4s / 以来
            :op1 (s4v / 政变
                :temporal (s4d3 / date-entity :year 2021 :month 2))))
    :temporal (s4t / 至
        :op1 (s4d2 / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5e / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :ARG1-of (s5d / identity-91
            :ARG2 (s5o / unocha)))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / 人
            :quant (s5q / 4万多))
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
(s6k / 开始-01
    :ARG1 (s6a / and
        :op1 (s6l / 联合-03
            :ARG1 (s6o / 反对派)
            :place (s6z / 周围
                :op1 (s6g / government-organization
                    :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect process)
        :op2 (s6f / 发起-01
            :ARG0 s6o
            :ARG1 (s6j / 进攻-01
                :ARG1 (s6m / 军政府))
            :aspect performance))
    :temporal (s6t / temporal-quantity
        :quant (s6q / 几)
        :unit (s6u / 月)
        :mod (s6h / 后
            :op1 (s6v / 政变)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7l / 领土
        :mod (s7d / 大片)
        :mod (s7r / 稀少-01
            :ARG0 (s7p / 人口)
            :aspect state))
    :temporal (s7t / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8d / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8j / 军政府)
        :aspect performance)
    :ARG1 (s8q / 驱逐-01
        :ARG1 (s8p / 人
            :quant (s8s / 数万))
        :aspect performance)
    :place (s8b / and
        :op1 (s8v / 村庄
            :quant (s8m / 许多))
        :op2 (s8c / 城镇))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :ARG0 (s9p / person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-92
            :ARG2 (s9g / organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG1 (s9t / 镇区
                :quant (s9q / 三分之一
                    :mod (s9o / 超过)))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9s / 之际
        :op1 (s9y / 周年
            :quant 2
            :mod (s9v / 政变)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-01
            :ARG0 (s10s / 数字
                :mod (s10r / 实际))
            :degree (s10m / 多)
            :aspect state)
        :op2 (s10c / have-concession-91
            :ARG1 (s10k / 控制-01
                :ARG0 (s10j / military
                    :name (s10n / name :op1 "缅军"))
                :ARG1 (s10q / 镇区
                    :quant 72
                    :unit (s10u / 个)
                    :mod (s10y / 仅)
                    :ARG1-of (s10i / include-91
                        :ARG2 (s10t / 镇区
                            :quant 330
                            :unit (s10u2 / 个))))
                :mod (s10g / 仍)
                :aspect state)
            :ARG2 (s10b / 包括-01
                :ARG0 s10q
                :ARG1 (s10x / 中心
                    :quant (s10w / 所有)
                    :mod (s10v / 主要)
                    :mod (s10p / 人口))
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / have-concession-91
    :ARG1 (s11k / 控制-01
        :ARG0 (s11m / military
            :name (s11n / name :op1 "缅军"))
        :ARG1 (s11l / 领土
            :quant (s11a / less-than
                :op1 (s11e / percentage-entity :value 40))
            :possessor (s11g / 国
                :mod (s11h / 该)))
        :temporal (s11t / 至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect performance)
    :ARG2 (s11j / 坚称-01
        :ARG0 s11m
        :ARG1 (s11k2 / 控制-01
            :ARG0 s11m
            :ARG1 (s11v / 三分之二
                :mod (s11y / 约)
                :part (s11w / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :part-of s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12p / province
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12r / 地区
            :quant (s12q / 大部分)
            :part-of s12p)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12b / and
            :op1 (s12c / 地区
                :mod (s12u / 城市))
            :op2 (s12l / 沿线
                :op1 (s12j / 边境
                    :mod (s12i / 印缅))))
        :ARG2 (s12f / 分子
            :quant (s12s / 少数)
            :mod (s12g / 顽固))
        :mod (s12y / 仅)
        :aspect state)
    :temporal (s12h / 下半年
        :op1 (s12d / date-entity :year 2023)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :ARG1 (s13f / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name :op1 "缅军"))
            :ARG1 (s13p / 问题
                :mod (s13l / 人力))
            :aspect state)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13u / 普遍-01
        :ARG0 (s13q / and
            :op1 (s13x / 开小差-01
                :aspect state)
            :op2 (s13y / 低落-01
                :ARG0 (s13s / 士气)
                :aspect state))
        :degree (s13j / 极为)
        :aspect state)
    :op3 (s13g / 发动-01
        :ARG0 (s13b / and
            :op1 (s13c / organization
                :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                :ARG1-of (s13d2 / identity-91
                    :ARG2 (s13pdf / pdf)))
            :op2 (s13e / organization
                :name (s13n3 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13v / 攻势
            :mod (s13r / 叛军)
            :mod (s13z / 大规模)
            :ARG1-of (s13i / identity-91
                :ARG2 (s13o / war
                    :name (s13n4 / name :op1 "1027" :op2 "行动"))))
        :place (s13w / 西部
            :part (s13h / 国
                :mod (s13t / 该)))
        :aspect performance)
    :op4 (s13h2 / 占领-01
        :ARG0 s13o
        :ARG1 (s13c2 / and
            :op1 (s13ba / 基地
                :quant 80
                :unit (s13u1 / 个))
            :op2 (s13zh / 阵地
                :quant 220
                :unit (s13u2 / 个)
                :mod (s13jz / 军政府))
            :op3 (s13cz / 城镇
                :quant (s13ji / 几)))
        :manner (s13ch / 成功)
        :temporal (s13zi / 之前
            :op1 (s13d3 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG0 (s14c / 反攻
        :quant (s14y / 一系列)
        :ARG0-of (s14i / 包括-01
            :ARG1 (s14a / and
                :op1 (s14w / war
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14e / 围困-01
                        :ARG1 (s14s / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14d3 / identity-91
                                :ARG2 (s14h / 首府
                                    :part-of (s14z / 州))))
                        :aspect performance))
                :op2 (s14b / 爆发-01
                    :ARG0 (s14t / 部队
                        :mod (s14r / 反
                            :op1 (s14j / 军政府)))
                    :ARG1 (s14k / 冲突)
                    :mod (s14x / 重新)
                    :place (s14p / and
                        :op1 (s14p1 / province
                            :name (s14n3 / name :op1 "若开" :op2 "邦"))
                        :op2 (s14q / 北部
                            :part (s14p2 / province
                                :name (s14n4 / name :op1 "钦" :op2 "邦"))))
                    :aspect performance))
            :aspect state))
    :temporal (s14d / date-entity :year 2023 :month 10)
    :temporal (s14d2 / date-entity :year 2023 :month 11)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15c / 夺取-01
        :ARG0 (s15w / 武装
            :mod (s15f / 反
                :op1 (s15j / 军政府)))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :mod (s15x / 县级)
            :part-of (s15r / region
                :name (s15n2 / name :op1 "实皆" :op2 "地区"))
            :ARG1-of (s15s / 收复-01
                :ARG0 (s15t / 部队
                    :mod (s15jj / 军政府))
                :temporal (s15h / 后)
                :aspect performance))
        :temporal (s15d / date-entity :year 2023 :month 11)
        :manner (s15z / 之下
            :op1 (s15v / 攻势
                :source (s15o / war
                    :name (s15n3 / name :op1 "1027" :op2 "行动"))))
        :aspect performance)
    :op2 (s15p / 占领-01
        :ARG0 s15w
        :ARG1 (s15l / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15i / identity-91
                :ARG2 (s15q / 首府
                    :part-of (s15u / region
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15d2 / date-entity :year 2024 :month 1)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :ARG1 (s16j / 进行-02
            :ARG1 (s16w / war
                :name (s16n / name :op1 "1027" :op2 "行动"))
            :temporal (s16h / 后
                :op1 (s16t / 停火-01
                    :place (s16b / 北部
                        :part (s16p / province
                            :name (s16n2 / name :op1 "掸邦")))
                    :aspect performance))
            :aspect process)
        :aspect process)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16m / city
                :name (s16n3 / name :op1 "谬杭")))
        :ARG1 (s16s / 手
            :part-of (s16f / 部队
                :possessor (s16r / military
                    :name (s16n4 / name :op1 "若开" :op2 "军"))))
        :temporal (s16e / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s1e)
               (document-creation-time :depends-on s1u)
               (document-creation-time :before s1d2)
               (s1d2 :contained s1v)
               (s1d2 :contained s1t)
               (document-creation-time :before s2d2)
               (s2d2 :contained s2e)
               (s2e :overlap s2i)
               (document-creation-time :before s3w)
               (s3w :overlap s3s)
               (s3w :overlap s3z)
               (s3w :overlap s3h)
               (document-creation-time :before s4d2)
               (s4d2 :contained s4e)
               (s4e :overlap s4x)
               (s4e :overlap s4l)
               (s4e :overlap s4b)
               (document-creation-time :before s4d3)
               (document-creation-time :before s5e)
               (s5e :before s5f)
               (document-creation-time :before s6k)
               (s6k :overlap s6l)
               (s6k :overlap s6f)
               (document-creation-time :before s7y)
               (s7y :contained s7c)
               (document-creation-time :before s8d)
               (s8d :before s8a)
               (s8d :overlap s8q)
               (document-creation-time :before s9d)
               (s9d :contained s9c)
               (s9c :before s9l)
               (s9l :overlap s9k)
               (document-creation-time :before s10z)
               (s10z :overlap s10h)
               (s10z :overlap s10k)
               (s10k :overlap s10b)
               (document-creation-time :before s11d)
               (s11d :contained s11k)
               (s11k :overlap s11j)
               (s11j :overlap s11k2)
               (document-creation-time :before s12d)
               (s12d :contained s12o)
               (s12d :contained s12e)
               (document-creation-time :before s13d)
               (s13d :contained s13k)
               (s13k :overlap s13f)
               (s13k :overlap s13u)
               (s13u :overlap s13x)
               (s13u :overlap s13y)
               (s13k :overlap s13g)
               (document-creation-time :before s13d3)
               (s13d3 :contained s13h2)
               (s13g :after s13h2)
               (document-creation-time :before s14d)
               (document-creation-time :before s14d2)
               (s14d :contained s14f)
               (s14d2 :contained s14f)
               (s14f :overlap s14e)
               (s14f :overlap s14b)
               (document-creation-time :before s15d)
               (s15d :contained s15c)
               (s15c :after s15s)
               (s15c :after s15p)
               (document-creation-time :before s15d2)
               (s15d2 :contained s15p)
               (document-creation-time :before s16e)
               (s16e :contained s16l)
               (document-creation-time :before s16c)
               (s16c :before s16t)
               (s16c :overlap s16j))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s1t)
            (author :full-affirmative s2e)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3s)
            (author :full-affirmative s3z)
            (author :full-affirmative s3h)
            (author :full-affirmative s4e)
            (author :full-affirmative s4x)
            (author :full-affirmative s4l)
            (author :full-affirmative s4b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5f)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6f)
            (author :full-affirmative s7c)
            (author :full-affirmative s8d)
            (author :full-affirmative s8a)
            (author :full-affirmative s8q)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s10z)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k2)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f)
            (author :full-affirmative s13u)
            (author :full-affirmative s13x)
            (author :full-affirmative s13y)
            (author :full-affirmative s13g)
            (author :full-affirmative s13h2)
            (author :full-affirmative s14f)
            (author :full-affirmative s14e)
            (author :full-affirmative s14b)
            (author :full-affirmative s15c)
            (author :full-affirmative s15s)
            (author :full-affirmative s15p)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s2m :same-entity s3m)
            (s3m :same-entity s10j)
            (s10j :same-entity s11m)
            (s11m :same-entity s13m)
            (s4u :same-entity s5u)
            (s6o :same-entity s7o)
            (s6m :same-entity s8j)
            (s1v :same-event s4v)
            (s4v :same-event s6v)
            (s13o :same-entity s15o)
            (s15o :same-entity s16w)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :place (s1m / country
                :name (s1n / name :op1 "缅甸"))
            :temporal (s1u / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1r / and
            :op1 (s1e1 / event
                :name (s1n2 / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
            :op2 (s1e2 / event
                :name (s1n3 / name :op1 "人民保卫战")))
        :mod (s1y / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant 1
            :unit (s1q / 场)
            :mod (s1z / 持续)
            :ARG0-of (s1b / 伴随-01
                :ARG1 (s1l / 内乱
                    :mod (s1g / 长期)
                    :place (s1m2 / country
                        :name (s1n4 / name :op1 "缅甸")))
                :aspect state))
        :aspect state)
    :op3 (s1p / 升级-01
        :ARG0 s1l
        :degree (s1h / 大幅)
        :cause (s1k / and
            :op1 (s1x / 政变-01
                :mod (s1j / 军事)
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1s / 镇压-01
                :ARG1 (s1v / 活动
                    :mod (s1t / 抗议-01
                        :ARG1 (s1x2 / 政变-01 :aspect performance)
                        :aspect activity))
                :manner (s1o / 暴力)
                :temporal (s1f / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 不战而降-00
    :ARG0 (s2s / 士兵
        :quant (s2k / 数千)
        :unit (s2u / 名)
        :ARG0-of (s2i / 包括-01
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :part (s2m / military
                    :name (s2n / name :op1 "缅甸" :op2 "国防军")
                    :ARG1-of (s2e / identity-91
                        :ARG2 (s2z / 政权 :mod (s2h / 该))
                        :aspect state)))
            :aspect state))
    :temporal (s2t / 至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家 :quant 1 :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3n / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3f / 精良-01
            :ARG0 (s3e / 装备 :possessor s3j)
            :aspect state)
        :op3 (s3h / have-91
            :ARG1 s3j
            :ARG2 (s3b / and
                :op1 (s3l / 盟友 :mod (s3x / 外部))
                :op2 (s3c / 资源 :mod (s3y / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国")
        :ARG1-of (s4i / identity-91
            :ARG2 (s4x / un)
            :aspect state))
    :ARG1 (s4a / and
        :op1 (s4d / 需要-01
            :ARG0 (s4p / 人
                :quant 17600000
                :place (s4m / country
                    :name (s4n2 / name :op1 "缅甸")))
            :ARG1 (s4y / 援助-01 :mod (s4h / 人道) :aspect process)
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4p2 / 人 :quant 1600000)
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4c / 摧毁-01
            :ARG1 (s4b / 建筑
                :mod (s4g / 民用)
                :mod (s4o / 超过)
                :quant 55000
                :unit (s4k / 座))
            :aspect performance))
    :temporal (s4t / 至
        :op1 (s4d1 / date-entity :year 2023 :month 3))
    :temporal (s4q / 以来
        :op1 (s4z / 政变-01
            :temporal (s4d2 / date-entity :year 2021 :month 2)
            :aspect performance))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :ARG1-of (s5i / identity-91
            :ARG2 (s5x / unocha)
            :aspect state))
    :ARG1 (s5t / 逃往-01
        :ARG0 (s5p / 人 :quant 40000 :mod (s5d / 多))
        :ARG1 (s5c / 邻国
            :example (s5a / and
                :op1 (s5g1 / country :name (s5n1 / name :op1 "孟加拉"))
                :op2 (s5g2 / country :name (s5n2 / name :op1 "印度"))
                :op3 (s5g3 / country :name (s5n3 / name :op1 "泰国"))))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6k / 开始-01
    :ARG0 (s6o / 反对派)
    :ARG1 (s6a / and
        :op1 (s6l / 联合-03
            :ARG1 s6o
            :place (s6z / 周围
                :op1 (s6g / government-organization
                    :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect process)
        :op2 (s6f / 发起-01
            :ARG0 s6o
            :ARG1 (s6j / 进攻-01
                :ARG0 s6o
                :ARG1 (s6m / 军政府)
                :aspect performance)
            :aspect performance))
    :temporal (s6q / 几个月
        :mod (s6h / 后 :op1 (s6x / 政变-01 :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7d1 / 大片)
        :mod (s7r / 稀少-01
            :ARG0 (s7p / 人口)
            :aspect state))
    :temporal (s7u / 到
        :op1 (s7d / date-entity :year 2022))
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
        :mod (s8m / 许多)
        :op1 (s8c / 村庄)
        :op2 (s8t / 城镇))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :ARG0 (s9p / person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9r / have-org-role-92
            :ARG2 (s9g / government-organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG1 (s9t / 镇区
                :quant (s9q / 三分之一)
                :mod (s9o / 超过))
            :manner (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9j / 之际
        :op1 (s9y / 周年
            :quant 2
            :mod (s9x / 政变-01 :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10o / 观察员 :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-02
            :ARG1 (s10s / 数字 :mod (s10r / 实际))
            :degree (s10m2 / 多)
            :aspect state)
        :op2 (s10w / have-concession-91
            :ARG1 (s10k / 控制-01
                :ARG0 (s10m / military
                    :name (s10n / name :op1 "缅军"))
                :ARG1 (s10t / 镇区
                    :quant 72
                    :unit (s10u / 个)
                    :mod (s10y / 只)
                    :ARG1-of (s10i / include-91
                        :ARG2 (s10t2 / 镇区
                            :quant 330
                            :unit (s10u2 / 个))))
                :mod (s10x / 仍)
                :aspect state)
            :ARG2 (s10b / 包括-01
                :ARG0 s10t2
                :ARG1 (s10c / 中心
                    :mod (s10p / 人口)
                    :mod (s10q / 主要)
                    :quant (s10v / 所有))
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11w / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11m / military
            :name (s11n / name :op1 "缅军"))
        :ARG1 (s11t / 领土
            :part-of (s11g / 该国)
            :quant (s11l / less-than
                :op1 (s11p / percentage-entity :value 40)))
        :temporal (s11u / 至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11j / 坚称-01
        :ARG0 s11m
        :ARG1 (s11k / 控制-01
            :ARG0 s11m
            :ARG1 (s11x / 乡镇
                :quant (s11y / 约 :op1 (s11q / 三分之二))
                :part-of (s11x2 / 乡镇
                    :quant 330
                    :unit (s11u2 / 个)
                    :place s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12z / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12p / province
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :quant (s12q / 大部分)
            :part-of s12p)
        :temporal (s12h / 下半年
            :op1 (s12y / date-entity :year 2023))
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12b / and
            :op1 (s12c / 地区 :mod (s12u / 城市))
            :op2 (s12v / 沿线
                :op1 (s12r / 边境 :mod (s12i / 印缅))))
        :ARG2 (s12f / 分子
            :mod (s12g / 顽固)
            :quant (s12s / 少数))
        :mod (s12x / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :ARG0 (s13m / military
            :name (s13n / name :op1 "缅军"))
        :ARG1 (s13f / 面临-01
            :ARG0 s13m
            :ARG1 (s13p / 问题 :mod (s13r / 人力))
            :aspect state)
        :temporal (s13d1 / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13u / 普遍-01
        :ARG0 (s13c / 情况
            :mod (s13b / and
                :op1 (s13d / 开小差-01 :aspect activity)
                :op2 (s13l / 低落-01
                    :ARG0 (s13x / 士气)
                    :aspect state)))
        :degree (s13g / 极为)
        :aspect state)
    :op3 (s13v / 发动-01
        :ARG0 (s13o / and
            :op1 (s13q / armed-organization
                :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13pd / pdf)
                    :aspect state))
            :op2 (s13t / organization
                :name (s13n3 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13i / 攻势
            :mod (s13j / 大规模)
            :mod (s13h / 叛军)
            :ARG1-of (s13z / identity-91
                :ARG2 (s13w / war
                    :name (s13n4 / name :op1 "1027" :op2 "行动"))
                :aspect state))
        :place (s13y / 西部 :part (s13g2 / 该国))
        :aspect performance)
    :op4 (s13s / 占领-01
        :ARG0 s13w
        :ARG1 (s13e / and
            :op1 (s13ba / 基地 :quant 80 :unit (s13u1 / 个))
            :op2 (s13zh / 阵地 :quant 220 :unit (s13u2 / 个) :mod (s13jn / 军政府))
            :op3 (s13cz / 城镇 :quant (s13ji / 几)))
        :mod (s13cg / 成功)
        :temporal (s13zq / 之前
            :op1 (s13d2 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG0 (s14a / 反攻
        :quant (s14q / 一系列)
        :ARG0-of (s14i / 包括-01
            :ARG1 (s14b / and
                :op1 (s14w / war
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14k / 围困-01
                        :ARG1 (s14c / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14z / identity-91
                                :ARG2 (s14h / 首府 :part-of (s14s / 州))
                                :aspect state))
                        :aspect performance))
                :op2 (s14e / 爆发-01
                    :ARG0 (s14u / 部队 :mod (s14j / 反军政府))
                    :ARG1 (s14x / 冲突)
                    :place (s14p / and
                        :op1 (s14r / province
                            :name (s14n3 / name :op1 "若开" :op2 "邦"))
                        :op2 (s14y / 北部
                            :part (s14r2 / province
                                :name (s14n4 / name :op1 "钦" :op2 "邦"))))
                    :mod (s14g / 重新)
                    :aspect performance)))
        )
    :temporal (s14d / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15k / 夺取-01
        :ARG0 (s15w / 武装 :mod (s15j / 反军政府))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :ARG1-of (s15i / identity-91
                :ARG2 (s15t / 城镇
                    :mod (s15x / 县级)
                    :part-of (s15r / local-region
                        :name (s15n2 / name :op1 "实皆" :op2 "地区")))
                :aspect state)
            :ARG1-of (s15s / 收复-01
                :ARG0 (s15u / 部队 :mod (s15m / 军政府))
                :temporal (s15h / 后)
                :aspect performance))
        :temporal (s15q / 上旬
            :op1 (s15d1 / date-entity :year 2023 :month 11))
        :manner (s15z / 之下
            :op1 (s15f / 攻势
                :source (s15o / war
                    :name (s15n3 / name :op1 "1027" :op2 "行动"))))
        :aspect performance)
    :op2 (s15c / 占领-01
        :ARG0 s15w
        :ARG1 (s15l / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15i2 / identity-91
                :ARG2 (s15e / 首府
                    :part-of (s15y / 自治区
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))
                :aspect state))
        :temporal (s15q2 / 上旬
            :op1 (s15d2 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16k / 继续-01
        :ARG1 (s16j / 进行-02
            :ARG1 (s16w / war
                :name (s16n / name :op1 "1027" :op2 "行动"))
            :aspect activity)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16b / 北部
                    :part (s16p / province
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16c / city
                :name (s16n3 / name :op1 "谬杭")))
        :ARG1 (s16s / 手
            :possessor (s16u / 部队
                :possessor (s16m / military
                    :name (s16n4 / name :op1 "若开" :op2 "军"))))
        :temporal (s16d2 / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s1p)
               (document-creation-time :before s2d)
               (s2d :contained s2a)
               (document-creation-time :before s3w)
               (s3w :overlap s3q)
               (s3w :overlap s3h)
               (document-creation-time :before s4e)
               (s4e :depends-on s4d)
               (s4e :depends-on s4l)
               (s4e :depends-on s4c)
               (document-creation-time :before s5b)
               (s5b :depends-on s5t)
               (document-creation-time :before s6x)
               (s6x :before s6k)
               (s6k :depends-on s6l)
               (s6k :depends-on s6f)
               (document-creation-time :before s7d)
               (s7d :contained s7c)
               (document-creation-time :before s8d)
               (document-creation-time :before s9d)
               (s9d :contained s9c)
               (s9c :depends-on s9l)
               (document-creation-time :before s10z)
               (s10z :depends-on s10h)
               (s10z :depends-on s10k)
               (document-creation-time :before s11d)
               (s11d :contained s11c)
               (s11c :overlap s11j)
               (document-creation-time :before s12y)
               (s12y :contained s12z)
               (s12z :overlap s12e)
               (document-creation-time :before s13d1)
               (s13d1 :contained s13k)
               (s13k :overlap s13u)
               (s13k :overlap s13v)
               (document-creation-time :before s13d2)
               (s13d2 :after s13s)
               (document-creation-time :before s14d1)
               (s14d1 :contained s14f)
               (s14f :overlap s14k)
               (s14f :overlap s14e)
               (document-creation-time :before s15d1)
               (s15d1 :contained s15k)
               (s15k :before s15s)
               (document-creation-time :before s15d2)
               (s15d2 :contained s15c)
               (document-creation-time :before s16t)
               (s16t :before s16k)
               (document-creation-time :before s16d2)
               (s16d2 :contained s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1p)
            (author :full-affirmative s1x)
            (author :full-affirmative s1s)
            (author :full-affirmative s2a)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3f)
            (author :full-affirmative s3h)
            (author :full-affirmative s4e)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4c)
            (author :full-affirmative s5b)
            (author :full-affirmative s5t)
            (author :full-affirmative s6x)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6f)
            (author :full-affirmative s6j)
            (author :full-affirmative s7c)
            (author :full-affirmative s8d)
            (author :full-affirmative s8x)
            (author :full-affirmative s8q)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s10z)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s11c)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k)
            (author :full-affirmative s12z)
            (author :full-affirmative s12e)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f)
            (author :full-affirmative s13u)
            (author :full-affirmative s13d)
            (author :full-affirmative s13l)
            (author :full-affirmative s13v)
            (author :full-affirmative s13s)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14e)
            (author :full-affirmative s15k)
            (author :full-affirmative s15s)
            (author :full-affirmative s15c)
            (author :full-affirmative s16k)
            (author :full-affirmative s16j)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s3m :same-entity s10m)
            (s10m :same-entity s11m)
            (s11m :same-entity s13m)
            (s4u :same-entity s5u)
            (s6o :same-entity s7o)
            (s13w :same-entity s15o)
            (s15o :same-entity s16w)))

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
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战 ... (30 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :place country; and :op2 保卫战; 保卫战; 保卫战 :mod 人民 ... (27 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括 ... (5 more)
  you have, the gold does not: 不战而降-00; 不战而降-00 :ARG0 士兵; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; military :part 将军; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权; 包括-01 :aspect state; 不战而降-00 :temporal 至; 至 ... (2 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; 装备 :ARG0 精良-01; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; 精良-01 :ARG0 装备; 装备 :possessor 军队; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (11 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 un; un; 需要-01 :ARG0 人; 人 :quant 17600000; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 需要-01 :place country; 流离失所-01 :ARG0 人; 人 :quant 1600000; 建筑 :mod 超过; and :temporal 以来 ... (7 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 unocha; unocha; 逃往-01 :ARG0 人; 人 :quant 4万多; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 进攻-01 :aspect performance; consecutive :duration temporal-quantity; temporal-quantity :temporal 后; 后 :op1 政变-01; 政变-01 ... (4 more)
  you have, the gold does not: 开始-01 :ARG1 and; and; and :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :aspect process; and :op2 发起-01; 开始-01 :temporal temporal-quantity; temporal-quantity :unit 月; 月; temporal-quantity :mod 后; 后 :op1 政变 ... (1 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少-01; 稀少-01 :ARG0 人口; 稀少-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; 导致-01 :place and; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; have-org-role-91 :ARG3 主席; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际 ... (1 more)
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 organization; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 person; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 2 ... (2 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有 ... (11 more)
  you have, the gold does not: and :op1 高-01; 高-01; 高-01 :ARG0 数字; 高-01 :degree 多; 多; 高-01 :aspect state; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军" ... (12 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :temporal 截至; 截至; 截至 :op1 date-entity; 坚称-01 :ARG0 person; person; person :refer-person 3rd ... (11 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :quant less-than; less-than; less-than :op1 percentage-entity; 领土 :possessor 国; 国; 国 :mod 该; 该; 国 :part 乡镇; 控制-01 :temporal 至 ... (13 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 占领-01 :temporal 下半年; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境 ... (3 more)
  you have, the gold does not: military :place province; province; province :name name; name :op1 "钦邦"; province :part 地区; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :op1 边境; 边境 :mod 印缅; 印缅; exist-91 :ARG2 分子; and :temporal 下半年 ... (3 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; 情况 :ARG0 普遍-01; 情况; 情况 :mod and; and :op1 开小差-00; 开小差-00; and :temporal 恰逢; 恰逢; 恰逢 :op1 发动-01; and :op1 military; military; military :name name ... (18 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :temporal date-entity; 普遍-01 :ARG0 and; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect state; 低落-01 :aspect state; and :op3 发动-01; and :op1 organization; organization; organization :name name; identity-91 :ARG1 organization; identity-91 :ARG2 pdf; pdf ... (12 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; state; state :name name; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :mod 首府; city :part state ... (13 more)
  you have, the gold does not: 发生-01 :ARG0 反攻; 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 州 :part 首府; 州; 围困-01 :aspect performance; 部队 :mod 反 ... (20 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (20 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 反; 反 :op1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; region :part city; region; region :name name; name :op1 "实皆" ... (22 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name ... (3 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 war; 进行-02 :temporal 后; 停火-01 :place 北部; 北部 :part province; province; province :name name; name :op1 "掸邦"; 进行-02 :aspect process; 继续-01 :aspect process; and :op2 落入-01 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)) ... (22 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :before 升级-01(s1)); (document-creation-time :depends-on 至今(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 政变(s1)); (date-entity(s1) :contained 镇压-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 不战而降-00(s2)); (不战而降-00(s2) :overlap 包括-01(s2)); (author :full-affirmative 不战而降-00(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 精良-01(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (military(s2) :same-entity military(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 估计-01(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-01(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (document-creation-time :before date-entity(s4)); (政变(s1) :same-event 政变(s4)); (表示-01(s5) :before 逃往-01(s5)); (international-organization(s4) :same-entity international-organization(s5)); (document-creation-time :before 开始-01(s6)) ... (66 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战 ... (21 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 event; event; event :name name; name :op2 "春季"; name :op3 "革命"; and :op2 event; event; event :name name ... (27 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括 ... (5 more)
  you have, the gold does not: 不战而降-00; 不战而降-00 :ARG0 士兵; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; 将军 :part military; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权; identity-91 :aspect state; 包括-01 :aspect state; 不战而降-00 :temporal 至 ... (3 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; 装备 :ARG0 精良-01; and :mod 仍然; and :op2 have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; 精良-01 :ARG0 装备; 装备 :possessor 军队; and :op3 have-91; have-91 :ARG1 军队; have-91 :ARG2 and
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (10 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 un; un; identity-91 :aspect state; 需要-01 :ARG0 人; 人 :quant 17600000; 人 :place country; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect process; 流离失所-01 :ARG0 人; 人 :quant 1600000 ... (9 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 unocha; unocha; identity-91 :aspect state; 逃往-01 :ARG0 人; 人 :quant 40000; 人 :mod 多; 多; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里; 里 ... (4 more)
  you have, the gold does not: 开始-01 :ARG0 反对派; 开始-01 :ARG1 and; and; and :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :aspect process; and :op2 发起-01; 进攻-01 :ARG0 反对派; 开始-01 :temporal 几个月; 几个月; 几个月 :mod 后 ... (1 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :aspect performance
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少-01; 稀少-01 :ARG0 人口; 稀少-01 :aspect state; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; 导致-01 :place and; and :mod 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 三分之一 :mod 超过; 控制-01 :aspect performance; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年 ... (2 more)
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; 失去-01 :ARG0 person; 镇区 :mod 超过; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际 ... (4 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 高-02 :degree 得多; 得多; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330 ... (7 more)
  you have, the gold does not: 高-02 :degree 多; 多; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :mod 只; 只; include-91 :ARG1 镇区; include-91 ... (8 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国 :refer-number singular; 控制-01 :aspect performance; 控制-01 :temporal 截至; 截至; 截至 :op1 date-entity; 坚称-01 :ARG0 person; person; person :refer-person 3rd ... (11 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 该国 :part 领土; 领土 :quant less-than; less-than; less-than :op1 percentage-entity; 控制-01 :temporal 至; 至; 至 :op1 date-entity; 控制-01 :aspect state; 坚称-01 :ARG0 military ... (13 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境; country-region ... (2 more)
  you have, the gold does not: military :place province; province; province :name name; name :op1 "钦邦"; province :part 地区; 下半年 :op1 date-entity; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :op1 边境; 边境 :mod 印缅 ... (2 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; 情况 :ARG0 普遍-01; and :op1 开小差-00; 开小差-00; and :temporal 恰逢; 恰逢; 恰逢 :op1 发动-01; and :op1 military; military; military :name name; name :op3 "PDF"; and :op2 military ... (16 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 开始-01 :temporal date-entity; 普遍-01 :ARG0 情况; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect activity; 低落-01 :aspect state; and :op3 发动-01; and :op1 armed-organization; armed-organization; armed-organization :name name; identity-91 :ARG1 armed-organization; identity-91 :ARG2 pdf ... (13 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; state; state :name name; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :mod 首府; city :part state ... (11 more)
  you have, the gold does not: 发生-01 :ARG0 反攻; 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 州 :part 首府; 州; identity-91 :aspect state; 围困-01 :aspect performance ... (18 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; 收复-01 :ARG1 城镇 ... (17 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反军政府; 反军政府; 夺取-01 :ARG1 city; city; city :name name; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 城镇; 城镇 :mod 县级; local-region :part 城镇; local-region; local-region :name name ... (27 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name ... (3 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 war; 进行-02 :aspect activity; 继续-01 :temporal 后; 停火-01 :place 北部; 北部 :part province; province; province :name name; name :op1 "掸邦"; 继续-01 :aspect activity; and :op2 落入-01 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (author :full-affirmative 控制-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (document-creation-time :before 坚称-01(s11)); (document-creation-time :before 控制-01(s11)) ... (20 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :before 升级-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 不战而降-00(s2)); (author :full-affirmative 不战而降-00(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap have-91(s3)); (author :full-affirmative have-91(s3)); (估计-01(s4) :depends-on 需要-01(s4)); (估计-01(s4) :depends-on 流离失所-01(s4)); (估计-01(s4) :depends-on 摧毁-01(s4)); (表示-01(s5) :depends-on 逃往-01(s5)); (international-organization(s4) :same-entity international-organization(s5)); (document-creation-time :before 政变-01(s6)); (政变-01(s6) :before 开始-01(s6)); (开始-01(s6) :depends-on 联合-03(s6)); (开始-01(s6) :depends-on 发起-01(s6)); (author :full-affirmative 政变-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 联合-03(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻-01(s6)); (document-creation-time :before date-entity(s7)); (date-entity(s7) :contained 控制-01(s7)); (document-creation-time :before date-entity(s9)) ... (42 more)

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
