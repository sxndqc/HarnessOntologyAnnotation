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
- Quantity words stay exactly as written: 很多 → :quant (很多), 许多 → :quant (许多), 多家 → :quant (多家), 部分 → :quant (部分); 多所 学校 → (学校 :quant (多) :unit (所)). Never replace one quantity word with another, never more-than, never many.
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
  - With a date: (document-creation-time :before date-entity) and (date-entity :overlap e). Never :contained for events inside dates.
  - Chain every other event of the sentence: (main :overlap e), (main :after earlier), (main :before later). Link each sentence's main event to the previous one.
  - Never use root, past-reference, present-reference or future-reference. Never link an event to itself.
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
- 随着 X (as X happens) → :temporal (随着 :op1 X) on the main event. A sentence opening with 例如 → (have-example-91 :ARG2 main-event) as the root, not :mod (例如).
- A number before a unit token that contains 万 / 亿 stays as written: 5.6 万元 → (monetary-quantity :quant 5.6 :unit (万元)). Multiply out only when 万 is a separate token from the unit.
- Rules, policies and general requirements (学校 不能 强迫 学生…, 不 强制 校服, 神父 可以 被 允许 祝福…, 重视 安全): the regulated events get :aspect habitual, not performance or state. The single act of announcing or issuing them (表示, 发出, 宣布) stays performance.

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
- applied modify: Gold used :cause twice in doc 5, and the guidelines separate :cause (what brings an event about) from :reason (motive); the old note forbade :cause
- applied add: Both runs built exist-91 or dropped 有 for 有 + N; gold wrote :quant 有 four times in doc 7
- applied add: Runs turned 随着 into have-reason-91 or consecutive, and 例如 into :mod; gold used 随着 :op1 and have-example-91
- applied modify: Run 2 rewrote 多/许多/大批 as 很多; gold keeps the token as written
- applied add: Runs wrote 56000 元; gold kept 5.6 万元 twice in doc 5
- applied modify: Run 2 put :quote on every embedded event in doc 7; gold used :quote once in three documents
- applied add: Gold marked rule content habitual throughout docs 6 and 7; runs used performance or state
- applied modify: Run 2 of all three documents and run 1 of doc 5 still wrote bare nodes; run 2 of doc 6 used c4/c6 variables

The practice material is given to you in 11 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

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
(s1m / multi-sentence
    :snt1 (s1a / and
        :op1 (s1r / 重创-01
            :ARG0 (s1b / 暴雨)
            :ARG1 (s1and / and
                :op1 (s1c / city
                    :name (s1n / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1nz / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1d / 地 :quant (多))
            :ARG1 (s1and2 / and
                :op1 (s1w / 水浸)
                :op2 (s1q / 倾泻-01
                    :ARG1 (s1sh / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1cs / consecutive
        :op1 (s1k / 启动-01
            :ARG0 s1c
            :ARG1 (s1qk / 情况
                :mod (s1jt / 极端)
                :duration (s1tq / temporal-quantity
                    :quant 16
                    :unit (s1h / 小时)))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1dy / 当局)
            :ARG1 (s1yu / 雨势)
            :ARG2 (s1yy / 遇-01
                :ARG0 s1yu
                :frequency (s1rt / rate-entity-91
                    :ARG2 (s1yr / temporal-quantity
                        :quant 500
                        :unit (s1nian / 年))))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2r / have-reason-91
    :ARG1 (s2a / and
        :op1 (s2j / 降-03
            :ARG1 (s2b / 暴雨)
            :place (s2q / 区
                :quant (各)
                :part-of (s2hk / city
                    :name (s2hn / name :op1 "香港")))
            :mod (普遍)
            :temporal (s2qi / 起
                :op1 (s2d / date-entity :day 7))
            :aspect performance)
        :op2 (s2y / 涌入-01
            :ARG0 (s2h / 洪水)
            :ARG1 (s2and / and
                :op1 (s2dt / 大堂
                    :part-of (s2st / station
                        :name (s2sn / name :op1 "黄大仙")
                        :mod (s2mtr / company
                            :name (s2mn / name :op1 "港铁"))))
                :op2 (s2yt / 月台
                    :part-of s2st))
            :aspect performance))
    :ARG2 (s2in / 影响-01
        :ARG0 (s2yun / 云带
            :ARG0-of (s2can / 残留-01
                :source (s2fc / natural-disaster
                    :mod (风暴)
                    :name (s2fn / name :op1 "海葵"))
                :aspect state))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3id / identity-91
        :ARG1 (s3c / 中心
            :mod (黄大仙)
            :mod (邻近 :op1 (地铁站)))
        :ARG2 (s3h / 重灾区
            :quant 1
            :unit (个)
            :mod (另))
        :aspect state)
    :op2 (s3sh / 淹没-01
        :ARG1 (s3rest / 餐厅
            :place (底层
                :mod (地下)))
        :temporal (s3d / date-entity :day 8)
        :aspect performance)
    :op3 (s3f / 浸泡-01
        :ARG0 (s3fl / 洪水)
        :ARG1 (s3e / 电梯
            :mod (扶手))
        :aspect activity)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3z / 杂物
            :example (and
                :op1 (s3zy / 桌椅)
                :op2 (等)))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4s / 暂停-01
        :ARG1 (s4sv / 服务
            :quant (所有)
            :mod (几乎)
            :mod (and
                :op1 (巴士)
                :op2 (电车))
            :place (s4hk / city
                :name (s4hn / name :op1 "香港")))
        :mod (都)
        :duration (s4dq / temporal-quantity
            :quant (数)
            :unit (小时))
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4sv
        :temporal (直至
            :op1 (s4dp / date-entity :dayperiod (下午)))
        :aspect performance)
    :op3 (s4n / 需要-02
        :ARG2 (s4g / 关闭-01
            :ARG1 (s4zd / 站点
                :quant (多)
                :unit (个)
                :part-of (s4mtr / company
                    :name (s4mn / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / government-organization
            :name (s5tn / name :op1 "天文台")
            :mod (机构
                :mod (气象)))
        :ARG1 (s5w / 信号
            :mod (警告
                :mod (暴雨))
            :mod (and
                :op1 (黄色)
                :op2 (红色)
                :op3 (黑色
                    :mod (级别
                        :ARG1-of (have-degree-91
                            :ARG2 (高)
                            :ARG3 (最))))))
        :temporal (内
            :op1 (temporal-quantity :quant 2 :unit (小时)))
        :mod (相继)
        :aspect performance)
    :op2 (s5mn / 维持-01
        :ARG1 (s5hr / 黑雨)
        :mod (一共)
        :duration (temporal-quantity
            :quant (more-than :op1 16)
            :unit (小时))
        :aspect activity))

# ::snt 6
# sentence level graph:
(s6m / multi-sentence
    :snt1 (s6a / and
        :op1 (s6k / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6q / 情况
                :mod (极端))
            :mod (又)
            :ord (ordinal-entity :value 1)
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6xx / 学校
                :quant (全)
                :mod (港))
            :aspect performance)
        :op3 (s6n / 需要-02
            :polarity -
            :ARG0 (s6sh / 上班族
                :quant (大部分))
            :ARG2 (s6w / 上班-01
                :ARG0 s6sh
                :aspect activity)
            :aspect state))
    :snt2 (s6c / 指-02
        :ARG0 (s6ag / government-organization
            :name (s6ag2 / name :op1 "医管局")
            :mod (机构
                :mod (医疗)
                :mod (公立)))
        :ARG1 (s6and / and
            :op1 (s6cs / consecutive
                :op1 (s6sh2 / 受伤-01
                    :ARG0 (s6p / 人 :quant 110)
                    :place (中
                        :op1 (暴雨))
                    :temporal (s6d / date-entity
                        :weekday (星期五)
                        :dayperiod (下午))
                    :aspect performance)
                :op2 (s6sy / 送院-00
                    :ARG1 s6p
                    :aspect performance))
            :op2 (s6sv / 严重-01
                :ARG1 (s6q2 / 情况
                    :possessor (s6pp / 人 :quant 4))
                :aspect state)))))

# ::snt 7
# sentence level graph:
(s7c / consecutive
    :op1 (s7l / 录得-01
        :ARG0 (s7t / government-organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / rate-entity-91
            :ARG1 (s7rain / 雨量
                :quant 158.1
                :unit (毫米))
            :ARG2 (temporal-quantity :quant 1 :unit (小时)))
        :temporal (between
            :op1 (s7d / date-entity
                :weekday (星期四)
                :dayperiod (晚)
                :time (h23))
            :op2 (午夜))
        :aspect performance)
    :op2 (s7c2 / 创下-01
        :ARG0 s7r
        :ARG1 (s7rec / 纪录
            :ARG1-of (have-degree-91
                :ARG2 (高)
                :ARG3 (最))
            :range (以来
                :op1 (s7y / date-entity :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8b / 暴雨)
        :ARG1 (s8sz / city
            :name (s8sn / name :op1 "深圳"))
        :mod (同样)
        :aspect performance)
    :op2 (s8yi / 遭遇-01
        :ARG0 (s8ck / 出入口
            :part-of (s8st / station
                :name (s8sn2 / name :op1 "深圳" :op2 "火车站")
                :place (s8lh / city-district
                    :name (s8lhn / name :op1 "罗湖"))))
        :ARG1 (s8sh / 水浸)
        :mod (同样)
        :aspect performance)
    :op3 (s8kk / 困-01
        :ARG1 (s8rn / 人
            :quant (约 :op1 100))
        :ARG2 (s8nei / 内
            :op1 s8st)
        :aspect performance)
    :op4 (s8tt / 停驶-00
        :ARG1 (s8lc / 列车
            :ARG0-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (地 :quant (多))
                :aspect state))
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9l / 录得-01
        :ARG1 (s9rain / 降雨量
            :quant 465.5
            :unit (毫米)
            :duration (temporal-quantity :quant 12 :unit (小时)))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9rain
        :place (当地)
        :mod (同样)
        :ARG1 (s9g / 高
            :mod (新)
            :range (以来
                :op1 (纪录)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / 表示-01
    :ARG0 (s10sz / city
        :name (s10n / name :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10k / 开始-01
            :ARG1 (s10p / 排洪-01
                :ARG0 s10sz
                :aspect process)
            :temporal (s10t / date-entity :time (h0m15))
            :aspect process)
        :op2 (s10j / 加大-01
            :ARG0 s10sz
            :ARG1 (s10l / 流量
                :mod (排洪-01
                    :aspect process))
            :temporal (后
                :op1 (temporal-quantity :quant 3 :unit (小时)))
            :aspect performance))
    :temporal (s10dd / date-entity
        :weekday (星期五)
        :dayperiod (午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11gn / name :op1 "港府"))
        :ARG1 (s11pk / 排洪-01
            :temporal (s11t0 / date-entity :time (h0))
            :aspect process)
        :temporal (s11d / date-entity
            :day 7
            :time (h23m44))
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11ti / 提早-01
            :ARG1 (s11jh / 接获-01
                :ARG0 s11g
                :ARG1 (s11tz / 通知
                    :source (s11sz / city
                        :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (temporal-quantity :quant 45 :unit (分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11g
        :ARG1 (s11bm / 部门 :quant (各))
        :purpose (s11zb / 准备-01
            :ARG0 s11g
            :aspect performance)
        :aspect performance)
    :op4 (s11bs / 表示-01
        :ARG0 s11g
        :ARG1 (s11rg / 关系
            :polarity -
            :mod (直接)
            :mod (似乎)
            :ARG1 (and
                :op1 (水浸
                    :place (区 :quant (多)))
                :op2 s11pk))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12g / government-organization
            :name (s12gn / name :op1 "港府"))
        :ARG1 (s12y / 雨势
            :possessor (s12hk / city
                :name (s12hn / name :op1 "香港")))
        :ARG2 (s12yy / 遇-01
            :ARG0 s12y
            :frequency (rate-entity-91
                :ARG2 (temporal-quantity :quant 500 :unit (年))))
        :aspect state)
    :op2 (s12d / 达到-01
        :ARG0 (s12gl / 概率 :quant 0.002)
        :ARG1 s12y
        :frequency (rate-entity-91
            :ARG2 (temporal-quantity :quant 1 :unit (年)))
        :aspect performance)
    :op3 (s12jj / 记载-01
        :ARG1 (s12rl / 雨量)
        :temporal (过往)
        :aspect performance)
    :op4 (s12n / 难-01
        :ARG1 (s12t / 提早-01
            :ARG0 s12g
            :ARG1 (s12ap / 应对-01
                :ARG0 s12g
                :ARG1 s12y
                :aspect performance)
            :mod (大幅)
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13r / 说-01
    :ARG0 (s13p / individual-person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13gn / name :op1 "政务司"))
            :ARG3 (司长)))
    :ARG1 (s13c / have-reason-91
        :topic (s13dy / 大雨
            :mod (这)
            :quant 1
            :unit (场))
        :ARG1 (s13ti / 提早-01
            :polarity -
            :ARG0 (s13we / person :refer-person 1st :refer-number plural)
            :ARG1 (s13yg / 预告-01
                :ARG0 s13we
                :aspect performance)
            :mod (大幅)
            :manner (s13ap / 应对-01
                :ARG0 s13we
                :ARG1 (s13tf / natural-disaster
                    :mod (台风)
                    :name (s13sn / name :op1 "苏拉")
                    :temporal (之前))
                :aspect performance)
            :aspect performance)
        :ARG2 (s13a / and
            :op1 (s13dd / 大-01
                :ARG1 (s13ys / 雨势)
                :degree intensifier
                :aspect state)
            :op2 (s13tt / 提及-01
                :ARG0 (s13ts / 同事)
                :ARG1 (s13id / identity-91
                    :ARG1 (s13it / thing
                        :refer-number singular
                        :refer-person 3rd)
                    :ARG2 (s13yy / 遇-01
                        :ARG0 s13it
                        :frequency (rate-entity-91
                            :ARG2 (temporal-quantity :quant 500 :unit (年)))
                        :aspect state))
                :aspect performance)
            :op3 (s13bb / 大-01
                :ARG1 (s13yu / 雨)
                :mod (又)
                :aspect state)
            :op4 (s13xs / 突然-01
                :ARG1 s13yu
                :mod (又)
                :aspect state)
            :op5 (s13dh / 低-01
                :ARG1 (s13cd / 程度
                    :mod (s13yc / 预测-01
                        :ARG1 s13yu
                        :aspect state))
                :degree intensifier
                :aspect state))))

# ::snt 14
# sentence level graph:
(s14m / multi-sentence
    :snt1 (s14a / consecutive
        :op1 (s14b / but-91
            :ARG1 (s14and / and
                :op1 (s14st / 宣布-01
                    :ARG0 (s14g / 政府)
                    :ARG1 (s14q / 启动-01
                        :ARG1 (s14s / 状况
                            :mod (极端))
                        :aspect performance)
                    :temporal (s14tq / date-entity
                        :dayperiod (清晨)
                        :time (h5m30))
                    :aspect performance)
                :op2 (s14yq / 要求-02
                    :ARG0 s14g
                    :ARG1 (s14xx / 学校
                        :quant (所有))
                    :ARG2 (s14tk / 停课-01
                        :ARG0 s14xx
                        :aspect performance)
                    :aspect performance))
            :ARG2 (s14hu / 呼吁-01
                :ARG0 s14g
                :ARG1 (s14gz / 雇主)
                :ARG2 (s14cj / 参考-01
                    :ARG0 s14gz
                    :ARG1 (s14qq / 情况
                        :mod (台风))
                    :purpose (s14zb / 作-01
                        :ARG0 s14gz
                        :ARG1 (安排
                            :mod (弹性)
                            :mod (工作))
                        :aspect performance)
                    :aspect performance)
                :mod (只)
                :aspect performance))
        :op2 (s14fa / 发出-01
            :ARG0 s14g
            :ARG1 (s14zy / 指引)
            :mod (另)
            :mod (才)
            :temporal (直至
                :op1 (s14ad / date-entity
                    :dayperiod (早上)
                    :time (h7)))
            :aspect performance)
        :op3 (s14zz / 指-02
            :ARG0 s14zy
            :ARG1 (s14yq2 / 要求-02
                :polarity -
                :ARG0 s14zy
                :ARG1 (s14yg / 雇员
                    :mod (外
                        :op1 (人员
                            :mod (必要))))
                :ARG2 (s14fh / 返回-01
                    :ARG0 s14yg
                    :ARG1 (地点
                        :mod (工作))
                    :aspect performance)
                :aspect state)
            :aspect performance))
    :snt2 (s14r / and
        :op1 (s14ex / 解释-01
            :ARG0 s14g
            :ARG1 s14zy
            :ARG3 (identity-91
                :ARG1 s14zy
                :ARG2 (资料
                    :mod (补充)))
            :aspect performance)
        :op2 (s14zz2 / 指-02
            :ARG0 s14g
            :ARG1 (行之有效-01
                :ARG0 (机制))
            :aspect performance)
        :op3 (s14hz / 回应-01
            :polarity -
            :ARG0 s14g
            :ARG1 (s14zb2 / 作出-01
                :polarity -
                :ARG0 s14g
                :ARG1 (要求)
                :mod (一并)
                :temporal s14q
                :reason (umr-unknown)
                :aspect performance)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15u / 使用-01
        :ARG1 (monetary-quantity
            :quant 150000000
            :unit (港元))
        :ARG2 (s15b / 搭建-01
            :ARG1 (s15sys / 系统
                :mod (紧急)
                :mod (短讯))
            :aspect performance)
        :aspect performance)
    :op2 (s15u2 / 使用-01
        :polarity -
        :ARG1 s15sys
        :temporal (中
            :op1 (暴雨))
        :aspect performance)
    :op3 (s15sh / 说-01
        :ARG0 (s15zy / individual-person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15gn / name :op1 "政务司"))
                :ARG3 (司长
                    :mod (副))))
        :ARG1 (s15rn / 认为-01
            :ARG0 (s15w / person :refer-person 1st :refer-number singular)
            :ARG1 (s15c / have-reason-91
                :ARG1 (s15zz / 需要-02
                    :polarity -
                    :ARG2 (s15yy / 用-01
                        :ARG1 s15sys
                        :ARG2 (s15gt / 告知-01
                            :ARG0 s15sys
                            :ARG1 (情况
                                :mod (明显)
                                :mod (如此))
                            :ARG2 (市民)
                            :manner (发信-00
                                :ARG0 s15sys
                                :aspect performance)
                            :aspect performance)
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15kn / 知道-01
                    :ARG0 (公众
                        :quant (所有)
                        :ARG1-of (清醒-01
                            :aspect state))
                    :ARG1 (s15xia / 下-01
                        :ARG1 (暴雨)
                        :aspect performance)
                    :mod (都)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1r)
               (document-creation-time :before s2j)
               (document-creation-time :before s3sh)
               (document-creation-time :before s4s)
               (document-creation-time :before s5f)
               (document-creation-time :before s6k)
               (document-creation-time :before s6c)
               (document-creation-time :before s7l)
               (document-creation-time :before s8y)
               (document-creation-time :before s9l)
               (document-creation-time :before s10r)
               (document-creation-time :before s11y)
               (document-creation-time :before s12x)
               (document-creation-time :before s13r)
               (document-creation-time :before s14st)
               (document-creation-time :before s15sh)
               (document-creation-time :before s2d)
               (document-creation-time :before s3d)
               (document-creation-time :before s4dp)
               (document-creation-time :before s6d)
               (document-creation-time :before s7d)
               (document-creation-time :before s7y)
               (document-creation-time :before s9d)
               (document-creation-time :before s10dd)
               (document-creation-time :before s10t)
               (document-creation-time :before s11d)
               (document-creation-time :before s11t0)
               (document-creation-time :before s14tq)
               (document-creation-time :before s14ad)
               (s1r :overlap s1o)
               (s1r :overlap s1q)
               (s1r :overlap s1k)
               (s1r :overlap s1x)
               (s1r :overlap s1yy)
               (s1r :after s2j)
               (s2d :overlap s2j)
               (s2j :overlap s2y)
               (s2j :before s2in)
               (s2in :overlap s2can)
               (s2j :after s3sh)
               (s3d :overlap s3sh)
               (s3sh :overlap s3id)
               (s3sh :overlap s3f)
               (s3sh :overlap s3p)
               (s3sh :after s4s)
               (s4dp :overlap s4s)
               (s4s :overlap s4r)
               (s4s :overlap s4n)
               (s4s :overlap s4g)
               (s4s :after s5f)
               (s5f :overlap s5mn)
               (s5f :after s6k)
               (s6k :overlap s6t)
               (s6k :overlap s6n)
               (s6k :overlap s6w)
               (s6k :after s6c)
               (s6d :overlap s6sh2)
               (s6c :overlap s6sh2)
               (s6c :overlap s6sy)
               (s6c :overlap s6sv)
               (s6c :after s7l)
               (s7d :overlap s7l)
               (s7y :overlap s7c2)
               (s7l :overlap s7c2)
               (s7l :after s8y)
               (s8y :overlap s8yi)
               (s8y :overlap s8kk)
               (s8y :overlap s8tt)
               (s8y :overlap s8kw)
               (s8y :after s9l)
               (s9d :overlap s9l)
               (s9l :overlap s9c)
               (s9l :after s10r)
               (s10dd :overlap s10r)
               (s10t :overlap s10k)
               (s10r :overlap s10p)
               (s10r :overlap s10j)
               (s10r :overlap s10k)
               (s10r :after s11y)
               (s11d :overlap s11y)
               (s11t0 :overlap s11pk)
               (s11y :overlap s11pk)
               (s11y :overlap s11zh)
               (s11y :overlap s11ti)
               (s11y :overlap s11jh)
               (s11y :overlap s11lk)
               (s11y :overlap s11zb)
               (s11y :overlap s11bs)
               (s11y :after s12x)
               (s12x :overlap s12d)
               (s12x :overlap s12jj)
               (s12x :overlap s12n)
               (s12x :overlap s12t)
               (s12x :overlap s12ap)
               (s12x :overlap s12yy)
               (s12x :after s13r)
               (s13r :overlap s13ti)
               (s13r :overlap s13yg)
               (s13r :overlap s13ap)
               (s13r :overlap s13dd)
               (s13r :overlap s13tt)
               (s13r :overlap s13yy)
               (s13r :overlap s13bb)
               (s13r :overlap s13xs)
               (s13r :overlap s13dh)
               (s13r :overlap s13yc)
               (s13r :after s14st)
               (s14tq :overlap s14st)
               (s14ad :overlap s14fa)
               (s14st :overlap s14q)
               (s14st :overlap s14yq)
               (s14st :overlap s14tk)
               (s14st :overlap s14hu)
               (s14st :overlap s14cj)
               (s14st :overlap s14zb)
               (s14st :overlap s14fa)
               (s14st :overlap s14zz)
               (s14st :overlap s14yq2)
               (s14st :overlap s14fh)
               (s14st :overlap s14ex)
               (s14st :overlap s14zz2)
               (s14st :overlap s14hz)
               (s14st :overlap s14zb2)
               (s14st :after s15sh)
               (s15sh :overlap s15u)
               (s15sh :overlap s15u2)
               (s15sh :overlap s15b)
               (s15sh :overlap s15rn)
               (s15sh :overlap s15zz)
               (s15sh :overlap s15yy)
               (s15sh :overlap s15gt)
               (s15sh :overlap s15kn)
               (s15sh :overlap s15xia))
    :modal ((root :modal author)
            (author :full-affirmative s1r)
            (author :full-affirmative s1o)
            (author :full-affirmative s1q)
            (author :full-affirmative s1k)
            (author :full-affirmative s1x)
            (author :full-affirmative s1yy)
            (author :full-affirmative s2j)
            (author :full-affirmative s2y)
            (author :full-affirmative s2in)
            (author :full-affirmative s2can)
            (author :full-affirmative s3id)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3f)
            (author :full-affirmative s3p)
            (author :full-affirmative s4s)
            (author :full-affirmative s4r)
            (author :full-affirmative s4n)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5mn)
            (author :full-affirmative s6k)
            (author :full-affirmative s6t)
            (author :full-negative s6n)
            (author :full-affirmative s6w)
            (author :full-affirmative s6c)
            (author :full-affirmative s6sh2)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6sv)
            (author :full-affirmative s7l)
            (author :full-affirmative s7c2)
            (author :full-affirmative s8y)
            (author :full-affirmative s8yi)
            (author :full-affirmative s8kk)
            (author :full-affirmative s8tt)
            (author :full-affirmative s8kw)
            (author :full-affirmative s9l)
            (author :full-affirmative s9c)
            (author :full-affirmative s10r)
            (author :full-affirmative s10k)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s11y)
            (author :full-affirmative s11pk)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11ti)
            (author :full-affirmative s11jh)
            (author :full-affirmative s11lk)
            (author :full-affirmative s11zb)
            (author :full-affirmative s11bs)
            (author :full-affirmative s12x)
            (author :full-affirmative s12d)
            (author :full-affirmative s12jj)
            (author :full-affirmative s12n)
            (author :full-affirmative s12t)
            (author :full-affirmative s12ap)
            (author :full-affirmative s12yy)
            (author :full-affirmative s13r)
            (author :full-negative s13ti)
            (author :full-affirmative s13yg)
            (author :full-affirmative s13ap)
            (author :full-affirmative s13dd)
            (author :full-affirmative s13tt)
            (author :full-affirmative s13yy)
            (author :full-affirmative s13bb)
            (author :full-affirmative s13xs)
            (author :full-affirmative s13dh)
            (author :neutral-affirmative s13yc)
            (author :full-affirmative s14st)
            (author :full-affirmative s14q)
            (author :full-affirmative s14yq)
            (author :full-affirmative s14tk)
            (author :full-affirmative s14hu)
            (author :full-affirmative s14cj)
            (author :full-affirmative s14zb)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14zz)
            (author :full-negative s14yq2)
            (author :full-affirmative s14fh)
            (author :full-affirmative s14ex)
            (author :full-affirmative s14zz2)
            (author :full-negative s14hz)
            (author :full-negative s14zb2)
            (author :full-affirmative s15sh)
            (author :full-affirmative s15u)
            (author :full-affirmative s15b)
            (author :full-negative s15u2)
            (author :full-affirmative s15rn)
            (author :full-negative s15zz)
            (author :full-affirmative s15yy)
            (author :full-affirmative s15gt)
            (author :full-affirmative s15kn)
            (author :full-affirmative s15xia))
    :coref ((s1c :same-entity s2hk)
            (s2hk :same-entity s4hk)
            (s4hk :same-entity s12hk)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s1b :same-entity s2b)
            (s2b :same-entity s8b)
            (s1yu :same-entity s12y)
            (s12y :same-entity s13ys)
            (s1dy :same-entity s6g)
            (s6g :same-entity s11g)
            (s11g :same-entity s12g)
            (s12g :same-entity s14g)
            (s14g :same-entity s15g)
            (s5t :same-entity s7t)
            (s2mtr :same-entity s4mtr)
            (s6xx :same-entity s14xx)
            (s6pp :subset-of s6p)
            (s13dy :same-entity s13it)
            (s13g :same-entity s15g)
            (s15zy :same-entity s15w)
            (s1x :same-event s12x)
            (s1yy :same-event s12yy)
            (s12yy :same-event s13yy)
            (s1k :same-event s6k)
            (s6k :same-event s14q)
            (s10p :same-event s11pk)
            (s11ti :same-event s12t)
            (s12t :same-event s13ti)
            (s6t :same-event s14tk)
            (s11y :same-event s13yg)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(and
    :op1 (s1c / 重创-01
        :ARG0 (s1r / 暴雨)
        :ARG1 (s1a / and
            :op1 (s1h / city
                :name (s1hn / name :op1 "香港"))
            :op2 (s1sz / city
                :name (s1szn / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1c2 / 出现-01
        :ARG0 (s1d / 地 :quant (s1dq / 很多))
        :ARG1 (s1a2 / and
            :op1 (s1sj / 水浸)
            :op2 (s1qn / 倾泻-01
                :ARG1 (s1sn / 山泥)
                :aspect performance))
        :aspect performance)
    :op3 (s1k / 启动-01
        :ARG0 s1h
        :ARG1 (s1ex / 情况 :mod (s1jd / 极端))
        :duration (s1tq / temporal-quantity :quant 16 :unit (s1xs / 小时))
        :aspect performance)
    :op4 (s1q / 形容-03
        :ARG0 (s1ct / 当局)
        :ARG1 (s1rs / 雨势)
        :ARG2 (s1y / 遇-01
            :ARG1 s1rs
            :frequency (s1rt / rate-entity-91
                :ARG1 1
                :ARG2 (s1tq2 / temporal-quantity :quant 500 :unit (s1n / 年)))
            :aspect state)
        :aspect performance))

# ::snt 2
# sentence level graph:
(and
    :op1 (s2rr / have-reason-91
        :ARG1 (s2n / 降-03
            :ARG1 (s2b / 暴雨)
            :place (s2q / 区
                :quant (s2qq / 各)
                :part-of (s2h / city
                    :name (s2hn / name :op1 "香港")))
            :mod (s2pb / 普遍)
            :temporal (s2t / 起
                :op1 (s2dd / date-entity :day 7))
            :aspect performance)
        :ARG2 (s2a / 影响-01
            :ARG0 (s2y / 云带
                :ARG1-of (s2l / 残留-01
                    :ARG0 (s2f / natural-disaster
                        :mod (s2fe / 风暴)
                        :name (s2fn / name :op1 "海葵"))
                    :aspect state))
            :aspect performance))
    :op2 (s2d / 涌入-01
        :ARG0 (s2fl / 洪水)
        :ARG1 (s2au / and
            :op1 (s2dt / 大堂
                :part-of (s2sta / station
                    :name (s2stn / name :op1 "黄大仙")
                    :mod (s2mtr / company
                        :name (s2mn / name :op1 "港铁"))))
            :op2 (s2yt / 月台
                :part-of s2sta))
        :aspect performance))

# ::snt 3
# sentence level graph:
(and
    :op1 (s3id / identity-91
        :ARG1 (s3zh / 中心
            :mod (s3hd / 黄大仙))
        :ARG2 (s3cz / 重灾区
            :mod (s3lg / 另)
            :quant 1
            :unit (s3g / 个)))
    :op2 (s3m / 淹没-01
        :ARG1 (s3c / 餐厅
            :place (s3d / 底层
                :mod (s3dx / 地下)))
        :temporal (s3dt / date-entity :day 8)
        :aspect performance)
    :op3 (s3j / 浸泡-01
        :ARG0 (s3f / 洪水)
        :ARG1 (s3e / 电梯
            :mod (s3sf / 扶手))
        :aspect performance)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3z / 杂物
            :example (s3and / and
                :op1 (s3zy / 桌椅)
                :op2 (s3dg / 等)))
        :aspect performance))

# ::snt 4
# sentence level graph:
(and
    :op1 (consecutive
        :op1 (s4z / 暂停-01
            :ARG1 (s4sv / 服务
                :mod (s4and / and
                    :op1 (s4bus / 巴士)
                    :op2 (s4tram / 电车))
                :quant (s4all / 所有))
            :duration (s4du / temporal-quantity :quant (s4sh / 数) :unit (s4xs / 小时))
            :aspect performance)
        :op2 (s4h / 恢复-01
            :ARG0 s4sv
            :temporal (s4ex / 直至
                :op1 (s4dp / date-entity :dayperiod (s4pm / 下午)))
            :aspect performance))
    :op2 (s4x / 需要-02
        :ARG0 (s4st / thing :refer-person 3rd :refer-number plural)
        :ARG1 (s4sta / 站点
            :quant (s4mn2 / 多个)
            :part-of (s4mtr / company
                :name (s4mn / name :op1 "港铁")))
        :ARG2 (s4g / 关闭-01
            :ARG1 s4sta
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / government-organization
            :name (s5n / name :op1 "天文台")
            :mod (s5qx / 气象))
        :ARG1 (s5s / and
            :op1 (s5w1 / 警告
                :mod (s5y / 黄色))
            :op2 (s5w2 / 警告
                :mod (s5r / 红色))
            :op3 (s5w3 / 警告
                :mod (s5bl / 黑色)
                :topic (s5rain / 暴雨)
                :ARG1-of (s5hd / have-degree-91
                    :ARG2 (s5hg / 高)
                    :ARG3 (s5zu / 最))))
        :temporal (s5in / 内
            :op1 (s5tq / temporal-quantity :quant 2 :unit (s5xs / 小时)))
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5yu / 雨
            :mod (s5hei / 黑))
        :duration (s5mr / more-than
            :op1 (s5tq2 / temporal-quantity :quant 16 :unit (s5xs2 / 小时)))
        :aspect activity))

# ::snt 6
# sentence level graph:
(and
    :op1 (s6q / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6ex / 情况 :mod (s6jd / 极端))
        :ord (s6ord / ordinal-entity :value 1)
        :aspect performance)
    :op2 (s6t / 停课-01
        :ARG0 (s6xx / 学校
            :mod (s6qu / 全)
            :place (s6gang / 港))
        :aspect performance)
    :op3 (s6x / 需要-02
        :polarity -
        :ARG0 (s6sh / 人 :quant (s6dab / 大部分))
        :ARG2 (s6sh2 / 上班-01
            :ARG0 s6sh
            :aspect performance)
        :aspect state)
    :op4 (s6zh / 指-02
        :ARG0 (s6y / government-organization
            :name (s6yn / name :op1 "医管局")
            :mod (s6jg / 机构
                :mod (s6gl / 公立)))
        :ARG1 (s6and / and
            :op1 (s6cons / consecutive
                :op1 (s6sh3 / 受伤-01
                    :ARG0 (s6pp / 人 :quant 110)
                    :place (s6zhong / 中
                        :op1 (s6rain / 暴雨))
                    :temporal (s6tt / date-entity
                        :weekday (s6wk / 星期五)
                        :dayperiod (s6xw / 下午))
                    :aspect performance)
                :op2 (s6s / 送-02
                    :ARG1 s6pp
                    :ARG3 (s6yuan / 院)
                    :aspect performance))
            :op2 (s6yy / 严重-01
                :ARG1 (s6qq / 情况
                    :part-of (s6fr / 人 :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(consecutive
    :op1 (s7l / 录得-01
        :ARG0 (s7t / government-organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / rate-entity-91
            :ARG1 (s7q / 雨量
                :quant 158.1
                :unit (s7mm / 毫米))
            :ARG2 (s7hr / temporal-quantity :quant 1 :unit (s7xs / 小时)))
        :temporal (s7bt / between
            :op1 (s7dt / date-entity
                :weekday (s7wd / 星期四)
                :dayperiod (s7ev / 晚)
                :time (s7t23 / h23m00))
            :op2 (s7mid / date-entity :time (s7mn / 午夜)))
        :aspect performance)
    :op2 (s7c / 创下-01
        :ARG0 s7r
        :ARG1 (s7g / 高
            :ARG1-of (s7hd / have-degree-91
                :ARG2 (s7gg / 高)
                :ARG3 (s7zz / 最))
            :range (s7yl / 以来
                :op1 (s7nj / date-entity :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(and
    :op1 (s8y / 影响-01
        :ARG0 (s8r / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳"))
        :mod (s8tg / 同样)
        :aspect performance)
    :op2 (s8z / 遭遇-01
        :ARG0 (s8ck / 出入口
            :part-of (s8st / station
                :name (s8stn / name :op1 "深圳" :op2 "火车站")
                :place (s8lh / city
                    :name (s8lhn / name :op1 "罗湖"))))
        :ARG1 (s8sj / 水浸)
        :aspect performance)
    :op3 (s8k / 困-01
        :ARG1 (s8p / 人 :quant (s8yue / 约 :op1 100))
        :ARG2 (s8ni / 内 :op1 s8st)
        :aspect performance)
    :op4 (s8t / 停驶-00
        :ARG1 (s8lc / 列车
            :ARG0-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (s8dd / 地 :quant (s8duo / 很多))))
        :aspect performance))

# ::snt 9
# sentence level graph:
(consecutive
    :op1 (s9l / 录得-01
        :ARG1 (s9r / 降雨量
            :quant 465.5
            :unit (s9m / 毫米)
            :duration (s9d / temporal-quantity :quant 12 :unit (s9h / 小时)))
        :temporal (s9dt / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9r
        :ARG1 (s9x / 新高
            :range (s9yl / 以来
                :op1 (s9j / 纪录)))
        :mod (s9tg / 同样)
        :place (s9dd / 当地)
        :aspect performance))

# ::snt 10
# sentence level graph:
(and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city
            :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10k / 开始-01
            :ARG0 s10sz
            :ARG1 (s10p / 排洪-01
                :ARG0 s10sz
                :aspect performance)
            :temporal (s10tm / date-entity :time (s10h / h00m15))
            :quote s10b
            :aspect performance)
        :temporal (s10dt / date-entity
            :weekday (s10wd / 星期五)
            :dayperiod (s10mi / 午夜))
        :aspect performance)
    :op2 (s10j / 加大-01
        :ARG0 s10sz
        :ARG1 (s10l / 流量
            :mod (s10p2 / 排洪-01
                :ARG0 s10sz
                :aspect performance))
        :temporal (s10ht / 后
            :op1 (s10q / temporal-quantity :quant 3 :unit (s10xs / 小时)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(and
    :op1 (s11y / 预告-01
        :ARG0 (s11g / 港府)
        :ARG1 (s11pp / 排洪-01
            :temporal (s11zr / date-entity :time (s11h0 / h00m00))
            :aspect performance)
        :temporal (s11dt / date-entity
            :day 7
            :time (s11h / h23m44))
        :aspect performance)
    :op2 (s11z / 指-02
        :ARG0 (s11o / 官员)
        :ARG1 (s11t / 提早-01
            :ARG1 (s11j / 接获-01
                :ARG0 s11o
                :ARG1 (s11tn / 通知
                    :source (s11sz / city
                        :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11tq / temporal-quantity :quant 45 :unit (s11fz / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11l / 联络-01
        :ARG0 s11o
        :ARG1 (s11bm / 部门 :quant (s11ge / 各))
        :aspect performance)
    :op4 (s11zh / 准备-01
        :ARG0 s11o
        :aspect performance)
    :op5 (s11b / 表示-01
        :ARG0 s11g
        :ARG1 (s11rel / 关系
            :polarity -
            :mod (s11dz / 直接)
            :ARG1 (s11and / and
                :op1 (s11sh / 水浸
                    :place (s11qu / 区 :quant (s11dd2 / 很多)))
                :op2 (s11pz / 排洪-01
                    :aspect performance)))
        :aspect performance))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12x / 形容-03
        :ARG0 (s12g / 港府)
        :ARG1 (s12rs / 雨势
            :place (s12hk / city
                :name (s12hkn / name :op1 "香港")))
        :ARG2 (s12y / 遇-01
            :ARG1 s12rs
            :frequency (s12rt / rate-entity-91
                :ARG1 1
                :ARG2 (s12tq / temporal-quantity :quant 500 :unit (s12n / 年)))
            :aspect state)
        :aspect performance)
    :op2 (s12hr / have-reason-91
        :ARG1 (s12nan / 难-01
            :ARG1 (s12tt / 提早-01
                :ARG0 s12g
                :ARG1 (s12yd / 应对-01
                    :ARG0 s12g
                    :aspect performance)
                :aspect performance)
            :aspect state)
        :ARG2 (s12gl / 概率
            :quant 0.002
            :ARG1-of (s12da / 达到-01
                :ARG1 s12rs
                :frequency (s12rt2 / rate-entity-91
                    :ARG1 1
                    :ARG2 (s12yr / temporal-quantity :quant 1 :unit (s12nn / 年)))
                :aspect performance)
            :mod (s12jz / 记载-01
                :ARG1 (s12rl / 雨量)
                :aspect state)))))

# ::snt 13
# sentence level graph:
(s13sy / 说-01
    :ARG0 (s13c / individual-person
        :name (s13cn / name :op1 "陈国基")
        :ARG1-of (s13ho / have-org-role-91
            :ARG3 (s13sj / 司长
                :mod (s13zw / 政务司))))
    :ARG1 (s13and / and
        :op1 (s13d / 大-01
            :ARG1 (s13rs / 雨势)
            :degree intensifier
            :aspect state)
        :op2 (s13tt / 提及-01
            :ARG0 (s13ts / 同事)
            :ARG1 (s13yy / 遇-01
                :ARG1 s13rs
                :frequency (s13rt / rate-entity-91
                    :ARG1 1
                    :ARG2 (s13tq / temporal-quantity :quant 500 :unit (s13n / 年)))
                :aspect state)
            :aspect performance)
        :op3 (s13rr / have-reason-91
            :ARG1 (s13wu / 应对-01
                :ARG0 (s13wm / person :refer-person 1st :refer-number non-singular)
                :ARG1 (s13sul / natural-disaster
                    :name (s13sun / name :op1 "苏拉")
                    :temporal (s13zq / 之前))
                :polarity -
                :aspect performance)
            :ARG2 (s13dy / 低-01
                :ARG1 (s13dg / 程度
                    :mod (s13ys / 预测-01
                        :ARG1 s13rs
                        :aspect state))
                :degree intensifier
                :aspect state))))

# ::snt 14
# sentence level graph:
(and
    :op1 (but-91
        :ARG1 (and
            :op1 (s14x / 宣布-01
                :ARG0 (s14g / 政府)
                :ARG1 (s14q / 启动-01
                    :ARG0 s14g
                    :ARG1 (s14ex / 情况 :mod (s14jd / 极端))
                    :quote s14x
                    :aspect performance)
                :temporal (s14tm / date-entity
                    :dayperiod (s14qs / 清晨)
                    :time (s14h / h05m30))
                :aspect performance)
            :op2 (s14yq / 要求-02
                :ARG0 s14g
                :ARG1 (s14xx / 学校 :quant (s14all / 所有))
                :ARG2 (s14tk / 停课-01
                    :ARG0 s14xx
                    :aspect performance)
                :aspect performance))
        :ARG2 (s14hu / 呼吁-01
            :ARG0 s14g
            :ARG1 (s14zj / 雇主)
            :ARG2 (s14c / 参考-01
                :ARG0 s14zj
                :ARG1 (s14qing / 情况 :mod (s14tf / 台风))
                :ARG2 (s14zu / 作-02
                    :ARG0 s14zj
                    :ARG1 (s14an / 安排
                        :mod (s14dd / 弹性)
                        :topic (s14gz / 工作))
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :op2 (consecutive
        :op1 (s14fa / 发出-01
            :ARG0 s14g
            :ARG1 (s14zy / 指引
                :mod (s14ling / 另))
            :temporal (s14zd2 / 直至
                :op1 (s14ms / date-entity
                    :dayperiod (s14zc2 / 早上)
                    :time (s14h7 / h07m00)))
            :aspect performance)
        :op2 (s14z / 指-02
            :ARG0 s14zy
            :ARG1 (s14yq2 / 要求-02
                :polarity -
                :ARG0 s14zy
                :ARG1 (s14rq / 雇员
                    :mod (s14wai / 外
                        :op1 (s14rys / 人员
                            :mod (s14bi / 必要))))
                :ARG2 (s14fh / 返回-01
                    :ARG0 s14rq
                    :ARG1 (s14dd2 / 地点
                        :mod (s14gz2 / 工作))
                    :aspect performance)
                :aspect state)
            :aspect performance))
    :op3 (s14jie / 解释-01
        :ARG0 (s14dg / 当局)
        :ARG1 (s14id / identity-91
            :ARG1 s14zy
            :ARG2 (s14zl / 资料
                :mod (s14bc / 补充)))
        :aspect performance)
    :op4 (s14z2 / 指-02
        :ARG0 s14dg
        :ARG1 (s14yx / 有效-01
            :ARG1 (s14jz / 机制)
            :aspect state)
        :aspect performance)
    :op5 (s14hy / 回应-01
        :ARG0 s14dg
        :polarity -
        :ARG1 (s14zc / 作出-01
            :ARG0 s14g
            :polarity -
            :ARG1 (s14yq3 / 要求)
            :reason (umr-unknown)
            :temporal (s14sh / 时
                :op1 s14q)
            :aspect performance)
        :aspect performance))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15s1 / 使用-01
        :ARG1 (s15m / monetary-quantity
            :quant 150000000
            :unit (s15hk / 港元))
        :ARG2 (s15b / 搭建-01
            :ARG1 (s15sys / 系统
                :mod (s15jj / 紧急)
                :topic (s15dx / 短讯))
            :aspect performance)
        :aspect performance)
    :op2 (s15s2 / 使用-01
        :polarity -
        :ARG1 s15sys
        :place (s15zz / 中
            :op1 (s15rain / 暴雨))
        :aspect performance)
    :op3 (s15sh / 说-01
        :ARG0 (s15zl / individual-person
            :name (s15zln / name :op1 "卓永兴")
            :ARG1-of (s15ho / have-org-role-91
                :ARG3 (s15sj2 / 司长
                    :mod (s15zw2 / 政务司))))
        :ARG1 (s15rw / 认为-01
            :ARG0 (s15w / person :refer-person 1st :refer-number singular)
            :ARG1 (s15rs / have-reason-91
                :ARG1 (s15by / 必要-01
                    :polarity -
                    :ARG1 (s15yong / 用-01
                        :ARG1 s15sys
                        :ARG2 (s15gz / 告知-01
                            :ARG1 (s15qq / 情况
                                :mod (s15ms / 明显))
                            :ARG2 (s15shi / 市民)
                            :aspect performance)
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15zd / 知道-01
                    :ARG0 (s15gg / 公众
                        :quant (s15sy / 所有)
                        :mod (s15qg / 清醒))
                    :ARG1 (s15xia / 下-05
                        :ARG0 (s15yu / 暴雨)
                        :aspect performance)
                    :aspect state))
            :quote s15sh
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :overlap s1y)
               (document-creation-time :before s1c2)
               (document-creation-time :before s1qn)
               (document-creation-time :before s1k)
               (document-creation-time :before s1q)
               (document-creation-time :before s2n)
               (document-creation-time :before s2a)
               (document-creation-time :overlap s2l)
               (document-creation-time :before s2d)
               (document-creation-time :before s3dt)
               (s3dt :overlap s3m)
               (document-creation-time :before s3m)
               (document-creation-time :before s3j)
               (document-creation-time :before s3p)
               (document-creation-time :before s4z)
               (document-creation-time :before s4h)
               (document-creation-time :overlap s4x)
               (document-creation-time :overlap s4g)
               (document-creation-time :before s5f)
               (document-creation-time :before s5w)
               (document-creation-time :before s6q)
               (document-creation-time :before s6t)
               (document-creation-time :overlap s6x)
               (document-creation-time :before s6sh2)
               (document-creation-time :before s6zh)
               (document-creation-time :before s6tt)
               (s6tt :overlap s6sh3)
               (document-creation-time :before s6sh3)
               (document-creation-time :before s6s)
               (document-creation-time :overlap s6yy)
               (document-creation-time :before s7dt)
               (s7dt :overlap s7l)
               (document-creation-time :before s7l)
               (document-creation-time :before s7c)
               (document-creation-time :before s8y)
               (document-creation-time :before s8z)
               (document-creation-time :before s8k)
               (document-creation-time :before s8t)
               (document-creation-time :before s8kw)
               (document-creation-time :before s9dt)
               (s9dt :overlap s9l)
               (document-creation-time :before s9l)
               (document-creation-time :before s9c)
               (document-creation-time :before s10dt)
               (s10dt :overlap s10b)
               (document-creation-time :before s10b)
               (document-creation-time :before s10k)
               (document-creation-time :before s10p)
               (document-creation-time :before s10j)
               (document-creation-time :before s10p2)
               (document-creation-time :before s11dt)
               (s11dt :overlap s11y)
               (document-creation-time :before s11y)
               (document-creation-time :before s11pp)
               (document-creation-time :before s11z)
               (document-creation-time :before s11t)
               (document-creation-time :before s11j)
               (document-creation-time :before s11l)
               (document-creation-time :before s11zh)
               (document-creation-time :before s11b)
               (document-creation-time :before s11pz)
               (document-creation-time :before s12x)
               (document-creation-time :overlap s12y)
               (document-creation-time :overlap s12nan)
               (document-creation-time :before s12tt)
               (document-creation-time :before s12yd)
               (document-creation-time :before s12da)
               (document-creation-time :overlap s12jz)
               (document-creation-time :before s13sy)
               (document-creation-time :overlap s13d)
               (document-creation-time :before s13tt)
               (document-creation-time :overlap s13yy)
               (document-creation-time :before s13wu)
               (document-creation-time :overlap s13dy)
               (document-creation-time :overlap s13ys)
               (document-creation-time :before s14tm)
               (s14tm :overlap s14x)
               (document-creation-time :before s14x)
               (document-creation-time :before s14q)
               (document-creation-time :before s14yq)
               (document-creation-time :before s14tk)
               (document-creation-time :before s14hu)
               (document-creation-time :before s14c)
               (document-creation-time :before s14zu)
               (document-creation-time :before s14fa)
               (document-creation-time :before s14z)
               (document-creation-time :overlap s14yq2)
               (document-creation-time :before s14fh)
               (document-creation-time :before s14jie)
               (document-creation-time :before s14z2)
               (document-creation-time :overlap s14yx)
               (document-creation-time :before s14hy)
               (document-creation-time :before s14zc)
               (document-creation-time :before s15s1)
               (document-creation-time :before s15b)
               (document-creation-time :before s15s2)
               (document-creation-time :before s15sh)
               (document-creation-time :before s15rw)
               (document-creation-time :overlap s15by)
               (document-creation-time :overlap s15zd)
               (document-creation-time :before s15yong)
               (document-creation-time :before s15gz)
               (document-creation-time :before s15xia)
               (s1c :after s2n)
               (s2n :after s3m)
               (s3m :after s4z)
               (s4z :after s5f)
               (s5f :after s6q)
               (s6q :after s7l)
               (s7l :after s8y)
               (s8y :after s9l)
               (s9l :after s10b)
               (s10b :after s11y)
               (s11y :after s12x)
               (s12x :after s13sy)
               (s13sy :after s14x)
               (s14x :after s15sh))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1c2)
            (author :full-affirmative s1qn)
            (author :full-affirmative s1k)
            (author :full-affirmative s1q)
            (author :full-affirmative s1y)
            (author :full-affirmative s2n)
            (author :full-affirmative s2a)
            (author :full-affirmative s2l)
            (author :full-affirmative s2d)
            (author :full-affirmative s3m)
            (author :full-affirmative s3j)
            (author :full-affirmative s3p)
            (author :full-affirmative s4z)
            (author :full-affirmative s4h)
            (author :full-affirmative s4x)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5w)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-negative s6x)
            (author :full-affirmative s6sh2)
            (author :full-affirmative s6zh)
            (author :full-affirmative s6sh3)
            (author :full-affirmative s6s)
            (author :full-affirmative s6yy)
            (author :full-affirmative s7l)
            (author :full-affirmative s7c)
            (author :full-affirmative s8y)
            (author :full-affirmative s8z)
            (author :full-affirmative s8k)
            (author :full-affirmative s8t)
            (author :full-affirmative s8kw)
            (author :full-affirmative s9l)
            (author :full-affirmative s9c)
            (author :full-affirmative s10b)
            (author :full-affirmative s10k)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s10p2)
            (author :full-affirmative s11y)
            (author :full-affirmative s11pp)
            (author :full-affirmative s11z)
            (author :full-affirmative s11t)
            (author :full-affirmative s11j)
            (author :full-affirmative s11l)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11b)
            (author :full-affirmative s11pz)
            (author :full-affirmative s12x)
            (author :full-affirmative s12y)
            (author :full-affirmative s12nan)
            (author :full-affirmative s12tt)
            (author :full-affirmative s12yd)
            (author :full-affirmative s12da)
            (author :full-affirmative s12jz)
            (author :full-affirmative s13sy)
            (author :full-affirmative s13d)
            (author :full-affirmative s13tt)
            (author :full-affirmative s13yy)
            (author :full-negative s13wu)
            (author :full-affirmative s13dy)
            (author :neutral-affirmative s13ys)
            (author :full-affirmative s14x)
            (author :full-affirmative s14q)
            (author :full-affirmative s14yq)
            (author :full-affirmative s14tk)
            (author :full-affirmative s14hu)
            (author :full-affirmative s14c)
            (author :full-affirmative s14zu)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14z)
            (author :full-negative s14yq2)
            (author :full-affirmative s14fh)
            (author :full-affirmative s14jie)
            (author :full-affirmative s14z2)
            (author :full-affirmative s14yx)
            (author :full-negative s14hy)
            (author :full-negative s14zc)
            (author :full-affirmative s15s1)
            (author :full-affirmative s15b)
            (author :full-negative s15s2)
            (author :full-affirmative s15sh)
            (author :full-affirmative s15rw)
            (author :full-negative s15by)
            (author :full-affirmative s15zd)
            (author :full-affirmative s15yong)
            (author :full-affirmative s15gz)
            (author :full-affirmative s15xia))
    :coref ((s1h :same-entity s2h)
            (s1h :same-entity s12hk)
            (s2mtr :same-entity s4mtr)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s5t :same-entity s7t)
            (s6g :same-entity s14g)
            (s11g :same-entity s12g)
            (s1ct :same-entity s14dg)
            (s1rs :same-entity s12rs)
            (s12rs :same-entity s13rs)
            (s1r :same-entity s2b)
            (s2b :same-entity s8r)
            (s8r :same-entity s15rain)
            (s1ex :same-entity s6ex)
            (s6ex :same-entity s14ex)
            (s2fl :same-entity s3f)
            (s6xx :same-entity s14xx)
            (s15zl :same-entity s15w))))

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
  the gold has, you do not: and :snt1 and; 地 :part and; 地 :mod 多; 多; and; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; 倾泻-01 :aspect process; and :snt2 and; and; and :op1 启动-01 ... (5 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 地 :quant None; None; and :op1 水浸; 水浸; 倾泻-01 :aspect performance; multi-sentence :snt2 consecutive; consecutive; consecutive :op1 启动-01; 启动-01 :ARG0 city; consecutive :op2 形容-03; 遇-01 :ARG0 雨势; 遇-01 :frequency rate-entity-91 ... (2 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 降-01 :cause 影响-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster ... (10 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 and; and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :quant None; None; city :part 区; 降-03 :mod None; None; 降-03 :temporal 起; 降-03 :aspect performance ... (15 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; 重灾区 :mod 另 ... (22 more)
  you have, the gold does not: s3and; s3and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod None; None; 中心 :mod None; None; None :op1 None; None; 重灾区 :unit None; None; 重灾区 :mod None; None ... (17 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and; and :op1 巴士; 巴士; and :op2 电车; 电车; and :quant 所有; 所有; 所有 :mod 几乎; 几乎 ... (21 more)
  you have, the gold does not: s4and; s4and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :quant None; None; 服务 :mod None; None; 服务 :mod None; None; None :op1 None; None; None :op2 None; None ... (28 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: and; and :op1 发出-01; 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 气象; 信号 :mod 警告; 警告; 信号 :mod 暴雨; 暴雨; 信号 :mod and; and; and :op1 黄色 ... (37 more)
  you have, the gold does not: s5and; s5and :op1 发出-01; 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod None; None; None :mod None; None; 信号 :mod None; None; None :mod None; None; 信号 :mod None ... (35 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 情况 :mod 极端; 极端; 启动-01 :mod 又; 又; and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港; 港 :mod 全; 全; and :op2 上班-01; 上班族 :mod 大部分; 大部分; 上班-01 :polarity - ... (28 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 情况 :mod None; None; 启动-01 :mod None; None; 启动-01 :ord None; None; None :value 1; and :op2 停课-01; 学校 :quant None; None; 学校 :mod None; None ... (28 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; 录得-01 :ARG1 雨量; 雨量 :unit 毫米; 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最 ... (21 more)
  you have, the gold does not: consecutive; consecutive :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 录得-01 :ARG1 rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 雨量; 雨量 :unit None; None; rate-entity-91 :ARG2 None; None; None :quant 1; None :unit None ... (26 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :mod 同样; 同样; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; 遭遇-01 :ARG1 浸-01; 浸-01 ... (23 more)
  you have, the gold does not: 影响-01 :mod None; None; station :part 出入口; station :place city-district; 遭遇-01 :ARG1 水浸; 水浸; 遭遇-01 :mod None; and :op3 困-01; 人 :quant None; None; None :op1 100; 困-01 :ARG2 内; 内; 内 :op1 station ... (9 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :unit 毫米; 毫米; 降雨量 :duration 小时; 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来; 以来 :op1 纪录; 纪录 ... (4 more)
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :unit None; None; 降雨量 :duration None; None; None :quant 12; None :unit None; None; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :place None; None ... (10 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 加大-01 :temporal 后; 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :unit 小时 ... (6 more)
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 s10x排洪01; s10x排洪01; s10x排洪01 :ARG0 city; s10x排洪01 :aspect process; 开始-01 :temporal date-entity; date-entity :time None; None; 开始-01 :aspect process; 加大-01 :ARG0 city; 流量 :mod None; None; None :aspect process ... (11 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: and; and :op1 预告-01; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; and :op2 指-02; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :temporal 提早-01; 提早-01 :ARG2 temporal-quantity; temporal-quantity ... (32 more)
  you have, the gold does not: s11and; s11and :op1 预告-01; date-entity :time None; None; 排洪-01 :aspect process; date-entity :time None; None; s11and :op2 指-02; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 提早-01 :ARG2 None; None; None :quant 45; None :unit None ... (26 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 500; temporal-quantity :unit 年; 年; 遇-01 :aspect habitual ... (31 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 遇-01 :ARG0 雨势; 遇-01 :frequency None; None; None :ARG2 None; None; None :quant 500; None :unit None ... (24 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 司长; 说-01 :ARG1 and; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常 ... (44 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 government-organization; None :ARG3 None; None; 说-01 :ARG1 have-reason-91; have-reason-91 :topic 大雨; 大雨 :mod None; None; 大雨 :quant 1; 大雨 :unit None; None; have-reason-91 :ARG1 提早-01; 提早-01 :polarity - ... (45 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 状况 :mod 极端; 极端; date-entity :dayperiod 清晨; 清晨; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 所有 ... (79 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 consecutive; consecutive; consecutive :op1 but-91; but-91 :ARG1 and; 状况 :mod None; None; date-entity :dayperiod None; None; date-entity :time None; None; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校 ... (73 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 系统 :mod 短讯; 短讯; 短讯 :mod 紧急; 紧急; 搭建-01 :manner 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :unit 港元; 港元; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 暴雨; and :op2 说-01; have-org-role-91 :ARG1 individual-person ... (30 more)
  you have, the gold does not: 使用-01 :ARG1 None; None; None :quant 150000000; None :unit None; None; 使用-01 :ARG2 搭建-01; 系统 :mod None; None; 系统 :mod None; None; and :op2 使用-01; 使用-01 :temporal None; None; None :op1 None ... (48 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)) ... (112 more)
  you have, the gold does not: (重创-01(s1) :overlap 倾泻-01(s1)); (重创-01(s1) :overlap 启动-01(s1)); (重创-01(s1) :overlap 形容-03(s1)); (重创-01(s1) :overlap 遇-01(s1)); (document-creation-time :before 降-03(s2)); (document-creation-time :before date-entity(s2)); (重创-01(s1) :after 降-03(s2)); (date-entity(s2) :overlap 降-03(s2)); (降-03(s2) :overlap 涌入-01(s2)); (降-03(s2) :before 影响-01(s2)); (影响-01(s2) :overlap 残留-01(s2)); (author :full-affirmative 降-03(s2)); (author :full-affirmative 残留-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before date-entity(s3)); (降-03(s2) :after 淹没-01(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (淹没-01(s3) :overlap identity-91(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before date-entity(s4)); (淹没-01(s3) :after 暂停-01(s4)); (date-entity(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (暂停-01(s4) :overlap 需要-02(s4)); (暂停-01(s4) :overlap 关闭-01(s4)) ... (147 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and; and :snt1 and; and; and :op1 重创-01; 重创-01 :ARG1 and; and; and :op1 city; and :op2 city; and :op2 出现-01; 地 :part and; 地 :mod 多; 多; 出现-01 :ARG1 and; and ... (16 more)
  you have, the gold does not: None; None :op1 重创-01; 重创-01 :ARG1 s1and; s1and; s1and :op1 city; s1and :op2 city; None :op2 出现-01; 地 :quant 很多; 很多; 出现-01 :ARG1 s1and; s1and; s1and :op1 水浸; 水浸; s1and :op2 倾泻-01 ... (11 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster ... (13 more)
  you have, the gold does not: None; None :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :quant 各; 各; city :part 区; 降-03 :mod 普遍; 降-03 :temporal 起; 降-03 :aspect performance ... (18 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; identity-91 :aspect state ... (12 more)
  you have, the gold does not: None; None :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod 黄大仙; 黄大仙; None :op2 淹没-01; None :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; None :op4 漂浮-01; 杂物 :example s3andx; s3andx; s3andx :op1 桌椅 ... (2 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and; and :op1 巴士; and :op2 电车; and :quant 所有; 所有 :mod 几乎; 几乎; and :place city; city; city :name name ... (16 more)
  you have, the gold does not: None; None :op1 None; None; None :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod s4andx; s4andx; s4andx :op1 巴士; s4andx :op2 电车; 服务 :quant 所有; temporal-quantity :quant 数; 数; None :op2 恢复-01 ... (19 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: and; and :op1 发出-01; 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 发出-01 :ARG1 信号; 信号; 信号 :mod 警告; 信号 :mod 暴雨; 信号 :mod and; and; and :op1 黄色; and :op2 红色 ... (21 more)
  you have, the gold does not: None; None :op1 发出-01; 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 气象; 发出-01 :ARG1 s5and; s5and; s5and :op1 警告; 警告 :mod 黄色; s5and :op2 警告; 警告; 警告 :mod 红色; s5and :op3 警告 ... (17 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and; and :op1 启动-01; 启动-01 :mod 又; 又; and :cause 启动-01; and; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班-01 :ARG0 上班族; 上班族; 上班族 :mod 大部分; 上班-01 :polarity - ... (21 more)
  you have, the gold does not: None; None :op1 启动-01; None :op2 停课-01; 学校 :mod 全; 学校 :place 港; None :op3 需要-02; 需要-02; 需要-02 :polarity -; 需要-02 :ARG0 人; 人 :quant 大部分; 需要-02 :ARG2 上班-01; 上班-01 :ARG0 人; 上班-01 :aspect performance; 需要-02 :aspect state ... (18 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; 录得-01 :ARG1 雨量; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91 ... (8 more)
  you have, the gold does not: None; None :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 录得-01 :ARG1 rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 雨量; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时; 录得-01 :temporal between ... (15 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: and; and :op1 影响-01; 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; and :op2 遭遇-01; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; city-district ... (22 more)
  you have, the gold does not: None; None :op1 影响-01; None :op2 遭遇-01; station :part 出入口; station :place city; city; city :name name; 遭遇-01 :ARG1 水浸; 水浸; None :op3 困-01; 约 :op1 100; 困-01 :ARG2 内; 内; 内 :op1 station ... (6 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: None; None :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; None :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :range 以来; 创下-01 :mod 同样; 同样 ... (2 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; and :op2 加大-01; 流量 :aspect performance
  you have, the gold does not: None; None :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect performance; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :quote 表示-01; 开始-01 :aspect performance; None :op2 加大-01 ... (3 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: and; and :op1 预告-01; 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; and :op2 指-02; 指-02 :ARG1 and; and ... (31 more)
  you have, the gold does not: None; None :op1 预告-01; 预告-01 :ARG0 港府; 港府; date-entity :time h00m00; h00m00; 排洪-01 :aspect performance; date-entity :time h23m44; h23m44; None :op2 指-02; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 官员; 提早-01 :aspect performance ... (22 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 形容-01 :ARG1 雨势; city :possessor 雨势; name; 形容-01 :ARG2 遇-01; rate-entity-91 :ARG3 temporal-quantity; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91 :ARG2 have-value-91 ... (22 more)
  you have, the gold does not: None; None :op1 形容-03; 形容-03; 形容-03 :ARG0 港府; 港府; 形容-03 :ARG1 雨势; 雨势 :place city; 形容-03 :ARG2 遇-01; 遇-01 :ARG1 雨势; rate-entity-91 :ARG2 temporal-quantity; 遇-01 :aspect state; 形容-03 :aspect performance; None :op2 have-reason-91; have-reason-91 :ARG1 难-01 ... (15 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "政务司"; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; have-rel-role-91 :ARG2 同事 ... (49 more)
  you have, the gold does not: 司长 :mod 政务司; 政务司; 大-01 :ARG1 雨势; 大-01 :degree intensifier; 遇-01 :ARG1 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; 遇-01 :aspect state; and :op3 have-reason-91; have-reason-91 :ARG1 应对-01; 应对-01 :ARG0 person; person :refer-person 1st ... (11 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and; and :snt1 and; and; and :op1 宣布-01; 启动-01 :ARG1 状况; 状况; 状况 :mod 极端; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府 ... (63 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None :ARG2 呼吁-01; 情况 :mod 台风; 参考-01 :ARG2 作-02; 作-02; 作-02 :ARG0 雇主; 作-02 :ARG1 安排; 安排; 安排 :mod 弹性; 安排 :topic 工作; 工作 ... (54 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: and; and :op1 使用-01; 系统 :mod 短讯; 短讯 :mod 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; and :op2 说-01; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name; name :op1 "政务司"; have-org-role-91 :ARG3 副司长 ... (7 more)
  you have, the gold does not: None; None :op1 使用-01; monetary-quantity :quant 150000000; 使用-01 :ARG2 搭建-01; 系统 :mod 紧急; 系统 :topic 短讯; None :op2 使用-01; 使用-01 :place 中; 中; 中 :op1 暴雨; 使用-01 :aspect performance; None :op3 说-01; have-org-role-91 :ARG3 司长; 司长 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (author :full-affirmative identity-91(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)) ... (124 more)
  you have, the gold does not: (document-creation-time :overlap 遇-01(s1)); (document-creation-time :before 出现-01(s1)); (document-creation-time :before 倾泻-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :before 降-03(s2)); (document-creation-time :before 影响-01(s2)); (document-creation-time :overlap 残留-01(s2)); (document-creation-time :before 涌入-01(s2)); (重创-01(s1) :after 降-03(s2)); (author :full-affirmative 降-03(s2)); (author :full-affirmative 残留-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (降-03(s2) :after 淹没-01(s3)); (洪水(s2) :same-entity 洪水(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (document-creation-time :overlap 需要-02(s4)); (document-creation-time :overlap 关闭-01(s4)); (淹没-01(s3) :after 暂停-01(s4)); (author :full-affirmative 需要-02(s4)); (company(s2) :same-entity company(s4)) ... (130 more)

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
    :op1 (s1e1 / 称为-01 :aspect state
        :ARG1 (s1w / 内战
            :mod (s1m / country :name (s1n / name :op1 "缅甸"))
            :temporal (s1t / 至今 :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1g / and
            :op1 (s1g2 / 革命 :mod (s1g3 / 春季) :mod s1m)
            :op2 (s1g4 / 保卫战 :mod (s1g5 / 人民))))
    :op2 (s1e2 / identity-91 :aspect state
        :ARG1 s1w
        :ARG2 (s1c / 内战 :quant 1 :unit (s1u0 / 场)
            :mod (s1e3 / 持续-01 :aspect state)
            :ARG0-of (s1e4 / 伴随-01 :aspect state
                :ARG1 (s1u / 内乱 :mod (s1e5 / 长期-01 :aspect state) :mod s1m))))
    :op3 (s1e6 / 升级-01 :aspect performance
        :ARG0 s1u
        :degree intensifier
        :reason (s1a2 / and
            :op1 (s1v / 政变 :mod (军事) :temporal (s1d2 / date-entity :year 2021))
            :op2 (s1e7 / 镇压-01 :aspect performance
                :ARG1 (s1e8 / 抗议-01 :aspect performance
                    :ARG1 (s1e9 / 反-01 :aspect performance :ARG1 (s1v2 / 政变)))
                :mod (暴力)))))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2e1 / 投降-01 :aspect performance
        :ARG0 (s2s / 士兵 :quant (数千) :unit (名))
        :manner (s2e2 / 战-01 :aspect activity :polarity -)
        :temporal (截至 :op1 (s2d / date-entity :year 2024 :month 2)))
    :op2 (s2e3 / 包括-01 :aspect state
        :ARG0 s2s
        :ARG1 (s2g / 将军 :quant 6 :unit (名)
            :part-of (s2m / military :name (s2n / name :op1 "缅甸" :op2 "国防军") :mod (政权)))))

# ::snt 3
# sentence level graph:
(s3e1 / 写道-01 :aspect performance
    :ARG0 (s3o / 观察家 :quant 1 :unit (群))
    :ARG1 (s3a / and
        :op1 (s3e2 / 强大-01 :aspect state :mod (仍然) :ARG1 (s3q / 军队 :mod (缅军)))
        :op2 (s3e3 / 装备-01 :aspect state :ARG1 s3q :manner (精良))
        :op3 (s3e4 / 拥有-01 :aspect state :ARG0 s3q
            :ARG1 (s3r / and :op1 (盟友 :mod (外部)) :op2 (资源 :mod (经济))))))

# ::snt 4
# sentence level graph:
(s4e1 / 估计-01 :aspect performance
    :ARG0 (s4o / international-organization
        :name (s4n / name :op1 "联合国" :op2 "（" :op3 "UN" :op4 "）"))
    :ARG1 (s4a / and
        :op1 (s4e2 / exist-91 :aspect state
            :ARG1 (s4c / country :name (s4cn / name :op1 "缅甸"))
            :ARG2 (s4p / 人 :quant 17600000
                :ARG0-of (s4e3 / 需要-01 :aspect state
                    :ARG1 (s4e4 / 援助-01 :aspect process :mod (人道))))
            :range (s4l / 以来 :op1 (s4v / 政变 :temporal (s4d / date-entity :year 2021 :month 2))))
        :op2 (s4e5 / 流离失所-01 :aspect state
            :ARG0 (s4p2 / 人 :quant 1600000)
            :place (境内))
        :op3 (s4e6 / 摧毁-01 :aspect performance
            :ARG1 (s4b / 建筑 :quant (more-than :op1 55000) :unit (座) :mod (民用))))
    :temporal (截至 :op1 (s4d2 / date-entity :year 2023 :month 3)))

# ::snt 5
# sentence level graph:
(s5e1 / 表示-01 :aspect performance
    :ARG0 (s5o / organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "（" :op7 "UNOCHA" :op8 "）"))
    :ARG1 (s5e2 / 逃往-01 :aspect performance :mod (已)
        :ARG0 (s5p / 人 :quant (more-than :op1 40000))
        :ARG1 (s5n2 / 邻国 :example (and
            :op1 (country :name (s5n3 / name :op1 "孟加拉"))
            :op2 (country :name (s5n4 / name :op1 "印度"))
            :op3 (country :name (s5n5 / name :op1 "泰国"))
            :op4 (s5x / 等)))))

# ::snt 6
# sentence level graph:
(s6e1 / 开始-01 :aspect performance
    :ARG0 (s6o / 反对派)
    :ARG1 (s6a / and
        :op1 (s6e2 / 联合-03 :aspect performance :ARG1 s6o
            :place (周围 :op1 (government-organization :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府"))))
        :op2 (s6e3 / 发起-01 :aspect performance :ARG0 s6o
            :ARG1 (s6e4 / 进攻-01 :aspect performance :ARG0 s6o :ARG1 (s6m / 军政府))))
    :temporal (后 :op1 (s6v / 政变)))

# ::snt 7
# sentence level graph:
(s7e1 / 控制-01 :aspect performance
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (but-91 :ARG1 (s7b / 大片)
            :ARG2 (s7e2 / 稀少-01 :aspect state :ARG1 (s7p / 人口))))
    :temporal (s7d / date-entity :year 2022))

# ::snt 8
# sentence level graph:
(s8e1 / 导致-01 :aspect performance
    :ARG0 (s8e2 / 袭击-01 :aspect performance
        :ARG0 (s8m / 军政府)
        :place (and :op1 (村庄 :quant (很多)) :op2 (城镇)))
    :ARG1 (s8e3 / 驱逐-01 :aspect performance
        :ARG1 (s8p / 人 :quant (数万))))

# ::snt 9
# sentence level graph:
(s9e1 / 承认-01 :aspect performance
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9q / 之际 :op1 (s9y / 周年 :quant 2 :mod (s9z / 政变)))
    :ARG0 (s9p / individual-person :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-92 :aspect state
            :ARG2 (s9g / government-organization :name (s9gn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (主席)))
    :ARG1 (s9e2 / 失去-01 :aspect performance
        :ARG0 s9p
        :ARG1 (s9e3 / 控制-01 :aspect state :mod (稳定)
            :ARG1 (s9t / 镇区 :quant (more-than :op1 (三分之一)))))))

# ::snt 10
# sentence level graph:
(s10e1 / 指出-01 :aspect performance
    :ARG0 (s10o / 观察员 :mod (独立))
    :ARG1 (s10a / and
        :op1 (s10e2 / 高-01 :aspect state :degree intensifier
            :ARG1 (s10d / 数字 :mod (实际)))
        :op2 (have-concession-91
            :ARG1 (s10e3 / 控制-01 :aspect state
                :ARG0 (s10mm / 缅军)
                :ARG1 (s10t / 镇区 :mod (只) :quant 72 :unit (个)
                    :part-of (s10y / 镇区 :quant 330 :unit (个)))
                :mod (仍))
            :ARG2 (s10e4 / 包括-01 :aspect state
                :ARG0 s10t
                :ARG1 (s10z / 中心 :quant (所有) :mod (主要) :mod (人口)))))) 

# ::snt 11
# sentence level graph:
(have-concession-91
    :ARG1 (s11e1 / 控制-01 :aspect state
        :ARG0 (s11m / 缅军)
        :ARG1 (s11t / 领土 :quant (less-than :op1 (percentage-entity :value 40))
            :part-of (s11c / thing :refer-number singular :refer-person 3rd))
        :temporal (截至 :op1 (s11d / date-entity :year 2023 :month 10)))
    :ARG2 (s11e2 / 坚称-01 :aspect performance
        :ARG0 s11m
        :ARG1 (s11e3 / 控制-01 :aspect state
            :ARG0 s11m
            :ARG1 (s11f / 三分之二 :mod (约)
                :part-of (s11z / 乡镇 :quant 330 :unit (个) :part-of s11c)))))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12e1 / 占领-01 :aspect performance
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12s / state :name (s12sn / name :op1 "钦邦")))
        :ARG1 (s12t / 地区 :quant (很多) :part-of s12s)
        :temporal (半年 :mod (下) :part-of (s12d / date-entity :year 2023)))
    :op2 (s12e2 / exist-91 :aspect state
        :mod (仅)
        :ARG1 (and :op1 (地区 :mod (城市)) :op2 (沿线 :op1 (边境 :mod (印缅))))
        :ARG2 (s12f / 分子 :quant (少数) :mod (s12e3 / 顽固-01 :aspect state))))

# ::snt 13
# sentence level graph:
(and
    :op1 (s13e1 / 开始-01 :aspect performance
        :ARG0 (s13m / 缅军)
        :ARG1 (s13e2 / 面临-01 :aspect performance :ARG0 s13m :ARG1 (s13q / 问题 :mod (人力)))
        :temporal (s13d / date-entity :year 2023 :month 10))
    :op2 (s13e3 / 普遍-01 :aspect state :degree intensifier
        :ARG1 (s13c / 情况
            :mod (and :op1 (s13e4 / 开小差-00 :aspect performance)
                :op2 (s13e5 / 低落-01 :aspect state :ARG1 (s13z / 士气)))))
    :op3 (s13e6 / 发动-01 :aspect performance
        :ARG0 (and
            :op1 (armed-organization :name (s13n / name :op1 "人民" :op2 "防卫军" :op3 "（" :op4 "PDF" :op5 "）"))
            :op2 (league :name (s13n2 / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13e9 / identity-91 :aspect state
            :ARG1 (s13k / 攻势 :mod (叛军) :mod (大规模))
            :ARG2 (s13e / event :name (s13n3 / name :op1 "1027" :op2 "行动")))
        :place (西部 :part-of (s13g / thing :refer-number singular :refer-person 3rd))
        :mod (s13e7 / 恰逢-00 :aspect state))
    :op4 (s13e8 / 占领-01 :aspect performance
        :ARG0 s13e
        :mod (成功)
        :ARG1 (and
            :op1 (基地 :quant 80 :unit (个))
            :op2 (阵地 :quant 220 :unit (个) :mod (军政府))
            :op3 (城镇 :quant (几) :unit (个)))
        :temporal (之前 :op1 (s13t / date-entity :year 2023 :month 11 :day 28))))

# ::snt 14
# sentence level graph:
(s14e1 / 发生-01 :aspect performance
    :temporal (and :op1 (s14d / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :ARG1 (s14e2 / 反攻-01 :aspect performance :quant 1 :unit (系列)
        :ARG0-of (s14e3 / 包括-01 :aspect state
            :ARG1 (and
                :op1 (s14g / 围困-01 :aspect performance
                    :ARG1 (s14c / city :name (s14cn / name :op1 "垒固") :mod (首府) :mod (州))
                    :mod (event :name (s14n / name :op1 "1111" :op2 "行动")))
                :op2 (s14e4 / 爆发-01 :aspect performance
                    :ARG0 (s14o / 部队 :ARG0-of (s14e5 / 反-01 :aspect performance :ARG1 (军政府)))
                    :ARG1 (s14e6 / 冲突-01 :aspect performance)
                    :mod (重新)
                    :place (and
                        :op1 (state :name (s14sn / name :op1 "若开"))
                        :op2 (北部 :part-of (state :name (s14sn2 / name :op1 "钦" :op2 "邦"))))))))) 

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15e1 / 夺取-01 :aspect performance
        :ARG0 (s15w / 武装 :ARG0-of (s15e2 / 反-01 :aspect performance :ARG1 (军政府)))
        :ARG1 (s15t / human-settlement :name (s15tn / name :op1 "高林") :mod (县级)
            :part-of (s15r / local-region :name (s15rn / name :op1 "实皆") :mod (地区))
            :ARG1-of (s15e3 / 收复-01 :aspect performance :ARG0 (部队 :mod (军政府))))
        :place (下 :op1 (攻势 :source (s15en / event :name (s15enn / name :op1 "1027" :op2 "行动"))))
        :temporal (上旬 :part-of (s15d / date-entity :year 2023 :month 11)))
    :op2 (s15e4 / 占领-01 :aspect performance
        :ARG0 s15w
        :ARG1 (s15c / city :name (s15cn / name :op1 "老街") :mod (首府)
            :part-of (s15st / state :name (s15sn / name :op1 "果敢") :mod (自治区)))
        :temporal (上旬 :part-of (s15d2 / date-entity :year 2024 :month 1))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16e1 / 进行-02 :aspect activity
        :ARG1 (s16ev / event :name (s16n / name :op1 "1027" :op2 "行动"))
        :mod (继续)
        :temporal (后 :op1 (s16e2 / 停火-01 :aspect performance
            :place (北部 :part-of (state :name (s16sn / name :op1 "掸邦"))))))
    :op2 (s16e3 / 落入-01 :aspect performance
        :ARG0 (地区 :example (and :op1 (city :name (s16cn / name :op1 "谬杭")) :op2 (等)))
        :ARG1 (s16h / 手 :possessor (armed-organization :name (s16an / name :op1 "若开" :op2 "军部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1e1)
        (document-creation-time :overlap s1e2)
        (document-creation-time :overlap s1e3)
        (document-creation-time :overlap s1e4)
        (document-creation-time :overlap s1e5)
        (document-creation-time :before s1e6)
        (document-creation-time :before s1e7)
        (document-creation-time :before s1e8)
        (document-creation-time :before s1e9)
        (document-creation-time :before s1d2)
        (s1e6 :before s1e7)
        (s1e6 :before s1e8)
        (s1e6 :before s1e9)
        (document-creation-time :before s2d)
        (s2d :overlap s2e1)
        (document-creation-time :before s2e1)
        (document-creation-time :before s2e2)
        (document-creation-time :before s2e3)
        (s2e1 :before s1e6)
        (document-creation-time :before s3e1)
        (document-creation-time :overlap s3e2)
        (document-creation-time :overlap s3e3)
        (document-creation-time :overlap s3e4)
        (document-creation-time :before s4d2)
        (s4d2 :overlap s4e1)
        (document-creation-time :before s4e1)
        (document-creation-time :overlap s4e2)
        (document-creation-time :overlap s4e3)
        (document-creation-time :overlap s4e4)
        (document-creation-time :overlap s4e5)
        (document-creation-time :before s4e6)
        (document-creation-time :before s4d)
        (s2e1 :before s4e1)
        (document-creation-time :before s5e1)
        (document-creation-time :before s5e2)
        (document-creation-time :before s6e1)
        (document-creation-time :before s6e2)
        (document-creation-time :before s6e3)
        (document-creation-time :before s6e4)
        (document-creation-time :before s7d)
        (s7d :overlap s7e1)
        (document-creation-time :before s7e1)
        (document-creation-time :overlap s7e2)
        (document-creation-time :before s8e1)
        (document-creation-time :before s8e2)
        (document-creation-time :before s8e3)
        (document-creation-time :before s9d)
        (s9d :overlap s9e1)
        (document-creation-time :before s9e1)
        (document-creation-time :before s9e2)
        (document-creation-time :overlap s9e3)
        (s4e1 :before s9e1)
        (document-creation-time :before s10e1)
        (document-creation-time :overlap s10e2)
        (document-creation-time :overlap s10e3)
        (document-creation-time :overlap s10e4)
        (document-creation-time :before s11d)
        (s11d :overlap s11e1)
        (document-creation-time :before s11e1)
        (document-creation-time :before s11e2)
        (document-creation-time :overlap s11e3)
        (document-creation-time :before s12d)
        (s12d :overlap s12e1)
        (document-creation-time :before s12e1)
        (document-creation-time :overlap s12e2)
        (document-creation-time :overlap s12e3)
        (document-creation-time :before s13d)
        (s13d :overlap s13e1)
        (document-creation-time :before s13e1)
        (document-creation-time :before s13e2)
        (document-creation-time :overlap s13e3)
        (document-creation-time :before s13e4)
        (document-creation-time :overlap s13e5)
        (document-creation-time :before s13e6)
        (document-creation-time :before s13e7)
        (document-creation-time :before s13e8)
        (document-creation-time :overlap s13e9)
        (document-creation-time :before s14d)
        (document-creation-time :before s14d2)
        (s14d2 :overlap s14e1)
        (s14d :overlap s14e1)
        (document-creation-time :before s14e1)
        (document-creation-time :before s14e2)
        (document-creation-time :before s14e3)
        (document-creation-time :before s14g)
        (document-creation-time :before s14e4)
        (document-creation-time :overlap s14e5)
        (document-creation-time :before s14e6)
        (document-creation-time :before s15d)
        (document-creation-time :before s15d2)
        (s15d :overlap s15e1)
        (document-creation-time :before s15e1)
        (document-creation-time :overlap s15e2)
        (document-creation-time :before s15e3)
        (document-creation-time :before s15e4)
        (document-creation-time :before s16d)
        (s16d :overlap s16e3)
        (document-creation-time :before s16e1)
        (document-creation-time :before s16e2)
        (document-creation-time :before s16e3))
    :modal ((root :modal author)
        (author :full-affirmative s1e1)
        (author :full-affirmative s1e2)
        (author :full-affirmative s1e3)
        (author :full-affirmative s1e4)
        (author :full-affirmative s1e5)
        (author :full-affirmative s1e6)
        (author :full-affirmative s1e7)
        (author :full-affirmative s1e8)
        (author :full-affirmative s1e9)
        (author :full-affirmative s2e1)
        (author :full-negative s2e2)
        (author :full-affirmative s2e3)
        (author :full-affirmative s3e1)
        (author :full-affirmative s3e2)
        (author :full-affirmative s3e3)
        (author :full-affirmative s3e4)
        (author :full-affirmative s4e1)
        (author :full-affirmative s4e2)
        (author :full-affirmative s4e3)
        (author :full-affirmative s4e4)
        (author :full-affirmative s4e5)
        (author :full-affirmative s4e6)
        (author :full-affirmative s5e1)
        (author :full-affirmative s5e2)
        (author :full-affirmative s6e1)
        (author :full-affirmative s6e2)
        (author :full-affirmative s6e3)
        (author :full-affirmative s6e4)
        (author :full-affirmative s7e1)
        (author :full-affirmative s7e2)
        (author :full-affirmative s8e1)
        (author :full-affirmative s8e2)
        (author :full-affirmative s8e3)
        (author :full-affirmative s9e1)
        (author :full-affirmative s9e2)
        (author :full-affirmative s9e3)
        (author :full-affirmative s10e1)
        (author :full-affirmative s10e2)
        (s10o :neutral-affirmative s10e2)
        (author :full-affirmative s10e3)
        (author :full-affirmative s10e4)
        (author :full-affirmative s11e1)
        (author :full-affirmative s11e2)
        (author :full-affirmative s11e3)
        (author :full-affirmative s12e1)
        (author :full-affirmative s12e2)
        (author :full-affirmative s12e3)
        (author :full-affirmative s13e1)
        (author :full-affirmative s13e2)
        (author :full-affirmative s13e3)
        (author :full-affirmative s13e4)
        (author :full-affirmative s13e5)
        (author :full-affirmative s13e6)
        (author :full-affirmative s13e7)
        (author :full-affirmative s13e8)
        (author :full-affirmative s13e9)
        (author :full-affirmative s14e1)
        (author :full-affirmative s14e2)
        (author :full-affirmative s14e3)
        (author :full-affirmative s14g)
        (author :full-affirmative s14e4)
        (author :full-affirmative s14e5)
        (author :full-affirmative s14e6)
        (author :full-affirmative s15e1)
        (author :full-affirmative s15e2)
        (author :full-affirmative s15e3)
        (author :full-affirmative s15e4)
        (author :full-affirmative s16e1)
        (author :full-affirmative s16e2)
        (author :full-affirmative s16e3))
    :coref ((s1m :same-entity s4c)
        (s1m :same-entity s11c)
        (s1m :same-entity s13g)
        (s4o :same-entity s5o)
        (s6o :same-entity s7o)
        (s10mm :same-entity s11m)
        (s11m :same-entity s13m)
        (s6m :same-entity s8m)
        (s1v :same-event s4v)
        (s13e :same-event s15en)
        (s15en :same-event s16ev)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(and
    :op1 (s1i / identity-91
        :ARG1 (s1w / 内战
            :mod (s1c / country :name (s1n / name :op1 "缅甸"))
            :temporal (s1zt / 至今 :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1x / 内战
            :quant 1
            :unit (场)
            :ARG0-of (s1h / 持续-01 :aspect state)
            :ARG0-of (s1a / 伴随-01 :ARG1 (s1y / 内乱 :mod s1c) :aspect state))
        :aspect state)
    :op2 (s1j / 称为-01
        :ARG1 s1w
        :ARG2 (and
            :op1 (s1g1 / 革命 :mod (春季) :mod s1c)
            :op2 (s1bw / 保卫战 :mod (人民)))
        :aspect state)
    :op3 (s1g / 升级-01
        :ARG0 s1y
        :mod (大幅)
        :reason (and
            :op1 (s1po / 政变-01 :mod (军事) :temporal s1d :aspect performance)
            :op2 (s1r / 镇压-01
                :ARG1 (s1pr / 抗议-01 :ARG1 s1po :aspect performance)
                :manner (暴力)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 包括-01
    :ARG0 (s2t / 投降-01
        :ARG0 (s2s / 士兵 :quant (数千) :unit (名))
        :manner (s2z / 战-01 :polarity - :aspect performance)
        :temporal (截至 :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :ARG1 (s2g / 将军
        :quant 6
        :unit (名)
        :part-of (s2m / 国防军
            :possessor (s2r / 政权
                :mod (s2c / country :name (s2n / name :op1 "缅甸")))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3g / 观察家 :quant 1 :unit (群))
    :ARG1 (and
        :op1 (s3m / 强大-01
            :ARG0 (s3f / 军队 :possessor (s3k / 缅军))
            :mod (仍然)
            :aspect state)
        :op2 (s3e / 装备-01 :ARG1 s3f :mod (精良) :aspect state)
        :op3 (s3h / 拥有-01
            :ARG0 s3f
            :ARG1 (and
                :op1 (盟友 :mod (外部))
                :op2 (资源 :mod (经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4g / 估计-01
    :ARG0 (s4o / international-organization
        :name (s4n / name :op1 "联合国" :op2 "（" :op3 "UN" :op4 "）"))
    :ARG1 (and
        :op1 (s4x / exist-91
            :ARG1 (s4c / country :name (s4cn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 17600000
                :ARG0-of (s4nd / 需要-01 :ARG1 (援助 :mod (人道)) :aspect state))
            :range (以来 :op1 (s4po / 政变-01
                :temporal (s4d2 / date-entity :year 2021 :month 2)
                :aspect performance))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4q / 人 :quant 1600000)
            :place (内 :op1 (境))
            :aspect state)
        :op3 (s4m / 摧毁-01
            :ARG1 (建筑 :quant (超过 :op1 55000) :unit (座) :mod (民用))
            :aspect performance))
    :temporal (截至 :op1 (s4d / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 表示-01
    :ARG0 (s5o / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "（" :op7 "UNOCHA" :op8 "）"))
    :ARG1 (s5e / 逃往-01
        :ARG0 (s5p / 人 :quant (多 :op1 40000))
        :ARG1 (and
            :op1 (s5a / country :name (s5an / name :op1 "孟加拉"))
            :op2 (s5b / country :name (s5bn / name :op1 "印度"))
            :op3 (s5c / country :name (s5cn / name :op1 "泰国")))
        :mod (已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(consecutive
    :op1 (s6k / 开始-01
        :ARG1 (s6l / 联合-01
            :ARG1 (s6o / 反对派)
            :place (周围 :op1 (s6g / government-organization
                :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect performance)
        :temporal (后 :op1 (s6pz / 政变-01 :aspect performance))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6j / 进攻-01
            :ARG0 s6o
            :ARG1 (政府 :mod (军))
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7l / 领土
        :mod (大片)
        :ARG1-of (s7x / 稀少-01 :ARG0 (s7p / 人口 :possessor s7l) :aspect state))
    :temporal (到 :op1 (s7d / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8g / 政府 :mod (军))
        :place (and
            :op1 (村庄 :quant (很多))
            :op2 (城镇 :quant (很多)))
        :aspect performance)
    :ARG1 (s8e / 驱逐-01
        :ARG1 (人 :quant (数万))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (have-org-role-91
            :ARG2 (s9o / government-organization
                :name (s9on / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9r / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG0 s9p
            :ARG1 (s9t / 镇区 :quant (超过 :op1 (三分之一)))
            :mod (稳定)
            :aspect state)
        :aspect performance)
    :temporal (际 :op1 (s9d / date-entity :year 2023 :month 2))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10w / 指出-01
    :ARG0 (s10v / 观察员 :mod (独立))
    :ARG1 (and
        :op1 (s10g / 高-01
            :ARG0 (数字 :mod (实际))
            :mod (多)
            :aspect state)
        :op2 (s10k / 控制-01
            :ARG0 (s10m / 缅军)
            :ARG1 (s10d / 镇区
                :quant 72
                :unit (个)
                :part-of (s10a / 镇区 :quant 330 :unit (个)))
            :mod (仍)
            :concession (s10b / 包括-01
                :ARG0 s10a
                :ARG1 (中心 :quant (所有) :mod (人口) :mod (主要))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11m / 缅军)
        :ARG1 (s11t / 领土
            :quant (less-than :op1 (percentage-entity :value 40))
            :part-of (s11k / country :name (s11kn / name :op1 "缅甸")))
        :temporal (截至 :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect performance)
    :ARG2 (s11b / 坚称-01
        :ARG0 s11m
        :ARG1 (s11e / 控制-01
            :ARG0 s11m
            :ARG1 (s11z / 乡镇
                :quant (约 :op1 (三分之二))
                :part-of (s11y / 乡镇 :quant 330 :unit (个) :part-of s11k))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12p / 占领-01
        :ARG0 (s12a / armed-organization :name (s12an / name :op1 "钦兰" :op2 "国防军"))
        :ARG1 (s12r / 地区
            :quant (大部分)
            :part-of (s12st / state :name (s12sn / name :op1 "钦邦")))
        :temporal (下半年 :part-of (s12d / date-entity :year 2023))
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (and
            :op1 (地区 :mod (城市))
            :op2 (沿线 :op1 (边境 :mod (印缅))))
        :ARG2 (分子 :quant (少数) :mod (顽固))
        :mod (仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(and
    :op1 (s13k / 开始-01
        :ARG0 (s13m / 缅军)
        :ARG1 (s13f / 面临-01
            :ARG0 s13m
            :ARG1 (问题 :mod (人力))
            :aspect performance)
        :temporal (s13d1 / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13pu / 普遍-01
        :ARG0 (情况 :topic (and
            :op1 (s13x / 开小差-01 :aspect performance)
            :op2 (s13dl / 低落-01 :ARG0 (士气) :aspect state)))
        :degree intensifier
        :aspect state)
    :op3 (s13q / 恰逢-00
        :ARG1 (s13fa / 发动-01
            :ARG0 (and
                :op1 (armed-organization
                    :name (s13pn / name :op1 "人民" :op2 "防卫军" :op3 "（" :op4 "PDF" :op5 "）"))
                :op2 (social-group :name (s13ln / name :op1 "三兄弟" :op2 "联盟")))
            :ARG1 (s13g / 攻势 :mod (叛军) :mod (大规模))
            :place (西部 :part-of (s13c / country :name (s13cn / name :op1 "缅甸")))
            :aspect performance)
        :aspect performance)
    :op4 (s13i / identity-91
        :ARG1 s13g
        :ARG2 (s13ev / event :name (s13n / name :op1 "1027" :op2 "行动"))
        :aspect state)
    :op5 (s13o / 占领-01
        :ARG0 s13ev
        :mod (成功)
        :ARG1 (and
            :op1 (基地 :quant 80 :unit (个))
            :op2 (阵地 :quant 220 :unit (个) :mod (军政府))
            :op3 (城镇 :quant (几)))
        :temporal (之前 :op1 (s13d2 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(and
    :op1 (s14f / 发生-01
        :ARG1 (s14r / 反攻-01 :quant 1 :unit (系列) :aspect performance)
        :temporal (and
            :op1 (s14d1 / date-entity :year 2023 :month 10)
            :op2 (s14d2 / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s14b / 包括-01
        :ARG0 s14r
        :ARG1 (and
            :op1 (s14w / 围困-01
                :ARG0 (s14ev / event :name (s14n / name :op1 "1111" :op2 "行动"))
                :ARG1 (s14c / city :name (s14cn / name :op1 "垒固") :mod (首府))
                :aspect performance)
            :op2 (s14bf / 爆发-01
                :ARG0 (部队 :mod (反-01 :ARG1 (政府 :mod (军))))
                :place (and
                    :op1 (state :name (s14sa / name :op1 "若开" :op2 "邦"))
                    :op2 (北部 :part-of (state :name (s14sb / name :op1 "钦" :op2 "邦"))))
                :mod (重新)
                :ARG1 (s14cf / 冲突-01 :aspect performance)
                :aspect performance))
        :aspect state))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15d / 夺取-01
        :ARG0 (s15w / 武装 :mod (反-01 :ARG1 (政府 :mod (军))))
        :ARG1 (s15c / city
            :name (s15cn / name :op1 "高林")
            :mod (县级)
            :place (local-region :name (s15rn / name :op1 "实皆"))
            :ARG1-of (s15sf / 收复-01 :ARG0 (部队 :mod (政府 :mod (军)))))
        :temporal (上旬 :part-of (s15d1 / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s15z / 占领-01
        :ARG0 s15w
        :ARG1 (s15k / city
            :name (s15kn / name :op1 "老街")
            :mod (首府 :part-of (province :name (s15pn / name :op1 "果敢" :op2 "自治区"))))
        :temporal (上旬 :part-of (s15d2 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(and
    :op1 (s16j / 继续-01
        :ARG1 (s16a / 进行-01
            :ARG1 (s16ev / event :name (s16n / name :op1 "1027" :op2 "行动"))
            :aspect performance)
        :temporal (后 :op1 (s16t / 停火-01
            :ARG0 s16ev
            :place (北部 :part-of (state :name (s16sn / name :op1 "掸邦")))
            :aspect performance))
        :aspect performance)
    :op2 (s16l / 落入-01
        :ARG0 (地区 :example (and
            :op1 (city :name (s16cn / name :op1 "谬杭"))
            :op2 (等)))
        :ARG1 (手 :part-of (部队 :mod (军) :mod (若开)))
        :temporal (s16d1 / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1zt)
               (s1zt :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s1a)
               (document-creation-time :overlap s1h)
               (document-creation-time :before s1d)
               (s1d :overlap s1po)
               (s1g :before s1po)
               (s1g :before s1r)
               (s1r :overlap s1pr)
               (document-creation-time :before s2d)
               (s2d :overlap s2t)
               (s2t :overlap s2z)
               (document-creation-time :overlap s2b)
               (document-creation-time :before s3w)
               (s3w :overlap s3m)
               (s3w :overlap s3e)
               (s3w :overlap s3h)
               (document-creation-time :before s4d)
               (s4d :overlap s4g)
               (s4d :overlap s4m)
               (document-creation-time :before s4d2)
               (s4d2 :overlap s4po)
               (document-creation-time :overlap s4x)
               (s4x :overlap s4l)
               (s4x :overlap s4nd)
               (document-creation-time :before s5r)
               (s5r :overlap s5e)
               (document-creation-time :before s6k)
               (s6k :after s6f)
               (s6k :before s6pz)
               (s6k :overlap s6l)
               (s6f :overlap s6j)
               (document-creation-time :before s7d)
               (s7d :overlap s7c)
               (s7c :overlap s7x)
               (document-creation-time :before s8b)
               (s8b :overlap s8a)
               (s8b :overlap s8e)
               (document-creation-time :before s9d)
               (s9d :overlap s9a)
               (s9a :overlap s9l)
               (s9l :overlap s9k)
               (document-creation-time :overlap s10w)
               (s10w :overlap s10g)
               (s10w :overlap s10k)
               (s10k :overlap s10b)
               (document-creation-time :before s11d)
               (s11d :overlap s11c)
               (s11c :overlap s11b)
               (s11c :overlap s11e)
               (document-creation-time :before s12d)
               (s12d :overlap s12p)
               (s12p :overlap s12e)
               (document-creation-time :before s13d1)
               (s13d1 :overlap s13k)
               (s13k :overlap s13f)
               (s13k :overlap s13pu)
               (s13k :overlap s13q)
               (s13k :overlap s13i)
               (s13k :overlap s13dl)
               (s13k :overlap s13x)
               (s13k :overlap s13fa)
               (s13d2 :overlap s13o)
               (document-creation-time :before s14d1)
               (s14d1 :overlap s14f)
               (s14d2 :overlap s14f)
               (s14f :overlap s14r)
               (s14f :overlap s14b)
               (s14b :overlap s14w)
               (s14b :overlap s14bf)
               (s14b :overlap s14cf)
               (document-creation-time :before s15d1)
               (s15d1 :overlap s15d)
               (s15d1 :overlap s15sf)
               (document-creation-time :before s15d2)
               (s15d2 :overlap s15z)
               (document-creation-time :before s16d1)
               (s16d1 :overlap s16l)
               (s16d1 :overlap s16j)
               (s16j :overlap s16a)
               (s16j :overlap s16t))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s1a)
            (author :full-affirmative s1h)
            (author :full-affirmative s1g)
            (author :full-affirmative s1po)
            (author :full-affirmative s1r)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2b)
            (author :full-affirmative s2t)
            (author :full-negative s2z)
            (author :full-affirmative s3w)
            (author :full-affirmative s3m)
            (author :full-affirmative s3e)
            (author :full-affirmative s3h)
            (author :full-affirmative s4g)
            (author :full-affirmative s4x)
            (author :full-affirmative s4nd)
            (author :full-affirmative s4l)
            (author :full-affirmative s4m)
            (author :full-affirmative s4po)
            (author :full-affirmative s5r)
            (author :full-affirmative s5e)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6f)
            (author :full-affirmative s6j)
            (author :full-affirmative s6pz)
            (author :full-affirmative s7c)
            (author :full-affirmative s7x)
            (author :full-affirmative s8b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8e)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s10w)
            (author :neutral-affirmative s10g)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s11c)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s12p)
            (author :full-affirmative s12e)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f)
            (author :full-affirmative s13pu)
            (author :full-affirmative s13x)
            (author :full-affirmative s13dl)
            (author :full-affirmative s13q)
            (author :full-affirmative s13fa)
            (author :full-affirmative s13i)
            (author :full-affirmative s13o)
            (author :full-affirmative s14f)
            (author :full-affirmative s14r)
            (author :full-affirmative s14b)
            (author :full-affirmative s14bf)
            (author :full-affirmative s14w)
            (author :full-affirmative s14cf)
            (author :full-affirmative s15d)
            (author :full-affirmative s15sf)
            (author :full-affirmative s15z)
            (author :full-affirmative s16j)
            (author :full-affirmative s16a)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s11k)
            (s11k :same-entity s13c)
            (s1po :same-event s4po)
            (s4o :same-entity s5o)
            (s3k :same-entity s10m)
            (s10m :same-entity s11m)
            (s11m :same-entity s13m)
            (s6o :same-entity s7o)
            (s13ev :same-entity s16ev)))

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
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :mod 也; 也; war :temporal 至今-01; 至今-01 ... (42 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :mod country; and :op2 保卫战; 保卫战; 保卫战 :mod 人民 ... (37 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and :op1 士兵; 士兵 :unit 名; 名; 士兵 :quant 数千; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 政权 ... (13 more)
  you have, the gold does not: and :op1 投降-01; 投降-01; 投降-01 :aspect performance; 投降-01 :ARG0 士兵; 士兵 :quant None; None; 士兵 :unit None; None; 投降-01 :manner 战-01; 战-01; 战-01 :aspect activity; 战-01 :polarity -; 投降-01 :temporal None; None ... (12 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 观察家 :unit 群; 群; and :op1 and; 强大-01 :ARG0 军队; 军队 :part military; military; military :name name; name; name :op1 "缅军"; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state ... (16 more)
  you have, the gold does not: 观察家 :unit None; None; 强大-01 :mod None; None; 强大-01 :ARG1 军队; 军队 :mod None; None; and :op2 装备-01; 装备-01; 装备-01 :aspect state; 装备-01 :ARG1 军队; 装备-01 :manner None; None; and :op3 拥有-01 ... (12 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万 ... (21 more)
  you have, the gold does not: name :op2 "（"; name :op3 "UN"; name :op4 "）"; and :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :ARG1 country; exist-91 :ARG2 人; 人 :quant 17600000; 需要-01 :ARG0 人; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :aspect process; 援助-01 :mod None ... (20 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: 表示-01 :ARG0 international-organization; international-organization; international-organization :name name; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance; 邻国 :example and; and; and :op1 country ... (8 more)
  you have, the gold does not: 表示-01 :ARG0 organization; organization; organization :name name; 逃往-01 :mod None; None; 逃往-01 :ARG0 人; 人 :quant None; None; None :op1 40000; 邻国 :example None; None; None :op1 None; None; None :name name ... (6 more)
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization; government-organization :name name; government-organization :mod 周围; 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity ... (10 more)
  you have, the gold does not: 开始-01 :ARG0 反对派; 开始-01 :ARG1 and; and; and :op1 联合-03; 联合-03; 联合-03 :aspect performance; 联合-03 :ARG1 反对派; 联合-03 :place None; None; None :op1 None; None; None :name name; and :op2 发起-01; 进攻-01 :ARG0 反对派 ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod None; None; None :ARG1 大片; None :ARG2 稀少-01; 稀少-01 :aspect state; 稀少-01 :ARG1 人口; 控制-01 :temporal date-entity
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and; and :op1 村庄; 村庄; and :op2 城镇; 城镇; and :quant 许多; 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万 ... (1 more)
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 袭击-01 :place None; None; None :op1 None; None; None :quant None; None; None :op2 None; None; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant None; None
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 主席; 镇区 :quant 三分之一; 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 稳定 ... (6 more)
  you have, the gold does not: 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 2; 周年 :mod 政变; 政变; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :aspect state; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 None; None ... (8 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 观察员 :mod 独立; 独立; and :op1 高-02; 高-02; 高-02 :ARG1 数字; 数字 :mod 实际; 实际; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能 ... (24 more)
  you have, the gold does not: 指出-01 :aspect performance; 观察员 :mod None; None; and :op1 高-01; 高-01; 高-01 :aspect state; 高-01 :degree intensifier; 高-01 :ARG1 数字; 数字 :mod None; None; and :op2 None; None; None :ARG1 控制-01; 控制-01 :aspect state ... (18 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; percentage-entity; percentage-entity :value 40; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; 控制-01 :temporal 截至; 截至; 截至 :op1 date-entity ... (17 more)
  you have, the gold does not: None; None :ARG1 控制-01; 控制-01 :aspect state; 领土 :quant None; None; None :op1 None; None; None :value 40; thing :part 领土; thing; thing :refer-number singular; thing :refer-person 3rd; thing :part 乡镇; 控制-01 :temporal None ... (16 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: and; and :op1 占领-01; 钦邦 :possessor military; 钦邦; 占领-01 :ARG1 地区; 地区; 地区 :quant 大部分; 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 占领-01 :temporal 下半年; 下半年; 下半年 :year 2023 ... (22 more)
  you have, the gold does not: None; None :op1 占领-01; military :place state; state; state :name name; name :op1 "钦邦"; state :part s12x地区; 占领-01 :ARG1 s12x地区; s12x地区; s12x地区 :quant None; None; 占领-01 :temporal None; None; None :mod None ... (24 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and; and :op1 and; and; and :op1 面临-01; 面临-01 :ARG0 military; military; military :name name; name :op1 "缅军"; 问题 :mod 人力; 人力; 面临-01 :temporal date-entity; 面临-01 :aspect state; and :op2 普遍-01; 普遍-01 :degree 极为 ... (65 more)
  you have, the gold does not: None; None :op1 开始-01; 开始-01 :ARG0 缅军; 缅军; 面临-01 :aspect performance; 面临-01 :ARG0 缅军; 问题 :mod None; None; 开始-01 :temporal date-entity; None :op2 普遍-01; 普遍-01 :degree intensifier; 普遍-01 :ARG1 情况; 情况 :mod None; None :op1 开小差-00 ... (58 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and; and :op1 military; military; military :name name; and :op2 state; state; state :name name; name :op2 "邦"; have-example-91 :ARG1 反攻 ... (27 more)
  you have, the gold does not: 发生-01 :temporal None; None; None :op1 date-entity; date-entity :month 10; None :op2 date-entity; date-entity; date-entity :year 2023; date-entity :month 11; None :op1 围困-01; 围困-01; 围困-01 :aspect performance; 围困-01 :ARG1 city; city :mod None; None ... (34 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (30 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 反-01 :ARG0 武装; 反-01; 反-01 :aspect performance; 反-01 :ARG1 None; None; 夺取-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; human-settlement :mod None; None; local-region :part human-settlement; local-region ... (33 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 继续-01; 进行-01 :temporal 后; 后; 后 :op1 停火-01; 后 :place 掸邦; 掸邦 ... (12 more)
  you have, the gold does not: s16and; s16and :op1 进行-02; 进行-02; 进行-02 :aspect activity; 进行-02 :ARG1 event; event; event :name name; 进行-02 :mod None; None; 进行-02 :temporal None; None; None :op1 停火-01; 停火-01 :place None; None ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (author :neutral-affirmative 高-02(s10)); (author :full-affirmative 控制-02(s11)); (country(s4) :same-entity 截至(s11)); (country(s4) :same-entity 该国(s11)); (person(s11) :subset-of 自己(s11)); (document-creation-time :before 地区(s12)); (author :full-affirmative 地区(s12)); (document-creation-time :before 普遍-01(s13)); (date-entity(s13) :after 占领-01(s13)); (夺取-01(s15) :after 占领-01(s15)); (document-creation-time :before 进行-01(s16)) ... (2 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :overlap 持续-01(s1)); (document-creation-time :overlap 伴随-01(s1)); (document-creation-time :overlap 长期-01(s1)); (document-creation-time :before 升级-01(s1)); (document-creation-time :before 镇压-01(s1)); (document-creation-time :before 抗议-01(s1)); (document-creation-time :before 反-01(s1)); (document-creation-time :before date-entity(s1)); (升级-01(s1) :before 镇压-01(s1)); (升级-01(s1) :before 抗议-01(s1)); (升级-01(s1) :before 反-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 长期-01(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 抗议-01(s1)); (author :full-affirmative 反-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 投降-01(s2)); (document-creation-time :before 投降-01(s2)); (document-creation-time :before 战-01(s2)); (document-creation-time :before 包括-01(s2)); (投降-01(s2) :before 升级-01(s1)); (author :full-affirmative 投降-01(s2)); (author :full-negative 战-01(s2)); (author :full-affirmative 包括-01(s2)); (document-creation-time :overlap 装备-01(s3)); (document-creation-time :overlap 拥有-01(s3)) ... (91 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and; and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; 称为-01 :ARG2 and; and; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :mod 也 ... (46 more)
  you have, the gold does not: None; None :op1 identity-91; identity-91 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; 内战; 内战 :unit None; None; 持续-01 :aspect state; 伴随-01 :ARG0 内战; 伴随-01 :ARG1 内乱; 内乱 :mod country ... (32 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01; 不战而降-01 :ARG0 and; and; and :op1 士兵; 士兵 :unit 名; 名; 士兵 :quant 数千; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name :op2 "国防军" ... (14 more)
  you have, the gold does not: 包括-01; 包括-01 :ARG0 投降-01; 投降-01; 投降-01 :ARG0 士兵; 士兵 :quant None; None; 士兵 :unit None; None; 投降-01 :manner 战-01; 战-01; 战-01 :polarity -; 战-01 :aspect performance; 投降-01 :temporal None; None ... (11 more)
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 观察家 :unit 群; 群; 写道-01 :ARG1 and; and; and :op1 and; and; and :op1 强大-01; 军队 :part military; military; military :name name; name; name :op1 "缅军"; and :op2 精良-01; 精良-01 ... (19 more)
  you have, the gold does not: 观察家 :unit None; None; 写道-01 :ARG1 None; None; None :op1 强大-01; 军队 :possessor 缅军; 缅军; 强大-01 :mod None; None; None :op2 装备-01; 装备-01; 装备-01 :ARG1 军队; 装备-01 :mod None; None ... (14 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 估计-01 :ARG1 and; and; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 人道; and :op2 流离失所-01 ... (26 more)
  you have, the gold does not: name :op2 "（"; name :op3 "UN"; name :op4 "）"; 估计-01 :ARG1 None; None; None :op1 exist-91; exist-91; exist-91 :ARG1 country; exist-91 :ARG2 人; 人 :quant 17600000; 需要-01 :ARG0 人; 需要-01 :ARG1 None; None; None :mod None ... (27 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance; 逃往-01 :ARG1 邻国; 邻国; 邻国 :example and; and; and :op1 country; and :op2 country ... (1 more)
  you have, the gold does not: 逃往-01 :ARG0 人; 人 :quant None; None; None :op1 40000; 逃往-01 :ARG1 None; None; None :op1 country; None :op2 country; None :op3 country; 逃往-01 :mod None; None
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 周围; 联合-01 :aspect activity; consecutive :op2 发起-01; 进攻-01 :ARG1 军政府; 军政府; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; 后 ... (7 more)
  you have, the gold does not: None; None :op1 开始-01; 联合-01 :ARG1 反对派; 联合-01 :place None; None; None :op1 government-organization; 联合-01 :aspect performance; 开始-01 :temporal None; None; None :op1 政变-01; 政变-01 :aspect performance; None :op2 发起-01; 进攻-01 :ARG0 反对派; 进攻-01 :ARG1 None ... (3 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod None; None; 稀少-01 :ARG1 领土; 稀少-01 :ARG0 人口; 人口 :possessor 领土; 稀少-01 :aspect state; 控制-01 :temporal None; None; None :op1 date-entity
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :ARG0 军政府; 军政府; 袭击-01 :place and; and; and :op1 村庄; 村庄; and :op2 城镇; 城镇; and :quant 许多; 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91 ... (4 more)
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 袭击-01 :ARG0 政府; 政府; 政府 :mod None; None; 袭击-01 :place None; None; None :op1 None; None; None :quant None; None; None :op2 None; None; None :quant None ... (5 more)
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 镇区 :quant 三分之一; 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 稳定; 承认-01 :temporal date-entity ... (7 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 government-organization; government-organization; government-organization :name name; None :ARG3 主席; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 镇区 :quant None; None; None :op1 None; None; 控制-01 :mod None; None ... (4 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 观察员 :mod 独立; 独立; 指出-01 :ARG1 and; and; and :op1 高-02; 高-02; 高-02 :ARG1 数字; 数字; 数字 :mod 实际; 实际; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要 ... (27 more)
  you have, the gold does not: 观察员 :mod None; None; 指出-01 :ARG1 None; None; None :op1 高-01; 高-01; 高-01 :ARG0 None; None; None :mod None; None; 高-01 :mod None; None; 高-01 :aspect state; None :op2 控制-01 ... (18 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; percentage-entity; percentage-entity :value 40; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :temporal 截至; 截至; 截至 :op1 date-entity; have-concession-91 :ARG2 坚称-01 ... (17 more)
  you have, the gold does not: None; None :ARG1 控制-01; 领土 :quant None; None; None :op1 None; None; None :value 40; country :part 领土; country; country :name name; name; name :op1 "缅甸"; country :part 乡镇; 控制-01 :temporal None ... (19 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: and; and :op1 占领-01; 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 占领-01 :ARG1 地区; 地区; 地区 :quant 大部分; 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular ... (26 more)
  you have, the gold does not: None; None :op1 占领-01; 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 占领-01 :ARG1 s12x地区; s12x地区; s12x地区 :quant None; None; state :part s12x地区; state; state :name name; name :op1 "钦邦"; 占领-01 :temporal None ... (24 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and; and :op1 and; and; and :op1 面临-01; 面临-01 :ARG0 military; military; military :name name; name :op1 "缅军"; 面临-01 :ARG1 问题; 问题; 问题 :mod 人力; 人力; 面临-01 :temporal date-entity; 面临-01 :aspect state ... (68 more)
  you have, the gold does not: None; None :op1 开始-01; 开始-01 :ARG0 缅军; 缅军; 面临-01 :ARG0 缅军; 面临-01 :ARG1 None; None; None :mod None; None; 面临-01 :aspect performance; 开始-01 :temporal date-entity; None :op2 普遍-01; 普遍-01 :ARG0 None; None ... (62 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and; and :op1 military; military; military :name name; and :op2 state; state; state :name name; have-example-91 :ARG1 反攻; have-example-91 ... (28 more)
  you have, the gold does not: None; None :op1 发生-01; 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 1; 反攻-01 :unit None; None; 反攻-01 :aspect performance; 发生-01 :temporal None; None :op1 date-entity; date-entity :month 10; None :op2 date-entity; date-entity; date-entity :year 2023 ... (37 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: and; and :op1 夺取-01; 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆 ... (36 more)
  you have, the gold does not: None; None :op1 夺取-01; 夺取-01 :ARG0 武装; 武装; 武装 :mod None; None; None :ARG1 None; None; None :mod None; None; None :mod None; 夺取-01 :ARG1 city; city; city :name name ... (27 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01 :ARG1 war; war; war :name name; 进行-01 :aspect activity; 进行-01 :temporal 后; 后; 后 :op1 停火-01; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; 北部; consecutive :op2 落入-01 ... (11 more)
  you have, the gold does not: None; None :op1 继续-01; 进行-01 :ARG1 event; event; event :name name; 进行-01 :aspect performance; 继续-01 :temporal None; None; None :op1 停火-01; 停火-01 :ARG0 event; 停火-01 :place None; None; None :part None; None ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (author :full-affirmative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :before 指出-01(s10)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)) ... (23 more)
  you have, the gold does not: (document-creation-time :overlap 至今(s1)); (至今(s1) :overlap identity-91(s1)); (document-creation-time :overlap 称为-01(s1)); (document-creation-time :overlap 伴随-01(s1)); (document-creation-time :overlap 持续-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 政变-01(s1)); (升级-01(s1) :before 政变-01(s1)); (升级-01(s1) :before 镇压-01(s1)); (镇压-01(s1) :overlap 抗议-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 抗议-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 投降-01(s2)); (投降-01(s2) :overlap 战-01(s2)); (document-creation-time :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (author :full-affirmative 投降-01(s2)); (author :full-negative 战-01(s2)); (country(s1) :same-entity country(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 装备-01(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)) ... (91 more)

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
