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
- Write exactly ONE rooted graph per sentence, and give EVERY node a variable, leaves too: `:mod (s4b / 本季)`, `(s9a / and`, `:unit (s9u / 美元)`. In doc 14 both runs again wrote `(and`, `:mod (本)`, `(identity-91`, `(设计师 :mod (队 …))` bare, and lost most of every graph. Type `(s<N><letters> / ` every time you open a parenthesis.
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
- A dot · written as a separate token is its own op: 亚莉安娜 · 格兰德 → "亚莉安娜" "·" "格兰德". A dot inside one token stays inside one op: 海蒂·克隆 → :op1 "海蒂·克隆"; 所罗门·R·古根汉美术馆 → :op1 "所罗门·R·古根汉美术馆".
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
- 须 (must) + verb is a predicate, not a :mod: (须-01 :ARG0 agent :ARG1 event :aspect state), with the event and its sub-events under ARG1. Write (author :full-affirmative 须-01) and (须-01 :unspecified event). The gold used this in about 12 sentences of doc 14; both runs dropped 须.
- A recap of a TV season, competition or episode that has already aired (天桥 骄子 第十一季, 本次 挑战 …) is past, even when it uses 会 / 可 / 须: link each main event as (document-creation-time :before e), not :overlap. Give each sentence's main event its own document-creation-time parent; do not chain events across sentences instead.
- 有 N 美元 的 预算 和 M 天 的 时间 完成 作品 → (have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant N :unit (美元)))) :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant M :unit (天))))) :purpose (完成-01 :ARG0 X :ARG1 (作品))). 不足 一天 的 时间 → (时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …))).
- 优胜者 stays one whole node (never 者 :ARG0-of 胜出-01). 下一场 挑战 的 淘汰 豁免权 → (权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场))))). 优胜 设计 → (设计-01 :mod (优胜)).
- 以 X 为 灵感 ， V → (为-02 :ARG0 X :ARG1 (灵感) :purpose V). 以 X 作为 (本次 挑战 的) 材料 ， V → (作为-01 :ARG1 X :ARG2 (材料 :place …) :purpose V). Never :source, :manner or :material for these.
- PERIOD 有 N 位 X V … (本季 有 16 位 设计师 争取 冠军 头衔) → V is the root, with X as its agent and :temporal (本季). No have-91 or exist-91 here. A clause opening with 结果 → (consecutive :op1 first :op2 (second :mod (结果))). 鉴于 X (的 关系) → :reason X on the main event.

## Edits so far (most recent last)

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
- applied modify: Bare nodes were still the largest loss in both runs of doc 14
- applied add: Gold doc 14 always made 须 the root predicate
- applied add: Gold doc 14 used :before throughout; runs used :overlap or chained events across sentences
- applied add: Repeated 8 times in doc 14; runs dropped 预算 and 时间
- applied add: Both runs rewrote 优胜者 and left 豁免权 as one node
- applied add: Gold doc 14 frames; runs used 作为-02, :source and :material
- applied modify: Both runs split one-token names at the dot; the gold kept each as one op
- applied add: Runs used have-91 / exist-91 and made 结果 an argument

The practice material is given to you in 11 parts; this is part 8. The current notes already hold what you wrote from the earlier parts.

## Practice document 15 (zh-t0001)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。
2	该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。
3	该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。
4	目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。
5	由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。
6	《 世界 新闻 周报 》 创刊 于 1979 年 。
7	创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 印刷机 ， 于是 创立 了 黑白 版面 的 《 世界 新闻 周报 》 ， 容纳 那些 不 符合 《 国家 询问 报 》 标准 的 文章 。
8	黑白 印刷 也 成 了 该刊 的 特色 。
9	在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。
10	不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。
11	2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。
12	虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大部分 的 报导 都 以 博君一笑 为 目的 。
13	他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复 出现 的 虚拟 人物 如 蝙蝠 男孩 、 外星人 P ' Lod 等 。
14	其中 最大宗 可 算是 外星人 地球 活动 。
15	美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。
16	2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 年 也 靠 外星人 背书 当选 。
17	不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。
18	如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。
19	为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。
20	该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。
21	某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。
22	在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽略 」 的 怪异 「 新闻 事件 」 。
23	据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。
24	不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 新闻 常见 用语 。
25	该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 另一半 纯粹 把 这些 新闻 当 笑话 看 的 读者 。
26	一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把 侏儒 看成 了 鸡 」 ， 虽然 完全 是 虚构 的 ， 可是 必须 写成 似乎 有 那么回事 。
27	在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。
28	不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。
29	由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 ， 特别 是 关于 外星人 飞碟 的 假 报导 。
30	其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。
31	该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。
32	此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 之一 。
33	该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。
34	《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。
35	据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 的 兴趣 ， 已故 教宗 若望 · 保禄 二世 还 曾 请求 看 照片 。
36	《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 时 ， 竟 意外 地 看到 有 4 架 「 二战 」 时期 失踪 的 美国 轰炸机 在 火星 空域 编队 飞行 。
37	《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。
38	该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。
39	该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。
40	《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ， 龇牙裂嘴 的 表情 更 吓坏 许多 人 ， 虽然 NASA 坚称 一切 纯属 巧合 ， 但 许多 专家 和 独立 观测员 一致 认为 ， 这是 世界 末日 即将 来临 的 强大 预兆 ！
41	尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的 宗教 人物 。
42	《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术 现代人 还 达 不到 ， 只有 外星人 可以 制造 出来 。 于是 引起 轩然大波 。
43	俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结果 竟 在 拿破仑 头骨 中 发现 了 一枚 无法 解释 的 神秘 芯片 。
44	《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 ， 停放 着 一架 美国 二战 时期 的 重型 轰炸机 。
45	这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。
46	据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 。
47	然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。
48	环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 的 犹太人 派发 签证 ， 因而 遭到 犹太人 的 诅咒 。
49	《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 ， 专门 在 夜总会 和 酒吧 勾引 美国 大兵 ， 以 传播 世纪 绝症 给 他们 ， 以 削弱 美军 战力 。
50	《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 ， 许多 网络 媒体 也 跟进 报导 。
51	新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 进入 白宫 引诱 布什总统 ， 而 幕后 的 操作者 可能 是 美国 民主党 。

### The annotator's annotation, run 1

I looked up the predicates and the guideline passages on reported speech, modality and coreference, but I did not run the lookups for every predicate in the document, and several senses are judgement calls. The graphs below are structurally checked against the specification (one root per sentence, no `:modal-strength` in graphs, no ungrounded roles), but the semantics of several constructions (discourse joins, reported speech, adverbial modifiers) are approximate and would need review against the full guidelines.

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1p / newspaper
        :name (s1n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
        :ARG0-of (s1f / 闻名-01
            :manner (s1r / 报导-01
                :ARG1 (and :op1 (轶事 :mod (奇闻)) :op2 (传奇 :mod (都会)) :op3 (新闻 :mod (恶搞)))
                :aspect activity)
            :aspect state))
    :ARG2 (s1x / 小报
        :mod (s1c / country :name (s1n2 / name :op1 "美国"))
        :mod (超市)
        :ARG1-of (s1st / 停止-01
            :ARG1 (s1fa / 发行-01
                :ARG1 s1p
                :aspect performance)
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(and :op1 (综合-01
        :ARG0 (s2p / 周报)
        :ARG1 (and :op1 (新闻 :ARG0-of (奇怪-01 :aspect state) :mod (各式各样))
                   :op2 (专栏))
        :aspect performance)
    :op2 (查证-01
        :polarity -
        :ARG1 (内容 :mod (许多) :part-of (新闻-2 :ARG0-of (奇怪-01 :aspect state)))
        :manner (程序 :mod (一般) :mod (新闻))
        :aspect performance))

# ::snt 3
# sentence level graph:
(拥有-01
    :ARG0 (s3p / 周报)
    :ARG1 (s3t / 节目
        :mod (电视)
        :possessor s3p)
    :duration (s3d / 短暂-01 :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(but-91
    :ARG1 (停刊-01
        :ARG0 (s4z / 纸本
            :part-of (s4p / newspaper
                :name (s4n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :aspect performance)
    :ARG2 (继续-01
        :ARG1 (发行-01
            :ARG0 s4p
            :ARG1 (网络版)
            :aspect activity)
        :aspect activity))

# ::snt 5
# sentence level graph:
(have-reason-91
    :ARG1 (称-01
        :ARG1 (s5p / 周报)
        :ARG2 (报纸
            :mod (country :name (s5n / name :op1 "美国"))
            :mod (历史)
            :mod (创意))
        :aspect state)
    :ARG2 (荒唐-01
        :ARG0 (内容 :poss s5p :ARG0-of (荒唐-01 :aspect state))
        :aspect state))

# ::snt 6
# sentence level graph:
(创刊-01
    :ARG0 (s6p / newspaper
        :name (s6n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6d / date-entity :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(have-reason-91
    :ARG1 (and
        :op1 (改为-01
            :ARG0 (s7q / 小报 :poss (s7fa / 创始人))
            :ARG1 (版面 :mod (黑白))
            :ARG2 (版面 :mod (彩色))
            :aspect performance)
        :op2 (运用-01
            :ARG0 s7fa
            :ARG1 (印刷机 :mod (黑白) :ARG1-of (遗留-01 :aspect state))
            :aspect activity))
    :ARG2 (and
        :op1 (创立-01
            :ARG0 s7fa
            :ARG1 (s7w / newspaper
                :name (s7wn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
                :mod (版面 :mod (黑白)))
            :aspect performance)
        :op2 (容纳-01
            :ARG0 s7w
            :ARG1 (文章 :ARG0-of (符合-01
                :polarity -
                :ARG1 (标准 :poss (newspaper :name (s7gn / name :op1 "国家" :op2 "询问" :op3 "报")))
                :aspect state))
            :aspect state)))

# ::snt 8
# sentence level graph:
(成-01
    :ARG0 (印刷-01 :mod (黑白) :aspect performance)
    :ARG1 (特色 :poss (刊 :mod (该)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(达到-01
    :ARG0 (发行量 :poss (s9p / newspaper
        :name (s9n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
    :ARG1 (数量 :quant 1200000 :unit (份))
    :temporal (date-entity :decade 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(跌-01
    :ARG0 (发行量 :poss (刊 :mod (该)))
    :ARG3 (数量 :quant 83000 :unit (份))
    :temporal (至 :op1 (date-entity :year 2007))
    :aspect performance)

# ::snt 11
# sentence level graph:
(but-91
    :ARG1 (停止-01
        :ARG0 (company
            :name (name :op1 "美国" :op2 "媒体" :op3 "公司")
            :mod (母公司))
        :ARG1 (发行-01
            :ARG1 (s11p / newspaper
                :name (s11n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :aspect performance)
        :temporal (date-entity :year 2007 :month 7)
        :aspect performance)
    :ARG2 (继续-01
        :ARG1 (生存-01
            :ARG0 (网络版 :part-of s11p)
            :aspect activity)
        :aspect activity))

# ::snt 12
# sentence level graph:
(have-concession-91
    :ARG1 (报导-01
        :quant (大部分)
        :purpose (博君一笑-00 :aspect process)
        :aspect activity)
    :ARG2 (宣称-01
        :ARG0 (s12p / person :refer-person 3rd :refer-number plural)
        :ARG1 (真实-01
            :ARG1 (报导 :poss s12p)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(and
    :op1 (报导-01
        :ARG0 (s13p / person :refer-person 3rd :refer-number plural)
        :ARG1 (and :op1 (外星人) :op2 (航天员 :mod (古代)) :op3 (旅行 :mod (时间)) :op4 (大脚) :op5 (欧帕兹))
        :aspect habitual)
    :op2 (创造-01
        :ARG0 s13p
        :ARG1 (人物
            :mod (虚拟)
            :ARG1-of (出现-01
                :ARG1 s13p
                :manner (重复)
                :place (新闻 :poss s13p)
                :aspect performance)
            :example (and
                :op1 (individual-person :name (name :op1 "蝙蝠" :op2 "男孩"))
                :op2 (individual-person :name (name :op1 "P" :op2 "'" :op3 "Lod"))))
        :aspect performance)
    :op3 (s13a / 创造-01 :aspect performance :mod (甚至)))

# ::snt 14
# sentence level graph:
(identity-91
    :ARG1 (thing :refer-number singular :refer-person 3rd :mod (最大宗))
    :ARG2 (活动 :mod (地球) :ARG0 (外星人))
    :aspect state)

# ::snt 15
# sentence level graph:
(consecutive
    :op1 (指-02
        :ARG1 (have-rel-role-92
            :ARG1 (individual-person :name (s15n / name :op1 "希拉里" :op2 "·" :op3 "克林顿")
                :ARG1-of (have-org-role-91 :ARG3 (夫人 :mod (第一) :mod (美国))))
            :ARG2 (individual-person :name (name :op1 "P" :op2 "'" :op3 "Lod"))
            :ARG5 (暧昧))
        :aspect state)
    :op2 (领养-01
        :ARG0 (individual-person :name (name :op1 "希拉里" :op2 "·" :op3 "克林顿"))
        :ARG1 (宝宝 :mod (外星))
        :temporal (后)
        :aspect performance))

# ::snt 16
# sentence level graph:
(and
    :op1 (报导-01
        :ARG0 (s16p / 周报)
        :ARG1 (支持-01
            :ARG0 (外星人)
            :ARG1 (当-02
                :ARG0 (individual-person :name (name :op1 "布什"))
                :ARG1 (总统))
            :aspect state)
        :temporal (时 :op1 (选举-01 :ARG1 (总统) :temporal (date-entity :year 2000) :aspect performance))
        :aspect performance)
    :op2 (注销-01
        :ARG0 s16p
        :ARG1 (照片 :mod (合成) :topic (握手-01 :ARG0 (双方) :aspect performance))
        :aspect performance)
    :op3 (指-02
        :ARG1 (当选-01
            :ARG0 (individual-person :name (name :op1 "柯林顿"))
            :ARG2 (背书-01 :ARG0 (外星人) :temporal (date-entity :year 1992))
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(but-91
    :ARG1 (荒唐-01
        :ARG0 (内容 :ARG0-of (荒唐-01 :aspect state) :poss (周报-17 :coref s16p))
        :aspect state)
    :ARG2 (点出-01
        :ARG0 (编辑 :poss s16p)
        :ARG1 (and :op1 (荒谬 :ARG1-of (新闻 :mod (真实))) :op2 (可笑 :ARG1-of (新闻 :mod (真实))))
        :location (标题)
        :aspect performance))

# ::snt 18
# sentence level graph:
(刊登-01
    :ARG0 (s18p / 周报)
    :ARG1 (位置 :mod (显著))
    :ARG2 (文章 :mod (一篇) :topic (复制-01
        :ARG0 (country :name (name :op1 "苏联"))
        :ARG1 (人 :quant 10000 :mod (希特勒))
        :aspect performance))
    :aspect performance)

# ::snt 19
# sentence level graph:
(讽刺-01
    :ARG0 (s19p / 周报)
    :ARG1 (外交 :poss (country :name (name :op1 "美国")))
    :ARG2 (报导-01
        :ARG0 s19p
        :ARG1 (文章 :mod (一篇) :topic (买通-01
            :ARG0 (country :name (name :op1 "美国"))
            :ARG1 (individual-person :name (name :op1 "宾拉登"))
            :ARG2 (追杀-01
                :ARG0 (外星人)
                :ARG1 (individual-person :name (name :op1 "宾拉登")))
            :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 20
# sentence level graph:
(贴-01
    :ARG0 (好事者)
    :ARG1 (文章 :mod (一篇) :ARG1-of (新闻 :topic (12 位 参议员)))
    :ARG2 (墙 :poss (参议院 :mod (美国) :mod (记者团)))
    :aspect performance)

# ::snt 21
# sentence level graph:
(批评-02
    :ARG0 (记者 :quant (某些) :mod (开玩笑))
    :ARG1 (少算-00
        :ARG0 (新闻 :mod (该))
        :ARG1 (外星人 :quant 3 :location (参议院 :mod (中)))
        :aspect performance)
    :aspect performance)

# ::snt 22
# sentence level graph:
(转向-01
    :ARG1 (其他 :mod (八卦 小报))
    :ARG2 (报导-01 :ARG1 (名人 :mod (隐私)) :aspect activity)
    :aspect performance)

# ::snt 23
# sentence level graph:
(所言-00
    :ARG0 (individual-person :name (name :op1 "马克" :op2 "·" :op3 "米勒"))
    :ARG1 (虚构-01
        :ARG0 (新闻 :quant (数百篇))
        :ARG1 (新闻 :mod (该刊) :quant 100 :unit (%))
        :aspect state)
    :aspect performance)

# ::snt 24
# sentence level graph:
(but-91
    :ARG1 (荒诞不经-00 :ARG0 (内容) :aspect state)
    :ARG2 (遵循-01
        :ARG0 (新闻 :poss (周报 :mod (世界 新闻)))
        :ARG1 (格式 :mod (报导 新闻))
        :aspect state))

# ::snt 25
# sentence level graph:
(have-reason-91
    :ARG1 (告诉-01
        :ARG0 (编辑 :poss (刊))
        :ARG1 (看起来-01 :ARG1 (新闻 :poss (他)) :aspect state)
        :ARG2 (individual-person :name (name :op1 "米勒"))
        :aspect performance)
    :ARG2 (满足-01
        :ARG0 (刊)
        :ARG1 (读者 :quant 1 :unit (半)
            :ARG1-of (认真-01))
        :aspect performance))

# ::snt 26
# sentence level graph:
(回忆-01
    :ARG0 (编辑 :quant 1)
    :ARG1 (新闻 :ARG1-of (写-01 :ARG0 (person :refer-person 3rd :refer-number singular) :aspect performance))
    :aspect performance)

# ::snt 27
# sentence level graph:
(报导-01
    :ARG0 (s27p / 周报)
    :ARG1 (真实性 :poss s27p :ARG1-of (怀疑-01 :polarity - :aspect state))
    :temporal (以前 :op1 (date-entity :year 2004))
    :aspect performance)

# ::snt 28
# sentence level graph:
(but-91
    :ARG1 (加注-00 :ARG0 (刊) :aspect performance)
    :ARG2 (请-01 :ARG0 (刊) :ARG1 (读者) :ARG2 (抛开-01 :ARG0 (读者) :ARG1 (不信任 :poss (读者))))
    :temporal (date-entity :year 2004))

# ::snt 29
# sentence level graph:
(导致-01
    :ARG0 (新闻 :poss s27p)
    :ARG1 (引用-01 :ARG0 (中文 :mod (媒体)) :ARG1 (报导 ...))
    :aspect performance)

# ::snt 30
# sentence level graph:
(identity-91
    :ARG1 (新闻 :mod (最著名) :topic (木乃伊 怀孕))
    :aspect state)

# ::snt 31
# sentence level graph:
(表示-01
    :ARG0 (新闻)
    :ARG1 (出土-01
        :ARG1 (木乃伊)
        :aspect performance)
    :aspect performance)

# ::snt 32
# sentence level graph:
(评为-01
    :ARG1 (新闻 :mod (此))
    :ARG2 (新闻 :mod (2002 年 十大 假))
    :aspect performance)

# ::snt 33
# sentence level graph:
(引用-01
    :ARG0 (凤凰网)
    :ARG1 (新闻 :mod (该))
    :temporal (date-entity :year 2012)
    :aspect performance)

# ::snt 34
# sentence level graph:
(引用-01
    :ARG0 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (拍-01
        :ARG0 (organization :name (name :op1 "NASA"))
        :ARG2 (照片 :mod (宇宙 天国))
        :temporal (date-entity :year 1993)
        :aspect performance)
    :aspect performance)

# ::snt 35
# sentence level graph:
(声称-01
    :ARG1 (摄得-01
        :ARG0 (organization :name (name :op1 "NASA"))
        :ARG1 (照片)
        :instrument (望远镜 :mod (哈伯))
        :temporal (前 :op1 (temporal-quantity :quant 16 :unit (年)))
        :aspect performance)
    :aspect state)

# ::snt 36
# sentence level graph:
(引用-01
    :ARG0 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (声称-01
        :ARG0 (individual-person :name (name :op1 "克芬德" :op2 "·" :op3 "路丁"))
        :ARG1 (看到-01
            :ARG0 s36p
            :ARG1 (飞机 :quant 4 :unit (架) :ARG1-of (失踪-01 :temporal (时期 :mod (二战))))
            :ARG2 (空域 :mod (火星))
            :aspect performance)
        :aspect performance))

# ::snt 37
# sentence level graph:
(引用-01
    :ARG0 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (刊载-01
        :ARG0 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (照片 :quant 1 :unit (张) :location (上空 :op1 (巴格达)) :ARG1-of (酷似-01 :ARG1 (脸庞 :mod (撒旦魔 狰狞))))
        :aspect performance))

# ::snt 38
# sentence level graph:
(identity-91
    :ARG1 (文章 :mod (大) :poss (该) :topic (标题 :mod (大)))
    :ARG2 (出现-01
        :ARG1 (脸庞 :poss (撒旦魔))
        :place (伊拉克)
        :aspect performance))

# ::snt 39
# sentence level graph:
(刊登-01
    :ARG0 (文章 :mod (该))
    :ARG1 (右下角 :part-of (文章 :mod (该)))
    :ARG2 (照片 :poss (前 总统 萨达姆))
    :aspect performance)

# ::snt 40
# sentence level graph:
(引用-01
    :ARG0 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (and
        :op1 (惊现-01
            :ARG0 (脸孔 :ARG0-of (邪恶-01 :aspect state) :topic (撒旦))
            :ARG1 (卫星云图 :mod (地球) :ARG0-of (拍-01 :ARG0 organization-NASA))
            :aspect performance)
        :op2 (吓坏-01
            :ARG0 (表情 :ARG1-of (龇牙裂嘴-00))
            :ARG1 (人 :quant (许多) :ARG0-of (看-02 :aspect activity))
            :aspect performance)
        :op3 (坚称-01
            :ARG0 (organization :name (name :op1 "NASA"))
            :ARG1 (巧合 :mod (纯属) :mod (一切))
            :aspect state)
        :op4 (认为-01
            :ARG0 (专家 :quant (许多) :op (独立 观测员))
            :ARG1 (预兆 :mod (强大) :topic (世界 末日 即将 来临))
            :aspect state))
    :aspect performance)

# ::snt 41
# sentence level graph:
(have-concession-91
    :ARG1 (要求-02
        :ARG0 (individual-person :name (name :op1 "柯林顿") :ARG1-of (前 总统 ))
        :ARG1 (复制-01
            :ARG1 (照片)
            :ARG2 (individual-person :name (name :op1 "葛培理" :op2 "牧师"))
            :aspect performance)
        :aspect performance)
    :ARG2 (认为-01
        :ARG0 (当局)
        :ARG1 (意义 :polarity - :mod (任何))
        :aspect state))

# ::snt 42
# sentence level graph:
(引起-01
    :ARG0 (引用-01
        :ARG0 (and :op1 (newspaper :name (name :op1 "《" :op2 "人民报" :op3 "》")) :op2 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》")) :op3 (tv-program :name (name :op1 "新唐人" :op2 "电视")))
        :ARG1 (植入-01
            :ARG0 (外星人)
            :ARG1 (芯片)
            :ARG2 (头骨 :mod (拿破仑))
            :aspect performance))
    :ARG1 (大波 :mod (轩然))
    :aspect performance)

# ::snt 43
# sentence level graph:
(称-01
    :ARG0 (individual-person :name (name :op1 "弗拉季米尔" :op2 "·" :op3 "阿扎扎") :ARG1-of (have-org-role-91 :ARG3 (院士)) :ARG1-of (have-org-role-91 :ARG3 (会长)))
    :ARG1 (检查-01
        :ARG0 (科学家 :mod (法国))
        :ARG1 (遗骸 :poss (individual-person :name (name :op1 "拿破仑")))
        :manner (秘密)
        :aspect performance)
    :aspect state)

# ::snt 44
# sentence level graph:
(引用-01
    :ARG0 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (公布-01
        :ARG0 (科学家 :mod (前苏联))
        :ARG1 (消息 :quant 1 :unit (条) :mod (十分 惊人))
        :temporal (date-entity :year 1987)
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(得知-01
    :ARG0 (individual-person :name (name :op1 "消息"))
    :ARG1 (消息 :poss (科学家 :mod (前苏联)))
    :ARG2 (照片 :quant 1 :unit (组) :ARG1-of (发回-01 :ARG0 (卫星 :mod (人造)))))

# ::snt 46
# sentence level graph:
(显示-01
    :ARG0 (照片)
    :ARG1 (and
        :op1 (有-01
            :ARG0 (飞机 :mod (这 架))
            :ARG1 (标志 :mod (空军 :mod (美国)) :mod (明显)))
        :op2 (破坏-01
            :ARG0 (陨石)
            :ARG1 (飞机 :part (有些 地方))
            :aspect performance))
    :aspect state)

# ::snt 47
# sentence level graph:
(and
    :op1 (消失-01
        :ARG0 (飞机 :mod (这 架))
        :ARG1 (月球山)
        :temporal (date-entity :year 1988 :month 7)
        :manner (神秘)
        :aspect performance)
    :op2 (大惑不解-01
        :ARG0 (科学家 :mod (群))
        :aspect state))

# ::snt 48
# sentence level graph:
(引用-01
    :ARG0 (organization :name (name :op1 "环球网"))
    :ARG1 (遭到-01
        :ARG0 (individual-person :name (name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪"))
        :ARG1 (诅咒-01
            :ARG0 (犹太人)
            :ARG1 (individual-person :name (name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪")))
        :temporal (时 :op1 (任 :mod (驻 英国 大使)) :temporal (date-entity :decade 30 :century 20))
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(引用-01
    :ARG0 (and :op1 (newspaper :name (name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》")) :op2 (newspaper :name (name :op1 "《" :op2 "自由" :op3 "时报" :op4 "》")))
    :ARG1 (报导-01
        :ARG0 (newspaper :name (name :op1 "美国" :op2 "世界" :op3 "新闻" :op4 "周报"))
        :ARG1 (下令-01
            :ARG0 (individual-person :name (name :op1 "宾拉登") :ARG1-of (恐怖 :mod (首脑)))
            :ARG1 (勾引-01
                :ARG0 (美女 :quant 8000 :ARG1-of (身染-01 :ARG1 (艾滋)))
                :ARG1 (大兵 :mod (美国))
                :location (and :op1 (夜总会) :op2 (酒吧))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 50
# sentence level graph:
(引用-01
    :ARG0 (newspaper :name (name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
    :ARG1 (报导-01
        :ARG0 (newspaper :name (name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
        :ARG1 (卖-01
            :ARG0 (individual-person :name (name :op1 "布什") :ARG1-of (总统 :mod (美国)))
            :ARG1 (country :name (name :op1 "夏威夷"))
            :ARG2 (country :name (name :op1 "日本"))
            :purpose (还债-01 :ARG0 (government-organization :mod (美国))) :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 51
# sentence level graph:
(引用-01
    :ARG0 (and :op1 (organization :name (name :op1 "新华网")) :op2 (newspaper :name (name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》")) :op3 (organization :name (name :op1 "中央" :op2 "电视台" :op3 "网站")))
    :ARG1 (形容-01
        :ARG0 (s51p / 人 :quant 1 :ARG0-of (引用-01))
        :ARG1 (开除-01
            :ARG0 (官员 :mod (安全) :mod (白宫) :mod (美国))
            :ARG1 (individual-person :name (name :op1 "实习生") :ARG1-of (年轻 :mod (女)))
            :reason (引诱-01
                :ARG0 (individual-person :name (name :op1 "她"))
                :ARG1 (individual-person :name (name :op1 "布什" :op2 "总统"))
                :location (白宫)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s12p)
               (document-creation-time :before s1i)
               (document-creation-time :before s4z)
               (document-creation-time :before s6d)
               (document-creation-time :before s9p)
               (document-creation-time :before s11p)
               (document-creation-time :overlap s33)
               (s16p :before s5p)
               (s3d :after s1i))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s4z)
            (author :full-affirmative s6d)
            (author :full-affirmative s9p)
            (author :full-affirmative s11p)
            (author :full-affirmative s12p)
            (author :full-affirmative s13p)
            (author :full-affirmative s14)
            (author :full-affirmative s15)
            (author :full-affirmative s16p)
            (author :full-affirmative s18p)
            (author :full-affirmative s19p)
            (author :full-affirmative s27p)
            (author :full-affirmative s34)
            (author :full-affirmative s35)
            (author :full-affirmative s36p)
            (author :full-affirmative s37)
            (author :full-affirmative s40)
            (author :full-affirmative s41)
            (author :full-affirmative s42)
            (author :full-affirmative s43)
            (author :full-affirmative s44)
            (author :full-affirmative s46)
            (author :full-affirmative s47)
            (author :full-affirmative s48)
            (author :full-affirmative s49)
            (author :full-affirmative s50)
            (author :full-affirmative s51))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s5p)
            (s5p :same-entity s7w)
            (s7w :same-entity s9p)
            (s9p :same-entity s11p)
            (s11p :same-entity s16p)
            (s16p :same-entity s27p)
            (s1p :same-entity s4p)
            (s4p :same-entity s4z)
            (s12p :same-entity s13p)
            (s13p :same-entity s15)
            (s12p :same-entity s16p)
            (s13p :same-entity s19p)
            (s16p :same-entity s19p)
            (s16p :same-entity s18p)
            (s27p :same-event s28)
            (s21 :same-event s22))
    )

### The annotator's annotation, run 2

I have the PropBank senses and the guideline passages I need, so I'll write the annotation now. The output is long, so I'm keeping each sentence graph to one root and checking that every node has a variable.

# ::snt 1
# sentence level graph:
(and
    :op1 (s1i / identity-91
        :ARG1 (s1p / newspaper
            :name (s1n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG2 (s1x / 小报
            :mod (超市)
            :mod (country :name (s1c / name :op1 "美国"))
            :ARG1-of (s1t / 停止-01
                :ARG1 (s1f / 发行-01
                    :ARG1 s1x
                    :aspect performance)
                :aspect performance))
        :aspect state)
    :op2 (s1w / 闻名-01
        :ARG0 s1p
        :manner (s1b / 报导-01
            :ARG0 s1p
            :ARG1 (and
                :op1 (奇闻)
                :op2 (轶事)
                :op3 (传奇 :mod (都会))
                :op4 (新闻 :mod (恶搞)))
            :aspect habitual)
        :aspect state))

# ::snt 2
# sentence level graph:
(and
    :op1 (s2c / 综合-01
        :ARG0 (s2z / 周报)
        :ARG1 (and
            :op1 (s2n / 新闻
                :ARG0-of (s2q / 奇怪-01 :aspect state))
            :op2 (s2r / 专栏))
        :aspect performance)
    :op2 (s2v / 查证-00
        :polarity -
        :ARG1 (s2m / 内容
            :quant (很多)
            :part-of s2n)
        :manner (s2g / 程序
            :mod (一般)
            :mod (新闻)
            :ARG1-of (s2h / 查证-00))
        :aspect state))

# ::snt 3
# sentence level graph:
(拥有-01
    :ARG0 (s3z / 周报)
    :ARG1 (s3p / 节目
        :quant 1
        :unit (个)
        :possessor s3z
        :mod (电视))
    :duration (s3d / 短暂)
    :mod (s3m / 曾经)
    :aspect performance)

# ::snt 4
# sentence level graph:
(but-91
    :ARG1 (s4s / 停刊-01
        :ARG0 (s4v / 纸本
            :part-of (s4n / newspaper
                :name (s4nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s4t / 目前)
        :aspect performance)
    :ARG2 (s4c / 继续-01
        :mod (s4r / 仍)
        :ARG1 (s4f / 发行-01
            :ARG1 (s4w / 网络版)
            :aspect activity)
        :aspect activity))

# ::snt 5
# sentence level graph:
(have-reason-91
    :ARG1 (s5c / 称-01
        :ARG1 (s5z / 周报)
        :ARG2 (s5b / 报纸
            :mod (country :name (s5n / name :op1 "美国"))
            :ARG1-of (have-degree-91
                :ARG2 (s5a / 创意)
                :ARG3 (s5m / 最)))
        :aspect performance)
    :ARG2 (s5f / 荒诞不经-01
        :ARG1 (s5i / 内容 :possessor s5z)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6c / 创刊-01
    :ARG0 (s6n / newspaper
        :name (s6nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6y / date-entity :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(and
    :op1 (have-reason-91
        :ARG1 (s7c / 创立-01
            :ARG0 (s7q / individual-person
                :name (s7qn / name :op1 "格内洛索" :op2 "·" :op3 "波普")
                :ARG1-of (identity-91 :ARG2 (s7z / 创始人)))
            :ARG1 (s7np / newspaper
                :name (s7nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
                :mod (s7bw / 黑白))
            :purpose (s7u / 运用-01
                :ARG0 s7q
                :ARG1 (s7pr / 印刷机
                    :mod (s7bw2 / 黑白)
                    :ARG1-of (s7lx / 遗留-01))
                :mod (s7cf / 充分)
                :aspect activity)
            :aspect performance)
        :ARG2 (s7g / 改-01
            :ARG1 (s7kh / newspaper
                :name (s7khn / name :op1 "《" :op2 "国家" :op3 "询问" :op4 "报" :op5 "》")
                :mod (小报 :mod (八卦)))
            :source (s7bb / 版面 :mod (黑白))
            :end-state (s7cb / 版面 :mod (彩色))
            :aspect performance))
    :op2 (s7r / 容纳-01
        :ARG0 s7np
        :ARG1 (s7wz / 文章
            :ARG0-of (s7fh / 符合-01
                :polarity -
                :ARG1 (s7bz / 标准
                    :possessor s7kh)))
        :aspect activity))

# ::snt 8
# sentence level graph:
(成为-01
    :ARG1 (s8p / 印刷-01
        :mod (s8b / 黑白)
        :aspect state)
    :ARG2 (s8t / 特色
        :possessor (s8k / 刊))
    :mod (s8a / 也)
    :aspect performance)

# ::snt 9
# sentence level graph:
(达到-01
    :ARG0 (s9f / 发行量
        :possessor (s9n / newspaper
            :name (s9nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
    :ARG1 (s9x / 份 :quant 1200000)
    :temporal (s9d / date-entity :decade 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(but-91
    :ARG2 (s10j / 跌-01
        :ARG0 (s10f / 发行量
            :possessor (s10k / 刊))
        :ARG3 (s10x / 份 :quant 83000)
        :temporal (s10t / 至
            :op1 (s10d / date-entity :year 2007))
        :mod (s10l / 已经)
        :aspect performance))

# ::snt 11
# sentence level graph:
(but-91
    :ARG1 (s11s / 停止-01
        :ARG0 (s11c / 公司
            :mod (母)
            :mod (媒体)
            :mod (country :name (s11n / name :op1 "美国")))
        :ARG1 (s11f / 发行-01
            :ARG1 (s11np / newspaper
                :name (s11nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :aspect performance)
        :temporal (s11d / date-entity :year 2007 :month 7)
        :aspect performance)
    :ARG2 (s11g / 继续-01
        :mod (s11r / 仍)
        :ARG1 (s11l / 生存-01
            :ARG1 (s11w / 网络版
                :part-of s11np)
            :aspect activity)
        :aspect activity))

# ::snt 12
# sentence level graph:
(but-91
    :ARG1 (s12y / 宣称-01
        :ARG0 (s12p / newspaper
            :name (s12nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG1 (s12t / 真实-01
            :ARG1 (s12r / 报导
                :possessor (s12u / person :refer-person 3rd :refer-number plural)
                :quant (很多))
            :aspect state)
        :topic (s12m / 标语
            :possessor s12u
            :topic (s12h / 报导-01
                :ARG1 (s12f / 事实)
                :mod (s12o / 只)))
        :aspect performance)
    :ARG2 (s12d / 报导-01
        :ARG1 (s12x / 报导
            :quant (大部分))
        :purpose (s12g / 博君一笑-00
            :aspect activity)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(and
    :op1 (have-91
        :ARG1 (s13p / person :refer-person 3rd :refer-number plural)
        :ARG2 (s13t / 题材
            :ARG1-of (报导-01
                :ARG0 s13p
                :aspect habitual)
            :example (and
                :op1 (外星人)
                :op2 (航天员 :mod (古代))
                :op3 (旅行 :mod (时间))
                :op4 (大脚)
                :op5 (欧帕兹)
                :op6 (等))))
    :op2 (创造-01
        :ARG0 s13p
        :ARG1 (s13v / 人物
            :mod (虚拟)
            :quant (一些)
            :ARG1-of (出现-01
                :ARG1 s13v
                :place (s13n / 新闻
                    :possessor s13p
                    :mod (重复))
                :aspect habitual))
        :example (and
            :op1 (蝙蝠男孩)
            :op2 (individual-person
                :mod (外星人)
                :name (s13pn / name :op1 "P" :op2 "'" :op3 "Lod")))
        :mod (甚至)
        :aspect performance))

# ::snt 14
# sentence level graph:
(identity-91
    :ARG1 (s14m / 宗
        :mod (最大))
    :ARG2 (s14a / 活动
        :mod (外星人)
        :mod (地球))
    :mod (s14k / 可)
    :aspect state)

# ::snt 15
# sentence level graph:
(and
    :op1 (指-02
        :ARG1 (have-rel-role-92
            :ARG1 (s15c / individual-person
                :name (s15cn / name :op1 "希拉里" :op2 "·" :op3 "克林顿")
                :ARG1-of (have-org-role-92
                    :ARG2 (country :name (s15cc / name :op1 "美国"))
                    :ARG3 (夫人 :mod (前) :mod (第一))))
            :ARG2 (s15p / individual-person
                :mod (外星人)
                :name (s15pn / name :op1 "P" :op2 "'" :op3 "Lod"))
            :mod (暧昧)
            :aspect state)
        :aspect performance)
    :op2 (s15r / 领养-01
        :ARG0 s15c
        :ARG1 (s15b / 宝宝 :mod (外星))
        :mod (还)
        :temporal (s15l / 后来)
        :aspect performance))

# ::snt 16
# sentence level graph:
(and
    :op1 (报导-01
        :ARG0 (s16z / 刊)
        :ARG1 (支持-01
            :ARG0 (s16w / 外星人)
            :ARG1 (individual-person
                :name (s16bn / name :op1 "布什")
                :ARG1-of (have-org-role-92 :ARG3 (总统)))
            :aspect state)
        :temporal (s16g / 大选
            :mod (总统)
            :temporal (s16d / date-entity :year 2000))
        :aspect performance)
    :op2 (注销-01
        :ARG0 s16z
        :ARG1 (s16ph / 照片
            :mod (合成)
            :ARG1-of (握手-01
                :ARG0 (双方)))
        :mod (还)
        :aspect performance)
    :op3 (指-02
        :ARG0 s16z
        :ARG1 (当选-01
            :ARG0 (individual-person :name (s16kn / name :op1 "柯林顿"))
            :temporal (s16y / date-entity :year 1992)
            :manner (背书-00
                :ARG0 s16w
                :ARG1 (s16k / individual-person :name (s16kn2 / name :op1 "柯林顿")))
            :mod (也)
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(have-concession-91
    :ARG1 (have-91
        :ARG1 (s17e / 编辑
            :possessor (s17z / 周报))
        :ARG2 (s17a / 能力
            :ARG1-of (点出-00
                :ARG0 s17e
                :ARG1 (and
                    :op1 (s17x / 荒谬
                        :poss (新闻 :mod (真实)))
                    :op2 (s17y / 可笑))
                :place (s17t / 标题)
                :aspect performance)))
    :ARG2 (s17k / 荒唐-01
        :ARG1 (s17i / 内容
            :possessor s17z)
        :aspect state))

# ::snt 18
# sentence level graph:
(刊登-01
    :ARG0 (s18t / thing :refer-person 3rd :refer-number singular)
    :ARG1 (s18l / 位置
        :mod (显著))
    :ARG2 (s18a / 文章
        :quant 1
        :unit (篇)
        :topic (复制-01
            :ARG0 (country :name (s18c / name :op1 "苏联"))
            :ARG1 (individual-person
                :name (s18h / name :op1 "希特勒")
                :quant 10000
                :unit (个))))
    :temporal (争论-01
        :ARG0 (全世界)
        :ARG1 (s18q / 问题
            :mod (道德)
            :topic (人 :mod (复制)))
        :aspect activity)
    :aspect performance)

# ::snt 19
# sentence level graph:
(报导-01
    :ARG0 (s19p / person :refer-person 3rd :refer-number plural)
    :ARG1 (s19a / 文章
        :quant 1
        :unit (篇)
        :topic (买通-00
            :ARG0 (country :name (s19c / name :op1 "美国"))
            :ARG1 (s19z / 外星人)
            :purpose (追杀-01
                :ARG0 s19z
                :ARG1 (individual-person :name (s19b / name :op1 "宾拉登")))))
    :purpose (讽刺-01
        :ARG0 s19p
        :ARG1 (s19f / 外交 :ARG1-of? )
        :aspect performance)
    :mod (也)
    :aspect performance)

# ::snt 20
# sentence level graph:
(贴-01
    :ARG0 (s20g / 好事者)
    :ARG1 (s20a / 新闻
        :quant 1
        :unit (篇)
        :topic (identity-91
            :ARG1 (s20p / 参议员
                :quant 12
                :unit (位)
                :nationality (country :name (s20c / name :op1 "美国")))
            :ARG2 (外星人)))
    :ARG2 (s20w / 墙
        :possessor (s20j / 记者团
            :mod (参议院)
            :mod (美国 :mod (country :name (s20cc / name :op1 "美国")))))
    :mod (甚至)
    :aspect performance)

# ::snt 21
# sentence level graph:
(批评-02
    :ARG0 (s21r / 记者
        :quant (某些)
        :ARG1-of (开玩笑-00))
    :ARG1 (s21n / 新闻
        :mod (该)
        :mod (至少)
        :ARG1 (少算-00
            :ARG0 s21n
            :ARG1 (外星人
                :quant 3
                :range (4)
                :place (参议院 :ARG2-of? ))
            :aspect performance))
    :aspect performance)

# ::snt 22
# sentence level graph:
(and
    :op1 (纷纷-00
        :ARG0 (s22o / 小报
            :mod (八卦)
            :mod (其他))
        :ARG1 (转向-01
            :ARG1 s22o
            :ARG2 (报导-01
                :ARG1 (s22f / 隐私
                    :possessor (名人))
                :aspect habitual))
        :aspect performance)
    :op2 (坚持-01
        :ARG0 (s22p / newspaper
            :name (s22pn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG1 (报导-01
            :ARG0 s22p
            :ARG1 (事件
                :mod (新闻)
                :ARG0-of (怪异-00)
                :mod (忽略-01 :ARG1 (媒体 :mod (主流)))))
        :mod (仍)
        :only (只有)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(所言-00
    :ARG0 (individual-person :name (s23n / name :op1 "马克" :op2 "·" :op3 "米勒"))
    :ARG1 (虚构-01
        :ARG1 (s23x / 新闻
            :quant (100%)
            :part-of (s23z / 刊)
            :quant (数百)
            :mod (数百篇))
        :aspect state)
    :aspect performance)

# ::snt 24
# sentence level graph:
(but-91
    :ARG1 (遵循-01
        :ARG0 (s24p / newspaper
            :name (s24pn / name :op1 "世界" :op2 "新闻" :op3 "周报"))
        :ARG1 (格式 :mod (新闻报导))
        :mod (仍然)
        :mod (严格)
        :aspect state)
    :ARG2 (have-91
        :ARG1 (s24q / 新闻 :possessor s24p)
        :ARG2 (s24t / 用语
            :example (and
                :op1 (日期 :ARG1-of (报导-01))
                :op2 (来源 :mod (新闻))
                :op3 (说法 :mod (专家))
                :op4 (等))
            :mod (常见)))
    :aspect state)

# ::snt 25
# sentence level graph:
(告诉-01
    :ARG0 (s25e / 编辑 :possessor (s25z / 周报))
    :ARG1 (and
        :op1 (看起来-00?
            :ARG0 (s25n / 新闻))
        :op2 (满足-01
            :ARG0 (s25u / 他们)
            :ARG2 (读者
                :quant (一半)
                :ARG1-of (认真-01))
            :ARG1 (读者
                :quant (一半)
                :ARG1-of (纯粹-01))))
    :ARG2 (米勒 :name (individual-person "米勒")))

# ::snt 26
# sentence level graph:
(and
    :op1 (回忆-01
        :ARG0 (s26e / 编辑
            :ARG0-of (受访-00))
        :ARG1 (s26n / 新闻
            :quant 1
            :unit (个)
            :ARG1-of (写-01 :ARG0 (他)))
        :temporal (s26t / 时)
        :aspect performance)
    :op2 (虚构-01
        :ARG1 s26n
        :aspect state))

# ::snt 27
# sentence level graph:
(公开-01
    :ARG0 (s27p / newspaper
        :name (s27pn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s27e / 怀疑-01
        :ARG0 s27p
        :ARG1 (s27r / 真实性
            :possessor s27p))
    :temporal (s27d / 以前
        :op1 (date-entity :year 2004))
    :polarity -
    :mod (从不)
    :aspect performance)

# ::snt 28
# sentence level graph:
(but-91
    :ARG2 (加注-00
        :ARG0 (s28k / 刊)
        :ARG1 (警语
            :ARG0-of? (s28x / 为了
                :op1 (娱乐
                    :ARG1-of (起见-00)))
            :ARG1 (请-01
                :ARG0 (s28r / 读者)
                :ARG1 (抛开-00
                    :ARG0 s28r
                    :ARG1 (不信任 :possessor s28r)
                    :aspect performance)
                :aspect performance)))
        :temporal (s28t / 开始-01 :temporal (date-entity :year 2004))
        :aspect performance))

# ::snt 29
# sentence level graph:
(have-reason-91
    :ARG1 (导致-01
        :ARG0 (s29n / 新闻
            :possessor (newspaper :name (s29nn / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :ARG1 (引用-01
            :ARG0 (媒体 :mod (中文) :ARG1-of (不明就里-00))
            :ARG1 (s29r / 报导)
            :ARG2 (s29w / 谣言 :mod (网络))
            :aspect performance)
        :aspect performance)
    :ARG2 (s29z / 新闻
        :ARG1-of (看起来-00)))

# ::snt 30
# sentence level graph:
(identity-91
    :ARG1 (s30n / 新闻
        :mod (著名-01 :ARG1 s30n)
        :ARG1-of (have-degree-91 :ARG2 (著名-01) :ARG3 (最)))
    :ARG2 (s30m / 新闻
        :ARG1-of (木乃伊 怀孕-00))
    :aspect state)

# ::snt 31
# sentence level graph:
(表示-01
    :ARG0 (s31n / 新闻)
    :ARG1 (and
        :op1 (响应-01
            :ARG0 (木乃伊 :mod (出土))
            :ARG1 (爱 :ARG1-of (呼唤-00 :ARG0 (看守人 :mod (博物馆)))))
        :op2 (怀-01
            :ARG0 (木乃伊)
            :ARG1 (孩子
                :possessor (看守人))
            :mod (甚至)))
    :aspect performance)

# ::snt 32
# sentence level graph:
(and
    :op1 (历经-00
        :ARG1 (s32n / 新闻))
    :op2 (评为-00
        :ARG1 (s32n)
        :ARG2 (新闻 :ARG1-of? ))
    :aspect performance)

# ::snt 33
# sentence level graph:
(引用-01
    :ARG0 (s33f / organization :name (s33fn / name :op1 "凤凰网"))
    :ARG1 (s33n / 新闻)
    :temporal (s33d / date-entity :year 2012)
    :mod (仍)
    :aspect state)

# ::snt 34
# sentence level graph:
(引用-01
    :ARG0 (s34p / newspaper
        :name (s34pn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (报导-01
        :ARG0 (s34c / 报导)
        :ARG1 (拍-01
            :ARG0 (government-organization :name (s34n / name :op1 "NASA"))
            :ARG2 (照片 :quant 1 :unit (张) :topic (天国 :mod (宇宙)))
            :temporal (s34d / date-entity :year 1993)
            :mod (早)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 35
# sentence level graph:
(and
    :op1 (据传-00
        :ARG1 (identity-91
            :ARG1 (照 :mod (城市) :mod (天国) :mod (璀璨) :ARG1-of (散发-01 :ARG0 (黑暗 :mod (中))))
            :ARG2 (摄-01
                :ARG0 (government-organization :name (s35n / name :op1 "NASA"))
                :instrument (望远镜 :mod (哈伯))
                :temporal (s35d / date-entity :year 16))
            :aspect state))
    :op2 (引起-01
        :ARG0 (s35c / 照)
        :ARG1 (兴趣 :possessor (individual-person :name (s35x / name :op1 "柯林顿")) :mod (前 :ARG1-of? ))
        :mod (不但)
        :aspect performance)
    :op3 (请求-01
        :ARG0 (individual-person :name (s35q / name :op1 "若望" :op2 "·" :op3 "保禄" :op4 "二世"))
        :ARG1 (看-02
            :ARG0 s35q
            :ARG1 s35c)
        :mod (还)
        :aspect performance))

# ::snt 36
# sentence level graph:
(and
    :op1 (引用-01
        :ARG0 (s36p / newspaper :name (s36pn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (报导-01
            :ARG0 s36p
            :ARG1 (s36f / 公布-01
                :ARG0 (individual-person
                    :name (s36n / name :op1 "克芬德" :op2 "·" :op3 "路丁")
                    :ARG1-of (have-org-role-92 :ARG3 (博士)))
                :ARG1 (s36d / 发现
                    :ARG0 (person :refer-person 3rd :refer-number singular))
                :temporal (s36t / date-entity :year 1995)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (声称-01
        :ARG0 s36n
        :ARG1 (看-02
            :ARG0 s36n
            :ARG1 (轰炸机
                :quant 4
                :unit (架)
                :ARG1-of (失踪-01 :temporal (二战)))
            :location (火星)
            :aspect performance)
        :aspect performance))

# ::snt 37
# sentence level graph:
(引用-01
    :ARG0 (s37p / newspaper :name (s37pn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (报导-01
        :ARG0 s37p
        :ARG1 (刊载-01
            :ARG0 s37p
            :ARG1 (照片
                :quant 1
                :unit (张)
                :place (上空 :op1 (巴格达)))
            :manner (大篇幅)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 38
# sentence level graph:
(identity-91
    :ARG1 (s38h / 标题
        :mod (大)
        :topic (撒旦魔 :ARG1-of? )
        :possessor (s38w / 文章 :possessor? ))
    :ARG2 (s38p / 出现-01
        :ARG1 (脸庞 :possessor (individual-person :name (s38n / name :op1 "撒旦魔")))
        :place (伊拉克)
        :aspect performance)
    :aspect state)

# ::snt 39
# sentence level graph:
(刊登-01
    :ARG0 (s39w / 文章 :mod (右下角)
        :mod (该))
    :ARG2 (照片
        :possessor (individual-person
            :name (s39n / name :op1 "萨达姆")
            :ARG1-of (have-org-role-92 :ARG2 (country :name (s39c / name :op1 "伊拉克")) :ARG3 (总统 :mod (前))))
        :mod (同时))
    :aspect performance)

# ::snt 40
# sentence level graph:
(and
    :op1 (引用-01
        :ARG0 (s40p / newspaper :name (s40pn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :ARG1 (报导-01
            :ARG0 s40p
            :ARG1 (拍到-01
                :ARG0 (government-organization :name (s40n / name :op1 "NASA"))
                :ARG1 (照片 :quant 1 :unit (张) :topic (卫星 :mod (地球)) :ARG1-of (云图-00))
                :ARG2 (脸孔 :mod (撒旦) :ARG1-of (惊现-00)))
            :aspect performance)
        :aspect performance)
    :op2 (认为-01
        :ARG0 (and :op1 (专家 :quant (许多)) :op2 (观测员 :mod (独立)))
        :ARG1 (预兆 :mod (强大) :ARG1-of (来临-00 :temporal (即将)) :topic (世界 :mod (末日)))
        :aspect state)
    :op3 (坚称-00
        :ARG0 (government-organization :name (s40n2 / name :op1 "NASA"))
        :ARG1 (巧合 :ARG1-of (纯属-00))
        :aspect performance))

# ::snt 41
# sentence level graph:
(要求-02
    :ARG0 (individual-person
        :name (s41n / name :op1 "柯林顿")
        :ARG1-of (have-org-role-92 :ARG3 (前 :mod (总统))))
    :ARG1 (复制-01
        :ARG0 (s41x / 照片)
        :ARG1 (s41y / 照片)
        :ARG2 (人 :mod (宗教) :ARG1-of (具-00 :ARG1 (影响力))))
    :aspect performance)

# ::snt 42
# sentence level graph:
(and
    :op1 (引用-01
        :ARG0 (and
            :op1 (newspaper :name (s42n1 / name :op1 "《" :op2 "人民" :op3 "报" :op4 "》"))
            :op2 (newspaper :name (s42n2 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
            :op3 (organization :name (s42n3 / name :op1 "新唐人" :op2 "电视")))
        :ARG1 (报导-01
            :ARG1 (发现-01
                :ARG0 (s42f / 人 :mod (外星人) :ARG1-of (植入-01 :ARG0 (外星人)))
                :ARG1 (芯片 :location (拿破仑 :mod (头骨)) :ARG1-of (植入-01))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (能够-00
        :ARG1 (制造-01
            :ARG0 (外星人)
            :ARG1 (芯片 :ARG1-of (制造-01 :ARG0 (现代人)))
            :aspect activity)
        :mod (只有)
        :aspect state))

# ::snt 43
# sentence level graph:
(称-02
    :ARG0 (individual-person :name (s43n / name :op1 "弗拉季米尔" :op2 "．" :op3 "阿扎扎")
        :ARG1-of (have-org-role-92 :ARG2 (organization :name (s43o / name :op1 "俄罗斯" :op2 "科学院")) :ARG3 (院士)))
    :ARG1 (检查-01
        :ARG0 (s43f / 科学家 :mod (法国))
        :ARG1 (遗骸
            :possessor (individual-person :name (s43x / name :op1 "拿破仑")))
        :manner (秘密-00)
        :mod (曾)
        :aspect performance)
    :mod (结果)
    :ARG2 (发现-01
        :ARG0 s43f
        :ARG1 (芯片 :ARG1-of (神秘-01) :ARG1-of (无法解释-00)
            :location (头骨 :possessor (individual-person :name (s43y / name :op1 "拿破仑")))
            :quant 1
            :unit (枚))
        :aspect performance))

# ::snt 44
# sentence level graph:
(引用-01
    :ARG0 (s44p / newspaper :name (s44pn / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (报导-01
        :ARG0 s44p
        :ARG1 (公布-01
            :ARG0 (科学家 :mod (苏联) :mod (前))
            :ARG1 (消息 :quant 1 :unit (条) :mod (惊人) :mod (十分))
            :temporal (date-entity :year 1987)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(得知-01
    :ARG0 (s45p / 消息 :topic (这个))
    :ARG1 (s45f / 照片
        :quant 1
        :unit (组)
        :ARG2-of (发回-01
            :ARG0 (科学家 :mod (苏联) :mod (前))
            :ARG3 (卫星 :mod (人造))))
    :aspect performance)

# ::snt 46
# sentence level graph:
(and
    :op1 (显示-01
        :ARG0 (s46p / 照片)
        :ARG1 (and
            :op1 (有-01
                :ARG0 (s46j / 飞机 :ARG1-of (这-00))
                :ARG1 (标志 :mod (空军) :mod (美国) :mod (明显))
                :location (机身 :part-of s46j))
            :op2 (有-01
                :ARG0 s46j
                :ARG1 (标志 :mod (空军) :mod (美国) :mod (明显)) ))
        :aspect state)
    :op2 (破坏-01
        :ARG0 (陨石)
        :ARG1 (s46d / 飞机 :ARG1-of (地方 :part-of s46j))
        :mod (已)
        :aspect performance)
    :op3 (完好-01
        :ARG1 (机体)
        :mod (依然)
        :aspect state))

# ::snt 47
# sentence level graph:
(消失-01
    :ARG0 (s47p / 飞机 :quant 1 :unit (架) :mod (这))
    :temporal (s47d / date-entity :year 1988 :month 7)
    :source (月球山 :mod (神秘-01))
    :mod (竟然)
    :aspect performance)

# ::snt 48
# sentence level graph:
(引用-01
    :ARG0 (s48p / organization :name (s48pn / name :op1 "环球网"))
    :ARG1 (报导-01
        :ARG0 s48p
        :ARG1 (拒绝-01
            :ARG0 (individual-person :name (s48n / name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪"))
            :ARG1 (签证 :quant 1 :unit (个)
                :topic (人 :quant 500 :unit (名) :ARG1-of (送-01 :ARG2 (营 :mod (死亡集中) :mod (纳粹)))))
            :temporal (曾任-00 :temporal (date-entity :decade 30 :century 20))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(引用-01
    :ARG0 (and
        :op1 (newspaper :name (s49n1 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :op2 (newspaper :name (s49n2 / name :op1 "《" :op2 "自由" :op3 "时报" :op4 "》")))
    :ARG1 (报导-01
        :ARG0 (美国 :name (s49c / name :op1 "美国"))
        :ARG1 (下令-00
            :ARG0 (individual-person :name (s49b / name :op1 "宾拉登"))
            :ARG1 (人 :quant 8000 :mod (艾滋) :mod (美女))
            :purpose (勾引-01
                :ARG0 s49c
                :ARG1 (大兵 :mod (美国))
                :place (夜总会)
                :ARG2 (绝症 :mod (世纪)))
            :manner (削弱-01
                :ARG1 (战力 :possessor (军 :mod (美))))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(引用-01
    :ARG0 (newspaper :name (s50n / name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
    :ARG1 (报导-01
        :ARG0 (country :name (s50c / name :op1 "美国"))
        :ARG1 (卖-04
            :ARG0 (individual-person :name (s50b / name :op1 "布什"))
            :ARG1 (夏威夷 :ARG1-of (sold))
            :ARG2 (country :name (s50j / name :op1 "日本"))
            :purpose (还债-00)
            :reason (国债 :mod (数字) :mod (美国) :ARG1-of (庞大-01)))
        :aspect performance)
    :op2 (跟进-01
        :ARG0 (媒体 :mod (网络) :quant (许多))
        :ARG1 (报导-01 :ARG0 (媒体)) 
        :mod (也)
        :aspect performance)
    :aspect performance)

# ::snt 51
# sentence level graph:
(引用-01
    :ARG0 (and
        :op1 (organization :name (s51n1 / name :op1 "新华网"))
        :op2 (newspaper :name (s51n2 / name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》"))
        :op3 (organization :name (s51n3 / name :op1 "中央" :op2 "电视台" :op3 "网站")))
    :ARG1 (形容-01
        :ARG0 (s51p / 报导)
        :ARG1 (开除-01
            :ARG0 (government-organization :name (s51o / name :op1 "美国" :op2 "白宫" :op3 "安全" :op4 "官员"))
            :ARG1 (individual-person :name (s51f / name :op1 "无名"))
            :ARG2 (实习生 :mod (年轻) :mod (女)
                :quant 1
                :unit (名))
            :reason (引诱-01
                :ARG0 (individual-person :refer-person 3rd :refer-number singular)
                :ARG1 (individual-person :name (s51b / name :op1 "布什" :op2 "总统"))
                :place (白宫)
                :aspect performance))
        :aspect performance)
    :op2 (可能-00 :ARG1 (操作者 :mod (幕后) :ARG1-of (民主党-00)))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s4s)
               (document-creation-time :before s6c)
               (document-creation-time :before s7c)
               (document-creation-time :before s9d)
               (document-creation-time :before s10j)
               (document-creation-time :before s11s)
               (document-creation-time :before s12y)
               (document-creation-time :before s15r)
               (document-creation-time :before s16g)
               (document-creation-time :before s17k)
               (document-creation-time :before s18c)
               (document-creation-time :before s27p)
               (document-creation-time :before s29n)
               (document-creation-time :before s34d)
               (document-creation-time :before s47d)
               (document-creation-time :before s48p)
               (document-creation-time :before s49c)
               (document-creation-time :before s50n)
               (document-creation-time :before s51n1)
               (s1i :overlap s1x)
               (s4s :after s1i)
               (s6c :before s7c)
               (s7c :before s9d)
               (s9d :after s7c)
               (s10j :after s9d)
               (s11s :after s10j)
               (s11g :overlap s11s)
               (s12y :overlap s11s)
               (s27e :after s12y)
               (s28k :after s27e))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1w)
            (author :full-affirmative s1b)
            (author :full-affirmative s1f)
            (author :full-affirmative s1t)
            (author :full-affirmative s2c)
            (author :full-affirmative s2v)
            (author :full-affirmative s3m)
            (author :full-affirmative s4s)
            (author :full-affirmative s4c)
            (author :full-affirmative s5c)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7g)
            (author :full-affirmative s7u)
            (author :full-affirmative s7r)
            (author :full-negative s7fh)
            (author :full-affirmative s8p)
            (author :full-affirmative s9f)
            (author :full-affirmative s10j)
            (author :full-affirmative s11s)
            (author :full-affirmative s11g)
            (author :full-affirmative s12y)
            (author :full-affirmative s12d)
            (author :full-affirmative s13t)
            (author :full-affirmative s14m)
            (author :full-affirmative s14k)
            (author :full-affirmative s15c)
            (author :full-affirmative s16w)
            (author :full-affirmative s17k)
            (author :full-affirmative s18a)
            (author :full-affirmative s19a)
            (author :full-affirmative s20c)
            (author :full-affirmative s21r)
            (author :full-affirmative s22o)
            (author :full-affirmative s23n)
            (author :full-affirmative s24p)
            (author :full-affirmative s25e)
            (author :full-affirmative s26e)
            (author :full-negative s27e)
            (author :full-affirmative s27d)
            (author :full-affirmative s28k)
            (author :full-affirmative s29n)
            (author :full-affirmative s30n)
            (author :full-affirmative s31n)
            (author :full-affirmative s32n)
            (author :full-affirmative s33n)
            (author :full-affirmative s34c)
            (author :full-affirmative s35c)
            (author :full-affirmative s36f)
            (author :full-affirmative s37p)
            (author :full-affirmative s38h)
            (author :full-affirmative s39w)
            (author :full-affirmative s40p)
            (author :full-affirmative s41y)
            (author :full-affirmative s42f)
            (author :full-affirmative s43f)
            (author :full-affirmative s44p)
            (author :full-affirmative s45f)
            (author :full-affirmative s46p)
            (author :full-affirmative s47p)
            (author :full-affirmative s48p)
            (author :full-affirmative s49c)
            (author :full-affirmative s50c)
            (author :full-affirmative s51p))
    :coref ((s1p :same-entity s3z)
            (s1p :same-entity s4v)
            (s1p :same-entity s5z)
            (s1p :same-entity s7np)
            (s1p :same-entity s8k)
            (s1p :same-entity s9n)
            (s1p :same-entity s10k)
            (s1p :same-entity s11np)
            (s1p :same-entity s12p)
            (s1p :same-entity s22p)
            (s1p :same-entity s27p)
            (s1p :same-entity s29n)
            (s1p :same-entity s34c)
            (s1p :same-entity s36p)
            (s1p :same-entity s37p)
            (s1p :same-entity s40p)
            (s1p :same-entity s44p)
            (s1p :same-entity s49c)
            (s1p :same-entity s50c)
            (s1p :same-entity s51p)
            (s2z :same-entity s2z)
            (s16z :same-entity s16w)
            (s7qn :same-entity s7qn))
    )

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1n / newspaper
        :name (s1n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG2 (s1x / 小报
        :mod (s1x2 / 超市)
        :place (s1c / country
            :name (s1n3 / name
                :op1 "美国"))
        :ARG1-of (s1x3 / 发行-01
            :ARG1-of (s1x4 / 停止-01
                :mod (s1x6 / 已经)
                :aspect state)
            :aspect habitual)
        :quant 1
        :unit (s1x5 / 份)
        :ARG1-of (s1x7 / 闻名-01
            :reason (s1x8 / 报导-01
                :ARG0 s1x
                :ARG1 (s1a / and
                    :op1 (s1a2 / and
                        :op1 (s1x9 / 奇闻)
                        :op2 (s1x10 / 轶事))
                    :op2 (s1x11 / 传奇
                        :mod (s1x13 / 都会))
                    :op3 (s1x12 / 新闻
                        :mod (s1x14 / 恶搞)))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 综合-01
        :ARG0 (s2x2 / 周报
            :mod (s2x3 / 该))
        :ARG1 (s2a2 / and
            :op1 (s2x4 / 新闻
                :mod (s2x6 / 各式各样)
                :mod (s2x7 / 奇怪))
            :op2 (s2x5 / 专栏
                :mod s2x6
                :mod s2x7))
        :aspect habitual)
    :op2 (s2x8 / 经-01
        :ARG0 (s2x9 / 内容
            :quant (s2x10 / 许多)
            :mod (s2x11 / 其中))
        :ARG1 (s2x12 / 程序
            :ARG0-of (s2i2 / identity-91
                :ARG1 (s2x13 / 查证-01
                    :ARG1 (s2x14 / 新闻)
                    :aspect process))
            :mod (s2x15 / 一般))
        :mod (s2x16 / 都)
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 拥有-01
    :ARG0 (s3x2 / 周报
        :mod (s3x3 / 该))
    :ARG1 (s3x4 / 节目
        :medium (s3x5 / 电视)
        :ARG0-of (s3x6 / 属-02
            :ARG1 s3x2
            :aspect state)
        :quant 1
        :unit (s3x7 / 个))
    :mod (s3x8 / 也)
    :temporal (s3x9 / 曾经)
    :duration (s3x10 / 短暂)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 停刊-01
        :ARG0 (s4x5 / 纸本
            :part-of (s4n / newspaper
                :name (s4n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :temporal (s4x3 / 目前)
        :mod (s4x4 / 已经)
        :aspect performance)
    :ARG2 (s4x2 / 继续-01
        :ARG1 (s4x6 / 发行-01
            :ARG1 (s4x7 / 网络版)
            :aspect habitual)
        :mod (s4x8 / 仍)
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5x / 称为-01
    :ARG1 (s5x2 / 周报
        :mod (s5x3 / 该))
    :ARG2 (s5x4 / 报纸
        :ARG1-of (s5h / have-degree-91
            :ARG2 (s5x5 / 富-01
                :ARG1 (s5x6 / 创意)
                :aspect state)
            :ARG3 (s5x7 / 最))
        :temporal (s5x8 / 上
            :op1 (s5x9 / 历史
                :place (s5c / country
                    :name (s5n / name
                        :op1 "美国")))))
    :reason (s5x10 / 内容
        :possessor s5x2
        :mod (s5x11 / 荒诞不经))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6x / 创刊-01
    :ARG0 (s6n / newspaper
        :name (s6n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :temporal (s6d / date-entity
        :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7h / have-reason-91
    :ARG1 (s7h2 / have-purpose-91
        :ARG1 (s7x13 / 创立-01
            :ARG0 (s7i3 / individual-person
                :name (s7n5 / name
                    :op1 "格内洛索"
                    :op2 "·"
                    :op3 "波普")
                :ARG1-of (s7h3 / have-org-role-91
                    :ARG3 (s7x22 / 人
                        :ARG0-of (s7x23 / 创始-00
                            :aspect performance))))
            :ARG1 (s7x14 / 版面
                :mod (s7x15 / 黑白)
                :part-of (s7n3 / newspaper
                    :name (s7n4 / name
                        :op1 "《"
                        :op2 "世界"
                        :op3 "新闻"
                        :op4 "周报"
                        :op5 "》"))
                :ARG0-of (s7x17 / 容纳-01
                    :ARG1 (s7x18 / 文章
                        :mod (s7x19 / 那些)
                        :ARG0-of (s7x20 / 符合-01
                            :ARG1 (s7x21 / 标准
                                :possessor s7n)
                            :aspect state
                            :polarity -))
                    :aspect process))
            :aspect performance)
        :ARG2 (s7x8 / 运用-01
            :ARG1 (s7x10 / 印刷机
                :mod (s7x11 / 黑白)
                :ARG1-of (s7x12 / 遗留-01
                    :aspect performance))
            :manner (s7x9 / 充分)
            :aspect activity)
        :aspect state)
    :ARG2 (s7x / 改为-01
        :ARG1 (s7x4 / 版面
            :part-of (s7n / newspaper
                :name (s7n2 / name
                    :op1 "《"
                    :op2 "国家"
                    :op3 "询问"
                    :op4 "报"
                    :op5 "》")
                :ARG1-of (s7i2 / identity-91
                    :ARG2 (s7x5 / 小报
                        :mod (s7x6 / 旗下)
                        :mod (s7x7 / 八卦))))
            :mod (s7x16 / 黑白))
        :ARG2 (s7x2 / 版面
            :mod (s7x3 / 彩色))
        :aspect performance)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 成-01
    :ARG0 (s8x2 / 印刷-01
        :manner (s8x3 / 黑白)
        :aspect habitual)
    :ARG1 (s8x4 / 特色
        :possessor (s8x5 / 刊
            :mod (s8x6 / 该)))
    :mod (s8x7 / 也)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 达到-01
    :ARG0 (s9x2 / 量
        :quant-of (s9x3 / 发行-01
            :ARG1 (s9n / newspaper
                :name (s9n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1-of (s9h / have-quant-91
            :ARG2 1200000
            :unit (s9x4 / 份)))
    :temporal (s9d / date-entity
        :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 跌-01
    :ARG0 (s10x2 / 量
        :quant-of (s10x3 / 发行-01
            :ARG1 (s10x4 / 刊
                :mod (s10x5 / 该)))
        :ARG1-of (s10h / have-quant-91
            :ARG2 83000
            :unit (s10x7 / 份)))
    :temporal (s10d / date-entity
        :year 2007)
    :mod (s10x6 / 已经)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11x / 停止-01
        :ARG0 (s11c / company
            :name (s11n / name
                :op1 "美国"
                :op2 "媒体"
                :op3 "公司")
            :ARG1-of (s11i2 / identity-91
                :ARG2 (s11x6 / 公司
                    :mod (s11x7 / 母))))
        :ARG1 (s11x8 / 发行-01
            :ARG0 s11c
            :ARG1 (s11n2 / newspaper
                :name (s11n3 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :aspect process)
        :temporal (s11d / date-entity
            :year 2007
            :month 7)
        :aspect performance)
    :ARG2 (s11x2 / 继续-01
        :ARG0 (s11x4 / 网络版
            :part-of (s11x5 / 周报))
        :ARG1 (s11x3 / 生存-01
            :ARG0 s11x4
            :aspect state)
        :temporal s11d
        :aspect activity))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12x / 宣称-01
            :ARG0 (s12n / newspaper
                :name (s12n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :ARG1 (s12h / have-mod-91
                :ARG1 (s12x4 / 报导-01
                    :aspect habitual)
                :ARG2 (s12x3 / 真实)
                :mod (s12x2 / 都)
                :aspect state
                :quote s12x)
            :aspect performance)
        :op2 (s12i3 / identity-91
            :ARG1 (s12x5 / 标语
                :possessor s12n)
            :ARG2 (s12x6 / 报导-01
                :ARG0 s12n
                :ARG1 (s12x8 / 事实)
                :mod (s12x7 / 只)
                :aspect habitual
                :quote s12i3)
            :aspect state))
    :ARG2 (s12i2 / identity-91
        :ARG1 (s12x9 / 目的
            :purpose-of (s12x10 / 报导-01
                :mod (s12x11 / 大部分)
                :aspect habitual))
        :ARG2 (s12x12 / 博君一笑)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x2 / 报导-01
        :ARG0 (s13p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s13x4 / 题材
            :example (s13a2 / and
                :op1 (s13x5 / 外星人)
                :op2 (s13x6 / 航天员
                    :mod (s13x11 / 古代))
                :op3 (s13x7 / 旅行
                    :mod (s13x12 / 时间))
                :op4 (s13x8 / 大脚)
                :op5 (s13x9 / 欧帕兹)
                :op6 (s13x10 / 等)))
        :frequency (s13x3 / 经常)
        :aspect habitual)
    :op2 (s13x / 创造-01
        :ARG0 s13p
        :ARG1 (s13x13 / 人物
            :mod (s13x14 / 虚拟)
            :quant (s13x15 / 一些)
            :ARG0-of (s13x16 / 出现-01
                :ARG1 (s13x18 / 中
                    :op1 (s13x19 / 新闻
                        :possessor s13p))
                :frequency (s13x17 / 重复)
                :aspect habitual)
            :example (s13a3 / and
                :op1 (s13i2 / individual-person
                    :name (s13n / name
                        :op1 "蝙蝠"
                        :op2 "男孩"))
                :op2 (s13i3 / individual-person
                    :name (s13n2 / name
                        :op1 "外星人"
                        :op2 "P"
                        :op3 "'"
                        :op4 "Lod"))
                :op3 (s13x20 / 等)))
        :aspect performance
        :mod (s13x21 / 甚至)))

# ::snt 14
# sentence level graph:
(s14x / 算是-01
    :ARG0 (s14i2 / implicit-argument
        :ARG1-of (s14h / have-degree-91
            :ARG1 (s14x3 / 大)
            :ARG2 (s14x4 / 最)
            :ARG5 (s14x5 / 其中))
        :unit (s14x2 / 宗))
    :ARG1 (s14x6 / 活动-01
        :ARG0 (s14x7 / 外星人)
        :place (s14p / planet
            :name (s14n / name
                :op1 "地球"))
        :aspect activity)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15x / 指-02
    :ARG1 (s15c / consecutive
        :op1 (s15x3 / 有-03
            :ARG0 (s15a / and
                :op1 (s15i2 / individual-person
                    :name (s15n / name
                        :op1 "希拉里"
                        :op2 "·"
                        :op3 "克林顿")
                    :ARG1-of (s15h / have-rel-role-91
                        :ARG3 (s15x6 / 第一夫人
                            :mod (s15x7 / 前)
                            :place (s15c2 / country
                                :name (s15n2 / name
                                    :op1 "美国")))))
                :op2 (s15x11 / 外星人
                    :name (s15n4 / name
                        :op1 "P"
                        :op2 "'"
                        :op3 "Lod")))
            :ARG1 (s15x4 / 关系
                :mod (s15x5 / 暧昧))
            :aspect state
            :quote s15x)
        :op2 (s15x2 / 领养-00
            :ARG0 s15i2
            :ARG1 (s15x9 / 宝宝
                :mod (s15x10 / 外星))
            :aspect performance
            :quote s15x))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 报导-01
        :ARG0 (s16x4 / 刊
            :mod (s16x5 / 该))
        :ARG1 (s16x6 / 支持-01
            :ARG0 (s16x7 / 外星人)
            :ARG1 (s16x8 / 当-02
                :ARG0 (s16i2 / individual-person
                    :name (s16n / name
                        :op1 "布什"))
                :ARG1 (s16x9 / 总统))
            :aspect state)
        :quote s16x
        :temporal (s16e / event
            :name (s16n3 / name
                :op1 "2000"
                :op2 "年"
                :op3 "总统大选"))
        :aspect performance)
    :op2 (s16x2 / 注销-00
        :ARG0 s16x4
        :ARG1 (s16x10 / 照片
            :ARG1-of (s16x11 / 合成-01
                :aspect performance)
            :mod (s16x12 / 握手-01
                :ARG0 (s16x13 / 双方)
                :aspect process))
        :aspect performance)
    :op3 (s16x3 / 指-02
        :ARG0 s16x4
        :ARG1 (s16x14 / 当选-01
            :ARG0 (s16i3 / individual-person
                :name (s16n2 / name
                    :op1 "柯林顿"))
            :reason (s16x15 / 背书-00
                :ARG0 (s16x16 / 外星人)
                :aspect performance
                :quote s16x3)
            :temporal (s16d / date-entity
                :year 1992)
            :aspect performance
            :quote s16x3)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17x / 荒唐-01
        :ARG0 (s17x3 / 内容
            :part-of (s17x4 / 周报))
        :aspect state)
    :ARG2 (s17x2 / 有-06
        :ARG0 (s17x5 / 编辑
            :possessor s17x4)
        :ARG1 (s17x6 / 能力
            :ARG1-of (s17i2 / identity-91
                :ARG2 (s17x7 / 点出-01
                    :ARG0 s17x5
                    :ARG1 (s17a / and
                        :op1 (s17x8 / 荒谬-01
                            :ARG0 (s17x10 / 新闻
                                :ARG0-of (s17x11 / 真实-01
                                    :aspect state))
                            :aspect state)
                        :op2 (s17x9 / 可笑-01
                            :ARG0 s17x10
                            :aspect state))
                    :place (s17x12 / 标题)
                    :aspect habitual)
                :aspect state))
        :aspect state))

# ::snt 18
# sentence level graph:
(s18h / have-example-91
    :ARG1 (s18i2 / implicit-predicate)
    :ARG2 (s18x / 刊登-01
        :ARG0 (s18t / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s18x2 / 位置
            :ARG0-of (s18x3 / 显著-01
                :aspect state))
        :ARG2 (s18p / publication
            :name (s18n / name
                :op1 "「"
                :op2 "苏联"
                :op3 "复制"
                :op4 "一万个"
                :op5 "希特勒"
                :op6 "」")
            :unit (s18x4 / 篇)
            :quant 1)
        :temporal (s18x5 / 争论-01
            :ARG0 (s18x6 / 世界
                :mod (s18x7 / 全))
            :ARG1 (s18x8 / 问题
                :mod (s18x9 / 道德)
                :topic (s18x10 / 人
                    :ARG1-of (s18x11 / 复制-01
                        :aspect process)))
            :aspect activity)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19x / 报导-01
        :ARG0 (s19p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s19p2 / publication
            :name (s19n / name
                :op1 "「"
                :op2 "美国"
                :op3 "买通"
                :op4 "外星人"
                :op5 "去"
                :op6 "追杀"
                :op7 "宾拉登"
                :op8 "」")
            :unit (s19x7 / 篇)
            :quant 1)
        :mod (s19x3 / 也
            :unit (s19x4 / 篇)
            :quant 1)
        :aspect performance)
    :ARG2 (s19x2 / 讽刺-01
        :ARG0 s19p
        :ARG1 (s19x5 / 政策
            :topic (s19x6 / 外交)
            :possessor (s19c / country
                :name (s19n2 / name
                    :op1 "美国")))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20x / 贴到-01
    :ARG0 (s20x2 / 者
        :ARG0-of (s20x3 / 好事-00
            :aspect state))
    :ARG1 (s20x4 / 墙上
        :place-of (s20x5 / 记者团
            :place (s20b / building
                :name (s20n / name
                    :op1 "美国"
                    :op2 "参议院"))))
    :ARG2 (s20x6 / 新闻
        :unit (s20x7 / 篇)
        :quant 1
        :part-of (s20x8 / 刊
            :mod (s20x9 / 该))
        :ARG1-of (s20i2 / identity-91
            :ARG2 (s20p / publication
                :name (s20n2 / name
                    :op1 "「"
                    :op2 "12"
                    :op3 "位"
                    :op4 "美国"
                    :op5 "参议员"
                    :op6 "是"
                    :op7 "外星人"
                    :op8 "！"
                    :op9 "」"))
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 批评-01
        :ARG0 (s21x3 / 记者
            :quant (s21x4 / 某些))
        :manner (s21x5 / 开玩笑-01
            :ARG0 s21x3
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 道-01
        :ARG0 s21x3
        :ARG1 (s21x6 / 算-02
            :ARG0 (s21x7 / 新闻
                :mod (s21x8 / 该))
            :ARG1 (s21x9 / 外星人
                :place (s21g / government-organization
                    :name (s21n / name
                        :op1 "参议院"))
                :ARG0-of (s21x10 / 少-01
                    :ARG2 (s21o / or
                        :op1 3
                        :op2 4)
                    :mod (s21x12 / 至少)
                    :aspect state)
                :unit (s21x11 / 个))
            :aspect performance)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22h / have-temporal-91
    :ARG1 (s22x / 坚持-01
        :ARG0 (s22n2 / newspaper
            :name (s22n / name
                :op1 "《"
                :op2 "世界"
                :op3 "新闻"
                :op4 "周报"
                :op5 "》")
            :mod (s22x3 / 只有))
        :ARG1 (s22x2 / 报导-01
            :ARG1 (s22x4 / 事件
                :ARG1-of (s22x5 / 忽略-01
                    :ARG0 (s22x6 / 媒体
                        :mod (s22x7 / 主流))
                    :aspect performance)
                :mod (s22x8 / 怪异)
                :topic (s22x9 / 新闻))
            :aspect habitual)
        :aspect state)
    :ARG2 (s22x11 / 转向-01
        :ARG0 (s22x16 / 小报
            :topic (s22x17 / 八卦)
            :mod (s22x18 / 其他)
            :manner (s22x19 / 纷纷))
        :ARG2 (s22x12 / 报导-01
            :ARG1 (s22a / and
                :op1 (s22x13 / 隐私
                    :possessor (s22x15 / 名人))
                :op2 (s22x14 / 八卦))
            :aspect habitual)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 言-02
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "马克"
            :op2 "·"
            :op3 "米勒")
        :ARG0-of (s23i3 / implicit-predicate
            :ARG1 (s23x5 / 新闻
                :part-of (s23x6 / 刊
                    :mod (s23x7 / 该))
                :quant (s23x8 / 数
                    :op1 100)
                :unit (s23x9 / 篇)
                :mod (s23x10 / 其中))))
    :ARG1 (s23x2 / 虚构-01
        :ARG1 (s23x3 / 新闻
            :mod (s23x4 / 这些)
            :refer-number plural)
        :aspect state
        :mod (s23p / percentage-entity
            :value 100))
    :aspect state)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24h / have-mod-91
        :ARG1 (s24x / 内容)
        :ARG2 (s24x2 / 荒诞不经)
        :aspect state)
    :ARG2 (s24x3 / 遵循-01
        :ARG0 (s24x4 / 内容
            :part-of (s24x5 / 新闻
                :part-of (s24n2 / newspaper
                    :name (s24n / name
                        :op1 "世界"
                        :op2 "新闻"
                        :op3 "周报"))))
        :ARG1 (s24x7 / 格式
            :manner-of (s24x8 / 报导-01
                :ARG1 (s24x9 / 新闻)
                :aspect process)
            :ARG0-of (s24x10 / 有-03
                :ARG0-of (s24x11 / 用语
                    :ARG0-of (s24x12 / 常见-01
                        :aspect state)
                    :topic (s24x13 / 新闻)
                    :example (s24a / and
                        :op1 (s24x14 / 日期
                            :temporal-of (s24x15 / 报导-01
                                :aspect process))
                        :op2 (s24x16 / 来源
                            :source-of (s24x17 / 新闻))
                        :op3 (s24x18 / 说法
                            :source (s24x19 / 专家))))
                :aspect state))
        :manner (s24x6 / 严格)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 告诉-01
    :ARG0 (s25x29 / 编辑
        :ARG3-of (s25h2 / have-org-role-91
            :ARG2 (s25x3 / 刊
                :mod (s25x4 / 该))))
    :ARG1 (s25h / have-reason-91
        :ARG1 (s25x5 / 必须-01
            :ARG0 (s25x6 / 新闻
                :ARG1-of (s25x7 / 写-01
                    :ARG0 s25i3
                    :aspect habitual))
            :ARG1 (s25x8 / 看-05
                :ARG0 (s25x18 / 有-04
                    :ARG1 (s25x19 / 事
                        :mod (s25x20 / 这么)
                        :unit (s25x28 / 回)
                        :quant 1)
                    :aspect state)
                :manner (s25x9 / 表面上)
                :aspect state)
            :aspect state)
        :ARG2 (s25x10 / 必须-01
            :ARG1 (s25x11 / 满足-01
                :ARG2 (s25a / and
                    :op1 (s25x13 / 者
                        :ARG0-of (s25x14 / 读-01
                            :manner (s25x15 / 认真)
                            :aspect habitual)
                        :mod (s25x27 / 一半))
                    :op2 (s25x16 / 者
                        :ARG0-of (s25x17 / 读-01
                            :aspect habitual)
                        :ARG0-of (s25x21 / 看-10
                            :ARG1 (s25x22 / 新闻
                                :mod (s25x25 / 这些)
                                :refer-number plural)
                            :ARG2 (s25x23 / 笑话)
                            :manner (s25x24 / 纯粹)
                            :aspect habitual)
                        :mod (s25x26 / 另一半)))
                :temporal (s25x12 / 同时)
                :aspect state)
            :aspect state)
        :aspect state)
    :ARG2 (s25i3 / individual-person
        :name (s25n / name
            :op1 "米勒"))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 回忆-01
        :ARG0 (s26x2 / 编辑
            :unit (s26x3 / 位)
            :quant 1)
        :ARG1 (s26x5 / 新闻
            :quant 1
            :unit (s26x6 / 个)
            :ARG1-of (s26i2 / identity-91
                :ARG2 (s26h / have-reason-91
                    :ARG1 (s26h2 / have-reason-91
                        :ARG1 (s26x22 / 追-01
                            :ARG0 (s26i3 / individual-person
                                :refer-person 3rd
                                :refer-number singular)
                            :ARG1 (s26x28 / 侏儒)
                            :aspect endeavor
                            :manner (s26x21 / 拿-03
                                :ARG0 s26i3
                                :ARG1 (s26x24 / 斧头)
                                :aspect performance
                                :quote s26x7)
                            :purpose (s26x23 / 跑-01
                                :ARG0 s26i3
                                :aspect endeavor
                                :quote s26x7)
                            :quote s26x7)
                        :ARG2 (s26x18 / 饿-01
                            :ARG0 s26i3
                            :ARG2-of (s26h3 / have-degree-91
                                :ARG3 (s26x19 / 太))
                            :reason (s26x20 / 节食-01
                                :ARG0 s26i3
                                :aspect state
                                :quote s26x7)
                            :aspect state
                            :quote s26x7))
                    :ARG2 (s26x8 / 看成-01
                        :ARG0 s26i3
                        :ARG1 s26x28
                        :ARG2 (s26x26 / 鸡)
                        :aspect state
                        :quote s26x7))))
        :manner (s26x4 / 曾
            :ARG1-of (s26x7 / 写-01
                :ARG0 s26x2
                :aspect performance))
        :temporal (s26x13 / 受访-01
            :ARG0 s26x2
            :aspect performance)
        :aspect performance)
    :op2 (s26b / but-91
        :ARG1 (s26x9 / 虚构-01
            :ARG1 s26x5
            :mod (s26x12 / 完全)
            :aspect performance)
        :ARG2 (s26x10 / 必须-01
            :ARG0 (s26x11 / 写成-01
                :ARG0 s26x2
                :ARG1 (s26x14 / 有-04
                    :ARG1 (s26x15 / 事
                        :mod (s26x16 / 那么)
                        :unit (s26x17 / 回))
                    :aspect state
                    :mod (s26x27 / 似乎))
                :aspect performance)
            :aspect state)))

# ::snt 27
# sentence level graph:
(s27x / 怀疑-01
    :ARG0 (s27n2 / newspaper
        :name (s27n / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG1 (s27x2 / 真实性
        :possessor (s27x3 / 报导-01
            :ARG0 s27n2
            :aspect habitual))
    :manner (s27x4 / 公开)
    :temporal (s27x5 / 以前
        :op1 (s27d / date-entity
            :year 2004))
    :temporal (s27x6 / 从)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28x / 开始-01
    :ARG0 (s28x2 / 刊
        :mod (s28x3 / 该))
    :ARG1 (s28x4 / 加注-00
        :ARG1 (s28x5 / 警语
            :ARG1-of (s28i2 / identity-91
                :ARG1-of (s28x6 / 抛开-01
                    :ARG0 (s28x7 / 者
                        :ARG0-of (s28x8 / 读-01))
                    :ARG1 (s28x9 / 信任-01
                        :ARG0 s28x7
                        :polarity -
                        :aspect process)
                    :temporal (s28x10 / 暂时)
                    :reason (s28x11 / 娱乐)
                    :aspect process
                    :mode imperative)))
        :aspect habitual)
    :temporal (s28x12 / 开始
        :op1 (s28d / date-entity
            :year 2004))
    :aspect activity)

# ::snt 29
# sentence level graph:
(s29h / have-reason-91
    :ARG1 (s29c / consecutive
        :op1 (s29x7 / 导致-01
            :ARG1 (s29a / and
                :op1 (s29x10 / 引用-01
                    :ARG0 (s29x12 / 媒体
                        :medium (s29x13 / 中文))
                    :ARG1 (s29x2 / 新闻)
                    :mod (s29x14 / 不明就里)
                    :aspect performance)
                :op2 (s29x11 / 报导-01
                    :ARG0 s29x12
                    :ARG1 s29x2
                    :mod s29x14
                    :aspect performance))
            :frequency (s29x9 / 有时)
            :aspect performance)
        :op2 (s29x8 / 成为-01
            :ARG0 (s29x17 / 报导-01
                :mod (s29x18 / 假)
                :topic (s29x19 / 飞碟
                    :possessor (s29x20 / 外星人))
                :mod (s29x21 / 特别))
            :ARG1 (s29x15 / 谣言
                :place (s29x16 / 网络))
            :aspect performance))
    :ARG2 (s29x3 / 有-04
        :ARG0 (s29x22 / 新闻
            :part (s29n / newspaper
                :name (s29n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1 (s29x4 / 事
            :unit (s29x5 / 回)
            :mod (s29x6 / 这么))
        :aspect state
        :manner (s29x / 看-05
            :ARG0 s29x22
            :aspect state)))

# ::snt 30
# sentence level graph:
(s30x / 著名-01
    :ARG0 (s30x2 / 新闻
        :ARG1-of (s30i2 / identity-91
            :ARG2 (s30x3 / 怀孕-01
                :ARG0 (s30x4 / 木乃伊)
                :aspect process)))
    :mod (s30x5 / 其中)
    :ARG2-of (s30h / have-degree-91
        :ARG3 (s30x6 / 最))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31x / 表示-01
    :ARG0 (s31x2 / 新闻
        :mod (s31x3 / 该))
    :ARG1 (s31c / consecutive
        :op1 (s31x4 / 响应-01
            :ARG0 (s31x6 / 木乃伊
                :unit (s31x7 / 个)
                :quant 1
                :ARG1-of (s31x8 / 出土-01
                    :aspect performance))
            :ARG1 (s31x9 / 呼唤-01
                :topic (s31x10 / 爱)
                :possessor (s31x11 / 人
                    :ARG0-of (s31x12 / 看守-01
                        :ARG1 (s31x13 / 博物馆)
                        :aspect habitual))
                :aspect performance
                :quote s31x)
            :aspect performance
            :quote s31x)
        :op2 (s31x5 / 怀-02
            :ARG0 s31x6
            :ARG1 (s31x15 / 孩子
                :possessor s31x11)
            :mod (s31x14 / 甚至)
            :aspect performance
            :quote s31x))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 历经-01
        :ARG0 (s32x4 / 新闻
            :mod (s32x5 / 此))
        :ARG1 (s32a2 / and
            :op1 (s32x6 / 报导-01
                :ARG0 (s32n / newspaper
                    :name (s32n2 / name
                        :op1 "《"
                        :op2 "文汇报"
                        :op3 "》")
                    :place (s32c / city
                        :name (s32n3 / name
                            :op1 "香港")))
                :aspect performance)
            :op2 (s32x7 / 报导-01
                :ARG0 (s32n6 / newspaper
                    :name (s32n4 / name
                        :op1 "新浪网")
                    :place (s32c2 / country
                        :name (s32n5 / name
                            :op1 "中国")))
                :aspect performance)
            :op3 (s32x8 / 转寄-00
                :ARG1 (s32x9 / 信件
                    :quant (s32x10 / 大量))
                :aspect performance))
        :aspect performance)
    :op2 (s32x2 / 流传-01
        :ARG0 s32x4
        :degree intensifier
        :aspect state)
    :op3 (s32x3 / 评为-01
        :ARG1 s32x4
        :ARG2 (s32t / thing
            :ARG1-of (s32i2 / include-91
                :ARG2 (s32x11 / 新闻
                    :mod (s32x12 / 假)
                    :quant 10
                    :temporal (s32d / date-entity
                        :year 2002)
                    :ARG1-of (s32h / have-degree-91
                        :ARG2 (s32x13 / 大)))))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 引用-01
    :ARG0 (s33n2 / newspaper
        :name (s33n / name
            :op1 "凤凰网"))
    :ARG1 (s33x2 / 新闻
        :mod (s33x3 / 该))
    :mod (s33x4 / 仍)
    :temporal (s33x5 / 直到
        :op1 (s33d / date-entity
            :year 2012))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 引用-01
        :ARG0 (s34n2 / newspaper
            :name (s34n3 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s34i2 / implicit-argument)
        :aspect performance)
    :op2 (s34x2 / 报导-01
        :ARG0 s34n2
        :ARG1 (s34x3 / 拍-01
            :ARG0 (s34g / government-organization
                :name (s34n / name
                    :op1 "NASA"))
            :ARG1 (s34x4 / 天国
                :place (s34x5 / 宇宙))
            :ARG2 (s34x6 / 照片
                :unit (s34x7 / 张)
                :quant 1)
            :temporal (s34d / date-entity
                :year 1993)
            :aspect performance
            :quote s34x2)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35x4 / 摄-00
        :ARG0 (s35g / government-organization
            :name (s35n2 / name
                :op1 "NASA"))
        :ARG2 (s35x7 / 照
            :unit (s35x8 / 张)
            :mod (s35x9 / 这)
            :topic (s35x10 / 城市
                :ARG0-of (s35x11 / 散发-01
                    :ARG1 (s35x13 / 光芒
                        :mod (s35x14 / 璀璨))
                    :aspect state
                    :place (s35x12 / 黑暗中))
                :mod (s35x24 / 天国)))
        :instrument (s35p / product
            :name (s35n / name
                :op1 "哈伯"
                :op2 "望远镜"))
        :temporal (s35x5 / 前
            :op1 (s35t / temporal-quantity
                :quant 16
                :unit (s35x6 / 年)))
        :aspect performance
        :mod (s35x15 / 据传))
    :op2 (s35x / 引起-01
        :ARG0 (s35x3 / 照)
        :ARG1 (s35x16 / 兴趣
            :possessor (s35i3 / individual-person
                :name (s35n3 / name
                    :op1 "柯林顿")
                :ARG1-of (s35h / have-org-role-91
                    :ARG2 (s35c / country
                        :name (s35n4 / name
                            :op1 "美国"))
                    :ARG3 (s35x17 / 总统
                        :mod (s35x18 / 前)))))
        :aspect performance)
    :op3 (s35x2 / 请求-01
        :ARG0 (s35i4 / individual-person
            :name (s35n5 / name
                :op1 "若望"
                :op2 "·"
                :op3 "保禄"
                :op4 "二世")
            :ARG1-of (s35h2 / have-org-role-91
                :ARG3 (s35x19 / 教宗))
            :ARG0-of (s35x20 / 故-01
                :aspect state))
        :ARG2 (s35x21 / 看-02
            :ARG0 s35i4
            :ARG1 s35x3
            :aspect process)
        :mod (s35x22 / 还)
        :temporal (s35x23 / 曾)
        :aspect performance))

# ::snt 36
# sentence level graph:
(s36a2 / and
    :op1 (s36x / 引用-01
        :ARG0 (s36n6 / newspaper
            :name (s36n7 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s36i4 / implicit-argument)
        :aspect performance)
    :ARG1 (s36x2 / 报导-01
        :ARG0 s36n6
        :ARG1 (s36a / and
            :op1 (s36x14 / 公布-01
                :ARG0 (s36i2 / individual-person
                    :name (s36n5 / name
                        :op1 "克芬德"
                        :op2 "·"
                        :op3 "路丁"
                        :op4 "博士")
                    :ARG1-of (s36i3 / identity-91
                        :ARG2 (s36x17 / 天文学家
                            :place (s36c2 / country
                                :name (s36n4 / name
                                    :op1 "美国"))
                            :quant 1
                            :unit (s36x18 / 位))))
                :ARG1 (s36t / thing
                    :ARG1-of (s36x15 / 发现-01
                        :ARG0 s36i2
                        :aspect performance)
                    :ARG0-of (s36x16 / 惊人-01
                        :aspect state))
                :temporal (s36d2 / date-entity
                    :year 1995)
                :aspect performance
                :quote s36x2)
            :op2 (s36x3 / 声称-01
                :ARG0 s36i2
                :ARG1 (s36x4 / 看到-01
                    :ARG0 s36i2
                    :ARG1 (s36x7 / 飞行-01
                        :ARG0 (s36x10 / 轰炸机
                            :place (s36c / country
                                :name (s36n3 / name
                                    :op1 "美国"))
                            :quant 4
                            :unit (s36x11 / 架)
                            :ARG0-of (s36x12 / 失踪-01
                                :temporal (s36d / date-entity
                                    :era (s36x13 / 二战))
                                :aspect state
                                :quote s36x2))
                        :place (s36x8 / 空域
                            :part-of (s36p2 / planet
                                :name (s36n2 / name
                                    :op1 "火星")))
                        :manner (s36x9 / 编队)
                        :aspect activity
                        :quote s36x2)
                    :manner (s36x5 / 意外)
                    :temporal (s36x6 / 观察-01
                        :ARG0 (s36s / s36i2)
                        :ARG1 (s36p / planet
                            :name (s36n / name
                                :op1 "火星")))
                    :aspect performance
                    :quote s36x2)
                :quote s36x2
                :aspect performance))
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37a2 / and
        :op1 (s37x / 引用-01
            :ARG0 (s37n2 / newspaper
                :name (s37n4 / name
                    :op1 "《"
                    :op2 "大纪元"
                    :op3 "时报"
                    :op4 "》"))
            :aspect performance)
        :op2 (s37x3 / 报导-01
            :ARG0 s37n2
            :aspect performance))
    :op2 (s37x2 / 刊载-01
        :ARG0 (s37n / newspaper)
        :ARG1 (s37x6 / 照片
            :ARG0-of (s37x7 / 酷似-01
                :ARG1 (s37x8 / 脸庞
                    :mod (s37x9 / 狰狞)
                    :part-of (s37x10 / 撒旦魔))
                :aspect state)
            :topic (s37x11 / 上空
                :part-of (s37c / city
                    :name (s37n3 / name
                        :op1 "巴格达")))
            :quant 1
            :unit (s37x12 / 张))
        :manner (s37x4 / 篇幅
            :mod (s37x5 / 大))
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38i2 / identity-91
    :ARG1 (s38x / 标题
        :mod (s38x2 / 大)
        :part-of (s38x3 / 文
            :mod (s38x4 / 该)))
    :ARG2 (s38x5 / 出现-01
        :ARG0 (s38c / country
            :name (s38n / name
                :op1 "伊拉克"))
        :ARG1 (s38x6 / 脸庞
            :part (s38x7 / 撒旦魔))
        :aspect state)
    :aspect state)

# ::snt 39
# sentence level graph:
(s39x / 刊登-01
    :ARG1 (s39x7 / 右下角
        :part (s39x8 / 文
            :mod (s39x9 / 该)))
    :ARG2 (s39x2 / 照片
        :topic (s39i2 / individual-person
            :name (s39n / name
                :op1 "萨达姆")
            :ARG1-of (s39h / have-org-role-91
                :ARG2 (s39c / country
                    :name (s39n2 / name
                        :op1 "伊拉克"))
                :ARG3 (s39x3 / 总统
                    :mod (s39x4 / 前)))))
    :manner (s39x5 / 特意)
    :temporal (s39x6 / 同时)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40x / 引用-01
    :ARG0 (s40n / newspaper
        :name (s40n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s40x2 / 报导-01
        :ARG1 (s40a / and
            :op1 (s40x37 / 拍到-01
                :ARG0 (s40g / government-organization
                    :name (s40n5 / name
                        :op1 "NASA"))
                :ARG1 (s40x38 / 卫星云图
                    :topic (s40p2 / planet
                        :name (s40n4 / name
                            :op1 "地球"))
                    :quant 1
                    :unit (s40x39 / 张))
                :aspect performance
                :quote s40x2)
            :op2 (s40x31 / 现-01
                :ARG0 (s40x36 / 上面)
                :ARG1 (s40x33 / 脸孔
                    :part (s40x34 / 撒旦)
                    :mod (s40x35 / 邪恶))
                :manner (s40x32 / 惊)
                :aspect state
                :quote s40x2)
            :op3 (s40x25 / 覆盖-01
                :ARG0 (s40x28 / 脸
                    :mod (s40x29 / 这)
                    :unit (s40x30 / 张))
                :ARG1 (s40p / planet
                    :name (s40n3 / name
                        :op1 "地球")
                    :quant 0.5
                    :unit (s40x27 / 颗))
                :mod (s40x26 / 整整)
                :aspect state
                :quote s40x2)
            :op4 (s40x20 / 吓坏-01
                :ARG0 (s40x23 / 表情
                    :mod (s40x24 / 龇牙裂嘴))
                :ARG1 (s40x21 / 人
                    :quant (s40x22 / 许多))
                :aspect state
                :quote s40x2)
            :op5 (s40b / but-91
                :ARG1 (s40x7 / 认为-02
                    :ARG0 (s40a2 / and
                        :op1 (s40x18 / 专家
                            :quant (s40x19 / 许多))
                        :op2 (s40x15 / 员
                            :ARG0-of (s40x16 / 观测-01
                                :aspect process
                                :manner (s40x17 / 独立))
                            :quant s40x27))
                    :ARG1 s40x7
                    :ARG2 (s40x9 / 预兆
                        :mod (s40x10 / 强大)
                        :topic (s40x11 / 来临-01
                            :ARG0 (s40x13 / 末日
                                :mod (s40x14 / 世界))
                            :temporal (s40x12 / 即将)
                            :aspect process
                            :quote s40x27))
                    :manner (s40x8 / 一致-01)
                    :aspect state
                    :quote s40x2)
                :ARG2 (s40x3 / 坚称-01
                    :ARG0 (s40s3 / s40g)
                    :ARG1 (s40x4 / 纯属-01
                        :ARG1 (s40x6 / 一切)
                        :ARG2 (s40x5 / 巧合)
                        :aspect state
                        :quote s40x27)
                    :aspect state
                    :quote (s40s / s40x27))))
        :aspect performance)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41b / but-91
    :ARG1 (s41x / 要求-03
        :ARG0 (s41i2 / individual-person
            :name (s41n / name
                :op1 "柯林顿")
            :ARG1-of (s41h / have-org-role-91
                :ARG2 (s41c / country
                    :name (s41n2 / name
                        :op1 "美国"))
                :ARG3 (s41x3 / 总统
                    :mod (s41x4 / 前))))
        :ARG1 (s41c2 / consecutive
            :op1 (s41x5 / 复制-01
                :ARG1 (s41x7 / 照片)
                :aspect performance
                :quote s41i6)
            :op2 (s41x6 / 给-01
                :ARG1 s41x7
                :ARG2 (s41x8 / 人物
                    :mod (s41x9 / 宗教)
                    :ARG0-of (s41x10 / 具-01
                        :ARG1 (s41x11 / 影响力)
                        :aspect state)
                    :example (s41a / and
                        :op1 (s41i3 / individual-person
                            :name (s41n3 / name
                                :op1 "葛培理"
                                :op2 "牧师"))
                        :op2 (s41i4 / individual-person
                            :name (s41n4 / name
                                :op1 "教宗"
                                :op2 "若望"
                                :op3 "保禄"
                                :op4 "二世"))
                        :op3 (s41x12 / 等)))
                :aspect performance
                :quote s41i6))
        :aspect performance
        :quote (s41i6 / implicit-predicate))
    :ARG2 (s41x2 / 认为-01
        :ARG0 (s41x13 / 当局)
        :ARG1 (s41x14 / 具-01
            :ARG0 s41x7
            :ARG1 (s41x15 / 意义
                :mod (s41x16 / 任何))
            :aspect state
            :polarity -)
        :aspect state
        :quote s41i6))

# ::snt 42
# sentence level graph:
(s42x / 引用-01
    :ARG0 (s42a / and
        :op1 (s42n / newspaper
            :name (s42n2 / name
                :op1 "人民报"))
        :op2 (s42n3 / newspaper
            :name (s42n4 / name
                :op1 "大纪元"
                :op2 "时报"))
        :op3 (s42n5 / newspaper
            :name (s42n6 / name
                :op1 "新唐人"
                :op2 "电视")))
    :ARG1 (s42x2 / 报导-01
        :ARG1 (s42h / have-reason-91
            :ARG1 (s42x3 / 引起-01
                :ARG1 (s42x4 / 轩然大波)
                :aspect performance)
            :ARG2 (s42a2 / and
                :op1 (s42x5 / 发现-01
                    :ARG1 (s42x8 / 芯片
                        :ARG1-of (s42x9 / 植入-00
                            :ARG0 (s42x10 / 外星人)
                            :aspect performance))
                    :place (s42x11 / 上
                        :op1 (s42x12 / 头骨
                            :part (s42i2 / individual-person
                                :name (s42n7 / name
                                    :op1 "拿破仑"))))
                    :aspect performance)
                :op2 (s42x6 / 达-01
                    :ARG0 (s42p / person
                        :temporal (s42x15 / 现代))
                    :ARG1 (s42x13 / 技术
                        :manner-of (s42x14 / 制造-01
                            :ARG1 s42x8
                            :aspect performance))
                    :polarity -
                    :aspect state)
                :op3 (s42x7 / 制造-01
                    :ARG0 (s42x17 / 外星人
                        :mod (s42x16 / 只有))
                    :aspect performance)))
        :aspect performance)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43x / 称-02
    :ARG0 (s43i2 / individual-person
        :name (s43n / name
            :op1 "弗拉季米尔"
            :op2 "．"
            :op3 "阿扎扎")
        :ARG1-of (s43h / have-org-role-91
            :ARG2 (s43a / academic-organization
                :name (s43n2 / name
                    :op1 "俄罗斯"
                    :op2 "应用"
                    :op3 "飞碟学"
                    :op4 "学会"))
            :ARG3 (s43x17 / 会长))
        :ARG1-of (s43h2 / have-org-role-91
            :ARG2 (s43a2 / academic-organization
                :name (s43n3 / name
                    :op1 "俄罗斯"
                    :op2 "科学院"))
            :ARG3 (s43x3 / 院士)))
    :ARG1 (s43c / consecutive
        :op1 (s43x4 / 检查-01
            :ARG0 (s43x5 / 科学家
                :place (s43c2 / country
                    :name (s43n4 / name
                        :op1 "法国")))
            :ARG1 (s43x7 / 遗骸
                :part-of (s43i3 / individual-person
                    :name (s43n5 / name
                        :op1 "拿破仑")))
            :temporal (s43x6 / 曾)
            :manner (s43x8 / 秘密)
            :aspect performance
            :quote s43x)
        :op2 (s43x9 / 发现-01
            :ARG0 s43x5
            :ARG1 (s43x10 / 芯片
                :mod (s43x11 / 神秘)
                :ARG1-of (s43x12 / 解释-01
                    :aspect process
                    :quote s43x
                    :manner (s43x16 / 无法))
                :quant 1
                :unit (s43x13 / 枚)
                :place (s43x14 / 中
                    :op1 (s43x15 / 头骨
                        :part-of (s43i4 / individual-person
                            :name (s43n6 / name
                                :op1 "拿破仑")))))
            :aspect performance
            :quote s43x))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 引用-01
    :ARG0 (s44n / newspaper
        :name (s44n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s44x2 / 报导-01
        :ARG1 (s44x3 / 公布-01
            :ARG0 (s44x17 / 科学家
                :place (s44c2 / country-region
                    :name (s44n6 / name
                        :op1 "前"
                        :op2 "苏联")))
            :ARG1 (s44x4 / 消息
                :ARG1-of (s44i3 / identity-91
                    :ARG2 (s44x5 / 停放-01
                        :ARG1 (s44x11 / 轰炸机
                            :place (s44c / country
                                :name (s44n5 / name
                                    :op1 "美国"))
                            :temporal (s44d2 / date-entity
                                :era (s44x12 / 二战时期))
                            :unit (s44x13 / 架)
                            :quant 1
                            :mod (s44x14 / 重型))
                        :ARG2 (s44x6 / 中
                            :op1 (s44x7 / 口
                                :part (s44x8 / 火山
                                    :place (s44x9 / 一面
                                        :part (s44p / planet
                                            :name (s44n4 / name
                                                :op1 "月球")
                                            :ARG0-of (s44x10 / 背-01
                                                :ARG1 (s44p2 / planet
                                                    :name (s44n3 / name
                                                        :op1 "地球"))
                                                :quote s44x2
                                                :aspect state))))))
                        :quote s44x2
                        :aspect state))
                :unit (s44x15 / 条)
                :quant 1
                :ARG0-of (s44x16 / 惊人
                    :degree intensifier))
            :quote s44x2
            :aspect performance
            :temporal (s44d / date-entity
                :year 1987))
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45x / 得知-01
    :ARG0 (s45x2 / 科学家
        :place (s45c / country-region
            :name (s45n / name
                :op1 "前"
                :op2 "苏联")))
    :ARG1 (s45x3 / 消息
        :mod (s45x4 / 这个))
    :ARG2 (s45x5 / 照片
        :quant 1
        :unit (s45x6 / 组)
        :ARG1-of (s45x7 / 发回-01
            :ARG3 (s45x8 / 卫星
                :ARG0-of (s45x9 / 人造-01
                    :aspect state))
            :aspect performance
            :quote s45i2))
    :aspect performance
    :quote (s45i2 / implicit-predicate))

# ::snt 46
# sentence level graph:
(s46x / 显示-01
    :ARG0 (s46x2 / 照片)
    :ARG1 (s46a / and
        :op1 (s46e / exist-91
            :ARG0 (s46a2 / and
                :op1 (s46x3 / 上
                    :op1 (s46x5 / 机身
                        :part-of (s46x6 / 飞机
                            :mod (s46x7 / 这)
                            :unit (s46x8 / 架))))
                :op2 (s46x4 / 上
                    :op1 (s46x9 / 机翼
                        :part-of s46x6)))
            :ARG1 (s46x17 / 标志
                :topic (s46a3 / armed-organization
                    :name (s46n / name
                        :op1 "美国"
                        :op2 "空军")))
            :aspect state
            :quote s46i2)
        :op2 (s46b / but-91
            :ARG1 (s46x14 / 完好-01
                :ARG0 (s46x15 / 机体)
                :mod (s46x16 / 依然)
                :aspect state
                :quote s46i2)
            :ARG2 (s46x10 / 破坏-01
                :ARG0 (s46x11 / 陨石)
                :ARG1 (s46x12 / 地方
                    :quant (s46x13 / 有些)
                    :part-of s46x6)
                :aspect performance
                :quote s46i2)))
    :aspect state
    :quote (s46i2 / implicit-predicate))

# ::snt 47
# sentence level graph:
(s47b / but-91
    :ARG1 (s47x / 消失-01
        :ARG0 (s47x2 / 飞机
            :mod (s47x3 / 这)
            :unit (s47x4 / 机))
        :place (s47x5 / 山
            :place (s47p / planet
                :name (s47n / name
                    :op1 "月球")))
        :manner (s47x6 / 神秘)
        :mod (s47x7 / 竟然)
        :cause-of (s47x8 / 大惑不解-01
            :ARG0 (s47x9 / 科学家
                :refer-number plural)
            :aspect state
            :quote s47i2)
        :temporal (s47d / date-entity
            :year 1988
            :month 7)
        :aspect performance
        :quote (s47i2 / implicit-predicate)))

# ::snt 48
# sentence level graph:
(s48x / 引用-01
    :ARG0 (s48n / newspaper
        :name (s48n2 / name
            :op1 "环球网"))
    :ARG1 (s48x2 / 报导-01
        :ARG1 (s48h / have-reason-91
            :ARG1 (s48x14 / 诅咒-01
                :ARG0 (s48x15 / 人
                    :mod (s48e2 / ethnic-group
                        :name (s48n7 / name
                            :op1 "犹太")))
                :ARG1 s48i3
                :quote s48x2
                :aspect performance)
            :ARG2 (s48x3 / 拒绝-01
                :ARG0 (s48i3 / individual-person
                    :name (s48n6 / name
                        :op1 "约瑟夫"
                        :op2 "·"
                        :op3 "肯尼迪"))
                :ARG1 (s48x7 / 派发-01
                    :ARG1 (s48x13 / 签证)
                    :ARG2 (s48x8 / 人
                        :unit (s48x9 / 名)
                        :quant 500
                        :ARG1-of (s48x10 / 送进-01
                            :ARG1 (s48x11 / 集中营
                                :mod (s48p / political-party
                                    :name (s48n4 / name
                                        :op1 "纳粹"))
                                :mod (s48x12 / 死亡))
                            :quote s48x2
                            :aspect performance)
                        :mod (s48e / ethnic-group
                            :name (s48n5 / name
                                :op1 "犹太")))
                    :quote s48x2
                    :aspect process)
                :quote s48x2
                :aspect performance
                :temporal (s48x4 / 任-01
                    :ARG0 (s48s / s48i3)
                    :ARG1 (s48x5 / 大使
                        :ARG0-of (s48x6 / 驻-01
                            :ARG1 (s48c / country
                                :name (s48n3 / name
                                    :op1 "英国"))))
                    :quote s48x2
                    :aspect performance
                    :temporal (s48d / date-entity
                        :decade 30
                        :century 20))))
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49x / 引用-01
    :ARG0 (s49a / and
        :op1 (s49n / newspaper
            :name (s49n2 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :op2 (s49n3 / newspaper
            :name (s49n4 / name
                :op1 "《"
                :op2 "自由"
                :op3 "时报"
                :op4 "》")))
    :ARG1 (s49x2 / 报导-01
        :ARG1 (s49a2 / and
            :op1 (s49x20 / 据-02
                :ARG1 (s49x21 / 报导-01
                    :ARG0 (s49n9 / newspaper
                        :name (s49n10 / name
                            :op1 "美国"
                            :op2 "世界"
                            :op3 "新闻"
                            :op4 "周报")))
                :aspect state)
            :op2 (s49x3 / 传-01
                :ARG1 (s49x4 / 下令-01
                    :ARG0 (s49i3 / individual-person
                        :name (s49n8 / name
                            :op1 "宾拉登")
                        :ARG1-of (s49i4 / identity-91
                            :ARG2 (s49x18 / 首脑
                                :mod (s49x19 / 恐怖-01))))
                    :ARG1 (s49x5 / 美女
                        :ARG0-of (s49x6 / 勾引-01
                            :ARG1 (s49x15 / 大兵
                                :place (s49c / country
                                    :name (s49n6 / name
                                        :op1 "美国")))
                            :quote s49x2
                            :aspect process
                            :purpose (s49x7 / 传播-01
                                :ARG1 (s49x10 / 绝症
                                    :mod (s49x11 / 世纪))
                                :ARG2 (s49s / s49x13)
                                :quote s49x2
                                :aspect process
                                :purpose (s49x8 / 削弱-01
                                    :ARG1 (s49x9 / 战力
                                        :possessor (s49a3 / armed-organization
                                            :name (s49n5 / name
                                                :op1 "美军")))
                                    :quote s49x2
                                    :aspect process))
                            :mod (s49x12 / 专门)
                            :place (s49x13 / 酒吧)
                            :place (s49x14 / 夜总会))
                        :unit (s49x16 / 名)
                        :quant 8000
                        :ARG0-of (s49x17 / 染-02
                            :ARG1 (s49d / disease
                                :name (s49n7 / name
                                    :op1 "艾滋"))
                            :quote s49x2
                            :aspect process))
                    :quote s49x2
                    :aspect performance)
                :quote s49x2
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 引用-01
        :ARG0 (s50n / newspaper
            :name (s50n2 / name
                :op1 "《"
                :op2 "时代"
                :op3 "商报"
                :op4 "》"))
        :ARG1 (s50x4 / 报导-01
            :ARG1 (s50h / have-reason-91
                :ARG1 (s50x5 / 卖-01
                    :ARG0 (s50i3 / individual-person
                        :name (s50n6 / name
                            :op1 "布什")
                        :ARG1-of (s50h2 / have-org-role-91
                            :ARG2 (s50c2 / country
                                :name (s50n5 / name
                                    :op1 "美国"))
                            :ARG3 (s50x7 / 总统)))
                    :ARG1 (s50s / state
                        :name (s50n4 / name
                            :op1 "夏威夷"))
                    :ARG2 (s50c / country
                        :name (s50n3 / name
                            :op1 "日本"))
                    :quote s50x4
                    :aspect process
                    :purpose (s50x6 / 还债-01
                        :quote s50x4
                        :aspect process))
                :ARG2 (s50x15 / 庞大-01
                    :ARG0 (s50x16 / 数字
                        :topic (s50x17 / 国债
                            :possessor (s50c3 / country
                                :name (s50n7 / name
                                    :op1 "美国"))))))
            :aspect performance)
        :aspect performance)
    :op2 (s50x2 / 置-01
        :ARG1 (s50x8 / 新闻)
        :ARG2 (s50x9 / 头版
            :part s50n)
        :aspect state)
    :op3 (s50x3 / 跟进-02
        :ARG0 (s50x12 / 媒体
            :medium (s50x13 / 网络)
            :quant (s50x14 / 许多))
        :ARG1 (s50x10 / 报导-01
            :aspect performance)
        :mod (s50x11 / 也)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 引用-01
    :ARG0 (s51a / and
        :op1 (s51n / newspaper
            :name (s51n2 / name
                :op1 "新华网"))
        :op2 (s51n3 / newspaper
            :name (s51n4 / name
                :op1 "《"
                :op2 "东森"
                :op3 "新闻"
                :op4 "报"
                :op5 "》"))
        :op3 (s51n5 / newspaper
            :name (s51n6 / name
                :op1 "中央"
                :op2 "电视台"
                :op3 "网站"))
        :op4 (s51x2 / 等))
    :ARG1 (s51x3 / 报导-01
        :ARG0-of (s51x4 / 形容-01
            :ARG1 (s51h / have-reason-91
                :ARG1 (s51x5 / 开除-01
                    :ARG0 (s51x9 / 官员
                        :mod (s51x10 / 安全)
                        :place (s51b / building
                            :name (s51n7 / name
                                :op1 "白宫")
                            :place (s51c / country
                                :name (s51n8 / name
                                    :op1 "美国"))))
                    :ARG1 (s51x6 / 实习生
                        :mod (s51x7 / 女)
                        :mod (s51x8 / 年轻)
                        :quant 1)
                    :aspect performance
                    :quote s51x3)
                :ARG2 (s51a2 / and
                    :op1 (s51x11 / 进入-01
                        :ARG0 s51x6
                        :ARG1 s51b
                        :purpose (s51x12 / 引诱-01
                            :ARG0 s51x6
                            :ARG1 (s51i3 / individual-person
                                :name (s51n9 / name
                                    :op1 "布什总统"))
                            :aspect process
                            :quote s51x3)
                        :aspect performance
                        :quote s51x3)
                    :op2 (s51i2 / identity-91
                        :ARG1 (s51x13 / 者
                            :ARG0-of (s51x14 / 操作-01
                                :place (s51x15 / 幕后)
                                :aspect performance))
                        :ARG2 (s51p / political-party
                            :name (s51n10 / name
                                :op1 "美国"
                                :op2 "民主党"))
                        :aspect state
                        :quote s51x3)))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x3)
        (s1x3 :overlap s1x4)
        (s1x7 :contained s1x3)
        (s1x3 :overlap s1x8)
        (document-creation-time :before s2x)
        (s2x :overlap s2x8)
        (s2x8 :overlap s2x13)
        (document-creation-time :before s3x)
        (s3x :overlap s3x6)
        (document-creation-time :depends-on s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x6)
        (document-creation-time :depends-on s5x)
        (s5x :overlap s5x5)
        (document-creation-time :before s6d)
        (s6d :overlap s6x)
        (document-creation-time :before s7x13)
        (s7x13 :overlap s7x23)
        (s7x13 :overlap s7x17)
        (s7x17 :overlap s7x20)
        (s7x13 :overlap s7x8)
        (s7x8 :before s7x12)
        (s7x13 :before s7x)
        (s7x13 :overlap s8x)
        (s8x :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :overlap s9x)
        (s9x :overlap s9x3)
        (document-creation-time :before s10d)
        (s10d :overlap s10x)
        (s10x :overlap s10x3)
        (document-creation-time :before s11d)
        (s11d :overlap s11x)
        (s11x :overlap s11x8)
        (s11x :overlap s11x2)
        (s11x2 :overlap s11x3)
        (document-creation-time :before s12x)
        (s12x :overlap s12x4)
        (s12x4 :overlap s12x6)
        (s12x4 :overlap s12x10)
        (document-creation-time :before s13x2)
        (s13x2 :overlap s13x)
        (s13x :overlap s13x6)
        (document-creation-time :before s14x)
        (s14x :overlap s14x6)
        (document-creation-time :before s15x)
        (s15x :overlap s15x3)
        (s15x3 :after s15x2)
        (document-creation-time :before s16x)
        (s16x :overlap s16x6)
        (s16x6 :overlap s16x8)
        (s16x :overlap s16x2)
        (s16x2 :overlap s16x11)
        (s16x11 :overlap s16x12)
        (s16x2 :overlap s16x3)
        (s16x3 :before s16x14)
        (s16x14 :overlap s16x15)
        (document-creation-time :before s17x)
        (s17x :overlap s17x2)
        (s17x2 :overlap s17x7)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x11)
        (s17x7 :overlap s17x9)
        (document-creation-time :before s18x)
        (s18x :overlap s18x3)
        (s18x :overlap s18x5)
        (document-creation-time :before s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s20x)
        (s20x :overlap s20x3)
        (s20x :after s21x)
        (s21x :overlap s21x5)
        (s21x :overlap s21x2)
        (s21x2 :before s21x6)
        (s21x6 :overlap s21x10)
        (document-creation-time :before s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x5)
        (s22x :overlap s22x11)
        (s22x11 :overlap s22x12)
        (document-creation-time :before s23x)
        (s23x :overlap s23x2)
        (document-creation-time :before s24x3)
        (s24x3 :overlap s24x10)
        (s24x10 :overlap s24x12)
        (document-creation-time :before s25x)
        (s25x :overlap s25x5)
        (s25x5 :overlap s25x7)
        (s25x5 :overlap s25x8)
        (s25x8 :overlap s25x18)
        (s25x5 :overlap s25x10)
        (s25x10 :overlap s25x11)
        (s25x11 :overlap s25x14)
        (s25x11 :overlap s25x17)
        (s25x11 :overlap s25x21)
        (document-creation-time :before s26x)
        (s26x :before s26x7)
        (s26x :overlap s26x13)
        (s26x7 :overlap s26x22)
        (s26x22 :overlap s26x21)
        (s26x21 :overlap s26x23)
        (s26x23 :overlap s26x18)
        (s26x18 :overlap s26x20)
        (s26x18 :overlap s26x8)
        (s26x7 :overlap s26x9)
        (s26x9 :overlap s26x10)
        (s26x10 :overlap s26x11)
        (s26x11 :overlap s26x14)
        (document-creation-time :before s27d)
        (s27d :before s27x)
        (s27x :overlap s27x3)
        (document-creation-time :before s28d)
        (s27d :overlap s28x)
        (s28x :overlap s28x4)
        (s27x4 :overlap s28x6)
        (s27x6 :overlap s28x9)
        (document-creation-time :before s29x)
        (s29x :overlap s29x2)
        (s29x2 :overlap s29x3)
        (s29x :overlap s29x7)
        (s29x7 :overlap s29x10)
        (s29x10 :overlap s29x11)
        (s29x10 :overlap s29x8)
        (document-creation-time :before s30x)
        (s30x :overlap s30x3)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4)
        (s31x4 :before s31x8)
        (s31x4 :overlap s31x9)
        (s31x12 :contained s31x9)
        (s31x4 :after s31x5)
        (document-creation-time :before s32x)
        (s32x :before s32x6)
        (s32x :before s32x7)
        (s32x :before s32x8)
        (s32x :overlap s32x2)
        (s32x :overlap s32x3)
        (document-creation-time :before s33d)
        (s33d :overlap s33x)
        (document-creation-time :before s34x)
        (s34x :before s34x2)
        (s34x2 :before s34x3)
        (document-creation-time :before s34d)
        (s34d :overlap s34x3)
        (s35x3 :overlap s35x9)
        (s35x9 :overlap s35x4)
        (s35x4 :after s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s35x20)
        (s35x2 :overlap s35x21)
        (document-creation-time :before s36x)
        (s36x :before s36x2)
        (s36x2 :overlap s36x3)
        (s36x3 :before s36x17)
        (s36x17 :overlap s36x18)
        (s36x3 :overlap s36x4)
        (s36x4 :before s36x7)
        (s36x7 :before s36x11)
        (s36x7 :overlap s36x16)
        (document-creation-time :before s37x)
        (s37x :before s37x3)
        (s37x3 :overlap s37x2)
        (s37x2 :overlap s37x7)
        (s37x2 :before s38x5)
        (s37x2 :overlap s39x)
        (document-creation-time :before s40x)
        (s40x :before s40x2)
        (s40x2 :before s40x37)
        (s40x37 :overlap s40x31)
        (s40x31 :overlap s40x25)
        (s40x25 :overlap s40x20)
        (s40x37 :after s40x7)
        (s40x7 :after s40x11)
        (s40x7 :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x3 :overlap s41x)
        (s41x :overlap s41x5)
        (s41x5 :after s41x6)
        (s41x6 :overlap s40x10)
        (s41x :overlap s40x2)
        (document-creation-time :before s42x)
        (s42x :before s42x2)
        (document-creation-time :before s43x)
        (s43x :before s43x4)
        (s43x4 :contained s43x9)
        (s43x9 :overlap s43x12)
        (document-creation-time :before s44x)
        (s44x :before s44x2)
        (document-creation-time :before s44d)
        (s44d :overlap s44x3)
        (s44x3 :overlap s44x5)
        (s44x5 :overlap s44x10)
        (document-creation-time :before s45x)
        (s45x :overlap s45x7)
        (document-creation-time :before s46x)
        (s46x :overlap s46e)
        (s46x :overlap s46x14)
        (s46x14 :before s46x10)
        (document-creation-time :before s47d)
        (s47d :before s47x)
        (s47x :after s47x8)
        (document-creation-time :after s48x)
        (s48x :before s48x2)
        (s48x2 :before s48x14)
        (s48x14 :before s48x3)
        (s48x3 :overlap s48x7)
        (s48x7 :before s48x10)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x6)
        (document-creation-time :after s49x)
        (s49x2 :before s49x2)
        (s49x2 :overlap s49x20)
        (s49x20 :overlap s49x21)
        (s49x21 :overlap s49x3)
        (s49x3 :before s49x4)
        (s49x4 :overlap s49x6)
        (s49x6 :after s49x7)
        (s49x7 :after s49x8)
        (s49x7 :overlap s49x17)
        (document-creation-time :before s50x)
        (s50x :before s50x4)
        (s50x4 :overlap s50x5)
        (s50x5 :overlap s50x6)
        (s50x :after s50x3)
        (s50x3 :overlap s50x10)
        (document-creation-time :before s51x)
        (s51x :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :before s51x5)
        (s51x5 :before s51x11)
        (s51x11 :overlap s51x12)
        (s51x12 :before s51x14))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :partial-affirmative s2x13)
        (author :full-negative s2x8)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x2)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x23)
        (author :full-negative s7x20)
        (author :full-affirmative s7x17)
        (author :full-affirmative s7x13)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7h2)
        (author :full-affirmative s7x)
        (author :full-affirmative s7h)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12h)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12h)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x6)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x10)
        (author :full-affirmative s12n)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x16)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :neutral-affirmative s14x)
        (root :modal author)
        (s15a :full-affirmative s15x3)
        (s15a :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15a)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x)
        (author :full-affirmative s16x11)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x2)
        (author :full-affirmative s16x15)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x14)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x3)
        (root :modal author)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x9)
        (author :neutral-affirmative s17x7)
        (author :full-affirmative s17i2)
        (author :full-affirmative s17x2)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x5)
        (author :full-affirmative s18x)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20i2)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x12)
        (author :full-affirmative s22x11)
        (root :modal author)
        (author :full-affirmative s23x2)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24x12)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x3)
        (root :modal author)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x18)
        (author :full-affirmative s25x8)
        (author :full-affirmative s25x5)
        (author :full-affirmative s25x14)
        (author :full-affirmative s25x17)
        (author :full-affirmative s25x21)
        (author :full-affirmative s25x11)
        (author :full-affirmative s25x10)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x18)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x8)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x10)
        (s25x10 :unspecified s25x11)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (root :modal author)
        (s26x2 :full-affirmative s26x21)
        (s26x2 :full-affirmative s26x22)
        (s26x2 :full-affirmative s26x23)
        (s26x2 :full-affirmative s26x20)
        (author :full-affirmative s26x18)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x13)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x9)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x2)
        (author :partial-affirmative s26x14)
        (author :partial-affirmative s26x2)
        (author :full-affirmative s26x10)
        (author :full-affirmative s26x2)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-negative s28x9)
        (author :partial-affirmative s28x6)
        (author :full-affirmative s28x4)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :partial-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x10)
        (author :full-affirmative s29x11)
        (author :full-affirmative s29x7)
        (author :full-affirmative s29x8)
        (root :modal author)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31x8)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x12)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x9)
        (author :full-affirmative s31x4)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x7)
        (author :full-affirmative s32x8)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x3)
        (root :modal author)
        (author :full-affirmative s33x)
        (root :modal author)
        (s34n :full-affirmative s34x3)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34n)
        (author :full-affirmative s34x)
        (author :full-affirmative s34n)
        (root :modal author)
        (author :full-affirmative s35x9)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x20)
        (author :partial-affirmative s35x21)
        (author :full-affirmative s35x2)
        (root :modal author)
        (s36n :partial-affirmative s36x3)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36n)
        (author :partial-affirmative s36x8)
        (author :partial-affirmative s36n)
        (author :partial-affirmative s36x7)
        (author :partial-affirmative s36n)
        (s36n :partial-affirmative s36x4)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x17)
        (author :full-affirmative s36x18)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x2)
        (root :modal author)
        (author :partial-affirmative s38x5)
        (author :full-affirmative s38i2)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (s40n :partial-affirmative s40x3)
        (s40n :partial-affirmative s40x4)
        (s40n :partial-affirmative s40x5)
        (s40n :partial-affirmative s40x6)
        (author :partial-affirmative s40x33)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x23)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x37)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x24)
        (author :partial-affirmative s40n)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40n)
        (author :full-affirmative s40x)
        (author :full-affirmative s40n)
        (s40n :partial-affirmative s40x37)
        (s40n :partial-affirmative s40x31)
        (s40n :partial-affirmative s40x25)
        (s40n :partial-affirmative s40x20)
        (author :partial-affirmative s40x11)
        (author :partial-affirmative s40x7)
        (author :partial-affirmative s40x4)
        (author :partial-affirmative s40x3)
        (root :modal author)
        (s41i2 :partial-affirmative s41x5)
        (author :partial-affirmative s41x10)
        (author :partial-affirmative s41i2)
        (s41i2 :partial-affirmative s41x6)
        (author :partial-affirmative s41x)
        (author :partial-affirmative s41i2)
        (author :full-negative s41x14)
        (author :full-negative s41i2)
        (author :partial-affirmative s41x2)
        (author :partial-affirmative s41i2)
        (root :modal author)
        (s42a :partial-affirmative s42x8)
        (author :partial-affirmative s42x3)
        (author :partial-affirmative s42a)
        (author :full-negative s42x4)
        (author :full-negative s42a)
        (author :neutral-affirmative s42x5)
        (author :neutral-affirmative s42a)
        (author :partial-affirmative s42x6)
        (author :partial-affirmative s42a)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42a)
        (author :full-affirmative s42x)
        (author :full-affirmative s42a)
        (root :modal author)
        (s43i2 :partial-affirmative s43x4)
        (author :partial-negative s43x12)
        (author :partial-negative s43i2)
        (s43i2 :partial-affirmative s43x9)
        (author :full-affirmative s43x)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44n :partial-affirmative s44x17)
        (author :partial-affirmative s44x8)
        (author :partial-affirmative s44n)
        (author :partial-affirmative s44x3)
        (author :partial-affirmative s44n)
        (author :full-affirmative s44x2)
        (author :full-affirmative s44n)
        (author :full-affirmative s44x)
        (author :full-affirmative s44n)
        (s44n :partial-affirmative s44x10)
        (author :partial-affirmative s44x5)
        (root :modal author)
        (s45x2 :partial-affirmative s45x7)
        (author :partial-affirmative s45x)
        (author :partial-affirmative s45x2)
        (root :modal author)
        (s46x2 :partial-affirmative s46e)
        (author :partial-affirmative s46x14)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x10)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x)
        (author :partial-affirmative s46x2)
        (root :modal author)
        (s47x2 :partial-affirmative s47x8)
        (author :partial-affirmative s47x)
        (author :partial-affirmative s47x2)
        (root :modal author)
        (s48n :partial-affirmative s48x14)
        (author :partial-affirmative s48x10)
        (author :partial-affirmative s48n)
        (author :partial-affirmative s48x7)
        (author :partial-affirmative s48n)
        (s48n :partial-affirmative s48x3)
        (author :partial-affirmative s48x4)
        (author :partial-affirmative s48n)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48n)
        (author :full-affirmative s48x)
        (author :full-affirmative s48n)
        (root :modal author)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49a)
        (s49a :partial-affirmative s49x10)
        (author :partial-affirmative s49x20)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x17)
        (author :partial-affirmative s49a)
        (s49a :partial-affirmative s49x12)
        (author :partial-affirmative s49x6)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x5)
        (author :partial-affirmative s49a)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x20)
        (s49a :partial-affirmative s49x6)
        (author :partial-affirmative s49x7)
        (author :partial-affirmative s49x8)
        (s49a :partial-affirmative s49x17)
        (author :partial-affirmative s49x4)
        (author :partial-affirmative s49x3)
        (root :modal author)
        (s50n :partial-affirmative s50x5)
        (author :partial-affirmative s50x6)
        (author :partial-affirmative s50n)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x2)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x10)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x3)
        (author :full-affirmative s50n)
        (root :modal author)
        (s51a :partial-affirmative s51x5)
        (author :partial-affirmative s51x12)
        (author :partial-affirmative s51a)
        (author :partial-affirmative s51x11)
        (author :partial-affirmative s51a)
        (author :neutral-affirmative s51i2)
        (author :neutral-affirmative s51a)
        (author :full-affirmative s51x4)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x)
        (author :full-affirmative s51a))
    :coref ((s1n :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4n)
        (s4n :same-entity s5x2)
        (s5x2 :same-entity s6n)
        (s6n :same-entity s7n3)
        (s7n3 :same-entity s8x5)
        (s8x5 :same-entity s9n)
        (s9n :same-entity s10x4)
        (s11n2 :same-entity s11x5)
        (s11n2 :same-entity s12n)
        (s12n :same-entity s13p)
        (s12n :same-entity s16x4)
        (s16x4 :same-entity s17x4)
        (s17x4 :same-entity s18t)
        (s17x4 :same-entity s19p)
        (s17x4 :same-entity s20x8)
        (s20x6 :same-entity s21x7)
        (s17x4 :same-entity s22n2)
        (s22n2 :same-entity s23x6)
        (s23x6 :same-entity s24n2)
        (s23i2 :same-entity s25i3)
        (s24n2 :same-entity s27n2)
        (s27n2 :same-entity s28x2)
        (s28x2 :same-entity s29n2)
        (s30x2 :subset-of s29x2)
        (s30x2 :same-entity s31x2)
        (s30x4 :same-entity s31x6)
        (s30x3 :same-event s31x5)
        (s31x2 :same-entity s32x4)
        (s32x4 :same-entity s32t)
        (s32x4 :same-entity s33x2)
        (s34x3 :same-event s35x4)
        (s34g :same-entity s35g)
        (s34x6 :same-entity s35x3)
        (s34n :same-entity s36n)
        (s36n :same-entity s37n)
        (s37x10 :same-entity s38x7)
        (s38x3 :same-entity s39x8)
        (s37n :same-entity s40n)
        (s35g :same-entity s40g)
        (s40x38 :same-entity s41x7)
        (s40x2 :same-event s41i6)
        (s40n :same-entity s42n3)
        (s40n :same-entity s44n)
        (s44x17 :same-entity s45x2)
        (s44x2 :same-event s45i2)
        (s45x5 :same-entity s46x2)
        (s44x11 :same-entity s46x6)
        (s45i2 :same-event s46i2)
        (s46x6 :same-entity s47x2)
        (s46i2 :same-event s47i2)
        (s44n :same-entity s49n)))

### Differences between run 1 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 小报 :mod 超市; 超市; 小报 :place country; 发行-01 :ARG1 小报; 停止-01 :mod 已经; 已经; 停止-01 :aspect state; 发行-01 :aspect habitual; 小报 :quant 1; 小报 :unit 份; 份; 闻名-01 :ARG1 小报; 闻名-01 :reason 报导-01; 报导-01 :ARG0 小报 ... (17 more)
  you have, the gold does not: 闻名-01 :ARG0 newspaper; 闻名-01 :manner 报导-01; 报导-01 :ARG1 None; None; None :op1 None; None; None :mod None; None; None :op2 None; None; None :mod None; None; None :op3 None; None ... (10 more)
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: and; and :op1 综合-01; 综合-01; 综合-01 :ARG0 周报; 周报 :mod 该; 该; 综合-01 :ARG1 and; and; and :op1 新闻; 新闻; 新闻 :mod 各式各样; 各式各样; 新闻 :mod 奇怪; 奇怪 ... (27 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 周报; None :ARG1 None; None :aspect performance; None :op1 None; None; None :ARG0 None; None; None :aspect state; None :aspect state; None :mod None; None ... (18 more)
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 拥有-01; 拥有-01 :ARG0 周报; 周报 :mod 该; 该; 拥有-01 :ARG1 节目; 节目 :medium 电视; 电视; 属-02 :ARG0 节目; 属-02; 属-02 :ARG1 周报; 属-02 :aspect state; 节目 :quant 1; 节目 :unit 个; 个 ... (7 more)
  you have, the gold does not: None; None :ARG0 周报; None :ARG1 节目; 节目 :mod None; None; 节目 :possessor 周报; None :duration 短暂-01; 短暂-01; 短暂-01 :aspect state; None :aspect performance
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: but-91; but-91 :ARG1 停刊-01; 停刊-01; 停刊-01 :ARG0 纸本; 停刊-01 :temporal 目前; 目前; 停刊-01 :mod 已经; 已经; 停刊-01 :aspect performance; but-91 :ARG2 继续-01; 继续-01; 继续-01 :ARG1 发行-01; 发行-01; 发行-01 :ARG1 网络版 ... (5 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 纸本; None :aspect performance; None :ARG2 None; None; None :ARG1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :aspect activity; None :aspect activity
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: 称为-01; 称为-01 :ARG1 周报; 周报 :mod 该; 该; 称为-01 :ARG2 报纸; 报纸; have-degree-91 :ARG1 报纸; have-degree-91; have-degree-91 :ARG2 富-01; 富-01; 富-01 :ARG1 创意; 创意; 富-01 :aspect state; have-degree-91 :ARG3 最 ... (14 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 周报; None :ARG2 None; None; None :mod None; None; None :name name; None :mod None; None; None :mod None; None; None :aspect state ... (8 more)
Sentence 6 (《 世界 新闻 周报 》 创刊 于 1979 年 。)
  the gold has, you do not: 创刊-01; 创刊-01 :ARG0 newspaper; 创刊-01 :temporal date-entity; 创刊-01 :aspect performance
  you have, the gold does not: None; None :ARG0 newspaper; None :temporal date-entity; None :aspect performance
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; 创立-01; 创立-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "格内洛索"; name :op2 "·"; name :op3 "波普"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 人 ... (67 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 None; None; None :ARG0 小报; 小报 :poss 创始人; 创始人; None :ARG1 None; None; None :mod None; None; None :mod None; None ... (40 more)
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01; 成-01 :ARG0 印刷-01; 印刷-01; 印刷-01 :manner 黑白; 黑白; 印刷-01 :aspect habitual; 成-01 :ARG1 特色; 特色; 特色 :possessor 刊; 刊; 刊 :mod 该; 该; 成-01 :mod 也; 也 ... (1 more)
  you have, the gold does not: None; None :ARG0 None; None; None :mod None; None; None :aspect performance; None :ARG1 None; None; None :poss None; None; None :mod None; None; None :aspect performance
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: 达到-01; 达到-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 newspaper; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 1200000; have-quant-91 :unit 份; 份; 达到-01 :temporal date-entity; date-entity; date-entity :era 1980 ... (1 more)
  you have, the gold does not: None; None :ARG0 None; None; None :poss newspaper; None :ARG1 None; None; None :quant 1200000; None :unit None; None; None :temporal None; None; None :decade 1980; None :aspect performance
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 跌-01; 跌-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 刊; 刊; 刊 :mod 该; 该; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 83000; have-quant-91 :unit 份; 份 ... (6 more)
  you have, the gold does not: None; None :ARG0 None; None; None :poss None; None; None :mod None; None; None :ARG3 None; None; None :quant 83000; None :unit None; None; None :temporal None; None ... (4 more)
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: but-91; but-91 :ARG1 停止-01; 停止-01; 停止-01 :ARG0 company; company; company :name name; name; name :op1 "美国"; name :op2 "媒体"; name :op3 "公司"; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司 ... (31 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 None; None; None :name None; None; None :op1 "美国"; None :op2 "媒体"; None :op3 "公司"; None :mod None; None; None :ARG1 None; None ... (23 more)
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: but-91; but-91 :ARG1 and; and; and :op1 宣称-01; 宣称-01; 宣称-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "世界"; name :op3 "新闻"; name :op4 "周报"; name :op5 "》" ... (39 more)
  you have, the gold does not: None; None :ARG1 None; None; None :quant None; None; None :purpose None; None; None :aspect process; None :aspect activity; None :ARG2 None; None; None :ARG0 person; person; person :refer-person 3rd ... (8 more)
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: and; and :op1 报导-01; 报导-01; 报导-01 :ARG0 person; 报导-01 :ARG1 题材; 题材; 题材 :example and; and; and :op1 外星人; 外星人; and :op2 航天员; 航天员; 航天员 :mod 古代; 古代 ... (53 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 person; None :ARG1 None; None :aspect habitual; None :op1 None; None; None :op2 None; None; None :mod None; None; None :op3 None; None ... (40 more)
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01; 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91; have-degree-91 :ARG1 大; 大; have-degree-91 :ARG2 最; 最; have-degree-91 :ARG5 其中; 其中; implicit-argument :unit 宗; 宗; 算是-01 :ARG1 活动-01 ... (10 more)
  you have, the gold does not: None; None :ARG1 None; None; None :refer-number singular; None :refer-person 3rd; None :mod None; None; None :ARG2 None; None; None :mod None; None; None :ARG0 None; None; None :aspect state
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02; 指-02 :ARG1 consecutive; consecutive; consecutive :op1 有-03; 有-03; 有-03 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; name; name :op1 "希拉里"; name :op2 "·"; name :op3 "克林顿" ... (34 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :ARG1 None; None; None :name s15name; s15name; s15name :op1 "希拉里"; s15name :op2 "·"; s15name :op3 "克林顿"; None :ARG1 None; None ... (29 more)
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: and; and :op1 报导-01; 报导-01; 报导-01 :ARG0 刊; 刊; 刊 :mod 该; 该; 报导-01 :ARG1 支持-01; 支持-01; 支持-01 :ARG0 外星人; 外星人; 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person ... (52 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 周报; 周报; None :ARG1 None; None; None :ARG0 None; None; None :ARG1 None; None; None :ARG0 None; None; None :name None ... (42 more)
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: but-91; but-91 :ARG1 荒唐-01; 荒唐-01; 荒唐-01 :ARG0 内容; 内容; 周报 :part 内容; 周报; 荒唐-01 :aspect state; but-91 :ARG2 有-06; 有-06; 有-06 :ARG0 编辑; 编辑; 编辑 :possessor 周报; 有-06 :ARG1 能力 ... (25 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 None; None; None :ARG0 None; None :poss None; None; None :coref s16p; None :aspect state; None :aspect state; None :ARG2 None; None; None :ARG0 None ... (17 more)
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 刊登-01; 刊登-01; 刊登-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 刊登-01 :ARG1 位置; 位置; 显著-01 :ARG0 位置; 显著-01; 显著-01 :aspect state ... (30 more)
  you have, the gold does not: None; None :ARG0 周报; 周报; None :ARG1 None; None; None :mod None; None; None :ARG2 None; None; None :mod None; None; None :topic None; None; None :ARG0 None ... (11 more)
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01; 报导-01 :ARG0 person; person; person :refer-number plural; person :refer-person 3rd; 报导-01 :ARG1 publication; publication; publication :name name; name; name :op1 "「"; name :op2 "美国"; name :op3 "买通" ... (27 more)
  you have, the gold does not: None; None :ARG0 周报; 周报; None :ARG1 None; None; None :poss None; None; None :name None; None; None :op1 "美国"; None :op1 "美国"; None :op1 "宾拉登"; None :op1 "宾拉登"; None :name None ... (22 more)
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 贴到-01; 贴到-01 :ARG0 者; 者; 好事-00 :ARG0 者; 好事-00; 好事-00 :aspect state; 贴到-01 :ARG1 墙上; 墙上; 记者团 :place 墙上; 记者团; 记者团 :place building; building; building :name name; name ... (28 more)
  you have, the gold does not: empty
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 批评-01; 批评-01 :ARG0 记者; 记者; 记者 :quant 某些; 某些; 批评-01 :manner 开玩笑-01; 开玩笑-01; 开玩笑-01 :ARG0 记者; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01 ... (27 more)
  you have, the gold does not: None; None :ARG0 None; None; None :quant None; None; None :mod None; None; None :ARG1 None; None; None :ARG0 None; None; None :mod None; None; None :ARG1 None ... (8 more)
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; 坚持-01; 坚持-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "世界"; name :op3 "新闻"; name :op4 "周报"; name :op5 "》"; newspaper :mod 只有; 只有 ... (39 more)
  you have, the gold does not: empty
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: 言-02; 言-02 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "马克"; name :op2 "·"; name :op3 "米勒"; implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 新闻; 刊 :part 新闻; 刊 ... (21 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name None; None; None :op1 "马克"; None :op2 "·"; None :op3 "米勒"; None :ARG1 None; None; None :ARG0 None; None; None :quant None; None ... (8 more)
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: but-91; but-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 内容; 内容; have-mod-91 :ARG2 荒诞不经; 荒诞不经; have-mod-91 :aspect state; but-91 :ARG2 遵循-01; 遵循-01; 遵循-01 :ARG0 内容; 内容; 新闻 :part 内容; 新闻 ... (42 more)
  you have, the gold does not: empty
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: 告诉-01; 告诉-01 :ARG0 编辑; 编辑; have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 刊; 刊; 刊 :mod 该; 该; 告诉-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 新闻 ... (66 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 None; None; None :poss None; None; None :ARG1 None; None; None :ARG1 None; None; None :poss None; None; None :aspect state ... (17 more)
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: and; and :op1 回忆-01; 回忆-01; 回忆-01 :ARG0 编辑; 编辑; 编辑 :unit 位; 位; 编辑 :quant 1; 回忆-01 :ARG1 新闻; 新闻; 新闻 :quant 1; 新闻 :unit 个; 个; identity-91 :ARG1 新闻 ... (86 more)
  you have, the gold does not: None; None :ARG0 None; None; None :quant 1; None :ARG1 None; None; None :ARG1 None; None; None :ARG0 None; None; None :refer-person 3rd; None :refer-number singular; None :aspect performance; None :aspect performance
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 怀疑-01; 怀疑-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "世界"; name :op3 "新闻"; name :op4 "周报"; name :op5 "》"; 怀疑-01 :ARG1 真实性; 真实性; 真实性 :possessor 报导-01; 报导-01 ... (12 more)
  you have, the gold does not: None; None :ARG0 周报; 周报; None :ARG1 None; None; None :poss 周报; None :ARG1 None; None; None :polarity -; None :aspect state; None :temporal None; None; None :op1 None; None ... (2 more)
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: 开始-01; 开始-01 :ARG0 刊; 刊; 刊 :mod 该; 该; 开始-01 :ARG1 加注-00; 加注-00; 加注-00 :ARG1 警语; 警语; identity-91 :ARG1 警语; identity-91; 抛开-01 :ARG1 identity-91; 抛开-01; 抛开-01 :ARG0 者 ... (21 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 None; None; None :aspect performance; None :ARG2 None; None; None :ARG0 None; None :ARG1 None; None; None :ARG2 None; None; None :ARG0 None ... (6 more)
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 导致-01; 导致-01 :ARG1 and; and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 媒体; 媒体; 媒体 :medium 中文; 中文; 引用-01 :ARG1 新闻 ... (54 more)
  you have, the gold does not: empty
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 著名-01; 著名-01 :ARG0 新闻; 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 怀孕-01; 怀孕-01; 怀孕-01 :ARG0 木乃伊; 木乃伊; 怀孕-01 :aspect process; 著名-01 :mod 其中; 其中; have-degree-91 :ARG2 著名-01; have-degree-91 ... (3 more)
  you have, the gold does not: empty
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 新闻; 新闻; 新闻 :mod 该; 该; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 响应-01; 响应-01 :ARG0 木乃伊; 木乃伊; 木乃伊 :unit 个; 个; 木乃伊 :quant 1 ... (29 more)
  you have, the gold does not: None; None :ARG0 None; None; None :ARG1 None; None; None :ARG1 None; None; None :aspect performance; None :aspect performance
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: and; and :op1 历经-01; 历经-01; 历经-01 :ARG0 新闻; 新闻; 新闻 :mod 此; 此; 历经-01 :ARG1 and; and; and :op1 报导-01; 报导-01; 报导-01 :ARG0 newspaper; newspaper; newspaper :name name ... (56 more)
  you have, the gold does not: empty
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "凤凰网"; 引用-01 :ARG1 新闻; 新闻; 新闻 :mod 该; 该; 引用-01 :mod 仍; 仍; 引用-01 :temporal 直到; 直到 ... (4 more)
  you have, the gold does not: None; None :ARG0 None; None; None :ARG1 None; None; None :mod None; None; None :temporal None; None; None :year 2012; None :aspect performance
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 引用-01 :ARG1 implicit-argument; implicit-argument; 引用-01 :aspect performance ... (25 more)
  you have, the gold does not: empty
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: and; and :op1 摄-00; 摄-00; 摄-00 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "NASA"; 摄-00 :ARG2 照; 照; 照 :unit 张; 张; 照 :mod 这; 这 ... (79 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 None; None; None :name None; None; None :op1 "NASA"; None :ARG1 None; None; None :instrument None; None; None :mod None; None ... (9 more)
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 引用-01 :ARG1 implicit-argument; implicit-argument; 引用-01 :aspect performance ... (94 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name None; None; None :op1 "《"; None :op2 "大纪元"; None :op3 "时报"; None :op4 "》"; None :op1 "克芬德"; None :op2 "·"; None :op3 "路丁"; None :ARG1 None; None ... (23 more)
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 引用-01 :aspect performance ... (34 more)
  you have, the gold does not: empty
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 标题; 标题; 标题 :mod 大; 大; 文 :part 标题; 文; 文 :mod 该; 该; identity-91 :ARG2 出现-01; 出现-01; 出现-01 :ARG0 country; country; country :name name ... (8 more)
  you have, the gold does not: None; None :ARG1 None; None; None :mod None; None; None :poss None; None; None :topic None; None; None :mod None; None :ARG2 None; None; None :ARG1 None; None ... (5 more)
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 刊登-01; 刊登-01 :ARG1 右下角; 右下角; 右下角 :part 文; 文; 文 :mod 该; 该; 刊登-01 :ARG2 照片; 照片; 照片 :topic individual-person; individual-person; individual-person :name name; name; name :op1 "萨达姆" ... (16 more)
  you have, the gold does not: empty
Sentence 40 (《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ，)
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 and; and; and :op1 拍到-01 ... (118 more)
  you have, the gold does not: empty
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: but-91; but-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "柯林顿"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; country; country :name name; name ... (63 more)
  you have, the gold does not: empty
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: 引用-01; 引用-01 :ARG0 and; and; and :op1 newspaper; newspaper; newspaper :name name; name; name :op1 "人民报"; and :op2 newspaper; newspaper; newspaper :name name; name; name :op1 "大纪元"; name :op2 "时报" ... (59 more)
  you have, the gold does not: None; None :ARG0 None; None; None :ARG0 None; None; None :op1 None; None; None :name None; None; None :op1 "《"; None :op2 "人民报"; None :op3 "》"; None :op1 "《"; None :op2 "大纪元" ... (25 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: 称-02; 称-02 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "弗拉季米尔"; name :op2 "．"; name :op3 "阿扎扎"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 academic-organization; academic-organization; academic-organization :name name; name ... (68 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name None; None; None :op1 "弗拉季米尔"; None :op2 "·"; None :op3 "阿扎扎"; None :op1 "拿破仑"; None :ARG1 None; None; None :ARG3 None; None; None :ARG1 None ... (16 more)
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 公布-01; 公布-01; 公布-01 :ARG0 科学家 ... (66 more)
  you have, the gold does not: empty
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 得知-01; 得知-01 :ARG0 科学家; 科学家; 科学家 :place country-region; country-region; country-region :name name; name; name :op1 "前"; name :op2 "苏联"; 得知-01 :ARG1 消息; 消息; 消息 :mod 这个; 这个; 得知-01 :ARG2 照片 ... (16 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name None; None; None :op1 "消息"; None :ARG1 None; None; None :poss None; None; None :mod None; None; None :ARG2 None; None ... (9 more)
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: 显示-01; 显示-01 :ARG0 照片; 照片; 显示-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :ARG0 and; and; and :op1 上; 上; 上 :op1 机身; 机身; 飞机 :part 机身 ... (44 more)
  you have, the gold does not: empty
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: but-91; but-91 :ARG1 消失-01; 消失-01; 消失-01 :ARG0 飞机; 飞机; 飞机 :mod 这; 这; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name ... (20 more)
  you have, the gold does not: empty
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "环球网"; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 诅咒-01; 诅咒-01; 诅咒-01 :ARG0 人; 人 ... (69 more)
  you have, the gold does not: empty
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 and; and; and :op1 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; and :op2 newspaper; newspaper; newspaper :name name ... (95 more)
  you have, the gold does not: None; None :ARG0 None; None; None :op1 None; None; None :name None; None; None :op1 "《"; None :op2 "大纪元"; None :op3 "时报"; None :op4 "》"; None :op1 "《"; None :op2 "自由"; None :op3 "时报" ... (42 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "时代"; name :op3 "商报"; name :op4 "》"; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 have-reason-91 ... (68 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name None; None; None :op1 "《"; None :op2 "时代"; None :op3 "商报"; None :op4 "》"; None :op1 "《"; None :op2 "时代"; None :op3 "商报"; None :op4 "》"; None :op1 "布什" ... (28 more)
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 and; and; and :op1 newspaper; newspaper; newspaper :name name; name; name :op1 "新华网"; and :op2 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "东森" ... (81 more)
  you have, the gold does not: None; None :ARG0 None; None; None :op1 None; None; None :name None; None; None :op1 "新华网"; None :op1 "《"; None :op2 "东森"; None :op3 "新闻"; None :op4 "报"; None :op5 "》"; None :op1 "中央" ... (45 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (发行-01(s1) :overlap 报导-01(s1)); (author :full-affirmative 停止-01(s1)); (author :full-affirmative 发行-01(s1)); (author :full-affirmative 报导-01(s1)); (author :full-affirmative 闻名-01(s1)); (document-creation-time :before 综合-01(s2)); (综合-01(s2) :overlap 经-01(s2)); (经-01(s2) :overlap 查证-01(s2)); (author :full-affirmative 综合-01(s2)); (author :partial-affirmative 查证-01(s2)); (author :full-negative 经-01(s2)); (document-creation-time :before 拥有-01(s3)); (拥有-01(s3) :overlap 属-02(s3)); (author :full-affirmative 属-02(s3)); (author :full-affirmative 拥有-01(s3)); (周报(s2) :same-entity 周报(s3)); (document-creation-time :depends-on 停刊-01(s4)); (停刊-01(s4) :overlap 继续-01(s4)); (继续-01(s4) :overlap 发行-01(s4)); (author :full-affirmative 停刊-01(s4)); (author :full-affirmative 发行-01(s4)); (author :full-affirmative 继续-01(s4)); (周报(s3) :same-entity newspaper(s4)); (document-creation-time :depends-on 称为-01(s5)); (称为-01(s5) :overlap 富-01(s5)) ... (647 more)
  you have, the gold does not: (document-creation-time :before identity-91(s1)); (document-creation-time :overlap s33); (author :full-affirmative s51); (author :full-affirmative s50); (author :full-affirmative s49); (author :full-affirmative s48); (author :full-affirmative s47); (author :full-affirmative s46); (author :full-affirmative s44); (author :full-affirmative s43); (author :full-affirmative s42); (author :full-affirmative s41); (author :full-affirmative s40); (author :full-affirmative s37); (author :full-affirmative s35); (author :full-affirmative s34); (author :full-affirmative s15); (author :full-affirmative s14); (s21 :same-event s22); (短暂-01(s3) :after identity-91(s1)); (document-creation-time :before 纸本(s4)); (author :full-affirmative s51); (author :full-affirmative s50); (author :full-affirmative s49); (author :full-affirmative s48); (author :full-affirmative s47); (author :full-affirmative s46); (author :full-affirmative s44) ... (182 more)

### Differences between run 2 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 小报 :mod 超市; 超市; 小报 :place country; country; country :name name; 停止-01 :mod 已经; 已经; 停止-01 :aspect state; 发行-01 :aspect habitual; 小报 :quant 1; 小报 :unit 份; 份; 闻名-01 :ARG1 小报; 闻名-01 :reason 报导-01 ... (17 more)
  you have, the gold does not: None; None :op1 identity-91; 小报 :mod None; None; 小报 :mod None; None; None :name name; 停止-01 :ARG1 小报; 发行-01 :aspect performance; 停止-01 :aspect performance; None :op2 闻名-01; 闻名-01 :ARG0 newspaper; 闻名-01 :manner 报导-01; 报导-01 :ARG0 newspaper ... (13 more)
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: and; and :op1 综合-01; 周报 :mod 该; 该; 综合-01 :ARG1 and; and; and :op1 新闻; 新闻; 新闻 :mod 各式各样; 各式各样; 新闻 :mod 奇怪; 奇怪; and :op2 专栏; 专栏 :mod 各式各样 ... (22 more)
  you have, the gold does not: None; None :op1 综合-01; 综合-01 :ARG1 None; 综合-01 :aspect performance; None :op1 s2x新闻; s2x新闻; 奇怪-01 :ARG0 s2x新闻; 奇怪-01; 奇怪-01 :aspect state; s2x新闻 :part 内容; None :op2 专栏; None :op2 查证-00; 查证-00; 查证-00 :polarity - ... (11 more)
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 拥有-01; 拥有-01 :ARG0 周报; 周报 :mod 该; 该; 拥有-01 :ARG1 节目; 节目 :medium 电视; 电视; 属-02 :ARG0 节目; 属-02; 属-02 :ARG1 周报; 属-02 :aspect state; 节目 :unit 个; 个; 拥有-01 :mod 也 ... (4 more)
  you have, the gold does not: None; None :ARG0 周报; None :ARG1 节目; 节目 :unit None; None; 节目 :possessor 周报; 节目 :mod None; None; None :duration 短暂; None :mod 曾经; None :aspect performance
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: but-91; but-91 :ARG1 停刊-01; 停刊-01 :mod 已经; 已经; but-91 :ARG2 继续-01; 发行-01 :aspect habitual
  you have, the gold does not: None; None :ARG1 停刊-01; None :ARG2 继续-01; 发行-01 :aspect activity
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: 称为-01; 称为-01 :ARG1 周报; 周报 :mod 该; 该; 称为-01 :ARG2 报纸; have-degree-91 :ARG1 报纸; have-degree-91; have-degree-91 :ARG2 富-01; 富-01; 富-01 :ARG1 创意; 富-01 :aspect state; have-degree-91 :ARG3 最; 报纸 :temporal 上; 上 ... (9 more)
  you have, the gold does not: None; None :ARG1 称-01; 称-01; 称-01 :ARG1 周报; 称-01 :ARG2 报纸; 报纸 :mod None; None; None :name name; None :ARG1 报纸; None; None :ARG2 创意; None :ARG3 最; 称-01 :aspect performance; None :ARG2 荒诞不经-01 ... (3 more)
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 人; 人; 创始-00 :ARG0 人; 创始-00; 创始-00 :aspect performance; 创立-01 :ARG1 版面; 版面 :mod 黑白; 黑白 ... (32 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 创立-01; None :ARG1 individual-person; None; None :ARG2 创始人; 创始人; 创立-01 :ARG1 newspaper; newspaper :mod s7x黑白; s7x黑白; 创立-01 :purpose 运用-01; 运用-01 :ARG0 individual-person; 印刷机 :mod s7x黑白 ... (19 more)
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01; 成-01 :ARG0 印刷-01; 印刷-01 :manner 黑白; 印刷-01 :aspect habitual; 成-01 :ARG1 特色; 刊 :mod 该; 该; 成-01 :mod 也; 成-01 :aspect performance
  you have, the gold does not: None; None :ARG1 印刷-01; 印刷-01 :mod 黑白; 印刷-01 :aspect state; None :ARG2 特色; None :mod 也; None :aspect performance
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: 达到-01; 达到-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 newspaper; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 1200000; have-quant-91 :unit 份; 达到-01 :temporal date-entity; date-entity :era 1980; 达到-01 :aspect performance
  you have, the gold does not: None; None :ARG0 发行量; 发行量; 发行量 :possessor newspaper; None :ARG1 份; 份 :quant 1200000; None :temporal date-entity; date-entity :decade 1980; None :aspect performance
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 跌-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 刊; 刊 :mod 该; 该; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 83000; have-quant-91 :unit 份; 跌-01 :temporal date-entity
  you have, the gold does not: None; None :ARG2 跌-01; 跌-01 :ARG0 发行量; 发行量; 发行量 :possessor 刊; 跌-01 :ARG3 份; 份 :quant 83000; 跌-01 :temporal 至; 至; 至 :op1 date-entity
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: but-91; but-91 :ARG1 停止-01; 停止-01 :ARG0 company; company; company :name name; name :op2 "媒体"; name :op3 "公司"; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司 :mod 母; 母; 发行-01 :ARG0 company; 发行-01 :aspect process ... (7 more)
  you have, the gold does not: None; None :ARG1 停止-01; 停止-01 :ARG0 公司; 公司 :mod None; None; 公司 :mod None; None; 公司 :mod None; None; None :name name; 发行-01 :aspect performance; None :ARG2 继续-01; 继续-01 :mod 仍; 仍 ... (3 more)
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: but-91; but-91 :ARG1 and; and; and :op1 宣称-01; 宣称-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 报导-01; have-mod-91 :ARG2 真实; 真实; have-mod-91 :mod 都; 都; have-mod-91 :aspect state; have-mod-91 :quote 宣称-01; and :op2 identity-91 ... (20 more)
  you have, the gold does not: None; None :ARG1 宣称-01; 宣称-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG1 报导; 报导; 报导 :possessor person; person; person :refer-person 3rd; person :refer-number plural; 报导 :quant None; None; 真实-01 :aspect state; 宣称-01 :topic 标语 ... (10 more)
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: and; and :op1 报导-01; 报导-01; 报导-01 :ARG0 person; 报导-01 :ARG1 题材; 题材 :example and; and; and :op1 外星人; 外星人; and :op2 航天员; 航天员; 航天员 :mod 古代; 古代; and :op3 旅行 ... (48 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 person; None :ARG2 题材; None :ARG1 题材; None; None :ARG0 person; None :aspect habitual; 题材 :example None; None :op1 None; None; None :op2 None; None ... (40 more)
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01; 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91; have-degree-91 :ARG1 大; 大; have-degree-91 :ARG2 最; 最; have-degree-91 :ARG5 其中; 其中; implicit-argument :unit 宗; 算是-01 :ARG1 活动-01; 活动-01 ... (9 more)
  you have, the gold does not: None; None :ARG1 宗; 宗 :mod None; None; None :ARG2 活动; 活动; 活动 :mod None; None; 活动 :mod None; None; None :mod 可; 可; None :aspect state
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02; 指-02 :ARG1 consecutive; consecutive; consecutive :op1 有-03; 有-03; 有-03 :ARG0 and; and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG3 第一夫人; 第一夫人; 第一夫人 :mod 前; 前 ... (21 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 None; None; None :name name; None :ARG3 None; None; None :mod None ... (23 more)
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: and; and :op1 报导-01; 报导-01; 报导-01 :ARG0 刊; 刊 :mod 该; 该; 报导-01 :ARG1 支持-01; 支持-01; 支持-01 :ARG0 外星人; 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person; individual-person; individual-person :name name ... (42 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 刊; None :ARG1 None; None; None :ARG0 外星人; None :ARG1 None; None; None :name name; None :ARG1 None; None; None :ARG3 None; None ... (40 more)
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: but-91; but-91 :ARG1 荒唐-01; 荒唐-01 :ARG0 内容; 周报 :part 内容; but-91 :ARG2 有-06; 有-06; 有-06 :ARG0 编辑; 有-06 :ARG1 能力; identity-91 :ARG1 能力; identity-91; identity-91 :ARG2 点出-01; 点出-01; 点出-01 :ARG0 编辑; 点出-01 :ARG1 and ... (17 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 编辑; None :ARG2 能力; None :ARG1 能力; None; None :ARG0 编辑; None :ARG1 None; None; None :op1 荒谬; 荒谬; 荒谬 :poss None; None ... (9 more)
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 刊登-01; 刊登-01; 刊登-01 :ARG0 thing; 刊登-01 :ARG1 位置; 显著-01 :ARG0 位置; 显著-01; 显著-01 :aspect state; 刊登-01 :ARG2 publication; publication; publication :name name; name :op1 "「" ... (24 more)
  you have, the gold does not: None; None :ARG0 thing; None :ARG1 位置; 位置 :mod None; None; None :ARG2 文章; 文章; 文章 :quant 1; 文章 :unit None; None; 文章 :topic None; None; None :ARG0 None; None ... (23 more)
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01; 报导-01 :ARG0 person; 报导-01 :ARG1 publication; publication; publication :name name; name :op1 "「"; name :op2 "美国"; name :op3 "买通"; name :op4 "外星人"; name :op5 "去"; name :op6 "追杀"; name :op7 "宾拉登" ... (20 more)
  you have, the gold does not: None; None :ARG0 person; None :ARG1 文章; 文章; 文章 :quant 1; 文章 :unit None; None; 文章 :topic None; None; None :ARG0 None; None; None :name name; None :ARG1 外星人; 外星人 ... (16 more)
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 贴到-01; 贴到-01 :ARG0 者; 者; 好事-00 :ARG0 者; 好事-00; 好事-00 :aspect state; 贴到-01 :ARG1 墙上; 墙上; 记者团 :place 墙上; 记者团 :place building; building; building :name name; name :op2 "参议院"; 贴到-01 :ARG2 新闻 ... (22 more)
  you have, the gold does not: None; None :ARG0 好事者; 好事者; None :ARG1 新闻; 新闻 :unit None; None; 新闻 :topic None; None; None :ARG1 参议员; 参议员; 参议员 :quant 12; 参议员 :unit None; None; 参议员 :nationality None ... (17 more)
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 批评-01; 批评-01 :ARG0 记者; 记者 :quant 某些; 某些; 批评-01 :manner 开玩笑-01; 开玩笑-01; 开玩笑-01 :ARG0 记者; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01; 道-01 :ARG0 记者 ... (25 more)
  you have, the gold does not: None; None :ARG0 记者; 记者 :quant None; None; None :ARG1 记者; None; None :ARG1 新闻; 新闻 :mod None; None; 新闻 :mod None; None; 新闻 :ARG1 None; None; None :ARG0 新闻 ... (10 more)
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; 坚持-01; 坚持-01 :ARG0 newspaper; newspaper :mod 只有; 只有; 坚持-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 事件; 事件; 忽略-01 :ARG1 事件; 忽略-01; 忽略-01 :ARG0 媒体; 媒体 ... (29 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 小报; 小报 :mod None; None; 小报 :mod None; None; None :ARG1 None; None; None :ARG1 小报; None :ARG2 None; None; None :ARG1 隐私 ... (26 more)
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: 言-02; 言-02 :ARG0 individual-person; individual-person; individual-person :name name; implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 刊 :mod 该; 该; 新闻 :quant 数; 数; 数 :op1 100; 新闻 :unit 篇; 篇 ... (14 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name name; None :ARG1 None; None; None :ARG1 新闻; 新闻 :quant None; None; 新闻 :quant None; None; 新闻 :mod None; None; None :aspect state ... (1 more)
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: but-91; but-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 内容; 内容; have-mod-91 :ARG2 荒诞不经; 荒诞不经; have-mod-91 :aspect state; but-91 :ARG2 遵循-01; 遵循-01; 遵循-01 :ARG0 内容; 内容; 新闻 :part 内容; 新闻 ... (35 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :mod None; None; None :aspect state; None :ARG2 None ... (24 more)
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: 告诉-01; 告诉-01 :ARG0 编辑; 编辑; have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 刊; 刊; 刊 :mod 该; 该; 告诉-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 新闻 ... (66 more)
  you have, the gold does not: empty
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: and; and :op1 回忆-01; 回忆-01; 回忆-01 :ARG0 编辑; 编辑 :unit 位; 位; 编辑 :quant 1; 回忆-01 :ARG1 新闻; 新闻 :unit 个; 个; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 have-reason-91; have-reason-91 ... (83 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 编辑; None :ARG0 编辑; None; None :ARG1 新闻; 新闻 :unit None; None; None :ARG1 新闻; None; None :ARG0 None; None; None :temporal 时 ... (6 more)
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 真实性 :possessor 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :aspect habitual; 怀疑-01 :manner 公开; 公开; 怀疑-01 :temporal 以前; 以前 :op1 date-entity; date-entity; date-entity :year 2004; 怀疑-01 :temporal 从; 从; 怀疑-01 :aspect state
  you have, the gold does not: None; None :ARG0 newspaper; None :ARG1 怀疑-01; 真实性 :possessor newspaper; None :temporal 以前; 以前 :op1 None; None; None :year 2004; None :polarity -; None :mod None; None; None :aspect performance
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: 开始-01 :ARG0 刊; 刊 :mod 该; 该; 开始-01 :ARG1 加注-00; 加注-00; 加注-00 :ARG1 警语; 警语; identity-91 :ARG1 警语; identity-91; 抛开-01 :ARG1 identity-91; 抛开-01; 抛开-01 :ARG0 者; 者; 读-01 :ARG0 者 ... (19 more)
  you have, the gold does not: None; None :ARG2 None; None; None :ARG0 刊; None :ARG1 None; None; None :ARG0-of? 为了; 为了; 为了 :op1 None; None; None :ARG1 None; None; None :ARG1 None; None ... (15 more)
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 导致-01; 导致-01 :ARG1 and; and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 媒体; 媒体; 媒体 :medium 中文; 中文; 引用-01 :ARG1 新闻 ... (45 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 新闻; 新闻 :possessor None; None; None :name name; None :ARG1 None; None; None :ARG0 None; None; None :mod None; None; None :ARG1 None ... (11 more)
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 著名-01; 著名-01 :ARG0 新闻; 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 怀孕-01; 怀孕-01; 怀孕-01 :ARG0 木乃伊; 木乃伊; 怀孕-01 :aspect process; 著名-01 :mod 其中; 其中; have-degree-91 :ARG2 著名-01; have-degree-91 ... (3 more)
  you have, the gold does not: empty
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 新闻; 新闻 :mod 该; 该; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 响应-01; 响应-01 :ARG0 木乃伊; 木乃伊; 木乃伊 :unit 个; 个; 木乃伊 :quant 1; 出土-01 :ARG1 木乃伊 ... (28 more)
  you have, the gold does not: None; None :ARG0 新闻; None :ARG1 None; None; None :op1 None; None; None :ARG0 None; None; None :mod None; None; None :ARG1 None; None; None :ARG1 None; None ... (13 more)
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: and; and :op1 历经-01; 历经-01; 历经-01 :ARG0 新闻; 新闻; 新闻 :mod 此; 此; 历经-01 :ARG1 and; and; and :op1 报导-01; 报导-01; 报导-01 :ARG0 newspaper; newspaper; newspaper :name name ... (56 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 s32x新闻; s32x新闻; None :op2 None; None; None :ARG1 s32x新闻; None :ARG2 None; None; None :ARG1-of? None; None :aspect performance
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; 引用-01 :ARG1 新闻; 新闻 :mod 该; 该; 引用-01 :mod 仍; 仍; 引用-01 :temporal 直到; 直到; 直到 :op1 date-entity; 引用-01 :aspect performance
  you have, the gold does not: None; None :ARG0 organization; organization; organization :name name; None :ARG1 新闻; None :temporal date-entity; None :mod None; None; None :aspect state
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; 引用-01 :ARG1 implicit-argument; implicit-argument; 引用-01 :aspect performance; consecutive :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 拍-01; 拍-01; 拍-01 :ARG0 government-organization; government-organization ... (14 more)
  you have, the gold does not: None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 报导; 报导; None :ARG1 None; None; None :ARG0 None; None; None :name name; None :ARG2 None; None; None :quant 1 ... (12 more)
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: and; and :op1 摄-00; 摄-00; 摄-00 :ARG0 government-organization; government-organization; government-organization :name name; 摄-00 :ARG2 照; 照; 照 :unit 张; 张; 照 :mod 这; 这; 照 :topic 城市; 城市 ... (70 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :mod None; None; None :ARG1 None ... (44 more)
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; 引用-01 :ARG1 implicit-argument; implicit-argument; 引用-01 :aspect performance; and :ARG1 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 and; and; and :op1 公布-01; 公布-01 :ARG0 individual-person ... (78 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 newspaper; None :ARG1 公布-01; 公布-01 :ARG0 None; None; None :name name; None :ARG1 None; None; None :ARG3 None ... (28 more)
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; 引用-01 :aspect performance; and :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :aspect performance; and :op2 刊载-01; 刊载-01; 刊载-01 :ARG0 newspaper ... (27 more)
  you have, the gold does not: None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :quant 1; None :unit None; None; None :place None ... (8 more)
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 标题; 标题 :mod 大; 大; 文 :part 标题; 文; 文 :mod 该; 该; identity-91 :ARG2 出现-01; 出现-01 :ARG0 country; country; country :name name; name :op1 "伊拉克"; 出现-01 :ARG1 脸庞 ... (5 more)
  you have, the gold does not: None; None :ARG1 标题; 标题 :mod None; None; 标题 :topic None; None; None :ARG1-of? None; 标题 :possessor 文章; 文章; 文章 :possessor? None; None :ARG2 出现-01; 出现-01 :ARG1 None; None; None :possessor None ... (7 more)
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 刊登-01; 刊登-01 :ARG1 右下角; 右下角; 右下角 :part 文; 文; 文 :mod 该; 该; 刊登-01 :ARG2 照片; 照片; 照片 :topic individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 ... (12 more)
  you have, the gold does not: None; None :ARG0 文章; 文章; 文章 :mod None; None; 文章 :mod None; None; None :ARG2 None; None; None :possessor None; None; None :name name; None :ARG1 None; None ... (10 more)
Sentence 40 (《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ，)
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 and; and; and :op1 拍到-01; 拍到-01; 拍到-01 :ARG0 government-organization; government-organization; government-organization :name name; 拍到-01 :ARG1 卫星云图; 卫星云图; 卫星云图 :topic planet ... (108 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 None; None; None :name name; None :name name; name :op1 "NASA" ... (51 more)
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: but-91; but-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; country; country :name name; name; name :op1 "美国"; have-org-role-91 :ARG3 总统 ... (60 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name name; None :ARG1 None; None; None :ARG3 None; None; None :mod None; None; None :ARG1 None; None; None :ARG0 照片; None :ARG1 照片 ... (10 more)
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: 引用-01; 引用-01 :ARG0 and; and; and :op1 newspaper; newspaper; newspaper :name name; name :op1 "人民报"; and :op2 newspaper; newspaper; newspaper :name name; name :op1 "大纪元"; name :op2 "时报"; and :op3 newspaper; newspaper ... (54 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 None; None :ARG1 None; None; None :ARG1 None; None; None :ARG0 人; 人; 人 :mod None; None; None :ARG1 人; None ... (40 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: 称-02; 称-02 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 academic-organization; academic-organization; academic-organization :name name; name :op2 "应用"; name :op3 "飞碟学"; name :op4 "学会"; have-org-role-91 :ARG3 会长; 会长 ... (56 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name name; None :ARG1 None; None; None :ARG2 None; None; None :name name; None :ARG3 None; None; None :name name; None :name name; None :ARG1 None ... (30 more)
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 公布-01; 公布-01; 公布-01 :ARG0 科学家; 科学家; 科学家 :place country-region; country-region; country-region :name name; name; name :op1 "前"; name :op2 "苏联" ... (59 more)
  you have, the gold does not: None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 newspaper; None :ARG1 None; None; None :ARG0 None; None; None :mod None; None; None :mod None; None; None :ARG1 None ... (14 more)
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 得知-01; 得知-01 :ARG0 科学家; 科学家; 科学家 :place country-region; country-region; country-region :name name; name; name :op1 "前"; name :op2 "苏联"; 得知-01 :ARG1 消息; 消息 :mod 这个; 这个; 得知-01 :ARG2 照片; 照片 :unit 组 ... (13 more)
  you have, the gold does not: None; None :ARG0 消息; 消息 :topic None; None; None :ARG1 照片; 照片 :unit None; None; None :ARG2 照片; None; None :ARG0 None; None; None :mod None; None; None :mod None ... (6 more)
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: 显示-01; 显示-01 :ARG0 照片; 显示-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :ARG0 and; and; and :op1 上; 上; 上 :op1 机身; 机身; 飞机 :part 机身; 飞机 :mod 这 ... (42 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 照片; None :ARG1 None; None :aspect state; None :op1 None; None; None :ARG0 飞机; None :ARG1 飞机; None; None :ARG1 None; None; None :mod None ... (33 more)
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: but-91; but-91 :ARG1 消失-01; 消失-01; 消失-01 :ARG0 飞机; 飞机 :mod 这; 这; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name; name ... (16 more)
  you have, the gold does not: None; None :ARG0 飞机; 飞机 :quant 1; 飞机 :unit None; None; 飞机 :mod None; None; None :temporal date-entity; None :source None; None; None :mod None; None; None :mod None; None ... (1 more)
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 诅咒-01; 诅咒-01; 诅咒-01 :ARG0 人; 人; 人 :mod ethnic-group; ethnic-group ... (63 more)
  you have, the gold does not: None; None :ARG0 organization; organization; organization :name name; None :ARG1 None; None; None :ARG0 organization; None :ARG1 None; None; None :ARG0 None; None; None :name name; None :ARG1 None; None ... (25 more)
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 and; and; and :op1 newspaper; newspaper; newspaper :name name; and :op2 newspaper; newspaper; newspaper :name name; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 and; and; and :op1 据-02 ... (81 more)
  you have, the gold does not: None; None :ARG0 None; None; None :op1 None; None; None :name name; None :name name; None :op2 None; None :ARG1 None; None; None :ARG0 None; None; None :name name; None :ARG1 None ... (34 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: and; and :op1 引用-01; 引用-01; 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; 引用-01 :ARG1 报导-01; 报导-01; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 卖-01; 卖-01; 卖-01 :ARG0 individual-person; individual-person ... (57 more)
  you have, the gold does not: None; None :ARG0 None; None; None :name name; None :ARG1 None; None; None :ARG0 None; None; None :name name; None :name name; None :ARG1 None; None; None :ARG0 None; None ... (31 more)
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 and; and; and :op1 newspaper; newspaper; newspaper :name name; and :op2 newspaper; newspaper; newspaper :name name; and :op3 newspaper; newspaper; newspaper :name name; and :op4 等; 等 ... (65 more)
  you have, the gold does not: None; None :ARG0 None; None; None :op1 None; None; None :name name; None :name name; None :op2 None; None; None :name name; None :op3 None; None :ARG1 None; None; None :ARG0 报导 ... (44 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (发行-01(s1) :overlap 报导-01(s1)); (document-creation-time :before 综合-01(s2)); (综合-01(s2) :overlap 经-01(s2)); (经-01(s2) :overlap 查证-01(s2)); (author :partial-affirmative 查证-01(s2)); (author :full-negative 经-01(s2)); (newspaper(s1) :same-entity 周报(s2)); (document-creation-time :before 拥有-01(s3)); (拥有-01(s3) :overlap 属-02(s3)); (author :full-affirmative 属-02(s3)); (author :full-affirmative 拥有-01(s3)); (周报(s2) :same-entity 周报(s3)); (document-creation-time :depends-on 停刊-01(s4)); (停刊-01(s4) :overlap 继续-01(s4)); (继续-01(s4) :overlap 发行-01(s4)); (author :full-affirmative 发行-01(s4)); (周报(s3) :same-entity newspaper(s4)); (document-creation-time :depends-on 称为-01(s5)); (称为-01(s5) :overlap 富-01(s5)); (author :full-affirmative 富-01(s5)); (author :full-affirmative 称为-01(s5)); (newspaper(s4) :same-entity 周报(s5)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 创刊-01(s6)); (周报(s5) :same-entity newspaper(s6)) ... (582 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (identity-91(s1) :overlap 小报(s1)); (author :full-affirmative 查证-00(s2)); (周报(s2) :same-entity 周报(s2)); (author :full-affirmative 曾经(s3)); (newspaper(s1) :same-entity 周报(s3)); (document-creation-time :overlap 停刊-01(s4)); (停刊-01(s4) :after identity-91(s1)); (newspaper(s1) :same-entity 纸本(s4)); (author :full-affirmative 称-01(s5)); (newspaper(s1) :same-entity 周报(s5)); (document-creation-time :before 创刊-01(s6)); (创刊-01(s6) :before 创立-01(s7)); (author :full-affirmative 改-01(s7)); (newspaper(s1) :same-entity newspaper(s7)); (name(s7) :same-entity name(s7)); (newspaper(s1) :same-entity 刊(s8)); (创立-01(s7) :before date-entity(s9)); (date-entity(s9) :after 创立-01(s7)); (author :full-affirmative 发行量(s9)); (newspaper(s1) :same-entity newspaper(s9)); (document-creation-time :before 跌-01(s10)); (跌-01(s10) :after date-entity(s9)); (newspaper(s1) :same-entity 刊(s10)); (document-creation-time :before 停止-01(s11)); (停止-01(s11) :after 跌-01(s10)); (继续-01(s11) :overlap 停止-01(s11)); (newspaper(s1) :same-entity newspaper(s11)) ... (59 more)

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
