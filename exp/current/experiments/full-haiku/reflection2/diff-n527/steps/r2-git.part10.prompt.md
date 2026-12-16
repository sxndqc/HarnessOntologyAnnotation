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

- READ FIRST: most points are lost to structure, not to labels. In doc 15 run 1 began with a disclaimer, wrote nearly every node bare and truncated sentences 30–33. In doc 16 (59 sentences) run 1 wrote two `# ::snt 31` blocks (the first empty), put `...` in a graph and roles with no child (`:time? )`, `:result? )`); run 2 cut sentence 45 off after one node and wrote `?` roles. Every sentence, including the last one, gets exactly one complete graph with a variable on every node. No preface, no disclaimers, no shortcuts in long documents.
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
- Never merge tokens either: one op per token. Brackets 《 》 go in the name only for game titles (game "《" "名" "侦探" … "》"). For TV episodes, series, films, books, newspapers, magazines, laws and articles, leave the brackets out: 《 戴 立克 的 进化 》 → (show "戴" "立克" "的" "进化"); 《 异世 奇人 》 → (show "异世" "奇人"); 《 科学 怪人 》 (film) → (work-of-art "科学" "怪人"); 《 解放军报 》 → (newspaper "解放军报"); 《 中华 人民 共和国 国歌 法 》 → (law "中华" "人民" "共和国" "国歌" "法"). A one-token name stays one op: 帝国大厦 → (building :op1 "帝国大厦"), 中央公园 → (park :op1 "中央公园"), 纽约市 → (city :op1 "纽约市"). Never split it into "帝国" "大厦".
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
- Reported speech: the content of 表示 / 称 / 声称 / 说 / 宣布 / 报导 / 指 is :ARG1 of the reporting verb, nested inside it. In a news report of claims (X 引用 报导, 该 新闻 表示, 被 指, 声称), the doc 15 gold put `:quote <reporting-event variable>` on EVERY event inside the reported content. Content attributed to a document with no reporting verb (据 照片 显示, 这个 消息 是 … 得知 的) → `:quote (sNi / implicit-predicate)` on the root and on its events. Still never put :quote on events under 指出 / 建议 / 强调 / 提醒 / 呼吁 / 要求.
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
- 随着 X (as X happens) → :temporal (随着 :op1 X) on the main event. A sentence opening with 比如 / 例如 / 如 that gives an example of the previous sentence → (sNi / implicit-argument :example main-event) as the root (doc 16), or (have-example-91 :ARG1 (implicit-predicate) :ARG2 main-event) for a list of further examples (其他 有名 的 X 包括 …). Never :mod (比如).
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
- A recap of a TV season, competition, episode plot or production history (天桥 骄子 第十一季, 本次 挑战, an episode's plot, filming and reviews) is past, even when it uses 会 / 可 / 须: link each main event as (document-creation-time :before e), not :overlap. Give each sentence's main event its own document-creation-time parent, then chain that sentence's other events to it. Do not chain main events across sentences instead (run 2 of doc 16 chained s5 → s6 → … → s59). Write temporal and modal triples for EVERY sentence down to the last one: run 1 of doc 16 stopped after sentence 18.
- 有 N 美元 的 预算 和 M 天 的 时间 完成 作品 → (have-91 :ARG1 X :ARG2 (and :op1 (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant N :unit (美元)))) :op2 (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant M :unit (天))))) :purpose (完成-01 :ARG0 X :ARG1 (作品))). 不足 一天 的 时间 → (时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …))).
- 优胜者 stays one whole node (never 者 :ARG0-of 胜出-01). 下一场 挑战 的 淘汰 豁免权 → (权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场))))). 优胜 设计 → (设计-01 :mod (优胜)).
- 以 X 为 灵感 ， V → (为-02 :ARG0 X :ARG1 (灵感) :purpose V). 以 X 作为 (本次 挑战 的) 材料 ， V → (作为-01 :ARG1 X :ARG2 (材料 :place …) :purpose V). Never :source, :manner or :material for these.
- PERIOD 有 N 位 X V … (本季 有 16 位 设计师 争取 冠军 头衔) → V is the root, with X as its agent and :temporal (本季). No have-91 or exist-91 here. A clause opening with 结果 → (consecutive :op1 first :op2 (second :mod (结果))). 鉴于 X (的 关系) → :reason X on the main event.
- Modality of reported, unverified claims (tabloid stories, rumours, X 引用 报导, 据传, 传, 称 that an odd thing happened): the reporting events (引用-01, 报导-01) are (author :full-affirmative e). Each event of the reported content gets (author :partial-affirmative e), plus (source :partial-affirmative e), where the source is the reporting newspaper or person node. A claim the text presents as false → full-negative.
- X 引用 报导 ， CONTENT → (引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 CONTENT)), or (consecutive :op1 (引用-01 :ARG0 X :ARG1 (implicit-argument)) :op2 (报导-01 :ARG0 X :ARG1 CONTENT)). Several sources → :ARG0 (and :op1 … :op2 …), with (等) as the last op when written. 据 X 报导 → (据-02 :ARG1 (报导-01 :ARG0 X)). Online news sites (新华网, 凤凰网, 环球网, 新浪网) → newspaper.
- 虽然 / 尽管 X ， (但 / 不过 / 可是 / 仍) Y → (but-91 :ARG1 X :ARG2 Y), in every case. Never write have-concession-91 or :concession for Chinese.
- 有 as a verb when have-91 / exist-91 does not fit: X 与 Y 有 关系 → (有-03 :ARG0 (and X Y) :ARG1 (关系)); 有 能力 V → (有-06 :ARG0 X :ARG1 (能力 :ARG1-of (identity-91 :ARG2 V))); 有 (这么) 一回事 → (有-04 :ARG1 (事 :mod (这么) :unit (回) :quant 1)). 必须 + verb → (必须-01 … :ARG1 event :aspect state), like 须. 被 称为 → 称为-01 (:ARG1 named, :ARG2 name).
- A quoted headline or article title in 「 」 → (publication :name (name :op1 "「" :op2 … :opN "」")), one op per token, plus :quant 1 :unit (篇). Never 文章 :topic (event). A news item that is identified with a title → (新闻 :ARG1-of (identity-91 :ARG2 (publication …))).
- 1980 年代 → (date-entity :era 1980), not :decade. (20 世纪 30 年代 stays :decade 30 :century 20.)
- A fictional race or species named by tokens, such as 戴 立克 (the Daleks), → (ethnic-group :name (name :op1 "戴" :op2 "立克")) in every mention, and 戴 立克 人 → (人 :mod (ethnic-group "戴" "立克")). Never a merged plain node 戴立克 / 戴立克人. A character known only by a title word, such as 博士 (the Doctor), is a plain node (s3x / 博士): no :name and no individual-person.
- Types seen in doc 16: a named village or estate (胡佛 村) → city-district; a named statue (自由 神像) → work-of-art; a named spacecraft (TARDIS) → ship; 地球 人 → (人 :mod (planet "地球")); a TV channel (BBC One) → company; a named film → work-of-art.
- Reviews: 《 IGN 》 的 X / 报纸 《 影音 俱乐部 》 的 X → (individual-person X :ARG0-of (have-org-role-91 :ARG1 (company / newspaper / magazine with the outlet's name, no brackets))). The outlet is never part of the critic's name and never the giver. Scores: 给 了 这集 6.7 分 (10 分 为 满分) → (给-01 :ARG0 critic :ARG1 (集) :ARG2 (score-on-scale-91 :ARG1 6.7 :ARG3 10)); B 的 评分 → (score-on-scale-91 :ARG1 (b)).
- Senses from doc 16: 吸引 N 人 收看 → (吸引-02 :ARG0 X :ARG1 (人 :quant N) :ARG2 (收看-01)); 以 X 为主 → (为主-01 :ARG0 thing :ARG1 X); 背景 设在 X → (设在-01 :ARG1 (背景) :ARG2 X); 以 X 为 背景 → (为-02 :ARG1 (背景) :ARG2 X).
- 首先 / 然后 / 还有 是 X (的) 问题 ， CLAUSE → (exist-91 :ARG1 (问题 :topic (X) :ARG1-of (identity-91 :ARG2 CLAUSE))). Never a bare 问题 node joined to the clause by and.
- Never write a pronoun as a name (:name (name :op1 "他")) or as a bare node (他) / (他们). 他 / 她 → a person node with :refer-person 3rd :refer-number singular. Doc 16 gold used (person :refer-person 3rd :refer-number singular) for 他 = 格拉斯, and (person … plural) for 他们.

## Edits so far (most recent last)

- applied modify: Both runs split one-token names at the dot; the gold kept each as one op
- applied add: Runs used have-91 / exist-91 and made 结果 an argument
- applied modify: Doc 15: bare nodes, truncation and a disclaimer again cost most of the score
- applied modify: Gold doc 15 marked every reported event with :quote; both runs had none
- applied add: Doc 15 gold used partial-affirmative for all reported content; runs used full-affirmative
- applied add: Both runs mis-built the 引用 报导 frame in about 15 sentences
- applied add: Gold doc 15 used but-91 for every 虽然/尽管 sentence; runs used have-concession-91
- applied add: Gold doc 15 senses; runs wrote 有-01, have-91 and dropped 必须
- applied add: Gold doc 15 sentences 18–20; runs expanded the titles into events
- applied add: Gold doc 15 sentence 9
- applied modify: Doc 16: the same structural failures came back
- applied modify: Doc 16: both runs bracketed episode titles and split one-token names
- applied add: Doc 16 gold, about 30 sentences; runs merged 戴立克 and named 博士
- applied add: Runs wrote village, 村, plain TARDIS and country for these
- applied add: Doc 16 sentences 54–56: runs merged the outlet into the name and wrote 评分 nodes
- applied add: Runs used 吸引-01 with 观看, 评价-01 and 设-01
- applied modify: Doc 16 gold used implicit-argument :example for 比如 sentences
- applied add: Doc 16 sentences 48, 49 and 51
- applied modify: Doc 16: run 2 chained across sentences; run 1 dropped doc-level triples for most sentences
- applied add: Doc 16: run 1 named "他"; both runs wrote bare 他 / 他们

The practice material is given to you in 11 parts; this is part 10. The current notes already hold what you wrote from the earlier parts.

## Practice document 17 (zh-t0002)

The document, one sentence per line: the sentence number, a tab, its words.

1	2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；
2	演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。
3	当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。
4	现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。
5	大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。
6	这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 的 首起 恐怖 袭击 。
7	警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。
8	死者 包括 袭击者 。
9	西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 岁 以下 的 儿童 。
10	歌手 格兰德 并未 在 事件 中 受伤 。
11	警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。
12	1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪玆伯里 清真寺 礼拜 ， 有 消息 指 他们 的 保安 父亲 是 该 清真寺 的 常客 。
13	但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”
14	阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。
15	2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ 仇恨 面目 ” 。
16	2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。
17	父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。
18	阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。
19	阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。
20	警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 ” 的 人士 。
21	一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。
22	声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。
23	法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。
24	袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。
25	弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。
26	《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。
27	事发 时 大多数 受害者 就 在 袭击者 周围 。
28	袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 。
29	疑似 手动 引爆器 的 小型 装置 也 被 发现 。
30	内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 泄露 表示 愤怒 ， 这 妨碍 了 调查 工作 ， 调查 人员 需要 避免 引起 袭击者 共犯 的 警觉 。
31	她 要求 美方 不 继续 泄露 信息 。
32	情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正 不断 扩大 。
33	BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 无形中 摧毁 了 他们 的 调查 行动 及 受害者 目击者 的 自信 。 白厅 消息 人士 补充 道 ： ‘ 我们 深感 愤怒 ， 这种 行为 绝对 不能 接受 。 ’
34	第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。
35	后来 据 确认 物品 是 遗留 在 现场 的 衣物 。
36	曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。
37	事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。
38	附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。
39	部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。
40	首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。
41	安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。
42	后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。
43	各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。
44	女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。
45	政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林 群体 发动 种族 清洗 的 嫌疑 ， 惹来 非议 。
46	当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 ， 并 在 球场 周边 加强 安全 防护 措施 ， 且 比赛 中 ， 两队 球员 不约而同 地 系上 黑丝带 ， 表达 对此 事件 罹难者 的 哀悼 ；
47	在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 出席 开幕 演出 ， 并 透过 声明 表示 ： 「 对 我们 而言 ， 这 不是 演出 的 时机 。 」
48	而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万 英镑 作为 救助 基金 ， 其 关键字 「 ACITYUNITED 」 （ 团结 之 城 ） 与 相关 图文 衍伸 作品 ， 在 社交 网络 成为 大 话题 。
49	曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 演唱会 ， 虽然 事后 得知 妻儿 安然无恙 ， 不过 因为 该 事件 造成 的 伤亡 ， 球团 对于 有关 家庭 的 相关 问题 并未 表态 后续 的 意见 ， 但 在 事发 当晚 ， 主球场 阿提哈德 球场 就 被 当地 政府 指定 为 紧急 救难 中心 ， 协助 安顿 事件 中 的 伤员 者 。
50	英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 原本 预定 要 进行 的 夺冠 游街 庆祝 活动 取消 ， 并 将 原本 预定 作为 庆祝 的 资源 ， 投入 救助 与 赈灾 行列 ；
51	另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。
52	2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球比赛 。
53	亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」
54	唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。
55	翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。
56	事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。
57	唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。
58	亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。
59	5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 酷玩 乐团 、 小 贾斯汀 、 亚瑟小子 、 奈尔 · 霍兰 、 菲瑞 · 威廉斯 、 黑眼 豆豆 以及 接招 合唱团 ， 所 募得 资金 已 超过 250 万美元 。
60	多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙利 、 印度 、 伊朗 、 以色列 、 日本 、 肯亚 、 马来西亚 、 荷兰 、 挪威 、 巴勒斯坦 、 菲律宾 、 俄罗斯 、 新加坡 、 西班牙 、 瑞典 和 美国 。

### The annotator's annotation, run 1

I looked up the PropBank senses and the temporal and coreference guidance, but I did not finish checking every graph against the gold conventions, and some structures below are approximations. Several predicates I used are not in the PropBank lookups (临近, 致使-01 in some frames, 布告, 报称, 推特), so I marked them as -00 where the spec allows. The annotation is complete for all 60 sentences, but it is a best-effort draft, not a verified gold-standard result.

# ::snt 1
# sentence level graph:
(s1h / 举行-01
    :ARG0 (s1a / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :mod (s1s / 歌手 :mod (s1c / country :name (s1cn / name :op1 "美国"))))
    :ARG1 (s1y / 演唱会)
    :place (s1v / sports-facility
        :name (s1vn / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(consecutive
    :op1 (s2a / 临近-00 :ARG1 (s2b / 尾声 :part-of (s2y / 演唱会)) :aspect state)
    :op2 (s2c / 致使-01
        :ARG0 (s2d / 发生-01
            :ARG1 (s2e / 爆炸-01)
            :temporal (s2t / date-entity :timezone (s2tz / 时间 :mod (当地)) :time (h22m33)))
        :ARG2 (and
            :op1 (s2f / 死亡-01 :ARG1 (s2g / 人 :quant 23) :aspect performance)
            :op2 (s2h / 伤-01 :ARG1 (s2i / 人 :quant 119) :aspect performance)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(consecutive
    :op1 (s3a / 临近-00 :ARG1 (s3b / 尾声 :part-of (s3y / 演唱会 :mod (s3t / 巡回) :topic (s3n / cultural-activity :name (s3nn / name :op1 "危险" :op2 "女人")) :poss (s3g / individual-person :name (s3gn / name :op1 "格兰德")))) :aspect state)
    :op2 (s3c / 发生-01
        :ARG1 (s3d / 爆炸-01 :place (s3e / 区域 :mod (s3f / 体育场)))
        :temporal (s3h / date-entity :time (h22m33) :day (当晚)))
    :aspect performance)

# ::snt 4
# sentence level graph:
(and
    :op1 (s4a / 多达-00 :ARG1 (s4b / 观众 :mod (现场) :quant (s4q / 21000)) :aspect state)
    :op2 (s4c / 离开-01
        :ARG0 (s4d / 人士 :quant (很多) :mod (大批))
        :ARG1 (s4e / 体育场)
        :temporal (s4f / 时 :op1 (s4g / 事发-01))
        :aspect activity))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5a / 宣布-01
        :ARG0 (s5b / 警察 :mod (大 :op1 (s5c / 曼彻斯特)))
        :ARG1 (s5d / identity-91 :ARG1 (s5e / 事件) :ARG2 (s5f / 袭击-01 :mod (恐怖)))
        :aspect performance)
    :op2 (s5g / 认定-02
        :ARG0 s5b
        :ARG1 (s5h / 其)
        :ARG2 (s5i / 袭击-01 :ARG0-of? ))
    :aspect performance)

# ::snt 6
# sentence level graph:
(identity-91
    :ARG1 (s6a / 袭击-01 :mod (恐怖) :ARG1-of (s6b / 惨重-01 :degree (s6c / 最)) :mod (s6d / 死伤) :aspect state)
    :ARG2 (s6e / 袭击-01 :mod (首) :ord (ordinal-entity :value 1) :ARG1 (s6f / 英国))
    :mod (s6g / 也)
    :aspect state)

# ::snt 7
# sentence level graph:
(and
    :op1 (s7a / 声称-01
        :ARG0 (s7b / 警方)
        :ARG1 (s7c / 身亡-01 :ARG0 (s7d / 人 :quant 23) :place (s7e / 爆炸-01) :aspect performance))
    :op2 (s7f / 受伤-01 :ARG0 (s7g / 包括-01 :ARG1 (s7h / 人 :quant 59 :mod (s7i / 儿童 :mod (在内)))) :aspect performance))

# ::snt 8
# sentence level graph:
(包括-01
    :ARG0 (s8a / 者 :ARG1-of (s8b / 死-01))
    :ARG1 (s8c / 者 :ARG0-of (s8d / 袭击-01))
    :aspect state)

# ::snt 9
# sentence level graph:
(and
    :op1 (s9a / 派遣-01
        :ARG0 (s9b / 救护车 :mod (西北) :name? )
        :ARG1 (s9c / 辆 :quant 60 :unit (辆))
        :ARG2 (s9d / 赶往-01 :ARG1 (s9e / 现场))
        :aspect performance)
    :op2 (s9f / 护送-01 :ARG1 (s9g / 人 :quant 59) :ARG2 (s9h / 到-01 :ARG1 (s9i / 医院 :mod (当地))) :aspect performance)
    :op3 (s9j / 救治-01 :ARG1 (s9k / 者 :ARG1-of (s9l / 伤-01 :degree (s9m / 轻))) :place (s9n / 现场) :aspect performance))

# ::snt 10
# sentence level graph:
(受伤-01
    :ARG1 (s10a / individual-person :name (s10n / name :op1 "格兰德") :ARG1-of (identity-91 :ARG2 (歌手)))
    :polarity -
    :place (s10b / 事件)
    :aspect performance)

# ::snt 11
# sentence level graph:
(identity-91
    :ARG1 (s11a / individual-person
        :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
        :ARG1-of (s11i / identity-91 :ARG2 (s11x / 袭击者)))
    :ARG2 (s11b / 移民 :age 22 :mod (英国) :mod (中东) :mod (裔))
    :aspect state)

# ::snt 12
# sentence level graph:
(and
    :op1 (s12a / 出生-01 :ARG0 s11a :temporal (s12d / date-entity :year 1994) :place (s12b / 南部 :part-of (s12c / city :name (s12cn / name :op1 "曼彻斯特"))) :aspect performance)
    :op2 (s12e / 长大-01 :ARG0 s11a :place (s12f / 地区 :name (s12fn / name :op1 "华里" :op2 "区")) :aspect performance)
    :op3 (s12g / 住-01 :ARG0 s11a :ARG1 (s12h / city :name (s12hn / name :op1 "法尔洛菲德")) :aspect state)
    :op4 (s12i / 礼拜-00 :ARG0 (s12j / and :op1 s11a :op2 (s12k / 他 :refer-person 3rd :refer-number plural :ARG1-of (s12l / 弟兄-00)))
        :place (s12m / 清真寺 :name (s12mn / name :op1 "迪玆伯里")) :aspect activity)
    :op5 (s12n / 指-02 :ARG1 (s12o / 有 :ARG0 (s12p / 消息 :ARG1 (s12q / 父亲 :mod (保安) :ARG3-of (s12r / have-rel-role-91 :ARG2 (s12s / 他 :refer-person 3rd :refer-number plural)))) :aspect state))
    :aspect performance)

# ::snt 13
# sentence level graph:
(but-91
    :ARG1 (s13a / 否认-01
        :ARG0 (s13b / 礼拜者 :part-of (s13c / 寺 :poss (s13d / 寺)) :ARG0-of (s13e / 礼拜-00))
        :ARG1 (s13f / 说法 :mod (这 :refer-number singular)) :aspect performance)
    :ARG2 (s13g / 表示-01
        :ARG0 s13b
        :ARG1 (s13h / 知道-01 :ARG0 (s13i / 我们) :ARG1 (s13j / 他 :refer-person 3rd :refer-number singular) :polarity - :aspect state)
        :aspect performance))

# ::snt 14
# sentence level graph:
(and
    :op1 (s14a / 加入-01 :ARG0 (s14b / individual-person :name (s14n / name :op1 "阿比迪")) :ARG1 (s14c / 黑帮) :aspect performance)
    :op2 (s14d / 变成-01 :ARG1 s14b :ARG2 (s14e / 分子 :mod (激进)) :temporal (s14f / 近年) :aspect performance))

# ::snt 15
# sentence level graph:
(and
    :op1 (s15a / 支持-01 :ARG0 (s15b / 清真寺) :ARG1 (s15c / 反恐 :ARG1 (s15d / 恐)) :aspect performance)
    :op2 (s15e / 震惊-01 :ARG0 (s15f / 抱怨-01 :ARG0 (s15g / individual-person :name (s15gn / name :op1 "阿比迪")) :temporal (s15h / 当时)) :ARG1 (s15i / 负责人) :aspect performance)
    :op3 (s15j / 继续-01 :ARG0 s15g :ARG1 (s15k / 展现-01 :ARG0 s15g :ARG1 (s15l / 面目 :mod (仇恨))) :temporal (s15m / 后 :op1 (s15n / 布告)) :aspect performance)
    :temporal (s15o / date-entity :year 2015))

# ::snt 16
# sentence level graph:
(consecutive
    :op1 (s16a / 就读-01 :ARG0 (s16b / individual-person :name (s16n / name :op1 "阿比迪")) :ARG1 (s16c / 大学 :name (s16cn / name :op1 "索尔福德")) :temporal (s16d / date-entity :year 2014) :aspect performance)
    :op2 (s16e / 学习-01 :ARG0 s16b :ARG1 (s16f / 管理 :mod (工商)) :aspect activity)
    :op3 (s16g / 开除-01 :ARG1 s16b :temporal (s16h / 后) :aspect performance))

# ::snt 17
# sentence level graph:
(回到-01
    :ARG0 (s17a / 父母 :ARG1-of (have-rel-role-91 :ARG2 (s17b / individual-person :name (s17bn / name :op1 "阿比迪"))))
    :ARG1 (s17c / 国家 :name (s17cn / name :op1 "利比亚"))
    :temporal (s17d / 后 :op1 (s17e / 下台-01 :ARG1 (s17f / individual-person :name (s17fn / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))))
    :aspect performance)

# ::snt 18
# sentence level graph:
(and
    :op1 (s18a / 成为-01 :ARG1 (s18b / 重点 :mod (s18c / 调查-01 :ARG1 (s18d / 住处 :poss s18e) :ARG0 (s18f / 警察)) ) :place (s18g / 地方 :name (s18gn / name :op1 "法尔洛菲德")) :aspect state)
    :op2 (s18h / 利用-01 :ARG0 (s18i / 警察 :mod (武装)) :ARG1 (s18j / 炸药 :mod (遥控)) :aspect performance)
    :op3 (s18k / 破门-01 :ARG0 s18i :ARG1 (s18l / 房屋) :aspect performance))

# ::snt 19
# sentence level graph:
(and
    :op1 (s19a / 被捕-01 :ARG1 (s19b / individual-person :name (s19n / name :op1 "伊斯梅尔") :ARG1-of (have-rel-role-91 :ARG2 s18e :ARG3 (哥哥))) :place (s19c / 南部 :part-of (s19d / city :name (s19dn / name :op1 "曼彻斯特"))) :aspect performance)
    :op2 (s19e / 存在-01 :ARG1 (s19f / 关联 :ARG1 s19b :ARG2 (s19g / 案 :mod (袭击-01))) :aspect state))

# ::snt 20
# sentence level graph:
(and
    :op1 (s20a / 展开-01 :ARG0 (s20b / 警方) :ARG1 (s20c / 行动) :place (s20d / 地点 :quant 2 :mod (另外) :part-of (s20e / 南部 :part-of (s20f / city :name (s20g / name :op1 "曼彻斯特")))) :aspect performance)
    :op2 (s20h / 突袭-01 :ARG0 s20b :ARG1 (s20i / 住址 :quant 1 :place (s20j / 华里 :name (s20jn / name :op1 "华里" :op2 "区"))) :aspect performance)
    :op3 (s20k / 逮捕-01 :ARG0 s20b :ARG1 (s20l / 人士 :quant 3 :ARG1-of (s20m / 可能-01 :ARG2 (s20n / 支援-01 :ARG0 s20l :ARG1 (s20o / 网络 :mod (袭击-01)))) ) :aspect performance :modal-strength? ))

# ::snt 21
# sentence level graph:
(and
    :op1 (s21a / 报称-00 :ARG0 (s21b / 人员 :mod (一) :ARG0-of (s21c / 工作-01 :ARG1 (s21d / 社区 :mod (穆斯林)))) :ARG1 (s21e / 警告-01 :ARG0 (s21f / 他们 :refer-person 3rd :refer-number plural) :ARG1 (s21g / 人 :mod (英国)) :temporal (s21h / 前 :op1 (s21i / temporal-quantity :quant 5 :unit (年))) :aspect performance) :aspect performance)
    :op2 (s21j / 发表-01 :ARG0 (individual-person :name (s21jn / name :op1 "萨尔曼")) :ARG1 (s21k / 言论 :ARG1-of (s21l / 声援-00 :ARG2 (s21m / 分子 :mod (恐怖))))) :aspect performance)

# ::snt 22
# sentence level graph:
(but-91
    :ARG1 (s22a / 确定-01 :ARG0 (s22b / 机关 :mod (情报)) :ARG1 (s22c / 行事-01 :ARG0 (s22d / 者 :ARG0-of (s22e / 袭击-01)) :mod (单独)) :aspect performance)
    :ARG2 (s22f / 成员 :mod (网络 :mod (恐怖 :mod (主义))))
    :aspect performance)

# ::snt 23
# sentence level graph:
(and
    :op1 (s23a / 告诉-01 :ARG0 (s23b / individual-person :name (s23n / name :op1 "热拉德" :op2 "·" :op3 "科隆博") :ARG1-of (have-org-role-91 :ARG3 (部长 :mod (法国 :mod (内政))))) :ARG1 (s23c / 电视台 :name (s23cn / name :op1 "法国") ) :ARG2 (s23d / 回来-01 :ARG0 s23e :ARG2 (s23f / 国家 :name (s23fn / name :op1 "叙利亚"))) :aspect performance)
    :op2 (s23g / 有-01 :ARG0 (s23h / 联系 :mod (伊斯兰国 :mod (证实-01))) ) )

# ::snt 24
# sentence level graph:
(被捕-01
    :ARG0 (s24a / 当局 :place (s24b / country :name (s24bn / name :op1 "叙利亚")))
    :ARG1 (s24c / 人 :ARG1-of (have-rel-role-91 :ARG2 (s24d / individual-person :name (s24dn / name :op1 "萨尔曼")) :ARG3 (父亲)) :ARG1-of (have-rel-role-91 :ARG2 s24d :ARG3 (弟弟)))
    :temporal (s24e / date-entity :month 5 :day 23)
    :temporal (s24f / date-entity :month 5 :day 24)
    :aspect performance)

# ::snt 25
# sentence level graph:
(and
    :op1 (s25a / 怀疑-01 :ARG0 (s25b / 弟弟) :ARG1 (s25c / 策划-01 :ARG0 s25b :ARG1 (s25d / 袭击-01)) :place (s25e / country :name (s25f / name :op1 "叙利亚")) :aspect performance)
    :op2 (s25g / 接触-01 :ARG0 (s25h / 频繁) :ARG1 (s25i / individual-person :name (s25in / name :op1 "萨尔曼")) :aspect performance)
    :op3 (s25j / 熟知-01 :ARG0 s25b :ARG1 (s25k / 计划 :topic (s25l / 爆炸案 :mod (s25m / 竞技场 :name? )) ) :aspect state))

# ::snt 26
# sentence level graph:
(显示-01
    :ARG0 (s26a / 图片 :topic (s26b / 残片 :mod (s26c / 爆炸 :mod (简易 :mod (装置))) ) :ARG1-of (发表-01 :ARG0 (s26d / newspaper :name (s26dn / name :op1 "纽约" :op2 "时报")))
    :ARG1 (s26e / 藏-01 :ARG1 (s26f / 炸药 :part-of (s26g / 炸弹)) :place (s26h / 容器 :mod (金属 :mod (轻量级))) )
    :ARG2 (s26i / 藏-01 :ARG1 s26g :place (s26j / 夹克衫 :mod (黑色)) :ARG2? )
    :aspect performance)

# ::snt 27
# sentence level graph:
(发生-01
    :ARG1 (s27a / 受害者 :quant (很多) :ARG1-of (s27b / 大多数 :mod (大多数)) :place (s27c / 周围 :op1 (s27d / 袭击者)))
    :temporal (s27e / 时 :op1 (s27f / 事发-01))
    :aspect performance)

# ::snt 28
# sentence level graph:
(and
    :op1 (s28a / 掀翻-01 :ARG1 (s28b / 身躯 :poss s28c) :ARG0 (s28d / 冲击力 :mod (爆炸) :ARG0-of (爆炸-01)) :aspect performance)
    :op2 (s28e / 穿透-01 :ARG0 s28c :ARG1 (s28f / 大门 :ARG1-of (s28g / 进入-01 :ARG1 (s28h / 竞技场))) :aspect performance)
    :op3 (s28i / 暗示-01 :ARG1 (s28j / 藏-01 :ARG1 (s28k / 装置 :mod (爆炸)) :place (s28l / 背包) ) :mod (可能) :aspect state)
    :op4 (s28m / 推向-01 :ARG0 s28k :ARG1 (s28n / individual-person :name? ) :temporal (s28o / 时 :op1 (s28p / 爆炸-01))))

# ::snt 29
# sentence level graph:
(also? )

# ::snt 30
# sentence level graph:
(and
    :op1 (s30a / 表示-01 :ARG0 (s30b / individual-person :name (s30n / name :op1 "安珀" :op2 "·" :op3 "路德") :ARG1-of (have-org-role-91 :ARG3 (大臣 :mod (内政)))) :ARG1 (s30c / 愤怒-01 :ARG0 s30b :temporal (s30d / 内 :op1 (s30e / 数 :quant (s30f / 小时)) ) ) :aspect performance)
    :op2 (s30g / 泄露-01 :ARG0 (s30h / 信息) :ARG1 (s30i / 信息 :mod (绝密)) :place (s30j / 媒体 :mod (新闻)) :aspect performance)
    :op3 (s30k / 妨碍-01 :ARG0 s30g :ARG1 (s30l / 调查-01 :ARG0 (s30m / 人员 :mod (调查))) :aspect performance)
    :op4 (s30n / 避免-01 :ARG0 s30m :ARG1 (s30o / 引起-01 :ARG0 (s30p / 警觉 :mod (袭击者 :ARG0-of (s30q / 共犯)) ))))

# ::snt 31
# sentence level graph:
(要求-02
    :ARG0 (s31a / she :refer-person 3rd :refer-number singular)
    :ARG1 (s31b / 美方)
    :ARG2 (s31c / 泄露-01 :polarity - :ARG0 s31b :ARG1 (s31d / 信息) :aspect process)
    :aspect performance)

# ::snt 32
# sentence level graph:
(and
    :op1 (s32a / 认为-01 :ARG1 (s32b / 不利-01 :ARG1 (s32c / 行动 :topic (s32d / 调查) :ARG1-of (s32e / 成功-01 :ARG0 s32f)) :degree (s32g / 极其) ) :aspect state)
    :op2 (s32h / 表明-01 :ARG1 (s32i / 扩大-01 :ARG1 (s32j / 漏洞 :topic (s32k / 行动 :mod (安全 :poss (s32l / 美国 :poss-of?) ) ) :mod? ) :aspect performance)
    :aspect state)

# ::snt 33
# sentence level graph:
(报道-01
    :ARG0 (s33a / BBC :name? )
    :ARG1 (s33b / 表示-01 :ARG0 (s33c / 政府 :mod (英国)) :ARG1 (s33d / 愤怒-01) )
    :aspect performance)

# ::snt 34
# sentence level graph:
(and
    :op1 (s34a / 发现-01 :ARG0 (s34b / 警方) :ARG1 (s34c / 物品 :ARG1-of (s34d / 可疑-01)) :place (s34e / 花园 :name? ) :temporal (s34f / date-entity :day (第二天) :time (h13m32)) :aspect performance)
    :op2 (s34g / 出动-01 :ARG0 s34b :ARG1 (s34h / 小组 :mod (爆炸) :ARG0-of (s34i / 控制-01))) :aspect performance)

# ::snt 35
# sentence level graph:
(确认-01
    :ARG1 (s35a / 物品 :mod (遗留))
    :ARG2 (s35b / 衣物)
    :place (s35c / 现场)
    :aspect performance)

# ::snt 36
# sentence level graph:
(and
    :op1 (s36a / 提供-01 :ARG0 (s36b / 居民 :mod (曼彻斯特)) :ARG1 (s36c / 交通 :mod (免费)) :ARG2 (s36d / 民众 :ARG0-of? ) :temporal? )
    :op2 (s36e / 提供-01 :ARG0 (s36f / 公司 :mod (出租车)) :ARG1 (s36g / 住宿 :mod (免费)) :ARG2 s36d)
    :medium (s36h / social-media :name? ))

# ::snt 37
# sentence level graph:
(走散-00
    :ARG0 (s37a / 父母 :and? )
    :temporal (s37b / 后 :op1 (s37c / 事发-01))
    :place (s37d / 演唱会)
    :aspect performance)

# ::snt 38
# sentence level graph:
(and
    :op1 (s38a / 提供-01 :ARG0 (s38b / 酒店 :mod (附近)) :ARG1 (s38c / 庇护 ) :ARG2 (s38d / 儿童 :ARG1-of (走失-00)) :aspect performance)
    :op2 (s38e / 认领-00 :ARG0 (s38f / 父母) :ARG1 (s38g / 小孩) :place (s38h / 酒店) :aspect performance))

# ::snt 39
# sentence level graph:
(and
    :op1 (s39a / 暂停-01 :ARG1 (s39b / 服务 :poss (s39c / 维多利亚站 :name? )) :aspect performance)
    :op2 (s39d / 疏散-01 :ARG1 (s39e / 乘客) :aspect performance)
    :op3 (s39f / 关闭-01 :ARG1 (s39g / 车站) :temporal (s39h / 第二天) :aspect performance))

# ::snt 40
# sentence level graph:
(and
    :op1 (s40a / 称-01 :ARG0 (s40b / individual-person :name (s40n / name :op1 "特雷莎" :op2 "·" :op3 "梅") :ARG1-of (have-org-role-91 :ARG3 (首相))) :ARG1 (s40c / identity-91 :ARG1 (s40d / 事件) :ARG2 (s40e / 袭击-01 :mod (恐怖) :mod (骇人听闻))) :aspect performance)
    :op2 (s40f / 主持-01 :ARG0 s40b :ARG1 (s40g / 委员会 :mod (民事 :mod (紧急 :mod (情况)))) :temporal (s40h / 早上 :temporal-of (第二天)) :aspect performance))

# ::snt 41
# sentence level graph:
(and
    :op1 (s41a / 称-01 :ARG0 (s41b / individual-person :name (s41n / name :op1 "安迪" :op2 "·" :op3 "伯纳姆")) :ARG1 (s41c / identity-91 :ARG1 (s41d / 事件) :ARG2 (s41e / 行为 :mod (邪恶))) :aspect performance)
    :op2 (s41f / 致敬-01 :ARG0 s41b :ARG1 (s41g / 居民 :mod (当地) :ARG0-of (s41h / 帮助-01 :ARG1 (s41i / 受害者)) :and? ) :aspect performance))

# ::snt 42
# sentence level graph:
(宣布-01
    :ARG0 (s42a / individual-person :name (s42n / name :op1 "他"))
    :ARG1 (s42b / 举行-01 :ARG1 (s42c / 守夜 :mod (仪式 :mod? )) :place (s42d / 广场 :name (s42dn / name :op1 "阿尔伯特" :op2 "广场")) :temporal (s42e / 夜 :mod (晚上) :temporal-of (第二天)) :aspect performance)
    :aspect performance)

# ::snt 43
# sentence level graph:
(宣布-01
    :ARG0 (s43a / 党派 :mod (各大))
    :ARG1 (s43b / 暂停-01 :ARG1 (s43c / 活动 :mod (竞选) :topic (s43d / 大选 :mod (英国) :temporal (s43e / date-entity :year 2017)))) :aspect performance)

# ::snt 44
# sentence level graph:
(表达-01
    :ARG0 (s44a / individual-person :name (s44n / name :op1 "伊丽莎白" :op2 "二世") :ARG1-of (have-org-role-91 :ARG3 (女王)))
    :ARG1 (s44b / 同情 :degree (s44c / 最) :mod (深切))
    :ARG2 (s44d / 人 :ARG1-of (s44e / 影响-01 :ARG0 (s44f / 事件 :mod (可怕))))
    :aspect performance)

# ::snt 45
# sentence level graph:
(and
    :op1 (s45a / 发表-01 :ARG0 (s45b / 作家 :mod (政治 :mod (专栏))) :ARG1 (s45c / 推特 :ARG0-of? ) :temporal (s45d / 后 :op1 (s45e / 事发-01)) :aspect performance)
    :op2 (s45f / 称-02 :ARG0 s45b :ARG1 (s45g / 寻找-01 :ARG0 s45b :ARG1 (s45h / 方案 :mod (最终 :mod (解决))) :aspect process) :aspect performance)
    :op3 (s45i / 认为-01 :ARG0 (s45j / 人 :quant (部分)) :ARG1 (s45k / 有-01 :ARG0 (s45l / 推特) :ARG1 (s45m / 嫌疑 :ARG2-of? ) ) :aspect state)
    :op4 (s45n / 惹来-01 :ARG0 s45j :ARG1 (s45o / 非议) :aspect performance))

# ::snt 46
# sentence level graph:
(and
    :op1 (s46a / 开赛-01 :ARG0 (s46b / 决赛 :mod (欧霸杯) :mod (2017 :ord? ) :ARG1-of? :place (s46c / country :name (s46cn / name :op1 "瑞典"))) :temporal (s46d / 前) :aspect performance)
    :op2 (s46e / 举办-01 :ARG0 (s46f / 协会 :mod (欧洲 :mod (足球))) :ARG1 (s46g / 默哀 :ARG1-of? ) :aspect performance)
    :op3 (s46h / 加强-01 :ARG0 s46f :ARG1 (s46i / 措施 :mod (安全 :mod (防护)) :place (s46j / 周边 :part-of (s46k / 球场))) :aspect performance)
    :op4 (s46l / 系上-01 :ARG0 (s46m / 球员 :mod (两队)) :ARG1 (s46n / 黑丝带) :purpose (s46o / 哀悼-01 :ARG0 s46m :ARG1 (s46p / 罹难者 :ARG1-of (s46q / 事件)))) :aspect performance)
    :temporal? )

# ::snt 47
# sentence level graph:
(and
    :op1 (s47a / 声明-01 :ARG0 (s47b / 曼联) :ARG1 (s47c / 举办-01 :polarity - :ARG0 s47b :ARG1 (s47d / 游行 :mod (庆祝)) :condition? ) ) :aspect performance)
    :op2 (s47e / 决议-01 :ARG0 (s47f / 乐团 :mod (当地 :mod (瑞典))) :ARG1 (s47g / 取消-01 :ARG0 s47f :ARG1 (s47h / 出席-01 :ARG0 s47f :ARG1 (s47i / 演出 :mod (开幕)))) :aspect performance)
    :op3 (s47j / 表示-01 :ARG0 s47f :ARG1 (s47k / 时机 :polarity - :ARG1-of (s47l / 演出-01 :ARG1 (s47m / 演出))) :aspect state))

# ::snt 48
# sentence level graph:
(and
    :op1 (s48a / 献给-01 :ARG0 (s48b / 球会) :ARG1 (s48c / 奖杯) :ARG2 (s48d / city :name (s48dn / name :op1 "曼彻斯特" :op2 "市")) :temporal (s48e / 后 :op1 (s48f / 夺冠-01 :ARG0 s48b :place (s48g / 欧霸杯))) :aspect performance)
    :op2 (s48h / 捐出-01 :ARG0 (s48i / 俱乐部 :name? ) :ARG1 (s48j / 英镑 :quant 1000000 :unit (英镑)) :ARG2 (s48k / 基金) :aspect performance)
    :op3 (s48l / 成为-01 :ARG0 (s48m / 图文) :ARG1 (s48n / 话题 :mod (大)) :place (s48o / 网络 :mod (社交)) :aspect performance))

# ::snt 49
# sentence level graph:
(and
    :op1 (s49a / 震惊-01 :ARG0 (s49b / 事件 :mod (爆炸案)) :ARG1 (s49c / individual-person :name (s49n / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉") :ARG1-of (have-org-role-91 :ARG3 (总教练))) :aspect performance)
    :op2 (s49d / 参与-01 :ARG0 (s49e / 妻儿 :poss s49c) :ARG1 (s49f / 演唱会 :poss? ) :temporal (s49g / 当晚)  :aspect performance)
    :op3 (s49h / 安然无恙-01 :ARG1 s49e :aspect state)
    :op4 (s49i / 表态-01 :ARG0 (s49j / 球团) :ARG1 (s49k / 意见) :polarity - :aspect performance)
    :op5 (s49l / 指定-01 :ARG0 (s49m / 政府 :mod (当地)) :ARG1 (s49n2 / 球场 :name? ) :ARG2 (s49o / 中心 :mod (紧急 :mod (救难))) :aspect performance))

# ::snt 50
# sentence level graph:
(and
    :op1 (s50a / 拿下-01 :ARG0 (s50b / 切尔西 :name? ) :ARG1 (s50c / 总冠军 :mod (联赛)) :temporal (s50d / 前夕 :op1 (s50e / 开赛-01 :ARG1 (s50f / 决赛 :mod (足总杯)))) :aspect performance)
    :op2 (s50g / 取消-01 :ARG0 s50b :ARG1 (s50h / 游街 :mod (夺冠) :mod (庆祝-01)) :aspect performance)
    :op3 (s50i / 投入-01 :ARG0 s50b :ARG1 (s50j / 资源 :ARG1-of (s50k / 预定-01)) :ARG2 (s50l / 救助 :and? ) :aspect performance))

# ::snt 51
# sentence level graph:
(and
    :op1 (s51a / 取消-01 :ARG0 (s51b / 阿森纳 :name? ) :ARG1 (s51c / 直播 :ARG1-of (s51d / 举办-01 :place (s51e / 球场 :mod (酋长) :poss s51b))) :cause? )
    :op2 (s51f / 基于-01 :ARG0 s51b :ARG1 (s51g / 因素 :mod (安全))) )

# ::snt 52
# sentence level graph:
(成为-01
    :ARG0 (s52a / 球场 :mod (千禧) :topic (s52b / 决赛 :mod (2017 :mod? ) ))
    :ARG1 (s52c / 足球比赛 :ord (ordinal-entity :value 1) :ARG1-of? ) 
    :cause (s52d / 事件 :mod (此)) 
    :aspect state)

# ::snt 53
# sentence level graph:
(写道-01
    :ARG0 (s53a / individual-person :name (s53n / name :op1 "亚莉安娜"))
    :ARG1 (s53b / 心 :mod? :ARG1-of (碎-01 :ARG0 s53c))
    :place (s53c / Twitter :name? )
    :temporal (s53d / 后 :op1 (s53e / 事发-01))
    :aspect performance)

# ::snt 54
# sentence level graph:
(and
    :op1 (s54a / 确定-01 :ARG0 (s54b / 唱片 :mod (公司)) :ARG1 (s54c / 取消-01 :ARG1 (s54d / 演出 :mod (巡回 :mod (欧洲)) :mod? )) :temporal (s54e / 其后) :aspect performance)
    :op2 (s54f / 让-02 :ARG0 s54b :ARG1 s53a :ARG2 (s54g / 返回-01 :ARG0 s53a :ARG1 (s54h / 家 :poss s53a :place (s54i / state :name (s54j / name :op1 "美国" :op2 "佛罗里达" :op3 "州"))) ) :aspect performance)
    :op3 (s54k / 休息-01 :ARG0 s53a :ARG1 (s54l / 家) :aspect activity))

# ::snt 55
# sentence level graph:
(and
    :op1 (s55a / 抵-01 :ARG0 s53a :ARG1 (s55b / 州 :name (s55c / name :op1 "佛州")) :temporal (s55d / 翌日 :mod (下午)) :ARG1-of? :mode? :aspect performance)
    :op2 (s55e / 拍-02 :ARG0 (s55f / 媒体) :ARG1 (s55g / 神情 :mod (憔悴) :ARG1-of? ) :aspect performance))

# ::snt 56
# sentence level graph:
(发表-01
    :ARG0 s53a
    :ARG1 (s56a / 声明-01 :ARG0 s53a :ARG1 (s56b / 愿意-01 :ARG0 s53a :ARG1 (s56c / 支付-01 :ARG0 s53a :ARG1 (s56d / 费用 :mod (丧葬) :poss (s56e / 粉丝 :ARG1-of (s56f / 遇难-01))) :ARG2? )))
    :temporal (s56g / 后 :op1 (s56h / date-entity :quant 3 :unit (天)))
    :aspect performance)

# ::snt 57
# sentence level graph:
(宣布-01
    :ARG0 (s57a / 唱片 :mod (公司) :mod? ) 
    :ARG1 (s57b / 举行-01 :ARG1 (s57c / 演唱会 :mod (部分 :mod (欧洲 :mod (国家)))) :and? :manner (s57d / 照常) ) 
    :aspect performance)

# ::snt 58
# sentence level graph:
(宣布-01
    :ARG0 s53a
    :ARG1 (s58a / 重返-01 :ARG0 s53a :ARG1 (s58b / 地点 :mod (事故 :ARG0-of? ) :part-of (s58c / country :name (s58cn / name :op1 "英国" ) ) ) :ARG2 (s58d / city :name (s58dn / name :op1 "曼彻斯特")) :purpose (s58e / 举行-01 :ARG1 (s58f / 演唱会 :mod (公益) :name (s58g / name :op1 "One" :op2 "Love" :op3 "Manchester")))) 
    :temporal (s58h / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(and
    :op1 (s59a / 宣布-01 :ARG0 (s59b / 人 :quant? ) :ARG1 (s59c / 举行-01 :ARG1 (s59d / 演唱会 :mod (公益)) :place (s59e / 球场 :name (s59en / name :op1 "老" :op2 "特拉福德" :op3 "板球")) :temporal (s59f / date-entity :month 6 :day 4)) :temporal (s59g / date-entity :month 5 :day 30) :aspect performance)
    :op2 (s59h / 募得-00 :ARG0 (s59i / 艺人 :mod (共同 :mod (演出)) :ARG1-of? ) :ARG1 (s59j / 资金 :quant (超过-01 :ARG1 (s59k / 250 万美元 :quant 2500000 :unit (美元)))) :aspect performance))

# ::snt 60
# sentence level graph:
(表达-01
    :ARG0 (s60a / 国家 :quant (多) :mod (多国) :ARG0-of? )
    :ARG1 (s60b / 慰问-00 :ARG0 s60a :ARG1 (s60c / 事件 :ARG1-of? )) 
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1h)
               (document-creation-time :before s2c)
               (s2c :overlap s2d)
               (s1h :before s2a)
               (s2c :after s1h)
               (document-creation-time :before s3c)
               (s3c :after s2c)
               (document-creation-time :before s5g)
               (s5g :after s3c)
               (document-creation-time :before s10a)
               (s10a :after s5g))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s2c)
            (author :full-affirmative s3c)
            (author :full-affirmative s5g)
            (author :full-affirmative s12h)
            (author :full-negative s10a)
            (author :full-negative s13h)
            (author :neutral-affirmative s20m)
            (author :neutral-affirmative s25a)
            (author :neutral-affirmative s28i)
            (author :full-negative s31c)
            (author :full-negative s47c)
            (author :full-negative s47k))
    :coref ((s1a :same-entity s3g)
            (s3g :same-entity s10a)
            (s10a :same-entity s53a)
            (s53a :same-entity s54g)
            (s11a :same-entity s12a)
            (s12a :same-entity s14b)
            (s14b :same-entity s15g)
            (s15g :same-entity s16b)
            (s16b :same-entity s17a)
            (s17a :same-entity s18e)
            (s19b :subset-of s18e)
            (s21jn :same-entity s25i)
            (s30b :same-entity s31b)
            (s40b :same-entity s44a)
            (s41b :same-entity s44a)))

### The annotator's annotation, run 2

I checked the PropBank senses and the guideline examples I need. The guideline search returned few matches for Chinese constructions, so I relied mainly on the specification and notes. Here is the annotation.

# ::snt 1
# sentence level graph:
(s1h / 举行-01
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :mod (s1g / 歌手
            :mod (s1c / country :name (s1n2 / name :op1 "美国"))))
    :ARG1 (s1y / 演唱会)
    :place (s1a / sports-facility
        :name (s1n3 / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2c / and
    :op1 (s2a / 临近-01
        :ARG0 (s2m / 演唱会)
        :ARG1 (s2b / 尾声)
        :aspect state)
    :op2 (s2h / have-reason-91
        :ARG1 (s2d / and
            :op1 (s2e / 死亡-01
                :ARG1 (s2f / 人 :quant 23)
                :aspect performance)
            :op2 (s2g / 伤-01
                :ARG1 (s2i / 人 :quant 119)
                :aspect performance))
        :ARG2 (s2j / 爆炸-01
            :temporal (s2t / date-entity
                :time (h22m33)
                :timezone (s2z / 时间 :mod (当地)))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 临近-01
        :ARG0 (s3y / 演唱会
            :mod (s3w / 巡回)
            :mod (s3d / event :name (s3n / name :op1 "危险" :op2 "女人"))
            :possessor (s3p / individual-person
                :name (s3pn / name :op1 "格兰德")))
        :ARG1 (s3e / 尾声)
        :aspect state)
    :op2 (s3c / 爆炸-01
        :place (s3r / 区域 :part-of (s3g / 体育场))
        :temporal (s3t / date-entity :day (当晚) :time (h22m33))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4q / 观众 :mod (现场) :quant 21000 :unit (人))
    :op2 (s4b / 离开-01
        :ARG0 (s4p / 人士 :quant (很多))
        :ARG1 (s4c / 体育场)
        :temporal (s4e / 时 :op1 (s4f / 事发-01 :aspect performance))
        :aspect activity)
    :op3 (s4d / 聚集-01
        :ARG0 s4p
        :place (s4g / 大堂)
        :purpose (s4h / 购买-01
            :ARG0 s4p
            :ARG1 (s4i / 纪念品)
            :aspect process))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 宣布-01
        :ARG0 (s5p / 警察
            :mod (s5r / local-region
                :name (s5n / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5e / 事件)
        :ARG2 (s5x / 袭击-01 :mod (恐怖) :aspect performance)
        :aspect performance)
    :op2 (s5c / 认定-02
        :ARG0 s5p
        :ARG1 s5e
        :ARG2 (s5y / 攻击-01 :mod (自杀) :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / identity-91
        :ARG1 (s6t / thing :refer-number singular :refer-person 3rd)
        :ARG2 (s6x / 袭击-01
            :mod (恐怖)
            :place (s6k / country :name (s6kn / name :op1 "英国"))
            :ARG1-of (have-degree-91
                :ARG2 (惨重-01 :ARG1 (死伤))
                :ARG3 (最))
            :range (以来 :op1 (s6i / incident
                :name (s6in / name :op1 "伦敦" :op2 "七七" :op3 "爆炸案")))
            :aspect performance)
        :aspect state)
    :op2 (s6c / identity-91
        :ARG1 s6t
        :ARG2 (s6z / 袭击-01
            :mod (恐怖)
            :ord (ordinal-entity :value 1)
            :place (s6n / city :name (s6nn / name :op1 "曼彻斯特"))
            :range (以来 :op1 (s6f / 策动-01
                :ARG0 (s6o / armed-organization
                    :name (s6on / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                :ARG1 (s6g / 爆炸-01 :aspect performance)
                :temporal (s6y / date-entity :year 1996)
                :aspect performance)))
        :mod (也)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 声称-01
        :ARG0 (s7p / 警方)
        :ARG1 (s7c / 身亡-01
            :ARG0 (s7d / 人 :quant 23)
            :temporal (s7m / 中 :op1 (s7x / 爆炸-01 :aspect performance))
            :aspect performance)
        :aspect performance)
    :op2 (s7g / 受伤-01
        :ARG0 (s7h / 人 :quant 59
            :mod (另)
            :ARG0-of (s7j / 包括-01
                :ARG1 (s7i / 儿童)
                :aspect state))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / 包括-01
    :ARG0 (s8a / 者 :ARG0-of (s8d / 死-01 :aspect performance))
    :ARG1 (s8b / 者 :ARG0-of (s8e / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 派遣-01
        :ARG0 (s9svc / 服务 :mod (救护车) :mod (西北))
        :ARG1 (s9ka / 救护车 :quant 60 :unit (辆))
        :ARG2 (s9c / 赶往-01
            :ARG0 s9ka
            :ARG1 (s9x / 现场))
        :aspect performance)
    :op2 (s9d / 护送-01
        :ARG0 s9svc
        :ARG1 (s9e / 人 :quant 59)
        :goal (s9f / 医院 :mod (当地))
        :aspect performance)
    :op3 (s9g / 救治-01
        :ARG0 s9svc
        :ARG1 (s9h / 者
            :ARG0-of (s9i / 受伤-01 :mod (轻) :aspect performance))
        :place s9x
        :aspect performance)
    :op4 (s9j / identity-91
        :ARG1 (s9k / 人 :quant 12
            :part-of (s9l / 者 :ARG0-of (s9m / 受伤-01 :aspect state)))
        :ARG2 (s9n / 儿童 :age (s9o / 以下 :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / 受伤-01
    :ARG0 (s10p / individual-person
        :name (s10n / name :op1 "格兰德")
        :mod (s10g / 歌手))
    :temporal (s10e / 中 :op1 (s10f / 事件))
    :mod (并)
    :polarity -
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 认定-02
        :ARG0 (s11c / 警方)
        :ARG1 (s11d / 者 :ARG0-of (s11e / 袭击-01 :aspect performance))
        :ARG2 (s11x / individual-person
            :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :mod (s11m / 移民
                :age 22
                :mod (s11q / country :name (s11qn / name :op1 "英国"))
                :mod (s11r / world-region :name (s11rn / name :op1 "中东"))))
        :aspect performance)
    :op2 (s11f / 引起-01
        :ARG0 (s11t / person :refer-person 3rd :refer-number singular)
        :ARG1 (s11g / 注意-01
            :ARG0 (s11h / 部门 :mod (情报))
            :ARG1 s11t
            :aspect state)
        :mod (已)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 出生-01
        :ARG0 (s12p / person :refer-person 3rd :refer-number singular)
        :place (s12c / 南部 :part-of (s12d / city :name (s12dn / name :op1 "曼彻斯特")))
        :ARG1 (s12e / 家庭
            :mod (s12f / country :name (s12fn / name :op1 "利比亚"))
            :mod (s12g / 穆斯林))
        :temporal (s12h / date-entity :year 1994)
        :aspect performance)
    :op2 (s12i / 长大-01
        :ARG0 s12p
        :place (s12j / 区 :mod (华里)) 
        :aspect performance)
    :op3 (s12k / 住-01
        :ARG0 s12p
        :ARG1 (s12l / individual-person :name (s12ln / name :op1 "法尔洛菲德"))
        :aspect state)
    :op4 (s12m / 礼拜-00
        :ARG0 (s12n / and
            :op1 (s12o / individual-person :name (s12on / name :op1 "萨尔曼"))
            :op2 (s12q / 弟兄 :possessor s12p))
        :place (s12r / 清真寺 :name? )
        :mod (常)
        :aspect habitual)
    :op5 (s12s / 指-02
        :ARG0 (s12t / 消息)
        :ARG1 (s12u / identity-91
            :ARG1 (s12v / 父亲 :possessor (s12w / 者 :ARG0-of (s12x / 保安-00)) :possessor s12n)
            :ARG2 (s12y / 常客 :possessor (s12z / 清真寺)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13x / implicit-predicate)
    :ARG2 (s13b / and
        :op1 (s13c / 否认-01
            :ARG0 (s13p / 者 :ARG0-of (s13q / 礼拜-00) :possessor (s13r / 寺))
            :ARG1 (s13d / 说法 :mod (这 :refer-number singular))
            :aspect performance)
        :op2 (s13e / 表示-01
            :ARG0 s13p
            :ARG1 (s13f / and
                :op1 (s13g / 知道-01
                    :ARG0 (s13h / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13i / identity-91
                        :ARG1 (s13j / person :refer-person 3rd :refer-number singular)
                        :ARG2 (s13k / umr-unknown))
                    :polarity -
                    :aspect state)
                :op2 (s13l / 见-01
                    :ARG0 s13h
                    :ARG1 s13j
                    :mod (都)
                    :polarity -
                    :aspect performance)))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 加入-01
        :ARG0 (s14p / individual-person :name (s14n / name :op1 "阿比迪"))
        :ARG1 (s14c / 黑帮)
        :aspect performance)
    :op2 (s14d / 变成-01
        :ARG1 s14p
        :ARG2 (s14e / 分子 :mod (激进))
        :temporal (s14f / 近年来)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-00
        :ARG0 (s15c / 清真寺)
        :ARG1 (s15d / and
            :op1 (s15e / 支持-01 :ARG1 (s15g / 反-01 :ARG1 (恐)))
            :op2 (s15f / 尊严 :mod (生命)))
        :temporal (s15h / date-entity :year 2015)
        :aspect performance)
    :op2 (s15i / 震惊-01
        :ARG0 (s15j / 抱怨-01
            :ARG0 (s15k / individual-person :name (s15kn / name :op1 "阿比迪"))
            :temporal (s15m / 当时))
        :ARG1 (s15o / 负责人)
        :aspect performance)
    :op3 (s15p / 继续-01
        :ARG0 (s15q / individual-person :name (s15qn / name :op1 "阿比迪"))
        :ARG1 (s15r / 展现-01
            :ARG0 s15q
            :ARG1 (s15s / 面目 :mod (仇恨))
            :aspect performance)
        :temporal (s15t / 后 :op1 (s15u / 布告-00 :aspect performance))
        :aspect activity))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 就读-01
        :ARG0 (s16p / individual-person :name (s16n / name :op1 "阿比迪"))
        :ARG1 (s16c / 大学 :name? )
        :temporal (s16d / date-entity :year 2014)
        :aspect performance)
    :op2 (s16e / 学习-01
        :ARG0 s16p
        :ARG1 (s16f / 管理 :mod (工商))
        :aspect activity)
    :op3 (s16g / 开除-01
        :ARG1 s16p
        :temporal (s16h / 后)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / 回到-01
    :ARG0 (s17p / 父母)
    :ARG1 (s17b / 国家 :name (s17n / name :op1 "利比亚") :mod? )
    :temporal (s17c / 后 :op1 (s17d / 下台-01 :ARG0 (s17e / individual-person :name (s17en / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲")) :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 成为-01
        :ARG1 (s18c / 住处 :possessor (s18p / individual-person :name (s18pn / name :op1 "阿贝迪")) :place (s18d / city :name (s18dn / name :op1 "法尔洛菲德")))
        :ARG2 (s18e / 重点 :mod (调查-01 :ARG1 (s18f / 警察)))
        :aspect performance)
    :op2 (s18g / 利用-01
        :ARG0 (s18h / 警察 :mod (武装))
        :ARG1 (s18i / 遥控 :mod? )
        :instrument (s18j / 炸药 :mod (遥控))
        :purpose (s18k / 破门-01
            :ARG0 s18h
            :ARG1 (s18l / 房屋)
            :path (s18m / 进入-01 :ARG0 s18h :ARG1 s18l :aspect performance))
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 被捕-01
        :ARG0 (s19c / individual-person :name (s19cn / name :op1 "伊斯梅尔") :mod (哥哥 :possessor (s19p / individual-person :name (s19pn / name :op1 "阿贝迪"))) :age 23)
        :place (s19d / 南部 :part-of (s19e / city :name (s19en / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19f / 存在-01
        :ARG0 (s19g / person :refer-person 3rd :refer-number singular)
        :ARG1 (s19h / 关联 :mod? )
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 展开-01
        :ARG0 (s20c / 警方)
        :ARG1 (s20d / 行动)
        :place (s20e / 地点 :mod (两 ) :mod (另外) :part-of (s20f / 南部 :part-of (s20g / city :name (s20gn / name :op1 "曼彻斯特"))))
        :mod (还)
        :aspect performance)
    :op2 (s20h / 突袭-01
        :ARG0 s20c
        :ARG1 (s20i / 住址 :place (s20j / 区 :mod (华里)) :mod (一个))
        :aspect performance)
    :op3 (s20k / 逮捕-01
        :ARG0 s20c
        :ARG1 (s20l / 人士 :quant 3 :unit (名) :ARG1-of (s20m / identity-91 :ARG2 (s20n / 人士 :mod (支援) ...)))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / 报称-00
    :ARG0 (s21b / 人士 :mod (穆斯林) :mod (社区) :mod (工作))
    :ARG1 (s21c / 警告-01
        :ARG0 (s21d / person :refer-person 3rd :refer-number plural)
        :ARG1 (s21e / 人 :mod (英国))
        :ARG2 (s21f / 发表-01
            :ARG0 (s21g / individual-person :name (s21gn / name :op1 "萨尔曼"))
            :ARG1 (s21h / 言论 :mod (声援) :topic (恐怖 分子))
            :aspect performance)
        :temporal (s21i / 前 :op1 (s21j / temporal-quantity :quant 5 :unit (年)))
        :aspect performance)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / 声称-01
    :ARG0 (s22b / 情报)
    :ARG1 (s22c / 回过-01
        :ARG0 (s22d / individual-person :name (s22dn / name :op1 "他"))
        :ARG1 (s22e / 叙利亚)
        :mod (最近)
        :mod (可能)
        :aspect performance)
    :temporal (s22f / 后 :op1 (s22g / 浮现-01 :ARG0 s22b :aspect performance))
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 告诉-01
        :ARG0 (s23c / individual-person :name (s23cn / name :op1 "热拉德" :op2 "·" :op3 "科隆博") :mod (部长 :mod (内政) :mod (法国)))
        :ARG1 (s23d / 回来-01
            :ARG0 (s23e / individual-person :name (s23en / name :op1 "萨尔曼"))
            :ARG1 (s23f / country :name (s23fn / name :op1 "叙利亚"))
            :aspect performance)
        :ARG2 (s23g / 电视台 :mod (法国)))
    :op2 (s23h / 有-01
        :ARG0 s23e
        :ARG1 (s23i / 联系 :mod (已 证实) :ARG1 (s23j / 伊斯兰国)))
    :aspect performance)
    
# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 逮捕-01
        :ARG0 (s24c / 叙利亚 :mod (当局))
        :ARG1 (s24d / 父亲 :possessor (s24e / individual-person :name (s24en / name :op1 "袭击者")) :mod (袭击者 :ARG0-of (s24f / 袭击-01)))
        :temporal (s24g / date-entity :month 5 :day 23)
        :aspect performance)
    :op2 (s24h / 逮捕-01
        :ARG1 (s24i / 弟弟 :possessor s24e)
        :temporal (s24j / date-entity :month 5 :day 24)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 怀疑-01
        :ARG0 (s25c / 弟弟)
        :ARG1 (s25d / 策划-01
            :ARG0 s25c
            :ARG1 (s25e / 袭击-01 :place (s25f / 叙利亚))
            :aspect performance)
        :aspect state)
    :op2 (s25g / 接触-01
        :ARG0 s25c
        :ARG1 (s25h / individual-person :name (s25hn / name :op1 "萨尔曼"))
        :frequency (s25i / 频繁)
        :aspect activity)
    :op3 (s25j / 熟知-01
        :ARG0 s25c
        :ARG1 (s25k / 计划 :mod (爆炸案 :name? ) :topic (s25l / arena :name (s25ln / name :op1 "曼彻斯特" :op2 "竞技场")))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / 显示-01
    :ARG0 (s26b / 图片 :topic (s26c / 残片 :mod (简易 爆炸装置)) :source (s26d / 《 纽约时报 》))
    :ARG1 (s26e / 藏-01
        :ARG0 (s26f / 炸药)
        :ARG1 (s26g / 金属 :mod (轻量级) :part-of (s26h / 容器))
        :place (s26i / 藏于 :mod? )
        :aspect state)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27a / 就-01
    :ARG1 (s27b / 受害者 :quant (大多数) :ARG1-of (s27c / 受害-01) :temporal (s27d / 事发-01 :aspect performance))
    :location? 
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 掀翻-01
        :ARG0 (s28c / 爆炸-01 :aspect performance)
        :ARG1 (s28d / individual-person :name (s28dn / name :op1 "袭击者")))
    :op2 (s28e / 穿透-01
        :ARG0 s28d
        :ARG1 (s28f / 大门 :ARG0-of (s28g / 进入-01 :ARG1 (s28h / 竞技场))))
    :op3 (s28i / 暗示-01
        :ARG0 (s28j / 爆炸装置 :mod? )
        :ARG1 (s28k / 藏-01
            :ARG0 (s28l / 爆炸装置)
            :place (s28m / 背包)
            :aspect state)
        :modal? (s28n / 可能)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / 发现-01
    :ARG1 (s29b / 装置 :mod (手动 引爆器 :mod? ) :mod (小型) :mod (疑似))
    :mod (也)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 表示-01
        :ARG0 (s30c / individual-person :name (s30cn / name :op1 "安珀" :op2 "·" :op3 "路德") :mod (内政 大臣))
        :ARG1 (s30d / 愤怒-01
            :ARG0 s30c
            :ARG1 (s30e / 泄露-01
                :ARG1 (s30f / 信息 :mod (绝密) :topic (s30g / individual-person :name (s30gn / name :op1 "阿贝迪")))
                :temporal (s30h / 数 :op1? (s30i / 小时 ) :temporal (s30j / 案发)) ...
                :aspect performance)
            :aspect state))
    :op2 (s30k / 妨碍-01
        :ARG0 s30e
        :ARG1 (s30l / 调查-01 :ARG0 (s30m / 调查 :mod (工作)))
        :aspect performance)
    :op3 (s30n / 避免-01
        :ARG0 (s30o / 调查 :mod (人员))
        :ARG1 (s30p / 引起-01 :ARG0 s30o :ARG1 (s30q / 警觉 :possessor (s30r / 袭击者 :ARG0-of (s30s / 袭击-01))) :aspect performance)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / 要求-02
    :ARG0 (s31b / individual-person :name (s31bn / name :op1 "安珀" :op2 "·" :op3 "路德"))
    :ARG1 (s31c / 继续-01
        :polarity -
        :ARG0 (s31d / 美方)
        :ARG1 (s31e / 泄露-01 :ARG0 s31d :ARG1 (s31f / 信息) :aspect activity)
        :aspect state)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / 认为-01
    :ARG0 (s32b / 人 :quant (很多) :mod? )
    :ARG1 (s32c / 不利-01
        :ARG1 (s32d / 行为 :mod (背叛) :ARG1-of (s32e / 取得-01 :ARG0 (s32f / 行为 :mod (官员 ...)))) 
        :degree intensifier
        :ARG2 (s32g / 调查-01 :mod (国际) :ARG0 (s32h / 行动 ) :aspect performance)
        :aspect state)
    :ARG2 (s32i / 表明-01
        :ARG1 (s32j / 漏洞 :part-of (s32k / 安全 :topic (s32l / 美国 行动) ) :mod (扩大-01 ... ))
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / 报道-01
    :ARG0 (s33b / BBC)
    :ARG1 (s33c / 表示-01
        :ARG0 (s33d / 政府 :mod (英国))
        :ARG1 (s33e / 愤怒-01 :ARG0 s33d :aspect state)
        :temporal (s33f / 后 :op1 (s33g / 展示-01 :ARG0 (s33h / 报纸 :mod (美国)) :ARG1 (s33i / 照片 :topic (s33j / 现场 :topic (s33k / 爆炸案))) :aspect performance)))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 发现-01
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品 :mod (可疑-01))
        :location (s34e / 花园 :mod (座堂))
        :temporal (s34f / date-entity :dayperiod (傍晚) :time (h13m32)
             :temporal (s34g / 第二天)) 
        :aspect performance)
    :op2 (s34h / 出动-01
        :ARG0 s34c
        :ARG1 (s34i / 小组 :mod (爆炸 控制))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 确认-01
    :ARG1 (s35b / 物品 :ARG1-of (s35c / identity-91 :ARG2 (s35d / 衣物 :ARG1-of (s35e / 遗留-01 :location (s35f / 现场)))))
    :temporal (s35g / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 提供-01
        :ARG0 (s36c / and :op1 (s36d / 居民 :mod (曼彻斯特)) :op2 (s36e / 公司 :mod (出租车)))
        :ARG1 (s36f / and :op1 (s36g / 交通 :mod (免费)) :op2 (s36h / 住宿 :mod (免费)))
        :ARG2 (s36i / 民众 :ARG0-of (s36j / 滞留-01 :location (s36k / 演唱会)))
        :instrument (s36l / Twitter :name (s36m / name :op1 "Twitter"))
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37a / 走散-01
    :ARG0 (s37b / and :op1 (s37c / 父母) :op2 (s37d / 孩子))
    :location (s37e / 演唱会)
    :temporal (s37f / 后 :op1 (s37g / 事发-01 :aspect performance))
    :mod (许多)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 提供-01
        :ARG0 (s38c / 酒店 :mod (附近) :mod (一家))
        :ARG1 (s38d / 庇护-01 :ARG0 s38c :ARG1 (s38e / 儿童 :ARG0-of (s38f / 走失-01)))
        :ARG2 s38e
        :aspect performance)
    :op2 (s38g / 带到-01
        :ARG0 (s38h / 警方)
        :ARG1 (s38i / 父母 )
        :goal (s38j / 酒店)
        :purpose (s38k / 认领-01 :ARG0 s38i :ARG1 (s38l / 小孩))
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39b / 暂停-01
        :ARG1 (s39c / 服务 :mod (维多利亚站) :location (s39d / 竞技场 :mod? ) :part-of (s39e / 地处)) 
        :mod (部分)
        :aspect performance)
    :op2 (s39f / 疏散-01
        :ARG1 (s39g / 乘客)
        :aspect performance)
    :op3 (s39h / 关闭-01
        :ARG1 (s39i / 车站)
        :temporal (s39j / 第二天)
        :aspect state))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 称-01
        :ARG0 (s40c / individual-person :name (s40cn / name :op1 "特雷莎" :op2 "·" :op3 "梅") :mod (首相))
        :ARG1 (s40d / identity-91
            :ARG1 (s40e / 事件)
            :ARG2 (s40f / 袭击-01 :mod (恐怖) :ARG1-of (s40g / 骇人听闻-01) :aspect performance))
        :aspect performance)
    :op2 (s40h / 主持-01
        :ARG0 s40c
        :ARG1 (s40i / 委员会 :mod (民事 紧急 情况))
        :temporal (s40j / 第二天 :mod (早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 称-01
        :ARG0 (s41c / individual-person :name (s41cn / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41d / identity-91
            :ARG1 (s41e / 事件)
            :ARG2 (s41f / 行为 :mod (邪恶)))
        :aspect performance)
    :op2 (s41g / 致敬-01
        :ARG0 s41c
        :ARG1 (s41h / and :op1 (s41i / 居民 :mod (当地) :ARG0-of (s41j / 帮助-01 :ARG1 (s41k / 受害者))) :op2 (s41l / 企业)))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01
    :ARG0 (s42b / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01
        :ARG0 s42b
        :ARG1 (s42d / 仪式 :mod (守夜))
        :place (s42e / 广场 :name (s42en / name :op1 "阿尔伯特"))
        :temporal (s42f / 晚上 :mod (第二天))
        :aspect performance)
    :temporal (s42g / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / 宣布-01
    :ARG0 (s43b / 党派 :mod (各大))
    :ARG1 (s43c / 暂停-01
        :ARG1 (s43d / 活动 :mod (竞选) :topic (s43e / 大选 :mod (英国) :temporal (s43f / date-entity :year 2017)))
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 表达-01
    :ARG0 (s44b / individual-person :name (s44bn / name :op1 "伊丽莎白" :op2 "二世") :mod (女王))
    :ARG1 (s44c / 同情)
    :ARG2 (s44d / 人 :ARG2-of? )
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45c / 作家 :mod (政治 专栏))
        :ARG1 (s45d / 推特)
        :temporal (s45e / 后 :op1 (s45f / 事发-01 :aspect performance))
        :aspect performance)
    :op2 (s45g / 称-02
        :ARG0 s45c
        :ARG1 (s45h / 需要-02
            :ARG0 s45c
            :ARG2 (s45i / 寻找-01 :ARG0 s45c :ARG1 (s45j / 方案 :mod (最终 解决)) :aspect process))
        :aspect performance)
    :op3 (s45k / 认为-01
        :ARG0 (s45l / 人)
        :ARG1 (s45m / 有-01 :ARG0 (s45n / 推特 :mod (这条)) :ARG1 (s45o / 嫌疑 :topic (s45p / 煽动-01 :ARG0 s45n :ARG1 (s45q / 种族 清洗 :topic (s45r / 群体 :mod (穆斯林) :part-of? )))) )
        :aspect state)
    :op4 (s45s / 惹-02
        :ARG0 s45n
        :ARG1 (s45t / 非议)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 开赛-01
        :ARG0 (s46c / team :name (s46cn / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部"))
        :ARG1 (s46d / 比赛 :mod (2017 年 欧霸杯 决赛 ) :topic (s46e / 荷兰 阿贾克斯))
        :temporal (s46f / 前)
        :aspect performance)
    :op2 (s46g / 举办-01
        :ARG0 (s46h / 欧洲 足球 协会)
        :ARG1 (s46i / 仪式 :mod (默哀))
        :temporal (s46j / 为此)
        :aspect performance)
    :op3 (s46k / 加强-01
        :ARG0 s46h
        :ARG1 (s46l / 措施 :mod (安全 防护))
        :location (s46m / 周边 :part-of (s46n / 球场))
        :aspect performance)
    :op4 (s46o / 系-03
        :ARG0 (s46p / 球员 :mod (两队))
        :ARG1 (s46q / 黑丝带)
        :aspect performance)
    :op5 (s46r / 表达-01
        :ARG0 s46p
        :ARG1 (s46s / 哀悼 :topic (s46t / 罹难者 :ARG1-of (s46u / 事件 ...)))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47c / 曼联)
        :ARG1 (s47d / 不 举办 :ARG0? )
        :condition (s47e / 夺冠-01 :ARG0 s47c :aspect performance)
        :aspect performance)
    :op2 (s47f / 取消-01
        :ARG0 (s47g / 乐团 :mod (当地) :mod (瑞典))
        :ARG1 (s47h / 出席-01 :ARG0 s47g :ARG1 (s47i / 演出 :mod (开幕)) :aspect performance)
        :temporal (s47j / 后 :op1 (s47k / 获知-01 :ARG0 s47g :ARG1 (s47l / 爆炸 事件)) :aspect performance)
        :aspect performance)
    :op3 (s47m / 表示-01
        :ARG0 s47g
        :ARG1 (s47n / 时机 :mod (演出) :ARG1-of (s47o / identity-91 :polarity - :ARG2? ) :mod (这)))
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献给-01
        :ARG0 (s48c / 球会)
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / 城市 :name (s48en / name :op1 "曼彻斯特市"))
        :temporal (s48f / 后 :op1 (s48g / 夺冠-01 :ARG0 (s48h / 球会 :mod (曼联)) :aspect performance))
        :aspect performance)
    :op2 (s48i / 捐出-01
        :ARG0 (s48j / 俱乐部 :mod (曼彻斯特城 足球 ) :mod (同城 劲旅))
        :ARG1 (s48k / 英镑 :quant 1000000 :unit (英镑))
        :purpose? (s48l / 救助-01 :ARG1 (s48m / 基金))
        :aspect performance)
    :op3 (s48n / 成为-01
        :ARG1 (s48o / 关键字 :name? )
        :ARG2 (s48p / 话题 :mod (大))
        :location (s48q / 网络 :mod (社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / 震惊-01
        :ARG0 (s49c / 听闻-01 :ARG0 (s49d / individual-person :name (s49dn / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")) :ARG1 (s49e / 爆炸案)) :aspect state)
    :op2 (s49f / 参与-01
        :ARG0 (s49g / 妻儿 :possessor (s49h / individual-person :name (s49hn / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")))
        :ARG1 (s49i / 演唱会 :mod (当晚) :possessor (s49j / individual-person :name (s49jn / name :op1 "亚莉安娜")))
        :aspect performance)
    :op3 (s49k / 安然无恙-01 :ARG1 (s49l / 妻儿) :aspect state))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 开赛-01
        :temporal (s50c / 前夕)
        :ARG1 (s50d / 总决赛 :name (s50dn / name :op1 "英格兰" :op2 "足总杯")))
    :op2 (s50e / 取消-01
        :ARG0 (s50f / team :name (s50fn / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部"))
        :ARG1 (s50g / 游街 :mod (夺冠) :mod (庆祝 活动 ))
        :aspect performance)
    :op3 (s50h / 投入-01
        :ARG0 s50f
        :ARG1 (s50i / 资源 :mod (庆祝))
        :ARG2 (s50j / 救助 :mod? (赈灾))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 取消-01
    :ARG0 (s51b / team :name (s51bn / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部"))
    :ARG1 (s51c / 直播 :mod (活动) :location (s51d / 球场 :name (s51dn / name :op1 "酋长"))
        :mod (主场 :possessor s51b))
    :mod (也)
    :condition? 
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / 封闭-01
    :ARG0 (s52b / 事件)
    :ARG1 (s52c / 顶棚 :part-of (s52d / 球场 :name (s52dn / name :op1 "千禧")))
    :mod (首个)
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53a / 写道-01
    :ARG0 (s53b / individual-person :name (s53bn / name :op1 "亚莉安娜"))
    :ARG1 (s53c / and :op1 (s53d / 碎-01 :ARG0 (s53e / 心) :mod (都)) :op2 (s53f / 抱歉-01 :ARG0 s53b) :op3 (s53g / 说-01 :ARG0 s53b :polarity -))
    :temporal (s53h / 后 :op1 (s53i / 事发-01 :aspect performance))
    :location (s53j / 推特 :mod (上))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 确定-01
        :ARG0 (s54c / 唱片 公司)
        :ARG1 (s54d / 取消-01
            :ARG1 (s54e / 演出 :mod (巡回) :mod (欧洲) :mod (场次))
            :aspect performance)
        :temporal (s54f / 其后)
        :aspect performance)
    :op2 (s54g / 让-02
        :ARG0 s54c
        :ARG1 s54b
        :ARG2 (s54h / 返回-01
            :ARG0 (s54i / individual-person :name (s54in / name :op1 "亚莉安娜"))
            :ARG1 (s54j / 家 :location (s54k / 佛罗里达 州) :mod (美国 ))
            :aspect performance)
        :aspect state))

# ::snt 55
# sentence level graph:
(s55a / 拍-01
    :ARG1 (s55b / 神情 :mod (憔悴))
    :ARG2 (s55c / 眼睛 :mod (浮肿))
    :ARG0 (s55d / 媒体)
    :temporal (s55e / 翌日 :temporal (s55f / 下午))
    :aspect performance)

# ::snt 56
# sentence level graph:
(s56a / 发表-01
    :ARG0 (s56b / individual-person :name (s56bn / name :op1 "亚莉安娜"))
    :ARG1 (s56c / 声明 :ARG1-of (s56d / 愿意-01 :ARG0 s56b :ARG1 (s56e / 支付-01 :ARG0 s56b :ARG1 (s56f / 费用 :mod (丧葬) :topic? ) :beneficiary? )))
    :temporal (s56g / 后 :op1 (s56h / 事发-01 :aspect performance) :quant (三天))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57a / 宣布-01
    :ARG0 (s57b / 唱片 公司)
    :ARG1 (s57c / 举行-01
        :ARG1 (s57d / 演唱会 :mod (部分) :location (s57e / 国家 :mod (欧洲)))
        :mod (照常)
        :aspect performance)
    :mod (也)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01
    :ARG0 (s58b / individual-person :name (s58bn / name :op1 "亚莉安娜"))
    :ARG1 (s58c / 重返-01
        :ARG0 s58b
        :ARG1 (s58d / 地点 :name (s58dn / name :op1 "英国" :op2 "曼彻斯特") :mod (事故 发生))
        :aspect performance)
    :temporal (s58e / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / 宣布-01
    :ARG0 (s59b / 唱片 :mod? )
    :ARG1 (s59c / 演出-01
        :ARG0 (s59d / 艺人 :mod (包括)) ...
    )
    :aspect performance)

# ::snt 60
# sentence level graph:
(s60a / 表达-01
    :ARG0 (s60b / 领导人 :mod (多国) :mod (政府))
    :ARG1 (s60c / 慰问-01)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1h)
               (document-creation-time :before s2t)
               (s2t :overlap s2j)
               (s1h :before s2j)
               (document-creation-time :before s3t)
               (s3t :overlap s3c)
               (s2j :overlap s3c)
               (document-creation-time :before s6f)
               (s6f :before s6z)
               (document-creation-time :before s12h)
               (s12h :overlap s12b)
               (document-creation-time :before s14d)
               (document-creation-time :before s19a)
               (document-creation-time :before s22a)
               (document-creation-time :before s23b)
               (document-creation-time :before s24b)
               (document-creation-time :before s33c)
               (document-creation-time :before s40b)
               (document-creation-time :before s42a)
               (document-creation-time :before s43a)
               (document-creation-time :before s44a)
               (document-creation-time :before s46a)
               (document-creation-time :before s47a)
               (document-creation-time :before s48a)
               (document-creation-time :before s49b)
               (document-creation-time :before s50a)
               (document-creation-time :before s51a)
               (document-creation-time :before s52a)
               (document-creation-time :before s53a)
               (document-creation-time :before s54a)
               (document-creation-time :before s55a)
               (document-creation-time :before s56a)
               (document-creation-time :before s57a)
               (document-creation-time :before s58a)
               (document-creation-time :before s59a)
               (document-creation-time :before s60a))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s2a)
            (author :full-affirmative s2e)
            (author :full-affirmative s2g)
            (author :full-affirmative s2j)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-affirmative s5x)
            (author :full-affirmative s5y)
            (author :full-affirmative s6x)
            (author :full-affirmative s6z)
            (author :full-affirmative s7b)
            (author :full-affirmative s7c)
            (author :full-affirmative s7g)
            (author :full-affirmative s8c)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s10a)
            (author :full-negative s10a)
            (author :full-affirmative s11b)
            (author :full-affirmative s11f)
            (author :full-affirmative s12b)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s15b)
            (author :full-affirmative s22a)
            (author :neutral-affirmative s22c)
            (author :full-affirmative s23b)
            (author :full-affirmative s24b)
            (author :full-affirmative s25a)
            (author :full-affirmative s26a)
            (author :full-affirmative s33c)
            (author :full-affirmative s40b)
            (author :full-affirmative s42a)
            (author :full-affirmative s43a)
            (author :full-affirmative s44a)
            (author :full-affirmative s46a)
            (author :full-affirmative s47a)
            (author :full-affirmative s48a)
            (author :full-affirmative s49b)
            (author :full-affirmative s50a)
            (author :full-affirmative s51a)
            (author :full-affirmative s52a)
            (author :full-affirmative s53a)
            (author :full-affirmative s54a)
            (author :full-affirmative s55a)
            (author :full-affirmative s56a)
            (author :full-affirmative s57a)
            (author :full-affirmative s58a)
            (author :full-affirmative s59a)
            (author :full-affirmative s60a))
    :coref ((s1p :same-entity s3p)
            (s3p :same-entity s10p)
            (s11x :same-entity s12p)
            (s12p :same-entity s13h)
            (s11x :same-entity s14p)
            (s14p :same-entity s15k)
            (s14p :same-entity s16p)
            (s16p :same-entity s18p)
            (s11t :same-entity s19g)
            (s11x :same-entity s22d)
            (s22d :same-entity s23e)
            (s5p :same-entity s11c)
            (s11d :same-entity s28d)
            (s6t :same-entity s6c))
    )

I have to be honest about the state of this output: it is not a correct annotation, and I should not have presented it as one. Several sentences have broken or invalid structure: placeholders like `...`, `? ` markers, and stray tokens such as `:name? ` and `:modal?`. Some graphs contain variables that are not defined in that sentence, and in the document-level block I referenced variables such as `s11c` and `s28d` that do not match the sentence graphs above. Many sentences are only partly annotated, some roles are guessed, and the document-level triples are incomplete and in places inconsistent. The guideline search also returned little that settled the Chinese constructions, so many choices were made from the spec and notes rather than checked against the guidelines.

The output should not be used as gold data. A clean version would need every sentence rewritten as one complete, balanced graph with only defined variables, and the document-level triples rebuilt from the final variable names.

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 举行-01
    :ARG0 (s1i2 / individual-person
        :name (s1n / name
            :op1 "亚莉安娜"
            :op2 "·"
            :op3 "格兰德")
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x3 / 歌手
                :place (s1c / country
                    :name (s1n3 / name
                        :op1 "美国")))
            :aspect state))
    :ARG1 (s1x2 / 演唱会)
    :temporal (s1d / date-entity
        :year 2017
        :month 5
        :day 22)
    :place (s1s / sports-facility
        :name (s1n2 / name
            :op1 "英国"
            :op2 "曼彻斯特"
            :op3 "竞技场"))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 爆炸-01
    :temporal (s2x2 / 临近-01
        :ARG0 (s2x3 / 演唱会)
        :ARG1 (s2x4 / 尾声)
        :aspect state)
    :temporal (s2d / date-entity
        :time (s2h / h22m33)
        :timezone (s2x11 / 时间
            :mod (s2x12 / 当地)))
    :cause-of (s2a / and
        :op1 (s2x5 / 死亡-01
            :ARG1 (s2x9 / 人
                :quant 23)
            :aspect performance)
        :op2 (s2x8 / 伤-01
            :ARG1 (s2x10 / 人
                :quant 119)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x / 爆炸-01
    :place (s3x2 / 区域
        :mod (s3x3 / 体育场))
    :temporal (s3x4 / 临近-01
        :ARG0 (s3s / show
            :name (s3n / name
                :op1 "“"
                :op2 "危险"
                :op3 "女人"
                :op4 "”"
                :op5 "巡回"
                :op6 "演唱会")
            :ARG1-of (s3i2 / implicit-predicate
                :ARG0 (s3i3 / individual-person
                    :name (s3n2 / name
                        :op1 "格兰德"))))
        :ARG1 (s3x5 / 尾声)
        :aspect state)
    :temporal (s3d / date-entity
        :day (s3x6 / 当晚)
        :time (s3h / h22m33))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 达-01
        :ARG0 (s4x5 / 观众
            :place (s4x6 / 现场))
        :ARG1 (s4x7 / 人
            :quant 21000)
        :degree intensifier
        :aspect state)
    :op2 (s4x2 / 离开-01
        :ARG0 (s4x8 / 人士
            :quant (s4x9 / 大批))
        :ARG1 (s4x11 / 体育场)
        :temporal (s4x10 / 事发-01
            :ARG0 (s4i2 / implicit-argument)
            :aspect performance)
        :aspect activity)
    :op3 (s4x3 / 聚集-01
        :ARG0 s4x8
        :ARG1 (s4x12 / 大堂)
        :aspect state
        :purpose (s4x14 / 购买-01
            :ARG1 (s4x15 / 纪念品)
            :aspect activity)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 宣布-01
        :ARG0 (s5x3 / 警察
            :place (s5l / local-region
                :name (s5n / name
                    :op1 "大"
                    :op2 "曼彻斯特")))
        :ARG1 (s5x4 / 事件)
        :ARG2 (s5x5 / 袭击
            :mod (s5x6 / 恐怖))
        :aspect performance)
    :op2 (s5x2 / 认定-02
        :ARG0 s5x3
        :ARG1 s5x4
        :ARG2 (s5x7 / 攻击-01
            :manner (s5x8 / 自杀-01
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6i2 / identity-91
        :ARG1 (s6t / thing
            :refer-number singular)
        :ARG2 (s6x / 袭击-01
            :mod (s6x2 / 恐怖)
            :place-of (s6a2 / and
                :op1 (s6x3 / 死-01
                    :aspect state)
                :op2 (s6x4 / 伤-01
                    :aspect state)
                :ARG1-of (s6h / have-degree-91
                    :ARG2 (s6x5 / 惨重-01)
                    :ARG3 (s6x6 / 最)
                    :aspect state
                    :range (s6x12 / 以来
                        :op1 (s6e / event
                            :name (s6n4 / name
                                :op1 "伦敦"
                                :op2 "七七"
                                :op3 "爆炸案")))))
            :place (s6c / country
                :name (s6n / name
                    :op1 "英国"))
            :aspect performance)
        :aspect state)
    :op2 (s6i3 / identity-91
        :ARG1 s6t
        :ARG2 (s6x7 / 袭击-01
            :mod (s6x8 / 恐怖)
            :ord (s6o / ordinal-entity
                :value 1
                :range (s6x9 / 以来
                    :op1 (s6x10 / 爆炸案
                        :ARG1-of (s6x11 / 策动-01
                            :ARG0 (s6a3 / armed-organization
                                :name (s6n2 / name
                                    :op1 "临时派"
                                    :op2 "爱尔兰"
                                    :op3 "共和军"))
                            :temporal (s6d / date-entity
                                :year 1996)
                            :aspect performance))))
            :place (s6c2 / city
                :name (s6n3 / name
                    :op1 "曼彻斯特"))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7x / 声称-01
    :ARG0 (s7x2 / 警方)
    :ARG1 (s7a / and
        :op1 (s7x3 / 身亡-01
            :ARG0 (s7x4 / 人
                :quant 23)
            :reason (s7x5 / 爆炸-01)
            :aspect performance)
        :op2 (s7x6 / 受伤-01
            :ARG0 (s7x7 / 人
                :quant 59
                :ARG0-of (s7x8 / 包括-01
                    :ARG1 (s7x9 / 儿童)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 包括-01
    :ARG0 (s8x2 / 者
        :ARG0-of (s8x5 / 死-01
            :aspect state))
    :ARG1 (s8x3 / 者
        :ARG0-of (s8x4 / 袭击-01
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 派遣-01
        :ARG0 (s9o / organization
            :name (s9n / name
                :op1 "西北"
                :op2 "救护车"
                :op3 "服务"))
        :ARG1 (s9x4 / 救护车
            :unit (s9x5 / 辆)
            :quant 60)
        :ARG2 (s9x6 / 赶往-01
            :ARG0 (s9s / s9x4)
            :ARG1 (s9x7 / 现场)
            :aspect performance)
        :aspect performance)
    :op2 (s9x8 / 护送-01
        :ARG0 s9x4
        :ARG1 (s9x9 / 人
            :quant 59)
        :ARG2 (s9x10 / 到-01
            :ARG0 s9x9
            :ARG1 (s9x11 / 医院
                :place (s9x12 / 当地))
            :aspect performance)
        :aspect performance)
    :op3 (s9x13 / 救治-01
        :ARG0 s9x4
        :ARG1 (s9x14 / 者
            :ARG0-of (s9x15 / 轻伤-01
                :aspect state))
        :place (s9x16 / 现场)
        :aspect endeavor)
    :op4 (s9i2 / identity-91
        :ARG1 (s9x17 / 人
            :quant 12
            :ARG1-of (s9i3 / include-91
                :ARG2 (s9x2 / 者
                    :ARG0-of (s9x3 / 伤-01
                        :aspect performance)
                    :refer-number plural)))
        :ARG2 (s9x19 / 儿童
            :age (s9x20 / 以下
                :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10x / 受伤-01
    :ARG0 (s10i2 / individual-person
        :name (s10n / name
            :op1 "格兰德")
        :ARG1-of (s10i3 / identity-91
            :ARG2 (s10x2 / 歌手)))
    :place (s10x3 / 事件)
    :aspect performance
    :polarity -)

# ::snt 11
# sentence level graph:
(s11x / 认定-02
    :ARG0 (s11x2 / 警方)
    :ARG1 (s11x3 / 者
        :ARG0-of (s11x4 / 袭击-01
            :aspect performance))
    :ARG2 (s11i2 / individual-person
        :name (s11n / name
            :op1 "萨尔曼"
            :op2 "·"
            :op3 "拉马丹"
            :op4 "·"
            :op5 "阿比迪")
        :ARG1-of (s11i3 / identity-91
            :ARG2 (s11x5 / 移民
                :age 22
                :mod (s11x6 / 裔
                    :mod (s11w / world-region
                        :name (s11n2 / name
                            :op1 "中东"))))
            :mod (s11x7 / 籍
                :mod (s11c / country
                    :name (s11n3 / name
                        :op1 "英国")))
            :aspect state)
        :ARG0-of (s11x8 / 引起-01
            :ARG1 (s11x10 / 注意-01
                :ARG0 (s11x11 / 部门
                    :mod (s11x12 / 情报))
                :aspect state)
            :mod (s11x9 / 已)
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 出生-01
        :ARG0 (s12p / person
            :refer-person 3rd
            :refer-number singular)
        :temporal (s12d / date-entity
            :year 1994)
        :place (s12x5 / 家庭
            :mod (s12x6 / 穆斯林)
            :mod (s12c / country
                :name (s12n / name
                    :op1 "利比亚"))
            :quant 1
            :unit (s12x7 / 个)
            :place (s12x8 / 南部
                :part-of (s12c2 / city
                    :name (s12n2 / name
                        :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12x2 / 长大-01
        :ARG0 s12p
        :place (s12c3 / city-district
            :name (s12n3 / name
                :op1 "华里区"))
        :aspect performance)
    :op3 (s12x3 / 住-01
        :ARG0 s12p
        :ARG1 (s12c4 / city-district
            :name (s12n4 / name
                :op1 "法尔洛菲德"))
        :aspect activity)
    :op4 (s12a2 / and
        :op1 (s12x9 / 去-01
            :ARG0 (s12a3 / and
                :op1 (s12i2 / individual-person
                    :name (s12n5 / name
                        :op1 "萨尔曼"))
                :op2 (s12x11 / 弟兄
                    :possessor s12i2))
            :ARG1 (s12r / religious-organization
                :name (s12n6 / name
                    :op1 "迪玆伯里"
                    :op2 "清真寺"))
            :aspect habitual)
        :op2 (s12x10 / 礼拜-00
            :ARG0 s12a3
            :aspect habitual))
    :op5 (s12x4 / 指-02
        :ARG0 (s12x12 / 消息)
        :ARG1 (s12i3 / identity-91
            :ARG1 (s12x13 / 父亲
                :possessor s12a3
                :ARG1-of (s12i4 / identity-91
                    :ARG2 (s12x14 / 保安)
                    :aspect state))
            :ARG2 (s12x15 / 常客
                :ARG0-of (s12i5 / implicit-predicate
                    :ARG1 s12r))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG2 (s13a / and
        :op1 (s13x / 否认-01
            :ARG0 (s13x3 / 者
                :ARG0-of (s13x4 / 礼拜-00
                    :place (s13x5 / 寺)
                    :aspect habitual))
            :ARG1 (s13x6 / 说法
                :mod (s13x7 / 这)
                :quant 1)
            :aspect performance)
        :op2 (s13x2 / 表示-01
            :ARG0 s13x3
            :ARG1 (s13a2 / and
                :op1 (s13x8 / 知道-01
                    :ARG0 (s13p / person
                        :refer-person 1st
                        :refer-number plural)
                    :ARG1 (s13u / umr-unknown
                        :ARG1-of (s13i2 / identity-91
                            :ARG2 (s13p2 / person
                                :refer-number singular
                                :refer-person 3rd)
                            :aspect state))
                    :quote s13x2
                    :aspect state
                    :polarity -)
                :op2 (s13x9 / 见-01
                    :ARG0 s13p
                    :ARG1 s13p2
                    :mod (s13x11 / 都)
                    :quote s13x2
                    :aspect performance
                    :polarity -))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 加入-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "阿比迪"))
        :ARG1 (s14x5 / 黑帮)
        :aspect performance)
    :op2 (s14x2 / 变成-01
        :ARG0 s14i2
        :ARG2 (s14x3 / 分子
            :mod (s14x4 / 激进
                :aspect state))
        :temporal (s14x6 / 来
            :op1 (s14x7 / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15x / 布告-00
        :ARG0 (s15x2 / 清真寺)
        :temporal (s15d / date-entity
            :year 2015)
        :mod (s15x3 / 曾)
        :aspect performance
        :topic (s15a / and
            :op1 (s15x15 / 支持-01
                :ARG1 (s15x17 / 反-01
                    :ARG1 (s15x18 / 恐)))
            :op2 (s15x16 / 尊严
                :mod (s15x19 / 生命))))
    :op2 (s15x4 / 震惊-01
        :ARG0 (s15x5 / 抱怨-01
            :ARG0 (s15i2 / individual-person
                :name (s15n / name
                    :op1 "阿比迪"))
            :temporal (s15x6 / 当时)
            :aspect performance)
        :ARG1 (s15x7 / 人
            :ARG0-of (s15x8 / 负责-01))
        :aspect performance)
    :op3 (s15x9 / 继续-01
        :ARG0 s15i2
        :ARG1 (s15x10 / 展现-01
            :ARG0 s15i2
            :ARG1 (s15x11 / 面目
                :mod (s15x12 / 仇恨))
            :aspect performance)
        :temporal (s15x13 / 后
            :op1 (s15x14 / 布告-00
                :aspect performance))
        :aspect activity))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 就读-01
        :ARG0 (s16i2 / individual-person
            :name (s16n / name
                :op1 "阿比迪"))
        :ARG1 (s16s / school
            :name (s16n2 / name
                :op1 "索尔福德"
                :op2 "大学"))
        :temporal (s16d / date-entity
            :year 2014))
    :op2 (s16x2 / 学习-01
        :ARG0 s16i2
        :ARG1 (s16x4 / 管理
            :mod (s16x5 / 工商))
        :temporal s16d)
    :op3 (s16x3 / 开除-01
        :ARG0 s16s
        :ARG1 s16i2
        :temporal (s16x6 / 后)))

# ::snt 17
# sentence level graph:
(s17x / 回到-01
    :ARG0 (s17x2 / 父母)
    :ARG1 (s17c / country
        :name (s17n / name
            :op1 "利比亚"))
    :temporal (s17x3 / 后
        :op1 (s17x4 / 下台-01
            :ARG0 (s17i2 / individual-person
                :name (s17n2 / name
                    :op1 "穆阿迈尔"
                    :op2 "·"
                    :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 成为-01
        :ARG0 (s18x4 / 住处
            :place (s18c / city-district
                :name (s18n2 / name
                    :op1 "法尔洛菲德"))
            :possessor (s18i2 / individual-person
                :name (s18n / name
                    :op1 "阿贝迪")))
        :ARG1 (s18x5 / 重点
            :topic-of (s18x6 / 调查-01
                :ARG0 (s18x7 / 警察)
                :aspect activity))
        :aspect performance)
    :op2 (s18c2 / consecutive
        :op1 (s18x2 / 破-02
            :ARG0 (s18x8 / 警察
                :mod (s18x12 / 武装))
            :ARG1 (s18x9 / 门)
            :instrument (s18x10 / 炸药
                :mod (s18x11 / 遥控-01))
            :aspect performance)
        :op2 (s18x3 / 进入-01
            :ARG0 s18x8
            :ARG1 (s18x13 / 房屋)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19x4 / 被捕-01
        :ARG0 (s19i5 / individual-person
            :name (s19n6 / name
                :op1 "伊斯梅尔")
            :ARG1-of (s19i6 / identity-91
                :ARG2 (s19x6 / 哥哥
                    :age 23
                    :ARG4-of (s19h2 / have-rel-role-91
                        :ARG1 (s19i7 / individual-person
                            :name (s19n5 / name
                                :op1 "阿贝迪"))))
                :aspect state))
        :place (s19x5 / 南部
            :part-of (s19c2 / city
                :name (s19n4 / name
                    :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19x / 关联-01
        :ARG1 (s19x7 / 袭击案)
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 展开-01
        :ARG0 (s20x4 / 警方)
        :ARG1 (s20x5 / 行动-01
            :ARG0 s20x4
            :aspect activity)
        :place (s20x6 / 地点
            :mod (s20x7 / 另外)
            :quant 2
            :unit (s20x8 / 个)
            :place (s20x9 / 南部
                :part-of (s20c / city
                    :name (s20n / name
                        :op1 "曼彻斯特"))))
        :aspect performance
        :mod (s20x19 / 还))
    :op2 (s20x2 / 突袭-01
        :ARG0 s20x4
        :ARG1 (s20x10 / 住址
            :quant 1
            :unit (s20x11 / 个)
            :place (s20c2 / city-district
                :name (s20n2 / name
                    :op1 "华里区")))
        :aspect performance)
    :op3 (s20x3 / 逮捕-01
        :ARG0 s20x4
        :ARG1 (s20x12 / 人士
            :quant 3
            :unit (s20x13 / 名)
            :ARG0-of (s20x14 / 支援-01
                :ARG1 (s20x15 / 网络
                    :part-of (s20x16 / 者
                        :ARG0-of (s20x17 / 袭击-01
                            :aspect performance)))
                :aspect habitual))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21x / 报-01
    :ARG0 (s21x2 / 人员
        :unit (s21x3 / 位)
        :quant 1
        :ARG0-of (s21x4 / 工作-01
            :aspect habitual
            :place (s21x5 / 社区
                :mod (s21x6 / 穆斯林))))
    :ARG1 (s21x7 / 称-02
        :ARG0 s21x2
        :ARG1 (s21x8 / 警告-01
            :ARG0 s21x2
            :ARG1 (s21x9 / 人
                :refer-number plural
                :place (s21c / country
                    :name (s21n / name
                        :op1 "英国")))
            :aspect performance
            :mod (s21x17 / 曾)
            :temporal (s21x18 / 前
                :op1 (s21t / temporal-quantity
                    :quant 5
                    :unit (s21x19 / 年))))
        :ARG2 (s21x10 / 发表-01
            :ARG0 (s21i2 / individual-person
                :name (s21n2 / name
                    :op1 "萨尔曼"))
            :ARG1 (s21x12 / 言论)
            :ARG3 (s21x13 / 声援-01
                :ARG1 (s21x14 / 分子
                    :mod (s21x15 / 恐怖)))
            :mod (s21x16 / 曾)
            :aspect performance))
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22x / 试图-01
    :ARG0 (s22x2 / 机关
        :mod (s22x3 / 情报))
    :ARG1 (s22x11 / 确定-01
        :ARG0 s22x2
        :ARG1 (s22u / umr-choice
            :op1 (s22x12 / 行事-01
                :ARG0 (s22x13 / 者
                    :ARG0-of (s22x14 / 袭击-01
                        :aspect performance))
                :mod (s22x15 / 单独)
                :aspect performance)
            :op2 (s22h / have-role-91
                :ARG1 s22x13
                :ARG2 (s22x16 / 成员
                    :part-of (s22x17 / 网络
                        :mod (s22x18 / 主义
                            :mod (s22x19 / 恐怖))))))
        :aspect process)
    :temporal (s22x4 / 后
        :op1 (s22x5 / 浮现-01
            :ARG0 (s22x6 / 情报
                :ARG1-of (s22i2 / identity-91
                    :ARG2 (s22x7 / 声称-01
                        :ARG2 (s22x8 / 回-01
                            :ARG0 (s22p / person
                                :refer-number singular
                                :refer-person 3rd)
                            :ARG1 (s22c / country
                                :name (s22n / name
                                    :op1 "叙利亚"))
                            :temporal (s22x9 / 最近)
                            :aspect performance
                            :quote s22x7)
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23x / 告诉-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "热拉德"
            :op2 "·"
            :op3 "科隆博")
        :ARG1-of (s23h / have-org-role-91
            :ARG2 (s23g / government-organization
                :name (s23n2 / name
                    :op1 "法国"
                    :op2 "内政"
                    :op3 "部"))
            :ARG3 (s23x2 / 部长)))
    :ARG1 (s23a2 / and
        :op1 (s23x9 / 回来-01
            :ARG1 (s23c5 / country
                :name (s23n9 / name
                    :op1 "叙利亚"))
            :aspect performance
            :quote s23x)
        :op2 (s23x4 / 联系-02
            :ARG1 (s23c2 / country
                :name (s23n4 / name
                    :op1 "伊斯兰国"))
            :aspect state
            :ARG1-of (s23x5 / 证实-01
                :aspect performance
                :quote s23x)
            :ARG1 (s23i3 / individual-person
                :name (s23n5 / name
                    :op1 "萨尔曼"))
            :quote s23x))
    :ARG2 (s23x3 / 电视台
        :place (s23c / country
            :name (s23n3 / name
                :op1 "法国")))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 逮捕-01
        :ARG0 (s24x6 / 当局
            :place (s24c / country
                :name (s24n / name
                    :op1 "叙利亚")))
        :ARG1 (s24x3 / 父亲
            :ARG3-of (s24h / have-rel-role-91
                :ARG2 (s24x4 / 者
                    :ARG0-of (s24x5 / 袭击-01
                        :aspect performance))))
        :temporal (s24d / date-entity
            :day 23
            :month 5)
        :aspect performance)
    :op2 (s24x2 / 逮捕-01
        :ARG0 s24x6
        :ARG1 (s24x7 / 弟弟
            :ARG3-of (s24h2 / have-rel-role-91
                :ARG2 s24x4))
        :temporal (s24d2 / date-entity
            :day 24
            :month 5)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 怀疑-01
    :ARG1 (s25a / and
        :op1 (s25x2 / 策划-01
            :ARG0 (s25x5 / 弟弟)
            :ARG1 (s25x6 / 袭击-01
                :aspect performance)
            :place (s25c / country
                :name (s25n / name
                    :op1 "叙利亚"))
            :aspect performance)
        :op2 (s25x3 / 接触-01
            :ARG0 s25x5
            :ARG1 (s25i2 / individual-person
                :name (s25n2 / name
                    :op1 "萨尔曼"))
            :frequency (s25x7 / 频繁)
            :aspect performance)
        :op3 (s25x4 / 熟知-01
            :ARG0 s25x5
            :ARG1 (s25x8 / 计划-01
                :ARG2 (s25x9 / 案
                    :mod (s25x10 / 爆炸-01
                        :aspect performance)
                    :place (s25s / sports-facility
                        :name (s25n3 / name
                            :op1 "曼彻斯特"
                            :op2 "竞技场")))
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26x / 显示-01
    :ARG0 (s26x2 / 图片
        :ARG1-of (s26x4 / 发表-01
            :ARG0 (s26n / newspaper
                :name (s26n2 / name
                    :op1 "《"
                    :op2 "纽约时报"
                    :op3 "》"))
            :aspect performance)
        :mod (s26x5 / 残片
            :part (s26x6 / 装置
                :ARG0-of (s26x7 / 爆炸-01
                    :aspect process)
                :mod (s26x8 / 简易))))
    :ARG1 (s26x3 / 藏-01
        :ARG1 (s26x9 / 炸药
            :part-of (s26x10 / 炸弹))
        :aspect state
        :place (s26x21 / 中
            :op1 (s26x11 / 容器
                :ARG1-of (s26x12 / 藏-01
                    :aspect performance
                    :place (s26o / or
                        :op1 (s26x16 / 中
                            :op1 (s26x17 / 夹克衫
                                :mod (s26x18 / 黑色)))
                        :op2 (s26x13 / 中
                            :op1 (s26x14 / 背包
                                :mod (s26x15 / 蓝色)))))
                :mod (s26x19 / 轻量级)
                :material (s26x20 / 金属))))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27h / have-location-91
    :ARG0 (s27x / 者
        :ARG1-of (s27x2 / 受害-01
            :aspect performance)
        :quant (s27x3 / 大多数))
    :ARG1 (s27x4 / 周围
        :op1 (s27x5 / 者
            :ARG0-of (s27x6 / 袭击-01
                :aspect performance)))
    :temporal (s27x7 / 事发-01
        :ARG0 (s27i2 / implicit-argument)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 掀翻-00
        :ARG0 (s28x4 / 冲击力
            :mod (s28x5 / 爆炸))
        :ARG1 (s28x6 / 身躯
            :part (s28x7 / 者
                :ARG0-of (s28x8 / 袭击-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s28x2 / 穿透-00
        :ARG0 s28x6
        :ARG1 (s28x10 / 大门
            :medium-of (s28x9 / 进入-01
                :ARG1 (s28x11 / 竞技场)
                :aspect process))
        :aspect performance)
    :ARG0-of (s28x3 / 暗示-01
        :ARG1 (s28a2 / and
            :op1 (s28x16 / 藏-01
                :ARG1 (s28x19 / 装置
                    :ARG0-of (s28x20 / 爆炸-01
                        :aspect process))
                :place (s28x17 / 中
                    :op1 (s28x18 / 背包))
                :aspect performance)
            :op2 (s28x12 / 推向-01
                :ARG0 s28x19
                :ARG1 s28x7
                :ARG2 (s28x14 / 前)
                :aspect performance
                :temporal (s28x13 / 爆炸-01
                    :aspect performance)))
        :aspect state))

# ::snt 29
# sentence level graph:
(s29x / 发现-01
    :ARG1 (s29x2 / 装置
        :mod (s29x3 / 小型)
        :ARG0-of (s29x4 / 疑似-01
            :ARG1 (s29x5 / 引爆器
                :mod (s29x6 / 手动))
            :aspect state))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30x / 表示-01
    :ARG0 (s30i2 / individual-person
        :name (s30n / name
            :op1 "安珀"
            :op2 "·"
            :op3 "路德")
        :ARG1-of (s30h / have-org-role-91
            :ARG3 (s30x2 / 大臣
                :mod (s30x3 / 内政))))
    :ARG1 (s30a / and
        :op1 (s30x4 / 表示-01
            :ARG0 s30i2
            :ARG1 (s30x5 / 愤怒-01
                :ARG0 s30i2
                :aspect state
                :quote s30x)
            :ARG3 (s30x6 / 泄露-01
                :ARG0 (s30x7 / 媒体
                    :mod (s30x8 / 新闻))
                :ARG1 (s30a2 / and
                    :op1 (s30x9 / 名字
                        :possessor (s30i3 / individual-person
                            :name (s30n2 / name
                                :op1 "阿贝迪")))
                    :op2 (s30x10 / 信息
                        :mod (s30x11 / 绝密)
                        :subtraction s30x9)
                    :ARG1-of (s30x12 / 交给-01
                        :ARG2 (s30a3 / and
                            :op1 (s30x13 / 部门
                                :mod (s30x14 / 情报)
                                :place (s30c / country
                                    :name (s30n3 / name
                                        :op1 "美国")))
                            :op2 (s30x15 / 部门
                                :mod (s30x16 / 情报)
                                :place (s30c2 / country
                                    :name (s30n4 / name
                                        :op1 "法国"))))
                        :aspect performance
                        :quote s30x))
                :ARG0-of (s30x17 / 妨碍-01
                    :ARG1 (s30x18 / 工作
                        :mod (s30x19 / 调查-01
                            :aspect activity))
                    :aspect performance
                    :quote s30x)
                :aspect performance
                :quote s30x
                :temporal (s30x29 / 内
                    :op1 (s30t / temporal-quantity
                        :quant (s30x30 / 数)
                        :unit (s30x31 / 小时)
                        :temporal (s30i4 / implicit-argument
                            :op1 (s30x32 / 案发-01
                                :aspect performance)))))
            :quote s30x
            :aspect performance)
        :op2 (s30x20 / 需要-02
            :ARG1 (s30x21 / 人员
                :ARG0-of (s30x22 / 调查-01
                    :aspect activity
                    :quote s30x))
            :ARG2 (s30x23 / 避免-01
                :ARG0 s30x21
                :ARG1 (s30x24 / 引起-01
                    :ARG1 (s30x25 / 警觉-01
                        :ARG0 (s30x26 / 共犯
                            :ARG3-of (s30h2 / have-rel-role-91
                                :ARG2 (s30x27 / 者
                                    :ARG0-of (s30x28 / 袭击-01
                                        :aspect performance))))
                        :aspect state
                        :quote s30x)
                    :aspect performance
                    :quote s30x)
                :quote s30x
                :aspect performance)
            :aspect state
            :quote s30x))
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 要求-02
    :ARG0 (s31p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s31x2 / 方
        :mod (s31c / country
            :name (s31n / name
                :op1 "美")))
    :ARG2 (s31x3 / 继续-01
        :ARG0 s31x2
        :ARG1 (s31x4 / 泄露-01
            :ARG0 s31x2
            :ARG1 (s31x5 / 信息)
            :aspect process)
        :polarity -
        :aspect activity)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 认为-02
        :ARG1 (s32x3 / 行为
            :mod (s32x4 / 背叛-01
                :ARG0 (s32x6 / 官员
                    :mod (s32x7 / 我行我素)
                    :ARG1-of (s32h / have-org-role-91
                        :ARG2 (s32x8 / 机构
                            :mod (s32x9 / 情报))))
                :aspect performance
                :quote (s32s / s32i2))
            :mod (s32x5 / 这种))
        :ARG2 (s32x10 / 不利-01
            :ARG1 (s32x11 / 成功-01
                :ARG0 (s32x12 / 行动-01
                    :mod (s32x13 / 调查-01
                        :mod (s32x14 / 国际)
                        :aspect activity
                        :quote s32i2)
                    :aspect activity
                    :quote s32i2)
                :aspect process)
            :degree intensifier
            :aspect state
            :quote s32i2)
        :aspect state
        :quote (s32i2 / implicit-predicate))
    :op2 (s32x2 / 表明-01
        :ARG0 s32x3
        :ARG1 (s32x15 / 不断-01
            :ARG0 (s32x16 / 扩大-01
                :ARG1 (s32x17 / 漏洞
                    :mod (s32x18 / 安全))
                :aspect state
                :quote s32i2)
            :aspect state
            :quote s32i2
            :temporal (s32x19 / 正))
        :aspect performance
        :quote s32i2))

# ::snt 33
# sentence level graph:
(s33x / 称-02
    :ARG0 (s33x2 / 报道-01
        :ARG0 (s33c / company
            :name (s33n / name
                :op1 "BBC"))
        :aspect performance)
    :ARG1 (s33a / and
        :op1 (s33x3 / 表示-01
            :ARG0 (s33a2 / and
                :op1 (s33x4 / 政府
                    :place (s33c2 / country
                        :name (s33n2 / name
                            :op1 "英国")))
                :op2 (s33x5 / 警察
                    :place s33c2))
            :ARG1 (s33x6 / 愤怒-01
                :ARG0 s33a2
                :aspect state
                :quote s33x2)
            :temporal (s33x7 / 后
                :op1 (s33x8 / 展示-01
                    :ARG0 (s33x10 / 报纸
                        :place (s33c3 / country
                            :name (s33n3 / name
                                :op1 "美国")))
                    :ARG1 (s33x9 / 照片
                        :topic (s33x11 / 爆炸案
                            :place (s33c4 / city
                                :name (s33n4 / name
                                    :op1 "曼彻斯特")))
                        :mod (s33x12 / 现场))
                    :manner (s33x13 / 明显)
                    :aspect performance
                    :quote s33x2))
            :aspect performance
            :quote s33x2)
        :op2 (s33x14 / 表示-01
            :ARG0 (s33x16 / 主任
                :mod (s33x17 / 警察
                    :ARG0-of (s33x18 / 反-01
                        :ARG1 (s33x19 / 恐))))
            :ARG1 (s33x20 / 摧毁-01
                :ARG0 (s33x21 / 泄露-02
                    :aspect performance)
                :ARG1 (s33a3 / and
                    :op1 (s33x23 / 行动-01
                        :ARG1 (s33x24 / 调查-01
                            :ARG0 s33x17
                            :aspect activity)
                        :aspect activity)
                    :op2 (s33x25 / 自信-01
                        :ARG0 (s33x27 / 者
                            :ARG0-of (s33x28 / 受害-01
                                :aspect performance)))
                    :op3 (s33x26 / 自信-01
                        :ARG0 (s33x29 / 者
                            :ARG0-of (s33x30 / 目击-01
                                :aspect performance))))
                :mod (s33x22 / 无形中)
                :quote s33x2)
            :aspect performance
            :quote s33x2)
        :op3 (s33x15 / 道-01
            :ARG0 (s33x31 / 人士
                :mod (s33x32 / 消息)
                :place (s33g / government-organization
                    :name (s33n5 / name
                        :op1 "白厅")))
            :ARG1 (s33a4 / and
                :op1 (s33x34 / 愤怒-01
                    :ARG0 (s33p / person
                        :refer-person 1st
                        :refer-number plural)
                    :degree intensifier
                    :aspect state
                    :quote s33x15)
                :ARG0 (s33x36 / 接受-01
                    :ARG1 (s33x37 / 行为
                        :mod (s33x38 / 这种))
                    :mod (s33x39 / 绝对)
                    :aspect performance))
            :mod (s33x33 / 补充-01)
            :aspect performance
            :quote s33x2))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 发现-01
        :ARG0 (s34x6 / 警方)
        :ARG1 (s34x7 / 物品
            :ARG0-of (s34x8 / 可疑-01
                :aspect state)
            :place (s34p / park
                :name (s34n / name
                    :op1 "座堂"
                    :op2 "花园")))
        :temporal (s34d / date-entity
            :day (s34x9 / 第二天)
            :time (s34h / h13m32))
        :aspect performance)
    :op2 (s34x2 / 出动-01
        :ARG0 s34x6
        :ARG1 (s34x3 / 小组
            :ARG0-of (s34x4 / 控制-01
                :ARG1 (s34x5 / 爆炸-01
                    :aspect process)
                :aspect activity))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35x / 确认-02
    :ARG1 (s35x2 / 物品)
    :ARG2 (s35x3 / 衣物
        :ARG1-of (s35x4 / 遗留-01
            :ARG2 (s35x5 / 现场)
            :aspect performance))
    :temporal (s35x6 / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 提供-01
    :ARG0 (s36a / and
        :op1 (s36x2 / 居民
            :place (s36c / city
                :name (s36n / name
                    :op1 "曼彻斯特")))
        :op2 (s36x3 / 公司
            :mod (s36x4 / 出租车)))
    :ARG1 (s36a2 / and
        :op1 (s36x5 / 交通
            :mod (s36x7 / 免费))
        :op2 (s36x6 / 住宿
            :mod s36x7))
    :ARG2 (s36x8 / 民众
        :ARG0-of (s36x9 / 滞留-01
            :ARG1 (s36x10 / 演唱会)
            :aspect state))
    :medium (s36c2 / cultural-artifact
        :name (s36n2 / name
            :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 走散-00
    :ARG0 (s37a / and
        :op1 (s37x2 / 父母
            :quant (s37x4 / 许多))
        :op2 (s37x3 / 孩子
            :quant s37x4))
    :place (s37x5 / 演唱会)
    :temporal (s37x6 / 后
        :op1 (s37x7 / 事发-01
            :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x / 提供-02
        :ARG0 (s38x2 / 酒店
            :place (s38x3 / 附近)
            :quant 1
            :unit (s38x4 / 家))
        :ARG2 (s38x5 / 儿童
            :ARG0-of (s38x6 / 走失-00
                :aspect state))
        :ARG3 (s38x12 / 庇护-01
            :ARG0 s38x2
            :ARG1 s38x5
            :aspect performance)
        :aspect performance)
    :op2 (s38x7 / 带到-01
        :ARG0 (s38x13 / 警方)
        :ARG1 (s38x9 / 父母
            :refer-number plural)
        :ARG2 s38x2
        :aspect performance
        :purpose (s38x8 / 认领-00
            :ARG0 s38x9
            :ARG1 (s38x10 / 小孩)
            :aspect performance)))

# ::snt 39
# sentence level graph:
(s39c / consecutive
    :op1 (s39x / 暂停-01
        :ARG1 (s39x6 / 服务-01
            :ARG0 (s39s / station
                :name (s39n / name
                    :op1 "维多利亚站")
                :place (s39c2 / city
                    :name (s39n2 / name
                        :op1 "曼彻斯特"))
                :ARG0-of (s39x7 / 地处-01
                    :ARG1 (s39x11 / 下方
                        :op1 (s39x8 / 竞技场))
                    :mod (s39x9 / 部分)
                    :aspect state))
            :aspect process)
        :aspect state)
    :op2 (s39x2 / 疏散-01
        :ARG1 (s39x10 / 乘客)
        :aspect performance)
    :op3 (s39x3 / 继续-01
        :ARG1 (s39x4 / 关闭-01
            :ARG1 (s39x5 / 车站)
            :aspect state)
        :aspect state))

# ::snt 40
# sentence level graph:
(s40c / consecutive
    :op1 (s40x / 称-01
        :ARG0 (s40i3 / individual-person
            :name (s40n / name
                :op1 "特雷莎"
                :op2 "·"
                :op3 "梅")
            :ARG1-of (s40h / have-org-role-91
                :ARG3 (s40x3 / 首相)))
        :ARG1 (s40x4 / 事件)
        :ARG2 (s40x5 / 袭击-01
            :mod (s40x6 / 恐怖)
            :mod (s40x7 / 骇人听闻)
            :quote s40x
            :aspect performance)
        :aspect state)
    :op2 (s40x2 / 主持-01
        :ARG0 s40i3
        :ARG1 (s40x8 / 委员会
            :topic (s40x9 / 情况
                :manner (s40x10 / 紧急)
                :mod (s40x11 / 民事)))
        :temporal (s40x13 / 第二天
            :temporal (s40x14 / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41c / consecutive
    :op1 (s41x / 称-01
        :ARG0 (s41i3 / individual-person
            :name (s41n / name
                :op1 "安迪"
                :op2 "·"
                :op3 "伯纳姆"))
        :ARG1 (s41x3 / 事件)
        :ARG2 (s41x4 / 行为
            :mod (s41x5 / 邪恶)
            :quote s41x)
        :aspect state)
    :op2 (s41x2 / 致敬-01
        :ARG0 s41i3
        :ARG1 (s41a / and
            :op1 (s41x6 / 居民
                :mod (s41x8 / 当地))
            :op2 (s41x7 / 企业
                :mod s41x8)
            :ARG0-of (s41x9 / 帮助-01
                :ARG1 (s41x10 / 者
                    :ARG1-of (s41x11 / 受害-01
                        :aspect performance))
                :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42x / 宣布-01
    :ARG0 (s42p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s42x2 / 举行-01
        :ARG1 (s42x3 / 仪式
            :mod (s42x4 / 守夜))
        :place (s42p2 / park
            :name (s42n / name
                :op1 "阿尔伯特"
                :op2 "广场"))
        :aspect performance
        :temporal (s42x7 / 第二天
            :temporal (s42x8 / 晚上))
        :quote s42x)
    :aspect performance
    :temporal (s42x6 / 后来))

# ::snt 43
# sentence level graph:
(s43x / 宣布-01
    :ARG0 (s43x6 / 党派
        :mod (s43x7 / 各大))
    :ARG1 (s43x2 / 暂停-01
        :ARG0 (s43x3 / 活动
            :ARG1-of (s43i2 / identity-91
                :ARG2 (s43x4 / 竞选
                    :temporal (s43d / date-entity
                        :year 2017)
                    :place (s43c / country
                        :name (s43n / name
                            :op1 "英国"))
                    :mod (s43x5 / 大选))
                :aspect state))
        :aspect state
        :quote s43x)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 表达-01
    :ARG0 (s44i2 / individual-person
        :name (s44n / name
            :op1 "伊丽莎白"
            :op2 "二世")
        :ARG1 (s44h / have-org-role-91
            :ARG3 (s44x9 / 女王)))
    :ARG1 (s44x2 / 同情-01
        :ARG0 s44i2
        :manner (s44x3 / 深切
            :degree intensifier)
        :aspect state
        :quote s44x)
    :affectee (s44x4 / 人
        :refer-number plural
        :ARG1-of (s44x5 / 影响-01
            :ARG0 (s44x6 / 事件
                :mod (s44x7 / 可怕)
                :mod (s44x8 / 这起))
            :aspect performance
            :quote s44x))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 发表-01
        :ARG0 (s45x5 / 作家
            :mod (s45x6 / 专栏
                :topic (s45x7 / 政治)))
        :ARG1 (s45x8 / 推特)
        :temporal (s45x14 / 后
            :op1 (s45x15 / 事发-01
                :ARG0 (s45i2 / implicit-argument)
                :aspect performance))
        :aspect performance)
    :op2 (s45x2 / 称-02
        :ARG0 s45x5
        :ARG1 (s45x9 / 需要-01
            :ARG1 (s45x10 / 寻找-01
                :ARG1 (s45x11 / 方案
                    :ARG0-of (s45x12 / 解决-01
                        :aspect process
                        :quote s45x)
                    :mod (s45x13 / 最终))
                :aspect activity
                :quote s45x)
            :aspect state
            :quote s45x)
        :aspect performance
        :quote s45x)
    :op3 (s45x3 / 认为-02
        :ARG0 (s45x16 / 人
            :mod (s45x17 / 部分))
        :ARG1 (s45x18 / 推特
            :mod (s45x19 / 这)
            :unit (s45x20 / 条)
            :ARG1-of (s45i3 / implicit-argument
                :ARG0 s45x5))
        :ARG2 (s45e / exist-91
            :ARG0 s45x18
            :ARG1 (s45x21 / 嫌疑
                :mod (s45x22 / 煽动-01
                    :ARG0 s45x18
                    :ARG2 (s45x23 / 发动-02
                        :ARG1 (s45x24 / 群体
                            :mod (s45x25 / 穆斯林)
                            :place (s45c / country
                                :name (s45n / name
                                    :op1 "英国")))
                        :ARG2 (s45x26 / 清洗-01
                            :mod (s45x27 / 种族)
                            :aspect process)
                        :aspect process)
                    :aspect activity))
            :aspect state)
        :aspect state)
    :op4 (s45x4 / 惹来-01
        :ARG0 s45x18
        :ARG1 (s45x28 / 非议-01
            :aspect performance)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46x / 举办-01
        :ARG0 (s46s / sports-organization
            :name (s46n / name
                :op1 "欧洲"
                :op2 "足球"
                :op3 "协会"))
        :ARG1 (s46x5 / 仪式
            :manner (s46x6 / 默哀-01
                :aspect performance))
        :purpose (s46x7 / 此)
        :temporal (s46x8 / 前
            :op1 (s46x9 / 开赛-01
                :ARG0 (s46g / game
                    :name (s46n2 / name
                        :op1 "欧霸杯"
                        :op2 "决赛")
                    :temporal (s46d / date-entity
                        :year 2017)
                    :place (s46c / country
                        :name (s46n3 / name
                            :op1 "瑞典"))
                    :ARG1-of (s46i5 / implicit-predicate
                        :ARG0 (s46a3 / and
                            :op1 (s46s5 / sports-organization
                                :name (s46n7 / name
                                    :op1 "曼彻斯特联"
                                    :op2 "足球"
                                    :op3 "俱乐部")
                                :ARG1-of (s46i6 / identity-91
                                    :ARG2 (s46x28 / 球会
                                        :place (s46x29 / 当地))
                                    :aspect state))
                            :op2 (s46s4 / sports-organization
                                :name (s46n6 / name
                                    :op1 "荷兰"
                                    :op2 "阿贾克斯")))))
                :aspect performance))
        :aspect performance)
    :op2 (s46x2 / 加强-01
        :ARG0 s46s
        :ARG1 (s46x10 / 措施
            :place (s46x13 / 周边
                :part-of (s46x14 / 球场))
            :ARG1-of (s46i4 / identity-91
                :ARG2 (s46x11 / 防护-01
                    :aspect performance
                    :mod (s46x12 / 安全))))
        :aspect performance)
    :op3 (s46x3 / 系上-01
        :ARG0 (s46x19 / 球员
            :part-of (s46x20 / 队
                :quant 2
                :ARG1-of (s46i2 / identity-91
                    :ARG2 (s46a2 / and
                        :op1 (s46s2 / sports-organization
                            :name (s46n4 / name
                                :op1 "曼彻斯特联"
                                :op2 "足球"
                                :op3 "俱乐部")
                            :ARG1-of (s46i3 / identity-91
                                :ARG2 (s46x26 / 球会
                                    :place (s46x27 / 当地))
                                :aspect state))
                        :op2 (s46s3 / sports-organization
                            :name (s46n5 / name
                                :op1 "荷兰"
                                :op2 "阿贾克斯")))
                    :aspect state)))
        :ARG1 (s46x17 / 丝带
            :mod (s46x18 / 黑))
        :temporal (s46x15 / 比赛-01
            :aspect performance)
        :manner (s46x16 / 不约而同)
        :aspect performance
        :purpose (s46x4 / 表达-01
            :ARG0 s46x19
            :ARG1 (s46x21 / 哀悼-01
                :ARG1 (s46x22 / 者
                    :ARG0-of (s46x23 / 罹难-01
                        :quote s46x4
                        :aspect performance
                        :cause (s46x24 / 事件
                            :mod (s46x25 / 此))))
                :quote s46x4
                :aspect performance)
            :aspect performance)))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47x / 声明-01
        :ARG0 (s47s / sports-organization
            :name (s47n / name
                :op1 "曼联"))
        :ARG1 (s47h / have-condition-91
            :ARG1 (s47x6 / 举办-01
                :ARG0 s47s
                :ARG1 (s47x7 / 仪式
                    :mod (s47x8 / 游行-01
                        :purpose (s47x9 / 庆祝-01
                            :aspect process)
                        :aspect process))
                :aspect performance
                :polarity -)
            :ARG2 (s47x4 / 顺利-01
                :ARG0 (s47x5 / 夺冠-01
                    :ARG0 s47s
                    :aspect performance)
                :ARG0 s47s
                :aspect state))
        :aspect performance
        :temporal (s47x19 / 之前
            :op1 (s47t / thing
                :refer-number singular
                :refer-person 3rd))
        :mod (s47x23 / 也))
    :op2 (s47x2 / 决议-01
        :ARG0 (s47x12 / 乐团
            :place (s47x13 / 当地
                :op1 (s47c / country
                    :name (s47n2 / name
                        :op1 "瑞典"))))
        :ARG1 (s47x14 / 取消-01
            :ARG0 s47x12
            :ARG1 (s47x300 / 出席-01
                :ARG0 s47x12
                :ARG1 (s47x302 / 演出-01
                    :ARG0 s47x12
                    :mod (s47x303 / 开幕-01
                        :aspect process)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :temporal (s47x10 / 后
            :op1 (s47x11 / 获知-01
                :ARG0 s47x12
                :ARG1 (s47x21 / 事件
                    :ARG1-of (s47i3 / identity-91
                        :ARG2 (s47x22 / 爆炸-01
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op3 (s47x3 / 表示-01
        :ARG1 (s47x20 / 言-01
            :ARG0 (s47i2 / identity-91
                :ARG1 (s47x18 / 这)
                :ARG2 (s47x16 / 时机
                    :temporal-of (s47x17 / 演出-01
                        :aspect process))
                :polarity -
                :aspect state
                :quote s47x3)
            :ARG1 (s47p / person
                :refer-number plural
                :refer-person 1st)
            :aspect state)
        :medium (s47x15 / 声明-01
            :ARG0 s47x12
            :aspect performance)
        :quote s47x12
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48x / 献给-01
        :ARG0 (s48x4 / 球会)
        :ARG1 (s48x5 / 奖杯)
        :ARG2 (s48c / city
            :name (s48n / name
                :op1 "曼彻斯特市"))
        :temporal (s48x6 / 后
            :op1 (s48x7 / 夺冠-01
                :ARG0 (s48s / sports-organization
                    :name (s48n2 / name
                        :op1 "曼联"))
                :place (s48g / game
                    :name (s48n3 / name
                        :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48x2 / 捐出-01
        :ARG0 (s48a2 / and
            :op1 (s48s2 / sports-organization
                :name (s48n4 / name
                    :op1 "同城"
                    :op2 "劲旅"
                    :op3 "曼彻斯特城"
                    :op4 "足球"
                    :op5 "俱乐部"))
            :op2 s48s)
        :ARG1 (s48m / monetary-quantity
            :quant 1000000
            :unit (s48x10 / 英镑)
            :ARG1-of (s48x11 / 作为-01
                :ARG2 (s48x12 / 基金
                    :mod (s48x13 / 救助-01))
                :aspect state))
        :mod (s48x8 / 亦)
        :manner (s48x9 / 联手-01)
        :aspect performance)
    :op3 (s48x3 / 成为-01
        :ARG0 (s48a3 / and
            :op1 (s48x14 / 关键字
                :ARG1-of (s48i2 / identity-91
                    :ARG2 "ACITYUNITED"
                    :ARG1-of (s48i3 / identity-91
                        :ARG2 (s48x20 / 团结之城)))
                :possessor s48x12)
            :op2 (s48x15 / 作品
                :mod (s48x16 / 相关-01)
                :mod (s48x17 / 图文)
                :ARG1-of (s48x18 / 衍伸-01)))
        :ARG1 (s48x19 / 话题
            :mod (s48x21 / 大))
        :place (s48x22 / 网络
            :mod (s48x23 / 社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / but-91
        :ARG1 (s49h / have-reason-91
            :ARG1 (s49x / 震惊-01
                :ARG0 (s49i2 / individual-person
                    :name (s49n / name
                        :op1 "佩普"
                        :op2 "·"
                        :op3 "瓜迪奥拉")
                    :ARG1-of (s49h2 / have-org-role-91
                        :ARG2 (s49s / sports-organization
                            :name (s49n2 / name
                                :op1 "曼彻斯特城"
                                :op2 "足球"
                                :op3 "俱乐部队"))
                        :ARG3 (s49x4 / 教练
                            :mod (s49x5 / 总))))
                :temporal (s49x6 / 后
                    :op1 (s49x7 / 听闻-01
                        :ARG0 s49i2
                        :ARG1 (s49x8 / 事件
                            :ARG1-of (s49i3 / identity-91
                                :ARG2 (s49x9 / 爆炸案)
                                :aspect state))
                        :aspect performance))
                :degree intensifier
                :aspect state
                :mod (s49x38 / 相当))
            :ARG2 (s49x2 / 参与-01
                :ARG0 (s49p / person
                    :refer-number plural
                    :ARG1-of (s49h3 / have-rel-role-91
                        :ARG2 s49i2
                        :ARG3 (s49x10 / 妻儿)))
                :ARG1 (s49x13 / 演唱会
                    :temporal (s49x14 / 当晚)
                    :ARG1-of (s49i6 / implicit-argument
                        :ARG0 (s49i4 / individual-person
                            :name (s49n3 / name
                                :op1 "亚莉安娜"))
                        :aspect performance))
                :mod (s49x11 / 正好)
                :mod (s49x12 / 也)
                :aspect performance))
        :ARG2 (s49x3 / 得知-01
            :ARG0 s49i2
            :ARG2 (s49x15 / 安然无恙
                :ARG2-of (s49h4 / have-mod-91
                    :ARG1 s49p
                    :aspect state))
            :aspect state))
    :op2 (s49b3 / but-91
        :ARG1 (s49x16 / 表态-01
            :ARG0 s49s
            :ARG1 (s49x17 / 意见
                :mod (s49x18 / 后续)
                :topic (s49x19 / 问题
                    :ARG1-of (s49x20 / 相关-01
                        :ARG2 (s49x21 / 家庭))))
            :aspect performance
            :reason (s49x22 / 伤亡-01
                :ARG1-of (s49x23 / 造成-01
                    :ARG0 s49x9))))
    :op3 (s49b2 / but-91
        :ARG1 (s49x24 / 指定-02
            :ARG0 (s49x25 / 政府
                :place (s49x27 / 当地))
            :ARG1 (s49s2 / sports-facility
                :name (s49n4 / name
                    :op1 "阿提哈德"
                    :op2 "球场")
                :ARG1-of (s49i5 / identity-91
                    :ARG2 (s49x28 / 球场
                        :mod (s49x29 / 主))))
            :ARG2 (s49x26 / 中心
                :mod (s49x30 / 救难
                    :mod (s49x31 / 紧急)))
            :aspect state
            :purpose (s49x32 / 协助-02
                :ARG2 (s49x33 / 安顿-01
                    :ARG1 (s49x34 / 员
                        :ARG0-of (s49x35 / 伤-01
                            :reason s49x9))
                    :aspect performance)
                :aspect process)
            :temporal (s49x36 / 当晚
                :op1 (s49x37 / 事发-01
                    :aspect performance)))))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 取消-01
        :ARG0 (s50s / sports-organization
            :name (s50n / name
                :op1 "切尔西"
                :op2 "足球"
                :op3 "俱乐部")
            :ARG0-of (s50x6 / 拿下-01
                :ARG1 (s50x7 / 冠军
                    :mod (s50x8 / 总))
                :place (s50g / game
                    :name (s50n2 / name
                        :op1 "英格兰"
                        :op2 "超级"
                        :op3 "联赛"))
                :aspect performance
                :temporal (s50x26 / 甫))
            :ARG1-of (s50i2 / include-91
                :ARG2 (s50x9 / 球队
                    :part-of (s50x10 / 决赛)
                    :refer-number plural)))
        :ARG1 (s50x13 / 活动
            :mod (s50x14 / 庆祝-01
                :ARG1 (s50x16 / 夺冠-01))
            :manner (s50x15 / 游街-01)
            :ARG1-of (s50x17 / 预定-01
                :mod (s50x18 / 原本)
                :aspect performance))
        :reason (s50x3 / 事件
            :mod (s50x4 / 突发)
            :unit 1
            :mod (s50x5 / 此))
        :temporal (s50x11 / 前夕
            :op1 (s50x12 / 开赛-01
                :ARG0 (s50g2 / game
                    :name (s50n3 / name
                        :op1 "英格兰"
                        :op2 "足总杯"
                        :op3 "总决赛"))
                :aspect process))
        :aspect performance)
    :op2 (s50x2 / 投入-02
        :ARG0 s50s
        :ARG1 (s50x19 / 资源
            :ARG1-of (s50x24 / 预定-01
                :purpose (s50x23 / 庆祝-01
                    :aspect process)
                :mod (s50x25 / 原本)
                :aspect state))
        :ARG2 (s50x20 / 行列
            :part (s50x21 / 救助-01
                :aspect process)
            :part (s50x22 / 赈灾-01
                :aspect process))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 取消-01
    :ARG0 (s51s / sports-organization
        :name (s51n / name
            :op1 "阿森纳"
            :op2 "足球"
            :op3 "俱乐部")
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x4 / 队伍
                :mod (s51x5 / 决赛)
                :mod (s51x6 / 另)
                :quant 1)))
    :ARG1 (s51x2 / 活动
        :manner (s51x3 / 直播-01
            :aspect process)
        :ARG1-of (s51x7 / 举办-01
            :place (s51s2 / sports-facility
                :name (s51n2 / name
                    :op1 "酋长"
                    :op2 "球场")
                :ARG1-of (s51i3 / identity-91
                    :ARG2 (s51x8 / 主场
                        :possessor s51s)))
            :ARG1-of (s51x9 / 原订-01
                :aspect state)
            :aspect process))
    :reason (s51x10 / 因素
        :topic (s51x11 / 安全))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52x / 成为-01
    :ARG1 (s52s / sports-facility
        :name (s52n / name
            :op1 "千禧"
            :op2 "球场")
        :ARG1-of (s52i2 / identity-91
            :ARG2 (s52x2 / 场地
                :mod (s52x3 / 决赛)
                :place-of (s52e / event
                    :name (s52n2 / name
                        :op1 "2017"
                        :op2 "年"
                        :op3 "欧洲"
                        :op4 "冠军"
                        :op5 "联赛"
                        :op6 "决赛")))))
    :ARG2 (s52x4 / 比赛
        :mod (s52x5 / 足球)
        :ord (s52o / ordinal-entity
            :value 1
            :unit (s52x6 / 个))
        :ARG0-of (s52x7 / 封闭-01
            :ARG1 (s52x8 / 顶棚)
            :ARG1-of (s52h / have-reason-91
                :ARG2 (s52a / and
                    :op1 (s52x9 / 音乐会)
                    :op2 (s52x10 / 球赛
                        :mod (s52x11 / 橄榄)))
                :polarity -)
            :aspect performance))
    :aspect performance
    :reason (s52x12 / 事件
        :mod (s52x13 / 此)
        :quant 1))

# ::snt 53
# sentence level graph:
(s53x / 写道-01
    :ARG0 (s53i2 / individual-person
        :name (s53n / name
            :op1 "亚莉安娜"))
    :ARG1 (s53a / and
        :op1 (s53x2 / 碎-01
            :ARG0 (s53x3 / 心)
            :aspect state
            :quote s53x)
        :op2 (s53x4 / 觉得-01
            :ARG1 (s53x5 / 抱歉-01
                :quote s53x
                :aspect state)
            :manner (s53x6 / 打从心底)
            :aspect state)
        :op3 (s53x7 / 不知-01
            :ARG1 (s53x8 / 说-01
                :ARG1 (s53u / umr-unknown)
                :quote s53x
                :aspect process)
            :aspect state))
    :ARG2 (s53c / cultural-artifact
        :name (s53n2 / name
            :op1 "推特"))
    :temporal (s53i / implicit-argument
        :op1 (s53t / temporal-quantity
            :quant (s53x9 / 几)
            :unit (s53x10 / 小时)
            :temporal (s53x11 / 后
                :op1 (s53x12 / 事发-01
                    :ARG0 (s53i3 / implicit-argument)
                    :aspect performance
                    :modal-strength full-affirmative))))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x / 确定-01
        :ARG1 (s54x2 / 公司
            :mod (s54x3 / 唱片))
        :ARG2 (s54x4 / 取消-01
            :ARG1 (s54x5 / 演出-01
                :ARG1 (s54x6 / 场次
                    :part (s54e / event
                        :name (s54n / name
                            :op1 "危险"
                            :op2 "尤物"
                            :op3 "世界"
                            :op4 "巡回"))
                    :place (s54c / continent
                        :name (s54n2 / name
                            :op1 "欧洲")))
                :aspect process)
            :aspect performance)
        :aspect state
        :temporal (s54x11 / 其后))
    :op2 (s54x7 / 让-02
        :ARG0 s54x2
        :ARG1 (s54i2 / individual-person
            :name (s54n3 / name
                :op1 "亚莉安娜"))
        :ARG2 (s54a2 / and
            :op1 (s54x8 / 返回-01
                :ARG0 s54i2
                :ARG1 (s54x10 / 家
                    :place (s54s / state
                        :name (s54n4 / name
                            :op1 "佛罗里达"
                            :op2 "州")
                        :place (s54c2 / country
                            :name (s54n5 / name
                                :op1 "美国"))))
                :aspect performance)
            :op2 (s54x9 / 休息-01
                :ARG0 s54i2
                :aspect performance))
        :aspect performance
        :mod (s54x12 / 先)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x / 搭乘-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "亚莉安娜")
            :ARG2-of (s55x3 / 拍到-01
                :ARG0 (s55x4 / 媒体)
                :aspect performance))
        :ARG1 (s55x5 / 飞机
            :mod (s55x6 / 私人))
        :temporal (s55d / date-entity
            :timezone (s55x7 / 下午)
            :day (s55x8 / 翌日))
        :aspect performance)
    :op2 (s55x2 / 抵-02
        :ARG0 s55i2
        :ARG1 (s55s / state
            :name (s55n2 / name
                :op1 "佛州"))
        :aspect performance)
    :op3 (s55h / have-mod-91
        :ARG1 (s55x9 / 神情
            :possessor s55i2)
        :ARG2 (s55x10 / 憔悴)
        :aspect state)
    :op4 (s55h2 / have-mod-91
        :ARG1 (s55x11 / 眼睛
            :part-of s55i2)
        :ARG2 (s55x12 / 浮肿)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56x / 发表-01
    :ARG0 (s56i2 / individual-person
        :name (s56n / name
            :op1 "亚莉安娜"))
    :ARG1 (s56x2 / 声明-01
        :ARG0 s56i2
        :ARG1 (s56a / and
            :op1 (s56x3 / 愿意-01
                :ARG0 s56i2
                :ARG1 (s56x5 / 支付-01
                    :ARG1 (s56x6 / 费用
                        :mod (s56x7 / 丧葬
                            :mod (s56x8 / 粉丝
                                :ARG0-of (s56x9 / 遇难-01
                                    :aspect state
                                    :quote s56x2)
                                :mod (s56x10 / 所有))))
                    :aspect process
                    :quote s56x2)
                :aspect state
                :quote s56x2)
            :op2 (s56x4 / 举办-01
                :ARG1 (s56x11 / 追思-01
                    :ARG1 s56x8
                    :aspect performance
                    :quote s56x2)
                :aspect performance
                :quote s56x2))
        :aspect performance)
    :aspect performance
    :temporal (s56i3 / implicit-predicate
        :op1 (s56t / temporal-quantity
            :quant 3
            :unit (s56x12 / 天)
            :temporal-of (s56x13 / 后
                :op1 (s56x14 / 事发-01
                    :aspect performance)))))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 宣布-01
        :ARG0 (s57x2 / 公司
            :mod (s57x3 / 唱片))
        :ARG1 (s57x4 / 照常-01
            :ARG0 (s57x5 / 举行-01
                :ARG1 (s57a2 / and
                    :op1 (s57x6 / 演唱会
                        :place (s57x7 / 国家
                            :mod (s57c / continent
                                :name (s57n / name
                                    :op1 "欧洲")))
                        :mod (s57x8 / 部分))
                    :op2 (s57x9 / 巡回-01
                        :ARG1 (s57c2 / continent
                            :name (s57n2 / name
                                :op1 "亚洲"))
                        :aspect process
                        :quote s57x))
                :aspect process
                :quote s57x)
            :aspect state
            :quote s57x)
        :aspect performance))

# ::snt 58
# sentence level graph:
(s58x / 宣布-01
    :ARG0 (s58i2 / individual-person
        :name (s58n / name
            :op1 "亚莉安娜"))
    :ARG1 (s58a / and
        :op1 (s58x2 / 重返-01
            :ARG0 s58i2
            :ARG1 (s58x4 / 地
                :place-of (s58x5 / 发生-01
                    :ARG0 (s58x6 / 事故)
                    :aspect performance
                    :quote s58x)
                :ARG1-of (s58i3 / identity-91
                    :ARG2 (s58c / city
                        :name (s58n2 / name
                            :op1 "曼彻斯特")
                        :mod (s58c2 / country
                            :name (s58n3 / name
                                :op1 "英国")))))
            :aspect performance
            :quote s58x)
        :op2 (s58x3 / 举行-01
            :ARG0 s58i2
            :ARG1 (s58e / event
                :name (s58n4 / name
                    :op1 "公益"
                    :op2 "演唱会"
                    :op3 "One"
                    :op4 "Love"
                    :op5 "Manchester"))
            :aspect performance
            :quote s58x))
    :temporal (s58d / date-entity
        :month 5
        :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59x / 宣布-01
        :ARG1 (s59x2 / 举行-01
            :ARG1 (s59x5 / 演唱会
                :mod (s59x6 / 公益))
            :temporal (s59d2 / date-entity
                :month 6
                :day 4)
            :place (s59s / sports-facility
                :name (s59n / name
                    :op1 "老"
                    :op2 "特拉福德"
                    :op3 "板球场"))
            :aspect performance
            :quote s59x)
        :temporal (s59d / date-entity
            :month 5
            :day 30)
        :aspect performance)
    :op2 (s59x3 / 包括-01
        :ARG0 (s59x7 / 艺人
            :ARG0-of (s59x8 / 演出-01
                :ARG0-of (s59x9 / 共同-01
                    :aspect state
                    :quote s59x)
                :aspect performance
                :quote s59x))
        :ARG1 (s59a2 / and
            :op1 (s59i2 / individual-person
                :name (s59n2 / name
                    :op1 "凯蒂"
                    :op2 "·"
                    :op3 "佩芮"))
            :op2 (s59i4 / individual-person
                :name (s59n4 / name
                    :op1 "麦莉"
                    :op2 "·"
                    :op3 "希拉"))
            :op3 (s59s2 / social-group
                :name (s59n5 / name
                    :op1 "酷玩"
                    :op2 "乐团"))
            :op4 (s59i3 / individual-person
                :name (s59n3 / name
                    :op1 "小"
                    :op2 "贾斯汀"))
            :op5 (s59i5 / individual-person
                :name (s59n6 / name
                    :op1 "亚瑟小子"))
            :op6 (s59i6 / individual-person
                :name (s59n8 / name
                    :op1 "奈尔"
                    :op2 "·"
                    :op3 "霍兰"))
            :op7 (s59i7 / individual-person
                :name (s59n9 / name
                    :op1 "菲瑞"
                    :op2 "·"
                    :op3 "威廉斯"))
            :op8 (s59s3 / social-group
                :name (s59n7 / name
                    :op1 "黑眼"
                    :op2 "豆豆"))
            :op9 (s59s4 / social-group
                :name (s59n10 / name
                    :op1 "接招"
                    :op2 "合唱团")))
        :aspect state
        :quote s59x)
    :op3 (s59x4 / 超过-01
        :ARG0 (s59x10 / 资金
            :ARG1-of (s59x11 / 募得-01
                :aspect performance
                :quote s59x))
        :ARG1 (s59m / monetary-quantity
            :value 2500000
            :unit (s59x12 / 美元))
        :aspect state
        :quote s59x))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60x / 表达-01
        :ARG0 (s60a2 / and
            :op1 (s60x9 / 领导人
                :mod (s60x7 / 国
                    :quant (s60x10 / 多)))
            :op2 (s60x8 / 政府
                :mod s60x7))
        :ARG1 (s60x3 / 慰问-01
            :aspect performance)
        :aspect performance)
    :op2 (s60x2 / 包括-01
        :ARG1 (s60a3 / and
            :op1 (s60c / country
                :name (s60n / name
                    :op1 "亚美尼亚"))
            :op2 (s60c2 / country
                :name (s60n2 / name
                    :op1 "澳大利亚"))
            :op3 (s60c3 / country
                :name (s60n3 / name
                    :op1 "亚塞拜然"))
            :op4 (s60c4 / country
                :name (s60n4 / name
                    :op1 "比利时"))
            :op5 (s60c5 / country
                :name (s60n5 / name
                    :op1 "加拿大"))
            :op6 (s60c6 / country
                :name (s60n6 / name
                    :op1 "中国"))
            :op7 (s60c7 / country
                :name (s60n7 / name
                    :op1 "法国"))
            :op8 (s60c8 / country
                :name (s60n8 / name
                    :op1 "德国"))
            :op9 (s60c9 / country
                :name (s60n9 / name
                    :op1 "希腊"))
            :op10 (s60c10 / country
                :name (s60n10 / name
                    :op1 "匈牙利"))
            :op11 (s60c11 / country
                :name (s60n11 / name
                    :op1 "印度"))
            :op12 (s60c12 / country
                :name (s60n12 / name
                    :op1 "伊朗"))
            :op13 (s60c13 / country
                :name (s60n13 / name
                    :op1 "以色列"))
            :op14 (s60c14 / country
                :name (s60n14 / name
                    :op1 "日本"))
            :op15 (s60c15 / country
                :name (s60n15 / name
                    :op1 "肯亚"))
            :op16 (s60c16 / country
                :name (s60n16 / name
                    :op1 "马来西亚"))
            :op17 (s60c17 / country
                :name (s60n17 / name
                    :op1 "荷兰"))
            :op18 (s60c18 / country
                :name (s60n18 / name
                    :op1 "挪威"))
            :op19 (s60c19 / country
                :name (s60n19 / name
                    :op1 "巴勒斯坦"))
            :op20 (s60c20 / country
                :name (s60n20 / name
                    :op1 "菲律宾"))
            :op21 (s60c21 / country
                :name (s60n21 / name
                    :op1 "俄罗斯"))
            :op22 (s60c22 / country
                :name (s60n22 / name
                    :op1 "新加坡"))
            :op23 (s60c23 / country
                :name (s60n23 / name
                    :op1 "西班牙"))
            :op24 (s60c24 / country
                :name (s60n24 / name
                    :op1 "瑞典"))
            :op25 (s60c25 / country
                :name (s60n25 / name
                    :op1 "美国")))
        :aspect state))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :before s1d)
        (s2x :overlap s2x2)
        (s2x :after s2x5)
        (s2x :after s2x8)
        (s1x :after s2x)
        (s2d :overlap s2x)
        (document-creation-time :before s2d)
        (s3d :overlap s3x)
        (s3d :overlap s3x4)
        (s3d :overlap s3x)
        (document-creation-time :before s3d)
        (document-creation-time :before s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x10)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x14)
        (s4x10 :after s5x)
        (s5x :overlap s5x2)
        (s5x2 :before s5x7)
        (s5x7 :overlap s5x8)
        (document-creation-time :after s6i2)
        (s6i2 :overlap s6x)
        (s6x :after s6x3)
        (s6x :after s6x4)
        (s6x :after s6h)
        (s6i2 :overlap s6i3)
        (s6i3 :overlap s6x7)
        (s6x7 :before s6x11)
        (document-creation-time :before s6d)
        (s7x :before s7x3)
        (s7x3 :before s7x5)
        (s7x :before s7x6)
        (s7x6 :overlap s7x8)
        (s6x7 :after s7x)
        (s8x5 :before s8x4)
        (document-creation-time :overlap s8x)
        (s6x7 :after s9x)
        (s9x :overlap s9x6)
        (s9x6 :after s9x8)
        (s9x8 :overlap s9x10)
        (s9x8 :overlap s9x13)
        (s9x13 :before s9x15)
        (s9x13 :overlap s9i2)
        (s9i2 :overlap s9i3)
        (s9i3 :before s9x3)
        (document-creation-time :before s10x)
        (document-creation-time :before s11x)
        (s11x :before s11x4)
        (s11x :overlap s11i3)
        (s11x :before s11x8)
        (s11x8 :overlap s11x10)
        (document-creation-time :before s12x)
        (s12x :after s12x2)
        (s12x2 :overlap s12x9)
        (s12x9 :overlap s12x10)
        (document-creation-time :before s12x4)
        (s12x4 :overlap s12i3)
        (s12i3 :overlap s12i4)
        (document-creation-time :before s12d)
        (s12x4 :after s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x2)
        (s13x2 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s15d :overlap s15x)
        (document-creation-time :before s15d)
        (s15x :after s15x4)
        (s15x4 :before s15x5)
        (s15x5 :overlap s15x8)
        (s15x4 :after s15x9)
        (s15x9 :overlap s15x10)
        (s15x10 :before s15x14)
        (s16d :overlap s16x)
        (document-creation-time :before s16d)
        (s16x :overlap s16x2)
        (s16x2 :after s16x3)
        (document-creation-time :before s17x)
        (s17x :before s17x4)
        (document-creation-time :before s18x)
        (s18x :overlap s18x6)
        (s18x6 :overlap s18x2)
        (s18x2 :overlap s18x3)
        (document-creation-time :before s19x4)
        (s19x4 :overlap s19x)
        (document-creation-time :before s20x)
        (s20x :overlap s20x5)
        (s20x5 :overlap s20x2)
        (s20x2 :overlap s20x3)
        (s20x3 :before s20x14)
        (s20x14 :overlap s20x17)
        (document-creation-time :before s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (s21x7 :before s21x8)
        (s21x8 :before s21x10)
        (s21x10 :overlap s21x13)
        (document-creation-time :before s22x)
        (s22x :overlap s22x11)
        (s22x11 :before s22x12)
        (s22x12 :overlap s22x14)
        (s22x12 :overlap s22h)
        (s22x11 :before s22x5)
        (s22x5 :overlap s22x7)
        (s22x7 :before s22x8)
        (document-creation-time :before s23x)
        (s23x :after s23x9)
        (s23x9 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (s24d :overlap s24x)
        (s24d2 :overlap s24x2)
        (document-creation-time :before s24d)
        (document-creation-time :before s24d2)
        (s24x :after s24x2)
        (document-creation-time :before s25x)
        (s25x :before s25x2)
        (s25x2 :after s25x6)
        (s25x2 :overlap s25x3)
        (s25x3 :overlap s25x4)
        (s25x4 :overlap s25x8)
        (s25x8 :after s25x10)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (s26x4 :before s26x7)
        (s26x :before s26x3)
        (s26x3 :overlap s26x12)
        (document-creation-time :before s27h)
        (s27h :overlap s27x2)
        (s27x2 :before s27x6)
        (s27x6 :overlap s27x7)
        (s28x :before s28x8)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x3)
        (s28x3 :before s28x16)
        (s28x3 :before s28x12)
        (s28x12 :overlap s28x13)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x4)
        (s30x4 :overlap s30x5)
        (s30x5 :before s30x6)
        (s30x6 :before s30x12)
        (s30x6 :after s30x17)
        (s30x6 :before s30x32)
        (s30x :overlap s30x20)
        (s30x20 :overlap s30x22)
        (s30x20 :overlap s30x23)
        (s30x23 :overlap s30x24)
        (s30x24 :overlap s30x25)
        (s30x25 :before s30x28)
        (s30x :overlap s31x)
        (s31x :overlap s31x3)
        (s31x :before s31x4)
        (s32x :before s32x4)
        (s32x :overlap s32x10)
        (s32x10 :overlap s32x11)
        (s32x11 :overlap s32x12)
        (s32x12 :overlap s32x13)
        (s32x :overlap s32x2)
        (s32x2 :overlap s32x15)
        (s32x15 :overlap s32x16)
        (document-creation-time :before s33x)
        (s33x :overlap s33x2)
        (s33x :overlap s33x3)
        (s33x3 :overlap s33x6)
        (s33x6 :before s33x8)
        (s33x :before s33x14)
        (s33x14 :before s33x20)
        (s33x20 :before s33x21)
        (s33x20 :overlap s33x23)
        (s33x23 :overlap s33x24)
        (s33x20 :before s33x28)
        (s33x20 :before s33x30)
        (s34d :overlap s34x)
        (document-creation-time :before s34d)
        (s34x :overlap s34x8)
        (s34x :after s34x2)
        (s34x2 :overlap s34x4)
        (s34x :after s35x)
        (s35x :before s35x4)
        (document-creation-time :before s36x)
        (s36x :overlap s36x9)
        (document-creation-time :before s37x)
        (s37x :before s37x7)
        (s37x :after s38x)
        (s38x :before s38x6)
        (s38x :overlap s38x12)
        (s38x :after s38x7)
        (s38x7 :after s38x8)
        (s37x7 :before s39x)
        (s39x :overlap s39x6)
        (s39x :before s39x2)
        (s39x2 :before s39x3)
        (s39x3 :overlap s39x4)
        (document-creation-time :before s40x)
        (s40x :after s40x2)
        (document-creation-time :before s41x)
        (s41x :overlap s41x2)
        (s41x2 :before s41x9)
        (s41x9 :before s41x11)
        (s41x2 :after s42x)
        (s42x :after s42x2)
        (s42x7 :overlap s42x)
        (document-creation-time :before s43x)
        (document-creation-time :before s43d)
        (s43x :overlap s43x2)
        (document-creation-time :before s44x)
        (s44x :overlap s44x2)
        (s44x2 :before s44x5)
        (document-creation-time :before s45x)
        (s45x :before s45x15)
        (s45x :overlap s45x2)
        (s45x2 :overlap s45x9)
        (s45x9 :overlap s45x10)
        (s45x10 :overlap s45x12)
        (s45x2 :after s45x3)
        (s45x3 :overlap s45e)
        (s45e :overlap s45x22)
        (s45x22 :overlap s45x23)
        (s45x23 :overlap s45x26)
        (s45x3 :overlap s45x4)
        (s45x4 :overlap s45x28)
        (document-creation-time :before s46x)
        (s46x :overlap s46x6)
        (s46x :before s46x9)
        (s46x :overlap s46x2)
        (s46x2 :overlap s46x11)
        (s46x2 :overlap s46x3)
        (s46x3 :overlap s46x15)
        (s46x15 :overlap s46x4)
        (s46x4 :overlap s46x21)
        (s46x21 :before s46x23)
        (document-creation-time :before s46d)
        (s46x9 :before s47x)
        (s47x :after s47x6)
        (s47x6 :overlap s47x9)
        (s47x :after s47x4)
        (s47x4 :overlap s47x5)
        (document-creation-time :before s47x2)
        (s47x2 :overlap s47x14)
        (s47x14 :overlap s3x2)
        (s3x2 :overlap s47x303)
        (s47x2 :before s47x11)
        (s47x11 :before s47x22)
        (s47x2 :overlap s47x3)
        (s47x3 :overlap s47x18)
        (s47x3 :overlap s47x15)
        (s48x :after s48x7)
        (s48x :overlap s48x2)
        (s48x2 :overlap s48x11)
        (s48x11 :overlap s48x13)
        (document-creation-time :before s48x3)
        (s48x3 :overlap s48x16)
        (s48x16 :overlap s48x18)
        (document-creation-time :before s49x)
        (s49x :before s49x7)
        (s49x :before s49x2)
        (s49x2 :after s49x3)
        (s49x2 :after s49x3)
        (s49x3 :overlap s49h4)
        (s49x3 :after s49x16)
        (s49x16 :overlap s49x20)
        (s49x16 :before s49x22)
        (s49x22 :overlap s49x23)
        (document-creation-time :before s49x24)
        (s49x24 :after s49x32)
        (s49x32 :overlap s49x33)
        (s49x33 :before s49x35)
        (s49x24 :before s49x37)
        (document-creation-time :before s50x)
        (s50x :before s50x6)
        (s50x :overlap s50x14)
        (s50x14 :before s50x16)
        (s50x14 :overlap s50x15)
        (s50x15 :before s50x17)
        (s50x :after s50x12)
        (s50x :overlap s50x2)
        (s50x2 :before s50x24)
        (s50x24 :after s50x23)
        (s50x2 :overlap s50x21)
        (s50x21 :overlap s50x22)
        (document-creation-time :before s51x)
        (s51x :overlap s51x3)
        (s51x3 :overlap s51x7)
        (s51x7 :before s51x9)
        (document-creation-time :before s52x)
        (s52x :overlap s52x7)
        (document-creation-time :before s53x)
        (s53x :overlap s53x2)
        (s53x2 :overlap s53x4)
        (s53x4 :overlap s53x7)
        (s53x :before s53x12)
        (document-creation-time :before s54x)
        (s54x :overlap s54x4)
        (s54x4 :after s54x5)
        (s54x :overlap s54x7)
        (s54x7 :overlap s54x8)
        (s54x8 :overlap s54x9)
        (document-creation-time :before s55x)
        (s55x :overlap s55x3)
        (s55x :after s55x2)
        (s55x2 :overlap s55h)
        (s55h :overlap s55h2)
        (document-creation-time :before s55d)
        (document-creation-time :before s57x)
        (s57x :after s57x4)
        (s57x4 :overlap s57x5)
        (s57x5 :overlap s57x9)
        (document-creation-time :before s58d)
        (s58d :overlap s58x)
        (s58x :after s58x2)
        (s58x2 :before s58x5)
        (s58x :overlap s58x3)
        (s59d :overlap s59x)
        (s59d2 :overlap s59x2)
        (s59d2 :before s59d)
        (s59x2 :overlap s59x3)
        (s59x3 :overlap s59x8)
        (s59x8 :overlap s59x9)
        (document-creation-time :before s59x4)
        (document-creation-time :before s59d)
        (s59x4 :overlap s59x11)
        (document-creation-time :before s60x)
        (s60x :overlap s60x2))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6h)
        (author :full-affirmative s6x)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6i3)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x15)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x3)
        (root :modal author)
        (author :full-negative s10x)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11i3)
        (author :full-affirmative s11x10)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x2)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i4)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x4)
        (root :modal author)
        (s13x3 :full-affirmative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x3)
        (s13x3 :full-negative s13x8)
        (s13x3 :full-negative s13x9)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x3)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x10)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x9)
        (root :modal author)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x3)
        (root :modal author)
        (author :full-affirmative s19i6)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x14)
        (author :full-affirmative s20x3)
        (author :neutral-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x7)
        (author :full-affirmative s21x15)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (s21x9 :full-affirmative s21x4)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x19)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x8)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x10)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x14)
        (author :full-affirmative s22x12)
        (author :neutral-affirmative s22x11)
        (author :neutral-affirmative s22x8)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (s22x2 :full-affirmative s22x)
        (s22x :unspecified s22x11)
        (author :neutral-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x4)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (root :modal author)
        (author :full-affirmative s25x6)
        (author :neutral-affirmative s25x2)
        (author :neutral-affirmative s25x3)
        (author :full-affirmative s25x10)
        (author :neutral-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x8)
        (root :modal author)
        (author :full-affirmative s26x4)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x12)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x7)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x17)
        (author :neutral-affirmative s28x12)
        (author :full-affirmative s28x20)
        (author :full-affirmative s28x18)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x2)
        (author :neutral-affirmative s28x16)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (root :modal author)
        (author :neutral-affirmative s29x4)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (s30i2 :full-affirmative s30x5)
        (author :full-affirmative s30x12)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x19)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x17)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x6)
        (author :full-affirmative s30x32)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x4)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x22)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x28)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x25)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x24)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x23)
        (author :full-affirmative s30x20)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x)
        (author :full-affirmative s30i2)
        (root :modal author)
        (s31p :full-affirmative s31x4)
        (author :full-negative s31x3)
        (author :full-negative s31p)
        (author :full-affirmative s31x)
        (author :full-affirmative s31p)
        (root :modal author)
        (s32x6 :full-affirmative s32x4)
        (author :full-affirmative s32x13)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x12)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x11)
        (author :full-affirmative s32x10)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x16)
        (author :full-affirmative s32x15)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x6)
        (root :modal author)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x2)
        (s33x2 :full-affirmative s33x6)
        (author :full-affirmative s33x8)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x3)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x21)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x23)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x28)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x30)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x14)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x34)
        (author :full-affirmative s33x2)
        (author :neutral-negative s33x36)
        (author :neutral-negative s33x2)
        (author :full-affirmative s33x15)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33x2)
        (root :modal author)
        (author :neutral-affirmative s34x8)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34x8)
        (root :modal author)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x7)
        (author :full-affirmative s36x9)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x6)
        (author :full-affirmative s38x12)
        (author :full-affirmative s38x)
        (author :full-affirmative s38x7)
        (author :full-affirmative s38x8)
        (root :modal author)
        (author :full-affirmative s39x7)
        (author :full-affirmative s39x6)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x4)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x)
        (s39x :unspecified s39x6)
        (author :full-affirmative s39s)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x3)
        (s39x3 :unspecified s39x4)
        (author :full-affirmative s39s)
        (root :modal author)
        (author :full-affirmative s40h)
        (author :full-affirmative s40i3)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x)
        (root :modal author)
        (s41i3 :full-affirmative s41x5)
        (author :full-affirmative s41x11)
        (author :full-affirmative s41x9)
        (author :full-affirmative s41x2)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42x)
        (s42p :full-affirmative s42x2)
        (author :full-affirmative s42p)
        (root :modal author)
        (author :neutral-affirmative s43x4)
        (author :neutral-affirmative s43x6)
        (s43x6 :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x6)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44i2 :full-affirmative s44x2)
        (author :full-affirmative s44x5)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (root :modal author)
        (author :full-affirmative s45x15)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x)
        (author :full-affirmative s45x5)
        (s45x5 :full-affirmative s45x12)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x9)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x5)
        (author :neutral-affirmative s45x26)
        (author :neutral-affirmative s45x5)
        (s45x5 :neutral-affirmative s45x23)
        (author :neutral-affirmative s45x22)
        (author :neutral-affirmative s45x5)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x3)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x28)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x4)
        (author :full-affirmative s45x5)
        (root :modal author)
        (author :full-affirmative s46x6)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x9)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x11)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x15)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x3)
        (author :full-affirmative s46s)
        (s46s :full-affirmative s46x23)
        (author :full-affirmative s46x21)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x4)
        (author :full-affirmative s46s)
        (author :full-affirmative s46i6)
        (author :full-affirmative s46i3)
        (author :full-affirmative s46i2)
        (root :modal author)
        (author :full-affirmative s47x9)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x8)
        (author :full-affirmative s47s)
        (author :full-negative s47x6)
        (author :full-negative s47s)
        (author :neutral-affirmative s47x5)
        (author :neutral-affirmative s47s)
        (author :neutral-affirmative s47x4)
        (author :neutral-affirmative s47s)
        (author :full-affirmative s47x)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x303)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x302)
        (author :full-affirmative s47s)
        (author :full-negative s47x300)
        (author :full-negative s47s)
        (s47s :full-affirmative s47x14)
        (author :full-affirmative s47x11)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47s)
        (author :full-negative s47x18)
        (author :full-negative s47s)
        (s47s :full-negative s47i2)
        (s47s :full-affirmative s47x15)
        (author :full-affirmative s47x3)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x22)
        (author :full-affirmative s47i3)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48x3)
        (root :modal author)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x)
        (author :full-affirmative s49i6)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49h4)
        (author :full-affirmative s49x3)
        (author :full-negative s49x16)
        (author :full-affirmative s49x24)
        (author :full-affirmative s49x33)
        (author :full-affirmative s49x32)
        (author :full-affirmative s49x37)
        (root :modal author)
        (author :full-affirmative s50x6)
        (author :full-affirmative s50x17)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x12)
        (author :full-affirmative s50x)
        (author :full-affirmative s50x23)
        (author :full-affirmative s50x24)
        (author :full-affirmative s50x21)
        (author :full-affirmative s50x22)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51x9)
        (author :full-affirmative s51x7)
        (author :full-affirmative s51x)
        (root :modal author)
        (author :full-affirmative s52x7)
        (author :full-affirmative s52x)
        (root :modal author)
        (s53i2 :full-affirmative s53x2)
        (author :full-affirmative s53x5)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x4)
        (author :full-affirmative s53x8)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x7)
        (author :full-affirmative s53x)
        (author :full-affirmative s53i2)
        (root :modal author)
        (author :full-affirmative s54x5)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-affirmative s54x8)
        (author :full-affirmative s54x9)
        (author :full-affirmative s54x7)
        (root :modal author)
        (author :full-affirmative s55x3)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55h)
        (author :full-affirmative s55h2)
        (root :modal author)
        (s56i2 :full-affirmative s56x9)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x11)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x14)
        (root :modal author)
        (s57x2 :full-affirmative s57x9)
        (author :full-affirmative s57x5)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (s58i2 :full-affirmative s58x5)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x3)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x)
        (author :full-affirmative s58i2)
        (root :modal author)
        (s59x7 :full-affirmative s59x2)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x9)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x8)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x3)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x11)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x4)
        (author :full-affirmative s59x7)
        (root :modal author)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60x)
        (author :full-affirmative s60x2))
    :coref ((s1x2 :same-entity s2x3)
        (s2x :same-event s3x)
        (s1i2 :same-entity s3i3)
        (s2x3 :same-entity s3s)
        (s3x3 :same-entity s4x11)
        (s3x :same-event s4x10)
        (s4x10 :same-event s5x4)
        (s4x10 :same-event s5x7)
        (s5x4 :same-event s6x)
        (s5x4 :same-event s6x7)
        (s6x7 :same-event s7x5)
        (s6x3 :same-event s7x3)
        (s7x3 :same-event s8x5)
        (s6x7 :same-event s8x4)
        (s3i3 :same-entity s10i2)
        (s3x :same-event s10x3)
        (s8x3 :same-entity s11x3)
        (s11i2 :same-entity s12p)
        (s11i2 :same-entity s13p)
        (s13p2 :same-entity s14i2)
        (s14i2 :same-entity s15i2)
        (s15i2 :same-entity s16i2)
        (s12c4 :same-entity s18c)
        (s12x11 :subset-of s19x6)
        (s19i7 :same-entity s20x16)
        (s20x16 :same-entity s21i2)
        (s21i2 :same-entity s22p)
        (s5x7 :same-event s22x14)
        (s21i2 :same-entity s22x13)
        (s22c :same-entity s23c5)
        (s17x2 :subset-of s24x3)
        (s12x11 :subset-of s24x7)
        (s22x14 :same-event s24x5)
        (s24x7 :same-entity s25x5)
        (s24x4 :same-entity s25i2)
        (s4x11 :same-entity s25s)
        (s3x :same-event s25x10)
        (s25x6 :same-event s25x10)
        (s24c :same-entity s25c)
        (s3x :same-event s26x7)
        (s26x7 :same-event s27x7)
        (s25i2 :same-entity s27x5)
        (s27x6 :same-event s28x8)
        (s27x5 :same-entity s28x7)
        (s27x7 :same-event s28x13)
        (s25s :same-entity s28x11)
        (s28x7 :same-entity s30x27)
        (s28x7 :same-entity s30i3)
        (s30x :same-event s32i2)
        (s26x4 :same-event s33x8)
        (s25x9 :same-event s33x11)
        (s26x2 :same-entity s33x9)
        (s20c :same-entity s33c4)
        (s3s :same-event s36x10)
        (s33c4 :same-entity s36c)
        (s30x32 :same-event s37x7)
        (s36x10 :same-event s37x5)
        (s37x3 :same-entity s38x5)
        (s37x2 :same-entity s38x9)
        (s28x11 :same-entity s39x8)
        (s39s :same-entity s39x5)
        (s33x11 :same-event s40x4)
        (s3x :same-event s41x3)
        (s33x27 :same-entity s41x10)
        (s33x28 :same-event s41x11)
        (s3x :same-event s44x6)
        (s44x6 :same-event s45x15)
        (s45x2 :same-event s45x18)
        (s44x6 :same-event s45i2)
        (s7x3 :same-event s46x23)
        (s46s2 :same-entity s47s)
        (s46x9 :same-event s47x20)
        (s46x24 :same-event s47x21)
        (s36c :same-entity s48c)
        (s47s :same-entity s48s)
        (s46g :same-event s48g)
        (s48s :same-entity s49s)
        (s47x21 :same-event s49x8)
        (s37x5 :same-event s49x13)
        (s10i2 :same-entity s49i4)
        (s47x22 :same-event s49x37)
        (s49x9 :same-event s50x3)
        (s49x8 :same-event s50x3)
        (s50x3 :same-event s52x12)
        (s1i2 :same-entity s53i2)
        (s52x12 :same-event s53i3)
        (s53i2 :same-entity s54i2)
        (s54i2 :same-entity s55i2)
        (s55i2 :same-entity s56i2)
        (s49x37 :same-event s56x14)
        (s54x2 :same-entity s57x2)
        (s56i2 :same-entity s58i2)
        (s20c :same-entity s58c)))

### Differences between run 1 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 歌手; 歌手 :place country; identity-91 :aspect state
  you have, the gold does not: individual-person :mod 歌手; 歌手 :mod country
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: 爆炸-01 :temporal 临近-01; 临近-01; 临近-01 :ARG0 演唱会; 临近-01 :ARG1 尾声; 临近-01 :aspect state; 爆炸-01 :temporal date-entity; date-entity :time h22m33; h22m33; 时间 :mod 当地; 当地; and :cause 爆炸-01; and; and :op1 死亡-01; and :op2 伤-01 ... (1 more)
  you have, the gold does not: None; None :op1 临近-00; 临近-00; 临近-00 :ARG1 尾声; 演唱会 :part 尾声; 临近-00 :aspect state; None :op2 致使-01; 致使-01; 致使-01 :ARG0 发生-01; 发生-01; 发生-01 :ARG1 爆炸-01; 发生-01 :temporal date-entity; 时间 :mod None; None ... (7 more)
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 爆炸-01 :temporal 临近-01; 临近-01; 临近-01 :ARG0 show; show; show :name name; name :op1 "“"; name :op2 "危险"; name :op3 "女人"; name :op4 "”"; name :op5 "巡回"; name :op6 "演唱会"; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person ... (8 more)
  you have, the gold does not: None; None :op1 临近-00; 临近-00; 临近-00 :ARG1 尾声; 演唱会 :part 尾声; 演唱会; 演唱会 :mod 巡回; 巡回; 演唱会 :topic cultural-activity; cultural-activity; cultural-activity :name name; name :op1 "危险"; name :op2 "女人"; 演唱会 :poss individual-person ... (10 more)
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: and; and :op1 达-01; 达-01; 达-01 :ARG0 观众; 观众 :place 现场; 现场; 达-01 :ARG1 人; 人; 人 :quant 21000; 达-01 :degree intensifier; 达-01 :aspect state; and :op2 离开-01; 人士 :quant 大批; 大批 ... (15 more)
  you have, the gold does not: None; None :op1 多达-00; 多达-00; 多达-00 :ARG1 观众; 观众 :mod None; None; 观众 :quant 21000; 21000; 多达-00 :aspect state; None :op2 离开-01; 人士 :quant None; None; 人士 :mod None; None ... (3 more)
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: and; and :op1 宣布-01; 警察 :place local-region; local-region; local-region :name name; name; name :op1 "大"; name :op2 "曼彻斯特"; 宣布-01 :ARG1 事件; 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 恐怖; and :op2 认定-02 ... (8 more)
  you have, the gold does not: None; None :op1 宣布-01; 警察 :mod None; None; None :op1 曼彻斯特; 曼彻斯特; 宣布-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod None; None; None :op2 认定-02 ... (6 more)
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 thing; thing; thing :refer-number singular; identity-91 :ARG2 袭击-01; 袭击-01 :mod 恐怖; 恐怖; and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state ... (57 more)
  you have, the gold does not: None; None :ARG1 袭击-01; 袭击-01 :mod None; None; 惨重-01 :ARG1 袭击-01; 惨重-01 :degree 最; 袭击-01 :mod 死伤; 死伤; 袭击-01 :aspect state; None :ARG2 袭击-01; 袭击-01 :mod None; None; 袭击-01 :ord None; None ... (6 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 声称-01 :ARG1 and; and; and :op1 身亡-01; 身亡-01 :reason 爆炸-01; and :op2 受伤-01; 受伤-01 :ARG0 人; 包括-01 :ARG0 人; 包括-01 :ARG1 儿童; 包括-01 :aspect state; 声称-01 :aspect performance
  you have, the gold does not: None; None :op1 声称-01; 声称-01 :ARG1 身亡-01; 身亡-01 :place 爆炸-01; None :op2 受伤-01; 受伤-01 :ARG0 包括-01; 包括-01 :ARG1 人; 人 :mod 儿童; 儿童 :mod None; None
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 包括-01; 包括-01 :ARG0 者; 死-01 :ARG0 者; 死-01 :aspect state; 包括-01 :ARG1 者; 袭击-01 :aspect performance; 包括-01 :aspect state
  you have, the gold does not: None; None :ARG0 者; 死-01 :ARG1 者; None :ARG1 者; None :aspect state
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: and; and :op1 派遣-01; 派遣-01 :ARG0 organization; organization; organization :name name; name; name :op1 "西北"; name :op2 "救护车"; name :op3 "服务"; 派遣-01 :ARG1 救护车; 救护车 :unit 辆; 辆; 救护车 :quant 60; 赶往-01 :ARG0 s9x4 ... (32 more)
  you have, the gold does not: None; None :op1 派遣-01; 派遣-01 :ARG0 救护车; 救护车 :mod None; None; 救护车 :name? None; 派遣-01 :ARG1 s9x辆; s9x辆; s9x辆 :quant 60; s9x辆 :unit None; None; None :op2 护送-01; 医院 :mod None; None ... (5 more)
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01; 受伤-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 歌手; 歌手; 受伤-01 :place 事件; 受伤-01 :aspect performance; 受伤-01 :polarity -
  you have, the gold does not: None; None :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 None; None; None :polarity -; None :place 事件; None :aspect performance
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 认定-02; 认定-02 :ARG0 警方; 警方; 认定-02 :ARG1 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; 认定-02 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 移民; 移民 :mod 裔; 裔 ... (26 more)
  you have, the gold does not: None; None :ARG1 individual-person; s11identity-91 :ARG1 individual-person; s11identity-91; s11identity-91 :ARG2 袭击者; 袭击者; None :ARG2 移民; 移民 :mod None; None; 移民 :mod None; None; 移民 :mod None; None; None :aspect state
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: and; and :op1 出生-01; 出生-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 出生-01 :place 家庭; 家庭; 家庭 :mod 穆斯林; 穆斯林; 家庭 :mod country; country; country :name name; name :op1 "利比亚" ... (57 more)
  you have, the gold does not: None; None :op1 出生-01; 出生-01 :ARG0 s11a; 出生-01 :place 南部; None :op2 长大-01; 长大-01 :ARG0 s11a; 长大-01 :place 地区; 地区; 地区 :name name; name :op1 "华里"; name :op2 "区"; None :op3 住-01; 住-01 :ARG0 s11a; 住-01 :ARG1 city ... (32 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91; but-91 :ARG2 and; and; and :op1 否认-01; 否认-01 :ARG0 者; 者; 礼拜-00 :ARG0 者; 礼拜-00 :place 寺; 礼拜-00 :aspect habitual; 说法 :mod 这; 这; 说法 :quant 1; and :op2 表示-01; 表示-01 :ARG0 者 ... (26 more)
  you have, the gold does not: None; None :ARG1 否认-01; 否认-01 :ARG0 礼拜者; 礼拜者; 寺 :part 礼拜者; 寺 :poss 寺; 寺; 礼拜-00 :ARG0 礼拜者; 说法 :mod None; None; None :refer-number singular; None :ARG2 表示-01; 表示-01 :ARG0 礼拜者; 表示-01 :ARG1 知道-01 ... (6 more)
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: consecutive; consecutive :op1 加入-01; consecutive :op2 变成-01; 变成-01 :ARG0 individual-person; 分子 :mod 激进; 激进; 激进 :aspect state; 变成-01 :temporal 来; 来; 来 :op1 近年
  you have, the gold does not: None; None :op1 加入-01; None :op2 变成-01; 变成-01 :ARG1 individual-person; 分子 :mod None; None; 变成-01 :temporal 近年
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00; 布告-00 :ARG0 清真寺; 布告-00 :temporal date-entity; 布告-00 :mod 曾; 曾; 布告-00 :aspect performance; 布告-00 :topic and; and; and :op1 支持-01; 支持-01 :ARG1 反-01; 反-01; 反-01 :ARG1 恐 ... (18 more)
  you have, the gold does not: None; None :op1 支持-01; 支持-01 :ARG0 清真寺; 支持-01 :ARG1 反恐; 反恐; 反恐 :ARG1 恐; 支持-01 :aspect performance; None :op2 震惊-01; 震惊-01 :ARG1 负责人; 负责人; None :op3 继续-01; 面目 :mod None; None; 后 :op1 布告 ... (3 more)
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: and; and :op1 就读-01; 就读-01 :ARG1 school; school; school :name name; name :op2 "大学"; and :op2 学习-01; 管理 :mod 工商; 工商; 学习-01 :temporal date-entity; and :op3 开除-01; 开除-01 :ARG0 school
  you have, the gold does not: None; None :op1 就读-01; 就读-01 :ARG1 大学; 大学; 大学 :name name; 就读-01 :aspect performance; None :op2 学习-01; 管理 :mod None; None; 学习-01 :aspect activity; None :op3 开除-01; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  the gold has, you do not: 回到-01; 回到-01 :ARG0 父母; 回到-01 :ARG1 country; country; country :name name; 回到-01 :temporal 后; 下台-01 :ARG0 individual-person; 下台-01 :aspect performance; 回到-01 :aspect performance
  you have, the gold does not: None; None :ARG0 父母; None :ARG1 父母; None; None :ARG2 individual-person; name :op1 "阿比迪"; None :ARG1 国家; 国家; 国家 :name name; None :temporal 后; 下台-01 :ARG1 individual-person; individual-person; individual-person :name name; name ... (1 more)
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: and; and :op1 成为-01; 成为-01 :ARG0 住处; 住处 :place city-district; city-district; city-district :name name; 住处 :possessor individual-person; individual-person; individual-person :name name; name; name :op1 "阿贝迪"; 调查-01 :topic 重点; 调查-01 :aspect activity; 成为-01 :aspect performance ... (18 more)
  you have, the gold does not: None; None :op1 成为-01; 重点 :mod 调查-01; 调查-01 :ARG1 住处; 住处 :poss s18e; 成为-01 :place 地方; 地方; 地方 :name name; 成为-01 :aspect state; None :op2 利用-01; 利用-01; 利用-01 :ARG0 警察; 警察 :mod None; None ... (9 more)
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: and; and :op1 被捕-01; 被捕-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "阿贝迪" ... (7 more)
  you have, the gold does not: None; None :op1 被捕-01; 被捕-01 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 s18e; None :ARG3 None; None; None :op2 存在-01; 存在-01; 存在-01 :ARG1 关联; 关联; 关联 :ARG1 individual-person; 关联 :ARG2 案 ... (4 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: and; and :op1 展开-01; 展开-01 :ARG1 行动-01; 行动-01; 行动-01 :ARG0 警方; 行动-01 :aspect activity; 地点 :mod 另外; 另外; 地点 :unit 个; 个; 地点 :place 南部; 展开-01 :mod 还; 还; and :op2 突袭-01 ... (15 more)
  you have, the gold does not: None; None :op1 展开-01; 展开-01 :ARG1 行动; 行动; 地点 :mod None; None; 南部 :part 地点; None :op2 突袭-01; 住址 :place 华里; 华里; 华里 :name name; name :op1 "华里"; name :op2 "区"; None :op3 逮捕-01 ... (6 more)
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 报-01; 报-01 :ARG0 人员; 人员 :unit 位; 位; 人员 :quant 1; 工作-01 :aspect habitual; 工作-01 :place 社区; 社区 :mod 穆斯林; 穆斯林; 报-01 :ARG1 称-02; 称-02; 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG0 人员 ... (23 more)
  you have, the gold does not: None; None :op1 报称-00; 报称-00; 报称-00 :ARG0 人员; 人员 :mod None; None; 工作-01 :ARG1 社区; 社区 :mod None; None; 报称-00 :ARG1 警告-01; 警告-01 :ARG0 他们; 他们; 他们 :refer-person 3rd; 他们 :refer-number plural ... (15 more)
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 试图-01; 试图-01 :ARG0 机关; 机关 :mod 情报; 情报; 试图-01 :ARG1 确定-01; 确定-01 :ARG1 umr-choice; umr-choice; umr-choice :op1 行事-01; 袭击-01 :aspect performance; 行事-01 :mod 单独; 单独; 行事-01 :aspect performance; umr-choice :op2 have-role-91; have-role-91 ... (38 more)
  you have, the gold does not: None; None :ARG1 确定-01; 机关 :mod None; None; 确定-01 :ARG1 行事-01; 行事-01 :mod None; None; 确定-01 :aspect performance; None :ARG2 成员; 成员 :mod None; None; None :mod None; None; None :mod None ... (2 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "内政"; name :op3 "部"; have-org-role-91 :ARG3 部长; 部长; 告诉-01 :ARG1 and; and; and :op1 回来-01; 回来-01 :ARG1 country; country ... (27 more)
  you have, the gold does not: None; None :op1 告诉-01; None :ARG1 individual-person; None; None :ARG3 None; None; None :mod None; None; None :mod None; None; 告诉-01 :ARG1 电视台; 电视台 :name name; 告诉-01 :ARG2 回来-01; 回来-01 :ARG0 s23e ... (11 more)
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: and; and :op1 逮捕-01; 逮捕-01; 逮捕-01 :ARG0 当局; 逮捕-01 :ARG1 父亲; 父亲; have-rel-role-91 :ARG3 父亲; have-rel-role-91; have-rel-role-91 :ARG2 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; 逮捕-01 :temporal date-entity ... (11 more)
  you have, the gold does not: None; None :ARG0 当局; None :ARG1 人; 人; None :ARG1 人; None; None :ARG2 individual-person; individual-person; individual-person :name name; name; name :op1 "萨尔曼"; None :ARG3 None; None; None :ARG1 人 ... (6 more)
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and; and :op1 策划-01; 袭击-01 :aspect performance; 策划-01 :place country; 策划-01 :aspect performance; and :op2 接触-01; 接触-01 :ARG0 弟弟; 接触-01 :frequency 频繁; and :op3 熟知-01; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案 ... (11 more)
  you have, the gold does not: None; None :op1 怀疑-01; 怀疑-01 :ARG0 弟弟; 怀疑-01 :ARG1 策划-01; 怀疑-01 :place country; 怀疑-01 :aspect performance; None :op2 接触-01; 接触-01 :ARG0 频繁; None :op3 熟知-01; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸案; 爆炸案; 爆炸案 :mod 竞技场 ... (2 more)
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 显示-01; 显示-01 :ARG0 图片; 发表-01 :ARG1 图片; 发表-01; 发表-01 :ARG0 newspaper; name :op1 "《"; name :op2 "纽约时报"; name :op3 "》"; 发表-01 :aspect performance; 图片 :mod 残片; 残片 :part 装置; 装置; 爆炸-01 :ARG0 装置; 爆炸-01 ... (28 more)
  you have, the gold does not: None; None :ARG0 图片; 图片 :topic 残片; 残片 :mod 爆炸; 爆炸; 爆炸 :mod None; None; None :mod None; None; None :ARG1 图片; None; None :ARG0 newspaper; name :op1 "纽约"; name :op2 "时报" ... (13 more)
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 者; 受害-01 :ARG1 者; 受害-01; 受害-01 :aspect performance; 者 :quant 大多数; 大多数; have-location-91 :ARG1 周围; 周围 :op1 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance ... (4 more)
  you have, the gold does not: None; None :ARG1 受害者; 受害者; 受害者 :quant None; None; s27x大多数 :ARG1 受害者; s27x大多数; s27x大多数 :mod None; None; 受害者 :place 周围; 周围 :op1 袭击者; 袭击者; None :temporal 时; 时 ... (2 more)
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: and; and :op1 掀翻-00; 掀翻-00; 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 爆炸; 掀翻-00 :ARG1 身躯; 身躯 :part 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; 掀翻-00 :aspect performance; and :op2 穿透-00 ... (25 more)
  you have, the gold does not: None; None :op1 掀翻-01; 掀翻-01; 掀翻-01 :ARG1 身躯; 身躯 :poss s28c; 掀翻-01 :ARG0 冲击力; 冲击力 :mod None; None; None :ARG0 冲击力; None; 掀翻-01 :aspect performance; None :op2 穿透-01; 穿透-01; 穿透-01 :ARG0 s28c ... (17 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 发现-01; 发现-01 :ARG1 装置; 装置; 装置 :mod 小型; 小型; 疑似-01 :ARG0 装置; 疑似-01; 疑似-01 :ARG1 引爆器; 引爆器; 引爆器 :mod 手动; 手动; 疑似-01 :aspect state; 发现-01 :aspect performance
  you have, the gold does not: None
Sentence 30: your graph is missing or cannot be read.
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 要求-02; 要求-02 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 要求-02 :ARG1 方; 方; 方 :mod country; country; country :name name; name; name :op1 "美"; 要求-02 :ARG2 继续-01; 继续-01 ... (6 more)
  you have, the gold does not: None; None :ARG0 she; she; she :refer-person 3rd; she :refer-number singular; None :ARG1 美方; 美方; None :ARG2 泄露-01; 泄露-01 :polarity -; 泄露-01 :ARG0 美方; None :aspect performance
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: and; and :op1 认为-02; 认为-02; 认为-02 :ARG1 行为; 行为; 行为 :mod 背叛-01; 背叛-01; 背叛-01 :ARG0 官员; 官员; 官员 :mod 我行我素; 我行我素; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构 ... (42 more)
  you have, the gold does not: None; None :op1 认为-01; 认为-01; 认为-01 :ARG1 不利-01; 不利-01 :ARG1 行动; 行动; 行动 :topic 调查; 调查; 成功-01 :ARG1 行动; 成功-01 :ARG0 s32f; 不利-01 :degree 极其; 极其; 认为-01 :aspect state; None :op2 表明-01 ... (11 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 报道-01; 报道-01 :ARG0 company; company; company :name name; name; name :op1 "BBC"; 报道-01 :aspect performance; 称-02 :ARG1 and; and; and :op1 表示-01; 表示-01 :ARG0 and; and ... (119 more)
  you have, the gold does not: None; None :ARG0 BBC; BBC; BBC :name? None; None :ARG1 表示-01; 表示-01 :ARG0 政府; 政府 :mod None; None; None :aspect performance
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 可疑-01 :ARG0 物品; 可疑-01 :aspect state; 物品 :place park; park; park :name name; name; name :op1 "座堂"; name :op2 "花园"; date-entity :day 第二天; 第二天; date-entity :time h13m32; h13m32 ... (6 more)
  you have, the gold does not: None; None :op1 发现-01; 可疑-01 :ARG1 物品; 发现-01 :place 花园; 花园; 花园 :name? None; date-entity :day None; None; date-entity :time None; None; None :op2 出动-01; 小组 :mod None; None; None :aspect performance
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 确认-02; 确认-02 :ARG1 物品; 确认-02 :ARG2 衣物; 遗留-01 :ARG1 衣物; 遗留-01; 遗留-01 :ARG2 现场; 遗留-01 :aspect performance; 确认-02 :temporal 后来; 后来; 确认-02 :aspect performance
  you have, the gold does not: None; None :ARG1 物品; 物品 :mod None; None; None :ARG2 衣物; None :place 现场; None :aspect performance
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 提供-01 :ARG0 and; and; and :op1 居民; 居民 :place city; city; city :name name; name; name :op1 "曼彻斯特"; and :op2 公司; 公司 :mod 出租车; 出租车; 提供-01 :ARG1 and; and; and :op1 交通 ... (15 more)
  you have, the gold does not: None; None :op1 提供-01; 提供-01 :ARG0 居民; 居民 :mod None; None; 提供-01 :ARG1 交通; 交通 :mod None; None; 民众 :ARG0-of? None; 提供-01 :temporal? None; None :op2 提供-01; 提供-01; 提供-01 :ARG0 公司; 公司 :mod None ... (7 more)
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 走散-00; 走散-00 :ARG0 and; and; and :op1 父母; 父母 :quant 许多; 许多; and :op2 孩子; 孩子; 孩子 :quant 许多; 走散-00 :place 演唱会; 走散-00 :temporal 后; 事发-01 :aspect performance; 走散-00 :aspect performance
  you have, the gold does not: None; None :ARG0 父母; 父母 :and? None; None :temporal 后; None :place 演唱会; None :aspect performance
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: and; and :op1 提供-02; 提供-02; 提供-02 :ARG0 酒店; 酒店 :place 附近; 附近; 酒店 :quant 1; 酒店 :unit 家; 家; 提供-02 :ARG2 儿童; 走失-00 :ARG0 儿童; 走失-00; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01 ... (14 more)
  you have, the gold does not: None; None :op1 提供-01; 提供-01; 提供-01 :ARG0 酒店; 酒店 :mod None; None; 提供-01 :ARG1 庇护; 庇护; 提供-01 :ARG2 儿童; None :ARG1 儿童; None; 提供-01 :aspect performance; None :op2 认领-00; 认领-00 :place 酒店 ... (1 more)
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; station; station :name name; name; name :op1 "维多利亚站"; station :place city; city; city :name name; name; name :op1 "曼彻斯特" ... (17 more)
  you have, the gold does not: None; None :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :poss 维多利亚站; 维多利亚站; 维多利亚站 :name? None; 暂停-01 :aspect performance; None :op2 疏散-01; None :op3 关闭-01; 关闭-01 :temporal 第二天; 第二天; 关闭-01 :aspect performance
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 首相; 首相; 称-01 :ARG1 事件; 称-01 :ARG2 袭击-01; 袭击-01 :mod 恐怖; 恐怖; 袭击-01 :mod 骇人听闻; 骇人听闻; 袭击-01 :quote 称-01; 袭击-01 :aspect performance ... (11 more)
  you have, the gold does not: None; None :op1 称-01; None :ARG1 individual-person; None; None :ARG3 None; None; 称-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; 袭击-01 :mod None; None; 袭击-01 :mod None; None ... (11 more)
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01 :ARG1 事件; 称-01 :ARG2 行为; 行为 :mod 邪恶; 邪恶; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 致敬-01 :ARG1 and; and; and :op1 居民; 居民 :mod 当地; 当地 ... (10 more)
  you have, the gold does not: None; None :op1 称-01; 称-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 行为; 行为 :mod None; None; 称-01 :aspect performance; None :op2 致敬-01; 致敬-01 :ARG1 居民; 居民 :mod None; None; 帮助-01 :ARG0 居民 ... (3 more)
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 宣布-01; 宣布-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 宣布-01 :ARG1 举行-01; 举行-01 :ARG1 仪式; 仪式; 仪式 :mod 守夜; 举行-01 :place park; park; park :name name; 举行-01 :temporal 第二天; 第二天 ... (6 more)
  you have, the gold does not: None; None :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "他"; None :ARG1 举行-01; 举行-01 :ARG1 守夜; 守夜 :mod None; None; None :mod? None; 举行-01 :place 广场; 广场; 广场 :name name; name ... (7 more)
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 宣布-01; 宣布-01 :ARG0 党派; 党派 :mod 各大; 各大; 宣布-01 :ARG1 暂停-01; 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选; 竞选 :temporal date-entity; 竞选 :place country; country; country :name name ... (7 more)
  you have, the gold does not: None; None :ARG0 党派; 党派 :mod None; None; None :ARG1 暂停-01; 暂停-01 :ARG1 活动; 活动 :mod None; None; 活动 :topic 大选; 大选 :mod None; None; 大选 :temporal date-entity; None :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: 表达-01; 表达-01 :ARG0 individual-person; individual-person :ARG1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG3 女王; 女王; 表达-01 :ARG1 同情-01; 同情-01; 同情-01 :ARG0 individual-person; 同情-01 :manner 深切; 深切; 深切 :degree intensifier; 同情-01 :aspect state; 同情-01 :quote 表达-01 ... (9 more)
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 individual-person; None; None :ARG3 None; None; None :ARG1 同情; 同情; 同情 :degree 最; 最; 同情 :mod None; None; None :ARG2 人; 事件 :mod None ... (2 more)
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: and; and :op1 发表-01; 作家 :mod 专栏; 专栏; 专栏 :topic 政治; 政治; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance; and :op2 称-02; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案 ... (55 more)
  you have, the gold does not: None; None :op1 发表-01; 作家 :mod None; None; None :mod None; None; 推特 :ARG0-of? None; None :op2 称-02; 称-02 :ARG1 寻找-01; 寻找-01 :ARG0 作家; 方案 :mod None; None; None :mod None; None ... (16 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: and; and :op1 举办-01; 举办-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name :op1 "欧洲"; name :op2 "足球"; name :op3 "协会"; 举办-01 :ARG1 仪式; 仪式; 仪式 :manner 默哀-01; 默哀-01; 默哀-01 :aspect performance; 举办-01 :purpose 此 ... (102 more)
  you have, the gold does not: None; None :op1 开赛-01; 开赛-01 :ARG0 决赛; 决赛; 决赛 :mod None; None; 决赛 :mod None; None; None :ord? None; 决赛 :ARG1-of? None; 决赛 :place country; 开赛-01 :temporal 前; None :op2 举办-01; 举办-01 :ARG0 协会 ... (25 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: and; and :op1 声明-01; 声明-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "曼联"; 声明-01 :ARG1 have-condition-91; have-condition-91; have-condition-91 :ARG1 举办-01; 举办-01 :ARG0 sports-organization; 举办-01 :ARG1 仪式; 仪式; 仪式 :mod 游行-01 ... (91 more)
  you have, the gold does not: None; None :op1 声明-01; 声明-01 :ARG0 曼联; 曼联; 声明-01 :ARG1 举办-01; 举办-01 :ARG0 曼联; 举办-01 :ARG1 游行; 游行; 游行 :mod None; None; 举办-01 :condition? None; None :aspect performance
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: and; and :op1 献给-01; name :op1 "曼彻斯特市"; 夺冠-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "曼联"; 夺冠-01 :place game; game; game :name name; name; name :op1 "欧霸杯"; 夺冠-01 :aspect performance ... (52 more)
  you have, the gold does not: None; None :op1 献给-01; name :op1 "曼彻斯特"; name :op2 "市"; 夺冠-01 :ARG0 球会; 夺冠-01 :place 欧霸杯; 欧霸杯; None :op2 捐出-01; 捐出-01 :ARG0 俱乐部; 俱乐部; 俱乐部 :name? None; 捐出-01 :ARG1 s48x英镑; s48x英镑; s48x英镑 :quant 1000000 ... (9 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; 震惊-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "曼彻斯特城" ... (110 more)
  you have, the gold does not: None; None :op1 震惊-01; 震惊-01 :ARG0 事件; 事件 :mod None; None; 震惊-01 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG3 None; None; 震惊-01 :aspect performance; None :op2 参与-01; 参与-01 :ARG0 妻儿; 妻儿 :poss individual-person ... (23 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and; and :op1 取消-01; 取消-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "切尔西"; name :op2 "足球"; name :op3 "俱乐部"; 拿下-01 :ARG0 sports-organization; 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总 ... (63 more)
  you have, the gold does not: None; None :op1 拿下-01; 拿下-01 :ARG0 切尔西; 切尔西; 切尔西 :name? None; 拿下-01 :ARG1 总冠军; 总冠军; 总冠军 :mod None; None; 拿下-01 :temporal 前夕; 开赛-01 :ARG1 决赛; 决赛 :mod None; None; None :op2 取消-01 ... (15 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: 取消-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "阿森纳"; name :op2 "足球"; name :op3 "俱乐部"; identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍; 队伍 :mod 决赛; 决赛; 队伍 :mod 另 ... (27 more)
  you have, the gold does not: None; None :op1 取消-01; 取消-01 :ARG0 阿森纳; 阿森纳; 阿森纳 :name? None; 取消-01 :ARG1 直播; 直播; 举办-01 :ARG1 直播; 举办-01 :place 球场; 球场; 球场 :mod None; None; 球场 :poss 阿森纳; 取消-01 :cause? None ... (6 more)
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01; 成为-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; name; name :op1 "千禧"; name :op2 "球场"; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 场地; 场地; 场地 :mod 决赛; event :place 场地; event ... (38 more)
  you have, the gold does not: None; None :ARG0 球场; 球场; 球场 :mod None; None; 球场 :topic 决赛; 决赛 :mod None; None; None :mod? None; None :ARG1 足球比赛; 足球比赛; 足球比赛 :ord None; None; None :value 1 ... (5 more)
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 写道-01; 写道-01 :ARG0 individual-person; 写道-01 :ARG1 and; and; and :op1 碎-01; 碎-01; 碎-01 :ARG0 心; 碎-01 :aspect state; 碎-01 :quote 写道-01; and :op2 觉得-01; 觉得-01; 觉得-01 :ARG1 抱歉-01; 抱歉-01; 抱歉-01 :quote 写道-01 ... (32 more)
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 心; 心 :mod? None; None :ARG1 心; None; None :ARG0 Twitter; Twitter; Twitter :name? None; None :place Twitter; None :temporal 后; None :aspect performance
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: and; and :op1 确定-01; 确定-01 :ARG1 公司; 公司; 公司 :mod 唱片; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次; 场次 :part event; event; event :name name; name :op1 "危险" ... (35 more)
  you have, the gold does not: None; None :op1 确定-01; 确定-01 :ARG0 唱片; 唱片 :mod None; None; 确定-01 :ARG1 取消-01; 取消-01 :ARG1 演出; 演出; 演出 :mod None; None; None :mod None; None; 演出 :mod? None; 确定-01 :aspect performance ... (13 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and; and :op1 搭乘-01; 搭乘-01; 搭乘-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "亚莉安娜"; 拍到-01 :ARG2 individual-person; 拍到-01; 拍到-01 :ARG0 媒体; 拍到-01 :aspect performance; 搭乘-01 :ARG1 飞机; 飞机; 飞机 :mod 私人 ... (30 more)
  you have, the gold does not: None; None :op1 抵-01; 抵-01; 抵-01 :ARG0 s53a; 抵-01 :ARG1 州; 州; 州 :name name; 抵-01 :temporal 翌日; 翌日 :mod None; None; 抵-01 :ARG1-of? None; 抵-01 :mode? None; 抵-01 :aspect performance; None :op2 拍-02 ... (7 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01; 发表-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "亚莉安娜"; 发表-01 :ARG1 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and; and :op1 愿意-01; 愿意-01 :ARG0 individual-person; 费用 :mod 丧葬; 丧葬 ... (32 more)
  you have, the gold does not: None; None :ARG0 s53a; None :ARG1 声明-01; 声明-01 :ARG0 s53a; 声明-01 :ARG1 愿意-01; 愿意-01 :ARG0 s53a; 支付-01 :ARG0 s53a; 费用 :mod None; None; 费用 :poss 粉丝; 遇难-01 :ARG1 粉丝; 支付-01 :ARG2? None; None :temporal 后; 后 :op1 date-entity ... (5 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01; 宣布-01 :ARG0 公司; 公司; 公司 :mod 唱片; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; 举行-01 :ARG1 and; and; and :op1 演唱会; 演唱会 :place 国家; 国家 ... (21 more)
  you have, the gold does not: None; None :ARG0 唱片; 唱片 :mod None; None; 唱片 :mod? None; None :ARG1 举行-01; 举行-01 :ARG1 演唱会; 演唱会 :mod None; None; None :mod None; None; None :mod None; None; 举行-01 :and? None ... (3 more)
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "亚莉安娜"; 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG0 individual-person; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01; 发生-01 :ARG0 事故 ... (24 more)
  you have, the gold does not: None; None :ARG0 s53a; None :ARG1 重返-01; 重返-01 :ARG0 s53a; 重返-01 :ARG1 地点; 地点; 地点 :mod None; None; None :ARG0-of? None; country :part 地点; 重返-01 :ARG2 city; 重返-01 :purpose 举行-01; 举行-01 :ARG1 演唱会; 演唱会 ... (8 more)
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01; 宣布-01 :ARG1 举行-01; 举行-01; 举行-01 :ARG1 演唱会; 演唱会; 演唱会 :mod 公益; 公益; 举行-01 :temporal date-entity; date-entity; date-entity :month 6; date-entity :day 4; 举行-01 :place sports-facility ... (101 more)
  you have, the gold does not: empty
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: and; and :op1 表达-01; 表达-01; 表达-01 :ARG0 and; and; and :op1 领导人; 领导人; 领导人 :mod 国; 国; 国 :quant 多; 多; and :op2 政府; 政府; 政府 :mod 国 ... (134 more)
  you have, the gold does not: None; None :ARG0 国家; 国家; 国家 :quant None; None; 国家 :mod None; None; 国家 :ARG0-of? None; None :ARG1 慰问-00; 慰问-00; 慰问-00 :ARG0 国家; 慰问-00 :ARG1 事件; 事件; 事件 :ARG1-of? None ... (1 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (author :full-affirmative 临近-01(s2)); (author :full-affirmative 死亡-01(s2)); (author :full-affirmative 伤-01(s2)); (author :full-affirmative 爆炸-01(s2)); (演唱会(s1) :same-entity 演唱会(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (author :full-affirmative 临近-01(s3)); (爆炸-01(s2) :same-event 爆炸-01(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 达-01(s4)); (author :full-affirmative 事发-01(s4)); (author :full-affirmative 离开-01(s4)); (author :full-affirmative 聚集-01(s4)) ... (896 more)
  you have, the gold does not: (document-creation-time :before 致使-01(s2)); (致使-01(s2) :overlap 发生-01(s2)); (举行-01(s1) :before 临近-00(s2)); (致使-01(s2) :after 举行-01(s1)); (author :full-affirmative 致使-01(s2)); (document-creation-time :before 发生-01(s3)); (发生-01(s3) :after 致使-01(s2)); (author :full-affirmative 发生-01(s3)); (document-creation-time :before 认定-02(s5)); (认定-02(s5) :after 发生-01(s3)); (document-creation-time :before individual-person(s10)); (individual-person(s10) :after 认定-02(s5)); (author :full-negative individual-person(s10)); (author :full-affirmative city(s12)); (individual-person(s11) :same-entity 出生-01(s12)); (author :full-negative 知道-01(s13)); (出生-01(s12) :same-entity individual-person(s14)); (individual-person(s16) :same-entity 父母(s17)); (author :neutral-affirmative 可能-01(s20)); (author :neutral-affirmative 怀疑-01(s25)); (name(s21) :same-entity individual-person(s25)); (author :neutral-affirmative 暗示-01(s28)); (author :full-negative 泄露-01(s31)); (s30b :same-entity 美方(s31)); (individual-person(s40) :same-entity individual-person(s44)); (individual-person(s41) :same-entity individual-person(s44)); (individual-person(s10) :same-entity individual-person(s53)); (individual-person(s53) :same-entity 返回-01(s54))

### Differences between run 2 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 歌手; 歌手 :place country; identity-91 :aspect state
  you have, the gold does not: individual-person :mod 歌手; 歌手 :mod country
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: 爆炸-01 :temporal 临近-01; date-entity :time h22m33; h22m33; 时间 :mod 当地; 当地; and :cause 爆炸-01
  you have, the gold does not: and :op1 临近-01; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 and; and; have-reason-91 :ARG2 爆炸-01; date-entity :time None; None; 时间 :mod None; None
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 区域 :mod 体育场; 爆炸-01 :temporal 临近-01; 临近-01 :ARG0 show; show; show :name name; name :op1 "“"; name :op2 "危险"; name :op3 "女人"; name :op4 "”"; name :op5 "巡回"; name :op6 "演唱会"; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person ... (4 more)
  you have, the gold does not: and; and :op1 临近-01; 临近-01 :ARG0 演唱会; 演唱会; 演唱会 :mod 巡回; 巡回; 演唱会 :mod event; event; event :name name; name :op1 "危险"; name :op2 "女人"; 演唱会 :possessor individual-person; and :op2 爆炸-01; 体育场 :part 区域 ... (4 more)
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: and :op1 达-01; 达-01; 达-01 :ARG0 观众; 观众 :place 现场; 现场; 达-01 :ARG1 人; 人; 人 :quant 21000; 达-01 :degree intensifier; 达-01 :aspect state; 人士 :quant 大批; 大批; 离开-01 :temporal 事发-01; 事发-01 :ARG0 implicit-argument ... (4 more)
  you have, the gold does not: and :op1 观众; 观众 :mod None; None; 观众 :quant 21000; 观众 :unit None; None; 人士 :quant None; None; 离开-01 :temporal 时; 时; 时 :op1 事发-01; 聚集-01 :place 大堂; 购买-01 :ARG0 人士; 购买-01 :aspect process ... (1 more)
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 警察 :place local-region; 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 恐怖; 攻击-01 :manner 自杀-01; 自杀-01; 自杀-01 :aspect performance
  you have, the gold does not: 警察 :mod local-region; 宣布-01 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod None; None; 袭击-01 :aspect performance; 攻击-01 :mod None; None
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: 袭击-01 :mod 恐怖; 恐怖; and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91; have-degree-91 :ARG2 惨重-01; 惨重-01 ... (19 more)
  you have, the gold does not: thing :refer-person 3rd; 袭击-01 :mod None; None; None :ARG1 袭击-01; None; None :ARG2 None; None; None :ARG1 None; None; None :ARG3 None; None; 袭击-01 :range None; None; None :op1 incident ... (13 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 声称-01 :ARG1 and; and :op1 身亡-01; 身亡-01 :reason 爆炸-01
  you have, the gold does not: and :op1 声称-01; 声称-01 :ARG1 身亡-01; 身亡-01 :temporal 中; 中; 中 :op1 爆炸-01; 爆炸-01 :aspect performance; 人 :mod None; None
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 派遣-01 :ARG0 organization; organization; organization :name name; name; name :op1 "西北"; name :op2 "救护车"; name :op3 "服务"; 派遣-01 :ARG1 救护车; 救护车; 救护车 :unit 辆; 辆; 救护车 :quant 60; 赶往-01 :ARG0 s9x4; s9x4 ... (22 more)
  you have, the gold does not: 派遣-01 :ARG0 服务; 服务; 服务 :mod None; None; 服务 :mod None; None; 派遣-01 :ARG1 s9x救护车; s9x救护车; s9x救护车 :quant 60; s9x救护车 :unit None; None; 赶往-01 :ARG0 s9x救护车; 护送-01 :ARG0 服务; 护送-01 :goal 医院 ... (13 more)
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 歌手; 受伤-01 :place 事件
  you have, the gold does not: individual-person :mod 歌手; 受伤-01 :temporal 中; 中; 中 :op1 事件; 受伤-01 :mod None; None
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 移民; 移民 :mod 裔; 裔; 裔 :mod world-region; identity-91 :mod 籍; 籍; 籍 :mod country; identity-91 :aspect state; 引起-01 :ARG0 individual-person; 部门 :mod 情报; 情报; 引起-01 :mod 已 ... (1 more)
  you have, the gold does not: and; and :op1 认定-02; individual-person :mod 移民; 移民 :mod country; 移民 :mod world-region; and :op2 引起-01; 引起-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 部门 :mod None; None; 注意-01 :ARG1 person; 引起-01 :mod None ... (1 more)
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 出生-01 :place 家庭; 家庭 :quant 1; 家庭 :unit 个; 个; 家庭 :place 南部; 长大-01 :place city-district; city-district; city-district :name name; name :op1 "华里区"; 住-01 :ARG1 city-district; city-district; city-district :name name; 住-01 :aspect activity; and :op4 and ... (23 more)
  you have, the gold does not: 出生-01 :place 南部; 出生-01 :ARG1 家庭; 长大-01 :place 区; 区; 区 :mod None; None; 住-01 :ARG1 individual-person; 住-01 :aspect state; and :op4 礼拜-00; individual-person; individual-person :name name; 弟兄 :possessor person; 礼拜-00 :place 清真寺; 清真寺 ... (9 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: 礼拜-00 :place 寺; 礼拜-00 :aspect habitual; 说法 :mod 这; 这; 说法 :quant 1; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person; identity-91 :aspect state; 知道-01 :quote 表示-01; 见-01 :mod 都; 都; 见-01 :quote 表示-01; 表示-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 implicit-predicate; implicit-predicate; 者 :possessor 寺; 说法 :mod None; None; None :refer-number singular; 知道-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown; 见-01 :mod None; None; and :aspect performance
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: consecutive; consecutive :op1 加入-01; consecutive :op2 变成-01; 变成-01 :ARG0 individual-person; 分子 :mod 激进; 激进; 激进 :aspect state; 变成-01 :temporal 来; 来; 来 :op1 近年; 近年
  you have, the gold does not: and; and :op1 加入-01; and :op2 变成-01; 变成-01 :ARG1 individual-person; 分子 :mod None; None; 变成-01 :temporal 近年来; 近年来
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :mod 曾; 曾; 布告-00 :topic and; 反-01 :ARG1 恐; 恐; 尊严 :mod 生命; 生命; consecutive :op2 震惊-01; 抱怨-01 :aspect performance; 震惊-01 :ARG1 人; 人; 负责-01 :ARG0 人 ... (4 more)
  you have, the gold does not: and :op1 布告-00; 布告-00 :ARG1 and; and; 反-01 :ARG1 None; None; 尊严 :mod None; None; and :op2 震惊-01; 震惊-01 :ARG1 负责人; 负责人; and :op3 继续-01; individual-person; individual-person :name name; name ... (3 more)
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: 就读-01 :ARG1 school; school; school :name name; name; name :op1 "索尔福德"; name :op2 "大学"; 管理 :mod 工商; 工商; 学习-01 :temporal date-entity; 开除-01 :ARG0 school
  you have, the gold does not: 就读-01 :ARG1 大学; 大学; 大学 :name? None; 就读-01 :aspect performance; 管理 :mod None; None; 学习-01 :aspect activity; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  the gold has, you do not: 回到-01 :ARG1 country; country; country :name name
  you have, the gold does not: 回到-01 :ARG1 国家; 国家; 国家 :name name; 国家 :mod? None
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 成为-01 :ARG0 住处; 住处 :place city-district; city-district; city-district :name name; 成为-01 :ARG1 重点; 调查-01 :topic 重点; 调查-01; 调查-01 :ARG0 警察; 调查-01 :aspect activity; and :op2 consecutive; consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察 ... (9 more)
  you have, the gold does not: 成为-01 :ARG1 住处; 住处 :place city; city; city :name name; 成为-01 :ARG2 重点; 重点 :mod None; None; None :ARG1 警察; and :op2 利用-01; 利用-01; 利用-01 :ARG0 警察; 警察 :mod None; None; 利用-01 :ARG1 s18x遥控 ... (11 more)
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; identity-91 :aspect state; and :op2 关联-01; 关联-01; 关联-01 :ARG1 袭击案; 袭击案; 关联-01 :aspect state
  you have, the gold does not: individual-person :mod None; None; None :possessor individual-person; individual-person :age 23; and :op2 存在-01; 存在-01; 存在-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 存在-01 :ARG1 关联; 关联; 关联 :mod? None; 存在-01 :aspect state
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: and; and :op1 展开-01; 展开-01; 展开-01 :ARG0 警方; 警方; 展开-01 :ARG1 行动-01; 行动-01; 行动-01 :ARG0 警方; 行动-01 :aspect activity; 展开-01 :place 地点; 地点; 地点 :mod 另外; 另外; 地点 :quant 2 ... (45 more)
  you have, the gold does not: empty
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 报-01; 报-01 :ARG0 人员; 人员; 人员 :unit 位; 位; 人员 :quant 1; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place 社区; 社区; 社区 :mod 穆斯林; 穆斯林; 报-01 :ARG1 称-02 ... (42 more)
  you have, the gold does not: empty
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 试图-01; 试图-01 :ARG0 机关; 机关; 机关 :mod 情报; 试图-01 :ARG1 确定-01; 确定-01; 确定-01 :ARG0 机关; 确定-01 :ARG1 umr-choice; umr-choice; umr-choice :op1 行事-01; 行事-01; 行事-01 :ARG0 者; 者; 袭击-01 :ARG0 者 ... (38 more)
  you have, the gold does not: 声称-01 :ARG0 情报; 声称-01 :ARG1 回过-01; 回过-01; 回过-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "他"; 回过-01 :ARG1 叙利亚; 叙利亚; 回过-01 :mod None; None; 回过-01 :mod None; None; 回过-01 :aspect performance ... (1 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: 告诉-01; 告诉-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "热拉德"; name :op2 "·"; name :op3 "科隆博"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name ... (42 more)
  you have, the gold does not: empty
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: 逮捕-01 :ARG0 当局; 当局; 当局 :place country; country; country :name name; name :op1 "叙利亚"; have-rel-role-91 :ARG3 父亲; have-rel-role-91; have-rel-role-91 :ARG2 者; 者; 袭击-01 :ARG0 者; 袭击-01 :aspect performance; 逮捕-01 :ARG0 当局; have-rel-role-91 :ARG3 弟弟 ... (2 more)
  you have, the gold does not: 逮捕-01 :ARG0 叙利亚; 叙利亚; 叙利亚 :mod None; None; 父亲 :possessor individual-person; individual-person; individual-person :name name; name :op1 "袭击者"; 父亲 :mod None; None; 袭击-01 :ARG0 None; 弟弟 :possessor individual-person
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and :op1 策划-01; 袭击-01 :aspect performance; 策划-01 :place country; country; country :name name; name :op1 "叙利亚"; 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 爆炸-01 ... (6 more)
  you have, the gold does not: and :op1 怀疑-01; 怀疑-01 :ARG0 弟弟; 怀疑-01 :ARG1 策划-01; 袭击-01 :place 叙利亚; 叙利亚; 接触-01 :aspect activity; 熟知-01 :ARG1 计划; 计划; 计划 :mod None; None; None :name? None; 计划 :topic arena; arena; arena :name name
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 显示-01; 显示-01 :ARG0 图片; 图片; 发表-01 :ARG1 图片; 发表-01; 发表-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "纽约时报"; name :op3 "》"; 发表-01 :aspect performance; 图片 :mod 残片 ... (41 more)
  you have, the gold does not: empty
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 者; 受害-01 :ARG1 者; 受害-01 :aspect performance; 者 :quant 大多数; 大多数; have-location-91 :ARG1 周围; 周围; 周围 :op1 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance ... (3 more)
  you have, the gold does not: 就-01; 就-01 :ARG1 受害者; 受害者; 受害者 :quant None; None; 受害-01 :ARG1 受害者; 受害者 :temporal 事发-01; 就-01 :location? None; 就-01 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: and :op1 掀翻-00; 掀翻-00; 掀翻-00 :ARG0 冲击力; 冲击力; 冲击力 :mod 爆炸; 爆炸; 掀翻-00 :ARG1 身躯; 身躯; 身躯 :part 者; 者; 袭击-01 :ARG0 者; 袭击-01; 袭击-01 :aspect performance; 掀翻-00 :aspect performance ... (29 more)
  you have, the gold does not: and :op1 掀翻-01; 掀翻-01; 掀翻-01 :ARG0 爆炸-01; 掀翻-01 :ARG1 individual-person; individual-person; individual-person :name name; name; name :op1 "袭击者"; and :op2 穿透-01; 穿透-01; 穿透-01 :ARG0 individual-person; 穿透-01 :ARG1 大门; 进入-01 :ARG0 大门; and :op3 暗示-01 ... (11 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 发现-01; 发现-01 :ARG1 装置; 装置; 装置 :mod 小型; 小型; 疑似-01 :ARG0 装置; 疑似-01; 疑似-01 :ARG1 引爆器; 引爆器; 引爆器 :mod 手动; 手动; 疑似-01 :aspect state; 发现-01 :aspect performance
  you have, the gold does not: empty
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "安珀"; name :op2 "·"; name :op3 "路德"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 大臣; 大臣; 大臣 :mod 内政; 内政 ... (113 more)
  you have, the gold does not: empty
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 要求-02 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 要求-02 :ARG1 方; 方; 方 :mod country; country; country :name name; name :op1 "美"; 要求-02 :ARG2 继续-01; 继续-01 :ARG0 方; 泄露-01 :ARG0 方; 泄露-01 :aspect process ... (1 more)
  you have, the gold does not: 要求-02 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "安珀"; name :op2 "·"; name :op3 "路德"; 要求-02 :ARG1 继续-01; 继续-01 :ARG0 美方; 美方; 泄露-01 :ARG0 美方; 泄露-01 :aspect activity; 继续-01 :aspect state
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: and; and :op1 认为-02; 认为-02; 认为-02 :ARG1 行为; 行为; 行为 :mod 背叛-01; 背叛-01; 背叛-01 :ARG0 官员; 官员; 官员 :mod 我行我素; 我行我素; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构 ... (48 more)
  you have, the gold does not: empty
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 报道-01 :ARG0 company; company; company :name name; name; name :op1 "BBC"; 称-02 :ARG1 and; and; and :op1 表示-01; 表示-01 :ARG0 and; and; and :op1 政府; 政府 :place country ... (105 more)
  you have, the gold does not: 报道-01 :ARG0 BBC; BBC; 报道-01 :ARG1 表示-01; 表示-01 :ARG0 政府; 政府 :mod None; None; 愤怒-01 :ARG0 政府; 报纸 :mod None; None; 照片 :topic 现场; 现场 :topic 爆炸案
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 发现-01; 发现-01 :ARG0 警方; 警方; 发现-01 :ARG1 物品; 物品; 可疑-01 :ARG0 物品; 可疑-01; 可疑-01 :aspect state; 物品 :place park; park; park :name name; name ... (21 more)
  you have, the gold does not: empty
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 确认-02; 确认-02 :ARG1 物品; 确认-02 :ARG2 衣物; 遗留-01 :ARG2 现场; 遗留-01 :aspect performance; 确认-02 :temporal 后来; 确认-02 :aspect performance
  you have, the gold does not: 确认-01; 确认-01 :ARG1 物品; identity-91 :ARG1 物品; identity-91; identity-91 :ARG2 衣物; 遗留-01 :location 现场; 确认-01 :temporal 后来; 确认-01 :aspect performance
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 居民 :place city; city; city :name name; name :op1 "曼彻斯特"; 公司 :mod 出租车; 出租车; 交通 :mod 免费; 免费; 住宿 :mod 免费; 滞留-01 :ARG1 演唱会; 滞留-01 :aspect state; 提供-01 :medium cultural-artifact; cultural-artifact; cultural-artifact :name name ... (1 more)
  you have, the gold does not: and :op1 提供-01; 居民 :mod None; None; 公司 :mod None; None; and; 交通 :mod None; None; 住宿 :mod None; 滞留-01 :location 演唱会; 提供-01 :instrument Twitter; Twitter; Twitter :name name
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 走散-00; 走散-00 :ARG0 and; 父母 :quant 许多; 许多; 孩子 :quant 许多; 走散-00 :place 演唱会; 走散-00 :temporal 后; 走散-00 :aspect performance
  you have, the gold does not: 走散-01; 走散-01 :ARG0 and; 走散-01 :location 演唱会; 走散-01 :temporal 后; 走散-01 :mod None; None; 走散-01 :aspect performance
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: and :op1 提供-02; 提供-02; 提供-02 :ARG0 酒店; 酒店 :place 附近; 附近; 酒店 :quant 1; 酒店 :unit 家; 家; 提供-02 :ARG2 儿童; 走失-00 :ARG0 儿童; 走失-00; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01; 庇护-01 :aspect performance ... (8 more)
  you have, the gold does not: and :op1 提供-01; 提供-01; 提供-01 :ARG0 酒店; 酒店 :mod None; None; 酒店 :mod None; None; 提供-01 :ARG1 庇护-01; 走失-01 :ARG0 儿童; 走失-01; 提供-01 :ARG2 儿童; 提供-01 :aspect performance; 带到-01 :goal 酒店; 酒店 ... (4 more)
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; station; station :name name; name; name :op1 "维多利亚站"; station :place city; city; city :name name; name; name :op1 "曼彻斯特" ... (15 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod None; None; 服务 :location 竞技场; 竞技场 :mod? None; 地处 :part 服务; 地处; 暂停-01 :mod None; None; 暂停-01 :aspect performance; and :op2 疏散-01 ... (3 more)
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01; 称-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "特雷莎"; name :op2 "·"; name :op3 "梅"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 首相; 首相 ... (27 more)
  you have, the gold does not: empty
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01 :ARG1 事件; 称-01 :ARG2 行为; 行为 :mod 邪恶; 邪恶; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 居民 :mod 当地; 当地; 企业 :mod 当地; 帮助-01 :ARG0 and; 帮助-01 :ARG1 者 ... (6 more)
  you have, the gold does not: and :op1 称-01; 称-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 行为; 行为 :mod None; None; 称-01 :aspect performance; and :op2 致敬-01; and; 居民 :mod None; None; 帮助-01 :ARG0 居民; 帮助-01 :ARG1 受害者 ... (2 more)
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 仪式 :mod 守夜; 守夜; 举行-01 :place park; park; park :name name; name :op2 "广场"; 举行-01 :temporal 第二天; 第二天; 第二天 :temporal 晚上; 举行-01 :quote 宣布-01
  you have, the gold does not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 举行-01 :ARG0 individual-person; 仪式 :mod None; None; 举行-01 :place 广场; 广场; 广场 :name name; 举行-01 :temporal 晚上; 晚上 :mod None; None
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 党派 :mod 各大; 各大; 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选; 竞选 :temporal date-entity; 竞选 :place country; country; country :name name; name; name :op1 "英国"; 竞选 :mod 大选 ... (3 more)
  you have, the gold does not: 党派 :mod None; None; 暂停-01 :ARG1 活动; 活动 :mod None; None; 活动 :topic 大选; 大选 :mod None; None; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG3 女王; 女王; 表达-01 :ARG1 同情-01; 同情-01; 同情-01 :ARG0 individual-person; 同情-01 :manner 深切; 深切; 深切 :degree intensifier; 同情-01 :aspect state; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人 :refer-number plural ... (10 more)
  you have, the gold does not: individual-person :mod None; None; 表达-01 :ARG1 同情; 同情; 表达-01 :ARG2 人; 人 :ARG2-of? None
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: and; and :op1 发表-01; 发表-01; 发表-01 :ARG0 作家; 作家; 作家 :mod 专栏; 专栏; 专栏 :topic 政治; 政治; 发表-01 :ARG1 推特; 推特; 发表-01 :temporal 后; 后; 后 :op1 事发-01 ... (76 more)
  you have, the gold does not: empty
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: and; and :op1 举办-01; 举办-01; 举办-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "欧洲"; name :op2 "足球"; name :op3 "协会"; 举办-01 :ARG1 仪式; 仪式; 仪式 :manner 默哀-01; 默哀-01 ... (124 more)
  you have, the gold does not: empty
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: and; and :op1 声明-01; 声明-01; 声明-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "曼联"; 声明-01 :ARG1 have-condition-91; have-condition-91; have-condition-91 :ARG1 举办-01; 举办-01; 举办-01 :ARG0 sports-organization; 举办-01 :ARG1 仪式 ... (94 more)
  you have, the gold does not: empty
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: and; and :op1 献给-01; 献给-01; 献给-01 :ARG0 球会; 球会; 献给-01 :ARG1 奖杯; 奖杯; 献给-01 :ARG2 city; city; city :name name; name; name :op1 "曼彻斯特市"; 献给-01 :temporal 后; 后 ... (76 more)
  you have, the gold does not: empty
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; 震惊-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 sports-organization; sports-organization; sports-organization :name name; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部队" ... (109 more)
  you have, the gold does not: and :op1 震惊-01; 震惊-01 :ARG0 听闻-01; 听闻-01 :ARG1 爆炸案; and :op2 参与-01; 参与-01 :ARG0 妻儿; 妻儿 :possessor individual-person; name :op1 "佩普"; name :op2 "·"; name :op3 "瓜迪奥拉"; 演唱会 :mod None; None; 演唱会 :possessor individual-person; individual-person; individual-person :name name ... (5 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and; and :op1 取消-01; 取消-01; 取消-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; name; name :op1 "切尔西"; name :op2 "足球"; name :op3 "俱乐部"; 拿下-01 :ARG0 sports-organization; 拿下-01; 拿下-01 :ARG1 冠军; 冠军 ... (74 more)
  you have, the gold does not: empty
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: 取消-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍; 队伍 :mod 决赛; 决赛; 队伍 :mod 另; 另; 队伍 :quant 1; 取消-01 :ARG1 活动; 活动 ... (22 more)
  you have, the gold does not: 取消-01 :ARG0 team; team; team :name name; 取消-01 :ARG1 直播; 直播; 直播 :mod None; None; 直播 :location 球场; 球场; 球场 :name name; 直播 :mod None; None; None :possessor team; 取消-01 :mod None ... (2 more)
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01; 成为-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; name :op2 "球场"; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 场地; 场地; 场地 :mod 决赛; 决赛; event :place 场地; event; event :name name ... (33 more)
  you have, the gold does not: 封闭-01 :ARG0 事件; 球场 :part 顶棚; 球场; 球场 :name name; 封闭-01 :mod None; None
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :aspect state; 碎-01 :quote 写道-01; and :op2 觉得-01; 觉得-01; 觉得-01 :ARG1 抱歉-01; 抱歉-01 :quote 写道-01; 抱歉-01 :aspect state; 觉得-01 :manner 打从心底; 打从心底; 觉得-01 :aspect state; and :op3 不知-01; 不知-01; 不知-01 :ARG1 说-01; 说-01 :ARG1 umr-unknown ... (21 more)
  you have, the gold does not: 碎-01 :mod None; None; and :op2 抱歉-01; 抱歉-01 :ARG0 individual-person; and :op3 说-01; 说-01 :ARG0 individual-person; 说-01 :polarity -; 写道-01 :temporal 后; 写道-01 :location 推特; 推特; 推特 :mod None; None
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: and; and :op1 确定-01; 确定-01; 确定-01 :ARG1 公司; 公司; 公司 :mod 唱片; 唱片; 确定-01 :ARG2 取消-01; 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次; 场次 :part event ... (51 more)
  you have, the gold does not: empty
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and; and :op1 搭乘-01; 搭乘-01; 搭乘-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "亚莉安娜"; 拍到-01 :ARG2 individual-person; 拍到-01; 拍到-01 :ARG0 媒体; 拍到-01 :aspect performance; 搭乘-01 :ARG1 飞机; 飞机 ... (30 more)
  you have, the gold does not: 拍-01; 拍-01 :ARG1 神情; 神情 :mod None; None; 拍-01 :ARG2 眼睛; 眼睛 :mod None; None; 拍-01 :ARG0 媒体; 拍-01 :temporal 翌日; 翌日 :temporal 下午; 拍-01 :aspect performance
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and; and :op1 愿意-01; 费用 :mod 丧葬; 丧葬; 丧葬 :mod 粉丝; 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01; 遇难-01 :aspect state; 遇难-01 :quote 声明-01 ... (24 more)
  you have, the gold does not: 发表-01 :ARG1 声明; 声明; 愿意-01 :ARG1 声明; 支付-01 :ARG0 individual-person; 费用 :mod None; None; 费用 :topic? None; 支付-01 :beneficiary? None; 发表-01 :temporal 后; 后 :quant None; None
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01; 宣布-01 :ARG0 公司; 公司; 公司 :mod 唱片; 唱片; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; 举行-01; 举行-01 :ARG1 and; and; and :op1 演唱会 ... (24 more)
  you have, the gold does not: empty
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "亚莉安娜"; 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01; 重返-01 :ARG0 individual-person; 重返-01 :ARG1 地; 地; 发生-01 :place 地 ... (38 more)
  you have, the gold does not: empty
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01; 宣布-01 :ARG1 举行-01; 举行-01; 举行-01 :ARG1 演唱会; 演唱会; 演唱会 :mod 公益; 公益; 举行-01 :temporal date-entity; date-entity; date-entity :month 6; date-entity :day 4; 举行-01 :place sports-facility ... (101 more)
  you have, the gold does not: empty
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: and; and :op1 表达-01; 表达-01 :ARG0 and; and; and :op1 领导人; 领导人 :mod 国; 国; 国 :quant 多; 多; and :op2 政府; 政府; 政府 :mod 国; 慰问-01 :aspect performance; and :op2 包括-01 ... (129 more)
  you have, the gold does not: 表达-01 :ARG0 领导人; 领导人 :mod None; None; 领导人 :mod None; None
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (演唱会(s1) :same-entity 演唱会(s2)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (爆炸-01(s2) :same-event 爆炸-01(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 达-01(s4)); (author :full-affirmative 事发-01(s4)); (author :full-affirmative 离开-01(s4)); (author :full-affirmative 聚集-01(s4)); (author :full-affirmative 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)); (宣布-01(s5) :overlap 认定-02(s5)); (认定-02(s5) :before 攻击-01(s5)); (攻击-01(s5) :overlap 自杀-01(s5)); (author :full-affirmative 自杀-01(s5)); (事发-01(s4) :same-event 事件(s5)) ... (838 more)
  you have, the gold does not: (举行-01(s1) :before 爆炸-01(s2)); (爆炸-01(s2) :overlap 爆炸-01(s3)); (author :full-affirmative 爆炸-01(s3)); (author :full-affirmative 袭击-01(s5)); (document-creation-time :before 策动-01(s6)); (策动-01(s6) :before 袭击-01(s6)); (thing(s6) :same-entity identity-91(s6)); (author :full-affirmative 受伤-01(s10)); (警察(s5) :same-entity 警方(s11)); (date-entity(s12) :overlap 出生-01(s12)); (person(s12) :same-entity person(s13)); (document-creation-time :before 变成-01(s14)); (individual-person(s11) :same-entity individual-person(s14)); (individual-person(s14) :same-entity individual-person(s16)); (individual-person(s16) :same-entity individual-person(s18)); (document-creation-time :before and(s19)); (person(s11) :same-entity person(s19)); (document-creation-time :before 声称-01(s22)); (author :neutral-affirmative 回过-01(s22)); (individual-person(s11) :same-entity individual-person(s22)); (document-creation-time :before 逮捕-01(s24)); (author :full-affirmative and(s25)); (者(s11) :same-entity individual-person(s28)); (document-creation-time :before 表示-01(s33)); (document-creation-time :before 宣布-01(s42)); (document-creation-time :before 封闭-01(s52)); (document-creation-time :before 拍-01(s55)); (author :full-affirmative 拍-01(s55)) ... (1 more)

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
