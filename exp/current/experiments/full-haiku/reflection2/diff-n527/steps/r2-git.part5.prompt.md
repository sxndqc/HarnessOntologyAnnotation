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

- READ FIRST: most points are lost to structure, not to labels. Both runs on the latest document (an 82-sentence article about a video game) made these errors again.
  - Write exactly ONE rooted graph per sentence. Run 2 still wrote 2–3 root graphs in several sentences (21, 28, 32, 46, 50, 58, 61, 68, 74). Every extra root is lost, and so is everything inside it.
  - Join the clauses under one root: `and`, `consecutive`, `but-91`, `have-reason-91`, `have-condition-91`, or a temporal role.
    - Gold examples: (and :op1 宣布-01 :op2 表示-01); (consecutive :op1 遇上-01 :op2 决定-01); (but-91 :ARG1 找出-01 :ARG2 逃走-01).
- 因此 between two clauses, 由于 / 因为 … 所以, and A 致使 B → (have-cause-91 :ARG1 result :ARG2 cause). Never 致使-01 / 导致-01 for this, and not have-reason-91. 由于 … 缘故 → :cause (缘故 …) on the main event.
  - Write each graph once and finish it. Never write drafts, comments, `?` marks on roles (`:ARG1-of?`, `:name?`, `:location?`), placeholders or `...`.
  - Never write `:modal-strength` inside a graph. Run 2 did it on every event again. Modality goes only in the document-level :modal triples.
  - Never reuse a variable from an earlier sentence (run 2 wrote s21g in sentence 22). Make a new node in each sentence and link it by :coref.
- Never invent relations or concepts. Seen and wrong: `:location`, `:poss`, `:domain`, `:ability`, `:week`, `:ref`, `:time-after`, `:same-event-as`, `:mod-also`, `:quote-of`, `:quant-group`, `:destination` (use :goal or :ARG2), `:coord` (use and), `coordinate-entity`, `hospital` (write 医院). Use :place for locations and :possessor for possessors.
  - Never write a role with no child, and never a variable that is not defined.
  - Never use `and-contrast` for 但 / 可是 / 但是 / 却. Use but-91. Never write contrast-91 or a 但-00 / 可是-00 node.
- Named persons and characters are ALWAYS individual-person, never person. Both runs wrote person for every named character, in 60+ sentences, and lost a triple each time.
  - person is only for pronouns.
  - 他们 / 她们 → (person :refer-person 3rd :refer-number plural), never group.
  - 二人 → (人 :quant 2).
- Use the Chinese words exactly as written for every concept. Never translate them into English.
  - Wrong forms seen in practice: player (write 玩家), year (write 年), many (write 很多), after, before, concert, audience, police, media, people, child, money, pound, dollar, day, recent, now, plan, school, time, place, person (for 人).
  - Common nouns such as 玩家, 主角, 真凶, 犯人 are plain nodes. Never give them :name and never make them a person with a name.
  - Named-entity type words (game, newspaper, company, city) are only for nodes that have :name. A plain 游戏 stays 游戏.
  - Units are Chinese words: (temporal-quantity :quant 3 :unit (天)); likewise 小时, 分钟, 公里, 美元, 英镑, 年.
  - Ages: 22 岁 的 移民 → (移民 :age 22). 16 岁 以下 → :age (以下 :op1 16).
  - Date parts are nodes: :weekday (星期五), :dayperiod (下午), :day (当晚).
  - Clock times: 22 : 33 → :time (h22m33).
  - 当地 时间 → :timezone (时间 :mod (当地)).
  - 1968 年 底 → (底 :part-of (date-entity :year 1968)).
  - 20 世纪 30 年代 → (date-entity :decade 30 :century 20).
  - 截至 DATE → :temporal (截至 :op1 (date-entity …)).
  - 2009 年 2 月 第二个 星期 → (星期 :ord (ordinal-entity :value 2) :temporal (date-entity :year 2009 :month 2)).
- Each space-separated token is its own node. Never merge tokens, and never join them with hyphens.
  - Wrong forms seen in practice: 现场观众, 恐怖袭击-00, 海上餐厅, 乡土数据馆, 炸弹袭击, 特别指令, 检查关键词, 组织概念图, 足球游戏, 视觉小说, 故事主线, 3D调查.
  - The right forms:
    - 恐怖 袭击 → (袭击-01 :mod (恐怖)). 炸弹 袭击 → (袭击-01 :instrument (炸弹)).
    - 海上 餐厅 → (餐厅 :place (海上)). 足球 游戏 → (游戏 :topic (足球)). 俯视图 调查 → (调查 :instrument (俯视图)).
    - 视觉 小说 → (小说 :mod (视觉)). 事发 后 → (后 :op1 (事发-01)).
  - The gold also splits some single tokens:
    - 关键词 → (词 :mod (关键)). 资料馆 → (馆 :topic (资料)). 侦探团 → (团 :part (侦探)). 小游戏 → (游戏 :mod (小)).
    - 定时炸弹 → (炸弹 :mod (定时)). 轻触 → (触-01 :manner (轻)). 所得 → 得-01. 所在地 → (地 :ARG1-of (所在-01 :ARG0 X)).
    - 反恐 → (反-01 :ARG1 (恐)). 黑丝带 → (丝带 :mod (黑)). 初稿 → (稿 :ord (ordinal-entity :value 1)).
  - Agent nouns are 者 or 人 / 员 plus a predicate. Never person :ARG0-of …, and never a -00 noun.
    - 掌权者 → (者 :ARG0-of (掌权-01)). 抄袭者 → (者 :ARG0-of (抄袭-01)). 生还者 → (者 :ARG0-of (生还-01)). 死者 → (者 :ARG0-of (死-01)).
    - 受害者 → (者 :ARG1-of (受害-01)). 指使者 → (者 :ARG0-of (指使-01)). 负责人 → (人 :ARG0-of (负责-01)).
  - Kinship and occupation nouns stay plain nouns: 父母, 孩子, 女儿, 儿子, 姊姊, 记者, 导师, 秘书, 作家, 歌手, 官员, 居民, 岛民. Never 记者-00 or 导师-00.
  - Role words 真凶, 主角, 犯人, 领袖, 刑事 are plain nouns. Never 真凶-00 or 领袖-00.
  - Keep whole compound tokens that are idioms or fixed words: 剧集, 电视剧, 不约而同, 安然无恙, 幸免于难, 一行人, 名侦探.
  - A verb written with its complement as separate tokens is one predicate: 放 上 → 放上-01, 致力 于 → 致力于-01, 带到-01, 杀掉-01, 带走-01, 掳走-01.
- Names: one `:opN` per token as written. Never split a token: 七濑美雪 → "七濑美雪"; 日冲龙平 → "日冲龙平"; 剑持勇 → "剑持勇".
  - Never merge tokens either: a title such as 《 名 侦探 柯南 & … 》 gets one op per token, brackets included: (game "《" "名" "侦探" … "》").
  - The dot · is always its own op: 亚莉安娜 · 格兰德 → "亚莉安娜" "·" "格兰德".
  - A place word before a facility can be part of its name: 英国 曼彻斯特 竞技场 → (sports-facility "英国" "曼彻斯特" "竞技场"). A place word before an organization is not: 香港 《 文汇报 》 → :place (city "香港").
  - Magazines: 《 周刊 少年 Sunday 》 → (magazine "周刊" "少年" "Sunday").
  - Consoles: 任天堂 DS 游戏 → (游戏 :medium (product "任天堂" "DS")).
  - A quoted made-up place or thing used as a name gets the type and the name: 「 另 一个 夕闇岛 」 → (island "另" "一个" "夕闇岛"); a named island → island.
  - Plain descriptive nouns get no :name and no type: 情报 部门 → (部门 :mod (情报)); 叙利亚 当局 → (当局 :place (country "叙利亚")).
  - Named endings, phases and commands are plain nouns:
    - 柯南 结局 → (结局 :topic (individual-person "柯南")).
    - 「 解决 」 阶段 → (阶段 :temporal-of (解决-01)).
    - 「 对话 」 指令 → (指令 :purpose (对话-01)).
  - Types:
    - Persons and fictional characters → individual-person.
    - Clubs → sports-organization. Stadiums → sports-facility. Bands → social-group.
    - Twitter → cultural-artifact. BBC → company. Newspapers → newspaper.
    - 美国 / 英国 / 日本 → country. 香港 → city. 欧洲 → continent.
- Persons with a role (the gold writes have-rel-role-91 and have-org-role-91 with these numbers):
  - Apposition or description + name: 真凶 X / 矿工 领袖 X / 刑事 X → X :ARG1-of (identity-91 :ARG2 (真凶)).
    - When the description is the head, the gold writes (真凶 :ARG1-of (identity-91 :ARG2 X)).
    - 掌权者 X → X :ARG1-of (identity-91 :ARG2 (者 :ARG0-of 掌权-01)).
  - Discovering an identity, 发现 / 找出 / 揭露 真凶 为 / 是 X → (发现-01 :ARG1 (identity-91 :ARG1 (真凶) :ARG2 X)).
  - Kinship with names, Y 的 女儿 X / X 的 中学 同学 Y → (individual-person X :ARG1-of (have-rel-role-91 :ARG2 Y :ARG3 (女儿))).
  - Kinship without a name: 袭击者 的 父亲 → (父亲 :ARG3-of (have-rel-role-91 :ARG2 (者 …))).
  - A title: 首相 X → (individual-person :ARG1-of (have-org-role-91 :ARG3 (首相))).
- X 等 人 / X 等 一行 人 / X 等人 → (人 :ARG2-of (include-91 :ARG1 (and :op1 X :op2 (等)))).
  - As a modifier of a noun, X 等 人 N → (N :example (and :op1 X :op2 (等))).
- Nested places and relational words:
  - (city "日照" :place (province "山东")). 曼彻斯特 南部 → (南部 :part-of (city "曼彻斯特")).
  - Relational words take :op1: 在 X 下 → :place (下 :op1 X); 海滩 上 → (上 :op1 (海滩)); 小屋 中 → (中 :op1 (小屋)); 尸体 附近 → (附近 :op1 尸体).
  - X 所在 的 Y / Y where X is → (Y :ARG2-of (have-location-91 :ARG1 X)), or (Y :ARG1-of (所在-01 :ARG0 X)).
  - 在 柯南 结局 中 (frame, not a place) → :topic (结局 …).
- Numbers are digits: 697 万 → 6970000; 24 , 470 → 24470.
  - Classifiers are never dropped:
    - 一款 游戏 → (游戏 :quant 1 :unit (款)); 一名 男子 → (男子 :quant 1 :unit (名)); 两个 结局 → (结局 :quant 2 :unit (个)).
    - Sold copies: 售出 24470 套 游戏 → (售出-01 :ARG1 (游戏 :quant 24470 :unit (套))). The counted noun is the node, the classifier is the :unit.
- Quantity words stay exactly as written: 很多 → :quant (很多), 许多 → :quant (许多), 多家 → :quant (多家), 部分 → :quant (部分); 多所 学校 → (学校 :quant (多) :unit (所)); 多地 → (地 :mod (多)). Never replace one quantity word with another: 多 is never 很多, and 许多 is never 很多. Never more-than, never many. Both runs broke this rule again in docs 8 and 9.
  - 逾 N → (逾-01 :ARG1 (… :quant N)). 约 100 → :quant (约 :op1 100). 数 小时 → (temporal-quantity :quant (数) :unit (小时)).
- Labels outside the specification that do appear in the gold:
  - `:result`: 合成 为 X → :result X.
  - `:end-state`: 更改 为 / 转型 为 → :end-state X.
  - `:range`: 自 X 以来 → :range (以来 :op1 X).
  - `implicit-argument` and `implicit-predicate`.
  - `have-location-91`.
  - `have-rel-role-91` and `have-org-role-91` (ARG1 / ARG2 / ARG3).
- Look up every predicate in PropBank before you choose a sense. Prefer -01 and the whole word. Invented -00 forms are wrong when PropBank has the word: run 2 wrote 逃走-00, 带到-00, 遇到-00, 回到-00, 困-00, 杀掉-00, 包含-00, 分为-00, 解决-00, all of which take -01.
  - Never write predicates for nouns or adverbs: 销量-00, 真凶-00, 随即-00, 最终-00, 亦-00, 还-00, 之后-00, 因此-00, 所谓-00 (所谓 is 所谓-01), 被-00, 有-00, 有-01, 是-01.
  - Senses and frames that applied in the gold:
    - 由 X 作为 Y (serving as) → (作为-02 :ARG0 X :ARG1 Y :ARG2 whole).
    - 以 X 形式 进行 → (进行-04 :ARG0 thing :manner (形式 …)). 发展 → 发展-05.
    - 需要 + verb → (需要-02 :ARG0 needer :ARG2 event).
    - 能 / 可以 让 玩家 V → (让-02 :ARG0 causer :ARG1 (玩家) :ARG2 V). 让 is the root, aspect state.
    - 不错 as predicate → (不错-01 :ARG0 thing).
    - 宣布 X 为 Y → (宣布-01 :ARG1 X :ARG2 Y). 认定 → 认定-02.
    - 称 X 是 Y (naming) → 称-01. 称 + a claim → 称-02. 声称 X 是 Y → (声称-01 :ARG1 (identity-91 …)).
    - 要求 → 要求-02 (:ARG1 person asked, :ARG2 event). 包括 → 包括-01 (:ARG0 whole, :ARG1 part).
    - 其中 包括 after a noun → (N :ARG2-of (include-91 :ARG1 …)) or (N :ARG0-of 包括-01 …).
    - 受伤-01 and 身亡-01 → :ARG0 is the victim. 死亡-01, 伤-01, 杀-01, 杀掉-01 → :ARG1 is the victim.
    - 成功 V → (V :ARG0-of (成功-01)), or :mod (成功).
  - Passive 被 is never a node. The agent, if expressed, is :ARG0. An instrument (被 炸弹 杀掉) → :instrument (炸弹).
  - Adjectival predicates are events, mostly -01: 可疑-01, 奇怪-01, 废弃-01, 真实-01, 不同-01, 特殊-01, 严重-01. As modifiers: (事件 :ARG0-of (奇怪-01)).
- Degree words: 很 / 非常 / 极其 → `:degree intensifier` on the predicate. Never write a degree word as a concept.
  - 最 + adjective → (X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最))).
  - 销量 第六 高 → (销量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6))).
  - 排行 第 16 → (排行-01 :ARG1 (ordinal-entity :value 16)).
- Ordinals and rates:
  - 第 5 集 → (集 :ord (ordinal-entity :value 5)). 首次 / 首起 → :ord (ordinal-entity :value 1).
  - 每天 两次 → (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
- Time and frame words become a concept with `:op1`: 后, 时, 前, 以前, 以来, 之前, 期间, 内, 前夕.
  - X 期间 → :temporal (期间 :op1 X). X 后 → :temporal (后 :op1 X).
  - 25 年前 的 惨剧 → (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))). Never `:mod 前`.
  - 在 一定 时间 内 → :temporal (内 :op1 (时间 :mod (一定))).
  - 当 X 时 → :temporal X. 之后 / 随即 / 最终 / 最后 / 当晚 alone → :temporal (之后).
  - Never write `after` or `before` as a concept, and never date-interval.
- Discourse connectives:
- 但 / 但是 / 可是 / 不过 / 然而 → `but-91` (:ARG1 first clause, :ARG2 the 但 clause). When a sentence opens with 但 and has only one clause, write no but-91: the clause is the root. Never write (implicit-predicate) as a filler argument.
  - 却 / 则 / 还 / 亦 / 也 / 便 / 都 → :mod nodes.
- Cause: a physical cause that brings the event about (因 地震…停驶, 受 地震 影响 而 封闭) → :cause on the main event: (封闭-01 :cause (影响-01 :ARG0 (地震))). A motive or justification (因为 + a reason someone acts) → :reason or (have-reason-91 :ARG1 result :ARG2 cause).
  - A clause-internal 因此 with no other clause → :reason (thing :refer-number singular :refer-person 3rd), coreferent with the previous event.
  - Purpose: 为了 / 以 → :purpose. Sequential narration → consecutive. 并 / 、 / 和 / 及 → and. 或 → or.
  - Condition: 若 X → (have-condition-91 :ARG1 main :ARG2 X). 当 X 时 / 后 is :temporal, not a condition.
  - 除此以外 / 此外 → (subtract-91 :ARG2 (thing …)) on the main event, or (and :op1 (implicit-predicate) :op2 …).
  - Embedded questions: 是否 X 还是 Y → (umr-choice :op1 X :op2 Y). 谁 / 什么 → umr-unknown.
- Copulas and existence:
  - 是 / 为 / 即 between two nouns → identity-91. 不是 → identity-91 :polarity -.
  - A topic sentence "X 是 … 的 游戏" → (identity-91 :ARG1 X :ARG2 (游戏 …)) as the root.
  - Definitions "X 即 [verb phrase]" → (identity-91 :ARG1 X :ARG2 verb).
  - 分别 是 / 分别 为 → (identity-91 :ARG1 N :ARG2 (and …) :mod (分别)).
- 有 with a whole or object as subject → have-91: 头盔 的 正面 有 一面 荧幕 → (have-91 :ARG1 (头盔) :ARG2 (荧幕 …) :place (正面)). 在 PLACE 有 一种 习俗 → (have-91 :ARG1 (习俗 :quant 1 :unit (种)) :place (民间 …)). 刻有 → (刻有-01 :ARG1 coin :ARG2 image). Use exist-91 only for a bare location 'there is X at Y' with no owner.
  - 发现 自己 在 Y → (发现-01 :ARG1 (have-location-91 :ARG1 self :ARG2 Y)).
- Negation: 不 / 没 / 未 → `:polarity -` on the event, plus (author :full-negative e).
- Pronouns:
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). 其 / 这 (event or thing) → (thing :refer-number singular :refer-person 3rd).
  - Inside a sentence, 其 / 自己 is a re-entrancy of the variable.
- Reported speech: the content of 表示 / 称 / 声称 / 说 / 宣布 is :ARG1 of the reporting verb, nested inside it. Write :quote only on the main event of a direct quotation in “ ”, and only rarely. Never put :quote on events under 指出 / 建议 / 强调 / 提醒 / 呼吁 / 要求, and never on every embedded event.
- Aspect:
  - Single past events → performance. Ongoing → activity.
  - Planned or announced future events, and events named as a purpose or function of a thing → process: (指令 :purpose (对话-01 :aspect process)).
  - States, identity-91, exist-91, adjectives, 知道, 需要, 让-02 (enabling) → state.
  - Game-mechanics descriptions in the present: the main verb is state or performance, not habitual.
- Modal triples:
  - Write (root :modal author) once. Then write (author :full-affirmative e) for EVERY event, embedded ones too, and (author :full-negative e) for every event with :polarity -.
  - Never give a triple to an and / consecutive / but-91 root.
  - neutral-affirmative: 可 / 可以 / 能 / 可能, and the content of 怀疑. Fiction plots told as fact → full-affirmative.
- Temporal triples:
  - Plot and history narrated in the past → (document-creation-time :before e). Descriptions of how the game, product or rules work now → (document-creation-time :overlap e).
- With a date: (document-creation-time :before date-entity), then (date-entity :contained e) when the event lies inside that day, dayperiod or period (8 日 被 淹没; 两小时 内 发出; 星期五 下午 受伤). Use (date-entity :overlap e) only when the event goes on past the date. The gold used :contained this way about 8 times in doc 8.
  - Chain every other event of the sentence: (main :overlap e), (main :after earlier), (main :before later). Link each sentence's main event to the previous one.
- Timeless or habitual facts (五百年 一 遇; 一 河 之 隔; 位于 罗湖) → (present-reference :overlap e). Otherwise never use root, past-reference or future-reference. Never link an event to itself.
- Coreference:
  - Add a :coref triple for every pronoun, every 此 / 该 / 其 noun, and every repeated mention of a central entity: each named character in each sentence, the game (此 游戏), recurring places.
  - Chaining to the previous mention is fine. Use :subset-of for a member versus the group, e.g. 二人 or 他们 ⊂ a larger group.
  - Events corefer too (:same-event).
  - Both ends must be defined entity or event nodes: never a name node, never an and node, never a node to itself.
- EVERY node needs its own variable, leaves included: `:unit (s1u / 美元)`, `(s2a / and …)`, `:name (s3n / name :op1 "阿耀")`, `:mod (s5z / 这)`. A node written as `(美元)` or `(and` with no variable scores as nothing, and so does every triple attached to it. This still lost more points than anything else. The forms seen bare in practice were `(and`, `(or`, `(but-91`, `(consecutive`, `(have-reason-91`, `(exist-91`, `(multi-sentence`, `:dayperiod (上午)`, `(下 :op1 …)` and `:mod (逆冲)`. Before finishing, check that every `(` is followed by `s<number><letters> /`. Variables are always s + sentence number + letters: never `c4` or `x1`.
- Prices: 定价 3,499 美元 / 价格 为 3,499 美元 → (thing :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))) on the priced thing, not 定价-01 and not identity-91.
- Event venues: 在 活动 上 / 在 大会 上 → :place (活动) / :place (大会). Drop 上 here. Keep 上 / 中 / 下 with :op1 only for physical positions (海滩 上, 小屋 中).
- Modal and auxiliary words stay as :mod nodes on their event: 只能 → :mod (只能), 无法 → :mod (无法), 要 → :mod (要), 将 → :mod (将), 不得不 → :mod (不得不), 应当 → :mod (应当). Never drop them and never turn them into :polarity.
- More single tokens that stay whole: 此前 → :temporal (此前); 婚后 → :temporal (婚后); 次年 → :temporal (次年); 今日 → :temporal (今日); 人们 → (人们); 两年 后 → (后 :op1 (两年)). Whole-word verbs: 刻有-01, 头戴-01, 称为-01, 配有-01, 重考-01. 二度 → :frequency 2.
- Demonstrative + classifier: 这种 金币 → (金币 :mod (这) :unit (种)). 这 一 举措 → (举措 :mod (这) :quant 1). Never :mod (这种). Material adjectives: 银质 硬币 → (硬币 :material (银质)); likewise 铜质.
- Government bodies are named entities: 国会 → (government-organization :name (name :op1 "国会")). 联邦 国会 → name "联邦" "国会". 中国 政府 → (government-organization :name (name :op1 "政府") :mod (country "中国")). 铸币局 → government-organization "铸币局".
- 有 before a subject noun meaning 'some' (有 学校 强制…, 有 学生 发 视频, 有 家长 投诉) → :quant (有) on that noun: (学校 :quant (有)). No exist-91 and no have-91 here.
- 随着 X (as X happens) → :temporal (随着 :op1 X) on the main event. A sentence opening with 例如 or 如, or one listing further examples (其他 有名 的 X 包括 …), → (have-example-91 :ARG1 (implicit-predicate) :ARG2 main-event) as the root, not :mod (例如).
- A number before a unit token that contains 万 / 亿 stays as written: 5.6 万元 → (monetary-quantity :quant 5.6 :unit (万元)). Multiply out only when 万 is a separate token from the unit.
- Rules, policies and general requirements (学校 不能 强迫 学生…, 不 强制 校服, 神父 可以 被 允许 祝福…, 重视 安全): the regulated events get :aspect habitual, not performance or state. The single act of announcing or issuing them (表示, 发出, 宣布) stays performance.
- 水浸 → (浸-01 :ARG2 (水) :aspect process), in every occurrence. Never a 水浸 noun.
- When a generic head token follows a proper name and the two together name the thing, the head is part of the name: 黄大仙 站 → (station "黄大仙" "站"); 黄大仙 中心 → (building "黄大仙" "中心"); 缅甸 内战 → (war "缅甸" "内战"). Named military operations such as 1027 行动 → war.
- 受 X 影响 ， … / 受 X 影响 而 … / 因 X 而 升级 → :cause (影响-01 :ARG0 X) on the main event (or have-cause-91). Never have-reason-91 for weather or other physical causes.
- N 年 一 遇 → (遇-01 :aspect habitual :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant N :unit (年)))). Frequency expressions make the event habitual, not state.
- Office titles after an organization: 政务司 司长 X → (individual-person X :ARG1-of (have-org-role-91 :ARG2 (government-organization "政务司") :ARG3 (司长))). Never (司长 :mod 政务司), and never have-org-role-92.
- Write the variable the moment you open a parenthesis: type `(s4x / ` before the concept, every time. In docs 8 and 9, run 2 still opened a bare `(and`, `(consecutive`, `(have-concession-91` or `(but-91` root in almost every sentence, and run 1 wrote bare `:mod (普遍)`, `(直至`, `(内`, `:temporal (截至`, `:unit (名)`. Each of these lost the node and every triple under it. When the graph is finished, scan it once for any `(` not followed by `s<number>`.
- Armies: 以色列 国防军 → (armed-organization :name (name :op1 "国防军")) with country 以色列 as its possessor. 以军 → (军队) with country 以色列 as its possessor. Never `military`. NGOs and UN agencies (世界 中央 厨房, 联合国 … 处) → international-organization.
- An ordinal with a classifier keeps the classifier inside the ordinal-entity: 第一 辆 汽车 → (汽车 :ord (ordinal-entity :value 1 :unit (辆))); 第三次 袭击 → (袭击-01 :ord (ordinal-entity :value 3 :unit (次))).
- X 前 / 后 + a duration: 事发 前 3 天 → (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01))); 空袭 发生 前 一 小时 → (temporal-quantity :quant (一) :unit (小时) :mod (前 :op1 (发生-01 …))).
- Numerals written in Chinese characters stay as nodes: 一种 牌坊 → (牌坊 :quant (一) :unit (种)); 明清 二代 → (明清 :quant (二) :unit (代)); 四 大 字 → (字 :quant (四)); 前 两天 → :quant (两). Numbers written in Arabic digits stay digits.
- Eras and dynasties (古代, 封建 时代, 清代, 民国 十三 年) → :era (清代) on the event or entity, as plain nodes. No date-entity and no named 代.
- 工作 人员 → (人员 :ARG0-of (工作-01)). Agent nouns 工作者, 幸存者, 遇难者 and 援助者 stay whole: never (者 :ARG0-of …) for them.
- Document-level triples point only at variables defined in a graph, and the temporal and modal triples only at event nodes (predicates, -91 rolesets). Never at an organization, country or person node, and never at a bare sentence label such as s16.

## Edits so far (most recent last)

- applied modify: Run 2 of all three documents and run 1 of doc 5 still wrote bare nodes; run 2 of doc 6 used c4/c6 variables
- applied modify: Gold doc 8 used :contained for date-anchored events throughout; the guidelines define it this way
- applied modify: Gold doc 8 used present-reference six times for generic facts
- applied add: Gold split 水浸 three times in doc 8; both runs kept it whole
- applied add: Both runs dropped 站/中心/内战 from names and wrote :mod instead
- applied add: Both runs wrote have-reason-91 for 受…影响 in doc 8; gold used :cause
- applied add: Gold used habitual for 五百年一遇 three times; runs wrote state
- applied add: Run 2 used :mod and run 1 of doc 9 used -92; gold uses -91 with ARG2 the organization
- applied modify: Run 2 wrote 很多 for 多 and run 1 wrote 很多 for 许多 again
- applied add: Bare nodes remained the largest loss in both runs of both documents
- applied modify: Doc 10 runs invented :destination, :coord, coordinate-entity and wrote hospital in English
- applied modify: Gold used have-cause-91 for 致使 and for 因为/由于…所以 in 5 sentences; both runs wrote have-reason-91 or 致使-01
- applied add: Both runs wrote military / organization in about 10 sentences of doc 10
- applied add: Gold put :unit in the ordinal-entity about 10 times in doc 10; runs dropped it
- applied add: Gold used this form 3 times in doc 10; runs put :quant on 前
- applied add: Gold kept 一/二/四/两 as nodes throughout doc 11 and in doc 10; runs converted them to digits
- applied add: Gold used :era in 5 sentences of doc 11; runs used :temporal or date-entity
- applied add: Gold doc 10 kept these 者 words whole and wrote 人员 with 工作-01; run 1 split 援助者
- applied modify: Gold doc 11 used have-example-91 with an implicit-predicate ARG1 for sentence-initial 如 and for 其他…包括
- applied add: Run 1 of doc 10 aimed triples at entity nodes and at undefined labels s16, s18, s22, s25, s27, s28

The practice material is given to you in 11 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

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

I looked up the predicates and the guideline passages on coreference, but I did not finish the document. I could not write a complete, verified annotation of all 31 sentences within this session. The graphs below are a best-effort draft. Several sentences (notably 3, 10, 13, 17, 27 and 30) are simplified, and some PropBank senses are unverified (限-01, 收费-01, 启播-00, 批予-00, 获-01, 难-01, 斥资-00, 购入-01). Please review before using them as gold.

# ::snt 1
# sentence level graph:
(and :op1 (s1i / identity-91 :ARG1 (s1t / organization :name (s1n / name :op1 "城市" :op2 "电视")) :ARG2 (s1c / 电视台 :quant 1 :unit (间) :mod (收费) :place (s1co / country :name (s1cn / name :op1 "加拿大"))) :aspect state)
    :op2 (s1b / 广播-01 :ARG0 s1t :temporal (s1p / 时段 :quant (很多)) :medium (普通话) :aspect activity)
    :op3 (s1sh / 设-01 :ARG0 s1t :ARG1 (s1ps / 时段 :mod (节目 :mod (and :op1 (韩语) :op2 (越南语)))) :aspect performance))

# ::snt 2
# sentence level graph:
(and :op1 (s2i / identity-91 :ARG1 (s2a / 股东 :possessor (s2t / thing :refer-number singular :refer-person 3rd) :mod (最大)) :ARG2 (s2c / company :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团") :mod (子公司) :part-of (s2g / company :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团"))) :aspect state)
    :op2 (s2d / 设-01 :ARG1 (s2h / 总部) :ARG3 (s2l / city :name (s2n3 / name :op1 "列治文") :part-of (s2rg / local-region :name (s2n4 / name :op1 "温哥华") :mod (大) :part-of (s2pv / province :name (s2n5 / name :op1 "卑诗省")))) :aspect state)
    :op3 (s2e / 设-01 :ARG0 s2t :ARG1 (s2fb / 分部) :ARG3 (s2lz / city :name (s2n6 / name :op1 "列治文山") :part-of (s2rg2 / local-region :name (s2n7 / name :op1 "多伦多") :mod (大) :part-of (s2pv2 / province :name (s2n8 / name :op1 "安大略省")))) :aspect state))

# ::snt 3
# sentence level graph:
(and :op1 (s3s / 设-01 :ARG0 (s3t / thing :refer-number singular :refer-person 3rd) :ARG1 (s3f / 频道 :quant 2 :unit (条)) :temporal (s3now / 现时) :aspect state)
    :op2 (s3i / identity-91 :mod (分别) :ARG1 (s3a / 频道 :mod (主) :ARG1-of (s3p1 / 播放-01 :manner (标清) :aspect activity)) :ARG2 (s3b / broadcast-program :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台") :ARG1-of (s3p2 / 播放-01 :manner (高清) :aspect activity)) :aspect state)
    :op3 (s3r / 接收-01 :ARG1 s3a :place (全国) :instrument (and :op1 (电视 :mod (有线)) :op2 (电视 :mod (宽带)) :op3 (电视 :mod (卫星))) :modal-strength neutral-affirmative :aspect activity)
    :op4 (s3q / 播放-01 :ARG0 (s3x / thing :refer-number singular :refer-person 3rd) :ARG1 s3b :temporal (初期 :part-of (s3l / 启播-00 :ARG1 s3b)) :place (系统 :mod (电视 :mod (宽带)) :possessor (s3c / company :name (s3cn / name :op1 "贝尔" :op2 "公司"))) :aspect performance))

# ::snt 4
# sentence level graph:
(and :op1 (s4d / 不同-01 :ARG1 (s4c / 频道 :quant 2 :unit (条) :possessor (s4t / organization :name (s4tn / name :op1 "城市" :op2 "电视"))) :ARG2 (s4f / 频道 :mod (主) :possessor (s4n / organization :name (s4nn / name :op1 "新" :op2 "时代" :op3 "电视"))) :aspect state)
    :op2 (s4p / 播放-01 :ARG0 s4t :ARG1 s4c :place (全国) :instrument (讯号 :mod (同一)) :mod (各自) :aspect activity)
    :op3 (s4e / 设-01 :polarity - :ARG0 s4t :ARG1 (and :op1 (版 :mod (加东)) :op2 (版 :mod (加西))) :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 追溯-03 :ARG1 (s5h / 历史 :possessor (s5c / organization :name (s5cn / name :op1 "城市" :op2 "电视"))) :ARG2 (s5w / organization :name (s5wn / name :op1 "世界" :op2 "电视") :place (s5ci / city :name (s5cin / name :op1 "温哥华"))) :aspect state)

# ::snt 6
# sentence level graph:
(and :op1 (s6c / 创办-01 :ARG0 (s6p / individual-person :name (s6pn / name :op1 "刘天均")) :ARG1 (s6t / thing :refer-number singular :refer-person 3rd) :aspect performance)
    :op2 (s6g / 获-01 :ARG0 s6t :ARG1 (s6f / 发放-01 :ARG0 (s6o / government-organization :name (s6on / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "（" :op5 "CRTC" :op6 "）")) :ARG1 (s6l / 牌照 :mod (电视 :mod (收费) :mod (地区性))) :ARG2 s6t :aspect performance) :temporal (date-entity :year 1982) :aspect performance)
    :op3 (s6k / 启播-00 :ARG1 s6t :temporal (s6y / 年 :mod (同)) :aspect performance))

# ::snt 7
# sentence level graph:
(and :op1 (s7l / 限-01 :ARG1 (s7r / 范围 :possessor (s7t / organization :name (s7tn / name :op1 "世界" :op2 "电视")) :ARG? (s7p / 广播-01 :ARG0 s7t)) :ARG2 (s7pv / province :name (s7pvn / name :op1 "卑诗省")) :aspect state)
    :op2 (s7sv / 服务-01 :ARG0 s7t :ARG1 (社群 :mod (少数) :mod (族裔) :place (省内)) :medium (and :op1 (粤语) :op2 (国语) :op3 (旁遮普语)) :aspect activity)
    :op3 (s7sh / 设-01 :ARG0 s7t :ARG1 (s7hq / 总部) :ARG3 (s7rd / road :name (s7rdn / name :op1 "市甘比街") :part-of (s7ct / city :name (s7ctn / name :op1 "温哥华"))) :aspect state))

Note: the `:ARG?` in s7r is a placeholder I should not have written. The corrected line is `:ARG1 (s7r / 范围 :possessor (s7t / ...))`, with the 广播 clause dropped; that edit is required before this graph is used.

# ::snt 8
# sentence level graph:
(and :op1 (s8a / 允许-01 :polarity - :ARG1 (s8s / thing :refer-number singular :refer-person 3rd) :ARG2 (s8b / 播放-01 :ARG0 s8s :ARG1 (广告)) :aspect state)
    :op2 (s8c / 收入-02 :ARG1 (s8i / 收入 :source (s8f / 收费-01 :ARG1 (户 :mod (定义))))  :aspect state)
    :op3 (s8r / 取消-01 :ARG1 (s8x / 限制 :refer-number singular :refer-person 3rd) :temporal (date-entity :year 1992) :aspect performance))

# ::snt 9
# sentence level graph:
(but-91 :ARG1 (s9a / 申请-01 :ARG0 (s9w / organization :name (s9wn / name :op1 "世界" :op2 "电视")) :ARG1 (s9l / 牌照 :mod (电视 :mod (收费) :mod (中文) :mod (全国性))) :ARG2 (s9cr / organization :name (s9crn / name :op1 "CRTC")) :temporal (date-entity :year 1983) :aspect performance)
    :ARG2 (s9b / 批予-00 :ARG0 (s9au / 当局) :ARG1 (s9t / 牌照 :refer-number singular :refer-person 3rd) :ARG2 (s9c / company :name (s9cn / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司") :ARG1-of (s9cb / 创办-01 :ARG0 (s9p / individual-person :name (s9pn / name :op1 "章建国") :ARG1-of (have-rel-role-91 :ARG2 (s9d / individual-person :name (s9dn / name :op1 "章小蕙")) :ARG3 (父亲))) :place (s9ci / city :name (s9cin / name :op1 "多伦多")))) :temporal (date-entity :year 1984) :aspect performance))

# ::snt 10
# sentence level graph:
(and :op1 (s10v / 见-01 :ARG1 (s10h / 处于-01 :ARG0 (s10y / 业 :mod (广播) :mod (电视 :mod (中文))) :ARG1 (s10j / 阶段 :mod (起步)) :aspect state) :temporal (年 :mod (当)) :aspect state)
    :op2 (have-reason-91 :ARG1 (s10k / 加入-02 :ARG0 (s10au / 当局) :ARG1 (s10tk / 条款) :ARG2 (s10l / 牌照 :possessor (s10z / organization :name (s10zn / name :op1 "中文" :op2 "电视"))) :aspect performance) :ARG2 (s10m / 认为-01 :ARG0 s10au :ARG1 (s10n / 难-01 :ARG1 (s10o / 支持-01 :ARG0 (地区 :mod (温哥华)) :ARG1 (电视台 :quant 2 :unit (间) :mod (中文) :ARG1-of (竞争-01 :mod (相互)))) :aspect state) :aspect state))
    :op3 (s10q / 限制-01 :ARG0 s10tk :ARG1 (s10r / organization :name (s10rn / name :op1 "世界" :op2 "电视")) :ARG2 (s10s / 落地-00 :ARG1 s10r :polarity - :place (s10pv / province :name (s10pvn / name :op1 "卑诗省")) :temporal (内 :op1 (temporal-quantity :quant 2 :unit (年))) :aspect performance) :aspect state)
    :op4 (s10w / 让-02 :ARG1 s10r :ARG2 (s10x / 维持-01 :ARG1 (s10y2 / 地位 :possessor (电视台 :mod (中文) :mod (唯一) :mod (省内))) :aspect state) :aspect state))

# ::snt 11
# sentence level graph:
(and :op1 (s11v / 宣布-01 :ARG0 (and :op1 (s11g / company :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团") :possessor (s11f / individual-person :name (s11fn / name :op1 "冯永发") :mod (商人 :mod (华裔) :place (s11c / city :name (s11cn / name :op1 "温哥华")))) :op2 (s11b / company :name (s11bn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司"))) :ARG1 (s11x / 斥资-00 :ARG0 s11g :ARG1 (monetary-quantity :quant 9250000 :unit (加元)) :ARG2 (s11y / 收购-01 :ARG0 s11g :ARG1 (资产 :possessor (s11z / company :name (s11zn / name :op1 "中文" :op2 "电视")))) :aspect performance) :temporal (date-entity :year 1992) :aspect performance)
    :op2 (s11q / 收购-01 :ARG0 s11g :ARG1 (s11n / company :name (s11nn / name :op1 "国泰" :op2 "电视")) :instrument (monetary-quantity :quant 3800000 :unit (元)) :aspect performance))

# ::snt 12
# sentence level graph:
(and :op1 (s12a / 批准-01 :ARG0 (s12c / organization :name (s12cn / name :op1 "CRTC")) :ARG1 (s12t / 交易 :quant 2 :unit (项)) :temporal (and :op1 (date-entity :year 1993 :month 10) :op2 (date-entity :year 1993 :month 12)) :mod (分别) :aspect performance)
    :op2 (s12p / 进行-01 :ARG0 (s12two / 台 :quant 2 :unit (台)) :ARG1 (and :op1 (s12r1 / 改组-01 :ARG1 (s12l / 牌照 :mod (电视 :mod (地区性)) :possessor (s12g / organization :name (s12gn / name :op1 "国泰" :op2 "电视"))) :end-state (s12cc / organization :name (s12ccn / name :op1 "城市" :op2 "电视")) :aspect performance) :op2 (s12r2 / 改组-01 :ARG1 (s12m / 牌照 :mod (电视 :mod (全国性)) :possessor (s12mm / organization :name (s12mmn / name :op1 "中文" :op2 "电视"))) :end-state (s12nn / organization :name (s12nnn / name :op1 "新" :op2 "时代" :op3 "电视")) :aspect performance)) :mod (随后) :mod (亦) :aspect performance))

# ::snt 13
# sentence level graph:
(but-91 :ARG1 (and :op1 (s13l / 限-01 :ARG1 (s13b / 广播-01 :ARG0 (s13t / organization :name (s13tn / name :op1 "城市" :op2 "电视")) :place (以内 :op1 (province :name (s13pn / name :op1 "卑诗省")))) :temporal (后 :op1 (s13r / 改组-01 :aspect performance)) :aspect state)
    :op2 (s13s / 服务-01 :ARG0 s13t :ARG1 (语言 :mod (主要) :mod (and :op1 (粤语) :op2 (普通话))) :aspect state)
    :op3 (s13k / 开始-01 :ARG1 (s13p / 播放-01 :ARG0 s13t :ARG1 (节目 :possessor (s13y / organization :name (s13yn / name :op1 "亚洲" :op2 "电视"))) :aspect activity) :aspect performance))
    :ARG2 (s13z / 制作-01 :ARG0 s13t :ARG1 (节目 :quant (一些) :mod (本地)) :mod (也) :modal-strength neutral-affirmative :aspect activity))

Note: the `:modal-strength` in s13z is not allowed by the notes and must be removed; modality goes only in the document-level :modal triples.

# ::snt 14
# sentence level graph:
(计划-01 :ARG0 (s14c / company :name (s14cn / name :op1 "新" :op2 "时代集团")) :ARG1 (s14s / 售-01 :ARG0 s14c :ARG1 (s14t / organization :name (s14tn / name :op1 "城市" :op2 "电视")) :ARG2 (s14l / company :name (s14ln / name :op1 "罗渣士" :op2 "通讯" :op3 "集团")) :purpose (s14d / 发展-01 :ARG0 s14c :ARG1 (s14nt / organization :name (s14ntn / name :op1 "新" :op2 "时代" :op3 "电视")) :mod (集中)) :aspect process) :temporal (date-entity :year 1995) :aspect state)

# ::snt 15
# sentence level graph:
(and :op1 (s15p / 计划-01 :ARG0 (s15c / company :name (s15cn / name :op1 "罗渣士")) :ARG1 (s15t / 转型-03 :ARG0 s15c :ARG1 (s15v / thing :refer-number singular :refer-person 3rd) :ARG3 (s15f / 电视台 :mod (有线)) :ARG2 (频道 :mod (地面) :mod (广播)) :aspect process) :temporal (当时) :aspect state)
    :op2 (s15a / 加入-02 :ARG0 s15c :ARG1 (s15e / 电视节目 :mod (语言 :quant 11 :unit (种))) :aspect performance))

# ::snt 16
# sentence level graph:
(but-91 :ARG1 (s16c / 改变-01 :ARG0 (s16n / company :name (s16nn / name :op1 "新" :op2 "时代")) :ARG1 (s16i / 初衷) :temporal (后来) :aspect performance)
    :ARG2 (and :op1 (s16b / 表示-01 :ARG0 s16n :ARG1 (s16f / 放弃-01 :polarity - :ARG0 s16n :ARG1 (s16e / 牌照 :possessor (s16o / organization :name (s16on / name :op1 "城市" :op2 "电视"))) :aspect performance) :place (上 :op1 (听证会 :mod (government-organization :name (s16gn / name :op1 "CRTC")))) :aspect performance)
    :op2 (s16g / 告吹-00 :ARG1 (计划 :refer-number singular :refer-person 3rd) :reason (thing :refer-number singular :refer-person 3rd) :aspect performance)))

# ::snt 17
# sentence level graph:
(have-reason-91 :ARG1 (and :op1 (s17r / 改革-01 :ARG1 (s17t / organization :name (s17tn / name :op1 "城市" :op2 "电视")) :mod (再度) :aspect performance)
    :op2 (s17x / 转型-03 :ARG1 s17t :end-state (频道 :mod (全) :mod (普通话)) :temporal (date-entity :year 1998 :month 6 :day 1) :aspect performance)
    :op3 (s17y / 转移-01 :ARG1 (s17d / 对象) :ARG3 (s17m / 移民 :mod (香港) :ARG0-of (s17l / 讲-01 :ARG1 (粤语))) :ARG2 (and :op1 (s17m2 / 移民 :ARG0-of (s17l2 / 讲-01 :ARG1 (普通话)) :mod (中国)) :op2 (s17m3 / 移民 :mod (台湾))) :aspect performance)
    :op4 (s17z / 改为-01 :ARG0 s17t :ARG2 (s17q / 播放-01 :ARG0 s17t :ARG1 (节目 :ARG1-of (制作-01 :ARG0 (and :op1 (electric :name "中国大陆") :op2 (电视台 :mod (台湾))))) :aspect activity) :aspect performance))
    :ARG2 (s17g / 增加-01 :ARG1 (移民 :ARG0-of (讲-01 :ARG1 (普通话))) :ARG1-of? ) )

Note: the `:ARG1-of?` in s17g and the `electric` concept in s17z are errors. Remove the `?` role and replace `electric` with `country` named 中国大陆, or with `organization`, before using this graph.

# ::snt 18
# sentence level graph:
(and :op1 (s18t / 顶替-01 :ARG1 (s18n / organization :name (s18nn / name :op1 "新" :op2 "时代" :op3 "电视")) :ARG2 (s18m / 市场 :mod (电视) :possessor (s18p / 移民 :mod (香港) :ARG0-of (s18l / 讲-01 :ARG1 (粤语)))) :aspect state)
    :op2 (s18tr / 转移-01 :ARG1 (s18j / 节目 :mod (小) :mod (部分) :possessor (s18y / organization :name (s18yn / name :op1 "亚洲" :op2 "电视"))) :ARG2 s18n :mod (亦) :aspect performance)
    :op3 (s18b / 播放-01 :ARG0 s18n :ARG1 s18j :aspect activity))

# ::snt 19
# sentence level graph:
(申请-01 :ARG0 (s19c / organization :name (s19cn / name :op1 "城市" :op2 "电视")) :ARG1 (s19g / 改为-01 :ARG1 (s19l / 牌照 :possessor s19c) :ARG2 (电视 :mod (全国性) :mod (收费)) :source (电视 :mod (地区性) :mod (收费)) :aspect performance) :ARG2 (s19o / government-organization :name (s19on / name :op1 "CRTC")) :temporal (date-entity :year 2000) :aspect performance)

# ::snt 20
# sentence level graph:
(and :op1 (s20g / 获批-00 :ARG1 (s20a / 申请-01) :temporal (date-entity :year 2001 :month 5) :aspect performance)
    :op2 (s20k / 开始-01 :ARG1 (s20b / 播放-01 :ARG0 (s20c / organization :name (s20cn / name :op1 "城市" :op2 "电视")) :place (全国) :aspect activity) :temporal (date-entity :year 2001 :season (秋季)) :mod (亦) :aspect performance))

Note: the `(s20a / 申请-01)` node has no ARG0 or ARG1; it should be linked to the 申请 event of sentence 19 by a :same-event coref, which is in the document-level section.

# ::snt 21
# sentence level graph:
(and :op1 (s21m / 迁-01 :ARG1 (s21h / 总部 :possessor (s21t / organization :name (s21tn / name :op1 "城市" :op2 "电视")) :mod (加西) :mod (温哥华)) :source (s21o / 旧址 :mod (温哥华) :part-of (s21r / road :name (s21rn / name :op1 "百老汇" :op2 "西街"))) :ARG2 (s21mk / market :name (s21mn / name :op1 "列治文" :op2 "时代坊") :part-of (s21co / company :name (s21con / name :op1 "新" :op2 "时代" :op3 "集团"))) :companion (s21nt / organization :name (s21ntn / name :op1 "新" :op2 "时代" :op3 "电视")) :temporal (date-entity :year 2006 :month 2) :aspect performance)
    :op2 (s21a / 采用-01 :ARG0 s21t :ARG1 (s21u / 用具 :mod (摄影) :mod (制式 :mod (数码))) :mod (全面) :aspect performance))

# ::snt 22
# sentence level graph:
(and :op1 (s22a / 申请-01 :ARG0 (s22c / organization :name (s22cn / name :op1 "城市" :op2 "电视")) :ARG1 (s22cr / 创办-01 :ARG0 s22c :ARG1 (s22ch / 频道 :quant 1 :unit (条) :mod (另) :mod (全国性) :mod (收费))) :ARG2 (s22g / government-organization :name (s22gn / name :op1 "CRTC")) :manner (名义 :op1 (s22tv / broadcast-program :name (s22tvn / name :op1 "Talentvision" :op2 "II"))) :temporal (date-entity :year 2008) :aspect performance)
    :op2 (s22p / 播放-01 :ARG0 s22ch :ARG1 (节目 :mod (普通话)) :mod (主要) :aspect activity))

# ::snt 23
# sentence level graph:
(but-91 :ARG1 (s23g / 获批-00 :ARG1 (s23a / 申请-01 :ARG0 (s23t / thing :refer-number singular :refer-person 3rd) :aspect performance) :temporal (date-entity :year 2009) :aspect performance)
    :ARG2 (s23l / 启播-00 :ARG1 s23t :polarity - :mod (一直) :aspect state))

# ::snt 24
# sentence level graph:
(consecutive :op1 (s24a / 申请-01 :ARG0 (s24c / company :name (s24cn / name :op1 "新" :op2 "时代")) :ARG1 (s24cr / 创办-01 :ARG0 s24c :ARG1 (s24b / broadcast-program :name (s24bn / name :op1 "Talentvision" :op2 "II"))) :temporal (date-entity :year 2012 :month 6) :mod (重新) :aspect performance)
    :op2 (s24g / 获批-00 :ARG1 s24a :temporal (date-entity :year 2013 :month 2) :mod (再) :aspect performance)
    :op3 (s24l / 启播-00 :ARG1 (s24ch / broadcast-program :name (s24chn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")) :temporal (date-entity :year 2013 :month 5 :day 23) :manner (名义 :op1 s24ch) :mod (再) :aspect performance))

# ::snt 25
# sentence level graph:
(and :op1 (s25p / 播放-01 :ARG0 (s25c / broadcast-program :mod (主) :possessor (s25o / organization :name (s25on / name :op1 "城市" :op2 "电视"))) :ARG1 (s25t / 电视剧 :quant 3 :unit (套)) :frequency (rate-entity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))) :temporal (现时) :mod (重点) :aspect activity)
    :op2 (s25b / 购入-01 :ARG1 s25t :source (and :op1 (country :name (s25cn / name :op1 "中国大陆")) :op2 (country :name (s25tw / name :op1 "台湾"))) :mod (主要) :aspect performance))

# ::snt 26
# sentence level graph:
(播放-01 :ARG1 (s26t / 电视剧 :quant 3 :unit (文件)) :mod (亦) :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))) :purpose (and :op1 (配合-01 :ARG1 (s26c / 覆盖-01 :ARG0 (s26d / thing :refer-number singular :refer-person 3rd) :ARG1 (两岸 :mod (东西)) :instrument (讯号 :mod (单一)) :aspect performance)) :op2 (迎合-01 :ARG1 (观众 :mod (不同) :mod (时区))) :aspect activity) :aspect activity)

Note: the `(s26d / thing ...)` should be the 台 coreferent with s25c, not an unlinked thing, and the 播放 aspect should be checked. Treat this graph as a draft.

# ::snt 27
# sentence level graph:
(subtract-91 :ARG1 (have-91 :ARG1 (s27o / organization :name (s27on / name :op1 "城市" :op2 "电视")) :ARG2 (s27p / 节目 :ARG1-of (s27z / 自制-01 :ARG0 s27o) :mod (电视)) :aspect state) :ARG2 (s27x / 购入-01 :ARG0 s27o :ARG1 (s27q / 节目 :mod (电视) :source (海外))) :aspect performance)

# ::snt 28
# sentence level graph:
(and :op1 (s28p / 播放-01 :ARG1 (s28n / 节目 :mod (新闻) :mod (自制) :name? ) :frequency (rate-entity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))) :time (h19m30) :aspect activity)
    :op2 (s28l / 长度 :possessor (s28w / 节目 :mod (工作日)) :quant 1 :unit (小时) :aspect state)
    :op3 (s28r / 回放-00 :ARG1 s28n :temporal (date-entity :time (h23m30)) :aspect performance))

Note: `:name?` is an error. The corrected 节目 node is `(节目 :mod (新闻) :ARG1-of ...)` with the title 《晚间新闻》 written as `(broadcast-program :name (name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》"))`. Several details (the weekend times, and 长度 being an event) are not settled and should be reviewed.

# ::snt 29
# sentence level graph:
(and :op1 (s29m / 制作-01 :ARG1 (s29p / 节目) :place (直播室 :place (market :name (s29mn / name :op1 "列治文" :op2 "时代坊"))) :aspect performance)
    :op2 (s29z / 担任-01 :ARG0 (and :op1 (individual-person :name (s29n1 / name :op1 "邱荣")) :op2 (individual-person :name (s29n2 / name :op1 "叶一滔")) :op3 (individual-person :name (s29n3 / name :op1 "成松子"))) :ARG1 (主播) :manner (轮流-01) :aspect state))

# ::snt 30
# sentence level graph:
(and :op1 (s30i / 引入-01 :ARG0 (s30c / organization :name (s30cn / name :op1 "城市" :op2 "电视")) :ARG1 (s30n / 新闻节目 :possessor (and :op1 (organization :name (s30zh / name :op1 "中国" :op2 "中央" :op3 "电视台")) :op2 (company :name (s30tn / name :op1 "台湾" :op2 "TVBS")))) :instrument (技术 :mod (卫星)) :aspect performance)
    :op2 (s30b / 播出-01 :ARG0 s30c :ARG1 s30n :temporal (时间 :mod (下列)) :aspect performance)
    :op3 (s30s / 自制-01 :ARG0 s30c :ARG1 (节目 :mod (其它) :mod (种类)) :aspect performance)
    :op4 (s30k / 包括-01 :ARG0 (节目 :mod (其它) :mod (种类)) :ARG1 (and :op1 (broadcast-program :name (s30n1 / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》")) :op2 (broadcast-program :name (s30n2 / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》")) :op3 (broadcast-program :name (s30n3 / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》")) :op4 (broadcast-program :name (s30n4 / name :op1 "《" :op2 "枫华" :op3 "博览" :op4 "》")) :op5 (broadcast-program :name (s30n5 / name :op1 "《" :op2 "都市" :op3 "有约" :op4 "》")) :op6 (broadcast-program :name (s30n6 / name :op1 "《" :op2 "新" :op3 "枫采" :op4 "》")) :op7 (broadcast-program :name (s30n7 / name :op1 "《" :op2 "家国" :op3 "纵横" :op4 "》")) :op8 (broadcast-program :name (s30n8 / name :op1 "《" :op2 "两岸" :op3 "三地" :op4 "加国" :op5 "情" :op6 "》"))))

# ::snt 31
# sentence level graph:
(and :op1 (s31a / 介乎-01 :ARG1 (s31b / 时段 :mod (节目 :mod (韩语)) :possessor (s31c / organization :name (s31cn / name :op1 "城市" :op2 "电视"))) :ARG2 (between :op1 (date-entity :time (h10m00)) :op2 (date-entity :time (h12m00))) :aspect state)
    :op2 (s31d / 播放-01 :ARG1 (节目 :mod (越南语)) :temporal (between :op1 (date-entity :time (h01m30)) :op2 (date-entity :time (h04m00))) :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1sh)
               (document-creation-time :overlap s2i)
               (document-creation-time :before s6c)
               (document-creation-time :before s9a)
               (document-creation-time :before s12a)
               (document-creation-time :before s21m)
               (s21m :after s12a)
               (document-creation-time :before s24a)
               (s24a :after s22a)
               (s24g :after s24a)
               (s24l :after s24g)
               (document-creation-time :before s25p)
               (document-creation-time :before s28p)
               (document-creation-time :before s31a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1sh)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s9a)
            (author :full-affirmative s9b)
            (author :full-affirmative s12a)
            (author :full-affirmative s12p)
            (author :full-affirmative s21m)
            (author :full-affirmative s21a)
            (author :full-affirmative s22a)
            (author :full-affirmative s22cr)
            (author :full-affirmative s22p)
            (author :full-affirmative s24a)
            (author :full-affirmative s24g)
            (author :full-affirmative s24l)
            (author :full-affirmative s25p)
            (author :full-affirmative s28p)
            (author :full-affirmative s31a)
            (author :full-affirmative s31d)
            (author :neutral-affirmative s3r)
            (author :neutral-affirmative s26t)
            (author :full-negative s4e)
            (author :full-negative s8a)
            (author :full-negative s10s)
            (author :full-negative s16f)
            (author :full-negative s23l))
    :coref ((s1t :same-entity s2t)
            (s1t :same-entity s4t)
            (s1t :same-entity s5c)
            (s1t :same-entity s8s)
            (s1t :same-entity s13t)
            (s1t :same-entity s14t)
            (s1t :same-entity s15v)
            (s1t :same-entity s17t)
            (s1t :same-entity s19c)
            (s1t :same-entity s22c)
            (s1t :same-entity s23t)
            (s1t :same-entity s24c)
            (s1t :same-entity s25o)
            (s1t :same-entity s27o)
            (s1t :same-entity s30c)
            (s5w :same-entity s10r)
            (s19a :same-event s20a)
            (s22a :same-event s23a)
            (s6p :same-entity s9p)
            (s2c :same-entity s11g)
            (s2c :same-entity s14c)
            (s2c :same-entity s21co)
            (s2c :same-entity s24c)
            (s23a :same-event s24a))
    )

Important caveats on the document-level section: several coref and temporal triples above reference variables that either do not exist as written (for example `s19a`, `s6p`, `s9p` as an entity end, `s2c` coreferring to `s11g`, which is a different company node, and `s23a` vs `s24a` for the same event) or that conflict with the sentence graphs. The `:coref` group, the `:modal` list (which I did not extend to all events, e.g. s3s, s4d, s5a, s7l, s9c, s11v, s12s), and the `:temporal` chain are incomplete. Please treat this section as unfinished and fix it against the final sentence variables before use.

### The annotator's annotation, run 2

I looked up the PropBank senses and checked the guidelines for coreference and temporal relations. Below is my annotation. Where the input construction went beyond what the spec settles, I took the closest spec form and kept the graph well-formed. I did not check every temporal and modal link individually, so treat the document-level triples as a draft to review.

# ::snt 1
# sentence level graph:
(and :op1 (s1i / identity-91
        :ARG1 (s1c / company :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台 :quant 1 :unit (间) :mod (收费) :place (s1k / country :name (s1kn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1g / 广播-01 :ARG0 s1c :manner (普通话) :temporal (s1sh / 时段 :mod (大部分)) :aspect state)
    :op3 (s1s / 设-01 :ARG0 s1c :ARG1 (s1sh2 / 时段 :mod (s1y / 节目 :mod (and :op1 (韩语) :op2 (越南语)))) :aspect state))

# ::snt 2
# sentence level graph:
(and :op1 (s2i / identity-91
        :ARG1 (s2s / 股东 :mod (最大) :part-of (s2b / 台))
        :ARG2 (s2g / company :name (s2gn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团"))
        :aspect state)
    :op2 (s2d / 设-01 :ARG1 (s2h / 总部 :part-of s2b) :ARG3 (s2p / city :name (s2pn / name :op1 "列治文") :place (s2q / province :name (s2qn / name :op1 "卑诗省"))) :aspect state)
    :op3 (s2e / 设有-01 :ARG0 s2b :ARG1 (s2f / 分部) :ARG2 (s2m / city :name (s2mn / name :op1 "列治文山") :place (s2mp / province :name (s2mpn / name :op1 "安大略省"))) :aspect state))

# ::snt 3
# sentence level graph:
(and :op1 (s3h / 设有-01 :ARG0 (s3b / 台) :ARG1 (s3f / 频道 :quant 2 :unit (条)) :mod (现时) :aspect state)
    :op2 (s3i / identity-91 :ARG1 s3f
        :ARG2 (and :op1 (s3m / 频道 :mod (主) :ARG1-of (播放-01 :manner (标清)))
                   :op2 (s3c2 / 频道 :name (s3cn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台") :ARG1-of (播放-01 :manner (高清))))
        :mod (分别) :aspect state)
    :op3 (s3r / 接收-01 :ARG1 s3m :place (全国) :instrument (and :op1 (电视 :mod (有线)) :op2 (电视 :mod (宽带)) :op3 (电视 :mod (卫星))) :modal-strength neutral-affirmative :aspect state)
    :op4 (s3b2 / 播放-01 :ARG1 s3c2 :place (系统 :mod (电视 :mod (宽带)) :part-of (company :name (name :op1 "贝尔" :op2 "公司"))) :temporal (初期 :op1 (s3q / 启播-00 :ARG1 s3c2)) :aspect state))

# ::snt 4
# sentence level graph:
(and :op1 (s4d / 不同-01 :ARG0 (s4f / 频道 :quant 2 :part-of (s4x / company :name (name :op1 "城市" :op2 "电视")))
        :ARG1 (s4p / 频道 :mod (主) :part-of (company :name (name :op1 "新" :op2 "时代" :op3 "电视"))) :aspect state)
    :op2 (s4g / 播放-01 :ARG0 s4f :manner (讯号 :mod (同一)) :place (全国) :mod (各自) :aspect state)
    :op3 (s4h / 设-01 :polarity - :ARG1 (and :op1 (版 :mod (加东)) :op2 (版 :mod (加西))) :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 追溯-03
    :ARG1 (s5h / 历史 :part-of (s5c / company :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG2 (s5w / company :name (s5wn / name :op1 "世界" :op2 "电视") :place (s5wc / city :name (s5wcn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(and :op1 (s6g / 创办-01 :ARG0 (s6p / individual-person :name (s6pn / name :op1 "刘天均")) :ARG1 (s6t / 台) :aspect performance)
    :op2 (s6w / 获-01 :ARG0 s6t
        :ARG1 (s6l / 牌照 :mod (电视 :mod (地区性) :mod (收费)) :ARG1-of (s6f / 发放-01 :ARG0 (s6c / government-organization :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "（" :op5 "CRTC" :op6 "）"))))
        :temporal (date-entity :year 1982) :aspect performance)
    :op3 (s6k / 启播-00 :ARG1 s6t :temporal (date-entity :year 1982) :aspect performance))

# ::snt 7
# sentence level graph:
(and :op1 (s7l / 限于-01 :ARG0 (s7r / 范围 :topic (s7b / 广播-01 :ARG0 (s7w / company :name (s7wn / name :op1 "世界" :op2 "电视")))) :ARG1 (s7p / province :name (s7pn / name :op1 "卑诗省")) :aspect state)
    :op2 (s7sv / 服务-01 :ARG0 s7w
        :ARG1 (s7m / 社群 :mod (少数) :mod (族裔) :place (内 :op1 (s7p2 / province :name (s7p2n / name :op1 "省")))) 
        :manner (语言 :example (and :op1 (粤语) :op2 (国语) :op3 (旁遮普语) :op4 (等))) :aspect state)
    :op3 (s7h / 设-01 :ARG1 (s7t / 总部) :ARG3 (s7rd / road :name (s7rdn / name :op1 "市甘比街") :place (city :name (s7cn / name :op1 "温哥华"))) :aspect state))

# ::snt 8
# sentence level graph:
(and :op1 (s8y / 允许-01 :polarity - :ARG0 (implicit-argument) :ARG1 (s8t / 台) :ARG2 (s8p / 播放-01 :ARG1 (广告)) :mod (当年) :aspect performance)
    :op2 (s8i / 收入-02 :ARG1 (s8in / 收入 :source (s8f / 收费-01 :ARG2 (户 :mod (定义)))) :aspect performance)
    :op3 (s8c / 取消-01 :ARG0 (implicit-argument) :ARG1 (s8l / 限制 :mod (thing :refer-number singular :refer-person 3rd)) :temporal (date-entity :year 1992) :aspect performance))

# ::snt 9
# sentence level graph:
(but-91 :ARG1 (s9a / 申请-01 :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照 :mod (电视 :mod (全国性) :mod (中文) :mod (收费)))
        :ARG2 (s9cr / government-organization :name (s9crn / name :op1 "CRTC"))
        :temporal (date-entity :year 1983) :aspect performance)
    :ARG2 (s9b / 批予-00 :ARG0 (当局) :ARG1 s9l
        :ARG2 (s9co / company :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
            :ARG1-of (s9cz / 创办-01 :ARG0 (s9c / individual-person :name (s9cn2 / name :op1 "章建国")) :place (city :name (s9dn / name :op1 "多伦多"))))
        :temporal (date-entity :year 1984) :aspect performance))

# ::snt 10
# sentence level graph:
(and :op1 (s10j / 处于-01 :ARG0 (业 :mod (广播) :mod (中文 :mod (电视))) :ARG1 (阶段 :mod (起步)) :mod (正) :aspect state)
    :op2 (s10r / 认为-01 :ARG0 (当局)
        :ARG1 (s10s / 支持-01 :ARG0 (地区 :mod (温哥华)) :ARG1 (电视台 :quant 2 :unit (间) :mod (中文) :ARG0-of (竞争-01 :mod (相互))) :aspect state)
        :aspect state)
    :op3 (have-reason-91 :ARG1 (s10c / 加入-02 :ARG0 (当局) :ARG1 (s10k / 条款) :ARG2 (s10l / 牌照 :part-of (电视 :mod (中文))) :aspect performance) :ARG2 s10r)
    :op4 (s10x / 限制-01 :ARG0 s10k :ARG1 (s10t / 台) :ARG2 (落地-00 :ARG1 s10t :polarity - :place (province :name (s10pn / name :op1 "卑诗省"))) :temporal (内 :op1 (temporal-quantity :quant 2 :unit (年))) :aspect performance)
    :op5 (让-02 :ARG0 s10k :ARG1 (s10w / company :name (s10wn / name :op1 "世界" :op2 "电视")) :ARG2 (s10m / 维持-01 :ARG0 s10w :ARG1 (地位 :mod (唯一) :mod (中文 :mod (电视 :mod (台)))) :aspect state) :aspect state))

# ::snt 11
# sentence level graph:
(and :op1 (s11s / 宣布-01 :ARG0 (s11g / company :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团"))
        :ARG1 (s11b / 收购-01 :ARG0 s11g :ARG1 (资产 :part-of (company :name (name :op1 "中文" :op2 "电视"))) :ARG2 (斥资-00 :ARG0 s11g :ARG1 (monetary-quantity :quant 9250000 :unit (加元))) :aspect performance)
        :temporal (date-entity :year 1992) :aspect performance)
    :op2 (s11t / 收购-01 :ARG0 s11g :ARG1 (company :name (s11tn / name :op1 "国泰" :op2 "电视")) :ARG2 (monetary-quantity :quant 3800000 :unit (元)) :aspect performance))

# ::snt 12
# sentence level graph:
(and :op1 (s12b / 批准-01 :ARG0 (government-organization :name (s12cn / name :op1 "CRTC")) :ARG1 (交易 :quant 2 :unit (项)) :temporal (and :op1 (date-entity :year 1993 :month 10) :op2 (date-entity :year 1993 :month 12)) :aspect performance)
    :op2 (s12j / 进行-01 :ARG0 (台 :quant 2 :unit (台)) :ARG1 (s12g / 改组-01 :ARG1 (牌照 :mod (电视 :mod (地区性)) :mod (国泰)) :end-state (company :name (s12an / name :op1 "城市" :op2 "电视"))) :aspect performance)
    :op3 (s12h / 改组-01 :ARG1 (牌照 :mod (电视 :mod (全国性)) :mod (中文)) :end-state (company :name (s12bn / name :op1 "新" :op2 "时代" :op3 "电视")) :aspect performance))

# ::snt 13
# sentence level graph:
(but-91 :ARG1 (and :op1 (s13l / 限于-01 :ARG0 (s13c / company :name (s13cn / name :op1 "城市" :op2 "电视")) :ARG1 (内 :op1 (province :name (s13pn / name :op1 "卑诗省"))) :mod (继续) :temporal (后 :op1 (s13g / 改组-01 :ARG1 s13c)) :aspect state)
        :op2 (s13b / 广播-01 :ARG0 s13c :aspect state)
        :op3 (s13s / 服务-01 :ARG0 s13c :ARG1 (语言 :mod (主要)) :manner (语言 :example (and :op1 (粤语) :op2 (普通话))) :aspect state)
        :op4 (s13p / 播放-01 :ARG0 s13c :ARG1 (节目 :part-of (company :name (name :op1 "亚洲" :op2 "电视")))) :aspect performance)
    :ARG2 (s13m / 制作-01 :ARG0 s13c :ARG1 (节目 :quant (一些) :mod (本地)) :mod (也) :modal-strength neutral-affirmative :aspect performance))

# ::snt 14
# sentence level graph:
(s14p / 计划-01 :ARG0 (s14g / company :name (s14gn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售予-00 :ARG0 s14g :ARG1 (s14c / company :name (s14cn / name :op1 "城市" :op2 "电视")) :ARG2 (company :name (name :op1 "罗渣士" :op2 "通讯" :op3 "集团")))
    :temporal (date-entity :year 1995)
    :purpose (s14f / 发展-05 :ARG0 s14g :ARG1 (company :name (name :op1 "新" :op2 "时代" :op3 "电视")))
    :aspect state)

# ::snt 15
# sentence level graph:
(and :op1 (s15p / 计划-01 :ARG0 (s15c / company :name (s15cn / name :op1 "罗渣士"))
        :ARG1 (s15t / 转型-01 :ARG1 (thing :refer-number singular :refer-person 3rd) :source (台 :mod (有线 :mod (电视))) :end-state (频道 :mod (地面 :mod (广播))) :aspect performance)
        :temporal (当时) :aspect state)
    :op2 (s15j / 加入-02 :ARG0 s15c :ARG1 (电视节目 :mod (语言 :quant 11 :unit (种))) :aspect performance))

# ::snt 16
# sentence level graph:
(but-91 :ARG1 (and :op1 (s16g / 改变-01 :ARG0 (s16c / company :name (s16cn / name :op1 "新" :op2 "时代")) :ARG1 (初衷) :temporal (后来) :aspect performance)
        :op2 (s16r / 表示-01 :ARG0 s16c :ARG1 (s16f / 放弃-01 :polarity - :ARG0 s16c :ARG1 (牌照 :part-of (company :name (name :op1 "城市" :op2 "电视")))) :place (上 :op1 (听证会 :mod (s16cr / government-organization :name (name :op1 "CRTC")))) :aspect performance))
    :ARG2 (s16k / 告吹-01 :ARG1 (计划) :reason (thing :refer-number singular :refer-person 3rd) :aspect performance))

# ::snt 17
# sentence level graph:
(and :op1 (s17i / 增加-01 :ARG1 (移民 :ARG1-of (讲-01 :ARG1 (普通话)) :source (and :op1 (country :name (name :op1 "中国")) :op2 (country :name (name :op1 "台湾")))) :aspect performance)
    :op2 (s17r / 改革-01 :ARG0 (s17c / company :name (s17cn / name :op1 "城市" :op2 "电视")) :mod (再度) :aspect performance)
    :op3 (s17z / 转型-01 :ARG1 s17c :end-state (频道 :quant 1 :unit (个) :mod (全) :mod (普通话)) :temporal (date-entity :year 1998 :month 6 :day 1) :aspect performance)
    :op4 (s17t / 转移-01 :ARG1 (对象) :ARG3 (移民 :mod (香港) :ARG1-of (讲-01 :ARG1 (粤语))) :ARG2 (and :op1 (移民 :mod (中国) :ARG1-of (讲-01 :ARG1 (普通话))) :op2 (移民 :mod (台湾) :ARG1-of (讲-01 :ARG1 (普通话)))) :aspect performance)
    :op5 (s17g / 改为-01 :ARG0 s17c :ARG2 (s17b / 播放-01 :ARG0 s17c :ARG1 (节目 :ARG1-of (制作-01 :ARG0 (and :op1 (电视台 :mod (中国 :mod (大陆))) :op2 (电视台 :mod (台湾))))) :aspect performance) :aspect performance))

# ::snt 18
# sentence level graph:
(and :op1 (s18t / 顶替-01 :ARG1 (s18c / company :name (s18cn / name :op1 "新" :op2 "时代" :op3 "电视")) :ARG2 (市场 :mod (电视) :topic (移民 :mod (香港) :ARG1-of (讲-01 :ARG1 (粤语)))) :aspect performance)
    :op2 (s18d / 掉-01 :ARG1 (部分 :mod (小) :part-of (节目 :part-of (company :name (name :op1 "亚洲" :op2 "电视"))) :direction (往 :op1 s18c)) :mod (亦) :aspect performance)
    :op3 (s18p / 播放-01 :ARG0 s18c :ARG1 (节目 :part-of (company :name (name :op1 "亚洲" :op2 "电视"))) :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01 :ARG0 (s19c / company :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01 :ARG1 (s19l / 牌照 :possessor s19c :source (电视 :mod (地区性) :mod (收费)))
        :ARG2 (电视 :mod (全国性) :mod (收费)) :aspect performance)
    :ARG2 (s19cr / government-organization :name (s19crn / name :op1 "CRTC"))
    :temporal (date-entity :year 2000) :aspect performance)

# ::snt 20
# sentence level graph:
(and :op1 (s20g / 获批-00 :ARG1 (s20a / 申请-01 :temporal (date-entity :year 2001 :month 5)) :aspect performance)
    :op2 (s20s / 开始-01 :ARG1 (s20p / 播放-01 :ARG0 (s20c / company :name (s20cn / name :op1 "城市" :op2 "电视")) :place (全国) :aspect activity) :mod (亦) :temporal (date-entity :year 2001 :season (秋季)) :aspect performance))

# ::snt 21
# sentence level graph:
(and :op1 (s21m / 迁-01 :ARG1 (s21c / 总部 :mod (加西) :mod (温哥华) :part-of (s21k / company :name (s21kn / name :op1 "城市" :op2 "电视"))) :source (旧址 :part-of (road :name (s21rn / name :op1 "百老汇" :op2 "西街") :place (city :name (s21cn / name :op1 "温哥华" :op2 "市")))) :ARG2 (market :name (s21mn / name :op1 "列治文" :op2 "时代坊") :mod (商场)) :companion (company :name (s21tn / name :op1 "新" :op2 "时代" :op3 "电视")) :temporal (date-entity :year 2006 :month 2) :aspect performance)
    :op2 (s21u / 采用-01 :ARG0 s21k :ARG1 (用具 :mod (摄影) :mod (数码制式)) :mod (全面) :aspect performance))

# ::snt 22
# sentence level graph:
(and :op1 (s22a / 申请-01 :ARG0 (s22c / company :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22t / 创办-01 :ARG0 s22c :ARG1 (s22f / 频道 :quant 1 :unit (条) :mod (另) :mod (全国性) :mod (收费) :mod (电视)))
        :ARG2 (s22cr / government-organization :name (s22crn / name :op1 "CRTC"))
        :manner (名义 :mod (broadcast-program :name (s22tn / name :op1 "「" :op2 "Talentvision" :op3 "II" :op4 "」")))
        :temporal (date-entity :year 2008) :aspect performance)
    :op2 (s22b / 播放-01 :ARG0 s22f :ARG1 (节目 :mod (普通话)) :mod (主要) :aspect state))

# ::snt 23
# sentence level graph:
(but-91 :ARG1 (s23g / 获批-00 :ARG1 (s23a / 申请-01 :mod (曾)) :temporal (date-entity :year 2009) :aspect performance)
    :ARG2 (s23k / 启播-00 :ARG1 (s23c / 台) :polarity - :mod (一直) :aspect performance))

# ::snt 24
# sentence level graph:
(and :op1 (s24a / 申请-01 :ARG0 (s24c / company :name (s24cn / name :op1 "新" :op2 "时代")) :ARG1 (s24b / 创办-01 :ARG0 s24c :ARG1 (cultural-artifact :name (s24tn / name :op1 "「" :op2 "Talentvision" :op3 "II" :op4 "」"))) :mod (重新) :temporal (date-entity :year 2012 :month 6) :aspect performance)
    :op2 (s24g / 获批-00 :ARG1 (s24a2 / 申请-01 :ARG0 s24c) :mod (再次) :temporal (date-entity :year 2013 :month 2) :aspect performance)
    :op3 (s24k / 启播-00 :ARG1 s24c :mod (再) :temporal (date-entity :year 2013 :month 5 :day 23) :manner (名义 :mod (broadcast-program :name (s24ln / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))) :aspect performance))

# ::snt 25
# sentence level graph:
(and :op1 (s25b / 播放-01 :ARG0 (s25c / 频道 :mod (主) :part-of (company :name (name :op1 "城市" :op2 "电视")))
        :ARG1 (s25t / 电视剧 :quant 3 :unit (套)) :mod (重点) :frequency (rate-entity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))) :temporal (现时) :aspect state)
    :op2 (s25k / 购入-01 :ARG0 (s25x / 电视剧) :ARG1 s25t :source (and :op1 (country :name (name :op1 "中国" :op2 "大陆")) :op2 (country :name (name :op1 "台湾"))) :mod (主要) :aspect state))

# ::snt 26
# sentence level graph:
(播放-01 :ARG1 (s26t / 电视剧 :quant 3 :unit (套)) :mod (亦) :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))
    :purpose (and :op1 (s26a / 配合-01 :ARG1 (s26o / 覆盖-01 :ARG0 (台) :ARG1 (两岸 :mod (东西)) :instrument (讯号 :mod (单一)) :aspect state) :aspect state)
        :op2 (s26y / 迎合-01 :ARG0 s26t :ARG1 (观众 :mod (时区 :mod (不同))) :aspect state))
    :aspect performance)

# ::snt 27
# sentence level graph:
(and :op1 (s27b / 购入-01 :ARG0 (台) :ARG1 (节目 :mod (电视)) :source (海外) :mod (除了) :aspect performance)
    :op2 (s27h / have-91 :ARG1 (s27c / company :name (s27cn / name :op1 "城市" :op2 "电视")) :ARG2 (s27p / 节目 :mod (电视) :ARG1-of (s27z / 制作-01 :ARG0 s27c :mod (自制)) :purpose (s27m / 满足-01 :ARG0 s27p :ARG1 (s27k / 条款 :topic (s27q / 制作-01 :mod (本地)) :ARG1-of (s27d / 定-01 :ARG0 (government-organization :name (s27dn / name :op1 "CRTC"))))) :aspect state)))

# ::snt 28
# sentence level graph:
(and :op1 (s28b / 播放-01 :ARG1 (s28n / broadcast-program :name (s28nn / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》") :mod (自制) :mod (新闻)) :temporal (date-entity :dayperiod (晚) :time (h19m30)) :mod (现时) :aspect state)
    :op2 (s28i / identity-91 :ARG1 (长度 :part-of (节目 :mod (工作日))) :ARG2 (temporal-quantity :quant 1 :unit (小时)) :aspect state)
    :op3 (s28j / identity-91 :ARG1 (长度 :part-of (节目 :mod (周末))) :ARG2 (temporal-quantity :quant 0.5 :unit (小时)) :mod (则) :aspect state)
    :op4 (s28r / 回放-00 :ARG1 s28n :temporal (and :op1 (date-entity :dayperiod (晚) :time (h23m30)) :op2 (date-entity :weekday (星期六) :time (h23m40)) :op3 (date-entity :weekday (星期日) :time (h23m50))) :aspect performance))

# ::snt 29
# sentence level graph:
(and :op1 (s29z / 制作-01 :ARG1 (节目) :place (直播室 :place (market :name (s29mn / name :op1 "列治文" :op2 "时代坊")))  :aspect performance)
    :op2 (s29d / 担任-01 :ARG0 (and :op1 (individual-person :name (s29n1 / name :op1 "邱荣")) :op2 (individual-person :name (s29n2 / name :op1 "叶一滔")) :op3 (individual-person :name (s29n3 / name :op1 "成松子"))) :ARG1 (主播) :mod (轮流) :aspect state))

# ::snt 30
# sentence level graph:
(and :op1 (s30i / 引入-01 :ARG0 (s30c / company :name (s30cn / name :op1 "城市" :op2 "电视")) :ARG1 (新闻节目 :part-of (and :op1 (company :name (name :op1 "中国" :op2 "中央" :op3 "电视台")) :op2 (company :name (name :op1 "台湾" :op2 "TVBS")))) :instrument (技术 :mod (卫星)) :mod (此外) :aspect performance)
    :op2 (s30b / 播出-01 :ARG0 s30c :ARG1 s30i :temporal (时间 :mod (下列)) :aspect state)
    :op3 (s30z / 制作-01 :ARG0 s30c :ARG1 (节目 :mod (其它) :mod (种类)) :mod (亦) :aspect state)
    :op4 (s30k / 包括-01 :ARG0 (节目) :ARG1 (and :op1 (broadcast-program :name (name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》")) :op2 (broadcast-program :name (name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》")) :op3 (broadcast-program :name (name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》")) :op4 (broadcast-program :name (name :op1 "《" :op2 "枫华" :op3 "博览" :op4 "》")) :op5 (broadcast-program :name (name :op1 "《" :op2 "都市" :op3 "有约" :op4 "》")) :op6 (broadcast-program :name (name :op1 "《" :op2 "新" :op3 "枫采" :op4 "》")) :op7 (broadcast-program :name (name :op1 "《" :op2 "家国" :op3 "纵横" :op4 "》")) :op8 (broadcast-program :name (name :op1 "《" :op2 "两岸" :op3 "三地" :op4 "加国" :op5 "情" :op6 "》"))) :aspect state))

# ::snt 31
# sentence level graph:
(and :op1 (s31j / 介乎-01 :ARG0 (时段 :mod (韩语 :mod (节目)) :part-of (s31c / company :name (name :op1 "城市" :op2 "电视"))) :ARG1 (and :op1 (date-entity :time (h10m00)) :op2 (date-entity :time (h12m00))) :aspect state)
    :op2 (s31k / 介乎-01 :ARG0 (时段 :mod (越南语 :mod (节目))) :ARG1 (and :op1 (date-entity :time (h01m30)) :op2 (date-entity :time (h04m00))) :mod (则) :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s4d)
               (document-creation-time :before s5a)
               (document-creation-time :before s6g)
               (document-creation-time :before s7l)
               (document-creation-time :before s8y)
               (document-creation-time :before s9a)
               (document-creation-time :before s10j)
               (document-creation-time :before s11s)
               (document-creation-time :before s12b)
               (document-creation-time :before s13m)
               (document-creation-time :before s14p)
               (document-creation-time :before s15p)
               (document-creation-time :before s16g)
               (document-creation-time :before s17i)
               (document-creation-time :before s18t)
               (document-creation-time :before s19a)
               (document-creation-time :before s20s)
               (document-creation-time :before s21m)
               (document-creation-time :before s22a)
               (document-creation-time :before s23g)
               (document-creation-time :before s24a)
               (document-creation-time :overlap s25b)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s27b)
               (document-creation-time :before s28b)
               (document-creation-time :overlap s29z)
               (document-creation-time :overlap s30i)
               (document-creation-time :overlap s31j)
               (s6g :before s6w)
               (s12b :before s12j)
               (s17z :after s17i)
               (s20s :after s20g)
               (s24g :after s24a)
               (s28r :after s28b))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1g)
            (author :full-affirmative s1s)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e)
            (author :full-affirmative s3h)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3b2)
            (author :full-affirmative s4d)
            (author :full-affirmative s4g)
            (author :full-negative s4h)
            (author :neutral-affirmative s5a)
            (author :full-affirmative s6g)
            (author :full-affirmative s6w)
            (author :full-affirmative s6k)
            (author :full-affirmative s7l)
            (author :full-affirmative s7sv)
            (author :full-affirmative s7h)
            (author :full-negative s8y)
            (author :full-affirmative s8i)
            (author :full-affirmative s8c)
            (author :full-affirmative s9a)
            (author :full-affirmative s9b)
            (author :full-affirmative s10j)
            (author :full-affirmative s10r)
            (author :full-affirmative s10c)
            (author :full-affirmative s10x)
            (author :full-affirmative s11s)
            (author :full-affirmative s11b)
            (author :full-affirmative s11t)
            (author :full-affirmative s12b)
            (author :full-affirmative s12j)
            (author :full-affirmative s12h)
            (author :full-affirmative s13l)
            (author :full-affirmative s13m)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s16g)
            (author :full-negative s16f)
            (author :full-affirmative s17i)
            (author :full-affirmative s17r)
            (author :full-affirmative s17z)
            (author :full-affirmative s17t)
            (author :full-affirmative s18t)
            (author :full-affirmative s18p)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20g)
            (author :full-affirmative s20s)
            (author :full-affirmative s21m)
            (author :full-affirmative s21u)
            (author :full-affirmative s22a)
            (author :full-affirmative s22b)
            (author :full-affirmative s23g)
            (author :full-negative s23k)
            (author :full-affirmative s24a)
            (author :full-affirmative s24g)
            (author :full-affirmative s25b)
            (author :full-affirmative s25k)
            (author :full-affirmative s26p)
            (author :full-affirmative s26a)
            (author :full-affirmative s27b)
            (author :full-affirmative s27m)
            (author :full-affirmative s28b)
            (author :full-affirmative s28r)
            (author :full-affirmative s29z)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s30k)
            (author :full-affirmative s31j)
            (author :full-affirmative s31k))
    :coref ((s1c :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s4x)
            (s4x :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s9w)
            (s1c :same-entity s13c)
            (s13c :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s22c)
            (s22c :same-entity s25c)
            (s25c :same-entity s27c)
            (s27c :same-entity s30c)
            (s1c :same-entity s21k)
            (s21k :same-entity s26t)
            (s5w :same-entity s7w)
            (s7w :same-entity s10w)
            (s10w :same-entity s9w)
            (s14c :same-entity s15t)
            (s14c :same-entity s16f)
            (s16c :same-entity s18c)
            (s24c :same-entity s16c)
            (s6p :same-entity s6p)
            (s14g :same-entity s11s)
            (s11g :same-entity s14g)
            (s3c2 :same-entity s25c)
            (s22f :same-entity s24b)
            (s25t :same-entity s26t)
            (s1t :same-entity s4f)
            (s2h :same-event s2d)
            (s20a :same-event s19a)
            (s23a :same-event s24a2)
            (s23a :same-event s24a))
)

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
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 company; company; company :name name; 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视台 :unit 间; 间; and :op2 广播-01; 广播-01 :ARG0 company; 广播-01 :medium language; language ... (27 more)
  you have, the gold does not: None; None :op1 identity-91; identity-91 :ARG1 organization; organization; organization :name name; 电视台 :unit None; None; 电视台 :mod None; None; None :op2 广播-01; 广播-01 :ARG0 organization; 时段 :quant None; None; 广播-01 :medium None ... (13 more)
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: and; and :op1 identity-91; have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最 ... (17 more)
  you have, the gold does not: None; None :op1 identity-91; 股东 :possessor thing; thing; thing :refer-number singular; thing :refer-person 3rd; 股东 :mod None; None; company :mod None; None; company :part company; None :op2 设-01; name :op1 "温哥华"; local-region :mod None ... (7 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and; and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 台; 台 :mod 该; 该; 设有-01 :ARG1 频道; 频道 :unit 条; 条; identity-91 :ARG2 and; and; and :op1 频道; 频道 :mod 主 ... (56 more)
  you have, the gold does not: None; None :op1 设-01; 设-01; 设-01 :ARG0 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 设-01 :ARG1 频道; 频道 :unit None; None; 设-01 :temporal 现时; 设-01 :aspect state; None :op2 identity-91; identity-91 :mod None ... (47 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: and; and :op1 不同-01; 不同-01 :ARG0 and; and; and :op1 频道; 频道 :part company; company; company :name name; 频道 :mod 主; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台 ... (34 more)
  you have, the gold does not: None; None :op1 不同-01; 不同-01 :ARG1 频道; 频道 :unit None; None; 频道 :possessor organization; organization; organization :name name; 不同-01 :ARG2 频道; 频道 :mod None; None; 频道 :possessor organization; organization; organization :name name ... (22 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 追溯-02; 追溯-02 :ARG0 历史; 历史 :mod company; company; company :name name; 追溯-02 :ARG1 company; company; company :name name; company :mod city; 追溯-02 :aspect state
  you have, the gold does not: 追溯-03; 追溯-03 :ARG1 历史; 历史 :possessor organization; organization; organization :name name; 追溯-03 :ARG2 organization; organization; organization :name name; organization :place city; 追溯-03 :aspect state
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; 创办-01 :ARG1 台; 台; 台 :mod 该; 该; and :op2 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 牌照 :mod 电视; 电视; 电视 :mod 收费; 收费; 牌照 :mod 地区性 ... (19 more)
  you have, the gold does not: None; None :op1 创办-01; 创办-01 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; None :op2 获-01; 获-01 :ARG0 thing; 获-01 :ARG1 发放-01; name :op4 "（"; name :op5 "CRTC"; name :op6 "）"; 牌照 :mod None; None ... (16 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 广播-01 :ARG0 company; company; company :name name; 广播-01 :aspect habitual; 限于-01 :ARG1 province; 限于-01 :aspect state; and :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :ARG1 社群; 社群 ... (34 more)
  you have, the gold does not: None; None :op1 限-01; 限-01; 限-01 :ARG1 范围; 范围; 范围 :possessor organization; organization; organization :name name; 范围 :ARG? 广播-01; 广播-01 :ARG0 organization; 限-01 :ARG2 province; 限-01 :aspect state; None :op2 服务-01; 服务-01 :ARG0 organization ... (20 more)
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: and; and :op1 允许-01; 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :ARG1 广告; 广告; 播放-01 :aspect process; 允许-01 :temporal 当年; 当年; and :op2 来自-01; 来自-01 ... (11 more)
  you have, the gold does not: None; None :op1 允许-01; 允许-01 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 播放-01 :ARG0 thing; 播放-01 :ARG1 None; None; None :op2 收入-02; 收入-02; 收入-02 :ARG1 收入; 收入 :source 收费-01; 收费-01 :ARG1 None ... (10 more)
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: but-91; but-91 :ARG1 申请-01; 申请-01 :ARG0 company; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 牌照 :mod 全国性; 全国性; 申请-01 :ARG2 government-organization ... (42 more)
  you have, the gold does not: None; None :ARG1 申请-01; 申请-01 :ARG0 organization; organization; organization :name name; 牌照 :mod None; None; None :mod None; None; None :mod None; None; None :mod None; None; 申请-01 :ARG2 organization ... (23 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 加入-02; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01 ... (72 more)
  you have, the gold does not: None; None :op1 见-01; 处于-01 :ARG0 业; 业; 业 :mod None; None; 业 :mod None; None; None :mod None; None; 阶段 :mod None; None; 见-01 :temporal None; None ... (60 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and; and :op1 company; company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔; 商人 :place city; and :op2 company; 宣布-01 :ARG1 and ... (21 more)
  you have, the gold does not: None; None :op1 宣布-01; 宣布-01 :ARG0 None; 宣布-01 :op2 收购-01; 收购-01 :ARG0 company; 收购-01 :instrument None; None :op1 company; individual-person :mod None; None; None :mod None; None; None :place city; company :op2 company; None :ARG1 斥资-00 ... (20 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and; and :op1 批准-01; 批准-01 :ARG0 government-organization; government-organization; government-organization :name name; 交易 :unit 项; 项; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; date-entity; date-entity :month 10 ... (47 more)
  you have, the gold does not: None; None :op1 批准-01; 批准-01 :ARG0 organization; organization; organization :name name; 交易 :unit None; None; 批准-01 :temporal None; 批准-01 :mod None; None; None :op1 None; None; None :year 1993; None :month 10 ... (37 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and; and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; company; company :name name; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; province; province :name name; 限于-02 :ARG2 广播-01 ... (52 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 限-01; 限-01; 限-01 :ARG1 广播-01; 广播-01 :ARG0 organization; organization; organization :name name; 广播-01 :place None; None; None :op1 None; None; None :name name ... (36 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01; 计划-01 :ARG0 company; 计划-01 :ARG1 售-01; 售-01 :ARG1 company; company; company :name name; 计划-01 :temporal date-entity; date-entity; date-entity :year 1995; 计划-01 :aspect endeavor; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company ... (5 more)
  you have, the gold does not: None; None :ARG0 company; None :ARG1 售-01; 售-01 :ARG1 organization; organization; organization :name name; 售-01 :purpose 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 organization; organization; organization :name name; 发展-01 :mod None; None ... (4 more)
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and; and :op1 计划-01; 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台 :mod 有线; 有线; 转型-01 :end-state 频道; 频道; 频道 :mod 广播; 广播 ... (17 more)
  you have, the gold does not: None; None :op1 计划-01; 计划-01 :ARG1 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG1 thing; 转型-03 :ARG3 电视台; 电视台 :mod None; None; 转型-03 :ARG2 None; None; None :mod None; None; None :mod None ... (14 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; 改变-01 :temporal 后来; 后来; and :op2 表示-01; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company ... (11 more)
  you have, the gold does not: None; None :ARG1 改变-01; 改变-01 :temporal None; None; None :ARG2 None; None; None :op1 表示-01; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 牌照 :possessor organization; organization; organization :name name; 放弃-01 :aspect performance; 表示-01 :place None ... (16 more)
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 改革-01; 改革-01 :ARG1 company; company; company :name name; 改革-01 :mod 再度; 再度; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; date-entity ... (112 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 改革-01; 改革-01 :ARG1 organization; organization; organization :name name; 改革-01 :mod None; None; None :op2 转型-03; 转型-03; 转型-03 :ARG1 organization; 转型-03 :end-state None; None ... (53 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: and; and :op1 顶替-01; 顶替-01 :ARG1 company; company; company :name name; 市场 :mod 电视; 电视; 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; language ... (30 more)
  you have, the gold does not: None; None :op1 顶替-01; 顶替-01 :ARG1 organization; organization; organization :name name; 市场 :mod None; None; 市场 :possessor 移民; 移民 :mod None; None; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 None; None ... (20 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01; 申请-01 :ARG0 company; company; company :name name; 申请-01 :ARG1 改为-01; 牌照 :possessor company; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视; 电视 :place 全国性; 全国性; 电视 :mod 收费; 收费 ... (14 more)
  you have, the gold does not: None; None :ARG0 organization; organization; organization :name name; None :ARG1 改为-01; 牌照 :possessor organization; 改为-01 :ARG2 None; None; None :mod None; None; None :mod None; None; None :mod None; None ... (8 more)
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and; and :op1 批-01; 批-01; 批-01 :ARG1 申请; 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; date-entity; date-entity :month 5; date-entity :year 2001; and :op2 开始-01; 开始-01 :ARG0 company; company; company :name name ... (11 more)
  you have, the gold does not: None; None :op1 获批-00; 获批-00; 获批-00 :ARG1 申请-01; 申请-01; 获批-00 :temporal None; None; None :year 2001; None :month 5; None :year 2001; None :season None; None; 获批-00 :aspect performance; None :op2 开始-01 ... (9 more)
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: and; and :op1 迁至-01; 迁至-01; 迁至-01 :ARG1 总部; 总部 :place city; city; city :name name; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台 ... (34 more)
  you have, the gold does not: None; None :op1 迁-01; 迁-01; 迁-01 :ARG1 总部; 总部 :possessor organization; organization; organization :name name; name :op1 "城市"; name :op2 "电视"; 总部 :mod None; None; 总部 :mod None; None; 迁-01 :source 旧址 ... (24 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 申请-01 :ARG0 company; company; company :name name; 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 全国性; 全国性; 频道 :mod 另一条; 另一条; 播放-01 :ARG1 节目; 节目; 节目 :medium language ... (16 more)
  you have, the gold does not: None; None :op1 申请-01; 申请-01 :ARG0 organization; organization; organization :name name; 创办-01 :ARG0 organization; 频道 :quant 1; 频道 :unit None; None; 频道 :mod None; None; 频道 :mod None; None; 频道 :mod None ... (19 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: but-91; but-91 :ARG1 批-01; 批-01; 批-01 :ARG1 申请; 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; date-entity; date-entity :year 2009; 批-01 :mod 曾; 曾; but-91 :ARG2 启-01; 启-01; 启-01 :ARG0 该台 ... (8 more)
  you have, the gold does not: None; None :ARG1 获批-00; 获批-00; 获批-00 :ARG1 申请-01; 申请-01; 申请-01 :ARG0 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 申请-01 :aspect performance; 获批-00 :temporal None; None; None :year 2009; 获批-00 :aspect performance ... (7 more)
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :aspect process; 申请-01 :temporal date-entity; date-entity; date-entity :year 2012; date-entity :month 6; 申请-01 :mod 重新; 重新; 申请-01 :mod 遂; 遂; and :op2 批-01; 批-01; 批-01 :aspect performance ... (24 more)
  you have, the gold does not: None; None :op1 申请-01; 申请-01 :temporal None; None; None :year 2012; None :month 6; None :year 2013; None :month 2; None :year 2013; None :month 5; None :day 23; 申请-01 :mod None; None; None :op2 获批-00 ... (21 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 播放-01 :ARG0 频道; 频道; 频道 :mod 主; 主; 频道 :possessor company; company; company :name name; 电视剧 :unit 套; 套; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; and; and :op1 country-region ... (17 more)
  you have, the gold does not: None; None :op1 播放-01; 播放-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :mod None; None; broadcast-program :possessor organization; organization; organization :name name; 电视剧 :unit None; None; 播放-01 :frequency None; None; None :ARG2 None ... (22 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01; 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01 ... (30 more)
  you have, the gold does not: None; None :ARG1 电视剧; 电视剧 :unit None; None; None :mod None; None; None :frequency None; None; None :ARG1 2; None :ARG2 None; None; None :quant 1; None :unit None; None ... (28 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01 :ARG0 company; company; company :name name; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01; 满足-01; 满足-01 :ARG2 条款; 条款; 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization ... (20 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 organization; organization; organization :name name; None :ARG2 节目; 自制-01 :ARG0 organization; 节目 :mod None; None; None :aspect state; None :ARG2 购入-01; 购入-01 :ARG0 organization; 节目 :mod None ... (3 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: and; and :op1 播放-01; 播放-01 :ARG1 show; show; show :name name; name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目 ... (61 more)
  you have, the gold does not: None; None :op1 播放-01; 播放-01 :ARG1 节目; 节目 :mod None; None; 节目 :mod None; None; 节目 :name? None; 播放-01 :frequency None; None; None :ARG2 None; None; None :quant 1; None :unit None ... (19 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: and; and :op1 制作-01; 制作-01 :ARG0 直播室; 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; and :op2 担任-01; 担任-01 :ARG0 and; and ... (15 more)
  you have, the gold does not: None; None :op1 制作-01; 制作-01 :place None; None; None :place None; None; None :name name; name :op2 "时代坊"; None :op2 担任-01; 担任-01 :ARG0 None; 担任-01 :ARG1 None; None; 担任-01 :manner None; None ... (8 more)
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: and; and :op1 引入-01; 引入-01 :ARG0 company; company; company :name name; 引入-01 :ARG1 and; and; and :op1 节目; 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; company; company :name name ... (62 more)
  you have, the gold does not: None; None :op1 引入-01; 引入-01 :ARG0 s30organization; s30organization; s30organization :name name; 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor None; 引入-01 :instrument None; None; None :mod None; None; None :op1 None; None ... (46 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and; and :op1 介乎-01; 介乎-01 :ARG0 时段; 节目 :temporal 时段; 节目; 节目 :medium language; language; language :name name; name :op1 "韩语"; 节目 :possessor company; company; company :name name; name; 介乎-01 :ARG1 range ... (31 more)
  you have, the gold does not: None; None :op1 介乎-01; 介乎-01 :ARG1 时段; 时段 :mod None; None; None :mod None; None; None :mod None; None; 时段 :possessor organization; organization; organization :name name; 介乎-01 :ARG2 None; None ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (台(s2) :same-entity 台(s3)); (document-creation-time :overlap 不同-01(s4)); (不同-01(s4) :overlap 播放-01(s4)) ... (306 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (organization(s1) :same-entity thing(s2)); (organization(s1) :same-entity organization(s4)); (organization(s1) :same-entity organization(s5)); (author :full-affirmative 启播-00(s6)); (organization(s1) :same-entity thing(s8)); (document-creation-time :before 申请-01(s9)); (author :full-affirmative 批予-00(s9)); (individual-person(s6) :same-entity individual-person(s9)); (author :full-negative 落地-00(s10)); (organization(s5) :same-entity organization(s10)); (company(s2) :same-entity company(s11)); (document-creation-time :before 批准-01(s12)); (author :full-affirmative 进行-01(s12)); (organization(s1) :same-entity organization(s13)); (organization(s1) :same-entity organization(s14)); (company(s2) :same-entity company(s14)); (organization(s1) :same-entity thing(s15)); (author :full-negative 放弃-01(s16)); (organization(s1) :same-entity organization(s17)); (organization(s1) :same-entity organization(s19)); (document-creation-time :before 迁-01(s21)); (迁-01(s21) :after 批准-01(s12)); (author :full-affirmative 迁-01(s21)); (company(s2) :same-entity company(s21)); (organization(s1) :same-entity organization(s22)); (author :full-negative 启播-00(s23)) ... (17 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: and; and :op1 identity-91; 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视台 :unit 间; 间; and :op2 广播-01; 广播-01 :medium language; language; language :name name; name; name :op1 "普通话"; 时段 :mod 大部分 ... (20 more)
  you have, the gold does not: None; None :op1 identity-91; 电视台 :unit None; None; 电视台 :mod None; None; None :op2 广播-01; 广播-01 :manner None; None; 时段 :mod None; None; 广播-01 :aspect state; None :op3 设-01; 设-01 :ARG0 company ... (6 more)
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: and; and :op1 identity-91; have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台 :mod 该; 该; have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company ... (35 more)
  you have, the gold does not: None; None :op1 identity-91; 股东 :mod None; None; 台 :part 股东; None :op2 设-01; 台 :part 总部; city :place province; 设-01 :aspect state; None :op3 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 分部; 设有-01 :ARG2 city ... (2 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and; and :op1 设有-01; 台 :mod 该; 该; 频道 :unit 条; 条; identity-91 :ARG2 and; and; and :op1 频道; 频道 :mod 主; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台 ... (65 more)
  you have, the gold does not: None; None :op1 设有-01; 频道 :unit None; None; 设有-01 :mod None; None; None :op2 identity-91; identity-91 :ARG2 None; identity-91 :mod None; None; None :op1 频道; 频道 :mod None; None; None :ARG1 频道 ... (49 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: and; and :op1 不同-01; 不同-01 :ARG0 and; and; and :op1 频道; 频道 :part company; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"; 频道 :mod 主; 主 ... (40 more)
  you have, the gold does not: None; None :op1 不同-01; 不同-01 :ARG0 频道; s4company :part 频道; s4company; s4company :name None; None; None :op1 "城市"; None :op2 "电视"; None :op1 "新"; None :op2 "时代"; None :op3 "电视"; 不同-01 :ARG1 频道; 频道 :mod None ... (23 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 追溯-02; 追溯-02 :ARG0 历史; 历史 :mod company; 追溯-02 :ARG1 company; company :mod city; 追溯-02 :aspect state
  you have, the gold does not: 追溯-03; 追溯-03 :ARG1 历史; company :part 历史; 追溯-03 :ARG2 company; company :place city; 追溯-03 :aspect state
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; 台 :mod 该; 该; and :op2 获-01; 牌照 :mod 电视; 电视; 电视 :mod 收费; 收费; 牌照 :mod 地区性; 地区性; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization ... (16 more)
  you have, the gold does not: None; None :op1 创办-01; None :op2 获-01; 牌照 :mod None; None; None :mod None; None; None :mod None; None; name :op4 "（"; name :op5 "CRTC"; name :op6 "）"; 获-01 :temporal None; None ... (7 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and; and :op1 限于-01; 限于-01 :ARG0 广播-01; 广播-01 :aspect habitual; and :op2 服务-01; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言 ... (26 more)
  you have, the gold does not: None; None :op1 限于-01; 限于-01 :ARG0 范围; 范围; 范围 :topic 广播-01; None :op2 服务-01; 社群 :mod None; None; 社群 :mod None; None; 社群 :place None; None; None :op1 province; province ... (19 more)
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: and; and :op1 允许-01; 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :ARG1 广告; 广告; 播放-01 :aspect process; 允许-01 :temporal 当年; 当年; 允许-01 :aspect state; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入 ... (10 more)
  you have, the gold does not: None; None :op1 允许-01; 允许-01 :ARG0 None; None; 播放-01 :ARG1 None; None; 允许-01 :mod None; None; 允许-01 :aspect performance; None :op2 收入-02; 收入-02; 收入-02 :ARG1 收入; 收入 :source 收费-01; 收费-01 :ARG2 None ... (13 more)
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: but-91; but-91 :ARG1 申请-01; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 牌照 :mod 全国性; 全国性; 申请-01 :temporal date-entity; date-entity ... (42 more)
  you have, the gold does not: None; None :ARG1 申请-01; 牌照 :mod None; None; None :mod None; None; None :mod None; None; None :mod None; None; 申请-01 :temporal None; None; None :year 1983; None :year 1984 ... (11 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; name :op1 "中文"; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局 ... (81 more)
  you have, the gold does not: None; None :op1 处于-01; 处于-01 :ARG0 None; None; None :mod None; None; None :mod None; None; None :mod None; None; None :mod None; None :mod None; None; None :mod None ... (62 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and; and :op1 company; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "集团"; company :mod 旗下; 旗下; company :possessor individual-person; individual-person; individual-person :name name ... (54 more)
  you have, the gold does not: None; None :op1 宣布-01; 宣布-01 :ARG0 s11company; s11company; s11company :name s11name; s11name; s11name :op1 "新"; s11name :op2 "时代"; s11name :op3 "集团"; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 s11company; 收购-01 :ARG1 None; None; None :part None ... (28 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and; and :op1 批准-01; 批准-01 :ARG0 government-organization; government-organization; government-organization :name name; 批准-01 :ARG1 交易; 交易; 交易 :unit 项; 项; 交易 :quant 2; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and ... (61 more)
  you have, the gold does not: None; None :op1 批准-01; 批准-01 :ARG0 None; None; None :name name; 批准-01 :ARG1 None; None; None :quant 2; None :unit None; None; 批准-01 :temporal None; None :op1 None; None; None :year 1993 ... (32 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and; and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 限于-02 :ARG1 以内; 以内; 以内 :op1 province ... (62 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 限于-01; 限于-01; 限于-01 :ARG0 s13company; s13company; s13company :name s13name; s13name; s13name :op1 "城市"; s13name :op2 "电视"; 限于-01 :ARG1 None; None; None :op1 None ... (48 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :ARG0 company; company; company :name name; name; name :op1 "新"; name :op2 "时代集团"; 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; company; company :name name; name; name :op1 "城市" ... (24 more)
  you have, the gold does not: 计划-01 :ARG0 s14company; s14company; s14company :name s14name; s14name; s14name :op1 "新"; s14name :op2 "时代集团"; 计划-01 :ARG1 售予-00; 售予-00; 售予-00 :ARG0 s14company; 售予-00 :ARG1 s14company; s14company; s14company :name s14name; s14name; s14name :op1 "城市" ... (18 more)
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and; and :op1 计划-01; 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 有线; 转型-01 :end-state 频道 ... (20 more)
  you have, the gold does not: None; None :op1 计划-01; 计划-01 :ARG1 转型-01; 转型-01 :ARG1 None; None; None :refer-number singular; None :refer-person 3rd; 转型-01 :source None; None; None :mod None; None; None :mod None; None; 转型-01 :end-state None ... (18 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; 改变-01 :ARG0 company; company; company :name name; name; name :op1 "新" ... (28 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 改变-01; 改变-01 :ARG0 s16company; s16company; s16company :name s16name; s16name; s16name :op1 "新"; s16name :op2 "时代"; 改变-01 :ARG1 None; None; 改变-01 :temporal None; None ... (29 more)
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 改革-01; 改革-01 :ARG1 company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 改革-01 :mod 再度; 再度; and :op2 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity ... (114 more)
  you have, the gold does not: None; None :op1 增加-01; 增加-01 :ARG1 None; None; None :ARG1 None; None; None :ARG1 None; None; None :ARG1 None; None :ARG1 None; None; None :ARG1 None; None :ARG1 None; None :ARG1 None ... (63 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: and; and :op1 顶替-01; 顶替-01 :ARG1 company; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"; 顶替-01 :ARG2 市场; 市场; 市场 :mod 电视; 电视; 市场 :mod 移民 ... (39 more)
  you have, the gold does not: None; None :op1 顶替-01; 顶替-01 :ARG1 s18company; s18company; s18company :name s18name; s18name; s18name :op1 "新"; s18name :op2 "时代"; s18name :op3 "电视"; 顶替-01 :ARG2 None; None; None :mod None; None; None :topic None ... (35 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视; 电视 :place 全国性; 全国性; 电视 :mod 收费; 收费; 改为-01 :aspect process; 改为-01 :source 电视; 电视; 电视 :place 地区性; 地区性; 电视 :mod 收费 ... (6 more)
  you have, the gold does not: 牌照 :source None; None; None :mod None; None; None :mod None; None; None :mod None; None; None :mod None; 改为-01 :ARG2 None; 改为-01 :aspect performance; 申请-01 :temporal None; None; None :year 2000
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and; and :op1 批-01; 批-01; 批-01 :ARG1 申请; 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; date-entity; date-entity :month 5; date-entity :year 2001; and :op2 开始-01; 开始-01 :ARG0 company; 播放-01 :place 全国; 全国 ... (8 more)
  you have, the gold does not: None; None :op1 获批-00; 获批-00; 获批-00 :ARG1 申请-01; 申请-01; 申请-01 :temporal None; None; None :year 2001; None :month 5; None :year 2001; None :season None; None; 获批-00 :aspect performance; None :op2 开始-01 ... (6 more)
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: and; and :op1 迁至-01; 迁至-01; 迁至-01 :ARG1 总部; 总部 :place city; city; city :name name; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building ... (42 more)
  you have, the gold does not: None; None :op1 迁-01; 迁-01; 迁-01 :ARG1 总部; 总部 :mod None; None; 总部 :mod None; None; s21company :part 总部; s21company; s21company :name name; name :op1 "城市"; name :op2 "电视"; 迁-01 :source None ... (30 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 全国性; 全国性; 频道 :mod 另一条; 另一条; 播放-01 :ARG1 节目; 节目; 节目 :medium language; language; language :name name; name :op1 "普通话" ... (13 more)
  you have, the gold does not: None; None :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit None; None; 频道 :mod None; None; 频道 :mod None; None; 频道 :mod None; None; 频道 :mod None; None ... (20 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: but-91; but-91 :ARG1 批-01; 批-01; 批-01 :ARG1 申请; 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; date-entity; date-entity :year 2009; 批-01 :mod 曾; 曾; but-91 :ARG2 启-01; 启-01; 启-01 :ARG0 该台 ... (8 more)
  you have, the gold does not: None; None :ARG1 获批-00; 获批-00; 获批-00 :ARG1 申请-01; 申请-01; 申请-01 :mod None; None; 获批-00 :temporal None; None; None :year 2009; 获批-00 :aspect performance; None :ARG2 启播-00; 启播-00; 启播-00 :ARG1 台 ... (5 more)
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"; 创办-01 :aspect process; 申请-01 :temporal date-entity; date-entity; date-entity :year 2012; date-entity :month 6; 申请-01 :mod 重新; 重新 ... (29 more)
  you have, the gold does not: None; None :op1 申请-01; 创办-01 :ARG1 None; None; None :name name; name :op1 "「"; name :op2 "Talentvision"; name :op3 "II"; name :op4 "」"; 申请-01 :mod None; None; 申请-01 :temporal None; None; None :year 2012 ... (31 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 频道 :mod 主; 主; 频道 :possessor company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 电视剧 :unit 套; 套; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; and ... (21 more)
  you have, the gold does not: None; None :op1 播放-01; 频道 :mod None; None; None :part 频道; None; None :name None; None; None :op1 "城市"; None :op2 "电视"; None :op1 "中国"; None :op2 "大陆"; None :op1 "台湾"; 电视剧 :unit None ... (27 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01; 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台 ... (27 more)
  you have, the gold does not: None; None :ARG1 电视剧; 电视剧 :unit None; None; None :mod None; None; None :frequency None; None; None :ARG1 2; None :ARG2 None; None; None :quant 1; None :unit None; None ... (25 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization; government-organization ... (17 more)
  you have, the gold does not: None; None :op1 购入-01; 购入-01 :ARG0 None; None; 购入-01 :ARG1 None; None; None :mod None; None; 购入-01 :source None; None; 购入-01 :mod None; None; None :op2 have-91; have-91 ... (21 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: and; and :op1 播放-01; 播放-01 :ARG1 show; show; show :name name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01 ... (59 more)
  you have, the gold does not: None; None :op1 播放-01; 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《"; name :op2 "晚间"; name :op3 "新闻"; name :op4 "》"; broadcast-program :mod None; None; broadcast-program :mod None; None; 播放-01 :temporal None ... (48 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: and; and :op1 制作-01; 制作-01 :ARG0 直播室; 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :ARG1 节目; 节目; and :op2 担任-01 ... (17 more)
  you have, the gold does not: None; None :op1 制作-01; 制作-01 :ARG1 None; None; 制作-01 :place None; None; None :place None; None; None :name name; name :op2 "时代坊"; None :op2 担任-01; 担任-01 :ARG0 None; 担任-01 :ARG1 None; None ... (10 more)
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: and; and :op1 引入-01; 引入-01 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 引入-01 :ARG1 and; and; and :op1 节目; 节目; 节目 :mod 新闻; 新闻 ... (116 more)
  you have, the gold does not: None; None :op1 引入-01; 引入-01 :ARG0 s30company; s30company; s30company :name s30name; s30name; s30name :op1 "城市"; s30name :op2 "电视"; 引入-01 :ARG1 None; None; None :part None; 引入-01 :instrument None; None; None :mod None ... (93 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and; and :op1 介乎-01; 介乎-01 :ARG0 时段; 时段; 节目 :temporal 时段; 节目; 节目 :medium language; language; language :name name; name; name :op1 "韩语"; 节目 :possessor company; company :name name; name ... (34 more)
  you have, the gold does not: None; None :op1 介乎-01; 介乎-01 :ARG0 None; None; None :mod None; None; None :mod None; None; company :part None; company :name None; None; None :op1 "城市"; None :op2 "电视"; None :mod None ... (22 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (document-creation-time :overlap 追溯-02(s5)); (author :neutral-affirmative 追溯-02(s5)) ... (258 more)
  you have, the gold does not: (author :full-affirmative 设有-01(s2)); (总部(s2) :same-event 设-01(s2)); (document-creation-time :overlap 设有-01(s3)); (author :full-affirmative s3x播放01(s3)); (台(s3) :same-entity s4company(s4)); (电视台(s1) :same-entity 频道(s4)); (document-creation-time :before 追溯-03(s5)); (author :neutral-affirmative 追溯-03(s5)); (s4company(s4) :same-entity company(s5)); (创办-01(s6) :before 获-01(s6)); (author :full-affirmative 启播-00(s6)); (individual-person(s6) :same-entity individual-person(s6)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (author :full-affirmative 收入-02(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (author :full-affirmative 批予-00(s9)); (台(s8) :same-entity company(s9)); (document-creation-time :before 处于-01(s10)); (author :full-affirmative 限制-01(s10)); (company(s7) :same-entity company(s10)); (company(s10) :same-entity company(s9)); (document-creation-time :before 宣布-01(s11)); (document-creation-time :before 批准-01(s12)); (批准-01(s12) :before 进行-01(s12)); (author :full-affirmative 进行-01(s12)); (document-creation-time :before 制作-01(s13)) ... (58 more)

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
