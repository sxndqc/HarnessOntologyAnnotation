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

- READ FIRST: most points are lost to structure, not to labels. In doc 15 run 1 began with a disclaimer, wrote nearly every node bare and truncated sentences 30–33. In doc 16 (59 sentences) run 1 wrote two `# ::snt 31` blocks (the first empty), put `...` in a graph and wrote roles with no child (`:time? )`). In doc 17 (60 sentences) run 2 left sentences 20–59 EMPTY and ended with a long apology, and run 1 wrote sentence 29 as `(also? )` and lost sentence 30. Both scored almost nothing on the second half. Every sentence, including the last one, gets exactly one complete graph with a variable on every node. When a sentence is long or hard, write a SIMPLER graph (the main predicate, its arguments, the clauses joined by and), never a skipped or partial one. Never write a preface or a closing comment about the quality of the output: the answer is the graphs and the document block, nothing else.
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
- A pronoun 他 / 她 for a human → (person :refer-person 3rd :refer-number singular), as in the doc 16 and doc 17 golds (only doc 13 used individual-person). Named humans themselves are always individual-person. Never write a pronoun as a name, and never as a bare (他) or (she) node.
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
- Reported speech: the content of 表示 / 称 / 声称 / 说 / 宣布 / 声明 / 告诉 / 写道 / 道 / 报道 / 指 is :ARG1 of the reporting verb, nested inside it. The gold (docs 15 and 17) puts `:quote <reporting-event variable>` on EVERY event inside the content, for any of these verbs, not only in news claims: e.g. (宣布-01 :ARG1 (举行-01 … :quote s42x)) and (写道-01 :ARG1 (and :op1 (碎-01 … :quote s53x))). Content attributed to a document with no reporting verb (据 照片 显示, 被 认为) → `:quote (sNi / implicit-predicate)` on the root and on its events. Still never put :quote on events under 指出 / 建议 / 强调 / 提醒 / 呼吁 / 要求.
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
- Description + name apposition (occupation, nationality, role): 美国 歌手 亚莉安娜 · 格兰德 → (individual-person :name (…) :ARG1-of (identity-91 :ARG2 (歌手 :place (country "美国")) :aspect state)); 歌手 格兰德 → the same with (歌手). The same holds for 当地 球会 X, 另 一 决赛 队伍 X, X 的 主场 Y / 主 球场 Y → Y :ARG1-of (identity-91 :ARG2 (主场 …)). Never (X :mod 歌手). The country of a description is :place, not :mod.
- Event-reporting clauses: 发生 爆炸 → just (爆炸-01); 发生 is not a node. 爆炸 ， 致使 N 人 死亡 M 人 伤 → (爆炸-01 :cause-of (and :op1 (死亡-01 …) :op2 (伤-01 …))). A backgrounding clause before it, such as 演唱会 临近 尾声 ， … 发生 爆炸, is :temporal on the main event: (爆炸-01 :temporal (临近-01 :ARG0 (演唱会) :ARG1 (尾声))). It is not an and or consecutive op. 事发 时 / 事发 后 → :temporal (事发-01) / (后 :op1 (事发-01)); 时 is not a node.
- 称 X 是 “Y” (calling something Y) → (称-01 :ARG0 speaker :ARG1 X :ARG2 Y), with :quote <称 variable> on Y. There is no identity-91 under 称-01. 称 + a whole clause → 称-02 (:ARG1 the clause).
- Named-entity types seen in doc 17. Football clubs → sports-organization with every token of the name ("曼彻斯特联" "足球" "俱乐部"; 曼联 → "曼联"), never team. Named stadiums ("千禧" "球场", "酋长" "球场") → sports-facility. Districts and estates (华里区, 法尔洛菲德) → city-district, one op. Named gardens and squares ("座堂" "花园", "阿尔伯特" "广场") → park. A named mosque → religious-organization "迪玆伯里" "清真寺". A named university → school "索尔福德" "大学". A named service (西北 救护车 服务) → organization. A named bombing (伦敦 七七 爆炸案) → event. A ministry (法国 内政 部长) → have-org-role-91 :ARG2 (government-organization "法国" "内政" "部") :ARG3 (部长). A named tour or concert → event or show. 推特 / Twitter → cultural-artifact.
- Small frames from doc 17. 多达 N 人 → (达-01 :ARG0 X :ARG1 (人 :quant N) :degree intensifier). A list after 包括 → (包括-01 :ARG0 group :ARG1 (and :op1 … :opN …)), with every member named. 向 X 提供 庇护 → (提供-02 :ARG0 giver :ARG2 X :ARG3 (庇护-01)). 被 认为 → 认为-02 :ARG1 thing :ARG2 judgement. In 发现-01 / 被捕-01 / 逮捕-01, keep both arrests as separate events when 分别 gives two dates.

## Edits so far (most recent last)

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
- applied modify: Doc 17: run 2 abandoned 40 sentences, run 1 wrote placeholders
- applied add: Both runs wrote :mod 歌手 in sentences 1 and 10; the gold used identity-91 throughout doc 17
- applied add: Doc 17 sentences 2–4: runs wrote 致使-01, 发生-01, have-reason-91 and consecutive
- applied add: Doc 17 sentences 40 and 41: both runs put identity-91 under 称-01
- applied modify: Doc 17 gold put :quote under 表示/宣布/声明/写道/告诉 throughout; both runs had none
- applied modify: Docs 16 and 17 gold used person for pronouns; the doc 13 rule contradicted them
- applied add: Doc 17: the runs wrote team, 地区, 国家, plain 大学 and 花园, and :name? for these
- applied add: Doc 17 sentences 4, 24, 32, 38, 59 and 60

The practice material is given to you in 11 parts; this is part 11. The current notes already hold what you wrote from the earlier parts.

## Practice document 18 (zh-t0007)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年 2 月 5 日 在 日本 发布 。
2	此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。
3	江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。
4	他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。
5	可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。
6	他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事件 等 。
7	柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。
8	金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。
9	但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。
10	他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。
11	之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。
12	经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。
13	但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。
14	在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。
15	轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。
16	在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。
17	而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。
18	之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。
19	柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。
20	柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。
21	金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的 死者 是 另 一个 掌权者 双叶 要 。
22	透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。
23	柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。
24	在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。
25	柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。
26	浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。
27	金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。
28	可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。
29	金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。
30	他们 亦 发现 了 土田 文子 。
31	金田一 最后 揭露 真凶 为 日冲 龙平 。
32	日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。
33	鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。
34	此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。
35	在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。
36	他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。
37	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。
38	他们 还 在 地下 矿坑 发现 大量 炸弹 。
39	二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
40	柯南 之后 亦 击败 浅见 京太郎 。
41	在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。
42	他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。
43	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。
44	他们 还 遇到 鸟羽 美悠 。
45	二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
46	但 日冲 龙平 却 带走 了 日冲 龙一 。
47	金田一 最终 成功 击败 日冲 龙平 。
48	二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿 抢 到手 ， 并 把 岛屿 名称 更 改为 夕闇岛 。
49	而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。
50	此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。
51	大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。
52	在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。
53	「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。
54	「 移动 」 指令 能 让玩家 移动 至 不同 地点 。
55	「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。
56	「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。
57	而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。
58	此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 的 关键词 。
59	除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。
60	俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。
61	3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。
62	笔记 调查 即 检查 物品 并 填写 答案 。
63	当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。
64	「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。
65	在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。
66	在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。
67	当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。
68	若 生命 条 下跌 至 零 ， 游戏 将会 结束 。
69	此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。
70	足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。
71	滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。
72	定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。
73	锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。
74	于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒险 解谜 任天堂 DS 游戏 ， 并且 表示 此 游戏 将会于 2009 年 2 月 5 日 发布 ， 其 价格 为 5040 円 （ 含税 ） 。
75	此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。
76	此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。
77	此 游戏 的 销量 不错 。
78	在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
79	在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。
80	在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
81	截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。
82	截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。

### The annotator's annotation, run 1

I've looked up the predicates and checked the guidelines. The graphs below are my best annotation under the specification and your notes. Some nested structures (the title, the reported-speech clauses, and the 有/是 constructions) are approximations and may need review.

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1g / game
            :name (s1n / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》"))
        :ARG2 (s1y / 游戏
            :quant 1
            :unit (s1k / 款)
            :medium (s1pr / product :name (s1prn / name :op1 "任天堂" :op2 "DS"))
            :ARG1-of (s1d / 开发-01
                :ARG0 (s1c / company :name (s1cn / name :op1 "南梦宫" :op2 "万代" :op3 "游戏"))
                :aspect performance)))
        :aspect state)
    :op2 (s1f / 发布-01
        :ARG1 s1y
        :temporal (s1dt / date-entity :year 2009 :month 2 :day 5)
        :place (s1j / country :name (s1jn / name :op1 "日本"))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 作为-02
    :ARG0 (s2and / and
        :op1 (s2k / individual-person :name (s2kn / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2j / individual-person :name (s2jn / name :op1 "金田一一")))
    :ARG1 (s2zr / 主角)
    :ARG2 (s2c / 章节
        :mod (每个)
        :part-of (s2g / 游戏))
    :manner (交替)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3l / 来到-01
    :ARG0 (s3g / 人
        :ARG2-of (s3inc / include-91
            :ARG1 (s3and / and
                :op1 (s3k / individual-person :name (s3kn / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3r / individual-person :name (s3rn / name :op1 "毛利" :op2 "兰"))
                :op3 (s3x / individual-person :name (s3xn / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3b / individual-person :name (s3bn / name :op1 "阿笠") :mod (博士))
                :op5 (s3e / 等))))
    :ARG1 (s3d / island :name (s3dn / name :op1 "夕闇岛") :mod (旅游))
    :purpose (s3t / 调查-01
        :ARG0 s3g
        :ARG1 (s3q / 现象
            :mod (不可)
            :mod (思义)
            :mod (s3m / thing :name (s3mn / name :op1 "神隐")))
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4y / 遇上-01
        :ARG0 (s4t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s4m / individual-person :name (s4mn / name :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4j / 决定-01
        :ARG0 s4t
        :ARG1 (s4x / 协助-02
            :ARG0 s4t
            :ARG1 s4m
            :ARG2 (s4z / 寻找-01
                :ARG0 s4m
                :ARG1 (s4and / and
                    :op1 (s4kn / individual-person :name (s4knn / name :op1 "金田一一") :ARG1-of (s4w / 神隐-00))
                    :op2 (s4jp / individual-person :name (s4jpn / name :op1 "剑持勇") :ARG1-of (identity-91 :ARG2 (s4xj / 刑事))))
                :aspect activity)
            :aspect state))
        :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 寻找-01
        :ARG1 (s5j / individual-person :name (s5jn / name :op1 "金田一"))
        :aspect activity)
    :ARG2 (s5k / 杀-01
        :ARG1 (s5m / individual-person
            :name (s5mn / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (have-rel-role-91 :ARG2 s5j :ARG3 (同学 :mod (中学))))
        :temporal (s5q / 期间 :op1 s5x)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6h / 发现-01
        :ARG0 (s6t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s6e / 事件 :quant (很多) :ARG0-of (s6o / 奇怪-01))
        :temporal (s6d / 调查-01 :ARG0 s6t :aspect activity)
        :aspect performance)
    :op2 (s6p / 包括-01
        :ARG0 s6e
        :ARG1 (s6and / and
            :op1 (s6i / island :name (s6in / name :op1 "另" :op2 "一个" :op3 "夕闇岛") :ARG1-of (s6dd / 描述-01 :ARG0 (s6jt / individual-person :name (s6jtn / name :op1 "金田一"))))
            :op2 (s6x / 惨剧 :temporal (前 :op1 (s6y / temporal-quantity :quant 25 :unit (年))))
            :op3 (s6zz / 事件 :mod (s6zk / 自杀-01 :ARG1 (s6h2 / individual-person :name (s6hn / name :op1 "一之濑" :op2 "惠一"))))
            :op4 (s6e2 / 等))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 找出-01
        :ARG0 (s7k / individual-person :name (s7kn / name :op1 "柯南"))
        :ARG1 (s7l / individual-person :name (s7ln / name :op1 "滨田" :op2 "凉子") :ARG1-of (identity-91 :ARG2 (s7zh / 真凶)))
        :temporal (s7z / 之后)
        :mod (成功)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7sh / 身份 :possessor s7l :mod (真实))
        :ARG2 (s7h / individual-person :name (s7hn / name :op1 "一之濑" :op2 "惠子") :ARG1-of (have-rel-role-91 :ARG2 (s7y / individual-person :name (s7yn / name :op1 "一之濑" :op2 "惠一")) :ARG3 (女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(have-reason-91
    :ARG1 (s8l / 来到-01
        :ARG0 (s8j / individual-person :name (s8jn / name :op1 "金田一"))
        :ARG1 (s8d / island :name (s8dn / name :op1 "夕闇岛"))
        :mod (则)
        :aspect performance)
    :ARG2 (s8y / 邀请-01
        :ARG0 (s8m / individual-person :name (s8mn / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8j
        :aspect performance))

# ::snt 9
# sentence level graph:
(but-91
    :ARG2 (s9f / 发现-01
        :ARG0 (s9a / and
            :op1 (s9j / individual-person :name (s9jn / name :op1 "金田一") :ARG1-of (神隐-00))
            :op2 (s9k / individual-person :name (s9kn / name :op1 "剑持")))
        :ARG1 (have-location-91
            :ARG1 s9a
            :ARG2 (s9is / 岛屿
                :mod (看似)
                :part-of (s9x / island :name (s9xn / name :op1 "夕闇岛") :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))
                :ARG1-of (identity-91 :ARG2 (s9i / island :name (s9in / name :op1 "另" :op2 "一个" :op3 "夕闇岛")))))
        :mod (却)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10u / 使用-01
    :ARG0 (s10t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s10b / 徽章
        :mod (侦探)
        :mod (通信)
        :ARG1-of (s10j / 捡-01 :ARG0 s10t :direction (回来) :aspect performance))
    :purpose (s10c / 通信-01
        :ARG0 (and :op1 s10t :op2 (s10k / individual-person :name (s10kn / name :op1 "柯南")))
        :aspect process)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11k / 杀-01
        :ARG1 (s11m / 男子 :quant 1 :unit (名))
        :place (图书馆)
        :temporal (s11z / 之后)
        :aspect performance)
    :op2 (s11s / 声称-01
        :ARG0 (s11p / 人 :mod (都) :place (上 :op1 (岛)))
        :ARG1 (s11i / identity-91
            :ARG1 s11m
            :ARG2 (s11j / individual-person :name (s11jn / name :op1 "一之濑" :op2 "惠一") :ARG1-of (identity-91 :ARG2 (s11zz / 者 :ARG0-of (s11zd / 掌权-01 :place (上 :op1 (岛))))) ))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12j / individual-person :name (s12jn / name :op1 "金田一"))
    :ARG1 (s12i / identity-91
        :ARG1 (s12z / 真凶 :ARG0-of (s12c / 声称-01 :ARG1 s12i :aspect performance))
        :ARG2 (s12m / individual-person :name (s12mn / name :op1 "鸟羽" :op2 "美鹤") :ARG1-of (have-rel-role-91 :ARG2 (s12v / individual-person :name (s12vn / name :op1 "鸟羽" :op2 "美佐")) :ARG3 (母亲))))
    :manner (s12d / 调查-01 :ARG0 s12j :aspect performance)
    :mod (终于)
    :aspect performance)

# ::snt 13
# sentence level graph:
(but-91
    :ARG2 (s13b / 带走-01
        :ARG0 (s13r / individual-person :name (s13rn / name :op1 "日冲龙平") :ARG1-of (identity-91 :ARG2 (s13x / 领袖 :mod (矿工))))
        :ARG1 (s13m / individual-person :name (s13mn / name :op1 "美鹤"))
        :temporal (s13z / 之后)
        :mod (随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 袭击-01
    :ARG1 (s14i / island :name (s14in / name :op1 "夕闇岛") :ARG1-of (所在-01 :ARG0 (s14k / individual-person :name (s14kn / name :op1 "柯南"))))
    :instrument (s14b / 炸弹)
    :temporal (同时 :op1 (s14j / 解破-00 :ARG0 (s14jj / individual-person :name (s14jjn / name :op1 "金田一")) :ARG1 (s14c / 案件)))
    :mod (接连)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 炸毁-01
    :ARG1 (s15and / and
        :op1 (s15l / 轮船)
        :op2 (s15r / 餐厅 :place (海上))
        :op3 (s15g / 馆 :topic (数据) :mod (乡土)))
    :mod (均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 发现-01
    :ARG0 (s16k / individual-person :name (s16kn / name :op1 "柯南"))
    :ARG1 (s16m / 矿坑 :ARG1-of (s16o / 废弃-01))
    :place (下 :op1 (s16g / 馆 :topic (资料) :mod (乡土) :ARG1-of (s16z / 炸毁-01)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17s / 神隐-00
    :ARG1 (s17t / 团 :part (侦探) :mod (少年))
    :temporal (s17c / 调查-01
        :ARG0 s17t
        :ARG1 (s17m / 矿坑 :ARG1-of (s17o / 废弃-01))
        :aspect activity)
    :mod (亦)
    :mod (当晚)
    :aspect performance)

# ::snt 18
# sentence level graph:
(and
    :op1 (s18f / 发现-01
        :ARG0 (s18k / individual-person :name (s18kn / name :op1 "柯南"))
        :ARG1 (and
            :op1 (s18c1 / 尸体 :possessor (s18j / individual-person :name (s18jn / name :op1 "箍山" :op2 "彻") :ARG1-of (identity-91 :ARG2 (s18r / 记者 :ARG0-of (s18d / 调查-01 :ARG1 (s18x / 惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))))))
            :op2 (s18c2 / 尸体 :possessor (s18y / individual-person :name (s18yn / name :op1 "宫濑") :ARG1-of (have-rel-role-91 :ARG2 s18j :ARG3 (导师)))))
        :temporal (之后)
        :mod (接连)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (附近 :op1 (and :op1 s18c1 :op2 s18c2))
        :ARG2 (s18b / 炸弹)
        :mod (均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19f / 发现-01
    :ARG0 (s19k / individual-person :name (s19kn / name :op1 "柯南"))
    :ARG1 (s19h / have-91
        :possessor (s19e / 事件 :mod (袭击-01 :instrument (炸弹)))
        :possessum (s19c / 犯人
            :quant 2
            :unit (个)
            :ARG1-of (identity-91 :ARG2 (and :op1 (s19z / 真凶) :op2 (s19p / 者 :ARG0-of (s19pp / 抄袭-01 :aspect performance)))))
        )
    :mod (更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(but-91
    :ARG1 (s20f / 找出-01
        :ARG0 (s20k / individual-person :name (s20kn / name :op1 "柯南"))
        :ARG1 (s20c / individual-person :name (s20cn / name :op1 "仓本" :op2 "高史")
            :ARG1-of (identity-91 :ARG2 (s20p / 者 :ARG0-of (s20pp / 抄袭-01 :aspect performance)))
            :ARG1-of (have-rel-role-91 :ARG2 (s20m / individual-person :name (s20mn / name :op1 "木本" :op2 "阳司") :ARG1-of (identity-91 :ARG2 (s20zz / 者 :ARG0-of (s20zd / 掌权-01 :place (上 :op1 (岛屿))))) ) :ARG3 (秘书)))
        :temporal (之后)
        :aspect performance)
    :ARG2 (s20g / 掳走-01
        :ARG0 (s20q / 真凶)
        :ARG1 s20m
        :temporal (之后)
        :aspect performance))

# ::snt 21
# sentence level graph:
(and
    :op1 (s21f / 发现-01
        :ARG0 (s21k / individual-person :name (s21kn / name :op1 "金田一"))
        :ARG1 (s21g / 女孩 :quant 1 :unit (个)
            :ARG0-of (s21o / 目睹-01 :ARG1 (s21e / 事件 :mod (杀人-01)))
            :ARG1-of (s21l / 失忆-00))
        :place (上 :op1 (海滩))
        :temporal (后 :op1 (s21d / 解决-01 :ARG0 s21k :ARG1 (s21v / 杀-01 :ARG1 (s21w / individual-person :name (s21wn / name :op1 "一之濑" :op2 "惠一")))))
        :aspect performance)
    :op2 (s21h / 声称-01
        :ARG0 (s21i / 岛民 :mod (都))
        :ARG1 (s21j / identity-91
            :ARG1 (s21n / 者 :ARG0-of (s21q / 死-01 :aspect performance))
            :ARG2 (s21x / individual-person :name (s21xn / name :op1 "双叶" :op2 "要") :ARG1-of (identity-91 :ARG2 (s21z / 者 :ARG0-of (s21y / 掌权-01) :mod (另)))))
        :aspect performance))

# ::snt 22
# sentence level graph:
(but-91
    :ARG1 (s22f / 找出-01
        :ARG0 (s22k / individual-person :name (s22kn / name :op1 "金田一"))
        :ARG1 (s22x / individual-person :name (s22xn / name :op1 "须永" :op2 "秀雄") :ARG1-of (identity-91 :ARG2 (s22z / 真凶)))
        :instrument (s22c / 证词 :possessor (s22g / 女孩 :ARG1-of (s22l / 失忆-00)))
        :aspect performance)
    :ARG2 (s22r / 逃走-01
        :ARG0 s22x
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23p / 参加-01
    :ARG0 (s23k / individual-person :name (s23kn / name :op1 "柯南"))
    :ARG1 (s23y / 宴会 :ARG1-of (s23j / 举办-01 :ARG0 (s23z / 者 :ARG0-of (s23zd / 掌权-01 :ARG1 (s23i / island :name (s23in / name :op1 "夕闇岛")))) :aspect performance))
    :purpose (s23t / 调查-01
        :ARG0 s23k
        :ARG1 (s23x / 惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))
        :aspect process)
    :mod (故)
    :aspect performance)

# ::snt 24
# sentence level graph:
(杀-01
    :ARG1 (and
        :op1 (s24d / individual-person :name (s24dn / name :op1 "土田" :op2 "幸惠") :ARG1-of (have-rel-role-91 :ARG2 (s24f / individual-person :name (s24fn / name :op1 "土田" :op2 "文子") :ARG1-of (identity-91 :ARG2 (s24z / 者 :ARG0-of (s24zd / 掌权-01)))) :ARG3 (女儿)))
        :op2 (s24e / individual-person :name (s24en / name :op1 "水川" :op2 "英二") :ARG1-of (have-rel-role-91 :ARG2 (s24g / individual-person :name (s24gn / name :op1 "水川" :op2 "助吉") :ARG1-of (identity-91 :ARG2 (s24zz / 者 :ARG0-of (s24zy / 掌权-01)))) :ARG3 (儿子))))
    :place (上 :op1 (宴会-01))
    :aspect performance)

# ::snt 25
# sentence level graph:
(but-91
    :ARG1 (s25f / 发现-01
        :ARG0 (s25k / individual-person :name (s25kn / name :op1 "柯南"))
        :ARG1 (s25i / identity-91
            :ARG1 (s25t / individual-person :name (s25tn / name :op1 "土田" :op2 "明美") :ARG1-of (have-rel-role-91 :ARG2 (s25f2 / individual-person :name (s25fn / name :op1 "土田" :op2 "文子")) :ARG3 (女儿)))
            :ARG2 (s25z / 真凶)))
        :temporal (之后)
        :aspect performance)
    :ARG2 (s25n / identity-91
        :ARG1 (s25x / 者 :ARG0-of (s25xp / 指使-01 :ARG1 s25t :aspect performance))
        :ARG2 (s25q / individual-person :name (s25qn / name :op1 "浅见" :op2 "京太郎") :ARG1-of (identity-91 :ARG2 (s25zp / 真凶))))
    )

# ::snt 26
# sentence level graph:
(s26t / 掳走-01
    :ARG0 (s26k / individual-person :name (s26kn / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (and
        :op1 (s26w / individual-person :name (s26wn / name :op1 "土田" :op2 "文子"))
        :op2 (s26j / individual-person :name (s26jn / name :op1 "水川" :op2 "助吉")))
    :temporal (s26x / 逃走-01 :ARG0 s26k :aspect performance)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27d / 带到-01
    :ARG0 (s27r / individual-person :name (s27rn / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27h / individual-person :name (s27hn / name :op1 "金田一"))
    :ARG2 (s27g / 公馆 :possessor (s27zr / 镇长 :mod (三井)))
    :temporal (后 :op1 (s27q / 侦破-01 :ARG0 s27h :ARG1 (s27a / 案件)))
    :mod (便)
    :aspect performance)

# ::snt 28
# sentence level graph:
(but-91
    :ARG2 (s28b / 包围-01
        :ARG0 (s28p / 矿工)
        :ARG1 (s28g / 公馆 :possessor (s28zr / 镇长 :mod (三井)))
        :temporal (后 :op1 (s28j / 进入-01 :ARG0 (s28k / individual-person :name (s28kn / name :op1 "金田一")) :ARG1 s28g))
        :mod (便)
        :aspect performance))

# ::snt 29
# sentence level graph:
(and
    :op1 (s29f / 发现-01
        :ARG0 (s29k / individual-person :name (s29kn / name :op1 "金田一"))
        :ARG1 (s29b / 尸体 :quant 1 :unit (具))
        :mod (还)
        :aspect performance)
    :op2 (s29c / 声称-01
        :ARG0 (s29p / 人 :ARG2-of (s29i / include-91 :ARG1 (and :op1 (s29l / individual-person :name (s29ln / name :op1 "日冲" :op2 "龙平")) :op2 (s29e / 等))))
        :ARG1 (s29d / identity-91
            :ARG1 (s29x / 者 :ARG0-of (s29xx / 死-01 :aspect performance))
            :ARG2 (s29z / individual-person :name (s29zn / name :op1 "三井") :ARG1-of (have-org-role-91 :ARG3 (镇长))))
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30f / 发现-01
    :ARG0 (s30t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s30w / individual-person :name (s30wn / name :op1 "土田" :op2 "文子"))
    :mod (亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31f / 揭露-01
    :ARG0 (s31k / individual-person :name (s31kn / name :op1 "金田一"))
    :ARG1 (s31i / identity-91
        :ARG1 (s31z / 真凶)
        :ARG2 (s31l / individual-person :name (s31ln / name :op1 "日冲龙平")))
    :temporal (之后)
    :mod (最后)
    :aspect performance)

# ::snt 32
# sentence level graph:
(consecutive
    :op1 (s32b / 困-01
        :ARG0 (s32z / individual-person :name (s32zn / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32p / 人 :ARG2-of (s32i / include-91 :ARG1 (and :op1 (s32k / individual-person :name (s32kn / name :op1 "金田一")) :op2 (s32e / 等))))
        :ARG2 (s32x / 小屋 :mod (炸弹) :place-of (中 :op1 s32x))
        :mod (随即)
        :aspect performance)
    :op2 (s32r / 救出-01
        :ARG0 (s32m / individual-person :name (s32mn / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 s32p
        :mod (幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33b / 表明-01
    :ARG0 (s33m / individual-person :name (s33mn / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33i / identity-91
        :ARG1 s33m
        :ARG2 (s33y / individual-person :name (s33yn / name :op1 "鸟羽" :op2 "美悠") :ARG1-of (have-rel-role-91 :ARG2 (s33s / individual-person :name (s33sn / name :op1 "鸟羽" :op2 "美佐")) :ARG3 (姊姊))))
    :temporal (之后)
    :mod (其实)
    :aspect performance)

# ::snt 34
# sentence level graph:
(and
    :op1 (s34e / exist-91
        :ARG1 (s34g / 游戏 :mod (此))
        :ARG2 (s34r / 结局 :quant 2 :unit (个))
        :aspect state)
    :op2 (s34i / identity-91
        :ARG1 s34r
        :ARG2 (and
            :op1 (s34a / 结局 :topic (individual-person :name (s34an / name :op1 "柯南")))
            :op2 (s34b / 结局 :topic (individual-person :name (s34bn / name :op1 "金田一"))))
        :mod (分别)
        :aspect state))

# ::snt 35
# sentence level graph:
(知道-01
    :ARG0 (s35k / individual-person :name (s35kn / name :op1 "柯南"))
    :ARG1 (s35i / identity-91
        :ARG1 (s35a / island :name (s35an / name :op1 "另" :op2 "一个" :op3 "夕闇岛") :ARG1-of (所谓-01))
        :ARG2 (s35b / island :name (s35bn / name :op1 "日暮" :op2 "岛")))
    :topic (结局 :topic s35k)
    :aspect state)

# ::snt 36
# sentence level graph:
(来到-01
    :ARG0 (s36t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s36i / island :name (s36in / name :op1 "日暮" :op2 "岛"))
    :reason (s36h / thing :refer-number singular :refer-person 3rd)
    :aspect performance)

# ::snt 37
# sentence level graph:
(but-91
    :ARG2 (s37k / 杀掉-01
        :ARG1 (s37p / individual-person :name (s37pn / name :op1 "熊田") :mod (巡警))
        :instrument (s37b / 炸弹)
        :temporal (当 :op1 (s37s / 说出-01 :ARG0 s37p :ARG1 (s37x / 惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))))
        :mod (却)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38f / 发现-01
    :ARG0 (s38t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s38b / 炸弹 :quant (大量))
    :place (矿坑 :mod (地下))
    :mod (还)
    :aspect performance)

# ::snt 39
# sentence level graph:
(and
    :op1 (s39h / 合作-01
        :ARG0 (s39p / 人 :quant 2)
        :ARG1 (s39c / 侦破-01 :ARG0 s39p :ARG1 (s39d / 案件))
        :aspect activity)
    :op2 (s39f / 发现-01
        :ARG0 s39p
        :ARG1 (s39i / identity-91
            :ARG1 (s39z / 真凶)
            :ARG2 (s39j / individual-person :name (s39jn / name :op1 "久保" :op2 "哲也")))
        :aspect performance)
    :op3 (s39k / identity-91
        :ARG1 s39j
        :ARG2 (s39l / individual-person :name (s39ln / name :op1 "日冲" :op2 "龙一") :ARG1-of (identity-91 :ARG2 (s39m / 者 :ARG0-of (s39mm / 掌权-01 :ARG1 (s39n / island :name (s39nn / name :op1 "夕闇岛"))) :mod (最高))))
        :aspect state))

# ::snt 40
# sentence level graph:
(击败-01
    :ARG0 (s40k / individual-person :name (s40kn / name :op1 "柯南"))
    :ARG1 (s40z / individual-person :name (s40zn / name :op1 "浅见" :op2 "京太郎"))
    :temporal (之后)
    :mod (亦)
    :aspect performance)

# ::snt 41
# sentence level graph:
(知道-01
    :ARG0 (s41k / individual-person :name (s41kn / name :op1 "金田一"))
    :ARG1 (s41i / identity-91
        :ARG1 (s41is / 岛屿 :ARG1-of (所在-01 :ARG0 (s41t / person :refer-person 3rd :refer-number plural)))
        :ARG2 (s41d / island :name (s41dn / name :op1 "日暮" :op2 "岛")))
    :topic (结局 :topic s41k)
    :aspect state)

# ::snt 42
# sentence level graph:
(consecutive
    :op1 (s42r / 回到-01
        :ARG0 (s42t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s42i / island :name (s42in / name :op1 "夕闇岛"))
        :reason (s42h / thing :refer-number singular :refer-person 3rd)
        :aspect performance)
    :op2 (s42p / 破案-00
        :ARG0 (and :op1 s42t :op2 (s42k / individual-person :name (s42kn / name :op1 "柯南")))
        :aspect activity))

# ::snt 43
# sentence level graph:
(but-91
    :ARG2 (s43k / 杀掉-01
        :ARG1 (s43p / individual-person :name (s43pn / name :op1 "熊田") :mod (巡警))
        :temporal (当 :op1 (s43s / 说出-01 :ARG0 s43p :ARG1 (s43x / 惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))))
        :mod (却)
        :aspect performance))

# ::snt 44
# sentence level graph:
(遇到-01
    :ARG0 (s44t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s44m / individual-person :name (s44mn / name :op1 "鸟羽" :op2 "美悠"))
    :mod (还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(and
    :op1 (s45h / 合作-01
        :ARG0 (s45p / 人 :quant 2)
        :ARG1 (s45c / 侦破-01 :ARG0 s45p :ARG1 (s45d / 案件))
        :aspect activity)
    :op2 (s45f / 发现-01
        :ARG0 s45p
        :ARG1 (s45i / identity-91
            :ARG1 (s45z / 真凶)
            :ARG2 (s45j / individual-person :name (s45jn / name :op1 "久保" :op2 "哲也")))
        :aspect performance)
    :op3 (s45k / identity-91
        :ARG1 s45j
        :ARG2 (s45l / individual-person :name (s45ln / name :op1 "日冲" :op2 "龙一") :ARG1-of (identity-91 :ARG2 (s45m / 者 :ARG0-of (s45mm / 掌权-01 :ARG1 (s45n / island :name (s45nn / name :op1 "夕闇岛"))) :mod (最高))))
        :aspect state))

# ::snt 46
# sentence level graph:
(but-91
    :ARG2 (s46b / 带走-01
        :ARG0 (s46r / individual-person :name (s46rn / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46l / individual-person :name (s46ln / name :op1 "日冲" :op2 "龙一"))
        :mod (却)
        :aspect performance))

# ::snt 47
# sentence level graph:
(击败-01
    :ARG0 (s47k / individual-person :name (s47kn / name :op1 "金田一"))
    :ARG1 (s47z / individual-person :name (s47zn / name :op1 "日冲" :op2 "龙平"))
    :temporal (之后)
    :mod (成功)
    :aspect performance)

# ::snt 48
# sentence level graph:
(and
    :op1 (s48k / 知道-01
        :ARG0 (s48p / 人 :quant 2)
        :ARG1 (s48i / identity-91
            :ARG1 (s48x / 惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))
            :ARG2 (s48f / 找到-01 :ARG0 (s48n / island :name (s48nn / name :op1 "夕闇岛")) :ARG1 (s48g / 金矿)))
        :aspect state)
    :op2 (s48e / 杀-01
        :ARG0 (s48d / island :name (s48dn / name :op1 "日暮" :op2 "岛") :ARG1-of (s48l / 领导-01 :ARG0 (s48ll / individual-person :name (s48lln / name :op1 "日冲" :op2 "龙一"))))
        :ARG1 (and
            :op1 (s48z / 者 :ARG0-of (s48zz / 掌权-01 :ARG1 s48n))
            :op2 (s48y / 居民))
        :mod (全部)
        :aspect performance)
    :op3 (s48q / 抢-01
        :ARG0 s48d
        :ARG1 s48g
        :aspect performance)
    :op4 (s48r / 更改-01
        :ARG0 s48d
        :ARG1 (s48s / 名称 :part-of (s48t / 岛屿))
        :end-state (s48u / island :name (s48un / name :op1 "夕闇岛"))
        :aspect performance))

# ::snt 49
# sentence level graph:
(and
    :op1 (s49i / identity-91
        :ARG1 (s49a / 人 :ARG2-of (s49b / include-91 :ARG1 (and :op1 (s49c / individual-person :name (s49cn / name :op1 "日冲" :op2 "龙平")) :op2 (s49d / 等))))
        :ARG2 (s49e / 者 :ARG0-of (s49f / 生还-01 :aspect performance))
        :aspect state)
    :op2 (s49g / 报复-01
        :ARG0 s49a
        :ARG2 (s49h / 人 :ARG2-of (s49j / include-91 :ARG1 (and :op1 (s49k / individual-person :name (s49kn / name :op1 "日冲" :op2 "龙一")) :op2 (s49l / 等))) :mod (掌权者) )
        :manner (s49m / 重现-01 :ARG0 s49a :ARG1 (s49n / 惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))) :aspect performance)
        :aspect performance))

# ::snt 50
# sentence level graph:
(have-reason-91
    :ARG1 (s50f / 发展-05
        :ARG1 (s50m / 主线 :part-of (s50s / 故事 :possessor (s50g / 游戏 :mod (此))))
        :manner (s50x / 形式 :mod (单线))
        :aspect state)
    :ARG2 (s50p / 进行-04
        :ARG0 s50g
        :manner (s50q / 形式 :topic (小说 :mod (视觉)))
        :aspect state))

# ::snt 51
# sentence level graph:
(s51p / 进行-04
    :ARG0 (s51g / 游戏 :quant (大部分) :mod (都))
    :manner (s51f / 形式 :topic (侦查-01))
    :aspect state)

# ::snt 52
# sentence level graph:
(and
    :op1 (s52n / 需要-02
        :ARG0 (s52p / 玩家)
        :ARG2 (s52e / 选择-01
            :ARG0 s52p
            :ARG1 (s52z / 指令)
            :instrument (s52t / 触-01 :ARG0 s52p :ARG1 (s52r / 荧幕) :manner (轻))
            :aspect performance)
        :aspect state)
    :op2 (s52i / identity-91
        :ARG1 s52z
        :ARG2 (and
            :op1 (s52a / 指令 :purpose (对话-01 :aspect process))
            :op2 (s52b / 指令 :purpose (移动-01 :aspect process))
            :op3 (s52c / 指令 :purpose (调查-01 :aspect process))
            :op4 (s52d / 指令 :purpose (检查-01 :ARG1 (s52dd / 词 :mod (关键))))
            :op5 (s52f / 指令 :mod (特别)))
        :mod (分别)
        :aspect state))

# ::snt 53
# sentence level graph:
(and
    :op1 (s53l / 让-02
        :ARG0 (s53a / 指令 :purpose (对话-01 :aspect process))
        :ARG1 (s53p / 玩家)
        :ARG2 (s53c / 沟通-01
            :ARG0 s53p
            :ARG1 (s53d / 角色 :mod (不同))
            :aspect activity)
        :aspect state)
    :op2 (s53e / 获取-01
        :ARG0 s53p
        :ARG1 (s53f / or
            :op1 (s53g / 信息 :mod (一定))
            :op2 (s53h / 意见 :mod (一定)))
        :aspect activity))

# ::snt 54
# sentence level graph:
(s54l / 让-02
    :ARG0 (s54i / 指令 :purpose (移动-01 :aspect process))
    :ARG1 (s54p / 玩家)
    :ARG2 (s54m / 移动-01
        :ARG0 s54p
        :goal (s54d / 地点 :mod (不同))
        :aspect activity)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55l / 让-02
    :ARG0 (s55i / 指令 :purpose (调查-01 :aspect process))
    :ARG1 (s55p / 玩家)
    :ARG2 (s55c / 调查-01
        :ARG0 s55p
        :ARG1 (s55t / 事物 :ARG0-of (s55d / 可疑-01) :place (s55pl / 地))
        :aspect activity)
    :aspect state)

# ::snt 56
# sentence level graph:
(and
    :op1 (s56l / 让-02
        :ARG0 (s56i / 指令 :purpose (s56x / 检查-01 :ARG1 (s56y / 词 :mod (关键)) :aspect process))
        :ARG1 (s56p / 玩家)
        :ARG2 (s56c / 检查-01
            :ARG0 s56p
            :ARG1 (s56w / 词 :mod (关键) :ARG1-of (s56g / 得-01 :ARG0 s56p))
            :aspect activity)
        :aspect state)
    :op2 (s56q / identity-91
        :ARG1 s56w
        :ARG2 (and :op1 (s56e / 证据) :op2 (s56f / 证言) :op3 (s56h / 证人)))
    )

# ::snt 57
# sentence level graph:
(s57i / identity-91
    :ARG1 (s57a / 指令 :mod (特别))
    :ARG2 (or
        :op1 (s57p / 指令 :purpose (s57q / 启动-01
            :ARG1 (s57d / 对决-01 :ARG0 (s57m / 主角) :ARG2 (s57z / 真凶))
            :aspect process))
        :op2 (s57u / 使用-01 :ARG1 (s57v / 徽章 :mod (通信)) :aspect process))
    :aspect state)

# ::snt 58
# sentence level graph:
(subtract-91
    :ARG1 (s58r / 结合-01
        :ARG0 (s58p / 玩家)
        :ARG1 (s58q / 关键词 :mod (相关))
        :aspect process)
    :ARG2 (s58c / 检查-01
        :ARG0 s58p
        :ARG1 (s58x / 得-01 :ARG1 (s58y / 关键词) :ARG0 s58p)
        :aspect process)
    )

# ::snt 59
# sentence level graph:
(and
    :op1 (s59g / 包含-01
        :ARG0 (s59m / 游戏)
        :ARG1 (s59c / 调查 :quant 3 :unit (种) :mod (特殊))
        :aspect state)
    :op2 (s59i / identity-91
        :ARG1 s59c
        :ARG2 (and
            :op1 (s59a / 调查-01 :instrument (俯视图))
            :op2 (s59b / 调查-01 :mod (3D))
            :op3 (s59d / 调查-01 :instrument (笔记)))
        :mod (分别)
        :aspect state))

# ::snt 60
# sentence level graph:
(identity-91
    :ARG1 (s60c / 调查-01 :instrument (俯视图))
    :ARG2 (s60u / 利用-01
        :ARG0 s60c
        :ARG1 (s60l / 所在地
            :ARG1-of (所在-01 :ARG0 (and :op1 (s60p / 人) :op2 (s60w / 物) :mod (不同)))
            :temporal (时 :op1 (s60f / 发生-01 :ARG1 (s60k / 凶案))))
        :aspect performance))

# ::snt 61
# sentence level graph:
(identity-91
    :ARG1 (s61c / 调查-01 :mod (3D))
    :ARG2 (and
        :op1 (s61a / 显示-01
            :ARG0 s61c
            :ARG1 (s61b / 证物)
            :manner (形式 :mod (立体))
            :aspect process)
        :op2 (s61d / 让-02
            :ARG0 s61c
            :ARG1 (s61p / 玩家)
            :ARG2 (s61e / 检查-01
                :ARG0 s61p
                :ARG1 (s61f / 部分 :mod (每个) :part-of s61b)
                :aspect process)
            :aspect state)))

# ::snt 62
# sentence level graph:
(identity-91
    :ARG1 (s62c / 调查-01 :instrument (笔记))
    :ARG2 (and
        :op1 (s62a / 检查-01 :ARG1 (s62b / 物品) :aspect process)
        :op2 (s62d / 填写-01 :ARG1 (s62e / 答案) :aspect process)))

# ::snt 63
# sentence level graph:
(s63j / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63s / 阶段 :temporal-of (s63r / 解决-01))
    :temporal (后 :op1 (s63u / 使用-01 :ARG0 (s63p / 玩家) :ARG1 (s63z / 指令 :mod (特别)) :aspect performance))
    :mod (就)
    :aspect process)

# ::snt 64
# sentence level graph:
(分为-01
    :ARG1 (s64s / 阶段 :temporal-of (s64r / 解决-01))
    :ARG2 (and
        :op1 (s64g / 图 :mod (概念) :topic (组织))
        :op2 (s64d / 对峙-01 :ARG0 (s64p / 玩家) :ARG2 (s64f / 犯人)))
    :aspect state)

# ::snt 65
# sentence level graph:
(需要-02
    :ARG0 (s65p / 玩家)
    :ARG2 (s65a / 放置-01
        :ARG0 s65p
        :ARG1 (s65b / 词 :mod (关键) :mod (不同))
        :ARG2 (s65c / 位置 :mod (不同) :part-of (s65g / 图 :mod (概念)))
        :aspect process)
    :place (中 :op1 (s65h / 图 :mod (概念) :topic (组织)))
    :aspect state)

# ::snt 66
# sentence level graph:
(需要-02
    :ARG0 (s66p / 玩家)
    :ARG2 (s66a / 出示-01
        :ARG0 s66p
        :ARG1 (s66b / 证物 :mod (不同))
        :purpose (s66c / 反驳-01
            :ARG0 s66p
            :ARG1 (s66d / 自辩 :possessor (s66e / 犯人))
            :ARG2 s66e
            :aspect process)
        :aspect process)
    :topic (s66f / 对峙-01 :ARG0 s66p :ARG2 (s66g / 犯人) :aspect performance)
    :aspect state)

# ::snt 67
# sentence level graph:
(扣减-00
    :ARG1 (s67c / 条 :mod (生命) :possessor (thing :refer-number singular :refer-person 3rd))
    :temporal (后 :op1 (s67a / 出示-01 :ARG0 (s67p / 玩家) :ARG1 (s67k / 关键词 :mod (错误)) :aspect performance))
    :aspect performance)

# ::snt 68
# sentence level graph:
(have-condition-91
    :ARG1 (s68e / 结束-01 :ARG1 (s68g / 游戏) :aspect process)
    :ARG2 (s68d / 下降-02
        :ARG0 (s68c / 条 :mod (生命))
        :ARG1 (numerical-quantity :quant 0)
        :aspect process))

# ::snt 69
# sentence level graph:
(and
    :op1 (s69a / 附设-01
        :ARG0 (s69g / 游戏)
        :ARG1 (s69b / 游戏 :quant (不少) :mod (小))
        :mod (亦)
        :aspect state)
    :op2 (s69c / 包括-01
        :ARG0 s69b
        :ARG1 (and
            :op1 (s69d / 游戏 :topic (足球))
            :op2 (s69e / 游戏 :topic (滑板))
            :op3 (s69f / 游戏 :topic (拆除-01 :ARG1 (s69h / 炸弹 :mod (定时))))
            :op4 (s69i / 游戏 :topic (解除-01 :ARG1 (s69j / 锁))))
        :aspect state))

# ::snt 70
# sentence level graph:
(identity-91
    :ARG1 (s70g / 游戏 :topic (足球))
    :ARG2 (s70c / 控制-01
        :ARG1 (s70k / individual-person :name (s70kn / name :op1 "柯南"))
        :ARG2 (s70d / 踢-01
            :ARG0 s70k
            :ARG1 (s70e / 足球)
            :goal (上 :op1 (s70f / 标靶))
            :ARG2 (s70h / 得分-01 :ARG0 s70k)
            :temporal (内 :op1 (时间 :mod (一定)))
            :aspect performance)
        :aspect activity))

# ::snt 71
# sentence level graph:
(identity-91
    :ARG1 (s71g / 游戏 :topic (滑板))
    :ARG2 (s71c / 控制-01
        :ARG1 (s71k / individual-person :name (s71kn / name :op1 "柯南"))
        :ARG2 (and
            :op1 (s71a / 避过-01 :ARG0 s71k :ARG1 (s71b / 障碍物) :aspect performance)
            :op2 (s71d / 到达-01 :ARG0 s71k :ARG1 (s71e / 终点) :mod (尽快) :aspect performance))
        :aspect activity))

# ::snt 72
# sentence level graph:
(identity-91
    :ARG1 (s72g / 游戏 :topic (拆除-01 :ARG1 (s72b / 炸弹 :mod (定时))))
    :ARG2 (s72c / 拆除-01
        :ARG1 s72b
        :temporal (内 :op1 (时间 :mod (一定)))
        :aspect activity))

# ::snt 73
# sentence level graph:
(identity-91
    :ARG1 (s73g / 游戏 :topic (解除-01 :ARG1 (s73l / 锁)))
    :ARG2 (s73c / 重组-01
        :ARG1 (s73r / 轨道)
        :purpose (s73e / 使-01
            :ARG1 (s73b / 球)
            :ARG2 (s73d / 到达-01
                :ARG0 s73b
                :ARG1 (s73f / 终点)
                :path (s73x / 轨道)
                :aspect process)
            :aspect process)
        :aspect process))

# ::snt 74
# sentence level graph:
(and
    :op1 (s74a / 宣布-01
        :ARG0 (s74c / company :name (s74cn / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74i / identity-91
            :ARG1 (s74g / 游戏 :mod (此))
            :ARG2 (s74k / 游戏 :mod (冒险) :topic (解谜) :medium (product :name (s74kn / name :op1 "任天堂" :op2 "DS"))))
        :place (招待会 :mod (新闻) :mod (游戏))
        :temporal (s74d / date-entity :year 2008 :month 11 :day 28)
        :aspect performance)
    :op2 (s74e / 表示-01
        :ARG0 s74c
        :ARG1 (and
            :op1 (s74f / 发布-01
                :ARG1 s74g
                :temporal (s74h / date-entity :year 2009 :month 2 :day 5)
                :aspect process)
            :op2 (s74m / identity-91
                :ARG1 (s74n / 价格 :possessor s74g)
                :ARG2 (s74o / monetary-quantity :quant 5040 :unit (円) :mod (含税))))
        :aspect performance))

# ::snt 75
# sentence level graph:
(identity-91
    :ARG1 (s75g / 游戏 :mod (此))
    :ARG2 (s75h / 游戏
        :ARG1-of (s75c / 合作-01
            :ARG0 (and
                :op1 (s75k / individual-person :name (s75kn / name :op1 "江户川" :op2 "柯南"))
                :op2 (s75j / individual-person :name (s75jn / name :op1 "金田一一")))
            :place (s75m / 游戏 :medium (product :name (s75mn / name :op1 "NDS")))
            :mod (首次)
            :aspect performance)))

# ::snt 76
# sentence level graph:
(identity-91
    :ARG1 (s76g / 游戏 :mod (此))
    :ARG2 (s76h / 游戏
        :ARG1-of (s76c / 纪念-01
            :ARG1 (s76w / 周年 :quant 50 :mod (s76x / 创刊-01 :ARG1 (and :op1 (s76m1 / magazine :name (s76n1 / name :op1 "周刊" :op2 "少年" :op3 "Sunday")) :op2 (s76m2 / magazine :name (s76n2 / name :op1 "周刊" :op2 "少年" :op3 "Magazine")))))
            :aspect state)))

# ::snt 77
# sentence level graph:
(不错-01
    :ARG0 (s77s / 销量 :possessor (s77g / 游戏 :mod (此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(and
    :op1 (s78a / 售出-01
        :ARG0 (s78g / 游戏 :mod (此))
        :ARG1 (s78x / 游戏 :quant 24470 :unit (套))
        :temporal (中 :op1 (s78z / 星期 :quant 1 :unit (个) :temporal (后 :op1 (s78f / 发布-01 :ARG1 s78g :aspect performance))))
        :mod (共)
        :aspect performance)
    :op2 (s78i / identity-91
        :ARG1 s78g
        :ARG2 (s78y / 游戏 :mod (销量) :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6))))
    )

# ::snt 79
# sentence level graph:
(and
    :op1 (s79d / 下降-02
        :ARG0 (s79g / 销量 :possessor (s79h / 游戏 :mod (此)))
        :ARG1 (s79x / 游戏 :quant 13753 :unit (套))
        :temporal (中 :op1 (s79z / 星期 :quant 1 :unit (个) :temporal (之后)))
        :aspect performance)
    :op2 (s79p / 排行-01 :ARG1 (ordinal-entity :value 16)))

# ::snt 80
# sentence level graph:
(and
    :op1 (s80a / 售出-01
        :ARG0 (s80g / 游戏 :mod (此))
        :ARG1 (s80x / 游戏 :quant 19973 :unit (套))
        :temporal (中 :op1 (s80z / 星期 :ord (ordinal-entity :value 2) :temporal (date-entity :year 2009 :month 2)))
        :mod (共)
        :aspect performance)
    :op2 (s80i / identity-91
        :ARG1 s80g
        :ARG2 (s80y / 游戏 :mod (销量) :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6)))))

# ::snt 81
# sentence level graph:
(s81a / 售出-01
    :ARG0 (s81g / 游戏 :mod (此))
    :ARG1 (s81x / 游戏 :quant 73929 :unit (套))
    :place (s81j / country :name (s81jn / name :op1 "日本"))
    :temporal (截至 :op1 (s81d / date-entity :year 2009 :month 12 :day 21))
    :mod (已)
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82a / 售出-01
    :ARG0 (s82g / 游戏 :mod (此))
    :ARG1 (逾-01 :ARG1 (s82x / 游戏 :quant 80000 :unit (套)))
    :place (s82j / country :name (s82jn / name :op1 "日本"))
    :temporal (截至 :op1 (s82d / date-entity :year 2013 :month 7 :day 6))
    :mod (已)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1f)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2a)
               (document-creation-time :before s3l)
               (s3l :overlap s3t)
               (document-creation-time :before s4y)
               (s4y :before s4j)
               (document-creation-time :before s5x)
               (document-creation-time :before s6h)
               (document-creation-time :before s7f)
               (document-creation-time :before s8l)
               (document-creation-time :before s9f)
               (document-creation-time :before s10u)
               (document-creation-time :before s11k)
               (document-creation-time :before s12f)
               (document-creation-time :before s13b)
               (document-creation-time :before s14a)
               (document-creation-time :before s15a)
               (document-creation-time :before s16f)
               (document-creation-time :before s17s)
               (document-creation-time :before s18f)
               (document-creation-time :before s19f)
               (document-creation-time :before s20f)
               (document-creation-time :before s21f)
               (document-creation-time :before s22f)
               (document-creation-time :before s23p)
               (document-creation-time :before s24)
               (document-creation-time :before s25f)
               (document-creation-time :before s26t)
               (document-creation-time :before s27d)
               (document-creation-time :before s28b)
               (document-creation-time :before s29f)
               (document-creation-time :before s30f)
               (document-creation-time :before s31f)
               (document-creation-time :before s32b)
               (document-creation-time :before s33b)
               (document-creation-time :overlap s34e)
               (document-creation-time :overlap s35k)
               (document-creation-time :before s36t)
               (document-creation-time :before s37k)
               (document-creation-time :before s38f)
               (document-creation-time :before s39h)
               (document-creation-time :before s40k)
               (document-creation-time :overlap s41k)
               (document-creation-time :before s42r)
               (document-creation-time :before s43k)
               (document-creation-time :before s44m)
               (document-creation-time :before s45h)
               (document-creation-time :before s46b)
               (document-creation-time :before s47k)
               (document-creation-time :before s48k)
               (document-creation-time :before s49g)
               (document-creation-time :overlap s50f)
               (document-creation-time :overlap s51p)
               (document-creation-time :overlap s52n)
               (document-creation-time :overlap s53l)
               (document-creation-time :overlap s54l)
               (document-creation-time :overlap s55l)
               (document-creation-time :overlap s56l)
               (document-creation-time :overlap s57i)
               (document-creation-time :overlap s58c)
               (document-creation-time :overlap s59g)
               (document-creation-time :overlap s60u)
               (document-creation-time :overlap s61c)
               (document-creation-time :overlap s62c)
               (document-creation-time :overlap s63j)
               (document-creation-time :overlap s64s)
               (document-creation-time :overlap s65a)
               (document-creation-time :overlap s66a)
               (document-creation-time :overlap s67a)
               (document-creation-time :overlap s68e)
               (document-creation-time :overlap s69c)
               (document-creation-time :overlap s70c)
               (document-creation-time :overlap s71c)
               (document-creation-time :overlap s72c)
               (document-creation-time :overlap s73c)
               (document-creation-time :before s74a)
               (document-creation-time :overlap s75h)
               (document-creation-time :overlap s76h)
               (document-creation-time :overlap s77s)
               (document-creation-time :before s78a)
               (document-creation-time :before s79d)
               (document-creation-time :before s80a)
               (document-creation-time :before s81a)
               (document-creation-time :before s82a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1f)
            (author :full-affirmative s2a)
            (author :full-affirmative s3l)
            (author :full-affirmative s3t)
            (author :full-affirmative s4y)
            (author :full-affirmative s4j)
            (author :full-affirmative s4x)
            (author :full-affirmative s4z)
            (author :full-affirmative s5x)
            (author :full-affirmative s5k)
            (author :full-affirmative s6h)
            (author :full-affirmative s6d)
            (author :full-affirmative s6p)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s8l)
            (author :full-affirmative s8y)
            (author :full-affirmative s9f)
            (author :full-affirmative s10u)
            (author :full-affirmative s10c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11s)
            (author :full-affirmative s12f)
            (author :full-affirmative s13b)
            (author :full-affirmative s14a)
            (author :full-affirmative s15a)
            (author :full-affirmative s16f)
            (author :full-affirmative s17s)
            (author :full-affirmative s18f)
            (author :full-affirmative s19f)
            (author :full-affirmative s20f)
            (author :full-affirmative s20g)
            (author :full-affirmative s21f)
            (author :full-affirmative s21h)
            (author :full-affirmative s22f)
            (author :full-affirmative s22r)
            (author :full-affirmative s23p)
            (author :full-affirmative s24)
            (author :full-affirmative s25f)
            (author :full-affirmative s26t)
            (author :full-affirmative s27d)
            (author :full-affirmative s28b)
            (author :full-affirmative s29f)
            (author :full-affirmative s30f)
            (author :full-affirmative s31f)
            (author :full-affirmative s32b)
            (author :full-affirmative s33b)
            (author :full-affirmative s34e)
            (author :full-affirmative s35k)
            (author :full-affirmative s36t)
            (author :full-affirmative s37k)
            (author :full-affirmative s38f)
            (author :full-affirmative s39h)
            (author :full-affirmative s40k)
            (author :full-affirmative s41k)
            (author :full-affirmative s42r)
            (author :full-affirmative s43k)
            (author :full-affirmative s44m)
            (author :full-affirmative s45h)
            (author :full-affirmative s46b)
            (author :full-affirmative s47k)
            (author :full-affirmative s48k)
            (author :full-affirmative s49g)
            (author :neutral-affirmative s53l)
            (author :neutral-affirmative s54l)
            (author :neutral-affirmative s55l)
            (author :neutral-affirmative s56l)
            (author :neutral-affirmative s58c)
            (author :full-affirmative s50f)
            (author :full-affirmative s51p)
            (author :full-affirmative s52n)
            (author :full-affirmative s57i)
            (author :full-affirmative s59g)
            (author :full-affirmative s60u)
            (author :full-affirmative s61c)
            (author :full-affirmative s62c)
            (author :full-affirmative s63j)
            (author :full-affirmative s64s)
            (author :full-affirmative s65a)
            (author :full-affirmative s66a)
            (author :full-affirmative s67a)
            (author :full-affirmative s68e)
            (author :full-affirmative s69c)
            (author :full-affirmative s70c)
            (author :full-affirmative s71c)
            (author :full-affirmative s72c)
            (author :full-affirmative s73c)
            (author :full-affirmative s74a)
            (author :full-affirmative s75h)
            (author :full-affirmative s76h)
            (author :full-affirmative s77s)
            (author :full-affirmative s78a)
            (author :full-affirmative s79d)
            (author :full-affirmative s80a)
            (author :full-affirmative s81a)
            (author :full-affirmative s82a))
    :coref ((s1y :same-entity s2g)
            (s2g :same-entity s34g)
            (s34g :same-entity s50g)
            (s50g :same-entity s58c)
            (s58c :same-entity s59m)
            (s59m :same-entity s63j)
            (s63j :same-entity s69g)
            (s69g :same-entity s74g)
            (s74g :same-entity s75g)
            (s75g :same-entity s76g)
            (s76g :same-entity s77s)
            (s77s :same-entity s78g)
            (s78g :same-entity s79h)
            (s79h :same-entity s80g)
            (s80g :same-entity s81g)
            (s81g :same-entity s82g)
            (s4s :same-entity s6t)
            (s6s :same-entity s10t)
            (s10t :same-entity s36t)
            (s36t :same-entity s42t)
            (s42t :same-entity s44m)
            (s18k :same-entity s19k)
            (s19k :same-entity s20k)
            (s20k :same-entity s22k)
            (s25k :same-entity s29k)
            (s30t :same-entity s38t)
            (s33m :same-entity s46r)
            (s32m :same-entity s33m)
            (s39p :same-entity s45p)
            (s41t :same-entity s39p)
            (s48p :same-entity s49a)
            (s51g :same-entity s52p))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(and :op1 (s1i / identity-91 :ARG1 (s1g / game :name (s1n / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》")) :ARG2 (s1y / 游戏 :quant 1 :unit (款) :medium (s1p / product :name (s1pn / name :op1 "任天堂" :op2 "DS")) :ARG1-of (s1k / 开发-01 :ARG0 (s1c / company :name (s1cn / name :op1 "南梦宫" :op2 "万代" :op3 "游戏")) :aspect performance)) :aspect state) :op2 (s1f / 发布-01 :ARG1 s1g :place (s1j / country :name (s1jn / name :op1 "日本")) :temporal (s1d / date-entity :year 2009 :month 2 :day 5) :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 作为-02 :ARG0 (and :op1 (s2k / individual-person :name (s2kn / name :op1 "江户川" :op2 "柯南")) :op2 (s2j / individual-person :name (s2jn / name :op1 "金田一一"))) :ARG1 (主角) :ARG2 (章节 :mod (每个) :part-of (s2g / 游戏 :mod (此))) :manner (交替) :aspect state)

# ::snt 3
# sentence level graph:
(s3l / 来到-01 :ARG0 (s3p / 人 :mod (一行) :ARG2-of (include-91 :ARG1 (and :op1 (s3k / individual-person :name (s3kn / name :op1 "江户川" :op2 "柯南")) :op2 (individual-person :name (s3mn / name :op1 "毛利" :op2 "兰")) :op3 (individual-person :name (s3xn / name :op1 "毛利" :op2 "小五郎")) :op4 (individual-person :name (s3an / name :op1 "阿笠" :op2 "博士")) :op5 (等)))) :ARG1 (s3i / island :mod (胜地 :mod (旅游)) :name (s3in / name :op1 "夕闇岛")) :purpose (s3t / 调查-01 :ARG0 s3p :ARG1 (现象 :mod (神隐) :ARG1-of (思义-00 :mod (不可))) :aspect process) :aspect performance)

# ::snt 4
# sentence level graph:
(consecutive :op1 (s4e / 遇上-01 :ARG0 (s4p / person :refer-person 3rd :refer-number plural) :ARG1 (s4q / individual-person :name (s4qn / name :op1 "七濑美雪")) :aspect performance) :op2 (s4d / 决定-01 :ARG0 s4p :ARG1 (s4h / 协助-02 :ARG0 s4p :ARG1 s4q :ARG2 (s4f / 寻找-01 :ARG0 s4p :ARG1 (and :op1 (s4j / individual-person :name (s4jn / name :op1 "金田一一") :ARG1-of (s4sh / 神隐-00 :ARG1 s4j)) :op2 (s4z / individual-person :name (s4zn / name :op1 "剑持勇") :ARG1-of (identity-91 :ARG2 (刑事)))) :aspect activity)) :aspect performance))

# ::snt 5
# sentence level graph:
(but-91 :ARG1 (implicit-predicate) :ARG2 (s5k / 杀-01 :ARG1 (s5m / individual-person :name (s5mn / name :op1 "鸟羽" :op2 "美佐") :ARG1-of (have-rel-role-91 :ARG2 (s5j / individual-person :name (s5jn / name :op1 "金田一")) :ARG3 (同学 :mod (中学)))) :temporal (期间 :op1 (寻找-01 :ARG1 s5j :aspect activity)) :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 发现-01 :ARG0 (s6p / person :refer-person 3rd :refer-number plural) :ARG1 (事件 :quant (很多) :ARG0-of (奇怪-01 :aspect state) :ARG2-of (include-91 :ARG1 (and :op1 (island :mod (另) :mod (一个) :name (s6an / name :op1 "夕闇岛") :ARG1-of (描述-01 :ARG0 (s6j / individual-person :name (s6jn / name :op1 "金田一")) :aspect performance)) :op2 (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))) :op3 (事件 :topic (自杀-01 :ARG0 (s6y / individual-person :name (s6yn / name :op1 "一之濑" :op2 "惠一")) :aspect performance)) :op4 (等)))) :temporal (时 :op1 (调查-01 :ARG0 s6p :aspect activity)) :aspect performance)

# ::snt 7
# sentence level graph:
(and :op1 (s7f / 找出-01 :ARG0 (s7k0 / individual-person :name (s7k0n / name :op1 "柯南")) :ARG1 (s7k / individual-person :name (s7kn / name :op1 "滨田" :op2 "凉子") :ARG1-of (identity-91 :ARG2 (真凶))) :mod (成功) :mod (最终) :aspect performance) :op2 (s7i / identity-91 :ARG1 (s7x / 身份 :mod (真实) :possessor s7k) :ARG2 (s7d / individual-person :name (s7dn / name :op1 "一之濑" :op2 "惠子") :ARG1-of (have-rel-role-91 :ARG2 (s7h / individual-person :name (s7hn / name :op1 "惠一")) :ARG3 (女儿)))))

# ::snt 8
# sentence level graph:
(have-reason-91 :ARG1 (s8l / 来到-01 :ARG0 (s8j / individual-person :name (s8jn / name :op1 "金田一")) :ARG1 (s8i / island :name (s8in / name :op1 "夕闇岛")) :aspect performance) :ARG2 (s8e / 邀请-01 :ARG0 (s8m / individual-person :name (s8mn / name :op1 "鸟羽" :op2 "美佐")) :ARG1 s8j :aspect performance) :mod (则))

# ::snt 9
# sentence level graph:
(but-91 :ARG1 (s9g / 神隐-00 :ARG1 (s9j / individual-person :name (s9jn / name :op1 "金田一")) :aspect performance) :ARG2 (and :op1 (s9f / 发现-01 :ARG0 (s9a / and :op1 s9j :op2 (s9x / individual-person :name (s9xn / name :op1 "剑持"))) :ARG1 (have-location-91 :ARG1 s9a :ARG2 (s9i / 岛屿 :quant 1 :unit (个) :ARG1-of (看似-01 :ARG1 (island :name (s9in / name :op1 "夕闇岛") :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))))) :aspect state) :aspect performance) :op2 (identity-91 :ARG1 s9i :ARG2 (island :mod (另) :mod (一个) :name (s9bn / name :op1 "夕闇岛")) :aspect state)))

# ::snt 10
# sentence level graph:
(s10c / 通信-01 :ARG0 (s10p / person :refer-person 3rd :refer-number plural) :ARG1 (s10k / individual-person :name (s10kn / name :op1 "柯南")) :instrument (徽章 :mod (侦探) :mod (通信) :ARG1-of (使用-01 :ARG0 s10p :ARG1-of (捡-00 :aspect performance))) :aspect performance)

# ::snt 11
# sentence level graph:
(consecutive :op1 (s11k / 杀-01 :ARG1 (男子 :quant 1 :unit (名)) :place (图书馆) :aspect performance) :op2 (s11c / 声称-01 :ARG0 (人 :mod (岛上) :quant (很多)) :ARG1 (identity-91 :ARG1 (男子 :ARG1-of? ) :ARG2 (s11x / individual-person :name (s11xn / name :op1 "一之濑" :op2 "惠一") :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01 :place (岛上))))) :aspect state) :aspect performance))

# ::snt 12
# sentence level graph:
(s12f / 发现-01 :ARG0 (s12j / individual-person :name (s12jn / name :op1 "金田一")) :ARG1 (and :op1 (identity-91 :ARG1 (真凶) :ARG2 (s12p / person :refer-person 3rd :refer-number singular :ARG0-of (s12c / 声称-01 :ARG1 (identity-91 :ARG1 s12p :ARG2 (s12x / individual-person :name (s12xn / name :op1 "鸟羽" :op2 "美鹤")))))) :op2 (identity-91 :ARG1 s12x :ARG2 (母亲 :ARG3-of (have-rel-role-91 :ARG2 (s12y / individual-person :name (s12yn / name :op1 "鸟羽" :op2 "美佐")))))) :temporal (之后) :aspect performance)

# ::snt 13
# sentence level graph:
(but-91 :ARG1 (implicit-predicate) :ARG2 (s13b / 带走-01 :ARG0 (s13r / individual-person :name (s13rn / name :op1 "日冲" :op2 "龙平") :ARG1-of (identity-91 :ARG2 (领袖 :mod (矿工)))) :ARG1 (s13x / individual-person :name (s13xn / name :op1 "美鹤") :ARG1-of? ) :temporal (之后) :mod (随即) :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 袭击-01 :ARG1 (s14i / island :name (s14in / name :op1 "夕闇岛") :ARG1-of (所在-01 :ARG0 (s14k / individual-person :name (s14kn / name :op1 "柯南")))) :instrument (炸弹) :mod (接连) :temporal (同时 :op1 (s14j / 解决-01 :ARG0 (s14jj / individual-person :name (s14jjn / name :op1 "金田一")) :ARG1 (案件) :aspect performance)) :aspect performance)

# ::snt 15
# sentence level graph:
(s15b / 炸毁-01 :ARG1 (and :op1 (轮船) :op2 (餐厅 :place (海上)) :op3 (馆 :mod (乡土) :topic (数据))) :mod (均) :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 发现-01 :ARG0 (s16k / individual-person :name (s16kn / name :op1 "柯南")) :ARG1 (矿坑 :quant 1 :unit (个) :ARG1-of (废弃-01 :aspect state)) :place (下 :op1 (馆 :mod (乡土) :topic (资料) :ARG1-of (炸毁-01 :aspect performance))) :aspect performance)

# ::snt 17
# sentence level graph:
(s17g / 神隐-00 :ARG1 (团 :part (侦探 :mod (少年))) :mod (也) :temporal (时 :op1 (s17t / 调查-01 :ARG0 (团 :part (侦探 :mod (少年))) :ARG1 (矿坑 :ARG1-of (废弃-01 :aspect state)) :aspect activity)) :aspect performance)

# ::snt 18
# sentence level graph:
(and :op1 (s18f / 发现-01 :ARG0 (s18k / individual-person :name (s18kn / name :op1 "柯南")) :ARG1 (尸体 :possessor (and :op1 (s18g / individual-person :name (s18gn / name :op1 "箍山" :op2 "彻") :ARG1-of (identity-91 :ARG2 (记者 :ARG0-of (调查-01 :ARG1 (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))))))) :op2 (s18m / individual-person :name (s18mn / name :op1 "宫濑") :ARG1-of (identity-91 :ARG2 (导师))))) :op2 (exist-91 :ARG1 (附近 :op1 (尸体 :possessor s18m)) :ARG2 (炸弹) :mod (均) :aspect state) :temporal (之后) :aspect performance)

# ::snt 19
# sentence level graph:
(s19f / 发现-01 :ARG0 (s19k / individual-person :name (s19kn / name :op1 "柯南")) :ARG1 (exist-91 :ARG1 (事件 :mod (袭击-01 :instrument (炸弹))) :ARG2 (犯人 :quant 2 :unit (个) :ARG2-of (include-91 :ARG1 (and :op1 (真凶) :op2 (者 :ARG0-of (抄袭-01))))) :aspect state) :mod (更) :aspect performance)

# ::snt 20
# sentence level graph:
(but-91 :ARG1 (s20f / 找出-01 :ARG0 (s20k / individual-person :name (s20kn / name :op1 "柯南")) :ARG1 (identity-91 :ARG1 (者 :ARG0-of (抄袭-01)) :ARG2 (s20c / individual-person :name (s20cn / name :op1 "仓本" :op2 "高史") :ARG1-of (identity-91 :ARG2 (秘书 :possessor (s20d / individual-person :name (s20dn / name :op1 "木本" :op2 "阳司") :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01 :place (上 :op1 (岛屿))))))))) :mod (最终) :aspect performance) :ARG2 (s20l / 掳走-01 :ARG0 (真凶) :ARG1 s20d :instrument (炸弹) :temporal (之后) :aspect performance))

# ::snt 21
# sentence level graph:
(and :op1 (s21f / 发现-01 :ARG0 (s21j / individual-person :name (s21jn / name :op1 "金田一")) :ARG1 (女孩 :quant 1 :unit (个) :ARG0-of (目睹-01 :ARG1 (事件 :mod (杀人))) :ARG1-of (失忆-00)) :place (上 :op1 (海滩)) :temporal (后 :op1 (s21q / 解决-01 :ARG0 s21j :ARG1 (事件 :mod (杀人) :ARG1 (individual-person :name (s21zn / name :op1 "一之濑" :op2 "惠一")) :aspect performance)))) :op2 (s21c / 声称-01 :ARG0 (岛民 :mod (都)) :ARG1 (identity-91 :ARG1 (者 :ARG0-of (死-01 :ARG1-of? )) :ARG2 (individual-person :name (s21sn / name :op1 "双叶" :op2 "要") :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01) :mod (另))))) :aspect performance))

# ::snt 22
# sentence level graph:
(but-91 :ARG1 (s22f / 找出-01 :ARG0 (s22j / individual-person :name (s22jn / name :op1 "金田一")) :ARG1 (individual-person :name (s22xn / name :op1 "须永" :op2 "秀雄") :ARG1-of (identity-91 :ARG2 (真凶))) :instrument (证词 :possessor (女孩)) :aspect performance) :ARG2 (s22l / 逃走-01 :ARG0 (s22x2 / individual-person :name (s22x2n / name :op1 "秀雄")) :aspect performance))

# ::snt 23
# sentence level graph:
(s23p / 参加-01 :ARG0 (s23k / individual-person :name (s23kn / name :op1 "柯南")) :ARG1 (宴会 :ARG1-of (举办-01 :ARG0 (者 :ARG0-of (掌权-01 :place (island :name (s23in / name :op1 "夕闇岛")))))) :purpose (s23t / 调查-01 :ARG1 (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))) :aspect process) :mod (故) :aspect performance)

# ::snt 24
# sentence level graph:
(s24k / 杀-01 :ARG1 (and :op1 (s24h / individual-person :name (s24hn / name :op1 "土田" :op2 "幸惠") :ARG1-of (have-rel-role-91 :ARG2 (s24w / individual-person :name (s24wn / name :op1 "土田" :op2 "文子") :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01)))) :ARG3 (女儿))) :op2 (s24y / individual-person :name (s24yn / name :op1 "水川" :op2 "英二") :ARG1-of (have-rel-role-91 :ARG2 (s24z / individual-person :name (s24zn / name :op1 "水川" :op2 "助吉") :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01)))) :ARG3 (儿子)))) :place (上 :op1 (宴会)) :aspect performance)

# ::snt 25
# sentence level graph:
(but-91 :ARG1 (s25f / 发现-01 :ARG0 (s25k / individual-person :name (s25kn / name :op1 "柯南")) :ARG1 (identity-91 :ARG1 (真凶) :ARG2 (s25m / individual-person :name (s25mn / name :op1 "土田" :op2 "明美") :ARG1-of (have-rel-role-91 :ARG2 (individual-person :name (s25wn / name :op1 "土田" :op2 "文子")) :ARG3 (女儿)))) :temporal (最终 :op1 (s25x / 没有)) :aspect performance) :ARG2 (identity-91 :ARG1 (者 :ARG0-of (s25i / 指使-01 :ARG1 (真凶))) :ARG2 (s25j / individual-person :name (s25jn / name :op1 "浅见" :op2 "京太郎") :ARG1-of (identity-91 :ARG2 (真凶)) :ARG1-of? ) :mod (却)))

# ::snt 26
# sentence level graph:
(s26l / 掳走-01 :ARG0 (s26j / individual-person :name (s26jn / name :op1 "浅见" :op2 "京太郎")) :ARG1 (and :op1 (s26w / individual-person :name (s26wn / name :op1 "土田" :op2 "文子")) :op2 (s26z / individual-person :name (s26zn / name :op1 "水川" :op2 "助吉"))) :temporal (时 :op1 (s26r / 逃走-01 :ARG0 s26j :aspect performance)) :aspect performance)

# ::snt 27
# sentence level graph:
(s27r / 带到-01 :ARG0 (s27rr / individual-person :name (s27rrn / name :op1 "日冲" :op2 "龙平")) :ARG1 (s27j / individual-person :name (s27jn / name :op1 "金田一")) :ARG2 (公馆 :possessor (s27y / individual-person :name (s27yn / name :op1 "三井") :ARG1-of (have-org-role-91 :ARG3 (镇长)))) :mod (便) :temporal (后 :op1 (s27l / 侦破-01 :ARG0 s27j :ARG1 (案件) :aspect performance)) :aspect performance)

# ::snt 28
# sentence level graph:
(but-91 :ARG1 (implicit-predicate) :ARG2 (s28p / 包围-01 :ARG0 (矿工 :mod (便)) :ARG1 (公馆) :temporal (后 :op1 (s28e / 进入-01 :ARG0 (individual-person :name (s28jn / name :op1 "金田一")) :ARG1 公馆 :aspect performance)) :aspect performance))

# ::snt 29
# sentence level graph:
(and :op1 (s29f / 发现-01 :ARG0 (s29j / individual-person :name (s29jn / name :op1 "金田一")) :ARG1 (尸体 :quant 1 :unit (具)) :mod (还) :aspect performance) :op2 (s29c / 声称-01 :ARG0 (人 :ARG2-of (include-91 :ARG1 (and :op1 (individual-person :name (s29rn / name :op1 "日冲" :op2 "龙平")) :op2 (等)))) :ARG1 (identity-91 :ARG1 (者 :ARG0-of (死-01)) :ARG2 (individual-person :name (s29yn / name :op1 "三井") :ARG1-of (have-org-role-91 :ARG3 (镇长)))) :aspect performance))

# ::snt 30
# sentence level graph:
(s30f / 发现-01 :ARG0 (s30p / person :refer-person 3rd :refer-number plural) :ARG1 (s30w / individual-person :name (s30wn / name :op1 "土田" :op2 "文子")) :mod (亦) :aspect performance)

# ::snt 31
# sentence level graph:
(s31r / 揭露-01 :ARG0 (s31j / individual-person :name (s31jn / name :op1 "金田一")) :ARG1 (identity-91 :ARG1 (真凶) :ARG2 (s31x / individual-person :name (s31xn / name :op1 "日冲" :op2 "龙平"))) :temporal (之后) :mod (最后) :aspect performance)

# ::snt 32
# sentence level graph:
(and :op1 (s32k / 困-01 :ARG0 (s32x / individual-person :name (s32xn / name :op1 "日冲" :op2 "龙平")) :ARG1 (人 :ARG2-of (include-91 :ARG1 (and :op1 (individual-person :name (s32jn / name :op1 "金田一")) :op2 (等)))) :ARG2 (中 :op1 (小屋 :mod (炸弹))) :temporal (之后) :mod (随即) :aspect performance) :op2 (s32s / 救出-01 :ARG0 (s32m / individual-person :name (s32mn / name :op1 "鸟羽" :op2 "美鹤")) :ARG1 (person :refer-person 3rd :refer-number plural :same-entity-of? ) :aspect performance))

# ::snt 33
# sentence level graph:
(s33b / 表明-01 :ARG0 (s33x / individual-person :name (s33xn / name :op1 "鸟羽" :op2 "美鹤")) :ARG1 (and :op1 (identity-91 :ARG1 s33x :ARG2 (s33w / individual-person :name (s33wn / name :op1 "鸟羽" :op2 "美悠"))) :op2 (identity-91 :ARG1 s33w :ARG2 (姊姊 :ARG3-of (have-rel-role-91 :ARG2 (individual-person :name (s33mn / name :op1 "鸟羽" :op2 "美佐")))))) :temporal (之后) :mod (其实) :aspect performance)

# ::snt 34
# sentence level graph:
(and :op1 (exist-91 :ARG1 (s34g / 游戏 :mod (此)) :ARG2 (结局 :quant 2 :unit (个)) :aspect state) :op2 (identity-91 :ARG1 (结局 :quant 2 :unit (个)) :ARG2 (and :op1 (结局 :topic (individual-person :name (s34kn / name :op1 "柯南"))) :op2 (结局 :topic (individual-person :name (s34jn / name :op1 "金田一")))) :mod (分别) :aspect state))

# ::snt 35
# sentence level graph:
(s35k / 知道-01 :ARG0 (s35c / individual-person :name (s35cn / name :op1 "柯南")) :ARG1 (identity-91 :ARG1 (island :mod (另) :mod (一个) :name (s35in / name :op1 "夕闇岛") :ARG1-of (所谓-01)) :ARG2 (island :name (s35jn / name :op1 "日暮" :op2 "岛"))) :topic (结局 :topic s35c) :aspect state)

# ::snt 36
# sentence level graph:
(consecutive :op1 (s36l / 来到-01 :ARG0 (s36p / person :refer-person 3rd :refer-number plural) :ARG1 (island :name (s36in / name :op1 "日暮" :op2 "岛")) :reason (s36t / thing :refer-number singular :refer-person 3rd) :aspect performance) :op2 (s36c / 破案-00 :ARG0 s36p :companion (individual-person :name (s36jn / name :op1 "金田一")) :aspect activity))

# ::snt 37
# sentence level graph:
(but-91 :ARG1 (implicit-predicate) :ARG2 (s37k / 杀掉-01 :ARG1 (individual-person :name (s37xn / name :op1 "熊田") :ARG1-of (identity-91 :ARG2 (巡警))) :instrument (炸弹) :mod (却) :temporal (时 :op1 (s37s / 说出-01 :ARG0 (individual-person :name (s37xn2 / name :op1 "熊田")) :ARG1 (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年))))))) :aspect performance)

# ::snt 38
# sentence level graph:
(s38f / 发现-01 :ARG0 (s38p / person :refer-person 3rd :refer-number plural) :ARG1 (炸弹 :quant (大量)) :place (矿坑 :mod (地下)) :mod (还) :aspect performance)

# ::snt 39
# sentence level graph:
(and :op1 (s39h / 合作-01 :ARG0 (s39r / 人 :quant 2)) :op2 (s39f / 发现-01 :ARG0 s39r :ARG1 (identity-91 :ARG1 (真凶) :ARG2 (s39q / individual-person :name (s39qn / name :op1 "久保" :op2 "哲也"))) :aspect performance) :op3 (identity-91 :ARG1 s39q :ARG2 (individual-person :name (s39ln / name :op1 "日冲" :op2 "龙一") :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01 :mod (最高) :place (island :name (s39in / name :op1 "夕闇岛"))))))))

# ::snt 40
# sentence level graph:
(s40j / 击败-01 :ARG0 (s40k / individual-person :name (s40kn / name :op1 "柯南")) :ARG1 (individual-person :name (s40jn / name :op1 "浅见" :op2 "京太郎")) :temporal (之后) :mod (亦) :aspect performance)

# ::snt 41
# sentence level graph:
(s41k / 知道-01 :ARG0 (s41j / individual-person :name (s41jn / name :op1 "金田一")) :ARG1 (identity-91 :ARG1 (岛屿 :ARG1-of (所在-01 :ARG0 (s41p / person :refer-person 3rd :refer-number plural))) :ARG2 (island :name (s41in / name :op1 "日暮" :op2 "岛"))) :topic (结局 :topic s41j) :aspect state)

# ::snt 42
# sentence level graph:
(consecutive :op1 (s42l / 回到-01 :ARG0 (s42p / person :refer-person 3rd :refer-number plural) :ARG1 (island :name (s42in / name :op1 "夕闇岛")) :reason (s42t / thing :refer-number singular :refer-person 3rd) :aspect performance) :op2 (s42c / 破案-00 :ARG0 s42p :companion (individual-person :name (s42kn / name :op1 "柯南")) :aspect activity))

# ::snt 43
# sentence level graph:
(but-91 :ARG1 (implicit-predicate) :ARG2 (s43k / 杀掉-01 :ARG1 (individual-person :name (s43xn / name :op1 "熊田") :ARG1-of (identity-91 :ARG2 (巡警))) :mod (却) :temporal (时 :op1 (s43s / 说出-01 :ARG0 s43x :ARG1 (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))))) :aspect performance))

# ::snt 44
# sentence level graph:
(s44f / 遇到-01 :ARG0 (s44p / person :refer-person 3rd :refer-number plural) :ARG1 (individual-person :name (s44wn / name :op1 "鸟羽" :op2 "美悠")) :mod (还) :aspect performance)

# ::snt 45
# sentence level graph:
(and :op1 (s45h / 合作-01 :ARG0 (s45r / 人 :quant 2)) :op2 (s45f / 发现-01 :ARG0 s45r :ARG1 (identity-91 :ARG1 (真凶) :ARG2 (s45q / individual-person :name (s45qn / name :op1 "久保" :op2 "哲也"))) :aspect performance) :op3 (identity-91 :ARG1 s45q :ARG2 (individual-person :name (s45ln / name :op1 "日冲" :op2 "龙一") :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01 :mod (最高) :place (island :name (s45in / name :op1 "夕闇岛")))))))

# ::snt 46
# sentence level graph:
(but-91 :ARG1 (implicit-predicate) :ARG2 (s46d / 带走-01 :ARG0 (s46r / individual-person :name (s46rn / name :op1 "日冲" :op2 "龙平")) :ARG1 (s46l / individual-person :name (s46ln / name :op1 "日冲" :op2 "龙一")) :mod (却) :aspect performance))

# ::snt 47
# sentence level graph:
(s47j / 击败-01 :ARG0 (s47jj / individual-person :name (s47jn / name :op1 "金田一")) :ARG1 (individual-person :name (s47rn / name :op1 "日冲" :op2 "龙平")) :mod (成功) :temporal (之后) :aspect performance)

# ::snt 48
# sentence level graph:
(and :op1 (s48k / 知道-01 :ARG0 (s48r / 人 :quant 2) :ARG1 (identity-91 :ARG1 (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))) :ARG2 (s48f / 找到-01 :ARG0 (island :name (s48in / name :op1 "夕闇岛")) :ARG1 (金矿))) :temporal (之后) :aspect state) :op2 (s48l / 领导-01 :ARG0 (s48ln / individual-person :name (s48lnn / name :op1 "日冲" :op2 "龙一")) :ARG1 (island :name (s48dn / name :op1 "日暮" :op2 "岛")) :aspect performance) :op3 (s48x / 杀掉-01 :ARG0 (island :name (s48dn2 / name :op1 "日暮" :op2 "岛")) :ARG1 (and :op1 (掌权者 :mod (夕闇岛)) :op2 (居民)) :mod (全部) :aspect performance) :op4 (抢-01 :ARG0 (island :name (s48dn3 / name :op1 "日暮" :op2 "岛")) :ARG1 (金矿) :mod (到手) :aspect performance) :op5 (改为-01 :ARG1 (名称 :possessor (island :name (s48in2 / name :op1 "岛屿")))) :end-state (island :name (s48in3 / name :op1 "夕闇岛")) :aspect performance))

# ::snt 49
# sentence level graph:
(and :op1 (identity-91 :ARG1 (individual-person :name (s49rn / name :op1 "日冲" :op2 "龙平") :ARG2-of (include-91 :ARG1 (and :op1 (s49x / individual-person :name (s49xn / name :op1 "日冲" :op2 "龙平")) :op2 (等)))) :ARG2 (者 :ARG0-of (生还-01 :place (island :name (s49in / name :op1 "夕闇岛")))) :aspect state) :op2 (s49b / 报复-01 :ARG0 (s49p / person :refer-person 3rd :refer-number plural) :ARG1 (人 :ARG2-of (include-91 :ARG1 (and :op1 (individual-person :name (s49ln / name :op1 "日冲" :op2 "龙一")) :op2 (等)))) :manner (方式 :mod (重现-01 :ARG1 (惨剧 :temporal (前 :op1 (temporal-quantity :quant 25 :unit (年)))))) :aspect performance))

# ::snt 50
# sentence level graph:
(have-reason-91 :ARG1 (s50d / 发展-05 :theme (主线 :mod (故事)) :manner (形式 :mod (单线)) :aspect performance) :ARG2 (s50j / 进行-04 :ARG0 (s50g / 游戏 :mod (此)) :manner (形式 :mod (视觉) :mod (小说)) :aspect state))

# ::snt 51
# sentence level graph:
(s51j / 进行-04 :ARG0 (游戏 :quant (大部分)) :manner (形式 :mod (侦查)) :mod (都) :aspect state)

# ::snt 52
# sentence level graph:
(and :op1 (s52n / 需要-02 :ARG0 (s52p / 玩家) :ARG2 (s52s / 选择-01 :ARG0 s52p :ARG1 (指令) :manner (s52t / 触-01 :ARG1 (荧幕) :manner (轻)) :aspect performance)) :op2 (identity-91 :ARG1 (指令) :ARG2 (and :op1 (对话) :op2 (移动) :op3 (调查) :op4 (检查-01 :ARG1 (关键词)) :op5 (指令 :mod (特别))) :mod (分别) :aspect state))

# ::snt 53
# sentence level graph:
(and :op1 (s53l / 让-02 :ARG0 (指令 :mod (对话)) :ARG1 (s53p / 玩家) :ARG2 (沟通-01 :ARG0 s53p :ARG1 (角色 :mod (不同)) :aspect performance) :aspect state) :op2 (s53g / 获取-01 :ARG0 s53p :ARG1 (or :op1 (信息 :mod (一定)) :op2 (意见)) :aspect performance))

# ::snt 54
# sentence level graph:
(s54l / 让-02 :ARG0 (指令 :mod (移动)) :ARG1 (玩家) :ARG2 (s54m / 移动-01 :ARG0 玩家 :goal (地点 :mod (不同)) :aspect activity) :aspect state)

# ::snt 55
# sentence level graph:
(s55l / 让-02 :ARG0 (指令 :mod (调查)) :ARG1 (玩家) :ARG2 (s55d / 调查-01 :ARG0 玩家 :ARG1 (事物 :ARG1-of (可疑-01 :aspect state)) :place (地 :ARG1-of (所在-01 :ARG0 玩家)) :aspect activity) :aspect state)

# ::snt 56
# sentence level graph:
(and :op1 (s56l / 让-02 :ARG0 (指令 :mod (检查-01 :ARG1 (关键词))) :ARG1 (玩家) :ARG2 (s56j / 检查-01 :ARG0 玩家 :ARG1 (关键词 :ARG1-of (得-01 :ARG0 玩家)) :aspect activity) :aspect state) :op2 (identity-91 :ARG1 (关键词 :ARG1-of (得-01 :ARG0 玩家)) :ARG2 (and :op1 (证据) :op2 (证言) :op3 (证人))))

# ::snt 57
# sentence level graph:
(identity-91 :ARG1 (指令 :mod (特别)) :ARG2 (or :op1 (指令 :mod (启动-01 :ARG1 (对决-01 :ARG0 (主角) :ARG1 (真凶)))) :op2 (使用-01 :ARG1 (徽章 :mod (通信)))) :aspect state)

# ::snt 58
# sentence level graph:
(and :op1 (s58u / 使用-01 :ARG0 (s58g / 游戏 :mod (此)) :ARG1 (系统 :mod (关键词)) :aspect performance) :op2 (s58l / 让-02 :ARG0 s58g :ARG1 (玩家) :ARG2 (s58c / 检查-01 :ARG0 玩家 :ARG1 (关键词 :ARG1-of (得-01 :ARG0 玩家))) :aspect state) :op3 (s58d / 得出-01 :ARG0 (玩家) :ARG1 (关键词 :quant 1 :unit (个) :mod (新)) :purpose? ) )

# ::snt 59
# sentence level graph:
(and :op1 (s59b / 包含-01 :ARG0 (s59g / 游戏 :mod (此)) :ARG1 (调查 :quant 3 :unit (种) :mod (特殊)) :mod (还) :aspect state) :op2 (identity-91 :ARG1 (调查 :quant 3 :unit (种) :mod (特殊)) :ARG2 (and :op1 (调查-01 :instrument (俯视图)) :op2 (调查-01 :instrument (3D)) :op3 (调查-01 :instrument (笔记))) :mod (分别) :aspect state))

# ::snt 60
# sentence level graph:
(identity-91 :ARG1 (调查-01 :instrument (俯视图)) :ARG2 (s60l / 利用-01 :ARG0 (s60p / 调查-01 :instrument (俯视图)) :ARG1 (地 :ARG1-of (所在-01 :ARG0 (and :op1 (人) :op2 (物) :mod (不同)))) :temporal (时 :op1 (发生-01 :ARG1 (凶案))) :aspect activity) :aspect state)

# ::snt 61
# sentence level graph:
(and :op1 (identity-91 :ARG1 (调查-01 :instrument (3D)) :ARG2 (显示-01 :ARG1 (证物) :manner (形式 :mod (立体))) :aspect state) :op2 (s61l / 让-02 :ARG0 (游戏 :mod (此)) :ARG1 (玩家) :ARG2 (检查-01 :ARG0 玩家 :ARG1 (部分 :part-of (证物 :mod (每个)))) :aspect state))

# ::snt 62
# sentence level graph:
(identity-91 :ARG1 (调查-01 :instrument (笔记)) :ARG2 (and :op1 (检查-01 :ARG1 (物品)) :op2 (填写-01 :ARG1 (答案))) :aspect state)

# ::snt 63
# sentence level graph:
(s63j / 进入-01 :ARG0 (游戏) :ARG1 (阶段 :temporal-of (解决-01)) :temporal (后 :op1 (s63u / 使用-01 :ARG0 (玩家) :ARG1 (指令 :mod (特别)) :aspect performance)) :mod (就) :aspect performance)

# ::snt 64
# sentence level graph:
(s64f / 分为-01 :ARG1 (阶段 :temporal-of (解决-01)) :ARG2 (and :op1 (图 :mod (概念) :topic (组织)) :op2 (s64d / 对峙-01 :ARG1 (犯人))) :quant 2 :aspect state)

# ::snt 65
# sentence level graph:
(s65n / 需要-02 :ARG0 (玩家) :ARG2 (s65p / 放置-01 :ARG0 玩家 :ARG1 (关键词 :mod (不同)) :ARG2 (位置 :mod (不同) :part-of (图 :mod (概念) :topic (组织)))) :aspect state)

# ::snt 66
# sentence level graph:
(s66n / 需要-02 :ARG0 (玩家) :ARG2 (consecutive :op1 (s66c / 出示-01 :ARG0 玩家 :ARG1 (证物 :mod (不同))) :op2 (s66r / 反驳-01 :ARG0 玩家 :ARG1 (自辩 :possessor (犯人))))  :place (中 :op1 (对峙-01 :ARG1 (犯人))) :aspect state)

# ::snt 67
# sentence level graph:
(s67d / 扣减-00 :ARG1 (条 :mod (生命) :possessor (玩家)) :temporal (时 :op1 (s67c / 出示-01 :ARG0 玩家 :ARG1 (关键词 :mod (错误)) :aspect performance)) :mod (就) :aspect performance)

# ::snt 68
# sentence level graph:
(have-condition-91 :ARG1 (s68e / 结束-01 :ARG1 (游戏) :aspect process) :ARG2 (s68x / 下降-02 :ARG0 (条 :mod (生命)) :ARG1 (零) :aspect performance))

# ::snt 69
# sentence level graph:
(s69a / 附设-00 :ARG0 (s69g / 游戏 :mod (此)) :ARG1 (游戏 :mod (小) :quant (不少) :ARG0-of (s69b / 包括-01 :ARG1 (and :op1 (游戏 :topic (足球)) :op2 (游戏 :topic (滑板)) :op3 (游戏 :topic (拆除-01 :ARG1 (炸弹 :mod (定时)))) :op4 (游戏 :topic (解除-01 :ARG1 (锁)))))) :mod (亦) :aspect performance)

# ::snt 70
# sentence level graph:
(identity-91 :ARG1 (游戏 :topic (足球)) :ARG2 (s70c / 控制-01 :ARG1 (individual-person :name (s70kn / name :op1 "柯南")) :ARG2 (踢-01 :ARG1 (足球) :goal (上 :op1 (标靶)) :result (得分-01 :ARG0 柯南)) :temporal (内 :op1 (时间 :mod (一定))) :aspect activity) :aspect state)

# ::snt 71
# sentence level graph:
(identity-91 :ARG1 (游戏 :topic (滑板)) :ARG2 (s71c / 控制-01 :ARG1 (individual-person :name (s71kn / name :op1 "柯南")) :ARG2 (consecutive :op1 (避过-01 :ARG0 柯南 :ARG1 (障碍物)) :op2 (到达-01 :ARG0 柯南 :ARG1 (终点) :mod (尽快))) :aspect activity) :aspect state)

# ::snt 72
# sentence level graph:
(identity-91 :ARG1 (游戏 :topic (拆除-01 :ARG1 (s72b / 炸弹 :mod (定时)))) :ARG2 (s72d / 拆除-01 :ARG1 s72b :temporal (内 :op1 (时间 :mod (一定))) :aspect activity) :aspect state)

# ::snt 73
# sentence level graph:
(identity-91 :ARG1 (游戏 :topic (解除-01 :ARG1 (锁))) :ARG2 (s73r / 重组-01 :ARG1 (轨道) :purpose (到达-01 :ARG0 (球) :ARG1 (终点) :manner (通过-01 :ARG1 (轨道)) :purpose (解除-01 :ARG1 (锁)))) :aspect state)

# ::snt 74
# sentence level graph:
(and :op1 (s74a / 宣布-01 :ARG0 (s74c / company :name (s74cn / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 ".")) :ARG1 (s74g / 游戏 :mod (此) :ARG1-of? ) :temporal (date-entity :year 2008 :month 11 :day 28) :aspect performance) :op2 (s74b / 表示-01 :ARG0 s74c :ARG1 (and :op1 (identity-91 :ARG1 s74g :ARG2 (游戏 :mod (冒险) :mod (解谜) :medium (product :name (s74pn / name :op1 "任天堂" :op2 "DS")))) :op2 (s74p / 发布-01 :ARG1 s74g :temporal (date-entity :year 2009 :month 2 :day 5) :aspect performance) :op3 (identity-91 :ARG1 (价格 :possessor s74g) :ARG2 (monetary-quantity :quant 5040 :unit (円) :mod (含税))) ) :aspect performance))

# ::snt 75
# sentence level graph:
(identity-91 :ARG1 (s75g / 游戏 :mod (此)) :ARG2 (游戏 :medium (product :name (s75pn / name :op1 "NDS")) :ARG1-of (s75h / 合作-01 :ARG0 (and :op1 (individual-person :name (s75kn / name :op1 "江户川" :op2 "柯南")) :op2 (individual-person :name (s75jn / name :op1 "金田一一"))) :ord (ordinal-entity :value 1) :aspect performance)) :aspect state)

# ::snt 76
# sentence level graph:
(identity-91 :ARG1 (s76g / 游戏 :mod (此)) :ARG2 (游戏 :mod (纪念) :topic (周年 :quant 50 :ARG1-of (创刊-01 :ARG1 (and :op1 (magazine :name (s76n1 / name :op1 "周刊" :op2 "少年" :op3 "Sunday")) :op2 (magazine :name (s76n2 / name :op1 "周刊" :op2 "少年" :op3 "Magazine")))))) :mod (亦) :aspect state)

# ::snt 77
# sentence level graph:
(s77b / 不错-01 :ARG0 (销量 :possessor (s77g / 游戏 :mod (此))) :aspect state)

# ::snt 78
# sentence level graph:
(identity-91 :ARG1 (s78s / 售出-01 :ARG0 (s78g / 游戏 :mod (此)) :ARG1 (游戏 :quant 24470 :unit (套)) :temporal (中 :op1 (星期 :quant 1 :unit (个) :mod (那个))) :temporal (后 :op1 (s78p / 发布-01 :ARG1 s78g :aspect performance)) :aspect performance) :ARG2 (游戏 :mod (销量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6)))) :aspect state)

# ::snt 79
# sentence level graph:
(and :op1 (s79d / 下降-02 :ARG0 (销量 :possessor (s79g / 游戏 :mod (此))) :ARG1 (游戏 :quant 13753 :unit (套)) :temporal (中 :op1 (星期 :mod (接着) :quant 1 :unit (个))) :aspect performance) :op2 (s79r / 排行-01 :ARG0 s79g :ARG1 (ordinal-entity :value 16) :aspect state))

# ::snt 80
# sentence level graph:
(identity-91 :ARG1 (s80s / 售出-01 :ARG0 (s80g / 游戏 :mod (此)) :ARG1 (游戏 :quant 19973 :unit (套)) :temporal (中 :op1 (星期 :ord (ordinal-entity :value 2) :temporal (date-entity :year 2009 :month 2))) :aspect performance) :ARG2 (游戏 :mod (销量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6)))) :aspect state)

# ::snt 81
# sentence level graph:
(s81s / 售出-01 :ARG0 (s81g / 游戏 :mod (此)) :ARG1 (游戏 :quant 73929 :unit (套)) :place (country :name (s81j / name :op1 "日本")) :mod (已) :temporal (截至 :op1 (date-entity :year 2009 :month 12 :day 21)) :aspect performance)

# ::snt 82
# sentence level graph:
(s82s / 售出-01 :ARG0 (s82g / 游戏 :mod (此)) :ARG1 (逾-01 :ARG1 (游戏 :quant 80000 :unit (套))) :place (country :name (s82j / name :op1 "日本")) :mod (已) :temporal (截至 :op1 (date-entity :year 2013 :month 7 :day 6)) :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1d :overlap s1f)
               (document-creation-time :before s1d)
               (s3l :overlap s2a)
               (document-creation-time :before s3l)
               (s4e :before s3l)
               (s5k :before s4e)
               (s6f :before s5k)
               (s7f :before s6f)
               (s8l :before s7f)
               (s10c :before s8l)
               (s11k :before s10c)
               (s12f :before s11k)
               (s13b :before s12f)
               (s14a :before s13b)
               (s15b :before s14a)
               (s16f :before s15b)
               (s17g :before s16f)
               (s18f :before s17g)
               (s19f :before s18f)
               (s20f :before s19f)
               (s21f :before s20f)
               (s22f :before s21f)
               (s23p :before s22f)
               (s24k :before s23p)
               (s25f :before s24k)
               (s26l :before s25f)
               (s27r :before s26l)
               (s28p :before s27r)
               (s29f :before s28p)
               (s30f :before s29f)
               (s31r :before s30f)
               (s32k :before s31r)
               (s33b :before s32k)
               (s35k :before s33b)
               (s36l :before s35k)
               (s37k :before s36l)
               (s38f :before s37k)
               (s39f :before s38f)
               (s40j :before s39f)
               (s41k :before s40j)
               (s42l :before s41k)
               (s43k :before s42l)
               (s44f :before s43k)
               (s45f :before s44f)
               (s46d :before s45f)
               (s47j :before s46d)
               (s48k :before s47j)
               (s49b :before s48k)
               (s50j :overlap s49b)
               (document-creation-time :overlap s50j)
               (document-creation-time :overlap s51j)
               (document-creation-time :overlap s52n)
               (document-creation-time :overlap s53l)
               (document-creation-time :overlap s54l)
               (document-creation-time :overlap s55l)
               (document-creation-time :overlap s56l)
               (document-creation-time :overlap s58u)
               (document-creation-time :overlap s59b)
               (document-creation-time :overlap s60l)
               (document-creation-time :overlap s61l)
               (document-creation-time :overlap s63j)
               (document-creation-time :overlap s64f)
               (document-creation-time :overlap s65n)
               (document-creation-time :overlap s66n)
               (document-creation-time :overlap s67c)
               (document-creation-time :overlap s68e)
               (document-creation-time :overlap s69a)
               (document-creation-time :overlap s70c)
               (document-creation-time :overlap s71c)
               (document-creation-time :overlap s72d)
               (document-creation-time :overlap s73r)
               (document-creation-time :before s74a)
               (s74a :overlap (date-entity :year 2008 :month 11 :day 28))
               (document-creation-time :before s74p)
               (s74p :overlap (date-entity :year 2009 :month 2 :day 5))
               (document-creation-time :before s78s)
               (document-creation-time :before s80s)
               (s80s :overlap (date-entity :year 2009 :month 2))
               (document-creation-time :before s81s)
               (s81s :overlap (date-entity :year 2009 :month 12 :day 21))
               (document-creation-time :before s82s)
               (s82s :overlap (date-entity :year 2013 :month 7 :day 6)))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1k)
            (author :full-affirmative s3l)
            (author :full-affirmative s3t)
            (author :full-affirmative s4e)
            (author :full-affirmative s4d)
            (author :full-affirmative s4h)
            (author :full-affirmative s4f)
            (author :full-affirmative s5k)
            (author :full-affirmative s6f)
            (author :full-affirmative s7f)
            (author :full-affirmative s8l)
            (author :full-affirmative s8e)
            (author :full-affirmative s10c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c)
            (author :full-affirmative s12f)
            (author :full-affirmative s13b)
            (author :full-affirmative s14a)
            (author :full-affirmative s14j)
            (author :full-affirmative s15b)
            (author :full-affirmative s16f)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s18f)
            (author :full-affirmative s19f)
            (author :full-affirmative s20f)
            (author :full-affirmative s20l)
            (author :full-affirmative s21f)
            (author :full-affirmative s21c)
            (author :full-affirmative s22f)
            (author :full-affirmative s22l)
            (author :full-affirmative s23p)
            (author :full-affirmative s23t)
            (author :full-affirmative s24k)
            (author :full-affirmative s25f)
            (author :full-affirmative s26l)
            (author :full-affirmative s26r)
            (author :full-affirmative s27r)
            (author :full-affirmative s28p)
            (author :full-affirmative s29f)
            (author :full-affirmative s29c)
            (author :full-affirmative s30f)
            (author :full-affirmative s31r)
            (author :full-affirmative s32k)
            (author :full-affirmative s32s)
            (author :full-affirmative s33b)
            (author :full-affirmative s35k)
            (author :full-affirmative s36l)
            (author :full-affirmative s36c)
            (author :full-affirmative s37k)
            (author :full-affirmative s38f)
            (author :full-affirmative s39f)
            (author :full-affirmative s40j)
            (author :full-affirmative s41k)
            (author :full-affirmative s42l)
            (author :full-affirmative s42c)
            (author :full-affirmative s43k)
            (author :full-affirmative s44f)
            (author :full-affirmative s45f)
            (author :full-affirmative s46d)
            (author :full-affirmative s47j)
            (author :full-affirmative s48k)
            (author :full-affirmative s49b)
            (author :full-affirmative s50j)
            (author :full-affirmative s50d)
            (author :full-affirmative s51j)
            (author :full-affirmative s52n)
            (author :full-affirmative s52s)
            (author :full-affirmative s52t)
            (author :neutral-affirmative s53l)
            (author :neutral-affirmative s53g)
            (author :neutral-affirmative s54l)
            (author :full-affirmative s54m)
            (author :neutral-affirmative s55l)
            (author :full-affirmative s55d)
            (author :neutral-affirmative s56l)
            (author :full-affirmative s56j)
            (author :full-affirmative s58u)
            (author :neutral-affirmative s58l)
            (author :full-affirmative s58c)
            (author :neutral-affirmative s58d)
            (author :full-affirmative s59b)
            (author :full-affirmative s60l)
            (author :full-affirmative s61l)
            (author :full-affirmative s63j)
            (author :full-affirmative s63u)
            (author :full-affirmative s64f)
            (author :full-affirmative s64d)
            (author :full-affirmative s65n)
            (author :full-affirmative s65p)
            (author :full-affirmative s66n)
            (author :full-affirmative s66c)
            (author :full-affirmative s66r)
            (author :full-affirmative s67c)
            (author :full-affirmative s67d)
            (author :full-affirmative s68e)
            (author :full-affirmative s68x)
            (author :full-affirmative s69a)
            (author :full-affirmative s69b)
            (author :full-affirmative s70c)
            (author :full-affirmative s71c)
            (author :full-affirmative s72d)
            (author :full-affirmative s73r)
            (author :full-affirmative s74a)
            (author :full-affirmative s74b)
            (author :full-affirmative s74p)
            (author :full-affirmative s77b)
            (author :full-affirmative s78s)
            (author :full-affirmative s78p)
            (author :full-affirmative s79d)
            (author :full-affirmative s79r)
            (author :full-affirmative s80s)
            (author :full-affirmative s81s)
            (author :full-affirmative s82s))
    :coref ((s1y :same-entity s2g)
            (s2g :same-entity s34g)
            (s34g :same-entity s50g)
            (s50g :same-entity s58g)
            (s58g :same-entity s59g)
            (s59g :same-entity s69g)
            (s69g :same-entity s74g)
            (s74g :same-entity s75g)
            (s75g :same-entity s76g)
            (s76g :same-entity s77g)
            (s77g :same-entity s78g)
            (s78g :same-entity s79g)
            (s79g :same-entity s80g)
            (s80g :same-entity s81g)
            (s81g :same-entity s82g)
            (s3k :same-entity s7k0)
            (s7k0 :same-entity s10k)
            (s10k :same-entity s14k)
            (s14k :same-entity s16k)
            (s16k :same-entity s18k)
            (s18k :same-entity s19k)
            (s19k :same-entity s20k)
            (s20k :same-entity s23k)
            (s23k :same-entity s25k)
            (s25k :same-entity s35c)
            (s35c :same-entity s40k)
            (s40k :same-entity s42k)
            (s2j :same-entity s4j)
            (s4j :same-entity s5j)
            (s5j :same-entity s6j)
            (s6j :same-entity s8j)
            (s8j :same-entity s9j)
            (s9j :same-entity s12j)
            (s12j :same-entity s14jj)
            (s14jj :same-entity s21j)
            (s21j :same-entity s22j)
            (s22j :same-entity s27j)
            (s27j :same-entity s28e)
            (s28e :same-entity s29j)
            (s29j :same-entity s30p)
            (s31j :same-entity s32jn)
            (s32x :same-entity s33x)
            (s12x :same-entity s32m)
            (s13x :same-entity s33x)
            (s10p :same-entity s36p)
            (s36p :same-entity s38p)
            (s38p :same-entity s41p)
            (s41p :same-entity s42p)
            (s42p :same-entity s44p)
            (s44p :same-entity s49p)
            (s36l :same-event s36c)
            (s42l :same-event s42c)
            (s35k :same-event s36t)
            (s41k :same-event s42t)
            (s12x :same-entity s33x)
            (s25m :same-entity s25m)
            (s4q :same-entity s7k)
            (s7k :same-entity s26w)
            (s26w :same-entity s30w)
            (s30w :same-entity s48w)
            (s4z :same-entity s9x))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1g / game
        :name (s1n / name
            :op1 "《"
            :op2 "名"
            :op3 "侦探"
            :op4 "柯南"
            :op5 "&"
            :op6 "金田一"
            :op7 "少年"
            :op8 "之"
            :op9 "事件簿"
            :op10 "两"
            :op11 "大名"
            :op12 "侦探"
            :op13 "的"
            :op14 "相逢"
            :op15 "》"))
    :ARG2 (s1x / 游戏
        :quant 1
        :unit (s1x2 / 款)
        :ARG1-of (s1x3 / 开发-01
            :ARG0 (s1c2 / company
                :name (s1n3 / name
                    :op1 "南梦宫"
                    :op2 "万代"
                    :op3 "游戏"))
            :aspect performance)
        :ARG1-of (s1x4 / 发布-01
            :temporal (s1d2 / date-entity
                :year 2009
                :month 2
                :day 5)
            :place (s1c3 / country
                :name (s1n4 / name
                    :op1 "日本"))
            :aspect performance)
        :medium (s1p / product
            :name (s1n2 / name
                :op1 "任天堂"
                :op2 "DS")))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2x / 作为-02
    :ARG0 (s2a / and
        :op1 (s2i2 / individual-person
            :name (s2n / name
                :op1 "江户川"
                :op2 "柯南"))
        :op2 (s2i3 / individual-person
            :name (s2n2 / name
                :op1 "金田一")))
    :ARG1 (s2x2 / 主角)
    :ARG2 (s2x3 / 章节
        :mod (s2x4 / 每个)
        :part (s2x5 / 游戏
            :mod (s2x6 / 此)))
    :manner (s2x7 / 交替-01
        :ARG0 s2a
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x / 来到-01
    :ARG0 (s3x8 / 一行人
        :ARG2-of (s3i5 / include-91
            :ARG1 (s3a / and
                :op1 (s3i6 / individual-person
                    :name (s3n2 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s3i7 / individual-person
                    :name (s3n3 / name
                        :op1 "毛利"
                        :op2 "兰"))
                :op3 (s3i8 / individual-person
                    :name (s3n4 / name
                        :op1 "毛利"
                        :op2 "小五郎"))
                :op4 (s3i9 / individual-person
                    :name (s3n5 / name
                        :op1 "阿笠"
                        :op2 "博士"))
                :op5 (s3x9 / 等))
            :aspect state))
    :ARG1 (s3i2 / island
        :name (s3n / name
            :op1 "夕闇岛")
        :ARG1-of (s3i3 / identity-91
            :ARG2 (s3x3 / 胜地
                :place-of (s3x4 / 旅游-01
                    :aspect process))
            :aspect state))
    :purpose (s3x2 / 调查-01
        :ARG0 s3x8
        :ARG1 (s3x5 / 神隐
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3x6 / 现象
                    :mod (s3x7 / 不可思义))))
        :aspect performance)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4x / 遇上-01
        :ARG0 (s4p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4i5 / individual-person
            :name (s4n3 / name
                :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4x2 / 决定-01
        :ARG0 s4p
        :ARG1 (s4x3 / 协助-02
            :ARG0 s4p
            :ARG1 s4i5
            :ARG2 (s4x4 / 寻找-01
                :ARG1 (s4a / and
                    :op1 (s4i2 / individual-person
                        :name (s4n / name
                            :op1 "金田一"))
                    :op2 (s4i3 / individual-person
                        :name (s4n2 / name
                            :op1 "剑持勇")
                        :ARG1-of (s4i4 / identity-91
                            :ARG2 (s4x5 / 刑事)))
                    :ARG0-of (s4x6 / 神隐-00
                        :aspect performance))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 杀-01
        :ARG1 (s5i2 / individual-person
            :name (s5n / name
                :op1 "鸟羽"
                :op2 "美佐")
            :ARG1-of (s5h / have-rel-role-91
                :ARG2 (s5i5 / individual-person
                    :name (s5n2 / name
                        :op1 "金田一"))
                :ARG3 (s5x2 / 同学
                    :temporal (s5x3 / 中学))))
        :temporal (s5x4 / 期间
            :op1 (s5x5 / 寻找-01
                :ARG1 s5i5
                :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 发现-01
    :ARG0 (s6p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6x2 / 事件
        :quant (s6x4 / 很多)
        :ARG0-of (s6x5 / 奇怪-01
            :aspect state)
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6e / event
                :name (s6n / name
                    :op1 "另"
                    :op2 "一个"
                    :op3 "夕闇岛")
                :ARG1-of (s6x9 / 描述-01
                    :ARG0 (s6i3 / individual-person
                        :name (s6n2 / name
                            :op1 "金田一"))
                    :aspect state))
            :ARG2 (s6x6 / 惨剧
                :temporal (s6x10 / 前
                    :op1 (s6t / temporal-quantity
                        :quant 25
                        :unit (s6x11 / 年))))
            :ARG3 (s6x7 / 事件
                :ARG1-of (s6i4 / identity-91
                    :ARG2 (s6x12 / 自杀-01
                        :ARG0 (s6i5 / individual-person
                            :name (s6n3 / name
                                :op1 "一之濑"
                                :op2 "惠一"))
                        :aspect performance)))
            :ARG4 (s6x8 / 等)
            :aspect state))
    :temporal (s6x3 / 调查-01
        :ARG0 s6p
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 找出-01
        :ARG0 (s7i3 / individual-person
            :name (s7n / name
                :op1 "柯南"))
        :ARG1 (s7x2 / 真凶
            :ARG1-of (s7i4 / identity-91
                :ARG2 (s7i5 / individual-person
                    :name (s7n2 / name
                        :op1 "滨田"
                        :op2 "凉子"))
                :aspect state))
        :temporal (s7x3 / 最终)
        :mod (s7x4 / 成功)
        :aspect performance)
    :op2 (s7i2 / identity-91
        :ARG1 (s7x5 / 身份
            :possessor s7i4
            :ARG0-of (s7x6 / 真实-01
                :aspect state))
        :ARG2 (s7i6 / individual-person
            :name (s7n3 / name
                :op1 "一之濑"
                :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7i7 / individual-person
                    :name (s7n4 / name
                        :op1 "惠一"))
                :ARG3 (s7x7 / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8x / 来到-01
    :ARG0 (s8i2 / individual-person
        :name (s8n / name
            :op1 "金田一"))
    :ARG1 (s8i3 / island
        :name (s8n2 / name
            :op1 "夕闇岛"))
    :reason (s8x2 / 邀请-01
        :ARG0 (s8i4 / individual-person
            :name (s8n3 / name
                :op1 "鸟羽"
                :op2 "美佐"))
        :ARG1 s8i2
        :ARG2 (s8x3 / 来-01
            :ARG0 s8i2
            :ARG1 s8i3
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 发现-01
        :ARG0 (s9a / and
            :op1 (s9i2 / individual-person
                :name (s9n / name
                    :op1 "金田一"))
            :op2 (s9i3 / individual-person
                :name (s9n2 / name
                    :op1 "剑持"))
            :ARG0-of (s9x8 / 神隐-00
                :aspect performance))
        :ARG1 (s9h / have-location-91
            :ARG1 s9a
            :ARG2 (s9x2 / 岛屿
                :quant 1
                :unit (s9x3 / 个)
                :ARG0-of (s9x4 / 看似-01
                    :ARG1 (s9i4 / island
                        :name (s9n3 / name
                            :op1 "夕闇岛")
                        :temporal (s9x5 / 前
                            :op1 (s9t / temporal-quantity
                                :quant 25
                                :unit (s9x6 / 年)))
                        :ARG0-of (s9x7 / 即-02
                            :ARG2 (s9i6 / island
                                :name (s9n5 / name
                                    :op1 "另"
                                    :op2 "一个"
                                    :op3 "夕闇岛"))
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s9x9 / 却)))

# ::snt 10
# sentence level graph:
(s10x / 通信-00
    :ARG0 (s10p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG2 (s10i2 / individual-person
        :name (s10n / name
            :op1 "柯南"))
    :instrument (s10x4 / 徽章
        :mod (s10x5 / 通信-01
            :aspect process)
        :mod (s10x6 / 侦探)
        :ARG1-of (s10x7 / 捡回-01
            :ARG0 s10p
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11x / 杀-01
        :ARG1 (s11x3 / 男子
            :quant 1
            :unit (s11x4 / 名))
        :place (s11x5 / 图书馆)
        :temporal (s11x6 / 之后)
        :aspect performance)
    :op2 (s11x2 / 声称-01
        :ARG0 (s11x7 / 人
            :place (s11x8 / 岛上))
        :ARG1 (s11i2 / identity-91
            :ARG1 (s11x10 / 人
                :mod (s11x11 / 那)
                :unit (s11x12 / 个))
            :ARG2 (s11i3 / individual-person
                :name (s11n / name
                    :op1 "一之濑"
                    :op2 "惠一")
                :ARG1-of (s11i4 / identity-91
                    :ARG2 (s11x13 / 者
                        :ARG0-of (s11x14 / 掌权-01
                            :place (s11x15 / 岛上)
                            :aspect state))
                    :aspect state))
            :aspect state)
        :mod (s11x9 / 都)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12x / 发现-01
    :ARG0 (s12i2 / individual-person
        :name (s12n / name
            :op1 "金田一"))
    :ARG1 (s12i3 / identity-91
        :ARG1 (s12x2 / 真凶)
        :ARG2 (s12i4 / individual-person
            :ARG0-of (s12x3 / 声称-01
                :ARG1 (s12i5 / individual-person
                    :name (s12n2 / name
                        :op1 "鸟羽"
                        :op2 "美鹤")
                    :ARG1-of (s12i6 / identity-91
                        :ARG2 (s12x4 / 母亲
                            :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12i7 / individual-person
                                    :name (s12n3 / name
                                        :op1 "鸟羽"
                                        :op2 "美佐"))))
                        :aspect state))
                :aspect state))
        :aspect state)
    :manner (s12x5 / 调查-01
        :ARG0 s12i2
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13x / 带走-01
        :ARG0 (s13i2 / individual-person
            :name (s13n / name
                :op1 "日冲龙平")
            :ARG1-of (s13i4 / identity-91
                :ARG2 (s13x3 / 领袖
                    :mod (s13x4 / 矿工))
                :aspect state))
        :ARG1 (s13i3 / individual-person
            :name (s13n2 / name
                :op1 "美鹤"))
        :temporal (s13x2 / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 袭击-01
    :ARG1 (s14i2 / island
        :name (s14n / name
            :op1 "夕闇岛")
        :ARG1-of (s14x6 / 所在-01
            :ARG0 (s14i4 / individual-person
                :name (s14n3 / name
                    :op1 "柯南"))
            :aspect state))
    :instrument (s14x2 / 炸弹)
    :manner (s14x3 / 接连-01)
    :temporal (s14x5 / 破解-01
        :ARG0 (s14i3 / individual-person
            :name (s14n2 / name
                :op1 "金田一"))
        :ARG1 (s14x4 / 案件)
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15x / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15x2 / 轮船)
        :op2 (s15x3 / 餐厅
            :place (s15x5 / 海上))
        :op3 (s15x4 / 馆
            :topic (s15x7 / 数据
                :mod (s15x8 / 乡土))))
    :quant (s15x9 / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16x / 发现-01
    :ARG0 (s16i2 / individual-person
        :name (s16n / name
            :op1 "柯南"))
    :ARG1 (s16x2 / 矿坑
        :quant 1
        :unit (s16x3 / 个)
        :ARG1-of (s16x4 / 废弃-01
            :aspect state))
    :place (s16x5 / 下
        :op1 (s16x6 / 馆
            :topic (s16x7 / 资料
                :mod (s16x8 / 乡土))
            :ARG1-of (s16x9 / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 神隐-00
    :ARG0 (s17x2 / 团
        :part (s17x3 / 侦探
            :mod (s17x4 / 少年)))
    :temporal (s17x5 / 当晚)
    :temporal (s17x6 / 调查-01
        :ARG0 s17x2
        :ARG1 (s17x8 / 矿坑
            :ARG1-of (s17x9 / 废弃-01
                :aspect performance))
        :aspect activity)
    :mod (s17x7 / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "柯南"))
        :ARG1 (s18x4 / 尸体
            :possessor (s18a2 / and
                :op1 (s18i3 / individual-person
                    :name (s18n2 / name
                        :op1 "箍"
                        :op2 "山彻")
                    :ARG1-of (s18i5 / identity-91
                        :ARG2 (s18x5 / 记者
                            :ARG0-of (s18x6 / 调查-01
                                :ARG1 (s18x7 / 惨剧
                                    :temporal (s18x8 / 前
                                        :op1 (s18t / temporal-quantity
                                            :unit (s18x9 / 年)
                                            :quant 25)))
                                :aspect activity))))
                :op2 (s18i4 / individual-person
                    :name (s18n3 / name
                        :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91
                        :ARG2 s18i3
                        :ARG3 (s18x10 / 导师)))))
        :mod (s18x2 / 接连)
        :temporal (s18x3 / 之后)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18x11 / 附近
            :op1 s18x4)
        :ARG2 (s18x12 / 炸弹)
        :mod (s18x13 / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19x / 发现-01
    :ARG0 (s19i2 / individual-person
        :name (s19n / name
            :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19x4 / 事件
            :ARG1-of (s19i3 / identity-91
                :ARG2 (s19x6 / 袭击-01
                    :instrument (s19x7 / 炸弹)
                    :aspect performance)
                :aspect state))
        :ARG2 (s19x5 / 犯人
            :quant 2
            :unit (s19x8 / 个)
            :ARG1-of (s19i4 / identity-91
                :ARG2 (s19a / and
                    :op1 (s19x9 / 真凶)
                    :op2 (s19x10 / 者
                        :ARG0-of (s19x11 / 抄袭-01
                            :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19x2 / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20x / 找出-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "柯南"))
        :ARG1 (s20x4 / 者
            :ARG0-of (s20x5 / 抄袭-01
                :aspect performance)
            :ARG1-of (s20i3 / identity-91
                :ARG2 (s20i4 / individual-person
                    :name (s20n2 / name
                        :op1 "仓本"
                        :op2 "高史")
                    :ARG1-of (s20h2 / have-rel-role-91
                        :ARG2 (s20i7 / individual-person
                            :name (s20n3 / name
                                :op1 "木本"
                                :op2 "阳司")
                            :ARG1-of (s20x7 / 者
                                :ARG0-of (s20x8 / 掌权-01
                                    :aspect state
                                    :place (s20x9 / 上
                                        :op1 (s20x10 / 岛屿)))))
                        :ARG3 (s20x6 / 秘书)))
                :aspect state))
        :temporal (s20x3 / 最终)
        :aspect performance)
    :ARG2 (s20x2 / 掳走-01
        :ARG0 (s20x12 / 真凶
            :mod (s20x13 / 袭击-01
                :instrument (s20x14 / 炸弹)
                :aspect performance))
        :ARG1 s20i7
        :temporal (s20x11 / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 发现-01
        :ARG0 (s21i2 / individual-person
            :name (s21n / name
                :op1 "金田一"))
        :ARG1 (s21x3 / 女孩
            :ARG0-of (s21x4 / 失忆-00
                :reason (s21x5 / 目睹-01
                    :ARG0 s21x3
                    :ARG1 (s21x9 / 事件
                        :ARG1-of (s21i3 / identity-91
                            :ARG2 (s21x10 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect state)
                :aspect state)
            :quant 1
            :unit (s21x6 / 个))
        :place (s21x7 / 上
            :op1 (s21x8 / 海滩))
        :temporal (s21x11 / 后
            :op1 (s21x12 / 解决-01
                :ARG0 s21i2
                :ARG1 (s21x13 / 事件
                    :ARG1-of (s21i4 / identity-91
                        :ARG2 (s21x14 / 杀-01
                            :ARG1 (s21i5 / individual-person
                                :name (s21n2 / name
                                    :op1 "一之濑"
                                    :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op2 (s21x2 / 声称-01
        :ARG0 (s21x15 / 岛民)
        :ARG1 (s21i6 / identity-91
            :ARG1 (s21x16 / 者
                :ARG0-of (s21x17 / 死-01
                    :place (s21x18 / 事件
                        :mod (s21x19 / 该)
                        :ARG1-of (s21i7 / identity-91
                            :ARG2 (s21x20 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect performance))
            :ARG2 (s21x21 / 者
                :ARG0-of (s21x22 / 掌权-01
                    :aspect state)
                :mod (s21x23 / 另)
                :quant 1
                :unit (s21x24 / 个)
                :ARG1-of (s21i8 / identity-91
                    :ARG2 (s21i9 / individual-person
                        :name (s21n3 / name
                            :op1 "双叶"
                            :op2 "要"))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s21x25 / 都)))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22x / 找出-01
        :ARG0 (s22i2 / individual-person
            :name (s22n / name
                :op1 "金田一"))
        :ARG1 (s22i3 / individual-person
            :name (s22n2 / name
                :op1 "须永"
                :op2 "秀雄")
            :ARG1-of (s22i5 / identity-91
                :ARG2 (s22x6 / 真凶)
                :aspect state))
        :medium (s22x3 / 证词
            :ARG1 (s22i4 / implicit-predicate
                :ARG0 (s22x4 / 女孩
                    :ARG0-of (s22x5 / 失忆-00
                        :aspect state))))
        :aspect performance)
    :ARG2 (s22x2 / 逃走-01
        :ARG0 s22i3
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 参加-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "柯南"))
    :ARG1 (s23x2 / 宴会
        :ARG1-of (s23x3 / 举办-01
            :ARG0 (s23x4 / 者
                :ARG0-of (s23x5 / 掌权-01
                    :aspect state
                    :place (s23i3 / island
                        :name (s23n2 / name
                            :op1 "夕闇岛"))))
            :aspect performance))
    :purpose (s23x6 / 调查-01
        :ARG0 s23i2
        :ARG1 (s23x7 / 惨剧
            :temporal (s23x8 / 前
                :op1 (s23t / temporal-quantity
                    :quant 25
                    :unit (s23x9 / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 杀-01
    :ARG1 (s24a / and
        :op1 (s24i2 / individual-person
            :name (s24n / name
                :op1 "土田"
                :op2 "幸惠")
            :ARG1-of (s24h / have-rel-role-91
                :ARG2 (s24i4 / individual-person
                    :name (s24n3 / name
                        :op1 "土田"
                        :op2 "文子")
                    :ARG1-of (s24i5 / identity-91
                        :ARG2 (s24x4 / 者
                            :ARG0-of (s24x5 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x3 / 女儿)
                :aspect state))
        :op2 (s24i3 / individual-person
            :name (s24n2 / name
                :op1 "水川"
                :op2 "英二")
            :ARG1-of (s24h2 / have-rel-role-91
                :ARG2 (s24i6 / individual-person
                    :name (s24n4 / name
                        :op1 "水川"
                        :op2 "助吉")
                    :ARG1-of (s24i7 / identity-91
                        :ARG2 (s24x7 / 者
                            :ARG0-of (s24x8 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x6 / 儿子)
                :aspect state)))
    :place (s24x2 / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25x / 发现-01
        :ARG0 (s25i3 / individual-person
            :name (s25n / name
                :op1 "柯南"))
        :ARG1 (s25i4 / identity-91
            :ARG1 (s25x2 / 真凶)
            :ARG2 (s25i5 / individual-person
                :name (s25n2 / name
                    :op1 "土田"
                    :op2 "明美")
                :ARG1-of (s25h / have-rel-role-91
                    :ARG2 (s25i6 / individual-person
                        :name (s25n3 / name
                            :op1 "土田"
                            :op2 "文子"))
                    :ARG3 (s25x3 / 女儿)))
            :aspect state)
        :temporal (s25x4 / 最终)
        :aspect performance)
    :ARG2 (s25i2 / identity-91
        :ARG1 (s25x5 / 者
            :ARG0-of (s25x6 / 指使-01
                :ARG1 s25i5
                :aspect performance))
        :ARG2 (s25i7 / individual-person
            :name (s25n4 / name
                :op1 "浅见"
                :op2 "京太郎")
            :ARG1-of (s25i8 / identity-91
                :ARG2 (s25x8 / 真凶
                    :mod (s25x9 / 袭击-01
                        :instrument (s25x10 / 炸弹)
                        :aspect performance))
                :aspect state))
        :mod (s25x7 / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26x / 掳走-01
    :ARG0 (s26i2 / individual-person
        :name (s26n / name
            :op1 "浅见"
            :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26i3 / individual-person
            :name (s26n2 / name
                :op1 "土田"
                :op2 "文子"))
        :op2 (s26i4 / individual-person
            :name (s26n3 / name
                :op1 "水川"
                :op2 "助吉")))
    :temporal (s26x2 / 逃走-01
        :ARG0 s26i2
        :aspect activity)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27x / 带到-01
    :ARG0 (s27i2 / individual-person
        :name (s27n / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG1 (s27i3 / individual-person
        :name (s27n2 / name
            :op1 "金田一"))
    :ARG2 (s27x2 / 公馆
        :possessor (s27i4 / individual-person
            :name (s27n3 / name
                :op1 "三井"
                :op2 "镇长")))
    :temporal (s27x3 / 后
        :op1 (s27x4 / 侦破-01
            :ARG0 s27i3
            :ARG1 (s27x5 / 案件)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG2 (s28x / 包围-01
        :ARG0 (s28x2 / 矿工)
        :ARG1 (s28x3 / 公馆)
        :mod (s28x4 / 便)
        :temporal (s28x5 / 后
            :op1 (s28x6 / 进入-01
                :ARG0 (s28i2 / individual-person
                    :name (s28n / name
                        :op1 "金田一"))
                :ARG1 s28x3
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 发现-01
        :ARG0 (s29i2 / individual-person
            :name (s29n / name
                :op1 "金田一"))
        :ARG1 (s29x4 / 尸体
            :quant 1
            :unit (s29x5 / 具))
        :mod (s29x3 / 还)
        :aspect performance)
    :op2 (s29x2 / 声称-01
        :ARG0 (s29x6 / 人
            :ARG2-of (s29i6 / include-91
                :ARG1 (s29a / and
                    :op1 (s29i3 / individual-person
                        :name (s29n2 / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s29x7 / 等))))
        :ARG1 (s29i4 / identity-91
            :ARG1 (s29x8 / 者
                :ARG0-of (s29x9 / 死-01
                    :aspect performance))
            :ARG2 (s29i5 / individual-person
                :name (s29n3 / name
                    :op1 "三井"
                    :op2 "镇长")))
        :mod (s29x10 / 则)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30x / 发现-01
    :ARG0 (s30p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30i2 / individual-person
        :name (s30n / name
            :op1 "土田"
            :op2 "文子"))
    :mod (s30x2 / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 揭露-01
    :ARG0 (s31i2 / individual-person
        :name (s31n / name
            :op1 "金田一"))
    :ARG1 (s31i3 / identity-91
        :ARG1 (s31x3 / 真凶)
        :ARG2 (s31i4 / individual-person
            :name (s31n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :aspect state)
    :temporal (s31x2 / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32x / 困-01
        :ARG0 (s32i3 / individual-person
            :name (s32n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s32x4 / 人
            :ARG2-of (s32i5 / include-91
                :ARG1 (s32a / and
                    :op1 (s32i4 / individual-person
                        :name (s32n3 / name
                            :op1 "金田一"))
                    :op2 (s32x5 / 等))))
        :ARG2 (s32x6 / 中
            :op1 (s32x7 / 小屋
                :mod (s32x8 / 炸弹)))
        :aspect state
        :temporal (s32x9 / 随即))
    :op2 (s32x2 / 救出-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "鸟羽"
                :op2 "美鹤"))
        :ARG1 s32x4
        :mod (s32x3 / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 表明-01
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "鸟羽"
            :op2 "美鹤"))
    :ARG1 (s33i3 / identity-91
        :ARG1 s33i2
        :ARG2 (s33i4 / individual-person
            :name (s33n2 / name
                :op1 "鸟羽"
                :op2 "美悠")
            :ARG1-of (s33h / have-rel-role-91
                :ARG2 (s33i5 / individual-person
                    :name (s33n3 / name
                        :op1 "鸟羽"
                        :op2 "美佐"))
                :ARG3 (s33x3 / 姊姊)))
        :aspect state)
    :temporal (s33x2 / 之后)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34x2 / 游戏
        :mod (s34x4 / 此))
    :ARG2 (s34x3 / 结局
        :quant 2
        :unit (s34x5 / 个)
        :ARG1-of (s34i2 / identity-91
            :ARG2 (s34a / and
                :op1 (s34x6 / 结局
                    :topic (s34i3 / individual-person
                        :name (s34n / name
                            :op1 "柯南")))
                :op2 (s34x7 / 结局
                    :topic (s34i4 / individual-person
                        :name (s34n2 / name
                            :op1 "金田一"))))
            :mod (s34x8 / 分别-01)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 知道-01
    :ARG0 (s35i2 / individual-person
        :name (s35n / name
            :op1 "柯南"))
    :ARG1 (s35i3 / identity-91
        :ARG1 (s35i6 / island
            :name (s35n4 / name
                :op1 "另"
                :op2 "一个"
                :op3 "夕闇岛")
            :ARG1-of (s35x5 / 所谓-01
                :aspect state))
        :ARG2 (s35i5 / island
            :name (s35n3 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s35x2 / 结局
        :topic s35i2)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 来到-01
        :ARG0 (s36p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36i2 / island
            :name (s36n / name
                :op1 "日暮"
                :op2 "岛"))
        :reason (s36t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s36x2 / 破案-01
        :ARG0 (s36a2 / and
            :op1 s36p
            :op2 (s36i3 / individual-person
                :name (s36n2 / name
                    :op1 "金田一")))
        :manner (s36x3 / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37x / 杀掉-01
        :ARG1 (s37i2 / individual-person
            :name (s37n / name
                :op1 "熊田"
                :op2 "巡警"))
        :instrument (s37x2 / 炸弹)
        :temporal (s37x3 / 说出-01
            :ARG0 s37i2
            :ARG1 (s37x4 / 惨剧
                :temporal (s37x5 / 前
                    :op1 (s37t / temporal-quantity
                        :quant 25
                        :unit (s37x6 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38x / 发现-01
    :ARG0 (s38p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38x2 / 炸弹
        :quant (s38x6 / 大量))
    :mod (s38x3 / 还)
    :place (s38x4 / 矿坑
        :place (s38x5 / 地下))
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39x / 合作-01
        :ARG0 (s39x2 / 人
            :quant 2)
        :ARG1 (s39x3 / 侦破-01
            :ARG0 s39x2
            :ARG1 (s39x4 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s39x5 / 发现-01
        :ARG0 s39x2
        :ARG1 (s39i3 / identity-91
            :ARG1 (s39x6 / 真凶)
            :ARG2 (s39i4 / individual-person
                :name (s39n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39i2 / identity-91
        :ARG1 s39i4
        :ARG2 (s39i5 / individual-person
            :name (s39n2 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s39i6 / identity-91
                :ARG2 (s39x7 / 者
                    :ARG0-of (s39x8 / 掌权-01
                        :aspect state
                        :place (s39i7 / island
                            :name (s39n3 / name
                                :op1 "夕闇岛")))
                    :ARG1-of (s39h / have-degree-91
                        :ARG2 (s39x9 / 高)
                        :ARG3 (s39x10 / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40x / 击败-01
    :ARG0 (s40i2 / individual-person
        :name (s40n / name
            :op1 "柯南"))
    :ARG1 (s40i3 / individual-person
        :name (s40n2 / name
            :op1 "浅见"
            :op2 "京太郎"))
    :mod (s40x2 / 亦)
    :temporal (s40x3 / 之后)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41x / 知道-01
    :ARG0 (s41i2 / individual-person
        :name (s41n / name
            :op1 "金田一"))
    :ARG1 (s41i3 / identity-91
        :ARG1 (s41x3 / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41p / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41i4 / island
            :name (s41n2 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s41x2 / 结局
        :topic s41i2)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42x / 回到-01
        :ARG0 (s42p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42i2 / island
            :name (s42n / name
                :op1 "夕闇岛"))
        :reason (s42t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s42x2 / 破案-01
        :ARG0 (s42a2 / and
            :op1 s42p
            :op2 (s42i3 / individual-person
                :name (s42n2 / name
                    :op1 "柯南")))
        :manner (s42x3 / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43x / 杀掉-01
        :ARG1 (s43i2 / individual-person
            :name (s43n / name
                :op1 "熊田"
                :op2 "巡警"))
        :temporal (s43x2 / 说出-01
            :ARG0 s43i2
            :ARG1 (s43x3 / 惨剧
                :temporal (s43x4 / 前
                    :op1 (s43t / temporal-quantity
                        :quant 25
                        :unit (s43x5 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44x / 遇到-01
    :ARG0 (s44p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44i2 / individual-person
        :name (s44n / name
            :op1 "鸟羽"
            :op2 "美悠"))
    :mod (s44x2 / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 合作-01
        :ARG0 (s45x4 / 人
            :quant 2)
        :ARG1 (s45x2 / 侦破-01
            :ARG0 s45x4
            :ARG1 (s45x3 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s45x5 / 发现-01
        :ARG0 s45x4
        :ARG1 (s45i2 / identity-91
            :ARG1 (s45x6 / 真凶)
            :ARG2 (s45i3 / individual-person
                :name (s45n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45i4 / identity-91
        :ARG1 s45i3
        :ARG2 (s45i5 / individual-person
            :name (s45n3 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s45i6 / identity-91
                :ARG2 (s45x7 / 者
                    :ARG1-of (s45h / have-degree-91
                        :ARG2 (s45x9 / 高)
                        :ARG3 (s45x8 / 最))
                    :ARG0-of (s45x10 / 掌权-01
                        :aspect state
                        :place (s45i7 / island
                            :name (s45n2 / name
                                :op1 "夕闇岛"))))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46x / 带走-01
        :ARG0 (s46i2 / individual-person
            :name (s46n / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s46i3 / individual-person
            :name (s46n2 / name
                :op1 "日冲"
                :op2 "龙一"))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47x / 击败-01
    :ARG0 (s47i2 / individual-person
        :name (s47n / name
            :op1 "金田一"))
    :ARG1 (s47i3 / individual-person
        :name (s47n2 / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG0-of (s47x2 / 成功-01
        :aspect state)
    :temporal (s47x3 / 最终)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48x / 知道-01
    :ARG0 (s48x2 / 人
        :quant 2)
    :ARG1 (s48i2 / identity-91
        :ARG1 (s48x8 / 惨剧
            :temporal (s48x9 / 前
                :op1 (s48t / temporal-quantity
                    :quant 25
                    :unit (s48x10 / 年))))
        :ARG2 (s48c / consecutive
            :op1 (s48x7 / 找到-01
                :ARG1 (s48x11 / 金矿)
                :place (s48i3 / island
                    :name (s48n / name
                        :op1 "夕闇岛"))
                :aspect performance)
            :op2 (s48x5 / 杀掉-01
                :ARG0 (s48i4 / island
                    :name (s48n2 / name
                        :op1 "日暮"
                        :op2 "岛")
                    :ARG1-of (s48x16 / 领导-01
                        :ARG0 (s48i7 / individual-person
                            :name (s48n4 / name
                                :op1 "日冲"
                                :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48a2 / and
                    :op1 (s48x13 / 者
                        :ARG0-of (s48x15 / 掌权-01
                            :aspect state
                            :place s48i3))
                    :op2 (s48x14 / 居民
                        :ARG0-of (s48i6 / implicit-predicate
                            :ARG1 s48i3)))
                :quant (s48x12 / 全部)
                :aspect performance)
            :op3 (s48x4 / 抢-04
                :ARG0 s48i4
                :ARG1 s48x11
                :aspect performance)
            :op4 (s48x19 / 更改-01
                :ARG0 s48i4
                :ARG1 (s48x17 / 名称
                    :possessor s48n2)
                :aspect performance
                :end-state (s48i9 / island
                    :name (s48n5 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :temporal (s48x6 / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / identity-91
        :ARG1 (s49x2 / 人
            :ARG2-of (s49i8 / include-91
                :ARG1 (s49a2 / and
                    :op1 (s49i3 / individual-person
                        :name (s49n / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s49x3 / 等))))
        :ARG2 (s49x4 / 者
            :ARG0-of (s49x5 / 生还-01
                :aspect performance
                :place (s49i4 / island
                    :name (s49n2 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :op2 (s49x / 报复-01
        :ARG0 s49x2
        :ARG2 (s49x6 / 者
            :ARG0-of (s49x7 / 掌权-01
                :aspect state
                :place (s49i5 / island
                    :name (s49n3 / name
                        :op1 "日暮"
                        :op2 "岛")))
            :example (s49a3 / and
                :op1 (s49i6 / individual-person
                    :name (s49n4 / name
                        :op1 "日冲"
                        :op2 "龙一"))
                :op2 (s49x8 / 等)))
        :manner (s49x9 / 方式
            :ARG1-of (s49i7 / identity-91
                :ARG2 (s49x10 / 重现-01
                    :ARG1 (s49x11 / 惨剧
                        :temporal (s49x12 / 前
                            :op1 (s49t / temporal-quantity
                                :quant 25
                                :unit (s49x13 / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50h / have-reason-91
    :ARG1 (s50x / 发展-05
        :ARG0 (s50x9 / 主线
            :part (s50x8 / 故事
                :part s50x3))
        :manner (s50x10 / 形式
            :mod (s50x11 / 单线))
        :aspect performance)
    :ARG2 (s50x2 / 进行-04
        :ARG0 (s50x3 / 游戏
            :mod (s50x4 / 此))
        :manner (s50x5 / 形式
            :ARG1-of (s50i2 / identity-91
                :ARG2 (s50x6 / 小说
                    :mod (s50x7 / 视觉))
                :aspect state))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 进行-04
    :ARG0 (s51x2 / 游戏
        :quant (s51x3 / 大部分))
    :manner (s51x4 / 形式
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x5 / 侦查-01
                :aspect process)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x4 / 选择-01
        :ARG0 (s52x2 / 玩家)
        :ARG1 (s52x22 / 指令)
        :aspect performance
        :manner (s52x / 需要-02
            :ARG0 s52x2
            :ARG2 (s52x3 / 触-01
                :ARG0 s52x2
                :ARG1 (s52x5 / 荧幕)
                :manner (s52x6 / 轻)
                :aspect performance)
            :aspect state))
    :op2 (s52i2 / identity-91
        :ARG1 (s52x7 / 指令)
        :ARG2 (s52a3 / and
            :op1 (s52x8 / 指令
                :purpose (s52x9 / 对话-01
                    :aspect process))
            :op2 (s52x10 / 指令
                :purpose (s52x14 / 移动-01
                    :aspect process))
            :op3 (s52x11 / 指令
                :purpose (s52x15 / 调查-01
                    :aspect process))
            :op4 (s52x12 / 指令
                :purpose (s52x16 / 检查-01
                    :ARG1 (s52x18 / 词
                        :mod (s52x19 / 关键))
                    :aspect process))
            :op5 (s52x13 / 指令
                :mod (s52x17 / 特别)))
        :aspect state
        :mod (s52x21 / 分别))
    :topic (s52x20 / 侦查-01
        :aspect performance))

# ::snt 53
# sentence level graph:
(s53x / 让-02
    :ARG0 (s53x2 / 指令
        :purpose (s53x3 / 对话-01
            :aspect process))
    :ARG1 (s53x4 / 玩家)
    :ARG2 (s53a / and
        :op1 (s53x5 / 沟通-01
            :ARG0 s53x4
            :ARG1 (s53x7 / 角色
                :mod (s53x8 / 不同)
                :refer-number plural)
            :aspect performance)
        :op2 (s53x6 / 获取-01
            :ARG0 s53x4
            :ARG1 (s53a2 / and
                :op1 (s53x9 / 信息)
                :op2 (s53x10 / 意见)
                :mod (s53x12 / 一定))
            :aspect performance))
    :aspect state)

# ::snt 54
# sentence level graph:
(s54x / 让-02
    :ARG0 (s54x2 / 指令
        :purpose (s54x3 / 移动-01
            :aspect process))
    :ARG1 (s54x4 / 玩家)
    :ARG2 (s54x5 / 移动-01
        :ARG0 s54x4
        :goal (s54x6 / 地点
            :mod (s54x7 / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55x / 让-02
    :ARG0 (s55x2 / 指令
        :purpose (s55x5 / 调查-01
            :aspect process))
    :ARG1 (s55x3 / 玩家)
    :ARG2 (s55x4 / 调查-01
        :ARG0 s55x3
        :ARG1 (s55x6 / 事物
            :ARG0-of (s55x7 / 可疑-01
                :aspect state)
            :place (s55x8 / 地
                :ARG1-of (s55x9 / 所在-01
                    :ARG0 s55x3
                    :aspect state)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56x / 让-02
    :ARG0 (s56x2 / 指令
        :purpose (s56x5 / 检查-01
            :ARG1 (s56x6 / 词
                :mod (s56x7 / 关键))
            :aspect process))
    :ARG1 (s56x3 / 玩家)
    :ARG2 (s56x4 / 检查-01
        :ARG1 (s56x8 / 词
            :mod (s56x9 / 关键)
            :ARG1-of (s56x10 / 得-01
                :ARG0 s56x3
                :aspect performance)
            :ARG1-of (s56i2 / identity-91
                :ARG2 (s56a / and
                    :op1 (s56x11 / 证据)
                    :op2 (s56x12 / 证言)
                    :op3 (s56x13 / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i2 / identity-91
    :ARG1 (s57x / 指令
        :mod (s57x2 / 特别))
    :ARG2 (s57a / and
        :op1 (s57x3 / 指令
            :ARG0-of (s57x5 / 启动-01
                :ARG1 (s57x6 / 对决-01
                    :ARG0 (s57a2 / and
                        :op1 (s57x7 / 主角)
                        :op2 (s57x8 / 真凶))
                    :aspect performance)
                :aspect performance))
        :op2 (s57x4 / 使用-01
            :ARG1 (s57x9 / 徽章
                :purpose (s57x10 / 通信-00
                    :aspect process))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58x / 让-02
    :ARG0 (s58x2 / 系统
        :part (s58x3 / 词
            :mod (s58x4 / 关键))
        :ARG1-of (s58x5 / 使用-01
            :ARG0 (s58x6 / 游戏
                :mod (s58x7 / 此))
            :aspect state))
    :ARG1 (s58a / and
        :op1 (s58x8 / 结合-02
            :ARG0 (s58x12 / 玩家)
            :ARG1 (s58x9 / 词
                :mod (s58x10 / 关键)
                :mod (s58x11 / 相关))
            :ARG2 (s58x13 / 词
                :mod (s58x14 / 关键)
                :mod (s58x15 / 新)
                :quant 1
                :unit (s58x16 / 个))
            :aspect performance
            :modal-predicate s58x)
        :op2 (s58x18 / 检查-01
            :ARG0 s58x12
            :ARG1 (s58x19 / 词
                :mod (s58x20 / 关键)
                :ARG1-of (s58x22 / 得-01
                    :ARG0 s58x12
                    :aspect performance))
            :aspect performance))
    :aspect state)

# ::snt 59
# sentence level graph:
(s59x / 包含-01
    :ARG0 (s59x15 / 游戏
        :mod (s59x16 / 此))
    :ARG1 (s59x4 / 调查
        :ARG1-of (s59i2 / identity-91
            :ARG2 (s59a2 / and
                :op1 (s59x5 / 调查
                    :instrument (s59x6 / 俯视图))
                :op2 (s59x7 / 调查
                    :mod (s59x8 / 3d))
                :op3 (s59x9 / 调查
                    :instrument (s59x10 / 笔记)))
            :mod (s59x11 / 分别)
            :aspect state)
        :manner (s59x12 / 形式
            :unit (s59x13 / 种)
            :quant 3)
        :ARG0-of (s59x14 / 特殊-01
            :aspect state))
    :aspect state
    :mod (s59x3 / 还)
    :ARG1-of (s59s / subtract-91
        :ARG2 (s59t / thing
            :refer-number singular
            :refer-person 3rd)))

# ::snt 60
# sentence level graph:
(s60i2 / identity-91
    :ARG1 (s60x / 调查
        :instrument (s60x2 / 俯视图))
    :ARG2 (s60x3 / 调查-01
        :ARG1 (s60x5 / 地
            :ARG1-of (s60x6 / 所在-01
                :ARG0 (s60a / and
                    :op1 (s60x7 / 人
                        :ARG0-of (s60x9 / 不同-01
                            :aspect state))
                    :op2 (s60x8 / 物
                        :ARG0-of s60x9))
                :temporal (s60x10 / 发生-01
                    :ARG0 (s60x11 / 凶案)
                    :aspect performance)
                :aspect state))
        :instrument (s60x4 / 俯视图)
        :aspect endeavor)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i2 / identity-91
    :ARG1 (s61x / 调查
        :mod (s61x2 / 3d))
    :ARG2 (s61h / have-reason-91
        :ARG1 (s61x3 / 让-02
            :ARG1 (s61x8 / 检查-01
                :ARG0 (s61x9 / 玩家)
                :ARG1 (s61x10 / 部分
                    :mod (s61x11 / 每个)
                    :part (s61x12 / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61x4 / 显示-01
            :ARG1 (s61x7 / 证物)
            :manner (s61x5 / 形式
                :mod (s61x6 / 立体))
            :aspect performance))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i2 / identity-91
    :ARG1 (s62x / 调查
        :instrument (s62x2 / 笔记))
    :ARG2 (s62a / and
        :op1 (s62x3 / 检查-01
            :ARG1 (s62x5 / 物品)
            :aspect performance)
        :op2 (s62x4 / 填写-01
            :ARG1 (s62x6 / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63x / 进入-01
    :ARG0 (s63x2 / 游戏)
    :ARG1 (s63x3 / 阶段
        :temporal-of (s63x4 / 解决-01
            :aspect process))
    :temporal (s63x5 / 后
        :op1 (s63x6 / 使用-01
            :ARG0 (s63x7 / 玩家)
            :ARG1 (s63x8 / 指令
                :ARG0-of (s63x9 / 特别-01
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64x / 分为-01
    :ARG1 (s64x2 / 阶段
        :temporal-of (s64x4 / 解决-01
            :aspect process))
    :ARG2 (s64x3 / 部分
        :quant 2
        :ARG1-of (s64i2 / identity-91
            :ARG2 (s64a / and
                :op1 (s64x9 / 组织-01
                    :ARG1 (s64x10 / 概念图)
                    :aspect performance)
                :op2 (s64x6 / 对峙-01
                    :ARG0 (s64a2 / and
                        :op1 (s64i3 / implicit-argument)
                        :op2 (s64x5 / 犯人))
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65x / 需要-02
    :ARG0 (s65x2 / 玩家)
    :ARG1 (s65x3 / 放置-01
        :ARG1 (s65x6 / 词
            :mod (s65x7 / 关键)
            :mod (s65x8 / 不同))
        :place (s65x9 / 位置
            :mod (s65x10 / 不同)
            :part (s65x11 / 概念图))
        :aspect performance)
    :temporal (s65x4 / 组织-02
        :ARG0 s65x2
        :ARG1 (s65x5 / 概念图)
        :aspect performance)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66x / 需要-02
    :ARG0 (s66x2 / 玩家)
    :ARG2 (s66x3 / 出示-01
        :ARG0 s66x2
        :ARG1 (s66x6 / 证物
            :mod (s66x7 / 不同))
        :purpose (s66x8 / 反驳-01
            :ARG0 s66x2
            :ARG1 (s66x9 / 自辩
                :ARG1-of (s66i2 / implicit-argument))
            :aspect performance)
        :aspect performance)
    :topic (s66x4 / 对峙-01
        :ARG0 (s66a / and
            :op1 s66x2
            :op2 (s66x10 / 玩家))
        :aspect performance)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67x / 扣减-00
    :ARG1 (s67x2 / 生命条
        :possessor s67x4)
    :temporal (s67x3 / 出示-01
        :ARG0 (s67x4 / 玩家)
        :ARG1 (s67x5 / 关键词
            :mod (s67x6 / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68x / 结束-01
        :ARG1 (s68x2 / 游戏)
        :aspect performance)
    :ARG2 (s68x3 / 下跌-02
        :ARG0 (s68x4 / 生命条)
        :ARG1 (s68e / energy-quantity
            :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69x / 附设-01
    :ARG0 (s69x2 / 游戏
        :mod (s69x4 / 此))
    :ARG1 (s69x3 / 游戏
        :quant (s69x6 / 不少)
        :mod (s69x7 / 小)
        :ARG0-of (s69x8 / 包括-01
            :ARG1 (s69a / and
                :op1 (s69x9 / 游戏
                    :topic (s69x13 / 足球))
                :op2 (s69x10 / 游戏
                    :topic (s69x14 / 滑板))
                :op3 (s69x11 / 游戏
                    :topic (s69x15 / 拆除-01
                        :ARG1 (s69x16 / 炸弹
                            :mod (s69x17 / 定时))
                        :aspect process))
                :op4 (s69x12 / 游戏
                    :topic (s69x18 / 解除-01
                        :ARG1 (s69x19 / 锁)
                        :aspect process)))
            :aspect state))
    :mod (s69x5 / 亦)
    :aspect state)

# ::snt 70
# sentence level graph:
(s70i2 / identity-91
    :ARG1 (s70x / 游戏
        :topic (s70x3 / 足球))
    :ARG2 (s70x2 / 控制-01
        :ARG1 (s70i3 / individual-person
            :name (s70n / name
                :op1 "柯南")
            :ARG0-of (s70x4 / 踢-01
                :ARG1 (s70x5 / 足球)
                :goal (s70x6 / 上
                    :op1 (s70x7 / 标靶))
                :aspect performance))
        :purpose (s70x8 / 得分-00
            :ARG0 s70i3
            :aspect performance)
        :temporal (s70x9 / 内
            :op1 (s70x10 / 时间
                :mod (s70x11 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i2 / identity-91
    :ARG1 (s71x / 游戏
        :topic (s71x2 / 滑板))
    :ARG2 (s71x3 / 控制-01
        :ARG1 (s71i3 / individual-person
            :name (s71n / name
                :op1 "柯南")
            :ARG0-of (s71x4 / 避过-01
                :ARG1 (s71x6 / 障碍物)
                :aspect performance)
            :ARG0-of (s71x5 / 到达-01
                :ARG0 s71i3
                :ARG1 (s71x8 / 终点)
                :temporal (s71x7 / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i2 / identity-91
    :ARG1 (s72x6 / 游戏
        :topic (s72x7 / 拆除-01
            :ARG1 (s72x8 / 炸弹
                :mod (s72x9 / 定时))
            :aspect process))
    :ARG2 (s72x / 拆除-01
        :ARG1 (s72x2 / 炸弹)
        :temporal (s72x3 / 内
            :op1 (s72x4 / 时间
                :mod (s72x5 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i2 / identity-91
    :ARG1 (s73x / 游戏
        :topic (s73x2 / 解除-01
            :ARG1 (s73x3 / 锁)
            :aspect process))
    :ARG2 (s73x4 / 重组-01
        :ARG1 (s73x9 / 轨道)
        :cause-of (s73c / consecutive
            :op1 (s73x5 / 通过-02
                :ARG0 (s73x10 / 球)
                :ARG1 (s73x11 / 轨道)
                :aspect performance)
            :op2 (s73x6 / 到达-01
                :ARG0 s73x10
                :ARG1 (s73x12 / 终点)
                :aspect performance))
        :purpose (s73x7 / 解除-01
            :ARG1 (s73x8 / 锁)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74x / 宣布-01
        :ARG0 (s74c / company
            :name (s74n / name
                :op1 "NAMCO"
                :op2 "BANDAI"
                :op3 "Games"
                :op4 "Inc"
                :op5 "."))
        :ARG1 (s74i2 / identity-91
            :ARG1 (s74x7 / 游戏
                :mod (s74x8 / 此))
            :ARG2 (s74x9 / 游戏
                :topic (s74x10 / 解谜)
                :topic (s74x11 / 冒险)
                :quant 1
                :unit (s74x12 / 个)
                :medium (s74p / product
                    :name (s74n3 / name
                        :op1 "任天堂"
                        :op2 "DS")))
            :aspect state)
        :aspect performance
        :temporal (s74d / date-entity
            :year 2008
            :month 11
            :day 28))
    :op2 (s74x2 / 表示-01
        :ARG0 s74c
        :ARG1 (s74a2 / and
            :op1 (s74x13 / 发布-01
                :ARG1 (s74s / s74i2)
                :temporal (s74d2 / date-entity
                    :year 2009
                    :month 2
                    :day 5)
                :aspect performance)
            :op2 (s74i3 / identity-91
                :ARG1 (s74x14 / 价格
                    :possessor s74s)
                :ARG2 (s74m / monetary-quantity
                    :value 5040
                    :unit (s74x15 / 円)
                    :ARG2-of (s74i4 / include-91
                        :ARG1 (s74x16 / 税)))
                :aspect state))
        :aspect performance)
    :place (s74x3 / 招待会
        :unit (s74x4 / 个)
        :quant 1
        :mod (s74x5 / 新闻
            :mod (s74x6 / 游戏))))

# ::snt 75
# sentence level graph:
(s75i2 / identity-91
    :ARG1 (s75x / 游戏
        :mod (s75x3 / 此))
    :ARG2 (s75x2 / 游戏
        :place-of (s75x4 / 合作-01
            :ARG0 (s75a / and
                :op1 (s75i6 / individual-person
                    :name (s75n3 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s75i5 / individual-person
                    :name (s75n2 / name
                        :op1 "金田一"))
                :ARG1-of (s75i4 / identity-91
                    :ARG2 (s75x6 / 名侦探
                        :part (s75x7 / 界
                            :mod (s75x8 / 漫画
                                :mod (s75x9 / 推理-01
                                    :aspect process)))
                        :mod (s75x10 / 大)
                        :quant 2)
                    :aspect state))
            :aspect performance
            :ord (s75o / ordinal-entity
                :value 1)
            :place (s75x5 / 游戏
                :medium (s75p / product
                    :name (s75n / name
                        :op1 "NDS")))))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i2 / identity-91
    :ARG1 (s76x / 游戏
        :mod (s76x2 / 此))
    :ARG2 (s76x3 / 游戏
        :mod (s76x4 / 纪念-01
            :ARG1 (s76x5 / 周年
                :age 50
                :duration-of (s76b / before
                    :op1 (s76x6 / 创刊-01
                        :ARG0 (s76a / and
                            :op1 (s76m / magazine
                                :name (s76n / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Sunday"))
                            :op2 (s76m2 / magazine
                                :name (s76n2 / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Magazine")))
                        :aspect performance)))
            :aspect process))
    :aspect state
    :mod (s76x7 / 亦))

# ::snt 77
# sentence level graph:
(s77x / 不错-01
    :ARG0 (s77x2 / 销量
        :mod (s77x3 / 游戏
            :mod (s77x4 / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78x / 售出-01
        :ARG1 (s78x2 / 游戏
            :unit (s78x3 / 套)
            :quant 24470)
        :mod (s78x4 / 共)
        :temporal (s78x12 / 星期
            :quant 1
            :unit (s78x13 / 个)
            :duration-of (s78x14 / 后
                :op1 (s78x15 / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i2 / identity-91
        :ARG1 (s78x5 / 游戏
            :mod (s78x6 / 此))
        :ARG2 (s78x7 / 游戏
            :mod-of (s78x8 / 销量
                :ARG1-of (s78h2 / have-degree-91
                    :ARG2 (s78x9 / 高)
                    :ARG3 (s78o / ordinal-entity
                        :value 6))
                :temporal s78x12))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79x / 下降-02
        :ARG0 (s79x2 / 销量
            :mod (s79t / thing
                :refer-number singular
                :refer-person 3rd))
        :ARG1 (s79x3 / 游戏
            :quant 13753
            :unit (s79x4 / 套))
        :temporal (s79x6 / 星期
            :quant 1
            :unit (s79x7 / 个)
            :ARG1-of (s79x8 / 接着-01
                :aspect state))
        :aspect state)
    :op2 (s79x5 / 排行-01
        :ARG0 s79x2
        :ARG1 (s79o / ordinal-entity
            :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80x / 售出-01
        :ARG1 (s80x2 / 游戏
            :quant 19973
            :unit (s80x3 / 套))
        :mod (s80x4 / 共)
        :temporal (s80x8 / 星期
            :ord (s80o2 / ordinal-entity
                :value 2)
            :temporal (s80d / date-entity
                :year 2009
                :month 2))
        :aspect performance)
    :op2 (s80i2 / identity-91
        :ARG1 (s80x5 / 游戏
            :mod (s80x6 / 此))
        :ARG2 (s80x7 / 游戏
            :mod-of (s80x9 / 销量
                :ARG1-of (s80h / have-degree-91
                    :ARG2 (s80x10 / 高)
                    :ARG3 (s80o / ordinal-entity
                        :value 6))))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81x / 售出-01
    :ARG1 (s81x2 / 游戏
        :quant 73939
        :unit (s81x3 / 套))
    :place (s81c / country
        :name (s81n / name
            :op1 "日本"))
    :mod (s81x4 / 已)
    :temporal (s81x5 / 截至
        :op1 (s81d / date-entity
            :year 2009
            :month 12
            :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82x / 售出-01
    :ARG1 (s82x2 / 逾-01
        :ARG1 (s82x3 / 游戏
            :quant 80000
            :unit (s82x4 / 套))
        :aspect state)
    :place (s82c / country
        :name (s82n / name
            :op1 "日本"))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1d2 :overlap s1x4)
        (s1x4 :overlap s1i2)
        (s1x4 :before s1x3)
        (document-creation-time :before s1d2)
        (document-creation-time :overlap s2x)
        (s2x :overlap s2x7)
        (document-creation-time :before s3x)
        (s3x :overlap s3x2)
        (s3x :after s4x)
        (s4x :after s4x2)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x4)
        (s4x4 :before s4x6)
        (s4x4 :overlap s5x5)
        (s5x5 :contained s5x)
        (s3x2 :overlap s6x3)
        (s6x3 :contained s6x)
        (s6x :overlap s6x5)
        (s6x5 :overlap s6i2)
        (s6i2 :overlap s6x9)
        (s6i2 :before s6x12)
        (s6x :after s7x)
        (s7x :overlap s7i2)
        (s7i2 :overlap s7x6)
        (document-creation-time :before s8x)
        (s8x :before s8x2)
        (s8x :overlap s8x3)
        (s8x :after s9x)
        (s9x :overlap s9h)
        (s9h :overlap s9x4)
        (s9x4 :overlap s9x7)
        (s9x :overlap s9x8)
        (s9x :after s10x)
        (s10x :before s10x7)
        (s10x :after s11x)
        (s11x :after s11x2)
        (s11x2 :overlap s11i2)
        (s11x2 :after s12x)
        (s12x :overlap s12i3)
        (s12i3 :overlap s12x3)
        (s12x :before s12x5)
        (s12x :after s13x)
        (s12x :overlap s14x5)
        (s14x :overlap s14x5)
        (s14x :overlap s14x6)
        (s14x :after s15x)
        (s15x :after s16x)
        (s16x :after s16x4)
        (s16x :before s16x9)
        (s16x :after s17x)
        (s17x6 :contained s17x)
        (s17x6 :overlap s17x9)
        (s17x :after s18x)
        (s18x :overlap s18e)
        (s18x :before s18x6)
        (s18x :after s19x)
        (s19x :overlap s19e)
        (s19e :overlap s19i3)
        (s19i3 :before s19x6)
        (s19i3 :overlap s19i4)
        (s19i4 :before s19x11)
        (s19x :after s20x)
        (s20x :before s20x5)
        (s20x :overlap s20i3)
        (s20i3 :overlap s20x8)
        (s20x :after s20x2)
        (s20x2 :before s20x13)
        (s14x5 :overlap s21x12)
        (s21x :overlap s21x4)
        (s21x4 :overlap s21x5)
        (s21x5 :before s21x10)
        (s21x :before s21x12)
        (s21x :overlap s21x2)
        (s21x2 :before s21x17)
        (s21x17 :overlap s21x20)
        (s21x2 :overlap s21x22)
        (s21x2 :after s22x)
        (s22x :overlap s22i5)
        (s22x :overlap s22x5)
        (s22x :after s22x2)
        (document-creation-time :before s23x)
        (s23x :overlap s23x3)
        (s23x3 :overlap s23x5)
        (s23x :overlap s23x6)
        (s23x :after s24x)
        (s24x :overlap s24x5)
        (s24x :overlap s24x8)
        (s24x :after s25x)
        (s25x :overlap s25i4)
        (s25x :overlap s25i2)
        (s25i2 :before s25x6)
        (s25i2 :before s25x9)
        (s25x :after s26x)
        (s26x :overlap s26x2)
        (s22x :after s27x)
        (s27x :before s27x4)
        (s27x :after s28x)
        (s28x :before s28x6)
        (s28x6 :after s29x)
        (s29x :after s29x2)
        (s29x2 :before s29x9)
        (s29x :after s30x)
        (s30x :after s31x)
        (s31x :after s32x)
        (s32x :after s32x2)
        (s32x2 :after s33x)
        (document-creation-time :overlap s34e)
        (document-creation-time :before s35x)
        (s35x :overlap s35i3)
        (s35x :overlap s35x5)
        (s35x :after s36x)
        (s36x :after s36x2)
        (s36x :after s37x)
        (s37x :before s37x3)
        (s37x :after s38x)
        (s38x :overlap s39x)
        (s39x :overlap s39x3)
        (s39x :overlap s39x5)
        (s39x5 :overlap s39i3)
        (s39x5 :overlap s39i2)
        (s39x5 :overlap s39x8)
        (s39x5 :after s40x)
        (document-creation-time :before s41x)
        (s41x :overlap s41i3)
        (s41x :after s42x)
        (s42x :after s42x2)
        (s42x :after s43x)
        (s43x :before s43x2)
        (s43x :after s44x)
        (s44x :overlap s45x)
        (s45x :overlap s45x2)
        (s45x :overlap s45x5)
        (s45x5 :overlap s45i2)
        (s45x5 :overlap s45i4)
        (s45i4 :overlap s45x10)
        (s45x5 :after s46x)
        (s46x :after s47x)
        (s47x :overlap s47x2)
        (document-creation-time :before s48x)
        (s48x :before s48x7)
        (s48x7 :after s48x5)
        (s48x5 :overlap s48x16)
        (s48x5 :overlap s48x15)
        (s48x5 :after s48x4)
        (s48x4 :after s48x19)
        (document-creation-time :before s49x5)
        (s49x5 :after s49x)
        (s49x :overlap s49x7)
        (s49x :overlap s49x10)
        (document-creation-time :overlap s50x)
        (s50x :overlap s50x2)
        (s50x2 :overlap s51x)
        (document-creation-time :overlap s52x)
        (s52x :overlap s52x3)
        (s52x :overlap s52x4)
        (s52x :overlap s52x20)
        (document-creation-time :overlap s53x)
        (s53x :overlap s53x5)
        (s53x :overlap s53x6)
        (document-creation-time :overlap s54x)
        (s54x :overlap s54x5)
        (document-creation-time :overlap s55x)
        (s55x :overlap s55x4)
        (s55x4 :overlap s55x7)
        (s55x4 :overlap s55x9)
        (document-creation-time :overlap s56x)
        (s56x :overlap s56x4)
        (s56x4 :before s56x10)
        (s57i2 :overlap s57x5)
        (s57x5 :overlap s57x7)
        (s57i2 :overlap s57x4)
        (s57x4 :overlap s57x10)
        (document-creation-time :overlap s57i2)
        (document-creation-time :overlap s58x)
        (s58x :overlap s58x5)
        (s58x :overlap s58x8)
        (s58x18 :before s58x22)
        (document-creation-time :overlap s59x)
        (s59x :overlap s59x14)
        (document-creation-time :overlap s60x3)
        (s60x3 :overlap s60x6)
        (s60x6 :overlap s60x9)
        (s60x3 :before s60x10)
        (document-creation-time :overlap s61x3)
        (s61x8 :overlap s61x4)
        (document-creation-time :overlap s62x3)
        (s62x3 :overlap s62x4)
        (document-creation-time :overlap s63x)
        (s63x :before s63x6)
        (s63x6 :overlap s63x9)
        (document-creation-time :overlap s64x)
        (s64x :overlap s64x9)
        (s64x :overlap s64x6)
        (document-creation-time :overlap s65x)
        (s65x :overlap s65x3)
        (s65x :overlap s65x4)
        (document-creation-time :overlap s66x)
        (s66x :overlap s66x3)
        (s66x3 :overlap s66x8)
        (s66x :overlap s66x4)
        (document-creation-time :overlap s67x)
        (s67x :before s67x3)
        (document-creation-time :overlap s68x3)
        (s68x :before s68x3)
        (document-creation-time :overlap s69x)
        (s69x :overlap s69x8)
        (document-creation-time :overlap s70i2)
        (s70i2 :overlap s70x4)
        (s70x4 :after s70x8)
        (document-creation-time :overlap s71i2)
        (s71i2 :overlap s71x3)
        (s71x3 :overlap s71x4)
        (s71x4 :overlap s71x5)
        (document-creation-time :overlap s72i2)
        (s72i2 :overlap s72x)
        (document-creation-time :overlap s73i2)
        (s73i2 :overlap s73x4)
        (s73x4 :overlap s73x5)
        (s73x4 :overlap s73x6)
        (s73x4 :after s73x7)
        (s74d :overlap s74x)
        (s74x2 :overlap s74x)
        (s74d2 :overlap s74x13)
        (s74x13 :overlap s74i3)
        (document-creation-time :before s74d)
        (document-creation-time :before s74d2)
        (document-creation-time :overlap s75i2)
        (s75i2 :overlap s75x4)
        (document-creation-time :overlap s76i2)
        (s76i2 :overlap s76x4)
        (s76x4 :before s76x6)
        (document-creation-time :overlap s77x)
        (s74x13 :after s78x)
        (s78x :before s78x15)
        (s78x :overlap s78i2)
        (s79x :before s78x15)
        (s79x :overlap s79x8)
        (s79x :overlap s79x5)
        (s80x8 :overlap s80x)
        (s80x :overlap s80i2)
        (s81x :overlap s81x5))
    :modal ((root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (s3x8 :full-affirmative s3x)
        (s3x :unspecified s3x2)
        (author :full-affirmative s3x8)
        (root :modal author)
        (author :full-affirmative s4p)
        (author :full-affirmative s4p)
        (s4p :full-affirmative s4x3)
        (s4x3 :unspecified s4x4)
        (s4p :full-affirmative s4x2)
        (s4x2 :unspecified s4x3)
        (author :full-affirmative s4p)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9h)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x8)
        (root :modal author)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11i4)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12i6)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x)
        (root :modal author)
        (author :full-affirmative s13i4)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x9)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18e)
        (root :modal author)
        (author :full-affirmative s19x6)
        (author :full-affirmative s19i3)
        (author :full-affirmative s19x11)
        (author :full-affirmative s19i4)
        (author :full-affirmative s19x)
        (author :full-affirmative s19e)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x8)
        (author :full-affirmative s20i3)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x13)
        (author :full-affirmative s20x2)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21i3)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x14)
        (author :full-affirmative s21i4)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x20)
        (author :full-affirmative s21i7)
        (author :full-affirmative s21x17)
        (author :full-affirmative s21x22)
        (author :full-affirmative s21i8)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22i5)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i5)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24i7)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25i4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x6)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25i8)
        (author :full-affirmative s25i2)
        (root :modal author)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x2)
        (root :modal author)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31i3)
        (author :full-affirmative s31x)
        (root :modal author)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34i2)
        (author :full-affirmative s34e)
        (root :modal author)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35i3)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x2)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x)
        (root :modal author)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39x)
        (author :full-affirmative s39i3)
        (author :full-affirmative s39x5)
        (author :full-affirmative s39x8)
        (author :full-affirmative s39i6)
        (author :full-affirmative s39i2)
        (root :modal author)
        (author :full-affirmative s40x)
        (root :modal author)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x)
        (author :full-affirmative s42x2)
        (root :modal author)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (root :modal author)
        (author :full-affirmative s44x)
        (root :modal author)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x)
        (author :full-affirmative s45i2)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45i6)
        (author :full-affirmative s45i4)
        (root :modal author)
        (author :full-affirmative s46x)
        (root :modal author)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x16)
        (author :full-affirmative s48x15)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x19)
        (author :full-affirmative s48i2)
        (author :full-affirmative s48x)
        (root :modal author)
        (author :full-affirmative s49x5)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x10)
        (author :full-affirmative s49i7)
        (author :full-affirmative s49x)
        (root :modal author)
        (author :full-affirmative s50x)
        (author :full-affirmative s50i2)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x)
        (root :modal author)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x3)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x4)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (root :modal author)
        (author :full-affirmative s53x2)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x5)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x6)
        (author :neutral-affirmative s53x2)
        (root :modal author)
        (author :full-affirmative s54x2)
        (s54x2 :full-affirmative s54x)
        (s54x :unspecified s54x5)
        (author :neutral-affirmative s54x2)
        (root :modal author)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (s55x2 :full-affirmative s55x)
        (s55x :unspecified s55x4)
        (author :neutral-affirmative s55x2)
        (root :modal author)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (s56x2 :full-affirmative s56x)
        (s56x :unspecified s56x4)
        (author :neutral-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57a2)
        (s57a2 :full-affirmative s57x5)
        (s57x5 :unspecified s57x6)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (root :modal author)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58x2)
        (author :neutral-affirmative s58x2)
        (s58x2 :full-affirmative s58x)
        (s58x :unspecified s58x8)
        (author :neutral-affirmative s58x2)
        (root :modal author)
        (author :full-affirmative s59i2)
        (author :full-affirmative s59x12)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x14)
        (root :modal author)
        (author :full-affirmative s60x9)
        (author :full-affirmative s60x10)
        (author :full-affirmative s60x6)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60i2)
        (root :modal author)
        (s61x9 :full-affirmative s61x3)
        (s61x3 :unspecified s61x8)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (root :modal author)
        (author :full-affirmative s62x3)
        (author :full-affirmative s62x4)
        (author :full-affirmative s62i2)
        (root :modal author)
        (author :full-affirmative s63x4)
        (author :full-affirmative s63x9)
        (author :full-affirmative s63x6)
        (author :full-affirmative s63x)
        (root :modal author)
        (author :full-affirmative s64x4)
        (author :full-affirmative s64x9)
        (author :full-affirmative s64x6)
        (author :full-affirmative s64i2)
        (author :full-affirmative s64x)
        (root :modal author)
        (s65x2 :full-affirmative s65x)
        (s65x :unspecified s65x3)
        (author :full-affirmative s65x2)
        (author :full-affirmative s65x2)
        (root :modal author)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x8)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x3)
        (author :full-affirmative s66x2)
        (author :full-affirmative s66x2)
        (root :modal author)
        (author :full-affirmative s67x3)
        (author :full-affirmative s67x)
        (root :modal author)
        (s68x4 :full-affirmative s68h)
        (s68h :unspecified s68x)
        (author :full-affirmative s68x4)
        (root :modal author)
        (author :full-affirmative s69x15)
        (author :full-affirmative s69x18)
        (author :full-affirmative s69x8)
        (author :full-affirmative s69x)
        (root :modal author)
        (s70i3 :full-affirmative s70x2)
        (s70x2 :unspecified s70x4)
        (s70i3 :full-affirmative s70x4)
        (s70x4 :unspecified s70x8)
        (author :full-affirmative s70i3)
        (author :full-affirmative s70i3)
        (root :modal author)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x4)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x5)
        (author :full-affirmative s71i3)
        (author :full-affirmative s71i3)
        (root :modal author)
        (author :full-affirmative s72x7)
        (author :full-affirmative s72x)
        (author :full-affirmative s72i2)
        (root :modal author)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (s73x10 :full-affirmative s73x4)
        (s73x4 :unspecified s73x7)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (root :modal author)
        (author :full-affirmative s74i2)
        (author :full-affirmative s74x)
        (author :full-affirmative s74x13)
        (author :full-affirmative s74i3)
        (author :full-affirmative s74x2)
        (root :modal author)
        (author :full-affirmative s75x9)
        (author :full-affirmative s75i6)
        (author :full-affirmative s75x4)
        (author :full-affirmative s75i2)
        (root :modal author)
        (author :full-affirmative s76x6)
        (author :full-affirmative s76x4)
        (author :full-affirmative s76i2)
        (root :modal author)
        (author :full-affirmative s77x)
        (root :modal author)
        (author :full-affirmative s78x15)
        (author :full-affirmative s78x)
        (author :full-affirmative s78i2)
        (root :modal author)
        (author :full-affirmative s79x8)
        (author :full-affirmative s79x)
        (author :full-affirmative s79x5)
        (root :modal author)
        (author :full-affirmative s80x)
        (author :full-affirmative s80i2)
        (root :modal author)
        (author :full-affirmative s81x)
        (root :modal author)
        (author :full-affirmative s82x2)
        (author :full-affirmative s82x))
    :coref ((s1g :same-entity s2x5)
        (s2i2 :same-entity s3i6)
        (s3x8 :same-entity s4p)
        (s2i3 :same-entity s4i2)
        (s4i2 :same-entity s5i5)
        (s4x4 :same-event s5x5)
        (s5i5 :same-entity s6i3)
        (s4p :same-entity s6p)
        (s3x2 :same-event s6x3)
        (s3i6 :same-entity s7i3)
        (s6i5 :same-entity s7i7)
        (s6i3 :same-entity s8i2)
        (s3i2 :same-entity s8i3)
        (s5i2 :same-entity s8i4)
        (s8x :same-event s8x3)
        (s8i2 :same-entity s9i2)
        (s8i3 :same-entity s9i4)
        (s4i3 :same-entity s9i3)
        (s9a :same-entity s10p)
        (s7i3 :same-entity s10i2)
        (s7i7 :same-entity s11i3)
        (s9i2 :same-entity s12i2)
        (s8i4 :same-entity s12i7)
        (s12i5 :same-entity s13i3)
        (s9i6 :same-entity s14i2)
        (s10i2 :same-entity s14i4)
        (s12i2 :same-entity s14i3)
        (s14i4 :same-entity s16i2)
        (s16x2 :same-entity s17x8)
        (s16i2 :same-entity s18i2)
        (s18i2 :same-entity s19i2)
        (s14x :same-event s19x6)
        (s19i2 :same-entity s20i2)
        (s19x10 :same-entity s20x4)
        (s19x9 :same-entity s20x12)
        (s14i3 :same-entity s21i2)
        (s11i3 :same-entity s21i5)
        (s14x5 :same-event s21x12)
        (s21x3 :same-entity s22x4)
        (s21i2 :same-entity s22i2)
        (s20i2 :same-entity s23i2)
        (s14i2 :same-entity s23i3)
        (s18x7 :same-event s23x7)
        (s23i2 :same-entity s25i3)
        (s24i4 :same-entity s25i6)
        (s25i7 :same-entity s26i2)
        (s25i6 :same-entity s26i3)
        (s24i6 :same-entity s26i4)
        (s22i2 :same-entity s27i3)
        (s13i2 :same-entity s27i2)
        (s22x :same-event s27x4)
        (s27i3 :same-entity s28i2)
        (s27x2 :same-entity s28x3)
        (s28i2 :same-entity s29i2)
        (s27i2 :same-entity s29i3)
        (s27i4 :same-entity s29i5)
        (s30p :subset-of s29x6)
        (s30p :subset-of s29i2)
        (s26i3 :same-entity s30i2)
        (s29i2 :same-entity s31i2)
        (s29i3 :same-entity s31i4)
        (s31i4 :same-entity s32i3)
        (s31i2 :same-entity s32i4)
        (s13i3 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s12i7 :same-entity s33i5)
        (s2x5 :same-entity s34x2)
        (s25i3 :same-entity s34i3)
        (s32i4 :same-entity s34i4)
        (s34x6 :same-entity s35x2)
        (s34i3 :same-entity s35i2)
        (s9i6 :same-entity s35i6)
        (s36p :subset-of s35i2)
        (s35i5 :same-entity s36i2)
        (s35x :same-event s36t)
        (s34i4 :same-entity s36i3)
        (s23x7 :same-entity s37x4)
        (s36p :same-entity s38p)
        (s39x2 :subset-of s36i3)
        (s39x2 :subset-of s35i2)
        (s32i3 :same-entity s39i5)
        (s35i2 :same-entity s40i2)
        (s26i2 :same-entity s40i3)
        (s36i3 :same-entity s41i2)
        (s34x7 :same-entity s41x2)
        (s36i2 :same-entity s41i4)
        (s41p :subset-of s41i2)
        (s41p :same-entity s42p)
        (s40i2 :same-entity s42i3)
        (s41x :same-event s42t)
        (s37i2 :same-entity s43i2)
        (s37x4 :same-event s43x3)
        (s42p :same-entity s44p)
        (s33i4 :same-entity s44i2)
        (s45x4 :subset-of s42i3)
        (s45x4 :subset-of s41i2)
        (s39i4 :same-entity s45i3)
        (s39i5 :same-entity s45i5)
        (s42i2 :same-entity s45i7)
        (s45i5 :same-entity s46i3)
        (s32i3 :same-entity s46i2)
        (s41i2 :same-entity s47i2)
        (s46i2 :same-entity s47i3)
        (s45x4 :same-entity s48x2)
        (s43x3 :same-event s48x8)
        (s45i7 :same-entity s48i3)
        (s36i2 :same-entity s48i4)
        (s46i3 :same-entity s48i7)
        (s47i3 :same-entity s49i3)
        (s48i3 :same-entity s49i4)
        (s48i7 :same-entity s49i6)
        (s48i4 :same-entity s49i5)
        (s48x8 :same-event s49x11)
        (s34x2 :same-entity s50x3)
        (s52x8 :same-entity s53x2)
        (s52x10 :same-entity s54x2)
        (s52x11 :same-entity s55x2)
        (s52x12 :same-entity s56x2)
        (s52x13 :same-entity s57x)
        (s50x3 :same-entity s58x6)
        (s58x6 :same-entity s59x15)
        (s58x2 :same-entity s59t)
        (s59x5 :same-entity s60x)
        (s59x7 :same-entity s61x)
        (s59x9 :same-entity s62x)
        (s57x :same-entity s63x8)
        (s63x3 :same-entity s64x2)
        (s64x9 :same-event s65x4)
        (s64x6 :same-event s66x4)
        (s59x15 :same-entity s69x2)
        (s69x9 :same-entity s70x)
        (s42i3 :same-entity s70i3)
        (s69x10 :same-entity s71x)
        (s70i3 :same-entity s71i3)
        (s69x11 :same-entity s72x6)
        (s69x12 :same-entity s73x)
        (s69x2 :same-entity s74x7)
        (s74x7 :same-entity s75x)
        (s71i3 :same-entity s75i4)
        (s47i2 :same-entity s75i5)
        (s75x :same-entity s76x)
        (s76x :same-entity s77x3)
        (s74x13 :same-event s78x15)
        (s76x :same-entity s78x5)
        (s78x5 :same-entity s79t)
        (s78x5 :same-entity s80x5)
        (s1c3 :same-entity s81c)
        (s81c :same-entity s82c)))

### Differences between run 1 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: 发布-01 :ARG1 游戏; 发布-01; 发布-01 :temporal date-entity; date-entity; date-entity :year 2009; date-entity :month 2; date-entity :day 5; 发布-01 :place country; country; country :name name; name :op1 "日本"; 发布-01 :aspect performance; name; identity-91 :aspect state
  you have, the gold does not: and; and :op1 identity-91; and :aspect state
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: name :op1 "金田一"; 章节 :mod 每个; 每个; 章节 :part 游戏; 游戏 :mod 此; 此; 作为-02 :manner 交替-01; 交替-01; 交替-01 :ARG0 and; 交替-01 :aspect performance
  you have, the gold does not: name :op1 "金田一一"; 章节 :mod None; None; 游戏 :part 章节; 作为-02 :manner None; None
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: 来到-01 :ARG0 一行人; 一行人; include-91 :ARG2 一行人; name :op2 "博士"; include-91 :aspect state; identity-91 :ARG1 island; identity-91; identity-91 :ARG2 胜地; 胜地; 旅游-01 :place 胜地; 旅游-01; 旅游-01 :aspect process; identity-91 :aspect state; 调查-01 :ARG0 一行人 ... (9 more)
  you have, the gold does not: 来到-01 :ARG0 人; 人; include-91 :ARG2 人; individual-person :mod None; None; island :mod None; None; 调查-01 :ARG0 人; 调查-01 :ARG1 现象; 现象 :mod None; None; 现象 :mod None; None; 现象 :mod thing ... (6 more)
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: name :op1 "金田一"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 刑事; 神隐-00 :ARG0 and; 神隐-00 :aspect performance; 寻找-01 :aspect process; 协助-02 :aspect process; 决定-01 :aspect performance
  you have, the gold does not: 寻找-01 :ARG0 individual-person; name :op1 "金田一一"; 神隐-00 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 刑事; 寻找-01 :aspect activity; 协助-02 :aspect state; consecutive :aspect performance
Sentence 5 (可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。)
  the gold has, you do not: but-91 :ARG1 杀-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 同学; 同学; 同学 :temporal 中学; 中学
  you have, the gold does not: but-91 :ARG1 寻找-01; but-91 :ARG2 杀-01; None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG3 None; None; None :mod None; None
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: 事件 :quant 很多; 很多; 奇怪-01 :aspect state; include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity ... (11 more)
  you have, the gold does not: consecutive; consecutive :op1 发现-01; 事件 :quant None; None; 调查-01 :aspect activity; consecutive :op2 包括-01; 包括-01; 包括-01 :ARG0 事件; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name; 描述-01 :ARG1 island ... (11 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 找出-01 :ARG1 真凶; identity-91 :ARG1 真凶; identity-91; identity-91 :ARG2 individual-person; identity-91 :aspect state; 找出-01 :temporal 最终; 最终; 找出-01 :mod 成功; 成功; and :op2 identity-91; identity-91; identity-91 :ARG1 身份; 身份 :possessor identity-91; 真实-01 :ARG0 身份 ... (10 more)
  you have, the gold does not: 找出-01 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 真凶; 找出-01 :temporal 之后; 之后; 找出-01 :mod None; None; and :op2 s7identity-91; s7identity-91; s7identity-91 :ARG1 身份; 身份 :possessor individual-person; 身份 :mod None; None ... (9 more)
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 来到-01 :reason 邀请-01; 邀请-01 :ARG2 来-01; 来-01; 来-01 :ARG0 individual-person; 来-01 :ARG1 island; 来-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: None; None :ARG1 来到-01; 来到-01 :mod None; None; 来到-01 :aspect performance; None :ARG2 邀请-01
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: but-91; but-91 :ARG1 发现-01; 神隐-00 :ARG0 and; 神隐-00; 神隐-00 :aspect performance; 发现-01 :ARG1 have-location-91; have-location-91; have-location-91 :ARG1 and; have-location-91 :ARG2 岛屿; 岛屿 :quant 1; 岛屿 :unit 个; 个; 看似-01 :ARG0 岛屿; 看似-01 ... (17 more)
  you have, the gold does not: None; None :ARG2 发现-01; None :ARG1 individual-person; None; 发现-01 :ARG1 None; None; None :ARG1 and; None :ARG2 岛屿; 岛屿 :mod None; None; island :part 岛屿; island :temporal None; None; None :op1 None ... (10 more)
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-00; 通信-00 :ARG0 person; 通信-00 :ARG2 individual-person; 通信-00 :instrument 徽章; 徽章 :mod 通信-01; 徽章 :mod 侦探; 侦探; 捡回-01 :ARG1 徽章; 捡回-01; 捡回-01 :ARG0 person; 捡回-01 :aspect performance; 通信-00 :aspect performance
  you have, the gold does not: 使用-01; 使用-01 :ARG0 person; 使用-01 :ARG1 徽章; 徽章 :mod None; None; 徽章 :mod None; None; 捡-01 :ARG1 徽章; 捡-01; 捡-01 :ARG0 person; 捡-01 :direction None; None; 捡-01 :aspect performance; 使用-01 :purpose 通信-01 ... (5 more)
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: 男子 :unit 名; 名; 杀-01 :place 图书馆; 图书馆; 人 :place 岛上; 岛上; 声称-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :mod 那; 那; 人 :unit 个; 个 ... (12 more)
  you have, the gold does not: 男子 :unit None; None; 杀-01 :place None; None; 人 :mod None; None; 人 :place None; None; None :op1 None; None; None :op1 None; 声称-01 :ARG1 s11identity-91; s11identity-91; s11identity-91 :ARG1 男子 ... (6 more)
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: 声称-01 :ARG0 individual-person; 声称-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 母亲; 母亲; have-rel-role-91 :ARG3 母亲; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person; identity-91 :aspect state; 声称-01 :aspect state; identity-91 :aspect state
  you have, the gold does not: 声称-01 :ARG0 真凶; 声称-01 :ARG1 identity-91; 声称-01 :aspect performance; None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG3 None; None; 发现-01 :mod None; None
Sentence 13 (但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。)
  the gold has, you do not: but-91; but-91 :ARG1 带走-01; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 领袖; 领袖 :mod 矿工; 矿工; identity-91 :aspect state; 带走-01 :temporal 随即; 随即
  you have, the gold does not: None; None :ARG2 带走-01; None :ARG1 individual-person; None; None :ARG2 领袖; 领袖 :mod None; None; 带走-01 :temporal 之后; 之后; 带走-01 :mod None; None
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 所在-01 :ARG1 island; 所在-01; 所在-01 :ARG0 individual-person; 所在-01 :aspect state; 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; 破解-01 :ARG1 案件; 破解-01 :aspect activity
  you have, the gold does not: None :ARG1 island; None; None :ARG0 individual-person; 袭击-01 :temporal None; None; None :op1 解破-00; 解破-00; 解破-00 :ARG0 individual-person; 解破-00 :ARG1 案件; 袭击-01 :mod None; None
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 餐厅 :place 海上; 海上; 馆 :topic 数据; 数据; 数据 :mod 乡土; 乡土; 炸毁-01 :quant 均; 均
  you have, the gold does not: 餐厅 :place None; None; 馆 :topic None; None; 馆 :mod None; None; 炸毁-01 :mod None; None
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 矿坑 :quant 1; 矿坑 :unit 个; 个; 废弃-01 :aspect state; 发现-01 :place 下; 下; 下 :op1 馆; 馆 :topic 资料; 资料; 资料 :mod 乡土; 乡土; 炸毁-01 :aspect performance
  you have, the gold does not: 发现-01 :place None; None; None :op1 馆; 馆 :topic None; None; 馆 :mod None; None
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 少年; 神隐-00 :temporal 当晚; 当晚; 废弃-01 :aspect performance; 神隐-00 :mod 亦; 亦
  you have, the gold does not: 神隐-00 :ARG1 团; 团 :part None; None; 团 :mod None; None; 神隐-00 :mod None; None; 神隐-00 :mod None; None
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: and; and :op1 发现-01; 发现-01 :ARG1 尸体; 尸体 :possessor and; and; and :op1 individual-person; name :op1 "箍"; name :op2 "山彻"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 记者; 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity ... (22 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG1 None; 发现-01 :op2 exist-91; exist-91 :ARG1 None; None; None :op1 None; exist-91 :mod None; None; None :op1 尸体; 尸体 :possessor individual-person; name :op1 "箍山"; name :op2 "彻"; None :ARG1 individual-person ... (24 more)
Sentence 19 (柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。)
  the gold has, you do not: 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 事件; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :instrument 炸弹; 炸弹; 袭击-01 :aspect performance; identity-91 :aspect state; exist-91 :ARG2 犯人; 犯人 :unit 个; 个 ... (10 more)
  you have, the gold does not: 发现-01 :ARG1 have-91; have-91; have-91 :possessor 事件; 事件 :mod None; None; None :instrument None; None; have-91 :possessum 犯人; 犯人 :unit None; None; None :ARG1 犯人; None; None :ARG2 None; None ... (4 more)
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: but-91; but-91 :ARG1 找出-01; 找出-01 :ARG1 者; identity-91 :ARG1 者; identity-91; identity-91 :ARG2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; 者 :ARG1 individual-person; 掌权-01 :aspect state; 掌权-01 :place 上; 上; 上 :op1 岛屿 ... (14 more)
  you have, the gold does not: None; None :ARG1 找出-01; 找出-01 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 者; None :ARG1 individual-person; None :ARG2 者; 掌权-01 :place None; None; None :op1 None; None; None :ARG1 individual-person; None ... (7 more)
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: and; and :op1 发现-01; 失忆-00 :ARG0 女孩; 失忆-00 :reason 目睹-01; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 杀人-01; 杀人-01; 杀人-01 :aspect performance; identity-91 :aspect state; 目睹-01 :aspect state; 失忆-00 :aspect state; 女孩 :unit 个; 个 ... (44 more)
  you have, the gold does not: None; None :op1 发现-01; 女孩 :unit None; None; 事件 :mod None; None; 失忆-00 :ARG1 女孩; 发现-01 :place None; None; None :op1 None; None; 发现-01 :temporal None; None; None :op1 解决-01 ... (14 more)
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: but-91; but-91 :ARG1 找出-01; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 真凶; identity-91 :aspect state; 找出-01 :medium 证词; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩; 失忆-00 :ARG0 女孩; 失忆-00 :aspect state; but-91 :ARG2 逃走-01
  you have, the gold does not: None; None :ARG1 找出-01; None :ARG1 individual-person; None; None :ARG2 真凶; 找出-01 :instrument 证词; 证词 :possessor 女孩; 失忆-00 :ARG1 女孩; None :ARG2 逃走-01
Sentence 23 (柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。)
  the gold has, you do not: 掌权-01 :aspect state; 掌权-01 :place island; 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 25; temporal-quantity :unit 年; 年; 调查-01 :aspect activity
  you have, the gold does not: 掌权-01 :ARG1 island; 惨剧 :temporal None; None; None :op1 None; None; None :quant 25; None :unit None; None; 调查-01 :aspect process; 参加-01 :mod None; None
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: 杀-01; 杀-01 :ARG1 and; and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 掌权-01 :aspect state; identity-91 :aspect state; have-rel-role-91 :ARG3 女儿; 女儿 ... (16 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 individual-person; None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG1 individual-person; None; None :ARG2 者; None :ARG1 individual-person; None :ARG2 者; None :ARG3 None; None ... (10 more)
Sentence 25 (柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。)
  the gold has, you do not: but-91; but-91 :ARG1 发现-01; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 女儿; 女儿; identity-91 :aspect state; 发现-01 :temporal 最终; 最终; 发现-01 :aspect performance; but-91 :ARG2 identity-91 ... (24 more)
  you have, the gold does not: None; None :ARG1 发现-01; None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG3 None; None; None :temporal None; None; None :aspect performance
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 掳走-01 :ARG1 and; and; and :op1 individual-person; and :op2 individual-person; 逃走-01 :aspect activity
  you have, the gold does not: 掳走-01 :ARG1 None; None; None :op1 individual-person; None :op2 individual-person; 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  the gold has, you do not: 公馆 :possessor individual-person; individual-person; individual-person :name name; name; name :op1 "三井"; name :op2 "镇长"; 带到-01 :temporal 后; 后; 后 :op1 侦破-01; 侦破-01 :aspect performance
  you have, the gold does not: 公馆 :possessor 镇长; 镇长; 镇长 :mod None; None; 带到-01 :temporal None; None; None :op1 侦破-01; 带到-01 :mod None; None
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91; but-91 :ARG2 包围-01; 包围-01 :mod 便; 便; 包围-01 :temporal 后; 后; 后 :op1 进入-01; 进入-01 :aspect performance
  you have, the gold does not: None; None :ARG2 包围-01; 公馆 :possessor 镇长; 镇长; 镇长 :mod None; None; 包围-01 :temporal None; None; None :op1 进入-01; 包围-01 :mod None; None
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 尸体 :unit 具; 具; 发现-01 :mod 还; 还; consecutive :op2 声称-01; include-91 :ARG1 and; and; and :op1 individual-person; and :op2 等; name :op2 "镇长"; 声称-01 :mod 则; 则 ... (1 more)
  you have, the gold does not: None; None :op1 发现-01; 尸体 :unit None; None; 发现-01 :mod None; None; None :op2 声称-01; include-91 :ARG1 None; None :ARG1 individual-person; None; None :ARG3 None; None; 声称-01 :aspect performance; None :op1 individual-person ... (1 more)
Sentence 30 (他们 亦 发现 了 土田 文子 。)
  the gold has, you do not: 发现-01 :mod 亦; 亦
  you have, the gold does not: 发现-01 :mod None; None
Sentence 31 (金田一 最后 揭露 真凶 为 日冲 龙平 。)
  the gold has, you do not: name :op1 "日冲"; name :op2 "龙平"; identity-91 :aspect state; 揭露-01 :temporal 最后; 最后; 揭露-01 :aspect state
  you have, the gold does not: name :op1 "日冲龙平"; 揭露-01 :temporal None; None; 揭露-01 :mod None; None; 揭露-01 :aspect performance
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: consecutive; consecutive :op1 困-01; include-91 :ARG1 and; and; and :op1 individual-person; and :op2 等; 困-01 :ARG2 中; 中; 中 :op1 小屋; 小屋 :mod 炸弹; 炸弹; 困-01 :aspect state; 困-01 :temporal 随即; 随即 ... (3 more)
  you have, the gold does not: None; None :op1 困-01; include-91 :ARG1 None; None; None :op1 individual-person; None :op2 等; 困-01 :ARG2 小屋; 小屋 :mod None; None; None :place 小屋; None; None :op1 小屋; 困-01 :mod None; None ... (4 more)
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 姊姊; 姊姊; identity-91 :aspect state; 表明-01 :temporal 之后; 之后; 表明-01 :aspect state
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG3 None; None; 表明-01 :temporal None; None; 表明-01 :mod None; None; 表明-01 :aspect performance
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: 游戏 :mod 此; 此; 结局 :unit 个; 个; identity-91 :ARG2 and; and; and :op1 结局; 结局 :topic individual-person; individual-person; individual-person :name name; and :op2 结局; 结局 :topic individual-person; individual-person; individual-person :name name ... (2 more)
  you have, the gold does not: None; None :op1 exist-91; 游戏 :mod None; None; 结局 :unit None; None; None :op2 identity-91; identity-91 :ARG2 None; identity-91 :mod None; None; None :op1 结局; 结局 :topic None; None; None :name name ... (3 more)
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  the gold has, you do not: 知道-01; 知道-01 :ARG0 individual-person; 知道-01 :ARG1 identity-91; 所谓-01 :ARG1 island; 所谓-01; 所谓-01 :aspect state; identity-91 :aspect state; 知道-01 :topic 结局; 结局; 结局 :topic individual-person; 知道-01 :aspect state
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 identity-91; None :ARG1 island; None; None :topic None; None; None :topic individual-person; None :aspect state
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and; and :op1 来到-01; 来到-01; 来到-01 :ARG0 person; 来到-01 :ARG1 island; 来到-01 :reason thing; 来到-01 :aspect performance; and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; individual-person ... (6 more)
  you have, the gold does not: None; None :ARG0 person; None :ARG1 island; None :reason thing; None :aspect performance
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: but-91; but-91 :ARG1 杀掉-01; name :op2 "巡警"; 杀掉-01 :temporal 说出-01; 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 25; temporal-quantity :unit 年; 年; 说出-01 :aspect process
  you have, the gold does not: None; None :ARG2 杀掉-01; individual-person :mod None; None; 杀掉-01 :temporal None; None; None :op1 说出-01; 惨剧 :temporal None; None; None :op1 None; None; None :quant 25; None :unit None; None ... (2 more)
Sentence 38 (他们 还 在 地下 矿坑 发现 大量 炸弹 。)
  the gold has, you do not: 炸弹 :quant 大量; 大量; 发现-01 :mod 还; 还; 发现-01 :place 矿坑; 矿坑; 矿坑 :place 地下; 地下
  you have, the gold does not: 炸弹 :quant None; None; 发现-01 :place None; None; None :mod None; None; 发现-01 :mod None; None
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and; and :op1 合作-01; 侦破-01 :aspect performance; 合作-01 :aspect state; and :op2 发现-01; 发现-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; identity-91 :aspect state; and :op3 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person ... (13 more)
  you have, the gold does not: None; None :op1 合作-01; 合作-01 :aspect activity; None :op2 发现-01; 发现-01 :ARG1 s39identity-91; s39identity-91; s39identity-91 :ARG1 真凶; s39identity-91 :ARG2 individual-person; None :op3 s39identity-91; s39identity-91; s39identity-91 :ARG1 individual-person; s39identity-91 :ARG2 individual-person; None :ARG1 individual-person; None ... (5 more)
Sentence 40 (柯南 之后 亦 击败 浅见 京太郎 。)
  the gold has, you do not: 击败-01; 击败-01 :ARG0 individual-person; 击败-01 :ARG1 individual-person; 击败-01 :mod 亦; 亦; 击败-01 :temporal 之后; 之后; 击败-01 :aspect performance
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 individual-person; None :temporal None; None; None :mod None; None; None :aspect performance
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: 知道-01; 知道-01 :ARG0 individual-person; 知道-01 :ARG1 identity-91; have-location-91 :ARG2 岛屿; have-location-91; have-location-91 :ARG1 person; identity-91 :aspect state; 知道-01 :topic 结局; 结局; 结局 :topic individual-person; 知道-01 :aspect state
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 identity-91; None :ARG1 岛屿; None; None :ARG0 person; None :topic None; None; None :topic individual-person; None :aspect state
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and; and :op1 回到-01; and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; 破案-01 :manner 连手; 连手; 破案-01 :aspect performance
  you have, the gold does not: None; None :op1 回到-01; None :op2 破案-00; 破案-00; 破案-00 :ARG0 None; None; None :op1 person; None :op2 individual-person; 破案-00 :aspect activity
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: but-91; but-91 :ARG1 杀掉-01; name :op2 "巡警"; 杀掉-01 :temporal 说出-01; 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 25; temporal-quantity :unit 年; 年; 说出-01 :aspect process
  you have, the gold does not: None; None :ARG2 杀掉-01; individual-person :mod None; None; 杀掉-01 :temporal None; None; None :op1 说出-01; 惨剧 :temporal None; None; None :op1 None; None; None :quant 25; None :unit None; None ... (2 more)
Sentence 44 (他们 还 遇到 鸟羽 美悠 。)
  the gold has, you do not: 遇到-01; 遇到-01 :ARG0 person; 遇到-01 :ARG1 individual-person; 遇到-01 :mod 还; 还; 遇到-01 :aspect performance
  you have, the gold does not: None; None :ARG0 person; None :ARG1 individual-person; None :mod None; None; None :aspect performance
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and; and :op1 合作-01; 侦破-01 :aspect performance; 合作-01 :aspect state; and :op2 发现-01; 发现-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; identity-91 :aspect state; and :op3 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person ... (13 more)
  you have, the gold does not: None; None :op1 合作-01; 合作-01 :aspect activity; None :op2 发现-01; 发现-01 :ARG1 s45identity-91; s45identity-91; s45identity-91 :ARG1 真凶; s45identity-91 :ARG2 individual-person; None :op3 s45identity-91; s45identity-91; s45identity-91 :ARG1 individual-person; s45identity-91 :ARG2 individual-person; None :ARG1 individual-person; None ... (5 more)
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  the gold has, you do not: but-91; but-91 :ARG1 带走-01
  you have, the gold does not: None; None :ARG2 带走-01; 带走-01 :mod None; None
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 击败-01; 击败-01 :ARG0 individual-person; 击败-01 :ARG1 individual-person; 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state; 击败-01 :temporal 最终; 最终; 击败-01 :aspect performance
  you have, the gold does not: None; None :ARG0 individual-person; None :ARG1 individual-person; None :temporal None; None; None :mod None; None; None :aspect performance
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 25; temporal-quantity :unit 年; 年; identity-91 :ARG2 consecutive; consecutive; consecutive :op1 找到-01; 找到-01 :place island; 找到-01 :aspect performance; consecutive :op2 杀掉-01; 杀掉-01 ... (24 more)
  you have, the gold does not: None; None :op1 知道-01; 惨剧 :temporal None; None; None :op1 None; None; None :quant 25; None :unit None; None; identity-91 :ARG2 找到-01; 找到-01 :ARG0 island; None :op2 杀-01; 杀-01; 杀-01 :ARG0 island ... (15 more)
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: and; and :op1 identity-91; include-91 :ARG1 and; and; and :op1 individual-person; and :op2 等; 生还-01 :place island; island; island :name name; name :op1 "夕闇岛"; and :op2 报复-01; 报复-01 :ARG2 者; 者; 掌权-01 :ARG0 者 ... (26 more)
  you have, the gold does not: None; None :op1 identity-91; include-91 :ARG1 None; None :op1 individual-person; None :op2 等; None :op2 报复-01; 报复-01 :ARG2 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 None; 人 :mod None; None; 报复-01 :manner 重现-01 ... (10 more)
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 发展-05; 发展-05 :ARG0 主线; 主线 :part 故事; 故事 :part 游戏; 形式 :mod 单线; 单线; 发展-05 :aspect performance; have-reason-91 :ARG2 进行-04; 游戏 :mod 此; 此; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 小说 ... (5 more)
  you have, the gold does not: None; None :ARG1 发展-05; 发展-05 :ARG1 主线; 故事 :part 主线; 故事 :possessor 游戏; 游戏 :mod None; None; 形式 :mod None; None; 发展-05 :aspect state; None :ARG2 进行-04; 形式 :topic None; None; None :mod None ... (2 more)
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: 游戏 :quant 大部分; 大部分; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 侦查-01; 侦查-01; 侦查-01 :aspect process; 进行-04 :aspect performance
  you have, the gold does not: 游戏 :quant None; None; 游戏 :mod None; None; 形式 :topic None; None; 进行-04 :aspect state
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and; and :op1 选择-01; 选择-01 :manner 需要-02; 需要-02 :ARG2 触-01; 触-01 :manner 轻; 轻; 触-01 :aspect performance; and :op2 identity-91; identity-91 :ARG2 and; and; and :op1 指令; 指令 :purpose 对话-01; 对话-01; 对话-01 :aspect process ... (24 more)
  you have, the gold does not: None; None :op1 需要-02; 需要-02 :ARG2 选择-01; 选择-01 :instrument 触-01; 触-01 :manner None; None; None :op2 identity-91; identity-91 :ARG2 None; identity-91 :mod None; None; None :op1 指令; 指令 :purpose None; None; None :aspect process ... (17 more)
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 指令 :purpose 对话-01; 对话-01; 对话-01 :aspect process; 让-02 :ARG2 and; and; and :op1 沟通-01; 角色 :mod 不同; 不同; 角色 :refer-number plural; 沟通-01 :aspect performance; and :op2 获取-01; 获取-01 :ARG1 and; and; and :op1 信息 ... (4 more)
  you have, the gold does not: None; None :op1 让-02; 指令 :purpose None; None; None :aspect process; 让-02 :ARG2 沟通-01; 角色 :mod None; None; 沟通-01 :aspect activity; None :op2 获取-01; 获取-01 :ARG1 or; or; or :op1 信息; 信息 :mod None ... (4 more)
Sentence 54 (「 移动 」 指令 能 让玩家 移动 至 不同 地点 。)
  the gold has, you do not: 指令 :purpose 移动-01; 移动-01; 移动-01 :aspect process; 让-02 :ARG2 移动-01; 移动-01; 移动-01 :ARG0 玩家; 移动-01 :goal 地点; 地点 :mod 不同; 不同; 移动-01 :aspect performance
  you have, the gold does not: 指令 :purpose None; None; None :aspect process; 让-02 :ARG2 s54x移动01; s54x移动01; s54x移动01 :ARG0 玩家; s54x移动01 :goal 地点; 地点 :mod None; None; s54x移动01 :aspect activity
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 指令 :purpose 调查-01; 调查-01; 调查-01 :aspect process; 让-02 :ARG2 调查-01; 调查-01; 调查-01 :ARG0 玩家; 调查-01 :ARG1 事物; 可疑-01 :aspect state; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 玩家; 所在-01 :aspect state; 调查-01 :aspect performance
  you have, the gold does not: 指令 :purpose None; None; None :aspect process; 让-02 :ARG2 s55x调查01; s55x调查01; s55x调查01 :ARG0 玩家; s55x调查01 :ARG1 事物; s55x调查01 :aspect activity
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 词 :mod 关键; 关键; 词 :mod 关键; 关键; 得-01 :aspect performance; identity-91 :ARG2 and; and; and :op1 证据; and :op2 证言; and :op3 证人; identity-91 :aspect state; 检查-01 :aspect performance
  you have, the gold does not: None; None :op1 让-02; 词 :mod None; None; 检查-01 :ARG0 玩家; 词 :mod None; 检查-01 :aspect activity; None :op2 identity-91; identity-91 :ARG2 None; None :op1 证据; None :op2 证言; None :op3 证人
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: 指令 :mod 特别; 特别; identity-91 :ARG2 and; and; and :op1 指令; 启动-01 :ARG0 指令; 对决-01 :ARG0 and; and; and :op1 主角; and :op2 真凶; 对决-01 :aspect performance; 启动-01 :aspect performance; and :op2 使用-01; 徽章 :purpose 通信-00 ... (3 more)
  you have, the gold does not: 指令 :mod None; None; identity-91 :ARG2 None; None; None :op1 指令; 指令 :purpose 启动-01; 对决-01 :ARG0 主角; 对决-01 :ARG2 真凶; 启动-01 :aspect process; None :op2 使用-01; 徽章 :mod None; None; 使用-01 :aspect process
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02; 让-02 :ARG0 系统; 系统; 系统 :part 词; 词; 词 :mod 关键; 关键; 使用-01 :ARG1 系统; 使用-01; 使用-01 :ARG0 游戏; 游戏; 游戏 :mod 此; 此; 使用-01 :aspect state ... (31 more)
  you have, the gold does not: None; None :ARG1 结合-01; 结合-01; 结合-01 :ARG0 玩家; 结合-01 :ARG1 关键词; 关键词; 关键词 :mod None; None; 结合-01 :aspect process; None :ARG2 检查-01; 检查-01 :ARG1 得-01; 得-01 :ARG1 关键词; 关键词; 检查-01 :aspect process
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: 游戏 :mod 此; 此; identity-91 :ARG2 and; and; and :op1 调查; 调查; 调查 :instrument 俯视图; 俯视图; and :op2 调查; 调查; 调查 :mod 3d; 3d; and :op3 调查; 调查 ... (20 more)
  you have, the gold does not: None; None :op1 包含-01; 调查 :quant 3; 调查 :unit None; None; 调查 :mod None; None; None :op2 identity-91; identity-91 :ARG2 None; identity-91 :mod None; None; None :op1 调查-01; 调查-01; 调查-01 :instrument None ... (9 more)
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :instrument 俯视图; 俯视图; identity-91 :ARG2 调查-01; 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 and; and; and :op1 人; 不同-01 :ARG0 人 ... (12 more)
  you have, the gold does not: None; None :ARG1 调查-01; 调查-01 :instrument None; None; None :ARG2 利用-01; 利用-01; 利用-01 :ARG0 调查-01; 利用-01 :ARG1 所在地; 所在地; None :ARG1 所在地; None; None :ARG0 None; None; None :op1 人 ... (8 more)
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :mod 3d; 3d; identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 让-02; 让-02 :ARG1 检查-01; 部分 :mod 每个; 每个; 部分 :part 证物; 检查-01 :aspect performance; have-reason-91 :ARG2 显示-01 ... (7 more)
  you have, the gold does not: None; None :ARG1 调查-01; 调查-01; 调查-01 :mod None; None; None :ARG2 None; None; None :op1 显示-01; 显示-01 :ARG0 调查-01; 证物 :part 部分; 显示-01 :manner None; None; None :mod None; None ... (8 more)
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :instrument 笔记; 笔记; identity-91 :ARG2 and; and; and :op1 检查-01; 检查-01 :aspect performance; and :op2 填写-01; 填写-01 :aspect performance; identity-91 :aspect state
  you have, the gold does not: None; None :ARG1 调查-01; 调查-01; 调查-01 :instrument None; None; None :ARG2 None; None; None :op1 检查-01; 检查-01 :aspect process; None :op2 填写-01; 填写-01 :aspect process
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 解决-01 :aspect process; 进入-01 :temporal 后; 后; 后 :op1 使用-01; 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state; 进入-01 :aspect performance
  you have, the gold does not: 进入-01 :temporal None; None; None :op1 使用-01; 指令 :mod None; None; 进入-01 :mod None; None; 进入-01 :aspect process
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: 分为-01; 分为-01 :ARG1 阶段; 解决-01 :aspect process; 分为-01 :ARG2 部分; 部分; 部分 :quant 2; identity-91 :ARG1 部分; identity-91; identity-91 :ARG2 and; and; and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 概念图 ... (10 more)
  you have, the gold does not: None; None :ARG1 阶段; None :ARG2 None; None; None :op1 图; 图; 图 :mod None; None; 图 :topic None; None; None :op2 对峙-01; 对峙-01 :ARG0 玩家; 玩家; 对峙-01 :ARG2 犯人 ... (1 more)
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02; 需要-02 :ARG0 玩家; 需要-02 :ARG1 放置-01; 词 :mod 关键; 关键; 词 :mod 不同; 不同; 放置-01 :place 位置; 位置 :mod 不同; 不同; 位置 :part 概念图; 概念图; 放置-01 :aspect performance; 需要-02 :temporal 组织-02 ... (6 more)
  you have, the gold does not: None; None :ARG0 玩家; None :ARG2 放置-01; 放置-01 :ARG0 玩家; 词 :mod None; None; 词 :mod None; None; 放置-01 :ARG2 位置; 位置 :mod None; 图 :part 位置; 图; 图 :mod None; None ... (9 more)
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: 需要-02; 需要-02 :ARG0 玩家; 需要-02 :ARG2 出示-01; 证物 :mod 不同; 不同; implicit-argument :ARG1 自辩; implicit-argument; 反驳-01 :aspect performance; 出示-01 :aspect performance; 需要-02 :topic 对峙-01; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家 ... (2 more)
  you have, the gold does not: None; None :ARG0 玩家; None :ARG2 出示-01; 证物 :mod None; None; 自辩 :possessor 犯人; 犯人; 反驳-01 :ARG2 犯人; 反驳-01 :aspect process; 出示-01 :aspect process; None :topic 对峙-01; 对峙-01 :ARG0 玩家; 对峙-01 :ARG2 犯人; 犯人 ... (1 more)
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 扣减-00; 扣减-00 :ARG1 生命条; 生命条; 生命条 :possessor 玩家; 扣减-00 :temporal 出示-01; 关键词 :mod 错误; 错误; 扣减-00 :aspect performance
  you have, the gold does not: None; None :ARG1 条; 条; 条 :mod None; None; 条 :possessor None; None; None :refer-number singular; None :refer-person 3rd; None :temporal None; None; None :op1 出示-01; 关键词 :mod None; None ... (1 more)
Sentence 68 (若 生命 条 下跌 至 零 ， 游戏 将会 结束 。)
  the gold has, you do not: have-condition-91; have-condition-91 :ARG1 结束-01; 结束-01 :aspect performance; have-condition-91 :ARG2 下跌-02; 下跌-02; 下跌-02 :ARG0 生命条; 生命条; 下跌-02 :ARG1 energy-quantity; energy-quantity; energy-quantity :quant 0; 下跌-02 :aspect performance
  you have, the gold does not: None; None :ARG1 结束-01; 结束-01 :aspect process; None :ARG2 下降-02; 下降-02; 下降-02 :ARG0 条; 条; 条 :mod None; None; 下降-02 :ARG1 None; None; None :quant 0; 下降-02 :aspect process
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 游戏 :mod 此; 此; 游戏 :quant 不少; 不少; 游戏 :mod 小; 小; 包括-01 :ARG1 and; and; and :op1 游戏; 游戏 :topic 足球; 足球; and :op2 游戏; 游戏 :topic 滑板; 滑板 ... (14 more)
  you have, the gold does not: None; None :op1 附设-01; 游戏 :quant None; None; 游戏 :mod None; None; 附设-01 :mod None; None; None :op2 包括-01; 包括-01 :ARG1 None; None :op1 游戏; 游戏 :topic None; None; None :op2 游戏 ... (12 more)
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :topic 足球; 足球; identity-91 :ARG2 控制-01; 踢-01 :ARG1 足球; 足球; 踢-01 :goal 上; 上; 上 :op1 标靶; 控制-01 :purpose 得分-00; 得分-00; 得分-00 :ARG0 individual-person; 得分-00 :aspect performance ... (8 more)
  you have, the gold does not: None; None :ARG1 游戏; 游戏 :topic None; None; None :ARG2 控制-01; 控制-01 :ARG2 踢-01; 踢-01 :ARG1 s70x足球; s70x足球; 踢-01 :goal None; None; None :op1 标靶; 踢-01 :ARG2 得分-01; 得分-01; 得分-01 :ARG0 individual-person ... (7 more)
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :topic 滑板; 滑板; identity-91 :ARG2 控制-01; 到达-01 :ARG0 individual-person; 到达-01 :temporal 尽快; 尽快; 控制-01 :aspect performance; identity-91 :aspect state
  you have, the gold does not: None; None :ARG1 游戏; 游戏 :topic None; None; None :ARG2 控制-01; 控制-01 :ARG2 None; None; None :op1 避过-01; None :op2 到达-01; 到达-01 :mod None; None; 控制-01 :aspect activity
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :topic 拆除-01; 拆除-01; 拆除-01 :ARG1 炸弹; 炸弹 :mod 定时; 定时; 拆除-01 :aspect process; identity-91 :ARG2 拆除-01; 拆除-01; 拆除-01 :ARG1 炸弹; 炸弹; 拆除-01 :temporal 内; 内 ... (6 more)
  you have, the gold does not: None; None :ARG1 游戏; 游戏 :topic None; None; None :ARG1 炸弹; 炸弹 :mod None; None; None :ARG2 s72x拆除01; s72x拆除01; s72x拆除01 :ARG1 炸弹; s72x拆除01 :temporal None; None; None :op1 None; None ... (3 more)
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :topic 解除-01; 解除-01; 解除-01 :ARG1 锁; 解除-01 :aspect process; identity-91 :ARG2 重组-01; consecutive :cause 重组-01; consecutive; consecutive :op1 通过-02; 通过-02; 通过-02 :ARG0 球; 通过-02 :ARG1 轨道; 通过-02 :aspect performance ... (9 more)
  you have, the gold does not: None; None :ARG1 游戏; 游戏 :topic None; None; None :ARG1 锁; None :ARG2 重组-01; 重组-01 :purpose 使-01; 使-01; 使-01 :ARG1 球; 使-01 :ARG2 到达-01; 到达-01 :path 轨道; 到达-01 :aspect process; 使-01 :aspect process; 重组-01 :aspect process
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: and; and :op1 宣布-01; identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏; 游戏 :topic 解谜; 解谜; 游戏 :topic 冒险; 冒险; 游戏 :quant 1; 游戏 :unit 个 ... (31 more)
  you have, the gold does not: None; None :op1 宣布-01; identity-91 :ARG1 s74x游戏; s74x游戏; s74x游戏 :mod None; None; identity-91 :ARG2 s74x游戏; s74x游戏; s74x游戏 :mod None; None; s74x游戏 :topic None; None; s74x游戏 :medium None; None ... (19 more)
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 合作-01 :ARG0 and; and; and :op1 individual-person; and :op2 individual-person; name :op1 "金田一"; identity-91 :ARG1 and; identity-91; identity-91 :ARG2 名侦探; 名侦探 ... (19 more)
  you have, the gold does not: None; None :ARG1 游戏; 游戏 :mod None; None; None :ARG2 游戏; 合作-01 :ARG1 游戏; 合作-01 :ARG0 None; None; None :op1 individual-person; None :op2 individual-person; name :op1 "金田一一"; 游戏 :medium None; None; None :name name ... (2 more)
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏 :mod 纪念-01; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; 创刊-01 :ARG0 and; and; and :op1 magazine; and :op2 magazine ... (5 more)
  you have, the gold does not: None; None :ARG1 游戏; 游戏 :mod None; None; None :ARG2 游戏; 纪念-01 :ARG1 游戏; 周年 :quant 50; 周年 :mod 创刊-01; 创刊-01 :ARG1 None; None; None :op1 magazine; None :op2 magazine; 纪念-01 :aspect state
Sentence 77 (此 游戏 的 销量 不错 。)
  the gold has, you do not: 不错-01; 不错-01 :ARG0 销量; 销量 :mod 游戏; 游戏 :mod 此; 此; 不错-01 :aspect state
  you have, the gold does not: None; None :ARG0 销量; 销量 :possessor 游戏; 游戏 :mod None; None; None :aspect state
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: and; and :op1 售出-01; 游戏 :unit 套; 套; 售出-01 :mod 共; 共; 售出-01 :temporal 星期; 星期 :unit 个; 个; 后 :duration 星期; 后; 后 :op1 发布-01; and :op2 identity-91; 游戏 :mod 此 ... (12 more)
  you have, the gold does not: None; None :op1 售出-01; 售出-01 :ARG0 游戏; 游戏 :mod None; None; 游戏 :unit None; None; 售出-01 :temporal None; None; None :op1 星期; 星期 :unit None; None; 星期 :temporal None; None ... (14 more)
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: and; and :op1 下降-02; 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 游戏 :unit 套; 套; 下降-02 :temporal 星期; 星期 :unit 个; 个; 接着-01 :ARG1 星期; 接着-01; 接着-01 :aspect state ... (7 more)
  you have, the gold does not: None; None :op1 下降-02; 销量 :possessor 游戏; 游戏 :mod None; None; 游戏; 游戏 :unit None; None; 下降-02 :temporal None; None; None :op1 星期; 星期 :unit None; None; 星期 :temporal None ... (6 more)
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: and; and :op1 售出-01; 游戏 :unit 套; 套; 售出-01 :mod 共; 共; 售出-01 :temporal 星期; 星期 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 星期 :temporal date-entity; date-entity; date-entity :year 2009; date-entity :month 2 ... (13 more)
  you have, the gold does not: None; None :op1 售出-01; 售出-01 :ARG0 游戏; 游戏 :mod None; None; 游戏 :unit None; None; 售出-01 :temporal None; None; None :op1 星期; 星期 :ord None; None; None :value 2; None :value 6 ... (14 more)
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939; 游戏 :unit 套; 套; 售出-01 :mod 已; 已; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity
  you have, the gold does not: 售出-01 :ARG0 游戏; 游戏 :mod None; None; 游戏; 游戏 :quant 73929; 游戏 :unit None; None; 售出-01 :temporal None; None; None :op1 date-entity; 售出-01 :mod None; None
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  the gold has, you do not: 售出-01 :ARG1 逾-01; 逾-01; 逾-01 :ARG1 游戏; 游戏 :unit 套; 套; 逾-01 :aspect state
  you have, the gold does not: 售出-01 :ARG0 游戏; 游戏 :mod None; None; 售出-01 :ARG1 None; None; None :ARG1 游戏; 游戏; 游戏 :unit None; None; 售出-01 :temporal None; None; None :op1 date-entity; date-entity; date-entity :year 2013 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative 发布-01(s1)); (作为-02(s2) :overlap 交替-01(s2)); (author :full-affirmative 交替-01(s2)); (game(s1) :same-entity 游戏(s2)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (individual-person(s2) :same-entity individual-person(s3)); (来到-01(s3) :after 遇上-01(s4)); (遇上-01(s4) :after 决定-01(s4)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (协助-02(s4) :unspecified 寻找-01(s4)); (person(s4) :full-affirmative 决定-01(s4)); (决定-01(s4) :unspecified 协助-02(s4)); (author :full-affirmative person(s4)); (一行人(s3) :same-entity person(s4)) ... (601 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before s24); (author :full-affirmative s24); (author :full-affirmative s24); (游戏(s1) :same-entity 游戏(s2)); (author :full-affirmative s24); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 调查-01(s3)); (document-creation-time :before 遇上-01(s4)); (遇上-01(s4) :before 决定-01(s4)); (author :full-affirmative s24); (author :full-affirmative 遇上-01(s4)); (author :full-affirmative 决定-01(s4)); (author :full-affirmative 协助-02(s4)); (author :full-affirmative 寻找-01(s4)); (document-creation-time :before 寻找-01(s5)); (author :full-affirmative s24); (document-creation-time :before 发现-01(s6)); (author :full-affirmative s24); (author :full-affirmative 包括-01(s6)); (document-creation-time :before 找出-01(s7)); (author :full-affirmative s24); (author :full-affirmative s7identity-91(s7)); (author :full-affirmative s24); (document-creation-time :before 发现-01(s9)); (author :full-affirmative s24); (document-creation-time :before 使用-01(s10)); (author :full-affirmative s24) ... (181 more)

### Differences between run 2 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: 游戏 :unit 款; 款; 发布-01 :ARG1 游戏
  you have, the gold does not: None; None :op1 identity-91; 游戏 :unit None; None; None :op2 发布-01; 发布-01 :ARG1 game
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: 作为-02 :ARG0 and; and; and :op1 individual-person; and :op2 individual-person; name :op1 "金田一"; 作为-02 :ARG1 主角; 主角; 作为-02 :ARG2 章节; 章节; 章节 :mod 每个; 每个; 章节 :part 游戏; 游戏 :mod 此; 此 ... (4 more)
  you have, the gold does not: 作为-02 :ARG0 None; None; None :op1 individual-person; None :op2 individual-person; name :op1 "金田一一"; 作为-02 :ARG1 None; None; 作为-02 :ARG2 None; None; None :mod None; None; 游戏 :part None; 游戏 :mod None; None ... (2 more)
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: 来到-01 :ARG0 一行人; 一行人; include-91 :ARG2 一行人; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; and :op3 individual-person; individual-person ... (26 more)
  you have, the gold does not: 来到-01 :ARG0 人; 人; 人 :mod None; None; None :ARG2 人; None; None :ARG1 None; None; None :op1 s3individual-person; s3individual-person; s3individual-person :name name; None :op2 None; None; None :name name ... (21 more)
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: consecutive; consecutive :op1 遇上-01; consecutive :op2 决定-01; 寻找-01 :ARG1 and; and; and :op1 individual-person; name :op1 "金田一"; and :op2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 刑事; 刑事; 神隐-00 :ARG0 and; 神隐-00 :aspect performance ... (2 more)
  you have, the gold does not: None; None :op1 遇上-01; None :op2 决定-01; 寻找-01 :ARG0 person; 寻找-01 :ARG1 None; None; None :op1 individual-person; name :op1 "金田一一"; 神隐-00 :ARG1 individual-person; 神隐-00 :ARG1 individual-person; None :op2 individual-person; None :ARG1 individual-person; None; None :ARG2 None ... (2 more)
Sentence 5 (可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。)
  the gold has, you do not: but-91; but-91 :ARG1 杀-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 同学; 同学; 同学 :temporal 中学; 中学; 杀-01 :temporal 期间; 期间; 期间 :op1 寻找-01; 寻找-01; 寻找-01 :ARG1 individual-person ... (1 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 杀-01; None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG3 None; None; None :mod None; None; 杀-01 :temporal None; None; None :op1 None ... (3 more)
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: 发现-01 :ARG1 事件; 事件; 事件 :quant 很多; 很多; 奇怪-01 :ARG0 事件; 奇怪-01; 奇怪-01 :aspect state; include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; name :op1 "另"; name :op2 "一个" ... (29 more)
  you have, the gold does not: 发现-01 :ARG1 None; None; None :quant None; None; None :ARG0 None; None; None :aspect state; None :ARG2 None; None; None :ARG1 None; None; None :op1 None; None; None :mod None ... (31 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: and; and :op1 找出-01; 找出-01 :ARG1 真凶; 真凶; identity-91 :ARG1 真凶; identity-91; identity-91 :ARG2 individual-person; identity-91 :aspect state; 找出-01 :temporal 最终; 最终; 找出-01 :mod 成功; 成功; and :op2 identity-91; identity-91 ... (12 more)
  you have, the gold does not: None; None :op1 找出-01; 找出-01 :ARG1 individual-person; None :ARG1 individual-person; None; None :ARG2 None; None; 找出-01 :mod None; None; 找出-01 :mod None; None; None :op2 s7identity-91; s7identity-91; s7identity-91 :ARG1 身份 ... (9 more)
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 来到-01 :reason 邀请-01; 邀请-01 :ARG2 来-01; 来-01; 来-01 :ARG0 individual-person; 来-01 :ARG1 island; 来-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: None; None :ARG1 来到-01; 来到-01 :aspect performance; None :ARG2 邀请-01; None :mod None; None
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: but-91; but-91 :ARG1 发现-01; 发现-01 :ARG0 and; and; and :op1 individual-person; and :op2 individual-person; 神隐-00 :ARG0 and; 发现-01 :ARG1 have-location-91; have-location-91; have-location-91 :ARG1 and; have-location-91 :ARG2 岛屿; 岛屿 :unit 个; 个; 看似-01 :ARG0 岛屿 ... (25 more)
  you have, the gold does not: None; None :ARG1 神隐-00; 神隐-00 :ARG1 individual-person; None :ARG2 None; None; None :op1 发现-01; 发现-01 :ARG0 s9and; s9and; s9and :op1 individual-person; s9and :op2 individual-person; 发现-01 :ARG1 None; None; None :ARG1 s9and; None :ARG2 岛屿 ... (27 more)
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-00; 通信-00 :ARG0 person; 通信-00 :ARG2 individual-person; 通信-00 :instrument 徽章; 徽章; 徽章 :mod 通信-01; 通信-01 :aspect process; 徽章 :mod 侦探; 侦探; 捡回-01 :ARG1 徽章; 捡回-01; 捡回-01 :ARG0 person; 捡回-01 :aspect performance; 通信-00 :aspect performance
  you have, the gold does not: 通信-01 :ARG0 person; 通信-01 :ARG1 individual-person; 通信-01 :instrument None; None; None :mod None; None; None :mod None; None; None :ARG1 None; None; None :ARG0 person; None :ARG1 None; None; None :aspect performance ... (1 more)
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: consecutive; consecutive :op1 杀-01; 杀-01 :ARG1 男子; 男子; 男子 :quant 1; 男子 :unit 名; 名; 杀-01 :place 图书馆; 图书馆; 杀-01 :temporal 之后; 之后; consecutive :op2 声称-01; 声称-01 :ARG0 人; 人 ... (25 more)
  you have, the gold does not: None; None :op1 杀-01; 杀-01 :ARG1 None; None; None :quant 1; None :unit None; None; None :ARG1-of? None; 杀-01 :place None; None; None :op2 声称-01; 声称-01 :ARG0 None; None; None :mod None ... (15 more)
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: 发现-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; 真凶; identity-91 :ARG2 individual-person; 声称-01 :ARG0 individual-person; 声称-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 母亲; 母亲; have-rel-role-91 :ARG3 母亲; have-rel-role-91; have-rel-role-91 :ARG2 individual-person ... (8 more)
  you have, the gold does not: 发现-01 :ARG1 None; None; None :op1 None; None; None :ARG1 None; None; None :ARG2 person; person; person :refer-person 3rd; person :refer-number singular; 声称-01 :ARG0 person; 声称-01 :ARG1 None; None :ARG1 person; None :ARG2 individual-person ... (9 more)
Sentence 13 (但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。)
  the gold has, you do not: but-91; but-91 :ARG1 带走-01; name :op1 "日冲龙平"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 领袖; 领袖; 领袖 :mod 矿工; 矿工; identity-91 :aspect state; 带走-01 :temporal 随即; 随即
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 带走-01; name :op1 "日冲"; name :op2 "龙平"; None :ARG1 individual-person; None; None :ARG2 None; None; None :mod None; None; individual-person :ARG1-of? None; 带走-01 :temporal None ... (3 more)
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 所在-01 :ARG1 island; 所在-01; 所在-01 :ARG0 individual-person; 所在-01 :aspect state; 袭击-01 :instrument 炸弹; 炸弹; 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; 破解-01 :ARG1 案件; 案件; 破解-01 :aspect activity
  you have, the gold does not: None :ARG1 island; None; None :ARG0 individual-person; 袭击-01 :instrument None; None; 袭击-01 :mod None; None; 袭击-01 :temporal None; None; None :op1 解决-01; 解决-01; 解决-01 :ARG0 individual-person; 解决-01 :ARG1 None; None ... (1 more)
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 炸毁-01 :ARG1 and; and; and :op1 轮船; 轮船; and :op2 餐厅; 餐厅; 餐厅 :place 海上; 海上; and :op3 馆; 馆; 馆 :topic 数据; 数据; 数据 :mod 乡土; 乡土 ... (2 more)
  you have, the gold does not: 炸毁-01 :ARG1 None; None; None :op1 None; None; None :op2 None; None; None :place None; None; None :op3 None; None; None :mod None; None; None :topic None; None ... (2 more)
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 发现-01 :ARG1 矿坑; 矿坑; 矿坑 :quant 1; 矿坑 :unit 个; 个; 废弃-01 :ARG1 矿坑; 废弃-01; 废弃-01 :aspect state; 发现-01 :place 下; 下; 下 :op1 馆; 馆; 馆 :topic 资料; 资料 ... (5 more)
  you have, the gold does not: 发现-01 :ARG1 None; None; None :quant 1; None :unit None; None; None :ARG1 None; None; None :aspect state; 发现-01 :place None; None; None :op1 None; None; None :mod None; None ... (5 more)
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 少年; 神隐-00 :temporal 当晚; 当晚; 神隐-00 :temporal 调查-01; 调查-01 :ARG0 团; 调查-01 :ARG1 矿坑; 矿坑; 废弃-01 :ARG1 矿坑; 废弃-01 ... (3 more)
  you have, the gold does not: 神隐-00 :ARG1 None; None; None :part None; None; None :mod None; None; None :mod None; None :part None; 神隐-00 :mod None; None; 神隐-00 :temporal None; None; None :op1 调查-01; 调查-01 :ARG0 None ... (5 more)
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: and; and :op1 发现-01; 发现-01 :ARG1 尸体; 尸体; 尸体 :possessor and; and; and :op1 individual-person; name :op1 "箍"; name :op2 "山彻"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 记者; 记者; 调查-01 :ARG0 记者 ... (32 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG1 None; None; None :possessor None; None :op2 individual-person; None :possessor individual-person; None :op1 individual-person; name :op1 "箍山"; name :op2 "彻"; None :ARG1 individual-person; None; None :ARG2 None; None ... (27 more)
Sentence 19 (柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。)
  the gold has, you do not: 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 事件; 事件; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :instrument 炸弹; 炸弹; 袭击-01 :aspect performance; identity-91 :aspect state; exist-91 :ARG2 犯人; 犯人 ... (18 more)
  you have, the gold does not: 发现-01 :ARG1 None; None; None :ARG1 None; None; None :mod None; None; None :instrument None; None; None :ARG2 None; None; None :quant 2; None :unit None; None; None :ARG2 None ... (12 more)
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: but-91; but-91 :ARG1 找出-01; 找出-01 :ARG1 者; 者; 抄袭-01 :ARG0 者; 抄袭-01; 抄袭-01 :aspect performance; identity-91 :ARG1 者; identity-91; identity-91 :ARG2 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; 者 :ARG1 individual-person ... (24 more)
  you have, the gold does not: None; None :ARG1 找出-01; 找出-01 :ARG1 None; None; None :ARG1 None; None; None :ARG0 None; None; None :ARG0 None; None; None :place None; None; None :op1 None; None ... (17 more)
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: and; and :op1 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 女孩; 女孩; 失忆-00 :ARG0 女孩; 失忆-00; 失忆-00 :reason 目睹-01; 目睹-01; 目睹-01 :ARG0 女孩; 目睹-01 :ARG1 事件; 事件 ... (72 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG0 s21individual-person; s21individual-person; s21individual-person :name name; 发现-01 :ARG1 None; None; None :quant 1; None :unit None; None; None :ARG0 None; None; None :ARG1 None; None ... (39 more)
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: but-91; but-91 :ARG1 找出-01; 找出-01 :ARG0 individual-person; individual-person; individual-person :name name; 找出-01 :ARG1 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 真凶; 真凶; identity-91 :aspect state; 找出-01 :medium 证词 ... (10 more)
  you have, the gold does not: None; None :ARG1 找出-01; 找出-01 :ARG0 s22individual-person; s22individual-person; s22individual-person :name name; 找出-01 :ARG1 None; None; None :name name; None :ARG1 None; None; None :ARG2 None; None; 找出-01 :instrument None; None ... (8 more)
Sentence 23 (柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。)
  the gold has, you do not: 参加-01 :ARG1 宴会; 宴会; 举办-01 :ARG1 宴会; 举办-01; 举办-01 :ARG0 者; 者; 掌权-01 :ARG0 者; 掌权-01; 掌权-01 :aspect state; 掌权-01 :place island; island; island :name name; 举办-01 :aspect performance; 调查-01 :ARG0 individual-person ... (10 more)
  you have, the gold does not: 参加-01 :ARG1 None; None; None :ARG1 None; None; None :ARG0 None; None; None :ARG0 None; None; None :place None; None; None :name name; 调查-01 :ARG1 None; None; None :temporal None ... (9 more)
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: 杀-01 :ARG1 and; and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 者; 掌权-01 :ARG0 者; 掌权-01; 掌权-01 :aspect state; identity-91 :aspect state ... (20 more)
  you have, the gold does not: 杀-01 :ARG1 None; None; None :op1 individual-person; None :ARG1 individual-person; None; None :ARG2 individual-person; None :ARG1 individual-person; None; None :ARG2 None; None; None :ARG0 None; None; None :ARG0 None; None :ARG1 individual-person ... (12 more)
Sentence 25 (柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。)
  the gold has, you do not: but-91; but-91 :ARG1 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; 真凶; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91 ... (31 more)
  you have, the gold does not: None; None :ARG1 发现-01; 发现-01 :ARG0 s25individual-person; s25individual-person; s25individual-person :name name; 发现-01 :ARG1 None; None; None :ARG1 None; None; None :ARG2 s25individual-person; s25individual-person; s25individual-person :name name; None :ARG1 s25individual-person; None ... (22 more)
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 掳走-01 :ARG1 and; and; and :op1 individual-person; and :op2 individual-person; 掳走-01 :temporal 逃走-01; 逃走-01 :aspect activity
  you have, the gold does not: 掳走-01 :ARG1 None; None; None :op1 individual-person; None :op2 individual-person; 掳走-01 :temporal None; None; None :op1 逃走-01; 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  the gold has, you do not: 带到-01 :ARG2 公馆; 公馆; 公馆 :possessor individual-person; name :op2 "镇长"; 带到-01 :temporal 后; 后; 后 :op1 侦破-01; 侦破-01 :ARG1 案件; 案件
  you have, the gold does not: 带到-01 :ARG2 None; None; None :possessor individual-person; None :ARG1 individual-person; None; None :ARG3 None; None; 带到-01 :mod None; None; 带到-01 :temporal None; None; None :op1 侦破-01; 侦破-01 :ARG1 None; None
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91; but-91 :ARG2 包围-01; 包围-01 :ARG0 矿工; 矿工; 包围-01 :ARG1 公馆; 公馆; 包围-01 :mod 便; 便; 包围-01 :temporal 后; 后; 后 :op1 进入-01; 进入-01 :ARG0 individual-person; individual-person; individual-person :name name ... (1 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 包围-01; 包围-01 :ARG0 None; None; None :mod None; None; 包围-01 :ARG1 None; None; 包围-01 :temporal None; None; None :op1 进入-01; 进入-01 :ARG0 None ... (3 more)
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; 发现-01 :ARG1 尸体; 尸体; 尸体 :quant 1; 尸体 :unit 具; 具; 发现-01 :mod 还; 还; consecutive :op2 声称-01; 声称-01 :ARG0 人 ... (24 more)
  you have, the gold does not: None; None :op1 发现-01; 发现-01 :ARG0 s29individual-person; s29individual-person; s29individual-person :name name; 发现-01 :ARG1 None; None; None :quant 1; None :unit None; None; 发现-01 :mod None; None; None :op2 声称-01; 声称-01 :ARG0 None ... (22 more)
Sentence 30 (他们 亦 发现 了 土田 文子 。)
  the gold has, you do not: 发现-01 :mod 亦; 亦
  you have, the gold does not: 发现-01 :mod None; None
Sentence 31 (金田一 最后 揭露 真凶 为 日冲 龙平 。)
  the gold has, you do not: 揭露-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; 真凶; identity-91 :ARG2 individual-person; identity-91 :aspect state; 揭露-01 :temporal 最后; 最后; 揭露-01 :aspect state
  you have, the gold does not: 揭露-01 :ARG1 None; None; None :ARG1 None; None; None :ARG2 individual-person; 揭露-01 :temporal None; None; 揭露-01 :mod None; None; 揭露-01 :aspect performance
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: consecutive; consecutive :op1 困-01; 困-01 :ARG0 individual-person; individual-person; individual-person :name name; 困-01 :ARG1 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name ... (18 more)
  you have, the gold does not: None; None :op1 困-01; 困-01 :ARG0 s32individual-person; s32individual-person; s32individual-person :name name; 困-01 :ARG1 None; None; None :ARG2 None; None; None :ARG1 None; 困-01 :ARG2 None; None; None :op1 None; None ... (21 more)
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: 表明-01 :ARG0 individual-person; individual-person; individual-person :name name; 表明-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person; individual-person :name name ... (6 more)
  you have, the gold does not: 表明-01 :ARG0 s33individual-person; s33individual-person; s33individual-person :name name; 表明-01 :ARG1 None; None; None :op1 None; None; None :ARG1 s33individual-person; None :ARG2 s33individual-person; s33individual-person; s33individual-person :name name; None :ARG1 s33individual-person; None :ARG2 None; None ... (11 more)
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: exist-91; exist-91 :ARG1 游戏; 游戏 :mod 此; 此; exist-91 :ARG2 结局; 结局; 结局 :quant 2; 结局 :unit 个; 个; identity-91 :ARG1 结局; identity-91; identity-91 :ARG2 and; and; and :op1 结局 ... (13 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 游戏; 游戏 :mod None; None; None :ARG2 None; None; None :quant 2; None :unit None; None; None :quant 2; None :unit None; None :topic None ... (14 more)
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  the gold has, you do not: 知道-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 island; island; island :name name; name :op1 "另"; name :op2 "一个"; name :op3 "夕闇岛"; 所谓-01 :ARG1 island; 所谓-01; 所谓-01 :aspect state; identity-91 :ARG2 island; island; island :name name ... (4 more)
  you have, the gold does not: 知道-01 :ARG1 None; None; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :name name; name :op1 "夕闇岛"; None :ARG1 None; None; None :name name; None :ARG2 None ... (3 more)
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and; and :op1 来到-01; 来到-01 :ARG1 island; island; island :name name; and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; individual-person; individual-person :name name; 破案-01 :manner 连手 ... (2 more)
  you have, the gold does not: None; None :op1 来到-01; 来到-01 :ARG1 None; None; None :name name; None :op2 破案-00; 破案-00; 破案-00 :ARG0 person; 破案-00 :companion None; None; None :name name; 破案-00 :aspect activity
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: but-91; but-91 :ARG1 杀掉-01; 杀掉-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op2 "巡警"; 杀掉-01 :instrument 炸弹; 炸弹; 杀掉-01 :temporal 说出-01; 说出-01 :ARG0 individual-person; 说出-01 :ARG1 惨剧; 惨剧; 惨剧 :temporal 前; 前 ... (7 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 杀掉-01; 杀掉-01 :ARG1 None; None; None :name name; None :ARG1 None; None; None :ARG2 None; None; None :name name; name; name :op1 "熊田" ... (18 more)
Sentence 38 (他们 还 在 地下 矿坑 发现 大量 炸弹 。)
  the gold has, you do not: 发现-01 :ARG1 炸弹; 炸弹; 炸弹 :quant 大量; 大量; 发现-01 :mod 还; 还; 发现-01 :place 矿坑; 矿坑; 矿坑 :place 地下; 地下
  you have, the gold does not: 发现-01 :ARG1 None; None; None :quant None; None; 发现-01 :place None; None; None :mod None; None; 发现-01 :mod None; None
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and; and :op1 合作-01; 合作-01 :ARG1 侦破-01; 侦破-01; 侦破-01 :ARG0 人; 侦破-01 :ARG1 案件; 案件; 侦破-01 :aspect performance; 合作-01 :aspect state; and :op2 发现-01; 发现-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; 真凶 ... (28 more)
  you have, the gold does not: None; None :op1 合作-01; None :op2 发现-01; 发现-01 :ARG1 None; None; None :ARG1 None; None; None :ARG2 s39individual-person; s39individual-person; s39individual-person :name name; None :ARG1 s39individual-person; None :ARG2 None; None; None :name name ... (11 more)
Sentence 40 (柯南 之后 亦 击败 浅见 京太郎 。)
  the gold has, you do not: 击败-01 :ARG0 individual-person; individual-person; individual-person :name name; 击败-01 :ARG1 individual-person; individual-person; individual-person :name name; 击败-01 :mod 亦; 亦; 击败-01 :temporal 之后; 之后
  you have, the gold does not: 击败-01 :ARG0 s40individual-person; s40individual-person; s40individual-person :name name; 击败-01 :ARG1 None; None; None :name name; 击败-01 :temporal None; None; 击败-01 :mod None; None
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: 知道-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 岛屿; 岛屿; have-location-91 :ARG2 岛屿; have-location-91; have-location-91 :ARG1 person; identity-91 :ARG2 island; island; island :name name; identity-91 :aspect state; 知道-01 :topic 结局; 结局; 结局 :topic individual-person
  you have, the gold does not: 知道-01 :ARG1 None; None; None :ARG1 None; None; None :ARG1 None; None; None :ARG0 person; None :ARG2 None; None; None :name name; 知道-01 :topic None; None; None :topic individual-person
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and; and :op1 回到-01; 回到-01 :ARG1 island; island; island :name name; and :op2 破案-01; 破案-01; 破案-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; individual-person; individual-person :name name; 破案-01 :manner 连手 ... (2 more)
  you have, the gold does not: None; None :op1 回到-01; 回到-01 :ARG1 None; None; None :name name; None :op2 破案-00; 破案-00; 破案-00 :ARG0 person; 破案-00 :companion None; None; None :name name; 破案-00 :aspect activity
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: but-91; but-91 :ARG1 杀掉-01; 杀掉-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op2 "巡警"; 杀掉-01 :temporal 说出-01; 说出-01 :ARG0 individual-person; 说出-01 :ARG1 惨剧; 惨剧; 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity; temporal-quantity ... (4 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 杀掉-01; 杀掉-01 :ARG1 None; None; None :name name; None :ARG1 None; None; None :ARG2 None; None; 杀掉-01 :mod None; None; 杀掉-01 :temporal None ... (12 more)
Sentence 44 (他们 还 遇到 鸟羽 美悠 。)
  the gold has, you do not: 遇到-01 :ARG1 individual-person; individual-person; individual-person :name name; 遇到-01 :mod 还; 还
  you have, the gold does not: 遇到-01 :ARG1 None; None; None :name name; 遇到-01 :mod None; None
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: and; and :op1 合作-01; 合作-01 :ARG1 侦破-01; 侦破-01; 侦破-01 :ARG0 人; 侦破-01 :ARG1 案件; 案件; 侦破-01 :aspect performance; 合作-01 :aspect state; and :op2 发现-01; 发现-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 真凶; 真凶 ... (28 more)
  you have, the gold does not: None; None :op1 合作-01; None :op2 发现-01; 发现-01 :ARG1 None; None; None :ARG1 None; None; None :ARG2 s45individual-person; s45individual-person; s45individual-person :name name; None :ARG1 s45individual-person; None :ARG2 None; None; None :name name ... (11 more)
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  the gold has, you do not: but-91; but-91 :ARG1 带走-01
  you have, the gold does not: None; None :ARG1 None; None; None :ARG2 带走-01; 带走-01 :mod None; None
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 击败-01 :ARG0 individual-person; individual-person; individual-person :name name; 击败-01 :ARG1 individual-person; individual-person; individual-person :name name; 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state; 击败-01 :temporal 最终; 最终
  you have, the gold does not: 击败-01 :ARG0 s47individual-person; s47individual-person; s47individual-person :name name; 击败-01 :ARG1 None; None; None :name name; 击败-01 :mod None; None; 击败-01 :temporal None; None
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: 知道-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 惨剧; 惨剧; 惨剧 :temporal 前; 前; 前 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 25; temporal-quantity :unit 年; 年; identity-91 :ARG2 consecutive; consecutive; consecutive :op1 找到-01 ... (45 more)
  you have, the gold does not: None; None :op1 知道-01; 知道-01 :ARG1 None; None; None :ARG1 None; None; None :temporal None; None; None :op1 None; None; None :quant 25; None :unit None; None; None :ARG2 找到-01 ... (48 more)
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; include-91 :ARG2 人; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 等; 等 ... (45 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :name name; None :ARG2 None; None; None :ARG1 None; None :ARG1 None; None :name name; None :ARG2 None; None; None :ARG0 None ... (35 more)
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 发展-05; 发展-05 :ARG0 主线; 主线; 主线 :part 故事; 故事; 故事 :part 游戏; 发展-05 :manner 形式; 形式; 形式 :mod 单线; 单线; have-reason-91 :ARG2 进行-04; 游戏 :mod 此; 此 ... (10 more)
  you have, the gold does not: None; None :ARG1 发展-05; 发展-05 :theme None; None; None :mod None; None; 发展-05 :manner None; None; None :mod None; None; None :mod None; None; None :mod None; None ... (5 more)
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: 进行-04 :ARG0 游戏; 游戏; 游戏 :quant 大部分; 大部分; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 侦查-01; 侦查-01; 侦查-01 :aspect process; 进行-04 :aspect performance
  you have, the gold does not: 进行-04 :ARG0 None; None; None :quant None; None; 进行-04 :manner None; None; None :mod None; None; 进行-04 :mod None; None; 进行-04 :aspect state
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and; and :op1 选择-01; 选择-01 :ARG1 指令; 指令; 选择-01 :manner 需要-02; 需要-02 :ARG2 触-01; 触-01 :ARG0 玩家; 触-01 :ARG1 荧幕; 荧幕; 触-01 :manner 轻; 轻; 触-01 :aspect performance; 需要-02 :aspect state; and :op2 identity-91 ... (39 more)
  you have, the gold does not: None; None :op1 需要-02; 需要-02 :ARG2 选择-01; 选择-01 :ARG1 None; None; None :mod None; None; 选择-01 :manner 触-01; 触-01 :ARG1 None; None; 触-01 :manner None; None; None :op2 None; None ... (16 more)
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令; 指令 :purpose 对话-01; 对话-01; 对话-01 :aspect process; 让-02 :ARG2 and; and; and :op1 沟通-01; 沟通-01; 沟通-01 :ARG0 玩家; 沟通-01 :ARG1 角色; 角色; 角色 :mod 不同; 不同 ... (11 more)
  you have, the gold does not: None; None :op1 让-02; 让-02 :ARG0 None; None; None :mod None; None; 让-02 :ARG2 None; None; None :ARG0 玩家; None :ARG1 None; None; None :mod None; None; None :aspect performance ... (9 more)
Sentence 54 (「 移动 」 指令 能 让玩家 移动 至 不同 地点 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令; 指令 :purpose 移动-01; 移动-01 :aspect process; 让-02 :ARG1 玩家; 玩家; 移动-01; 移动-01 :ARG0 玩家; 移动-01 :goal 地点; 地点; 地点 :mod 不同; 不同; 移动-01 :aspect performance
  you have, the gold does not: 让-02 :ARG0 None; None; None :mod None; None; 让-02 :ARG1 None; None; 移动-01 :ARG0 None; 移动-01 :goal None; None; None :mod None; None; 移动-01 :aspect activity
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令; 指令 :purpose 调查-01; 调查-01 :aspect process; 让-02 :ARG1 玩家; 玩家; 调查-01; 调查-01 :ARG0 玩家; 调查-01 :ARG1 事物; 事物; 可疑-01 :ARG0 事物; 可疑-01; 可疑-01 :aspect state; 事物 :place 地 ... (6 more)
  you have, the gold does not: 让-02 :ARG0 None; None; None :mod None; None; 让-02 :ARG1 None; None; 调查-01 :ARG0 None; 调查-01 :ARG1 None; None; None :ARG1 None; None; None :aspect state; 调查-01 :place None; None ... (4 more)
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 让-02 :ARG0 指令; 指令; 指令 :purpose 检查-01; 检查-01; 检查-01 :ARG1 词; 词; 词 :mod 关键; 关键; 检查-01 :aspect process; 让-02 :ARG1 玩家; 玩家; 让-02 :ARG2 检查-01; 检查-01; 检查-01 :ARG1 词 ... (19 more)
  you have, the gold does not: None; None :op1 让-02; 让-02 :ARG0 None; None; None :mod None; None; None :ARG1 None; None; None :ARG1 None; None; None :ARG0 None; None :ARG0 None; None :ARG1 None; 让-02 :ARG1 None ... (16 more)
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 指令; 指令; 指令 :mod 特别; 特别; identity-91 :ARG2 and; and; and :op1 指令; 指令; 启动-01 :ARG0 指令; 启动-01; 启动-01 :ARG1 对决-01; 对决-01; 对决-01 :ARG0 and ... (16 more)
  you have, the gold does not: None; None :ARG1 None; None; None :mod None; None; None :mod None; None; None :ARG1 None; None; None :ARG0 None; None; None :ARG1 None; None; None :ARG2 None ... (9 more)
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02 :ARG0 系统; 系统; 系统 :part 词; 词; 词 :mod 关键; 关键; 使用-01 :ARG1 系统; 游戏 :mod 此; 此; 使用-01 :aspect state; 让-02 :ARG1 and; and; and :op1 结合-02; 结合-02 ... (30 more)
  you have, the gold does not: None; None :op1 使用-01; 游戏 :mod None; None; 使用-01 :ARG1 None; None; None :mod None; None; None :ARG1 None; None; None :ARG0 None; None :quant 1; None :unit None; None ... (15 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: 游戏 :mod 此; 此; 包含-01 :ARG1 调查; 调查; identity-91 :ARG1 调查; identity-91; identity-91 :ARG2 and; and; and :op1 调查; 调查; 调查 :instrument 俯视图; 俯视图; and :op2 调查; 调查 ... (25 more)
  you have, the gold does not: None; None :op1 包含-01; 游戏 :mod None; None; 包含-01 :ARG1 None; None; None :quant 3; None :unit None; None; None :mod None; None; None :quant 3; None :unit None; None :mod None ... (19 more)
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :instrument 俯视图; 俯视图; identity-91 :ARG2 调查-01; 调查-01; 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 and; and; and :op1 人 ... (17 more)
  you have, the gold does not: None; None :ARG1 None; None; None :instrument None; None; None :ARG2 利用-01; 利用-01; 利用-01 :ARG0 s60x调查01; s60x调查01; s60x调查01 :instrument None; 利用-01 :ARG1 None; None; None :ARG1 None; None ... (16 more)
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :mod 3d; 3d; identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 让-02; 让-02 :ARG1 检查-01; 检查-01; 检查-01 :ARG0 玩家; 玩家; 检查-01 :ARG1 部分; 部分 ... (15 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None; None :instrument None; None; None :ARG2 None; None; None :ARG1 None; None; None :mod None; None; None :manner None ... (17 more)
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 调查; 调查; 调查 :instrument 笔记; 笔记; identity-91 :ARG2 and; and; and :op1 检查-01; 检查-01; 检查-01 :ARG1 物品; 物品; 检查-01 :aspect performance; and :op2 填写-01; 填写-01 ... (4 more)
  you have, the gold does not: None; None :ARG1 None; None; None :instrument None; None; None :ARG2 None; None; None :op1 None; None; None :ARG1 None; None; None :op2 None; None; None :ARG1 None ... (2 more)
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 进入-01 :ARG0 游戏; 游戏; 进入-01 :ARG1 阶段; 阶段; 解决-01 :temporal 阶段; 解决-01; 解决-01 :aspect process; 进入-01 :temporal 后; 后; 后 :op1 使用-01; 使用-01 :ARG0 玩家; 玩家; 使用-01 :ARG1 指令; 指令 ... (3 more)
  you have, the gold does not: 进入-01 :ARG0 None; None; 进入-01 :ARG1 None; None; None :temporal None; None; 进入-01 :temporal None; None; None :op1 使用-01; 使用-01 :ARG0 None; None; 使用-01 :ARG1 None; None; None :mod None ... (3 more)
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: 分为-01 :ARG1 阶段; 阶段; 解决-01 :temporal 阶段; 解决-01; 解决-01 :aspect process; 分为-01 :ARG2 部分; 部分; 部分 :quant 2; identity-91 :ARG1 部分; identity-91; identity-91 :ARG2 and; and; and :op1 组织-01; 组织-01 ... (12 more)
  you have, the gold does not: 分为-01 :ARG1 None; None; None :temporal None; None; 分为-01 :ARG2 None; None; None :op1 None; None; None :mod None; None; None :topic None; None; None :op2 对峙-01; 对峙-01 :ARG1 None ... (2 more)
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02 :ARG0 玩家; 玩家; 需要-02 :ARG1 放置-01; 放置-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 不同; 不同; 放置-01 :place 位置; 位置; 位置 :mod 不同; 不同; 位置 :part 概念图 ... (8 more)
  you have, the gold does not: 需要-02 :ARG0 None; None; 需要-02 :ARG2 放置-01; 放置-01 :ARG0 None; 放置-01 :ARG1 None; None; None :mod None; None; 放置-01 :ARG2 None; None; None :mod None; None :part None; None; None :mod None ... (3 more)
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: 需要-02 :ARG0 玩家; 玩家; 需要-02 :ARG2 出示-01; 出示-01 :ARG0 玩家; 出示-01 :ARG1 证物; 证物; 证物 :mod 不同; 不同; 出示-01 :purpose 反驳-01; 反驳-01 :ARG0 玩家; 反驳-01 :ARG1 自辩; 自辩; implicit-argument :ARG1 自辩; implicit-argument ... (10 more)
  you have, the gold does not: 需要-02 :ARG0 None; None; 需要-02 :ARG2 None; None; None :op1 出示-01; 出示-01 :ARG0 None; 出示-01 :ARG1 None; None; None :mod None; None; None :op2 反驳-01; 反驳-01 :ARG0 None; 反驳-01 :ARG1 None; None ... (7 more)
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 扣减-00 :ARG1 生命条; 生命条; 生命条 :possessor 玩家; 扣减-00 :temporal 出示-01; 出示-01 :ARG0 玩家; 玩家; 出示-01 :ARG1 关键词; 关键词; 关键词 :mod 错误; 错误
  you have, the gold does not: 扣减-00 :ARG1 None; None; None :mod None; None; None :possessor None; None; 扣减-00 :temporal None; None; None :op1 出示-01; 出示-01 :ARG0 None; 出示-01 :ARG1 None; None; None :mod None; None ... (2 more)
Sentence 68 (若 生命 条 下跌 至 零 ， 游戏 将会 结束 。)
  the gold has, you do not: have-condition-91; have-condition-91 :ARG1 结束-01; 结束-01 :ARG1 游戏; 游戏; 结束-01 :aspect performance; have-condition-91 :ARG2 下跌-02; 下跌-02; 下跌-02 :ARG0 生命条; 生命条; 下跌-02 :ARG1 energy-quantity; energy-quantity; energy-quantity :quant 0; 下跌-02 :aspect performance
  you have, the gold does not: None; None :ARG1 结束-01; 结束-01 :ARG1 None; None; 结束-01 :aspect process; None :ARG2 下降-02; 下降-02; 下降-02 :ARG0 None; None; None :mod None; None; 下降-02 :ARG1 None; None; 下降-02 :aspect performance
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 附设-01; 附设-01 :ARG0 游戏; 游戏; 游戏 :mod 此; 此; 附设-01 :ARG1 游戏; 游戏; 游戏 :quant 不少; 不少; 游戏 :mod 小; 小; 包括-01 :ARG0 游戏; 包括-01 :ARG1 and; and ... (28 more)
  you have, the gold does not: 附设-00; 附设-00 :ARG0 s69x游戏; s69x游戏; s69x游戏 :mod None; None; 附设-00 :ARG1 None; None; None :mod None; None; None :quant None; None; 包括-01 :ARG0 None; 包括-01 :ARG1 None; None ... (21 more)
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 足球; 足球; identity-91 :ARG2 控制-01; 控制-01 :ARG1 individual-person; individual-person; individual-person :name name; 踢-01 :ARG0 individual-person; 踢-01; 踢-01 :ARG1 足球; 足球; 踢-01 :goal 上 ... (16 more)
  you have, the gold does not: None; None :ARG1 None; None; None :topic None; None; None :ARG2 控制-01; 控制-01 :ARG1 None; None; None :name name; 控制-01 :ARG2 None; None; None :ARG1 None; None :goal None; None ... (13 more)
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 滑板; 滑板; identity-91 :ARG2 控制-01; 控制-01 :ARG1 individual-person; individual-person; individual-person :name name; 避过-01 :ARG0 individual-person; 避过-01; 避过-01 :ARG1 障碍物; 障碍物; 避过-01 :aspect performance ... (10 more)
  you have, the gold does not: None; None :ARG1 None; None; None :topic None; None; None :ARG2 控制-01; 控制-01 :ARG1 None; None; None :name name; 控制-01 :ARG2 None; None; None :op1 None; None; None :ARG0 柯南 ... (11 more)
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 拆除-01; 拆除-01; 拆除-01 :ARG1 炸弹; 炸弹 :mod 定时; 定时; 拆除-01 :aspect process; identity-91 :ARG2 拆除-01; 拆除-01; 拆除-01 :ARG1 炸弹; 炸弹; 拆除-01 :temporal 内 ... (7 more)
  you have, the gold does not: None; None :ARG1 None; None; None :topic None; None; None :ARG1 炸弹; 炸弹 :mod None; None; None :ARG2 s72x拆除01; s72x拆除01; s72x拆除01 :ARG1 炸弹; s72x拆除01 :temporal None; None; None :op1 None ... (5 more)
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :topic 解除-01; 解除-01; 解除-01 :ARG1 锁; 锁; 解除-01 :aspect process; identity-91 :ARG2 重组-01; 重组-01 :ARG1 轨道; 轨道; consecutive :cause 重组-01; consecutive; consecutive :op1 通过-02 ... (19 more)
  you have, the gold does not: None; None :ARG1 None; None; None :topic None; None; None :ARG1 None; None; None :ARG1 None; None :ARG2 重组-01; 重组-01 :ARG1 None; None; 重组-01 :purpose None; None; None :ARG0 None ... (8 more)
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: and; and :op1 宣布-01; 宣布-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏; 游戏 :topic 解谜; 解谜; 游戏 :topic 冒险; 冒险 ... (47 more)
  you have, the gold does not: None; None :op1 宣布-01; 宣布-01 :ARG1 s74x游戏; s74x游戏; s74x游戏 :mod None; None; s74x游戏 :ARG1-of? None; 宣布-01 :temporal None; None; None :year 2008; None :month 11; None :day 28; None :year 2009; None :month 2 ... (29 more)
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏; 合作-01 :place 游戏; 合作-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person ... (27 more)
  you have, the gold does not: None; None :ARG1 s75x游戏; s75x游戏; s75x游戏 :mod None; None; None :ARG2 None; None; None :medium None; None; None :name name; 合作-01 :ARG1 None; 合作-01 :ARG0 None; None; None :op1 None ... (9 more)
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 游戏; 游戏; 游戏 :mod 此; 此; identity-91 :ARG2 游戏; 游戏; 游戏 :mod 纪念-01; 纪念-01; 纪念-01 :ARG1 周年; 周年; 周年 :age 50; before :duration 周年; before ... (15 more)
  you have, the gold does not: None; None :ARG1 s76x游戏; s76x游戏; s76x游戏 :mod None; None; None :ARG2 None; None; None :mod None; None; None :topic None; None; None :quant 50; None :ARG1 None; None ... (10 more)
Sentence 77 (此 游戏 的 销量 不错 。)
  the gold has, you do not: 不错-01 :ARG0 销量; 销量; 销量 :mod 游戏; 游戏 :mod 此; 此
  you have, the gold does not: 不错-01 :ARG0 None; None; None :possessor 游戏; 游戏 :mod None; None
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: and; and :op1 售出-01; 售出-01 :ARG1 游戏; 游戏; 游戏 :unit 套; 套; 游戏 :quant 24470; 售出-01 :mod 共; 共; 售出-01 :temporal 星期; 星期; 星期 :quant 1; 星期 :unit 个; 个 ... (22 more)
  you have, the gold does not: None; None :ARG1 售出-01; 售出-01 :ARG0 s78x游戏; s78x游戏; s78x游戏 :mod None; None; 售出-01 :ARG1 None; None; None :quant 24470; None :unit None; None; None :mod None; None; None :ARG1 None ... (21 more)
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: and; and :op1 下降-02; 下降-02 :ARG0 销量; 销量; 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 下降-02 :ARG1 游戏; 游戏; 游戏 :quant 13753; 游戏 :unit 套; 套; 下降-02 :temporal 星期 ... (13 more)
  you have, the gold does not: None; None :op1 下降-02; 下降-02 :ARG0 None; None; None :possessor s79x游戏; s79x游戏; s79x游戏 :mod None; None; 下降-02 :ARG1 None; None; None :quant 13753; None :unit None; None; 下降-02 :temporal None ... (14 more)
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: and; and :op1 售出-01; 售出-01 :ARG1 游戏; 游戏; 游戏 :quant 19973; 游戏 :unit 套; 套; 售出-01 :mod 共; 共; 售出-01 :temporal 星期; 星期; 星期 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2 ... (22 more)
  you have, the gold does not: None; None :ARG1 售出-01; 售出-01 :ARG0 s80x游戏; s80x游戏; s80x游戏 :mod None; None; 售出-01 :ARG1 None; None; None :quant 19973; None :unit None; None; None :mod None; None; None :ARG1 None ... (18 more)
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 售出-01 :ARG1 游戏; 游戏; 游戏 :quant 73939; 游戏 :unit 套; 套; 售出-01 :place country; country; country :name name; 售出-01 :mod 已; 已; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity ... (3 more)
  you have, the gold does not: 售出-01 :ARG0 s81x游戏; s81x游戏; s81x游戏 :mod None; None; 售出-01 :ARG1 None; None; None :quant 73929; None :unit None; None; 售出-01 :place None; None; None :name name; 售出-01 :mod None; None ... (7 more)
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  the gold has, you do not: 售出-01 :ARG1 逾-01; 逾-01; 逾-01 :ARG1 游戏; 游戏; 游戏 :quant 80000; 游戏 :unit 套; 套; 逾-01 :aspect state; 售出-01 :place country; country; country :name name
  you have, the gold does not: 售出-01 :ARG0 s82x游戏; s82x游戏; s82x游戏 :mod None; None; 售出-01 :ARG1 None; None; None :ARG1 None; None; None :quant 80000; None :unit None; None; 售出-01 :place None; None; None :name name ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :overlap 作为-02(s2)); (作为-02(s2) :overlap 交替-01(s2)); (author :full-affirmative 交替-01(s2)); (author :full-affirmative 作为-02(s2)); (game(s1) :same-entity 游戏(s2)); (来到-01(s3) :overlap 调查-01(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (individual-person(s2) :same-entity individual-person(s3)); (来到-01(s3) :after 遇上-01(s4)); (遇上-01(s4) :after 决定-01(s4)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (协助-02(s4) :unspecified 寻找-01(s4)); (person(s4) :full-affirmative 决定-01(s4)); (决定-01(s4) :unspecified 协助-02(s4)); (author :full-affirmative person(s4)) ... (573 more)
  you have, the gold does not: (document-creation-time :before 发布-01(s1)); (游戏(s1) :same-entity 游戏(s2)); (来到-01(s3) :overlap 作为-02(s2)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 调查-01(s3)); (遇上-01(s4) :before 来到-01(s3)); (author :full-affirmative 遇上-01(s4)); (author :full-affirmative 决定-01(s4)); (author :full-affirmative 协助-02(s4)); (author :full-affirmative 寻找-01(s4)); (杀-01(s5) :before 遇上-01(s4)); (发现-01(s6) :before 杀-01(s5)); (找出-01(s7) :before 发现-01(s6)); (s3individual-person(s3) :same-entity individual-person(s7)); (individual-person(s4) :same-entity individual-person(s7)); (来到-01(s8) :before 找出-01(s7)); (通信-01(s10) :before 来到-01(s8)); (杀-01(s11) :before 通信-01(s10)); (发现-01(s12) :before 杀-01(s11)); (带走-01(s13) :before 发现-01(s12)); (袭击-01(s14) :before 带走-01(s13)); (author :full-affirmative 解决-01(s14)); (炸毁-01(s15) :before 袭击-01(s14)); (发现-01(s16) :before 炸毁-01(s15)); (神隐-00(s17) :before 发现-01(s16)); (发现-01(s18) :before 神隐-00(s17)); (发现-01(s19) :before 发现-01(s18)); (找出-01(s20) :before 发现-01(s19)) ... (108 more)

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
