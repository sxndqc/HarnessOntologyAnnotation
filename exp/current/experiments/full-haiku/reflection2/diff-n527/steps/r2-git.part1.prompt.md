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
    - 因此 between two clauses → (have-reason-91 :ARG1 result :ARG2 cause).
  - Write each graph once and finish it. Never write drafts, comments, `?` marks on roles (`:ARG1-of?`, `:name?`, `:location?`), placeholders or `...`.
  - Never write `:modal-strength` inside a graph. Run 2 did it on every event again. Modality goes only in the document-level :modal triples.
  - Never reuse a variable from an earlier sentence (run 2 wrote s21g in sentence 22). Make a new node in each sentence and link it by :coref.
  - Never invent relations. Seen and wrong: `:location`, `:poss`, `:domain`, `:ability`, `:week`, `:ref`, `:time-after`, `:same-event-as`, `:mod-also`, `:quote-of`, `:quant-group`. Use :place for locations and :possessor for possessors.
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
  - 很多 / 大量 / 不少 / 大部分 → :quant (很多). Never more-than or many.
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
  - 但 / 但是 / 可是 / 不过 / 然而 → `but-91` (:ARG1 first clause, :ARG2 the 但 clause). A sentence opening with 但 / 可是 → (but-91 :ARG1 …) or (but-91 :ARG2 …).
  - 却 / 则 / 还 / 亦 / 也 / 便 / 都 → :mod nodes.
  - Cause: 因 / 因为 / 所以 → (have-reason-91 :ARG1 result :ARG2 cause), or :reason on the main event (never :cause).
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
  - Thetic 有 → exist-91 (:ARG1 location or whole, :ARG2 theme): 此 游戏 有 两个 结局 → (exist-91 :ARG1 游戏 :ARG2 结局). Possessive 有 → have-91.
  - 发现 自己 在 Y → (发现-01 :ARG1 (have-location-91 :ARG1 self :ARG2 Y)).
- Negation: 不 / 没 / 未 → `:polarity -` on the event, plus (author :full-negative e).
- Pronouns:
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). 其 / 这 (event or thing) → (thing :refer-number singular :refer-person 3rd).
  - Inside a sentence, 其 / 自己 is a re-entrancy of the variable.
- Reported speech: the content of 表示 / 称 / 声称 / 说 / 宣布 is :ARG1 of the reporting verb, nested inside it. In news documents, events inside the content also carry `:quote <reporting event>`.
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
  - With a date: (document-creation-time :before date-entity) and (date-entity :overlap e). Never :contained for events inside dates.
  - Chain every other event of the sentence: (main :overlap e), (main :after earlier), (main :before later). Link each sentence's main event to the previous one.
  - Never use root, past-reference, present-reference or future-reference. Never link an event to itself.
- Coreference:
  - Add a :coref triple for every pronoun, every 此 / 该 / 其 noun, and every repeated mention of a central entity: each named character in each sentence, the game (此 游戏), recurring places.
  - Chaining to the previous mention is fine. Use :subset-of for a member versus the group, e.g. 二人 or 他们 ⊂ a larger group.
  - Events corefer too (:same-event).
  - Both ends must be defined entity or event nodes: never a name node, never an and node, never a node to itself.

The practice material is given to you in 11 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0008)

The document, one sentence per line: the sentence number, a tab, its words.

1	3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 1853 年 2 月 21 日 获得 授权 ， 于 1854 至 1889 年 间 生产 的 一种 金币 。
2	硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草 组成 的 花环 。
3	1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 分币 。
4	两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。
5	部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。
6	朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 是 别具一格 。
7	金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。
8	虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷入 动荡 后 ， 3 美元 金币 基本上 在 东部 的 商品 交易 中 难得 一见 ， 并且 此后 再也 没有 出现 过 大范围 流通 。
9	3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。
10	这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1870-S 版 ， 确认 存在 的 仅有 一枚 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币 :quant 3 :unit (美元)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1h / have-org-role-92
                    :ARG2 (s1m / 铸币局 :place (s1u / country :name (s1un / name :op1 "美国")))
                    :ARG3 (s1r / 雕刻师 :mod (s1x / 首席))))
            :aspect performance))
    :ARG2 (s1k / 金币 :quant 1 :unit (种)
        :ARG1-of (s1g / 生产-01
            :ARG1 s1c
            :temporal (s1j / 间 :op1 (s1bt / between :op1 (s1e1 / date-entity :year 1854) :op2 (s1e2 / date-entity :year 1889)))
            :aspect activity)
        :ARG1-of (s1a / 获得-01
            :ARG1 (s1b2 / 授权-01 :ARG1 s1c :aspect performance)
            :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(and
    :op1 (s2k / 刻-01
        :ARG1 (s2h / 头像
            :mod (s2g / 女神
                :mod (自由)
                :ARG0-of (s2d / 戴-01
                    :ARG1 (s2t / 头饰
                        :mod (s2gp / 公主
                            :mod (s2y / 原住民
                                :mod (美洲))))
                    :aspect state)))
        :ARG2 (s2f / 正面 :part-of (s2c / 硬币))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2z / 中间 :part-of (s2b / 背面 :part-of s2c))
        :ARG2 (and :op1 (面值) :op2 (年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2w / 周围 :op1 s2c)
        :ARG2 (s2hw / 花环
            :ARG1-of (s2zu / 组成-01
                :ARG1 (and :op1 (玉米) :op2 (小麦) :op3 (棉花) :op4 (烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / 国会 :mod (联邦))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币 :mod (银质) :quant 3 :unit (美分))
        :aspect performance)
    :temporal (s3dt / date-entity :year 1851)
    :purpose (s3n / 需要-02
        :polarity -
        :ARG0 (s3p / 人 :refer-number plural)
        :ARG2 (s3u / 使用-01
            :ARG0 s3p
            :ARG1 (s3q / 分币 :mod (铜质)
                :ARG0-of (s3bd / 不得人心-01 :degree intensifier :aspect state))
            :aspect performance)
        :temporal (时 :op1 (s3b / 购买-01
                :ARG0 s3p
                :ARG1 (s3e / 邮票 :quant 3 :unit (美分))
                :aspect performance)
            :mod (今后))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4i / 发行-01
                :ARG1 (s4c / 金币 :quant 3 :unit (美元))
                :aspect performance)
            :aspect performance))
    :temporal (后 :op1 (temporal-quantity :quant 2 :unit (年)))
    :mod (又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (来源 :quant (部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币 :mod (这种))
        :ARG2 (thing :refer-number singular :refer-person 3rd
            :purpose (s5f / 方便-01
                :ARG1 (s5p / 人 :refer-number plural)
                :ARG2 (s5b / 购买-01
                    :ARG0 s5p
                    :ARG1 (邮票 :quant (很多))
                    :aspect process)
                :aspect process))
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6t / 想-04
    :ARG0 (s6p / individual-person :name (s6n / name :op1 "朗埃克"))
    :ARG1 (additive
        :op1 (s6c / 采用-01
            :ARG0 s6p
            :ARG1 (坯饼 :ARG1-of (s6b / 薄-01 :aspect state))
            :aspect performance)
        :op2 (s6j / 别具一格-01
            :ARG0 (图案 :ARG1-of (s6g / 设计-01 :ARG0 s6p :aspect performance))
            :mod (也)
            :aspect state))
    :purpose (s6e / 确保-01
        :ARG0 s6p
        :ARG1 (s6q / 区别-01
            :ARG0 (and :op1 (新币) :op2 (s6k / 金币 :quant 2.5 :unit (美元)))
            :mod (显著)
            :aspect state)
        :aspect process)
    :temporal (时 :op1 (s6d / 设计-01 :ARG0 s6p :ARG1 s6k :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7c / 金币 :quant (s7x / 超过-01 :ARG1 100000 :aspect state) :unit (枚))
        :temporal (年 :ord (ordinal-entity :value 1)
            :temporal (后 :op1 (s7p / 投产-01 :ARG1 s7c :aspect performance)))
        :mod (就)
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (程度 :mod (流通) :part-of s7c)
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s8a / 接受-01
            :polarity -
            :ARG0 (s8r / 地区 :quant (部分) :mod (西岸)
                :part-of (s8co / country :name (s8con / name :op1 "美国")))
            :ARG1 (纸币)
            :aspect state)
        :op2 (s8u / 使用-01
            :ARG0 s8r
            :ARG1 (and :op1 (金币) :op2 (银币))
            :aspect performance))
    :ARG2 (and
        :op1 (s8x / 截然不同-01
            :ARG0 (情况 :mod (东部))
            :temporal (后 :op1 (s8f / 陷入-01
                :ARG0 (经济)
                :ARG1 (动荡)
                :reason (s8b / 爆发-01 :ARG1 (内战) :aspect performance)
                :aspect performance))
            :aspect state)
        :op2 (s8h / 难得-01
            :ARG0 (s8g / 金币 :quant 3 :unit (美元))
            :mod (基本上)
            :place (中 :op1 (交易 :mod (商品) :place (东部)))
            :aspect state)
        :op3 (s8y / 出现-01
            :polarity -
            :ARG1 (s8l / 流通-01 :ARG0 (范围 :mod (大)) :aspect performance)
            :temporal (此后)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(and
    :op1 (s9p / 停产-01
        :ARG0 (s9c / 金币 :quant 3 :unit (美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9a / 授权-01
            :ARG1 (s9i / 发行-01 :ARG1 s9c :aspect performance)
            :aspect performance)
        :temporal (后 :op1 s9d)
        :aspect performance))

# ::snt 10
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s10e / 存在-01
            :ARG0 (s10c / 硬币 :mod (这种))
            :ARG1 (s10v / 版本 :quant (多种) :mod (年份))
            :aspect state)
        :op2 (s10s / 少-01
            :ARG1 (s10y / 铸造量 :part-of (版本 :quant (很多) :part-of s10v))
            :mod (都)
            :degree intensifier
            :aspect state))
    :ARG2 (and
        :op1 (s10i / identity-91
            :ARG1 (品种 :ARG0-of (s10r / 罕见-01
                :ARG1-of (have-degree-91 :ARG3 (最))
                :aspect state))
            :ARG2 (版 :mod (s10m / 1870-S)
                :ARG1-of (s10d / 打造-01
                    :ARG0 (铸币局 :place (city :name (name :op1 "旧金山")))
                    :temporal (s10d1 / date-entity :year 1870)
                    :aspect performance))
            :aspect state)
        :op2 (s10k / 确认-01
            :ARG1 (s10z / 存在-01
                :ARG1 (硬币 :quant 1 :unit (枚) :mod (仅))
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
        (s1dt :overlap s1a)
        (s1a :overlap s1b2)
        (s1d :before s1a)
        (document-creation-time :overlap s1i)
        (s1i :overlap s1g)
        (document-creation-time :before s1e1)
        (s1e1 :overlap s1g)
        (s1e2 :overlap s1g)
        (document-creation-time :overlap s2k)
        (s2k :overlap s2i)
        (s2i :overlap s2e)
        (s2e :overlap s2zu)
        (s2k :overlap s2d)
        (document-creation-time :before s3dt)
        (s3dt :overlap s3a)
        (s3a :overlap s3f)
        (s3a :before s3n)
        (s3n :overlap s3u)
        (s3u :overlap s3bd)
        (s3n :overlap s3b)
        (document-creation-time :before s4t)
        (s3a :before s4t)
        (s4t :overlap s4a)
        (s4a :overlap s4i)
        (s4t :before s5r)
        (s5r :overlap s5i)
        (s5i :overlap s5f)
        (s5f :overlap s5b)
        (s5r :before s6t)
        (s6t :overlap s6d)
        (s6t :overlap s6e)
        (s6e :overlap s6q)
        (s6t :overlap s6c)
        (s6c :overlap s6b)
        (s6c :overlap s6g)
        (s6g :overlap s6j)
        (document-creation-time :before s7o)
        (s6t :before s7o)
        (s7o :after s7p)
        (s7o :overlap s7x)
        (document-creation-time :overlap s7l)
        (document-creation-time :before s8x)
        (s7o :before s8x)
        (s8x :overlap s8u)
        (s8u :overlap s8a)
        (s8x :overlap s8h)
        (s8x :before s8y)
        (s8x :overlap s8f)
        (s8f :overlap s8b)
        (s8y :overlap s8l)
        (document-creation-time :before s9d)
        (s8x :before s9p)
        (s9d :overlap s9p)
        (s9p :before s9z)
        (s9z :overlap s9a)
        (s9a :overlap s9i)
        (s9z :before s10e)
        (document-creation-time :overlap s10e)
        (s10e :overlap s10z)
        (s10e :overlap s10s)
        (s10e :overlap s10i)
        (s10i :overlap s10r)
        (document-creation-time :before s10d1)
        (s10d1 :overlap s10d)
        (s10d :overlap s10k)
        (s10k :overlap s10z))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1d)
        (author :full-affirmative s1g)
        (author :full-affirmative s1a)
        (author :full-affirmative s1b2)
        (author :full-affirmative s2k)
        (author :full-affirmative s2i)
        (author :full-affirmative s2d)
        (author :full-affirmative s2e)
        (author :full-affirmative s2zu)
        (author :full-affirmative s3a)
        (author :full-affirmative s3f)
        (author :full-affirmative s3n)
        (author :full-affirmative s3u)
        (author :full-affirmative s3bd)
        (author :full-affirmative s3b)
        (author :full-affirmative s4t)
        (author :full-affirmative s4a)
        (author :full-affirmative s4i)
        (author :full-affirmative s5r)
        (author :full-affirmative s5i)
        (author :full-affirmative s5f)
        (author :full-affirmative s5b)
        (author :full-affirmative s6t)
        (author :full-affirmative s6d)
        (author :full-affirmative s6e)
        (author :full-affirmative s6q)
        (author :full-affirmative s6c)
        (author :full-affirmative s6b)
        (author :full-affirmative s6g)
        (author :full-affirmative s6j)
        (author :full-affirmative s7o)
        (author :full-affirmative s7p)
        (author :full-affirmative s7x)
        (author :full-affirmative s7l)
        (author :full-affirmative s8x)
        (author :full-negative s8a)
        (author :full-affirmative s8u)
        (author :full-affirmative s8h)
        (author :full-affirmative s8f)
        (author :full-affirmative s8b)
        (author :full-negative s8y)
        (author :full-affirmative s8l)
        (author :full-affirmative s9p)
        (author :full-affirmative s9z)
        (author :full-affirmative s9a)
        (author :full-affirmative s9i)
        (author :full-affirmative s10e)
        (author :full-affirmative s10z)
        (author :full-affirmative s10s)
        (author :full-affirmative s10i)
        (author :full-affirmative s10r)
        (author :full-affirmative s10d)
        (author :full-affirmative s10k))
    :coref ((s1c :same-entity s2c)
        (s1c :same-entity s4c)
        (s1c :same-entity s5c)
        (s1c :same-entity s6k)
        (s1c :same-entity s7c)
        (s1c :same-entity s8g)
        (s1c :same-entity s9c)
        (s1c :same-entity s10c)
        (s1p :same-entity s6p)
        (s3g :same-entity s4g)
        (s4g :same-entity s9g)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1d / 设计-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1b / 局
                    :mod (s1m / 铸币)
                    :place (s1u / country :name (s1un / name :op1 "美国")))
                :ARG3 (s1r / 雕刻师
                    :mod (s1q / 首席))
                :aspect state))
        :ARG1 (s1c / 金币
            :quant 3
            :unit (s1mm / 美元))
        :aspect performance)
    :op2 (s1g / 获得-01
        :ARG1 (s1au / 授权-01
            :ARG1 s1c
            :aspect performance)
        :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
        :aspect performance)
    :op3 (s1sh / 生产-01
        :ARG1 s1c
        :temporal (s1j / 间
            :op1 (s1bt / between
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(and
    :op1 (s2k / 刻-01
        :ARG1 (s2t / 头像
            :mod (s2g / 女神
                :mod (s2z / 自由)
                :ARG0-of (s2d / 戴-01
                    :ARG1 (s2h / 头饰
                        :possessor (s2gs / 公主
                            :mod (s2y / 原住民
                                :mod (s2m / 美洲)))
                    :aspect state))))
        :ARG2 (s2f / 正面
            :part-of (s2c / 硬币))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2mid / 中间
            :part-of (s2bk / 背面
                :part-of s2c))
        :ARG2 (and :op1 (s2mv / 面值) :op2 (s2nf / 年份))
        :aspect state)
    :op3 (s2ex / exist-91
        :ARG1 (s2zw / 周围)
        :ARG2 (s2hh / 花环
            :ARG1-of (s2zc / 组成-01
                :ARG1 (and :op1 (s2yu / 玉米) :op2 (s2xm / 小麦) :op3 (s2mh / 棉花) :op4 (s2ye / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / 国会
        :mod (s3l / 联邦))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3s / 银质)
            :quant 3
            :unit (s3m / 美分))
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n / 需要-02
        :ARG0 (s3r / 人
            :refer-number plural)
        :ARG2 (s3u / 使用-01
            :ARG0 s3r
            :ARG1 (s3dc / 分币
                :mod (s3tq / 铜质)
                :ARG1-of (s3bu / 不得人心-01
                    :degree intensifier))
            :aspect performance)
        :polarity -
        :mod (s3z / 再)
        :temporal (s3b / 购买-01
            :ARG0 s3r
            :ARG1 (s3e / 邮票
                :quant 3
                :unit (s3mf / 美分))
            :temporal (s3j / 今后)
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4fa / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4mm / 美元))
                :aspect performance)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4tq / temporal-quantity
            :quant 2
            :unit (s4nn / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 认为-01
    :ARG0 (s5s / 来源
        :quant (s5pt / 部分))
    :ARG1 (s5i / 是-01
        :ARG0 (s5c / 金币
            :mod (s5zh / 这种))
        :purpose (s5f / 方便-02
            :ARG0 s5c
            :ARG1 (s5bu / 购买-01
                :ARG0 (s5r / 人
                    :refer-number plural)
                :ARG1 (s5e / 邮票)
                :quant (s5da / 大量)
                :aspect process)
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6t / 想-02
    :ARG0 (s6p / individual-person
        :name (s6n / name :op1 "朗埃克"))
    :temporal (s6d1 / 设计-01
        :ARG0 s6p
        :ARG1 (s6c / 金币)
        :aspect performance)
    :ARG1 (s6h / 办法
        :quant (s6q / 很多)
        :ARG0-of (s6e / 确保-01
            :ARG1 (s6r / 区别-01
                :ARG1 (and :op1 s6c :op2 (s6y / 金币
                    :quant 2.5
                    :unit (s6mm / 美元)))
                :mod (s6xs / 显著)
                :aspect state)
            :aspect performance)
        :example (and
            :op1 (s6a / 采用-01
                :ARG1 (s6b / 坯饼
                    :ARG1-of (s6w / 薄-01
                        :mod (s6gg / 更)
                        :aspect state))
                :aspect performance)
            :op2 (s6i / 是-01
                :ARG0 (s6d2 / 设计-01
                    :ARG0 s6p
                    :ARG1 (s6g / 图案)
                    :mod (s6ye / 也)
                    :aspect performance)
                :ARG1 (s6u / 别具一格-01
                    :ARG1 s6g
                    :aspect state)
                :aspect state)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7j / 超过-01
            :ARG1 (s7n / 金币
                :quant 100000
                :unit (s7mz / 枚))
            :aspect state)
        :temporal (s7y / 年
            :ord (s7x / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 (s7c / 金币)
                    :aspect performance)))
        :mod (s7jj / 就)
        :aspect performance)
    :ARG2 (s7u / 有限-01
        :ARG0 (s7cc / 程度
            :topic (s7m / 流通-01
                :ARG0 s7c
                :aspect state))
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(have-concession-91
    :ARG1 (and
        :op1 (s8i / 不同-01
            :ARG0 (s8q / 情况
                :place (s8dx / 东部))
            :degree intensifier
            :aspect state)
        :op2 (s8h / 难得-01
            :ARG1 (s8l / 见-01
                :ARG1 (s8c / 金币
                    :quant 3
                    :unit (s8mm / 美元))
                :place (s8zh / 中
                    :op1 (s8jy / 交易
                        :mod (s8sp / 商品)
                        :place (s8dd / 东部)))
                :aspect state)
            :mod (s8ji / 基本上)
            :temporal (s8hh / 后
                :op1 (s8ch / 陷入-01
                    :ARG0 (s8ec / 经济)
                    :ARG1 (s8dt / 动荡)
                    :reason (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect state))
            :aspect state)
        :op3 (s8ex / 出现-01
            :polarity -
            :ARG1 (s8lt / 流通-01
                :ARG0 s8c
                :mod (s8dk / 大范围)
                :aspect state)
            :mod (s8zai / 再)
            :temporal (s8cw / 此后)
            :aspect state))
    :ARG2 (and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8dq / 地区
                :quant (s8pt / 部分)
                :mod (s8xa / 西岸)
                :place (s8us / country :name (s8un / name :op1 "美国")))
            :ARG1 (s8pap / 纸币)
            :aspect state)
        :op2 (s8sh / 使用-01
            :ARG0 s8dq
            :ARG1 (and :op1 (s8gj / 金币) :op2 (s8yj / 银币))
            :mod (s8zs / 只)
            :aspect state)))

# ::snt 9
# sentence level graph:
(consecutive
    :op1 (s9p / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9mm / 美元))
        :temporal (s9y / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9a / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9n / 年
            :temporal (s9h / 后
                :op1 s9y))
        :aspect performance))

# ::snt 10
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s10e / 存在-01
            :ARG0 (s10c / 硬币
                :mod (这种))
            :ARG1 (s10v / 版本
                :quant (很多)
                :mod (年份))
            :aspect state)
        :op2 (s10sh / 少-01
            :ARG1 (s10m / 铸造量
                :possessor (s10v2 / 版本
                    :quant (很多)
                    :part-of s10v))
            :degree intensifier
            :mod (都)
            :aspect state))
    :ARG2 (s10i / identity-91
        :ARG1 (s10pz / 品种
            :ARG1-of (s10hd / have-degree-91
                :ARG2 (s10rr / 罕见-01)
                :ARG3 (最)
                :aspect state))
        :ARG2 (s10ver / 版
            :mod "1870-S"
            :ARG1-of (s10bd / 打造-01
                :ARG0 (s10bj / 局
                    :mod (s10jm / 铸币)
                    :place (s10cy / city :name (s10cn / name :op1 "旧金山")))
                :temporal (s10dt / date-entity :year 1870)
                :aspect performance)
            :ARG1-of (s10r / 确认-01
                :ARG1 (s10ex / 存在-01
                    :ARG1 (s10one / 硬币
                        :quant 1
                        :unit (枚))
                    :mod (仅)
                    :aspect state)
                :aspect performance))
        :mod (还)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (document-creation-time :before s1g)
        (document-creation-time :before s1sh)
        (document-creation-time :before s1dt)
        (document-creation-time :before s1bt)
        (s1dt :overlap s1g)
        (s1g :before s1d)
        (s1g :after s1sh)
        (s1bt :overlap s1sh)
        (document-creation-time :overlap s2k)
        (document-creation-time :overlap s2d)
        (document-creation-time :overlap s2i)
        (document-creation-time :overlap s2ex)
        (document-creation-time :overlap s2zc)
        (document-creation-time :before s3d)
        (document-creation-time :before s3a)
        (document-creation-time :before s3f)
        (document-creation-time :before s3n)
        (document-creation-time :before s3b)
        (document-creation-time :before s3u)
        (document-creation-time :before s3bu)
        (s3d :overlap s3a)
        (s3a :overlap s3f)
        (s3a :overlap s3n)
        (s3a :after s4t)
        (document-creation-time :before s4t)
        (document-creation-time :before s4a)
        (document-creation-time :before s4fa)
        (document-creation-time :before s5b)
        (document-creation-time :before s5i)
        (document-creation-time :before s5f)
        (document-creation-time :before s5bu)
        (document-creation-time :before s6t)
        (document-creation-time :before s6d1)
        (document-creation-time :before s6e)
        (document-creation-time :before s6r)
        (document-creation-time :before s6a)
        (document-creation-time :before s6i)
        (document-creation-time :before s6d2)
        (document-creation-time :before s6u)
        (document-creation-time :before s7o)
        (document-creation-time :before s7t)
        (document-creation-time :before s7j)
        (document-creation-time :before s7u)
        (document-creation-time :before s7m)
        (document-creation-time :before s8i)
        (document-creation-time :before s8h)
        (document-creation-time :before s8l)
        (document-creation-time :before s8ch)
        (document-creation-time :before s8bf)
        (document-creation-time :before s8ex)
        (document-creation-time :before s8lt)
        (document-creation-time :before s8j)
        (document-creation-time :before s8sh)
        (s8h :before s8ch)
        (document-creation-time :before s9y)
        (s9y :overlap s9p)
        (document-creation-time :before s9p)
        (document-creation-time :before s9z)
        (document-creation-time :before s9a)
        (document-creation-time :before s9f)
        (s9z :before s9p)
        (document-creation-time :overlap s10e)
        (document-creation-time :overlap s10sh)
        (document-creation-time :before s10bd)
        (document-creation-time :before s10r)
        (document-creation-time :before s10ex)
        (document-creation-time :before s10dt)
        (s10dt :overlap s10bd))
    :modal ((root :modal author)
        (author :full-affirmative s1d)
        (author :full-affirmative s1au)
        (author :full-affirmative s1g)
        (author :full-affirmative s1sh)
        (author :full-affirmative s1h)
        (author :full-affirmative s2k)
        (author :full-affirmative s2d)
        (author :full-affirmative s2i)
        (author :full-affirmative s2ex)
        (author :full-affirmative s2zc)
        (author :full-affirmative s3a)
        (author :full-affirmative s3f)
        (author :full-negative s3n)
        (author :full-affirmative s3b)
        (author :full-affirmative s3u)
        (author :full-affirmative s3bu)
        (author :full-affirmative s4t)
        (author :full-affirmative s4a)
        (author :full-affirmative s4fa)
        (author :full-affirmative s5b)
        (author :full-affirmative s5i)
        (author :full-affirmative s5f)
        (author :full-affirmative s5bu)
        (author :full-affirmative s6t)
        (author :full-affirmative s6d1)
        (author :full-affirmative s6e)
        (author :full-affirmative s6r)
        (author :full-affirmative s6a)
        (author :full-affirmative s6i)
        (author :full-affirmative s6d2)
        (author :full-affirmative s6u)
        (author :full-affirmative s7o)
        (author :full-affirmative s7j)
        (author :full-affirmative s7t)
        (author :full-affirmative s7u)
        (author :full-affirmative s7m)
        (author :full-affirmative s8i)
        (author :full-affirmative s8h)
        (author :full-affirmative s8l)
        (author :full-affirmative s8ch)
        (author :full-affirmative s8bf)
        (author :full-negative s8ex)
        (author :full-affirmative s8lt)
        (author :full-negative s8j)
        (author :neutral-affirmative s8sh)
        (author :full-affirmative s9p)
        (author :full-affirmative s9z)
        (author :full-affirmative s9a)
        (author :full-affirmative s9f)
        (author :full-affirmative s10e)
        (author :full-affirmative s10sh)
        (author :full-affirmative s10i)
        (author :full-affirmative s10hd)
        (author :full-affirmative s10rr)
        (author :full-affirmative s10bd)
        (author :full-affirmative s10r)
        (author :full-affirmative s10ex))
    :coref ((s1p :same-entity s6p)
        (s1c :same-entity s2c)
        (s2c :same-entity s4c)
        (s4c :same-entity s5c)
        (s5c :same-entity s6c)
        (s6c :same-entity s7c)
        (s7c :same-entity s8c)
        (s8c :same-entity s9c)
        (s9c :same-entity s10c)
        (s3g :same-entity s4g)
        (s4g :same-entity s9g)
        (s1u :same-entity s8us)
        (s4a :same-event s9a)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 设计-01
    :ARG0 (s1x2 / 雕刻师
        :name (s1n / name
            :op1 "詹姆斯"
            :op2 "巴顿"
            :op3 "朗埃克")
        :ARG1-of (s1h / have-rel-role-91
            :ARG2 (s1x7 / 首席
                :possessor (s1g / government-organization
                    :name (s1n3 / name
                        :op1 "铸币局")
                    :possessor (s1c / country
                        :name (s1n2 / name
                            :op1 "美国"))))))
    :ARG1 (s1x4 / 金币
        :name (s1t / three-dollar-piece)
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1x3 / 美元))
        :ARG0-of (s1x8 / 获得-01
            :ARG1 (s1x9 / 授权)
            :time (s1d / date-entity
                :year 1853
                :month 2
                :day 21)
            :aspect performance)
        :ARG1-of (s1x6 / 生产-01
            :year2 (s1d2 / date-interval
                :op1 1853
                :op2 1889)
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2x2 / 头像
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2x3 / 女神
                    :mod (s2x4 / 自由)
                    :ARG0-of (s2x13 / 头戴-01
                        :ARG1 (s2x14 / 头饰
                            :possessor (s2x6 / 公主
                                :ARG1-of (s2h / have-rel-role-91
                                    :ARG2 (s2x8 / 原住民
                                        :place (s2x5 / 美洲)))))))))
        :aspect state
        :place (s2x7 / 正面))
    :op2 (s2i4 / identity-91
        :ARG1 s2c
        :ARG2 (s2a3 / and
            :op1 (s2x12 / 年份)
            :op2 (s2x9 / 面值))
        :place (s2x10 / 背面
            :part (s2x11 / 中间))
        :aspect state)
    :op3 (s2x15 / 有-03
        :ARG1 (s2s2 / s2c)
        :ARG2 (s2w / 花环
            :ARG0-of (s2x17 / 组成-01
                :ARG1 (s2a2 / and
                    :op1 (s2x21 / 玉米)
                    :op2 (s2x20 / 小麦)
                    :op3 (s2x19 / 棉花)
                    :op4 (s2x18 / 烟草))))
        :aspect state
        :place (s2x16 / 周围)))

# ::snt 3
# sentence level graph:
(s3x / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name
            :op1 "联邦"
            :op2 "国会"))
    :ARG1 (s3x2 / 发行-01
        :ARG1 (s3x3 / 硬币
            :unit (s3x4 / 美分)
            :quant 3
            :material (s3x15 / 银质))
        :aspect performance)
    :aspect performance
    :time (s3d / date-entity
        :year 1851)
    :purpose (s3x10 / 需要-01
        :ARG0 (s3x5 / 人们)
        :ARG1 (s3x14 / 使用-01
            :ARG1 (s3x7 / 分币
                :material (s3x12 / 铜质)
                :mod (s3x13 / 不得人心))
            :aspect endeavor
            :temporal (s3x6 / 时
                :op1 (s3x9 / 购买-01
                    :ARG0 s3x5
                    :ARG1 (s3x19 / 邮票
                        :quant 3
                        :unit (s3x20 / 美分))
                    :temporal (s3x16 / 今后)
                    :aspect activity)))))

# ::snt 4
# sentence level graph:
(s4x / 发行-01
    :ARG0 (s4g / government-organization
        :name (s4n / name
            :op1 "国会"))
    :ARG1 (s4x7 / 金币
        :quant 3
        :unit (s4x8 / 美元))
    :temporal (s4x2 / 后
        :op1 (s4x3 / 两年))
    :aspect performance
    :manner (s4x5 / 授权-01
        :ARG0 (s4x6 / 法案)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5x / 认为-01
    :ARG0 (s5x2 / 来源
        :mod (s5x3 / 部分))
    :ARG1 (s5i2 / identity-91
        :ARG1 (s5x4 / 金币
            :mod (s5x5 / 这)
            :unit (s5x11 / 种))
        :purpose (s5x6 / 方便-01
            :ARG0 (s5x7 / 人们)
            :ARG1 (s5x8 / 购买-01
                :ARG1 (s5x9 / 邮票)
                :mod (s5x10 / 大量)
                :aspect process)
            :aspect habitual))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-01
    :ARG0 (s6p / person
        :name (s6n / name
            :op1 "朗埃克"))
    :ARG1 (s6x11 / 办法
        :purpose (s6e / 确保-01
            :ARG1 (s6e2 / exist-91
                :ARG1 (s6a2 / and
                    :op1 (s6x8 / 新币)
                    :op2 (s6x9 / 金币
                        :quant 2.5
                        :unit (s6x10 / 美元)))
                :ARG2 (s6x6 / 区别
                    :mod (s6x7 / 显著)))
            :aspect state)
        :quant (s6x3 / 多)
        :unit (s6x4 / 种)
        :ARG1-of (s6i2 / identity-91
            :ARG2 (s6a / and
                :op1 (s6x12 / 薄-01
                    :ARG0 (s6x13 / 坯饼)
                    :aspect state)
                :op2 (s6x14 / 别具一格-01
                    :ARG0 (s6x15 / 图案
                        :part-of (s6x16 / 设计))
                    :aspect state))))
    :aspect performance
    :temporal (s6t / 时
        :op1 (s6d2 / 设计-01
            :ARG0 s6p
            :ARG1 (s6x2 / 金币))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7x / 出产-01
        :ARG1 (s7x1 / 金币
            :ARG1-of (s7x9 / 超过
                :unit (s7x10 / 枚)
                :quant "10万"
                :aspect performance))
        :aspect performance
        :temporal (s7x3 / 后
            :op1 (s7x4 / 投产-01
                :ARG1 s7x1
                :temporal (s7t2 / temporal-quantity
                    :unit (s7x6 / 年)
                    :ord (s7o / ordinal-entity
                        :value (s7x5 / 1)))
                :aspect performance)))
    :op2 (s7x7 / 有限-01
        :ARG0 (s7x11 / 流通-01
            :part (s7x2 / 程度))
        :degree (s7x8 / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b2 / but-91
    :op1 (s8a / and
        :op1 (s8x4 / 接受-01
            :ARG0 (s8x3 / 地区
                :mod (s8x8 / 部分)
                :place (s8x5 / 西岸
                    :part-of (s8c / country
                        :name (s8n / name
                            :op1 "美国"))))
            :ARG1 (s8x10 / 纸币)
            :aspect state)
        :op2 (s8x2 / 使用-01
            :ARG1 (s8a2 / and
                :op1 (s8x11 / 金币)
                :op2 (s8x12 / 银币))
            :mod (s8x6 / 只能)
            :aspect state))
    :op2 (s8j / 不同
        :ARG0 (s8k / 情况
            :place (s8c2 / country-region
                :name (s8n4 / name
                    :op1 "东部")))
        :aspect state
        :example (s8a3 / and
            :op1 (s8x17 / 一见
                :ARG1 (s8x18 / 金币
                    :quant 3
                    :unit (s8x19 / 美元))
                :place (s8c3 / country-region
                    :name (s8n3 / name
                        :op1 "东部")
                    :part-of (s8s / s8c))
                :aspect habitual
                :mod (s8x23 / 难得))
            :op2 (s8x24 / 出现-01
                :ARG1 (s8x15 / 流通
                    :ARG0 s8x18
                    :mod (s8x16 / 大范围))
                :aspect performance
                :mod (s8x14 / 再也))
            :temporal (s8x9 / 后
                :op1 (s8x13 / 陷入-01
                    :ARG0 (s8x21 / 经济)
                    :ARG1 (s8x7 / 动荡)
                    :reason (s8x20 / 爆发-01
                        :ARG0 (s8x22 / 内战))
                    :aspect performance)
                :mod (s8x / 特别)))))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 停产-01
        :ARG0 (s9x2 / 金币
            :quant 3
            :unit (s9x3 / 美元))
        :temporal (s9x4 / date-entity
            :year 1889)
        :aspect performance)
    :op2 (s9x5 / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name
                :op1 "国会"))
        :ARG1 (s9x9 / 授权-01
            :ARG1-of (s9x10 / 发行-01
                :ARG1 s9x2)
            :aspect performance)
        :aspect performance
        :temporal (s9x8 / 次年)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10x8 / 硬币
                :unit (s10x9 / 种)
                :mod (s10x10 / 这))
            :ARG2 (s10x2 / 版本
                :mod (s10x3 / 年份
                    :mod (s10x4 / 多种)))
            :aspect state)
        :op2 (s10x5 / 少-01
            :ARG1 (s10x6 / 铸造量
                :possessor (s10x7 / 版本
                    :quant (s10x16 / 许多)
                    :mod (s10x17 / 其中)))
            :aspect state))
    :op2 (s10a2 / and
        :op1 (s10i3 / identity-91
            :ARG1 (s10x11 / 品种
                :mod (s10x12 / 罕见
                    :degree intensifier))
            :ARG2 (s10p / product
                :name (s10n2 / name
                    :op1 "1870-S"
                    :op2 "版")
                :ARG1-of (s10x13 / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n / name
                            :op1 "铸币局")
                        :possessor (s10x14 / 旧金山))
                    :aspect performance)
                :ARG1-of (s10x18 / 存在-01
                    :aspect activity)))
        :op2 (s10h3 / have-quant-91
            :ARG1 s10p
            :ARG2 (s10x15 / 一枚
                :quant 1
                :unit (s10x / 枚))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1x)
        (s1x :after s1x6)
        (document-creation-time :before s2x)
        (document-creation-time :before s2i4)
        (present-reference :overlap s2x)
        (present-reference :overlap s2i4)
        (present-reference :overlap s2x15)
        (s3x :after s3x14)
        (document-creation-time :after s3x)
        (s3x6 :overlap s3x14)
        (s3x :after s3x2)
        (s3x :after s3x9)
        (s3x9 :overlap s3x14)
        (s3d :after s4x3)
        (s4x :after s4x2)
        (s4x :after s4x5)
        (document-creation-time :before s5x)
        (s5x6 :overlap s5x8)
        (s5x :after s5x6)
        (document-creation-time :before s6x)
        (s6x :after s6i2)
        (s6x :after s6e)
        (s6d2 :overlap s6x)
        (s6x12 :overlap s6x14)
        (document-creation-time :before s7x)
        (s7x :after s7x7)
        (s8x4 :contained s8x2)
        (s8x20 :after s8x13)
        (s8x13 :overlap s8x23)
        (s8x13 :after s8x24)
        (document-creation-time :before s8x4)
        (s8x20 :after s8x15)
        (s8x13 :after s8x17)
        (s9x :after s9x5)
        (document-creation-time :before s9x)
        (s9x5 :after s9x9)
        (s9x9 :after s9x10)
        (s10h :contained s10i3)
        (s10h :contained s10x13)
        (s10x13 :overlap s10x18)
        (present-reference :overlap s10x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x15)
        (author :full-affirmative s2i4)
        (author :full-affirmative s3x)
        (author :full-negative s3x14)
        (root :modal author)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x9)
        (author :partial-affirmative s3x9)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x)
        (root :partial-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x)
        (root :partial-affirmative s5x8)
        (author :full-affirmative s6x)
        (author :full-affirmative s6e2)
        (root :modal author)
        (author :full-affirmative s6e)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6x14)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x12)
        (root :modal author)
        (author :full-affirmative s7x9)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-negative s8x4)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8j)
        (author :partial-negative s8x17)
        (author :full-negative s8x24)
        (author :full-affirmative s8x13)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x9)
        (author :full-affirmative s9x5)
        (root :modal author)
        (author :full-affirmative s10a)
        (root :modal author)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h3)
        (author :full-affirmative s10x16))
    :coref ((s1x4 :same-entity s2c)
        (s4x7 :same-entity s5x4)
        (s9x2 :same-entity s10x8)))

### Differences between run 1 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name :op1 "铸币局"; government-organization :possessor country; name; 金币 :name three-dollar-piece ... (15 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit None; None; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 individual-person; have-org-role-92 ... (29 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: and; and :op1 刻有-01; 刻有-01; 刻有-01 :ARG1 硬币; 刻有-01 :ARG2 头像; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 女神 :mod 自由; 自由; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主 ... (34 more)
  you have, the gold does not: None; None :op1 刻-01; 刻-01; 刻-01 :ARG1 头像; 头像 :mod 女神; 女神 :mod None; None; 戴-01 :ARG0 女神; 戴-01; 戴-01 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod None; None ... (29 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 硬币 :unit 美分; 美分; 硬币 :material 银质; 银质; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们 ... (16 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod None; None; 硬币 :mod None; None; 硬币 :unit None; None; 授权-01 :temporal date-entity; 授权-01 :purpose 需要-02; 需要-02; 需要-02 :polarity -; 需要-02 :ARG0 人; 人 ... (19 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :unit 美元; 美元; 发行-01 :temporal 后; 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :unit None; None; 通过-01 :temporal None; None; None :op1 None; None; None :quant 2; None :unit None; None ... (3 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01 :ARG0 来源; 来源; 来源 :mod 部分; 部分; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :ARG1 邮票; 邮票 ... (3 more)
  you have, the gold does not: 认为-01 :ARG0 None; None; None :quant None; None; 金币 :mod None; None; identity-91 :ARG2 None; None; None :refer-number singular; None :refer-person 3rd; None :purpose 方便-01; 方便-01 :ARG1 人; 人; 人 :refer-number plural ... (8 more)
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and; and :op1 新币; 新币; and :op2 金币 ... (29 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 None; None; None :op1 采用-01; 采用-01; 采用-01 :ARG0 individual-person; 采用-01 :ARG1 None; None; 薄-01 :ARG1 None; 采用-01 :aspect performance; None :op2 别具一格-01 ... (29 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91; but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 后; 后 :op1 投产-01; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年 ... (12 more)
  you have, the gold does not: None; None :ARG1 出产-01; 金币 :quant 超过-01; 超过-01; 超过-01 :ARG1 100000; 超过-01 :aspect state; 金币 :unit None; None; 金币 :part None; 出产-01 :temporal None; None; None :ord None; None; None :value 1 ... (11 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91; but-91 :op1 and; and; and :op1 接受-01; 地区 :mod 部分; 部分; 地区 :place 西岸; 西岸; country :part 西岸; 接受-01 :ARG1 纸币; 纸币; and :op2 使用-01; 使用-01 :ARG1 and; and ... (55 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 接受-01; 接受-01 :polarity -; 地区 :quant None; None; 地区 :mod None; None; country :part 地区; 接受-01 :ARG1 None; None; None :op2 使用-01; 使用-01 :ARG0 地区 ... (52 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :unit 美元; 美元; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01; 中止-01 :temporal 次年; 次年
  you have, the gold does not: None; None :op1 停产-01; 金币 :unit None; None; None :op2 中止-01; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance; 中止-01 :temporal None; None; None :op1 date-entity
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91; but-91 :op1 and; and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 版本; 版本 :mod 年份 ... (44 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 存在-01; 存在-01 :ARG0 s10x硬币; s10x硬币; s10x硬币 :mod None; None; 存在-01 :ARG1 s10x版本; s10x版本; s10x版本 :quant None; None; s10x版本 :mod None; None ... (50 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (38 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :overlap 授权-01(s1)); (设计-01(s1) :before 获得-01(s1)); (document-creation-time :overlap identity-91(s1)); (identity-91(s1) :overlap 生产-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 生产-01(s1)); (date-entity(s1) :overlap 生产-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻-01(s2)); (刻-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap exist-91(s2)); (exist-91(s2) :overlap 组成-01(s2)); (刻-01(s2) :overlap 戴-01(s2)); (author :full-affirmative 刻-01(s2)); (author :full-affirmative 戴-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (授权-01(s3) :before 需要-02(s3)); (需要-02(s3) :overlap 使用-01(s3)); (使用-01(s3) :overlap 不得人心-01(s3)); (需要-02(s3) :overlap 购买-01(s3)); (author :full-affirmative 需要-02(s3)) ... (75 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name :op1 "铸币局"; government-organization :possessor country; name; 金币 :name three-dollar-piece ... (13 more)
  you have, the gold does not: and; and :op1 设计-01; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 局; 局; 局 :mod 铸币 ... (24 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: and; and :op1 刻有-01; 刻有-01; 刻有-01 :ARG1 硬币; 刻有-01 :ARG2 头像; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲 ... (24 more)
  you have, the gold does not: None; None :op1 刻-01; 刻-01; 刻-01 :ARG1 头像; 头像 :mod 女神; 戴-01 :ARG0 女神; 戴-01; 戴-01 :ARG1 头饰; 公主 :mod 原住民; 原住民 :mod 美洲; 头饰 :aspect state; 刻-01 :ARG2 正面; 硬币 :part 正面; 刻-01 :aspect state ... (18 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 硬币 :material 银质; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 人们; 需要-01 :ARG1 使用-01; 分币 :material 铜质 ... (8 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 硬币 :mod 银质; 授权-01 :temporal date-entity; 授权-01 :purpose 需要-02; 需要-02; 需要-02 :ARG0 人; 人; 人 :refer-number plural; 需要-02 :ARG2 使用-01; 使用-01 :ARG0 人; 分币 :mod 铜质 ... (11 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量 ... (2 more)
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 是-01; 是-01; 是-01 :ARG0 金币; 金币 :mod 这种; 这种; 是-01 :purpose 方便-02; 方便-02; 方便-02 :ARG0 金币; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 人 :refer-number plural; 购买-01 :quant 大量 ... (3 more)
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and; and :op1 新币; 新币; and :op2 金币; exist-91 :ARG2 区别 ... (22 more)
  you have, the gold does not: 想-02; 想-02 :ARG0 individual-person; individual-person; individual-person :name name; 想-02 :temporal 设计-01; 设计-01 :ARG0 individual-person; 设计-01 :aspect performance; 想-02 :ARG1 办法; 办法 :quant 很多; 很多; 确保-01 :ARG0 办法; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG1 None ... (27 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91; but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1 ... (5 more)
  you have, the gold does not: None; None :ARG1 出产-01; 出产-01 :ARG1 超过-01; 超过-01; 超过-01 :ARG1 金币; 金币 :quant 100000; 金币 :unit 枚; 超过-01 :aspect state; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; 出产-01 :mod 就; 就 ... (6 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91; but-91 :op1 and; and; and :op1 接受-01; 地区 :mod 部分; 地区 :place 西岸; country :part 西岸; and :op2 使用-01; 使用-01 :ARG1 and; and; and :op1 金币; and :op2 银币; 使用-01 :mod 只能; 只能 ... (37 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :place 东部; 东部; 不同-01 :degree intensifier; 不同-01 :aspect state; None :op2 难得-01; 难得-01; 难得-01 :ARG1 见-01; 见-01 ... (42 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01; 中止-01 :temporal 次年; 次年
  you have, the gold does not: None; None :op1 停产-01; None :op2 中止-01; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance; 中止-01 :temporal 年; 年; 年 :temporal 后; 后; 后 :op1 date-entity
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91; but-91 :op1 and; and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 版本 :mod 年份; 年份; 年份 :mod 多种 ... (37 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod None; None; 存在-01 :ARG1 版本; 版本 :quant None; None; 版本 :mod None; None; 版本 :part 版本; 存在-01 :aspect state ... (44 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (37 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before 获得-01(s1)); (document-creation-time :before 生产-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before between(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :before 设计-01(s1)); (获得-01(s1) :after 生产-01(s1)); (between(s1) :overlap 生产-01(s1)); (author :full-affirmative 授权-01(s1)); (author :full-affirmative have-org-role-91(s1)); (document-creation-time :overlap 刻-01(s2)); (document-creation-time :overlap 戴-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :overlap exist-91(s2)); (document-creation-time :overlap 组成-01(s2)); (author :full-affirmative 刻-01(s2)); (author :full-affirmative 戴-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (document-creation-time :before 授权-01(s3)); (document-creation-time :before 发行-01(s3)); (document-creation-time :before 需要-02(s3)); (document-creation-time :before 购买-01(s3)); (document-creation-time :before 使用-01(s3)); (document-creation-time :before 不得人心-01(s3)); (date-entity(s3) :overlap 授权-01(s3)) ... (81 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1p / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / product
        :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro")
        :mod (s1z / 装置
            :mod (s1r / 现实
                :ARG1-of (s1g / 增强-01 :aspect state))
            :ord (s1o / ordinal-entity :value 1)
            :possessor s1p)
        :ARG0-of (s1f / 定价-01
            :ARG1 (s1m / monetary-quantity :quant 3499 :unit (s1u / 美元))
            :aspect state))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2t / 发布-01
    :ARG0 (s2p / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2d / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2sh / 上
        :op1 (s2a / 活动
            :temporal (s2dt / date-entity
                :weekday (s2wk / 星期一)
                :timezone (s2tz / 时间
                    :mod (s2x / 西岸
                        :part-of (s2c / country
                            :name (s2cn / name :op1 "美国")))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3sj / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3hd / 头戴))
        :ARG1 (s3and / and
            :op1 (s3c / 传感器
                :quant 5
                :unit (s3g / 个))
            :op2 (s3l / 镜头
                :quant 12
                :unit (s3g2 / 个)))
        :aspect state)
    :op2 (s3p2 / 配置-01
        :ARG0 s3d
        :ARG1 (s3sc / 荧幕
            :quant 1
            :unit (s3mi / 面)
            :mod (s3k / 4K))
        :ARG2 (s3y / 眼睛
            :quant 2
            :mod (s3ge / 各))
        :aspect performance)
    :op3 (s3e / exist-91
        :ARG1 (s3zm / 正面
            :part-of s3d)
        :ARG2 (s3sc2 / 荧幕
            :quant 1
            :unit (s3mi2 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3ey / 眼部
                    :possessor (s3u / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 相同-01
    :ARG0 (s4o / and
        :op1 (s4k / 控制-01
            :ARG1 (s4tk / 头盔)
            :instrument (s4and / and
                :op1 (s4e / 眼球)
                :op2 (s4h / 手部)
                :op3 (s4v / 语音))
            :aspect state)
        :op2 (s4l / 连线-01
            :ARG0 s4tk
            :other-role (s4mac / product
                :name (s4mn / name :op1 "Mac")
                :mod (s4pc / 电脑
                    :possessor (s4ap / company
                        :name (s4an / name :op1 "苹果"))))
            :aspect state)
        :op3 (s4op / 操作-01
            :ARG0 s4tk
            :ARG1 s4mac
            :aspect state))
    :ARG1 (s4r / 传闻
        :temporal (s4z / 早前))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5tk / 头盔)
        :ARG1 (s5m / 处理器
            :mod (s5mm / M2)
            :possessor (s5ap / company
                :name (s5an / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 s5ap
        :ARG1 (s5r / 减少-01
            :ARG0 (s5rp / 处理器
                :mod (s5r1 / R1)
                :ARG1-of (s5yf / 研发-01
                    :ARG0 s5ap
                    :mod (s5zj / 专门)
                    :mod (s5xin / 新)
                    :aspect performance))
            :ARG1 (s5bu / 不适-01
                :ARG0 (s5u / 用家)
                :temporal (s5sh / 时
                    :op1 (s5op / 操作-01
                        :ARG0 s5u
                        :aspect activity))
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6t / 指-02
    :ARG0 (s6p / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6and / and
        :op1 (s6l / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6hd / 头戴))
            :temporal (s6ch / 初
                :op1 (s6my / 明年))
            :place (s6c / country
                :name (s6cn / name :op1 "美国"))
            :aspect process)
        :op2 (s6id / identity-91
            :ARG1 (s6pr / 价格)
            :ARG2 (s6mq / monetary-quantity
                :quant 3499
                :unit (s6u / 美元))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7zd / 主导-01
        :ARG0 (s7meta / company
            :name (s7mn / name :op1 "Meta")
            :ARG0-of (s7ac / 收购-01
                :ARG1 (s7oc / company
                    :name (s7on / name :op1 "Oculus"))
                :temporal (s7y / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7mk / 市场
            :mod (s7hm / 头盔
                :mod (s7and / and
                    :op1 (s7vr / 现实
                        :mod (s7xv / 虚拟)
                        :mod (s7vr2 / VR))
                    :op2 (s7ar / 现实
                        :ARG1-of (s7zq / 增强-01 :aspect state)
                        :mod (s7ar2 / AR)))))
        :temporal (s7tm / 目前)
        :aspect state)
    :op2 (s7cs / consecutive
        :op1 (s7sm / 售卖-01
            :ARG1 (s7qp / product
                :name (s7qn / name :op1 "Quest" :op2 "Pro")
                :mod (s7tt / 头盔
                    :mod (s7lv / 级
                        :mod (s7gd / 高端))
                    :possessor s7meta))
            :other-role (s7mq1 / monetary-quantity
                :quant 1500
                :unit (s7u1 / 美元))
            :temporal (s7sh / 时
                :op1 (s7ts / 推出-01
                    :ARG1 s7qp
                    :place (s7us / country
                        :name (s7usn / name :op1 "美国"))
                    :mod (s7g / 刚)
                    :aspect performance))
            :aspect performance)
        :op2 (s7jd / 降价-01
            :ARG1 (s7jg / 价格
                :possessor s7qp)
            :end-state (s7mq2 / monetary-quantity
                :quant 999
                :unit (s7u2 / 美元))
            :temporal (s7zh / 之后)
            :aspect performance))
    :op3 (s7dj / 定价-01
        :ARG0 (s7q3 / product
            :name (s7q3n / name :op1 "Quest" :op2 "3")
            :mod (s7k / 款
                :mod (s7zx / 最新)
                :ARG0-of (s7zc / 针对-01
                    :ARG1 (s7pm / 市场
                        :mod (s7pj / 普及)))))
        :ARG1 (s7mq3 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :mod (s7ze / 则)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8f / 下跌-01
        :ARG0 (s8sp / 股价
            :possessor (s8ap / company
                :name (s8an / name :op1 "苹果")))
        :start (s8gd / 高位
            :quant (s8mq / monetary-quantity
                :quant 184
                :unit (s8u / 美元))
            :temporal (s8dr / 当日))
        :temporal (s8h / 后
            :op1 (s8t / 推出-01
                :ARG1 (s8d / product
                    :name (s8dn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG1 (s8m2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8sh / 收市-00
            :temporal (s8wk / date-entity
                :weekday (s8wk2 / 星期一))
            :aspect performance)
        :aspect performance)
    :op3 (s8zz / 跌-01
        :ARG0 s8sp
        :ARG1 (s8pc / percentage-entity :value 0.8)
        :ARG2 (s8q / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and-contrast
    :op1 (s9t / 投入-01
        :ARG0 (s9g / 巨擎
            :mod (s9kj / 科技)
            :ARG2-of (s9inc / include-91
                :ARG1 (s9and / and
                    :op1 (s9ms / company
                        :name (s9msn / name :op1 "微软"))
                    :op2 (s9gg / company
                        :name (s9ggn / name :op1 "Google"))
                    :op3 (s9dd / 等))))
        :ARG1 (s9j / 竞逐-01
            :ARG0 s9g
            :ARG1 (s9p / 平台
                :mod (s9dw / 对话)
                :mod (s9ai / 智能
                    :mod (s9rg / 人工)))
            :aspect activity)
        :mod (s9lx / 陆续)
        :aspect activity)
    :op2 (s9fb / 发布-01
        :ARG0 (s9ap / company
            :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9ch / 产品
            :mod (s9xx / 新)
            :mod (s9xg / 相关))
        :place (s9sh / 上
            :op1 (s9dh / 大会
                :mod (s9kf / 开发商)))
        :mod (s9jd / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10m / multi-sentence
    :snt1 (s10sub / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10ap / company
                :name (s10apn / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :mod (s10d / distance-quantity
                    :quant 15
                    :unit (s10ct / 吋))
                :part-of (s10pb / product
                    :name (s10pbn / name :op1 "MacBook" :op2 "Air")
                    :mod (s10el / 电脑
                        :mod (s10bk / 笔记本)
                        :mod (s10gr / 个人)
                        :mod (s10xq / 型
                            :mod (s10qq / 轻薄)))))
            :ord (s10or / ordinal-entity :value 1)
            :mod (s10h / 还)
            :aspect performance)
        :ARG2 (s10g / 更新-01
            :ARG1 (s10os / 操作系统
                :mod (s10pt / 平台)
                :mod (s10ge / 各个))
            :mod (s10nd / 年度)
            :aspect habitual))
    :snt2 (s10and / and
        :op1 (s10yx / 一样-02
            :ARG0 s10v
            :ARG1 (s10oth / product
                :mod (s10mac / Mac)
                :mod (s10qt / 其他)
                :ARG1-of (s10fa / 发布-01
                    :temporal (s10wk / date-entity
                        :weekday (s10wk2 / 星期一))
                    :mod (s10xn / 新)
                    :aspect performance)))
        :op2 (s10ys / 研发-01
            :ARG0 s10ap
            :ARG1 (s10cpu / 处理器
                :quant (s10qa / 全部))
            :mod (s10zz / 自主)
            :aspect performance)
        :op3 (s10ins / instead-of-91
            :ARG1 s10ys
            :ARG2 (s10tp / 提供-01
                :ARG0 (s10intel / company
                    :name (s10inn / name :op1 "英特尔")
                    :mod (s10mk / 制造商
                        :mod (s10cp2 / 处理器)))
                :ARG1 s10cpu
                :polarity -
                :aspect performance))
        :op4 (s10dx / 下挫-01
            :ARG0 (s10sp / 股价
                :possessor s10intel)
            :ARG1 (s10pc2 / percentage-entity :value 4.6)
            :temporal (s10dd / 当日)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :overlap s1f)
        (s1t :overlap s1g)
        (s1t :after s2t)
        (document-creation-time :before s2dt)
        (s2dt :overlap s2t)
        (document-creation-time :overlap s3sj)
        (s3sj :overlap s3p2)
        (s3sj :overlap s3e)
        (s3e :overlap s3z)
        (document-creation-time :overlap s4a)
        (s4a :overlap s4k)
        (s4a :overlap s4l)
        (s4a :overlap s4op)
        (document-creation-time :before s4z)
        (document-creation-time :overlap s5p)
        (s5p :overlap s5b)
        (s5b :overlap s5r)
        (s5r :overlap s5yf)
        (s5r :overlap s5bu)
        (s5bu :overlap s5op)
        (document-creation-time :after s6ch)
        (s6ch :overlap s6l)
        (document-creation-time :overlap s6t)
        (document-creation-time :overlap s6id)
        (document-creation-time :overlap s7zd)
        (s7zd :overlap s7zq)
        (s7zd :overlap s7zc)
        (document-creation-time :overlap s7tm)
        (s7tm :overlap s7zd)
        (document-creation-time :before s7y)
        (s7y :overlap s7ac)
        (document-creation-time :before s7ts)
        (s7ts :overlap s7sm)
        (s7sm :after s7jd)
        (document-creation-time :before s7jd)
        (document-creation-time :overlap s7dj)
        (document-creation-time :before s8dr)
        (s8dr :overlap s8f)
        (document-creation-time :before s8wk)
        (s8wk :overlap s8sh)
        (document-creation-time :before s8t)
        (s8f :before s8t)
        (s8f :overlap s8b)
        (s8f :overlap s8zz)
        (document-creation-time :before s8q)
        (s8zz :overlap s8q)
        (document-creation-time :before s9fb)
        (document-creation-time :overlap s9t)
        (s9t :overlap s9j)
        (document-creation-time :before s10t)
        (document-creation-time :overlap s10g)
        (document-creation-time :overlap s10yx)
        (document-creation-time :overlap s10ys)
        (s10ys :overlap s10tp)
        (document-creation-time :before s10wk)
        (s10wk :overlap s10fa)
        (document-creation-time :before s10dd)
        (s10dd :overlap s10dx))
    :modal ((root :modal author)
        (author :full-affirmative s1t)
        (author :full-affirmative s1f)
        (author :full-affirmative s1g)
        (author :full-affirmative s2t)
        (author :full-affirmative s3sj)
        (author :full-affirmative s3p2)
        (author :full-affirmative s3e)
        (author :neutral-affirmative s3z)
        (author :full-affirmative s4a)
        (author :neutral-affirmative s4k)
        (author :neutral-affirmative s4l)
        (author :neutral-affirmative s4op)
        (author :full-affirmative s5p)
        (author :full-affirmative s5b)
        (author :neutral-affirmative s5r)
        (author :full-affirmative s5yf)
        (author :full-affirmative s5bu)
        (author :full-affirmative s5op)
        (author :full-affirmative s6t)
        (author :full-affirmative s6l)
        (author :full-affirmative s6id)
        (author :full-affirmative s7zd)
        (author :full-affirmative s7zq)
        (author :full-affirmative s7zc)
        (author :full-affirmative s7ac)
        (author :full-affirmative s7sm)
        (author :full-affirmative s7ts)
        (author :full-affirmative s7jd)
        (author :full-affirmative s7dj)
        (author :full-affirmative s8f)
        (author :full-affirmative s8t)
        (author :full-affirmative s8b)
        (author :full-affirmative s8sh)
        (author :full-affirmative s8zz)
        (author :full-affirmative s9t)
        (author :full-affirmative s9j)
        (author :full-negative s9fb)
        (author :full-affirmative s10t)
        (author :full-affirmative s10g)
        (author :full-affirmative s10yx)
        (author :full-affirmative s10ys)
        (author :full-negative s10tp)
        (author :full-affirmative s10dx)
        (author :full-affirmative s10fa))
    :coref ((s1t :same-event s2t)
        (s1t :same-event s8t)
        (s1p :same-entity s2p)
        (s1d :same-entity s2d)
        (s2p :same-entity s4ap)
        (s4ap :same-entity s5ap)
        (s5ap :same-entity s6p)
        (s6p :same-entity s8ap)
        (s8ap :same-entity s9ap)
        (s9ap :same-entity s10ap)
        (s2d :same-entity s3d)
        (s3d :same-entity s4tk)
        (s4tk :same-entity s5tk)
        (s5tk :same-entity s6d)
        (s6d :same-entity s8d)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(and
    :op1 (s1t / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1p / product
            :name (s1pn / name :op1 "Apple" :op2 "Vision" :op3 "Pro")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1d / 装置
                    :mod (s1x / 现实
                        :mod (s1g / 增强-01 :aspect state))
                    :ord (s1o / ordinal-entity :value 1)
                    :possessor s1c)))
        :aspect performance)
    :op2 (s1q / 定价-01
        :ARG0 s1p
        :ARG1 (s1m / monetary-quantity :quant 3499 :unit (s1u / 美元))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2cn / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2pn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2sh / 上
        :op1 (s2a / 活动
            :temporal (s2d / date-entity
                :weekday (s2w / 星期一)
                :timezone (s2tz / 时间
                    :mod (s2x / 西岸
                        :mod (s2co / country
                            :name (s2con / name :op1 "美国")))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(and
    :op1 (s3s / 搭载-01
        :ARG0 (s3h / 显示器
            :mod (s3hd / 头戴))
        :ARG1 (and
            :op1 (s3x / 传感器
                :quant 5
                :unit (s3xu / 个))
            :op2 (s3j / 镜头
                :quant 12
                :unit (s3ju / 个)))
        :aspect performance)
    :op2 (s3p / 配置-01
        :ARG0 s3h
        :ARG1 (s3f / 荧幕
            :quant 1
            :unit (s3fu / 面)
            :mod (s3k / 4K))
        :ARG2 (s3e / 眼睛
            :quant 2
            :unit (s3eu / 个))
        :mod (各)
        :aspect performance)
    :op3 (s3x2 / exist-91
        :ARG1 (s3zm / 正面
            :part-of s3h)
        :ARG2 (s3r / 荧幕
            :quant 1
            :unit (s3ru / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3y / 眼部
                    :possessor (s3yu / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(and
    :op1 (s4s / 相同-01
        :ARG0 (and
            :op1 (s4r / 传闻
                :temporal (早前))
            :op2 (s4c / 控制-01
                :ARG0 (s4h / 头盔)
                :instrument (s4i / and
                    :op1 (s4y1 / 眼球)
                    :op2 (s4y2 / 手部)
                    :op3 (s4y3 / 语音))
                :aspect performance))
        :aspect state)
    :op2 (and
        :op1 (s4l / 连线-01
            :ARG0 s4h
            :aspect performance)
        :op2 (s4o / 操作-01
            :ARG0 s4h
            :ARG1 (s4dn / 电脑
                :mod (s4pd / product
                    :name (s4mn / name :op1 "Mac"))
                :possessor (s4co / company
                    :name (s4cn / name :op1 "苹果")))
            :aspect performance)))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5m / 处理器
            :mod (M2)
            :possessor (s5co / company
                :name (s5cn / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 s5co
        :ARG1 (s5rr / 减少-01
            :ARG0 (s5r / 处理器
                :mod (R1)
                :ARG1-of (s5rd / 研发-01
                    :mod (专门)
                    :mod (新)
                    :aspect performance))
            :ARG1 (s5bu / 不适-01
                :ARG0 (s5u / 用家)
                :temporal (时
                    :op1 (s5o / 操作-01
                        :ARG0 s5u
                        :aspect activity))
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(and
    :op1 (s6z / 指-02
        :ARG0 (s6c / company
            :name (s6cn / name :op1 "苹果"))
        :ARG1 (s6sh / 上市-01
            :ARG0 (s6h / 显示器
                :mod (s6hd / 头戴))
            :place (s6us / country
                :name (s6un / name :op1 "美国"))
            :temporal (初
                :op1 (s6my / 明年))
            :aspect process)
        :aspect performance)
    :op2 (s6id / identity-91
        :ARG1 (s6j / 价格)
        :ARG2 (s6m / monetary-quantity
            :quant 3499
            :unit (s6mu / 美元))
        :aspect state))

# ::snt 7
# sentence level graph:
(and
    :op1 (s7z / 主导-01
        :ARG0 (s7m / company
            :name (s7mn / name :op1 "Meta")
            :ARG0-of (s7g / 收购-01
                :ARG1 (s7o / company
                    :name (s7on / name :op1 "Oculus"))
                :temporal (s7y / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7mk / 市场
            :mod (s7h / 头盔
                :mod (and
                    :op1 (s7vr / 现实
                        :mod (虚拟)
                        :mod (VR))
                    :op2 (s7ar / 现实
                        :mod (s7zz / 增强-01 :aspect state)
                        :mod (AR)))))
        :temporal (目前)
        :aspect state)
    :op2 (consecutive
        :op1 (s7e / 售卖-01
            :ARG0 s7m
            :ARG1 (s7q / product
                :name (s7qn / name :op1 "Quest" :op2 "Pro")
                :ARG1-of (s7id1 / identity-91
                    :ARG2 (s7t / 头盔
                        :possessor s7m
                        :mod (级
                            :mod (高端)))))
            :other-role (s7mo / monetary-quantity
                :quant 1500
                :unit (s7mu / 美元))
            :temporal (时
                :op1 (s7ti / 推出-01
                    :ARG1 s7q
                    :place (s7us / country
                        :name (s7un / name :op1 "美国"))
                    :mod (刚)
                    :aspect performance))
            :aspect performance)
        :op2 (s7j / 降价-01
            :ARG1 s7q
            :end-state (s7m2 / monetary-quantity
                :quant 999
                :unit (s7mu2 / 美元))
            :aspect performance))
    :op3 (s7d / 定价-01
        :ARG0 (s7l / product
            :name (s7ln / name :op1 "Quest" :op2 "3")
            :ARG1-of (s7id2 / identity-91
                :ARG2 (s7pd / 产品
                    :mod (款
                        :mod (最新))
                    :ARG0-of (s7zx / 针对-01
                        :ARG1 (s7pm / 市场
                            :mod (普及))))))
        :ARG1 (s7mz / monetary-quantity
            :quant 500
            :unit (s7mu3 / 美元))
        :mod (则)
        :aspect performance))

# ::snt 8
# sentence level graph:
(and
    :op1 (s8dn / 下跌-01
        :ARG0 (s8sp / 股价
            :possessor (s8co / company
                :name (s8cn / name :op1 "苹果")))
        :start (s8gx / 高位
            :mod (s8mq / monetary-quantity
                :quant 184
                :unit (s8mu / 美元))
            :temporal (s8dat / 当日))
        :temporal (后
            :op1 (s8ap / 推出-01
                :ARG1 (s8pv / product
                    :name (s8pvn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8sh / 收市-00
        :ARG1 (s8mq2 / monetary-quantity
            :quant 179.58
            :unit (s8yu / 元))
        :temporal (s8wd / date-entity
            :weekday (s8wk / 星期一))
        :aspect performance)
    :op3 (s8dd / 跌-01
        :ARG0 s8sp
        :ARG1 (s8pct / percentage-entity :value 0.8)
        :ARG2 (s8ri / 日
            :mod (前)
            :quant 1)
        :aspect performance))

# ::snt 9
# sentence level graph:
(and
    :op1 (s9i / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (科技)
            :ARG2-of (include-91
                :ARG1 (and
                    :op1 (s9mw / company
                        :name (s9mwn / name :op1 "微软"))
                    :op2 (s9g / company
                        :name (s9gn / name :op1 "Google"))
                    :op3 (s9dg / 等))))
        :ARG1 (s9k / 竞逐-01
            :ARG0 s9j
            :ARG1 (s9p / 平台
                :mod (对话
                    :mod (智能
                        :mod (人工)))))
        :mod (陆续)
        :aspect performance)
    :op2 (s9f / 发布-01
        :ARG0 (s9co / company
            :name (s9con / name :op1 "苹果"))
        :ARG1 (s9x / 产品
            :mod (新)
            :mod (相关))
        :place (s9sh / 上
            :op1 (s9dh / 大会
                :mod (开发商)))
        :mod (就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(multi-sentence
    :snt1 (subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10c / company
                :name (s10cn / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10u / 吋)
                :mod (s10pr / product
                    :name (s10pn / name :op1 "MacBook" :op2 "Air")
                    :ARG1-of (s10id / identity-91
                        :ARG2 (s10d / 电脑
                            :mod (笔记本)
                            :mod (个人)
                            :mod (型
                                :mod (轻薄))))))
            :ord (s10o / ordinal-entity :value 1)
            :mod (还)
            :aspect performance)
        :ARG2 (s10up / 更新-01
            :ARG0 s10c
            :ARG1 (s10os / 操作系统
                :mod (平台)
                :mod (各个))
            :mod (年度)
            :aspect performance))
    :snt2 (and
        :op1 (s10rs / resemble-91
            :ARG1 (s10nv / 版本
                :mod (新)
                :mod s10pr)
            :ARG2 (s10mc / 产品
                :mod (Mac)
                :mod (其他)
                :ARG1-of (s10fb / 发布-01
                    :temporal (s10wd / date-entity
                        :weekday (s10wk / 星期一))
                    :mod (新)
                    :aspect performance))
            :aspect state)
        :op2 (s10r / 研发-01
            :ARG0 s10c
            :ARG1 (s10pc / 处理器
                :mod (全部))
            :mod (自主)
            :aspect performance)
        :op3 (instead-of-91
            :ARG1 s10r
            :ARG2 (s10p / 提供-01
                :ARG0 (s10in / company
                    :name (s10inn / name :op1 "英特尔")
                    :ARG1-of (s10id2 / identity-91
                        :ARG2 (s10zz / 制造商
                            :mod (处理器))))
                :ARG1 s10pc
                :aspect performance))
        :op4 (s10xia / 下挫-01
            :ARG0 (s10gu / 股价
                :possessor s10in
                :temporal (s10dd / 当日))
            :ARG1 (s10pc2 / percentage-entity :value 4.6)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1q)
               (s1t :overlap s1g)
               (s1t :overlap s2f)
               (document-creation-time :before s2d)
               (s2d :overlap s2f)
               (document-creation-time :overlap s3s)
               (s3s :overlap s3p)
               (s3s :overlap s3x2)
               (s3x2 :overlap s3z)
               (document-creation-time :overlap s4s)
               (s4s :overlap s4c)
               (s4s :overlap s4l)
               (s4s :overlap s4o)
               (document-creation-time :before s5b)
               (s5b :overlap s5p)
               (s5b :overlap s5rr)
               (s5b :overlap s5rd)
               (s5b :overlap s5bu)
               (s5b :overlap s5o)
               (document-creation-time :before s6z)
               (s6z :after s6sh)
               (s6sh :overlap s6id)
               (document-creation-time :overlap s7z)
               (s7z :overlap s7g)
               (document-creation-time :before s7y)
               (s7y :overlap s7g)
               (s7z :overlap s7id1)
               (s7z :overlap s7id2)
               (document-creation-time :before s7ti)
               (s7ti :overlap s7e)
               (s7e :after s7j)
               (document-creation-time :overlap s7d)
               (s7d :overlap s7zx)
               (document-creation-time :before s8dn)
               (s8dn :before s8ap)
               (document-creation-time :before s8wd)
               (s8wd :overlap s8sh)
               (s8dn :overlap s8sh)
               (s8dn :overlap s8dd)
               (document-creation-time :before s8dat)
               (s8dat :overlap s8dn)
               (document-creation-time :overlap s9i)
               (s9i :overlap s9k)
               (s9i :overlap s9f)
               (document-creation-time :before s10t)
               (s10t :overlap s10up)
               (s10t :overlap s10rs)
               (document-creation-time :before s10wd)
               (s10wd :overlap s10fb)
               (s10r :overlap s10p)
               (document-creation-time :before s10dd)
               (s10dd :overlap s10xia))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1q)
            (author :full-affirmative s1g)
            (author :full-affirmative s1i)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3p)
            (author :full-affirmative s3x2)
            (author :neutral-affirmative s3z)
            (author :full-affirmative s4s)
            (author :neutral-affirmative s4c)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5p)
            (author :full-affirmative s5b)
            (author :neutral-affirmative s5rr)
            (author :full-affirmative s5rd)
            (author :full-affirmative s5bu)
            (author :full-affirmative s5o)
            (author :full-affirmative s6z)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6id)
            (author :full-affirmative s7z)
            (author :full-affirmative s7g)
            (author :full-affirmative s7e)
            (author :full-affirmative s7ti)
            (author :full-affirmative s7j)
            (author :full-affirmative s7d)
            (author :full-affirmative s7id1)
            (author :full-affirmative s7id2)
            (author :full-affirmative s7zx)
            (author :full-affirmative s8dn)
            (author :full-affirmative s8ap)
            (author :full-affirmative s8sh)
            (author :full-affirmative s8dd)
            (author :full-affirmative s9i)
            (author :full-affirmative s9k)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10up)
            (author :full-affirmative s10rs)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10r)
            (author :full-affirmative s10p)
            (author :full-affirmative s10id)
            (author :full-affirmative s10id2)
            (author :full-affirmative s10xia))
    :coref ((s1p :same-entity s2p)
            (s1c :same-entity s2c)
            (s2p :same-entity s3h)
            (s3h :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6h)
            (s2c :same-entity s4co)
            (s4co :same-entity s5co)
            (s5co :same-entity s6c)
            (s6c :same-entity s8co)
            (s8co :same-entity s9co)
            (s9co :same-entity s10c)
            (s2p :same-entity s8pv)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 推出-01 :ARG1 装置; 装置 :mod 增强; 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; identity-91 :ARG1 装置; identity-91; identity-91 :ARG2 product; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: 推出-01 :ARG1 product; product :mod 装置; 装置 :mod 现实; 增强-01 :ARG1 现实; 增强-01; 增强-01 :aspect state; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 装置 :possessor company; 定价-01 :ARG0 product; 定价-01; 定价-01 :ARG1 monetary-quantity; 定价-01 :aspect state
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 发布-01 :place 活动; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 发布-01 :place 上; 上; 上 :op1 活动; date-entity :timezone 时间; 时间; 时间 :mod 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 眼睛 :unit 个; 个; 配置-01 :aspect state; 配置-01 :mod 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕 ... (2 more)
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; 配置-01 :aspect performance; and :op3 exist-91; exist-91; exist-91 :ARG1 正面; 显示器 :part 正面; exist-91 :ARG2 荧幕; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect state ... (1 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 传闻 :mod 早前; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; name :op2 "电脑"; product :possessor company; and :op2 操作-01; 操作-01 :instrument s4x17 ... (1 more)
  you have, the gold does not: 相同-01 :ARG0 and; and :op1 控制-01; 控制-01 :instrument and; and :op2 连线-01; 连线-01 :ARG0 头盔; 连线-01 :other-role product; product :mod 电脑; 电脑; 电脑 :possessor company; and :op3 操作-01; 操作-01 :ARG0 头盔; 传闻 :temporal 早前
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product; product; product :name name; name ... (12 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :mod M2; M2; 处理器 :possessor company; 表示-01 :ARG0 company; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod R1; R1; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :ARG0 company ... (10 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 上市-01 :aspect process; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; name :op1 "VR"; 现实 :mod 增强; 增强; identity-91 :ARG1 现实; identity-91; identity-91 :ARG2 product; name :op1 "AR"; 主导-01 :aspect performance ... (38 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 增强-01 :ARG1 现实; 增强-01; 增强-01 :aspect state; 现实 :mod AR; AR; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01 ... (39 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元; 报-01 :temporal 收市 ... (4 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :start 高位; 高位 :quant monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :quant 179.58 ... (11 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :place 大会; 发布-01 :temporal 就
  you have, the gold does not: and-contrast; and-contrast :op1 投入-01; include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and :op3 等; 等; 竞逐-01 :ARG0 巨擎; 竞逐-01 :aspect activity; 投入-01 :aspect activity; and-contrast :op2 发布-01; 发布-01 :place 上; 上; 上 :op1 大会 ... (1 more)
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01 ... (31 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 版本 :mod distance-quantity; distance-quantity; distance-quantity :quant 15; distance-quantity :unit 吋; product :part 版本; product :mod 电脑; 电脑 :mod 个人; 电脑 :mod 型; 型 ... (35 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (document-creation-time :before 指-02(s6)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)) ... (23 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (推出-01(s1) :overlap 增强-01(s1)); (author :full-affirmative 定价-01(s1)); (author :full-affirmative 增强-01(s1)); (推出-01(s1) :after 发布-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (推出-01(s1) :same-event 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap exist-91(s3)); (exist-91(s3) :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 相同-01(s4)); (相同-01(s4) :overlap 控制-01(s4)); (相同-01(s4) :overlap 连线-01(s4)); (相同-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 早前(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (配有-01(s5) :overlap 表示-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (减少-01(s5) :overlap 研发-01(s5)) ... (57 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 推出-01 :ARG1 装置; 装置 :mod 增强; 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; identity-91 :ARG1 装置; identity-91 :ARG2 product; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: None; None :op1 推出-01; 推出-01 :ARG1 product; identity-91 :ARG1 product; identity-91 :ARG2 装置; 装置 :mod 现实; 现实 :mod 增强-01; 增强-01; 增强-01 :aspect state; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 装置 :possessor company; None :op2 定价-01 ... (4 more)
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 发布-01 :place 活动; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 发布-01 :place 上; 上; 上 :op1 活动; date-entity :timezone 时间; 时间; 时间 :mod 西岸; 西岸 :mod country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: and; and :op1 搭载-01; 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; and; and :op1 传感器; and :op2 镜头; 搭载-01 :aspect state; and :op2 配置-01; 荧幕 :affectee 眼睛; 配置-01 :aspect state; 配置-01 :mod 各; 各; and :op3 have-91 ... (8 more)
  you have, the gold does not: None; None :op1 搭载-01; 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 None; 搭载-01 :aspect performance; None :op1 传感器; None :op2 镜头; None :op2 配置-01; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 配置-01 :mod None; None; 配置-01 :aspect performance; None :op3 exist-91 ... (8 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and; and :op1 相同-01; 相同-01 :ARG1 传闻; 传闻 :mod 早前; 早前; and :op2 控制-01; 控制-01 :ARG1 头盔; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and; and :op1 眼球; and :op2 手部; and :op3 语音 ... (13 more)
  you have, the gold does not: None; None :op1 相同-01; 相同-01 :ARG0 None; None :op1 传闻; 传闻 :temporal None; None; None :op2 控制-01; 控制-01 :ARG0 头盔; 控制-01 :instrument s4and; s4and; s4and :op1 眼球; s4and :op2 手部; s4and :op3 语音; 控制-01 :aspect performance ... (11 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: and; and :op1 配有-01; 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; and :op2 表示-01; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product ... (19 more)
  you have, the gold does not: None; None :op1 配有-01; 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :mod None; None; 处理器 :possessor company; None :op2 表示-01; 表示-01 :ARG0 company; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod None; None ... (16 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 上市-01 :temporal 初; 初; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: None; None :op1 指-02; 上市-01 :temporal None; None; None :op1 明年; 上市-01 :aspect process; 指-02 :aspect performance; None :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: and; and :op1 主导-01; 收购-01 :time time; time; time :year 2014; 头盔 :mod and; and; and :op1 现实; 现实 :mod 虚拟; 虚拟; identity-91 :ARG1 现实; identity-91 :ARG2 product; name :op1 "VR"; and :op2 现实 ... (53 more)
  you have, the gold does not: None; None :op1 主导-01; 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 头盔 :mod None; 主导-01 :temporal None; None; 主导-01 :aspect state; None :op1 现实; 现实 :mod None; None; 现实 :mod None; None ... (56 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (8 more)
  you have, the gold does not: None; None :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :start 高位; 高位 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 下跌-01 :temporal None; None; None :op1 推出-01; 推出-01 :aspect performance; None :op2 收市-00 ... (15 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 巨擎 :example and; and; and :op1 company; and :op2 company; 巨擎 :mod 科技; 科技; 平台 :mod 对话; 对话; 平台 :mod 智能; 智能; 智能 :mod 人工; 人工 ... (12 more)
  you have, the gold does not: None; None :op1 投入-01; 巨擎 :mod None; None; None :ARG2 巨擎; None; None :ARG1 None; 竞逐-01 :ARG0 巨擎; 平台 :mod None; None; None :mod None; None; None :mod None; None ... (18 more)
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and; and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 电脑 :mod 笔记本; 笔记本; 笔记本 :mod 个人; 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01 ... (50 more)
  you have, the gold does not: None; None :snt1 None; None; None :ARG1 推出-01; 推出-01 :ARG1 版本; 版本 :mod product; identity-91 :ARG1 product; identity-91; identity-91 :ARG2 电脑; 电脑 :mod None; None; 电脑 :mod None; None; 电脑 :mod None ... (60 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)) ... (24 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (推出-01(s1) :overlap 增强-01(s1)); (author :full-affirmative 定价-01(s1)); (author :full-affirmative 增强-01(s1)); (author :full-affirmative identity-91(s1)); (推出-01(s1) :overlap 发布-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (product(s1) :same-entity product(s2)); (company(s1) :same-entity company(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap exist-91(s3)); (exist-91(s3) :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 相同-01(s4)); (相同-01(s4) :overlap 控制-01(s4)); (相同-01(s4) :overlap 连线-01(s4)); (相同-01(s4) :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (显示器(s3) :same-entity 头盔(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :overlap 配有-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (表示-01(s5) :overlap 研发-01(s5)); (表示-01(s5) :overlap 不适-01(s5)) ... (53 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / 政府
        :mod (s1c / country
            :name (s1n / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1z / 中央)
        :ord (s1o / ordinal-entity :value 1)
        :temporal (s1y / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1x / 振兴-01
                    :ARG1 (s1v / 乡村)
                    :aspect state))
            :aspect performance)
        :ARG0-of (s1p / 提及-01
            :ARG1 (s1i / 整治-01
                :ARG1 (s1j / 问题
                    :mod (s1k / 彩礼
                        :mod (s1l / 天价)))
                :place (s1h / 农村)
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2f / 发布-01
        :ARG0 (s2g / 政府
            :quant (部分)
            :mod (地方))
        :ARG1 (s2w / 文件)
        :temporal (之前)
        :mod (也)
        :aspect performance)
    :op2 (s2i / 禁止-01
        :ARG0 s2g
        :ARG1 (s2j / 收取-01
            :ARG0 s2g
            :ARG1 (s2k / 彩礼
                :mod (天价))
            :aspect performance)
        :aspect performance)
    :op3 (s2q / 要求-02
        :ARG0 s2g
        :ARG2 (s2n / 摒弃-01
            :ARG0 s2g
            :ARG1 (s2o / 习俗
                :ARG0-of (s2p / 落后-01
                    :aspect state)))
            :aspect process)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3j / 记者
        :mod (s3nw / newspaper
            :name (s3nn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3p / person
        :refer-person 2nd)
    :ARG2 (s3l / 了解-01
        :ARG0 s3p
        :ARG1 (s3q / 情况
            :mod (实际)
            :topic (s3r / 彩礼
                :mod (s3c / country
                    :name (s3cn / name :op1 "中国"))))
        :aspect process)
    :topic (s3x / 专题
        :mod (新闻)
        :mod (本期))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4pl / 民间
            :op1 (s4c / country
                :name (s4n / name :op1 "中国")))
        :ARG2 (s4x / 习俗
            :quant 1
            :unit (种))
        :aspect state)
    :op2 (s4g / 给予-01
        :ARG0 (s4xl / 新郎)
        :ARG1 (s4o / or
            :op1 (s4cy / 财产
                :quant (部分))
            :op2 (s4sh / 首饰))
        :ARG2 (s4nv / 新娘)
        :temporal (s4m / 结婚-01
            :ARG0 (s4pp / 人
                :refer-number plural
                :mod (男女))
            :aspect performance)
        :purpose (s4zw / 作为-02
            :ARG1 s4o
            :ARG2 (s4lj / 聘礼
                :purpose s4m)
            :aspect state)
        :aspect state)
    :op3 (s4t / 称-01
        :ARG1 s4x
        :ARG2 (s4cl / 彩礼)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5cl / 彩礼)
    :ARG2 (s5r / 人
        :quant 2
        :mod (夫妻))
    :temporal (s5h / 后
        :op1 (s5jh / 结婚-01
            :aspect performance))
    :mod (通常)
    :purpose (s5y / 用于-01
        :ARG1 s5cl
        :ARG2 (s5g / 购置-01
            :ARG1 (s5o / or
                :op1 (s5jj / 家具)
                :op2 (s5yp / 用品
                    :mod (生活)))
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :polarity -
        :ARG1 (s6c / 彩礼
            :place (s6d / 地区
                :ARG0-of (s6bt / 不同-01
                    :aspect state)))
        :mod (通常)
        :aspect state)
    :op2 (s6jd / 决定-01
        :ARG0 (s6nf / 女方)
        :ARG1 (s6jn / 金额)
        :temporal (s6qq / 前
            :op1 (s6jh / 结婚-01
                :aspect performance))
        :reason (s6sh / 视-01
            :ARG0 s6nf
            :ARG1 (s6tj / 条件
                :possessor (s6nm / 男方))
            :aspect performance)
        :mod (也)
        :aspect performance)
    :op3 (s6xz / 出现-01
        :ARG1 (s6xi / 习俗)
        :place (s6dq / 地区
            :quant (大部分)
            :part-of (s6cn / country
                :name (s6nn / name :op1 "中国")))
        :mod (均)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG2 (s7d / 导致-01
        :ARG0 (s7ad / and
            :op1 (s7e / 出现-01
                :ARG1 (s7f / 现象
                    :mod (s7g / 萎缩-01
                        :ARG0 (s7h / 人口)))
                :aspect performance)
            :op2 (s7i / 均匀-01
                :polarity -
                :ARG1 (s7j / 比例
                    :mod (男女))
                :aspect state))
        :ARG1 (s7k / 困难-01
            :ARG1 (s7l / 结婚-01
                :place (s7c / country
                    :name (s7n / name :op1 "中国"))
                :aspect performance)
            :degree intensifier
            :aspect state)
        :temporal (s7nn / 近年)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8e / 促使-01
        :ARG0 (s8c / 情况
            :refer-number plural)
        :ARG1 (s8f / 费用
            :mod (s8g / 彩礼))
        :ARG2 (s8h / 飙升-01
            :ARG0 s8f
            :aspect performance)
        :aspect performance)
    :op2 (s8i / 达到-01
        :ARG0 (s8j / 彩礼
            :mod (平均)
            :place (s8k / 地区
                :quant (部分)))
        :ARG1 (s8l / monetary-quantity
            :quant 140000
            :unit (元)
            :ARG1-of (s8n / 惊人-01))
        :aspect performance)
    :op3 (s8o / 出现-01
        :mod (甚至)
        :ARG1 (s8q / 情况
            :topic (s8x / have-condition-91
                :ARG1 (s8u / 拒绝-01
                    :ARG0 (s8p / 家属
                        :mod (女方))
                    :ARG1 (s8v / 结婚-01
                        :ARG0 (s8w / 人
                            :refer-number plural
                            :mod (男女))
                        :aspect performance)
                    :aspect performance)
                :ARG2 (s8r / 要求-02
                    :ARG0 s8p
                    :ARG2 (s8g2 / 给予-01
                        :ARG0 (s8sm / 男方)
                        :ARG1 (s8t / 钱
                            :mod s8g
                            :mod (至少)
                            :quant 500000
                            :unit (元))
                        :aspect performance)
                    :aspect performance)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府
            :mod (s9c / country
                :name (s9cn / name :op1 "中国")))
        :ARG1 (s9ck / 彩礼
            :mod (天价))
        :ARG2 (s9ch / 陋习)
        :aspect state)
    :op2 (s9kq / 开始-01
        :ARG1 (s9z / 治理-01
            :ARG0 s9g
            :ARG1 s9ck
            :manner (逐步)
            :aspect process)
        :temporal (后
            :op1 (s9jy / 进入-01
                :ARG1 (s9y / date-entity :year 2000)
                :aspect performance))
        :mod (便)
        :aspect performance)
    :op3 (s9d / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (中央)
            :ord (ordinal-entity :value 1)
            :temporal (date-entity :year 2023)
            :ARG0-of (s9x / 提及-01
                :ARG1 (s9i / 整治-01
                    :ARG1 (s9p / 问题
                        :mod s9ck)
                    :place (农村)
                    :aspect process)
                :aspect performance))
        :temporal (s9dt / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10j / 健全-01
        :ARG1 (s10t / 体系
            :mod (s10z / 治理-01
                :place (s10v / 乡村))
            :ARG1-of (s10l / 领导-01
                :ARG0 (s10o / 组织
                    :mod (党))
                :aspect state))
        :aspect state)
    :op2 (s10jq / 加强-01
        :ARG1 (s10js / 建设-01
            :ARG1 (s10w / 文明
                :mod (精神)
                :place (农村)))
        :aspect process)
    :op3 (s10dt / 带头-01
        :ARG0 (s10ag / and
            :op1 (s10dy / 党员)
            :op2 (s10gb / 干部))
        :ARG1 (s10sf / 示范-01
            :ARG0 s10ag
            :aspect process)
        :aspect process)
    :op4 (s10kz / 开展-01
        :ARG1 (s10zl / 治理-02
            :ARG1 (s10wt / 问题
                :mod (突出)
                :mod (领域
                    :mod (重点)
                    :example (and
                        :op1 (s10cl / 彩礼
                            :mod (高价))
                        :op2 (s10cb / 操办-01
                            :manner (大))
                        :op3 (等))))
            :mod (专项)
            :aspect process)
        :aspect process)
    :op5 (s10tj / 推进-01
        :ARG1 (s10gg / 改革-01
            :ARG1 (s10xs / 习俗
                :mod (丧葬)
                :place (农村))
            :aspect process)
        :aspect process)
    :op6 (s10yj / 意见
        :ARG0 (s10gy / government-organization
            :name (s10gn / name :op1 "中共" :op2 "中央" :op3 "国务院"))
        :topic (s10zh / 做好-01
            :ARG1 (s10gz / 工作
                :mod (重点)
                :ARG1-of (s10zj / 推进-01
                    :ARG1 (s10zx / 振兴-01
                        :ARG1 (s10zv / 乡村))
                    :mod (全面)
                    :aspect process))
            :temporal (date-entity :year 2023)
            :aspect process)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府
            :mod (地方))
        :ARG1 (s11w / 文件)
        :temporal (之前)
        :mod (也)
        :aspect performance)
    :op2 (s11hd / 举行-01
        :ARG0 s11g
        :ARG1 (s11xg / 活动
            :mod (相关))
        :aspect performance)
    :op3 (s11j / 禁止-01
        :ARG0 s11g
        :ARG1 (s11sh / 收取-01
            :ARG0 (s11nv / 女方)
            :ARG1 (s11cl / 彩礼
                :mod (天价))
            :aspect performance)
        :aspect performance)
    :op4 (s11ju / 举办-01
        :ARG0 s11g
        :ARG1 (s11hl / 婚礼
            :mod (集体)
            :place (s11tg / 体育馆))
        :mod (并)
        :aspect performance)
    :op5 (s11y / 要求-02
        :ARG0 s11g
        :ARG1 s11nv
        :ARG2 (s11qz / 签署-01
            :ARG0 s11nv
            :ARG1 (s11cn / 承诺书
                :mod (公开))
            :aspect performance)
        :purpose (s11zd / 抵制-01
            :ARG1 s11cl
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12h / 回复-03
            :ARG0 (s12w / 网民
                :quant (大部分))
            :ARG1 (s12lw / 留言
                :mod (相关))
            :place (s12xf / 下方
                :op1 s12lw)
            :aspect performance)
        :op2 (s12r / 认为-01
            :ARG0 s12w
            :ARG1 (s12an / and
                :op1 (s12bm / 本末倒置-01
                    :ARG1 (s12ju / 举措
                        :refer-number singular
                        :refer-person 3rd)
                    :aspect state)
                :op2 (s12gl / 管理-01
                    :ARG1 (s12sx / 思想
                        :mod (重男轻女)
                        :ARG1-of (s12cz / 存在-01
                            :ARG0 (s12mz / 中
                                :op1 (s12mp / 民众))
                            :aspect state))
                    :mod (先)
                    :aspect process))
            :aspect performance))
    :ARG2 (s12d / 得到-01
        :ARG0 s12ju
        :ARG1 (s12kd / 肯定-02
            :ARG0 s12ju)
        :polarity -
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1p)
               (s1f :after s1i)
               (s1f :overlap s1x)
               (s1f :before s2f)
               (s2f :overlap s2i)
               (s2f :overlap s2j)
               (s2f :overlap s2q)
               (s2f :overlap s2n)
               (document-creation-time :overlap s3d)
               (s3d :overlap s3l)
               (document-creation-time :overlap s4e)
               (s4e :overlap s4g)
               (s4e :overlap s4t)
               (s4e :overlap s4zw)
               (s4e :overlap s4m)
               (document-creation-time :overlap s5j)
               (s5j :overlap s5y)
               (s5j :overlap s5g)
               (s5j :before s5jh)
               (document-creation-time :overlap s6y)
               (s6y :overlap s6jd)
               (s6jd :before s6jh)
               (s6jd :overlap s6xz)
               (document-creation-time :overlap s7d)
               (s7d :overlap s7e)
               (s7d :overlap s7k)
               (s7d :overlap s7l)
               (document-creation-time :overlap s7nn)
               (s8e :before s7d)
               (s8e :overlap s8h)
               (s8e :overlap s8i)
               (s8e :overlap s8o)
               (document-creation-time :before s9dt)
               (s9dt :overlap s9d)
               (s9d :overlap s9kq)
               (s9d :overlap s9v)
               (s9d :overlap s9x)
               (s9d :overlap s9i)
               (document-creation-time :overlap s10zh)
               (s10zh :overlap s10j)
               (s10zh :overlap s10jq)
               (s10zh :overlap s10dt)
               (s10zh :overlap s10kz)
               (s10zh :overlap s10tj)
               (document-creation-time :before s11f)
               (s11f :overlap s11hd)
               (s11f :overlap s11j)
               (s11f :overlap s11ju)
               (s11f :overlap s11y)
               (s11f :overlap s11zd)
               (document-creation-time :before s12h)
               (s12h :overlap s12r)
               (s12h :overlap s12d))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1p)
            (author :partial-affirmative s1i)
            (author :full-affirmative s1x)
            (author :full-affirmative s2f)
            (author :full-affirmative s2i)
            (author :full-affirmative s2j)
            (author :full-affirmative s2q)
            (author :full-affirmative s2n)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4m)
            (author :full-affirmative s4t)
            (author :full-affirmative s4zw)
            (author :full-affirmative s5j)
            (author :full-affirmative s5jh)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-affirmative s6y)
            (author :full-affirmative s6jd)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6xz)
            (author :full-affirmative s6jh)
            (author :full-affirmative s7d)
            (author :full-affirmative s7e)
            (author :full-affirmative s7g)
            (author :full-affirmative s7i)
            (author :full-affirmative s7k)
            (author :full-affirmative s7l)
            (author :full-affirmative s8e)
            (author :full-affirmative s8h)
            (author :full-affirmative s8i)
            (author :full-affirmative s8o)
            (author :full-affirmative s8u)
            (author :full-affirmative s8v)
            (author :full-affirmative s8r)
            (author :full-affirmative s8g2)
            (author :full-affirmative s9v)
            (author :full-affirmative s9kq)
            (author :full-affirmative s9z)
            (author :full-affirmative s9jy)
            (author :full-affirmative s9d)
            (author :full-affirmative s9x)
            (author :partial-affirmative s9i)
            (author :full-affirmative s10j)
            (author :full-affirmative s10jq)
            (author :full-affirmative s10dt)
            (author :full-affirmative s10sf)
            (author :full-affirmative s10kz)
            (author :full-affirmative s10zl)
            (author :full-affirmative s10tj)
            (author :full-affirmative s10gg)
            (author :full-affirmative s10zh)
            (author :full-affirmative s10zj)
            (author :full-affirmative s11f)
            (author :full-affirmative s11hd)
            (author :full-affirmative s11j)
            (author :full-affirmative s11sh)
            (author :full-affirmative s11ju)
            (author :full-affirmative s11y)
            (author :full-affirmative s11qz)
            (author :full-affirmative s11zd)
            (author :full-affirmative s12h)
            (author :full-affirmative s12r)
            (author :partial-affirmative s12gl)
            (author :full-affirmative s12bm)
            (author :full-affirmative s12cz)
            (author :full-negative s12d)
            (author :full-affirmative s12kd)
            (author :full-negative s6y)
            (author :full-negative s7i))
    :coref ((s1g :same-entity s9g)
            (s2g :same-entity s11g)
            (s1k :same-entity s2k)
            (s2k :same-entity s3r)
            (s3r :same-entity s4cl)
            (s4cl :same-entity s5cl)
            (s5cl :same-entity s6c)
            (s6c :same-entity s8g)
            (s8g :same-entity s9ck)
            (s9ck :same-entity s11cl)
            (s2o :same-entity s4x)
            (s4x :same-entity s6xi)
            (s7f :same-entity s8c)
            (s1w :same-entity s9w)
            (s9w :same-entity s10yj)
            (s6nf :same-entity s11nv)
            (s6nm :same-entity s8sm)
            (s1p :same-event s9x)
            (s1f :same-event s9d)
            (s1i :same-event s9i)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / 政府
        :mod (s1c / country
            :name (s1n / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1z / 中央)
        :ord (s1o / ordinal-entity :value 1)
        :temporal (s1y / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01 :aspect performance
            :ARG1 (s1r / 任务
                :mod (s1x / 乡村)
                :mod (s1x2 / 振兴)))
        :ARG0-of (s1t / 提及-01 :aspect performance
            :ARG1 (s1x3 / 整治-01 :aspect process
                :ARG1 (s1pb / 问题
                    :mod (s1nc / 农村)
                    :topic (s1tj / 彩礼
                        :mod (s1tj2 / 天价))))))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2e / exist-91 :aspect state
    :mod (也)
    :temporal (前 :mod (此))
    :ARG1 (s2b / 地方)
    :ARG2 (s2f / 发布-01 :aspect performance
        :ARG0 (s2g / 政府 :mod s2b :quant (部分))
        :ARG1 (s2w / 文件
            :ARG0-of (s2j / 禁止-01 :aspect process
                :ARG1 (s2c / 收取-01 :aspect process
                    :ARG1 (s2cl / 彩礼 :mod (天价))))
            :ARG0-of (s2y / 要求-02 :aspect performance
                :ARG2 (s2m / 摒弃-01 :aspect process
                    :ARG1 (s2x / 习俗
                        :ARG1-of (落后-01 :aspect state)
                        :mod (s2d / thing :refer-number singular :refer-person 3rd))))))

# ::snt 3
# sentence level graph:
(s3dai / 带-03 :aspect process
    :ARG0 (s3r / 记者
        :mod (s3n / newspaper
            :name (s3nn / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3p / person :refer-person 2nd)
    :ARG2 (s3l / 了解-01 :aspect process
        :ARG0 s3p
        :ARG1 (s3q / 情况
            :mod (实际)
            :topic (s3cl / 彩礼
                :place (s3c / country
                    :name (s3cn / name :op1 "中国")))))
    :topic (s3t / 专题
        :mod (新闻)
        :mod (本期)))

# ::snt 4
# sentence level graph:
(s4e / exist-91 :aspect state
    :ARG1 (s4m / 民间
        :op1 (s4c / country
            :name (s4n / name :op1 "中国")))
    :ARG2 (s4x / 习俗
        :quant 1
        :unit (种)
        :ARG1-of (s4cc / 称-01 :aspect performance
            :ARG2 (s4cl / 彩礼))
        :topic (s4g / 给予-01 :aspect performance
            :ARG0 (s4xl / 新郎)
            :ARG1 (s4or / or
                :op1 (s4cf / 财产 :quant (部分))
                :op2 (s4sr / 首饰))
            :ARG2 (s4xr / 新娘)
            :temporal (s4jh / 结婚-01 :aspect habitual
                :ARG0 (s4pp / person :refer-person 3rd :refer-number plural))
            :purpose (s4zz / 作为-02 :aspect state
                :ARG0 s4or
                :ARG1 (s4bl / 聘礼
                    :mod (结婚))))))

# ::snt 5
# sentence level graph:
(s5j / 交还-01 :aspect habitual
    :mod (通常)
    :ARG1 (s5cl / 彩礼)
    :ARG2 (s5r / 人 :quant 2 :mod (夫妻))
    :temporal (后 :op1 (婚姻))
    :purpose (s5gm / 购置-01 :aspect process
        :ARG1 (s5or / or
            :op1 (家具)
            :op2 (用品 :mod (生活))))))

# ::snt 6
# sentence level graph:
(and
    :op1 (s6y / 一样-01 :aspect state :polarity -
        :mod (通常)
        :ARG1 (s6cl / 彩礼
            :place (s6d1 / 地区
                :ARG1-of (不同-01 :aspect state))))
    :op2 (s6d / 决定-01 :aspect performance
        :ARG0 (s6nw / 女方)
        :ARG1 (s6je / 金额)
        :temporal (前 :op1 (s6jh / 结婚-01 :aspect habitual))
        :mod (也)
        :manner (s6sh / 视-01 :aspect performance
            :ARG0 s6nw
            :ARG1 (s6tj / 条件
                :possessor (男方))))
    :op3 (s6c / 出现-01 :aspect performance
        :ARG1 (s6xi / 习俗
            :mod (s6th / thing :refer-number singular :refer-person 3rd))
        :place (s6d2 / 地区
            :quant (大部分)
            :part-of (s6pc / country
                :name (s6pcn / name :op1 "中国")))
        :mod (均)))

# ::snt 7
# sentence level graph:
(but-91
    :ARG1 (implicit-predicate)
    :ARG2 (s7d / 导致-01 :aspect performance
        :temporal (来 :op1 (年 :mod (近)))
        :ARG0 (and
            :op1 (s7c / 出现-01 :aspect performance
                :ARG0 (s7cn / country
                    :name (s7cnn / name :op1 "中国"))
                :ARG1 (s7x / 现象
                    :ARG1-of (s7wz / 萎缩-01 :aspect state
                        :ARG0 (人口))))
            :op2 (s7j / 均匀-01 :aspect state :polarity -
                :ARG0 (比例 :mod (男女))))
        :ARG1 (s7k / 困难-01 :aspect state :degree intensifier
            :ARG0 (s7jh / 结婚-01 :aspect habitual
                :place s7cn))))

# ::snt 8
# sentence level graph:
(and
    :op1 (s8p / 促使-01 :aspect performance
        :ARG0 (s8q / 情况 :refer-number plural :refer-person 3rd)
        :ARG1 (s8f / 费用
            :mod (s8cl / 彩礼))
        :ARG2 (s8fs / 飙升-01 :aspect performance
            :ARG0 s8f))
    :op2 (s8d / 达到-01 :aspect performance
        :ARG0 (s8px / 彩礼
            :mod (平均)
            :place (s8dd / 地区 :quant (部分)))
        :ARG1 (s8mq / monetary-quantity :quant 140000 :unit (元)
            :ARG1-of (s8ej / 惊人-01 :aspect state)))
    :op3 (s8ch / 出现-01 :aspect performance
        :mod (甚至)
        :ARG1 (s8c / 情况
            :topic (and
                :op1 (s8y / 要求-02 :aspect performance
                    :ARG0 (s8fj / 家属
                        :mod (女方))
                    :ARG1 (s8m / 男方)
                    :ARG2 (s8g / 给予-01 :aspect process
                        :ARG0 s8m
                        :ARG1 (s8qq / 钱
                            :mod (彩礼)
                            :quant (at-least
                                :op1 (monetary-quantity :quant 500000 :unit (元))))))
                :op2 (s8j / 拒绝-01 :aspect process
                    :ARG0 s8fj
                    :ARG1 (s8jh / 结婚-01 :aspect process
                        :ARG0 (s8pl / person :refer-number plural :refer-person 3rd))
                    :condition (s8g2 / 给予-01 :aspect process :polarity -
                        :ARG0 s8m))))))

# ::snt 9
# sentence level graph:
(and
    :op1 (s9s / 视-02 :aspect state
        :ARG0 (s9g / 政府
            :mod (s9c / country
                :name (s9n / name :op1 "中国")))
        :ARG1 (s9cl / 彩礼 :mod (天价))
        :ARG2 (陋习))
    :op2 (s9kq / 开始-01 :aspect performance
        :mod (便)
        :ARG1 (s9z / 治理-01 :aspect process
            :ARG0 s9g
            :ARG1 s9cl
            :mod (逐步))
        :range (后 :op1 (s9jr / 进入-01 :aspect performance
            :ARG1 (s9y2 / date-entity :year 2000))))
    :op3 (s9fb / 发布-01 :aspect performance
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (中央)
            :ord (ordinal-entity :value 1)
            :temporal (s9y / date-entity :year 2023)
            :ARG0-of (s9tj / 提及-01 :aspect performance
                :ARG1 (s9zz / 整治-01 :aspect process
                    :ARG1 (s9pb / 问题
                        :mod (农村)
                        :topic s9cl))))
        :temporal (s9d / date-entity :year 2023 :month 2)))

# ::snt 10
# sentence level graph:
(s10x / 意见
    :ARG0 (s10o / government-organization
        :name (s10n / name :op1 "中共" :op2 "中央" :op3 "国务院"))
    :topic (s10zh / 做好-01 :aspect process
        :ARG1 (工作
            :mod (重点)
            :mod (全面)
            :topic (s10tjt / 推进-01 :aspect process
                :ARG1 (振兴 :mod (乡村)))
            :temporal (s10d / date-entity :year 2023)))
    :topic (and
        :op1 (s10j / 健全-01 :aspect state
            :ARG1 (体系
                :mod (治理
                    :mod (乡村))
                :ARG1-of (领导-01 :aspect state
                    :ARG0 (组织 :mod (党)))))
        :op2 (s10jq / 加强-01 :aspect process
            :ARG1 (s10ds / 建设-01 :aspect process
                :ARG1 (文明
                    :mod (精神)
                    :mod (农村))))
        :op3 (s10sf / 示范-01 :aspect process
            :ARG0 (and :op1 (党员) :op2 (干部))
            :manner (带头))
        :op4 (s10kz / 开展-01 :aspect process
            :ARG1 (s10zl / 治理-01 :aspect process
                :ARG1 (问题
                    :mod (突出)
                    :mod (专项)
                    :topic (and
                        :op1 (s10cl / 彩礼 :mod (高价))
                        :op2 (大操大办))
                    :place (领域 :mod (重点)))))
        :op5 (s10tj / 推进-01 :aspect process
            :ARG1 (s10gg / 改革-01 :aspect process
                :ARG1 (习俗
                    :mod (丧葬)
                    :mod (农村))))))

# ::snt 11
# sentence level graph:
(and
    :op1 (s11a / 发布-01 :aspect performance
        :temporal (前 :mod (此))
        :mod (也)
        :ARG0 (s11g / 政府 :mod (地方))
        :ARG1 (s11w / 文件))
    :op2 (s11b / 举行-01 :aspect performance
        :ARG0 s11g
        :ARG1 (活动 :mod (相关)))
    :op3 (s11c / 禁止-01 :aspect process
        :ARG0 s11g
        :ARG1 (s11d / 收取-01 :aspect process
            :ARG0 (s11n / 女方)
            :ARG1 (s11cl / 彩礼 :mod (天价))))
    :op4 (s11e / 举办-01 :aspect performance
        :ARG0 s11g
        :ARG1 (婚礼 :mod (集体))
        :place (体育馆))
    :op5 (s11f / 要求-02 :aspect performance
        :ARG0 s11g
        :ARG1 s11n
        :ARG2 (s11k / 签署-01 :aspect process
            :ARG0 s11n
            :ARG1 (承诺书 :mod (公开)))
        :purpose (s11h / 抵制-01 :aspect process
            :ARG0 s11n
            :ARG1 s11cl)))

# ::snt 12
# sentence level graph:
(but-91
    :ARG1 (implicit-predicate)
    :ARG2 (and
        :op1 (s12g / 得到-01 :aspect performance :polarity - :mod (并)
            :ARG1 (s12m / 肯定-01 :aspect state
                :ARG1 (s12j / thing :refer-number singular :refer-person 3rd)))
        :op2 (s12h / 回复-03 :aspect performance
            :ARG0 (s12n / 网民 :quant (大部分))
            :ARG1 (s12l / 留言 :mod (相关))
            :place (下方 :op1 s12l))
        :op3 (s12i / 认为-01 :aspect performance
            :ARG0 s12n
            :ARG1 (and
                :op1 (s12bm / 本末倒置-01 :aspect state
                    :ARG1 s12j)
                :op2 (s12gl / 管理-01 :aspect process
                    :mod (先)
                    :ARG1 (s12sx / 思想
                        :mod (重男轻女)
                        :ARG1-of (存在-01 :aspect state
                            :ARG0 (民众))))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (document-creation-time :before s1y)
        (s1d :overlap s1f)
        (s1y :overlap s1f)
        (s1f :overlap s1q)
        (s1f :overlap s1t)
        (s1t :overlap s1x3)
        (s1f :before s2e)
        (s2e :overlap s2f)
        (s2e :overlap s2j)
        (s2j :overlap s2c)
        (s2f :overlap s2y)
        (s2y :overlap s2m)
        (document-creation-time :overlap s3dai)
        (s3dai :overlap s3l)
        (document-creation-time :overlap s4e)
        (s4e :overlap s4cc)
        (s4e :overlap s4g)
        (s4g :overlap s4jh)
        (s4g :overlap s4zz)
        (document-creation-time :overlap s5j)
        (s5j :overlap s5gm)
        (document-creation-time :overlap s6y)
        (s6y :overlap s6d)
        (s6y :overlap s6c)
        (s6d :overlap s6sh)
        (s6d :overlap s6jh)
        (document-creation-time :overlap s7d)
        (s7d :overlap s7c)
        (s7c :overlap s7wz)
        (s7d :overlap s7k)
        (s7d :overlap s7jh)
        (s7d :overlap s7j)
        (s8p :before s7d)
        (document-creation-time :before s8p)
        (s8p :overlap s8fs)
        (s8p :overlap s8d)
        (s8p :overlap s8ch)
        (s8ch :overlap s8y)
        (s8y :overlap s8g)
        (s8y :overlap s8j)
        (s8j :overlap s8jh)
        (s8j :overlap s8g2)
        (s8d :overlap s8ej)
        (document-creation-time :before s9d)
        (s9d :overlap s9fb)
        (document-creation-time :before s9y)
        (s9y :overlap s9fb)
        (document-creation-time :before s9y2)
        (s9y2 :overlap s9jr)
        (document-creation-time :overlap s9s)
        (s9fb :overlap s9kq)
        (s9kq :overlap s9z)
        (s9kq :overlap s9jr)
        (s9fb :overlap s9tj)
        (s9tj :overlap s9zz)
        (document-creation-time :before s10d)
        (s10d :overlap s10zh)
        (document-creation-time :overlap s10zh)
        (s10zh :overlap s10tjt)
        (s10zh :overlap s10j)
        (s10j :overlap s10jq)
        (s10j :overlap s10ds)
        (s10j :overlap s10sf)
        (s10j :overlap s10kz)
        (s10kz :overlap s10zl)
        (s10j :overlap s10tj)
        (s10tj :overlap s10gg)
        (document-creation-time :before s11a)
        (s11a :overlap s11b)
        (s11a :overlap s11c)
        (s11c :overlap s11d)
        (s11a :overlap s11e)
        (s11a :overlap s11f)
        (s11f :overlap s11k)
        (s11f :overlap s11h)
        (s11a :after s12g)
        (document-creation-time :before s12g)
        (s12g :overlap s12m)
        (s12g :overlap s12h)
        (s12g :overlap s12i)
        (s12i :overlap s12bm)
        (s12i :overlap s12gl))
    :modal ((root :modal author)
        (author :full-affirmative s1f)
        (author :full-affirmative s1q)
        (author :full-affirmative s1t)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2e)
        (author :full-affirmative s2f)
        (author :full-affirmative s2j)
        (author :full-affirmative s2c)
        (author :full-affirmative s2y)
        (author :full-affirmative s2m)
        (author :full-affirmative s3dai)
        (author :full-affirmative s3l)
        (author :full-affirmative s4e)
        (author :full-affirmative s4cc)
        (author :full-affirmative s4g)
        (author :full-affirmative s4zz)
        (author :full-affirmative s4jh)
        (author :full-affirmative s5j)
        (author :full-affirmative s5gm)
        (author :full-negative s6y)
        (author :full-affirmative s6d)
        (author :full-affirmative s6sh)
        (author :full-affirmative s6c)
        (author :full-affirmative s6jh)
        (author :full-affirmative s7d)
        (author :full-affirmative s7c)
        (author :full-affirmative s7wz)
        (author :full-affirmative s7k)
        (author :full-affirmative s7jh)
        (author :full-negative s7j)
        (author :full-affirmative s8p)
        (author :full-affirmative s8fs)
        (author :full-affirmative s8d)
        (author :full-affirmative s8ej)
        (author :full-affirmative s8ch)
        (author :full-affirmative s8y)
        (author :full-affirmative s8g)
        (author :full-affirmative s8j)
        (author :full-affirmative s8jh)
        (author :full-negative s8g2)
        (author :full-affirmative s9s)
        (author :full-affirmative s9kq)
        (author :full-affirmative s9z)
        (author :full-affirmative s9jr)
        (author :full-affirmative s9fb)
        (author :full-affirmative s9tj)
        (author :full-affirmative s9zz)
        (author :full-affirmative s10zh)
        (author :full-affirmative s10tjt)
        (author :full-affirmative s10j)
        (author :full-affirmative s10jq)
        (author :full-affirmative s10ds)
        (author :full-affirmative s10sf)
        (author :full-affirmative s10kz)
        (author :full-affirmative s10zl)
        (author :full-affirmative s10tj)
        (author :full-affirmative s10gg)
        (author :full-affirmative s11a)
        (author :full-affirmative s11b)
        (author :full-affirmative s11c)
        (author :full-affirmative s11d)
        (author :full-affirmative s11e)
        (author :full-affirmative s11f)
        (author :full-affirmative s11k)
        (author :full-affirmative s11h)
        (author :full-negative s12g)
        (author :full-affirmative s12m)
        (author :full-affirmative s12h)
        (author :full-affirmative s12i)
        (author :full-affirmative s12bm)
        (author :full-affirmative s12gl))
    :coref ((s1g :same-entity s9g)
        (s1w :same-entity s9w)
        (s1w :same-entity s10x)
        (s1f :same-event s9fb)
        (s1x3 :same-event s9zz)
        (s1tj :same-entity s2cl)
        (s2cl :same-entity s4cl)
        (s4cl :same-entity s5cl)
        (s5cl :same-entity s6cl)
        (s6cl :same-entity s8cl)
        (s8cl :same-entity s9cl)
        (s9cl :same-entity s10cl)
        (s10cl :same-entity s11cl)
        (s2x :same-entity s4x)
        (s4x :same-entity s6xi)
        (s1c :same-entity s3c)
        (s3c :same-entity s4c)
        (s4c :same-entity s7cn)
        (s7cn :same-entity s9c)
        (s2g :subset-of s11g)
        (s6nw :same-entity s11n)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 整治-01 :mod 要; 要 ... (6 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 文件 :temporal date-entity; 强调-01 :ARG0 文件; 振兴-01 :aspect state; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 整治-01 :place 农村; 整治-01 :aspect process ... (2 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; 地方; government-organization :quant 部分; 部分; 彩礼 :mod 天价; 天价; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state ... (13 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :quant None; None; 政府 :mod None; None; 发布-01 :temporal None; None; 发布-01 :mod None; None; 禁止-01 :ARG0 政府; 收取-01 :ARG0 政府; 彩礼 :mod None; None ... (11 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 情况 :mod 实际; 实际; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd" ... (8 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 情况 :mod None; None; 带-03 :topic 专题; 专题 :mod None; None; 专题 :mod None ... (2 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 习俗 :unit 种; 种; 称为-01 :ARG1 习俗; 称为-01; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country ... (17 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :op1 country; exist-91 :ARG2 习俗; 习俗 :unit None; None; exist-91 :aspect state; 给予-01 :ARG1 or; or; or :op1 财产; 财产 :quant None; None; or :op2 首饰 ... (20 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具 ... (5 more)
  you have, the gold does not: 交还-01 :ARG2 人; 人; 人 :quant 2; 人 :mod None; None; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 交还-01 :mod None; None; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01 ... (9 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :mod 也; 也; 决定-01 :manner 视-01; 男方 :possessor 条件 ... (8 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 不同-01 :ARG0 地区; 不同-01; 不同-01 :aspect state; 一样-01 :mod None; None; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 决定-01 :reason 视-01 ... (11 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; 比例 :mod 男女; 男女; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚 ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG2 导致-01; 导致-01 :ARG0 and; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口; 均匀-01 :polarity -; 比例 :mod None; None; 导致-01 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect performance ... (3 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 情况 :mod 这些; 这些; 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 部分; 彩礼 :mod 平均 ... (27 more)
  you have, the gold does not: 情况 :refer-number plural; 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 彩礼 :mod None; None; 彩礼 :place 地区; 地区 :quant None; None; monetary-quantity :quant 140000; monetary-quantity :unit None; None ... (32 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01 ... (26 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :mod country; 视-02 :ARG1 彩礼; 彩礼 :mod None; None; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG1 治理-01; 治理-01 ... (34 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and; and :op1 健全-01; 体系 :mod 领导-01; 领导-01 :ARG0 党组织; 党组织; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; and :op2 加强-01; 建设-01 :mod 文明; 文明 :mod 精神; 精神 ... (65 more)
  you have, the gold does not: s10and; s10and :op1 健全-01; 体系 :mod 治理-01; 治理-01 :place 乡村; 领导-01 :ARG1 体系; 领导-01 :ARG0 组织; 组织; 组织 :mod None; None; 健全-01 :aspect state; s10and :op2 加强-01; 建设-01 :ARG1 文明; 文明 :mod None; None ... (54 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 政府 :mod 地方; 地方; 活动 :mod 相关; 相关; 收取-01 :ARG0 person; person; person :mod 女方; 彩礼 :mod 天价; 天价; 禁止-01 :aspect state; and :temporal 此前; 此前 ... (19 more)
  you have, the gold does not: 政府 :mod None; None; 发布-01 :temporal None; None; 发布-01 :mod None; None; 活动 :mod None; None; 收取-01 :ARG0 女方; 彩礼 :mod None; None; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府 ... (16 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 举措 :mod 这; 这; 举措 :quant 1; 得到-01 :ARG1 肯定; 肯定; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 网民 :quant 大部分; 大部分; 回复-01 :ARG1 举措; 举措 ... (22 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 回复-03; 回复-03; 回复-03 :ARG0 网民; 网民 :quant None; None; 回复-03 :ARG1 留言; 留言 :mod None; None; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance; and :op2 认为-01; 认为-01 ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (author :full-affirmative 整治-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative 称为-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)) ... (64 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (发布-01(s1) :overlap 振兴-01(s1)); (author :partial-affirmative 整治-01(s1)); (发布-01(s1) :before 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (发布-01(s2) :overlap 收取-01(s2)); (发布-01(s2) :overlap 要求-02(s2)); (发布-01(s2) :overlap 摒弃-01(s2)); (author :full-affirmative 要求-02(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (exist-91(s4) :overlap 给予-01(s4)); (exist-91(s4) :overlap 称-01(s4)); (exist-91(s4) :overlap 作为-02(s4)); (exist-91(s4) :overlap 结婚-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 称-01(s4)); (author :full-affirmative 作为-02(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (document-creation-time :overlap 交还-01(s5)) ... (71 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 彩礼; 整治-01 :mod 要; 要 ... (9 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 文件 :temporal date-entity; 强调-01 :ARG0 文件; 强调-01 :aspect performance; 任务 :mod 乡村; 任务 :mod 振兴; 振兴; 提及-01 :ARG0 文件; 提及-01 :aspect performance ... (4 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 部分; and :op2 禁止-01; 彩礼 :mod 天价; 天价; 收取-01 :aspect performance ... (16 more)
  you have, the gold does not: exist-91; exist-91 :aspect state; exist-91 :mod None; None; exist-91 :temporal None; None; None :mod None; None; exist-91 :ARG1 地方; exist-91 :ARG2 发布-01; 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant None ... (18 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 情况 :mod 实际; 实际; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您" ... (9 more)
  you have, the gold does not: 带-03; 带-03 :aspect process; 带-03 :ARG0 记者; 记者 :mod newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 情况 :mod None; None; 彩礼 :place country; 带-03 :topic 专题; 专题 :mod None ... (3 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 习俗; 习俗 :unit 种; 种; 称为-01 :ARG1 习俗; 称为-01; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间 ... (19 more)
  you have, the gold does not: exist-91; exist-91 :aspect state; exist-91 :ARG1 民间; 民间 :op1 country; exist-91 :ARG2 习俗; 习俗 :unit None; None; 称-01 :ARG1 习俗; 称-01; 称-01 :aspect performance; 称-01 :ARG2 彩礼; 习俗 :topic 给予-01; 给予-01 :aspect performance; 给予-01 :ARG1 or ... (19 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 夫妻; 交还-01 :temporal 婚后; 婚后; 交还-01 :purpose 用于-01; 用于-01; 购置-01 :ARG1 用于-01; and :ARG1 购置-01 ... (8 more)
  you have, the gold does not: 交还-01 :mod None; None; 交还-01 :ARG2 人; 人; 人 :quant 2; 人 :mod None; None; 交还-01 :temporal None; None; None :op1 None; None; 交还-01 :purpose 购置-01; 购置-01 :aspect process; 购置-01 :ARG1 or ... (7 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 决定-01 :temporal 前; 前; 前 :op1 结婚; 结婚; 决定-01 :mod 也; 也 ... (10 more)
  you have, the gold does not: None; None :op1 一样-01; 一样-01 :aspect state; 一样-01 :polarity -; 一样-01 :mod None; None; None :ARG1 地区; None; None :aspect state; None :op2 决定-01; 决定-01 :temporal None; None; None :op1 结婚-01; 结婚-01 ... (17 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; and; and :op1 出现-01; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 近年; 出现-01 :place country; and :op2 均匀-01 ... (16 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 导致-01; 导致-01 :temporal None; None; None :op1 None; None; None :mod None; None; 导致-01 :ARG0 None; None; None :op1 出现-01; 出现-01 :ARG0 country ... (18 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: and; and :op1 促使-01; 情况 :mod 这些; 这些; 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 彩礼; and :op2 达到-01; 达到-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人 ... (33 more)
  you have, the gold does not: None; None :op1 促使-01; 情况 :refer-number plural; 情况 :refer-person 3rd; 促使-01 :ARG1 费用; 费用 :mod s8x彩礼; s8x彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; None :op2 达到-01; 达到-01 :ARG0 s8x彩礼; s8x彩礼; s8x彩礼 :mod None; None ... (47 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and; and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 陋习; 视-01 :aspect state; and :op2 治理-02 ... (25 more)
  you have, the gold does not: None; None :op1 视-02; 视-02; 视-02 :aspect state; 视-02 :ARG0 政府; 政府; 政府 :mod country; 视-02 :ARG1 彩礼; 彩礼 :mod None; None; 视-02 :ARG2 None; None; None :op2 开始-01; 开始-01 ... (33 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and; and :op1 健全-01; 健全-01 :ARG1 体系; 体系; 体系 :mod 领导-01; 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 乡村; 治理 :aspect process ... (77 more)
  you have, the gold does not: 意见 :ARG0 government-organization; 意见 :topic 做好-01; 做好-01 :ARG1 None; None; None :mod None; None; None :mod None; None; None :topic 推进-01; 推进-01 :ARG1 None; None; None :mod None; None; None :temporal date-entity ... (58 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and; and :op1 and; and; and :op1 发布-01; 政府 :mod 地方; 地方; and :op2 举行-01; 举行-01 :ARG1 活动; 活动; 活动 :mod 相关; 相关; and :op3 禁止-01; 收取-01 :ARG0 person; person ... (32 more)
  you have, the gold does not: None; None :op1 发布-01; 发布-01 :temporal None; None; None :mod None; None; 发布-01 :mod None; None; 政府 :mod None; None; None :op2 举行-01; 举行-01 :ARG1 None; None; None :mod None ... (30 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91; but-91 :ARG1 得到-01; 得到-01 :ARG0 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 得到-01 :ARG1 肯定; 肯定; but-91 :ARG2 and; and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民 ... (33 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 None; None; None :op1 得到-01; 得到-01 :mod None; None; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :aspect state; 肯定-01 :ARG1 thing; thing; thing :refer-number singular ... (33 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative 称为-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)) ... (64 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (发布-01(s1) :before exist-91(s2)); (exist-91(s2) :overlap 发布-01(s2)); (exist-91(s2) :overlap 禁止-01(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (发布-01(s2) :overlap 要求-02(s2)); (要求-02(s2) :overlap 摒弃-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 要求-02(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (country(s1) :same-entity country(s3)); (document-creation-time :overlap exist-91(s4)); (exist-91(s4) :overlap 称-01(s4)); (exist-91(s4) :overlap 给予-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-02(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 称-01(s4)); (author :full-affirmative 作为-02(s4)); (author :full-affirmative 结婚-01(s4)); (彩礼(s2) :same-entity 彩礼(s4)) ... (96 more)

## Practice document 4 (zh-t0012)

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
(s1b / but-91
    :ARG1 (s1a / and
        :op1 (s1k / 开考-00
            :ARG1 (s1e / 考试
                :name (s1en / name :op1 "DSE")
                :mod (文凭
                    :mod (中学
                        :place (s1c / city :name (s1cn / name :op1 "香港")))))
            :temporal (s1d / date-entity :month 4 :day 21)
            :aspect performance)
        :op2 (s1v / 访问-01
            :ARG0 (s1w / newspaper :name (s1wn / name :op1 "维基" :op2 "新闻"))
            :ARG1 (s1h / 人 :quant 1 :unit (位)
                :mod (考生)
                :mod (维基人)
                :ARG0-of (s1cy / 参加-01
                    :ARG1 s1e
                    :frequency (次 :quant 2)
                    :aspect performance))
            :aspect performance)
        :op3 (s1z / 直言-01
            :ARG0 s1h
            :ARG1 (s1g / 大-01
                :ARG1 (s1pr / 压力 :possessor s1h)
                :topic (s1r / 考-02
                    :ARG1 s1h
                    :ARG2 s1e
                    :mod (重)
                    :aspect performance)
                :degree intensifier
                :aspect state)
            :aspect performance))
    :ARG2 (s1j / 坚定-01
        :ARG1 (s1t / 目标
            :possessor s1h
            :ARG1-of (s1u / 考入-01
                :ARG0 s1h
                :ARG1 (s1un / university
                    :name (s1unn / name :op1 "香港" :op2 "中文" :op3 "大学"))
                :aspect performance))
        :temporal (s1ts / 推移-01
            :ARG0 (s1sj / 时间)
            :aspect activity)
        :degree intensifier
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2p / individual-person :name (s2pn / name :op1 "阿耀"))
    :ARG2 (s2w / newspaper :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / consecutive
        :op1 (s2x / exist-91
            :ARG1 (s2e / 考试 :name (s2en / name :op1 "DSE") :temporal (s2y / 去年))
            :ARG2 (s2f / 发挥-01
                :ARG0 s2p
                :ARG1 (s2k / 科 :quant 1 :unit (科))
                :manner (s2fs / 失常-00 :ARG1 s2k)
                :aspect performance)
            :aspect state)
        :op2 (s2r / 入读-01
            :ARG0 s2p
            :ARG1 (s2zh / university
                :name (s2zhn / name :op1 "中大")
                :ARG1-of (s2h / 希望-01 :ARG0 s2p))
            :polarity -
            :aspect performance)
        :op3 (s2q / 入读-01
            :ARG0 s2p
            :ARG1 (s2zy / 专业 :quant 1 :unit (个)
                :ARG1-of (s2gx / 感兴趣-01 :ARG0 s2p :polarity -))
            :place (s2cd / university :name (s2cdn / name :op1 "城大"))
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2p
            :ARG1 (s2t / 痛苦-01
                :ARG1 (s2d / thing :refer-number singular :refer-person 3rd)
                :degree intensifier
                :aspect state)
            :aspect state)
        :op5 (s2dj / 下定-01
            :ARG0 s2p
            :ARG1 (s2j / 决心
                :topic (and
                    :op1 (s2tx / 退学-01
                        :ARG0 s2p
                        :temporal (后 :op1 (s2ru / 入学-00
                            :ARG0 s2p
                            :duration (temporal-quantity :quant 1 :unit (月))
                            :aspect performance))
                        :aspect performance)
                    :op2 (s2cz / 考-02
                        :ARG1 s2p
                        :ARG2 s2e
                        :mod (重)
                        :aspect performance)))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b / but-91
        :ARG1 (s3z / 直言-01
            :ARG0 (s3p / individual-person :name (s3pn / name :op1 "阿耀"))
            :ARG1 (s3id / identity-91
                :ARG1 (s3t / thing :refer-number singular :refer-person 3rd)
                :ARG2 (决定 :ARG1-of (s3tk / 痛苦-01)))
            :aspect performance)
        :ARG2 (s3rang / 让-02
            :ARG0 (s3r / 读-01
                :ARG0 s3p
                :ARG1 (s3m / 专业 :ARG1-of (s3x / 喜欢-01 :ARG0 s3p :polarity -))
                :place (s3sc / 学校 :ARG1-of (s3x2 / 喜欢-01 :ARG0 s3p :polarity -))
                :aspect performance)
            :ARG1 s3p
            :ARG2 (s3ty / 痛苦-01 :ARG1 s3p :aspect state)
            :aspect state))
    :op2 (s3j / 加入-01
        :ARG0 s3p
        :ARG1 (s3q / 队伍 :mod (考生 :topic (考试 :name (name :op1 "DSE"))))
        :mod (重新)
        :temporal (date-entity :month 10)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4t / 提到-01
        :ARG0 (s4p / individual-person :name (s4pn / name :op1 "阿耀"))
        :ARG1 (s4r / 原因 :ARG1-of (s4k / 坚持-01 :ARG0 s4p))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4p
        :ARG1 (but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4ppl / 人 :quant (很多) :mod (同学) :mod (朋友))
                :ARG1 (and :op1 (鼓励 :mod (莫大)) :op2 支持)
                :ARG2 s4p
                :aspect performance)
            :ARG2 (s4f / 感到-01
                :ARG0 (s4lw / 老师 :mod (中学) :mod (时代))
                :ARG1 (and :op1 (s4cu / 错愕-01 :ARG0 s4lw) :op2 (s4bj / 不解-01 :ARG0 s4lw))
                :temporal (时 :op1 (s4tw / 听闻-01 :ARG0 s4lw :ARG1 (事 :mod (此)) :aspect performance))
                :aspect state))
        :aspect performance)
    :op3 (s4q / 表示-01
        :ARG0 s4p
        :ARG1 (have-condition-91
            :ARG1 (s4hao / 好玩-01 :ARG1 (s4gm / 游戏 :mod (人生) :mod (这场)) :aspect state)
            :ARG2 (s4hv / have-91 :ARG1 s4gm :ARG2 (大起大落) :aspect state))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5r / 染-02
        :ARG0 (s5p / individual-person :name (s5pn / name :op1 "阿耀"))
        :ARG1 (s5y / 疫)
        :temporal (s5d / 底 :part-of (date-entity :year 2022))
        :manner (下 :op1 (疫情
            :ARG0-of (s5fw / 反复-02)
            :ARG0-of (s5zd / 震荡-01)))
        :aspect performance)
    :op2 (s5du / 渡过-01
        :ARG0 s5p
        :ARG1 (圣诞)
        :place (中心 :mod (检疫) :place (location :name (name :op1 "竹篙湾")))
        :aspect performance)
    :op3 (s5ct / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温-01 :ARG0 s5p :ARG1 (书) :aspect activity)
        :manner (下 :op1 (情况 :mod (只有) :topic (胶囊 :mod (连花清瘟))))
        :aspect performance)
    :op4 (s5kf / 康复-01
        :ARG0 s5p
        :temporal (前 :op1 (元旦))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6ls / 落下-01
        :ARG0 (s6gz / 工作
            :possessor (s6p / person :refer-person 3rd :refer-number singular)
            :place (s6wb / publication :name (s6wbn / name :op1 "维基" :op2 "百科")))
        :mod (同时)
        :mod (也)
        :polarity -
        :purpose (s6w / 缓解-01 :ARG1 (压力 :possessor s6p) :aspect performance)
        :aspect performance)
    :op2 (s6wc / 完成-01
        :ARG0 s6p
        :ARG1 (计划 :mod (目标) :topic (专题 :place (country :name (name :op1 "美国"))))
        :mod (成功)
        :aspect performance)
    :op3 (s6z / 作为-02
        :ARG0 s6p
        :ARG1 (者 :ARG0-of (s6b / 编-01 :ARG1 s6wb))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7c / consecutive
    :op1 (s7w / 完成-01
        :ARG0 (s7p / individual-person :name (s7pn / name :op1 "阿耀"))
        :ARG1 (and
            :op1 (s7a / 分卷 :mod (所有) :topic (数学)
                :part-of (s7e / 考试 :name (s7en / name :op1 "DSE"))
                :temporal (between :op1 (date-entity :year 1980) :op2 (date-entity :year 2022)))
            :op2 (s7b / 分卷 :mod (所有) :topic (化学)
                :part-of s7e
                :temporal (between :op1 (date-entity :year 1984) :op2 (date-entity :year 2022)))
            :op3 (s7c2 / 分卷 :mod (所有) :topic (英文)
                :part-of s7e
                :temporal (between :op1 (date-entity :year 2012) :op2 (date-entity :year 2022))))
        :temporal (初 :part-of (date-entity :month 4))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7p
        :ARG1 (s7t / 试题 :quant (很多) :ARG1-of (s7mn / 模拟-01 :aspect performance))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8bd / 表示-01
    :ARG0 (s8p / individual-person :name (s8pn / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (have-reason-91
        :ARG1 (s8id / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (事 :quant 1 :unit (件) :ARG1-of (坏-01))
            :polarity -
            :aspect state)
        :ARG2 (s8tj / 推动-01
            :ARG0 s8y
            :ARG1 (s8r / 人 :quant 1 :unit (个))
            :ARG2 (and
                :op1 (s8fa / 发挥-01
                    :ARG0 s8r
                    :ARG1 (力 :possessor s8r :mod (所有))
                    :aspect performance)
                :op2 (s8bc / 爆发-01
                    :ARG0 s8r
                    :ARG1 (小宇宙 :possessor s8r)
                    :aspect performance))
            :aspect performance))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1k)
        (s1k :overlap s1v)
        (s1k :overlap s1z)
        (s1z :overlap s1g)
        (s1z :overlap s1r)
        (s1v :overlap s1cy)
        (s1j :overlap s1z)
        (s1j :overlap s1u)
        (s1j :overlap s1ts)
        (document-creation-time :before s2y)
        (s2r :before s2x)
        (s2q :before s2r)
        (s2g :before s2q)
        (s2dj :before s2g)
        (s2x :overlap s2f)
        (s2f :overlap s2fs)
        (s2g :overlap s2t)
        (s2dj :overlap s2tx)
        (s2dj :overlap s2ru)
        (s2dj :overlap s2cz)
        (s2r :overlap s2h)
        (s2q :overlap s2gx)
        (s2dj :after s3z)
        (s3z :overlap s3id)
        (s3z :overlap s3tk)
        (s3z :after s3j)
        (s3rang :overlap s3r)
        (s3rang :overlap s3ty)
        (s3r :overlap s3x)
        (s3r :overlap s3x2)
        (s3j :after s3z)
        (s3j :overlap s3q)
        (s4c :overlap s4t)
        (s4t :before s3j)
        (s4b :overlap s4k)
        (s4b :overlap s4g)
        (s4b :overlap s4f)
        (s4f :overlap s4cu)
        (s4f :overlap s4bj)
        (s4f :overlap s4tw)
        (s4q :overlap s4hao)
        (s4q :overlap s4hv)
        (s5r :after s4q)
        (s5r :overlap s5fw)
        (s5r :overlap s5zd)
        (s5du :after s5r)
        (s5ct :overlap s5w)
        (s5ct :overlap s5du)
        (s5kf :after s5ct)
        (s6ls :after s5kf)
        (s6ls :overlap s6w)
        (s6wc :overlap s6ls)
        (s6z :overlap s6b)
        (s7w :after s6wc)
        (s7z :overlap s7w)
        (s7z :overlap s7mn)
        (s8bd :after s7w)
        (s8bd :overlap s8id)
        (s8tj :overlap s8fa)
        (s8tj :overlap s8bc))
    :modal ((root :modal author)
        (author :full-affirmative s1k)
        (author :full-affirmative s1v)
        (author :full-affirmative s1cy)
        (author :full-affirmative s1z)
        (author :full-affirmative s1g)
        (author :full-affirmative s1r)
        (author :full-affirmative s1u)
        (author :full-affirmative s1j)
        (author :full-affirmative s1ts)
        (author :full-affirmative s2x)
        (author :full-affirmative s2f)
        (author :full-affirmative s2fs)
        (author :full-negative s2r)
        (author :full-affirmative s2q)
        (author :full-negative s2gx)
        (author :full-affirmative s2g)
        (author :full-affirmative s2t)
        (author :full-affirmative s2dj)
        (author :full-affirmative s2tx)
        (author :full-affirmative s2ru)
        (author :full-affirmative s2cz)
        (author :full-affirmative s2h)
        (author :full-affirmative s3z)
        (author :full-affirmative s3id)
        (author :full-affirmative s3tk)
        (author :full-affirmative s3rang)
        (author :full-affirmative s3r)
        (author :full-negative s3x)
        (author :full-negative s3x2)
        (author :full-affirmative s3ty)
        (author :full-affirmative s3j)
        (author :full-affirmative s4t)
        (author :full-affirmative s4k)
        (author :full-affirmative s4b)
        (author :full-affirmative s4g)
        (author :full-affirmative s4f)
        (author :full-affirmative s4cu)
        (author :full-affirmative s4bj)
        (author :full-affirmative s4tw)
        (author :full-affirmative s4q)
        (author :full-affirmative s4hao)
        (author :full-affirmative s4hv)
        (author :full-affirmative s5r)
        (author :full-affirmative s5fw)
        (author :full-affirmative s5zd)
        (author :full-affirmative s5du)
        (author :full-affirmative s5ct)
        (author :full-affirmative s5w)
        (author :full-affirmative s5kf)
        (author :full-negative s6ls)
        (author :full-affirmative s6w)
        (author :full-affirmative s6wc)
        (author :full-affirmative s6z)
        (author :full-affirmative s6b)
        (author :full-affirmative s7w)
        (author :full-affirmative s7z)
        (author :full-affirmative s7mn)
        (author :full-affirmative s8bd)
        (author :full-negative s8id)
        (author :full-affirmative s8tj)
        (author :full-affirmative s8fa)
        (author :full-affirmative s8bc))
    :coref ((s1h :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s4p)
        (s4p :same-entity s5p)
        (s5p :same-entity s6p)
        (s6p :same-entity s7p)
        (s7p :same-entity s8p)
        (s1w :same-entity s2w)
        (s2w :same-entity s8w)
        (s1e :same-entity s2e)
        (s2e :same-entity s7e)
        (s2s :same-event s2x)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(but-91
    :ARG1 (consecutive
        :op1 (s1k / 开考-00
            :ARG1 (考试
                :mod (文凭
                    :mod (中学))
                :place (city
                    :name (name :op1 "香港"))
                :mod (s1e / DSE))
            :temporal (s1d / date-entity
                :month 4
                :day 21)
            :aspect performance)
        :op2 (and
            :op1 (s1v / 访问-01
                :ARG0 (newspaper
                    :name (name :op1 "维基" :op2 "新闻"))
                :ARG1 (s1p / person
                    :refer-person 3rd
                    :refer-number singular
                    :ARG0-of (s1q / 参加-01
                        :ARG1 s1e
                        :frequency (二度)
                        :aspect performance))
                :aspect performance)
            :op2 (s1z / 直言-01
                :ARG0 s1p
                :ARG1 (s1b / 大-01
                    :ARG1 (压力
                        :experiencer s1p
                        :source (s1c / 重考-00
                            :ARG0 s1p
                            :ARG1 s1e
                            :aspect performance))
                    :degree intensifier
                    :aspect state)
                :aspect performance)))
    :ARG2 (s1j / 坚定-01
        :ARG1 (s1g / 目标
            :possessor s1p
            :topic (s1r / 考入-01
                :ARG0 s1p
                :ARG1 (university
                    :name (name :op1 "香港" :op2 "中文" :op3 "大学"))
                :aspect performance))
        :temporal (s1t / 推移-01
            :ARG0 (时间)
            :aspect process)
        :degree intensifier
        :aspect state))

# ::snt 2
# sentence level graph:
(s2z0 / 表示-01
    :ARG0 (s2a / individual-person
        :name (name :op1 "阿耀"))
    :ARG2 (s2w / newspaper
        :name (name :op1 "维基" :op2 "新闻"))
    :ARG1 (consecutive
        :op1 (s2f / 发挥-01
            :ARG1 (s2k / 科
                :quant 1
                :unit (科))
            :manner (s2l / 失常-00
                :ARG1 s2k
                :aspect state)
            :temporal (s2d / DSE
                :temporal (去年))
            :aspect performance)
        :op2 (and
            :op1 (s2r / 入读-01
                :ARG0 s2a
                :ARG1 (s2y / 专业
                    :place (university :name (name :op1 "城大")))
                :polarity -
                :aspect performance)
            :op2 (s2x / 入读-01
                :ARG0 s2a
                :ARG1 (university :name (name :op1 "中大"))
                :polarity -
                :aspect performance))
        :op3 (s2g / 感到-01
            :ARG0 s2a
            :ARG1 (s2p / 痛苦-01
                :ARG1 s2a
                :degree intensifier
                :aspect state)
            :aspect performance)
        :op4 (s2v / 下定决心-01
            :ARG0 s2a
            :ARG1 (s2t / 退学-01
                :ARG0 s2a
                :ARG1 (s2m / 重考-00
                    :ARG0 s2a
                    :ARG1 s2e)
                :aspect performance)
            :temporal (后
                :op1 (s2i / 入学-01
                    :ARG0 s2a
                    :temporal (month :quant 1)))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(but-91
    :ARG1 (直言-01
        :ARG0 (s3a / individual-person
            :name (name :op1 "阿耀"))
        :ARG1 (identity-91
            :ARG1 (这 :refer-person 3rd :refer-number singular)
            :ARG2 (s3d / 决定
                :ARG1-of (s3p / 痛苦-01
                    :aspect state)))
        :aspect performance)
    :ARG2 (让-02
        :ARG0 (s3r / 读-01
            :ARG0 s3a
            :ARG1 (s3m / 专业
                :ARG1-of (s3l / 喜欢-01
                    :polarity -
                    :aspect state))
            :place (学校
                :ARG1-of (s3l2 / 喜欢-01
                    :polarity -
                    :aspect state))
            :aspect performance)
        :ARG1 s3a
        :ARG2 (s3q / 痛苦-01
            :ARG1 s3a
            :degree intensifier
            :aspect state)
        :aspect state)
    :temporal (于是 :op1 (s3y / 加入-02
        :ARG0 s3a
        :ARG1 (队伍
            :part-of (考生
                :mod (DSE)))
        :temporal (十月
            :mod (暑气)
            :ARG1-of (s3z / 退-01
                :polarity -
                :aspect state))
        :aspect performance)))

# ::snt 4
# sentence level graph:
(consecutive
    :op1 (s4t / 提到-01
        :ARG1 (s4r / 原因
            :ARG1-of (s4k / 坚持-01
                :ARG0 (s4a / individual-person
                    :name (name :op1 "阿耀"))))
        :aspect performance)
    :op2 (s4z / 表示-01
        :ARG0 s4a
        :ARG1 (and
            :op1 (s4g / 给-01
                :ARG0 (人 :refer-number plural :quant (许多))
                :ARG2 (s4q / person
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (and
                    :op1 (鼓励
                        :mod (莫大))
                    :op2 (支持)))
            :op2 (s4y / 错愕-01
                :ARG0 (老师
                    :mod (中学)
                    :temporal (时代))
                :ARG1 (听闻-01
                    :ARG1 (此事)
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op3 (s4v / 表示-01
        :ARG0 s4a
        :ARG1 (游戏
            :mod (人生)
            :mod (这场)
            :ARG1-of (s4f / 要-01
                :ARG2 (s4h / 好玩-01
                    :aspect state)))
        :aspect performance))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5c / 染疫-00
        :ARG1 s5a
        :temporal (date-entity :year 2022 :part-of (年底))
        :aspect performance)
    :op2 (s5a / individual-person
        :name (name :op1 "阿耀")
        :ARG0-of (s5h / 检疫-01
            :ARG1 s5a
            :place (中心
                :mod (竹篙湾)
                :mod (检疫-01))
            :aspect performance))
    :op3 (s5w / 坚持-01
        :ARG0 s5a
        :ARG1 (s5t / 温书-01
            :ARG0 s5a
            :condition-of (情况
                :ARG2-of (s5x / have-condition-91
                    :ARG1 (s5j / 仍)
                    :ARG2 (s5ll / 胶囊
                        :mod (连花清瘟))))
            :aspect activity)
        :aspect performance)
    :op4 (s5k / 康复-01
        :ARG0 s5a
        :temporal (前
            :op1 (元旦))
        :aspect performance))

# ::snt 6
# sentence level graph:
(and
    :op1 (s6e / 落下-03
        :ARG0 (s6a / individual-person
            :name (name :op1 "阿耀"))
        :polarity -
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6a
        :ARG1 (s6g / 目标
            :possessor s6a
            :topic (s6p / 专题
                :mod (美国)))
        :aspect performance)
    :op3 (s6z / 缓解-01
        :ARG1 (压力)
        :purpose (s6x / 为了
            :op1 s6c)
        :aspect performance))

# ::snt 7
# sentence level graph:
(consecutive
    :op1 (s7a / 完成-01
        :ARG0 (s7b / individual-person
            :name (name :op1 "阿耀"))
        :ARG1 (and
            :op1 (分卷
                :quant (所有)
                :topic (数学 :name (name :op1 "数学")))
            :op2 (分卷
                :quant (所有)
                :topic (化学 :name (name :op1 "化学")))
            :op3 (分卷
                :quant (所有)
                :topic (英文 :name (name :op1 "英文"))))
        :temporal (初四月
            :mod (四月))
        :aspect performance)
    :op2 (s7c / 做-01
        :ARG0 s7b
        :ARG1 (试题
            :mod (模拟)
            :quant (大量))
        :mod (还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(表示-01
    :ARG0 (s8a / individual-person
        :name (name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (name :op1 "维基" :op2 "新闻"))
    :ARG1 (have-condition-91
        :ARG1 (s8b / 是-01
            :ARG1 (有时
                :mod (压力))
            :ARG2 (坏事
                :polarity -
                :ARG1-of (s8c / 一件-01))
            :aspect state)
        :ARG2 (s8d / 推动-01
            :ARG0 (压力)
            :ARG1 (人
                :refer-number singular
                :ARG0-of (s8e / 发挥-01
                    :ARG1 (力
                        :mod (所有)
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG2 (s8f / 爆发-01
                        :ARG1 (小宇宙
                            :refer-person 3rd
                            :refer-number singular)))))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1k)
               (s1k :overlap s1v)
               (s1k :overlap s1z)
               (s1k :overlap s1j)
               (s1j :overlap s1r)
               (s1k :overlap s1g)
               (document-creation-time :before s2z0)
               (s2z0 :before s2f)
               (s2z0 :before s2r)
               (s2z0 :before s2x)
               (s2z0 :before s2g)
               (s2z0 :before s2v)
               (s2z0 :before s2t)
               (s2z0 :before s2m)
               (s2z0 :before s2i)
               (document-creation-time :before s3y)
               (s3y :before s3z)
               (s3y :overlap s3q)
               (document-creation-time :before s4t)
               (s4t :before s4z)
               (s4z :before s4v)
               (document-creation-time :before s5c)
               (s5c :overlap s5w)
               (s5w :overlap s5k)
               (document-creation-time :before s6e)
               (s6e :overlap s6c)
               (s6c :overlap s6z)
               (document-creation-time :before s7a)
               (s7a :overlap s7c)
               (document-creation-time :before s8d)
               (s8d :overlap s8e))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1q)
            (author :full-affirmative s1z)
            (author :full-affirmative s1b)
            (author :full-affirmative s1c)
            (author :full-affirmative s1j)
            (author :full-affirmative s1r)
            (author :full-affirmative s1t)
            (author :full-affirmative s2z0)
            (author :full-affirmative s2f)
            (author :full-affirmative s2l)
            (author :full-affirmative s2r)
            (author :full-affirmative s2x)
            (author :full-affirmative s2g)
            (author :full-affirmative s2p)
            (author :full-affirmative s2v)
            (author :full-affirmative s2t)
            (author :full-affirmative s2m)
            (author :full-affirmative s2i)
            (author :full-affirmative s3y)
            (author :full-affirmative s3z)
            (author :full-affirmative s3q)
            (author :full-affirmative s4t)
            (author :full-affirmative s4k)
            (author :full-affirmative s4z)
            (author :full-affirmative s4v)
            (author :full-affirmative s4h)
            (author :full-affirmative s5c)
            (author :full-affirmative s5h)
            (author :full-affirmative s5w)
            (author :full-affirmative s5t)
            (author :full-affirmative s5k)
            (author :full-affirmative s6e)
            (author :full-affirmative s6c)
            (author :full-affirmative s6z)
            (author :full-affirmative s7a)
            (author :full-affirmative s7c)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :neutral-affirmative s8b))
    :coref ((s1p :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6a)
            (s6a :same-entity s7b)
            (s2w :same-entity s8w)
            (s1s :same-event s2z0)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 参加-01 :frequency 2 ... (34 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 考试; 考试 :mod None; None; None :mod None; None; None :place city; city; city :name name; 开考-00 :temporal date-entity; 开考-00 :aspect performance ... (35 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name ... (52 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 exist-91; exist-91; exist-91 :ARG1 考试; 考试; 考试 :name name; 考试 :temporal 去年; exist-91 :ARG2 发挥-01; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 s2x科 ... (60 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: 直言-01 :ARG0 person; person; person :name name; name; name :op1 "阿耀"; identity-91 :ARG1 这; 这; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 个 ... (28 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name s3name; s3name; s3name :op1 "阿耀"; identity-91 :ARG1 thing; thing; thing :refer-number singular; thing :refer-person 3rd; identity-91 :ARG2 None; None; 痛苦-01 :ARG1 None; but-91 :ARG2 让-02; 让-02 ... (22 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91; but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and; and :op1 同学; 同学; 同学 :place university; university; university :name name; name ... (58 more)
  you have, the gold does not: consecutive; consecutive :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; consecutive :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 None; None; None :ARG1 给-01; 给-01 :ARG0 人 ... (56 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; consecutive :op1 染疫-00; 染疫-00; 染疫-00 :ARG0 individual-person; individual-person :name name; name; name :op1 "阿耀"; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; 染疫-00 :aspect performance; 渡过-01 :ARG1 festival ... (50 more)
  you have, the gold does not: consecutive :op1 染-02; 染-02; 染-02 :ARG0 individual-person; individual-person :name s5name; s5name; s5name :op1 "阿耀"; 染-02 :ARG1 疫; 疫; 染-02 :temporal 底; 底; None :part 底; None; None :year 2022; 染-02 :manner None ... (43 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and; and :op1 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点 ... (21 more)
  you have, the gold does not: consecutive; consecutive :op1 落下-01; 落下-01 :ARG0 工作; 工作 :possessor person; person; person :refer-person 3rd; person :refer-number singular; 工作 :place publication; publication; publication :name s6name; s6name; s6name :op1 "维基"; s6name :op2 "百科"; 落下-01 :mod None ... (32 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and; and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 完成-01 :ARG1 and; and; and :op1 分卷; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 数学; 数学; 分卷 :mod DSE; DSE ... (42 more)
  you have, the gold does not: consecutive; consecutive :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 完成-01 :ARG1 None; None; None :op1 分卷; 分卷 :mod None; None; 分卷 :topic None; None; 考试 :part 分卷; 考试 ... (42 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力 ... (26 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 None; None; None :ARG1 identity-91; identity-91 :ARG2 None; None; None :quant 1; None :unit None; None; None :ARG1 None; None; identity-91 :polarity - ... (19 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :full-affirmative 表示-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)) ... (29 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (开考-00(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 考-02(s1)); (访问-01(s1) :overlap 参加-01(s1)); (坚定-01(s1) :overlap 直言-01(s1)); (坚定-01(s1) :overlap 考入-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 考-02(s1)); (document-creation-time :before 去年(s2)); (入读-01(s2) :before exist-91(s2)); (入读-01(s2) :before 入读-01(s2)); (感到-01(s2) :before 入读-01(s2)); (下定-01(s2) :before 感到-01(s2)); (exist-91(s2) :overlap 发挥-01(s2)); (发挥-01(s2) :overlap 失常-00(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (下定-01(s2) :overlap 退学-01(s2)); (下定-01(s2) :overlap 入学-00(s2)); (下定-01(s2) :overlap 考-02(s2)); (入读-01(s2) :overlap 希望-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 发挥-01(s2)) ... (79 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name; name :op1 "香港"; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 ... (59 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 开考-00; 开考-00; 开考-00 :ARG1 None; None; None :mod None; None; None :mod None; None; None :place None; None; None :name None ... (51 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; name; name :op1 "阿耀"; person :mod 化名; 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test ... (70 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name None; None; None :op1 "阿耀"; None :op1 "维基"; None :op2 "新闻"; None :op1 "城大"; None :op1 "中大"; newspaper :name None; 表示-01 :ARG1 None; None; None :op1 发挥-01; 发挥-01 :ARG1 s2x科 ... (48 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive; consecutive :op1 but-91; but-91; but-91 :ARG1 直言-01; 直言-01; 直言-01 :ARG0 person; person; person :name name; name; name :op1 "阿耀"; 直言-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 这; 这 ... (40 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 individual-person; individual-person; individual-person :name None; None; None :op1 "阿耀"; None :ARG1 None; None; None :ARG1 None; None; None :refer-person 3rd; None :refer-number singular ... (36 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91; but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person :name name; name; name :op1 "阿耀"; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and; and :op1 同学; 同学; 同学 :place university; university; university :name name ... (63 more)
  you have, the gold does not: None; None :op1 提到-01; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; individual-person; individual-person :name None; None; None :op1 "阿耀"; None :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 None; None; None :op1 给-01 ... (41 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person :name name; name; name :op1 "阿耀"; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; consecutive :op2 渡过-01; 渡过-01 ... (52 more)
  you have, the gold does not: None; None :op1 染疫-00; 染疫-00 :ARG1 individual-person; individual-person :name None; None; None :op1 "阿耀"; s5x检疫01 :ARG0 individual-person; s5x检疫01; s5x检疫01 :ARG1 individual-person; s5x检疫01 :place None; None; None :mod None; None; None :mod None ... (30 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and; and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作; 工作 :mod 维基百科 ... (22 more)
  you have, the gold does not: None; None :op1 落下-03; 落下-03; 落下-03 :ARG0 individual-person; individual-person; individual-person :name None; None; None :op1 "阿耀"; 落下-03 :polarity -; 落下-03 :aspect performance; None :op2 完成-01; 完成-01 :ARG0 individual-person; 完成-01 :ARG1 目标; 目标 :possessor individual-person ... (9 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and; and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; name; name :op1 "阿耀"; 完成-01 :ARG1 and; and; and :op1 分卷; 分卷; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 数学 ... (49 more)
  you have, the gold does not: None; None :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name None; None; None :op1 "阿耀"; None :op1 "数学"; None :op1 "化学"; None :op1 "英文"; 完成-01 :ARG1 None; None; None :op1 None; None ... (30 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01; 表示-01 :ARG0 person; person; person :name name; name; name :op1 "阿耀"; 表示-01 :ARG2 newspaper; newspaper :name name; name; name :op1 "维基"; name :op2 "新闻"; 表示-01 :quote identity-91; identity-91; identity-91 :ARG1 压力 ... (44 more)
  you have, the gold does not: None; None :ARG0 individual-person; individual-person; individual-person :name None; None; None :op1 "阿耀"; None :op1 "维基"; None :op2 "新闻"; None :ARG2 newspaper; newspaper :name None; None :ARG1 None; None; None :ARG1 是-01; 是-01 ... (28 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 直言-01(s3)); (author :full-affirmative 加入-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 读-01(s3)) ... (31 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (开考-00(s1) :overlap 直言-01(s1)); (开考-00(s1) :overlap 坚定-01(s1)); (坚定-01(s1) :overlap 考入-01(s1)); (开考-00(s1) :overlap 目标(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (表示-01(s2) :before 入读-01(s2)); (表示-01(s2) :before 入读-01(s2)); (表示-01(s2) :before 感到-01(s2)); (表示-01(s2) :before 下定决心-01(s2)); (表示-01(s2) :before 退学-01(s2)); (表示-01(s2) :before 重考-00(s2)); (表示-01(s2) :before 入学-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 失常-00(s2)); (author :full-affirmative 入读-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)); (author :full-affirmative 重考-00(s2)); (person(s1) :same-entity individual-person(s2)); (document-creation-time :before 加入-02(s3)); (加入-02(s3) :before 退-01(s3)); (加入-02(s3) :overlap 痛苦-01(s3)); (author :full-affirmative 加入-02(s3)) ... (27 more)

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
