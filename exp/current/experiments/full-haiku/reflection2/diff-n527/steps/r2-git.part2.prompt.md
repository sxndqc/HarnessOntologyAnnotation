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
- 但 / 但是 / 可是 / 不过 / 然而 → `but-91` (:ARG1 first clause, :ARG2 the 但 clause). When a sentence opens with 但 and has only one clause, write no but-91: the clause is the root. Never write (implicit-predicate) as a filler argument.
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
- 有 with a whole or object as subject → have-91: 头盔 的 正面 有 一面 荧幕 → (have-91 :ARG1 (头盔) :ARG2 (荧幕 …) :place (正面)). 在 PLACE 有 一种 习俗 → (have-91 :ARG1 (习俗 :quant 1 :unit (种)) :place (民间 …)). 刻有 → (刻有-01 :ARG1 coin :ARG2 image). Use exist-91 only for a bare location 'there is X at Y' with no owner.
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
- EVERY node needs its own variable, leaves included: `:unit (s1u / 美元)`, `(s2a / and …)`, `:name (s3n / name :op1 "阿耀")`, `:mod (s5z / 这)`. A node written as `(美元)` or `(and` with no variable scores as nothing, and so does every triple attached to it. In practice this lost more points than any label error.
- Prices: 定价 3,499 美元 / 价格 为 3,499 美元 → (thing :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))) on the priced thing, not 定价-01 and not identity-91.
- Event venues: 在 活动 上 / 在 大会 上 → :place (活动) / :place (大会). Drop 上 here. Keep 上 / 中 / 下 with :op1 only for physical positions (海滩 上, 小屋 中).
- Modal and auxiliary words stay as :mod nodes on their event: 只能 → :mod (只能), 无法 → :mod (无法), 要 → :mod (要), 将 → :mod (将), 不得不 → :mod (不得不), 应当 → :mod (应当). Never drop them and never turn them into :polarity.
- More single tokens that stay whole: 此前 → :temporal (此前); 婚后 → :temporal (婚后); 次年 → :temporal (次年); 今日 → :temporal (今日); 人们 → (人们); 两年 后 → (后 :op1 (两年)). Whole-word verbs: 刻有-01, 头戴-01, 称为-01, 配有-01, 重考-01. 二度 → :frequency 2.
- Demonstrative + classifier: 这种 金币 → (金币 :mod (这) :unit (种)). 这 一 举措 → (举措 :mod (这) :quant 1). Never :mod (这种). Material adjectives: 银质 硬币 → (硬币 :material (银质)); likewise 铜质.
- Government bodies are named entities: 国会 → (government-organization :name (name :op1 "国会")). 联邦 国会 → name "联邦" "国会". 中国 政府 → (government-organization :name (name :op1 "政府") :mod (country "中国")). 铸币局 → government-organization "铸币局".

## Edits so far (most recent last)

- applied add: Nodes without variables scored as None in both runs of every document
- applied modify: Gold used have-91, not exist-91, for 有 in three documents
- applied add: Gold used have-value-91 for prices twice
- applied add: Gold dropped 上 after event venues
- applied add: Gold kept modal words as :mod nodes; runs dropped them
- applied add: Runs split or replaced these tokens
- applied add: Gold split 这种 and used :material
- applied add: Gold wrote 国会, 政府 and 铸币局 as government-organization with a name
- applied modify: Gold dropped a sentence-initial 但 that had only one clause; implicit-predicate filler lost points

The practice material is given to you in 11 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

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
(s1e / 发生-01
    :ARG1 (s1q / 地震
        :mod (s1r / 逆冲)
        :place (s1o / 近海
            :part-of (s1c / county
                :name (s1cn / name :op1 "花莲" :op2 "县")
                :place (s1k / country
                    :name (s1kn / name :op1 "台湾")))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (上午) :time (h7m58s9))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2s / 显示-01
    :ARG0 (s2d / 资料
        :mod (s2ob / 观测-01 :aspect state)
        :source (s2g / government-organization
            :name (s2gn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (and
        :op1 (s2p1 / 位于-01 :aspect state
            :ARG0 (s2z / 震中)
            :ARG1 (and
                :op1 (angle-quantity :quant 23.77 :unit (度) :mod (北纬))
                :op2 (angle-quantity :quant 121.66 :unit (度) :mod (东经))))
        :op2 (s2p2 / 达到-01 :aspect performance
            :ARG0 (s2m / 震级
                :mod (里氏)
                :possessor (s2eq / 地震 :refer-number singular :refer-person 3rd))
            :ARG1 (seismic-quantity :quant 7.2 :scale (ML)))
        :op3 (s2p3 / 为-01 :aspect state
            :ARG0 (s2dp / 深度 :possessor (震源))
            :ARG1 (distance-quantity :quant 15.5 :unit (千米)))
        :op4 (s2p4 / 观测-01 :aspect performance
            :ARG0 s2g
            :ARG1 (and
                :op1 (s2e1 / 地震 :ARG1-of (have-mod-91 :ARG2 (s2i1 / 烈度 :mod (最大) :quant 6 :mod (强))))
                :op2 (s2e2 / 地震 :mod (麦加利) :ARG1-of (have-mod-91 :ARG2 (s2i2 / 烈度 :quant 8 :unit (度) :mod (VIII)))))
            :place (human-settlement
                :name (name :op1 "和平" :op2 "村")
                :part-of (human-settlement
                    :name (name :op1 "秀林" :op2 "乡")
                    :part-of (s2cty / county :name (name :op1 "花莲" :op2 "县"))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01 :aspect performance
    :ARG0 (s3t / country :mod (全) :name (s3tn / name :op1 "台湾"))
    :ARG1 (警报 :quant 2 :unit (则) :mod (级 :mod (国家)))
    :temporal (期间 :op1 (s3dq / 地震))
    :temporal (and
        :op1 (date-entity :dayperiod (上午) :time (h7m58s18))
        :op2 (date-entity :dayperiod (上午) :time (h7m58s24))
        :mod (分别)))

# ::snt 4
# sentence level graph:
(and
    :op1 (s4c / 造成-01 :aspect performance
        :ARG0 (s4q / 地震 :mod (该))
        :ARG1 (and
            :op1 (人 :quant 17 :ARG0-of (s4d1 / 罹难-01 :aspect performance))
            :op2 (人 :quant 1155 :ARG0-of (s4d2 / 受伤-01 :aspect performance))
            :op3 (人 :quant 37 :ARG1-of (s4d3 / 留置-01 :aspect performance))
            :op4 (人 :quant 2 :ARG1-of (s4d4 / 失联-00 :aspect performance)))
        :place (s4tc / country :mod (全) :name (s4tn / name :op1 "台湾"))
        :temporal (截至 :op1 (date-entity :year 2024 :month 4 :day 13 :time (h11m45))))
    :op2 (or
        :op1 (s4dq / 倒塌-01 :aspect performance :ARG0 (s4h / 房屋 :quant (多) :unit (栋)))
        :op2 (s4bd / 半倒-00 :aspect performance :ARG0 s4h))
    :op3 (s4sh / 受到-01 :aspect performance
        :ARG0 (s4in / and
            :op1 (道路 :quant (许多))
            :op2 (桥梁)
            :op3 (流水线 :mod (维生))
            :op4 (学校)
            :op5 (基建 :mod (等)))
        :ARG1 (s4sn / 损毁-01 :aspect performance :ARG1 s4in :mod (程度 :mod (不同))))
    :op4 (灾情
        :place (东部 :part-of s4tc)
        :ARG1-of (have-degree-91 :ARG2 (s4y / 严重-01 :aspect state) :ARG3 (最))))

# ::snt 5
# sentence level graph:
(consecutive
    :op1 (have-reason-91
        :ARG1 (s5t / 停驶-00 :aspect performance
            :ARG1 (and
                :op1 (railway-line :name (name :op1 "台铁" :op2 "北回线"))
                :op2 (高铁)
                :op3 (系统 :mod (捷运) :mod (各)))
            :mod (一度)
            :mod (全面))
        :ARG2 (s5a / 适逢-01 :aspect performance
            :ARG0 (s5q / 地震)
            :ARG1 (时段 :mod (高峰) :mod (通勤))))
    :op2 (s5b / 启动-01 :aspect performance
        :ARG0 (业者 :quant (多) :mod (客运))
        :ARG1 (and
            :op1 (s5c / 接驳-01 :aspect performance :mod (临时) :ARG1 (s5p / 人潮 :mod (通勤)))
            :op2 (s5d / 疏运-00 :aspect performance :ARG1 s5p))))

# ::snt 6
# sentence level graph:
(have-reason-91
    :ARG1 (s6c / 封闭-01 :aspect performance
        :ARG1 (s6a / and
            :op1 (road :name (name :op1 "中横公路"))
            :op2 (road :name (name :op1 "苏花公路"))
            :op3 (road :name (name :op1 "苏花改")))
        :mod (均))
    :ARG2 (s6y / 影响-01 :aspect performance
        :ARG0 (s6eq / 地震)
        :ARG1 s6a))

# ::snt 7
# sentence level graph:
(and
    :op1 (s7f / 发生-01 :aspect performance
        :mod (共)
        :ARG1 (地震 :quant 7 :unit (次)
            :ARG1-of (s7d / 达到-01 :aspect state
                :ARG0 (规模)
                :ARG1 (at-least :op1 (seismic-quantity :quant 7.0 :scale (规模)))))
        :place (s7tc / country :name (name :op1 "台湾"))
        :temporal (间 :op1 (temporal-quantity :quant 50 :unit (年) :mod (过去))))
    :op2 (s7i / identity-91 :aspect state
        :ARG1 (地震 :quant 1 :unit (次) :mod (最近))
        :ARG2 (earthquake :name (name :op1 "恒春") :temporal (date-entity :year 2006))))

# ::snt 8
# sentence level graph:
(s8c / 争议-01 :aspect state)

# ::snt 9
# sentence level graph:
(and
    :op1 (s9t / 贴出-01 :aspect performance
        :ARG0 (s9f / individual-person
            :name (name :op1 "傅崐萁")
            :ARG1-of (have-org-role-91
                :ARG2 (political-party :name (name :op1 "中国" :op2 "国民党"))
                :ARG3 (委员 :mod (立法))))
        :ARG1 (状况 :mod (灾情) :possessor s9f)
        :place (上 :op1 (cultural-artifact :name (name :op1 "Facebook")))
        :temporal (date-entity :month 4 :day 5))
    :op2 (have-reason-91
        :ARG1 (s9w / 外宿-00 :aspect performance
            :ARG0 s9f
            :companion (s9wf / individual-person
                :name (name :op1 "徐榛蔚")
                :ARG1-of (have-rel-role-91 :ARG2 s9f :ARG3 (妻子))
                :ARG1-of (have-org-role-91 :ARG3 (县长 :mod (花莲))))
            :mod (只好))
        :ARG2 (s9s / 散落-01 :aspect performance
            :ARG0 (物品 :place (中 :op1 (屋)))
            :ARG1 (地 :quant 1))))

# ::snt 10
# sentence level graph:
(consecutive
    :op1 (s10y / 遭-01 :aspect performance
        :ARG0 (s10v / 视频)
        :ARG1 (s10b / 批评-01 :aspect performance
            :ARG0 (网友 :quant (很多))
            :ARG1 (and
                :op1 (s10n / 收礼-00 :aspect state :ARG0 (s10pr / person :refer-person 3rd :refer-number singular) :mod (手软))
                :op2 (s10is / 是-01 :aspect state :ARG0 s10pr :ARG1 (民脂民膏))))
        :temporal (后 :op1 (s10p / 发布-01 :aspect performance :ARG1 s10v)))
    :op2 (s10x / 移除-00 :aspect performance
        :ARG0 (s10f / individual-person :name (name :op1 "傅崐萁"))
        :ARG1 s10v
        :temporal (之后))
    :op3 (s10j / 接受-01 :aspect performance
        :ARG0 s10f
        :ARG1 (s10v2 / 访问-01 :aspect performance :ARG0 (媒体) :ARG1 s10f)
        :temporal (date-entity :day 6)
        :temporal (s10r / 表示-01 :aspect performance
            :ARG0 s10f
            :ARG1 (and
                :op1 (have-condition-91
                    :ARG1 (s10xi / 息灾-00 :aspect performance :quote s10r :ARG1 (大难 :mod (大灾)))
                    :ARG2 (s10xf / 惜福-00 :aspect performance :quote s10r
                        :ARG0 (person :refer-person 1st :refer-number plural)))
                :op2 (s10hy / 祸延-00 :aspect performance :quote s10r
                    :ARG0 (口业 :mod (任何) :ARG1-of (s10z / 造-01 :aspect performance :quote s10r
                        :ARG0 (person :refer-person 1st :refer-number plural)))
                    :ARG1 (子孙))))))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01 :aspect performance
    :ARG0 (and
        :op1 (s11z / individual-person
            :name (name :op1 "张维倩")
            :ARG1-of (have-org-role-91
                :ARG2 (political-party :name (name :op1 "民主" :op2 "进步" :op3 "党"))
                :ARG3 (总召 :mod (党团))))
        :op2 (议员 :quant 28 :unit (位)))
    :ARG1 (and
        :op1 (s11j / 捐出-01 :aspect performance
            :ARG0 (人 :mod (每))
            :ARG1 (monetary-quantity :quant 2000 :unit (元) :mod (薪资)))
        :op2 (monetary-quantity :quant 56000 :unit (元) :mod (共)))
    :temporal (date-entity :month 4 :day 5))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12d / 对比-01 :aspect performance
        :ARG0 (s12w / individual-person
            :name (name :op1 "王如意")
            :ARG1-of (have-org-role-91 :ARG3 (主任 :mod (办公室 :mod (国会)))))
        :ARG1 (s12jt / 捐-01 :aspect performance
            :ARG0 (职员 :quant (全体) :part-of (议会 :place (county :name (name :op1 "金门" :op2 "县"))))
            :ARG1 (薪资 :quant 1 :unit (日) :ARG1-of (s12de / 得-01 :aspect performance))))
    :op2 (s12c / 称-02 :aspect performance
        :ARG0 s12w
        :ARG1 (s12l / 离谱-01 :aspect state :degree intensifier
            :ARG1 (金额 :quant 56000 :unit (元))))
    :op3 (s12q / 质疑-01 :aspect performance
        :ARG0 (公众)
        :ARG1 (发言 :possessor (s12z / individual-person :name (name :op1 "张启楷")))
        :other-role (勒索-01 :aspect state :mod (道德)))
    :op4 (s12y / 引用-01 :aspect performance
        :ARG0 (s12nw / 网民)
        :ARG1 (言论 :possessor (s12x / individual-person
                :name (name :op1 "柯文哲")
                :ARG1-of (have-org-role-91 :ARG3 (主席 :mod (党))))
            :mod (过往)
            :temporal (任内 :op1 (市长 :mod (台北)))))
    :op5 (s12p / 批评-01 :aspect performance
        :ARG0 s12nw
        :ARG1 (and
            :op1 (s12t / 讨厌-01 :aspect state :mod (最)
                :ARG0 (person :refer-person 1st :refer-number singular)
                :ARG1 (s12yu / 遇到-01 :aspect performance :ARG1 (灾难 :mod (地震)))
                :quote s12p)
            :op2 (s12j2 / 捐-01 :aspect performance
                :ARG0 (person :refer-person 1st :refer-number singular)
                :ARG1 (薪水 :quant 1 :unit (个月))
                :quote s12p)
            :op3 (s12tw / 贪污-01 :aspect performance :polarity -
                :ARG0 (person :refer-person 1st :refer-number singular)
                :quote s12p))))

# ::snt 13
# sentence level graph:
(s13c / 称-02 :aspect performance
    :ARG0 (s13z / individual-person :name (name :op1 "张启楷") :mod (本人))
    :ARG1 (and
        :op1 (s13i / identity-91 :aspect state
            :ARG1 (s13j / 捐-01 :aspect performance
                :ARG0 (人 :quant (每个))
                :ARG1 (thing :mod (多少))
                :quote s13c)
            :ARG2 (心意 :quant 1 :unit (份))
            :mod (都))
        :op2 (问题 :quant (多) :polarity -)
        :op3 (s13y / 一心-01 :aspect state
            :ARG1 (person :refer-person incl :refer-number plural :mod (台湾) :mod (大家))
            :quote s13c))
    :temporal (节骨眼 :mod (救灾) :mod (这)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1e)
               (document-creation-time :overlap s2p1)
               (document-creation-time :overlap s2p3)
               (document-creation-time :before s2s)
               (document-creation-time :before s2ob)
               (document-creation-time :before s2p2)
               (document-creation-time :before s2p4)
               (document-creation-time :before s3f)
               (document-creation-time :before s4c)
               (document-creation-time :before s4d1)
               (document-creation-time :before s4d2)
               (document-creation-time :before s4d3)
               (document-creation-time :before s4d4)
               (document-creation-time :before s4dq)
               (document-creation-time :before s4bd)
               (document-creation-time :before s4sh)
               (document-creation-time :before s4sn)
               (document-creation-time :overlap s4y)
               (document-creation-time :before s5t)
               (document-creation-time :before s5a)
               (document-creation-time :before s5b)
               (document-creation-time :before s5c)
               (document-creation-time :before s5d)
               (document-creation-time :before s6c)
               (document-creation-time :before s6y)
               (document-creation-time :before s7f)
               (document-creation-time :overlap s7d)
               (document-creation-time :overlap s7i)
               (document-creation-time :overlap s8c)
               (document-creation-time :before s9t)
               (document-creation-time :before s9w)
               (document-creation-time :before s9s)
               (document-creation-time :before s10y)
               (document-creation-time :before s10b)
               (document-creation-time :before s10is)
               (document-creation-time :before s10p)
               (document-creation-time :before s10x)
               (document-creation-time :before s10j)
               (document-creation-time :before s10v2)
               (document-creation-time :before s10r)
               (document-creation-time :before s10xi)
               (document-creation-time :before s10xf)
               (document-creation-time :before s10hy)
               (document-creation-time :before s10z)
               (document-creation-time :before s11x)
               (document-creation-time :before s11j)
               (document-creation-time :before s12d)
               (document-creation-time :before s12jt)
               (document-creation-time :before s12de)
               (document-creation-time :before s12c)
               (document-creation-time :overlap s12l)
               (document-creation-time :before s12q)
               (document-creation-time :before s12y)
               (document-creation-time :before s12p)
               (document-creation-time :overlap s12t)
               (document-creation-time :before s12j2)
               (document-creation-time :before s12tw)
               (document-creation-time :before s13c)
               (document-creation-time :overlap s13i)
               (document-creation-time :before s13j)
               (document-creation-time :overlap s13y)
               (s3f :before s2s)
               (s4c :before s3f)
               (s5t :before s4c)
               (s6c :before s5t)
               (s7f :before s6c)
               (s9t :before s7f)
               (s10y :before s9t)
               (s11x :before s10y)
               (s12d :before s11x)
               (s13c :before s12d))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s2s)
            (author :full-affirmative s2ob)
            (author :full-affirmative s2p1)
            (author :full-affirmative s2p2)
            (author :full-affirmative s2p3)
            (author :full-affirmative s2p4)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d1)
            (author :full-affirmative s4d2)
            (author :full-affirmative s4d3)
            (author :full-affirmative s4d4)
            (author :full-affirmative s4dq)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4sn)
            (author :full-affirmative s4y)
            (author :full-affirmative s5t)
            (author :full-affirmative s5a)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-affirmative s5d)
            (author :full-affirmative s6c)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s8c)
            (author :full-affirmative s9t)
            (author :full-affirmative s9w)
            (author :full-affirmative s9s)
            (author :full-affirmative s10y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10n)
            (author :full-affirmative s10is)
            (author :full-affirmative s10p)
            (author :full-affirmative s10x)
            (author :full-affirmative s10j)
            (author :full-affirmative s10v2)
            (author :full-affirmative s10r)
            (author :full-affirmative s10xi)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10z)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s12d)
            (author :full-affirmative s12jt)
            (author :full-affirmative s12de)
            (author :full-affirmative s12c)
            (author :full-affirmative s12l)
            (author :full-affirmative s12q)
            (author :full-affirmative s12y)
            (author :full-affirmative s12p)
            (author :full-affirmative s12t)
            (author :full-affirmative s12j2)
            (author :full-negative s12tw)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-affirmative s13y))
    :coref ((s1q :same-event s2eq)
            (s1q :same-event s3dq)
            (s1q :same-event s4q)
            (s1q :same-event s5q)
            (s1q :same-event s6eq)
            (s1k :same-entity s3t)
            (s1k :same-entity s4tc)
            (s1k :same-entity s7tc)
            (s1c :same-entity s2cty)
            (s9f :same-entity s10f)
            (s9f :same-entity s10pr)
            (s12z :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG1 (s1e / 地震
        :mod (逆冲)
        :place (s1o / 近海
            :op1 (s1c / county
                :name (s1n / name :op1 "花莲" :op2 "县")
                :part-of (s1tw / country
                    :name (s1tn / name :op1 "台湾")))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (上午) :time (h7m58s9))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2d / 资料
        :ARG1-of (s2o / 观测-01
            :ARG0 (s2w / government-organization
                :name (s2wn / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2a / and
        :op1 (s2p / 位于-01
            :ARG0 (s2z / 震中)
            :ARG1 (s2g / and
                :op1 (北纬 :quant 23.77 :unit (度))
                :op2 (东经 :quant 121.66 :unit (度)))
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2m / 震级
                :mod (里氏)
                :part-of (s2e / 地震))
            :ARG1 (seismic-quantity :quant 7.2 :scale (ML))
            :aspect performance)
        :op3 (深度
            :part-of (s2q / 震源)
            :quant 15.5
            :unit (千米))
        :op4 (s2o2 / 观测-01
            :ARG0 s2w
            :ARG1 (s2i / and
                :op1 (烈度 :mod (最大) :quant 6 :mod (强))
                :op2 (烈度 :quant 8 :unit (度) :scale (s2h / 表 :mod (麦加利))))
            :place (human-settlement
                :name (name :op1 "和平" :op2 "村")
                :part-of (human-settlement
                    :name (name :op1 "秀林" :op2 "乡")
                    :part-of (county :name (name :op1 "花莲" :op2 "县"))))
            :aspect performance)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(and
    :op1 (s3f / 发布-01
        :ARG0 (台 :mod (全))
        :ARG1 (s3w / 警报
            :quant 2
            :unit (则)
            :mod (级 :mod (国家)))
        :temporal (期间 :op1 (s3e / 地震))
        :aspect performance)
    :op2 (s3i / identity-91
        :ARG1 s3w
        :ARG2 (and
            :op1 (s3t1 / date-entity :dayperiod (上午) :time (h7m58s18))
            :op2 (s3t2 / date-entity :dayperiod (上午) :time (h7m58s24)))
        :mod (分别)))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4e / 地震 :mod (该))
        :ARG1 (and
            :op1 (s4l / 罹难-01 :ARG0 (人 :quant 17) :aspect performance)
            :op2 (s4r / 受伤-01 :ARG0 (人 :quant 1155) :aspect performance)
            :op3 (s4k / 留置-01 :ARG1 (人 :quant 37) :aspect performance)
            :op4 (s4f / 失联-00 :ARG0 (人 :quant 2) :aspect performance))
        :place (台 :mod (全))
        :temporal (截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time (h11m45)))
        :aspect performance)
    :op2 (or
        :op1 (s4dt / 倒塌-01 :ARG0 (s4h / 房屋 :quant (很多) :unit (栋)) :aspect performance)
        :op2 (s4bt / 半倒-00 :ARG0 s4h :aspect performance))
    :op3 (s4y / 损毁-01
        :ARG1 (基建 :quant (很多) :example (and :op1 (道路) :op2 (桥梁) :op3 (流水线 :mod (维生)) :op4 (学校)))
        :extent (程度 :mod (不同))
        :aspect performance)
    :op4 (s4x / 严重-01
        :ARG1 (灾情 :place (东部 :part-of (s4tw / country :name (s4tn / name :op1 "台湾"))))
        :degree intensifier
        :aspect state))

# ::snt 5
# sentence level graph:
(have-reason-91
    :ARG1 (s5c / consecutive
        :op1 (s5s / 停驶-00
            :ARG1 (and
                :op1 (railway-line :name (name :op1 "台铁" :op2 "北回线"))
                :op2 (高铁)
                :op3 (系统 :mod (捷运) :quant (各)))
            :mod (全面)
            :aspect performance)
        :op2 (s5b / 启动-01
            :ARG0 (业者 :mod (客运) :quant (很多))
            :ARG1 (and
                :op1 (s5j / 接驳-01 :ARG1 (s5p / 人潮 :mod (通勤)) :mod (临时) :aspect performance)
                :op2 (s5o / 疏运-00 :ARG1 s5p :aspect performance))
            :aspect performance))
    :ARG2 (s5f / 发生-01
        :ARG1 (s5e / 地震)
        :temporal (时 :op1 (s5a / 适逢-00 :ARG1 (时段 :mod (高峰) :mod (通勤)) :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(have-reason-91
    :ARG1 (s6f / 封闭-01
        :ARG1 (s6a / and
            :op1 (road :name (name :op1 "中横公路"))
            :op2 (road :name (name :op1 "苏花公路"))
            :op3 (road :name (name :op1 "苏花改")))
        :mod (均)
        :aspect performance)
    :ARG2 (s6y / 影响-01
        :ARG0 (s6e / 地震)
        :ARG1 s6a
        :aspect performance))

# ::snt 7
# sentence level graph:
(and
    :op1 (s7f / 发生-01
        :place (s7t / country :name (s7tn / name :op1 "台湾"))
        :ARG1 (s7e / 地震
            :quant 7
            :unit (次)
            :mod (规模
                :ARG1-of (s7d / 达到-01 :ARG1 (at-least :op1 7.0) :aspect state)))
        :temporal (期间 :op1 (s7x / temporal-quantity :quant 50 :unit (年) :mod (过去)))
        :aspect performance)
    :op2 (identity-91
        :ARG1 (s7l / 地震
            :quant 1
            :unit (次)
            :mod (最近)
            :mod (震级
                :ARG1-of (s7d2 / 达到-01 :ARG1 (at-least :op1 7.0) :aspect state)))
        :ARG2 (earthquake
            :name (name :op1 "恒春")
            :temporal (date-entity :year 2006))))

# ::snt 8
# sentence level graph:
(s8w / 争议-01
    :aspect state)

# ::snt 9
# sentence level graph:
(and
    :op1 (s9p / 贴出-01
        :ARG0 (s9f / individual-person
            :name (s9fn / name :op1 "傅崐萁")
            :ARG1-of (have-org-role-92
                :ARG2 (political-party :name (name :op1 "中国" :op2 "国民党"))
                :ARG3 (委员 :mod (立法))))
        :ARG1 (状况 :mod (灾情) :possessor s9f)
        :ARG2 (cultural-artifact :name (name :op1 "Facebook"))
        :temporal (s9t / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9x / 散落-01
        :ARG0 (物品 :place (中 :op1 (屋)))
        :ARG1 (地 :quant 1)
        :aspect performance)
    :op3 (s9o / 外宿-00
        :ARG0 s9f
        :companion (s9w / individual-person
            :name (s9wn / name :op1 "徐榛蔚")
            :ARG1-of (identity-91 :ARG2 (妻子))
            :ARG1-of (have-org-role-92
                :ARG2 (county :name (name :op1 "花莲" :op2 "县"))
                :ARG3 (县长)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(consecutive
    :op1 (s10b / 批评-01
        :ARG0 (网友 :quant (很多))
        :ARG1 (and
            :op1 (s10c / 收礼-00
                :ARG0 (s10f / individual-person :name (s10fn / name :op1 "傅崐萁"))
                :aspect performance)
            :op2 (identity-91 :ARG1 s10f :ARG2 (民脂民膏)))
        :temporal (后 :op1 (s10pb / 发布-01 :ARG1 (s10v / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10r / 移除-00
        :ARG0 s10f
        :ARG1 s10v
        :temporal (之后)
        :aspect performance)
    :op3 (s10t / 表示-01
        :ARG0 s10f
        :ARG1 (and
            :op1 (s10q / 惜福-00 :ARG0 (person :refer-person 1st :refer-number plural) :aspect activity)
            :op2 (s10z / 造-01 :ARG0 (person :refer-person 1st :refer-number plural) :ARG1 (口业 :mod (任何)) :aspect activity)
            :op3 (s10h / 祸延-00 :ARG1 (子孙) :aspect performance))
        :temporal (s10j / 接受-01
            :ARG0 s10f
            :ARG1 (s10y / 访问-01 :ARG0 (媒体) :ARG1 s10f :aspect performance)
            :temporal (s10d / date-entity :day 6)
            :aspect performance)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11y / 议员
        :quant 28
        :unit (位)
        :example (and
            :op1 (s11z / individual-person
                :name (s11zn / name :op1 "张维倩")
                :ARG1-of (have-org-role-92
                    :ARG2 (议会 :place (city :name (name :op1 "新北市")))
                    :ARG3 (总召 :mod (党团 :mod (political-party :name (name :op1 "民主" :op2 "进步" :op3 "党"))))))
            :op2 (等)))
    :ARG1 (s11c / 捐出-01
        :ARG0 s11y
        :ARG1 (and
            :op1 (薪资 :quant 2000 :unit (元) :mod (每人))
            :op2 (monetary-quantity :quant 56000 :unit (元))))
    :temporal (s11t / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(and
    :op1 (s12d / 对比-01
        :ARG0 (s12w / individual-person
            :name (s12wn / name :op1 "王如意")
            :ARG1-of (have-rel-role-92
                :ARG2 (s12z / individual-person
                    :name (s12zn / name :op1 "张启楷")
                    :ARG1-of (have-org-role-92
                        :ARG2 (political-party :name (name :op1 "台湾" :op2 "民众" :op3 "党"))
                        :ARG3 (委员 :mod (立法))))
                :ARG3 (主任 :mod (办公室 :mod (国会)))
                :ARG4 (委员 :mod (立法))))
        :ARG1 (and
            :op1 (s12cx / 捐-01
                :ARG0 (职员 :mod (全体) :part-of (议会 :place (county :name (name :op1 "金门" :op2 "县"))))
                :ARG1 (薪资 :mod (所得) :quant 1 :unit (日))
                :aspect performance)
            :op2 (s12mq / monetary-quantity :quant 56000 :unit (元)))
        :aspect performance)
    :op2 (s12c / 称-02
        :ARG0 s12w
        :ARG1 (s12l / 离谱-01 :ARG1 s12mq :degree intensifier :aspect state)
        :aspect performance)
    :op3 (s12q / 质疑-01
        :ARG0 (公众)
        :ARG1 (identity-91 :ARG1 (发言 :possessor s12z) :ARG2 (勒索 :mod (道德)))
        :temporal (之后)
        :aspect performance)
    :op4 (s12j / 引用-01
        :ARG0 (s12n / 网民)
        :ARG1 (s12p / 言论
            :ARG0 (s12k / individual-person
                :name (s12kn / name :op1 "柯文哲")
                :ARG1-of (have-org-role-92 :ARG3 (主席 :mod (党))))
            :temporal (任内 :op1 (市长 :place (city :name (name :op1 "台北市"))))
            :topic (and
                :op1 (s12t / 讨厌-01 :ARG0 s12k :ARG1 (s12e / 遇到-01 :ARG0 s12k :ARG1 (灾难 :example (and :op1 (地震) :op2 (等)))) :degree intensifier :aspect state)
                :op2 (s12g / 贪污-01 :ARG0 s12k :polarity - :aspect performance)))
        :aspect performance)
    :op5 (s12b / 批评-01
        :ARG0 s12n
        :ARG1 s12p
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person
        :name (s13zn / name :op1 "张启楷"))
    :ARG1 (and
        :op1 (identity-91
            :ARG1 (s13d / 捐-01 :ARG0 (人 :quant (每个)) :ARG1 (多少) :aspect performance)
            :ARG2 (心意 :quant 1 :unit (份)))
        :op2 (问题 :polarity - :mod (多少))
        :op3 (s13y / 一心-00
            :ARG1 (人 :mod (台湾) :refer-person 1st :refer-number plural)
            :aspect state))
    :temporal (节骨眼 :mod (救灾) :mod (这))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1f)
        (s3t1 :overlap s1d)
        (s3t2 :overlap s1d)
        (s3f :overlap s1f)
        (document-creation-time :before s2x)
        (s2x :after s1f)
        (document-creation-time :before s4d)
        (s4d :overlap s4z)
        (s4z :after s2x)
        (s5s :after s4z)
        (s6f :after s5s)
        (document-creation-time :before s7x)
        (s7f :overlap s7x)
        (document-creation-time :before s9t)
        (s9t :overlap s9p)
        (s9p :after s6f)
        (s9o :after s9p)
        (document-creation-time :before s10d)
        (s10d :overlap s10j)
        (s10b :after s9p)
        (s10r :after s10b)
        (document-creation-time :before s11t)
        (s11t :overlap s11a)
        (s11a :after s10b)
        (s12d :after s11a)
        (document-creation-time :before s13c)
        (s13c :after s12d))
    :modal ((root :modal author)
        (author :full-affirmative s1f)
        (author :full-affirmative s2x)
        (author :full-affirmative s2o)
        (author :full-affirmative s2o2)
        (author :full-affirmative s2p)
        (author :full-affirmative s2r)
        (author :full-affirmative s3f)
        (author :full-affirmative s4z)
        (author :full-affirmative s4l)
        (author :full-affirmative s4r)
        (author :full-affirmative s4k)
        (author :full-affirmative s4f)
        (author :full-affirmative s4dt)
        (author :full-affirmative s4bt)
        (author :full-affirmative s4y)
        (author :full-affirmative s4x)
        (author :full-affirmative s5s)
        (author :full-affirmative s5b)
        (author :full-affirmative s5j)
        (author :full-affirmative s5o)
        (author :full-affirmative s5f)
        (author :full-affirmative s5a)
        (author :full-affirmative s6f)
        (author :full-affirmative s6y)
        (author :full-affirmative s7f)
        (author :full-affirmative s7d)
        (author :full-affirmative s7d2)
        (author :full-affirmative s8w)
        (author :full-affirmative s9p)
        (author :full-affirmative s9x)
        (author :full-affirmative s9o)
        (author :full-affirmative s10b)
        (author :full-affirmative s10pb)
        (author :full-affirmative s10c)
        (author :full-affirmative s10r)
        (author :full-affirmative s10t)
        (author :full-affirmative s10j)
        (author :full-affirmative s10y)
        (author :full-affirmative s10q)
        (author :full-affirmative s10z)
        (author :full-affirmative s10h)
        (author :full-affirmative s11a)
        (author :full-affirmative s11c)
        (author :full-affirmative s12d)
        (author :full-affirmative s12cx)
        (author :full-affirmative s12c)
        (author :full-affirmative s12l)
        (author :full-affirmative s12q)
        (author :full-affirmative s12j)
        (author :full-affirmative s12b)
        (author :full-affirmative s12t)
        (author :full-affirmative s12e)
        (author :full-affirmative s12g)
        (author :full-negative s12g)
        (author :full-affirmative s13c)
        (author :full-affirmative s13d)
        (author :full-affirmative s13y))
    :coref ((s2e :same-event s1e)
        (s3e :same-event s1e)
        (s4e :same-event s1e)
        (s5e :same-event s1e)
        (s6e :same-event s1e)
        (s10f :same-entity s9f)
        (s13z :same-entity s12z)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 地震 :place 近海; name :op1 "花莲"; name :op2 "县"; county :place country; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod None; None; date-entity :time None ... (1 more)
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and; and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; government-organization :name name; name; name :op1 "中央"; name :op2 "气象署"; 显示-01 :ARG1 and; and; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中 ... (82 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :aspect state; 资料 :source government-organization; government-organization :name s2name; s2name; s2name :op1 "中央"; s2name :op2 "气象署"; 显示-01 :ARG1 None; None; None :op1 位于-01; 位于-01; 位于-01 :aspect state; 位于-01 :ARG0 震中 ... (76 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name :op1 "全"; name :op2 "台"; 发布-01 :ARG1 警报; 警报; 警报 :quant 2; 警报 :unit 则; 则; 警报 :mod 国家级; 国家级; 发布-01 :temporal 期间; 期间 ... (11 more)
  you have, the gold does not: 发布-01 :ARG0 country; country; country :mod None; None; country :name name; name :op1 "台湾"; 发布-01 :ARG1 None; None; None :quant 2; None :unit None; None; None :mod None; None; None :mod None ... (18 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; 人; 人 :quant 17; and :op2 受伤-01; 受伤-01 :ARG1 人; 人 ... (60 more)
  you have, the gold does not: None; None :op1 造成-01; 地震 :mod None; None; 造成-01 :ARG1 None; 造成-01 :place country; country; country :mod None; None; country :name name; 造成-01 :temporal None; None; None :op1 None; None ... (71 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and; and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; and :op2 高铁; 高铁; and :op3 系统 ... (44 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 停驶-00; 停驶-00; 停驶-00 :aspect performance; 停驶-00 :ARG1 None; None; None :op1 None; None; None :name None; None; None :op1 "台铁"; None :op2 "北回线" ... (37 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: and :op1 road; road; road :name name; name; name :op1 "中横公路"; and :op2 road; road; road :name name; name; name :op1 "苏花公路"; and :op3 road; road; road :name name; name ... (4 more)
  you have, the gold does not: None; None :ARG1 封闭-01; and :op1 None; None; None :name None; None; None :op1 "中横公路"; None :op1 "苏花公路"; None :op1 "苏花改"; None :name None; None :name None; and :op2 None; and :op3 None; 封闭-01 :mod None ... (3 more)
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: and; and :op1 发生-01; 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7 ... (30 more)
  you have, the gold does not: None; None :op1 发生-01; 发生-01 :mod None; None; 发生-01 :ARG1 None; None; None :quant 7; None :unit None; None; 达到-01 :ARG1 None; 达到-01; 达到-01 :aspect state; 达到-01 :ARG0 None; None ... (33 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; individual-person :name name; name; name :op1 "傅崐萁"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name; name :op1 "国民党" ... (50 more)
  you have, the gold does not: None; None :op1 贴出-01; individual-person :name None; None; None :op1 "傅崐萁"; None :op1 "中国"; None :op2 "国民党"; None :op1 "Facebook"; None :op1 "徐榛蔚"; None :ARG1 individual-person; None; None :ARG2 None; None; None :name None ... (48 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01 :ARG0 网友; 网友; 批评-01 :ARG1 and; and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person :name name; name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural ... (76 more)
  you have, the gold does not: None; None :op1 遭-01; 遭-01; 遭-01 :aspect performance; 遭-01 :ARG0 视频; 遭-01 :ARG1 批评-01; 批评-01 :ARG0 None; None; None :quant None; None; 批评-01 :ARG1 None; None; None :op1 收礼-00; 收礼-00 ... (71 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员; 议员 :quant 28; 议员 :example person; person; person :name name; name; name :op1 "张维倩"; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 总召; 党团 :part 总召; 党团 ... (33 more)
  you have, the gold does not: 宣布-01 :ARG0 None; None; None :op1 individual-person; individual-person; individual-person :name None; None; None :op1 "张维倩"; None :op1 "民主"; None :op2 "进步"; None :op3 "党"; None :ARG1 individual-person; None; None :ARG2 None; None ... (33 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and; and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; individual-person :name name; name; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name ... (124 more)
  you have, the gold does not: None; None :op1 对比-01; 对比-01; 对比-01 :aspect performance; 对比-01 :ARG0 individual-person; individual-person :name None; None; None :op1 "王如意"; None :op1 "金门"; None :op2 "县"; None :op1 "张启楷"; None :op1 "柯文哲"; None :ARG1 individual-person; None ... (98 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; name; name :op1 "张启楷"; person :mod 本人; 本人; 称-02 :ARG1 and; and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person ... (31 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name None; None; None :op1 "张启楷"; individual-person :mod None; None; 称-02 :ARG1 None; None; None :op1 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 捐-01; 捐-01 :aspect performance ... (39 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)) ... (58 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :overlap 位于-01(s2)); (document-creation-time :overlap 为-01(s2)); (document-creation-time :before 观测-01(s2)); (document-creation-time :before 达到-01(s2)); (document-creation-time :before 观测-01(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative 为-01(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (county(s1) :same-entity county(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :before 显示-01(s2)); (地震(s1) :same-event 地震(s3)); (country(s1) :same-entity country(s3)); (document-creation-time :before 罹难-01(s4)); (document-creation-time :before 受伤-01(s4)); (document-creation-time :before 留置-01(s4)); (document-creation-time :before 失联-00(s4)); (document-creation-time :before 倒塌-01(s4)); (document-creation-time :before 半倒-00(s4)); (document-creation-time :before 受到-01(s4)); (document-creation-time :before 损毁-01(s4)); (document-creation-time :overlap 严重-01(s4)); (造成-01(s4) :before 发布-01(s3)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)) ... (77 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod None; None; 地震 :place 近海; 近海 :op1 county; name :op1 "花莲"; name :op2 "县"; country :part county; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod None ... (3 more)
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; government-organization :name name; name; name :op1 "中央"; name :op2 "气象署"; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location ... (79 more)
  you have, the gold does not: 观测-01 :ARG1 资料; 观测-01; 观测-01 :ARG0 government-organization; government-organization :name s2name; s2name; s2name :op1 "中央"; s2name :op2 "气象署"; 观测-01 :aspect performance; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 None; None ... (56 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :unit 则; 则; 警报 :mod 国家级; 国家级; 发布-01 :temporal 期间; 期间; 期间 :op1 地震; 发布-01 :time and ... (7 more)
  you have, the gold does not: None; None :op1 发布-01; 发布-01 :ARG0 None; None; None :mod None; None; 警报 :unit None; None; 警报 :mod None; None; None :mod None; None; 发布-01 :temporal None; None ... (16 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; 人; 人 :quant 17; and :op2 受伤-01; 受伤-01 :ARG1 人; 人 ... (56 more)
  you have, the gold does not: s4and; s4and :op1 造成-01; 地震 :mod None; None; 造成-01 :ARG1 None; None; None :op1 罹难-01; 罹难-01 :ARG0 None; None; None :quant 17; None :quant 1155; None :quant 37; None :quant 2; None :op2 受伤-01 ... (58 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and; and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; and :op2 高铁; 高铁; and :op3 系统 ... (44 more)
  you have, the gold does not: None; None :ARG1 consecutive; consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 None; None; None :op1 None; None; None :name None; None; None :op1 "台铁"; None :op2 "北回线"; None :op2 None ... (40 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: and :op1 road; road; road :name name; name; name :op1 "中横公路"; and :op2 road; road; road :name name; name; name :op1 "苏花公路"; and :op3 road; road; road :name name; name ... (4 more)
  you have, the gold does not: None; None :ARG1 封闭-01; and :op1 None; None; None :name None; None; None :op1 "中横公路"; None :op1 "苏花公路"; None :op1 "苏花改"; None :name None; None :name None; and :op2 None; and :op3 None; 封闭-01 :mod None ... (3 more)
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: and; and :op1 发生-01; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; 次; frequency-quantity :quant 7; 发生-01 :place region; region ... (28 more)
  you have, the gold does not: None; None :op1 发生-01; 发生-01 :place country; country; country :name s7name; s7name; s7name :op1 "台湾"; 地震 :quant 7; 地震 :unit None; None; 地震 :mod None; None; 达到-01 :ARG1 None; 达到-01 ... (34 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; individual-person :name name; name; name :op1 "傅崐萁"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name; name :op1 "国民党" ... (47 more)
  you have, the gold does not: None; None :op1 贴出-01; individual-person :name s9name; s9name; s9name :op1 "傅崐萁"; None :ARG1 individual-person; None; None :ARG2 None; None; None :name None; None; None :op1 "中国"; None :op2 "国民党"; None :op1 "Facebook" ... (43 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01 :ARG0 网友; 网友; 批评-01 :ARG1 and; and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到 ... (71 more)
  you have, the gold does not: None; None :op1 批评-01; 批评-01 :ARG0 None; None; None :quant None; None; 批评-01 :ARG1 None; None; None :op1 收礼-00; 收礼-00; 收礼-00 :ARG0 individual-person; 收礼-00 :aspect performance; None :op2 None; None ... (43 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; name; name :op1 "张维倩"; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name ... (29 more)
  you have, the gold does not: 议员 :unit None; None; 议员 :example None; None; None :op1 individual-person; individual-person; individual-person :name s11name; s11name; s11name :op1 "张维倩"; None :ARG1 individual-person; None; None :ARG2 None; None; None :place None ... (33 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and; and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; individual-person :name name; name; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name ... (122 more)
  you have, the gold does not: None; None :op1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; individual-person :name s12name; s12name; s12name :op1 "王如意"; None :ARG1 individual-person; None; None :ARG2 individual-person; individual-person :name s12name; s12name; s12name :op1 "张启楷"; None :ARG1 individual-person ... (102 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; 本人; 称-02 :ARG1 and; and; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个 ... (27 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; 称-02 :ARG1 None; None; None :op1 None; None; None :ARG1 捐-01; 捐-01 :ARG0 None; None; None :quant None; None; None :mod None; None ... (22 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)) ... (62 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (显示-01(s2) :after 发生-01(s1)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (地震(s2) :same-event 地震(s1)); (date-entity(s3) :overlap date-entity(s1)); (date-entity(s3) :overlap date-entity(s1)); (发布-01(s3) :overlap 发生-01(s1)); (地震(s3) :same-event 地震(s1)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :after 显示-01(s2)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)); (author :full-affirmative 严重-01(s4)); (地震(s4) :same-event 地震(s1)); (停驶-00(s5) :after 造成-01(s4)); (author :full-affirmative 停驶-00(s5)); (author :full-affirmative 疏运-00(s5)); (author :full-affirmative 适逢-00(s5)); (地震(s5) :same-event 地震(s1)); (封闭-01(s6) :after 停驶-00(s5)); (地震(s6) :same-event 地震(s1)); (document-creation-time :before temporal-quantity(s7)); (发生-01(s7) :overlap temporal-quantity(s7)); (author :full-affirmative 达到-01(s7)); (author :full-affirmative 达到-01(s7)) ... (27 more)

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
(s1and / and
    :op1 (s1a / 批准-01
        :aspect performance
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1o / religious-organization
                    :name (s1on / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1b / 祝福-01
            :aspect performance
            :ARG0 (s1sf / 神父)
            :ARG1 (s1jh / 结合-02
                :aspect state
                :ARG1 (s1bl / 伴侣
                    :mod (s1tg / 同性)))))
    :op2 (s1x / 受到-01
        :aspect state
        :polarity -
        :ARG0 s1bl
        :ARG1 (s1k / 考究-00
            :aspect activity
            :mod (s1dd / 道德))
        :temporal (s1sh / 认为-01
            :aspect performance
            :ARG0 (s1pp / person
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s1q / 获得-01
                :aspect performance
                :ARG0 s1pp
                :ARG1 (s1and2 / and
                    :op1 (s1en / 恩典
                        :possessor (s1gd / individual-person
                            :name (s1gn / name :op1 "上帝")))
                    :op2 (s1ci / 慈爱
                        :possessor s1gd)))))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG1 (s2ip / implicit-predicate)
    :ARG2 (s2r / 重申-01
        :aspect performance
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2and / and
            :op1 (s2m / identity-91
                :aspect state
                :ARG1 (s2mar / 婚姻
                    :mod (s2zi / 只))
                :ARG2 (s2z / 之间
                    :op1 (s2and2 / and
                        :op1 (s2nan / 男
                            :quant 1)
                        :op2 (s2nv / 女
                            :quant 1))))
            :op2 (s2jz / 进行-01
                :aspect performance
                :polarity -
                :ARG1 (s2yi / 仪式
                    :mod (s2zf / 祝福-01
                        :aspect performance))
                :companion (s2jh / 结合-02
                    :aspect state
                    :mod (s2mi / 民事))
                :mod (s2tong / 同时))
            :op3 (s2cx / 出现-01
                :aspect performance
                :polarity -
                :mod (s2yi2 / 亦)
                :ARG1 (s2and3 / and
                    :op1 (s2fz / 服饰
                        :mod (s2hl / 婚礼))
                    :op2 (s2sy / 手势
                        :mod s2hl)))))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :aspect performance
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3q / 允许-01
            :aspect process
            :ARG0 s3p
            :ARG1 (s3sf / 神父)
            :ARG2 (s3bl / 祝福-01
                :aspect process
                :ARG0 s3sf
                :ARG1 (s3pa / 伴侣
                    :mod (s3tg / 同性))
                :place (s3xi / 下
                    :op1 (s3qk / 情况
                        :mod (s3mou / 某些)))))))
    :op2 (s3y / 具有-01
        :aspect state
        :ARG0 s3q
        :ARG1 (s3yy / 意义
            :mod (s3zh / 重要))
        :affectee (s3sq / 社区
            :mod (s3tq / 同性恋)
            :part-of (s3zhong / 中
                :op1 (s3jh2 / 教会
                    :mod (s3tian / 天主教)
                    :place (s3rm / city
                        :name (s3rmn / name :op1 "罗马")))))))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4bb / 表示-01
        :aspect performance
        :ARG0 (s4g / country
            :name (s4gn / name :op1 "梵蒂冈"))
        :ARG1 (s4y / 允许-01
            :aspect performance
            :ARG0 s4g
            :ARG1 (s4sf / 神父)
            :ARG2 (s4jb / 祝福-01
                :aspect performance
                :ARG0 s4sf
                :ARG1 (s4and / and
                    :op1 (s4tp / 伴侣
                        :mod (s4tg / 同性))
                    :op2 (s4fp / 伴侣
                        :mod (s4ft / 传统
                            :polarity -)))
                :place (s4xi / 下
                    :op1 (s4qk / 情况
                        :mod (s4mo / 某些)))))))
    :ARG2 (s4and2 / and
        :op1 (s4cc / 成为-01
            :aspect state
            :polarity -
            :ARG0 (s4this / thing
                :refer-number singular
                :refer-person 3rd)
            :ARG1 (s4bu / 部分
                :part-of (s4yi / 仪式
                    :mod (s4zs / 正式)
                    :mod (s4jt / 教堂))))
        :op2 (s4lx / 联系-01
            :aspect performance
            :polarity -
            :ARG0 s4this
            :mod (s4ye / 也)
            :ARG1 (s4or / or
                :op1 (s4hm / 结合-02
                    :aspect state
                    :mod (s4mj / 民事))
                :op2 (s4hl / 婚礼)))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :aspect performance
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5f / 发布-01
            :aspect performance
            :ARG0 (s5g / country
                :name (s5gn / name :op1 "梵蒂冈"))
            :ARG1 (s5w / 文件
                :quant 1
                :unit (s5fe / 份))))
    :op2 (s5c / 宣布-01
        :aspect performance
        :ARG0 s5p
        :ARG1 (s5x / 变化
            :mod (s5zh / 这)
            :topic (s5or / or
                :op1 (s5zu / 阻止-01
                    :aspect performance
                    :polarity -
                    :ARG0 (s5ren / 人
                        :refer-number plural)
                    :ARG1 (s5jc / 接触-01
                        :aspect performance
                        :ARG0 (s5jiao / 教会)
                        :ARG1 (s5rn / 人
                            :ARG0-of (s5xj / 寻求-01
                                :aspect performance
                                :ARG1 (s5bz / 帮助-01
                                    :aspect performance
                                    :ARG0 (s5sd / individual-person
                                        :name (s5sdn / name :op1 "上帝")))
                                :instrument (s5jb / 祝福-01
                                    :aspect performance
                                    :mod (s5jd / 简单))
                                :place (s5ci / 下
                                    :op1 (s5qk / 情况
                                        :mod (s5gz / 各种)))))))
                :op2 (s5jn / 禁止-01
                    :aspect performance
                    :polarity -
                    :ARG0 s5ren
                    :ARG1 s5jc))))))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6bb / 表示-01
        :aspect performance
        :ARG0 (s6g / country
            :name (s6gn / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :aspect state
            :ARG0 (s6t / thing
                :refer-number singular
                :refer-person 3rd)
            :ARG1 (s6bi / 标志
                :topic (s6and / and
                    :op1 (s6y / 欢迎-01
                        :aspect performance
                        :ARG0 (s6sd / individual-person
                            :name (s6sdn / name :op1 "上帝"))
                        :ARG1 (s6rn / 人
                            :quant (s6all / 所有)))
                    :op2 (s6z / 接纳-01
                        :aspect performance
                        :ARG0 (s6tc / individual-person
                            :name (s6tcn / name :op1 "天主"))
                        :ARG1 (s6rn2 / 人
                            :quant (s6all2 / 所有))))))))
    :ARG2 (s6zw / 指出-01
        :aspect performance
        :ARG0 (s6wj / 文件
            :mod (s6gai / 该))
        :ARG1 (s6pr / 做出-01
            :aspect process
            :ARG0 (s6sf / 神父)
            :ARG1 (s6jd / 决定-01
                :aspect performance)
            :place (s6sh / 上
                :op1 (s6jc / 基础
                    :mod (s6zu / 逐案))))))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :aspect performance
    :ARG0 (s7g / country
        :name (s7gn / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视为-01
        :aspect state
        :mod (s7rr / 仍然)
        :ARG0 s7g
        :ARG1 (s7hy / 婚姻)
        :ARG2 (s7zj / 之间
            :op1 (s7and / and
                :op1 (s7y1 / 男
                    :quant 1)
                :op2 (s7y2 / 女
                    :quant 1)))))

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :aspect performance
    :ARG0 (s8p / individual-person
        :name (s8n / name
            :op1 "费尔南德斯"
            :op2 "（"
            :op3 "Víctor"
            :op4 "Manuel"
            :op5 "Fernández"
            :op6 "）")
        :ARG1-of (s8h / have-org-role-91
            :ARG3 (s8bz / 部长
                :mod (s8bu / 部
                    :mod (s8j / 教义))))
        :ARG1-of (s8h2 / have-org-role-91
            :ARG3 (s8zj / 主教
                :mod (s8zo / 总))))
    :ARG1 (s8jz / 坚定-01
        :aspect state
        :mod (s8rr / 仍然)
        :ARG1 (s8sy / 声明
            :mod (s8xin / 新))
        :topic (s8fa / 方面
            :op1 (s8jy / 教义
                :mod (s8ch / 传统)
                :possessor (s8jh / 教会)
                :topic (s8hm / 婚姻)))))

# ::snt 9
# sentence level graph:
(s9b / and
    :op1 (s9gj / 根据-01
        :aspect state
        :ARG1 (s9s / 声明
            :mod (s9z / 这)))
    :op2 (s9a / 要求-02
        :aspect performance
        :polarity -
        :ARG1 (s9p / 人
            :ARG0-of (s9j / 接受-01
                :aspect performance
                :ARG1 (s9zf / 祝福-01
                    :aspect performance)))
        :ARG2 (s9d / 达到-01
            :aspect performance
            :ARG0 s9p
            :mod (s9sx / 事先)
            :ARG1 (s9and / and
                :op1 (s9wm / 完美-01
                    :aspect state
                    :mod (s9dd / 道德))
                :op2 (s9fx / 分析-01
                    :aspect performance
                    :mod (s9dd2 / 道德)
                    :mod (s9bc / 彻底))))))

# ::snt 10
# sentence level graph:
(s10bb / 表示-01
    :aspect performance
    :temporal (s10y / date-entity
        :year 2021)
    :ARG0 (s10g / country
        :name (s10gn / name :op1 "梵蒂冈"))
    :ARG1 (s10hr / have-reason-91
        :ARG1 (s10b1 / 祝福-01
            :aspect performance
            :polarity -
            :ARG0 (s10sf / 神父)
            :ARG1 (s10hw / 婚姻
                :mod (s10tg / 同性)))
        :ARG2 (s10b2 / 祝福-01
            :aspect performance
            :polarity -
            :ARG0 (s10gd / individual-person
                :name (s10gn2 / name :op1 "上帝"))
            :ARG1 (s10ze / 罪恶))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :aspect state
        :ARG1 (s11b / 祝福-01
            :aspect state
            :place (s11tj / 天主教堂))
        :ARG2 (s11lb / 仪式
            :mod (s11lm / 礼拜)
            :mod (s11or / or
                :op1 (s11qz / 祈祷-00
                    :aspect activity)
                :op2 (s11qj / 祈求-01
                    :aspect performance))))
    :op2 (s11zh / 执行-01
        :aspect performance
        :mod (s11tt / 通常)
        :ARG0 (s11sf / 神父)
        :ARG1 s11b)
    :op3 (s11qq / 请求-01
        :aspect performance
        :ARG0 s11sf
        :ARG1 (s11gd / individual-person
            :name (s11gn / name :op1 "上帝"))
        :ARG2 (s11bi / 表示-01
            :aspect performance
            :ARG0 s11gd
            :ARG1 (s11rc / 仁慈-01
                :aspect state)
            :ARG2 (s11or2 / or
                :op1 (s11rn / 人
                    :ARG1-of (s11zb / 祝福-01
                        :aspect performance))
                :op2 (s11rm / 人民))))
    :op4 (s11hc / have-concession-91
        :ARG1 (s11bm / 表明-01
            :aspect performance
            :ARG0 (s11gc / 改变-01
                :aspect performance
                :polarity -
                :ARG0 s11tj
                :ARG1 (s11lj / 立场
                    :mod (s11jb / 基本)
                    :possessor s11tj))
            :ARG1 (s11hj / 缓和-01
                :aspect performance
                :ARG1 (s11lj2 / 立场
                    :possessor s11tj
                    :topic (s11sh / 上
                        :op1 (s11wq / 问题
                            :mod (s11zh3 / 这)))
                    :mod (s11yd / 一定))))
        :ARG2 s11gc))

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12d / 当选-01
        :aspect performance
        :ARG0 (s12f / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12y / date-entity
            :year 2013))
    :op2 (s12t / 试图-01
        :aspect activity
        :mod (s12yz / 一直)
        :ARG0 s12f
        :ARG1 (s12x / 吸引-02
            :aspect performance
            :ARG0 (s12g / 改变-01
                :aspect performance
                :ARG0 s12f
                :ARG1 (s12dj / 教义
                    :mod (s12dd / 道德)
                    :mod (s12mz / 某些)))
            :ARG1 (s12q / 群体
                :mod (s12xb / 少数)
                :mod (s12x2 / 性))
            :ARG2 (s12jr / 进入-01
                :aspect performance
                :ARG0 s12q
                :ARG1 (s12jh / 教会)))))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13j / 教导-01
        :aspect state
        :mod (s13l / 例如)
        :ARG0 (s13jh / 教会)
        :ARG1 (s13g / 者
            :mod (s13tl / 同性恋))
        :ARG2 (s13iq / identity-91
            :aspect state
            :polarity -
            :ARG1 (s13xy / 吸引-01
                :aspect state
                :mod (s13tx / 同性))
            :ARG2 (s13zz / 罪)))
    :ARG2 (s13yd / identity-91
        :aspect state
        :mod (s13q / 却)
        :ARG1 (s13xw / 行为
            :mod (s13tx2 / 同性)
            :mod (s13xg / 性))
        :ARG2 (s13zz2 / 罪)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1a :overlap s1b)
               (s1b :overlap s1jh)
               (s1a :overlap s1x)
               (s1x :overlap s1sh)
               (s1x :overlap s1k)
               (s1sh :overlap s1q)
               (document-creation-time :before s2r)
               (s2r :overlap s2m)
               (s2r :overlap s2jz)
               (s2jz :overlap s2zf)
               (s2jz :overlap s2jh)
               (s2r :overlap s2cx)
               (document-creation-time :before s3b)
               (s3b :overlap s3q)
               (s3q :overlap s3bl)
               (s3b :overlap s3y)
               (document-creation-time :before s4bb)
               (s4bb :overlap s4y)
               (s4y :overlap s4jb)
               (s4bb :overlap s4cc)
               (s4cc :overlap s4lx)
               (document-creation-time :before s5d)
               (s5d :overlap s5b)
               (s5b :overlap s5f)
               (s5b :overlap s5c)
               (s5c :overlap s5zu)
               (s5zu :overlap s5jc)
               (s5jc :overlap s5jn)
               (s5jc :overlap s5xj)
               (s5xj :overlap s5bz)
               (s5xj :overlap s5jb)
               (document-creation-time :before s6bb)
               (s6bb :overlap s6zw)
               (s6bb :overlap s6c)
               (s6c :overlap s6y)
               (s6c :overlap s6z)
               (s6zw :overlap s6pr)
               (s6pr :overlap s6jd)
               (document-creation-time :before s7a)
               (s7a :overlap s7sh)
               (document-creation-time :before s8a)
               (s8a :overlap s8jz)
               (document-creation-time :overlap s9a)
               (s9a :overlap s9gj)
               (s9a :overlap s9d)
               (s9a :overlap s9j)
               (s9j :overlap s9zf)
               (s9d :overlap s9wm)
               (s9d :overlap s9fx)
               (document-creation-time :before s10y)
               (s10y :overlap s10bb)
               (s10bb :overlap s10b1)
               (s10bb :overlap s10b2)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11b)
               (s11i :overlap s11zh)
               (s11i :overlap s11qq)
               (s11qq :overlap s11bi)
               (s11bi :overlap s11rc)
               (s11rn :overlap s11zb)
               (s11i :overlap s11qz)
               (s11i :overlap s11qj)
               (document-creation-time :overlap s11bm)
               (s11bm :overlap s11gc)
               (s11bm :overlap s11hj)
               (document-creation-time :before s12y)
               (s12y :overlap s12d)
               (s12d :after s12t)
               (s12t :overlap s12x)
               (s12x :overlap s12g)
               (s12x :overlap s12jr)
               (document-creation-time :overlap s13j)
               (s13j :overlap s13iq)
               (s13iq :overlap s13xy)
               (s13j :overlap s13yd))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :neutral-affirmative s1b)
            (author :full-affirmative s1jh)
            (author :full-negative s1x)
            (author :full-affirmative s1sh)
            (author :full-affirmative s1k)
            (author :full-affirmative s1q)
            (author :full-affirmative s2r)
            (author :full-affirmative s2m)
            (author :full-negative s2jz)
            (author :full-affirmative s2zf)
            (author :full-affirmative s2jh)
            (author :full-negative s2cx)
            (author :full-affirmative s3b)
            (author :full-affirmative s3q)
            (author :neutral-affirmative s3bl)
            (author :full-affirmative s3y)
            (author :full-affirmative s4bb)
            (author :neutral-affirmative s4y)
            (author :neutral-affirmative s4jb)
            (author :full-negative s4cc)
            (author :full-negative s4lx)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s5c)
            (author :full-negative s5zu)
            (author :full-affirmative s5jc)
            (author :full-affirmative s5xj)
            (author :full-affirmative s5bz)
            (author :full-affirmative s5jb)
            (author :full-negative s5jn)
            (author :full-affirmative s6bb)
            (author :partial-affirmative s6c)
            (author :full-affirmative s6y)
            (author :full-affirmative s6z)
            (author :full-affirmative s6zw)
            (author :partial-affirmative s6pr)
            (author :full-affirmative s6jd)
            (author :full-affirmative s7a)
            (author :full-affirmative s7sh)
            (author :full-affirmative s8a)
            (author :full-affirmative s8jz)
            (author :full-affirmative s9gj)
            (author :full-negative s9a)
            (author :full-affirmative s9j)
            (author :full-affirmative s9zf)
            (author :full-affirmative s9d)
            (author :full-affirmative s9wm)
            (author :full-affirmative s9fx)
            (author :full-affirmative s10bb)
            (author :full-negative s10b1)
            (author :full-negative s10b2)
            (author :full-affirmative s11i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11qq)
            (author :full-affirmative s11bi)
            (author :full-affirmative s11rc)
            (author :full-affirmative s11zb)
            (author :full-affirmative s11qz)
            (author :full-affirmative s11qj)
            (author :full-affirmative s11bm)
            (author :full-negative s11gc)
            (author :full-affirmative s11hj)
            (author :full-affirmative s12d)
            (author :full-affirmative s12t)
            (author :full-affirmative s12x)
            (author :full-affirmative s12g)
            (author :full-affirmative s12jr)
            (author :full-affirmative s13j)
            (author :full-negative s13iq)
            (author :full-affirmative s13xy)
            (author :full-affirmative s13yd))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12f)
            (s1gd :same-entity s5sd)
            (s5sd :same-entity s6sd)
            (s6sd :same-entity s10gd)
            (s10gd :same-entity s11gd)
            (s4g :same-entity s5g)
            (s5g :same-entity s6g)
            (s6g :same-entity s7g)
            (s7g :same-entity s10g)
            (s1sf :same-entity s3sf)
            (s3sf :same-entity s4sf)
            (s4sf :same-entity s10sf)
            (s10sf :same-entity s11sf)
            (s1bl :same-entity s3pa)
            (s3pa :same-entity s4tp)
            (s3jh2 :same-entity s5jiao)
            (s5jiao :same-entity s12jh)
            (s12jh :same-entity s13jh)
            (s5w :same-entity s6wj)
            (s8sy :same-entity s9s)
            (s5x :same-entity s6t)
            (s3q :same-event s4y)
            (s1b :same-event s3bl)
            (s3bl :same-event s4jb))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1r / have-reason-91
    :ARG1 (s1p / 批准-01
        :ARG0 (s1f / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1c / 天主教)
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1bl / 祝福-01
            :ARG0 (s1sf / 神父)
            :ARG1 (s1jh / 结合-01
                :ARG1 (s1b / 伴侣
                    :mod (s1t / 同性))
                :aspect state)
            :aspect process)
        :aspect performance)
    :ARG2 (s1rb / 认为-01
        :ARG0 s1f
        :ARG1 (s1sh / 受到-01
            :polarity -
            :ARG0 s1b
            :ARG1 (s1k / 考究-01
                :ARG1 s1b
                :mod (s1d / 道德)
                :aspect performance)
            :temporal (s1sx / 时
                :op1 (s1g / 获得-01
                    :ARG0 s1b
                    :ARG1 (s1en / and
                        :op1 (s1en2 / 恩典
                            :mod (s1sd / 上帝))
                        :op2 (s1ci / 慈爱))
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(but-91
    :ARG1 (s2c / 重申-01
        :ARG0 (s2f / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2i / identity-91
            :ARG1 (s2m / 婚姻)
            :ARG2 (s2z / 之间
                :op1 (and
                    :op1 (男 :quant 1)
                    :op2 (女 :quant 1)))
            :aspect state)
        :aspect performance)
    :ARG2 (and
        :op1 (s2j / 进行-01
            :ARG1 (s2rt / 仪式
                :mod (s2zf / 祝福-01
                    :aspect process))
            :companion (s2jh / 结合-01
                :ARG1 (s2mj / 民事)
                :aspect state)
            :mod (同时)
            :polarity -
            :aspect process)
        :op2 (s2cx / 出现-01
            :ARG1 (and
                :op1 (s2fs / 服饰
                    :mod (s2hl / 婚礼))
                :op2 (s2sy / 手势
                    :mod s2hl))
            :mod (亦)
            :polarity -
            :aspect performance)))

# ::snt 3
# sentence level graph:
(and
    :op1 (s3x / 宣布-01
        :ARG0 (s3f / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3sf / 神父)
            :ARG2 (s3bl / 祝福-01
                :ARG0 s3sf
                :ARG1 (s3b / 伴侣
                    :mod (s3t / 同性))
                :place (s3xia / 下
                    :op1 (s3qk / 情况
                        :mod (s3ms / 某些)))
                :aspect process)
            :aspect state)
        :aspect performance)
    :op2 (s3z / 具有-01
        :ARG0 (s3th / thing
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s3yi / 意义
            :mod (s3zh / 重要))
        :affectee (s3sq / 社区
            :mod (s3ld / 同性恋)
            :part-of (s3tj / 天主教会
                :place (s3lm / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4bi / 表示-01
    :ARG0 (c4 / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4f / 神父)
            :ARG2 (s4bl / 祝福-01
                :ARG0 s4f
                :ARG1 (and
                    :op1 (s4bb / 伴侣
                        :mod (同性))
                    :op2 (伴侣
                        :mod (传统
                            :polarity -)))
                :place (s4xia / 下
                    :op1 (s4qk / 情况
                        :mod (某些)))
                :aspect process)
            :aspect state)
        :ARG2 (and
            :op1 (s4c / 成为-01
                :polarity -
                :ARG0 (s4t / thing
                    :refer-number singular
                    :refer-person 3rd)
                :ARG1 (部分
                    :quant 1
                    :part-of (仪式
                        :mod (教堂
                            :mod (正式))))
                :aspect process)
            :op2 (s4lx / 联系-01
                :polarity -
                :mod (也)
                :ARG0 s4t
                :ARG1 (or
                    :op1 (s4jh / 结合-01
                        :ARG1 (民事)
                        :aspect process)
                    :op2 (婚礼))
                :aspect process)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(and
    :op1 (s5p / 批准-01
        :ARG0 (s5f / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5wj / 文件
            :quant 1
            :unit (份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5c / country
                    :name (s5cn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5x / 宣布-01
        :ARG0 s5f
        :ARG1 (s5bh / 变化
            :quant 1
            :mod (s5tt / thing
                :refer-number singular
                :refer-person 3rd))
        :topic (or
            :op1 (s5zz / 阻止-01
                :polarity -
                :ARG0 (s5rr / 人
                    :refer-number plural)
                :ARG1 (s5jc / 接触-01
                    :ARG0 (s5jh / 教会)
                    :ARG1 (s5ra / 人
                        :ARG0-of (s5xq / 寻求-01
                            :ARG1 (s5hl / 帮助-01
                                :ARG0 (s5sd / 上帝))
                            :instrument (s5jz / 祝福-01
                                :mod (简单))
                            :place (s5xia / 下
                                :op1 (s5qk / 情况
                                    :mod (各种)))
                            :aspect process))
                    :aspect process)
                :aspect performance)
            :op2 (s5jm / 禁止-01
                :polarity -
                :ARG0 s5rr
                :ARG1 s5jc
                :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(but-91
    :ARG1 (s6bi / 表示-01
        :ARG0 (c6 / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6t / thing
                :refer-number singular
                :refer-person 3rd)
            :ARG1 (s6bz / 标志
                :topic (and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6sd / 上帝)
                        :ARG1 (s6p / 人
                            :quant (所有))
                        :aspect process)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tj / 天主)
                        :ARG1 s6p
                        :aspect process)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6zi / 指出-01
        :ARG0 (s6wj / 文件
            :mod (该))
        :ARG1 (s6zu / 做出-01
            :ARG0 (s6sh / 神父)
            :ARG1 (s6jd / 决定)
            :place (s6sg / 上
                :op1 (s6jj / 基础
                    :mod (逐案)))
            :aspect process)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7bi / 表示-01
    :ARG0 (c7 / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视-02
        :ARG0 c7
        :ARG1 (s7mr / 婚姻)
        :ARG2 (s7zj / 之间
            :op1 (and
                :op1 (男 :quant 1)
                :op2 (女 :quant 1)))
        :mod (仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8bi / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name
            :op1 "费尔南德斯"
            :op2 "（"
            :op3 "Víctor"
            :op4 "Manuel"
            :op5 "Fernández"
            :op6 "）")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8b / 部
                :mod (教义))
            :ARG3 (s8z / 部长))
        :ARG1-of (s8h2 / have-org-role-91
            :ARG3 (s8zz / 主教
                :mod (总))))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8sn / 声明
            :mod (新))
        :topic (方面
            :op1 (教义
                :mod (传统)
                :topic (s8mr / 婚姻)))
        :mod (仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9yq / 要求-02
    :polarity -
    :ARG1 (s9p / 人
        :refer-number plural
        :ARG0-of (s9jr / 接受-01
            :ARG1 (s9zf / 祝福-01
                :aspect process)
            :aspect performance))
    :ARG2 (s9dd / 达到-01
        :ARG0 s9p
        :ARG1 (and
            :op1 (s9wm / 完美-01
                :ARG1 s9p
                :mod (道德)
                :aspect state)
            :op2 (s9fx / 分析-01
                :ARG1 s9p
                :mod (彻底)
                :mod (道德)
                :aspect process))
        :mod (事先)
        :aspect process)
    :source (s9sy / 声明
        :mod (这份))
    :aspect state)

# ::snt 10
# sentence level graph:
(have-reason-91
    :ARG1 (s10bi / 表示-01
        :ARG0 (c10 / country
            :name (s10n / name :op1 "梵蒂冈"))
        :ARG1 (s10bl / 祝福-01
            :polarity -
            :ARG0 (s10sf / 神父)
            :ARG1 (婚姻
                :mod (同性))
            :aspect process)
        :temporal (s10d / date-entity
            :year 2021)
        :aspect performance)
    :ARG2 (s10bl2 / 祝福-01
        :polarity -
        :ARG0 (上帝)
        :ARG1 (罪恶)
        :aspect process))

# ::snt 11
# sentence level graph:
(multi-sentence
    :snt1 (and
        :op1 (identity-91
            :ARG1 (s11bb / 祝福-01
                :place (s11tj / 天主教堂)
                :aspect process)
            :ARG2 (s11l / 仪式
                :quant 1
                :unit (种)
                :mod (礼拜)
                :mod (or
                    :op1 (s11qt / 祈祷-01
                        :aspect process)
                    :op2 (s11qi / 祈求-01
                        :aspect process)))
            :aspect state)
        :op2 (s11z / 执行-01
            :ARG0 (s11sf / 神父)
            :ARG1 s11l
            :mod (通常)
            :aspect habitual)
        :op3 (s11qq / 请求-01
            :ARG1 (s11sd / 上帝)
            :ARG2 (s11bm / 表示-01
                :ARG0 s11sd
                :ARG1 (s11rj / 仁慈)
                :ARG2 (or
                    :op1 (s11rn / 人
                        :ARG1-of (s11bl / 祝福-01
                            :aspect process))
                    :op2 (人民))
                :aspect state)
            :aspect process))
    :snt2 (have-concession-91
        :ARG1 (s11bh / 表明-01
            :ARG1 (s11hh / 缓和-01
                :ARG1 (s11lx / 立场
                    :possessor (s11x / 天主教堂)
                    :topic (问题
                        :mod (这个)))
                :mod (一定)
                :aspect performance)
            :ARG2 (s11t / thing
                :refer-number singular
                :refer-person 3rd)
            :aspect state)
        :ARG2 (s11gb / 改变-01
            :polarity -
            :ARG0 s11x
            :ARG1 (s11lj / 立场
                :mod (基本)
                :possessor s11x)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(consecutive
    :op1 (s12x / 当选-01
        :ARG0 (s12f / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12jz / 教宗)
        :temporal (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12st / 试图-01
        :ARG0 s12f
        :mod (一直)
        :ARG1 (s12xy / 吸引-02
            :ARG0 (s12gb / 改变-01
                :ARG0 s12f
                :ARG1 (教义
                    :mod (道德)
                    :quant (某些))
                :aspect performance)
            :ARG1 (s12qz / 群体
                :mod (少数
                    :mod (性)))
            :ARG2 (s12jr / 进入-01
                :ARG1 s12qz
                :goal (s12jh / 教会)
                :aspect process)
            :aspect performance)
        :aspect activity))

# ::snt 13
# sentence level graph:
(but-91
    :ARG1 (s13jd / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG2 (s13id / identity-91
            :ARG1 (and
                :op1 (者
                    :mod (同性恋))
                :op2 (吸引-01
                    :mod (同性)
                    :aspect state))
            :ARG2 (罪)
            :polarity -
            :aspect state)
        :mod (例如)
        :aspect performance)
    :ARG2 (s13id2 / identity-91
        :ARG1 (性行为
            :mod (同性)
            :mod (却))
        :ARG2 (罪)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1p :overlap s1rb)
               (s1rb :overlap s1sh)
               (s1sh :overlap s1g)
               (s2c :before s1p)
               (s2c :overlap s2j)
               (s2j :overlap s2cx)
               (s3x :before s2c)
               (s3x :overlap s3y)
               (s3x :overlap s3z)
               (s4bi :before s3x)
               (s4bi :overlap s4y)
               (s4y :overlap s4c)
               (document-creation-time :before s5d)
               (s5d :overlap s5p)
               (s5p :overlap s5x)
               (s6bi :before s5x)
               (s6bi :overlap s6c)
               (s6bi :overlap s6zi)
               (s7bi :before s6bi)
               (s7bi :overlap s7sh)
               (s8bi :before s7bi)
               (s8bi :overlap s8j)
               (s9yq :before s8bi)
               (s9yq :overlap s9dd)
               (document-creation-time :before s10d)
               (s10d :overlap s10bi)
               (s10bi :overlap s10bl)
               (document-creation-time :overlap s11bb)
               (s11z :before s10bi)
               (s11z :overlap s11qq)
               (s11bh :overlap s11hh)
               (document-creation-time :before s12d)
               (s12d :overlap s12x)
               (s12x :before s11z)
               (s12x :overlap s12st)
               (s13jd :before s12x)
               (document-creation-time :overlap s13jd)
               (s13jd :overlap s13id))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :neutral-affirmative s1bl)
            (author :full-affirmative s1jh)
            (author :full-affirmative s1rb)
            (author :full-negative s1sh)
            (author :full-affirmative s1k)
            (author :full-affirmative s1g)
            (author :full-affirmative s2c)
            (author :neutral-affirmative s2i)
            (author :full-negative s2j)
            (author :full-affirmative s2zf)
            (author :full-affirmative s2jh)
            (author :full-negative s2cx)
            (author :full-affirmative s3x)
            (author :neutral-affirmative s3y)
            (author :neutral-affirmative s3bl)
            (author :full-affirmative s3z)
            (author :full-affirmative s4bi)
            (author :neutral-affirmative s4y)
            (author :neutral-affirmative s4bl)
            (author :full-negative s4c)
            (author :full-negative s4lx)
            (author :full-affirmative s4jh)
            (author :full-affirmative s5p)
            (author :full-affirmative s5fb)
            (author :full-affirmative s5x)
            (author :full-negative s5zz)
            (author :full-affirmative s5jc)
            (author :full-negative s5jm)
            (author :neutral-affirmative s5xq)
            (author :neutral-affirmative s5jz)
            (author :neutral-affirmative s5hl)
            (author :full-affirmative s6bi)
            (author :full-affirmative s6c)
            (author :full-affirmative s6hy)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6zi)
            (author :partial-affirmative s6zu)
            (author :full-affirmative s7bi)
            (author :full-affirmative s7sh)
            (author :full-affirmative s8bi)
            (author :full-affirmative s8j)
            (author :full-negative s9yq)
            (author :full-affirmative s9jr)
            (author :full-affirmative s9zf)
            (author :full-affirmative s9dd)
            (author :full-affirmative s9wm)
            (author :full-affirmative s9fx)
            (author :full-affirmative s10bi)
            (author :full-negative s10bl)
            (author :full-negative s10bl2)
            (author :full-affirmative s11bb)
            (author :full-affirmative s11qt)
            (author :full-affirmative s11qi)
            (author :full-affirmative s11z)
            (author :full-affirmative s11qq)
            (author :full-affirmative s11bm)
            (author :full-affirmative s11bh)
            (author :full-affirmative s11hh)
            (author :full-negative s11gb)
            (author :full-affirmative s12x)
            (author :full-affirmative s12st)
            (author :full-affirmative s12xy)
            (author :full-affirmative s12gb)
            (author :full-affirmative s12jr)
            (author :full-affirmative s13jd)
            (author :full-negative s13id)
            (author :full-affirmative s13id2))
    :coref ((s1f :same-entity s2f)
            (s2f :same-entity s3f)
            (s3f :same-entity s5f)
            (s5f :same-entity s12f)
            (s1p :same-event s5p)
            (c4 :same-entity s5c)
            (s5c :same-entity c6)
            (c6 :same-entity c7)
            (c7 :same-entity c10)
            (s1sf :same-entity s3sf)
            (s3sf :same-entity s4f)
            (s4f :same-entity s6sh)
            (s6sh :same-entity s10sf)
            (s10sf :same-entity s11sf)
            (s1b :same-entity s3b)
            (s3b :same-entity s4bb)))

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
  the gold has, you do not: 批准-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; and :op2 认为-01; 认为-01 :ARG1 受到-01; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德; 受到-01 :temporal 获得-01 ... (5 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 结合-02; 结合-02; 结合-02 :aspect state; 结合-02 :ARG1 伴侣; and :op2 受到-01; 受到-01 :ARG0 伴侣; 受到-01 :ARG1 考究-00; 考究-00; 考究-00 :aspect activity ... (13 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻; exist-91 :mod 只能 ... (15 more)
  you have, the gold does not: but-91 :ARG1 implicit-predicate; implicit-predicate; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 婚姻; 婚姻 :mod 只; 只; identity-91 :ARG2 之间; 男 :quant 1 ... (16 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01; 具有-01 :ARG1 意义; 意义; 意义 :mod 重要; 重要; 具有-01 :aspect state ... (9 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 允许-01 :aspect process; 允许-01 :ARG0 individual-person; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect process; 祝福-01 :place 下; 下; 下 :op1 情况
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; and; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01 ... (23 more)
  you have, the gold does not: but-91 :ARG1 表示-01; 表示-01 :aspect performance; name :op1 "梵蒂冈"; 表示-01 :ARG1 允许-01; 允许-01 :aspect performance; 允许-01 :ARG0 country; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect performance; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 下; 下; 下 :op1 情况
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and; and :op1 变化; 变化 :quant 1 ... (36 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 批准-01 :ARG1 发布-01; 发布-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化; 变化 :topic or; or :op1 阻止-01 ... (28 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; 欢迎-01 :ARG0 上帝; 上帝; 接纳-01 :ARG0 天主; 天主; 表示-01 :aspect state; but-91 :ARG2 指出-01; 指出-01; 指出-01 :ARG0 文件; 文件 ... (13 more)
  you have, the gold does not: 表示-01 :aspect performance; name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 标志 :topic and; 欢迎-01 :aspect performance; 欢迎-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "上帝"; 接纳-01 :aspect performance ... (8 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: 表示-01 :aspect performance; name :op1 "梵蒂冈"; 表示-01 :ARG1 视为-01; 视为-01; 视为-01 :aspect state; 视为-01 :mod 仍然; 视为-01 :ARG0 country; 视为-01 :ARG1 婚姻; 视为-01 :ARG2 之间; 男 :quant 1; 女 :quant 1
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (15 more)
  you have, the gold does not: 表示-01 :aspect performance; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "（"; name :op3 "Víctor"; name :op4 "Manuel"; name :op5 "Fernández"; name :op6 "）"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG3 部长; 部长 :mod 部; 部; 部 :mod 教义 ... (11 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美; 完美 :place 道德; 达到-01 :temporal 事先; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析 ... (6 more)
  you have, the gold does not: and :op1 根据-01; 根据-01; 根据-01 :aspect state; 根据-01 :ARG1 声明; 声明 :mod 这; 这; and :op2 要求-02; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :mod 事先; 达到-01 :ARG1 and; and ... (9 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :cause 祝福-01; 祝福-01 :ARG0 上帝; 上帝; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: 表示-01 :aspect performance; name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; have-reason-91 :ARG2 祝福-01; 祝福-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "上帝"
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; 执行-01 :ARG1 祝福; 请求-01 :ARG0 s11x8 ... (33 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect state; 祝福-01 :place 天主教堂; 天主教堂; or :op1 祈祷-00; 祈祷-00; 祈祷-00 :aspect activity; or :op2 祈求-01; 祈求-01; 祈求-01 :aspect performance; 执行-01 :aspect performance; 执行-01 :ARG1 祝福-01; 请求-01 :aspect performance; 请求-01 :ARG0 神父 ... (33 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; and :op2 试图-01; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 吸引-01 :manner 改变-01; 吸引-01 :aspect habitual ... (2 more)
  you have, the gold does not: consecutive; consecutive :op1 当选-01; 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; consecutive :op2 试图-01; 试图-01 :aspect activity; 试图-01 :mod 一直; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :aspect performance; 吸引-02 :ARG0 改变-01 ... (4 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; and :op2 吸引; 吸引; 吸引 :mod 同性; contrast-91 :ARG2 identity-91; identity-91 :ARG1 性行为; 性行为 ... (1 more)
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :mod 例如; 例如; 教导-01 :ARG1 者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引-01; 吸引-01; 吸引-01 :aspect state; 吸引-01 :mod 同性; but-91 :ARG2 identity-91; identity-91 :mod 却; 却; identity-91 :ARG1 行为 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (祝福-01(s1) :overlap 结合-02(s1)); (批准-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 认为-01(s1)); (受到-01(s1) :overlap 考究-00(s1)); (认为-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-02(s1)); (author :full-affirmative 考究-00(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (进行-01(s2) :overlap 祝福-01(s2)); (进行-01(s2) :overlap 结合-02(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-affirmative 结合-02(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (root :modal author) ... (142 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: and :op1 批准-01; 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 天主教; 祝福-01 :aspect performance; and :op2 认为-01; 认为-01 :ARG0 person; 受到-01 :ARG1 考究 ... (7 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 天主教; 结合-01 :aspect state; 祝福-01 :aspect process; have-reason-91 :ARG2 认为-01; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 伴侣; 受到-01 :ARG1 考究-01; 考究-01 ... (8 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男 ... (29 more)
  you have, the gold does not: None; None :ARG1 重申-01; 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 之间 :op1 None; None; None :op1 None; None; None :quant 1 ... (24 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会
  you have, the gold does not: None; None :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 下; 下; 下 :op1 情况; 祝福-01 :aspect process; None :op2 具有-01; 具有-01 :ARG0 thing ... (4 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :ARG1 and; and; and :op1 伴侣; 伴侣; 伴侣 :mod 同性; 同性; and :op2 伴侣; 伴侣 ... (33 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 None; None; None :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :ARG1 None; None; None :op1 s4x伴侣; s4x伴侣; s4x伴侣 :mod None; None; None :op2 None; None ... (43 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and; and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 批准-02 :ARG1 文件; 文件 :unit 份; 份; 批准-02 :aspect performance; 批准-02 :temporal date-entity; and :op2 宣布-01; 宣布-01 :ARG0 person ... (43 more)
  you have, the gold does not: None; None :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 批准-01 :ARG1 文件; 文件 :unit None; None; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; None :op2 宣布-01 ... (33 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91; but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; and; and :op1 欢迎-01; 人 :quant 所有; 所有; and :op2 接纳-01; 表示-01 :aspect state; but-91 :ARG2 指出-01 ... (11 more)
  you have, the gold does not: None; None :ARG1 表示-01; name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-number singular; thing :refer-person 3rd; 标志 :topic None; None; None :op1 欢迎-01; 人 :quant None; None; 欢迎-01 :aspect process; None :op2 接纳-01 ... (17 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间 :op1 and; and; and :op1 男; 男; 男 :quant 一 ... (9 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 之间 :op1 None; None; None :op1 None; None; None :quant 1; None :op2 None; None; None :quant 1 ... (4 more)
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 organization; organization; organization :name name; name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (24 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "（"; name :op3 "Víctor"; name :op4 "Manuel"; name :op5 "Fernández"; name :op6 "）"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 部; 部; 部 :mod None; None; None :mod None ... (17 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美; 完美 :place 道德; 道德; 达到-01 :temporal 事先; 事先; 达到-01 :aspect performance ... (13 more)
  you have, the gold does not: 人 :refer-number plural; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect process; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 None; None; None :op1 完美-01; 完美-01; 完美-01 :ARG1 人; 完美-01 :mod None; None; 完美-01 :aspect state; None :op2 分析-01 ... (13 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :ARG1 婚姻; 婚姻; 婚姻 :mod 同性; 同性; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :ARG0 上帝; 上帝; 祝福-01 :ARG1 罪恶; 罪恶; 祝福-01 :aspect performance; 祝福-01 :quote quote ... (2 more)
  you have, the gold does not: None; None :ARG1 表示-01; name :op1 "梵蒂冈"; 祝福-01 :ARG1 None; None; None :mod None; None; 祝福-01 :aspect process; 表示-01 :aspect performance; None :ARG2 祝福-01; 祝福-01 :ARG0 None; None; 祝福-01 :ARG1 None; None ... (1 more)
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and; and :snt1 and; and; and :op1 identity-91; identity-91; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; identity-91 :ARG2 仪式; 仪式 :mod 礼拜; 礼拜 ... (49 more)
  you have, the gold does not: None; None :snt1 None; None; None :op1 None; None; None :ARG1 祝福-01; 祝福-01 :place 天主教堂; 天主教堂; 祝福-01 :aspect process; None :ARG2 仪式; 仪式 :quant 1; 仪式 :unit None; None; 仪式 :mod None ... (50 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: and; and :op1 当选-01; 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; and :op2 试图-01; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性; 性 :mod 少数 ... (15 more)
  you have, the gold does not: None; None :op1 当选-01; 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; None :op2 试图-01; 试图-01 :ARG0 individual-person; 试图-01 :mod None; None; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 改变-01; 改变-01 :ARG0 individual-person ... (17 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; 吸引; 吸引 :mod 同性 ... (11 more)
  you have, the gold does not: None; None :ARG1 教导-01; 教导-01 :ARG2 identity-91; identity-91 :ARG1 None; None; None :op1 None; None; None :mod None; None; None :op2 None; None; None :mod None; None; None :aspect state ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-affirmative 考究-01(s1)); (c6 :same-entity c7); (c7 :same-entity c10); (重申-01(s2) :before 批准-01(s1)); (重申-01(s2) :overlap 进行-01(s2)); (进行-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :neutral-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-affirmative 结合-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (宣布-01(s3) :before 重申-01(s2)); (宣布-01(s3) :overlap 允许-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :neutral-affirmative 允许-01(s3)); (author :neutral-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)) ... (103 more)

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
(s1r / have-reason-91
    :ARG1 (s1b / 打破-01
        :aspect performance
        :ARG0 (s1q / 急骤-01
            :aspect state
            :ARG1 (s1t / 气温)
            :ARG2 (s1n / temperature-quantity
                :quant 3.3
                :unit (s1u / 度)))
        :ARG1 (s1j / 纪录
            :temporal (s1jj / 近年)))
    :ARG2 (s1x / 袭击-01
        :aspect performance
        :ARG0 (s1c / 寒潮
            :ARG0-of (s1rr / 罕见-01
                :aspect state)
            :ARG1-of (s1l / 带来-01
                :aspect performance
                :ARG0 (s1d / 当日
                    :mod (s1w / 冬至))))
        :ARG1 (s1g / province
            :name (s1gn / name :op1 "广东"))))

# ::snt 2
# sentence level graph:
(s2y / 引发-01
    :aspect performance
    :ARG0 (s2q / 强制-01
        :aspect performance
        :ARG0 (s2x / 学校)
        :ARG1 (s2s / 学生)
        :ARG2 (s2c / 穿-01
            :aspect performance
            :ARG0 s2s
            :ARG1 (s2u / 校服)
            :place (s2xia / 下
                :op1 (s2ch / 寒潮)))
        :reason (s2m / 面对-01
            :aspect activity
            :ARG1 (s2f / 返校-01
                :aspect performance
                :ARG0 s2s
                :ord (s2o / ordinal-entity
                    :value 1)
                :place (s2e / 环境
                    :mod (严寒)))))
    :ARG1 (s2g / 关注-01
        :aspect state
        :mod (广泛)))

# ::snt 3
# sentence level graph:
(s3m / 迎来-01
    :aspect performance
    :ARG0 (s3d / 地
        :example (and
            :op1 (s3g / province
                :name (s3gn / name :op1 "广东"))
            :op2 (s3c / city
                :name (s3cn / name :op1 "广州"))
            :op3 (等)))
    :ARG1 (s3w / 温
        :ARG1-of (s3h / have-degree-91
            :aspect state
            :ARG2 (低)
            :ARG3 (最))
        :temporal (s3jn / 今年))
    :cause (s3p / 寒潮
        :mod (南方)
        :ARG1-of (s3b / 带来-01
            :aspect performance
            :ARG0 (s3j / 积雪))))

# ::snt 4
# sentence level graph:
(and
    :op1 (s4t / 提醒-01
        :aspect performance
        :ARG0 (s4dd / 地
            :quant (很多)
            :part (s4d / 部门
                :mod (教育)))
        :reason (s4m / 面对-01
            :aspect activity
            :ARG1 (s4f / 返校-01
                :aspect performance
                :ARG0 (s4s / 学生)
                :ord (s4o / ordinal-entity
                    :value 1)
                :place (s4e / 天气
                    :mod (寒冷)))))
    :op2 (s4y / 要求-02
        :aspect performance
        :ARG0 s4d
        :ARG1 (s4x / 学校)
        :ARG2 (s4q / 强迫-01
            :polarity -
            :aspect performance
            :ARG0 s4x
            :ARG1 s4s
            :ARG2 (s4c / 穿-01
                :aspect performance
                :ARG0 s4s
                :ARG1 (s4u / 校服))))
    :op3 (s4z / 重视-01
        :aspect state
        :ARG0 s4d
        :ARG1 (s4an / 安全
            :possessor s4s)))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5q / 强制-01
        :polarity -
        :aspect performance
        :ARG0 (s5x / 小学
            :quant (部分))
        :ARG2 (s5c / 穿-01
            :aspect performance
            :ARG1 (s5u / 校服)
            :manner (外)))
    :op2 (but-91
        :ARG1 (s5t / 提供-01
            :aspect performance
            :ARG0 (s5sc / 校)
            :ARG1 (s5b / 保暖服))
        :ARG2 (s5p / 投诉-01
            :aspect performance
            :ARG0 (s5jz / 家长
                :mod (中学生))
            :mod (也)))
    :op3 (have-reason-91
        :ARG1 (s5h / 难-01
            :aspect state
            :ARG1 (s5ba / 保暖-01
                :aspect state
                :ARG0 (s5o / 外套)))
        :ARG2 (s5f / 强制-01
            :aspect performance
            :ARG0 (s5ch / 初中)
            :ARG1 (s5o2 / 外套)
            :ARG2 (s5y / 穿-01
                :aspect performance
                :ARG1 (s5u2 / 校服)))))

# ::snt 6
# sentence level graph:
(and
    :op1 (consecutive
        :op1 (s6f / 发-01
            :aspect performance
            :ARG0 (s6s / 学生)
            :ARG1 (s6v / 视频))
        :op2 (s6b / 表示-01
            :aspect performance
            :ARG0 s6s
            :ARG1 (s6y / 要求-02
                :aspect performance
                :ARG0 (s6xx / 学校)
                :ARG2 (s6w / 穿-01
                    :aspect performance
                    :ARG0 s6s
                    :ARG1 (s6j / 外套
                        :mod (校服))
                    :manner (外)))))
    :op2 (s6k / 酷似-01
        :aspect state
        :ARG0 (s6n / 学生
            :quant (很多))
        :ARG1 (s6p / 人
            :mod (轮胎))))

# ::snt 7
# sentence level graph:
(s7h / have-mod-91
    :aspect state
    :ARG1 (s7w / 温
        :mod (s7c / city
            :name (s7cn / name :op1 "广州"))
        :temporal (s7d / 冬至))
    :ARG2 (s7r / value-interval
        :op1 (s7t1 / temperature-quantity
            :quant 3.3
            :unit (s7u1 / 度))
        :op2 (s7t2 / temperature-quantity
            :quant 12
            :unit (s7u2 / 度))))

# ::snt 8
# sentence level graph:
(s8q / 强调-01
    :aspect performance
    :ARG0 (s8j / 教育局
        :place (s8c / city
            :name (s8cn / name :op1 "广州" :op2 "市")))
    :ARG1 (s8k / 强制-01
        :polarity -
        :aspect performance
        :ARG0 s8j
        :ARG1 (s8x / 学生)
        :ARG2 (s8c2 / 穿-01
            :aspect performance
            :ARG0 s8x
            :ARG1 (s8u / 校服)
            :mod (统一)
            :temporal (s8r / 返校-01
                :aspect performance
                :ARG0 s8x))))

# ::snt 9
# sentence level graph:
(s9r / 回应-01
    :aspect performance
    :ARG0 (s9j / 教育局
        :place (s9c / city
            :name (s9cn / name :op1 "广州" :op2 "市")))
    :reason (s9m / 面对-01
        :aspect activity
        :ARG1 (s9q / 情况
            :mod (s9t / thing
                :refer-number singular
                :refer-person 3rd)))
    :ARG1 (and
        :op1 (s9p / 提醒-01
            :aspect performance
            :ARG0 s9j
            :ARG1 (s9x / 学校)
            :ARG2 (s9z / 重视-01
                :aspect state
                :ARG0 s9x
                :ARG1 (s9a / 安全)))
        :op2 (but-91
            :ARG1 (s9n / 强制-01
                :polarity -
                :aspect performance
                :ARG0 s9j
                :ARG1 (s9u / 校服))
            :ARG2 (s9b / 促进-01
                :aspect performance
                :ARG0 s9j
                :ARG1 (s9g / 做好-01
                    :aspect performance
                    :ARG0 (s9st / 学生)
                    :ARG1 (and
                        :op1 (s9fh / 防寒-01
                            :aspect state
                            :ARG0 s9st)
                        :op2 (s9bn / 保暖-01
                            :aspect state
                            :ARG0 s9st))))))

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :aspect performance
    :ARG0 (s10e / 专家
        :mod (教育))
    :ARG1 (and
        :op1 (s10d / 下跌-01
            :aspect performance
            :ARG0 (s10q / 气温)
            :place (s10r / 地区
                :mod (南方))
            :temporal (s10j / 今年)
            :ARG1 (s10f / 幅度
                :ARG0-of (s10g / 壮观-01
                    :aspect state)))
        :op2 (s10h / 感冒-01
            :aspect performance
            :ARG0 (s10b / 返校生
                :ord (s10o / ordinal-entity
                    :value 1)))))

# ::snt 11
# sentence level graph:
(and
    :op1 (s11y / 影响-01
        :aspect performance
        :ARG0 (s11q / 强制-01
            :aspect performance
            :ARG1 (s11x / 校服))
        :ARG1 (s11a / 安全))
    :op2 (s11g / 指引-01
        :aspect performance
        :ARG0 (s11d / 部门
            :mod (教育))
        :ARG1 (s11xx / 学校)
        :ARG2 (s11z / 至上-01
            :aspect state
            :ARG1 (s11l / 生命)))
    :op3 (s11t / 着重-01
        :aspect performance
        :ARG0 s11d
        :ARG1 (s11tt / 体验-01
            :aspect performance
            :ARG0 (s11sx / 学生)
            :ARG1 (s11aa / 安全))))

# ::snt 12
# sentence level graph:
(s12b / 表示-01
    :aspect performance
    :ARG0 (s12j / 教育局
        :place (s12c / city
            :name (s12cn / name :op1 "广州")))
    :temporal (s12dd / date-entity
        :day 22)
    :ARG1 (and
        :op1 (but-91
            :ARG1 (s12p / 提醒-01
                :aspect performance
                :ARG0 s12j
                :ARG1 (s12x / 学校
                    :quant (各))
                :temporal (s12tt / 通知-01
                    :aspect performance
                    :ARG1 (s12r / 返校-01
                        :aspect performance))
                :ARG2 (s12n / 注意-01
                    :aspect performance
                    :ARG0 (s12s / 学生)
                    :ARG1 (s12w / 保暖-01
                        :aspect state
                        :ARG0 s12s)))
            :ARG2 (s12q / 强制-01
                :polarity -
                :aspect performance
                :ARG0 s12j
                :ARG1 s12s
                :ARG2 (s12cz / 穿-01
                    :aspect performance
                    :ARG0 s12s
                    :ARG1 (s12u / 校服))))
        :op2 (s12y / 提供-01
            :aspect performance
            :ARG0 s12j
            :ARG1 (s12h / 热饮)
            :ARG2 s12s
            :mod (也)
            :purpose (s12av / 避寒-01
                :aspect performance
                :ARG0 s12s))))

# ::snt 13
# sentence level graph:
(s13a / 呼吁-01
    :aspect performance
    :mod (同样)
    :ARG0 (s13x / 学校
        :quant (很多)
        :place (s13c / city
            :name (s13cn / name :op1 "宁波")))
    :ARG1 (s13p / 穿-01
        :polarity -
        :aspect performance
        :ARG0 (s13s / 学生)
        :ARG1 (s13u / 校服)
        :purpose (s13sh / 上下课-00
            :aspect performance
            :ARG0 s13s)
        :temporal (s13jq / 近期)))

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :aspect performance
    :ARG0 (s14e / 专家)
    :ARG1 (and
        :op1 (s14d / 降温-01
            :aspect performance
            :ARG1 (s14s / 速度
                :ARG1-of (s14y / 异常-01
                    :aspect state))
            :place (s14r / 地区
                :mod (南方))
            :temporal (s14j / 今年))
        :op2 (s14c / 容易-01
            :aspect state
            :ARG1 (s14f / 感冒-01
                :aspect performance
                :ARG0 (s14st / 学生
                    :ord (s14o / ordinal-entity
                        :value 1)
                    :ARG0-of (s14t / 体验-01
                        :aspect performance
                        :ARG1 (s14w / 寒冬)))))))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15h / 习惯-01
        :aspect state
        :ARG0 (s15z / 中学
            :quant (部分))
        :ARG1 (s15q / 强制-01
            :aspect performance
            :ARG0 s15z
            :ARG2 (s15c / 穿-01
                :aspect performance
                :ARG1 (s15u / 校服)))
        :temporal (s15g / 过去))
    :op2 (s15l / 令-01
        :aspect performance
        :ARG0 s15q
        :ARG1 (s15s / 学生)
        :ARG2 (s15n / 难-01
            :aspect state
            :ARG1 (s15b / 保暖-01
                :aspect state
                :ARG0 s15s
                :place (s15w / 天气
                    :mod (严寒))))))

# ::snt 16
# sentence level graph:
(s16t / 提醒-01
    :aspect performance
    :ARG0 (s16d / 部门
        :mod (教育))
    :ARG1 (s16x / 学校)
    :ARG2 (s16i / identity-91
        :aspect state
        :ARG1 (s16a / 安全
            :possessor (s16s / 学生))
        :ARG2 (s16k / 任务
            :mod (首要))
        :place (s16pl / 下
            :op1 (s16an / 安排-01
                :aspect performance
                :ARG0 s16x))))

# ::snt 17
# sentence level graph:
(and
    :op1 (s17x / 下达-01
        :aspect performance
        :ARG0 (s17j / 教育局
            :mod (也)
            :place (s17q / city
                :name (s17qn / name :op1 "泉州")))
        :ARG1 (s17t / 通知))
    :op2 (s17f / 禁止-01
        :aspect performance
        :ARG0 s17t
        :ARG1 (s17c / 强迫-01
            :aspect performance
            :ARG0 (s17xx / 校方)
            :ARG1 (s17s / 学生)
            :ARG2 (s17w / 穿-01
                :aspect performance
                :ARG0 s17s
                :ARG1 (s17u / 校服))))
    :op3 (s17b / 保障-01
        :aspect process
        :ARG0 (s17th / thing
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s17g / 做足-00
            :aspect performance
            :ARG0 s17s
            :ARG1 (s17fh / 防护)
            :mod (及时)
            :place (s17xia / 下
                :op1 (s17qq / 情况
                    :ARG1-of (s17j2 / 经历-01
                        :aspect performance
                        :polarity -
                        :ARG0 s17s
                        :ARG1 (s17ch / 寒潮)
                        :temporal (s17jj / 久)))))))

# ::snt 18
# sentence level graph:
(and
    :op1 (s18j / 建议-01
        :aspect performance
        :ARG0 (s18e / 专家)
        :ARG1 (s18o / or
            :op1 (s18y / 延后-01
                :aspect performance
                :ARG0 (s18x / 学校)
                :ARG1 (s18r / 日期
                    :topic (s18rr / 返校-01
                        :aspect performance
                        :ARG0 (s18s / 学生)))
                :mod (适度))
            :op2 (s18a / 安排-01
                :aspect performance
                :ARG0 s18x
                :ARG1 (s18b / 返校-01
                    :aspect performance
                    :ARG0 s18s
                    :mod (分批)))))
    :op2 (s18l / 有利于-01
        :aspect state
        :ARG0 s18o
        :mod (均)
        :ARG1 (s18sf / 适应-01
            :aspect performance
            :ARG0 s18s)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
               (s1x :after s1b)
               (s1x :overlap s1l)
               (s1b :overlap s1q)
               (s1x :overlap s1rr)
               (document-creation-time :before s1d)
               (document-creation-time :before s1w)
               (document-creation-time :before s1jj)
               (document-creation-time :before s2y)
               (s2y :overlap s2q)
               (s2y :overlap s2g)
               (s2q :overlap s2c)
               (s2q :overlap s2m)
               (s2m :overlap s2f)
               (document-creation-time :before s3m)
               (s3m :overlap s3b)
               (s3m :overlap s3h)
               (document-creation-time :overlap s3jn)
               (document-creation-time :overlap s4t)
               (s4t :overlap s4y)
               (s4t :overlap s4z)
               (s4t :overlap s4m)
               (s4m :overlap s4f)
               (s4y :overlap s4q)
               (s4q :overlap s4c)
               (document-creation-time :overlap s5q)
               (s5q :overlap s5c)
               (document-creation-time :overlap s5t)
               (s5t :overlap s5p)
               (document-creation-time :overlap s5h)
               (s5h :overlap s5ba)
               (s5h :overlap s5f)
               (s5f :overlap s5y)
               (document-creation-time :before s6f)
               (s6f :overlap s6b)
               (s6b :overlap s6y)
               (s6y :overlap s6w)
               (s6f :overlap s6k)
               (document-creation-time :before s7h)
               (document-creation-time :before s7d)
               (document-creation-time :before s8q)
               (s8q :overlap s8k)
               (s8k :overlap s8c2)
               (s8c2 :overlap s8r)
               (document-creation-time :before s9r)
               (s9r :overlap s9m)
               (s9r :overlap s9p)
               (s9p :overlap s9z)
               (s9r :overlap s9n)
               (s9n :overlap s9b)
               (s9b :overlap s9g)
               (s9g :overlap s9fh)
               (s9g :overlap s9bn)
               (document-creation-time :before s10p)
               (s10p :overlap s10d)
               (s10p :overlap s10h)
               (s10d :overlap s10g)
               (document-creation-time :overlap s10j)
               (document-creation-time :overlap s11y)
               (s11y :overlap s11q)
               (s11g :overlap s11y)
               (s11t :overlap s11g)
               (s11tt :overlap s11t)
               (s11z :overlap s11g)
               (document-creation-time :before s12dd)
               (s12dd :overlap s12b)
               (s12b :overlap s12p)
               (s12p :overlap s12tt)
               (s12tt :overlap s12r)
               (s12p :overlap s12n)
               (s12n :overlap s12w)
               (s12b :overlap s12q)
               (s12q :overlap s12cz)
               (s12b :overlap s12y)
               (s12y :overlap s12av)
               (document-creation-time :before s13a)
               (s13a :overlap s13p)
               (document-creation-time :overlap s13jq)
               (s13p :overlap s13sh)
               (document-creation-time :before s14a)
               (s14a :overlap s14d)
               (s14a :overlap s14c)
               (document-creation-time :overlap s14j)
               (s14c :overlap s14f)
               (s14f :overlap s14t)
               (document-creation-time :before s15h)
               (document-creation-time :before s15g)
               (s15h :overlap s15q)
               (s15q :overlap s15c)
               (s15h :overlap s15l)
               (s15l :overlap s15n)
               (s15n :overlap s15b)
               (document-creation-time :overlap s16t)
               (s16t :overlap s16i)
               (s16i :overlap s16an)
               (document-creation-time :before s17x)
               (s17x :overlap s17f)
               (s17f :overlap s17c)
               (s17x :overlap s17b)
               (s17b :overlap s17g)
               (s17g :overlap s17j2)
               (document-creation-time :before s17jj)
               (document-creation-time :overlap s18j)
               (s18j :overlap s18y)
               (s18j :overlap s18a)
               (s18a :overlap s18b)
               (s18y :overlap s18rr)
               (s18j :overlap s18l)
               (s18l :overlap s18sf))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1q)
            (author :full-affirmative s1x)
            (author :full-affirmative s1rr)
            (author :full-affirmative s1l)
            (author :full-affirmative s2y)
            (author :full-affirmative s2q)
            (author :full-affirmative s2c)
            (author :full-affirmative s2m)
            (author :full-affirmative s2f)
            (author :full-affirmative s2g)
            (author :full-affirmative s3m)
            (author :full-affirmative s3h)
            (author :full-affirmative s3b)
            (author :full-affirmative s4t)
            (author :full-affirmative s4y)
            (author :full-negative s4q)
            (author :full-affirmative s4c)
            (author :full-affirmative s4m)
            (author :full-affirmative s4f)
            (author :full-affirmative s4z)
            (author :full-negative s5q)
            (author :full-affirmative s5c)
            (author :full-affirmative s5t)
            (author :full-affirmative s5p)
            (author :full-affirmative s5h)
            (author :full-affirmative s5ba)
            (author :full-affirmative s5f)
            (author :partial-affirmative s5y)
            (author :full-affirmative s6f)
            (author :full-affirmative s6b)
            (author :full-affirmative s6y)
            (author :full-affirmative s6w)
            (author :full-affirmative s6k)
            (author :full-affirmative s7h)
            (author :full-affirmative s8q)
            (author :full-negative s8k)
            (author :full-affirmative s8c2)
            (author :full-affirmative s8r)
            (author :full-affirmative s9r)
            (author :full-affirmative s9m)
            (author :full-affirmative s9p)
            (author :partial-affirmative s9z)
            (author :full-negative s9n)
            (author :full-affirmative s9b)
            (author :full-affirmative s9g)
            (author :full-affirmative s9fh)
            (author :full-affirmative s9bn)
            (author :full-affirmative s10p)
            (author :full-affirmative s10d)
            (author :full-affirmative s10g)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s11y)
            (author :full-affirmative s11q)
            (author :full-affirmative s11g)
            (author :full-affirmative s11z)
            (author :full-affirmative s11t)
            (author :full-affirmative s11tt)
            (author :full-affirmative s12b)
            (author :partial-affirmative s12p)
            (author :full-affirmative s12tt)
            (author :full-affirmative s12r)
            (author :full-affirmative s12n)
            (author :full-affirmative s12w)
            (author :full-negative s12q)
            (author :full-affirmative s12cz)
            (author :partial-affirmative s12y)
            (author :full-affirmative s12av)
            (author :full-affirmative s13a)
            (author :full-negative s13p)
            (author :full-affirmative s13sh)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :neutral-affirmative s14c)
            (author :neutral-affirmative s14f)
            (author :full-affirmative s14t)
            (author :full-affirmative s15h)
            (author :full-affirmative s15q)
            (author :full-affirmative s15c)
            (author :full-affirmative s15l)
            (author :full-affirmative s15n)
            (author :full-affirmative s15b)
            (author :full-affirmative s16t)
            (author :partial-affirmative s16i)
            (author :full-affirmative s16an)
            (author :full-affirmative s17x)
            (author :full-affirmative s17f)
            (author :full-affirmative s17c)
            (author :full-affirmative s17w)
            (author :full-affirmative s17b)
            (author :full-affirmative s17g)
            (author :full-negative s17j2)
            (author :full-affirmative s18j)
            (author :full-affirmative s18y)
            (author :full-affirmative s18a)
            (author :full-affirmative s18b)
            (author :full-affirmative s18rr)
            (author :full-affirmative s18l)
            (author :full-affirmative s18sf))
    :coref ((s1g :same-entity s3g)
            (s3c :same-entity s7c)
            (s7c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s12c)
            (s1c :same-entity s2ch)
            (s2ch :same-entity s3p)
            (s3p :same-entity s17ch)
            (s2s :same-entity s4s)
            (s4s :same-entity s6s)
            (s6s :same-entity s8x)
            (s8x :same-entity s9st)
            (s9st :same-entity s11sx)
            (s11sx :same-entity s12s)
            (s12s :same-entity s13s)
            (s13s :same-entity s14st)
            (s14st :same-entity s15s)
            (s15s :same-entity s16s)
            (s16s :same-entity s17s)
            (s17s :same-entity s18s)
            (s6n :subset-of s6s)
            (s2x :same-entity s4x)
            (s4x :same-entity s9x)
            (s9x :same-entity s11xx)
            (s11xx :same-entity s12x)
            (s12x :same-entity s13x)
            (s13x :same-entity s16x)
            (s16x :same-entity s17xx)
            (s16x :same-entity s18x)
            (s4d :same-entity s11d)
            (s11d :same-entity s16d)
            (s8j :same-entity s9j)
            (s9j :same-entity s12j)
            (s10e :same-entity s14e)
            (s14e :same-entity s18e)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(consecutive
    :op1 (s1a / 袭击-01
            :aspect performance
            :ARG0 (s1h / 寒潮
                    :ARG0-of (s1o / 罕见-01
                                :aspect state)
                    :ARG1-of (s1b / 带来-01
                                :aspect performance
                                :ARG0 (s1d / 当日
                                        :mod (冬至))))
            :ARG1 (s1p / province
                    :name (s1n / name
                            :op1 "广东")))
    :op2 (s1t / 至-01
            :aspect performance
            :ARG0 (s1q / 气温
                    :place (s1c / city
                            :name (s1n2 / name
                                    :op1 "广州"
                                    :op2 "市")))
            :ARG1 (s1tq / temperature-quantity
                    :quant 3.3
                    :unit (s1u / 度))
            :manner (s1m / 急骤))
    :op3 (s1k / 打破-01
            :aspect performance
            :ARG0 s1q
            :ARG1 (s1r / 纪录
                    :mod (s1r2 / 近年))))

# ::snt 2
# sentence level graph:
(consecutive
    :op1 (s2f / 面对-01
            :aspect performance
            :ARG1 (s2s / 学生
                    :ARG0-of (s2r / 返校-01
                                :aspect performance
                                :ord (s2o / ordinal-entity
                                        :value 1)
                                :place (s2e / 环境
                                        :mod (严寒)))))
    :op2 (s2x / 引发-01
            :aspect performance
            :ARG0 (s2x2 / exist-91
                    :aspect state
                    :ARG2 (s2q / 强制-01
                            :aspect performance
                            :ARG0 (s2sc / 学校)
                            :ARG1 s2s
                            :ARG2 (s2w / 穿-01
                                    :aspect performance
                                    :ARG0 s2s
                                    :ARG1 (s2c / 校服)
                                    :place (下
                                            :op1 (s2hh / 寒潮)))))
            :ARG1 (s2g / 关注-01
                    :aspect state
                    :mod (广泛))))

# ::snt 3
# sentence level graph:
(s3r0 / 迎来-01
    :aspect performance
    :ARG0 (s3d / 地
            :ARG2-of (s3i / include-91
                        :ARG1 (s3a / and
                                :op1 (s3p / province
                                        :name (s3n / name
                                                :op1 "广东"))
                                :op2 (s3c / city
                                        :name (s3n2 / name
                                                :op1 "广州"))
                                :op3 (s3e / 等))))
    :ARG1 (s3t / 温
            :mod (s3m / 最低)
            :temporal (s3y / 今年))
    :temporal (s3b / 带来-01
            :aspect performance
            :ARG0 (s3j / 积雪)
            :ARG1 (s3h / 寒潮
                    :mod (s3nn / 南方))))

# ::snt 4
# sentence level graph:
(consecutive
    :op1 (s4f / 面对-01
            :aspect performance
            :ARG1 (s4stu / 学生
                    :ARG0-of (s4r / 返校-01
                                :aspect performance
                                :ord (s4o / ordinal-entity
                                        :value 1)
                                :place (s4e / 天气
                                        :mod (寒冷)))))
    :op2 (s4d / 发出-01
            :aspect performance
            :ARG0 (s4dep / 部门
                    :mod (教育)
                    :mod (s4m / 地
                            :quant (很多)))
            :ARG1 (s4t / 提醒-01
                    :aspect performance
                    :ARG0 s4dep
                    :ARG2 (s4q / 要求-02
                            :aspect performance
                            :ARG0 s4dep
                            :ARG1 (s4sch / 学校)
                            :ARG2 (s4f2 / 强迫-01
                                    :aspect state
                                    :polarity -
                                    :ARG0 s4sch
                                    :ARG1 s4stu
                                    :ARG2 (s4w / 穿-01
                                            :aspect performance
                                            :ARG0 s4stu
                                            :ARG1 (s4uni / 校服)))))
    :op3 (s4v / 重视-01
            :aspect state
            :ARG0 s4dep
            :ARG1 (s4an / 安全
                    :possessor s4stu)))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5q / 强制-01
            :aspect state
            :polarity -
            :ARG0 (s5xs / 小学
                    :quant (部分))
            :ARG1 (s5w / 穿-01
                    :aspect state
                    :ARG1 (s5uni / 校服)
                    :manner (外)))
    :op2 (but-91
            :ARG1 (exist-91
                    :aspect state
                    :ARG2 (s5t / 提供-01
                            :aspect state
                            :ARG0 (s5xx / 校)
                            :ARG1 (s5bn / 保暖服)))
            :ARG2 (exist-91
                    :aspect state
                    :mod (也)
                    :ARG2 (s5i / 投诉-01
                            :aspect performance
                            :ARG0 (s5jz / 家长
                                    :mod (中学生)))))
    :op3 (s5r / 强制-01
            :aspect state
            :ARG0 (s5cz / 初中)
            :ARG1 (s5wc / 外套
                    :mod s5uni)
            :ARG2 (s5y / 穿-01
                    :aspect state
                    :ARG1 s5uni))
    :op4 (s5h / 难-01
            :aspect state
            :ARG1 (s5k / 保暖-01
                    :aspect state
                    :ARG0 s5wc)))

# ::snt 6
# sentence level graph:
(and
    :op1 (s6e / exist-91
            :aspect state
            :ARG2 (s6b / 表示-01
                    :aspect performance
                    :ARG0 (s6st / 学生
                            :ARG0-of (s6f / 发-02
                                        :aspect performance
                                        :ARG1 (s6v / 视频)))
                    :ARG1 (s6r / 要求-02
                            :aspect state
                            :quote s6b
                            :ARG0 (s6sc / 学校)
                            :ARG2 (s6p / 穿-01
                                    :aspect state
                                    :ARG1 (s6j / 外套
                                            :mod (s6xx / 校服))
                                    :manner (外)))))
    :op2 (s6k / 酷似-01
            :aspect state
            :ARG0 (s6g / 学生
                    :quant (很多))
            :ARG1 (s6l / 人
                    :mod (轮胎))))

# ::snt 7
# sentence level graph:
(s7w / 温
    :place (s7c / city
            :name (s7n / name
                    :op1 "广州"))
    :temporal (s7d / 冬至)
    :range (s7r / value-interval
            :op1 (s7t1 / temperature-quantity
                    :quant 3.3
                    :unit (s7u1 / 度))
            :op2 (s7t2 / temperature-quantity
                    :quant 12
                    :unit (s7u2 / 度))))

# ::snt 8
# sentence level graph:
(s8e / 强调-01
    :aspect performance
    :ARG0 (s8d / 教育局
            :place (s8c / city
                    :name (s8n / name
                            :op1 "广州"
                            :op2 "市")))
    :ARG1 (s8q / 要求-02
            :aspect state
            :polarity -
            :quote s8e
            :ARG0 s8d
            :ARG1 (s8stu / 学生)
            :ARG2 (s8u / 穿-01
                    :aspect performance
                    :ARG0 s8stu
                    :ARG1 (s8uni / 校服)
                    :manner (统一)
                    :purpose (s8rt / 返校-01
                                :aspect performance
                                :ARG0 s8stu))))

# ::snt 9
# sentence level graph:
(consecutive
    :op1 (s9m / 面对-01
            :aspect performance
            :ARG1 (s9c / 情况
                    :mod (此)))
    :op2 (s9r / 回应-01
            :aspect performance
            :ARG0 (s9d / 教育局
                    :place (s9ci / city
                            :name (s9cn / name
                                    :op1 "广州"
                                    :op2 "市")))
            :ARG1 s9c)
    :op3 (but-91
            :ARG1 (and
                    :op1 (s9t / 提醒-01
                            :aspect performance
                            :mod (已)
                            :ARG0 s9d
                            :ARG1 (s9sch / 学校)
                            :ARG2 (s9z / 重视-01
                                    :aspect state
                                    :ARG0 s9sch
                                    :ARG1 (s9an / 安全)))
                    :op2 (s9q / 强制-01
                            :aspect state
                            :polarity -
                            :ARG0 s9d
                            :ARG1 (s9uni / 校服)))
            :ARG2 (s9p / 促进-01
                    :aspect process
                    :ARG0 s9d
                    :ARG1 (s9z2 / 做好-01
                            :aspect performance
                            :ARG0 (s9st / 学生)
                            :ARG1 (s9bn / 保暖-01
                                    :aspect state
                                    :ARG0 s9st
                                    :mod (防寒)))))

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :aspect performance
    :ARG0 (s10e / 专家
            :mod (教育))
    :ARG1 (and
            :op1 (s10d / 下跌-01
                    :aspect performance
                    :quote s10p
                    :ARG0 (s10q / 气温
                            :place (s10r / 地区
                                    :mod (南方))
                            :temporal (s10y / 今年))
                    :ARG1 (s10f / 幅度
                            :mod (壮观)))
            :op2 (s10g / 感冒-01
                    :aspect state
                    :mod (易)
                    :ARG0 (s10h / 返校生
                            :ord (s10o / ordinal-entity
                                    :value 1)))))

# ::snt 11
# sentence level graph:
(multi-sentence
    :snt1 (s11a / 影响-01
            :aspect state
            :ARG0 (s11q / 强制-01
                    :aspect state
                    :ARG1 (s11u / 校服))
            :ARG1 (s11an / 安全))
    :snt2 (and
            :op1 (s11i / 指引-01
                    :aspect performance
                    :ARG0 (s11d / 部门
                            :mod (教育))
                    :ARG1 (s11sch / 学校)
                    :manner (至上
                            :op1 (s11life / 生命)))
            :op2 (s11g / 强调-01
                    :aspect state
                    :ARG0 s11d
                    :ARG1 (s11tx / 体验-01
                            :aspect state
                            :ARG0 (s11stu / 学生)
                            :ARG1 (s11an2 / 安全)))))

# ::snt 12
# sentence level graph:
(s12p / 表示-01
    :aspect performance
    :ARG0 (s12e / 教育局
            :place (s12c / city
                    :name (s12n / name
                            :op1 "广州"
                            :op2 "市")))
    :temporal (s12d / date-entity
            :day 22)
    :ARG1 (and
            :op1 (instead-of-91
                    :ARG1 (and
                            :op1 (s12t / 提醒-01
                                    :aspect performance
                                    :quote s12p
                                    :ARG0 s12e
                                    :ARG1 (s12sch / 学校
                                            :mod (各))
                                    :temporal (s12tm / 时
                                            :op1 (s12tn / 通知-01
                                                    :aspect performance
                                                    :ARG0 s12sch
                                                    :ARG1 (s12rx / 返校-01
                                                            :aspect performance))))
                            :op2 (s12t2 / 提醒-01
                                    :aspect performance
                                    :quote s12p
                                    :ARG0 s12e
                                    :ARG1 (s12st / 学生)
                                    :ARG2 (s12y / 注意-01
                                            :aspect state
                                            :ARG0 s12st
                                            :ARG1 (s12bn / 保暖-01
                                                    :aspect state
                                                    :ARG0 s12st))))
                    :ARG2 (s12f / 强制-01
                            :aspect state
                            :polarity -
                            :ARG0 s12e
                            :ARG1 (s12stu2 / 学生)
                            :ARG2 (s12w / 穿-01
                                    :aspect state
                                    :ARG0 s12stu2
                                    :ARG1 (s12uni / 校服))))
            :op2 (s12yi / 宜-01
                    :aspect state
                    :quote s12p
                    :mod (也)
                    :ARG1 (s12tp / 提供-01
                            :aspect state
                            :ARG0 s12sch
                            :ARG1 (s12hot / 热饮)
                            :ARG2 (s12stu3 / 学生)
                            :purpose (s12pv / 避寒-01
                                    :aspect performance
                                    :ARG0 s12stu3))))

# ::snt 13
# sentence level graph:
(s13p / 呼吁-01
    :aspect performance
    :mod (同样)
    :temporal (近期)
    :ARG0 (s13sc / 学校
            :quant (很多)
            :place (s13c / city
                    :name (s13n / name
                            :op1 "宁波")))
    :ARG1 (s13w / 穿-01
            :aspect state
            :polarity -
            :quote s13p
            :ARG0 (s13st / 学生)
            :ARG1 (s13u / 校服)
            :purpose (s13sx / 上下课-00
                    :aspect performance
                    :ARG0 s13st)))

# ::snt 14
# sentence level graph:
(s14p / 指出-01
    :aspect performance
    :ARG0 (s14e / 专家)
    :ARG1 (and
            :op1 (s14a / 异常-01
                    :aspect state
                    :quote s14p
                    :ARG1 (s14sp / 速度
                            :mod (s14dw / 降温-01
                                    :aspect performance
                                    :ARG1 (s14d / 地区
                                            :mod (南方))
                                    :temporal (s14y / 今年))))
            :op2 (s14g / 感冒-01
                    :aspect state
                    :quote s14p
                    :mod (容易)
                    :ARG0 (s14b / 学生
                            :ord (s14o / ordinal-entity
                                    :value 1)
                            :ARG0-of (s14tx / 体验-01
                                        :aspect state
                                        :ARG1 (s14cw / 寒冬))))))

# ::snt 15
# sentence level graph:
(or
    :op1 (s15x / 习惯-01
            :aspect state
            :ARG0 (s15sch / 中学
                    :quant (部分))
            :ARG1 (s15q / 强制-01
                    :aspect state
                    :ARG0 s15sch
                    :ARG1 (s15uni / 校服))
            :temporal (过去))
    :op2 (s15l / 令-01
            :aspect state
            :ARG0 s15sch
            :ARG1 (s15stu / 学生)
            :ARG2 (s15h / 难-01
                    :aspect state
                    :ARG1 (s15bn / 保暖-01
                            :aspect state
                            :ARG0 s15stu
                            :place (天气
                                    :mod (严寒))))))

# ::snt 16
# sentence level graph:
(s16p / 提醒-01
    :aspect performance
    :ARG0 (s16d / 部门
            :mod (教育))
    :ARG1 (s16sch / 学校)
    :ARG2 (s16w / 为-01
            :aspect state
            :quote s16p
            :ARG0 (s16an / 安全
                    :possessor (s16stu / 学生))
            :ARG1 (s16t / 任务
                    :mod (首要))
            :place (下
                    :op1 (s16ap / 安排-01
                            :aspect performance
                            :ARG0 s16sch))))

# ::snt 17
# sentence level graph:
(and
    :op1 (s17d / 下达-01
            :aspect performance
            :mod (也)
            :ARG0 (s17dd / 教育局
                    :place (s17c / city
                            :name (s17n / name
                                    :op1 "泉州")))
            :ARG1 (s17tn / 通知
                    :ARG1 (s17j / 禁止-01
                            :aspect state
                            :ARG0 s17dd
                            :ARG1 (s17qj / 强迫-01
                                    :aspect state
                                    :ARG0 (s17xx / 校方)
                                    :ARG1 (s17stu / 学生)
                                    :ARG2 (s17cw / 穿-01
                                            :aspect state
                                            :ARG0 s17stu
                                            :ARG1 (s17uni / 校服))))))
    :op2 (s17bz / 保障-01
            :aspect state
            :ARG0 s17tn
            :ARG1 s17stu
            :place (下
                    :op1 (s17q / 情况
                            :ARG1-of (s17lj / 经历-01
                                    :aspect state
                                    :polarity -
                                    :mod (久)
                                    :ARG0 s17stu
                                    :ARG1 (s17hc / 寒潮))))
            :purpose (s17zz / 做足-00
                    :aspect performance
                    :ARG0 s17stu
                    :ARG1 (防护)
                    :mod (及时))))

# ::snt 18
# sentence level graph:
(and
    :op1 (s18p / 建议-01
            :aspect performance
            :ARG0 (s18e / 专家)
            :ARG1 (s18or / or
                    :op1 (s18yh / 延后-01
                            :aspect performance
                            :quote s18p
                            :mod (适度)
                            :ARG0 (s18sch / 学校)
                            :ARG1 (s18d / 日期
                                    :mod (s18rx / 返校-01
                                            :aspect performance)))
                    :op2 (s18ap / 安排-01
                            :aspect performance
                            :quote s18p
                            :ARG0 s18sch
                            :ARG1 (s18b / 返校-01
                                    :aspect performance
                                    :mod (分批)))))
    :op2 (s18yl / 有利于-01
            :aspect state
            :mod (均)
            :ARG0 s18or
            :ARG1 (s18sy / 适应-01
                    :aspect state
                    :ARG0 (s18st / 学生))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (document-creation-time :before s1d)
               (document-creation-time :before s2x)
               (document-creation-time :before s4d)
               (document-creation-time :before s12d)
               (document-creation-time :before s6b)
               (s1a :overlap s1b)
               (s1a :overlap s1o)
               (s1a :overlap s1t)
               (s1a :overlap s1k)
               (s1d :overlap s1b)
               (s1a :after s2x)
               (s2x :overlap s2f)
               (s2x :overlap s2r)
               (s2x :overlap s2x2)
               (s2x :overlap s2q)
               (s2x :overlap s2w)
               (s2x :overlap s2g)
               (s2x :after s3r0)
               (s3r0 :overlap s3b)
               (s3r0 :after s4d)
               (s4d :overlap s4f)
               (s4d :overlap s4r)
               (s4d :overlap s4t)
               (s4d :overlap s4q)
               (s4d :overlap s4f2)
               (s4d :overlap s4w)
               (s4d :overlap s4v)
               (s4d :after s5q)
               (s5q :overlap s5w)
               (s5q :overlap s5t)
               (s5q :overlap s5i)
               (s5q :overlap s5r)
               (s5q :overlap s5y)
               (s5q :overlap s5h)
               (s5q :overlap s5k)
               (s5q :after s6b)
               (s6b :overlap s6e)
               (s6b :overlap s6f)
               (s6b :overlap s6r)
               (s6b :overlap s6p)
               (s6b :overlap s6k)
               (s6b :after s8e)
               (s8e :overlap s8q)
               (s8e :overlap s8u)
               (s8e :overlap s8rt)
               (s8e :after s9r)
               (s9r :overlap s9m)
               (s9r :overlap s9t)
               (s9r :overlap s9z)
               (s9r :overlap s9q)
               (s9r :overlap s9p)
               (s9r :overlap s9z2)
               (s9r :overlap s9bn)
               (s9r :after s10p)
               (s10p :overlap s10d)
               (s10p :overlap s10g)
               (s10p :after s11a)
               (s11a :overlap s11q)
               (s11a :overlap s11i)
               (s11a :overlap s11g)
               (s11a :overlap s11tx)
               (s11a :after s12p)
               (document-creation-time :before s13p)
               (s12d :overlap s12p)
               (s12p :overlap s12t)
               (s12p :overlap s12t2)
               (s12p :overlap s12tn)
               (s12p :overlap s12rx)
               (s12p :overlap s12y)
               (s12p :overlap s12bn)
               (s12p :overlap s12f)
               (s12p :overlap s12w)
               (s12p :overlap s12yi)
               (s12p :overlap s12tp)
               (s12p :overlap s12pv)
               (s12p :after s13p)
               (s13p :overlap s13w)
               (s13p :overlap s13sx)
               (s13p :after s14p)
               (s14p :overlap s14a)
               (s14p :overlap s14dw)
               (s14p :overlap s14g)
               (s14p :overlap s14tx)
               (s14p :after s15x)
               (s15x :overlap s15q)
               (s15x :overlap s15l)
               (s15x :overlap s15h)
               (s15x :overlap s15bn)
               (s15x :after s16p)
               (s16p :overlap s16w)
               (s16p :overlap s16ap)
               (s16p :after s17d)
               (s17d :overlap s17j)
               (s17d :overlap s17qj)
               (s17d :overlap s17bz)
               (s17d :overlap s17lj)
               (s17d :overlap s17cw)
               (s17d :overlap s17zz)
               (s17d :after s18p)
               (s18p :overlap s18yh)
               (s18p :overlap s18ap)
               (s18p :overlap s18b)
               (s18p :overlap s18yl)
               (s18p :overlap s18sy))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1b)
            (author :full-affirmative s1o)
            (author :full-affirmative s1t)
            (author :full-affirmative s1k)
            (author :full-affirmative s2f)
            (author :full-affirmative s2r)
            (author :full-affirmative s2x)
            (author :full-affirmative s2x2)
            (author :full-affirmative s2q)
            (author :full-affirmative s2w)
            (author :full-affirmative s2g)
            (author :full-affirmative s3r0)
            (author :full-affirmative s3b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4r)
            (author :full-affirmative s4d)
            (author :full-affirmative s4t)
            (author :full-affirmative s4q)
            (author :full-negative s4f2)
            (author :full-affirmative s4w)
            (author :full-affirmative s4v)
            (author :full-negative s5q)
            (author :full-affirmative s5w)
            (author :full-affirmative s5t)
            (author :full-affirmative s5i)
            (author :full-affirmative s5r)
            (author :partial-affirmative s5y)
            (author :full-affirmative s5h)
            (author :full-affirmative s5k)
            (author :full-affirmative s6e)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6r)
            (author :partial-affirmative s6p)
            (author :full-affirmative s6k)
            (author :full-affirmative s8e)
            (author :full-negative s8q)
            (author :full-affirmative s8u)
            (author :full-affirmative s8rt)
            (author :full-affirmative s9m)
            (author :full-affirmative s9r)
            (author :full-affirmative s9t)
            (author :partial-affirmative s9z)
            (author :full-negative s9q)
            (author :full-affirmative s9p)
            (author :full-affirmative s9z2)
            (author :full-affirmative s9bn)
            (author :full-affirmative s10p)
            (author :full-affirmative s10d)
            (author :neutral-affirmative s10g)
            (author :full-affirmative s11a)
            (author :full-affirmative s11i)
            (author :full-affirmative s11g)
            (author :full-affirmative s11tx)
            (author :full-affirmative s12p)
            (author :full-affirmative s12t)
            (author :full-affirmative s12t2)
            (author :full-affirmative s12tn)
            (author :full-affirmative s12rx)
            (author :partial-affirmative s12y)
            (author :full-affirmative s12bn)
            (author :full-negative s12f)
            (author :full-affirmative s12w)
            (author :partial-affirmative s12yi)
            (author :full-affirmative s12tp)
            (author :full-affirmative s12pv)
            (author :full-affirmative s13p)
            (author :full-negative s13w)
            (author :full-affirmative s13sx)
            (author :full-affirmative s14p)
            (author :full-affirmative s14a)
            (author :full-affirmative s14dw)
            (author :full-affirmative s14g)
            (author :full-affirmative s14tx)
            (author :full-affirmative s15x)
            (author :full-affirmative s15q)
            (author :full-affirmative s15l)
            (author :full-affirmative s15h)
            (author :full-affirmative s15bn)
            (author :full-affirmative s16p)
            (author :partial-affirmative s16w)
            (author :full-affirmative s16ap)
            (author :full-affirmative s17d)
            (author :full-affirmative s17j)
            (author :full-affirmative s17qj)
            (author :full-affirmative s17cw)
            (author :full-affirmative s17bz)
            (author :full-negative s17lj)
            (author :full-affirmative s17zz)
            (author :full-affirmative s18p)
            (author :neutral-affirmative s18yh)
            (author :neutral-affirmative s18ap)
            (author :full-affirmative s18b)
            (author :full-affirmative s18yl)
            (author :full-affirmative s18sy))
    :coref ((s1c :same-entity s3c)
            (s3c :same-entity s7c)
            (s7c :same-entity s8c)
            (s8c :same-entity s9ci)
            (s9ci :same-entity s12c)
            (s1h :same-entity s2hh)
            (s1h :same-entity s3h)
            (s2s :same-entity s4stu)
            (s4stu :same-entity s8stu)
            (s8stu :same-entity s9st)
            (s9st :same-entity s12st)
            (s12st :same-entity s15stu)
            (s15stu :same-entity s16stu)
            (s16stu :same-entity s17stu)
            (s17stu :same-entity s18st)
            (s8d :same-entity s9d)
            (s9d :same-entity s12e)
            (s2sc :same-entity s4sch)
            (s4sch :same-entity s9sch)
            (s9sch :same-entity s12sch)
            (s12sch :same-entity s16sch)
            (s16sch :same-entity s18sch)
            (s2r :same-event s4r)))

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
  the gold has, you do not: 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; 气温 :place city; city; city :name name; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 ... (8 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 打破-01; 打破-01 :ARG0 急骤-01; 急骤-01 :aspect state; 急骤-01 :ARG2 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 纪录 :temporal 近年; have-reason-91 :ARG2 袭击-01; 袭击-01 :ARG0 寒潮; 罕见-01 :ARG0 寒潮; 罕见-01; 罕见-01 :aspect state ... (3 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; 广泛; 关注-01 :aspect performance; and :condition 面对-01; 面对-01 :ARG1 学生; 环境 :mod 寒; 寒 ... (7 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 穿-01 :aspect performance; 穿-01 :ARG0 学生; 穿-01 :place 下; 下; 下 :op1 寒潮; 强制-01 :reason 面对-01; 面对-01 :aspect activity; 面对-01 :ARG1 返校-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 环境 :mod None; None ... (3 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低; 低 :degree 最; 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方; 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example None; None; None :op1 province; None :op2 city; None :op3 None; None; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :aspect state; have-degree-91 :ARG2 None; None; have-degree-91 :ARG3 None ... (4 more)
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 发出-01; 发出-01 :ARG0 部门; 部门 :unit 地; 地 :quant 多; 多; 部门 :mod 教育; 教育; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 面对-01 :ARG1 学生; 返校-01 :mod 天气; 天气 :mod 寒冷; 寒冷 ... (14 more)
  you have, the gold does not: None; None :op1 提醒-01; 提醒-01; 提醒-01 :aspect performance; 提醒-01 :ARG0 地; 地 :quant None; None; 地 :part 部门; 部门 :mod None; None; 提醒-01 :reason 面对-01; 面对-01 :ARG1 返校-01; 返校-01 :aspect performance; 返校-01 :ord ordinal-entity ... (16 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91; but-91 :ARG1 and; and; and :op1 强制-01; 小学 :mod 部分; 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; and :op2 提供-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服 ... (17 more)
  you have, the gold does not: None; None :op1 强制-01; 强制-01 :aspect performance; 小学 :quant None; None; 强制-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner None; None; None :op2 None; None; None :ARG1 提供-01; 提供-01 :aspect performance; 提供-01 :ARG0 校 ... (21 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 外套 :mod 校服; 校服; 着-01 :manner 外; 外; 着-01 :aspect state ... (7 more)
  you have, the gold does not: None; None :op1 None; None; None :op1 发-01; None :op2 表示-01; 表示-01 :aspect performance; 表示-01 :ARG0 学生; 表示-01 :ARG1 要求-02; 要求-02; 要求-02 :aspect performance; 要求-02 :ARG0 学校; 要求-02 :ARG2 穿-01; 穿-01; 穿-01 :aspect performance ... (11 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: have-mod-91; have-mod-91 :aspect state; have-mod-91 :ARG1 温; 温 :mod city; have-mod-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 度; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12 ... (2 more)
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; 强调-01 :ARG0 government-organization ... (5 more)
  you have, the gold does not: 教育局 :place city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :polarity -; 强制-01 :aspect performance; 强制-01 :ARG0 教育局; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :mod None; None ... (3 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制; 要求-02 :polarity - ... (13 more)
  you have, the gold does not: 回应-01 :reason 面对-01; 面对-01 :aspect activity; 情况 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 回应-01 :ARG1 None; None; None :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; None :op2 None; None; None :ARG1 强制-01 ... (17 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 专家 :mod 教育; 教育; 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 气温 :place 地区; 地区 :direction 南方; 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批 ... (6 more)
  you have, the gold does not: 专家 :mod None; None; 指出-01 :ARG1 None; None; None :op1 下跌-01; 下跌-01 :ARG0 气温; 下跌-01 :place 地区; 地区 :mod None; None; 下跌-01 :temporal 今年; 下跌-01 :ARG1 幅度; 壮观-01 :ARG0 幅度; 壮观-01; 壮观-01 :aspect state ... (5 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and; and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op2 指引-01; 部门 :mod 教育; 教育; 指引-01 :ARG2 and; and; and :op1 have-manner-91 ... (11 more)
  you have, the gold does not: None; None :op1 影响-01; 影响-01 :aspect performance; 影响-01 :ARG0 强制-01; 强制-01 :aspect performance; None :op2 指引-01; 部门 :mod None; None; 指引-01 :ARG2 至上-01; 至上-01; 至上-01 :aspect state; 至上-01 :ARG1 生命; 生命; None :op3 着重-01 ... (5 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and; and :op1 表示-01; 表示-01 :ARG1 and; and; and :op1 提醒-01; 学校 :quant 各; 各; 提醒-01 :ARG2 提醒-01; 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG1 学生; 注意-01 :aspect activity; 通知-01 :ARG0 学校; 返校-01 :ARG0 implicit-argument ... (30 more)
  you have, the gold does not: 表示-01 :ARG1 None; None; None :op1 None; None; None :ARG1 提醒-01; 学校 :quant None; None; 通知-01 :aspect performance; 返校-01 :aspect performance; 提醒-01 :ARG2 注意-01; 注意-01 :aspect performance; 保暖-01 :ARG0 学生; None :ARG2 强制-01; 强制-01 ... (15 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 学校 :unit 所; 所; 学校 :quant 多; 多; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity - ... (3 more)
  you have, the gold does not: 呼吁-01 :mod None; None; 学校 :quant None; None; 呼吁-01 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :aspect performance; 穿-01 :purpose 上下课-00; 上下课-00; 上下课-00 :aspect performance; 上下课-00 :ARG0 学生; 穿-01 :temporal 近期
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 速度 :mod 降温-01; 降温-01 :ARG0 地区; 地区 :mod 南方; 南方; 容易-01 :cause 异常-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 感冒-01 :aspect state; 容易-01 :aspect habitual ... (4 more)
  you have, the gold does not: 指出-01 :aspect performance; 指出-01 :ARG1 None; None; None :op1 降温-01; 降温-01 :ARG1 速度; 降温-01 :place 地区; 地区 :mod None; None; 降温-01 :temporal 今年; 今年; None :op2 容易-01; 容易-01 :aspect state; 感冒-01 :aspect performance; 感冒-01 :ARG0 学生 ... (5 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 令-01 :ARG2 保暖-01; 天气 :mod 寒; 寒 ... (5 more)
  you have, the gold does not: None; None :op1 习惯-01; 习惯-01 :aspect state; 中学 :quant None; None; 强制-01 :aspect performance; 强制-01 :ARG0 中学; 强制-01 :ARG2 穿-01; 穿-01; 穿-01 :aspect performance; 穿-01 :ARG1 校服; None :op2 令-01; 令-01 :aspect performance; 令-01 :ARG0 强制-01 ... (8 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 部门 :mod 教育; 教育; 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 部门 :mod None; None; 提醒-01 :ARG1 学校; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod None; None; identity-91 :place 下; 下; 下 :op1 安排-01; 安排-01 :aspect performance
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state; 下达-01 :mod 也; 也
  you have, the gold does not: None; None :op1 下达-01; 教育局 :mod None; None; 教育局 :place city; city; city :name name; name; name :op1 "泉州"; None :op2 禁止-01; 禁止-01 :ARG0 通知; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; None :op3 保障-01 ... (27 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :manner 适度; 适度; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生 ... (1 more)
  you have, the gold does not: None; None :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 日期 :topic 返校-01; 返校-01; 返校-01 :aspect performance; 返校-01 :ARG0 学生; 延后-01 :mod None; None; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 发出-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)); (投诉-01(s5) :before 强制-01(s5)) ... (94 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :after 打破-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (打破-01(s1) :overlap 急骤-01(s1)); (袭击-01(s1) :overlap 罕见-01(s1)); (document-creation-time :before 当日(s1)); (document-creation-time :before 冬至(s1)); (document-creation-time :before 近年(s1)); (author :full-affirmative 罕见-01(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :overlap 强制-01(s2)); (引发-01(s2) :overlap 关注-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (强制-01(s2) :overlap 面对-01(s2)); (面对-01(s2) :overlap 返校-01(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (document-creation-time :before 迎来-01(s3)); (迎来-01(s3) :overlap have-degree-91(s3)); (document-creation-time :overlap 今年(s3)); (author :full-affirmative have-degree-91(s3)); (province(s1) :same-entity province(s3)); (寒潮(s2) :same-entity 寒潮(s3)); (document-creation-time :overlap 提醒-01(s4)); (提醒-01(s4) :overlap 要求-02(s4)); (提醒-01(s4) :overlap 重视-01(s4)); (提醒-01(s4) :overlap 面对-01(s4)); (面对-01(s4) :overlap 返校-01(s4)); (要求-02(s4) :overlap 强迫-01(s4)) ... (149 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着; 随着 :op1 袭击-01; 袭击-01 :ARG1 寒潮 ... (6 more)
  you have, the gold does not: None; None :op1 袭击-01; 袭击-01 :ARG0 寒潮; 罕见-01 :ARG0 寒潮; 罕见-01; 罕见-01 :aspect state; 带来-01 :ARG0 当日; 当日 :mod None; None; 袭击-01 :ARG1 province; None :op2 至-01; 至-01; 至-01 :aspect performance; 至-01 :ARG0 气温 ... (10 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严 ... (6 more)
  you have, the gold does not: None; None :op1 面对-01; 面对-01 :aspect performance; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 环境 :mod None; None; None :op2 引发-01; 引发-01 :ARG0 exist-91; exist-91; exist-91 :aspect state; exist-91 :ARG2 强制-01; 穿-01 :aspect performance ... (7 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低; 低 :degree 最; 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; include-91 :ARG2 地; include-91; include-91 :ARG1 and; and; and :op1 province; and :op2 city; and :op3 等; 等; 温 :mod 最低; 最低; 迎来-01 :temporal 带来-01; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地 :quant 多; 多; 部门 :mod 教育; 教育; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 天气 :mod 寒冷; 寒冷; 返校-01 :unit 次; 次; 次 :ord 首 ... (11 more)
  you have, the gold does not: None; None :op1 面对-01; 面对-01 :aspect performance; 返校-01 :aspect performance; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 返校-01 :place 天气; 天气 :mod None; None; None :op2 发出-01; 部门 :mod None; None; 部门 :mod 地 ... (17 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91; but-91 :ARG1 and; and; and :op1 强制-01; 小学 :mod 部分; 部分; 强制-01 :aspect habitual; and :op2 提供-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服 ... (17 more)
  you have, the gold does not: None; None :op1 强制-01; 强制-01 :aspect state; 小学 :quant None; None; 穿-01 :aspect state; 穿-01 :manner None; None; None :op2 None; None; None :ARG1 None; None; None :aspect state; None :ARG2 提供-01 ... (23 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01; 发-01 :ARG0 学生; 学生 :quant 有; 有; 发-01 :ARG1 视频; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 外 ... (9 more)
  you have, the gold does not: None; None :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :ARG2 表示-01; 表示-01 :aspect performance; 表示-01 :ARG0 学生; 发-02 :ARG0 学生; 发-02; 发-02 :aspect performance; 发-02 :ARG1 视频; 表示-01 :ARG1 要求-02; 要求-02; 要求-02 :aspect state ... (13 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: 温 :range value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 度; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit 度; 度
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 统一; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制; 强调-01 :ARG0 government-organization; government-organization ... (4 more)
  you have, the gold does not: 教育局 :place city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :aspect state; 要求-02 :polarity -; 要求-02 :quote 强调-01; 要求-02 :ARG0 教育局; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :aspect performance; 穿-01 :manner None ... (3 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 强制; 要求-02 :polarity - ... (13 more)
  you have, the gold does not: None; None :op1 面对-01; 面对-01 :aspect performance; 情况 :mod None; None; None :op2 回应-01; 回应-01 :ARG1 情况; None :op3 None; None; None :ARG1 None; None; None :op1 提醒-01; 提醒-01 :mod None; None ... (17 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 专家 :mod 教育; 教育; 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 南方; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首 ... (3 more)
  you have, the gold does not: 专家 :mod None; None; 指出-01 :ARG1 None; None; None :op1 下跌-01; 下跌-01 :quote 指出-01; 下跌-01 :ARG0 气温; 地区 :mod None; None; 下跌-01 :ARG1 幅度; 幅度 :mod None; None; None :op2 感冒-01; 感冒-01 :mod None ... (4 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and; and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op2 指引-01; 部门 :mod 教育; 教育; 指引-01 :ARG2 and; and; and :op1 have-manner-91 ... (12 more)
  you have, the gold does not: None; None :snt1 影响-01; 影响-01 :aspect state; 影响-01 :ARG0 强制-01; 强制-01 :aspect state; None :snt2 None; None; None :op1 指引-01; 部门 :mod None; None; 指引-01 :manner None; None; None :op1 生命; 生命 ... (7 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and; and :op1 表示-01; 表示-01 :ARG1 and; and; and :op1 提醒-01; 学校 :quant 各; 各; 提醒-01 :ARG2 提醒-01; 注意-01 :aspect activity; 提醒-01 :temporal 通知-01; 返校-01 :ARG0 implicit-argument; implicit-argument; 通知-01 :aspect activity; 提醒-01 :aspect habitual ... (22 more)
  you have, the gold does not: name :op2 "市"; 表示-01 :ARG1 None; None; None :op1 None; None; None :ARG1 None; None :ARG2 强制-01; 强制-01; 强制-01 :aspect state; 强制-01 :polarity -; 强制-01 :ARG0 教育局; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; None :op1 提醒-01 ... (25 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 学校 :unit 所; 所; 学校 :quant 多; 多; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity - ... (4 more)
  you have, the gold does not: 呼吁-01 :mod None; None; 呼吁-01 :temporal None; None; 学校 :quant None; None; 呼吁-01 :ARG1 穿-01; 穿-01 :aspect state; 穿-01 :polarity -; 穿-01 :quote 呼吁-01; 穿-01 :purpose 上下课-00; 上下课-00; 上下课-00 :aspect performance; 上下课-00 :ARG0 学生
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 降温-01 :ARG0 地区; 地区 :mod 南方; 南方; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 容易-01 :aspect habitual ... (4 more)
  you have, the gold does not: 指出-01 :aspect performance; 指出-01 :ARG1 None; None; None :op1 异常-01; 异常-01 :quote 指出-01; 降温-01 :ARG1 地区; 地区 :mod None; None; 降温-01 :temporal 今年; 今年; None :op2 感冒-01; 感冒-01 :quote 指出-01; 感冒-01 :mod None; None ... (6 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :temporal 过去; 过去; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG2 保暖-01; 保暖-01 :place 天气 ... (8 more)
  you have, the gold does not: None; None :op1 习惯-01; 习惯-01 :aspect state; 中学 :quant None; None; 强制-01 :aspect state; 强制-01 :ARG0 中学; 强制-01 :ARG1 校服; 习惯-01 :temporal None; None; None :op2 令-01; 令-01 :aspect state; 令-01 :ARG2 难-01; 难-01 ... (8 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 部门 :mod 教育; 教育; 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; 首要 ... (3 more)
  you have, the gold does not: 部门 :mod None; None; 提醒-01 :ARG1 学校; 提醒-01 :ARG2 为-01; 为-01; 为-01 :aspect state; 为-01 :quote 提醒-01; 为-01 :ARG0 安全; 安全; 安全 :possessor 学生; 为-01 :ARG1 任务; 任务 :mod None; None; 为-01 :place None ... (3 more)
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 强迫-01 :aspect performance; 禁止-01 :aspect performance; 下达-01 :mod 也; 也
  you have, the gold does not: None; None :op1 下达-01; 下达-01 :mod None; None; 教育局 :place city; city; city :name name; name; name :op1 "泉州"; 通知 :ARG1 禁止-01; 禁止-01 :aspect state; 禁止-01 :ARG0 教育局; 强迫-01 :aspect state; 强迫-01 :ARG2 穿-01 ... (26 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :manner 适度; 适度; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生 ... (1 more)
  you have, the gold does not: None; None :op1 建议-01; 建议-01 :ARG1 or; or; or :op1 延后-01; 延后-01 :quote 建议-01; 延后-01 :mod None; None; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; or :op2 安排-01; 安排-01 :quote 建议-01; 安排-01 :ARG1 返校-01 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)); (投诉-01(s5) :before 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (穿-01(s5) :contained 保暖-01(s5)) ... (99 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (document-creation-time :before 当日(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (袭击-01(s1) :overlap 罕见-01(s1)); (袭击-01(s1) :overlap 至-01(s1)); (袭击-01(s1) :overlap 打破-01(s1)); (当日(s1) :overlap 带来-01(s1)); (author :full-affirmative 罕见-01(s1)); (author :full-affirmative 至-01(s1)); (document-creation-time :before 引发-01(s2)); (袭击-01(s1) :after 引发-01(s2)); (引发-01(s2) :overlap 面对-01(s2)); (引发-01(s2) :overlap 返校-01(s2)); (引发-01(s2) :overlap exist-91(s2)); (引发-01(s2) :overlap 强制-01(s2)); (引发-01(s2) :overlap 穿-01(s2)); (引发-01(s2) :overlap 关注-01(s2)); (author :full-affirmative exist-91(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (引发-01(s2) :after 迎来-01(s3)); (city(s1) :same-entity city(s3)); (寒潮(s1) :same-entity 寒潮(s3)); (迎来-01(s3) :after 发出-01(s4)); (发出-01(s4) :overlap 返校-01(s4)); (发出-01(s4) :overlap 提醒-01(s4)); (发出-01(s4) :overlap 要求-02(s4)); (发出-01(s4) :overlap 强迫-01(s4)); (发出-01(s4) :overlap 穿-01(s4)) ... (134 more)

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
