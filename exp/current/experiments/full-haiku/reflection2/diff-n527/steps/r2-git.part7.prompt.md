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
- 因此 between two clauses, 由于 / 因为 … 所以, and A 致使 B, when the cause physically brings the result about → (have-cause-91 :ARG1 result :ARG2 cause). Never 致使-01 / 导致-01 for this. When an agent acts or decides because of something (当局 认为 X ， 因此 加入 条款; 有见于 X ， 公司 改革; a plan that falls through because a party changed its mind), use (have-reason-91 :ARG1 result :ARG2 motive) as the root. 由于 … 缘故 → :cause (缘故 …) on the main event.
- Write each graph once and finish it, for every sentence of the document. Never write drafts, prose notes between graphs ("Note: … should be removed"), disclaimers that the output is unfinished, `?` marks on roles (`:ARG?`, `:ARG1-of?`, `:name?`), placeholders or `...`. If something is wrong, fix it in the graph itself.
  - Never write `:modal-strength` inside a graph. Run 2 did it on every event again. Modality goes only in the document-level :modal triples.
  - Never reuse a variable from an earlier sentence (run 2 wrote s21g in sentence 22). Make a new node in each sentence and link it by :coref.
- Never invent relations or concepts. Seen and wrong: `:location`, `:poss`, `:domain`, `:ability`, `:week`, `:ref`, `:time-after`, `:same-event-as`, `:mod-also`, `:quote-of`, `:quant-group`, `:destination` (use :goal or :ARG2), `:coord` (use and), `coordinate-entity`, `hospital` (write 医院). Use :place for locations and :possessor for possessors.
  - Never write a role with no child, and never a variable that is not defined.
  - Never use `and-contrast` for 但 / 可是 / 但是 / 却. Use but-91. Never write contrast-91 or a 但-00 / 可是-00 node.
- Named persons and characters are ALWAYS individual-person, never person. Both runs wrote person for every named character, in 60+ sentences, and lost a triple each time.
- A pronoun (他 / 她 / 其) that refers to a named or individual human is ALSO individual-person: (individual-person :refer-person 3rd :refer-number singular). Doc 13 gold did this in every sentence; both runs wrote person and lost ~30 triples. person is only for 我们 / 你们 and other non-specific humans.
  - 他们 / 她们 → (person :refer-person 3rd :refer-number plural), never group.
  - 二人 → (人 :quant 2).
- Use the Chinese words exactly as written for every concept. Never translate them into English.
  - Wrong forms seen in practice: player (write 玩家), year (write 年), many (write 很多), after, before, concert, audience, police, media, people, child, money, pound, dollar, day, recent, now, plan, school, time, place, person (for 人).
  - Common nouns such as 玩家, 主角, 真凶, 犯人 are plain nodes. Never give them :name and never make them a person with a name.
  - Named-entity type words (game, newspaper, company, city) are only for nodes that have :name. A plain 游戏 stays 游戏.
  - Units are Chinese words: (temporal-quantity :quant 3 :unit (天)); likewise 小时, 分钟, 公里, 美元, 英镑, 年.
- Ages keep the unit 岁: 13 岁 的 于海 → (individual-person … :age (temporal-quantity :quant 13 :unit (岁))). 16 岁 以下 → :age (以下 :op1 (temporal-quantity :quant 16 :unit (岁))). 70 多岁 → :age (多 :op1 70). 未满 15 岁 → (满-02 :polarity - :ARG0 person :ARG1 (temporal-quantity :quant 15 :unit (岁))).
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
- Never merge tokens either: one op per token. Brackets 《 》 go in the name only for game titles (game "《" "名" "侦探" … "》"). For newspapers, magazines, laws and articles, leave the brackets out: 《 解放军报 》 → (newspaper "解放军报"); 《 中华 人民 共和国 国歌 法 》 → (law "中华" "人民" "共和国" "国歌" "法").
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
- X 等 人 / X 等 一行 人 / X 等人, and any list ending in 等 followed by a head noun (粤语 、 国语 和 旁遮普语 等 语言) → (head :ARG2-of (include-91 :ARG1 (and :op1 X … :opN (等)))).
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
- 但 / 但是 / 可是 / 不过 / 然而 → `but-91` (:ARG1 first clause, :ARG2 the 但 clause). When a sentence opens with 但 / 然而, the contrast is with the previous sentence: write no but-91, even if the sentence has several clauses, and join those clauses with and / have-reason-91 as usual. Never write (implicit-predicate) as a filler argument.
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
- 有 with a whole or object as subject → have-91: 头盔 的 正面 有 一面 荧幕 → (have-91 :ARG1 (头盔) :ARG2 (荧幕 …) :place (正面)). 在 PLACE 有 一种 习俗 → (have-91 :ARG1 (习俗 :quant 1 :unit (种)) :place (民间 …)). 刻有 → (刻有-01 :ARG1 coin :ARG2 image). A place or body-part subject → exist-91: 整个 高密 只有 8 个 名额 → (exist-91 :ARG1 (city 高密) :ARG2 (名额 …) :mod (只)); 肺部 有 钙化点 → exist-91; 国歌 中 有 X → (exist-91 :ARG1 (中 :op1 国歌) :ARG2 X).
  - 发现 自己 在 Y → (发现-01 :ARG1 (have-location-91 :ARG1 self :ARG2 Y)).
- Negation: 不 / 没 / 未 → `:polarity -` on the event, plus (author :full-negative e).
- Pronouns:
- 他 / 她 → (individual-person :refer-person 3rd :refer-number singular). 我们 → (person :refer-person 1st :refer-number plural). 其 / 这 (event or thing) → (thing :refer-number singular :refer-person 3rd).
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
- With a date: (document-creation-time :before date-entity), then (date-entity :contained e) when the event lies inside that day, dayperiod or hours (8 日 被 淹没; 两小时 内 发出; 星期五 下午 受伤). With a year or month (2008 年 当选; 1969 年 10 月 招生), or when the event goes on past the date, write (date-entity :overlap e). The gold used :contained about 8 times in doc 8 and :overlap for years and months in doc 13.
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
- Write the variable the moment you open a parenthesis: type `(s4x / ` before the concept, every time. Run 1 of doc 13 even wrote root predicates bare (`(开始-01`, `(接触-01`, `(分配-01`, `(掌握-01`), which lost the whole sentence. Bare `(and`, `(consecutive`, `(have-reason-91`, `(but-91` roots and bare leaves such as `:mod (全部)` or `:unit (位)` lose the node and every triple under it. When the graph is finished, scan it once for any `(` not followed by `s<number>`. Write the document-level triples by copying variables from the finished graphs: run 1 of doc 13 pointed at s14kai, s15jc, s16f, s22j, s27t and s28b, none of which existed.
- Armies: 以色列 国防军 → (armed-organization :name (name :op1 "国防军")) with country 以色列 as its possessor. 以军 → (军队) with country 以色列 as its possessor. Never `military`. NGOs and UN agencies (世界 中央 厨房, 联合国 … 处) → international-organization.
- An ordinal with a classifier keeps the classifier inside the ordinal-entity: 第一 辆 汽车 → (汽车 :ord (ordinal-entity :value 1 :unit (辆))); 第三次 袭击 → (袭击-01 :ord (ordinal-entity :value 3 :unit (次))).
- X 前 / 后 + a duration: 事发 前 3 天 → (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01))); 空袭 发生 前 一 小时 → (temporal-quantity :quant (一) :unit (小时) :mod (前 :op1 (发生-01 …))).
- Numerals written in Chinese characters stay as nodes: 一种 牌坊 → (牌坊 :quant (一) :unit (种)); 明清 二代 → (明清 :quant (二) :unit (代)); 四 大 字 → (字 :quant (四)); 前 两天 → :quant (两). Numbers written in Arabic digits stay digits.
- Eras and dynasties (古代, 封建 时代, 清代, 民国 十三 年) → :era (清代) on the event or entity, as plain nodes. No date-entity and no named 代.
- 工作 人员 → (人员 :ARG0-of (工作-01)). Agent nouns 工作者, 幸存者, 遇难者 and 援助者 stay whole: never (者 :ARG0-of …) for them.
- Document-level triples point only at variables defined in a graph, and the temporal and modal triples only at event nodes (predicates, -91 rolesets). Never at an organization, country or person node, and never at a bare sentence label such as s16.
- Languages are named entities: 普通话 / 粤语 / 国语 / 韩语 / 越南语 / 中文 / 英语 → (language :name (name :op1 "普通话")). 以 普通话 广播 → (广播-01 :medium (language …)). X语 节目 / 中文 电视台 → (节目 :medium (language …)). Never a plain node, and never :manner or :instrument for a language.
- TV stations, channels run as businesses, and media groups (城市 电视, 新 时代 集团) → company, never organization. Regulators (CRTC, 委员会) → government-organization. An abbreviation in parentheses is never part of the name: 加拿大 视讯 委员会 （ CRTC ） → (government-organization :name (name :op1 "加拿大" :op2 "视讯" :op3 "委员会") :ARG1-of (identity-91 :ARG2 (organization :name (name :op1 "CRTC")))).
- Regions: 大 温哥华 地区 → (local-region :name (name :op1 "大" :op2 "温哥华" :op3 "地区")), nested as (city :part-of (local-region :part-of (province))). 台湾, 中国 大陆, 加东, 加西 → country-region.
- 该 N / 此 N → (N :mod (该)) / (N :mod (此)): 该台 → (台 :mod (该)), 此 限制 → (限制 :mod (此)). Never a thing pronoun for these. X 的 N (possession) → :possessor, never :part-of.
- Descriptions of what a station, service or organization regularly does (广播, 播放 节目, 服务 社群, 担任 主播, 接收, 回放, 每天 播放) → :aspect habitual, not activity or state. Single historical acts (创办, 获 牌照, 迁至, 申请) stay performance.
- Compound verbs that PropBank lacks are split into their verbs, never -00: 启播 → (启-01 :ARG0 station :ARG1 (播-01)); 获批 → (批-01 :ARG1 (申请)); 批予 → (批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient)). 追溯 至 X → (追溯-02 :ARG0 thing :ARG1 X).
- Office titles always go through have-org-role-91, with the title node as ARG3: 全国 政协 委员 → (委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name (name :op1 "全国" :op2 "政协")))). Likewise 主席 / 理事 / 团长 / 副 团长 (+ :mod 副) / 演奏员 / 指挥 / 总监 / 常委 / 评委 / 执委. When several titles share one organisation, reuse the role node (:ARG3-of s2h). Never (委员 :mod 政协) or (团长 :part-of org).
- Name organisations and events in full: 解放军 军乐团 → armed-organization "解放军" "军乐团"; 中国 音乐家 协会 管乐 学会 → association with all five tokens; 南昌 国际 军乐 节 / 中国 青岛 青少年 管乐 夏令营 → festival with all tokens; a quoted named show (“中国 首届 … 展演”) → show; a named prize (北京 十大 杰出 青年) → award; 音乐 周报 → magazine. Never break such a name into :mod chains.
- Adverbs stay as nodes, worded exactly as written: 曾 → :mod (曾); 多次 → :frequency (多次), one node, never (次 :quant 很多); 从小 → :temporal (从小); 连续 → :mod (连续); 当时 → :temporal (当时); 更多 → :quant (更多); 许多 → :quant (许多). Run 1 of doc 13 wrote 很多 for both 更多 and 许多.
- Senses seen in doc 13: 通过 体检 / 政审 (pass a test) → 通过-03 (:ARG0 passer, :ARG1 test); 通过 a law → 通过-01; 提案 as the proposal → (提案-01 :ARG0 proposer :ARG1 content); 为 国歌 立法 → (立法-01 :affectee (国歌)); 满 N 岁 → 满-02.
- A span X 年 至 Y 年 (月) 间 → :duration (间 :op1 (date-entity X) :op2 (date-entity Y)), or (between :op1 … :op2 …). Never :temporal, and never an and or 至 node. A bio sentence that strings descriptions (于海 ， 山东 日照 人 ， … 指挥家 ， 国家 一级 指挥 ， … 毕业 于 …) → (and :op1 (identity-91 :ARG1 X :ARG2 (人 :place …)) :op2 (identity-91 … 指挥家) … :opN 毕业-01 …), one identity-91 per description.

## Edits so far (most recent last)

- applied add: Runs dropped 大/地区 and typed 台湾 and 中国大陆 as country
- applied add: Run 1 used a thing pronoun for 该台; run 2 used :part-of for 的 throughout
- applied add: Gold marked all broadcast and schedule events habitual; both runs used activity or state
- applied add: Runs wrote 启播-00, 获批-00 and 批予-00; the gold splits them
- applied modify: Gold doc 12 used have-reason-91 three times for an agent's motive (因此, 有见于); the old note forbade it
- applied modify: In s16 both runs built a but-91 from a sentence-initial 然而; the gold has none
- applied modify: Gold used include-91 for 等 语言; runs used :example or :mod
- applied modify: Run 1 of doc 12 wrote caveats instead of fixes and left :ARG? and :name? in the graphs
- applied modify: Gold doc 13 types 他 as individual-person throughout
- applied modify: Old line contradicted gold doc 13
- applied modify: Gold and guidelines use temporal-quantity for :age; runs dropped 岁
- applied add: Gold doc 13 reified every title (~20 times); runs used :mod/:part-of
- applied add: Both runs split named organisations/events into :mod nodes in doc 13
- applied modify: Gold doc 13 omitted brackets in 4 newspaper/law/magazine names
- applied modify: Gold doc 13 used exist-91 for place subjects 3 times; runs wrote have-91
- applied add: Runs dropped or rewrote these adverbs throughout doc 13
- applied add: Runs used 通过-01 for tests and a plain 提案 noun
- applied add: Gold doc 13 sentences 1, 2 and 20; runs used :temporal and dropped the descriptions
- applied modify: Gold doc 13 linked year and month dates with :overlap
- applied modify: Run 1 of doc 13 had bare roots and pointed triples at undefined variables

The practice material is given to you in 11 parts; this is part 7. The current notes already hold what you wrote from the earlier parts.

## Practice document 14 (zh-t0006)

The document, one sentence per line: the sentence number, a tab, its words.

1	天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播
2	本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行
3	本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取代 迈可·寇斯 在 常座 评审 的 位置 ， 而 提姆·冈恩 却 为 设计师 的 指导 顾问
4	本季 有 16 位 设计师 争取 冠军 的 头衔
5	而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 科技 和 设备 、 由 欧莱雅 提供 的 十万美元 创业金 ， 以及 获得 在 罗德与泰勒 销售 其 设计 的 成衣 的 机会
6	而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元
7	16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队
8	本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装
9	每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
10	每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ， 而 本次 挑战 并 会 采用 3名 女模特儿 和 2名 男模特儿
11	每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计 并会 作为 SPiN 的 工作 制服
12	两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍摄 电视广告 的 礼服 和 2 款 用作 出席 香水 发布会 的 礼服
13	每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 海迪 并 分别 会 穿着 两款 优胜 设计 拍摄 电视广告 和 出席 香水 发布会
14	每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列
15	每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
16	鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layana 和 Stanley
17	而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle
18	剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙
19	本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并 会 以 投票 方式 投选 其 心爱 设计
20	而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权
21	设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， 并 运用 其 布料 设计 一款 前卫派 时装 和 一款 成衣
22	每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品
23	而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元
24	剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战 会 有 缝纫 助手 协助 设计师 完成 作品 ， 而 缝纫 助手 却 为 早前 被 淘汰 的 设计师
25	本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品
26	而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上
27	设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装
28	而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 纽约市 找寻 灵感
29	而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品
30	本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师
31	剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲自 拜访 和 指导 四强 设计师 ， 而 设计师 回到 纽约 后 并 会 有 缝纫 助手 协助 设计师 完成 设计
32	但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选出 能够 晋身 时装周 的 设计师
33	三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ， 最后 在 时装周 展示 其 时装 系列
34	最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军
35	本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事

### The annotator's annotation, run 1

The document is annotated below, after both tool lookups. Two limits to note up front: the PropBank lookups did not cover every verb (I used 进行-04 for 以…形式进行 as the notes prescribe, and 担任-01, 前往-01, 来到-01, 点出-01 and 投选-00 without checking), and 晋身 is not in PropBank, so it is 晋身-00. Several long clauses are simplified where the structure was unclear.

# ::snt 1
# sentence level graph:
(s1b / 首播-01
    :ARG0 (s1u / country
        :name (s1n2 / name :op1 "美国"))
    :ARG1 (s1s / broadcast-program
        :name (s1n / name :op1 "天桥" :op2 "骄子")
        :part (s1q / 季
            :ord (s1o / ordinal-entity :value 11))
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 节目
                :mod (s1c / 竞赛
                    :mod (s1r / 实境))
                :topic (s1d / 设计-01
                    :ARG1 (s1f / 时装)))
            :aspect state))
    :temporal (s1dt / date-entity :year 2013 :month 1 :day 24)
    :aspect performance)

# ::snt 2
# sentence level graph:
(and
    :op1 (s2y / 有别于-00
        :ARG1 (s2b / 季
            :mod (本))
        :ARG2 (s2p / 季
            :mod (以往)
            :mod (各))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2b
        :ARG2 (s2t / 赛季
            :mod (团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2c / 挑战赛
            :mod (所有))
        :manner (s2f / 形式
            :mod (s2q / 队制))
        :aspect performance))

# ::snt 3
# sentence level graph:
(and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人
            :mod (s3s / 季
                :mod (本)))
        :ARG2 (s3p / individual-person
            :name (s3n / name :op1 "海蒂" :op2 "·" :op3 "克隆")
            :mod (名模
                :mod (超级)))
        :aspect state)
    :op2 (s3w / 担任-01
        :ARG0 s3p
        :ARG1 (s3rv / 评审
            :mod (常座))
        :companion (s3d / 总监
            :mod (s3x / 专栏
                :mod (时尚)
                :part-of (s3mg / magazine
                    :name (s3mn / name :op1 "美丽" :op2 "佳人"))))
        :aspect state)
    :op3 (s3q / 取代-01
        :ARG0 (s3f / 设计师)
        :ARG1 (s3u / individual-person
            :name (s3un / name :op1 "迈可" :op2 "·" :op3 "寇斯"))
        :place (s3pos / 位置
            :mod (s3cj / 评审
                :mod (常座)))
        :temporal (s3qi / 起
            :op1 s3s)
        :aspect process)
    :op4 (s3ti / identity-91
        :ARG1 (s3t / individual-person
            :name (s3tn / name :op1 "提姆" :op2 "·" :op3 "冈恩"))
        :ARG2 (s3adv / 顾问
            :ARG0-of (s3g / 指导-02
                :ARG1 (s3ds / 设计师)))
        :mod (却)
        :aspect state))

# ::snt 4
# sentence level graph:
(exist-91
    :ARG1 (s4s / 季
        :mod (本))
    :ARG2 (s4d / 设计师
        :quant 16
        :unit (位)
        :ARG0-of (s4z / 争取-01
            :ARG1 (s4t / 头衔
                :mod (冠军))
            :aspect activity))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5g / 得到-01
    :ARG0 (s5d / 设计师
        :mod (冠军))
    :ARG1 (and
        :op1 (s5x / 专访
            :mod (特别)
            :place (s5n / 内页
                :part-of (s5m / magazine
                    :name (s5mn / name :op1 "美丽" :op2 "佳人")))
            :aspect state)
        :op2 (s5c / 汽车
            :quant 1
            :unit (辆)
            :mod (型
                :temporal (s5y / date-entity :year 2013))
            :mod (s5pr / product
                :name (s5pn / name :op1 "Lexus" :op2 "GS")))
        :op3 (s5p / 提供-01
            :ARG0 (s5hp / company
                :name (s5hpn / name :op1 "惠普公司"))
            :ARG1 (and
                :op1 (s5k / 科技)
                :op2 (s5v / 设备)
                :mod (s5mq / monetary-quantity :quant 50000 :unit (美元)))
            :aspect performance)
        :op4 (s5cj / 创业金
            :quant 100000
            :unit (美元)
            :ARG1-of (s5o / 提供-01
                :ARG0 (s5oc / company
                    :name (s5ocn / name :op1 "欧莱雅"))
                :aspect performance))
        :op5 (s5j / 机会
            :topic (s5sell / 销售-01
                :ARG0 (s5lt / company
                    :name (s5ltn / name :op1 "罗德与泰勒"))
                :ARG1 (s5cl / 成衣
                    :ARG1-of (s5de / 设计-01
                        :ARG0 s5d
                        :aspect performance))
                :aspect performance)))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m0 / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (s6d / 设计师
                :mod (冠军))
            :aspect performance))
    :ARG1 (and
        :op1 (s6j / 机会
            :topic (s6k / 刊登-01
                :ARG1 (s6mg / magazine
                    :name (s6mgn / name :op1 "美丽" :op2 "佳人"))
                :ARG2 s6m0
                :aspect process))
        :op2 (s6mo / monetary-quantity
            :quant 25000
            :unit (美元)
            :ARG1-of (s6p / 提供-01
                :ARG0 (s6oc / company
                    :name (s6ocn / name :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(and
    :op1 (s7c / 来到-01
        :ARG1 (s7d / 设计师
            :quant 16
            :unit (位))
        :goal (s7city / city
            :name (s7cn / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7t / 告知-01
        :ARG1 (s7i / identity-91
            :ARG1 (s7ss / 季
                :mod (本))
            :ARG2 (s7tg / 赛季
                :mod (团体))
            :aspect state)
        :ARG2 s7d
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (s7js / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队
            :quant 2)
        :mod (事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8e / 设计-01
    :ARG0 (s8d / 设计师
        :mod (每位))
    :ARG1 (s8t / 时装
        :quant 1
        :unit (款)
        :ARG0-of (s8r / 代表-01
            :ARG1 (s8f / 风格
                :possessor s8d)
            :aspect state))
    :source (s8g / 灵感
        :topic (s8c / city
            :name (s8cn / name :op1 "纽约")))
    :aspect process)

# ::snt 9
# sentence level graph:
(and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师
            :mod (每队))
        :ARG2 (and
            :op1 (s9p / 预算
                :quant 1000
                :unit (美元))
            :op2 (s9t / temporal-quantity
                :quant 1
                :unit (天)))
        :purpose (s9w / 完成-01
            :ARG0 s9d
            :ARG1 (s9wk / 作品)
            :aspect process)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9y / 者
            :ARG0-of (s9yw / 胜出-01
                :aspect performance))
        :ARG1 (s9x / 豁免权
            :mod (淘汰)
            :temporal (s9nc / 挑战
                :mod (下一场)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(and
    :op1 (s10d / 设计-01
        :ARG0 (s10dd / 设计师
            :mod (每队))
        :ARG1 (s10c / 制服
            :quant 5
            :unit (款)
            :mod (工作)
            :ARG0-of (s10i / 包含-01
                :ARG1 (and
                    :op1 (s10f1 / 服
                        :mod (侍应)
                        :mod (男))
                    :op2 (s10f2 / 服
                        :mod (侍应)
                        :mod (女))
                    :op3 (s10f3 / 服
                        :mod (球童)))
                :aspect state))
        :purpose (s10cl / 俱乐部
            :mod (乒乓)
            :mod (社交)
            :ARG1-of (s10ac / 创办-01
                :ARG0 (s10an / individual-person
                    :name (s10ann / name :op1 "苏珊" :op2 "·" :op3 "莎朗顿")
                    :mod (演员
                        :mod (知名)))
                :aspect performance))
        :aspect process)
    :op2 (s10ac2 / 采用-01
        :ARG0 (s10bz / 挑战
            :mod (本次))
        :ARG1 (and
            :op1 (s10m1 / 模特儿
                :quant 3
                :unit (名)
                :mod (女))
            :op2 (s10m2 / 模特儿
                :quant 2
                :unit (名)
                :mod (男)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师
            :mod (每队))
        :ARG2 (and
            :op1 (s11p / 预算
                :quant 500
                :unit (美元))
            :op2 (s11t / temporal-quantity
                :quant 1
                :unit (天)))
        :purpose (s11w / 完成-01
            :ARG1 (s11wk / 作品)
            :aspect process)
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11y / 者
            :ARG0-of (s11yw / 胜出-01))
        :ARG1 (s11x / 豁免权
            :mod (淘汰)
            :temporal (s11nc / 挑战
                :mod (下一场)))
        :aspect performance)
    :op3 (s11as / 作为-02
        :ARG0 (s11ds / 设计
            :ARG1-of (s11wn / 胜出-01))
        :ARG1 (s11u / 制服
            :mod (工作))
        :ARG2 (s11sp / organization
            :name (s11spn / name :op1 "SPiN"))
        :aspect state))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12d / 设计-01
        :ARG0 (s12dd / 设计师
            :mod (队
                :quant 2))
        :ARG1 (s12r / 礼服
            :quant 2
            :unit (款)
            :purpose (s12ad / 宣传-01
                :ARG1 (s12b / 品牌
                    :mod (香水)
                    :name (s12bn / name :op1 "「" :op2 "Surprise" :op3 "」"))
                :aspect process))
        :purpose (s12h / individual-person
            :name (s12hn / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
        :aspect process)
    :op2 (s12d2 / 设计-01
        :ARG0 (s12dd2 / 设计师
            :mod (每队))
        :ARG1 (and
            :op1 (s12g / 礼服
                :quant 4
                :unit (款)
                :purpose (s12cam / 拍摄-01
                    :ARG1 (s12ad2 / 广告
                        :mod (电视))
                    :aspect process))
            :op2 (s12g2 / 礼服
                :quant 2
                :unit (款)
                :purpose (s12att / 出席-01
                    :ARG1 (s12fb / 发布会
                        :mod (香水))
                    :aspect process)))
        :aspect process))

# ::snt 13
# sentence level graph:
(and
    :op1 (s13h / have-91
        :ARG1 (s13d / 设计师
            :mod (每队))
        :ARG2 (and
            :op1 (s13p / 预算
                :quant 1200
                :unit (美元))
            :op2 (s13t / temporal-quantity
                :quant 1
                :unit (天)))
        :purpose (s13w / 完成-01
            :ARG0 s13d
            :ARG1 (s13wk / 作品)
            :aspect process)
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13y / 设计师
            :quant 2
            :unit (位)
            :mod (优胜))
        :ARG1 (s13x / 豁免权
            :mod (淘汰)
            :temporal (s13nc / 挑战
                :mod (下一场)))
        :aspect performance)
    :op3 (s13cl / 穿-01
        :ARG0 (s13hd / individual-person
            :name (s13hdn / name :op1 "海迪"))
        :ARG1 (s13dz / 设计
            :quant 2
            :unit (款)
            :mod (优胜))
        :mod (分别)
        :purpose (and
            :op1 (s13cm / 拍摄-01
                :ARG1 (s13ad / 广告
                    :mod (电视))
                :aspect process)
            :op2 (s13ap / 出席-01
                :ARG1 (s13fb / 发布会
                    :mod (香水))
                :aspect process))
        :aspect performance))

# ::snt 14
# sentence level graph:
(and
    :op1 (s14z / 作为-02
        :ARG0 (and
            :op1 (s14h / 花)
            :op2 (s14s / 素材
                :mod (五金)))
        :ARG1 (s14m / 材料)
        :ARG2 (s14c / 挑战
            :mod (本次))
        :aspect state)
    :op2 (s14d / 设计-01
        :ARG0 (s14dd / 设计师
            :mod (每队))
        :ARG1 (s14sys / 系列
            :quant 1
            :unit (个)
            :ARG0-of (s14bh / 包含-01
                :ARG1 (s14ds / 设计
                    :quant 6
                    :unit (款))
                :aspect state))
        :aspect process))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师
            :mod (每队))
        :ARG2 (and
            :op1 (s15p / 预算
                :quant 2500
                :unit (美元))
            :op2 (s15t / temporal-quantity
                :quant 2
                :unit (天)))
        :purpose (s15w / 完成-01
            :ARG0 s15d
            :ARG1 (s15wk / 作品)
            :aspect process)
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15y / 者
            :ARG0-of (s15yw / 胜出-01))
        :ARG1 (s15x / 豁免权
            :mod (淘汰)
            :temporal (s15nc / 挑战
                :mod (下一场)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(and
    :op1 (have-reason-91
        :ARG1 (s16sel / 选择-01
            :ARG0 (s16t / team
                :name (s16tn / name :op1 "梦之队"))
            :ARG1 (and
                :op1 (s16l / individual-person
                    :name (s16ln / name :op1 "Layana"))
                :op2 (s16st / individual-person
                    :name (s16stn / name :op1 "Stanley")))
            :aspect performance)
        :ARG2 (s16c / 不均-01
            :ARG1 (s16pn / 人数
                :part-of (s16q / 队
                    :quant 2))
            :aspect state))
    :op2 (s16op / 选择-01
        :ARG0 (s16d / 设计师
            :part-of s16t
            :mod (本次挑战))
        :ARG1 (s16jr / 加入-01
            :ARG0 (s16qy / 队员
                :quant 2
                :unit (名)
                :part-of (s16sv / team
                    :name (s16svn / name :op1 "保持真我队")))
            :ARG1 s16t
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(have-reason-91
    :ARG1 (s17r / 选择-01
        :ARG0 (s17p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s17m / individual-person
            :name (s17mn / name :op1 "Michelle"))
        :aspect performance)
    :ARG2 (s17c / 选择-01
        :ARG0 (s17tt / team
            :name (s17ttn / name :op1 "保持真我队"))
        :ARG1 (s17jr / 加入-01
            :ARG0 (s17qy / 队员
                :quant 1
                :unit (名)
                :part-of (s17t / team
                    :name (s17tn / name :op1 "梦之队")))
            :ARG1 s17tt
            :aspect performance)
        :mod (同样)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18e / 设计-01
    :ARG0 (s18d / 设计师
        :mod (每队))
    :ARG1 (s18g / 礼裙
        :quant 1
        :unit (款)
        :mod (晚会
            :mod (毕业)))
    :manner (s18w / 作为-02
        :ARG0 (s18t / 胶带)
        :ARG1 (s18mt / 材料)
        :ARG2 (s18c / 挑战
            :mod (本次))
        :aspect state)
    :temporal (后
        :op1 (s18x / 选择-01
            :ARG0 (s18rem / 设计师
                :mod (剩下)
                :quant 10
                :unit (强))
            :ARG1 (s18pt / 拍档)
            :mod (重新)
            :aspect performance))
    :aspect process)

# ::snt 19
# sentence level graph:
(and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师
            :mod (本次挑战))
        :ARG2 (temporal-quantity
            :quant 1
            :unit (天)
            :mod (不足))
        :purpose (s19w / 完成-01
            :ARG1 (s19wk / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s19g / 前往-01
        :ARG0 s19d
        :ARG1 (s19sc / 晚会
            :mod (毕业)
            :part-of (s19sch / 学校
                :mod (某)))
        :temporal (s19ev / 晚上)
        :purpose (s19z / 展示-01
            :ARG0 s19d
            :ARG1 (s19ds / 设计)
            :ARG2 (s19hs / 高中生)
            :aspect process)
        :aspect performance)
    :op3 (s19v / 投选-00
        :ARG0 s19hs
        :ARG1 (s19ds2 / 设计
            :mod (心爱))
        :manner (s19fs / 方式
            :mod (投票-01
                :ARG0 s19hs))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20w / 者
        :ARG0-of (s20wn / 胜出-01
            :topic (s20c / 挑战
                :mod (本次))))
    :ARG1 (s20x / 豁免权
        :mod (淘汰)
        :temporal (s20n / 挑战
            :mod (下一场)
            :mod (最后)
            :quant 1
            :unit (个)
            :temporal (s20sea / 季
                :mod (本))))
    :aspect performance)

# ::snt 21
# sentence level graph:
(and
    :op1 (s21a / 运用-01
        :ARG0 (s21d / 设计师)
        :manner (s21q / 队
            :quant 2
            :unit (人))
        :ARG1 (s21sw / 软件
            :mod (布料)
            :ARG1-of (s21p / 提供-01
                :ARG0 (s21cp / company
                    :name (s21cpn / name :op1 "惠普公司"))
                :aspect performance))
        :purpose (s21de / 设计-01
            :ARG0 s21d
            :ARG1 (s21pt / 布料
                :mod (花纹))
            :source (s21in / 灵感
                :topic (s21mus / museum
                    :name (s21mn / name :op1 "所罗门" :op2 "·" :op3 "R" :op4 "·" :op5 "古根汉美术馆")))
            :aspect process)
        :aspect performance)
    :op2 (s21b / 运用-01
        :ARG0 s21d
        :ARG1 s21pt
        :purpose (s21de2 / 设计-01
            :ARG0 s21d
            :ARG1 (and
                :op1 (s21sh / 时装
                    :quant 1
                    :unit (款)
                    :mod (前卫派))
                :op2 (s21cw / 成衣
                    :quant 1
                    :unit (款)))
            :aspect process)
        :aspect performance))

# ::snt 22
# sentence level graph:
(have-91
    :ARG1 (s22d / 设计师
        :mod (每队))
    :ARG2 (and
        :op1 (s22p / 预算
            :quant 200
            :unit (美元)
            :purpose (s22b / 购买-01
                :ARG1 (s22cl / 布料
                    :mod (其他))
                :aspect process))
        :op2 (s22t / temporal-quantity
            :quant 2
            :unit (天)
            :purpose (s22w / 完成-01
                :ARG0 s22d
                :ARG1 (s22wk / 作品)
                :aspect process)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23w / 者
        :ARG0-of (s23wn / 胜出-01))
    :ARG1 (and
        :op1 (s23c / 计算机
            :quant 1
            :unit (部)
            :mod (笔记本))
        :op2 (s23m / monetary-quantity
            :quant 10000
            :unit (美元)
            :ARG1-of (s23p / 提供-01
                :ARG0 (s23hp / company
                    :name (s23hpn / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(but-91
    :ARG1 (s24g / 告知-01
        :ARG1 (s24i / 进行-04
            :polarity -
            :ARG0 (s24c / 挑战
                :mod (所有))
            :manner (s24f / 形式
                :mod (队制))
            :temporal (s24q / 起
                :op1 (s24bt / 挑战
                    :mod (本次)))
            :aspect performance)
        :ARG2 (s24d / 设计师
            :mod (剩下)
            :quant 5
            :unit (强))
        :aspect performance)
    :ARG2 (and
        :op1 (s24x / 协助-02
            :ARG0 (s24h / 助手
                :mod (缝纫))
            :ARG1 (s24e / 设计师)
            :ARG2 (s24w / 完成-01
                :ARG1 (s24wk / 作品)
                :aspect process)
            :temporal (s24y / 后
                :op1 (s24ch / 挑战))
            :aspect process)
        :op2 (s24id / identity-91
            :ARG1 s24h
            :ARG2 (s24o / 设计师
                :ARG1-of (s24ol / 淘汰-01
                    :temporal (s24ea / 早前)
                    :aspect performance))
            :mod (却)
            :aspect state)))

# ::snt 25
# sentence level graph:
(and
    :op1 (s25d / 设计-01
        :ARG0 (s25dd / 设计师
            :mod (挑战
                :mod (本次)))
        :ARG1 (s25sh / 时装
            :quant 1
            :unit (套)
            :mod (封面
                :mod (杂志)))
        :purpose (s25mg / magazine
            :name (s25mn / name :op1 "美丽" :op2 "佳人"))
        :aspect process)
    :op2 (s25h / have-91
        :ARG1 (s25ed / 设计师
            :mod (每位))
        :ARG2 (and
            :op1 (s25pr / 预算
                :quant 250
                :unit (美元))
            :op2 (s25t / temporal-quantity
                :quant 1
                :unit (天)))
        :purpose (s25wk / 完成-01
            :ARG1 (s25wkk / 作品)
            :aspect process)
        :aspect state))

# ::snt 26
# sentence level graph:
(and
    :op1 (s26w / 穿-01
        :ARG0 (s26j / individual-person
            :name (s26jn / name :op1 "乔丹娜" :op2 "·" :op3 "布鲁斯特"))
        :ARG1 (s26d / 设计
            :mod (优胜))
        :aspect performance)
    :op2 (s26k / 刊登-01
        :ARG1 (s26sh / 上
            :op1 (s26cv / 封面
                :part-of (s26no / 号
                    :temporal (s26dt / date-entity :year 2013 :month 5)
                    :part-of (s26mg / magazine
                        :name (s26mn / name :op1 "美丽" :op2 "佳人")
                        :mod (s26v / 版
                            :mod (美国))))))
        :ARG2 s26d
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27e / 设计-01
    :ARG0 (s27d / 设计师
        :mod (分别))
    :ARG1 (s27t / 时装
        :quant 1
        :unit (款)
        :mod (高级)
        :mod (定制))
    :manner (s27w / 前往-01
        :ARG0 s27d
        :companion (s27h / 助手
            :mod (缝纫))
        :goal (and
            :op1 (s27c1 / city :name (s27c1n / name :op1 "伦敦"))
            :op2 (s27c2 / city :name (s27c2n / name :op1 "巴黎"))
            :op3 (s27c3 / city :name (s27c3n / name :op1 "柏林"))
            :op4 (s27c4 / city :name (s27c4n / name :op1 "巴塞罗那"))
            :mod (都
                :mod (时尚)
                :part-of (s27eu / continent
                    :name (s27eun / name :op1 "欧洲"))))
        :aspect performance)
    :source (s27l / 汲取-01
        :ARG0 s27d
        :ARG1 (s27lg / 灵感)
        :aspect performance)
    :aspect process)

# ::snt 28
# sentence level graph:
(and
    :op1 (s28id / identity-91
        :ARG1 (s28ch / 挑战
            :mod (本次)
            :mod (同样))
        :ARG2 (s28bt / 战
            :mod (生死)
            :ARG1-of (s28yn / 运用-01
                :ARG0 (s28rv / 评审
                    :refer-number plural)
                :ARG1 (s28jh / 机会
                    :ord (ordinal-entity :value 2)
                    :ARG1-of (s28gy / 给予-01
                        :ARG0 s28rv
                        :ARG2 (s28m / individual-person
                            :name (s28mn / name :op1 "Michelle")
                            :ARG1-of (s28ts / 淘汰-01
                                :mod (险)
                                :temporal (s28sc / 挑战
                                    :mod (上场))
                                :aspect performance))))
                :aspect performance))
        :aspect state)
    :op2 (s28ob / 留在-01
        :ARG1 s28m
        :ARG2 (s28c / city
            :name (s28cn / name :op1 "纽约市"))
        :purpose (s28fi / 找寻-01
            :ARG0 s28m
            :ARG1 (s28l / 灵感))
        :mod (却)
        :aspect process))

# ::snt 29
# sentence level graph:
(have-91
    :ARG1 (s29d / 设计师
        :mod (每位))
    :ARG2 (and
        :op1 (s29p / 预算
            :quant 1000
            :unit (美元))
        :op2 (s29t / temporal-quantity
            :quant 2
            :unit (天)))
    :purpose (s29w / 完成-01
        :ARG1 (s29wk / 作品)
        :aspect process)
    :aspect state)

# ::snt 30
# sentence level graph:
(and
    :op1 (s30i / identity-91
        :ARG1 (s30c / 挑战
            :mod (本次)
            :mod (同样))
        :ARG2 (s30l / 挑战
            :quant 1
            :unit (场)
            :mod (最后)
            :temporal (s30s / 季
                :mod (本)))
        :aspect state)
    :op2 (s30p / 选出-01
        :ARG0 (s30r / 评审
            :refer-number plural)
        :ARG1 (s30d / 设计师
            :ARG0-of (s30j / 晋身-00
                :goal (s30w / 周
                    :mod (时装))
                :aspect performance))
        :temporal (s30ch / 挑战
            :mod (本次))
        :aspect performance))

# ::snt 31
# sentence level graph:
(and
    :op1 (s31d / 设计-01
        :ARG0 (s31dd / 设计师
            :mod (剩下)
            :quant 4
            :unit (强))
        :ARG1 (s31sys / 系列
            :quant 1
            :unit (个)
            :mod (秋装)
            :ARG0-of (s31bh / 包含-01
                :ARG1 (s31ds / 设计
                    :quant 12
                    :unit (款))
                :aspect state))
        :instrument (s31p / 预算
            :quant 10000
            :unit (美元))
        :temporal (s31in / 内
            :op1 (s31tq / temporal-quantity
                :quant 4
                :unit (月)))
        :aspect process)
    :op2 (s31v / 拜访-01
        :ARG0 (s31t / individual-person
            :name (s31tn / name :op1 "提姆" :op2 "·" :op3 "冈恩"))
        :ARG1 s31dd
        :mod (亲自)
        :temporal (s31gq / 期间
            :op1 (s31gz / 工作))
        :aspect performance)
    :op3 (s31g / 指导-02
        :ARG0 s31t
        :ARG1 s31dd
        :aspect performance)
    :op4 (s31hx / 协助-02
        :ARG0 (s31sew / 助手
            :mod (缝纫))
        :ARG1 s31dd
        :ARG2 (s31fin / 完成-01
            :ARG1 (s31dsg / 设计)
            :aspect process)
        :temporal (s31hou / 后
            :op1 (s31back / 回到-01
                :ARG1 s31dd
                :goal (s31cty / city
                    :name (s31cn2 / name :op1 "纽约"))
                :aspect performance))
        :aspect process))

# ::snt 32
# sentence level graph:
(but-91
    :ARG1 (s32ia / implicit-argument)
    :ARG2 (have-reason-91
        :ARG1 (and
            :op1 (s32sh / 展示-01
                :ARG0 (s32d / 设计师
                    :mod (四强))
                :ARG1 (s32sx / 设计
                    :quant 3
                    :unit (款)
                    :part-of (s32xl / 系列))
                :ARG2 (s32r / 评审
                    :refer-number plural)
                :temporal (s32hh / 后
                    :op1 (s32back / 回到-01
                        :ARG1 s32d
                        :goal (s32c / city
                            :name (s32cn / name :op1 "纽约")))) 
                :aspect process)
            :op2 (s32sel / 选出-01
                :ARG0 s32r
                :ARG1 (s32ds / 设计师
                    :ARG0-of (s32js / 晋身-00
                        :goal (s32zh / 周
                            :mod (时装))
                        :aspect performance))
                :aspect performance))
        :ARG2 (s32jj / 晋身-00
            :ARG0 (s32rn / 人
                :quant 3
                :mod (只))
            :goal (s32zz / 周
                :mod (时装))
            :aspect performance)
        :aspect state))

# ::snt 33
# sentence level graph:
(and
    :op1 (s33yy / 运用-01
        :ARG0 (s33d / 设计师
            :quant 3
            :unit (强))
        :ARG1 (s33t / 时间
            :mod (剩下))
        :purpose (s33c / 完成-01
            :ARG1 (s33gz / 工作
                :ARG1-of (s33zb / 准备-01
                    :ARG0 s33d)
                :topic (s33xl / 系列
                    :mod (最后)
                    :mod (周
                        :mod (时装))))
            :aspect process)
        :aspect process)
    :op2 (s33tr / 试衣-01
        :ARG0 s33d
        :ARG1 (s33m / 模特儿)
        :aspect process)
    :op3 (s33dz / 讨论-01
        :ARG0 s33d
        :companion (s33zh / 造型师)
        :ARG1 (s33sj / 设计
            :topic (and
                :op1 (s33fa / 发型)
                :op2 (s33hz / 化妆)))
        :aspect process)
    :op4 (s33zs / 展示-01
        :ARG0 s33d
        :ARG1 (s33sy / 系列
            :mod (时装))
        :place (s33zh2 / 周
            :mod (时装))
        :temporal (s33zq / 之后)
        :aspect process))

# ::snt 34
# sentence level graph:
(and
    :op1 (s34z / 点出-01
        :ARG0 (s34r / 评审
            :refer-number plural)
        :ARG1 (s34yq / 优缺点
            :part-of (s34xl / 系列))
        :temporal (s34af / 之后)
        :aspect performance)
    :op2 (s34x / 选出-01
        :ARG0 s34r
        :ARG1 (s34ch / 冠军
            :temporal (s34sea / 季
                :mod (本)))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35i / identity-91
    :ARG1 (s35j / 集
        :mod (本))
    :ARG2 (s35h / 回顾-01
        :ARG0 (s35d / 设计师
            :mod (所有)
            :part-of (s35sea / 季
                :ord (ordinal-entity :value 11)))
        :ARG1 (s35w / 往事
            :temporal (s35sn / 季
                :mod (本)))
        :companion (s35ed / 编辑
            :mod (高级)
            :mod (时尚)
            :part-of (s35mg / magazine
                :name (s35mgn / name :op1 "美丽" :op2 "佳人")))
        :aspect performance)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1b)
               (s1b :overlap s1i)
               (document-creation-time :overlap s2y)
               (s2y :overlap s2i)
               (s2y :overlap s2j)
               (document-creation-time :overlap s3i)
               (s3i :overlap s3w)
               (s3i :overlap s3q)
               (s3i :overlap s3ti)
               (document-creation-time :overlap s4z)
               (s4z :overlap s4z)
               (document-creation-time :overlap s5g)
               (s5g :overlap s5p)
               (s5g :overlap s5sell)
               (document-creation-time :overlap s6g)
               (s6g :overlap s6w)
               (s6g :overlap s6k)
               (document-creation-time :before s7c)
               (s7c :after s7t)
               (s7c :after s7f)
               (document-creation-time :overlap s8e)
               (document-creation-time :overlap s9h)
               (s9h :overlap s9g)
               (document-creation-time :overlap s10d)
               (s10d :overlap s10ac2)
               (document-creation-time :overlap s11h)
               (s11h :overlap s11g)
               (document-creation-time :overlap s12d)
               (s12d :overlap s12d2)
               (document-creation-time :overlap s13h)
               (s13h :overlap s13g)
               (s13g :overlap s13cl)
               (document-creation-time :overlap s14z)
               (s14z :overlap s14d)
               (document-creation-time :overlap s15h)
               (s15h :overlap s15g)
               (document-creation-time :before s16sel)
               (s16sel :before s16c)
               (s16sel :overlap s16op)
               (document-creation-time :before s17r)
               (s17r :before s17c)
               (document-creation-time :overlap s18e)
               (s18e :overlap s18x)
               (document-creation-time :overlap s19h)
               (s19h :overlap s19g)
               (s19h :overlap s19v)
               (document-creation-time :overlap s20g)
               (document-creation-time :overlap s21a)
               (s21a :overlap s21b)
               (document-creation-time :overlap s22h)
               (document-creation-time :overlap s23g)
               (document-creation-time :before s24g)
               (s24g :overlap s24x)
               (document-creation-time :overlap s25d)
               (s25d :overlap s25h)
               (document-creation-time :before s26w)
               (s26w :overlap s26k)
               (document-creation-time :overlap s27e)
               (document-creation-time :before s28ob)
               (s28ob :overlap s28id)
               (document-creation-time :overlap s29h)
               (document-creation-time :overlap s30i)
               (s30i :overlap s30p)
               (document-creation-time :overlap s31d)
               (s31d :overlap s31v)
               (s31d :overlap s31g)
               (s31d :overlap s31hx)
               (document-creation-time :before s32sh)
               (s32sh :overlap s32sel)
               (document-creation-time :overlap s33yy)
               (s33yy :overlap s33tr)
               (s33yy :overlap s33dz)
               (s33yy :overlap s33zs)
               (document-creation-time :overlap s34z)
               (s34z :overlap s34x)
               (document-creation-time :overlap s35i)
               (s35i :overlap s35h))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s2y)
            (author :full-affirmative s2i)
            (author :full-affirmative s2j)
            (author :full-affirmative s3i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3ti)
            (author :full-affirmative s4e)
            (author :full-affirmative s4z)
            (author :neutral-affirmative s5g)
            (author :full-affirmative s5p)
            (author :full-affirmative s5sell)
            (author :full-affirmative s6g)
            (author :full-affirmative s6w)
            (author :full-affirmative s6k)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7f)
            (author :full-affirmative s8e)
            (author :neutral-affirmative s8r)
            (author :full-affirmative s9h)
            (author :full-affirmative s9g)
            (author :full-affirmative s10d)
            (author :full-affirmative s10ac2)
            (author :full-affirmative s11h)
            (author :full-affirmative s11g)
            (author :full-affirmative s12d)
            (author :full-affirmative s12d2)
            (author :full-affirmative s13h)
            (author :full-affirmative s13g)
            (author :full-affirmative s13cl)
            (author :full-affirmative s14z)
            (author :full-affirmative s14d)
            (author :full-affirmative s15h)
            (author :full-affirmative s15g)
            (author :neutral-affirmative s16sel)
            (author :full-affirmative s16c)
            (author :neutral-affirmative s16op)
            (author :full-affirmative s17r)
            (author :neutral-affirmative s17c)
            (author :full-affirmative s18e)
            (author :full-affirmative s18x)
            (author :full-affirmative s19h)
            (author :full-affirmative s19g)
            (author :full-affirmative s19v)
            (author :full-affirmative s20g)
            (author :full-affirmative s21a)
            (author :full-affirmative s21b)
            (author :full-affirmative s22h)
            (author :full-affirmative s23g)
            (author :full-affirmative s24g)
            (author :full-negative s24i)
            (author :full-affirmative s25d)
            (author :full-affirmative s25h)
            (author :full-affirmative s26w)
            (author :full-affirmative s26k)
            (author :full-affirmative s27e)
            (author :full-affirmative s28id)
            (author :full-affirmative s28ob)
            (author :full-affirmative s29h)
            (author :full-affirmative s30i)
            (author :full-affirmative s30p)
            (author :neutral-affirmative s30j)
            (author :full-affirmative s31d)
            (author :full-affirmative s31v)
            (author :full-affirmative s31g)
            (author :full-affirmative s31hx)
            (author :full-affirmative s32sh)
            (author :full-affirmative s32sel)
            (author :neutral-affirmative s32js)
            (author :full-affirmative s33yy)
            (author :full-affirmative s33tr)
            (author :full-affirmative s33dz)
            (author :full-affirmative s33zs)
            (author :full-affirmative s34z)
            (author :full-affirmative s34x)
            (author :full-affirmative s35i)
            (author :full-affirmative s35h))
    :coref ((s3p :same-entity s12h)
            (s12h :same-entity s13hd)
            (s3t :same-entity s31t)
            (s17m :same-entity s28m)
            (s5m :same-entity s6mg)
            (s6mg :same-entity s25mg)
            (s25mg :same-entity s26mg)
            (s5hp :same-entity s21cp)
            (s21cp :same-entity s23hp)
            (s7city :same-entity s8c)
            (s8c :same-entity s28c)
            (s28c :same-entity s31cty)
            (s16t :same-entity s17t)
            (s16sv :same-entity s17tt)
            (s3rv :same-entity s28rv)
            (s28rv :same-entity s30r)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1sh / show
            :name (s1n / name :op1 "天桥" :op2 "骄子" :op3 "第十一季"))
        :ARG2 (s1j / 节目
            :mod (实境)
            :mod (竞赛)
            :topic (s1d / 设计
                :mod (时装)))
        :aspect state)
    :op2 (s1p / 首播-01
        :ARG0 (s1c / country :name (s1cn / name :op1 "美国"))
        :ARG1 s1sh
        :temporal (s1dt / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有别于-00
        :ARG1 (s2b / 本季)
        :ARG2 (s2x / 季 :mod (以往) :quant (各))
        :aspect state)
    :op2 (s2w / identity-91
        :ARG1 s2b
        :ARG2 (s2t / 赛季 :mod (团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2c / 挑战赛 :quant (所有))
        :manner (s2f / 形式 :mod (队制))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h / identity-91
        :ARG1 (s3m / 主持人 :mod (s3b / 本季))
        :ARG2 (s3k / individual-person
            :name (s3n / name :op1 "海蒂" :op2 "·" :op3 "克隆")
            :ARG1-of (identity-91 :ARG2 (s3q / 名模 :mod (超级))))
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 s3k
        :companion (s3l / 总监
            :part-of (s3z / 专栏
                :mod (时尚)
                :part-of (s3mg / magazine :name (s3mn / name :op1 "美丽佳人"))))
        :ARG1 (s3r / 评审 :mod (常座))
        :aspect process)
    :op3 (s3c / 取代-01
        :ARG1 (s3g / individual-person :name (s3gn / name :op1 "迈可" :op2 "·" :op3 "寇斯"))
        :ARG2 (s3e / 设计师)
        :place (s3p / 位置 :part-of (s3p2 / 评审 :mod (常座)))
        :temporal (s3f / 起 :op1 s3b)
        :aspect process)
    :op4 (s3x / identity-91
        :ARG1 (s3tm / individual-person :name (s3tn / name :op1 "提姆" :op2 "·" :op3 "冈恩"))
        :ARG2 (s3ad / 顾问 :mod (指导) :possessor s3e)
        :mod (却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-91
    :ARG1 (s4b / 本季)
    :ARG2 (s4d / 设计师
        :quant 16
        :ARG0-of (s4q / 争取-01
            :ARG1 (s4t / 头衔 :mod (冠军))
            :aspect activity))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5g / 得到-01
    :ARG0 (s5d / 设计师 :mod (冠军))
    :ARG1 (s5a / and
        :op1 (s5m / 专访
            :mod (特别)
            :topic (s5nt / 内页
                :part-of (s5mg / magazine :name (s5n / name :op1 "美丽佳人"))))
        :op2 (s5c / 汽车
            :quant 1
            :unit (辆)
            :mod (型 :mod (date-entity :year 2013))
            :mod (s5lx / car-make :name (s5ln / name :op1 "Lexus" :op2 "GS")))
        :op3 (s5p / 提供-01
            :ARG0 (s5hp / company :name (s5hn / name :op1 "惠普公司"))
            :ARG1 (and :op1 (科技) :op2 (设备))
            :mod (monetary-quantity :quant 50000 :unit (美元))
            :aspect state)
        :op4 (s5o / 提供-01
            :ARG0 (s5ol / company :name (s5on / name :op1 "欧莱雅"))
            :ARG1 (创业金 :mod (monetary-quantity :quant 100000 :unit (美元)))
            :aspect state)
        :op5 (s5j / 获得-01
            :ARG0 s5d
            :ARG1 (机会
                :topic (s5y / 销售-01
                    :ARG0 (s5rt / company :name (s5rn / name :op1 "罗德与泰勒"))
                    :ARG1 (成衣 :ARG1-of (设计-01 :ARG0 s5d))
                    :aspect performance)))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (设计师 :mod (冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (机会
            :topic (s6k / 刊登-01
                :ARG2 s6m
                :ARG1 (magazine :name (s6n / name :op1 "美丽佳人"))
                :aspect state))
        :op2 (s6o / 提供-01
            :ARG0 (s6ol / company :name (s6on / name :op1 "欧莱雅"))
            :ARG1 (monetary-quantity :quant 25000 :unit (美元))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 来到-01
        :ARG1 (s7d / 设计师 :quant 16)
        :goal (s7c / city :name (s7n / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7t / 告知-01
        :ARG1 (s7i / identity-91
            :ARG1 (本季)
            :ARG2 (赛季 :mod (团体))
            :aspect state)
        :ARG2 s7d
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (节目组)
        :ARG1 s7d
        :ARG2 (队 :quant 2)
        :mod (事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8d / 设计-01
    :ARG0 (s8e / 设计师 :quant (每位))
    :ARG1 (s8f / 时装 :quant 1 :unit (款)
        :ARG0-of (s8r / 代表-01
            :ARG1 (s8sf / 风格 :mod (设计) :possessor s8e)
            :aspect state))
    :manner (灵感 :topic (s8c / city :name (s8n / name :op1 "纽约")))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (have-91
        :ARG1 (设计师 :mod (队 :quant (每)))
        :ARG2 (and
            :op1 (monetary-quantity :quant 1000 :unit (美元))
            :op2 (temporal-quantity :quant 1 :unit (天)))
        :aspect state)
    :op2 (s9c / 完成-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (作品)
        :aspect performance)
    :op3 (s9g / 获得-01
        :ARG0 (者 :ARG0-of (优胜-01))
        :ARG1 (豁免权
            :mod (淘汰)
            :temporal (挑战赛 :mod (下一场)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10d / 设计-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (制服 :quant 5 :unit (款) :mod (工作))
        :purpose (俱乐部 :mod (乒乓) :mod (社交)
            :ARG1-of (s10c / 创办-01
                :ARG0 (s10p / individual-person
                    :name (s10pn / name :op1 "苏珊" :op2 "·" :op3 "莎朗顿")
                    :ARG1-of (identity-91 :ARG2 (演员 :mod (知名)))))
        :aspect performance)
    :op2 (s10e / 包含-01
        :ARG0 制服
        :ARG1 (and
            :op1 (服 :mod (侍应) :mod (男))
            :op2 (服 :mod (侍应) :mod (女))
            :op3 (服 :mod (球童)))
        :aspect state)
    :op3 (s10f / 采用-01
        :ARG0 (挑战 :mod (本次))
        :ARG1 (and
            :op1 (模特儿 :quant 3 :unit (名) :mod (女))
            :op2 (模特儿 :quant 2 :unit (名) :mod (男)))
        :mod (并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (have-91
        :ARG1 (设计师 :mod (队 :quant (每)))
        :ARG2 (and
            :op1 (monetary-quantity :quant 500 :unit (美元))
            :op2 (temporal-quantity :quant 1 :unit (天)))
        :aspect state)
    :op2 (s11c / 获得-01
        :ARG0 (者 :ARG0-of (优胜-01))
        :ARG1 (豁免权
            :mod (淘汰)
            :temporal (挑战赛 :mod (下一场)))
        :mod (不仅)
        :aspect performance)
    :op3 (s11d / 作为-02
        :ARG0 (设计 :ARG1-of (优胜-01))
        :ARG1 (制服 :mod (工作))
        :ARG2 (sports-organization :name (s11n / name :op1 "SPiN"))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (设计-01
        :ARG0 (设计师 :mod (队 :quant 2))
        :ARG1 (礼服 :quant 2 :unit (款)
            :purpose (宣传-01
                :ARG1 (品牌 :mod (香水)
                    :ARG1-of (s12n / name-of :op1 "Surprise")
                    :possessor (s12k / individual-person :name (s12kn / name :op1 "海蒂" :op2 "·" :op3 "克隆"))))
        :aspect performance)
    :op2 (设计-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (and
            :op1 (礼服 :quant 4 :unit (款)
                :purpose (拍摄-01 :ARG1 (广告 :mod (电视))))
            :op2 (礼服 :quant 2 :unit (款)
                :purpose (出席-01 :ARG1 (发布会 :mod (香水)))))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (have-91
        :ARG1 (设计师 :mod (队 :quant (每)))
        :ARG2 (and
            :op1 (monetary-quantity :quant 1200 :unit (美元))
            :op2 (temporal-quantity :quant 1 :unit (天)))
        :aspect state)
    :op2 (s13c / 获得-01
        :ARG0 (设计师 :quant 2 :ARG1-of (优胜-01))
        :ARG1 (豁免权
            :mod (淘汰)
            :temporal (挑战赛 :mod (下一场)))
        :mod (不仅)
        :aspect performance)
    :op3 (s13d / 穿-01
        :ARG0 (s13h / individual-person :name (s13hn / name :op1 "海迪"))
        :ARG1 (设计 :quant 2 :unit (款) :ARG1-of (优胜-01))
        :mod (分别)
        :aspect process))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14d / 设计-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (系列 :quant 1 :unit (个)
            :ARG1-of (s14c / 包含-01
                :ARG0 s14e
                :ARG1 (设计 :quant 6 :unit (款))))
        :material (and :op1 (花) :op2 (素材 :mod (五金)))
        :aspect performance)
    :op2 (s14e / 系列)
    :op3 (s14m / 作为-02
        :ARG1 (材料 :part-of (挑战赛 :mod (本次)))
        :ARG2 (挑战赛 :mod (本次))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (have-91
        :ARG1 (设计师 :mod (队 :quant (每)))
        :ARG2 (and
            :op1 (monetary-quantity :quant 2500 :unit (美元))
            :op2 (temporal-quantity :quant 2 :unit (天)))
        :aspect state)
    :op2 (s15c / 获得-01
        :ARG0 (者 :ARG0-of (优胜-01))
        :ARG1 (豁免权
            :mod (淘汰)
            :temporal (挑战赛 :mod (下一场)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / have-reason-91
    :ARG1 (s16b / 选择-01
        :ARG0 (s16c / 结果 :ARG1-of (s16d / 选择-01
            :ARG0 (team :name (s16n / name :op1 "梦之队"))
            :ARG1 (and
                :op1 (individual-person :name (s16n2 / name :op1 "Layana"))
                :op2 (individual-person :name (s16n3 / name :op1 "Stanley")))
            :aspect performance)))
    :ARG2 (s16e / 关系
        :topic (人数 :possessor (队 :quant 2) :ARG1-of (不均-01)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 选择-01
        :ARG0 (team :name (s17n / name :op1 "保持真我队"))
        :ARG1 (s17c / 加入-01
            :ARG0 (队员 :quant 1 :part-of (team :name (s17n2 / name :op1 "梦之队")))
            :ARG1 (team :name (s17n3 / name :op1 "保持真我队")))
        :mod (同样)
        :aspect performance)
    :op2 (s17d / 选择-01
        :ARG0 (team :name (s17n4 / name :op1 "保持真我队"))
        :ARG1 (individual-person :name (s17n5 / name :op1 "Michelle"))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 剩下-01
        :ARG1 (设计师 :quant 10 :mod (强))
        :temporal (后 :op1 (s18c / 选择-01
            :ARG0 (设计师 :quant 10 :mod (强))
            :ARG1 (拍档 :possessor (设计师 :quant 10 :mod (强)))
            :mod (重新)))
        :aspect state)
    :op2 (s18d / 设计-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (礼裙 :quant 1 :unit (款) :mod (晚会 :mod (毕业)))
        :material (胶带)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (have-91
        :ARG1 (设计师 :mod (挑战赛 :mod (本次)))
        :ARG2 (temporal-quantity :quant 1 :mod (不足) :unit (天))
        :aspect state)
    :op2 (s19b / 前往-01
        :ARG0 (设计师 :mod (挑战赛 :mod (本次)))
        :ARG1 (晚会 :mod (毕业) :part-of (学校 :mod (某)))
        :temporal (晚上)
        :mod (更)
        :aspect performance)
    :op3 (s19c / 展示-01
        :ARG0 (设计师 :mod (挑战赛 :mod (本次)))
        :ARG1 (设计 :poss? (设计师 :mod (挑战赛 :mod (本次))))
        :recipient (高中生)
        :aspect performance)
    :op4 (s19d / 投票-01
        :ARG0 (高中生)
        :ARG1 (设计 :mod (心爱) :poss? (高中生))
        :manner (方式 :mod (投票))
        :mod (并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (者 :ARG0-of (优胜-01) :mod (挑战赛 :mod (本次)))
    :ARG1 (豁免权
        :mod (淘汰)
        :temporal (挑战赛 :mod (下一场) :mod (最后) :quant 1 :unit (个) :part-of (季 :mod (本季))))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 设计-01
        :ARG0 (设计师)
        :ARG1 (队 :quant 2 :mod (人))
        :aspect performance)
    :op2 (s21c / 设计-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (花纹 :mod (布料))
        :manner (灵感 :topic (s21m / museum :name (s21n / name :op1 "所罗门" :op2 "·" :op3 "R" :op4 "·" :op5 "古根汉美术馆")))
        :instrument (软件 :mod (布料) :mod (设计))
        :aspect performance)
    :op3 (s21d / 运用-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (软件 :mod (布料) :mod (设计)
            :ARG1-of (s21e / 提供-01
                :ARG0 (company :name (s21f / name :op1 "惠普公司"))))
        :aspect performance)
    :op4 (s21g / 设计-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (and
            :op1 (时装 :quant 1 :unit (款) :mod (前卫派))
            :op2 (成衣 :quant 1 :unit (款)))
        :instrument (布料 :mod (其)),
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (have-91
        :ARG1 (设计师 :mod (队 :quant (每)))
        :ARG2 (and
            :op1 (预算 :quant (monetary-quantity :quant 200 :unit (美元))
                :purpose (购买-01 :ARG1 (布料 :mod (其他))))
            :op2 (temporal-quantity :quant 2 :unit (天)))
        :aspect state)
    :op2 (s22b / 完成-01
        :ARG0 (设计师 :mod (队 :quant (每)))
        :ARG1 (作品)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (者 :ARG0-of (优胜-01))
    :ARG1 (and
        :op1 (计算机 :quant 1 :unit (部) :mod (笔记本))
        :op2 (s23b / 提供-01
            :ARG0 (company :name (s23n / name :op1 "惠普公司"))
            :ARG1 (monetary-quantity :quant 10000 :unit (美元))))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 告知-01
        :ARG1 (s24c / 进行-04
            :ARG0 (挑战赛 :quant (所有))
            :manner (形式 :mod (队制))
            :temporal (起 :op1 (挑战赛 :mod (本次)))
            :polarity -
            :aspect performance)
        :ARG2 (设计师 :quant 5 :mod (强))
        :aspect performance)
    :ARG2 (have-reason-91
        :ARG1 (s24d / 协助-02
            :ARG0 (助手 :mod (缝纫))
            :ARG1 (设计师 :quant 5 :mod (强))
            :ARG2 (完成-01 :ARG0 (设计师 :quant 5 :mod (强)) :ARG1 (作品))
            :temporal (后 :op1 (挑战赛 :mod (其)))
            :aspect activity)
        :ARG2 (s24e / identity-91
            :ARG1 (本季)
            :ARG2 (赛季 :mod (团体))
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 设计-01
        :ARG0 (设计师 :mod (挑战赛 :mod (本次)))
        :ARG1 (时装 :quant 1 :unit (套) :mod (封面 :part-of (magazine :name (s25n / name :op1 "美丽佳人"))) :mod (杂志))
        :aspect process)
    :op2 (have-91
        :ARG1 (设计师 :quant (每位))
        :ARG2 (and
            :op1 (monetary-quantity :quant 250 :unit (美元))
            :op2 (temporal-quantity :quant 1 :unit (天)))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿-01
        :ARG0 (individual-person :name (s26n / name :op1 "乔丹娜" :op2 "·" :op3 "布鲁斯特"))
        :ARG1 (设计 :ARG1-of (优胜-01))
        :aspect performance)
    :op2 (s26c / 刊载-01
        :ARG1 (s26d / magazine :name (s26mn / name :op1 "美丽佳人" :op2 "美国版") :mod (封面))
        :temporal (期 :mod (号) :temporal (date-entity :year 2013 :month 5))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / 前往-01
        :ARG0 (设计师)
        :ARG1 (s27c / 时尚之都 :part-of (region :name (s27n / name :op1 "欧洲")))
        :manner (助手 :mod (缝纫) :possessor (设计师))
        :aspect performance)
    :op2 (s27d / 汲取-01
        :ARG0 (设计师)
        :ARG1 (灵感)
        :ARG2 (and
            :op1 (city :name (s27e / name :op1 "伦敦"))
            :op2 (city :name (s27f / name :op1 "巴黎"))
            :op3 (city :name (s27g / name :op1 "柏林"))
            :op4 (city :name (s27h / name :op1 "巴塞罗那")))
        :aspect performance)
    :op3 (s27i / 设计-01
        :ARG0 (设计师)
        :ARG1 (时装 :quant 1 :unit (款) :mod (高级) :ARG1-of (定制-01))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 运用-01
        :ARG0 (s28c / individual-person :name (s28n / name :op1 "Michelle"))
        :ARG1 (机会 :ord (ordinal-entity :value 2) :topic (s28d / 给予-01
            :ARG0 (individual-person :name (s28e / name :op1 "评审们"))
            :ARG1 s28c))
        :mod (生死战)
        :aspect performance)
    :op2 (s28f / 留在-01
        :ARG1 (s28g / individual-person :name (s28gn / name :op1 "Michelle"))
        :ARG2 (city :name (s28h / name :op1 "纽约市"))
        :mod (却)
        :aspect performance)
    :op3 (s28i / 找寻-01
        :ARG0 s28g
        :ARG1 (灵感)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (have-91
        :ARG1 (设计师 :quant (每位))
        :ARG2 (and
            :op1 (monetary-quantity :quant 1000 :unit (美元))
            :op2 (temporal-quantity :quant 2 :unit (天)))
        :aspect state)
    :op2 (s29b / 完成-01
        :ARG0 (设计师 :quant (每位))
        :ARG1 (作品)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (identity-91
        :ARG1 (挑战 :mod (本次) :mod (同样))
        :ARG2 (挑战 :ord (ordinal-entity :value 1) :mod (本季)
            :ARG1-of (s30b / 结束-01))
        :aspect state)
    :op2 (s30c / 选出-01
        :ARG0 (评审们)
        :ARG1 (设计师 :ARG0-of (s30d / 晋身-00
            :ARG1 (时装周)))
        :temporal (挑战赛 :mod (本次))
        :mod (并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 须-00
        :ARG1 (s31c / 设计-01
            :ARG0 (设计师 :quant 4 :mod (强))
            :ARG1 (系列 :quant 1 :unit (个)
                :ARG1-of (包含-01
                    :ARG0 (系列)
                    :ARG1 (设计 :quant 12 :unit (款))))
            :instrument (预算 :quant (monetary-quantity :quant 10000 :unit (美元)))
            :temporal (秋装)
            :aspect process)
        :temporal (个月 :quant 4 :mod (内)))
    :op2 (s31d / 拜访-01
        :ARG0 (individual-person :name (s31e / name :op1 "提姆" :op2 "·" :op3 "冈恩"))
        :ARG1 (设计师 :quant 4 :mod (强))
        :mod (亲自)
        :aspect activity)
    :op3 (s31f / 协助-01
        :ARG0 (助手 :mod (缝纫))
        :ARG1 (设计师 :quant 4 :mod (强))
        :temporal (后 :op1 (s31g / 回到-01
            :ARG0 (设计师 :quant 4 :mod (强))
            :ARG1 (city :name (s31h / name :op1 "纽约"))))
        :aspect activity))

# ::snt 32
# sentence level graph:
(s32a / but-91
    :ARG1 (s32b / 展示-01
        :ARG0 (设计师 :quant 4 :mod (强))
        :ARG1 (设计 :quant 3 :unit (款) :part-of (系列))
        :temporal (后 :op1 (回到-01 :ARG0 (设计师 :quant 4 :mod (强)) :ARG1 (city :name (s32h / name :op1 "纽约"))))
        :aspect process)
    :ARG2 (have-reason-91
        :ARG1 (s32c / 选出-01
            :ARG0 (评审们)
            :ARG1 (设计师 :ARG0-of (晋身-00 :ARG1 (时装周)))
            :aspect process)
        :ARG2 (s32d / 晋身-00
            :ARG1 (时装周)
            :quant 3
            :mod (只有))))

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33b / 完成-01
        :ARG0 (设计师 :quant 3 :mod (强))
        :ARG1 (准备 :mod (工作) :part-of (系列 :mod (最后) :mod (时装周)))
        :temporal (时间 :mod (剩下-01))
        :aspect activity)
    :op2 (s33c / 试衣-01
        :ARG0 (设计师 :quant 3 :mod (强))
        :ARG1 (模特儿))
    :op3 (s33d / 讨论-01
        :ARG0 (设计师 :quant 3 :mod (强))
        :ARG1 (and
            :op1 (设计 :mod (发型))
            :op2 (设计 :mod (化妆)))
        :companion (造型师)
        :aspect activity)
    :op4 (s33e / 展示-01
        :ARG0 (设计师 :quant 3 :mod (强))
        :ARG1 (系列 :mod (时装))
        :location (时装周)
        :aspect performance))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 点出-01
        :ARG0 (评审们)
        :ARG1 (and
            :op1 (优点 :part-of (系列))
            :op2 (缺点 :part-of (系列)))
        :aspect performance)
    :op2 (s34c / 选出-01
        :ARG0 (评审们)
        :ARG1 (冠军 :mod (本季))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / 回顾-01
        :ARG0 (设计师 :mod (第十一季 :mod (所有)))
        :ARG1 (往事 :mod (本季))
        :companion (individual-person :name (s35n / name :op1 "美丽佳人" :op2 "高级" :op3 "时尚" :op4 "编辑") :mod (高级 :mod (时尚)))
        :aspect performance)
    :op2 (s35c / 本集
        :ARG1-of (identity-91
            :ARG2 (s35d / 第十一季 :ARG1-of (回顾-01 :ARG0 (设计师)))))
    :op3 (s35e / 回顾-01
        :ARG0 (设计师 :mod (第十一季 :mod (所有)))
        :ARG1 (往事 :mod (本季))
        :companion (individual-person :name (s35n2 / name :op1 "美丽佳人" :op2 "高级" :op3 "时尚" :op4 "编辑"))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1p)
               (s1p :before document-creation-time)
               (s1sh :overlap s2y)
               (s2y :overlap s3h)
               (s3h :overlap s3d)
               (s3d :overlap s3c)
               (s3c :overlap s4h)
               (s4h :overlap s5g)
               (s5g :overlap s6g)
               (s6g :after s5g)
               (s7l :after s6g)
               (s7t :after s7l)
               (s7f :after s7t)
               (s8d :overlap s7f)
               (s9a :overlap s8d)
               (s9c :overlap s9a)
               (s10d :overlap s9c)
               (s10f :overlap s10d)
               (s11a :overlap s10f)
               (s12a :overlap s11a)
               (s13a :overlap s12a)
               (s14d :overlap s13a)
               (s15a :overlap s14d)
               (s16b :overlap s15a)
               (s17b :overlap s16b)
               (s18b :overlap s17b)
               (s19a :overlap s18b)
               (s20a :overlap s19a)
               (s21b :overlap s20a)
               (s22a :overlap s21b)
               (s23a :overlap s22a)
               (s24a :overlap s23a)
               (s25b :overlap s24a)
               (s26b :after s25b)
               (s27b :after s26b)
               (s28b :after s27b)
               (s29b :after s28b)
               (s30c :after s29b)
               (s31b :after s30c)
               (s32b :after s31b)
               (s33b :after s32b)
               (s34b :after s33b)
               (s35b :after s34b))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1i)
            (author :full-affirmative s2y)
            (author :full-affirmative s2w)
            (author :full-affirmative s2j)
            (author :full-affirmative s3h)
            (author :full-affirmative s3d)
            (author :full-affirmative s3c)
            (author :full-affirmative s3x)
            (author :full-affirmative s4h)
            (author :full-affirmative s4q)
            (author :full-affirmative s5g)
            (author :full-affirmative s5j)
            (author :full-affirmative s5p)
            (author :full-affirmative s5o)
            (author :full-affirmative s5y)
            (author :full-affirmative s6g)
            (author :full-affirmative s6w)
            (author :full-affirmative s6k)
            (author :full-affirmative s7l)
            (author :full-affirmative s7t)
            (author :full-affirmative s7f)
            (author :full-affirmative s8d)
            (author :full-affirmative s8r)
            (author :full-affirmative s9c)
            (author :full-affirmative s9g)
            (author :full-affirmative s10d)
            (author :full-affirmative s10e)
            (author :full-affirmative s10f)
            (author :full-affirmative s11c)
            (author :full-affirmative s11d)
            (author :full-affirmative s12a)
            (author :full-affirmative s13c)
            (author :full-affirmative s13d)
            (author :full-affirmative s14d)
            (author :full-affirmative s14c)
            (author :full-affirmative s15c)
            (author :full-affirmative s16b)
            (author :full-affirmative s16d)
            (author :full-affirmative s17b)
            (author :full-affirmative s17c)
            (author :full-affirmative s17d)
            (author :full-affirmative s18b)
            (author :full-affirmative s18c)
            (author :full-affirmative s18d)
            (author :full-affirmative s19b)
            (author :full-affirmative s19c)
            (author :full-affirmative s19d)
            (author :full-affirmative s20a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21d)
            (author :full-affirmative s21g)
            (author :full-affirmative s22b)
            (author :full-affirmative s23a)
            (author :full-affirmative s24b)
            (author :full-affirmative s25b)
            (author :full-affirmative s26b)
            (author :full-affirmative s26c)
            (author :full-affirmative s27b)
            (author :full-affirmative s27d)
            (author :full-affirmative s27i)
            (author :full-affirmative s28b)
            (author :full-affirmative s28d)
            (author :full-affirmative s28f)
            (author :full-affirmative s28i)
            (author :full-affirmative s29b)
            (author :full-affirmative s30c)
            (author :full-affirmative s31b)
            (author :full-affirmative s31d)
            (author :full-affirmative s31f)
            (author :full-affirmative s32b)
            (author :full-affirmative s33b)
            (author :full-affirmative s33c)
            (author :full-affirmative s33d)
            (author :full-affirmative s33e)
            (author :full-affirmative s34b)
            (author :full-affirmative s34c)
            (author :full-affirmative s35b)
            (author :full-affirmative s35e)
            (author :full-negative s24c))
    :coref ((s3k :same-entity s28c)
            (s3b :same-entity s32h)
            (s3e :same-entity s31b)
            (s5d :same-entity s6w)
            (s16b :same-event s17b)
            (s7d :same-entity s8e)
            (s12k :same-entity s3k)
            (s28g :same-entity s28c)
            (s31e :same-entity s3tm)
            (s24d :same-event s32c)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1s / show
        :name (s1n / name
            :op1 "天桥"
            :op2 "骄子")
        :ARG0-of (s1x / 首播-01
            :place (s1c / country
                :name (s1n2 / name
                    :op1 "美国"))
            :temporal (s1d / date-entity
                :year 2013
                :month 1
                :day 24)
            :aspect performance)
        :ord (s1o / ordinal-entity
            :value 11
            :unit (s1x9 / 季)))
    :ARG2 (s1x2 / 节目
        :mod (s1x3 / 竞赛-01
            :aspect performance)
        :mod (s1x4 / 实境)
        :quant 1
        :unit (s1x5 / 个)
        :ARG0-of (s1x6 / 有关-01
            :ARG2 (s1x7 / 设计-01
                :ARG1 (s1x8 / 时装)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 有别-01
        :ARG0 (s2x2 / 本季)
        :ARG1 (s2x3 / 各季
            :temporal (s2x4 / 以往))
        :aspect state)
    :op2 (s2i2 / identity-91
        :ARG1 s2x2
        :ARG2 (s2x5 / 赛季
            :mod (s2x7 / 团体)))
    :op3 (s2x6 / 进行-04
        :ARG0 (s2x17 / 挑战赛
            :quant (s2x9 / 所有))
        :manner (s2x19 / 形式
            :mod (s2x20 / 队制))
        :mod (s2x8 / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3x / 主持人
            :mod (s3x2 / 本季))
        :ARG2 (s3i4 / individual-person
            :name (s3n2 / name
                :op1 "海蒂·克隆")
            :ARG1-of (s3i3 / identity-91
                :ARG2 (s3x4 / 名模
                    :mod (s3x5 / 超级))))
        :mod (s3x3 / 同样)
        :aspect state)
    :op2 (s3x23 / 担任-01
        :ARG0 s3i4
        :ARG1 (s3x6 / 评审
            :mod (s3x25 / 常座))
        :companion (s3x8 / 总监
            :mod (s3x10 / 专栏
                :mod (s3x11 / 时尚))
            :ARG3-of (s3h / have-org-role-91
                :ARG2 (s3m / magazine
                    :name (s3n / name
                        :op1 "美丽"
                        :op2 "佳人"
                        :op3 "杂志"))))
        :aspect performance)
    :op3 (s3x15 / 取代-01
        :ARG0 (s3x16 / 设计师)
        :ARG1 (s3p4 / person
            :name (s3n3 / name
                :op1 "迈可·寇斯"))
        :ARG2 (s3x17 / 位置
            :ARG1-of (s3i6 / identity-91
                :ARG2 (s3x12 / 评审
                    :mod (s3x13 / 常座))
                :aspect state))
        :aspect performance)
    :op4 (s3i7 / identity-91
        :ARG1 (s3i8 / individual-person
            :name (s3n4 / name
                :op1 "提姆·冈恩"))
        :ARG2 (s3x9 / 顾问
            :ARG0-of (s3x14 / 指导-02
                :ARG1 (s3x18 / 设计师)
                :aspect performance))
        :aspect state
        :mod (s3x7 / 却)))

# ::snt 4
# sentence level graph:
(s4x / 争取-01
    :ARG0 (s4x2 / 设计师
        :quant 16
        :unit (s4x6 / 位))
    :ARG2 (s4x4 / 头衔
        :mod (s4x5 / 冠军))
    :aspect performance
    :temporal (s4x3 / 本季))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 得到-01
        :ARG0 (s5x2 / 设计师
            :mod (s5x3 / 冠军))
        :ARG1 (s5a2 / and
            :op1 (s5x4 / 专访-01
                :ARG0 (s5m3 / magazine
                    :name (s5n / name
                        :op1 "美丽佳人"))
                :ARG1 s5x2
                :mod (s5x5 / 内页
                    :part (s5x6 / 杂志))
                :mod (s5x8 / 特别)
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name
                    :op1 "Lexus"
                    :op2 "GS"
                    :op3 "汽车")
                :mod (s5x9 / 型
                    :temporal (s5d / date-entity
                        :year 2013))
                :quant 1
                :unit (s5x10 / 辆))
            :op3 (s5a3 / and
                :op1 (s5x11 / 科技)
                :op2 (s5x12 / 设备)
                :ARG1-of (s5x13 / 提供-01
                    :ARG0 (s5c / company
                        :name (s5n3 / name
                            :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5x14 / 价值-01
                    :ARG1 (s5m / monetary-quantity
                        :unit (s5x15 / 美元)
                        :quant (s5x7 / 50000))
                    :aspect state))
            :op4 (s5x17 / 创业金
                :ARG1-of (s5x20 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5n4 / name
                            :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i2 / identity-91
                    :ARG2 (s5m2 / monetary-quantity
                        :unit (s5x16 / 美元)
                        :quant (s5x18 / 100000))
                    :aspect state)))
        :aspect performance)
    :op2 (s5x27 / 获得-01
        :ARG0 s5x2
        :ARG1 (s5x21 / 机会
            :ARG1-of (s5i3 / identity-91
                :ARG1 (s5x22 / 销售-01
                    :ARG1 (s5x23 / 成衣
                        :ARG1-of (s5x24 / 设计-01
                            :ARG0 s5x2
                            :aspect performance))
                    :place (s5c3 / company
                        :name (s5n5 / name
                            :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 得到-01
    :ARG0 (s6x9 / 模特儿
        :ARG0-of (s6x10 / 胜出-01
            :companion (s6x11 / 设计师
                :mod (s6x12 / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6x4 / 机会
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x2 / 刊登-01
                    :ARG0 (s6m2 / magazine
                        :name (s6n / name
                            :op1 "美丽佳人"))
                    :aspect performance)))
        :op2 (s6m / monetary-quantity
            :quant (s6x3 / 25000)
            :unit (s6x7 / 美元)
            :ARG1-of (s6x8 / 提供-01
                :ARG0 (s6c / company
                    :name (s6n2 / name
                        :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 来到-01
        :ARG0 (s7x13 / 设计师
            :quant 16
            :unit (s7x14 / 位))
        :ARG1 (s7c / city
            :name (s7n / name
                :op1 "纽约"))
        :aspect performance)
    :op2 (s7x2 / 告知-01
        :ARG1 s7x13
        :ARG2 (s7i2 / identity-91
            :ARG1 (s7x6 / 本季)
            :ARG2 (s7x15 / 赛季
                :manner (s7x16 / 团体)))
        :aspect performance)
    :op3 (s7x3 / 分-01
        :ARG0 (s7x4 / 节目组)
        :ARG1 s7x13
        :ARG2 (s7x5 / 队
            :quant 2)
        :temporal (s7x8 / 事先)
        :mod (s7x10 / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8x15 / 设计师
        :mod (s8x16 / 每位))
    :ARG1 (s8x8 / 为-02
        :ARG0 (s8c / city
            :name (s8n / name
                :op1 "纽约"))
        :ARG1 (s8x7 / 灵感)
        :aspect state
        :purpose (s8x2 / 设计-01
            :ARG0 s8x15
            :ARG1 (s8x5 / 时装
                :ARG0-of (s8x6 / 代表-01
                    :ARG1 (s8x9 / 风格
                        :manner-of (s8x10 / 设计-01
                            :ARG0 s8x15
                            :aspect performance))
                    :aspect state)
                :unit (s8x3 / 款)
                :quant 1)
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9x14 / 设计师
            :part-of (s9x16 / 每队))
        :ARG1 (s9a2 / and
            :op1 (s9x8 / 预算
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9m / monetary-quantity
                        :unit (s9x9 / 美元)
                        :quant 1000)
                    :aspect state))
            :op2 (s9x6 / 时间
                :ARG1-of (s9i3 / identity-91
                    :ARG2 (s9t / temporal-quantity
                        :unit (s9x7 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s9x18 / 完成-01
            :ARG0 s9x14
            :ARG1 (s9x19 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s9x11 / 获得-01
        :ARG0 (s9x12 / 优胜者)
        :ARG1 (s9x13 / 权
            :mod (s9x4 / 豁免-01
                :ARG1 (s9x15 / 淘汰-01
                    :ARG1 s9x12
                    :aspect process
                    :place (s9x / 挑战
                        :mod (s9x2 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10x3 / 设计师
            :part (s10x31 / 队
                :mod (s10x32 / 每)))
        :ARG1 (s10x15 / 设计-01
            :ARG0 s10x3
            :ARG1 (s10x16 / 制服
                :ARG0-of (s10x19 / 包含-01
                    :ARG1 (s10a4 / and
                        :op1 (s10x17 / 侍应服
                            :mod (s10x21 / 男))
                        :op2 (s10x20 / 侍应服
                            :mod (s10x29 / 女))
                        :op3 (s10x18 / 球童服))
                    :aspect state)
                :unit (s10x23 / 款)
                :quant 5
                :mod (s10x24 / 工作))
            :affectee (s10x25 / 俱乐部
                :ARG1-of (s10x26 / 创办-01
                    :ARG0 (s10i2 / individual-person
                        :name (s10n / name
                            :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i3 / identity-91
                            :ARG2 (s10x22 / 演员
                                :mod (s10x30 / 知名))))
                    :aspect performance)
                :topic (s10x27 / 社交
                    :mod (s10x28 / 乒乓)))
            :aspect performance)
        :aspect state)
    :op2 (s10x2 / 采用-01
        :ARG0 (s10x12 / 挑战
            :mod (s10x13 / 本次))
        :ARG1 (s10a3 / and
            :op1 (s10x9 / 模特儿
                :mod (s10x10 / 女)
                :quant 3
                :unit (s10x11 / 名))
            :op2 (s10x6 / 模特儿
                :mod (s10x7 / 男)
                :quant 2
                :unit (s10x8 / 名)))
        :mod (s10x5 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11x31 / 设计师
            :part (s11x32 / 每队))
        :ARG1 (s11a5 / and
            :op1 (s11x33 / 预算
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11m2 / monetary-quantity
                        :unit (s11x34 / 美元)
                        :quant 500)
                    :aspect state))
            :op2 (s11x35 / 时间
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11t2 / temporal-quantity
                        :unit (s11x36 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s11x37 / 完成-01
            :ARG0 s11x31
            :ARG1 (s11x38 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s11x3 / 获得-01
        :ARG0 (s11x11 / 优胜者)
        :ARG1 (s11x4 / 权
            :mod (s11x6 / 豁免-01
                :ARG1 (s11x10 / 淘汰-01
                    :ARG0 s11x11
                    :aspect process
                    :place (s11x7 / 挑战
                        :mod (s11x8 / 下一场)))
                :aspect process))
        :aspect performance)
    :op3 (s11x5 / 作为-02
        :ARG0 (s11x / 设计-01
            :ARG0 s11x11
            :mod (s11x21 / 优胜)
            :aspect performance)
        :ARG1 (s11x2 / 制服
            :mod (s11x18 / 工作)
            :possessor (s11c / company
                :name (s11n / name
                    :op1 "SPiN")))
        :aspect state
        :mod (s11x9 / 并)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12x18 / 设计师
            :part (s12x19 / 队
                :quant 2))
        :ARG1 (s12x17 / 设计-01
            :ARG0 s12x18
            :ARG1 (s12x20 / 礼服
                :ARG1-of (s12x21 / 用作-01
                    :ARG2 (s12x22 / 宣传-01
                        :ARG1 (s12c2 / company
                            :name (s12n3 / name
                                :op1 "Surprise")
                            :ARG1-of (s12i3 / identity-91
                                :ARG2 (s12x23 / 品牌
                                    :name (s12n / name
                                        :op1 (s12s / surprise))
                                    :topic (s12x24 / 香水)
                                    :possessor s12i2)))
                        :aspect process)
                    :aspect state)
                :unit (s12x26 / 款)
                :quant 2)
            :affectee (s12i2 / individual-person
                :name (s12n2 / name
                    :op1 "海蒂"
                    :op2 "克隆"))
            :aspect performance))
    :op2 (s12x27 / 须-01
        :ARG0 (s12x15 / 设计师
            :mod (s12x16 / 每队))
        :ARG1 (s12x2 / 设计-01
            :ARG0 s12x15
            :ARG1 (s12a3 / and
                :op1 (s12x9 / 礼服
                    :ARG1-of (s12x10 / 用作-01
                        :ARG2 (s12x11 / 拍摄-01
                            :ARG1 (s12x12 / 广告
                                :mod (s12x13 / 电视))
                            :aspect process)
                        :aspect state)
                    :quant 4
                    :unit (s12x14 / 款))
                :op2 (s12x3 / 礼服
                    :unit (s12x4 / 款)
                    :quant 2
                    :ARG1-of (s12x5 / 用作-01
                        :ARG2 (s12x6 / 出席-01
                            :ARG1 (s12x7 / 发布会
                                :topic (s12x8 / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13x14 / 设计师
            :part (s13x15 / 每队))
        :ARG1 (s13a3 / and
            :op1 (s13x16 / 预算
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13m / monetary-quantity
                        :unit (s13x17 / 美元)
                        :quant 1200)
                    :aspect state))
            :op2 (s13x18 / 时间
                :ARG1-of (s13i3 / identity-91
                    :ARG2 (s13t / temporal-quantity
                        :unit (s13x19 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s13x20 / 完成-01
            :ARG0 s13x14
            :ARG1 (s13x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s13x7 / 获得-01
        :ARG0 (s13x8 / 优胜者
            :unit (s13x26 / 位)
            :quant 2)
        :ARG1 (s13x9 / 权
            :mod (s13x10 / 豁免-01
                :ARG1 (s13x11 / 淘汰-01
                    :aspect process
                    :place (s13x12 / 挑战
                        :mod (s13x13 / 下一场)))
                :aspect process))
        :aspect performance
        :mod (s13x49 / 不仅))
    :op3 (s13a2 / and
        :op1 (s13x / 穿-01
            :ARG0 (s13i4 / individual-person
                :name (s13n / name
                    :op1 "海迪"))
            :ARG1 (s13x4 / 设计-01
                :ARG0 s13x8
                :mod (s13x6 / 优胜)
                :aspect performance
                :unit (s13x27 / 款)
                :quant 2)
            :mod (s13x5 / 分别)
            :aspect performance)
        :op2 (s13x2 / 拍摄-00
            :ARG1 s13i4
            :ARG2 (s13x22 / 广告
                :mod (s13x23 / 电视))
            :aspect performance)
        :op3 (s13x3 / 出席-01
            :ARG0 s13i4
            :ARG1 (s13x24 / 发布会
                :topic (s13x25 / 香水))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14x15 / 设计师
        :part (s14x16 / 每队))
    :ARG1 (s14x8 / 作为-01
        :ARG1 (s14a2 / and
            :op1 (s14x11 / 花)
            :op2 (s14x12 / 素材
                :material (s14x13 / 五金)))
        :ARG2 (s14x14 / 材料
            :place (s14x17 / 挑战
                :mod (s14x18 / 本次)))
        :purpose (s14x2 / 设计-01
            :ARG0 s14x15
            :ARG1 (s14x3 / 系列
                :ARG0-of (s14x4 / 包含-01
                    :ARG1 (s14x5 / 设计
                        :quant 6
                        :unit (s14x6 / 款))
                    :aspect state)
                :quant 1
                :unit (s14x7 / 个))
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15x14 / 设计师
            :part (s15x15 / 每队))
        :ARG1 (s15a3 / and
            :op1 (s15x16 / 预算
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15m / monetary-quantity
                        :unit (s15x17 / 美元)
                        :quant 2500)
                    :aspect state))
            :op2 (s15x18 / 时间
                :ARG1-of (s15i3 / identity-91
                    :ARG2 (s15t / temporal-quantity
                        :unit (s15x19 / 天)
                        :quant 2)
                    :aspect state)))
        :purpose (s15x20 / 完成-01
            :ARG0 s15x14
            :ARG1 (s15x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15x7 / 获得-01
        :ARG0 (s15x8 / 优胜者)
        :ARG1 (s15x9 / 权
            :mod (s15x10 / 豁免-01
                :ARG1 (s15x11 / 淘汰-01
                    :ARG1 s15x8
                    :aspect process
                    :place (s15x12 / 挑战
                        :mod (s15x13 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 选择-01
        :ARG0 (s16x3 / 设计师
            :part (s16o2 / organization
                :name (s16n4 / name
                    :op1 "梦之队")))
        :ARG1 (s16x4 / 队员
            :quant 2
            :unit (s16x5 / 名)
            :part-of (s16o3 / organization
                :name (s16n5 / name
                    :op1 "保持真我队"))
            :ARG0-of (s16x6 / 加入-01
                :ARG1 s16o2
                :aspect performance))
        :place (s16x7 / 挑战
            :mod (s16x8 / 本次))
        :aspect performance
        :reason (s16h / have-mod-91
            :ARG0 (s16x10 / 人数
                :part (s16x11 / 队
                    :quant 2))
            :ARG2 (s16x12 / 不均)))
    :op2 (s16x / 选择-01
        :ARG0 s16o2
        :ARG1 (s16a / and
            :op1 (s16i2 / individual-person
                :name (s16n2 / name
                    :op1 "Layana"))
            :op2 (s16i3 / individual-person
                :name (s16n / name
                    :op1 "Stanley")))
        :aspect performance
        :mod (s16x9 / 结果)))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17x4 / 选择-01
        :ARG0 (s17o / organization
            :name (s17n2 / name
                :op1 "保持真我队"))
        :ARG1 (s17x5 / 队员
            :unit (s17x6 / 名)
            :quant 1
            :part (s17o2 / organization
                :name (s17n3 / name
                    :op1 "梦之队"))
            :ARG0-of (s17x3 / 加入-01
                :ARG1 s17o))
        :aspect performance
        :mod (s17x7 / 同样))
    :ARG2 (s17x / 选择-01
        :ARG0 s17o
        :ARG1 (s17i2 / individaul-person
            :name (s17n / name
                :op1 "Michelle"))
        :aspect performance
        :mod (s17x2 / 结果)))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18x8 / 设计师
        :part (s18x9 / 每队))
    :ARG1 (s18x7 / 作为-01
        :ARG1 (s18x10 / 胶带)
        :ARG2 (s18x11 / 材料
            :place (s18x12 / 挑战
                :mod (s18x13 / 本次)))
        :purpose (s18x2 / 设计-01
            :ARG0 s18x8
            :ARG1 (s18x3 / 礼裙
                :quant 1
                :unit (s18x4 / 款)
                :topic (s18x5 / 晚会
                    :mod (s18x6 / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18x21 / 后
        :op1 (s18x18 / 选择-01
            :ARG0 (s18x15 / 设计师
                :mod (s18x16 / 剩下)
                :mod (s18x17 / 十强))
            :ARG1 (s18x19 / 拍档
                :mod s18x15)
            :mod (s18x14 / 重新)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19x14 / 设计师)
        :ARG2 (s19x15 / 时间
            :ARG0-of (s19x16 / 不足-01
                :ARG2 (s19t / temporal-quantity
                    :unit (s19x17 / 天)
                    :quant 1)
                :aspect state))
        :purpose (s19x20 / 完成-01
            :ARG1 (s19x21 / 作品)
            :aspect performance)
        :aspect state
        :place (s19x18 / 挑战
            :mod (s19x19 / 本次)))
    :op2 (s19x / 前往-01
        :ARG0 s19x14
        :ARG1 (s19x7 / 晚会
            :topic (s19x8 / 毕业)
            :place (s19x9 / 学校
                :mod (s19x10 / 某)))
        :purpose (s19x3 / 展示-01
            :ARG1 (s19x2 / 设计-01
                :ARG0 s19x14)
            :ARG2 (s19x4 / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19x5 / 投选-00
        :ARG0 s19x4
        :ARG1 (s19x6 / 设计-01
            :ARG0 s19x14
            :ARG1-of (s19x11 / 心爱-01
                :ARG0 s19x4))
        :aspect performance
        :manner (s19x12 / 投票-01
            :ARG0 s19x4)))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 获得-01
        :ARG0 (s20x7 / 优胜者
            :place (s20x8 / 挑战
                :mod (s20x9 / 本次)))
        :ARG1 (s20x2 / 权
            :mod (s20x3 / 豁免-01
                :ARG1 (s20x6 / 淘汰-01
                    :aspect process)
                :ARG2 (s20x4 / 挑战
                    :mod (s20x5 / 下一场)
                    :ord (s20o / ordinal-entity
                        :quant 1
                        :unit (s20x10 / 个)
                        :range (s20x11 / 本季)
                        :mod (s20x12 / 最后)))
                :aspect process))
        :aspect state
        :modal-strength full-affirmative))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 须-01
        :ARG0 (s21x3 / 设计师)
        :ARG1 (s21i2 / implicit-predicate
            :ARG0 (s21x4 / 人
                :quant 2)
            :ARG2 (s21x5 / 队
                :quant 1)
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 须-01
        :ARG1 (s21a2 / and
            :op1 (s21x23 / 为-01
                :ARG0 (s21m / museum
                    :name (s21n2 / name
                        :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21x24 / 灵感)
                :aspect state)
            :op2 (s21x18 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x19 / 软件
                    :ARG1-of (s21x20 / 提供-01
                        :ARG0 (s21c / company
                            :name (s21n / name
                                :op1 "惠普公司"))
                        :aspect performance)
                    :topic (s21x21 / 设计-01
                        :ARG1 (s21x22 / 布料)
                        :aspect process))
                :purpose (s21x15 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21x28 / 布料
                        :mod (s21x29 / 花纹))
                    :aspect performance)
                :aspect performance)
            :op3 (s21x7 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x8 / 布料
                    :ARG1-of (s21i3 / implicit-predicate
                        :ARG0 s21x3
                        :aspect performance))
                :purpose (s21x6 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21a4 / and
                        :op1 (s21x10 / 时装
                            :mod (s21x11 / 前卫派)
                            :quant 1
                            :unit (s21x12 / 款))
                        :op2 (s21x13 / 成衣
                            :quant 1
                            :unit (s21x14 / 款)))
                    :aspect performance)
                :aspect performance))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22h / have-91
        :ARG1 (s22x27 / 设计师
            :part (s22x28 / 每队))
        :ARG2 (s22x8 / 预算
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22m / monetary-quantity
                    :quant 200
                    :unit (s22x9 / 美元))
                :aspect state))
        :aspect state
        :purpose (s22x4 / 购买-01
            :ARG0 s22x27
            :ARG1 (s22x6 / 布料
                :mod (s22x7 / 其他))
            :aspect performance))
    :op2 (s22h2 / have-91
        :ARG1 s22x27
        :ARG2 (s22x / 时间
            :ARG1-of (s22i3 / identity-91
                :ARG2 (s22t2 / temporal-quantity
                    :quant 2
                    :unit (s22x5 / 天))
                :aspect state))
        :purpose (s22x2 / 完成-01
            :ARG0 s22x27
            :ARG1 (s22x3 / 作品)
            :aspect performance)
        :aspect state))

# ::snt 23
# sentence level graph:
(s23x / 获得-01
    :ARG0 (s23x2 / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23x3 / 计算机
            :mod (s23x5 / 笔记本)
            :quant 1
            :unit (s23x6 / 部))
        :op2 (s23m / monetary-quantity
            :value 10000
            :unit (s23x4 / 美元)
            :ARG1-of (s23x7 / 提供-01
                :ARG0 (s23c / company
                    :name (s23n / name
                        :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 告知-01
    :ARG1 (s24a / and
        :op1 (s24x5 / 进行-04
            :ARG0 (s24x10 / 挑战
                :quant (s24x11 / 所有))
            :ARG1-of (s24h / have-manner-91
                :ARG2 (s24x12 / 队制)
                :polarity -
                :aspect state)
            :range (s24x7 / 起
                :op1 (s24x8 / 挑战
                    :mod (s24x9 / 本次)))
            :aspect performance)
        :op2 (s24x6 / 协助-02
            :ARG0 (s24x13 / 助手
                :topic (s24x14 / 缝纫))
            :ARG1 (s24x15 / 设计师)
            :ARG2 (s24x16 / 完成-01
                :ARG1 (s24x17 / 作品)
                :aspect performance)
            :place (s24x18 / 挑战
                :mod (s24x19 / 其后))
            :ARG1-of (s24h2 / have-reason-91
                :ARG2 (s24i3 / identity-91
                    :ARG1 (s24x20 / 本季)
                    :ARG2 (s24x21 / 赛季
                        :manner (s24x22 / 团体)))
                :aspect state)
            :aspect performance)
        :op3 (s24i2 / identity-91
            :ARG1 s24x13
            :ARG2 (s24x23 / 设计师
                :ARG1 (s24x24 / 淘汰-01
                    :temporal (s24x25 / 早前)
                    :aspect performance))
            :aspect state
            :mod (s24x26 / 却)))
    :ARG2 (s24x2 / 设计师
        :mod (s24x3 / 五强)
        :ARG0-of (s24x4 / 剩下-01
            :aspect state))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25x / 设计-01
        :ARG0 (s25x13 / 设计师)
        :ARG1 (s25x2 / 时装
            :unit (s25x5 / 套)
            :quant 1
            :mod (s25x11 / 封面
                :part (s25x12 / 杂志)))
        :affectee (s25p / publication
            :name (s25n / name
                :op1 "美丽佳人"))
        :place (s25x3 / 挑战
            :mod (s25x4 / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25x10 / 设计师
            :mod (s25x14 / 每位))
        :ARG2 (s25a2 / and
            :op1 (s25x8 / 预算
                :mod (s25m / monetary-quantity
                    :unit (s25x9 / 美元)
                    :quant 250))
            :op2 (s25x6 / 时间
                :mod (s25t / temporal-quantity
                    :unit (s25x7 / 天)
                    :quant 1)))
        :aspect state
        :purpose (s25x15 / 完成-01
            :ARG0 s25x10
            :ARG1 (s25x16 / 作品)
            :aspect performance)))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 穿-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26x2 / 设计
            :mod (s26x3 / 优胜))
        :aspect performance)
    :op2 (s26x4 / 刊载-01
        :ARG0 (s26x5 / 封面
            :part (s26m / magazine
                :name (s26n2 / name
                    :op1 "美丽佳人"
                    :op2 "美国版")
                :time (s26d / date-entity
                    :year 2013
                    :month 5)))
        :ARG1 s26x
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27x14 / 设计师)
    :ARG1 (s27x7 / 前往-01
        :ARG0 s27x14
        :ARG1 (s27x9 / 时尚之都
            :place (s27c / continent
                :name (s27n / name
                    :op1 "欧洲"))
            :ARG1-of (s27i2 / include-91
                :ARG2 (s27a2 / and
                    :op1 (s27c2 / city
                        :name (s27n2 / name
                            :op1 "伦敦"))
                    :op2 (s27c3 / city
                        :name (s27n3 / name
                            :op1 "巴黎"))
                    :op3 (s27c4 / city
                        :name (s27n4 / name
                            :op1 "柏林"))
                    :op4 (s27c5 / city
                        :name (s27n5 / name
                            :op1 "巴塞罗那")))))
        :companion (s27x10 / 助手
            :topic (s27x11 / 缝纫)
            :ARG1-of (s27i3 / implicit-predicate
                :ARG0 s27x14))
        :purpose (s27a3 / and
            :op1 (s27x8 / 汲取-01
                :ARG0 s27x14
                :ARG1 (s27x12 / 灵感)
                :aspect performance)
            :op2 (s27x2 / 设计-01
                :ARG0 s27x14
                :ARG1 (s27x3 / 时装
                    :manner (s27x4 / 定制)
                    :quant 1
                    :unit (s27x6 / 款)
                    :mod (s27x5 / 高级))
                :aspect performance))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28i2 / identity-91
    :ARG1 (s28x / 挑战
        :mod (s28x4 / 本次))
    :ARG2 (s28x3 / 生死战
        :ARG1-of (s28i3 / identity-91
            :ARG2 (s28a / and
                :op1 (s28x5 / 运用-01
                    :ARG0 (s28i4 / individual-person
                        :name (s28n / name
                            :op1 "Michelle")
                        :ARG1-of (s28x7 / 淘汰-01
                            :mod (s28x8 / 险)
                            :aspect performance))
                    :ARG1 (s28x9 / 机会
                        :ord (s28o / ordinal-entity
                            :value 2
                            :unit (s28x10 / 次))
                        :ARG1-of (s28x11 / 给予-01
                            :ARG0 (s28x12 / 评审
                                :refer-number plural)
                            :ARG2 s28i4))
                    :aspect performance)
                :op2 (s28x6 / 须-01
                    :ARG0 s28i4
                    :ARG1 (s28x13 / 留-01
                        :ARG0 s28i4
                        :ARG1 (s28c / city
                            :name (s28n2 / name
                                :op1 "纽约市"))
                        :mod (s28x14 / 却)
                        :purpose (s28x15 / 找寻-01
                            :ARG0 s28i4
                            :ARG1 (s28x16 / 灵感)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect state))
    :mod (s28x2 / 同样))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG0 (s29x8 / 设计师
        :mod (s29x9 / 每位))
    :ARG1 (s29a / and
        :op1 (s29x3 / 预算
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29m / monetary-quantity
                    :quant 1000
                    :unit (s29x4 / 美元))
                :aspect state))
        :op2 (s29x5 / 时间
            :ARG1-of (s29i3 / identity-91
                :ARG2 (s29t / temporal-quantity
                    :quant 2
                    :unit (s29x6 / 天))
                :aspect state)))
    :purpose (s29x / 完成-01
        :ARG0 s29x8
        :ARG1 (s29x7 / 作品)
        :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i2 / identity-91
        :ARG1 (s30x2 / 挑战
            :mod (s30x3 / 本次))
        :ARG2 (s30x / 挑战
            :ord (s30o / ordinal-entity
                :range (s30x11 / 本季)
                :value 1
                :mod (s30x12 / 最后)
                :unit (s30x13 / 场)))
        :mod (s30x14 / 同样)
        :aspect state)
    :op2 (s30x4 / 选出-01
        :ARG0 (s30x10 / 评审
            :refer-number plural)
        :ARG1 (s30x5 / 设计师
            :ARG1 (s30x6 / 晋身-00
                :ARG1 (s30x7 / 时装周)
                :aspect performance))
        :place (s30x8 / 挑战
            :mod (s30x9 / 本次))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x30 / 须-01
        :ARG0 (s31x2 / 设计师
            :mod (s31x3 / 四强)
            :ARG0-of (s31x4 / 剩下-01
                :aspect state))
        :ARG1 (s31x5 / 运用-01
            :ARG0 s31x2
            :ARG1 (s31x6 / 预算
                :ARG1-of (s31i2 / identity-91
                    :ARG2 (s31m / monetary-quantity
                        :unit (s31x8 / 美元)
                        :quant 10000)
                    :aspect state))
            :purpose (s31x / 设计-01
                :ARG0 s31x2
                :ARG1 (s31x13 / 系列
                    :ARG0-of (s31x14 / 包含-01
                        :ARG1 (s31x31 / 设计
                            :unit (s31x32 / 款)
                            :quant 12)
                        :aspect state)
                    :unit (s31x33 / 个)
                    :quant 1
                    :topic (s31x34 / 秋装))
                :aspect performance
                :range (s31x7 / 内
                    :op1 (s31t2 / temporal-quantity
                        :quant 4
                        :unit (s31x9 / 月))))
            :aspect performance))
    :op2 (s31x10 / 拜访-01
        :ARG0 (s31i3 / individual-person
            :name (s31n / name
                :op1 "提姆·冈恩"))
        :ARG1 s31x2
        :aspect performance
        :manner (s31x12 / 亲自)
        :temporal (s31x11 / 期间
            :op1 (s31x15 / 工作-01
                :ARG0 s31x2)))
    :op3 (s31x16 / 指导-01
        :ARG0 s31i3
        :ARG1 s31x2
        :temporal s31x11
        :manner s31x12
        :aspect performance)
    :op4 (s31x19 / 协助-02
        :ARG0 (s31x26 / 助手
            :topic (s31x27 / 缝纫))
        :ARG1 s31x2
        :ARG2 (s31x20 / 完成-01
            :ARG1 (s31x22 / 设计)
            :aspect performance)
        :temporal (s31x17 / 后
            :op1 (s31x18 / 回到-01
                :ARG0 s31x2
                :ARG1 (s31c / city
                    :name (s31n2 / name
                        :op1 "纽约"))
                :aspect performance))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32x16 / 设计师
            :mod (s32x17 / 四强))
        :ARG2 (s32x9 / 展示-00
            :ARG0 s32x16
            :ARG1 (s32x2 / 设计-01
                :ARG0 s32x16
                :quant 3
                :unit (s32x11 / 款)
                :ARG1-of (s32i2 / include-91
                    :ARG2 (s32x3 / 系列
                        :possessor s32x16)
                    :aspect state)
                :aspect performance)
            :ARG2 (s32x19 / 评审
                :refer-number plural)
            :aspect performance)
        :temporal (s32x18 / 后
            :op1 (s32x15 / 回到-01
                :ARG0 s32x16
                :ARG1 (s32c / city
                    :name (s32n / name
                        :op1 "纽约"))
                :aspect performance))
        :ARG1-of (s32h / have-reason-91
            :ARG2 (s32x10 / 晋身-00
                :ARG0 (s32x12 / 人
                    :quant 3
                    :mod (s32x14 / 只有))
                :ARG1 (s32x13 / 时装周)
                :aspect performance)
            :aspect state))
    :op2 (s32x5 / 选出-01
        :ARG0 (s32x4 / 评审)
        :ARG1 (s32x6 / 设计师
            :ARG0-of (s32x7 / 晋身-00
                :ARG1 (s32x8 / 时装周)
                :aspect performance))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33x24 / 设计师
        :mod (s33x25 / 三强))
    :ARG1 (s33a3 / and
        :op1 (s33x9 / 运用-01
            :ARG0 s33x24
            :ARG1 (s33x10 / 时间
                :mod (s33x11 / 剩下))
            :purpose (s33x4 / 完成-01
                :ARG0 s33x24
                :ARG1 (s33x8 / 工作
                    :ARG1-of (s33i2 / include-91
                        :ARG2 (s33a / and
                            :op1 (s33x17 / 试-01
                                :ARG0 (s33x18 / 模特儿)
                                :ARG1 (s33x22 / 衣)
                                :aspect performance)
                            :op2 (s33x12 / 讨论-01
                                :ARG0 s33x24
                                :ARG1 (s33x14 / 设计-01
                                    :topic (s33x16 / 发型)
                                    :topic (s33x15 / 化妆)
                                    :aspect performance)
                                :companion (s33x13 / 造型师)
                                :aspect performance))
                        :aspect state)
                    :ARG1-of (s33i3 / identity-91
                        :ARG2 (s33x7 / 准备-01
                            :ARG0 s33x24
                            :ARG1 (s33x19 / 系列
                                :part-of (s33x20 / 时装周
                                    :mod (s33x21 / 最后)))
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s33x2 / 展示-01
            :ARG0 s33x24
            :ARG1 (s33x3 / 系列
                :topic (s33x5 / 时装)
                :possessor s33x24)
            :place (s33x6 / 时装周)
            :temporal (s33x23 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34x11 / 评审
        :refer-number plural)
    :ARG1 (s34x3 / 冠军
        :mod (s34x4 / 本季))
    :aspect performance
    :purpose-of (s34x2 / 点出-01
        :ARG0 s34x11
        :ARG1 (s34a2 / and
            :op1 (s34x6 / 优点)
            :op2 (s34x7 / 缺点)
            :part (s34x8 / 系列
                :mod (s34x9 / 其)))
        :aspect performance)
    :temporal (s34x5 / 最后))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i2 / identity-91
        :ARG1 (s35x2 / 本集)
        :ARG2 (s35x / 回顾-01
            :ARG1 (s35i3 / implicit-argument
                :ord (s35o2 / ordinal-entity
                    :value 11
                    :unit (s35x11 / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35x3 / 回顾-01
        :ARG0 (s35x6 / 设计师
            :quant (s35x7 / 所有)
            :part s35i3)
        :ARG1 (s35x4 / 往事
            :mod (s35x5 / 本季))
        :manner (s35x12 / 一同)
        :companion (s35x8 / 编辑
            :topic (s35x9 / 时尚)
            :ARG3-of (s35h / have-org-role-91
                :ARG2 (s35m / magazine
                    :name (s35n / name
                        :op1 "美丽佳人")))
            :mod (s35x10 / 高级))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :overlap s1i2)
        (document-creation-time :before s2x)
        (s2x :overlap s2i2)
        (s2i2 :overlap s2x6)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x23)
        (s3x23 :overlap s3x15)
        (s3x15 :overlap s3i7)
        (document-creation-time :before s4x)
        (document-creation-time :before s5x)
        (s5x :overlap s5x4)
        (s5x :overlap s5x13)
        (s5x :overlap s5x14)
        (s5x :overlap s5x20)
        (s5x :overlap s5x27)
        (s5x27 :overlap s5x22)
        (s5x22 :before s5x24)
        (document-creation-time :before s6x)
        (s6x :overlap s6x2)
        (s6x :overlap s6x8)
        (document-creation-time :before s7x)
        (s7x :overlap s7x2)
        (s7x2 :before s7x3)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x8 :overlap s8x2)
        (s8x2 :overlap s8x6)
        (s8x6 :overlap s8x10)
        (document-creation-time :before s9h)
        (s9h :overlap s9x18)
        (s9h :after s9x11)
        (s9x11 :overlap s9x4)
        (s9x4 :overlap s9x15)
        (document-creation-time :before s10x)
        (s10x :overlap s10x15)
        (s10x15 :overlap s10x19)
        (s10x15 :before s10x26)
        (s10x :overlap s10x2)
        (document-creation-time :before s11h)
        (s11h :overlap s11x37)
        (s11h :after s11x3)
        (s11x3 :overlap s11x6)
        (s11x6 :overlap s11x10)
        (s11x3 :overlap s11x5)
        (s11x5 :before s11x)
        (document-creation-time :before s12x)
        (s12x :overlap s12x17)
        (s12x17 :overlap s12x21)
        (s12x21 :overlap s12x22)
        (s12x :overlap s12x27)
        (s12x27 :overlap s12x2)
        (s12x10 :overlap s12x11)
        (s12x2 :overlap s12x6)
        (s12x2 :after s12x5)
        (s12x2 :after s12x5)
        (document-creation-time :before s13h)
        (s13h :overlap s13x20)
        (s13h :after s13x7)
        (s13x7 :overlap s13x10)
        (s13x10 :overlap s13x11)
        (s13x7 :after s13x)
        (s13x :before s13x4)
        (s13x :overlap s13x2)
        (s13x :overlap s13x3)
        (s14x8 :overlap s14x2)
        (document-creation-time :before s15h)
        (s15h :overlap s15x20)
        (s15h :after s15x7)
        (s15x7 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (document-creation-time :before s16x2)
        (s16x2 :overlap s16x6)
        (s16x2 :overlap s16x)
        (document-creation-time :before s17x4)
        (s17x4 :overlap s17x3)
        (s17x4 :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :overlap s18x7)
        (s18x7 :overlap s18x2)
        (s18x2 :before s18x18)
        (document-creation-time :before s19h)
        (s19h :overlap s19x16)
        (s19h :overlap s19x20)
        (s19x20 :after s19x)
        (s19x :overlap s19x3)
        (s19x3 :before s19x2)
        (s19x :after s19x5)
        (s19x5 :before s19x6)
        (s19x5 :overlap s19x11)
        (s19x5 :overlap s19x12)
        (document-creation-time :before s20x)
        (document-creation-time :overlap s21x)
        (s21x :overlap s21i2)
        (s21x :overlap s21x2)
        (s21x2 :overlap s21x23)
        (s21x2 :overlap s21x18)
        (s21x18 :overlap s21x20)
        (s21x18 :overlap s21x15)
        (s21x2 :overlap s21x7)
        (s21x7 :overlap s21i3)
        (s21x7 :overlap s21x6)
        (document-creation-time :before s22h)
        (s22h :overlap s22x4)
        (s22h :overlap s22h2)
        (s22h2 :overlap s22x2)
        (s22x2 :after s23x)
        (s23x :overlap s23x7)
        (document-creation-time :before s24x)
        (s24x :after s24x5)
        (s24x :after s24x6)
        (s24x6 :overlap s24x16)
        (s24x :after s24i2)
        (s24i2 :before s24x24)
        (s24x :overlap s24x4)
        (document-creation-time :before s25x)
        (s25x :overlap s25h)
        (s25h :overlap s25x15)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (document-creation-time :before s27x)
        (s27x :overlap s27x7)
        (s27x7 :overlap s27i2)
        (s27x7 :overlap s27x8)
        (s27x7 :overlap s27x2)
        (document-creation-time :before s28i2)
        (s28i2 :overlap s28x5)
        (s28x5 :before s28x7)
        (s28x7 :overlap s28x11)
        (s28x5 :overlap s28x6)
        (s28x6 :overlap s28x13)
        (s28x13 :overlap s28x15)
        (document-creation-time :before s29h)
        (s29h :overlap s29x)
        (document-creation-time :before s30i2)
        (s30i2 :overlap s30x4)
        (s30x4 :overlap s30x6)
        (document-creation-time :before s31x30)
        (s31x30 :overlap s31x4)
        (s31x30 :overlap s31x5)
        (s31x5 :overlap s31x)
        (s31x :overlap s31x14)
        (s31x30 :overlap s31x10)
        (s31x10 :overlap s31x15)
        (s31x10 :overlap s31x16)
        (s31x16 :overlap s31x19)
        (s31x19 :overlap s31x20)
        (s31x19 :before s31x18)
        (document-creation-time :before s32x)
        (s32x :overlap s32x9)
        (s32x9 :before s32x2)
        (s32x9 :overlap s32i2)
        (s32x9 :before s32x15)
        (s32x :overlap s32x5)
        (s32x :after s32x5)
        (s32x5 :overlap s32x7)
        (document-creation-time :before s33x)
        (s33x :overlap s33x9)
        (s33x9 :overlap s33x4)
        (s33x4 :overlap s33i2)
        (s33i2 :overlap s33x17)
        (s33x17 :overlap s33x12)
        (s33x12 :overlap s33x14)
        (s33i2 :overlap s33i3)
        (s33i3 :overlap s33x7)
        (s33x9 :after s33x2)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (document-creation-time :before s35i2)
        (s35i2 :overlap s35x)
        (s35x :overlap s35x3))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x6)
        (root :modal author)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x23)
        (author :full-affirmative s3i6)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3i7)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x20)
        (author :full-affirmative s5i2)
        (author :neutral-affirmative s5x)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x22)
        (author :full-affirmative s5i3)
        (author :neutral-affirmative s5x27)
        (root :modal author)
        (author :full-affirmative s6x10)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x3)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x10)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (s9x14 :full-affirmative s9x4)
        (s9x4 :unspecified s9x15)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (root :modal author)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x26)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x2)
        (root :modal author)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (s11x31 :full-affirmative s11x6)
        (s11x6 :unspecified s11x10)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (root :modal author)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x)
        (s12x :unspecified s12x17)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x27)
        (s12x27 :unspecified s12x2)
        (author :full-affirmative s12x18)
        (root :modal author)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (s13x14 :full-affirmative s13x10)
        (s13x10 :unspecified s13x11)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (root :modal author)
        (author :full-affirmative s14x15)
        (s14x15 :full-affirmative s14x)
        (s14x :unspecified s14x2)
        (author :full-affirmative s14x15)
        (root :modal author)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (s15x14 :full-affirmative s15x10)
        (s15x10 :unspecified s15x11)
        (s15x14 :full-affirmative s15x7)
        (s15x7 :unspecified s15x10)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :neutral-affirmative s16x2)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :neutral-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x2)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x7)
        (author :full-affirmative s18x8)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x20)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x5)
        (root :modal author)
        (s21x3 :full-affirmative s21x)
        (s21x :unspecified s21i2)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x23)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x15)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x18)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x6)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x7)
        (root :modal author)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22h)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22i3)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22h2)
        (root :modal author)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x16)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x6)
        (author :full-affirmative s24x24)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x4)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x15)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x4)
        (root :modal author)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x8)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x2)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x7)
        (root :modal author)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x15)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x13)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (author :full-negative s28i4)
        (root :modal author)
        (author :full-affirmative s29i2)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29h)
        (root :modal author)
        (author :full-affirmative s30i2)
        (author :neutral-affirmative s30x6)
        (author :full-affirmative s30x4)
        (root :modal author)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (s32x16 :full-affirmative s32x)
        (s32x :unspecified s32x9)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :partial-affirmative s32x16)
        (author :full-affirmative s32x16)
        (root :modal author)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x17)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x14)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x12)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x4)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x9)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x2)
        (author :full-affirmative s33x24)
        (root :modal author)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35i2)
        (author :full-affirmative s35x3))
    :coref ((s1s :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4x3)
        (s5x2 :same-entity s6x11)
        (s5m3 :same-entity s6m2)
        (s5c2 :same-entity s6c)
        (s4x3 :same-entity s7x6)
        (s4x2 :same-entity s7x13)
        (s7c :same-entity s8c)
        (s7x13 :same-entity s8x15)
        (s9x14 :same-entity s10x3)
        (s11x31 :same-entity s12x18)
        (s12x18 :same-entity s12x15)
        (s3i4 :same-entity s12i2)
        (s12x15 :same-entity s13x14)
        (s12i2 :same-entity s13i4)
        (s13x14 :same-entity s14x15)
        (s14x15 :same-entity s15x14)
        (s7x5 :same-entity s16x11)
        (s16o3 :same-entity s17o)
        (s16o2 :same-entity s17o2)
        (s18x8 :same-entity s19x14)
        (s7x6 :same-entity s20x11)
        (s21x3 :same-entity s22x27)
        (s21c :same-entity s23c)
        (s24x2 :same-entity s25x13)
        (s3m :same-entity s25p)
        (s25p :same-entity s26m)
        (s25x13 :same-entity s27x14)
        (s24x13 :same-entity s27x10)
        (s17i2 :same-entity s28i4)
        (s8c :same-entity s28c)
        (s27x14 :same-entity s29x8)
        (s1s :same-entity s30x13)
        (s24x20 :same-entity s30x11)
        (s28x12 :same-entity s30x10)
        (s3i8 :same-entity s31i3)
        (s28c :same-entity s31c)
        (s31x2 :same-entity s32x16)
        (s30x10 :same-entity s32x4)
        (s31c :same-entity s32c)
        (s32x12 :same-entity s33x24)
        (s32x4 :same-entity s34x11)
        (s33x3 :same-entity s34x8)
        (s1s :same-entity s35i3)
        (s4x2 :same-entity s35x6)
        (s26m :same-entity s35m)))

### Differences between run 1 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: identity-91 :ARG1 show; show; show :name name; 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity :unit 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 节目 :quant 1; 节目 :unit 个; 个 ... (5 more)
  you have, the gold does not: 首播-01 :ARG0 country; 首播-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :part 季; 季 :ord ordinal-entity; identity-91 :ARG1 broadcast-program; 节目 :mod 竞赛; 竞赛; 竞赛 :mod 实境; 节目 :topic 设计-01
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and; and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 以往; 有别-01 :aspect state; and :op2 identity-91; identity-91 :ARG1 本季; 赛季 :mod 团体; 团体 ... (5 more)
  you have, the gold does not: None; None :op1 有别于-00; 有别于-00; 有别于-00 :ARG1 季; 季; 季 :mod None; None; 有别于-00 :ARG2 季; 季; 季 :mod None; None; 季 :mod None; None; 有别于-00 :aspect state ... (8 more)
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: and; and :op1 identity-91; 主持人 :mod 本季; 本季; name :op1 "海蒂·克隆"; identity-91 :ARG2 名模; 名模; 名模 :mod 超级; 超级; identity-91 :mod 同样; 同样; and :op2 担任-01; 评审 :mod 常座; 常座 ... (27 more)
  you have, the gold does not: None; None :op1 identity-91; 主持人 :mod 季; 季; 季 :mod None; None; name :op1 "海蒂"; name :op2 "·"; name :op3 "克隆"; individual-person :mod None; None; None :mod None; None; None :op2 担任-01 ... (26 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 设计师 :unit 位; 位; 争取-01 :ARG2 头衔; 头衔 :mod 冠军; 冠军; 争取-01 :aspect performance; 争取-01 :temporal 本季; 本季
  you have, the gold does not: None; None :ARG1 季; 季; 季 :mod None; None; None :ARG2 设计师; 设计师 :unit None; None; 争取-01 :ARG1 头衔; 头衔 :mod None; None; 争取-01 :aspect activity; None :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and; and :op1 得到-01; 设计师 :mod 冠军; 冠军; 得到-01 :ARG1 and; and; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; name :op1 "美丽佳人"; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志 ... (45 more)
  you have, the gold does not: 设计师 :mod None; None; 得到-01 :ARG1 None; None; None :op1 专访; 专访; 专访 :mod None; None; 专访 :place 内页; magazine :part 内页; name :op1 "美丽"; name :op2 "佳人"; 专访 :aspect state; None :op2 汽车 ... (23 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 设计师 :mod 冠军; 冠军; 得到-01 :ARG1 and; and; and :op1 机会; identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01 :ARG0 magazine; name :op1 "美丽佳人"; 刊登-01 :aspect performance; and :op2 monetary-quantity; 25000; monetary-quantity :unit 美元 ... (1 more)
  you have, the gold does not: 设计师 :mod None; None; 得到-01 :ARG1 None; None; None :op1 机会; 机会 :topic 刊登-01; 刊登-01 :ARG1 magazine; name :op1 "美丽"; name :op2 "佳人"; 刊登-01 :ARG2 模特儿; 刊登-01 :aspect process; None :op2 monetary-quantity; monetary-quantity :unit None; None
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and; and :op1 来到-01; 来到-01 :ARG0 设计师; 设计师 :unit 位; 位; 来到-01 :ARG1 city; and :op2 告知-01; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; identity-91 :ARG1 本季; 本季; 赛季 :manner 团体; 团体; and :op3 分-01 ... (9 more)
  you have, the gold does not: None; None :op1 来到-01; 来到-01 :ARG1 设计师; 设计师 :unit None; None; 来到-01 :goal city; None :op2 告知-01; 告知-01 :ARG1 identity-91; identity-91 :ARG1 季; 季; 季 :mod None; None; 赛季 :mod None; None ... (10 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :mod 每位; 每位; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 city; 为-02 :ARG1 灵感; 为-02 :aspect state; 为-02 :purpose 设计-01; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance ... (4 more)
  you have, the gold does not: 设计师 :mod None; None; 时装 :unit None; None; 风格 :possessor 设计师; 设计-01 :source 灵感; 灵感 :topic city; 设计-01 :aspect process
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; 每队 :part 设计师; 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 1000 ... (25 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod None; None; have-91 :ARG2 None; 完成-01 :aspect process; None :op1 预算; 预算 :quant 1000; 预算 :unit None; None; None :op2 temporal-quantity; temporal-quantity :unit None; None; None :op2 获得-01 ... (12 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :mod 每; 每; 须-01 :ARG1 设计-01; 包含-01 :ARG1 and; and; and :op1 侍应服; 侍应服; 侍应服 :mod 男 ... (42 more)
  you have, the gold does not: None; None :op1 设计-01; 设计师 :mod None; None; 制服 :unit None; None; 制服 :mod None; None; 包含-01 :ARG1 None; 设计-01 :purpose 俱乐部; 俱乐部 :mod None; None; 俱乐部 :mod None; None ... (34 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 500 ... (40 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod None; None; have-91 :ARG2 None; 完成-01 :aspect process; None :op1 预算; 预算 :quant 500; 预算 :unit None; None; None :op2 temporal-quantity; temporal-quantity :unit None; None; None :op2 获得-01 ... (21 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :quant 2; 须-01 :ARG1 设计-01; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01 :ARG1 company; company; company :name name ... (43 more)
  you have, the gold does not: None; None :op1 设计-01; 设计师 :mod None; None; None :quant 2; 礼服 :unit None; None; 礼服 :purpose 宣传-01; 宣传-01 :ARG1 品牌; 品牌 :mod None; None; name :op1 "「"; name :op2 "Surprise"; name :op3 "」" ... (17 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 1200 ... (55 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod None; None; have-91 :ARG2 None; 完成-01 :aspect process; None :op1 预算; 预算 :quant 1200; 预算 :unit None; None; None :op2 temporal-quantity; temporal-quantity :unit None; None; None :op2 获得-01 ... (34 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG1 and; and; and :op1 花; and :op2 素材; 素材 :material 五金; 五金; 作为-01 :ARG2 材料; 材料 :place 挑战 ... (9 more)
  you have, the gold does not: None; None :op1 作为-02; 作为-02; 作为-02 :ARG0 None; 作为-02 :ARG1 材料; 作为-02 :ARG2 挑战; 挑战 :mod None; None; 作为-02 :aspect state; None :op1 花; None :op2 素材; 素材 :mod None; None; None :op2 设计-01 ... (7 more)
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :unit 美元; 美元; monetary-quantity :quant 2500 ... (25 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod None; None; have-91 :ARG2 None; 完成-01 :aspect process; None :op1 预算; 预算 :quant 2500; 预算 :unit None; None; None :op2 temporal-quantity; temporal-quantity :unit None; None; None :op2 获得-01 ... (11 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 设计师 :part organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员 :unit 名; 名; organization :part 队员; organization; organization :name name; 加入-01 :ARG1 organization; 选择-01 :place 挑战; 挑战 ... (16 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 选择-01; 选择-01 :ARG0 team; team; team :name name; 选择-01 :ARG1 None; None :ARG2 不均-01; 不均-01; 不均-01 :ARG1 人数; 队 :part 人数; 不均-01 :aspect state; None :op1 individual-person ... (12 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员 :unit 名; 名; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; 选择-01 :mod 同样; 同样 ... (7 more)
  you have, the gold does not: None; None :ARG1 选择-01; 选择-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name; None :ARG2 选择-01; 选择-01 :ARG0 team; team; team :name name; 选择-01 :ARG1 加入-01 ... (9 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG1 胶带; 作为-01 :ARG2 材料; 材料 :place 挑战; 挑战 :mod 本次; 本次; 作为-01 :purpose 设计-01; 礼裙 :unit 款; 款 ... (16 more)
  you have, the gold does not: 设计师 :mod None; None; 礼裙 :unit None; None; 礼裙 :mod None; None; None :mod None; None; 设计-01 :manner 作为-02; 作为-02; 作为-02 :ARG0 胶带; 作为-02 :ARG1 材料; 作为-02 :ARG2 挑战; 挑战 :mod None ... (13 more)
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and; and :op1 have-91; have-91 :ARG2 时间; 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1; 不足-01 :aspect state; have-91 :place 挑战; 挑战 ... (22 more)
  you have, the gold does not: None; None :op1 have-91; 设计师 :mod None; None; have-91 :ARG2 None; None; None :quant 1; None :unit None; None; None :mod None; None; None :op2 前往-01; 晚会 :mod None; None ... (19 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :place 挑战; 挑战 :mod 本次; 本次; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01; 淘汰-01 :aspect process ... (15 more)
  you have, the gold does not: 获得-01 :ARG0 者; 者; 胜出-01 :ARG0 者; 胜出-01; 胜出-01 :topic 挑战; 挑战 :mod None; None; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod None; None; 豁免权 :temporal 挑战; 挑战 :mod None; None ... (10 more)
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队 :quant 1; implicit-predicate :aspect state; 须-01 :aspect state; and :op2 须-01 ... (37 more)
  you have, the gold does not: None; None :op1 运用-01; 运用-01 :manner 队; 队 :quant 2; 队 :unit None; None; 软件 :mod None; None; 设计-01 :ARG1 s21x布料; s21x布料; s21x布料 :mod None; None; 设计-01 :source 灵感; 灵感 :topic museum ... (16 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; 每队; have-91 :ARG2 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 200; monetary-quantity :unit 美元; 美元 ... (21 more)
  you have, the gold does not: None; None :ARG1 设计师; 设计师 :mod None; None; None :ARG2 None; None; None :op1 预算; 预算 :quant 200; 预算 :unit None; None; 预算 :purpose 购买-01; 布料 :mod None; None; 购买-01 :aspect process ... (6 more)
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG0 优胜者; 优胜者; 获得-01 :ARG1 and; and; and :op1 计算机; 计算机 :mod 笔记本; 笔记本; 计算机 :unit 部; 部; and :op2 monetary-quantity; monetary-quantity :value 10000; monetary-quantity :unit 美元; 美元
  you have, the gold does not: 获得-01 :ARG0 者; 者; 胜出-01 :ARG0 者; 胜出-01; 获得-01 :ARG1 None; None; None :op1 计算机; 计算机 :unit None; None; 计算机 :mod None; None; None :op2 monetary-quantity; monetary-quantity :quant 10000; monetary-quantity :unit None ... (1 more)
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and; and :op1 进行-04; 挑战 :quant 所有; 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 挑战 :mod 本次; 本次 ... (28 more)
  you have, the gold does not: None; None :ARG1 告知-01; 告知-01 :ARG1 进行-04; 进行-04 :polarity -; 挑战 :mod None; None; 进行-04 :manner 形式; 形式; 形式 :mod None; None; 进行-04 :temporal 起; 挑战 :mod None; None; 设计师 :mod None ... (18 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 设计-01; 时装 :unit 套; 套; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志; 设计-01 :affectee publication; publication; publication :name name; name :op1 "美丽佳人"; 设计-01 :place 挑战; 挑战 ... (21 more)
  you have, the gold does not: None; None :op1 设计-01; 设计师 :mod None; None; None :mod None; None; 时装 :unit None; None; 时装 :mod None; None; None :mod None; None; 设计-01 :purpose magazine; magazine ... (16 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and; and :op1 穿-01; name :op1 "乔丹娜·布鲁斯特"; 设计 :mod 优胜; 优胜; and :op2 刊载-01; 刊载-01; 刊载-01 :ARG0 封面; 封面 :part magazine; name :op1 "美丽佳人"; name :op2 "美国版"; magazine :time date-entity; 刊载-01 :ARG1 穿-01; 刊载-01 :aspect performance
  you have, the gold does not: None; None :op1 穿-01; name :op1 "乔丹娜"; name :op2 "·"; name :op3 "布鲁斯特"; 设计 :mod None; None; None :op2 刊登-01; 刊登-01; 刊登-01 :ARG1 上; 上; 上 :op1 封面; 号 :part 封面; 号 ... (10 more)
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 前往-01; 前往-01 :ARG1 时尚之都; 时尚之都; 时尚之都 :place continent; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; and; and :op1 city; and :op2 city; and :op3 city; and :op4 city ... (16 more)
  you have, the gold does not: 设计师 :mod None; None; 时装 :unit None; None; 时装 :mod None; None; 时装 :mod None; None; 设计-01 :manner 前往-01; 助手 :mod None; None; 前往-01 :goal None; None; None :op1 city ... (10 more)
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: 挑战 :mod 本次; 本次; identity-91 :ARG2 生死战; 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and; and :op1 运用-01; 运用-01 :ARG0 individual-person; 淘汰-01 :mod 险; 险; 机会 :ord ordinal-entity; ordinal-entity ... (18 more)
  you have, the gold does not: None; None :op1 identity-91; 挑战 :mod None; None; 挑战 :mod None; None; identity-91 :ARG2 战; 战; 战 :mod None; None; 运用-01 :ARG1 战; 运用-01 :ARG0 评审; 机会 :ord None; None ... (15 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91; have-91 :ARG0 设计师; 设计师 :mod 每位; 每位; have-91 :ARG1 and; and; and :op1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 1000; monetary-quantity :unit 美元; 美元 ... (13 more)
  you have, the gold does not: None; None :ARG1 设计师; 设计师 :mod None; None; None :ARG2 None; None; None :op1 预算; 预算 :quant 1000; 预算 :unit None; None; None :op2 temporal-quantity; temporal-quantity :unit None; None; None :purpose 完成-01 ... (2 more)
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: and; and :op1 identity-91; 挑战 :mod 本次; 本次; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; 最后; ordinal-entity :unit 场; 场; identity-91 :mod 同样 ... (8 more)
  you have, the gold does not: None; None :op1 identity-91; 挑战 :mod None; None; 挑战 :mod None; None; 挑战 :quant 1; 挑战 :unit None; None; 挑战 :mod None; None; 挑战 :temporal 季; 季; 季 :mod None ... (9 more)
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :mod 四强; 四强; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算; identity-91 :ARG1 预算 ... (40 more)
  you have, the gold does not: None; None :op1 设计-01; 设计师 :mod None; None; 设计师 :quant 4; 设计师 :unit None; None; 系列 :unit None; None; 系列 :mod None; None; 设计 :unit None; None; 设计-01 :instrument 预算 ... (27 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :mod 四强; 四强; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款 ... (25 more)
  you have, the gold does not: None; None :ARG1 implicit-argument; implicit-argument; None :ARG2 None; None; None :ARG1 None; None; None :op1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 设计师 :mod None; None; 展示-01 :ARG1 设计; 设计 ... (21 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :mod 三强; 三强; 须-01 :ARG1 and; and; and :op1 运用-01; 时间 :mod 剩下; 剩下; 完成-01 :ARG0 设计师; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and ... (36 more)
  you have, the gold does not: None; None :op1 运用-01; 设计师 :quant 3; 设计师 :unit None; None; 时间 :mod None; None; 准备-01 :ARG1 工作; 工作 :topic 系列; 系列 :mod None; None; 系列 :mod None; None; None :mod None ... (23 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 冠军 :mod 本季; 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 选出-01 :temporal 最后; 最后
  you have, the gold does not: None; None :op1 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 系列 :part 优缺点; 点出-01 :temporal 之后; 之后; None :op2 选出-01; 冠军 :temporal 季; 季; 季 :mod None; None
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: and; and :op1 identity-91; identity-91 :ARG1 本集; 本集; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; and :op2 回顾-01; 回顾-01; 设计师 :quant 所有; 所有 ... (14 more)
  you have, the gold does not: identity-91 :ARG1 集; 集; 集 :mod None; None; 设计师 :mod None; None; 季 :part 设计师; 季 :ord None; None; None :value 11; 往事 :temporal 季; 季; 季 :mod None; 编辑 :mod None ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (document-creation-time :before 争取-01(s4)); (本季(s3) :same-entity 本季(s4)); (document-creation-time :before 得到-01(s5)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative 提供-01(s5)); (author :full-affirmative identity-91(s5)) ... (344 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (首播-01(s1) :overlap identity-91(s1)); (document-creation-time :overlap 有别于-00(s2)); (有别于-00(s2) :overlap identity-91(s2)); (有别于-00(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别于-00(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 取代-01(s3)); (identity-91(s3) :overlap identity-91(s3)); (document-creation-time :overlap 争取-01(s4)); (争取-01(s4) :overlap 争取-01(s4)); (document-creation-time :overlap 得到-01(s5)); (得到-01(s5) :overlap 销售-01(s5)); (document-creation-time :overlap 得到-01(s6)); (得到-01(s6) :overlap 胜出-01(s6)); (来到-01(s7) :after 告知-01(s7)); (来到-01(s7) :after 分为-01(s7)); (author :full-affirmative 分为-01(s7)); (document-creation-time :overlap 设计-01(s8)); (author :neutral-affirmative 代表-01(s8)); (document-creation-time :overlap have-91(s9)); (have-91(s9) :overlap 获得-01(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative 获得-01(s9)); (document-creation-time :overlap 设计-01(s10)); (设计-01(s10) :overlap 采用-01(s10)); (document-creation-time :overlap have-91(s11)) ... (82 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 节目 :mod 实境; 实境; 节目 :quant 1; 节目 :unit 个 ... (9 more)
  you have, the gold does not: and; and :op1 identity-91; name :op3 "第十一季"; 节目 :mod None; None; 节目 :mod None; None; 节目 :topic 设计; 设计; 设计 :mod None; None; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 以往; 有别-01 :aspect state; 赛季 :mod 团体; 团体; 挑战赛 :quant 所有; 所有; 形式 :mod 队制; 队制 ... (2 more)
  you have, the gold does not: and :op1 有别于-00; 有别于-00; 有别于-00 :ARG1 本季; 有别于-00 :ARG2 季; 季; 季 :mod None; None; 季 :quant None; None; 有别于-00 :aspect state; 赛季 :mod None; None; identity-91 :aspect state; 挑战赛 :quant None ... (3 more)
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 主持人; identity-91 :ARG2 individual-person; name :op1 "海蒂·克隆"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 名模; 名模 :mod 超级; 超级; identity-91 :mod 同样; 同样; identity-91 :aspect state; 评审 :mod 常座 ... (37 more)
  you have, the gold does not: and :op1 s3identity-91; s3identity-91; s3identity-91 :ARG1 主持人; s3identity-91 :ARG2 individual-person; name :op1 "海蒂"; name :op2 "·"; name :op3 "克隆"; None :ARG1 individual-person; None; None :ARG2 名模; 名模 :mod None; None; s3identity-91 :aspect state; 专栏 :part 总监 ... (34 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 设计师 :unit 位; 位; 争取-01 :ARG2 头衔; 头衔 :mod 冠军; 冠军; 争取-01 :aspect performance; 争取-01 :temporal 本季
  you have, the gold does not: have-91; have-91 :ARG1 本季; have-91 :ARG2 设计师; 争取-01 :ARG1 头衔; 头衔 :mod None; None; 争取-01 :aspect activity; have-91 :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and; and :op1 得到-01; 设计师 :mod 冠军; 冠军; 得到-01 :ARG1 and; and; and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别 ... (60 more)
  you have, the gold does not: 设计师 :mod None; None; 得到-01 :ARG1 s5and; s5and; s5and :op1 专访; 专访; 专访 :mod None; None; 专访 :topic 内页; magazine :part 内页; s5and :op2 汽车; 汽车; 汽车 :quant 1; 汽车 :unit None ... (40 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 胜出-01 :companion 设计师; 设计师; 设计师 :mod 冠军; 冠军; and :op1 机会; 机会; identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01 :ARG0 magazine; magazine; magazine :name name; 刊登-01 :aspect performance; and :op2 monetary-quantity ... (7 more)
  you have, the gold does not: 胜出-01 :companion None; None; None :mod None; None; and :op1 None; None; None :topic 刊登-01; 刊登-01 :ARG2 模特儿; 刊登-01 :ARG1 None; None; None :name name; 刊登-01 :aspect state; and :op2 提供-01; 提供-01 :ARG1 None ... (5 more)
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 来到-01 :ARG0 设计师; 设计师 :unit 位; 位; 来到-01 :ARG1 city; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; identity-91 :ARG1 本季; 本季; identity-91 :ARG2 赛季; 赛季; 赛季 :manner 团体; 团体; and :op3 分-01; 分-01 ... (11 more)
  you have, the gold does not: 来到-01 :ARG1 设计师; 来到-01 :goal city; 告知-01 :ARG1 identity-91; identity-91 :ARG1 None; None; identity-91 :ARG2 None; None; None :mod None; None; identity-91 :aspect state; 告知-01 :ARG2 设计师; and :op3 分为-01; 分为-01; 分为-01 :ARG0 None ... (8 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :mod 每位; 每位; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 city; 为-02 :ARG1 灵感; 灵感; 为-02 :aspect state; 为-02 :purpose 设计-01; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师 ... (4 more)
  you have, the gold does not: 设计师 :quant None; None; 时装 :unit None; None; 风格 :mod None; None; 风格 :possessor 设计师; 设计-01 :manner None; None; None :topic city
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; 每队 :part 设计师; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity ... (36 more)
  you have, the gold does not: s9and; s9and :op1 None; None; None :ARG1 None; None; None :mod None; None; None :quant None; None; None :quant None; None :mod None; None :ARG2 None; None; None :op1 None ... (27 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :part 队; 队; 队 :mod 每; 每; 须-01 :ARG1 设计-01; 设计-01 :ARG0 设计师; 设计-01 :ARG1 制服; 制服; 包含-01 :ARG0 制服 ... (57 more)
  you have, the gold does not: s10and; s10and :op1 设计-01; 设计-01 :ARG0 None; None; None :mod None; None; None :quant None; None; 设计-01 :ARG1 None; None; None :quant 5; None :unit None; None; None :mod None ... (53 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity ... (54 more)
  you have, the gold does not: s11and; s11and :op1 None; None; None :ARG1 None; None; None :mod None; None; None :quant None; None; None :ARG2 None; None; None :op1 None; None; None :quant 500 ... (34 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :part 队; 队; 队 :quant 2; 须-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :ARG1 礼服; 礼服; 用作-01 :ARG1 礼服 ... (70 more)
  you have, the gold does not: s12and; s12and :op1 None; None; None :ARG0 None; None; None :mod None; None; None :quant 2; None :quant None; None; None :mod None; None :ARG1 None; None; None :quant 2 ... (37 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity ... (73 more)
  you have, the gold does not: s13and; s13and :op1 None; None; None :ARG1 None; None; None :mod None; None; None :quant None; None; None :quant 2; None :ARG1 None; None; None :ARG1 None; None :ARG2 None ... (33 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG1 and; and; and :op1 花; 花; and :op2 素材; 素材; 素材 :material 五金 ... (22 more)
  you have, the gold does not: s14and; s14and :op1 设计-01; 设计-01 :ARG0 None; None; None :mod None; None; None :quant None; None; 设计-01 :ARG1 None; None; None :quant 1; None :unit None; None; 包含-01 :ARG1 None ... (27 more)
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity ... (38 more)
  you have, the gold does not: s15and; s15and :op1 None; None; None :ARG1 None; None; None :mod None; None; None :quant None; None; None :ARG2 None; None; None :op1 None; None; None :quant 2500 ... (21 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 设计师; 设计师; 设计师 :part organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员; 队员 :quant 2; 队员 :unit 名; 名; organization :part 队员; organization ... (32 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 选择-01; 选择-01 :ARG0 结果; 选择-01 :ARG1 结果; 选择-01 :ARG0 None; None; None :name name; 选择-01 :ARG1 None; None; None :op1 None; None; None :name name; None :name name; None :op2 None ... (10 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive; consecutive :op1 选择-01; 选择-01 :ARG0 organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员; 队员 :unit 名; 名; 队员 :quant 1; 队员 :part organization; organization; organization :name name; 加入-01 :ARG0 队员 ... (10 more)
  you have, the gold does not: and; and :op1 选择-01; 选择-01 :ARG0 None; None; None :name name; None :name name; None :name name; name :op1 "保持真我队"; None :name name; name; name :op1 "保持真我队"; 选择-01 :ARG1 加入-01; 加入-01 :ARG0 None; None ... (11 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 作为-01; 作为-01; 作为-01 :ARG1 胶带; 胶带; 作为-01 :ARG2 材料; 材料; 材料 :place 挑战; 挑战; 挑战 :mod 本次 ... (28 more)
  you have, the gold does not: and; and :op1 剩下-01; 剩下-01; 剩下-01 :ARG1 None; None; None :quant 10; None :mod None; None; None :quant 10; None :mod None; None :quant 10; None :mod None; None :mod None; None ... (25 more)
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; have-91 :ARG2 时间; 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; 天; temporal-quantity :quant 1; 不足-01 :aspect state ... (37 more)
  you have, the gold does not: and :op1 None; None; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :mod None; None :mod None; None :mod None; None :mod None; None :mod None; None :mod None ... (41 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01 ... (17 more)
  you have, the gold does not: 获得-01 :ARG0 None; None; None :ARG0 None; None; None :mod None; None; None :mod None; None; None :mod None; None; None :mod None; None; None :quant 1; None :unit None ... (11 more)
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; 人; 人 :quant 2; implicit-predicate :ARG2 队; 队; 队 :quant 1; implicit-predicate :aspect state ... (70 more)
  you have, the gold does not: empty
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师; 设计师 :part 每队; 每队; have-91 :ARG2 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 200 ... (30 more)
  you have, the gold does not: s22and; s22and :op1 None; None; None :ARG1 None; None; None :mod None; None; None :quant None; None; None :quant None; None :mod None; None :ARG2 None; None; None :op1 None ... (22 more)
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG0 优胜者; 优胜者; 获得-01 :ARG1 and; and; and :op1 计算机; 计算机; 计算机 :mod 笔记本; 笔记本; 计算机 :quant 1; 计算机 :unit 部; 部; and :op2 monetary-quantity; monetary-quantity; monetary-quantity :value 10000 ... (7 more)
  you have, the gold does not: 获得-01 :ARG0 None; None; None :ARG0 None; None; 获得-01 :ARG1 None; None; None :op1 None; None; None :quant 1; None :unit None; None; None :mod None; None; None :op2 提供-01 ... (8 more)
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and; and :op1 进行-04; 进行-04 :ARG0 挑战; 挑战; 挑战 :quant 所有; 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起 ... (51 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 告知-01 :ARG1 进行-04; 进行-04 :ARG0 None; None; None :quant None; None; None :mod None; None; None :mod None; None; 进行-04 :manner None; None; None :mod None ... (38 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and; and :op1 设计-01; 设计-01 :ARG0 设计师; 设计师; 设计-01 :ARG1 时装; 时装; 时装 :unit 套; 套; 时装 :quant 1; 时装 :mod 封面; 封面; 封面 :part 杂志; 杂志; 设计-01 :affectee publication ... (36 more)
  you have, the gold does not: s25and; s25and :op1 设计-01; 设计-01 :ARG0 None; None; None :mod None; None; None :mod None; None; None :quant None; None; 设计-01 :ARG1 None; None; None :quant 1; None :unit None ... (25 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "乔丹娜·布鲁斯特"; 穿-01 :ARG1 设计; 设计; 设计 :mod 优胜; 优胜; 刊载-01 :ARG0 封面; 封面; 封面 :part magazine; magazine :time date-entity; date-entity; date-entity :year 2013 ... (2 more)
  you have, the gold does not: 穿-01 :ARG0 None; None; None :name name; name :op1 "乔丹娜"; name :op2 "·"; name :op3 "布鲁斯特"; 穿-01 :ARG1 None; None; None :ARG1 None; None; 刊载-01 :ARG1 magazine; magazine :mod None; None; 刊载-01 :temporal None ... (7 more)
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 须-01 :ARG1 前往-01; 前往-01 :ARG0 设计师; 时尚之都 :place continent; continent; continent :name name; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; and; and :op1 city; city ... (34 more)
  you have, the gold does not: s27and; s27and :op1 前往-01; 前往-01 :ARG0 None; None; None :part 时尚之都; None; None :name name; 前往-01 :manner None; None; None :mod None; None; None :possessor None; s27and :op2 汲取-01; 汲取-01 :ARG0 None ... (24 more)
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; 挑战; 挑战 :mod 本次; 本次; identity-91 :ARG2 生死战; 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; 运用-01 :ARG0 individual-person; individual-person; individual-person :name name; 淘汰-01 :ARG1 individual-person ... (36 more)
  you have, the gold does not: 运用-01 :ARG0 s28individual-person; s28individual-person; s28individual-person :name name; 运用-01 :ARG1 None; None; None :ord None; None; None :value 2; None :topic 给予-01; 给予-01 :ARG0 None; None; None :name name; name :op1 "评审们"; 给予-01 :ARG1 s28individual-person ... (20 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91; have-91 :ARG0 设计师; 设计师; 设计师 :mod 每位; 每位; have-91 :ARG1 and; and; and :op1 预算; 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 1000 ... (18 more)
  you have, the gold does not: s29and; s29and :op1 None; None; None :ARG1 None; None; None :quant None; None; None :quant None; None :ARG2 None; None; None :op1 None; None; None :quant 1000; None :unit None ... (11 more)
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 挑战; 挑战; 挑战 :mod 本次; 本次; identity-91 :ARG2 挑战; 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; 本季; ordinal-entity :value 1; ordinal-entity :mod 最后 ... (19 more)
  you have, the gold does not: and :op1 None; None; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :ord None; None; None :value 1; None :mod None; None; 结束-01 :ARG1 None ... (15 more)
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 四强; 四强; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算; 预算 ... (75 more)
  you have, the gold does not: and :op1 须-00; 须-00; 须-00 :ARG1 设计-01; 设计-01 :ARG0 None; None; None :quant 4; None :mod None; None; None :quant 4; None :mod None; None :quant 4; None :mod None; None :quant 4; None :mod None ... (53 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and; and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 四强; 四强; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3 ... (46 more)
  you have, the gold does not: but-91; but-91 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 None; None; None :quant 4; None :mod None; None; None :quant 4; None :mod None; None :ARG0 None; None; None :ARG1 None; None ... (29 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师; 设计师 :mod 三强; 三强; 须-01 :ARG1 and; and; and :op1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 时间; 时间; 时间 :mod 剩下; 剩下 ... (55 more)
  you have, the gold does not: s33and; s33and :op1 完成-01; 完成-01 :ARG0 None; None; None :quant 3; None :mod None; None; None :quant 3; None :mod None; None :quant 3; None :mod None; None :quant 3; None :mod None; 完成-01 :ARG1 None ... (39 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 选出-01 :ARG1 冠军; 冠军; 冠军 :mod 本季; 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG0 评审; 点出-01 :ARG1 and; and; and :op1 优点; 优点; and :op2 缺点 ... (7 more)
  you have, the gold does not: s34and; s34and :op1 点出-01; 点出-01 :ARG0 None; None; 点出-01 :ARG1 None; None; None :op1 None; None; None :part None; None; None :op2 None; None; None :part None; s34and :op2 选出-01 ... (5 more)
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 本集; identity-91 :ARG2 回顾-01; 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 回顾-01 :aspect performance; identity-91 :aspect state ... (25 more)
  you have, the gold does not: and :op1 s35x回顾01; s35x回顾01; s35x回顾01 :ARG0 None; None; None :mod None; None; None :mod None; None; None :mod None; None :mod None; s35x回顾01 :ARG1 None; None; None :mod None; None ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 首播-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (document-creation-time :before 争取-01(s4)); (本季(s3) :same-entity 本季(s4)); (document-creation-time :before 得到-01(s5)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)) ... (368 more)
  you have, the gold does not: (document-creation-time :after 首播-01(s1)); (首播-01(s1) :before document-creation-time); (show(s1) :overlap 有别于-00(s2)); (author :full-affirmative 有别于-00(s2)); (author :full-affirmative identity-91(s2)); (有别于-00(s2) :overlap s3identity-91(s3)); (s3identity-91(s3) :overlap 担任-01(s3)); (author :full-affirmative s3identity-91(s3)); (author :full-affirmative s3identity-91(s3)); (取代-01(s3) :overlap have-91(s4)); (author :full-affirmative have-91(s4)); (have-91(s4) :overlap 得到-01(s5)); (author :full-affirmative 得到-01(s5)); (author :full-affirmative 获得-01(s5)); (得到-01(s5) :overlap 得到-01(s6)); (得到-01(s6) :after 得到-01(s5)); (设计师(s5) :same-entity 胜出-01(s6)); (来到-01(s7) :after 得到-01(s6)); (告知-01(s7) :after 来到-01(s7)); (分为-01(s7) :after 告知-01(s7)); (author :full-affirmative 分为-01(s7)); (设计-01(s8) :overlap 分为-01(s7)); (s9and(s9) :overlap 设计-01(s8)); (完成-01(s9) :overlap s9and(s9)); (author :full-affirmative 完成-01(s9)); (author :full-affirmative 获得-01(s9)); (设计-01(s10) :overlap 完成-01(s9)); (采用-01(s10) :overlap 设计-01(s10)) ... (66 more)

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
