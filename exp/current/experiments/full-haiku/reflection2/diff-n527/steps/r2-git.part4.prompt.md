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
- 随着 X (as X happens) → :temporal (随着 :op1 X) on the main event. A sentence opening with 例如 → (have-example-91 :ARG2 main-event) as the root, not :mod (例如).
- A number before a unit token that contains 万 / 亿 stays as written: 5.6 万元 → (monetary-quantity :quant 5.6 :unit (万元)). Multiply out only when 万 is a separate token from the unit.
- Rules, policies and general requirements (学校 不能 强迫 学生…, 不 强制 校服, 神父 可以 被 允许 祝福…, 重视 安全): the regulated events get :aspect habitual, not performance or state. The single act of announcing or issuing them (表示, 发出, 宣布) stays performance.
- 水浸 → (浸-01 :ARG2 (水) :aspect process), in every occurrence. Never a 水浸 noun.
- When a generic head token follows a proper name and the two together name the thing, the head is part of the name: 黄大仙 站 → (station "黄大仙" "站"); 黄大仙 中心 → (building "黄大仙" "中心"); 缅甸 内战 → (war "缅甸" "内战"). Named military operations such as 1027 行动 → war.
- 受 X 影响 ， … / 受 X 影响 而 … / 因 X 而 升级 → :cause (影响-01 :ARG0 X) on the main event (or have-cause-91). Never have-reason-91 for weather or other physical causes.
- N 年 一 遇 → (遇-01 :aspect habitual :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant N :unit (年)))). Frequency expressions make the event habitual, not state.
- Office titles after an organization: 政务司 司长 X → (individual-person X :ARG1-of (have-org-role-91 :ARG2 (government-organization "政务司") :ARG3 (司长))). Never (司长 :mod 政务司), and never have-org-role-92.
- Write the variable the moment you open a parenthesis: type `(s4x / ` before the concept, every time. In docs 8 and 9, run 2 still opened a bare `(and`, `(consecutive`, `(have-concession-91` or `(but-91` root in almost every sentence, and run 1 wrote bare `:mod (普遍)`, `(直至`, `(内`, `:temporal (截至`, `:unit (名)`. Each of these lost the node and every triple under it. When the graph is finished, scan it once for any `(` not followed by `s<number>`.

## Edits so far (most recent last)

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
- applied modify: Gold doc 8 used :contained for date-anchored events throughout; the guidelines define it this way
- applied modify: Gold doc 8 used present-reference six times for generic facts
- applied add: Gold split 水浸 three times in doc 8; both runs kept it whole
- applied add: Both runs dropped 站/中心/内战 from names and wrote :mod instead
- applied add: Both runs wrote have-reason-91 for 受…影响 in doc 8; gold used :cause
- applied add: Gold used habitual for 五百年一遇 three times; runs wrote state
- applied add: Run 2 used :mod and run 1 of doc 9 used -92; gold uses -91 with ARG2 the organization
- applied modify: Run 2 wrote 很多 for 多 and run 1 wrote 很多 for 许多 again
- applied add: Bare nodes remained the largest loss in both runs of both documents

The practice material is given to you in 11 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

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
(s1i / identity-91
    :ARG1 (s1a / 案
        :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (晚))
        :topic (s1x / 遇袭-00
            :ARG1 (s1c / 车队
                :possessor (s1o / organization :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                :place (s1g / local-region :name (s1n2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance))
    :ARG2 (s1e / 事件
        :quant 3
        :unit (次)
        :mod (空袭)
        :instrument (无人机)
        :ARG1-of (s1j / 进行-01
            :ARG0 (s1m / military :possessor (s1y / country :name (s1n3 / name :op1 "以色列")))
            :mod (连续)
            :aspect performance)
        :temporal (s1q / 提供-01
            :ARG0 s1c
            :ARG1 (s1f / 援助-01 :ARG1 (粮食 :mod (人道)) :aspect activity)
            :place (s1z / city :name (s1n4 / name :op1 "代尔拜莱赫"))
            :aspect activity)))

# ::snt 2
# sentence level graph:
(s2c / 致使-01
    :ARG0 (s2a / 袭击-01
        :mod (s2t / thing :refer-number singular :refer-person 3rd)
        :aspect performance)
    :ARG1 (s2w / 工作者
        :quant 7
        :unit (名)
        :mod (人道)
        :part-of (s2cc / 车队))
    :ARG2 (s2d / 身亡-01
        :ARG0 s2w
        :mod (全员)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(and
    :op1 (宣布-01
        :ARG0 (s3o / organization :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (暂停-01
            :ARG0 s3o
            :ARG1 (s3x / 行动
                :mod (人道)
                :ARG1-of (s3f / 援助-01 :ARG0 s3o :aspect activity)
                :place (s3g / local-region :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :aspect performance)
    :op2 (指出-01
        :ARG0 s3o
        :ARG1 (饶恕-01
            :ARG1 (and
                :op1 (作为-02 :ARG0 (粮食) :ARG1 (武器 :mod (战争)) :aspect performance)
                :op2 (进行-01
                    :ARG1 (袭击-01
                        :ARG1 (者 :ARG0-of (援助-01 :mod (人道)))
                        :aspect performance)
                    :aspect performance))
            :polarity -
            :aspect state)
        :aspect performance)
    :op3 (表示-01
        :ARG0 (s3l / 领袖 :mod (各国) :mod (世界))
        :ARG1 (and
            :op1 (震惊-01 :ARG1 s3l :aspect performance)
            :op2 (谴责-01 :ARG0 s3l :ARG1 (s3e / 事件 :mod (空袭)) :aspect performance))
        :aspect performance)
    :temporal (后 :op1 (发生-01 :ARG0 s3e :aspect performance)))

# ::snt 4
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (承认-01
            :ARG0 (s4y / country :name (s4n / name :op1 "以色列"))
            :ARG1 (责任)
            :aspect performance)
        :op2 (道歉-01 :ARG0 s4y :aspect performance))
    :ARG2 (坚持-01
        :ARG0 s4y
        :ARG1 (identity-91
            :ARG1 (s4a / 空袭 :mod (这次))
            :ARG2 (意外 :mod (不幸)
                :ARG1-of (导致-01
                    :ARG0 (以为-01
                        :ARG0 s4y
                        :mod (误)
                        :ARG1 (混入-01
                            :ARG0 (成员 :mod (武装)
                                :part-of (armed-organization :name (s4n2 / name :op1 "哈马斯")))
                            :ARG1 (中 :op1 (车队)))
                        :aspect performance)
                    :aspect performance)))
        :aspect performance))

# ::snt 5
# sentence level graph:
(consecutive
    :op1 (发动-01
        :ARG0 (s5h / armed-organization :name (s5n / name :op1 "哈马斯"))
        :ARG1 (行动 :mod (阿克萨) :mod (洪水))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (and
        :op1 (反击-01
            :ARG0 (s5g / country :name (s5n2 / name :op1 "以色列"))
            :ARG1 s5h?)
        :op2 (宣战-01 :ARG0 s5g :ARG1 s5h :aspect performance)
        :op3 (爆发-01
            :ARG1 (战争 :ARG1 (and :op1 s5g :op2 s5h))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(have-reason-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6g / local-region :name (s6n / name :op1 "加沙" :op2 "地带"))
        :ARG1 (饥荒 :mod (人为) :mod (大))
        :temporal (后)
        :aspect activity)
    :ARG2 (s6c / 进行-01
        :ARG0 (s6i / country :name (s6n2 / name :op1 "以色列"))
        :ARG1 (s6f / 封锁-01 :ARG0 s6i :ARG1 s6g :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(身亡-01
    :ARG0 (s7w / 人员
        :quant 173
        :unit (名)
        :mod (工作)
        :part-of (s7o / international-organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG0-of (提供-01
                :ARG1 (援助 :mod (人道主义))
                :ARG2 (平民 :place (local-region :name (s7n2 / name :op1 "加沙" :op2 "地带")))
                :aspect performance)))
    :temporal (至 :op1 (date-entity :year 2024 :month 4 :day 2))
    :place (中 :op1 (行动))
    :aspect performance)

# ::snt 8
# sentence level graph:
(and
    :op1 (通过-01
        :ARG0 (法官 :part-of (s8o / international-organization :name (s8n / name :op1 "联合国" :op2 "国际法院"))
            :ARG0-of (参与-01
                :ARG1 (审理-01
                    :ARG1 (诉-01
                        :ARG0 (s8c / country :name (s8n2 / name :op1 "南非"))
                        :ARG1 (以色列 :ARG0-of (犯-01 :ARG1 (罪 :mod (种族灭绝)))))
                    :aspect performance)
                :aspect performance))
        :ARG1 (裁决 :mod (临时))
        :temporal (前 :op1 (事发-00 :ARG1 (temporal-quantity :quant 3 :unit (天))))
        :aspect performance)
    :op2 (要求-02
        :ARG0 s8o
        :ARG1 (s8i / country :name (s8n3 / name :op1 "以色列"))
        :ARG2 (保证-01
            :ARG0 s8i
            :ARG1 (能够-00 :ARG1 (进入-01 :ARG0 (物资 :mod (救援)) :ARG1 (s8g / local-region :name (s8n4 / name :op1 "加沙")) :manner (阻碍-01 :polarity - :ARG1 (任何 :mod (不受)))))
            :aspect performance)
        :aspect performance)
    :op3 (保证-01
        :ARG0 s8i
        :ARG1 (供应-01 :ARG1 (水电) :ARG2 s8g :mod (基本) :mod (生活 :ARG1-of (需要-01)))
        :aspect performance)
    :op4 (展开-01 :ARG0 s8i :ARG1 (救援 :mod (人道主义)) :aspect performance))

# ::snt 9
# sentence level graph:
(写-01
    :ARG0 (裁决 :mod (临时))
    :ARG1 (but-91
        :ARG1 (identity-91
            :polarity -
            :ARG1 (s9g / local-region :name (s9n / name :op1 "加沙"))
            :ARG2 (危机 :ARG1-of (面临-01 :ARG0 s9g :ARG1 (饥荒 :mod (大)) :aspect activity)))
        :ARG2 (发生-01 :ARG1 (饥荒 :mod (大)) :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(报告-01
    :ARG0 (观察员 :part-of (international-organization :name (s10n / name :op1 "联合国")))
    :ARG1 (and
        :op1 (死亡-01
            :ARG1 (s10p / 人 :quant 31)
            :reason (or :op1 (不良-01 :ARG1 (营养)) :op2 (脱水-01 :ARG0 s10p :aspect performance))
            :place (local-region :name (s10g / name :op1 "加沙"))
            :aspect performance)
        :op2 (identity-91 :ARG1 (人 :quant 27 :part-of s10p) :ARG2 (儿童)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(identity-91
    :ARG1 (s11o / organization :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11g / 组织
        :mod (人道主义)
        :ARG1-of (创办-01
            :ARG0 (s11p / individual-person
                :name (s11n2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                :mod (著名))
            :aspect performance)
        :ARG0-of (致力于-01
            :ARG1 (提供-01
                :ARG0 s11g
                :ARG1 (援助 :mod (食品))
                :ARG2 (and
                    :op1 (灾民 :ARG1-of (影响-01 :ARG0 (or :op1 (灾害 :mod (自然)) :op2 (冲突 :mod (武装)))))
                    :op2 (难民))
                :place (各地 :mod (世界))
                :aspect activity)
            :aspect activity)))

# ::snt 12
# sentence level graph:
(consecutive
    :op1 (开火-01
        :ARG0 (狙击手 :part-of (s12m / military :possessor (s12c / country :name (s12n / name :op1 "以色列"))))
        :ARG1 (汽车 :possessor (s12o / organization :name (s12n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (曾)
        :temporal (前 :op1 (temporal-quantity :quant 2 :unit (天)))
        :aspect performance)
    :op2 (and
        :op1 (投诉-01 :ARG0 s12o :ARG2 s12c :mod (立刻) :aspect performance)
        :op2 (要求-02
            :ARG0 s12o
            :ARG2 (保障-01
                :ARG0 s12o
                :ARG1 (安全 :possessor (工作 :mod (人道)) :ARG1-of? (人员)))
            :aspect performance)))

# ::snt 13
# sentence level graph:
(卸下-01
    :ARG0 (s13o / organization :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (粮食
        :quant (约 :op1 100)
        :unit (公吨)
        :purpose (救援-01 :ARG1 (粮食 :mod (人道))))
    :source (货船
        :place (港口 :mod (北部) :part-of (local-region :name (s13n2 / name :op1 "加沙" :op2 "地带"))))
    :temporal (前 :op1 (发生-01 :ARG0 (s13a / 空袭) :aspect performance) :quant (temporal-quantity :quant 1 :unit (小时)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(前往-01
    :ARG0 (货车 :ARG0-of (运送-01 :ARG1 (物资 :mod (救援)))
        :part-of (s14o / organization :name (s14n / name :op1 "该" :op2 "组织")))
    :ARG1 (仓库 :place (s14c / city :name (s14n2 / name :op1 "代尔拜莱赫"))
        :purpose (存放-01 :ARG1 (粮食 :mod (救援))))
    :manner (下 :op1 (护送-01
        :ARG0 (车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))
        :ARG1 s14w)
    :temporal (后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(consecutive
    :op1 (命中-01
        :ARG0 (无人机 :possessor (s15m / military :possessor (s15c / country :name (s15n / name :op1 "以色列"))))
        :ARG1 (汽车 :ord (ordinal-entity :value 1) :mod (第一) :mod (首先))
        :instrument (导弹 :mod (精确) :mod (制导) :mod (小型))
        :temporal (后 :op1 (离开-01 :ARG0 (车队) :ARG1 (仓库)) :op2 (卸下-01 :ARG0 (车队) :ARG1 (粮食)))
        :aspect performance)
    :op2 (and
        :op1 (移动-01
            :ARG0 (人员 :ARG0-of (存活-01))
            :goal (车 :ord (ordinal-entity :value 2))
            :aspect performance)
        :op2 (逃跑-01 :ARG0 (人员 :ARG0-of (存活-01)) :aspect performance)
        :op3 (呼救-01 :ARG0 (人员 :ARG0-of (存活-01)) :ARG1 (上级) :instrument (无线电) :aspect performance)))

# ::snt 16
# sentence level graph:
(and
    :op1 (命中-01
        :ARG0 (导弹)
        :ARG1 (车 :ord (ordinal-entity :value 2))
        :mod (也)
        :temporal (后 :op1 (行驶-01 :ARG0 (车 :ord (ordinal-entity :value 2)) :duration (temporal-quantity :quant (数十) :unit (秒钟)) :aspect activity))
        :aspect performance)
    :op2 (have-mod-91
        :ARG1 (位置 :ARG1-of (击毁-01 :ARG0 (无 :op1 (汽车 :ord (ordinal-entity :value 1))) :aspect performance))
        :ARG2 (distance-quantity :quant (约 :op1 900) :unit (米))))

# ::snt 17
# sentence level graph:
(consecutive
    :op1 (but-91
        :ARG1 (and
            :op1 (移动-01
                :ARG0 (幸存者)
                :goal (车 :ord (ordinal-entity :value 3))
                :aspect performance)
            :op2 (逃命-01 :ARG0 (幸存者) :aspect performance))
        :ARG2 (遭到-01
            :ARG0 (幸存者)
            :ARG1 (袭击-01
                :ARG0 (无人机)
                :ARG1 (车 :ord (ordinal-entity :value 3))
                :ord (ordinal-entity :value 3)
                :aspect performance)
            :temporal (后 :op1 (驶离-01
                :ARG0 (幸存者)
                :ARG1 (车 :ord (ordinal-entity :value 2))
                :ARG2 (地点 :ARG1-of (袭击-01 :aspect performance))
                :extent (distance-quantity :quant 1.6 :unit (公里))
                :aspect performance))
            :aspect performance))
    :op2 (身亡-01
        :ARG0 (工作者 :quant 7 :unit (名) :mod (人道) :mod (全员)
            :part-of (s17c / 车队))
        :aspect performance))

# ::snt 18
# sentence level graph:
(and
    :op1 (have-mod-91
        :ARG1 (距离 :mod (整个) :ARG1-of (追杀-01 :ARG0 (人) :aspect activity))
        :ARG2 (distance-quantity :quant 2.43 :unit (公里)))
    :op2 (命中-01
        :ARG0 (无人机)
        :ARG1 (车 :mod (每) :quant (一) :unit (辆))
        :manner (精确)
        :place (过程 :op1? )
        :aspect performance)
    :op3 (命中-01
        :ARG0 (无人机)
        :ARG1 (车 :ord (ordinal-entity :value 2))
        :mod (更)
        :mod (直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(and
    :op1 (称-02
        :ARG0 (s19p / 人 :ARG0? )
        :ARG1 (发现-01
            :ARG0 (人 :part-of (s19m / military :possessor (s19c / country :name (s19n / name :op1 "以色列"))))
            :ARG1 (武装人员 :quant 1 :unit (名) :ARG1-of (持有-01 :ARG1 (枪械)) :location? )
            :aspect performance)
        :aspect performance)
    :op2 (停留-01 :ARG0 (人员) :place (仓库) :aspect state)
    :op3 (离开-01 :ARG0 (车队 :part-of (s19o / organization :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))) :ARG1 (仓库) :manner (路线 :ARG1-of (批准-01 :ARG0 s19m)) :aspect performance)
    :op4 (下达-01
        :ARG0 (部门 :mod (为了确保交通路线安全))
        :ARG1 (攻击-01 :ARG0 (人 :ARG0-of (操作-01)) :ARG1 (车队 :part-of s19o) :aspect performance)
        :aspect performance))

# ::snt 20
# sentence level graph:
(and
    :op1 (指出-01
        :ARG0 (s20o / organization :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (袭击-01
            :ARG0 (s20m / military :possessor (s20c / country :name (s20n2 / name :op1 "以色列")))
            :ARG1 (车队)
            :location (去 :op1 (地带 :mod (冲突)))
            :concession (印-01 :ARG1 (标志 :possessor (s20g / organization :name (s20n3 / name :op1 "团体"))) :mod (清楚))
            :aspect performance)
        :aspect performance))

# ::snt 21
# sentence level graph:
(and
    :op1 (报道-01
        :ARG0 (s21r / organization :name (s21n / name :op1 "啤令猫"))
        :ARG1 (具有-01
            :ARG0 (空袭 :mod (这次))
            :ARG1 (特征 :mod (精准) :possessor (s21c / country :name (s21n2 / name :op1 "以色列")))
            :aspect state)
        :aspect performance)
    :op2 (identity-91 :ARG1 (坐标 :ord (ordinal-entity :value 1) :ARG1-of (空袭 :aspect performance))
        :ARG2 (coordinate-entity :value "北纬 31.4118 ° 东经 34.3231 °"))
    :op3 (identity-91 :ARG1 (坐标 :ord (ordinal-entity :value 2))
        :ARG2 (coordinate-entity :value "北纬 31.4168 ° 东经 34.3290 °"))
    :op4 (identity-91 :ARG1 (坐标 :ord (ordinal-entity :value 3))
        :ARG2 (coordinate-entity :value "北纬 31.4005 ° 东经 34.3115 °")))

# ::snt 22
# sentence level graph:
(and
    :op1 (相隔-01
        :ARG0 (空袭 :ord (ordinal-entity :value 2))
        :ARG1 (distance-quantity :quant 800 :unit (米))
        :place (位置 :ARG1-of (发生-01 :ARG1 (空袭 :ord (ordinal-entity :value 2))))
        :aspect state)
    :op2 (相隔-01
        :ARG0 (空袭 :ord (ordinal-entity :value 3))
        :ARG1 (distance-quantity :quant 1.6 :unit (公里))
        :place (位置 :ord (ordinal-entity :value 2))
        :aspect state))

# ::snt 23
# sentence level graph:
(but-91
    :ARG1 (获-01
        :ARG0 (s23c / country :name (s23n / name :op1 "以色列"))
        :ARG1 (指定-01
            :ARG1 (road :mod (人道主义) :mod (援助) :ARG1-of (可用-00))
            :ARG2 (road :mod (人道主义) :mod (援助) :ARG1-of (可用-00))
            :aspect performance)
        :aspect performance)
    :ARG2 (在 :op1 (公路 :mod (这条)) :place (旁边 :op1 (公路 :mod (这条)))))

# ::snt 24
# sentence level graph:
(consecutive
    :op1 (移送-01
        :ARG0 (s24c / organization :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (人道 :quant 7 :unit (名) :part-of (s24o / organization :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :ARG2 (医院 :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨")
            :place (city :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫")))
        :aspect performance)
    :op2 (抢救-01 :ARG1 (人道 :quant 7 :unit (名)) :aspect performance)
    :op3 (不治-01 :ARG0 (人道 :quant 7 :unit (名)) :mod (最终) :mod (全员) :aspect performance))

# ::snt 25
# sentence level graph:
(运-01
    :ARG1 (遗体)
    :ARG2 (医院 :place (local-region :name (s25n / name :op1 "加沙" :op2 "南部")))
    :aspect performance)

# ::snt 26
# sentence level graph:
(and
    :op1 (运回-01
        :ARG1 (遗体 :quant 6 :unit (名) :mod (外籍) :mod (工作 :mod (人员)))
        :ARG2 (s26c / country :name (s26n / name :op1 "原居国"))
        :path (埃及)
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (葬-00
        :ARG1 (雇员 :mod (巴勒斯坦))
        :place (local-region :name (s26n2 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(and
    :op1 (identity-91 :ARG1 (遇难者 :quant 1 :unit (人)) :ARG2 (人 :mod (巴勒斯坦) :ARG1-of (居-01 :place (local-region :name (s27n / name :op1 "加沙" :op2 "南部")))))
    :op2 (identity-91 :ARG1 (遇难者 :quant 1 :unit (人)) :ARG2 (人 :source (country :name (s27n2 / name :op1 "波兰"))))
    :op3 (identity-91 :ARG1 (遇难者 :quant 1 :unit (人)) :ARG2 (人 :source (country :name (s27n3 / name :op1 "澳大利亚"))))
    :op4 (have-rel-role-91 :ARG1 (遇难者 :quant 1 :unit (人)) :ARG2 (国籍 :mod (双重) :ARG1-of (have-91 :ARG2 (country :name (s27n4 / name :op1 "美国")) :ARG3 (country :name (s27n5 / name :op1 "加拿大")))))
    :op5 (identity-91 :ARG1 (遇难者 :quant 3 :unit (人)) :ARG2 (人 :source (country :name (s27n6 / name :op1 "英国"))))
    :op6 (服役-01 :ARG0 (英国人 :part-of (遇难者 :quant 2) :mod (道工作者)) :place (s27m / military :name (name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队")) :temporal (曾) :aspect performance))

# ::snt 28
# sentence level graph:
(and
    :op1 (要求-02
        :ARG0 (家属 :part-of (人道 :ARG0? ) :source (country :name (s28n / name :op1 "澳大利亚")))
        :ARG1 (调查-01 :ARG1 (事件) :ARG2 (涉及-01 :ARG0 事件 :ARG1 (罪行 :mod (战争))) :aspect performance)
        :aspect performance)
    :op2 (拒绝-01
        :ARG0 (家属 :source (country :name (s28n2 / name :op1 "美国"))
            :mod (美加) :part-of (人道 工作者))
        :ARG1 (接受-01
            :ARG0 家属
            :ARG1 (道歉-01 :ARG0 (country :name (s28n3 / name :op1 "以色列")))
            :aspect performance)
        :aspect performance)
    :op3 (要求-02
        :ARG0 家属
        :ARG1 (展开-01 :ARG0 家属 :ARG1 (调查-01 :mod (独立)) :aspect performance)
        :ARG2 (停止-01 :ARG0 (country :name (s28n4 / name :op1 "美国")) :ARG1 (提供-01 :ARG1 (武器)) :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(but-91
    :ARG1 (计划-01
        :ARG0 (s29o / organization :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (协调-01
            :ARG0 s29o
            :ARG1 (供应-01 :ARG1 (粮食 :quant 340 :unit (公吨)) :ARG2 (平民 :place (local-region :name (s29n2 / name :op1 "加沙"))))
            :aspect performance)
        :aspect performance)
    :ARG2 (and
        :op1 (宣布-01 :ARG0 s29o :ARG1 (暂停-01 :ARG0 s29o :ARG1 (行动 :mod (人道主义) :place (local-region :name (s29n3 / name :op1 "加沙"))) :aspect performance) :aspect performance)
        :op2 (折返-01
            :ARG0 (船队 :ord (ordinal-entity :value 2) :ARG0-of (运送-01 :ARG1 (粮食 :mod (救援))))
            :ARG1 (country :name (s29n4 / name :op1 "塞浦路斯"))
            :temporal (date-entity :month 4 :day 3)
            :aspect performance)
        :op3 (identity-91
            :ARG1 (粮食 :quant (约 :op1 240) :unit (公吨) :ARG1-of (运载-01 :ARG0 (船队)))
            :ARG2 (批 :ord (ordinal-entity :value 2) :part-of (粮食 :mod (援助)))
            :aspect state)
        :op4 (identity-91
            :ARG1 (粮食 :quant 100 :unit (公吨))
            :ARG2 (批 :ord (ordinal-entity :value 1) :ARG1-of (卸下-01 :ARG0 s29o :place (港口 :mod (北部)) :temporal (前 :op1 (发生-01 :ARG0 (空袭)))) )
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (document-creation-time :before s1d)
               (s1d :overlap s1x)
               (document-creation-time :before s1x)
               (document-creation-time :before s1j)
               (document-creation-time :before s1q)
               (document-creation-time :before s1f)
               (document-creation-time :before s2c)
               (document-creation-time :before s2a)
               (document-creation-time :before s2d)
               (document-creation-time :before s3d)
               (document-creation-time :before s3f)
               (document-creation-time :before s4y)
               (document-creation-time :before s5h)
               (document-creation-time :before s6m)
               (document-creation-time :before s7w)
               (document-creation-time :before s8o)
               (document-creation-time :before s9g)
               (document-creation-time :before s10p)
               (document-creation-time :before s11g)
               (document-creation-time :before s12o)
               (document-creation-time :before s13o)
               (document-creation-time :before s14w)
               (document-creation-time :before s15m)
               (document-creation-time :before s16)
               (document-creation-time :before s17c)
               (document-creation-time :before s18)
               (document-creation-time :before s19p)
               (document-creation-time :before s20o)
               (document-creation-time :before s21r)
               (document-creation-time :before s22)
               (document-creation-time :before s23c)
               (document-creation-time :before s24c)
               (document-creation-time :before s25)
               (document-creation-time :before s26c)
               (document-creation-time :before s27)
               (document-creation-time :before s28)
               (document-creation-time :before s29o))
    :modal ((root :modal author)
            (author :full-affirmative s1x)
            (author :full-affirmative s1j)
            (author :full-affirmative s1q)
            (author :full-affirmative s1f)
            (author :full-affirmative s2c)
            (author :full-affirmative s2a)
            (author :full-affirmative s2d)
            (author :full-affirmative s3d)
            (author :full-affirmative s3f)
            (author :full-affirmative s4y)
            (author :full-affirmative s5h)
            (author :full-affirmative s6m)
            (author :full-affirmative s7w)
            (author :full-affirmative s8o)
            (author :full-affirmative s9g)
            (author :full-affirmative s10p)
            (author :full-affirmative s11g)
            (author :full-affirmative s12o)
            (author :full-affirmative s13o)
            (author :full-affirmative s14w)
            (author :full-affirmative s15m)
            (author :full-affirmative s16)
            (author :full-affirmative s17c)
            (author :full-affirmative s18)
            (author :full-affirmative s19p)
            (author :full-affirmative s20o)
            (author :full-affirmative s21r)
            (author :full-affirmative s22)
            (author :full-affirmative s23c)
            (author :full-affirmative s24c)
            (author :full-affirmative s25)
            (author :full-affirmative s26c)
            (author :full-affirmative s27)
            (author :full-affirmative s28)
            (author :full-affirmative s29o))
    :coref ((s1o :same-entity s3o)
            (s1o :same-entity s11o)
            (s1o :same-entity s12o)
            (s1o :same-entity s29o)
            (s1c :same-entity s2cc)
            (s1x :same-event s2a)
            (s1e :same-event s3e)
            (s1g :same-entity s3g)
            (s1m :same-entity s12m)
            (s1y :same-entity s4y)
            (s2w :same-entity s17c)
            (s6g :same-entity s7n2)
            (s8g :same-entity s29n2)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(and :op1 (s1i / identity-91
        :ARG1 (s1d / 案
            :topic (s1a / 袭击-01
                :ARG1 (s1c / 车队
                    :possessor (s1o / organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :location (s1g / local-region
                    :name (s1gn / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1e / 事件
            :quant 3
            :unit (次)
            :mod (s1f / 袭击-01
                :ARG1 s1c
                :instrument (无人机)
                :aspect performance))
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1c
        :ARG1 (s1h / 援助
            :mod (s1k / 粮食
                :mod (人道)))
        :location (s1m / city
            :name (s1mn / name :op1 "代尔拜莱赫"))
        :temporal (s1w / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2d / 导致-01
    :ARG0 (s2a / 袭击-01
        :ARG1 (s2c / 车队)
        :mod (s2t / 这场)
        :aspect performance)
    :ARG1 (s2e / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (名)
            :mod (人道)
            :mod (全员)
            :part-of s2c)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(and :op1 (s3x / 宣布-01
        :ARG0 (s3o / organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3h / 行动
                :possessor s3o
                :mod (s3j / 援助-01
                    :mod (人道))
                :location (s3g / local-region
                    :name (s3gn / name :op1 "加沙")))
            :aspect performance)
        :temporal (后
            :op1 (s3e / 发生-01
                :ARG1 (s3ev / 事件))
            )
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3o
        :ARG1 (s3bh / 饶恕-01
            :ARG1 (s3b / 行为)
            :polarity -
            :aspect state)
        :aspect performance)
    :op3 (s3r / 表示-01
        :ARG0 (s3l / 领袖
            :mod (世界))
        :ARG1 (s3z / 震惊-01
            :ARG1 s3l
            :aspect state)
        :aspect performance))

# ::snt 4
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s4a / 承认-01
            :ARG0 (s4i / country
                :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 s4i
        :ARG1 (s4e / 袭击-01
            :ARG1 (s4c / 车队)
            :mod (s4g / 意外
                :mod (不幸))
            :reason (s4y / 误以为-01
                :ARG0 s4i
                :ARG1 (s4m / 混入-01
                    :ARG0 (s4w / 成员
                        :mod (武装)
                        :mod (哈马斯))
                    :ARG1 s4c
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 5
# sentence level graph:
(consecutive :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5a / 行动-01
            :mod (s5b / 洪水-00
                :mod (阿克萨))
            :aspect performance)
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (and :op1 (s5c / 反击-01
            :ARG0 (s5i / country
                :name (s5in / name :op1 "以色列"))
            :aspect performance)
        :op2 (s5g / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5x / 爆发-01
        :ARG1 (s5w / 战争
            :ARG1 s5i
            :ARG2 s5h)
        :aspect performance))

# ::snt 6
# sentence level graph:
(have-reason-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6l / local-region
            :name (s6ln / name :op1 "加沙"))
        :ARG1 (s6f / 饥荒
            :mod (人为)
            :mod (大))
        :temporal (此后)
        :aspect activity)
    :ARG2 (s6b / 封锁-01
        :ARG0 (s6c / country
            :name (s6cn / name :op1 "以色列"))
        :ARG1 s6l
        :aspect performance))

# ::snt 7
# sentence level graph:
(身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (名)
        :mod (工作)
        :part-of (s7o / international-organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处"))
        :ARG1-of (s7e / 简称-01
            :ARG1 s7o
            :ARG2 (s7u / umr-unknown
                :name (s7un / name :op1 "UNRWA"))))
    :ARG1 (s7b / 行动)
    :temporal (至
        :op1 (date-entity :year 2024 :month 4 :day 2))
    :polarity +
    :aspect performance)

# ::snt 8
# sentence level graph:
(通过-01
    :ARG0 (s8j / 法官
        :mod (国际法院)
        :mod (联合国)
        :ARG0-of (审理-01
            :ARG1 (s8k / 案
                :mod (南非)
                :topic (s8l / 犯下-01
                    :ARG0 (s8q / country
                        :name (s8qn / name :op1 "以色列"))
                    :ARG1 (s8r / 罪
                        :mod (种族灭绝))
                    :aspect performance)))
        :mod (一致)
        :aspect performance)
    :ARG1 (s8t / 裁决
        :mod (临时)
        :topic (s8u / 要求-02
            :ARG0 s8t
            :ARG1 s8q
            :ARG2 (s8v / 保证-01
                :ARG0 s8q
                :ARG1 (s8w / 进入-01
                    :ARG0 (s8x / 物资
                        :mod (救援)
                        :ARG1-of (能够-01
                            :ARG2 (s8y / 进入-01 :ARG0 s8x :ARG1 (s8z / local-region :name (s8zn / name :op1 "加沙")) :manner (不受 :mod (任何)) :polarity +)))
                    :ARG1 (s8z2 / 阻碍 :mod (任何) :polarity -))
                :aspect state)
            :aspect performance))
    :temporal (前
        :op1 (s8e / 事发-01
            :aspect performance)
        :quant 3)
    :aspect performance)

# ::snt 9
# sentence level graph:
(写道-01
    :ARG0 (s9t / 裁决
        :mod (临时))
    :ARG1 (but-91
        :ARG1 (identity-91
            :ARG1 (s9l / local-region :name (s9ln / name :op1 "加沙"))
            :ARG2 (s9c / 危机
                :mod (s9f / 饥荒
                    :mod (大)))
            :polarity -
            :aspect state)
        :ARG2 (s9d / 发生-01
            :ARG1 (s9g / 饥荒
                :mod (大))
            :aspect activity)
    )
    :aspect performance)

# ::snt 10
# sentence level graph:
(报告-01
    :ARG0 (s10o / 观察员
        :mod (联合国))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10p / 人
            :quant 31
            :location (s10l / local-region :name (s10ln / name :op1 "加沙")))
        :reason (or
            :op1 (s10n / 营养
                :polarity -)
            :op2 (s10x / 脱水-01))
        :aspect performance)
    :mod (已经)
    :aspect performance)

# ::snt 11
# sentence level graph:
(and :op1 (identity-91
        :ARG1 (s11o / organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11g / 组织
            :mod (人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯"))
                :ARG2 s11o))
        :aspect state)
    :op2 (s11z / 致力于-01
        :ARG0 s11o
        :ARG1 (s11q / 提供-01
            :ARG0 s11o
            :ARG1 (s11f / 援助
                :mod (食品))
            :ARG2 (s11h / 灾民
                :location (s11w / world-region :name (s11wn / name :op1 "世界" :op2 "各地"))
                :ARG1-of (s11x / 影响-01
                    :ARG0 (s11y / 灾害
                        :mod (自然))
                    :ARG0 (s11v / 冲突
                        :mod (武装)))
                :coord (s11e / 难民))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(and :op1 (s12a / 开火-01
        :ARG0 (s12g / 狙击手
            :part-of (s12m / organization
                :name (s12mn / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12c / 汽车
            :possessor (s12o / organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (前
            :op1 (s12e / 事发-01
                :aspect performance)
            :quant 2)
        :mod (曾)
        :aspect performance)
    :op2 (s12i / 投诉-01
        :ARG0 s12o
        :ARG2 (s12j / country :name (s12jn / name :op1 "以色列"))
        :mod (立刻)
        :aspect performance)
    :op3 (s12k / 要求-02
        :ARG0 s12o
        :ARG1 (s12l / 保障-01
            :ARG0 s12o
            :ARG1 (s12p / 安全
                :poss (s12q / 工作者
                    :mod (人道)
                    :ARG1-of (s12r / 工作-01)))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(卸下-01
    :ARG0 (s13o / organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (约 :op1 100)
        :unit (公吨)
        :purpose (救援-01
            :ARG1 (s13h / 主义
                :mod (人道))
            :aspect activity))
    :source (s13b / 货船
        :place (s13p / 港口
            :mod (北部)
            :part-of (s13l / local-region
                :name (s13ln / name :op1 "加沙"))))
    :temporal (前
        :op1 (s13e / 发生-01
            :ARG1 (s13ev / 事件
                :mod (空袭-00)))
        :quant (temporal-quantity :quant 1 :unit (小时)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(consecutive :op1 (前往-01
        :ARG0 (s14t / 货车
            :possessor (s14o / 组织)
            :ARG0-of (运送-01
                :ARG1 (s14m / 物资
                    :mod (救援))))
        :ARG1 (s14w / 仓库
            :place (s14c / city
                :name (s14cn / name :op1 "代尔拜莱赫"))
            :purpose (存放-01
                :ARG1 (s14f / 粮食
                    :mod (救援))))
        :companion (护送-01
            :ARG0 (s14v / 车队
                :quant 3
                :unit (辆)
                :ARG1-of (组成-01
                    :ARG1 (s14x / 汽车)))
            :ARG1 s14t
            :aspect performance)
        :aspect performance))

# ::snt 15
# sentence level graph:
(and :op1 (命中-01
        :ARG0 (s15m / 导弹
            :mod (小型)
            :mod (精确)
            :ARG1-of (制导-01)
            :instrument-of (s15d / 无人机
                :mod (以军)))
        :ARG1 (s15c / 汽车
            :ord (ordinal-entity :value 1))
        :temporal (首先)
        :aspect performance)
    :op2 (逃跑-01
        :ARG0 (s15p / 人员
            :ARG1-of (存活-01))
        :ARG1 (s15cc / 车
            :ord (ordinal-entity :value 2))
        :instrument (s15r / 无线电)
        :destination (s15n / 上级
            :ARG1-of (呼救-01 :ARG0 s15p))
        :aspect performance)
    :temporal (后 :op1 (卸下-01 :ARG0 s15p :ARG1 s15ff)
        :aspect performance))

# ::snt 16
# sentence level graph:
(and :op1 (命中-01
        :ARG0 (s16m / 导弹)
        :ARG1 (s16c / 车
            :ord (ordinal-entity :value 2))
        :temporal (后
            :op1 (行驶-01
                :ARG0 s16c
                :quant (数十 秒钟))))
    :op2 (s16d / 击毁-01
        :ARG0 s16m
        :ARG1 (s16e / 汽车
            :ord (ordinal-entity :value 1))
        :temporal (s16f / 位置))
    :mod (也)
    :aspect performance)

# ::snt 17
# sentence level graph:
(but-91
    :ARG1 (s17a / 移动-01
        :ARG1 (s17c / 幸存者)
        :goal (s17d / 车
            :ord (ordinal-entity :value 3))
        :manner (继续 :op1 (s17e / 逃命-01 :ARG0 s17c))
        :aspect performance)
    :ARG2 (s17f / 袭击-01
        :ARG0 (s17g / 无人机
            :ord (ordinal-entity :value 3))
        :ARG1 (s17h / 车队)
        :temporal (后
            :op1 (驶离-01
                :ARG1 s17d
                :ARG2 (s17i / 地点
                    :mod (被袭击)))
            :quant (约 :op1 1.6) :unit (公里))
        :aspect performance)
    )

# ::snt 18
# sentence level graph:
(and :op1 (s18a / 长达-01
        :ARG1 (s18b / 距离
            :mod (整个)
            :mod (追杀)
            :quant 2.43
            :unit (公里))
        :aspect state)
    :op2 (s18c / 命中-01
        :ARG1 (s18d / 车
            :quant (几乎 :op1 每 :op2 一)
            :ARG1-of? )
        :manner (精确)
        :aspect performance)
    :op3 (s18e / 命中-01
        :ARG1 (s18f / 车
            :ord (ordinal-entity :value 2))
        :degree intensifier
        :manner (直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(and :op1 (s19a / 说法
        :poss (s19o / 以军)
        :ARG1 (s19b / 称-02
            :ARG0 (s19c / 他们)
            :ARG1 (s19d / 发现-01
                :ARG0 s19c
                :ARG1 (s19e / 武装人员
                    :quant 1
                    :unit (名)
                    :ARG1-of (持有-01 :ARG1 (枪械)))
                :temporal (当时))
            :aspect performance)
        :aspect state)
    :op2 (but-91
        :ARG1 (s19f / 离开-01
            :ARG0 (s19g / 车队
                :possessor (s19h / organization
                    :name (s19hn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 (s19i / 仓库)
            :manner (按照 :op1 (s19j / 路线
                :ARG1-of (批准-01 :ARG0 s19o)))
            :aspect performance)
        :ARG2 (s19k / 下达-01
            :ARG0 (s19l / 部门
                :mod (情报)
                :ARG0-of (负责-01 :ARG1 (s19m / 安全
                    :poss s19h
                    :ARG1-of (确保-01))))
            :ARG1 (s19n / 攻击
                :ARG1 s19s)
            :ARG2 (s19p / 无人机
                :ARG0 (s19q / 操作员))
            :aspect performance))
    :op3 (s19r / 持有-01
        :ARG0 s19c
        :ARG1 s19n
        :aspect state))

# ::snt 20
# sentence level graph:
(and :op1 (指出-01
        :ARG0 (s20h / organization
            :name (s20hn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s20a / 袭击-01
            :ARG0 (s20b / 以军)
            :ARG1 (s20c / 车队)
            :location (s20d / 去 :op1 (s20e / 冲突地带
                :name (s20en / name :op1 "deconflicted" :op2 "zone")))
            :concession (s20f / 印有-01
                :ARG0 (s20g / 标志
                    :poss (s20gg / 团体))
                :ARG1 (s20gl / 车顶 :op1 (s20gh / 侧面)))
            :aspect performance)
        :aspect performance)
    :op2 (s20i / 控制-01
        :ARG0 (s20j / 以军)
        :ARG1 (s20k / 地带
            :ARG1-of (s20l / 控制-01 :ARG0 (s20m / 以军)))
        :aspect state))

# ::snt 21
# sentence level graph:
(and :op1 (报导-01
        :ARG0 (s21o / organization
            :name (s21on / name :op1 "啤令猫"))
        :ARG1 (s21a / 特征
            :mod (空袭-00
                :mod (精准)
                :poss (s21c / country :name (s21cn / name :op1 "以色列")))
            :mod (具有-01 :ARG1 s21a))
        :aspect performance)
    :op2 (identity-91
        :ARG1 (s21d / 坐标
            :mod (全球定位)
            :ord (ordinal-entity :value 1))
        :ARG2 (s21e / 坐标
            :quant (北纬 :op1 31.4118)
            :quant (东经 :op1 34.3231))
        :aspect state)
    :op3 (identity-91
        :ARG1 (s21f / 坐标
            :ord (ordinal-entity :value 2))
        :ARG2 (s21g / 坐标
            :quant (北纬 :op1 31.4168)
            :quant (东经 :op1 34.3290))
        :aspect state)
    :op4 (identity-91
        :ARG1 (s21h / 坐标
            :ord (ordinal-entity :value 3))
        :ARG2 (s21i / 坐标
            :quant (北纬 :op1 31.4005)
            :quant (东经 :op1 34.3115))
        :aspect state))

# ::snt 22
# sentence level graph:
(and :op1 (相隔-01
        :ARG0 (s22a / 发生-01
            :ARG1 (s22b / 空袭-00
                :ord (ordinal-entity :value 2)))
        :ARG1 (s22c / 距离
            :quant 800
            :unit (米)
            :ARG2-of (相隔-01 :ARG1 (s22d / 空袭-00 :ord (ordinal-entity :value 1))))
        :aspect state)
    :op2 (相隔-01
        :ARG0 (s22e / 空袭-00
            :ord (ordinal-entity :value 3))
        :ARG1 (s22f / 距离
            :quant 1.6
            :unit (公里)
            :ARG2-of (相隔-01 :ARG1 (s22g / 空袭-00 :ord (ordinal-entity :value 2))))
        :aspect state))

# ::snt 23
# sentence level graph:
(but-91
    :ARG1 (获-01
        :ARG0 (s23a / organization
            :name (s23an / name :op1 "以色列"))
        :ARG1 (s23b / 道路
            :ARG1-of (s23c / 指定-01
                :ARG0 s23a
                :ARG2 (s23d / 道路
                    :mod (人道主义 援助)
                    :ARG1-of (s23e / 可用-01))))
        :source (s23f / organization :name (s23fn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :aspect performance)
    :ARG2 (s23g / 位于-01
        :ARG1 (s23h / 地点
            :ord (ordinal-entity :value 3))
        :ARG2 (s23i / 公路
            :mod (这条)
            :location (s23j / 旁边)))
    )

# ::snt 24
# sentence level graph:
(and :op1 (移送-01
        :ARG0 (s24a / organization
            :name (s24an / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24b / 工作者
            :quant 7
            :unit (名)
            :mod (人道)
            :part-of (s24c / organization
                :name (s24cn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :destination (s24d / hospital
            :name (s24dn / name :op1 "舒哈达" :op2 "阿克萨")
            :location (s24e / city
                :name (s24en / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (抢救-01
            :ARG1 s24b)
        :aspect performance)
    :op2 (不治-01
        :ARG0 s24b
        :mod (最终)
        :mod (全员)
        :aspect performance))

# ::snt 25
# sentence level graph:
(运-01
    :ARG1 (s25a / 遗体
        :poss (s25b / 工作者
            :quant 7
            :unit (名)
            :ARG1-of (身亡-01 :ARG0 s25b)))
    :destination (s25c / hospital
        :location (s25d / local-region
            :name (s25dn / name :op1 "加沙")
            :mod (南部)))
    :aspect performance)

# ::snt 26
# sentence level graph:
(and :op1 (运-02
        :ARG1 (s26a / 遗体
            :quant 6
            :unit (名)
            :mod (外籍)
            :part-of (s26b / 工作者
                :mod (人道)))
        :ARG2 (s26c / 国家
            :ARG1-of (s26d / 原居-01))
        :path (s26e / country
            :name (s26en / name :op1 "埃及"))
        :temporal (s26f / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (葬-00
        :ARG1 (s26g / 雇员
            :mod (巴勒斯坦))
        :location (s26h / local-region
            :name (s26hn / name :op1 "加沙"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(and :op1 (identity-91
        :ARG1 (s27a / 遇难者
            :quant 1
            :unit (人))
        :ARG2 (s27b / person
            :mod (巴勒斯坦)
            :ARG1-of (have-place-91 :ARG1 s27b :ARG2 (s27c / city :name (s27cn / name :op1 "拉法") :place (s27d / local-region :name (s27dn / name :op1 "加沙") :mod (南部)))))
        :aspect state)
    :op2 (identity-91
        :ARG1 (s27e / 遇难者
            :quant 1
            :unit (人))
        :ARG2 (s27f / country :name (s27fn / name :op1 "波兰"))
        :aspect state)
    :op3 (identity-91
        :ARG1 (s27g / 遇难者
            :quant 1
            :unit (人))
        :ARG2 (s27h / country :name (s27hn / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (have-91
        :ARG1 (s27i / 遇难者
            :quant 1
            :unit (人))
        :ARG2 (s27j / 国籍
            :quant 2
            :mod (双重)
            :mod (美国)
            :mod (加拿大))
        :aspect state)
    :op5 (identity-91
        :ARG1 (s27k / 遇难者
            :quant 3
            :unit (人))
        :ARG2 (s27l / country :name (s27ln / name :op1 "英国"))
        :aspect state)
    :op6 (曾 :op1 (服役-01
        :ARG0 (s27m / 人道
            :quant 2
            :mod (英国)
            :ARG1-of (遇难-01))
        :location (s27n / military
            :name (s27nn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队")))
        :aspect performance))

# ::snt 28
# sentence level graph:
(and :op1 (要求-02
        :ARG0 (s28a / 家属
            :poss (s28b / 工作者
                :mod (人道)
                :mod (澳大利亚)))
        :ARG1 (s28c / 调查-01
            :ARG1 (s28d / 事件)
            :topic (s28e / 罪行
                :mod (战争)))
        :aspect performance)
    :op2 (拒绝-01
        :ARG0 (s28f / 家属
            :poss (s28g / 工作者
                :mod (人道)
                :mod (美加)))
        :ARG1 (s28h / 接受-01
            :ARG0 s28f
            :ARG1 (s28i / 道歉
                :poss (s28j / country :name (s28jn / name :op1 "以色列")))
            :aspect state)
        :aspect performance)
    :op3 (要求-02
        :ARG0 s28f
        :ARG1 (s28k / 调查-01
            :ARG0 s28f
            :ARG1 (s28l / 事件)
            :mod (独立)
            :aspect performance)
        :ARG2 (s28m / 停止-01
            :ARG0 (s28n / country :name (s28nn / name :op1 "美国"))
            :ARG1 (s28o / 提供-01
                :ARG0 s28n
                :ARG1 (s28p / 武器)
                :ARG2 s28j)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(but-91
    :ARG1 (计划-01
        :ARG0 (s29a / organization
            :name (s29an / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29b / 协调-01
            :ARG0 s29a
            :ARG1 (s29c / 粮食
                :quant 340
                :unit (公吨)
                :recipient (s29d / 平民
                    :location (s29e / country :name (s29en / name :op1 "加沙")))))
        :aspect state)
    :ARG2 (s29f / 宣布-01
        :ARG0 s29a
        :ARG1 (s29g / 暂停-01
            :ARG0 s29a
            :ARG1 (s29h / 行动
                :mod (人道主义))
            :location s29e)
        :temporal (后
            :op1 (s29i / 折返-01
                :ARG0 (s29j / 船队
                    :ord (ordinal-entity :value 2)
                    :ARG0-of (运载-01
                        :ARG1 (s29k / 粮食
                            :quant 240
                            :unit (公吨))))
                :ARG1 (s29l / country :name (s29ln / name :op1 "塞浦路斯"))
                :temporal (date-entity :month 4 :day 3)
                :aspect performance)))
    :mod (原本)
    :ARG1-of (s29m / 第一-01
        :ARG2 (s29n / 批次
            :quant 100
            :unit (公吨)
            :ARG1-of (s29o / 卸下-01 :ARG0 s29a :location s13l)))
    )

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (document-creation-time :before s1i)
               (document-creation-time :before s1f)
               (s1a :overlap s1f)
               (s2d :overlap s1a)
               (s2a :same-event s1a)
               (s2e :overlap s2d)
               (s3x :before s3e)
               (s3e :before s2a)
               (s3p :overlap s3x)
               (s3i :overlap s3x)
               (s3r :overlap s3x)
               (s3c :overlap s3r)
               (document-creation-time :before s4a)
               (s4a :before s3e)
               (s4d :overlap s4a)
               (s4k :overlap s4a)
               (s4e :overlap s4k)
               (s4y :overlap s4e)
               (s4m :overlap s4y)
               (document-creation-time :before s5f)
               (s5f :before s4e)
               (s5c :overlap s5f)
               (s5g :overlap s5c)
               (s5x :after s5f)
               (document-creation-time :overlap s6m)
               (s6m :overlap s5x)
               (s6b :overlap s6m)
               (document-creation-time :before s7p)
               (s7b :overlap s7p)
               (document-creation-time :before s8t)
               (s8e :before s8t)
               (s8v :overlap s8u)
               (document-creation-time :before s9t)
               (s9d :overlap s9t)
               (s10d :before s9t)
               (document-creation-time :before s11o)
               (s11q :overlap s11o)
               (document-creation-time :before s12a)
               (s12e :before s12a)
               (s12i :overlap s12a)
               (s12k :overlap s12a)
               (document-creation-time :before s13f)
               (s13e :before s13f)
               (s13ev :overlap s13e)
               (document-creation-time :before s14w)
               (s14w :overlap s14t)
               (document-creation-time :before s15m)
               (s15m :before s15p)
               (document-creation-time :before s16m)
               (s16c :before s16m)
               (document-creation-time :before s17a)
               (s17f :overlap s17a)
               (document-creation-time :before s18a)
               (s18c :overlap s18a)
               (s18e :overlap s18a)
               (document-creation-time :before s19s)
               (s19c :overlap s19s)
               (document-creation-time :before s20h)
               (s20a :overlap s20h)
               (document-creation-time :before s21o)
               (s21o :overlap s21a)
               (document-creation-time :before s22a)
               (s22e :overlap s22a)
               (document-creation-time :before s23a)
               (s23c :overlap s23a)
               (document-creation-time :before s24a)
               (s24d :overlap s24a)
               (document-creation-time :before s25a)
               (s25c :overlap s25a)
               (document-creation-time :before s26a)
               (s26a :overlap s26g)
               (document-creation-time :before s27b)
               (s27a :overlap s27b)
               (document-creation-time :before s28a)
               (s28k :overlap s28a)
               (document-creation-time :before s29a)
               (s29f :overlap s29a))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1f)
            (author :full-affirmative s1p)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s2e)
            (author :full-affirmative s3x)
            (author :full-affirmative s3p)
            (author :full-affirmative s3e)
            (author :full-affirmative s3i)
            (author :full-affirmative s3r)
            (author :full-affirmative s3c)
            (author :full-affirmative s4a)
            (author :full-affirmative s4d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4e)
            (author :full-affirmative s4y)
            (author :full-affirmative s4m)
            (author :full-affirmative s5f)
            (author :full-affirmative s5c)
            (author :full-affirmative s5g)
            (author :full-affirmative s5x)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7b)
            (author :full-affirmative s7p)
            (author :full-affirmative s8t)
            (author :full-affirmative s8e)
            (author :full-affirmative s8u)
            (author :full-affirmative s8v)
            (author :full-affirmative s9t)
            (author :full-affirmative s9d)
            (author :full-affirmative s10d)
            (author :full-affirmative s11q)
            (author :full-affirmative s12a)
            (author :full-affirmative s12e)
            (author :full-affirmative s12i)
            (author :full-affirmative s12k)
            (author :full-affirmative s13e)
            (author :full-affirmative s13f)
            (author :full-affirmative s14w)
            (author :full-affirmative s14t)
            (author :full-affirmative s15m)
            (author :full-affirmative s15p)
            (author :full-affirmative s16m)
            (author :full-affirmative s16c)
            (author :full-affirmative s17a)
            (author :full-affirmative s17f)
            (author :full-affirmative s18a)
            (author :full-affirmative s18c)
            (author :full-affirmative s18e)
            (author :full-affirmative s19s)
            (author :full-affirmative s19c)
            (author :full-affirmative s20h)
            (author :full-affirmative s20a)
            (author :full-affirmative s21a)
            (author :full-affirmative s21o)
            (author :full-affirmative s22a)
            (author :full-affirmative s22e)
            (author :full-affirmative s23a)
            (author :full-affirmative s23c)
            (author :full-affirmative s24a)
            (author :full-affirmative s24d)
            (author :full-affirmative s25a)
            (author :full-affirmative s25c)
            (author :full-affirmative s26a)
            (author :full-affirmative s26g)
            (author :full-affirmative s27b)
            (author :full-affirmative s27a)
            (author :full-affirmative s28a)
            (author :full-affirmative s28k)
            (author :full-affirmative s29a)
            (author :full-affirmative s29f))
    :coref ((s1c :same-entity s2c)
            (s1c :same-entity s14t)
            (s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s19h)
            (s19h :same-entity s24c)
            (s24c :same-entity s29a)
            (s1a :same-event s2a)
            (s1a :same-event s3ev)
            (s2a :same-event s4e)
            (s4e :same-event s5f)
            (s4i :same-entity s12j)
            (s3ev :same-event s13ev)
            (s3ev :same-event s9g)
            (s13ev :same-event s15m)
            (s1g :same-entity s5i)
            (s5i :same-entity s12j))
    )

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; international-organization; international-organization :name name; 遇袭-00 :place local-region; 事件 :mod 空袭-01; 空袭-01; 空袭-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军" ... (47 more)
  you have, the gold does not: 案 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod None; None; 案 :topic 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor organization; organization; organization :name name; 车队 :place local-region; 事件 :quant 3 ... (21 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :mod 人道; 人道; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 致使-01; 致使-01 :ARG0 袭击-01; 袭击-01 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 致使-01 :ARG1 工作者; 工作者 :unit None; None; 工作者 :mod None; None; 车队 :part 工作者; 致使-01 :ARG2 身亡-01; 身亡-01 :mod None ... (2 more)
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01; 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 宣布-01 :ARG1 暂停-01; 暂停-01; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 人道; 行动-01 :mod 援助-01 ... (63 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 organization; organization; organization :name name; None :ARG1 None; None; None :ARG0 organization; None :ARG1 行动; 行动; 行动 :mod None; None; s3x援助01 :ARG1 行动 ... (61 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; and; and :op1 承认-01; 承认-01; 承认-01 :ARG0 country; 承认-01 :ARG1 责任; 责任; 承认-01 :temporal 立刻; 立刻; 承认-01 :aspect performance; and :op2 道歉-01; 道歉-01; 道歉-01 :ARG0 country ... (40 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 None; None; None :ARG0 country; None :ARG1 None; None; None :aspect performance; None :op2 None; None; None :ARG0 country; None :aspect performance; None :ARG2 None ... (37 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01; 发动-01 :ARG0 armed-organization; 发动-01 :ARG1 event; event; event :name name; name :op1 "阿克萨"; name :op2 "洪水"; name :op3 "行动"; 发动-01 :temporal date-entity; 发动-01 :aspect performance; consecutive :op2 and; and ... (24 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 armed-organization; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :temporal date-entity; None :aspect performance; None :op2 None; None ... (17 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 饥荒 :mod 人为; 人为; 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 面临-01 :temporal 后; 后 ... (2 more)
  you have, the gold does not: None; None :ARG1 面临-01; 面临-01 :ARG1 None; None; None :mod None; None; None :mod None; None; 面临-01 :temporal None; None; 面临-01 :aspect activity; None :ARG2 进行-01; 进行-01; 进行-01 :ARG0 country ... (2 more)
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01; 身亡-01 :ARG0 人员; 人员 :unit 名; 名; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG0 international-organization ... (24 more)
  you have, the gold does not: None; None :ARG0 人员; 人员 :unit None; None; 人员 :mod None; None; international-organization :part 人员; None :ARG0 international-organization; None; None :ARG1 None; None; None :mod None; None; None :ARG2 None ... (18 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; 通过-01; 通过-01 :ARG0 法官; 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01; 审理-01 :ARG1 诉-00; 诉-00 ... (80 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; international-organization :part None; None :ARG0 None; None; None :ARG1 None; None; None :ARG1 None; None; None :ARG0 country; None :ARG1 None ... (69 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01; 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; 面临-01; 面临-01 :ARG0 local-region; 面临-01 :ARG1 危机; 危机; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01 ... (12 more)
  you have, the gold does not: None; None :ARG0 None; None; None :mod None; None; None :ARG1 None; None; None :ARG1 None; None; None :polarity -; None :ARG1 local-region; None :ARG2 None; None; None :ARG1 None ... (13 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01; 报告-01 :ARG0 观察员; 观察员; have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; 报告-01 :ARG1 死亡-01; 死亡-01; 死亡-01 :ARG0 or; or; or :op1 营养不良-01; 营养不良-01 ... (20 more)
  you have, the gold does not: None; None :ARG0 None; None; None :part None; None; None :name name; None :ARG1 None; None; None :op1 None; None; None :ARG1 s10x人; s10x人; s10x人 :quant 31; None :reason None ... (22 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 international-organization; international-organization; international-organization :name name; identity-91 :ARG2 组织; 创办-01 :ARG1 组织; 创办-01; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91 ... (49 more)
  you have, the gold does not: None; None :ARG1 organization; organization; organization :name name; None :ARG2 组织; 组织 :mod None; None; None :ARG1 组织; None; None :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod None; None ... (34 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 开火-01; 开火-01 :ARG0 狙击手; 狙击手; 狙击手 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization; 开火-01 :ARG1 汽车; 汽车; international-organization :possessor 汽车; international-organization ... (42 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; military :part None; military; military :possessor country; None :ARG1 None; None; None :possessor organization; organization; organization :name name; None :mod None ... (33 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01; 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 卸下-01 :ARG1 粮食; 粮食; 粮食 :quant 约; 约; 约 :op1 100; 粮食 :unit 公吨; 公吨; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01 ... (31 more)
  you have, the gold does not: None; None :ARG0 organization; organization; organization :name name; None :ARG1 None; None; None :quant None; None; None :op1 100; None :unit None; None; None :purpose None; None; None :ARG1 None ... (24 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 前往-01; 前往-01 :ARG0 货车; 货车; 货车 :unit 辆; 辆; 货车 :quant 1; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 运送-01 :ARG0 货车; 运送-01 ... (40 more)
  you have, the gold does not: None; None :ARG0 None; None; None :ARG0 None; None; None :ARG1 None; None; None :mod None; None; organization :part None; organization; organization :name name; name :op1 "该"; name :op2 "组织" ... (26 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and; and :op1 卸下-01; 卸下-01; 卸下-01 :ARG0 车队; 车队; 卸下-01 :ARG1 粮食; 粮食; 卸下-01 :aspect performance; and :op2 离开-01; 离开-01; 离开-01 :ARG0 车队; 离开-01 :ARG1 仓库 ... (55 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; None :possessor military; military; military :possessor country; None :ARG1 None; None; None :ord None; None; None :value 1; None :value 2 ... (52 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: and; and :op1 命中-01; 命中-01; 命中-01 :ARG0 导弹; 导弹; 命中-01 :ARG1 车; 车; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 命中-01 :aspect performance; 命中-01 :temporal 后 ... (33 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; None :ARG1 None; None; None :ord None; None; None :value 2; None :value 2; None :value 1; None :ord None; None :mod None ... (33 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01; 移动-01 :ARG0 幸存者; 幸存者; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01 ... (56 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :op1 None; None; None :ARG0 None; None; None :goal None; None; None :ord None; None; None :value 3 ... (50 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and; and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity ... (33 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :mod None; None; None :ARG1 None; None; None :ARG0 None; None; None :aspect activity; None :ARG2 None; None ... (32 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01; 发现-01 :ARG1 and; and ... (105 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 s19x人; s19x人; s19x人 :ARG0? None; None :ARG1 None; None; None :ARG0 None; None; military :part None; military; military :possessor country; None :ARG0 None ... (47 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01; 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 标志; 团体 :possessor 标志; 团体; 团体 :mod 该; 该 ... (35 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 organization; organization; organization :name name; None :ARG1 None; None; None :ARG0 military; military; military :possessor country; None :ARG1 None; None; None :location None ... (18 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; and :op2 报导-01 ... (60 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 organization; None :ARG1 None; None; None :ARG0 None; None; None :mod None; None; None :ARG1 None; None :aspect performance; None :ARG1 None; None ... (27 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and; and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity ... (24 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None; None :ord None; None; None :value 2; None :value 2; None :value 3; None :value 2; None :ord None; None :ord None; None :ARG1 None ... (19 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 道路; 地点 :place 道路; 地点; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity ... (53 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 country; None :ARG1 None; None; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :ARG1 None; None ... (16 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91; but-91 :op1 移送-01; 移送-01; 移送-01 :ARG0 organization; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective ... (28 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 organization; None :ARG1 None; None; None :quant 7; None :unit None; None; organization :part None; organization; organization :name name; None :quant 7; None :unit None ... (23 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 遗体; 运-02 :ARG2 医院; 医院; 医院 :part 南部; 南部; 南部 :part local-region; local-region; local-region :name name; 运-02 :aspect performance
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 None; None; None :place None; None; None :name name; name :op2 "南部"; None :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 遗体; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 外籍; 人员 :quant 6; 人员 :unit 名 ... (20 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :quant 6; None :unit None; None; None :mod None; None; None :mod None; None; None :mod None; None ... (16 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and; and :op1 person; person; person :mod country; country; country :name name; name; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city ... (93 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :quant 1; None :unit None; None; None :ARG2 None; None :mod None; None; None :ARG1 None; None; None :place None ... (71 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and; and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod nationality; nationality; nationality :name name; name; name :op1 "澳大利亚" ... (85 more)
  you have, the gold does not: empty
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 计划-01; 计划-01; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01 ... (122 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 organization; organization; organization :name name; None :ARG1 None; None; None :ARG0 organization; None :ARG1 None; None; None :ARG1 None; None; None :quant 340 ... (84 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 空袭-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 暂停-01(s3)); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-negative 饶恕-01(s3)); (author :full-affirmative 指出-01(s3)) ... (397 more)
  you have, the gold does not: (document-creation-time :before 事件(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 遇袭-00(s1)); (document-creation-time :before 遇袭-00(s1)); (document-creation-time :before 进行-01(s1)); (document-creation-time :before 提供-01(s1)); (document-creation-time :before 援助-01(s1)); (document-creation-time :before s16); (document-creation-time :before s18); (document-creation-time :before s22); (document-creation-time :before s25); (document-creation-time :before s27); (document-creation-time :before s28); (author :full-affirmative s28); (author :full-affirmative s27); (author :full-affirmative s25); (author :full-affirmative s22); (author :full-affirmative s18); (author :full-affirmative s16); (author :full-affirmative 进行-01(s1)); (document-creation-time :before 致使-01(s2)); (document-creation-time :before 身亡-01(s2)); (author :full-affirmative s28); (author :full-affirmative s27); (author :full-affirmative s25); (author :full-affirmative s22); (author :full-affirmative s18); (author :full-affirmative s16) ... (173 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; international-organization; international-organization :name name; 遇袭-00 :place local-region; 遇袭-00 :aspect performance; 事件 :mod 空袭-01; 空袭-01; 空袭-01 :ARG0 armed-organization; armed-organization ... (55 more)
  you have, the gold does not: None; None :op1 identity-91; 案 :topic 袭击-01; 袭击-01; 袭击-01 :ARG1 车队; 车队 :possessor organization; organization; organization :name name; 袭击-01 :location local-region; 袭击-01 :aspect performance; 事件 :quant 3; 事件 :unit None; None; 事件 :mod 袭击-01 ... (15 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :mod 人道; 人道; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 导致-01; 导致-01 :ARG0 袭击-01; 袭击-01 :ARG1 车队; 车队 :part 工作者; 导致-01 :ARG1 身亡-01; 工作者 :unit None; None; 工作者 :mod None; None; 工作者 :mod None; None; 导致-01 :aspect performance
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; name :op2 "地带"; 行动-01 :possessor international-organization ... (46 more)
  you have, the gold does not: None; None :op1 宣布-01; 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 暂停-01 :ARG1 行动; 行动; 行动 :possessor organization; 行动 :mod 援助-01; 援助-01 :mod None; None; 行动 :location local-region; 宣布-01 :temporal None ... (12 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; and; and :op1 承认-01; 承认-01 :temporal 立刻; 立刻; and :op2 道歉-01; contrast-01 :op2 坚持-01; 坚持-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 空袭-01; 空袭-01; 空袭-01 :mod 这次; 这次 ... (23 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 承认-01; None :op2 道歉-01; None :ARG2 坚持-01; 坚持-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :ARG1 车队; 袭击-01 :mod 意外; 意外 :mod None; None; 袭击-01 :reason 误以为-01; 误以为-01 ... (9 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01 :ARG1 event; event; event :name name; name :op1 "阿克萨"; name :op2 "洪水"; name :op3 "行动"; consecutive :op2 and; and; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; name ... (13 more)
  you have, the gold does not: None; None :op1 发动-01; 发动-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 洪水-00; 洪水-00; 洪水-00 :mod None; None; 行动-01 :aspect performance; None :op2 None; None; None :op1 反击-01; 反击-01 :ARG0 country; None :op2 宣战-01 ... (6 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: name :op2 "地带"; 饥荒 :mod 大; 大; 饥荒 :mod 人为; 人为; 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 面临-01 :temporal 后; 后; 后 :op1 此 ... (1 more)
  you have, the gold does not: None; None :ARG1 面临-01; 饥荒 :mod None; None; 饥荒 :mod None; None; 面临-01 :temporal None; None; 面临-01 :aspect activity; None :ARG2 封锁-01
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01; 身亡-01 :ARG0 人员; 人员 :unit 名; 名; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG0 international-organization; 提供-01; 提供-01 :ARG1 援助-01 ... (23 more)
  you have, the gold does not: None; None :ARG0 人员; 人员 :unit None; None; 人员 :mod None; None; international-organization :part 人员; 简称-01 :ARG1 人员; 简称-01 :ARG2 umr-unknown; umr-unknown; umr-unknown :name name; name :op1 "UNRWA"; None :ARG1 行动; 行动 ... (9 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; 通过-01; 通过-01 :ARG0 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "联合国"; name :op2 "国际法院"; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01 ... (72 more)
  you have, the gold does not: None; None :ARG0 法官; 法官 :mod None; None; 法官 :mod None; None; None :ARG0 法官; None; None :ARG1 案; 案; 案 :mod None; None; 案 :topic 犯下-01; 罪 :mod None ... (34 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01; 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; 面临-01; 面临-01 :ARG0 local-region; 面临-01 :ARG1 危机; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒 ... (9 more)
  you have, the gold does not: None; None :ARG0 裁决; 裁决; 裁决 :mod None; None; None :ARG1 None; None; None :ARG1 None; None; None :ARG1 local-region; None :ARG2 危机; 危机 :mod 饥荒; 饥荒; 饥荒 :mod None ... (8 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01; 报告-01 :ARG0 观察员; have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "联合国"; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01 ... (13 more)
  you have, the gold does not: None; None :ARG0 观察员; 观察员 :mod None; None; None :ARG1 死亡-01; 人 :location local-region; 死亡-01 :reason None; None; None :op1 营养; 营养; 营养 :polarity -; None :op2 脱水-01; None :mod None; None ... (1 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 international-organization; international-organization; international-organization :name name; identity-91 :ARG2 组织; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and ... (38 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 organization; organization; organization :name name; None :ARG2 组织; 组织 :mod None; None; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; 创办-01 :ARG2 organization; None :aspect state ... (23 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 狙击手 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; 开火-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前 ... (24 more)
  you have, the gold does not: None; None :op1 开火-01; organization :part 狙击手; organization; organization :name name; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :temporal None; None; None :op1 事发-01; None :quant 2; 开火-01 :mod None ... (16 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01; 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 卸下-01 :ARG1 粮食; 粮食 :quant 约; 约; 约 :op1 100; 粮食 :unit 公吨; 公吨; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 ... (26 more)
  you have, the gold does not: None; None :ARG0 organization; organization; organization :name name; None :ARG1 粮食; 粮食 :quant None; None; None :op1 100; 粮食 :unit None; None; 粮食 :purpose None; None; None :ARG1 主义; 主义 :mod None ... (21 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 前往-01; 前往-01 :ARG0 货车; 货车 :unit 辆; 辆; 货车 :quant 1; 组织 :possessor 货车; 组织 :mod 该; 该; 运送-01 :ARG0 货车; 运送-01; 运送-01 :ARG1 物资; 物资 :mod 救援-01 ... (33 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 货车; 货车 :possessor 组织; None :ARG0 货车; None; None :ARG1 物资; 物资 :mod None; None; None :ARG1 仓库; 仓库 :place city; 仓库 :purpose None; None ... (14 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and; and :op1 卸下-01; 卸下-01; 卸下-01 :ARG0 车队; 车队; 卸下-01 :ARG1 粮食; 粮食; 卸下-01 :aspect performance; and :op2 离开-01; 离开-01; 离开-01 :ARG0 车队; 离开-01 :ARG1 仓库 ... (52 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 导弹; 导弹 :mod None; None; 导弹 :mod None; None; None :ARG1 导弹; None; 无人机 :instrument 导弹; 无人机 :mod None; None; None :ARG1 汽车 ... (27 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: and; and :op1 命中-01; 命中-01; 命中-01 :ARG0 导弹; 导弹; 命中-01 :ARG1 车; 车; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 命中-01 :aspect performance; 命中-01 :temporal 后 ... (33 more)
  you have, the gold does not: empty
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 :aspect endeavor ... (46 more)
  you have, the gold does not: None; None :ARG1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 车; 车 :ord None; None; None :value 3; None :value 3; 移动-01 :manner None; None; None :op1 逃命-01; 逃命-01 :ARG0 幸存者; None :ARG2 袭击-01; 无人机 :ord None ... (14 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and; and :op1 长达-01; 长达-01 :ARG0 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; distance-quantity; distance-quantity :quant 2.43 ... (22 more)
  you have, the gold does not: None; None :op1 长达-01; 长达-01 :ARG1 距离; 距离 :mod None; None; 距离 :mod None; None; 距离 :quant 2.43; 距离 :unit None; None; None :op2 命中-01; 车 :quant None; None; None :op1 每 ... (11 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01 ... (94 more)
  you have, the gold does not: None; None :op1 说法; 说法 :poss 以军; 以军; 说法 :ARG1 称-02; 称-02; 称-02 :ARG0 他们; 他们; 称-02 :ARG1 发现-01; 发现-01 :ARG0 他们; 发现-01 :ARG1 武装人员; 武装人员; 武装人员 :quant 1; 武装人员 :unit None ... (41 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01; 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 团体 :mod 该; 该; 印有-01 :ARG1 and; and; and :op1 车顶; and :op2 侧面 ... (26 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 organization; organization; organization :name name; None :ARG1 袭击-01; 袭击-01 :ARG0 以军; 以军; 袭击-01 :location 去; 去; 去 :op1 冲突地带; 冲突地带; 冲突地带 :name name ... (16 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; and :op2 报导-01 ... (59 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 organization; None :ARG1 特征; 特征 :mod None; None; None :mod None; None; None :poss country; 特征 :mod None; None; None :ARG1 特征; None :aspect performance ... (42 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and; and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity ... (24 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 发生-01; 发生-01; 发生-01 :ARG1 空袭-00; 空袭-00; 空袭-00 :ord None; None; None :value 2; None :value 1; None :value 3; None :value 2; None :ARG1 距离 ... (23 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 道路; 地点 :place 道路; 地点; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity ... (57 more)
  you have, the gold does not: empty
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91; but-91 :op1 移送-01; 移送-01; 移送-01 :ARG0 organization; 移送-01 :ARG1 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization ... (24 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 organization; None :ARG1 工作者; 工作者 :unit None; None; 工作者 :mod None; None; organization :part 工作者; organization; organization :name name; None :destination hospital; hospital ... (16 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院; 医院 :part 南部; 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: None; None :ARG1 遗体; 遗体 :poss 工作者; 工作者; 工作者 :quant 7; 工作者 :unit None; None; None :ARG1 工作者; None; None :ARG0 工作者; None :destination hospital; hospital; hospital :location local-region; local-region :mod None ... (2 more)
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 外籍; 人员 :quant 6; 人员 :unit 名; 名 ... (16 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 遗体; 遗体 :quant 6; 遗体 :unit None; None; 遗体 :mod None; None; 工作者 :part 遗体; 工作者; 工作者 :mod None; None; None :ARG2 国家 ... (13 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and; and :op1 person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部; 南部 :part local-region; 居-02 :mod 原 ... (64 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 遇难者; 遇难者 :quant 1; 遇难者 :unit None; None; None :ARG2 person; person :mod None; None; None :ARG1 person; None; None :ARG1 person; None :ARG2 city ... (54 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and; and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者 :mod 人道; 人道; 工作者 :mod nationality; nationality; nationality :name name; name :op1 "澳大利亚"; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value ... (59 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 家属; 家属 :poss 工作者; 工作者 :mod None; None; 工作者 :mod None; None; None :ARG1 调查-01; 调查-01 :ARG1 事件; 调查-01 :topic 罪行; 罪行 :mod None; None ... (26 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 计划-01; 计划-01; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 供应-01 ... (107 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 organization; organization; organization :name name; None :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 粮食; 粮食 :unit None; None; 粮食 :recipient 平民; 平民 :location country; None :aspect state ... (35 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 空袭-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-negative 饶恕-01(s3)) ... (363 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (document-creation-time :before identity-91(s1)); (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 袭击-01(s1)); (author :full-affirmative 袭击-01(s1)); (author :full-affirmative 袭击-01(s1)); (导致-01(s2) :overlap 袭击-01(s1)); (袭击-01(s2) :same-event 袭击-01(s1)); (身亡-01(s2) :overlap 导致-01(s2)); (author :full-affirmative 导致-01(s2)); (车队(s1) :same-entity 车队(s2)); (袭击-01(s1) :same-event 袭击-01(s2)); (宣布-01(s3) :before 发生-01(s3)); (发生-01(s3) :before 袭击-01(s2)); (暂停-01(s3) :overlap 宣布-01(s3)); (指出-01(s3) :overlap 宣布-01(s3)); (表示-01(s3) :overlap 宣布-01(s3)); (organization(s1) :same-entity organization(s3)); (袭击-01(s1) :same-event 事件(s3)); (承认-01(s4) :before 发生-01(s3)); (道歉-01(s4) :overlap 承认-01(s4)); (坚持-01(s4) :overlap 承认-01(s4)); (袭击-01(s4) :overlap 坚持-01(s4)); (误以为-01(s4) :overlap 袭击-01(s4)); (混入-01(s4) :overlap 误以为-01(s4)); (author :full-affirmative 袭击-01(s4)); (author :full-affirmative 误以为-01(s4)); (袭击-01(s2) :same-event 袭击-01(s4)) ... (93 more)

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
(s1r / and
    :op1 (s1i / identity-91 :aspect state
        :ARG1 (s1p / 牌坊 :mod (s1a / 贞孝) :mod (s1b / 节烈))
        :ARG2 (s1k / 种 :quant 1 :part-of (s1q / 牌坊)))
    :op2 (s1j / identity-91 :aspect state
        :ARG1 s1p
        :ARG2 (s1c / 产物 :mod (s1d / 文化 :mod (s1e / 古代)) :place (s1cn / country :name (s1n / name :op1 "中国"))))

# ::snt 2
# sentence level graph:
(s2i / identity-91 :aspect state
    :ARG1 (s2a / 牌坊 :mod (s2b / 贞孝) :mod (s2c / 节烈))
    :ARG2 (s2p / 产物 :ARG1-of (s2v / 衍生-01 :aspect performance
        :cause (s2z / 制度 :mod (s2d / 贞节) :mod (s2e / 旌表-00)
            :place (s2g / 社会 :mod (s2f / 封建) :place (s2cn / country :name (s2n / name :op1 "中国"))))))

# ::snt 3
# sentence level graph:
(s3r / have-reason-91
    :ARG1 (s3i / identity-91 :aspect state
        :ARG1 (s3a / 牌坊 :mod (s3b / 贞孝) :mod (s3c / 节烈))
        :ARG2 (s3o / 奖励 :purpose (s3t / 表扬-01 :aspect performance
            :ARG1 (s3x / 行为 :mod (s3f / 守节-01 :aspect performance :ARG0 (s3w / 女性)) :mod (s3g / 守孝-00 :aspect performance :ARG0 s3w)))))
    :ARG2 (s3k / 看重-01 :aspect state :degree intensifier
        :ARG0 (s3sh / 社会 :mod (s3cn / country :name (s3n / name :op1 "中国")))
        :temporal (s3era / 时代 :mod (s3ff / 封建))
        :ARG1 (s3and / and :op1 (s3e / 贞操 :possessor (s3pw / 妇女)) :op2 (s3f2 / 孝义))))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91
    :ARG1 (s4d / 区分-02 :aspect performance :mod (亦)
        :ARG1 (s4p / 牌坊 :mod (s4a / 贞孝) :mod (s4b / 节烈))
        :ARG2 (s4and / and :op1 (贞节) :op2 (贞寿) :op3 (贞烈) :op4 (节孝) :op5 (节烈) :op6 (等)))
    :ARG2 (s4q / 不同-01 :aspect state :mod (均)
        :ARG1 (s4e / 事迹 :mod (s4g / 生平)
            :possessor (s4h / 人士 :mod (每个) :ARG1-of (s4t / 表扬-01 :aspect performance)))))

# ::snt 5
# sentence level graph:
(s5r / have-concession-91
    :ARG1 (s5and / and
        :op1 (s5t / 追溯-02 :aspect performance
            :ARG0 (s5rec / 记载 :mod (早) :topic (s5p / 牌坊 :mod (s5a / 贞孝) :mod (s5b / 节烈)))
            :ARG1 (s5ming / date-entity :era (s5mg / 代 :name (s5mn / name :op1 "明"))))
        :op2 (s5g / 得到-01 :aspect performance :mod (亦)
            :ARG0 s5p
            :ARG1 (s5bz / 保证-01 :aspect performance :ARG1 s5p :mod (s5fz / 法制))
            :temporal (s5nj / 年间 :mod (s5ming2 / 代 :name (s5mn2 / name :op1 "明")))))
    :ARG2 (s5v / 存在-01 :aspect state :mod (已经)
        :ARG1 (s5sys / 制度 :mod (s5pl / 旌表-00 :ARG1 (s5zj / 贞节)))
        :temporal (早于-00 :op1 (date-entity :era (s5qd / 代 :name (s5qn / name :op1 "秦"))))))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01 :aspect performance
    :ARG1 (s6p / 牌坊 :mod (s6a / 贞孝) :mod (s6c / 节烈))
    :temporal (s6dai / 代 :quant 2 :mod (明) :mod (清))
    :place (s6loc / 地 :mod (各) :part-of (s6cn / country :name (s6n / name :op1 "中国")))
    :manner (大肆))

# ::snt 7
# sentence level graph:
(s7i / identity-91 :aspect state
    :ARG1 (s7b / 拨发-01 :aspect performance
        :ARG0 (s7dang / 当局 :mod (政府))
        :ARG1 (s7yl / 银两 :purpose (兴建-01 :aspect performance :ARG1 (s7x / 牌坊 :mod (贞孝) :mod (节烈))))
        :temporal (s7era / 代 :name (s7en / name :op1 "清")))
    :ARG2 (s7k / 种 :quant 1 :part-of (s7m / 方法 :quant 3 :unit (种)
        :purpose (表扬-01 :aspect performance :ARG0 (朝廷) :ARG1 (贞节)))))

# ::snt 8
# sentence level graph:
(s8r / have-reason-91
    :ARG1 (s8s / 设立-01 :aspect performance :temporal (之后)
        :ARG0 (s8dq / 当局 :temporal (s8era / 代 :name (s8en / name :op1 "清")))
        :ARG1 (s8jx / 祠 :mod (节孝))
        :place (s8loc / 地 :mod (各) :part-of (s8cn / country :name (s8n / name :op1 "中国"))))
    :ARG2 (s8f / 达到-01 :aspect performance :polarity -
        :ARG1 (s8xg / 效果 :purpose (彰显-01 :aspect performance :ARG1 (s8bh / 行为 :mod (守节-01) :mod (守孝-00))))
        :cause (s8yx / 有限-01 :aspect state
            :ARG1 (s8sn / 数目 :mod (银两 :ARG1-of (拨发-01 :aspect performance
                :purpose (建-01 :aspect performance :ARG1 (s8bf / 牌坊)))))))

# ::snt 9
# sentence level graph:
(s9x / 实行-01 :aspect performance :mod (仍)
    :ARG0 (s9gov / 政府 :mod (北洋))
    :ARG1 (s9ti / 旌表-00 :ARG1 (s9tz / 贞节))
    :temporal (后 :op1 (s9j / 建立-01 :aspect performance
        :ARG1 (s9cn / country :name (s9n / name :op1 "中华民国")))))

# ::snt 10
# sentence level graph:
(but-91 :ARG1 (implicit-predicate)
    :ARG2 (s10a / 遭到-01 :aspect performance :temporal (之后)
        :ARG0 (s10b / 习惯 :mod (风俗)
            :topic (要求-02 :aspect performance :ARG1 (s10w / 女性)
                :ARG2 (恪守-01 :aspect performance :ARG0 s10w :ARG1 (s10g / 贞节))))
        :ARG1 (s10c / 冲击-01 :aspect performance :ARG1 s10b
            :cause (s10mv / 倡议 :ARG1-of (s10y / 引发-01 :aspect performance
                :ARG0 (s10yun / 运动 :mod (新文化))
                :ARG1 (and :op1 (s10jf / 解放-01 :aspect performance :ARG1 s10w)
                    :op2 (s10pe / 平等-01 :aspect state :ARG1 (s10nan / 男女)))))))

# ::snt 11
# sentence level graph:
(s11d / 废除-01 :aspect performance
    :ARG0 (s11g / 政府 :mod (国民))
    :ARG1 (s11tz / 旌表-00 :ARG1 (s11zj / 贞节))
    :temporal (后 :op1 (s11zx / 执政-01 :aspect performance :ARG0 s11g)))

# ::snt 12
# sentence level graph:
(s12d / 发现-01 :aspect performance
    :ARG0 (s12o / 文物局
        :place (s12c / county :name (s12cn0 / name :op1 "衡阳县")
            :part-of (s12pv / province :name (s12pvn / name :op1 "湖南省")
                :part-of (s12cy / country :name (s12cyn / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12p / 牌坊 :quant 1 :unit (座) :mod (最后) :mod (贞孝) :mod (节烈) :mod (现存)
        :place (s12cc / country :name (s12ccn / name :op1 "中国"))
        :ARG1-of (s12k / 考证-01 :aspect state :ARG1 (时间)))
    :manner (考查-01 :aspect performance :ARG0 s12o :ARG1 s12p)
    :temporal (s12y / date-entity :year 2015))

# ::snt 13
# sentence level graph:
(s13and / and
    :op1 (s13w / 位于-01 :aspect state
        :ARG0 (s13p / 牌坊 :quant 1 :unit (座) :mod (这))
        :ARG1 (s13v / 村 :mod (柳树) :part-of (s13t / 镇 :mod (台源) :part-of (s13x / 县 :mod (该)))))
    :op2 (s13b / 建-01 :aspect performance
        :ARG0 (s13vm / 村民 :mod (当地))
        :ARG1 s13p
        :purpose (守节-01 :aspect performance
            :ARG0 (s13ind / individual-person :name (s13in / name :op1 "廖黄氏") :mod (寡妇)))
        :temporal (s13y / date-entity :year 1921)))

# ::snt 14
# sentence level graph:
(s14and / and
    :op1 (s14p / 放上-01 :aspect performance
        :ARG1 (s14sh / 石匾)
        :place (上 :op1 (s14bf / 牌坊)))
    :op2 (s14c / 刻-01 :aspect performance :mod (则)
        :ARG1 (s14z / 字 :quant 4
            :topic (string-entity :value "节励松筠")
            :ARG1-of (题写-01 :aspect performance
                :ARG0 (s14w / individual-person :name (s14wn / name :op1 "徐世昌")
                    :ARG1-of (have-org-role-91
                        :ARG2 (s14cn / country :name (s14cnn / name :op1 "中华民国"))
                        :ARG3 (总统 :mod (大) :ord (ordinal-entity :value 2))))))
        :ARG2 (上 :op1 s14sh)))

# ::snt 15
# sentence level graph:
(s15r / but-91
    :ARG1 (s15n / 不同-01 :aspect state :degree downtoner
        :ARG1 (s15f / 形式 :mod (建筑))
        :cause (s15y / 因应-01 :aspect performance :ARG0 s15f :ARG1 (地区 :mod (各))))
    :ARG2 (and :op1 (s15i1 / identity-91 :aspect state
            :ARG1 (s15f2 / 形式 :mod (一般))
            :ARG2 (s15f3 / 形式 :mod (牌楼)))
        :op2 (s15i2 / identity-91 :aspect state
            :ARG1 (s15f4 / 形式 :mod (少数))
            :ARG2 (s15f5 / 形式 :mod (墓碑)))))

# ::snt 16
# sentence level graph:
(and :op1 (s16i / identity-91 :aspect state
        :ARG1 (s16a / 字 :quant 4 :mod (大) :mod (上面) :mod (常用))
        :ARG2 (and :op1 (钦) :op2 (旌) :op3 (节) :op4 (孝) :op5 (等)))
    :op2 (or :op1 (s16r / 记载-01 :aspect performance
            :ARG1 (s16sh / 事迹 :mod (节妇) :mod (资料))
            :place (下 :op1 s16a))
        :op2 (s16f / 附-01 :aspect performance
            :ARG1 (诗句 :mod (对联) :mod (相关))
            :ARG2 (侧 :quant 2))))

# ::snt 17
# sentence level graph:
(s17g / 得到-01 :aspect state
    :ARG0 (s17p / 牌坊 :mod (贞孝) :mod (节烈))
    :ARG1 (s17z / 准许-01 :aspect state
        :ARG0 (s17o / 官方)
        :ARG1 s17p
        :ARG2 (s17x / 兴建-01 :aspect process :ARG1 s17p)))

# ::snt 18
# sentence level graph:
(s18r / consecutive
    :op1 (s18k / 掌控-01 :aspect state
        :ARG0 (s18o / 官 :mod (地方))
        :ARG1 (s18cx / 程序 :mod (建造-01 :aspect performance)))
    :op2 (s18b / 报告-01 :aspect performance
        :ARG0 s18o
        :ARG2 (s18d / 督抚 :mod (直省))
        :temporal (后 :op1 (s18ch / 查访-01 :aspect performance :ARG0 s18o)))
    :op3 (s18sh / 上报-01 :aspect performance
        :ARG0 s18o
        :ARG2 (s18l / 礼部))
    :op4 (s18j / 奏请-00 :aspect performance
        :ARG1 (s18t / 旌表-00)))

# ::snt 19
# sentence level graph:
(s19and / and
    :op1 (s19y / 允许-01 :aspect performance
        :temporal (s19t / 时期 :mod (s19gov / 政府 :mod (北洋)))
        :ARG0 s19gov
        :ARG1 (and :op1 (人 :ARG1-of (褒扬-01 :aspect performance)) :op2 (家属) :op3 (s19tx / 同乡))
        :ARG2 (and :op1 (s19jian / 建-01 :aspect performance :ARG0 s19tx :ARG1 (坊))
            :op2 (立-01 :aspect performance :ARG1 (碑))))
    :op2 (s19w / 撰写-01 :aspect performance :mod (亦) :manner (亲)
        :ARG0 (s19of / 官员 :mod (地方))
        :ARG1 (碑文)))

# ::snt 20
# sentence level graph:
(s20w / 撰写-01 :aspect performance
    :ARG0 (s20hz / individual-person :name (s20hn / name :op1 "黄绶")
        :ARG1-of (have-org-role-91
            :ARG2 (s20jc / 检察厅 :mod (高等) :place (s20pv / province :name (s20pn / name :op1 "四川")))
            :ARG3 (检察长)))
    :ARG1 (碑文)
    :topic (s20jx / individual-person :name (s20jn / name :op1 "牛萧福贞") :mod (寡妇)
        :ARG0-of (惨死-01 :aspect performance :place (s20cd / city :name (s20cn / name :op1 "成都"))))
    :temporal (s20dy / date-entity :year 1924 :month 11))

# ::snt 21
# sentence level graph:
(s21and / and
    :op1 (s21e / exist-91 :aspect state
        :ARG1 (内 :op1 (s21ar / 地区 :mod (台金)))
        :ARG2 (s21x / 牌坊 :quant (至少 :op1 10) :unit (座) :mod (贞孝) :mod (节烈)))
    :op2 (s21w / 位于-01 :aspect state
        :ARG0 (s21j / 坊 :mod (节孝)
            :possessor (s21mu / 母 :possessor (s21qiu / individual-person :name (s21qn / name :op1 "邱良功"))))
        :ARG1 (s21xian / 县 :mod (金门)))
    :op3 (s21l / 列为-01 :aspect performance :mod (更)
        :ARG1 s21j
        :ARG2 (古迹 :mod (国定))))

# ::snt 22
# sentence level graph:
(s22k / 包括-01 :aspect state
    :ARG0 (s22p / 牌坊 :mod (其他) :mod (有名) :mod (贞孝) :mod (节烈))
    :ARG1 (and :op1 (s22a / 坊 :mod (贞孝)
            :possessor (family :name (s22an / name :op1 "林氏"))
            :place (city-district :name (s22cd / name :op1 "大甲区") :part-of (city :name (s22cn / name :op1 "台中市"))))
        :op2 (s22b / 坊 :mod (节孝)
            :possessor (family :name (s22bn / name :op1 "黄氏"))
            :place (内 :op1 (park :name (s22pn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                :part-of (city :name (s22tn / name :op1 "台北市"))))))

# ::snt 23
# sentence level graph:
(s23r / 报道-01 :aspect performance
    :ARG0 (s23n / newspaper :name (s23nn / name :op1 "厦门" :op2 "晚报"))
    :temporal (s23y / date-entity :year 2013)
    :ARG1 (and :op1 (s23e1 / exist-91 :aspect state :temporal (现在) :mod (还)
            :ARG1 (内 :op1 (s23c / city :name (s23cn / name :op1 "厦门市")
                :part-of (s23pv / province :name (s23pn / name :op1 "福建省"))))
            :ARG2 (s23p / 牌坊 :quant 11 :unit (座) :mod (总共) :mod (贞孝) :mod (节烈)))
        :op2 (s23e2 / exist-91 :aspect state
            :ARG1 (s23hn / province :name (s23hnn / name :op1 "湖南省"))
            :ARG2 (牌坊 :quant (至少 :op1 1) :unit (座)))))

# ::snt 24
# sentence level graph:
(s24r / 认为-01 :aspect performance :manner (普遍)
    :ARG0 (s24s / 社会 :mod (现代))
    :ARG1 (s24i / identity-91 :aspect state
        :ARG1 (s24n / 束缚-01 :aspect state
            :ARG0 (s24p / 牌坊 :mod (贞节))
            :ARG1 (s24z / 自由 :possessor (女子)))
        :ARG2 (糟粕 :part-of (s24y / 社会 :mod (封建)))))

# ::snt 25
# sentence level graph:
(and :op1 (s25r / 认为-01 :aspect performance :mod (亦)
        :ARG0 (学者 :mod (现代))
        :ARG1 (s25i / identity-91 :aspect state
            :ARG1 (s25p / 牌坊 :mod (贞节))
            :ARG2 (工具 :purpose (炫耀-01 :aspect performance
                :ARG0 (s25h / 人家 :mod (大户) :ARG0-of (富有-01 :aspect state))
                :ARG1 (地位 :mod (显赫) :possessor s25h)))))
    :op2 (s25j / 进行-01 :aspect performance :polarity -
        :ARG0 s25h
        :ARG1 (s25g / 关怀-01 :aspect performance
            :ARG0 s25h
            :ARG1 (s25w / 妇女 :ARG0-of (守节-01 :aspect performance)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1j)
        (document-creation-time :overlap s2i)
        (document-creation-time :overlap s2v)
        (document-creation-time :overlap s3i)
        (document-creation-time :overlap s3k)
        (document-creation-time :overlap s4d)
        (document-creation-time :overlap s4q)
        (document-creation-time :before s5t)
        (document-creation-time :before s5g)
        (document-creation-time :overlap s5v)
        (document-creation-time :before s6b)
        (document-creation-time :before s7b)
        (document-creation-time :overlap s7i)
        (document-creation-time :before s8s)
        (document-creation-time :before s8f)
        (document-creation-time :before s9x)
        (document-creation-time :before s10a)
        (document-creation-time :before s11d)
        (document-creation-time :before s12d)
        (document-creation-time :before s12y)
        (s12y :overlap s12d)
        (document-creation-time :before s13b)
        (document-creation-time :before s13y)
        (s13y :overlap s13b)
        (document-creation-time :overlap s13w)
        (document-creation-time :before s14p)
        (document-creation-time :before s14c)
        (document-creation-time :overlap s15n)
        (document-creation-time :overlap s15i1)
        (document-creation-time :overlap s16i)
        (document-creation-time :overlap s16r)
        (document-creation-time :overlap s17g)
        (document-creation-time :overlap s17z)
        (document-creation-time :before s18k)
        (document-creation-time :before s18b)
        (document-creation-time :before s18sh)
        (document-creation-time :before s19y)
        (document-creation-time :before s19w)
        (document-creation-time :before s20w)
        (document-creation-time :before s20dy)
        (document-creation-time :overlap s21e)
        (document-creation-time :overlap s21w)
        (document-creation-time :overlap s22k)
        (document-creation-time :before s23y)
        (s23y :overlap s23r)
        (document-creation-time :overlap s24r)
        (document-creation-time :overlap s25r)
        (s9x :before s10a)
        (s10a :before s11d)
        (s11d :before s12d)
        (s12d :before s13b)
        (s13b :before s14p)
        (s18k :before s19y)
        (s19y :before s20w))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1j)
        (author :full-affirmative s2i)
        (author :full-affirmative s2v)
        (author :full-affirmative s3i)
        (author :full-affirmative s3k)
        (author :full-affirmative s3t)
        (author :full-affirmative s3f)
        (author :full-affirmative s3g)
        (author :full-affirmative s4d)
        (author :full-affirmative s4q)
        (author :full-affirmative s4t)
        (author :full-affirmative s5t)
        (author :full-affirmative s5g)
        (author :full-affirmative s5bz)
        (author :full-affirmative s5v)
        (author :full-affirmative s6b)
        (author :full-affirmative s7i)
        (author :full-affirmative s7b)
        (author :full-affirmative s8s)
        (author :full-negative s8f)
        (author :full-affirmative s9x)
        (author :full-affirmative s9j)
        (author :full-affirmative s10a)
        (author :full-affirmative s10c)
        (author :full-affirmative s11d)
        (author :full-affirmative s12d)
        (author :neutral-affirmative s12k)
        (author :full-affirmative s13w)
        (author :full-affirmative s13b)
        (author :full-affirmative s14p)
        (author :full-affirmative s14c)
        (author :full-affirmative s15n)
        (author :full-affirmative s15i1)
        (author :full-affirmative s15i2)
        (author :full-affirmative s16i)
        (author :neutral-affirmative s16r)
        (author :full-affirmative s16f)
        (author :partial-affirmative s17g)
        (author :full-affirmative s17z)
        (author :full-affirmative s17x)
        (author :full-affirmative s18k)
        (author :full-affirmative s18b)
        (author :full-affirmative s18sh)
        (author :full-affirmative s19y)
        (author :full-affirmative s19w)
        (author :full-affirmative s20w)
        (author :full-affirmative s21e)
        (author :full-affirmative s21w)
        (author :full-affirmative s21l)
        (author :full-affirmative s22k)
        (author :full-affirmative s23r)
        (author :full-affirmative s23e1)
        (author :full-affirmative s23e2)
        (author :full-affirmative s24r)
        (author :full-affirmative s24i)
        (author :full-affirmative s24n)
        (author :full-affirmative s25r)
        (author :full-affirmative s25i)
        (author :full-negative s25j)
        (author :full-affirmative s25g))
    :coref ((s1cn :same-entity s2cn)
        (s2cn :same-entity s6cn)
        (s6cn :same-entity s8cn)
        (s1p :same-entity s2a)
        (s2a :same-entity s3a)
        (s3a :same-entity s4p)
        (s4p :same-entity s5p)
        (s5p :same-entity s6p)
        (s6p :same-entity s7x)
        (s2z :same-entity s5sys)
        (s9gov :same-entity s19gov)
        (s3w :same-entity s10w)
        (s3pw :same-entity s25w)
        (s12p :same-entity s13p)
        (s13p :same-entity s14bf)
        (s12c :same-entity s13x)
        (s21j :subset-of s21x)
        (s22a :subset-of s22p)
        (s22b :subset-of s22p)))

### The annotator's annotation, run 2

I've looked up the PropBank senses and checked the guidelines for the constructions I needed. Here is the annotation.

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1g / 贞孝)
            :mod (s1j / 节烈))
        :ARG2 (s1z / 种
            :quant 1
            :part-of s1p)
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :temporal (s1ac / 古代)
            :place (s1cu / country :name (s1cn / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2g / 贞孝)
        :mod (s2j / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2e / 衍生-01
            :ARG0 (s2sy / 制度
                :mod (s2z / 旌表
                    :mod (s2q / 贞节))
                :place (s2so / 社会
                    :mod (s2f / 封建)
                    :place (s2co / country :name (s2cn / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3g / 贞孝)
            :mod (s3j / 节烈)
            :mod (s3l / 则))
        :ARG2 (s3r / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :ARG0 (s3w / 女性)
                    :mod (s3y / 守节-00
                        :ARG0 s3w
                        :aspect activity)
                    :mod (s3k / 守孝-00
                        :ARG0 s3w
                        :aspect activity))
                :aspect performance))
        :aspect state)
    :ARG2 (s3f / 看重-01
        :ARG0 (s3c / 社会
            :mod (s3cn / country :name (s3cnn / name :op1 "中国")))
        :temporal (s3e / 时代
            :mod (封建))
        :ARG1 (and
            :op1 (s3o / 贞操
                :possessor (s3wm / 妇女))
            :op2 (s3n / 孝义
                :possessor s3wm))
        :degree intensifier
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4g / 贞孝节烈))
        :ARG2 (s4a / and
            :op1 (贞节)
            :op2 (贞寿)
            :op3 (贞烈)
            :op4 (节孝)
            :op5 (节烈)
            :op6 (等))
        :mod (亦)
        :aspect state)
    :ARG2 (s4r / 不同-01
        :ARG1 (s4e / 事迹
            :mod (生平)
            :possessor (s4ppl / 人士
                :mod (每个)
                :ARG1-of (s4f / 表扬-01
                    :aspect performance)))
        :mod (均)
        :aspect state))

# ::snt 5
# sentence level graph:
(but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5f / 制度
            :mod (s5j / 旌表
                :mod (s5g / 贞节)))
        :temporal (s5k / 早
            :op1 (s5qin / 秦代))
        :mod (已经)
        :aspect state)
    :ARG2 (and
        :op1 (s5t / 追溯-02
            :ARG0 (s5rc / 记载
                :ord (ordinal-entity :value 1)
                :topic (s5p / 牌坊
                    :mod (s5gg / 贞孝)
                    :mod (s5jj / 节烈)))
            :ARG1 (s5ming / 明代)
            :aspect performance)
        :op2 (s5x / 得到-01
            :ARG0 s5p
            :ARG1 (s5bao / 保证
                :mod (s5fa / 法制))
            :temporal (s5nj / 年间
                :op1 s5ming)
            :mod (亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6g / 贞孝)
        :mod (s6j / 节烈))
    :temporal (s6t / 代
        :quant 2
        :mod (明清))
    :place (s6pl / 地
        :mod (各)
        :part-of (s6cn / country :name (s6cnn / name :op1 "中国")))
    :mod (大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7r / 拨发-01
        :ARG0 (s7g / 当局
            :mod (政府))
        :ARG1 (s7y / 银两)
        :purpose (s7b / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7gg / 贞孝)
                :mod (s7jj / 节烈))
            :aspect process)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7k / 种
        :quant 1
        :part-of (s7f / 方法
            :quant 3
            :unit (s7u / 种)
            :purpose (s7bb / 表扬-01
                :ARG0 (s7cc / 朝廷)
                :ARG1 (s7ff / 旌表
                    :mod (s7gq / 贞节))
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-reason-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8q / 当局
            :mod (清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8di / 地
            :mod (各)
            :part-of (s8c / country :name (s8n / name :op1 "中国")))
        :temporal (s8z / 之后)
        :aspect performance)
    :ARG2 (s8d / 达不到-00
        :ARG1 (s8e / 效果
            :ARG0-of (s8w / 彰显-01
                :ARG1 (and
                    :op1 (s8sj / 守节-00
                        :aspect activity)
                    :op2 (s8sx / 守孝-00
                        :aspect activity))
                :aspect state))
        :reason (s8y / 有限-01
            :ARG1 (s8m / 数目
                :possessor (s8bl / 银两
                    :purpose (s8ka / 建-01
                        :ARG1 (s8pp / 牌坊)
                        :aspect performance)))
            :aspect state)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 实行-01
    :ARG0 (s9g / government-organization :name (s9gn / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9t / 旌表
        :mod (s9tg / 贞节))
    :mod (仍)
    :temporal (s9h / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9cu / country :name (s9cun / name :op1 "中华民国"))
            :aspect performance))
    :aspect performance)

# ::snt 10
# sentence level graph:
(but-91
    :ARG1 (s10x / implicit-predicate)
    :ARG2 (s10c / 冲击-01
        :ARG1 (s10h / 习惯
            :mod (s10f / 风俗)
            :topic (s10g / 贞节)
            :ARG1-of (s10r / 恪守-01
                :ARG0 (s10w / 女性)
                :aspect state))
        :reason (s10i / 引发-01
            :ARG0 (s10n / 运动
                :mod (新文化))
            :ARG1 (and
                :op1 (s10j / 解放-01
                    :ARG1 s10w
                    :aspect performance)
                :op2 (s10k / 倡议-01
                    :ARG1 (平等
                        :mod (男女))
                    :aspect performance))
            :aspect performance)
        :temporal (之后)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization :name (s11gn / name :op1 "国民" :op2 "政府"))
    :ARG1 (s11t / 旌表
        :mod (s11tg / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12i / 发现-01
    :ARG0 (s12b / 文物局
        :place (s12cy / county :name (s12cyn / name :op1 "衡阳县")
            :place (s12pv / province :name (s12pvn / name :op1 "湖南省")
                :place (s12cn / country :name (s12cnn / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12p / 牌坊
        :mod (s12g / 贞孝)
        :mod (s12j / 节烈)
        :mod (最后)
        :quant 1
        :unit (s12u / 座)
        :ARG1-of (s12e / 存在-01
            :ARG0 s12cn
            :aspect state)
        :ARG1-of (s12f / 考证-01
            :ARG1 (s12tm / 时间)
            :aspect performance))
    :manner (s12k / 考查-01
        :ARG0 s12b
        :ARG1 s12p
        :aspect performance)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(and
    :op1 (s13a / 位于-01
        :ARG0 (s13p / 牌坊
            :quant 1
            :unit (s13u / 座))
        :ARG1 (s13vl / human-settlement :name (s13vln / name :op1 "柳树" :op2 "村")
            :part-of (s13tw / human-settlement :name (s13twn / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (该))))
        :aspect state)
    :op2 (s13b / 建-01
        :ARG0 (s13vm / 村民
            :mod (当地))
        :ARG1 s13p
        :affectee (s13q / individual-person
            :name (s13qn / name :op1 "廖黄氏")
            :mod (s13wd / 寡妇
                :ARG0-of (s13g / 守节-00
                    :aspect activity)))
        :temporal (s13d / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(and
    :op1 (s14a / 放上-01
        :ARG1 (s14s / 石匾)
        :place (s14u / 上
            :op1 (s14b / 牌坊))
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14c / 字
            :quant 4
            :topic (string-entity :value "节励松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14wx / individual-person
                    :name (s14wxn / name :op1 "徐世昌")
                    :ARG1-of (have-org-role-91
                        :ARG2 (s14cn / country :name (s14cnn / name :op1 "中华民国"))
                        :ARG3 (s14zt / 总统
                            :mod (大)
                            :ord (ordinal-entity :value 2))))
                :aspect performance))
        :place (s14sh / 上
            :op1 s14s)
        :mod (则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(but-91
    :ARG1 (s15d / 不同-01
        :ARG1 (s15f / 形式
            :mod (建筑)
            :ARG1-of (s15y / 因应-01
                :ARG1 (s15g / 地区
                    :mod (各))
                :aspect performance))
        :mod (略)
        :aspect state)
    :ARG2 (and
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (形式
                :mod (牌楼))
            :mod (一般)
            :aspect state)
        :op2 (s15j / identity-91
            :ARG1 (建筑
                :mod (少数))
            :ARG2 (形式
                :mod (墓碑))
            :mod (则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (大)
            :ARG1-of (s16y / 常用-01
                :place (上面)
                :aspect state))
        :ARG2 (and
            :op1 (钦)
            :op2 (旌)
            :op3 (节)
            :op4 (孝)
            :op5 (等))
        :aspect state)
    :op2 (or
        :op1 (s16r / 记载-01
            :ARG1 (事迹
                :mod (资料
                    :mod (相))
                :topic (节妇))
            :place (下
                :op1 s16z)
            :aspect performance)
        :op2 (s16f / 附-01
            :ARG1 (and
                :op1 (对联)
                :op2 (诗句)
                :mod (相关))
            :place (侧
                :quant 2)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17g / 得到-01
    :ARG0 (s17p / 牌坊
        :mod (贞孝节烈))
    :ARG1 (s17k / 准许-01
        :ARG0 (官方)
        :ARG1 s17p
        :ARG2 (s17b / 兴建-01
            :ARG1 s17p
            :aspect process)
        :aspect performance)
    :aspect performance)

# ::snt 18
# sentence level graph:
(consecutive
    :op1 (s18a / 掌控-01
        :ARG0 (s18o / 官
            :mod (地方))
        :ARG1 (s18pr / 程序
            :ARG1-of (s18jz / 建造-01
                :aspect performance))
        :aspect state)
    :op2 (s18b / 报告-01
        :ARG0 s18o
        :ARG2 (s18du / 督抚
            :mod (直省))
        :temporal (后
            :op1 (s18c / 查访-01
                :ARG0 s18o
                :aspect performance))
        :aspect performance)
    :op3 (s18d / 上报-01
        :ARG0 s18o
        :ARG1 (s18e / 奏请-00
            :ARG1 (旌表)
            :aspect performance)
        :ARG2 (s18gl / government-organization :name (s18gln / name :op1 "礼部"))
        :aspect performance))

# ::snt 19
# sentence level graph:
(and
    :op1 (s19a / 允许-01
        :ARG0 (s19g / government-organization :name (s19gn / name :op1 "北洋" :op2 "政府"))
        :ARG1 (and
            :op1 (s19r / 人
                :ARG1-of (s19x / 褒扬-01
                    :aspect performance))
            :op2 (家属)
            :op3 (s19tx / 同乡))
        :ARG2 (and
            :op1 (s19b / 建-01
                :ARG0 s19tx
                :ARG1 (坊)
                :affectee s19r
                :aspect performance)
            :op2 (s19c / 立-01
                :ARG0 s19tx
                :ARG1 (碑)
                :affectee s19r
                :aspect performance))
        :temporal (s19t / 时期
            :mod s19g)
        :aspect performance)
    :op2 (s19d / 撰写-01
        :ARG0 (官员
            :mod (地方))
        :ARG1 (碑文)
        :mod (亦)
        :mod (亲)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 撰写-01
    :ARG0 (s20q / individual-person
        :name (s20qn / name :op1 "黄绶")
        :ARG1-of (have-org-role-91
            :ARG2 (s20ch / 检察厅
                :mod (高等)
                :place (s20pv / province :name (s20pvn / name :op1 "四川")))
            :ARG3 (s20zh / 检察长)))
    :ARG1 (s20by / 碑文)
    :affectee (s20x / individual-person
        :name (s20xn / name :op1 "牛萧福贞")
        :mod (寡妇
            :ARG0-of (s20b / 惨死-01
                :place (s20cd / city :name (s20cdn / name :op1 "成都"))
                :aspect performance)))
    :temporal (s20t / date-entity
        :year 1924
        :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(and
    :op1 (s21a / exist-91
        :ARG1 (内
            :op1 (地区
                :mod (台金)))
        :ARG2 (s21p / 牌坊
            :quant (至少
                :op1 10)
            :unit (座)
            :mod (贞孝)
            :mod (节烈))
        :aspect state)
    :op2 (s21b / 列为-01
        :ARG1 (s21j / 坊
            :mod (节孝)
            :mod (母
                :possessor (s21q / individual-person
                    :name (s21qn / name :op1 "邱良功")))
            :ARG0-of (s21c / 位于-01
                :ARG1 (s21cy / county :name (s21cyn / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (古迹
            :mod (国定))
        :mod (更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 包括-01
    :ARG0 (s22b / 牌坊
        :mod (其他)
        :ARG1-of (s22e / 有名-01
            :aspect state))
    :ARG1 (and
        :op1 (s22o1 / 坊
            :mod (贞孝)
            :topic (s22n1 / individual-person :name (s22nn1 / name :op1 "林氏"))
            :ARG0-of (s22c / 位于-01
                :ARG1 (s22cd / city-district :name (s22cdn / name :op1 "大甲" :op2 "区")
                    :part-of (s22ct / city :name (s22ctn / name :op1 "台中市")))
                :aspect state))
        :op2 (s22o2 / 坊
            :mod (节孝)
            :topic (s22n2 / individual-person :name (s22nn2 / name :op1 "黄氏"))
            :ARG0-of (s22d / 位于-01
                :ARG1 (s22in / 内
                    :op1 (s22pk / park :name (s22pkn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :place (s22ct2 / city :name (s22ctn2 / name :op1 "台北市"))))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(and
    :op1 (s23a / 根据-01
        :ARG1 (s23b / 报道-01
            :ARG0 (s23n / newspaper :name (s23nn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23t / date-entity
                :year 2013)
            :ARG1 (s23c / exist-91
                :ARG1 (内
                    :op1 (s23cy / city :name (s23cyn / name :op1 "厦门市")
                        :part-of (s23fj / province :name (s23fjn / name :op1 "福建省"))))
                :ARG2 (s23p / 牌坊
                    :quant 11
                    :unit (座)
                    :mod (贞孝)
                    :mod (节烈)
                    :mod (总共))
                :temporal (s23now / 现在)
                :mod (还)
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s23d / exist-91
        :ARG1 (s23hn / province :name (s23hnn / name :op1 "湖南省"))
        :ARG2 (s23q / 牌坊
            :quant (至少
                :op1 1)
            :unit (座)
            :mod (贞孝)
            :mod (节烈))
        :mod (则)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (社会
        :mod (现代))
    :ARG1 (s24c / identity-91
        :ARG1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (贞节))
            :ARG1 (自由
                :possessor (女子))
            :aspect state)
        :ARG2 (糟粕
            :possessor (社会
                :mod (封建)))
        :aspect state)
    :mod (普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / exist-91
    :ARG2 (s25xc / 学者
        :mod (现代)
        :ARG0-of (s25b / 认为-01
            :ARG1 (and
                :op1 (s25c / identity-91
                    :ARG1 (s25q / 牌坊
                        :mod (贞节))
                    :ARG2 (工具
                        :purpose (s25d / 炫耀-01
                            :ARG0 (s25r / 人家
                                :mod (大户)
                                :ARG1-of (s25e / 富有-01
                                    :aspect state))
                            :ARG1 (地位
                                :ARG1-of (s25h / 显赫-01
                                    :aspect state)
                                :possessor s25r)
                            :aspect performance))
                    :mod (其实)
                    :aspect state)
                :op2 (s25f / 进行-01
                    :polarity -
                    :ARG1 (s25g / 关怀-01
                        :ARG0 s25r
                        :ARG1 (妇女
                            :ARG0-of (s25n / 守节-00
                                :aspect activity))
                        :mod (真正)
                        :aspect state)
                    :aspect performance))
            :mod (亦)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1ac)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :before s3e)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s4h)
               (document-creation-time :overlap s4r)
               (document-creation-time :before s5qin)
               (document-creation-time :before s5ming)
               (document-creation-time :before s5e)
               (document-creation-time :before s5t)
               (document-creation-time :before s5x)
               (document-creation-time :before s6t)
               (document-creation-time :before s6b)
               (document-creation-time :before s7q)
               (document-creation-time :before s7r)
               (document-creation-time :before s7i)
               (document-creation-time :before s8z)
               (document-creation-time :before s8s)
               (document-creation-time :before s8d)
               (document-creation-time :before s8h)
               (document-creation-time :before s9b)
               (document-creation-time :before s9r)
               (document-creation-time :before s10c)
               (document-creation-time :before s10i)
               (document-creation-time :before s11e)
               (document-creation-time :before s11f)
               (document-creation-time :before s12d)
               (s12d :overlap s12i)
               (document-creation-time :overlap s12e)
               (document-creation-time :before s13d)
               (s13d :overlap s13b)
               (document-creation-time :overlap s13a)
               (document-creation-time :overlap s14a)
               (document-creation-time :overlap s14k)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16r)
               (document-creation-time :overlap s17g)
               (document-creation-time :before s18a)
               (document-creation-time :before s18b)
               (document-creation-time :before s19t)
               (document-creation-time :before s20t)
               (s20t :overlap s20a)
               (document-creation-time :overlap s21a)
               (document-creation-time :overlap s21b)
               (document-creation-time :overlap s22a)
               (document-creation-time :before s23t)
               (s23t :overlap s23b)
               (document-creation-time :overlap s23now)
               (document-creation-time :overlap s24a)
               (document-creation-time :overlap s25a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s3h)
            (author :full-affirmative s3i)
            (author :full-affirmative s3b)
            (author :full-affirmative s3f)
            (author :full-affirmative s3y)
            (author :full-affirmative s3k)
            (author :full-affirmative s4h)
            (author :full-affirmative s4d)
            (author :full-affirmative s4f)
            (author :full-affirmative s4r)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5x)
            (author :full-affirmative s6b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7r)
            (author :full-affirmative s7b)
            (author :full-affirmative s7bb)
            (author :full-affirmative s8h)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8w)
            (author :full-affirmative s8sj)
            (author :full-affirmative s8sx)
            (author :full-affirmative s8y)
            (author :full-affirmative s9r)
            (author :full-affirmative s9b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10i)
            (author :full-affirmative s10r)
            (author :full-affirmative s10j)
            (author :full-affirmative s10k)
            (author :full-affirmative s11f)
            (author :full-affirmative s11e)
            (author :full-affirmative s12i)
            (author :full-affirmative s12e)
            (author :neutral-affirmative s12f)
            (author :full-affirmative s12k)
            (author :full-affirmative s13a)
            (author :full-affirmative s13b)
            (author :full-affirmative s13g)
            (author :full-affirmative s14a)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15j)
            (author :full-affirmative s15y)
            (author :full-affirmative s16i)
            (author :full-affirmative s16y)
            (author :neutral-affirmative s16r)
            (author :full-affirmative s16f)
            (author :partial-affirmative s17g)
            (author :full-affirmative s17k)
            (author :neutral-affirmative s17b)
            (author :full-affirmative s18a)
            (author :full-affirmative s18b)
            (author :full-affirmative s18c)
            (author :full-affirmative s18d)
            (author :full-affirmative s18e)
            (author :full-affirmative s19a)
            (author :full-affirmative s19x)
            (author :full-affirmative s19b)
            (author :full-affirmative s19c)
            (author :full-affirmative s19d)
            (author :full-affirmative s20a)
            (author :full-affirmative s20b)
            (author :full-affirmative s21a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21c)
            (author :full-affirmative s22a)
            (author :full-affirmative s22e)
            (author :full-affirmative s22c)
            (author :full-affirmative s22d)
            (author :full-affirmative s23a)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s23d)
            (author :full-affirmative s24a)
            (author :full-affirmative s24b)
            (author :full-affirmative s24c)
            (author :full-affirmative s25a)
            (author :full-affirmative s25b)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s25e)
            (author :full-affirmative s25h)
            (author :full-affirmative s25g)
            (author :full-affirmative s25n)
            (author :full-negative s25f))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8pp)
            (s7g :same-entity s8q)
            (s1cu :same-entity s2co)
            (s2co :same-entity s3cn)
            (s3cn :same-entity s6cn)
            (s6cn :same-entity s8c)
            (s5j :same-entity s9t)
            (s9t :same-entity s11t)
            (s3w :same-entity s10w)
            (s9g :same-entity s19g)
            (s12p :same-entity s13p)
            (s12cy :same-entity s13x)
            (s12pv :same-entity s23hn)
            (s13p :same-entity s14b)
            (s14b :same-entity s17p)
            (s24p :same-entity s25q)
            (s21j :subset-of s21p)
            (s22o1 :subset-of s22b)
            (s22o2 :subset-of s22b)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; and :op2 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 文化 :mod 古代; 产物 :place country
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 制度 :mod 旌表; 旌表; 旌表 :mod 贞节
  you have, the gold does not: identity-91 :aspect state; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :mod 旌表-00; 旌表-00
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节 ... (3 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :aspect state; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 守节-01; 守节-01; 守节-01 :aspect performance; 守节-01 :ARG0 女性; 行为 :mod 守孝-00; 守孝-00; 守孝-00 :aspect performance ... (6 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 区分-01 :ARG1 牌坊; 牌坊; 牌坊 :mod and; and :op1 贞节; 贞节; and :op2 贞寿; 贞寿; and :op3 贞烈 ... (20 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :aspect performance; 区分-02 :mod None; None; 区分-02 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod s4x节烈; s4x节烈; 区分-02 :ARG2 and; and :op1 None; None ... (19 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91; but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 旌表; 存在-01 :temporal 秦代; 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive ... (18 more)
  you have, the gold does not: have-concession-91; have-concession-91 :ARG1 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod None; None; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 追溯-02 :ARG1 s5date-entity; s5date-entity; s5date-entity :era 代 ... (35 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 大肆
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :temporal 代; 代 :quant 2; 代 :mod None; None; 代 :mod None; None; 兴建-01 :place 地; 地; 地 :mod None; None ... (3 more)
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod 当局; 拨发-01 :purpose 兴建-01; 兴建-01; 兴建-01 :ARG1 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中 ... (15 more)
  you have, the gold does not: identity-91 :aspect state; 拨发-01 :aspect performance; 拨发-01 :ARG0 当局; 当局 :mod None; None; 银两 :purpose None; None; None :aspect performance; None :ARG1 牌坊; 牌坊 :mod None; None; 牌坊 :mod None; None; 拨发-01 :temporal 代 ... (17 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 清代; 设立-01 :ARG1 节孝祠; 节孝祠; 设立-01 :place country; country :quant 各; 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01 :ARG0 数目 ... (21 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 设立-01 :temporal None; None; 当局 :temporal 代; 代; 代 :name name; name :op1 "清"; 设立-01 :ARG1 祠; 祠; 祠 :mod None; None; 设立-01 :place 地; 地 :mod None ... (24 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 实行-01 :mod 仍; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :aspect performance; 实行-01 :mod None; None; 实行-01 :ARG0 政府; 政府; 政府 :mod None; None; 实行-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :ARG1 贞节; 实行-01 :temporal None; None; None :op1 建立-01; 建立-01 :ARG1 country
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 习惯 :mod 风俗; 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :cause and; and ... (13 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 遭到-01; 遭到-01 :temporal None; None; 习惯 :mod None; None; 习惯 :topic None; None; None :aspect performance; None :ARG1 女性; None :ARG2 None; None ... (12 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后; 后
  you have, the gold does not: 废除-01 :ARG0 政府; 政府; 政府 :mod None; None; 废除-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :ARG1 贞节; 废除-01 :temporal None; None; None :op1 执政-01; 执政-01 :ARG0 政府
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (19 more)
  you have, the gold does not: 发现-01 :aspect performance; 发现-01 :ARG0 文物局; 文物局; 文物局 :place county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country ... (30 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 村 :name 柳树; 柳树; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (12 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :quant 1; 牌坊 :unit None; None; 牌坊 :mod None; None; 村 :mod None; None; 镇 :mod None; None; 县 :part 镇; 县; 县 :mod None; None ... (13 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state ... (9 more)
  you have, the gold does not: 放上-01 :place None; None; None :op1 牌坊; None :op1 石匾; 刻-01 :mod None; None; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :topic None; None; None :value "节励松筠"; None :ARG1 字; None ... (13 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 形式 :mod 建筑; 建筑; 同-01 :reason 因应-01; 因应-01 :ARG1 地区; 地区; 地区 :quant 各; 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity - ... (17 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :aspect state; 不同-01 :degree downtoner; 不同-01 :ARG1 形式; 形式 :mod None; None; 不同-01 :cause 因应-01; 因应-01 :aspect performance; 因应-01 :ARG0 形式; 因应-01 :ARG1 None; None; None :mod None ... (17 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and; and :ARG1 identity-91; 字 :mod 大; 大; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝 ... (30 more)
  you have, the gold does not: None; None :op1 identity-91; 字 :quant 4; 字 :mod None; None; 字 :mod None; None; 字 :mod None; None; identity-91 :ARG2 None; None :op1 None; None; None :op2 None; None ... (27 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :aspect performance; 得到-01 :mod 必须; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能 ... (1 more)
  you have, the gold does not: 得到-01 :aspect state; 得到-01 :ARG0 牌坊; 牌坊 :mod None; None; 牌坊 :mod None; None; 准许-01 :aspect state; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 官 :mod 地方; 地方; 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; 督抚 :mod 直省; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 后 ... (11 more)
  you have, the gold does not: consecutive :op1 掌控-01; 官 :mod None; None; 程序 :mod None; None; None :aspect performance; consecutive :op2 报告-01; 督抚 :mod None; None; 报告-01 :temporal None; None; None :op1 查访-01; consecutive :op3 上报-01; 上报-01 :ARG0 官 ... (5 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; and :op1 人; 人; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表 ... (40 more)
  you have, the gold does not: s19andx; s19andx :op1 允许-01; 允许-01 :aspect performance; 允许-01 :temporal 时期; 时期; 时期 :mod 政府; 政府 :mod None; None; 允许-01 :ARG1 None; None; None :op1 None; None; None :ARG1 None; None ... (28 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长; 检察长; have-rel-role-91 :aspect state ... (15 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 检察厅; 检察厅; 检察厅 :mod None; None; 检察厅 :place province; province; province :name name; None :ARG3 None; None; 撰写-01 :ARG1 None; None; 撰写-01 :topic individual-person ... (10 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; 牌坊 :unit 座 ... (18 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 None; None; None :op1 地区; 地区 :mod None; None; exist-91 :ARG2 牌坊; 牌坊 :quant None; None; None :op1 10; 牌坊 :unit None; None; 牌坊 :mod None; None ... (24 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 其他; 其他; 牌坊 :mod 有名; 有名; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; 包括-01 :ARG1 and; and ... (25 more)
  you have, the gold does not: 牌坊 :mod None; None; 牌坊 :mod None; None; 牌坊 :mod None; None; 牌坊 :mod None; None; 包括-01 :ARG1 None; None; None :op1 坊; 坊; 坊 :mod None; 坊 :possessor None ... (25 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈 ... (26 more)
  you have, the gold does not: 报道-01; 报道-01 :aspect performance; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; 报道-01 :ARG1 None; None; None :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :temporal None; None; exist-91 :mod None ... (26 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 社会 :mod 现代; 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 牌坊 :mod 贞节; 贞节; 女子 :possessor 自由; 女子; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊 ... (8 more)
  you have, the gold does not: 认为-01 :aspect performance; 认为-01 :manner None; None; 社会 :mod None; None; 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 束缚-01 :aspect state; 牌坊 :mod None; None; 自由 :possessor None; None; identity-91 :ARG2 None; None ... (3 more)
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG0 学者; 学者; 学者 :mod 现代; 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; identity-91 :ARG2 工具; 工具; 炫耀-01 :instrument 工具; 炫耀-01; 炫耀-01 :ARG0 人家; 人家 :mod 大户 ... (24 more)
  you have, the gold does not: None; None :op1 认为-01; 认为-01 :aspect performance; 认为-01 :mod None; None; 认为-01 :ARG0 None; None; None :mod None; None; 认为-01 :ARG1 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod None ... (26 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 追溯-02(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)) ... (109 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (document-creation-time :overlap 不同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 追溯-02(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (country(s2) :same-entity country(s6)); (牌坊(s5) :same-entity 牌坊(s6)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达到-01(s8)); (author :full-negative 达到-01(s8)); (country(s6) :same-entity country(s8)); (document-creation-time :before 遭到-01(s10)); (实行-01(s9) :before 遭到-01(s10)) ... (42 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 看重-01 :ARG1 and; and; and :op1 贞操; and :op2 孝义; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; 时代 :mod 封建; 封建; have-cause-91 :ARG2 identity-91 ... (9 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 则; 则; 行为 :ARG0 女性; 行为 :mod 守节-00; 守节-00; 守节-00 :ARG0 女性; 守节-00 :aspect activity; 行为 :mod 守孝-00 ... (16 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊; 牌坊 :mod and; and :op1 贞节; 贞节; and :op2 贞寿; 贞寿; and :op3 贞烈; 贞烈; and :op4 节孝 ... (20 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 None; None; and :op2 None; None; and :op3 None; None; and :op4 None; None; and :op5 None ... (17 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91; but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈 ... (11 more)
  you have, the gold does not: None; None :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 旌表 :mod 贞节; 存在-01 :temporal 早; 早 :op1 秦代; 存在-01 :mod None; None; None :ARG2 None; None; None :op1 追溯-02; 追溯-02 :ARG0 记载; 记载 :ord None ... (13 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 大肆
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :temporal 代; 代 :quant 2; 代 :mod None; None; 兴建-01 :place 地; 地; 地 :mod None; None; country :part 地; 兴建-01 :mod None ... (1 more)
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod None; None; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种 ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 拨发-01 :ARG1 银两 ... (19 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod None; None; 设立-01 :place 地; 地 :mod None; None; country :part 地; 设立-01 :temporal 之后; 之后; have-reason-91 :ARG2 达不到-00; 达不到-00; 达不到-00 :ARG1 效果; 彰显-01 :ARG0 效果 ... (16 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :mod 仍; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :mod None; None; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01 :ARG1 贞节; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and; and :op1 解放-01 ... (15 more)
  you have, the gold does not: None; None :ARG1 implicit-predicate; implicit-predicate; None :ARG2 冲击-01; 习惯 :topic 贞节; 恪守-01 :ARG1 习惯; 恪守-01 :ARG0 女性; 冲击-01 :reason 引发-01; 运动 :mod None; None; 引发-01 :ARG1 None; None; None :op1 解放-01; None :op2 倡议-01 ... (6 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民"; name :op2 "政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (15 more)
  you have, the gold does not: 发现-01 :ARG0 文物局; 文物局; 文物局 :place county; county; county :name name; name :op1 "衡阳县"; county :place province; province; province :name name; name; name :op1 "湖南省"; province :place country; country; country :name name ... (23 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and; and :ARG1 位于-01; 牌坊 :quant 这; 这; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county ... (11 more)
  you have, the gold does not: None; None :op1 位于-01; 牌坊 :quant 1; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement ... (14 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01 :place 牌坊; 牌坊 :direction 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二; 第二 ... (7 more)
  you have, the gold does not: None; None :op1 放上-01; 放上-01 :place 上; 上 :op1 牌坊; None :op2 刻-01; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :topic None; None; None :value "节励松筠"; 题写-01 :ARG1 字; None :ARG1 individual-person; None ... (12 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 形式; 形式 :mod 建筑; 建筑; 同-01 :reason 因应-01; 地区 :quant 各; 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有 ... (20 more)
  you have, the gold does not: None; None :ARG1 不同-01; 不同-01; 不同-01 :ARG1 s15x形式; s15x形式; s15x形式 :mod None; None; None :mod None; None; 因应-01 :ARG1 s15x形式; 地区 :mod None; None; 因应-01 :aspect performance; 不同-01 :mod None ... (19 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and; and :ARG1 identity-91; 字 :mod 大; 大; 字 :quant 四; 四; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument ... (29 more)
  you have, the gold does not: None; None :op1 identity-91; 字 :quant 4; 字 :mod None; None; 常用-01 :place None; None; 常用-01 :aspect state; identity-91 :ARG2 None; None :op1 None; None; None :op2 None; None; None :op3 None ... (30 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: 得到-01 :ARG0 牌坊; 牌坊 :mod None; None; 准许-01 :ARG0 None; None; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 官 :mod 地方; 地方; 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive; consecutive :ARG1 报告-01; 督抚 :mod 直省; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后 ... (7 more)
  you have, the gold does not: None; None :op1 掌控-01; 官 :mod None; None; 建造-01 :ARG1 程序; 建造-01; 建造-01 :aspect performance; None :op2 报告-01; 督抚 :mod None; None; 报告-01 :temporal None; None; None :op1 查访-01; None :op3 上报-01 ... (4 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG0 政府; 政府; 允许-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; and :op1 人; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节 ... (33 more)
  you have, the gold does not: None; None :op1 允许-01; 允许-01 :ARG0 government-organization; 允许-01 :ARG1 None; 允许-01 :ARG2 None; 允许-01 :temporal 时期; 时期; 时期 :mod government-organization; 允许-01 :aspect performance; None :op1 人; None :op2 None; None; None :op3 同乡; None :op1 建-01 ... (25 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name ... (10 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 检察厅; 检察厅; 检察厅 :mod None; None; 检察厅 :place province; province; province :name name; None :ARG3 检察长; individual-person :mod None; None; 惨死-01 :ARG0 None; 惨死-01 :place city ... (5 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and; and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝 ... (15 more)
  you have, the gold does not: None; None :op1 exist-91; exist-91 :ARG1 None; None; None :op1 None; None; None :mod None; None; exist-91 :ARG2 牌坊; 牌坊 :quant None; None; None :op1 10; 牌坊 :unit None; None ... (22 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 其他; 其他; 牌坊 :mod 有名; 有名; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; 包括-01 :ARG1 and; and ... (15 more)
  you have, the gold does not: 牌坊 :mod None; None; 有名-01 :ARG1 牌坊; 有名-01; 有名-01 :aspect state; 包括-01 :ARG1 None; None; None :op1 坊; 坊; 坊 :mod None; None; 坊 :topic individual-person; 位于-01 :ARG0 坊; 位于-01 ... (22 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :unit 座 ... (22 more)
  you have, the gold does not: None; None :op1 根据-01; 根据-01; 根据-01 :ARG1 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; 报道-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 None; None; None :op1 city ... (29 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01 :ARG0 社会; 社会; 社会 :mod 现代; 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 牌坊 :mod 贞节; 贞节; 束缚-01 :ARG1 自由; 自由; 女子 :possessor 自由 ... (12 more)
  you have, the gold does not: 认为-01 :ARG0 None; None; None :mod None; None; None :mod None; None; 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 牌坊 :mod None; None; 束缚-01 :ARG1 None; None; None :possessor None; None ... (6 more)
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 学者 :mod 现代; 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; identity-91 :ARG2 工具; 工具; 炫耀-01 :instrument 工具; 人家 :mod 大户; 大户; 人家 :mod 富有; 富有; 炫耀-01 :ARG1 地位 ... (21 more)
  you have, the gold does not: exist-91; exist-91 :ARG2 学者; 学者 :mod None; None; 认为-01 :ARG1 None; None; None :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod None; None; identity-91 :ARG2 None; None; None :purpose 炫耀-01 ... (29 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)) ... (104 more)
  you have, the gold does not: (document-creation-time :before 古代(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :before 时代(s3)); (document-creation-time :overlap have-reason-91(s3)); (author :full-affirmative have-reason-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-00(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (document-creation-time :overlap have-reason-91(s4)); (document-creation-time :overlap 不同-01(s4)); (author :full-affirmative have-reason-91(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 表扬-01(s4)); (author :full-affirmative 不同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 秦代(s5)); (document-creation-time :before 明代(s5)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (document-creation-time :before 代(s6)); (牌坊(s5) :same-entity 牌坊(s6)); (country(s3) :same-entity country(s6)) ... (75 more)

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
